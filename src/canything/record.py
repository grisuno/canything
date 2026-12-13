"""Recording what the original does.

`record` loads the unit's original module (or compiles its C), calls every
exported function on generated edge cases and on `--inputs` calls, and saves
each answer as one line of `cases.jsonl`:

    {"fn": "slugify", "args": ["A b"], "ok": "a-b"}

A call that threw is saved with its error class and message. `--from-tests`
also records the calls the original's own test suite makes, `--again` repeats
the last run with the same flags.
"""

from __future__ import annotations

import importlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

from . import codec, generate
from .bridge import Manifest
from .casvals import dumps

CASES = "cases.jsonl"
RECORDED_FROM = "recorded-from.json"


class Recorder:
    """Calls the original's functions and encodes their answers."""

    def __init__(self, manifest: Manifest, crate_dir: Path | None = None):
        self.manifest = manifest
        self.crate_dir = crate_dir or Path(".")
        self.module = None
        self.worker = None
        self.c_proc = None

    # -- the original ------------------------------------------------------

    def load(self):
        if self.manifest.language == "python":
            path = Path(self.manifest.root) / self.manifest.source
            self.worker = _Worker(path)
        elif self.manifest.language == "c":
            self.worker = _Worker(None, crate=self.crate_dir)
        else:
            raise SystemExit(
                f"recording the original is only wired for Python and C so far, "
                f"not {self.manifest.language}")

    def load_in_process(self):
        """Loads the original into this process, for timing: no memory or CPU
        limits, and a crash takes the caller down with it."""
        if self.manifest.language == "python":
            self.module = _import_file(Path(self.manifest.root) / self.manifest.source)
        elif self.manifest.language == "c":
            self.c_lib = _CInProcess(self.manifest, self.crate_dir)
            self.c_lib.load()
        else:
            raise SystemExit(f"timing the original is not wired for {self.manifest.language}")

    def close(self):
        if self.worker is not None:
            self.worker.close()

    # -- one call ----------------------------------------------------------

    def call(self, name: str, args: list, kwargs: dict | None = None) -> dict:
        case = {"fn": name, "args": [_encode(a) for a in args]}
        export = next((e for e in self.manifest.exports if e["name"] == name), None)
        if export and export.get("class"):
            case["class"] = export["class"]
        if kwargs:
            case["kwargs"] = {k: _encode(v) for k, v in kwargs.items()}
        try:
            if self.module is not None:
                fn = getattr(self.module, name)
                answer = fn(*[_decode(a) for a in case["args"]],
                            **{k: _decode(v) for k, v in (kwargs or {}).items()})
            elif self.worker is not None:
                answer = self.worker.call(case)
                if answer is None:
                    case["error"] = "the original's process died on this input"
                    case["error_type"] = "Crash"
                    case["dropped"] = True
                    return case
                if isinstance(answer, dict) and answer.get("worker_error"):
                    case["error"] = answer["worker_error"]
                    case["error_type"] = "Crash"
                    case["dropped"] = True
                    return case
                for key in ("ok", "error", "error_type"):
                    if key in answer:
                        case[key] = answer[key]
                return case
            elif self.c_lib is not None:
                answer = self.c_lib.call(name, case["args"])
            else:
                raise SystemExit("no original to call")
            case["ok"] = _encode(answer)
        except BaseException as exc:  # noqa: BLE001 - a recording keeps every outcome
            if isinstance(exc, (KeyboardInterrupt, SystemExit)):
                raise
            case["error"] = str(exc)
            case["error_type"] = type(exc).__name__
        return case


class _Worker:
    """The original, running in a subprocess so a crash stays contained."""

    def __init__(self, path: Path | None, crate: Path | None = None):
        self.path = path
        self.crate = crate
        self.proc = None

    def start(self):
        if self.crate is not None:
            cmd = [sys.executable, "-m", "canything.cworker", str(self.crate)]
            cwd = self.crate
        else:
            cmd = [sys.executable, "-m", "canything.worker", str(self.path)]
            cwd = self.path.parent
        self.proc = subprocess.Popen(
            cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True, bufsize=1, cwd=cwd,
            env={**os.environ, "PYTHONPATH": _package_root() + os.pathsep +
                 os.environ.get("PYTHONPATH", "")})

    def call(self, case: dict):
        """The answer to one call, or None when the worker died on it."""
        for attempt in (0, 1):
            if self.proc is None or self.proc.poll() is not None:
                self.start()
            try:
                self.proc.stdin.write(codec.call_line(case) + "\n")
                self.proc.stdin.flush()
                line = self.proc.stdout.readline()
            except (BrokenPipeError, OSError):
                line = ""
            if line:
                try:
                    return codec.loads(line)
                except ValueError:
                    return {"worker_error": line.strip()[:500]}
            code = self.proc.poll()
            self.close()
            if attempt == 0:
                continue
            return {"worker_error": f"the original's process died ({code}) on this input"}
        return None

    def close(self):
        if self.proc is None:
            return
        try:
            self.proc.stdin.close()
        except OSError:
            pass
        try:
            self.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        self.proc = None


