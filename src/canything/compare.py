"""Comparing a recorded answer with what the port answered.

The recording is the spec: a port passes a case when its answer means the same
thing. Error classes must match (error text too under ``--messages``, and
always for C and Go originals, whose errors have no class), object keys keep
their order unless ``--ignore-key-order``, and floats match within
``--float-tolerance``. Every mismatch is located by its JSON path, and
mismatches are grouped by likely cause so 40 failing cases from one bug read
as one line.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass, field

from .casvals import RawNumber, dumps, plain
from . import values

INTEGER = re.compile(r"^-?\d+$")


@dataclass
class CompareOptions:
    ignore_key_order: bool = False
    messages: bool = False
    float_tolerance: float = 0.0
    text_errors: bool = False  # C and Go originals: errors match on their text


@dataclass
class Diff:
    path: str
    kind: str
    expected: str
    actual: str
    cause: str = ""

    def line(self) -> str:
        return f"at {self.path} ({self.kind}): expected {self.expected}, got {self.actual}"


def show(value, limit: int = 60) -> str:
    text = dumps(value)
    if len(text) > limit:
        text = text[: limit - 3] + "..."
    return text


def _number(value: RawNumber):
    text = value.text
    if INTEGER.match(text):
        return ("int", int(text))
    f = float(text)
    return ("float", f)


def _same_number(a: RawNumber, b: RawNumber, tolerance: float):
    ka, va = _number(a)
    kb, vb = _number(b)
    if ka == kb == "int":
        return va == vb
    fa, fb = float(va), float(vb)
    if math.isnan(fa) and math.isnan(fb):
        return True
    if fa == fb:
        return True
    if tolerance > 0 and math.isfinite(fa) and math.isfinite(fb):
        scale = max(abs(fa), abs(fb), 1.0)
        return abs(fa - fb) <= tolerance * scale
    return False


def _is_undefined(value) -> bool:
    return values.is_marker(value) and values.UNDEFINED in value


def compare_values(expected, actual, path: str, diffs: list, opts: CompareOptions) -> None:
    if _is_undefined(expected) and actual is None:
        diffs.append(Diff(path, "value", show(expected), show(actual), "null vs undefined"))
        return
    if _is_undefined(actual) and expected is None:
        diffs.append(Diff(path, "value", show(expected), show(actual), "null vs undefined"))
        return

    if isinstance(expected, dict) and values.is_marker(expected) and values.NUM in expected:
        marker = expected[values.NUM]
        if isinstance(actual, dict) and values.is_marker(actual) and values.NUM in actual:
            if actual[values.NUM] == marker:
                return
        if marker == "NaN":
            if isinstance(actual, RawNumber) and math.isnan(float(actual.text)):
                return
        elif marker == "-0":
            if isinstance(actual, RawNumber) and float(actual.text) == 0.0 and \
                    math.copysign(1.0, float(actual.text)) < 0:
                return
        elif marker in ("Infinity", "-Infinity"):
            want = math.inf if marker == "Infinity" else -math.inf
            if isinstance(actual, RawNumber) and float(actual.text) == want:
                return
        diffs.append(Diff(path, "value", show(expected), show(actual), "number"))
        return

    if isinstance(actual, dict) and values.is_marker(actual) and values.NUM in actual:
        # the port answered a marker where the recording has a plain number
        marker = actual[values.NUM]
        if isinstance(expected, RawNumber):
            f = float(expected.text)
            if marker == "NaN" and math.isnan(f):
                return
            if marker == "Infinity" and f == math.inf:
                return
            if marker == "-Infinity" and f == -math.inf:
                return
        diffs.append(Diff(path, "value", show(expected), show(actual), "number"))
        return

    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)) and \
            not isinstance(expected, bool) and not isinstance(actual, bool):
        if expected != actual:
            diffs.append(Diff(path, "value", repr(expected), repr(actual), "number"))
        return

    if isinstance(expected, RawNumber) and isinstance(actual, RawNumber):
        if not _same_number(expected, actual, opts.float_tolerance):
            ka, _ = _number(expected)
            kb, _ = _number(actual)
            if ka != kb:
                cause = "int vs float"
            elif ka == "float":
                cause = "float rounding"
            else:
                cause = "number"
            diffs.append(Diff(path, "value", expected.text, actual.text, cause))
        return

    if isinstance(expected, bool) or isinstance(actual, bool):
        if expected is not actual and expected != actual:
            diffs.append(Diff(path, "value", show(expected), show(actual), "boolean"))
        elif isinstance(expected, bool) != isinstance(actual, bool):
            diffs.append(Diff(path, "type", show(expected), show(actual), "boolean"))
        return

    if expected is None or actual is None:
        if expected is not actual:
            diffs.append(Diff(path, "value", show(expected), show(actual), "null"))
        return

    if isinstance(expected, str) and isinstance(actual, str):
        if expected != actual:
            diffs.append(Diff(path, "value", _quote(expected), _quote(actual),
                              _string_cause(expected, actual)))
        return

    if isinstance(expected, list) and isinstance(actual, list):
        if len(expected) != len(actual):
            diffs.append(Diff(path, "length", str(len(expected)), str(len(actual)), "length"))
        for i, (e, a) in enumerate(zip(expected, actual)):
            compare_values(e, a, f"{path}[{i}]", diffs, opts)
        return

    if isinstance(expected, dict) and isinstance(actual, dict):
        if values.is_marker(expected) or values.is_marker(actual):
            if dumps(expected) != dumps(actual):
                diffs.append(Diff(path, "value", show(expected), show(actual), "value"))
            return
        keys_e = list(expected)
        keys_a = list(actual)
        if not opts.ignore_key_order and keys_e != keys_a and sorted(map(str, keys_e)) == \
                sorted(map(str, keys_a)):
            diffs.append(Diff(path, "order", show(keys_e), show(keys_a), "key order"))
            for key in keys_e:
                compare_values(expected[key], actual[key], _key(path, key), diffs, opts)
            return
        for key in keys_e:
            if key not in actual:
                diffs.append(Diff(_key(path, key), "missing", show(expected[key]), "(none)",
                                  "missing key"))
                continue
            compare_values(expected[key], actual[key], _key(path, key), diffs, opts)
        for key in keys_a:
            if key not in expected:
                diffs.append(Diff(_key(path, key), "extra", "(none)", show(actual[key]),
                                  "extra key"))
        return

    diffs.append(Diff(path, "type", show(expected), show(actual), "type"))


def _quote(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def _key(path: str, key: str) -> str:
    return f"{path}.{key}" if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", str(key)) \
        else f"{path}[{json.dumps(key, ensure_ascii=False)}]"


def _string_cause(expected: str, actual: str) -> str:
    import unicodedata

    if expected.lower() == actual.lower():
        return "letter case"
    if expected.strip() == actual.strip():
        return "whitespace"
    if unicodedata.normalize("NFC", expected) == unicodedata.normalize("NFC", actual):
        return "unicode"
    return "string"


def compare_call(expected: dict, actual: dict, opts: CompareOptions) -> list[Diff]:
    """Compares one recorded case's answer (``ok`` or ``error``) with the port's."""
    diffs: list[Diff] = []
    if "ok" in expected:
        if "error" in actual:
            diffs.append(Diff("$", "answer", f"return {show(expected['ok'])}",
                              f"throw {show(actual.get('error_type'))} "
                              f"{show(actual.get('error'))}", "the port threw"))
        elif "ok" in actual:
            compare_values(expected["ok"], actual["ok"], "$", diffs, opts)
        else:
            diffs.append(Diff("$", "missing", show(expected["ok"]), "(none)", "no answer"))
        return diffs

    # the recording threw
    want_class = expected.get("error_type")
    want_text = expected.get("error")
    if "ok" in actual:
        diffs.append(Diff("$", "answer", f"throw {show(want_class)} {show(want_text)}",
                          f"return {show(actual['ok'])}", "the port returned"))
        return diffs
    got_class = actual.get("error_type")
    got_text = actual.get("error")
    if want_class is not None and got_class is not None and want_class != got_class:
        diffs.append(Diff("$", "error class", show(want_class), show(got_class),
                          "error class"))
        return diffs
    if opts.text_errors or opts.messages or want_class is None or got_class is None:
        if want_text != got_text:
            cause = "error wording only" if want_class == got_class else "error message"
            diffs.append(Diff("$", "error message", show(want_text), show(got_text), cause))
    return diffs


# ---------------------------------------------------------------------------
# grouping
# ---------------------------------------------------------------------------

@dataclass
class Group:
    id: str
    cause: str
    count: int = 0
    examples: list = field(default_factory=list)


CAUSE_ORDER = [
    "the port threw", "the port returned", "error class", "error message",
    "error wording only", "panic", "null vs undefined", "int vs float",
    "float rounding", "key order", "missing key", "extra key", "length",
    "letter case", "whitespace", "unicode", "type", "boolean", "number",
    "string", "value", "no answer",
]


def group_id(diff: Diff) -> str:
    """A stable id for the likely cause of a difference, so cases from one bug
    share a group: the cause, and where it happened with list indexes folded."""
    path = re.sub(r"\[\d+\]", "[*]", diff.path)
    if diff.cause in ("the port threw", "the port returned", "panic", "no answer"):
        raw = diff.cause
    elif diff.cause == "error class":
        raw = f"{diff.cause}|{diff.expected}"
    elif diff.cause == "error wording only":
        raw = diff.cause
    elif diff.kind in ("missing", "extra"):
        raw = f"{diff.cause}|{path}"
    else:
        raw = f"{diff.cause}|{path}|{diff.kind}"
    return hashlib.sha1(raw.encode()).hexdigest()[:6]


def group(diffs: list[Diff]) -> list[Group]:
    groups: dict[str, Group] = {}
    for diff in diffs:
        gid = group_id(diff)
        g = groups.get(gid)
        if g is None:
            g = groups[gid] = Group(gid, diff.cause)
        g.count += 1
        if len(g.examples) < 3:
            g.examples.append(diff)
    return sorted(groups.values(), key=lambda g: (-g.count, g.id))


def same(expected, actual, opts: CompareOptions) -> bool:
    diffs: list[Diff] = []
    compare_values(expected, actual, "$", diffs, opts)
    return not diffs


def record_key(case: dict) -> tuple:
    """The identity of a recorded call: function, class and arguments."""
    return (case.get("fn"), dumps(case.get("class")) if case.get("class") else None,
            dumps(case.get("args")), dumps(case.get("kwargs")) if case.get("kwargs") else None)


def plain_answer(case: dict):
    if "ok" in case:
        return plain(case["ok"])
    return {"error": case.get("error"), "error_type": case.get("error_type")}
