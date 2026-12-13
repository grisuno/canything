# Documentation Coverage

Overall: **37.5%** (107 of 285 public modules, types, and callables). Data members are excluded from the ratio.

[Back to index](index.md)

## By kind

| Kind | Documented | Total | Coverage |
|---|---|---|---|
| class | 4 | 14 | 28.6% |
| classmethod | 0 | 2 | 0.0% |
| constructor | 0 | 5 | 0.0% |
| function | 78 | 203 | 38.4% |
| macro | 2 | 6 | 33.3% |
| method | 2 | 16 | 12.5% |
| module | 19 | 24 | 79.2% |
| property | 0 | 1 | 0.0% |
| struct | 0 | 10 | 0.0% |
| type_alias | 2 | 4 | 50.0% |

## By module (lowest first)

| Module | Documented | Total | Coverage |
|---|---|---|---|
| [`install.sh`](modules/install.sh.md) | 0 | 1 | 0.0% |
| [`src.canything.bridge`](modules/src.canything.bridge.py.md) | 1 | 12 | 8.3% |
| [`src.canything.gate`](modules/src.canything.gate.py.md) | 1 | 6 | 16.7% |
| [`src.canything.manifest`](modules/src.canything.manifest.py.md) | 3 | 14 | 21.4% |
| [`src.canything.harness`](modules/src.canything.harness.py.md) | 3 | 11 | 27.3% |
| [`src.canything.compare`](modules/src.canything.compare.py.md) | 4 | 13 | 30.8% |
| [`example/c/textutil-py-c/cas.c`](modules/example.c.textutil-py-c.cas.c.md) | 14 | 43 | 32.6% |
| [`src/canything/runtime/cas.c`](modules/src.canything.runtime.cas.c.md) | 14 | 43 | 32.6% |
| [`src.canything.record`](modules/src.canything.record.py.md) | 3 | 9 | 33.3% |
| [`example/c/textutil-py-c/cas.h`](modules/example.c.textutil-py-c.cas.h.md) | 14 | 39 | 35.9% |
| [`src/canything/runtime/cas.h`](modules/src.canything.runtime.cas.h.md) | 14 | 39 | 35.9% |
| [`example/c/textutil-py-c/harness.c`](modules/example.c.textutil-py-c.harness.c.md) | 1 | 2 | 50.0% |
| [`src.canything.casvals`](modules/src.canything.casvals.py.md) | 4 | 8 | 50.0% |
| [`src.canything.cli`](modules/src.canything.cli.py.md) | 1 | 2 | 50.0% |
| [`src.canything.generate`](modules/src.canything.generate.py.md) | 7 | 14 | 50.0% |
| [`src.canything.selftest`](modules/src.canything.selftest.py.md) | 1 | 2 | 50.0% |
| [`src.canything.worker`](modules/src.canything.worker.py.md) | 1 | 2 | 50.0% |
| [`src.canything.values`](modules/src.canything.values.py.md) | 3 | 5 | 60.0% |
| [`src.canything.cworker`](modules/src.canything.cworker.py.md) | 2 | 3 | 66.7% |
| [`src.canything.codec`](modules/src.canything.codec.py.md) | 3 | 4 | 75.0% |
| [`example/c/textutil-py-c/port.c`](modules/example.c.textutil-py-c.port.c.md) | 4 | 4 | 100.0% |
| [`example/c/textutil-py-c/port.h`](modules/example.c.textutil-py-c.port.h.md) | 4 | 4 | 100.0% |
| [`example.textutil`](modules/example.textutil.py.md) | 4 | 4 | 100.0% |
| [`src.canything`](modules/src.canything.__init__.py.md) | 1 | 1 | 100.0% |

## Warnings

DOC001 undocumented public item, DOC002 parameter not documented, DOC003 documented parameter missing from the signature (stale doc), DOC004 return value not documented, DOC005 raised exception not documented.

DOC001: 175

