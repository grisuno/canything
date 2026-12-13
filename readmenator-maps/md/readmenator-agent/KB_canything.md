# Subsystem: canything

## src/canything/__init__.py
- Doc: canything: port anything to C, one verified piece at a time.
- Layer: utility
- Language: py

## src/canything/bridge.py
- Doc: A bridge: a C crate that loads the original's exports and holds the port.
- Layer: utility
- Language: py
- Symbols:
  - `Manifest` (class, line 28) `class Manifest`
  - `runtime_dir` (function, line 76) `def runtime_dir()`
  - `make_crate` (function, line 80) `def make_crate(root, unit, out, name)`
  - `_sanitize` (function, line 104) `def _sanitize(text)`
  - `c_ident` (function, line 114) `def c_ident(name)`
  - `_param_list` (function, line 124) `def _param_list(export)`
  - `render_header` (function, line 131) `def render_header(manifest)`
  - `_stub_body` (function, line 150) `def _stub_body(export)`
  - `_default_value` (function, line 163) `def _default_value(c_type, origin)`
  - `render_port_stubs` (function, line 175) `def render_port_stubs(manifest)`
  - `_conv_arg` (function, line 194) `def _conv_arg(ctx, index, param, array_len)`
  - `_length_var` (function, line 242) `def _length_var(params, index)`
  - `_answer` (function, line 256) `def _answer(ctx, export)`
  - `_declare_result` (function, line 274) `def _declare_result(export)`
  - `render_harness` (function, line 281) `def render_harness(manifest)`
  - `render_makefile` (function, line 338) `def render_makefile(crate_name)`
  - `load` (method, line 40) `def load(cls, crate_dir)`
  - `save` (method, line 51) `def save(self, crate_dir)`
  - `export_names` (method, line 72) `def export_names(self)`
- Depends on: `src/canything/manifest.py`
- Imported by: `src/canything/cworker.py`, `src/canything/gate.py`, `src/canything/harness.py`, `src/canything/record.py`

## src/canything/casvals.py
- Doc: A faithful value for a recording: JSON plus the markers it cannot hold.
- Layer: utility
- Language: py
- Symbols:
  - `RawNumber` (class, line 20) `class RawNumber`
  - `JsonObject` (class, line 47) `class JsonObject(dict)`
  - `loads` (function, line 52) `def loads(text)`
  - `dumps` (function, line 57) `def dumps(value)`
  - `_write` (function, line 61) `def _write(value)`
  - `_float` (function, line 84) `def _float(value)`
  - `plain` (function, line 95) `def plain(value)`
  - `__init__` (method, line 25) `def __init__(self, text)`
  - `value` (method, line 29) `def value(self)`
  - `__eq__` (method, line 38) `def __eq__(self, other)`
  - `__repr__` (method, line 43) `def __repr__(self)`
- Imported by: `src/canything/cli.py`, `src/canything/codec.py`, `src/canything/compare.py`, `src/canything/gate.py`, `src/canything/harness.py`, `src/canything/record.py`, `tests/test_canything.py`

## src/canything/cli.py
- Doc: The command line: the same steps as rust-anything, aimed at C.  canything analyze <repo>...
- Layer: utility
- Language: py
- Symbols:
  - `main` (function, line 28) `def main(argv)`
  - `_parser` (function, line 42) `def _parser()`
  - `_crate_dir` (function, line 132) `def _crate_dir(arg)`
  - `_root` (function, line 140) `def _root(arg)`
  - `_analyze` (function, line 147) `def _analyze(args)`
  - `_analyze_markdown` (function, line 157) `def _analyze_markdown(analysis)`
  - `_analyze_json` (function, line 188) `def _analyze_json(analysis)`
  - `_bridge` (function, line 207) `def _bridge(args)`
  - `_record` (function, line 221) `def _record(args)`
  - `_build` (function, line 235) `def _build(args)`
  - `_diff` (function, line 242) `def _diff(args)`
  - `_gate` (function, line 254) `def _gate(args)`
  - `_fuzz` (function, line 262) `def _fuzz(args)`
  - `_bench` (function, line 299) `def _bench(args)`
  - `_cases` (function, line 306) `def _cases(args)`
  - `_stats` (function, line 332) `def _stats(rows)`