def _package_root() -> str:
    return str(Path(__file__).resolve().parent.parent)


def _import_file(path: Path):
    name = path.stem
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


_encode = codec.encode
_decode = codec.decode


# ---------------------------------------------------------------------------
# the C original: build it into a shared library, call it with ctypes
# ---------------------------------------------------------------------------

def _load_c_library(manifest: Manifest, crate_dir: Path):
    """Builds the C original as a shared library (once) and loads it."""
    import ctypes

    root = Path(manifest.root)
    source = root / manifest.source
    work = crate_dir / ".canything"
    work.mkdir(exist_ok=True)
    path = work / "original.so"
    headers = [p for p in root.rglob("*.c") if p != source and
               ".canything" not in p.parts and "c" not in p.relative_to(root).parts[:1]]
    newest = max([source.stat().st_mtime] + [p.stat().st_mtime for p in headers])
    if not path.is_file() or path.stat().st_mtime < newest:
        cc = os.environ.get("CC", "cc")
        cmd = [cc, "-std=c11", "-fPIC", "-shared", "-O1", "-g",
               "-I", str(source.parent), "-o", str(path), str(source)]
        cmd += [str(p) for p in headers]
        cmd.append("-lm")
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise SystemExit(f"cc failed:\n{proc.stderr}")
    return ctypes.CDLL(str(path))


class _CInProcess:
    """The C original loaded into this process with ctypes."""

    def __init__(self, manifest: Manifest, crate_dir: Path):
        self.manifest = manifest
        self.crate_dir = crate_dir
        self.lib = None
        self.ctypes = None

    def load(self):
        import ctypes

        self.ctypes = ctypes
        self.lib = _load_c_library(self.manifest, self.crate_dir)

    def call(self, name: str, args: list):
        from .cworker import _pair, _to_c, decode_c_string

        ctypes = self.ctypes
        export = next(e for e in self.manifest.exports if e["name"] == name)
        fn = getattr(self.lib, name)
        fn.restype = _ctype_of(ctypes, export["returns"])
        fn.argtypes = [_ctype_of(ctypes, p["type"]) for p in export["params"]]
        args = _pair(codec.decode(args), export["params"])
        kept = []
        values = [_to_c(ctypes, p["type"], a, kept) for p, a in zip(export["params"], args)]
        answer = fn(*values)
        if export["returns"] in ("const char *", "char *"):
            answer = decode_c_string(answer) if answer is not None else None
        return answer


def _ctype_of(ctypes, c_type: str):
    table = {
        "const char *": ctypes.c_char_p, "char *": ctypes.c_char_p,
        "double": ctypes.c_double, "float": ctypes.c_float,
        "int": ctypes.c_int, "long long": ctypes.c_longlong,
        "long": ctypes.c_long, "unsigned": ctypes.c_uint,
        "unsigned int": ctypes.c_uint, "unsigned long": ctypes.c_ulong,
        "unsigned long long": ctypes.c_ulonglong, "unsigned char": ctypes.c_ubyte,
        "size_t": ctypes.c_size_t,
        "ssize_t": ctypes.c_ssize_t, "short": ctypes.c_short,
        "void": None, "uint32_t": ctypes.c_uint32, "uint64_t": ctypes.c_uint64,
        "int32_t": ctypes.c_int32, "int64_t": ctypes.c_int64,
        "uint8_t": ctypes.c_uint8, "int8_t": ctypes.c_int8,
        "uint16_t": ctypes.c_uint16, "int16_t": ctypes.c_int16,
    }
    key = c_type.strip()
    if key in table:
        return table[key]
    base = key.replace("*", "").replace("const", "").strip()
    if "*" in key:
        pointee = _ctype_of(ctypes, base)
        return ctypes.POINTER(pointee) if pointee is not None else ctypes.c_void_p
    return ctypes.c_int


# ---------------------------------------------------------------------------
# record
# ---------------------------------------------------------------------------

