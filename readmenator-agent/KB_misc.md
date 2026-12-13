# Subsystem: misc

## example/textutil.py
- Doc: A small original to port to C, used by the README walkthrough.
- Layer: utility
- Language: py
- Symbols:
  - `has_at` (function, line 4) `def has_at(text)`
  - `clamp` (function, line 9) `def clamp(value, low, high)`
  - `initials` (function, line 18) `def initials(name)`

## install.sh
- Layer: utility
- Language: sh

## tests/test_canything.py
- Doc: Tests for canything: the codec, the comparison, the generator and the loop.
- Layer: testing
- Language: py
- Symbols:
  - `test_raw_numbers_round_trip` (function, line 25) `def test_raw_numbers_round_trip()`
  - `test_raw_number_keeps_what_python_loses` (function, line 30) `def test_raw_number_keeps_what_python_loses()`
  - `test_encode_markers` (function, line 36) `def test_encode_markers()`
  - `test_decode_markers` (function, line 44) `def test_decode_markers()`
  - `_opts` (function, line 55) `def _opts()`
  - `test_numbers_match_by_value` (function, line 59) `def test_numbers_match_by_value()`
  - `test_float_tolerance` (function, line 64) `def test_float_tolerance()`
  - `test_nan_and_negative_zero` (function, line 70) `def test_nan_and_negative_zero()`
  - `test_key_order` (function, line 76) `def test_key_order()`
  - `test_error_class_must_match` (function, line 82) `def test_error_class_must_match()`
  - `test_error_text_under_messages` (function, line 90) `def test_error_text_under_messages()`
  - `test_returned_where_recorded_threw` (function, line 97) `def test_returned_where_recorded_threw()`
  - `test_grouping_folds_indexes` (function, line 103) `def test_grouping_folds_indexes()`
  - `_param` (function, line 113) `def _param(name, ty)`
  - `test_generator_is_deterministic` (function, line 117) `def test_generator_is_deterministic()`
  - `test_generator_pairs_lengths_with_arrays` (function, line 126) `def test_generator_pairs_lengths_with_arrays()`
  - `test_generator_avoids_duplicates` (function, line 133) `def test_generator_avoids_duplicates()`
  - `test_perturb_changes_one_argument` (function, line 139) `def test_perturb_changes_one_argument()`
  - `_write` (function, line 150) `def _write(path, text)`
  - `test_analyze_python` (function, line 156) `def test_analyze_python(tmp_path)`
  - `test_analyze_c` (function, line 178) `def test_analyze_c(tmp_path)`
  - `demo` (function, line 227) `def demo(tmp_path_factory)`
  - `test_bridge_writes_the_crate` (function, line 238) `def test_bridge_writes_the_crate(demo)`
  - `test_harness_builds` (function, line 245) `def test_harness_builds(demo)`
  - `test_diff_fails_on_stubs` (function, line 252) `def test_diff_fails_on_stubs(demo)`
  - `test_diff_passes_on_a_correct_port` (function, line 262) `def test_diff_passes_on_a_correct_port(demo)`
  - `test_gate_passes_on_a_correct_port` (function, line 272) `def test_gate_passes_on_a_correct_port(demo)`
  - `test_gate_catches_a_wrong_port` (function, line 280) `def test_gate_catches_a_wrong_port(demo)`
  - `test_recorded_cases_replay` (function, line 288) `def test_recorded_cases_replay(demo)`
- Depends on: `src/canything/casvals.py`
