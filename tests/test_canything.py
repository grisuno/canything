"""Tests for canything: the codec, the comparison, the generator and the loop.

Run with `pytest` (or `python -m pytest tests`).
"""

import sys
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))

from canything import bridge  # noqa: E402
from canything import codec, compare, generate, manifest, record  # noqa: E402
from canything.casvals import RawNumber, dumps, loads  # noqa: E402

PYTHON = str(Path(sys.executable))


# ---------------------------------------------------------------------------
# the value codec
# ---------------------------------------------------------------------------

def test_raw_numbers_round_trip():
    line = '{"a":-0,"b":1e400,"c":12345678901234567890,"d":0.30000000000000004}'
    assert dumps(loads(line)) == line


def test_raw_number_keeps_what_python_loses():
    value = loads('[-0, 9007199254740993]')
    assert value[0].text == "-0"
    assert value[1].value == 9007199254740993


def test_encode_markers():
    assert codec.encode(float("nan")) == {"$num": "NaN"}
    assert codec.encode(-0.0) == {"$num": "-0"}
    assert codec.encode(2**70) == {"$int": str(2**70)}
    assert codec.encode(b"ab") == {"$bytes": [97, 98]}
    assert codec.encode(None) is None


def test_decode_markers():
    assert codec.decode({"$num": "-0"}) == 0.0
    assert str(codec.decode({"$num": "NaN"})) == "nan"
    assert codec.decode({"$int": "1208925819614629174706176"}) == 2**80
    assert codec.decode({"$bytes": [97]}) == b"a"


# ---------------------------------------------------------------------------
# comparison
# ---------------------------------------------------------------------------

def _opts(**kw):
    return compare.CompareOptions(**kw)


def test_numbers_match_by_value():
    assert compare.same(RawNumber("1"), RawNumber("1.0"), _opts())
    assert not compare.same(RawNumber("1"), RawNumber("2"), _opts())


def test_float_tolerance():
    a, b = RawNumber("0.30000000000000004"), RawNumber("0.3")
    assert not compare.same(a, b, _opts())
    assert compare.same(a, b, _opts(float_tolerance=1e-9))


def test_nan_and_negative_zero():
    assert compare.same({"$num": "NaN"}, {"$num": "NaN"}, _opts())
    assert compare.same({"$num": "-0"}, RawNumber("-0"), _opts())
    assert not compare.same({"$num": "-0"}, RawNumber("0"), _opts())


def test_key_order():
    a, b = {"x": 1, "y": 2}, {"y": 2, "x": 1}
    assert not compare.same(a, b, _opts())
    assert compare.same(a, b, _opts(ignore_key_order=True))


def test_error_class_must_match():
    expected = {"error": "boom", "error_type": "ValueError"}
    same_class = {"error": "other text", "error_type": "ValueError"}
    other = {"error": "boom", "error_type": "TypeError"}
    assert not compare.compare_call(expected, same_class, _opts())
    assert compare.compare_call(expected, other, _opts())


def test_error_text_under_messages():
    expected = {"error": "boom", "error_type": "ValueError"}
    actual = {"error": "bang", "error_type": "ValueError"}
    assert not compare.compare_call(expected, actual, _opts())
    assert compare.compare_call(expected, actual, _opts(messages=True))


def test_returned_where_recorded_threw():
    expected = {"error": "boom", "error_type": "ValueError"}
    diffs = compare.compare_call(expected, {"ok": 1}, _opts())
    assert diffs and diffs[0].kind == "answer"


def test_grouping_folds_indexes():
    d1 = compare.Diff("$.items[0]", "value", "1", "2", "number")
    d2 = compare.Diff("$.items[7]", "value", "1", "2", "number")
    assert compare.group_id(d1) == compare.group_id(d2)


# ---------------------------------------------------------------------------
# the generator
# ---------------------------------------------------------------------------

def _param(name, ty):
    return generate.Param(name, ty)


def test_generator_is_deterministic():
    params = [_param("text", "str"), _param("n", "int")]
    first = generate.cases_for("f", params, 20)
    again = generate.cases_for("f", params, 20)
    assert first == again
    other = generate.cases_for("g", params, 20)
    assert first != other


def test_generator_pairs_lengths_with_arrays():
    params = [_param("items", "const double *"), _param("n", "int")]
    for args in generate.cases_for("f", params, 20):
        assert isinstance(args[0], list)
        assert args[1] == len(args[0])


def test_generator_avoids_duplicates():
    params = [_param("x", "bool")]
    calls = generate.cases_for("f", params, 50)
    assert len(calls) == len({repr(c) for c in calls})


def test_perturb_changes_one_argument():
    args = ["abc", 1, True]
    out = generate.perturb(args, __import__("random").Random(0))
    assert len(out) == len(args)
    assert sum(1 for a, b in zip(args, out) if a != b) == 1


# ---------------------------------------------------------------------------
# analysis
# ---------------------------------------------------------------------------

def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def test_analyze_python(tmp_path):
    _write(tmp_path / "lib.py", '''
def add(a: int, b: int) -> int:
    return a + b

def _private():
    pass

class Box:
    def get(self):
        return 1
''')
    analysis = manifest.analyze(tmp_path)
    assert analysis.language == "python"
    unit = analysis.units[0]
    names = [e.name for e in unit.exports]
    assert "add" in names and "_private" not in names and "get" in names
    add = next(e for e in unit.exports if e.name == "add")
    assert [p.c_type for p in add.params] == ["long long", "long long"]
    assert add.c_return == "long long"


