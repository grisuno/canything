"""Marker helpers for values JSON cannot hold.

A recording line is JSON, with one-key objects standing in for the values JSON
lacks: ``{"$undefined": true}``, ``{"$num": "NaN"}``, ``{"$bigint": "123"}``,
``{"$int": "123"}``, ``{"$bytes": [...]}``, ``{"$object": {...}}``. This module
names the markers the C runtime and the harness understand.
"""

UNDEFINED = "$undefined"
NUM = "$num"
BIGINT = "$bigint"
INT = "$int"
BYTES = "$bytes"
BUFFER = "$buffer"
TYPED = "$typed"
OBJECT = "$object"
UTF16 = "$utf16"
DATE = "$date"
MAP = "$map"
SET = "$set"
ERROR = "$error"
PATH = "$path"

# result-only markers
FUNCTION = "$function"
SYMBOL = "$symbol"
CYCLE = "$cycle"
REGEXP = "$regexp"

NUMBERS = {"NaN": None, "Infinity": None, "-Infinity": None, "-0": None}

ARGUMENT_MARKERS = {UNDEFINED, NUM, BIGINT, INT, BYTES, BUFFER, TYPED, OBJECT, UTF16, DATE, MAP, SET, PATH}
RESULT_MARKERS = ARGUMENT_MARKERS | {ERROR, FUNCTION, SYMBOL, CYCLE, REGEXP}


def is_marker(value):
    """True when value is a one-key object naming a known marker."""
    return (
        isinstance(value, dict)
        and len(value) == 1
        and next(iter(value)) in ARGUMENT_MARKERS | RESULT_MARKERS
    )


def undefined():
    return {UNDEFINED: True}


def number(text):
    return {NUM: text}


def kind(value):
    """A short name for the kind of a decoded value: the marker's name, or JSON's."""
    if is_marker(value):
        return next(iter(value))
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__
