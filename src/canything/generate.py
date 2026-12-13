"""Choosing inputs: the edge cases and traps a recording runs each function on.

The seed comes from the function's name, so recording again draws the same
calls. Each parameter is filled from its declared type: strings get the empty
string, case variants, separators, unicode, emoji and a BOM; numbers get the
edges of doubles and integers; structured values get small objects, lists and
a wrong-shaped value now and then so error paths are recorded too.
"""

from __future__ import annotations

import math
import random
import re

STRINGS = [
    "", "a", "A", "abc", "ABC", "a b c", " a ", "  ", "a.b.c", "a:b:c",
    "/tmp/a/b.txt", "*.c", "{name}", "line\nbreak", "tab\there", "quote'\"mix",
    "back\\slash", "straße", "İstanbul", "αβγ", "日本語", "😀", "👍🏽", "é",
    "\ufeffbom", "a@b", "@ab", "http://x.y/z?q=1", "0", "-1", "1e3", "null",
    "true", "%s %d", "a" * 64,
]

STRING_TRAPS = [
    "ñ", "中文字", "👨‍👩‍👧‍👦", "\u00a0", "ı", "²½①", "Ⅻ", "𐍈", "१२३", "١٢٣",
]

NUMBERS = [
    0, 1, -1, 2, 3, 10, 0.5, -2.5, 42, 100, 1000, 1e6, 2**31, 2**53,
    -0.0, math.nan, math.inf, -math.inf,
]

NUMBER_TRAPS = [-7.5, 0.1, 0.30000000000000004, 1e21, 1e-7,
                5e-324, 1.7976931348623157e308, -0.0]

INTEGERS = [0, 1, -1, 2, 7, 42, 100, -100, 255, 2**31 - 1, -(2**31),
            2**31, -(2**31) - 1, 2**53 + 1, 2**63 - 1, -(2**63)]

INTEGER_TRAPS = [-7, 2**31, -(2**31) - 1, 2**53 + 1]

# arguments that make work explode (huge counts, huge sizes) are drawn far less
HUGE = {2**63 - 1, -(2**63), 2**53 + 1, 2**31, 2**31 - 1}

ANY_VALUES = [None, True, 0, "x", [], {}, {"a": 1}, [1, "b", None],
              {"b": 2, "a": 1}, 2**53 + 2, -0.0]

LISTS = [[], [1], ["b", "a", "B", "é", "10", "9", "a"], [0, -0.0, 1.5],
         [True, False], [[1], [2]]]

DICTS = [{}, {"a": 1}, {"b": 2, "a": 1}, {"nav": "x", "2": 10, "ünï": "😀"},
         {"a.b": [1, 2]}]

DATES = ["1970-01-01T00:00:00Z", "1969-07-20T20:17:00Z", "2024-02-29T12:00:00.123Z"]


class Param:
    """A parameter as the generator reads it: a name and its source type."""

    def __init__(self, name: str, ts_type: str):
        self.name = name
        self.ts_type = ts_type or "any"

    @classmethod
    def from_manifest(cls, param: dict) -> "Param":
        return cls(param.get("name", "arg"),
                   param.get("origin") or param.get("type") or "any")


def split_type(text: str) -> list[str]:
    """Splits a union type at its top-level ``|`` or ``,``."""
    text = (text or "any").strip()
    if not text:
        return ["any"]
    parts, depth, current = [], 0, ""
    for ch in text:
        if ch in "<([{":
            depth += 1
        elif ch in ">)]}":
            depth -= 1
        if ch in "|," and depth == 0:
            parts.append(current.strip())
            current = ""
        else:
            current += ch
    if current.strip():
        parts.append(current.strip())
    return parts or ["any"]


def base_of(text: str) -> str:
    t = text.strip()
    t = re.sub(r"^(Optional|optional)\[(.*)\]$", r"\2", t)
    t = t.rstrip("?")
    if t.endswith("| undefined") or t.endswith("|undefined"):
        t = t[: -len("| undefined")].rstrip("| ").strip()
    return t


def kind_of(text: str) -> str:
    t = base_of(text)
    low = t.lower()
    if low in ("any", "unknown", "object", "?") or not low:
        return "any"
    if "*" in low:
        pointee = low.replace("*", "").replace("const", "").strip()
        if pointee == "char":
            return "string"
        return "list"
    if low in ("str", "string", "text", "char*", "const char*", "[]byte") or \
            low.endswith("[]") and low[:-2] in ("char", "u8", "byte"):
        return "string"
    if low in ("bytes", "bytearray", "buffer"):
        return "bytes"
    if low in ("int", "integer", "long", "short", "i32", "i64", "u32", "u64",
               "uint", "usize", "isize", "rune", "size_t", "ssize_t", "int32",
               "int64", "uint32", "uint64", "byte", "unsigned"):
        return "int"
    if low in ("float", "double", "number", "f32", "f64", "float32", "float64"):
        return "float"
    if low in ("bool", "boolean", "_bool"):
        return "bool"
    if low in ("none", "null", "void", "undefined", "nil"):
        return "null"
    if low.startswith(("list", "tuple", "set", "frozenset", "[]", "array", "slice")) or \
            low.endswith("[]") or low.startswith("*[]"):
        return "list"
    if low.startswith(("dict", "map", "record")) or low.startswith("map["):
        return "dict"
    if low.startswith(("date", "datetime", "time.time")):
        return "date"
    return "any"


