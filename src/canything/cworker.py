"""The C worker: runs one original C call in a subprocess and prints its answer.

`record` compiles the C original into a shared library and starts this worker
with the crate's manifest. Calls arrive on stdin as the Python worker's do;
pointer arguments are recorded JSON arrays, converted to C arrays, and a
parameter named after its length (`n`, `len`, `count`, `size`) is paired with
the array before it. A call that segfaults the original ends this process, and
the parent drops that input instead of the whole recording.
"""

from __future__ import annotations

import ctypes
import sys
from pathlib import Path

from . import codec
from .bridge import Manifest
from .record import _ctype_of, _load_c_library


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: canything.cworker <crate>", file=sys.stderr)
        return 2
    try:
        import resource

        memory = int(__import__("os").environ.get("CANYTHING_WORKER_MEMORY_MB", "1024")) \
            * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
    except (ImportError, ValueError, OSError):
        pass
    crate = Path(argv[0])
    manifest = Manifest.load(crate)
    lib = _load_c_library(manifest, crate)
    exports = {e["name"]: e for e in manifest.exports}
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        call = codec.loads(line)
        export = exports[call["fn"]]
        fn = getattr(lib, call["fn"])
        fn.restype = _ctype_of(ctypes, export["returns"])
        fn.argtypes = [_ctype_of(ctypes, p["type"]) for p in export["params"]]
        kept = []
        args = _pair(codec.decode(call.get("args", [])), export["params"])
        values = [_to_c(ctypes, p["type"], a, kept) for p, a in
                  zip(export["params"], args)]
        case = {"fn": call["fn"], "args": call.get("args", [])}
        try:
            answer = fn(*values)
            if export["returns"] in ("const char *", "char *"):
                answer = decode_c_string(answer) if answer is not None else None
            case["ok"] = codec.encode(answer)
        except BaseException as exc:  # noqa: BLE001 - every outcome is recorded
            case["error"] = str(exc)
            case["error_type"] = type(exc).__name__
        out.write(codec.dumps(case) + "\n")
        out.flush()
    return 0


LENGTH_NAMES = {"n", "len", "length", "count", "size", "num", "cnt", "l"}


def _pair(args: list, params: list) -> list:
    """The same pairing the harness does: a pointer argument is a list, and a
    length parameter is the length of the array before it."""
    out = list(args)
    for i, p in enumerate(params):
        if i >= len(out):
            break
        ty = p["type"]
        if ty.endswith("*") and ty not in ("const char *", "char *"):
            value = out[i]
            if value is None:
                out[i] = []
            elif not isinstance(value, list):
                out[i] = [value]
        elif i > 0 and p["name"].lower() in LENGTH_NAMES and \
                params[i - 1]["type"].endswith("*") and \
                params[i - 1]["type"] not in ("const char *", "char *"):
            prev = out[i - 1]
            out[i] = len(prev) if isinstance(prev, list) else 0
    return out


def _to_c(ctypes, c_type: str, value, kept: list):
    """A recorded argument as the C value the original's signature wants.

    `kept` holds the converted values of this call, so a length parameter can
    be taken from the array before it.
    """
    c_type = c_type.replace("const ", "").strip()
    if c_type in ("char *", "char*") or c_type.endswith("char *") or c_type.endswith("char*"):
        if value is None:
            return None
        if isinstance(value, str):
            return value.encode()
        return codec.dumps(value).encode()
    if "*" in c_type:
        base = c_type.replace("*", "").strip()
        elem = _ctype_of(ctypes, base)
        if value is None:
            return None
        if not isinstance(value, list):
            value = [value]
        array = (elem * len(value))(*[_element(ctypes, base, v) for v in value])
        kept.append(array)
        return array
    if c_type in ("double", "float"):
        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0
    if isinstance(value, bool):
        return int(value)
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def _element(ctypes, base: str, value):
    base = base.replace("const", "").strip()
    if base in ("double", "float"):
        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0
    if isinstance(value, bool):
        return int(value)
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def decode_c_string(data: bytes) -> str:
    """Bytes as the C harness prints them: valid UTF-8 kept, one U+FFFD per
    byte that is not part of a valid sequence."""
    out = []
    i = 0
    n = len(data)
    while i < n:
        c = data[i]
        if c < 0x80:
            out.append(chr(c))
            i += 1
            continue
        size = 2 if c & 0xE0 == 0xC0 else 3 if c & 0xF0 == 0xE0 else 4 if c & 0xF8 == 0xF0 else 0
        if size and i + size <= n:
            try:
                out.append(data[i:i + size].decode("utf-8"))
                i += size
                continue
            except UnicodeDecodeError:
                pass
        out.append("\ufffd")
        i += 1
    return "".join(out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
