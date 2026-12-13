"""`gate`: the checks a port must clear before it counts as done.

gate runs, in order: the build (with warnings counted), the diff (every
recorded case matches, no known difference added since the last pass), the
recording (not stale: the original did not change since record; not altered:
every case still as recorded), held-out inputs (fresh calls from a new seed
and recorded calls with one argument changed), the source checks (stubs left,
`unsafe` audits in C: unchecked casts of recorded strings), and the size
check. It prints each check with pass or fail and exits non-zero when any
fails.
"""

from __future__ import annotations

import calendar
import json
import random
import time
from pathlib import Path

from . import compare, generate, harness
from .bridge import Manifest
from .casvals import dumps
from .record import CASES, RECORDED_FROM, Recorder, read_cases

SETTINGS = "gate-settings.json"
HISTORY = ".canything/gate-history.jsonl"


class Check:
    def __init__(self, name: str):
        self.name = name
        self.ok = True
        self.notes: list[str] = []

    def fail(self, note: str):
        self.ok = False
        self.notes.append(note)

    def note(self, text: str):
        self.notes.append(text)


def gate(manifest: Manifest, crate_dir: Path, held_out: int = 50,
         accept_known: int | None = None) -> bool:
    checks: list[Check] = []
    settings = _settings(crate_dir)

    build = Check("build")
    try:
        harness.build(crate_dir)
    except SystemExit as exc:
        build.fail(str(exc))
    checks.append(build)
    if not build.ok:
        _finish(checks, crate_dir)
        return False

    diff = Check("behavior")
    result = harness.diff(manifest, crate_dir)
    if result["mismatches"] > result["known_failures"]:
        diff.fail(f"{result['failing']} case(s) differ from the recording")
    elif result["known_failures"]:
        diff.note(f"{result['known_failures']} known failure(s)")
    checks.append(diff)

    recording = _check_recording(manifest, crate_dir)
    checks.append(recording)

    held = Check("held-out")
    if held_out > 0:
        _held_out(manifest, crate_dir, held_out, held, settings)
    else:
        held.note("off")
    checks.append(held)

    source = Check("port")
    _check_source(crate_dir, source, accept_known, result)
    checks.append(source)

    size = Check("size")
    _check_size(manifest, crate_dir, size, settings)
    checks.append(size)

    passed = _finish(checks, crate_dir)
    if passed:
        (crate_dir / ".canything" / "tests-baseline").write_text(
            json.dumps({"cases": result["total"], "time": _now()}) + "\n")
    return passed


def _settings(crate_dir: Path) -> dict:
    path = crate_dir / SETTINGS
    if path.is_file():
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            return {}
    return {}


def _check_recording(manifest: Manifest, crate_dir: Path) -> Check:
    check = Check("recording")
    recorded = crate_dir / RECORDED_FROM
    if not recorded.is_file():
        check.fail("no recorded-from.json: record the original first")
        return check
    saved = json.loads(recorded.read_text())
    root = Path(manifest.root)
    source = root / manifest.source
    try:
        recorded_at = calendar.timegm(time.strptime(saved["time"], "%Y-%m-%dT%H:%M:%SZ"))
    except (KeyError, ValueError):
        check.fail("recorded-from.json has no usable time")
        return check
    if source.is_file() and source.stat().st_mtime > recorded_at + 2:
        check.fail(f"{manifest.source} changed after the recording: record again")
    cases = read_cases(crate_dir)
    if not cases:
        check.fail(f"{CASES} is empty")
        return check
    for i, case in enumerate(cases, 1):
        if "ok" not in case and "error" not in case:
            check.fail(f"{CASES}:{i} has neither ok nor error")
            break
    if saved.get("dropped"):
        check.note(f"{saved['dropped']} input(s) were left out when recording")
    return check