- DOC001 `example/c/textutil-py-c/cas.c:1` module example/c/textutil-py-c/cas.c is not documented
- DOC001 `example/c/textutil-py-c/cas.c:17` struct Buf is not documented
- DOC001 `example/c/textutil-py-c/cas.c:84` macro CAS_GUARD_BYTE is not documented
- DOC001 `example/c/textutil-py-c/cas.c:86` struct ArenaEntry is not documented
- DOC001 `example/c/textutil-py-c/cas.c:92` struct CasCtx is not documented
- DOC001 `example/c/textutil-py-c/cas.c:128` function cas_ctx_new is not documented
- DOC001 `example/c/textutil-py-c/cas.c:137` function cas_ctx_user is not documented
- DOC001 `example/c/textutil-py-c/cas.c:155` function cas_dupn is not documented
- DOC001 `example/c/textutil-py-c/cas.c:178` macro CAS_MAX_DEPTH is not documented
- DOC001 `example/c/textutil-py-c/cas.c:180` struct Parser is not documented
- DOC001 `example/c/textutil-py-c/cas.c:528` function cas_json_free is not documented
- DOC001 `example/c/textutil-py-c/cas.c:684` function cas_json_write_to is not documented
- DOC001 `example/c/textutil-py-c/cas.c:723` function cas_argc is not documented
- DOC001 `example/c/textutil-py-c/cas.c:732` function cas_arg_is_undefined is not documented
- DOC001 `example/c/textutil-py-c/cas.c:740` function cas_str is not documented
- DOC001 `example/c/textutil-py-c/cas.c:754` function cas_int is not documented
- DOC001 `example/c/textutil-py-c/cas.c:785` function cas_double is not documented
- DOC001 `example/c/textutil-py-c/cas.c:803` function cas_bool is not documented
- DOC001 `example/c/textutil-py-c/cas.c:848` function cas_str_array is not documented
- DOC001 `example/c/textutil-py-c/cas.c:865` function cas_int_array is not documented
- DOC001 `example/c/textutil-py-c/cas.c:881` function cas_double_array is not documented
- DOC001 `example/c/textutil-py-c/cas.c:896` function cas_nan is not documented
- DOC001 `example/c/textutil-py-c/cas.c:897` function cas_infinity is not documented
- DOC001 `example/c/textutil-py-c/cas.c:908` function cas_return_str is not documented
- DOC001 `example/c/textutil-py-c/cas.c:919` function cas_return_int is not documented
- DOC001 `example/c/textutil-py-c/cas.c:926` function cas_return_double is not documented
- DOC001 `example/c/textutil-py-c/cas.c:933` function cas_return_bool is not documented
- DOC001 `example/c/textutil-py-c/cas.c:937` function cas_return_null is not documented
- DOC001 `example/c/textutil-py-c/cas.c:948` function cas_panic is not documented
- DOC001 `example/c/textutil-py-c/cas.h:1` module example/c/textutil-py-c/cas.h is not documented
- DOC001 `example/c/textutil-py-c/cas.h:32` function cas_ctx_new is not documented
- DOC001 `example/c/textutil-py-c/cas.h:33` function cas_ctx_user is not documented
- DOC001 `example/c/textutil-py-c/cas.h:40` function cas_argc is not documented
- DOC001 `example/c/textutil-py-c/cas.h:45` function cas_arg_is_undefined is not documented
- DOC001 `example/c/textutil-py-c/cas.h:46` function cas_str is not documented
- DOC001 `example/c/textutil-py-c/cas.h:47` function cas_int is not documented
- DOC001 `example/c/textutil-py-c/cas.h:48` function cas_double is not documented
- DOC001 `example/c/textutil-py-c/cas.h:49` function cas_bool is not documented
- DOC001 `example/c/textutil-py-c/cas.h:53` function cas_str_array is not documented
- DOC001 `example/c/textutil-py-c/cas.h:54` function cas_int_array is not documented
- DOC001 `example/c/textutil-py-c/cas.h:55` function cas_double_array is not documented
- DOC001 `example/c/textutil-py-c/cas.h:64` function cas_return_str is not documented
- DOC001 `example/c/textutil-py-c/cas.h:65` function cas_return_int is not documented
- DOC001 `example/c/textutil-py-c/cas.h:66` function cas_return_double is not documented
- DOC001 `example/c/textutil-py-c/cas.h:67` function cas_return_bool is not documented
- DOC001 `example/c/textutil-py-c/cas.h:68` function cas_return_null is not documented
- DOC001 `example/c/textutil-py-c/cas.h:71` function cas_panic is not documented
- DOC001 `example/c/textutil-py-c/cas.h:79` function cas_dupn is not documented
- DOC001 `example/c/textutil-py-c/cas.h:80` function cas_nan is not documented
- DOC001 `example/c/textutil-py-c/cas.h:81` function cas_infinity is not documented
- DOC001 `example/c/textutil-py-c/cas.h:86` type_alias CasValue is not documented
- DOC001 `example/c/textutil-py-c/cas.h:88` struct CasValue is not documented
- DOC001 `example/c/textutil-py-c/cas.h:103` function cas_json_free is not documented
- DOC001 `example/c/textutil-py-c/cas.h:108` function cas_json_write_to is not documented
- DOC001 `example/c/textutil-py-c/harness.c:31` function main is not documented
- DOC001 `install.sh:1` module install.sh is not documented
- DOC001 `src/canything/bridge.py:28` class Manifest is not documented
- DOC001 `src/canything/bridge.py:40` classmethod Manifest.load is not documented
- DOC001 `src/canything/bridge.py:51` method Manifest.save is not documented
- DOC001 `src/canything/bridge.py:72` method Manifest.export_names is not documented
- DOC001 `src/canything/bridge.py:76` function runtime_dir is not documented
- DOC001 `src/canything/bridge.py:80` function make_crate is not documented
- DOC001 `src/canything/bridge.py:114` function c_ident is not documented
- DOC001 `src/canything/bridge.py:131` function render_header is not documented
- DOC001 `src/canything/bridge.py:175` function render_port_stubs is not documented
- DOC001 `src/canything/bridge.py:281` function render_harness is not documented
- DOC001 `src/canything/bridge.py:338` function render_makefile is not documented
- DOC001 `src/canything/casvals.py:29` property RawNumber.value is not documented
- DOC001 `src/canything/casvals.py:52` function loads is not documented
- DOC001 `src/canything/casvals.py:57` function dumps is not documented
- DOC001 `src/canything/cli.py:28` function main is not documented
- DOC001 `src/canything/codec.py:70` function call_line is not documented
- DOC001 `src/canything/compare.py:27` class CompareOptions is not documented
- DOC001 `src/canything/compare.py:35` class Diff is not documented
- DOC001 `src/canything/compare.py:42` method Diff.line is not documented
- DOC001 `src/canything/compare.py:46` function show is not documented
- DOC001 `src/canything/compare.py:81` function compare_values is not documented
- DOC001 `src/canything/compare.py:254` class Group is not documented
- DOC001 `src/canything/compare.py:287` function group is not documented
- DOC001 `src/canything/compare.py:300` function same is not documented
- DOC001 `src/canything/compare.py:312` function plain_answer is not documented
- DOC001 `src/canything/cworker.py:22` function main is not documented
- DOC001 `src/canything/gate.py:30` class Check is not documented
- DOC001 `src/canything/gate.py:31` constructor Check.__init__ is not documented
- DOC001 `src/canything/gate.py:36` method Check.fail is not documented
- DOC001 `src/canything/gate.py:40` method Check.note is not documented
- DOC001 `src/canything/gate.py:44` function gate is not documented
- DOC001 `src/canything/generate.py:64` classmethod Param.from_manifest is not documented
- DOC001 `src/canything/generate.py:90` function base_of is not documented
- DOC001 `src/canything/generate.py:99` function kind_of is not documented
- DOC001 `src/canything/generate.py:175` function wrong_shape is not documented
- DOC001 `src/canything/generate.py:227` function traps_for is not documented
- DOC001 `src/canything/generate.py:231` function traps_of is not documented
- DOC001 `src/canything/harness.py:25` function build is not documented
- DOC001 `src/canything/harness.py:43` class Replayer is not documented
- DOC001 `src/canything/harness.py:44` constructor Replayer.__init__ is not documented
- DOC001 `src/canything/harness.py:69` method Replayer.start is not documented
- DOC001 `src/canything/harness.py:116` method Replayer.close is not documented
- DOC001 `src/canything/harness.py:129` function replay is not documented
- DOC001 `src/canything/harness.py:145` function diff is not documented
- DOC001 `src/canything/harness.py:266` function known_failures is not documented
- DOC001 `src/canything/manifest.py:36` class Param is not documented
- DOC001 `src/canything/manifest.py:42` method Param.to_json is not documented
- DOC001 `src/canything/manifest.py:47` class Export is not documented
- DOC001 `src/canything/manifest.py:56` method Export.to_json is not documented
- DOC001 `src/canything/manifest.py:68` class Unit is not documented
- DOC001 `src/canything/manifest.py:77` method Unit.score is not documented
- DOC001 `src/canything/manifest.py:82` class Analysis is not documented
- DOC001 `src/canything/manifest.py:88` method Analysis.unit_by_id is not documented
- DOC001 `src/canything/manifest.py:111` function detect_language is not documented
- DOC001 `src/canything/manifest.py:125` function analyze is not documented
- DOC001 `src/canything/manifest.py:219` function is_native_c_type is not documented
- DOC001 `src/canything/record.py:44` method Recorder.load is not documented
- DOC001 `src/canything/record.py:66` method Recorder.close is not documented
- DOC001 `src/canything/record.py:72` method Recorder.call is not documented
- DOC001 `src/canything/record.py:277` function record is not documented
- DOC001 `src/canything/record.py:451` function read_cases is not documented
- DOC001 `src/canything/runtime/cas.c:1` module src/canything/runtime/cas.c is not documented
- DOC001 `src/canything/runtime/cas.c:17` struct Buf is not documented
- DOC001 `src/canything/runtime/cas.c:84` macro CAS_GUARD_BYTE is not documented
- DOC001 `src/canything/runtime/cas.c:86` struct ArenaEntry is not documented
- DOC001 `src/canything/runtime/cas.c:92` struct CasCtx is not documented
- DOC001 `src/canything/runtime/cas.c:128` function cas_ctx_new is not documented
- DOC001 `src/canything/runtime/cas.c:137` function cas_ctx_user is not documented
- DOC001 `src/canything/runtime/cas.c:155` function cas_dupn is not documented
- DOC001 `src/canything/runtime/cas.c:178` macro CAS_MAX_DEPTH is not documented
- DOC001 `src/canything/runtime/cas.c:180` struct Parser is not documented
- DOC001 `src/canything/runtime/cas.c:528` function cas_json_free is not documented
- DOC001 `src/canything/runtime/cas.c:684` function cas_json_write_to is not documented
- DOC001 `src/canything/runtime/cas.c:723` function cas_argc is not documented
- DOC001 `src/canything/runtime/cas.c:732` function cas_arg_is_undefined is not documented
- DOC001 `src/canything/runtime/cas.c:740` function cas_str is not documented
- DOC001 `src/canything/runtime/cas.c:754` function cas_int is not documented
- DOC001 `src/canything/runtime/cas.c:785` function cas_double is not documented
- DOC001 `src/canything/runtime/cas.c:803` function cas_bool is not documented
- DOC001 `src/canything/runtime/cas.c:848` function cas_str_array is not documented
- DOC001 `src/canything/runtime/cas.c:865` function cas_int_array is not documented
- DOC001 `src/canything/runtime/cas.c:881` function cas_double_array is not documented
- DOC001 `src/canything/runtime/cas.c:896` function cas_nan is not documented
- DOC001 `src/canything/runtime/cas.c:897` function cas_infinity is not documented
- DOC001 `src/canything/runtime/cas.c:908` function cas_return_str is not documented
- DOC001 `src/canything/runtime/cas.c:919` function cas_return_int is not documented
- DOC001 `src/canything/runtime/cas.c:926` function cas_return_double is not documented
- DOC001 `src/canything/runtime/cas.c:933` function cas_return_bool is not documented
- DOC001 `src/canything/runtime/cas.c:937` function cas_return_null is not documented
- DOC001 `src/canything/runtime/cas.c:948` function cas_panic is not documented
- DOC001 `src/canything/runtime/cas.h:1` module src/canything/runtime/cas.h is not documented
- DOC001 `src/canything/runtime/cas.h:32` function cas_ctx_new is not documented
- DOC001 `src/canything/runtime/cas.h:33` function cas_ctx_user is not documented
- DOC001 `src/canything/runtime/cas.h:40` function cas_argc is not documented
- DOC001 `src/canything/runtime/cas.h:45` function cas_arg_is_undefined is not documented
- DOC001 `src/canything/runtime/cas.h:46` function cas_str is not documented
- DOC001 `src/canything/runtime/cas.h:47` function cas_int is not documented
- DOC001 `src/canything/runtime/cas.h:48` function cas_double is not documented
- DOC001 `src/canything/runtime/cas.h:49` function cas_bool is not documented
- DOC001 `src/canything/runtime/cas.h:53` function cas_str_array is not documented
- DOC001 `src/canything/runtime/cas.h:54` function cas_int_array is not documented
- DOC001 `src/canything/runtime/cas.h:55` function cas_double_array is not documented
- DOC001 `src/canything/runtime/cas.h:64` function cas_return_str is not documented
- DOC001 `src/canything/runtime/cas.h:65` function cas_return_int is not documented
- DOC001 `src/canything/runtime/cas.h:66` function cas_return_double is not documented
- DOC001 `src/canything/runtime/cas.h:67` function cas_return_bool is not documented
- DOC001 `src/canything/runtime/cas.h:68` function cas_return_null is not documented
- DOC001 `src/canything/runtime/cas.h:71` function cas_panic is not documented
- DOC001 `src/canything/runtime/cas.h:79` function cas_dupn is not documented
- DOC001 `src/canything/runtime/cas.h:80` function cas_nan is not documented
- DOC001 `src/canything/runtime/cas.h:81` function cas_infinity is not documented
- DOC001 `src/canything/runtime/cas.h:86` type_alias CasValue is not documented
- DOC001 `src/canything/runtime/cas.h:88` struct CasValue is not documented
- DOC001 `src/canything/runtime/cas.h:103` function cas_json_free is not documented
- DOC001 `src/canything/runtime/cas.h:108` function cas_json_write_to is not documented
- DOC001 `src/canything/selftest.py:89` function selftest is not documented
- DOC001 `src/canything/values.py:45` function undefined is not documented
- DOC001 `src/canything/values.py:49` function number is not documented
- DOC001 `src/canything/worker.py:39` function main is not documented
