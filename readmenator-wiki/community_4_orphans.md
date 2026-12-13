# orphans

*Community 4 | 7 files | cohesion 0.00*

## Definition

This community groups 7 file(s) rooted at `src/canything` with dominant language py (cohesion 0.00). Central symbols: `Param`, `__init__`, `_limit_resources`, `base_of`, `cases_for`, `clamp`, `from_manifest`, `generate`. Core file: `src/canything/generate.py` (13 symbols). Documented purpose: A small original to port to C, used by the README walkthrough..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `example/textutil.py` | py | utility | 3 | yes |
| `install.sh` | sh | utility | 0 | no |
| `src/canything/__init__.py` | py | utility | 0 | yes |
| `src/canything/generate.py` | py | utility | 13 | yes |
| `src/canything/selftest.py` | py | utility | 1 | yes |
| `src/canything/values.py` | py | utility | 4 | yes |
| `src/canything/worker.py` | py | utility | 2 | yes |

## Key Symbols

- `has_at` (function, `example/textutil.py:4`) `def has_at(text)` - True when text contains an @.
- `clamp` (function, `example/textutil.py:9`) `def clamp(value, low, high)` - value kept between low and high.
- `initials` (function, `example/textutil.py:18`) `def initials(name)` - The first character of each word: "ada lovelace" -> "al".
- `Param` (class, `src/canything/generate.py:56`) `class Param` - A parameter as the generator reads it: a name and its source type.
- `__init__` (method, `src/canything/generate.py:59`) `def __init__(self, name, ts_type)`
- `from_manifest` (method, `src/canything/generate.py:64`) `def from_manifest(cls, param)`
- `split_type` (function, `src/canything/generate.py:69`) `def split_type(text)` - Splits a union type at its top-level ``\|`` or ``,``.
- `base_of` (function, `src/canything/generate.py:90`) `def base_of(text)`
- `kind_of` (function, `src/canything/generate.py:99`) `def kind_of(text)`
- `generate` (function, `src/canything/generate.py:137`) `def generate(param_type, rng, traps)` - One value of the declared type.
- `wrong_shape` (function, `src/canything/generate.py:175`) `def wrong_shape(rng)`
- `cases_for` (function, `src/canything/generate.py:179`) `def cases_for(name, params, count, seed_extra)` - `count` calls for one function: generated calls, then traps.
- `pair_lengths` (function, `src/canything/generate.py:208`) `def pair_lengths(args, params)` - A length parameter (`n`, `len`, `count`) takes the length of the array
- `traps_for` (function, `src/canything/generate.py:227`) `def traps_for(param_type)`
- `traps_of` (function, `src/canything/generate.py:231`) `def traps_of(param_type)`
- `perturb` (function, `src/canything/generate.py:242`) `def perturb(args, rng)` - A recorded call with one argument changed (for gate's held-out step).
- `selftest` (function, `src/canything/selftest.py:89`) `def selftest(verbose)`
- `is_marker` (function, `src/canything/values.py:36`) `def is_marker(value)` - True when value is a one-key object naming a known marker.
- `undefined` (function, `src/canything/values.py:45`) `def undefined()`
- `number` (function, `src/canything/values.py:49`) `def number(text)`
- `kind` (function, `src/canything/values.py:53`) `def kind(value)` - A short name for the kind of a decoded value: the marker's name, or JSON's.
- `_limit_resources` (function, `src/canything/worker.py:23`) `def _limit_resources()` - Caps one call's memory and CPU so a runaway input fails instead of
- `main` (function, `src/canything/worker.py:39`) `def main(argv)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 0 (src/canything: record) and community 4 (orphans).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 1 (example/c/textutil-py-c) and community 4 (orphans).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 2 (src/canything: compare) and community 4 (orphans).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 3 (src/canything/runtime) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 1 file(s) lack file-level docs (e.g. `install.sh`)? What purpose do they serve?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `example/textutil.py`
- `install.sh`
- `src/canything/__init__.py`
- `src/canything/generate.py`
- `src/canything/selftest.py`
- `src/canything/values.py`
- `src/canything/worker.py`
