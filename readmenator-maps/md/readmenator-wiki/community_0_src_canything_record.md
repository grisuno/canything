# src/canything: record

*Community 0 | 6 files | cohesion 0.73*

## Definition

This community groups 6 file(s) rooted at `src/canything` with dominant language py (cohesion 0.73). Central symbols: `Analysis`, `Check`, `Export`, `Manifest`, `Param`, `Recorder`, `Replayer`, `Unit`. Core file: `src/canything/record.py` (28 symbols). Documented purpose: A bridge: a C crate that loads the original's exports and holds the port.  ``bridge`` writes ``<root>/c/<unit>-c/`` with:  - ``canything.json``: the manifest (s.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/canything/bridge.py` | py | utility | 19 | yes |
| `src/canything/cworker.py` | py | utility | 5 | yes |
| `src/canything/gate.py` | py | utility | 13 | yes |
| `src/canything/harness.py` | py | utility | 20 | yes |
| `src/canything/manifest.py` | py | utility | 26 | yes |
| `src/canything/record.py` | py | utility | 28 | yes |

## Key Symbols

- `Manifest` (class, `src/canything/bridge.py:28`) `class Manifest`
- `load` (method, `src/canything/bridge.py:40`) `def load(cls, crate_dir)`
- `save` (method, `src/canything/bridge.py:51`) `def save(self, crate_dir)`
- `export_names` (method, `src/canything/bridge.py:72`) `def export_names(self)`
- `runtime_dir` (function, `src/canything/bridge.py:76`) `def runtime_dir()`
- `make_crate` (function, `src/canything/bridge.py:80`) `def make_crate(root, unit, out, name)`
- `_sanitize` (function, `src/canything/bridge.py:104`) `def _sanitize(text)`
- `c_ident` (function, `src/canything/bridge.py:114`) `def c_ident(name)`
- `_param_list` (function, `src/canything/bridge.py:124`) `def _param_list(export)`
- `render_header` (function, `src/canything/bridge.py:131`) `def render_header(manifest)`
- `_stub_body` (function, `src/canything/bridge.py:150`) `def _stub_body(export)`
- `_default_value` (function, `src/canything/bridge.py:163`) `def _default_value(c_type, origin)`
- `render_port_stubs` (function, `src/canything/bridge.py:175`) `def render_port_stubs(manifest)`
- `_conv_arg` (function, `src/canything/bridge.py:194`) `def _conv_arg(ctx, index, param, array_len)` - A C declaration and the expression that fills it from argument `index`.
- `_length_var` (function, `src/canything/bridge.py:242`) `def _length_var(params, index)` - When parameter `index` is a length paired with the array before it,
- `_answer` (function, `src/canything/bridge.py:256`) `def _answer(ctx, export)`
- `_declare_result` (function, `src/canything/bridge.py:274`) `def _declare_result(export)`
- `render_harness` (function, `src/canything/bridge.py:281`) `def render_harness(manifest)`
- `render_makefile` (function, `src/canything/bridge.py:338`) `def render_makefile(crate_name)`
- `main` (function, `src/canything/cworker.py:22`) `def main(argv)`
- `_pair` (function, `src/canything/cworker.py:69`) `def _pair(args, params)` - The same pairing the harness does: a pointer argument is a list, and a
- `_to_c` (function, `src/canything/cworker.py:91`) `def _to_c(ctypes, c_type, value, kept)` - A recorded argument as the C value the original's signature wants.
- `_element` (function, `src/canything/cworker.py:127`) `def _element(ctypes, base, value)`
- `decode_c_string` (function, `src/canything/cworker.py:142`) `def decode_c_string(data)` - Bytes as the C harness prints them: valid UTF-8 kept, one U+FFFD per
- `Check` (class, `src/canything/gate.py:30`) `class Check`
- `__init__` (method, `src/canything/gate.py:31`) `def __init__(self, name)`
- `fail` (method, `src/canything/gate.py:36`) `def fail(self, note)`
- `note` (method, `src/canything/gate.py:40`) `def note(self, text)`
- `gate` (function, `src/canything/gate.py:44`) `def gate(manifest, crate_dir, held_out, accept_known)`
- `_settings` (function, `src/canything/gate.py:92`) `def _settings(crate_dir)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 10
- Cross-boundary resolved imports (EXTRACTED): 6

## Connections

- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: src/canything/gate.py imports src/canything/casvals.py.
- [INFERRED] bridges community 0 <-> 2 (strength 0.7): Inferred cross-community bridge: src/canything/bridge.py reaches src/canything/cli.py in 3 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.6): Inferred cross-community bridge: src/canything/cli.py reaches src/canything/manifest.py in 4 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.6): Inferred cross-community bridge: src/canything/codec.py reaches src/canything/manifest.py in 4 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.6): Inferred cross-community bridge: src/canything/compare.py reaches src/canything/manifest.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: src/canything/manifest.py reaches tests/test_canything.py in 4 hops.
- [INFERRED] shares_context community 0 <-> 1 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (src/canything: record) and community 1 (example/c/textutil-py-c).
- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (src/canything: record) and community 3 (src/canything/runtime).
- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 0 (src/canything: record) and community 4 (orphans).

## Risks

- [taint high] `src/canything/harness.py` -> `src/canything/harness.py` via `subprocess` (0 hops)
- [taint high] `src/canything/harness.py` -> `src/canything/bridge.py` via `subprocess` (1 hops)
- [taint high] `src/canything/harness.py` -> `src/canything/casvals.py` via `subprocess` (1 hops)
- [taint high] `src/canything/harness.py` -> `src/canything/record.py` via `subprocess` (1 hops)
- [taint high] `src/canything/harness.py` -> `src/canything/manifest.py` via `subprocess` (2 hops)
- [taint high] `src/canything/harness.py` -> `src/canything/cworker.py` via `subprocess` (2 hops)
- [taint high] `src/canything/record.py` -> `src/canything/record.py` via `subprocess` (0 hops)
- [taint high] `src/canything/record.py` -> `src/canything/bridge.py` via `subprocess` (1 hops)
- [taint high] `src/canything/record.py` -> `src/canything/casvals.py` via `subprocess` (1 hops)
- [taint high] `src/canything/record.py` -> `src/canything/cworker.py` via `subprocess` (1 hops)
- [taint high] `src/canything/record.py` -> `src/canything/manifest.py` via `subprocess` (2 hops)
- [taint high] `src/canything/record.py` -> `src/canything/record.py` via `subprocess` (2 hops)
- [cycle] `src/canything/cworker.py` -> `src/canything/record.py` -> `src/canything/cworker.py`

## Open Questions

- Can the cycle `src/canything/cworker.py` -> `src/canything/record.py` be broken with an interface?
- Is the dangerous import `subprocess` in `src/canything/harness.py` still required, or can it be isolated?
- What would break if the most connected file in src/canything: record changed?
- Should src/canything: record be split, given cohesion 0.73?

## Sources

- `src/canything/bridge.py`
- `src/canything/cworker.py`
- `src/canything/gate.py`
- `src/canything/harness.py`
- `src/canything/manifest.py`
- `src/canything/record.py`
