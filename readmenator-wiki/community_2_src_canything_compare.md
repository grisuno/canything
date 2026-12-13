# src/canything: compare

*Community 2 | 5 files | cohesion 0.57*

## Definition

This community groups 5 file(s) rooted at `src/canything` with dominant language py (cohesion 0.57). Central symbols: `CompareOptions`, `Diff`, `Group`, `JsonObject`, `RawNumber`, `__eq__`, `__init__`, `__repr__`. Core file: `tests/test_canything.py` (29 symbols). Documented purpose: A faithful value for a recording: JSON plus the markers it cannot hold.  Python's ``json`` loses things a recording must keep: ``-0.0`` prints as ``-0.0`` but r.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/canything/casvals.py` | py | utility | 11 | yes |
| `src/canything/cli.py` | py | utility | 16 | yes |
| `src/canything/codec.py` | py | utility | 3 | yes |
| `src/canything/compare.py` | py | utility | 18 | yes |
| `tests/test_canything.py` | py | testing | 29 | yes |

## Key Symbols

- `RawNumber` (class, `src/canything/casvals.py:20`) `class RawNumber` - A JSON number kept as written (``1e400``, ``-0``, ``12345678901234567890``).
- `__init__` (method, `src/canything/casvals.py:25`) `def __init__(self, text)`
- `value` (method, `src/canything/casvals.py:29`) `def value(self)`
- `__eq__` (method, `src/canything/casvals.py:38`) `def __eq__(self, other)`
- `__repr__` (method, `src/canything/casvals.py:43`) `def __repr__(self)`
- `JsonObject` (class, `src/canything/casvals.py:47`) `class JsonObject(dict)` - An object that remembers its keys' order (dict already does) and whether
- `loads` (function, `src/canything/casvals.py:52`) `def loads(text)`
- `dumps` (function, `src/canything/casvals.py:57`) `def dumps(value)`
- `_write` (function, `src/canything/casvals.py:61`) `def _write(value)`
- `_float` (function, `src/canything/casvals.py:84`) `def _float(value)`
- `plain` (function, `src/canything/casvals.py:95`) `def plain(value)` - The value as ordinary Python (RawNumber becomes int or float).
- `main` (function, `src/canything/cli.py:28`) `def main(argv)`
- `_parser` (function, `src/canything/cli.py:42`) `def _parser()`
- `_crate_dir` (function, `src/canything/cli.py:132`) `def _crate_dir(arg)`
- `_root` (function, `src/canything/cli.py:140`) `def _root(arg)`
- `_analyze` (function, `src/canything/cli.py:147`) `def _analyze(args)`
- `_analyze_markdown` (function, `src/canything/cli.py:157`) `def _analyze_markdown(analysis)`
- `_analyze_json` (function, `src/canything/cli.py:188`) `def _analyze_json(analysis)`
- `_bridge` (function, `src/canything/cli.py:207`) `def _bridge(args)`
- `_record` (function, `src/canything/cli.py:221`) `def _record(args)`
- `_build` (function, `src/canything/cli.py:235`) `def _build(args)`
- `_diff` (function, `src/canything/cli.py:242`) `def _diff(args)`
- `_gate` (function, `src/canything/cli.py:254`) `def _gate(args)`
- `_fuzz` (function, `src/canything/cli.py:262`) `def _fuzz(args)`
- `_bench` (function, `src/canything/cli.py:299`) `def _bench(args)`
- `_cases` (function, `src/canything/cli.py:306`) `def _cases(args)`
- `_stats` (function, `src/canything/cli.py:332`) `def _stats(rows)`
- `encode` (function, `src/canything/codec.py:16`) `def encode(value)` - A Python value as a recording holds it.
- `decode` (function, `src/canything/codec.py:44`) `def decode(value)` - A recorded argument back to the Python value a call receives.
- `call_line` (function, `src/canything/codec.py:70`) `def call_line(case)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 5
- Cross-boundary resolved imports (EXTRACTED): 6

## Connections

- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: src/canything/gate.py imports src/canything/casvals.py.
- [INFERRED] bridges community 0 <-> 2 (strength 0.7): Inferred cross-community bridge: src/canything/bridge.py reaches src/canything/cli.py in 3 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.6): Inferred cross-community bridge: src/canything/cli.py reaches src/canything/manifest.py in 4 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.6): Inferred cross-community bridge: src/canything/codec.py reaches src/canything/manifest.py in 4 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.6): Inferred cross-community bridge: src/canything/compare.py reaches src/canything/manifest.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: src/canything/manifest.py reaches tests/test_canything.py in 4 hops.
- [INFERRED] shares_context community 1 <-> 2 (strength 0.5): Inferred shared context (layer utility) with no import path between community 1 (example/c/textutil-py-c) and community 2 (src/canything: compare).
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (layer utility) with no import path between community 2 (src/canything: compare) and community 3 (src/canything/runtime).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 2 (src/canything: compare) and community 4 (orphans).

## Risks

- [taint high] `src/canything/harness.py` -> `src/canything/casvals.py` via `subprocess` (1 hops)
- [taint high] `src/canything/record.py` -> `src/canything/casvals.py` via `subprocess` (1 hops)

## Open Questions

- What would break if the most connected file in src/canything: compare changed?
- Should src/canything: compare be split, given cohesion 0.57?

## Sources

- `src/canything/casvals.py`
- `src/canything/cli.py`
- `src/canything/codec.py`
- `src/canything/compare.py`
- `tests/test_canything.py`
