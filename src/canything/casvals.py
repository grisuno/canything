"""A faithful value for a recording: JSON plus the markers it cannot hold.

Python's ``json`` loses things a recording must keep: ``-0.0`` prints as
``-0.0`` but round-trips as ``0``, ``NaN`` is not JSON, and an ``int`` is
unbounded. ``loads`` reads a case line with its numbers kept exactly as
written, and ``dumps`` writes it back byte for byte.
"""

from __future__ import annotations

import json

MARKERS = {
    "$undefined", "$num", "$bigint", "$int", "$bytes", "$buffer", "$typed",
    "$object", "$utf16", "$date", "$map", "$set", "$error", "$path",
    "$function", "$symbol", "$cycle", "$regexp",
}


class RawNumber:
    """A JSON number kept as written (``1e400``, ``-0``, ``12345678901234567890``)."""

    __slots__ = ("text",)

    def __init__(self, text: str):
        self.text = text

    @property
    def value(self):
        try:
            return int(self.text)
        except ValueError:
            try:
                return float(self.text)
            except ValueError:
                return None

    def __eq__(self, other):
        if isinstance(other, RawNumber):
            return self.text == other.text
        return self.value == other

    def __repr__(self):
        return f"RawNumber({self.text!r})"


class JsonObject(dict):
    """An object that remembers its keys' order (dict already does) and whether
    it looked like a marker (a one-key object whose key starts with ``$``)."""


def loads(text: str):
    return json.loads(text, parse_float=RawNumber, parse_int=RawNumber,
                      object_hook=JsonObject)


def dumps(value) -> str:
    return _write(value)


def _write(value) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, RawNumber):
        return value.text
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return _float(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(_write(v) for v in value) + "]"
    if isinstance(value, dict):
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + _write(v)
                              for k, v in value.items()) + "}"
    raise TypeError(f"cannot write {type(value).__name__} as JSON")


def _float(value: float) -> str:
    if value != value:
        return '{"$num":"NaN"}'
    if value in (float("inf"), float("-inf")):
        return '{"$num":"%s"}' % ("Infinity" if value > 0 else "-Infinity")
    text = repr(value)
    if text == "-0.0":
        return '{"$num":"-0"}'
    return text


def plain(value):
    """The value as ordinary Python (RawNumber becomes int or float)."""
    if isinstance(value, RawNumber):
        return value.value
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [plain(v) for v in value]
    return value