- Depends on: `src/canything/casvals.py`

## src/canything/codec.py
- Doc: Encoding values into a recording and back.
- Layer: utility
- Language: py
- Symbols:
  - `encode` (function, line 16) `def encode(value)`
  - `decode` (function, line 44) `def decode(value)`
  - `call_line` (function, line 70) `def call_line(case)`
- Depends on: `src/canything/casvals.py`

## src/canything/compare.py
- Doc: Comparing a recorded answer with what the port answered.
- Layer: utility
- Language: py
- Symbols:
  - `CompareOptions` (class, line 27) `class CompareOptions`
  - `Diff` (class, line 35) `class Diff`
  - `show` (function, line 46) `def show(value, limit)`
  - `_number` (function, line 53) `def _number(value)`
  - `_same_number` (function, line 61) `def _same_number(a, b, tolerance)`
  - `_is_undefined` (function, line 77) `def _is_undefined(value)`
  - `compare_values` (function, line 81) `def compare_values(expected, actual, path, diffs, opts)`
  - `_quote` (function, line 194) `def _quote(text)`
  - `_key` (function, line 198) `def _key(path, key)`
  - `_string_cause` (function, line 203) `def _string_cause(expected, actual)`
  - `compare_call` (function, line 215) `def compare_call(expected, actual, opts)`
  - `Group` (class, line 254) `class Group`
  - `group_id` (function, line 270) `def group_id(diff)`
  - `group` (function, line 287) `def group(diffs)`
  - `same` (function, line 300) `def same(expected, actual, opts)`
  - `record_key` (function, line 306) `def record_key(case)`
  - `plain_answer` (function, line 312) `def plain_answer(case)`
  - `line` (method, line 42) `def line(self)`
- Depends on: `src/canything/casvals.py`

## src/canything/cworker.py
- Doc: The C worker: runs one original C call in a subprocess and prints its answer.
- Layer: utility
- Language: py
- Symbols:
  - `main` (function, line 22) `def main(argv)`
  - `_pair` (function, line 69) `def _pair(args, params)`
  - `_to_c` (function, line 91) `def _to_c(ctypes, c_type, value, kept)`
  - `_element` (function, line 127) `def _element(ctypes, base, value)`
  - `decode_c_string` (function, line 142) `def decode_c_string(data)`
- Depends on: `src/canything/bridge.py`, `src/canything/record.py`
- Imported by: `src/canything/record.py`

## src/canything/gate.py
- Doc: `gate`: the checks a port must clear before it counts as done.  gate runs, in order: the build...
- Layer: utility
- Language: py
- Symbols:
  - `Check` (class, line 30) `class Check`
  - `gate` (function, line 44) `def gate(manifest, crate_dir, held_out, accept_known)`
  - `_settings` (function, line 92) `def _settings(crate_dir)`
  - `_check_recording` (function, line 102) `def _check_recording(manifest, crate_dir)`
  - `_held_out` (function, line 131) `def _held_out(manifest, crate_dir, count, check, settings)`
  - `_plain` (function, line 192) `def _plain(value)`
  - `_check_source` (function, line 204) `def _check_source(crate_dir, check, accept_known, result)`
  - `_check_size` (function, line 230) `def _check_size(manifest, crate_dir, check, settings)`
  - `_finish` (function, line 247) `def _finish(checks, crate_dir)`
  - `_now` (function, line 265) `def _now()`
  - `__init__` (method, line 31) `def __init__(self, name)`
  - `fail` (method, line 36) `def fail(self, note)`
  - `note` (method, line 40) `def note(self, text)`
- Depends on: `src/canything/bridge.py`, `src/canything/casvals.py`, `src/canything/record.py`