def record(manifest: Manifest, crate_dir: Path, count: int = 200,
           inputs: Path | None = None, again: bool = False,
           from_tests: bool = False, test_command: list | None = None,
           allow_dropped: int | None = None) -> dict:
    recorder = Recorder(manifest, crate_dir)
    if again:
        saved = _saved_invocation(crate_dir)
        if saved is None:
            raise SystemExit(f"{crate_dir}: no {RECORDED_FROM} to repeat")
        count = saved["count"]
        inputs = Path(saved["inputs"]) if saved.get("inputs") else None
    recorder.load()
    rows = []
    dropped = []
    try:
        for export in manifest.exports:
            name = export["name"]
            params = export.get("params", [])
            calls = generate.cases_for(name, [generate.Param.from_manifest(p) for p in params], count)
            for args in calls:
                case = recorder.call(name, args)
                if _unrecordable(case):
                    dropped.append(case)
                    continue
                rows.append(case)
        if inputs:
            for line_no, line in enumerate(inputs.read_text().splitlines(), 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise SystemExit(f"{inputs}:{line_no}: {exc}") from None
                name = entry.get("fn")
                if name not in manifest.export_names():
                    raise SystemExit(f"{inputs}:{line_no}: no function {name!r} in this unit")
                rows.append(recorder.call(name, entry.get("args", []),
                                          entry.get("kwargs")))
        if from_tests:
            rows.extend(_from_tests(manifest, test_command or []))
    finally:
        recorder.close()

    if dropped and allow_dropped is None:
        example = dropped[0]
        raise SystemExit(
            f"record: {len(dropped)} input(s) could not be recorded (first: "
            f"{example.get('fn')}{example.get('args')}); rerun with "
            f"--allow-dropped {len(dropped)} to leave them out")

    _write_cases(crate_dir, rows)
    saved = {
        "command": "record",
        "count": count,
        "inputs": str(inputs) if inputs else None,
        "language": manifest.language,
        "runtime": _runtime_identity(manifest),
        "time": _now(),
        "dropped": len(dropped),
    }
    (crate_dir / RECORDED_FROM).write_text(json.dumps(saved, indent=2) + "\n")
    (crate_dir / ".rust-anything-last-record.json").unlink(missing_ok=True)
    return {"cases": len(rows), "dropped": len(dropped)}


def _unrecordable(case: dict) -> bool:
    if case.get("dropped"):
        # a crash that ended the original's process (a segfault, a runaway
        # allocation): not behavior a port should reproduce
        return True
    if "error" not in case:
        return False
    return case.get("error_type") in ("SystemExit", "RecursionError")


def _from_tests(manifest: Manifest, command: list) -> list:
    """Records the calls the original's own tests make to the unit's functions.

    Runs the test command in this process (so the calls can be seen) with a
    profile hook that saves every call into a function defined in the unit.
    """
    if manifest.language != "python":
        raise SystemExit("--from-tests is wired for Python units so far")
    if not command:
        raise SystemExit("--from-tests needs a test command after --, e.g. -- pytest -q")
    root = Path(manifest.root)
    path = root / manifest.source
    module = _import_file(path)
    watched = {id(v) for v in vars(module).values() if callable(v)}
    names = {id(v): name for name, v in vars(module).items() if callable(v)}
    calls: list = []

    def profile(frame, event, arg):
        if event == "call" and id(frame.f_globals) == id(vars(module)):
            fn = frame.f_globals.get(frame.f_code.co_name)
            if fn is not None and id(fn) in watched:
                names.setdefault(id(fn), frame.f_code.co_name)
                calls.append((names[id(fn)], dict(frame.f_locals)))
        return None

    program, *rest = command
    argv = rest
    old_path = list(sys.path)
    sys.path.insert(0, str(root))
    sys.setprofile(profile)
    try:
        if program in ("pytest", "py.test"):
            import pytest

            pytest.main(["-q", *argv])
        elif program in ("python", "python3"):
            if argv:
                script = root / argv[0]
                sys.argv = argv
                import runpy

                try:
                    runpy.run_path(str(script), run_name="__main__")
                except SystemExit:
                    pass
            else:
                raise SystemExit("--from-tests -- python needs a script")
        else:
            raise SystemExit(f"--from-tests does not know how to run {program!r}")
    finally:
        sys.setprofile(None)
        sys.path[:] = old_path

    recorder = Recorder(manifest)
    recorder.module = module
    rows = []
    for name, args in calls:
        kwargs = {}
        case = recorder.call(name, list(args.values()), kwargs)
        rows.append(case)
    return rows


def _write_cases(crate_dir: Path, rows: list) -> None:
    path = crate_dir / CASES
    tmp = crate_dir / (CASES + ".tmp")
    with tmp.open("w") as out:
        for row in rows:
            out.write(dumps(row) + "\n")
    tmp.replace(path)


def _saved_invocation(crate_dir: Path):
    path = crate_dir / RECORDED_FROM
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError:
        return None


def _runtime_identity(manifest: Manifest) -> str:
    if manifest.language == "python":
        return f"Python {sys.version.split()[0]}"
    if manifest.language == "c":
        proc = subprocess.run([os.environ.get("CC", "cc"), "--version"],
                              capture_output=True, text=True)
        return proc.stdout.splitlines()[0] if proc.stdout else "cc"
    return manifest.language


def _now() -> str:
    import datetime

    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_cases(crate_dir: Path):
    from .casvals import loads

    path = crate_dir / CASES
    if not path.is_file():
        raise SystemExit(f"{crate_dir}: no {CASES}; run record first")
    rows = []
    for i, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(loads(line))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{i}: {exc}") from None
    return rows
