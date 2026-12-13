"""The worker: runs one original call in a subprocess and prints its answer.

`record` starts one worker per unit and writes one call line at a time to its
stdin; the worker imports the original once and answers each call on stdout:

    {"fn": "slugify", "args": ["A b"], "ok": "a-b"}

A call that crashes the process (a segfault, a runaway allocation) is seen by
the parent as a dead worker and reported as a dropped input instead of
ending the recording.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

from . import codec


def _limit_resources() -> None:
    """Caps one call's memory and CPU so a runaway input fails instead of
    taking the machine: the recording keeps the failure and moves on."""
    try:
        import resource
    except ImportError:
        return
    memory = int(os.environ.get("CANYTHING_WORKER_MEMORY_MB", "1024")) * 1024 * 1024
    cpu = int(os.environ.get("CANYTHING_WORKER_CPU_SECONDS", "10"))
    try:
        resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu, cpu))
    except (ValueError, OSError):
        pass


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: canything.worker <module.py>", file=sys.stderr)
        return 2
    _limit_resources()
    path = Path(argv[0])
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[path.stem] = module
    spec.loader.exec_module(module)
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        call = codec.loads(line)
        case = {"fn": call.get("fn"), "args": call.get("args", [])}
        if call.get("kwargs"):
            case["kwargs"] = call["kwargs"]
        try:
            if call.get("class"):
                # a fresh instance per call: a method is checked on its own,
                # not on whatever state the recording left behind
                target = getattr(module, call["class"])()
                fn = getattr(target, call["fn"])
            else:
                fn = getattr(module, call["fn"])
            kwargs = {k: codec.decode(v) for k, v in (call.get("kwargs") or {}).items()}
            answer = fn(*[codec.decode(a) for a in call.get("args", [])], **kwargs)
            case["ok"] = codec.encode(answer)
        except BaseException as exc:  # noqa: BLE001 - every outcome is recorded
            if isinstance(exc, KeyboardInterrupt):
                raise
            case["error"] = str(exc)
            case["error_type"] = type(exc).__name__
        out.write(codec.dumps(case) + "\n")
        out.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
