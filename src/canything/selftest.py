"""`selftest`: checks the checking.

Builds a scratch crate from a tiny built-in original, records it, then writes
a correct port and several wrong ones and requires `diff`/`gate` to pass the
correct port and refuse each wrong one. A checker that passes a wrong port is
worse than no checker, so this runs on demand and in CI.
"""

from __future__ import annotations

import contextlib
import io
import shutil
import tempfile
from pathlib import Path

from . import bridge, gate as gate_mod, manifest, record

ORIGINAL = '''\
"""A tiny original for selftest."""


def add(a: int, b: int) -> int:
    return a + b


def repeat(text: str, n: int) -> str:
    if n < 0:
        raise ValueError("n must not be negative")
    return text * n


def first_word(text: str) -> str:
    words = text.split(" ")
    return words[0]
'''

CORRECT_PORT = r'''
#include <string.h>

#include "port.h"

long long add(CasCtx *ctx, long long a, long long b) {
    (void)ctx;
    return a + b;
}

const char *repeat(CasCtx *ctx, const char *text, long long n) {
    if (n < 0) {
        cas_throw(ctx, "ValueError", "n must not be negative");
        return NULL;
    }
    if (!text) text = "";
    size_t len = strlen(text);
    char *out = cas_alloc(ctx, len * (size_t)n + 1);
    if (!out) {
        cas_throw(ctx, "MemoryError", "");
        return NULL;
    }
    for (long long i = 0; i < n; i++) memcpy(out + i * len, text, len);
    out[len * (size_t)n] = '\0';
    return out;
}

const char *first_word(CasCtx *ctx, const char *text) {
    if (!text) return cas_take(ctx, "", 0);
    const char *end = text;
    while (*end && *end != ' ') end++;
    return cas_take(ctx, text, (size_t)(end - text));
}

'''

BROKEN_PORTS = {
    "a return that is off by one": ("    return a + b;", "    return a + b + 1;"),
    "a stub left in": (
        "const char *first_word(CasCtx *ctx, const char *text) {",
        "const char *first_word(CasCtx *ctx, const char *text) {\n"
        "    (void)text; cas_panic(ctx, \"not ported yet\"); return NULL;"),
    "a buffer overrun": (
        "    char *out = cas_alloc(ctx, len * (size_t)n + 1);",
        "    char *out = cas_alloc(ctx, len * (size_t)n);"),
    "the wrong error class": (
        '        cas_throw(ctx, "ValueError", "n must not be negative");',
        '        cas_throw(ctx, "RuntimeError", "n must not be negative");'),
}


def selftest(verbose: bool = False) -> bool:
    scratch = Path(tempfile.mkdtemp(prefix="canything-selftest-"))
    failures = []
    try:
        original = scratch / "original.py"
        original.write_text(ORIGINAL)
        analysis = manifest.analyze(scratch, "python")
        if not analysis.units:
            print("selftest: the analyzer found no unit in the built-in original")
            return False
        crate = bridge.make_crate(scratch, analysis.units[0], name="original-c")
        loaded = bridge.Manifest.load(crate)
        record.record(loaded, crate, count=40)

        port = crate / "port.c"
        port.write_text(CORRECT_PORT)
        quiet = io.StringIO()
        with contextlib.redirect_stdout(quiet):
            passed = gate_mod.gate(loaded, crate, held_out=20)
        print(f"{'the correct port':<40} {'pass' if passed else 'FAIL (it should pass)'}")
        if not passed:
            failures.append("the correct port did not pass")
            if verbose:
                print(quiet.getvalue())

        for name, (old, new) in BROKEN_PORTS.items():
            text = CORRECT_PORT
            if old not in text:
                failures.append(f"selftest is stale: {old!r} not in the port")
                continue
            port.write_text(text.replace(old, new))
            quiet = io.StringIO()
            with contextlib.redirect_stdout(quiet):
                passed = gate_mod.gate(loaded, crate, held_out=20)
            caught = not passed
            print(f"{name:<40} {'caught' if caught else 'MISSED'}")
            if not caught:
                failures.append(name)
                if verbose:
                    print(quiet.getvalue())

        port.write_text(CORRECT_PORT)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)

    if failures:
        print(f"selftest failed: {len(failures)} problem(s)")
        return False
    print("selftest passed: every planted bug was caught and the correct port passed")
    return True