## src/canything/generate.py
- Doc: Choosing inputs: the edge cases and traps a recording runs each function on.
- Layer: utility
- Language: py
- Symbols:
  - `Param` (class, line 56) `class Param`
  - `split_type` (function, line 69) `def split_type(text)`
  - `base_of` (function, line 90) `def base_of(text)`
  - `kind_of` (function, line 99) `def kind_of(text)`
  - `generate` (function, line 137) `def generate(param_type, rng, traps)`
  - `wrong_shape` (function, line 175) `def wrong_shape(rng)`
  - `cases_for` (function, line 179) `def cases_for(name, params, count, seed_extra)`
  - `pair_lengths` (function, line 208) `def pair_lengths(args, params)`
  - `traps_for` (function, line 227) `def traps_for(param_type)`
  - `traps_of` (function, line 231) `def traps_of(param_type)`
  - `perturb` (function, line 242) `def perturb(args, rng)`
  - `__init__` (method, line 59) `def __init__(self, name, ts_type)`
  - `from_manifest` (method, line 64) `def from_manifest(cls, param)`

## src/canything/harness.py
- Doc: Building and replaying the harness: `build`, `diff`, `bench`.
- Layer: utility
- Language: py
- Symbols:
  - `build` (function, line 25) `def build(crate_dir, quiet)`
  - `Replayer` (class, line 43) `class Replayer`
  - `replay` (function, line 129) `def replay(crate_dir, cases)`
  - `diff` (function, line 145) `def diff(manifest, crate_dir, ignore_key_order, messages, float_tolerance, all_mismatches, group, show)`
  - `_diff_json` (function, line 193) `def _diff_json(d)`
  - `_json` (function, line 198) `def _json(value)`
  - `_group_entries` (function, line 214) `def _group_entries(mismatches)`
  - `_print_diff` (function, line 232) `def _print_diff(result, mismatches, all_mismatches, group, show)`
  - `known_failures` (function, line 266) `def known_failures(crate_dir)`
  - `bench` (function, line 285) `def bench(manifest, crate_dir, min_ms)`
  - `_replay_all` (function, line 322) `def _replay_all(crate_dir, calls)`
  - `_time_calls` (function, line 331) `def _time_calls(run, min_ms)`
  - `__init__` (method, line 44) `def __init__(self, binary, cwd, timeout)`
  - `_limit` (method, line 52) `def _limit(self)`
  - `start` (method, line 69) `def start(self)`
  - `_read_line` (method, line 75) `def _read_line(self)`
  - `replays` (method, line 86) `def replays(self, case)`
  - `close` (method, line 116) `def close(self)`
  - `plain` (function, line 202) `def plain(v)`
  - `apply` (function, line 61) `def apply()`
- Depends on: `src/canything/bridge.py`, `src/canything/casvals.py`, `src/canything/record.py`

## src/canything/manifest.py
- Doc: What a repo holds and what to port first: units, exports, C signatures.
- Layer: utility
- Language: py
- Symbols:
  - `Param` (class, line 36) `class Param`
  - `Export` (class, line 47) `class Export`
  - `Unit` (class, line 68) `class Unit`
  - `Analysis` (class, line 82) `class Analysis`
  - `_prune` (function, line 99) `def _prune(dirpath, dirnames)`
  - `detect_language` (function, line 111) `def detect_language(root)`
  - `analyze` (function, line 125) `def analyze(root, language)`
  - `_read` (function, line 155) `def _read(path)`
  - `c_type_for` (function, line 186) `def c_type_for(ts_type)`
  - `is_native_c_type` (function, line 219) `def is_native_c_type(c_type)`
  - `_annotation` (function, line 232) `def _annotation(node)`
  - `_py_params` (function, line 255) `def _py_params(fn)`
  - `_is_public` (function, line 276) `def _is_public(name)`
  - `_python_unit` (function, line 280) `def _python_unit(rel, text)`
  - `_strip_c_comments` (function, line 332) `def _strip_c_comments(text)`
  - `_c_params` (function, line 337) `def _c_params(text)`
  - `_canonical_c` (function, line 364) `def _canonical_c(text)`
  - `pointee_of` (function, line 373) `def pointee_of(c_type)`
  - `_c_unit` (function, line 383) `def _c_unit(rel, text)`
  - `_go_unit` (function, line 414) `def _go_unit(rel, text)`
  - `_ts_params` (function, line 454) `def _ts_params(text)`
  - `_ts_unit` (function, line 482) `def _ts_unit(rel, text)`
  - `to_json` (method, line 42) `def to_json(self)`
  - `to_json` (method, line 56) `def to_json(self)`
  - `score` (method, line 77) `def score(self)`
  - `unit_by_id` (method, line 88) `def unit_by_id(self, unit_id)`