def test_analyze_c(tmp_path):
    _write(tmp_path / "strs.h", "int count(const char *text, int ch);\n")
    _write(tmp_path / "strs.c", '#include "strs.h"\nint count(const char *text, int ch) { return 0; }\n')
    analysis = manifest.analyze(tmp_path)
    assert analysis.language == "c"
    unit = next(u for u in analysis.units if u.path == "strs.c")
    export = next(e for e in unit.exports if e.name == "count")
    assert export.c_return == "int"
    assert [p.c_type for p in export.params] == ["const char *", "int"]


# ---------------------------------------------------------------------------
# the loop, end to end
# ---------------------------------------------------------------------------

ORIGINAL = '''\
def double_it(n: int) -> int:
    return n * 2

def greet(name: str) -> str:
    if not name:
        raise ValueError("name is empty")
    return "hi " + name
'''

PORT = r'''
#include <string.h>
#include "port.h"

long long double_it(CasCtx *ctx, long long n) {
    (void)ctx;
    return n * 2;
}

const char *greet(CasCtx *ctx, const char *name) {
    if (!name || !*name) {
        cas_throw(ctx, "ValueError", "name is empty");
        return NULL;
    }
    size_t len = strlen(name);
    char *out = cas_alloc(ctx, len + 4);
    memcpy(out, "hi ", 3);
    memcpy(out + 3, name, len + 1);
    return out;
}
'''


@pytest.fixture(scope="module")
def demo(tmp_path_factory):
    root = tmp_path_factory.mktemp("demo")
    _write(root / "small.py", ORIGINAL)
    analysis = manifest.analyze(root, "python")
    crate = bridge.make_crate(root, analysis.units[0])
    loaded = bridge.Manifest.load(crate)
    record.record(loaded, crate, count=10)
    stub = (crate / "port.c").read_text()
    return loaded, crate, stub


def test_bridge_writes_the_crate(demo):
    _, crate, _ = demo
    for name in ("canything.json", "port.h", "port.c", "harness.c", "cas.h", "cas.c",
                 "Makefile"):
        assert (crate / name).is_file(), name


def test_harness_builds(demo):
    from canything import harness

    _, crate, _ = demo
    assert harness.build(crate, quiet=True).is_file()


def test_diff_fails_on_stubs(demo):
    from canything import harness

    loaded, crate, stub = demo
    (crate / "port.c").write_text(stub)
    harness.build(crate, quiet=True)
    result = harness.diff(loaded, crate)
    assert result["failing"] > 0


def test_diff_passes_on_a_correct_port(demo):
    from canything import harness

    loaded, crate, _ = demo
    (crate / "port.c").write_text(PORT)
    harness.build(crate, quiet=True)
    result = harness.diff(loaded, crate)
    assert result["failing"] == 0, (crate / ".canything" / "last-diff.json").read_text()


def test_gate_passes_on_a_correct_port(demo):
    from canything import gate

    loaded, crate, _ = demo
    (crate / "port.c").write_text(PORT)
    assert gate.gate(loaded, crate, held_out=10)


def test_gate_catches_a_wrong_port(demo):
    from canything import gate

    loaded, crate, _ = demo
    (crate / "port.c").write_text(PORT.replace("return n * 2;", "return n + 2;"))
    assert not gate.gate(loaded, crate, held_out=10)


def test_recorded_cases_replay(demo):
    from canything import harness

    loaded, crate, _ = demo
    rows = record.read_cases(crate)
    assert rows
    answered = harness.replay(crate)
    assert len(answered) == len(rows)


# ---------------------------------------------------------------------------
# formal (Lean 4), skipped when testme or Lean is not available
# ---------------------------------------------------------------------------

def test_formal_proves_the_clamp_port(tmp_path):
    pytest.importorskip("testme")
    from canything import formal as formal_mod

    try:
        lean_dir = formal_mod.find_lean_dir()
        formal_mod.find_lake()
    except formal_mod.FormalError:
        pytest.skip("testme's Lean runtime or lake is not available")

    _write(tmp_path / "orig.py",
           "def clamp(value: int, low: int, high: int) -> int:\n"
           "    if value < low:\n        return low\n"
           "    if value > high:\n        return high\n"
           "    return value\n")
    analysis = manifest.analyze(tmp_path, "python")
    crate = bridge.make_crate(tmp_path, analysis.units[0])
    loaded = bridge.Manifest.load(crate)
    record.record(loaded, crate, count=10)
    (crate / "port.c").write_text(
        "long long clamp(CasCtx *ctx, long long value, long long low, long long high) {\n"
        "    (void)ctx;\n"
        "    if (value < low) return low;\n"
        "    if (value > high) return high;\n"
        "    return value;\n"
        "}\n")
    assert formal_mod.formal(loaded, crate, lean_dir=str(lean_dir)) is True


def test_formal_refuses_a_wrong_port(tmp_path):
    pytest.importorskip("testme")
    from canything import formal as formal_mod

    try:
        lean_dir = formal_mod.find_lean_dir()
        formal_mod.find_lake()
    except formal_mod.FormalError:
        pytest.skip("testme's Lean runtime or lake is not available")

    _write(tmp_path / "orig.py",
           "def clamp(value: int, low: int, high: int) -> int:\n"
           "    if value < low:\n        return low\n"
           "    if value > high:\n        return high\n"
           "    return value\n")
    analysis = manifest.analyze(tmp_path, "python")
    crate = bridge.make_crate(tmp_path, analysis.units[0])
    loaded = bridge.Manifest.load(crate)
    record.record(loaded, crate, count=10)
    (crate / "port.c").write_text(
        "long long clamp(CasCtx *ctx, long long value, long long low, long long high) {\n"
        "    (void)ctx;\n"
        "    return value;\n"
        "}\n")
    assert formal_mod.formal(loaded, crate, lean_dir=str(lean_dir)) is False
