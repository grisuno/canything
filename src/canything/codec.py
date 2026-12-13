"""Encoding values into a recording and back.

Shared by the recorder (in this process) and the worker (a subprocess that
runs the original, so a crash or a runaway allocation stays contained).
"""

from __future__ import annotations

import math

from . import values
from .casvals import RawNumber, dumps
from .casvals import loads as loads  # re-exported: callers read lines with codec.loads


def encode(value):
    """A Python value as a recording holds it."""
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int):
        if -(2**63) <= value < 2**63:
            return RawNumber(str(value))
        return {values.INT: str(value)}
    if isinstance(value, float):
        if math.isnan(value):
            return {values.NUM: "NaN"}
        if math.isinf(value):
            return {values.NUM: "Infinity" if value > 0 else "-Infinity"}
        if value == 0.0 and math.copysign(1.0, value) < 0:
            return {values.NUM: "-0"}
        return RawNumber(repr(value))
    if isinstance(value, (bytes, bytearray)):
        return {values.BYTES: list(value)}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (set, frozenset)):
        return {values.SET: [encode(v) for v in value]}
    text = repr(value)
    return text


def decode(value):
    """A recorded argument back to the Python value a call receives."""
    if isinstance(value, RawNumber):
        return value.value
    if isinstance(value, dict) and len(value) == 1:
        key, inner = next(iter(value.items()))
        if key == values.UNDEFINED:
            return None
        if key == values.NUM:
            return {"NaN": math.nan, "Infinity": math.inf, "-Infinity": -math.inf,
                    "-0": -0.0}.get(inner, float(inner))
        if key in (values.INT, values.BIGINT):
            return int(inner)
        if key in (values.BYTES, values.BUFFER):
            return bytes(inner)
        if key == values.OBJECT:
            return decode(inner)
        if key == values.SET:
            return [decode(v) for v in inner]
    if isinstance(value, list):
        return [decode(v) for v in value]
    if isinstance(value, dict):
        return {k: decode(v) for k, v in value.items()}
    return value


def call_line(case: dict) -> str:
    line = {"fn": case.get("fn"), "args": case.get("args", []),
            "kwargs": case.get("kwargs", {})}
    if case.get("class"):
        line["class"] = case["class"]
    return dumps(line)