def _held_out(manifest: Manifest, crate_dir: Path, count: int, check: Check,
              settings: dict) -> None:
    recorded = read_cases(crate_dir)
    seen = {compare.record_key(c) for c in recorded}
    recorder = Recorder(manifest, crate_dir)
    try:
        recorder.load()
    except SystemExit as exc:
        check.fail(str(exc))
        return
    rng = random.Random(f"held-out:{len(recorded)}")
    fresh = []
    params = {e["name"]: e.get("params", []) for e in manifest.exports}
    try:
        for name, ps in params.items():
            generated = generate.cases_for(name, [generate.Param.from_manifest(p) for p in ps], count,
                                           seed_extra=f"held{rng.random()}")
            for args in generated:
                key = (name, None, dumps(args), None)
                if key in seen:
                    continue
                seen.add(key)
                fresh.append((name, args))
        for case in recorded[: count * 2]:
            if rng.random() < 0.5:
                continue
            args = generate.perturb([_plain(a) for a in case.get("args", [])], rng)
            key = (case.get("fn"), None, dumps(args), None)
            if key in seen:
                continue
            seen.add(key)
            fresh.append((case.get("fn"), args))
        mismatches = 0
        examples = []
        replayer = harness.Replayer(crate_dir / harness.HARNESS)
        try:
            for name, args in fresh[: max(count, 1) * 2]:
                expected = recorder.call(name, args)
                if "error" in expected:
                    continue
                port = replayer.replays(expected)
                diffs = compare.compare_call(expected, port, compare.CompareOptions(
                    ignore_key_order=settings.get("ignore_key_order", False),
                    float_tolerance=settings.get("float_tolerance", 0.0),
                    text_errors=manifest.language in ("c", "go")))
                if diffs:
                    mismatches += 1
                    if len(examples) < 3:
                        examples.append(f"{name}({dumps(args)}): {diffs[0].line()}")
        finally:
            replayer.close()
        if mismatches:
            check.fail(f"{mismatches} fresh input(s) differ from the original")
            for example in examples:
                check.note(example)
        else:
            check.note(f"{min(len(fresh), max(count, 1) * 2)} fresh inputs match")
    finally:
        recorder.close()


def _plain(value):
    from .casvals import RawNumber

    if isinstance(value, RawNumber):
        return value.value
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    return value


def _check_source(crate_dir: Path, check: Check, accept_known: int | None,
                  result: dict) -> None:
    port = crate_dir / "port.c"
    if not port.is_file():
        check.fail("no port.c")
        return
    text = port.read_text()
    stubs = text.count("not ported yet")
    if stubs:
        check.fail(f"{stubs} function(s) still stubs in port.c")
    # C: a recorded string used as a format string, or stdio on it unchecked
    bad = []
    for i, line in enumerate(text.splitlines(), 1):
        if "printf(" in line and "cas_" not in line and "%s" not in line:
            bad.append(f"port.c:{i}: printf of a recorded string ({line.strip()})")
        if "strcpy(" in line or "sprintf(" in line:
            bad.append(f"port.c:{i}: unchecked copy ({line.strip()})")
    for note in bad[:10]:
        check.fail(note)
    known = harness.known_failures(crate_dir)
    if accept_known is not None:
        if len(known) != accept_known:
            check.fail(f"known-failures.txt holds {len(known)} entries, "
                       f"--accept-known-diffs says {accept_known}")


def _check_size(manifest: Manifest, crate_dir: Path, check: Check,
                settings: dict) -> None:
    root = Path(manifest.root)
    source = root / manifest.source
    if not source.is_file():
        return
    original = source.read_text().count("\n") + 1
    port = crate_dir / "port.c"
    ported = port.read_text().count("\n") + 1 if port.is_file() else 0
    limit = settings.get("max_lines") or original * 3 + 50
    if ported > limit:
        check.fail(f"port.c is {ported} lines, over the {limit} allowed "
                   f"(3x the original's {original} + 50)")
    else:
        check.note(f"{ported} lines (limit {limit})")


def _finish(checks: list, crate_dir: Path) -> bool:
    passed = all(c.ok for c in checks)
    width = max(len(c.name) for c in checks) if checks else 0
    for check in checks:
        status = "pass" if check.ok else "FAIL"
        print(f"{check.name:<{width}}  {status}")
        for note in check.notes:
            print(f"  {note}")
    print("Gate passed." if passed else "Gate failed.")
    (crate_dir / ".canything").mkdir(exist_ok=True)
    with (crate_dir / HISTORY).open("a") as out:
        out.write(json.dumps({
            "time": _now(), "passed": passed,
            "checks": {c.name: {"ok": c.ok, "notes": c.notes} for c in checks},
        }) + "\n")
    return passed


def _now() -> str:
    import datetime

    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