- Imported by: `src/canything/bridge.py`

## src/canything/record.py
- Doc: Recording what the original does.
- Layer: utility
- Language: py
- Symbols:
  - `Recorder` (class, line 32) `class Recorder`
  - `_Worker` (class, line 113) `class _Worker`
  - `_package_root` (function, line 171) `def _package_root()`
  - `_import_file` (function, line 175) `def _import_file(path)`
  - `_load_c_library` (function, line 192) `def _load_c_library(manifest, crate_dir)`
  - `_CInProcess` (class, line 216) `class _CInProcess`
  - `_ctype_of` (function, line 248) `def _ctype_of(ctypes, c_type)`
  - `record` (function, line 277) `def record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)`
  - `_unrecordable` (function, line 343) `def _unrecordable(case)`
  - `_from_tests` (function, line 353) `def _from_tests(manifest, command)`
  - `_write_cases` (function, line 416) `def _write_cases(crate_dir, rows)`
  - `_saved_invocation` (function, line 425) `def _saved_invocation(crate_dir)`
  - `_runtime_identity` (function, line 435) `def _runtime_identity(manifest)`
  - `_now` (function, line 445) `def _now()`
  - `read_cases` (function, line 451) `def read_cases(crate_dir)`
  - `__init__` (method, line 35) `def __init__(self, manifest, crate_dir)`
  - `load` (method, line 44) `def load(self)`
  - `load_in_process` (method, line 55) `def load_in_process(self)`
  - `close` (method, line 66) `def close(self)`
  - `call` (method, line 72) `def call(self, name, args, kwargs)`
  - `__init__` (method, line 116) `def __init__(self, path, crate)`
  - `start` (method, line 121) `def start(self)`
  - `call` (method, line 134) `def call(self, case)`
  - `close` (method, line 157) `def close(self)`
  - `__init__` (method, line 219) `def __init__(self, manifest, crate_dir)`
  - `load` (method, line 225) `def load(self)`
  - `call` (method, line 231) `def call(self, name, args)`
  - `profile` (function, line 370) `def profile(frame, event, arg)`
- Depends on: `src/canything/bridge.py`, `src/canything/casvals.py`, `src/canything/cworker.py`
- Imported by: `src/canything/cworker.py`, `src/canything/gate.py`, `src/canything/harness.py`

## src/canything/selftest.py
- Doc: `selftest`: checks the checking.
- Layer: utility
- Language: py
- Symbols:
  - `selftest` (function, line 89) `def selftest(verbose)`

## src/canything/values.py
- Doc: Marker helpers for values JSON cannot hold.
- Layer: utility
- Language: py
- Symbols:
  - `is_marker` (function, line 36) `def is_marker(value)`
  - `undefined` (function, line 45) `def undefined()`
  - `number` (function, line 49) `def number(text)`
  - `kind` (function, line 53) `def kind(value)`

## src/canything/worker.py
- Doc: The worker: runs one original call in a subprocess and prints its answer.
- Layer: utility
- Language: py
- Symbols:
  - `_limit_resources` (function, line 23) `def _limit_resources()`
  - `main` (function, line 39) `def main(argv)`