LENGTH_NAMES = {"n", "len", "length", "count", "size", "num", "cnt", "l"}


def generate(param_type: str, rng: random.Random, traps: bool = False):
    """One value of the declared type."""
    options = split_type(param_type)
    choice = rng.choice(options)
    optional = any(base_of(o).lower() in ("none", "null", "undefined")
                   for o in options) or param_type.strip().endswith("?") or \
        param_type.strip().startswith("Optional")
    if optional and rng.random() < 0.25:
        return None
    kind = kind_of(choice)
    if kind == "string":
        pool = STRINGS + (STRING_TRAPS if traps else [])
        value = rng.choice(pool)
        if rng.random() < 0.2:
            value = value + rng.choice(STRINGS)
        return value
    if kind == "int":
        pool = INTEGERS + (INTEGER_TRAPS if traps else [])
        if rng.random() < 0.9:
            pool = [v for v in pool if v not in HUGE]
        return rng.choice(pool)
    if kind == "float":
        return rng.choice(NUMBERS + (NUMBER_TRAPS if traps else []))
    if kind == "bool":
        return rng.random() < 0.5
    if kind == "null":
        return None
    if kind == "list":
        return rng.choice(LISTS) if rng.random() < 0.85 else wrong_shape(rng)
    if kind == "dict":
        return rng.choice(DICTS)
    if kind == "date":
        return rng.choice(DATES)
    if kind == "bytes":
        return rng.choice([[], [0, 1, 255], list(b"abc\x00")])
    return rng.choice(ANY_VALUES)


def wrong_shape(rng: random.Random):
    return rng.choice([None, 0, "x", [], {}])


def cases_for(name: str, params: list, count: int, seed_extra: str = "") -> list[list]:
    """`count` calls for one function: generated calls, then traps."""
    rng = random.Random(f"{name}:{seed_extra}")
    calls = []
    seen = set()
    for _ in range(count):
        args = [generate(p.ts_type if hasattr(p, "ts_type") else p, rng) for p in params]
        key = repr(args)
        if key in seen:
            continue
        seen.add(key)
        calls.append(args)
    for i, p in enumerate(params):
        ty = p.ts_type if hasattr(p, "ts_type") else p
        if not traps_for(ty):
            continue
        for trap in traps_of(ty):
            args = [generate(q.ts_type if hasattr(q, "ts_type") else q, rng)
                    for q in params[:i]]
            args.append(trap)
            args += [generate(q.ts_type if hasattr(q, "ts_type") else q, rng)
                     for q in params[i + 1:]]
            key = repr(args)
            if key not in seen:
                seen.add(key)
                calls.append(args)
    return [pair_lengths(args, params) for args in calls]


def pair_lengths(args: list, params: list) -> list:
    """A length parameter (`n`, `len`, `count`) takes the length of the array
    before it, so a pointer and its length agree; a pointer gets a list."""
    out = list(args)
    for i, p in enumerate(params):
        name = getattr(p, "name", "")
        ty = getattr(p, "ts_type", str(p))
        if i < len(out) and "*" in ty and kind_of(ty) == "list" and not isinstance(out[i], list):
            out[i] = [] if out[i] is None else [out[i]]
            if len(out[i]) == 1 and isinstance(out[i][0], (int, float)) and \
                    not isinstance(out[i][0], bool):
                out[i] = [out[i][0], out[i][0] + 1, 0]
        if name.lower() in LENGTH_NAMES and i > 0 and i < len(out):
            prev = out[i - 1]
            if isinstance(prev, list):
                out[i] = len(prev)
    return out


def traps_for(param_type: str) -> bool:
    return kind_of(param_type) in ("string", "int", "float")


def traps_of(param_type: str) -> list:
    kind = kind_of(param_type)
    if kind == "string":
        return STRING_TRAPS
    if kind == "int":
        return INTEGER_TRAPS
    if kind == "float":
        return NUMBER_TRAPS
    return []


def perturb(args: list, rng: random.Random) -> list:
    """A recorded call with one argument changed (for gate's held-out step)."""
    if not args:
        return args
    out = list(args)
    i = rng.randrange(len(out))
    value = out[i]
    if isinstance(value, str):
        if value:
            pos = rng.randrange(len(value))
            out[i] = value[:pos] + rng.choice("xX0_é😀") + value[pos + 1:]
        else:
            out[i] = rng.choice(["a", " ", "0"])
    elif isinstance(value, bool):
        out[i] = not value
    elif isinstance(value, (int, float)):
        out[i] = -value if value else 1
    elif isinstance(value, list):
        if value:
            out[i] = value[1:] + value[:1]
        else:
            out[i] = [0]
    elif isinstance(value, dict):
        out[i] = {"x": 1} if not value else {}
    else:
        out[i] = rng.choice(ANY_VALUES)
    return out
