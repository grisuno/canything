"""The command line: the same steps as rust-anything, aimed at C.

    canything analyze <repo>             plan: units, exports, C signatures
    canything bridge <repo> <unit>       scaffold the C crate and the harness
    canything record <crate>            run the original, save cases.jsonl
    canything build <crate>             compile the harness
    canything diff <crate>              replay the cases against the port
    canything gate <crate>              every check before the port counts as done
    canything fuzz <crate>              fresh inputs, original against port
    canything bench <crate>             time the port on the recorded cases
    canything cases <crate>             what the recording holds
    canything formal <crate>            prove the C port equals the original in Lean 4
    canything selftest                  check the checking
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

from . import __version__, bridge, gate as gate_mod, harness, manifest, record, selftest
from .casvals import dumps
from . import generate


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        return args.run(args)
    except SystemExit as exc:
        if isinstance(exc.code, str):
            print(exc.code, file=sys.stderr)
            return 1
        return exc.code or 0
    except KeyboardInterrupt:
        return 130


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="canything",
        description="Port anything to C, one verified piece at a time: record the "
                    "original's behavior, replay it against the C port, refuse to pass "
                    "when they differ.")
    parser.add_argument("--version", action="version", version=f"canything {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("analyze", help="map a repository and rank what to port first")
    p.add_argument("root", nargs="?", default=".")
    p.add_argument("--lang", default=None,
                   choices=["python", "c", "go", "ts"],
                   help="source language (detected when omitted)")
    p.add_argument("--json", action="store_true", help="machine-readable report")
    p.add_argument("-o", "--out", default=None, help="write to this file instead of stdout")
    p.set_defaults(run=_analyze)

    p = sub.add_parser("bridge", help="scaffold a C crate with a harness for one unit")
    p.add_argument("root")
    p.add_argument("unit", help="unit id from analyze (or a source file inside one)")
    p.add_argument("-o", "--out", default=None, help="crate folder (default <root>/c/<unit>-c)")
    p.add_argument("--name", default=None, help="crate name")
    p.set_defaults(run=_bridge)

    p = sub.add_parser("record", help="record what the original does on generated inputs")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--count", type=int, default=200, help="generated cases per function")
    p.add_argument("--inputs", default=None,
                   help="extra cases: JSONL of {\"fn\": name, \"args\": [...]}")
    p.add_argument("--from-tests", action="store_true",
                   help="also record the calls the original's tests make")
    p.add_argument("--again", action="store_true",
                   help="run record again as it last ran for this crate")
    p.add_argument("--allow-dropped", type=int, default=None, metavar="N",
                   help="leave out up to N inputs that could not be recorded")
    p.add_argument("test_command", nargs="*", help="the test command for --from-tests, "
                                                  "after --")
    p.set_defaults(run=_record)

    p = sub.add_parser("build", help="compile the harness")
    p.add_argument("crate", nargs="?", default=".")
    p.set_defaults(run=_build)

    p = sub.add_parser("diff", help="replay the recorded cases against the port")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--ignore-key-order", action="store_true")
    p.add_argument("--messages", action="store_true",
                   help="compare error messages as well as classes")
    p.add_argument("--float-tolerance", type=float, default=None)
    p.add_argument("--all", action="store_true", help="list every mismatch")
    p.add_argument("--group", default=None, help="the mismatches of one group, by id")
    p.add_argument("--show", type=int, default=5)
    p.add_argument("--json", action="store_true")
    p.set_defaults(run=_diff)

    p = sub.add_parser("gate", help="every check before the port counts as done")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--held-out-cases", type=int, default=50, dest="held_out",
                   help="fresh inputs to try against the original too (0 turns it off)")
    p.add_argument("--accept-known-diffs", type=int, default=None, metavar="N",
                   help="accept the N entries of known-failures.txt")
    p.set_defaults(run=_gate)

    p = sub.add_parser("fuzz", help="fresh inputs through the original and the port")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--cases", type=int, default=200)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--keep", action="store_true",
                   help="append the mismatching cases to cases.jsonl")
    p.set_defaults(run=_fuzz)

    p = sub.add_parser("bench", help="time the port on the recorded cases")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--min-ms", type=int, default=200)
    p.set_defaults(run=_bench)

    p = sub.add_parser("cases", help="what the recording holds")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--stats", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(run=_cases)

    p = sub.add_parser("formal", help="prove the C port equals the original in Lean 4")
    p.add_argument("crate", nargs="?", default=".")
    p.add_argument("--lean-dir", default=None,
                   help="testme's Lean runtime (default: TESTME_LEAN_DIR or found)")
    p.add_argument("--timeout", type=int, default=900)
    p.set_defaults(run=_formal)

    p = sub.add_parser("selftest", help="check the checking with planted wrong ports")
    p.add_argument("--verbose", action="store_true")
    p.set_defaults(run=lambda a: 0 if selftest.selftest(a.verbose) else 1)

    return parser


def _crate_dir(arg: str) -> Path:
    path = Path(arg).resolve()
    if not (path / bridge.MANIFEST).is_file():
        raise SystemExit(f"{path}: not a canything crate (no {bridge.MANIFEST}); "
                         f"run bridge first")
    return path


def _root(arg: str) -> Path:
    path = Path(arg).resolve()
    if not path.is_dir():
        raise SystemExit(f"{path}: not a folder")
    return path


def _analyze(args) -> int:
    analysis = manifest.analyze(_root(args.root), args.lang)
    text = _analyze_json(analysis) if args.json else _analyze_markdown(analysis)
    if args.out:
        Path(args.out).write_text(text)
    else:
        sys.stdout.write(text)
    return 0


def _analyze_markdown(analysis: manifest.Analysis) -> str:
    lines = [
        "# canything analyze",
        "",
        f"Repository: `{analysis.root}`",
        f"Source language: **{analysis.language}**",
        "",
        "## Units, in port order",
        "",
    ]
    if not analysis.units:
        lines.append("No units with exports were found.")
    for i, unit in enumerate(analysis.units, 1):
        exports = ", ".join(f"`{e.name}`" for e in unit.exports[:8])
        more = "" if len(unit.exports) <= 8 else f", ... ({len(unit.exports)} exports)"
        lines.append(f"{i}. `{unit.id}` - {unit.lines} lines, {len(unit.exports)} exports"
                     f"{f', classes: {len(unit.classes)}' if unit.classes else ''}")
        if exports:
            lines.append(f"   {exports}{more}")
    lines += [
        "",
        "## Next",
        "",
        "```sh",
        f"canything bridge {analysis.root} {analysis.units[0].id}" if analysis.units
        else "canything bridge <repo> <unit>",
        "```",
    ]
    return "\n".join(lines) + "\n"


def _analyze_json(analysis: manifest.Analysis) -> str:
    data = {
        "schema": "canything/analyze@1",
        "root": analysis.root,
        "language": analysis.language,
        "units": [
            {
                "id": u.id,
                "path": u.path,
                "lines": u.lines,
                "exports": [e.to_json() for e in u.exports],
                "classes": u.classes,
            }
            for u in analysis.units
        ],
    }
    return json.dumps(data, indent=2) + "\n"


def _bridge(args) -> int:
    root = _root(args.root)
    analysis = manifest.analyze(root)
    unit = analysis.unit_by_id(args.unit)
    if unit is None:
        raise SystemExit(f"{root}: no unit {args.unit!r}; units: "
                         + ", ".join(u.id for u in analysis.units[:20]))
    out = Path(args.out).resolve() if args.out else None
    crate = bridge.make_crate(root, unit, out=out, name=args.name)
    print(f"bridged {unit.id} into {crate}")
    print(f"next: port {crate / 'port.c'}, then record, build, diff and gate")
    return 0


def _record(args) -> int:
    crate = _crate_dir(args.crate)
    loaded = bridge.Manifest.load(crate)
    result = record.record(loaded, crate, count=args.count,
                           inputs=Path(args.inputs).resolve() if args.inputs else None,
                           again=args.again, from_tests=args.from_tests,
                           test_command=args.test_command,
                           allow_dropped=args.allow_dropped)
    print(f"recorded {result['cases']} cases into {crate / record.CASES}")
    if result["dropped"]:
        print(f"left out {result['dropped']} input(s) that could not be recorded")
    return 0


def _build(args) -> int:
    crate = _crate_dir(args.crate)
    binary = harness.build(crate)
    print(f"built {binary}")
    return 0


def _diff(args) -> int:
    crate = _crate_dir(args.crate)
    loaded = bridge.Manifest.load(crate)
    result = harness.diff(loaded, crate, ignore_key_order=args.ignore_key_order,
                          messages=args.messages, float_tolerance=args.float_tolerance,
                          all_mismatches=args.all, group=args.group, show=args.show)
    if args.json:
        print(json.dumps({k: result[k] for k in
                          ("total", "matched", "mismatches", "groups")}, indent=2))
    return 0 if result["failing"] == 0 else 1


def _gate(args) -> int:
    crate = _crate_dir(args.crate)
    loaded = bridge.Manifest.load(crate)
    passed = gate_mod.gate(loaded, crate, held_out=args.held_out,
                           accept_known=args.accept_known_diffs)
    return 0 if passed else 1


def _fuzz(args) -> int:
    crate = _crate_dir(args.crate)
    loaded = bridge.Manifest.load(crate)
    seed = args.seed if args.seed is not None else random.randrange(2**32)
    recorder = record.Recorder(loaded)
    recorder.load()
    mismatches = []
    try:
        for export in loaded.exports:
            name = export["name"]
            params = [generate.Param.from_manifest(p) for p in export.get("params", [])]
            calls = generate.cases_for(name, params, args.cases, seed_extra=str(seed))
            for call_args in calls:
                expected = recorder.call(name, call_args)
                if "error" in expected:
                    continue
                port = harness.replay(crate, [expected])[0]["answer"]
                from . import compare

                diffs = compare.compare_call(expected, port, compare.CompareOptions())
                if diffs:
                    mismatches.append((expected, diffs))
    finally:
        recorder.close()
    print(f"fuzz seed {seed}: {len(mismatches)} mismatch(es)")
    for expected, diffs in mismatches[:20]:
        print(f"- {expected['fn']}({', '.join(dumps(a) for a in expected['args'])})")
        for d in diffs[:3]:
            print(f"  {d.line()}")
    if args.keep and mismatches:
        with (crate / record.CASES).open("a") as out:
            for expected, _ in mismatches:
                out.write(dumps(expected) + "\n")
        print(f"kept {len(mismatches)} case(s) in {record.CASES}")
    return 0 if not mismatches else 1


def _formal(args) -> int:
    from . import formal as formal_mod

    crate = _crate_dir(args.crate)
    loaded = bridge.Manifest.load(crate)
    try:
        proved = formal_mod.formal(loaded, crate, lean_dir=args.lean_dir,
                                   timeout=args.timeout)
    except formal_mod.FormalError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0 if proved else 1


def _bench(args) -> int:
    crate = _crate_dir(args.crate)
    loaded = bridge.Manifest.load(crate)
    harness.bench(loaded, crate, min_ms=args.min_ms)
    return 0


def _cases(args) -> int:
    crate = _crate_dir(args.crate)
    rows = record.read_cases(crate)
    counts: dict = {}
    for row in rows:
        name = row.get("fn")
        entry = counts.setdefault(name, {"cases": 0, "threw": 0, "errors": {}})
        entry["cases"] += 1
        if "error" in row:
            entry["threw"] += 1
            kind = row.get("error_type") or "Error"
            entry["errors"][kind] = entry["errors"].get(kind, 0) + 1
    if args.json:
        print(json.dumps(counts, indent=2))
        return 0
    print(f"{crate / record.CASES}: {len(rows)} cases")
    for name, entry in counts.items():
        top = sorted(entry["errors"].items(), key=lambda kv: -kv[1])[:3]
        errors = ", ".join(f"{k} x{v}" for k, v in top)
        print(f"  {name:<24}{entry['cases']:>6} cases"
              f"{entry['threw']:>6} threw  {errors}")
    if args.stats:
        _stats(rows)
    return 0


def _stats(rows: list) -> None:
    from . import values

    kinds: dict = {}
    for row in rows:
        for arg in row.get("args", []):
            k = values.kind(arg)
            kinds[k] = kinds.get(k, 0) + 1
        if "ok" in row:
            k = "ok:" + values.kind(row["ok"])
            kinds[k] = kinds.get(k, 0) + 1
    print("argument and result kinds:")
    for kind, count in sorted(kinds.items(), key=lambda kv: -kv[1]):
        print(f"  {kind:<16}{count:>6}")


if __name__ == "__main__":
    sys.exit(main())
