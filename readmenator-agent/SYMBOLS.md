# Symbols

| Symbol | Kind | File:Line | Signature |
|--------|------|-----------|-----------|
| `ArenaEntry` | struct | `example/c/textutil-py-c/cas.c:86` | `` |
| `Buf` | struct | `example/c/textutil-py-c/cas.c:17` | `` |
| `CAS_GUARD` | macro | `example/c/textutil-py-c/cas.c:83` | `#define CAS_GUARD` |
| `CAS_GUARD_BYTE` | macro | `example/c/textutil-py-c/cas.c:84` | `#define CAS_GUARD_BYTE` |
| `CAS_MAX_DEPTH` | macro | `example/c/textutil-py-c/cas.c:178` | `#define CAS_MAX_DEPTH` |
| `CasCtx` | struct | `example/c/textutil-py-c/cas.c:92` | `` |
| `Parser` | struct | `example/c/textutil-py-c/cas.c:180` | `` |
| `answer_raw` | function | `example/c/textutil-py-c/cas.c:899` | `static void answer_raw(CasCtx *ctx, const char *json)` |
| `arena_check` | function | `example/c/textutil-py-c/cas.c:117` | `static const char *arena_check(CasCtx *ctx)` |
| `arena_free` | function | `example/c/textutil-py-c/cas.c:105` | `static void arena_free(CasCtx *ctx)` |
| `arg_text` | function | `example/c/textutil-py-c/cas.c:719` | `static const char *arg_text(const CasValue *v)` |
| `array_items` | function | `example/c/textutil-py-c/cas.c:829` | `static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)` |
| `buf_free` | function | `example/c/textutil-py-c/cas.c:29` | `static void buf_free(Buf *b)` |
| `buf_grow` | function | `example/c/textutil-py-c/cas.c:34` | `static int buf_grow(Buf *b, size_t extra)` |
| `buf_init` | function | `example/c/textutil-py-c/cas.c:23` | `static void buf_init(Buf *b)` |
| `buf_printf` | function | `example/c/textutil-py-c/cas.c:58` | `static int buf_printf(Buf *b, const char *fmt, ...)` |
| `buf_putc` | function | `example/c/textutil-py-c/cas.c:56` | `static int buf_putc(Buf *b, char c)` |
| `buf_putn` | function | `example/c/textutil-py-c/cas.c:46` | `static int buf_putn(Buf *b, const char *s, size_t n)` |
| `buf_puts` | function | `example/c/textutil-py-c/cas.c:54` | `static int buf_puts(Buf *b, const char *s)` |
| `buf_sink` | function | `example/c/textutil-py-c/cas.c:628` | `static void buf_sink(void *user, const char *data, size_t len)` |
| `cas_alloc` | function | `example/c/textutil-py-c/cas.c:139` | `void *cas_alloc(CasCtx *ctx, size_t n)` |
| `cas_arg` | function | `example/c/textutil-py-c/cas.c:727` | `const char *cas_arg(CasCtx *ctx, size_t i)` |
| `cas_arg_is_undefined` | function | `example/c/textutil-py-c/cas.c:732` | `int cas_arg_is_undefined(CasCtx *ctx, size_t i)` |
| `cas_argc` | function | `example/c/textutil-py-c/cas.c:723` | `size_t cas_argc(CasCtx *ctx)` |
| `cas_array_len` | function | `example/c/textutil-py-c/cas.c:842` | `size_t cas_array_len(CasCtx *ctx, size_t i)` |
| `cas_bool` | function | `example/c/textutil-py-c/cas.c:803` | `int cas_bool(CasCtx *ctx, size_t i, int *out)` |
| `cas_call` | function | `example/c/textutil-py-c/cas.c:952` | `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))` |
| `cas_ctx_new` | function | `example/c/textutil-py-c/cas.c:128` | `CasCtx *cas_ctx_new(void *user)` |
| `cas_ctx_user` | function | `example/c/textutil-py-c/cas.c:137` | `void *cas_ctx_user(CasCtx *ctx)` |
| `cas_double` | function | `example/c/textutil-py-c/cas.c:785` | `int cas_double(CasCtx *ctx, size_t i, double *out)` |
| `cas_double_array` | function | `example/c/textutil-py-c/cas.c:881` | `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)` |
| `cas_dup` | function | `example/c/textutil-py-c/cas.c:163` | `char *cas_dup(CasCtx *ctx, const char *text)` |
| `cas_dupn` | function | `example/c/textutil-py-c/cas.c:155` | `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)` |
| `cas_fn` | function | `example/c/textutil-py-c/cas.c:725` | `const char *cas_fn(CasCtx *ctx)` |
| `cas_infinity` | function | `example/c/textutil-py-c/cas.c:897` | `double cas_infinity(void)` |
| `cas_int` | function | `example/c/textutil-py-c/cas.c:754` | `int cas_int(CasCtx *ctx, size_t i, long long *out)` |
| `cas_int_array` | function | `example/c/textutil-py-c/cas.c:865` | `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)` |
| `cas_json_free` | function | `example/c/textutil-py-c/cas.c:528` | `void cas_json_free(CasValue *value)` |
| `cas_json_get` | function | `example/c/textutil-py-c/cas.c:534` | `const CasValue *cas_json_get(const CasValue *object, const char *key)` |
| `cas_json_parse` | function | `example/c/textutil-py-c/cas.c:505` | `CasValue *cas_json_parse(const char *text, size_t len, const char **err)` |
| `cas_json_write` | function | `example/c/textutil-py-c/cas.c:693` | `char *cas_json_write(const CasValue *value, size_t *len)` |
| `cas_json_write_string` | function | `example/c/textutil-py-c/cas.c:586` | `void cas_json_write_string(const char *text, size_t len,                            void (*sink)(...` |
| `cas_json_write_to` | function | `example/c/textutil-py-c/cas.c:684` | `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),        ...` |
| `cas_nan` | function | `example/c/textutil-py-c/cas.c:896` | `double cas_nan(void)` |
| `cas_panic` | function | `example/c/textutil-py-c/cas.c:948` | `void cas_panic(CasCtx *ctx, const char *message)` |
| `cas_return` | function | `example/c/textutil-py-c/cas.c:906` | `void cas_return(CasCtx *ctx, const char *json)` |
| `cas_return_bool` | function | `example/c/textutil-py-c/cas.c:933` | `void cas_return_bool(CasCtx *ctx, int value)` |
| `cas_return_double` | function | `example/c/textutil-py-c/cas.c:926` | `void cas_return_double(CasCtx *ctx, double value)` |
| `cas_return_int` | function | `example/c/textutil-py-c/cas.c:919` | `void cas_return_int(CasCtx *ctx, long long value)` |
| `cas_return_null` | function | `example/c/textutil-py-c/cas.c:937` | `void cas_return_null(CasCtx *ctx)` |
| `cas_return_str` | function | `example/c/textutil-py-c/cas.c:908` | `void cas_return_str(CasCtx *ctx, const char *text)` |
| `cas_str` | function | `example/c/textutil-py-c/cas.c:740` | `const char *cas_str(CasCtx *ctx, size_t i)` |
| `cas_str_array` | function | `example/c/textutil-py-c/cas.c:848` | `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)` |
| `cas_take` | function | `example/c/textutil-py-c/cas.c:168` | `const char *cas_take(CasCtx *ctx, const void *text, size_t len)` |
| `cas_throw` | function | `example/c/textutil-py-c/cas.c:939` | `void cas_throw(CasCtx *ctx, const char *type, const char *message)` |
| `dup_n` | function | `example/c/textutil-py-c/cas.c:230` | `static char *dup_n(const char *s, size_t n)` |
| `hex4` | function | `example/c/textutil-py-c/cas.c:192` | `static int hex4(Parser *ps, unsigned *out)` |
| `parse_string_raw` | function | `example/c/textutil-py-c/cas.c:238` | `static char *parse_string_raw(Parser *ps, size_t *len_out)` |
| `parse_value` | function | `example/c/textutil-py-c/cas.c:341` | `static CasValue *parse_value(Parser *ps, int depth)` |
| `push_item` | function | `example/c/textutil-py-c/cas.c:322` | `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)` |
| `put_utf8` | function | `example/c/textutil-py-c/cas.c:207` | `static size_t put_utf8(char *dst, unsigned cp)` |
| `read_line` | function | `example/c/textutil-py-c/cas.c:706` | `static int read_line(FILE *in, Buf *line)` |
| `skip_ws` | function | `example/c/textutil-py-c/cas.c:186` | `static void skip_ws(Parser *ps)` |
| `valid_utf8` | function | `example/c/textutil-py-c/cas.c:545` | `static int valid_utf8(const unsigned char *s, size_t len, size_t *step)` |
| `value_clear` | function | `example/c/textutil-py-c/cas.c:512` | `static void value_clear(CasValue *value)` |
| `value_new` | function | `example/c/textutil-py-c/cas.c:316` | `static CasValue *value_new(CasKind kind)` |
| `write_number` | function | `example/c/textutil-py-c/cas.c:632` | `static void write_number(Buf *b, double d, const char *raw)` |
| `write_value` | function | `example/c/textutil-py-c/cas.c:657` | `static void write_value(Buf *b, const CasValue *v)` |
| `CAS_H` | macro | `example/c/textutil-py-c/cas.h:19` | `#define CAS_H` |
| `CasCtx` | variable | `example/c/textutil-py-c/cas.h:25` | `extern "C" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;` |
| `CasCtx` | type_alias | `example/c/textutil-py-c/cas.h:29` | `typedef struct CasCtx CasCtx;` |
| `CasValue` | type_alias | `example/c/textutil-py-c/cas.h:86` | `typedef struct CasValue CasValue;` |
| `CasValue` | struct | `example/c/textutil-py-c/cas.h:88` | `` |
| `cas_alloc` | function | `example/c/textutil-py-c/cas.h:76` | `void *cas_alloc(CasCtx *ctx, size_t n);` |
| `cas_arg` | function | `example/c/textutil-py-c/cas.h:44` | `const char *cas_arg(CasCtx *ctx, size_t i);` |
| `cas_arg_is_undefined` | function | `example/c/textutil-py-c/cas.h:45` | `int cas_arg_is_undefined(CasCtx *ctx, size_t i);` |
| `cas_argc` | function | `example/c/textutil-py-c/cas.h:40` | `size_t cas_argc(CasCtx *ctx);` |
| `cas_array_len` | function | `example/c/textutil-py-c/cas.h:52` | `size_t cas_array_len(CasCtx *ctx, size_t i);` |
| `cas_bool` | function | `example/c/textutil-py-c/cas.h:49` | `int cas_bool(CasCtx *ctx, size_t i, int *out);` |
| `cas_call` | function | `example/c/textutil-py-c/cas.h:36` | `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));` |
| `cas_ctx_new` | function | `example/c/textutil-py-c/cas.h:32` | `CasCtx *cas_ctx_new(void *user);` |
| `cas_ctx_user` | function | `example/c/textutil-py-c/cas.h:33` | `void *cas_ctx_user(CasCtx *ctx);` |
| `cas_double` | function | `example/c/textutil-py-c/cas.h:48` | `int cas_double(CasCtx *ctx, size_t i, double *out);` |
| `cas_double_array` | function | `example/c/textutil-py-c/cas.h:55` | `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);` |
| `cas_dup` | function | `example/c/textutil-py-c/cas.h:78` | `char *cas_dup(CasCtx *ctx, const char *text);` |
| `cas_dupn` | function | `example/c/textutil-py-c/cas.h:79` | `char *cas_dupn(CasCtx *ctx, const char *text, size_t len);` |
| `cas_fn` | function | `example/c/textutil-py-c/cas.h:42` | `const char *cas_fn(CasCtx *ctx);` |
| `cas_infinity` | function | `example/c/textutil-py-c/cas.h:81` | `double cas_infinity(void);` |
| `cas_int` | function | `example/c/textutil-py-c/cas.h:47` | `int cas_int(CasCtx *ctx, size_t i, long long *out);` |
| `cas_int_array` | function | `example/c/textutil-py-c/cas.h:54` | `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);` |
| `cas_json_free` | function | `example/c/textutil-py-c/cas.h:103` | `void cas_json_free(CasValue *value);` |
| `cas_json_get` | function | `example/c/textutil-py-c/cas.h:105` | `const CasValue *cas_json_get(const CasValue *object, const char *key);` |
| `cas_json_parse` | function | `example/c/textutil-py-c/cas.h:102` | `CasValue *cas_json_parse(const char *text, size_t len, const char **err);` |
| `cas_json_write` | function | `example/c/textutil-py-c/cas.h:107` | `char *cas_json_write(const CasValue *value, size_t *len);` |
| `cas_json_write_string` | function | `example/c/textutil-py-c/cas.h:111` | `void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);` |
| `cas_json_write_to` | function | `example/c/textutil-py-c/cas.h:108` | `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);` |
| `cas_nan` | function | `example/c/textutil-py-c/cas.h:80` | `double cas_nan(void);` |
| `cas_panic` | function | `example/c/textutil-py-c/cas.h:71` | `void cas_panic(CasCtx *ctx, const char *message);` |
| `cas_return` | function | `example/c/textutil-py-c/cas.h:63` | `void cas_return(CasCtx *ctx, const char *json);` |
| `cas_return_bool` | function | `example/c/textutil-py-c/cas.h:67` | `void cas_return_bool(CasCtx *ctx, int value);` |
| `cas_return_double` | function | `example/c/textutil-py-c/cas.h:66` | `void cas_return_double(CasCtx *ctx, double value);` |
| `cas_return_int` | function | `example/c/textutil-py-c/cas.h:65` | `void cas_return_int(CasCtx *ctx, long long value);` |
| `cas_return_null` | function | `example/c/textutil-py-c/cas.h:68` | `void cas_return_null(CasCtx *ctx);` |
| `cas_return_str` | function | `example/c/textutil-py-c/cas.h:64` | `void cas_return_str(CasCtx *ctx, const char *text);` |
| `cas_str` | function | `example/c/textutil-py-c/cas.h:46` | `const char *cas_str(CasCtx *ctx, size_t i);` |
| `cas_str_array` | function | `example/c/textutil-py-c/cas.h:53` | `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);` |
| `cas_take` | function | `example/c/textutil-py-c/cas.h:61` | `const char *cas_take(CasCtx *ctx, const void *text, size_t len);` |
| `cas_throw` | function | `example/c/textutil-py-c/cas.h:70` | `void cas_throw(CasCtx *ctx, const char *type, const char *message);` |
| `dispatch` | function | `example/c/textutil-py-c/harness.c:8` | `static int dispatch(CasCtx *ctx)` |
| `main` | function | `example/c/textutil-py-c/harness.c:31` | `int main(void)` |
| `clamp` | function | `example/c/textutil-py-c/port.c:11` | `long long clamp(CasCtx *ctx, long long value, long long low, long long high)` |
| `decode` | function | `example/c/textutil-py-c/port.c:19` | `static unsigned decode(const unsigned char *p, size_t *len)` |
| `has_at` | function | `example/c/textutil-py-c/port.c:6` | `int has_at(CasCtx *ctx, const char *text)` |
| `initials` | function | `example/c/textutil-py-c/port.c:42` | `const char *initials(CasCtx *ctx, const char *name)` |
| `is_space` | function | `example/c/textutil-py-c/port.c:30` | `static int is_space(unsigned cp)` |
| `PORT_H` | macro | `example/c/textutil-py-c/port.h:3` | `#define PORT_H` |
| `clamp` | function | `example/c/textutil-py-c/port.h:10` | `long long clamp(CasCtx *ctx, long long value, long long low, long long high);` |
| `has_at` | function | `example/c/textutil-py-c/port.h:8` | `int has_at(CasCtx *ctx, const char * text);` |
| `initials` | function | `example/c/textutil-py-c/port.h:12` | `const char * initials(CasCtx *ctx, const char * name);` |
| `clamp` | function | `example/textutil.py:9` | `def clamp(value, low, high)` |
| `has_at` | function | `example/textutil.py:4` | `def has_at(text)` |
| `initials` | function | `example/textutil.py:18` | `def initials(name)` |
| `Manifest` | class | `src/canything/bridge.py:28` | `class Manifest` |
| `_answer` | function | `src/canything/bridge.py:256` | `def _answer(ctx, export)` |
| `_conv_arg` | function | `src/canything/bridge.py:194` | `def _conv_arg(ctx, index, param, array_len)` |
| `_declare_result` | function | `src/canything/bridge.py:274` | `def _declare_result(export)` |
| `_default_value` | function | `src/canything/bridge.py:163` | `def _default_value(c_type, origin)` |
| `_length_var` | function | `src/canything/bridge.py:242` | `def _length_var(params, index)` |
| `_param_list` | function | `src/canything/bridge.py:124` | `def _param_list(export)` |
| `_sanitize` | function | `src/canything/bridge.py:104` | `def _sanitize(text)` |
| `_stub_body` | function | `src/canything/bridge.py:150` | `def _stub_body(export)` |
| `c_ident` | function | `src/canything/bridge.py:114` | `def c_ident(name)` |
| `export_names` | method | `src/canything/bridge.py:72` | `def export_names(self)` |
| `load` | method | `src/canything/bridge.py:40` | `def load(cls, crate_dir)` |
| `make_crate` | function | `src/canything/bridge.py:80` | `def make_crate(root, unit, out, name)` |
| `render_harness` | function | `src/canything/bridge.py:281` | `def render_harness(manifest)` |
| `render_header` | function | `src/canything/bridge.py:131` | `def render_header(manifest)` |
| `render_makefile` | function | `src/canything/bridge.py:338` | `def render_makefile(crate_name)` |
| `render_port_stubs` | function | `src/canything/bridge.py:175` | `def render_port_stubs(manifest)` |
| `runtime_dir` | function | `src/canything/bridge.py:76` | `def runtime_dir()` |
| `save` | method | `src/canything/bridge.py:51` | `def save(self, crate_dir)` |
| `JsonObject` | class | `src/canything/casvals.py:47` | `class JsonObject(dict)` |
| `RawNumber` | class | `src/canything/casvals.py:20` | `class RawNumber` |
| `__eq__` | method | `src/canything/casvals.py:38` | `def __eq__(self, other)` |
| `__init__` | method | `src/canything/casvals.py:25` | `def __init__(self, text)` |
| `__repr__` | method | `src/canything/casvals.py:43` | `def __repr__(self)` |
| `_float` | function | `src/canything/casvals.py:84` | `def _float(value)` |
| `_write` | function | `src/canything/casvals.py:61` | `def _write(value)` |
| `dumps` | function | `src/canything/casvals.py:57` | `def dumps(value)` |
| `loads` | function | `src/canything/casvals.py:52` | `def loads(text)` |
| `plain` | function | `src/canything/casvals.py:95` | `def plain(value)` |
| `value` | method | `src/canything/casvals.py:29` | `def value(self)` |
| `_analyze` | function | `src/canything/cli.py:147` | `def _analyze(args)` |
| `_analyze_json` | function | `src/canything/cli.py:188` | `def _analyze_json(analysis)` |
| `_analyze_markdown` | function | `src/canything/cli.py:157` | `def _analyze_markdown(analysis)` |
| `_bench` | function | `src/canything/cli.py:299` | `def _bench(args)` |
| `_bridge` | function | `src/canything/cli.py:207` | `def _bridge(args)` |
| `_build` | function | `src/canything/cli.py:235` | `def _build(args)` |
| `_cases` | function | `src/canything/cli.py:306` | `def _cases(args)` |
| `_crate_dir` | function | `src/canything/cli.py:132` | `def _crate_dir(arg)` |
| `_diff` | function | `src/canything/cli.py:242` | `def _diff(args)` |
| `_fuzz` | function | `src/canything/cli.py:262` | `def _fuzz(args)` |
| `_gate` | function | `src/canything/cli.py:254` | `def _gate(args)` |
| `_parser` | function | `src/canything/cli.py:42` | `def _parser()` |
| `_record` | function | `src/canything/cli.py:221` | `def _record(args)` |
| `_root` | function | `src/canything/cli.py:140` | `def _root(arg)` |
| `_stats` | function | `src/canything/cli.py:332` | `def _stats(rows)` |
| `main` | function | `src/canything/cli.py:28` | `def main(argv)` |
| `call_line` | function | `src/canything/codec.py:70` | `def call_line(case)` |
| `decode` | function | `src/canything/codec.py:44` | `def decode(value)` |
| `encode` | function | `src/canything/codec.py:16` | `def encode(value)` |
| `CompareOptions` | class | `src/canything/compare.py:27` | `class CompareOptions` |
| `Diff` | class | `src/canything/compare.py:35` | `class Diff` |
| `Group` | class | `src/canything/compare.py:254` | `class Group` |
| `_is_undefined` | function | `src/canything/compare.py:77` | `def _is_undefined(value)` |
| `_key` | function | `src/canything/compare.py:198` | `def _key(path, key)` |
| `_number` | function | `src/canything/compare.py:53` | `def _number(value)` |
| `_quote` | function | `src/canything/compare.py:194` | `def _quote(text)` |
| `_same_number` | function | `src/canything/compare.py:61` | `def _same_number(a, b, tolerance)` |
| `_string_cause` | function | `src/canything/compare.py:203` | `def _string_cause(expected, actual)` |
| `compare_call` | function | `src/canything/compare.py:215` | `def compare_call(expected, actual, opts)` |
| `compare_values` | function | `src/canything/compare.py:81` | `def compare_values(expected, actual, path, diffs, opts)` |
| `group` | function | `src/canything/compare.py:287` | `def group(diffs)` |
| `group_id` | function | `src/canything/compare.py:270` | `def group_id(diff)` |
| `line` | method | `src/canything/compare.py:42` | `def line(self)` |
| `plain_answer` | function | `src/canything/compare.py:312` | `def plain_answer(case)` |
| `record_key` | function | `src/canything/compare.py:306` | `def record_key(case)` |
| `same` | function | `src/canything/compare.py:300` | `def same(expected, actual, opts)` |
| `show` | function | `src/canything/compare.py:46` | `def show(value, limit)` |
| `_element` | function | `src/canything/cworker.py:127` | `def _element(ctypes, base, value)` |
| `_pair` | function | `src/canything/cworker.py:69` | `def _pair(args, params)` |
| `_to_c` | function | `src/canything/cworker.py:91` | `def _to_c(ctypes, c_type, value, kept)` |
| `decode_c_string` | function | `src/canything/cworker.py:142` | `def decode_c_string(data)` |
| `main` | function | `src/canything/cworker.py:22` | `def main(argv)` |
| `Check` | class | `src/canything/gate.py:30` | `class Check` |
| `__init__` | method | `src/canything/gate.py:31` | `def __init__(self, name)` |
| `_check_recording` | function | `src/canything/gate.py:102` | `def _check_recording(manifest, crate_dir)` |
| `_check_size` | function | `src/canything/gate.py:230` | `def _check_size(manifest, crate_dir, check, settings)` |
| `_check_source` | function | `src/canything/gate.py:204` | `def _check_source(crate_dir, check, accept_known, result)` |
| `_finish` | function | `src/canything/gate.py:247` | `def _finish(checks, crate_dir)` |
| `_held_out` | function | `src/canything/gate.py:131` | `def _held_out(manifest, crate_dir, count, check, settings)` |
| `_now` | function | `src/canything/gate.py:265` | `def _now()` |
| `_plain` | function | `src/canything/gate.py:192` | `def _plain(value)` |
| `_settings` | function | `src/canything/gate.py:92` | `def _settings(crate_dir)` |
| `fail` | method | `src/canything/gate.py:36` | `def fail(self, note)` |
| `gate` | function | `src/canything/gate.py:44` | `def gate(manifest, crate_dir, held_out, accept_known)` |
| `note` | method | `src/canything/gate.py:40` | `def note(self, text)` |
| `Param` | class | `src/canything/generate.py:56` | `class Param` |
| `__init__` | method | `src/canything/generate.py:59` | `def __init__(self, name, ts_type)` |
| `base_of` | function | `src/canything/generate.py:90` | `def base_of(text)` |
| `cases_for` | function | `src/canything/generate.py:179` | `def cases_for(name, params, count, seed_extra)` |
| `from_manifest` | method | `src/canything/generate.py:64` | `def from_manifest(cls, param)` |
| `generate` | function | `src/canything/generate.py:137` | `def generate(param_type, rng, traps)` |
| `kind_of` | function | `src/canything/generate.py:99` | `def kind_of(text)` |
| `pair_lengths` | function | `src/canything/generate.py:208` | `def pair_lengths(args, params)` |
| `perturb` | function | `src/canything/generate.py:242` | `def perturb(args, rng)` |
| `split_type` | function | `src/canything/generate.py:69` | `def split_type(text)` |
| `traps_for` | function | `src/canything/generate.py:227` | `def traps_for(param_type)` |
| `traps_of` | function | `src/canything/generate.py:231` | `def traps_of(param_type)` |
| `wrong_shape` | function | `src/canything/generate.py:175` | `def wrong_shape(rng)` |
| `Replayer` | class | `src/canything/harness.py:43` | `class Replayer` |
| `__init__` | method | `src/canything/harness.py:44` | `def __init__(self, binary, cwd, timeout)` |
| `_diff_json` | function | `src/canything/harness.py:193` | `def _diff_json(d)` |
| `_group_entries` | function | `src/canything/harness.py:214` | `def _group_entries(mismatches)` |
| `_json` | function | `src/canything/harness.py:198` | `def _json(value)` |
| `_limit` | method | `src/canything/harness.py:52` | `def _limit(self)` |
| `_print_diff` | function | `src/canything/harness.py:232` | `def _print_diff(result, mismatches, all_mismatches, group, show)` |
| `_read_line` | method | `src/canything/harness.py:75` | `def _read_line(self)` |
| `_replay_all` | function | `src/canything/harness.py:322` | `def _replay_all(crate_dir, calls)` |
| `_time_calls` | function | `src/canything/harness.py:331` | `def _time_calls(run, min_ms)` |
| `apply` | function | `src/canything/harness.py:61` | `def apply()` |
| `bench` | function | `src/canything/harness.py:285` | `def bench(manifest, crate_dir, min_ms)` |
| `build` | function | `src/canything/harness.py:25` | `def build(crate_dir, quiet)` |
| `close` | method | `src/canything/harness.py:116` | `def close(self)` |
| `diff` | function | `src/canything/harness.py:145` | `def diff(manifest, crate_dir, ignore_key_order, messages, float_tolerance, all_mismatches, group, show)` |
| `known_failures` | function | `src/canything/harness.py:266` | `def known_failures(crate_dir)` |
| `plain` | function | `src/canything/harness.py:202` | `def plain(v)` |
| `replay` | function | `src/canything/harness.py:129` | `def replay(crate_dir, cases)` |
| `replays` | method | `src/canything/harness.py:86` | `def replays(self, case)` |
| `start` | method | `src/canything/harness.py:69` | `def start(self)` |
| `Analysis` | class | `src/canything/manifest.py:82` | `class Analysis` |
| `Export` | class | `src/canything/manifest.py:47` | `class Export` |
| `Param` | class | `src/canything/manifest.py:36` | `class Param` |
| `Unit` | class | `src/canything/manifest.py:68` | `class Unit` |
| `_annotation` | function | `src/canything/manifest.py:232` | `def _annotation(node)` |
| `_c_params` | function | `src/canything/manifest.py:337` | `def _c_params(text)` |
| `_c_unit` | function | `src/canything/manifest.py:383` | `def _c_unit(rel, text)` |
| `_canonical_c` | function | `src/canything/manifest.py:364` | `def _canonical_c(text)` |
| `_go_unit` | function | `src/canything/manifest.py:414` | `def _go_unit(rel, text)` |
| `_is_public` | function | `src/canything/manifest.py:276` | `def _is_public(name)` |
| `_prune` | function | `src/canything/manifest.py:99` | `def _prune(dirpath, dirnames)` |
| `_py_params` | function | `src/canything/manifest.py:255` | `def _py_params(fn)` |
| `_python_unit` | function | `src/canything/manifest.py:280` | `def _python_unit(rel, text)` |
| `_read` | function | `src/canything/manifest.py:155` | `def _read(path)` |
| `_strip_c_comments` | function | `src/canything/manifest.py:332` | `def _strip_c_comments(text)` |
| `_ts_params` | function | `src/canything/manifest.py:454` | `def _ts_params(text)` |
| `_ts_unit` | function | `src/canything/manifest.py:482` | `def _ts_unit(rel, text)` |
| `analyze` | function | `src/canything/manifest.py:125` | `def analyze(root, language)` |
| `c_type_for` | function | `src/canything/manifest.py:186` | `def c_type_for(ts_type)` |
| `detect_language` | function | `src/canything/manifest.py:111` | `def detect_language(root)` |
| `is_native_c_type` | function | `src/canything/manifest.py:219` | `def is_native_c_type(c_type)` |
| `pointee_of` | function | `src/canything/manifest.py:373` | `def pointee_of(c_type)` |
| `score` | method | `src/canything/manifest.py:77` | `def score(self)` |
| `to_json` | method | `src/canything/manifest.py:42` | `def to_json(self)` |
| `to_json` | method | `src/canything/manifest.py:56` | `def to_json(self)` |
| `unit_by_id` | method | `src/canything/manifest.py:88` | `def unit_by_id(self, unit_id)` |
| `Recorder` | class | `src/canything/record.py:32` | `class Recorder` |
| `_CInProcess` | class | `src/canything/record.py:216` | `class _CInProcess` |
| `_Worker` | class | `src/canything/record.py:113` | `class _Worker` |
| `__init__` | method | `src/canything/record.py:35` | `def __init__(self, manifest, crate_dir)` |
| `__init__` | method | `src/canything/record.py:116` | `def __init__(self, path, crate)` |
| `__init__` | method | `src/canything/record.py:219` | `def __init__(self, manifest, crate_dir)` |
| `_ctype_of` | function | `src/canything/record.py:248` | `def _ctype_of(ctypes, c_type)` |
| `_from_tests` | function | `src/canything/record.py:353` | `def _from_tests(manifest, command)` |
| `_import_file` | function | `src/canything/record.py:175` | `def _import_file(path)` |
| `_load_c_library` | function | `src/canything/record.py:192` | `def _load_c_library(manifest, crate_dir)` |
| `_now` | function | `src/canything/record.py:445` | `def _now()` |
| `_package_root` | function | `src/canything/record.py:171` | `def _package_root()` |
| `_runtime_identity` | function | `src/canything/record.py:435` | `def _runtime_identity(manifest)` |
| `_saved_invocation` | function | `src/canything/record.py:425` | `def _saved_invocation(crate_dir)` |
| `_unrecordable` | function | `src/canything/record.py:343` | `def _unrecordable(case)` |
| `_write_cases` | function | `src/canything/record.py:416` | `def _write_cases(crate_dir, rows)` |
| `call` | method | `src/canything/record.py:72` | `def call(self, name, args, kwargs)` |
| `call` | method | `src/canything/record.py:134` | `def call(self, case)` |
| `call` | method | `src/canything/record.py:231` | `def call(self, name, args)` |
| `close` | method | `src/canything/record.py:66` | `def close(self)` |
| `close` | method | `src/canything/record.py:157` | `def close(self)` |
| `load` | method | `src/canything/record.py:44` | `def load(self)` |
| `load` | method | `src/canything/record.py:225` | `def load(self)` |
| `load_in_process` | method | `src/canything/record.py:55` | `def load_in_process(self)` |
| `profile` | function | `src/canything/record.py:370` | `def profile(frame, event, arg)` |
| `read_cases` | function | `src/canything/record.py:451` | `def read_cases(crate_dir)` |
| `record` | function | `src/canything/record.py:277` | `def record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)` |
| `start` | method | `src/canything/record.py:121` | `def start(self)` |
| `ArenaEntry` | struct | `src/canything/runtime/cas.c:86` | `` |
| `Buf` | struct | `src/canything/runtime/cas.c:17` | `` |
| `CAS_GUARD` | macro | `src/canything/runtime/cas.c:83` | `#define CAS_GUARD` |
| `CAS_GUARD_BYTE` | macro | `src/canything/runtime/cas.c:84` | `#define CAS_GUARD_BYTE` |
| `CAS_MAX_DEPTH` | macro | `src/canything/runtime/cas.c:178` | `#define CAS_MAX_DEPTH` |
| `CasCtx` | struct | `src/canything/runtime/cas.c:92` | `` |
| `Parser` | struct | `src/canything/runtime/cas.c:180` | `` |
| `answer_raw` | function | `src/canything/runtime/cas.c:899` | `static void answer_raw(CasCtx *ctx, const char *json)` |
| `arena_check` | function | `src/canything/runtime/cas.c:117` | `static const char *arena_check(CasCtx *ctx)` |
| `arena_free` | function | `src/canything/runtime/cas.c:105` | `static void arena_free(CasCtx *ctx)` |
| `arg_text` | function | `src/canything/runtime/cas.c:719` | `static const char *arg_text(const CasValue *v)` |
| `array_items` | function | `src/canything/runtime/cas.c:829` | `static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)` |
| `buf_free` | function | `src/canything/runtime/cas.c:29` | `static void buf_free(Buf *b)` |
| `buf_grow` | function | `src/canything/runtime/cas.c:34` | `static int buf_grow(Buf *b, size_t extra)` |
| `buf_init` | function | `src/canything/runtime/cas.c:23` | `static void buf_init(Buf *b)` |
| `buf_printf` | function | `src/canything/runtime/cas.c:58` | `static int buf_printf(Buf *b, const char *fmt, ...)` |
| `buf_putc` | function | `src/canything/runtime/cas.c:56` | `static int buf_putc(Buf *b, char c)` |
| `buf_putn` | function | `src/canything/runtime/cas.c:46` | `static int buf_putn(Buf *b, const char *s, size_t n)` |
| `buf_puts` | function | `src/canything/runtime/cas.c:54` | `static int buf_puts(Buf *b, const char *s)` |
| `buf_sink` | function | `src/canything/runtime/cas.c:628` | `static void buf_sink(void *user, const char *data, size_t len)` |
| `cas_alloc` | function | `src/canything/runtime/cas.c:139` | `void *cas_alloc(CasCtx *ctx, size_t n)` |
| `cas_arg` | function | `src/canything/runtime/cas.c:727` | `const char *cas_arg(CasCtx *ctx, size_t i)` |
| `cas_arg_is_undefined` | function | `src/canything/runtime/cas.c:732` | `int cas_arg_is_undefined(CasCtx *ctx, size_t i)` |
| `cas_argc` | function | `src/canything/runtime/cas.c:723` | `size_t cas_argc(CasCtx *ctx)` |
| `cas_array_len` | function | `src/canything/runtime/cas.c:842` | `size_t cas_array_len(CasCtx *ctx, size_t i)` |
| `cas_bool` | function | `src/canything/runtime/cas.c:803` | `int cas_bool(CasCtx *ctx, size_t i, int *out)` |
| `cas_call` | function | `src/canything/runtime/cas.c:952` | `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))` |
| `cas_ctx_new` | function | `src/canything/runtime/cas.c:128` | `CasCtx *cas_ctx_new(void *user)` |
| `cas_ctx_user` | function | `src/canything/runtime/cas.c:137` | `void *cas_ctx_user(CasCtx *ctx)` |
| `cas_double` | function | `src/canything/runtime/cas.c:785` | `int cas_double(CasCtx *ctx, size_t i, double *out)` |
| `cas_double_array` | function | `src/canything/runtime/cas.c:881` | `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)` |
| `cas_dup` | function | `src/canything/runtime/cas.c:163` | `char *cas_dup(CasCtx *ctx, const char *text)` |
| `cas_dupn` | function | `src/canything/runtime/cas.c:155` | `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)` |
| `cas_fn` | function | `src/canything/runtime/cas.c:725` | `const char *cas_fn(CasCtx *ctx)` |
| `cas_infinity` | function | `src/canything/runtime/cas.c:897` | `double cas_infinity(void)` |
| `cas_int` | function | `src/canything/runtime/cas.c:754` | `int cas_int(CasCtx *ctx, size_t i, long long *out)` |
| `cas_int_array` | function | `src/canything/runtime/cas.c:865` | `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)` |
| `cas_json_free` | function | `src/canything/runtime/cas.c:528` | `void cas_json_free(CasValue *value)` |
| `cas_json_get` | function | `src/canything/runtime/cas.c:534` | `const CasValue *cas_json_get(const CasValue *object, const char *key)` |
| `cas_json_parse` | function | `src/canything/runtime/cas.c:505` | `CasValue *cas_json_parse(const char *text, size_t len, const char **err)` |
| `cas_json_write` | function | `src/canything/runtime/cas.c:693` | `char *cas_json_write(const CasValue *value, size_t *len)` |
| `cas_json_write_string` | function | `src/canything/runtime/cas.c:586` | `void cas_json_write_string(const char *text, size_t len,                            void (*sink)(...` |
| `cas_json_write_to` | function | `src/canything/runtime/cas.c:684` | `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),        ...` |
| `cas_nan` | function | `src/canything/runtime/cas.c:896` | `double cas_nan(void)` |
| `cas_panic` | function | `src/canything/runtime/cas.c:948` | `void cas_panic(CasCtx *ctx, const char *message)` |
| `cas_return` | function | `src/canything/runtime/cas.c:906` | `void cas_return(CasCtx *ctx, const char *json)` |
| `cas_return_bool` | function | `src/canything/runtime/cas.c:933` | `void cas_return_bool(CasCtx *ctx, int value)` |
| `cas_return_double` | function | `src/canything/runtime/cas.c:926` | `void cas_return_double(CasCtx *ctx, double value)` |
| `cas_return_int` | function | `src/canything/runtime/cas.c:919` | `void cas_return_int(CasCtx *ctx, long long value)` |
| `cas_return_null` | function | `src/canything/runtime/cas.c:937` | `void cas_return_null(CasCtx *ctx)` |
| `cas_return_str` | function | `src/canything/runtime/cas.c:908` | `void cas_return_str(CasCtx *ctx, const char *text)` |
| `cas_str` | function | `src/canything/runtime/cas.c:740` | `const char *cas_str(CasCtx *ctx, size_t i)` |
| `cas_str_array` | function | `src/canything/runtime/cas.c:848` | `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)` |
| `cas_take` | function | `src/canything/runtime/cas.c:168` | `const char *cas_take(CasCtx *ctx, const void *text, size_t len)` |
| `cas_throw` | function | `src/canything/runtime/cas.c:939` | `void cas_throw(CasCtx *ctx, const char *type, const char *message)` |
| `dup_n` | function | `src/canything/runtime/cas.c:230` | `static char *dup_n(const char *s, size_t n)` |
| `hex4` | function | `src/canything/runtime/cas.c:192` | `static int hex4(Parser *ps, unsigned *out)` |
| `parse_string_raw` | function | `src/canything/runtime/cas.c:238` | `static char *parse_string_raw(Parser *ps, size_t *len_out)` |
| `parse_value` | function | `src/canything/runtime/cas.c:341` | `static CasValue *parse_value(Parser *ps, int depth)` |
| `push_item` | function | `src/canything/runtime/cas.c:322` | `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)` |
| `put_utf8` | function | `src/canything/runtime/cas.c:207` | `static size_t put_utf8(char *dst, unsigned cp)` |
| `read_line` | function | `src/canything/runtime/cas.c:706` | `static int read_line(FILE *in, Buf *line)` |
| `skip_ws` | function | `src/canything/runtime/cas.c:186` | `static void skip_ws(Parser *ps)` |
| `valid_utf8` | function | `src/canything/runtime/cas.c:545` | `static int valid_utf8(const unsigned char *s, size_t len, size_t *step)` |
| `value_clear` | function | `src/canything/runtime/cas.c:512` | `static void value_clear(CasValue *value)` |
| `value_new` | function | `src/canything/runtime/cas.c:316` | `static CasValue *value_new(CasKind kind)` |
| `write_number` | function | `src/canything/runtime/cas.c:632` | `static void write_number(Buf *b, double d, const char *raw)` |
| `write_value` | function | `src/canything/runtime/cas.c:657` | `static void write_value(Buf *b, const CasValue *v)` |
| `CAS_H` | macro | `src/canything/runtime/cas.h:19` | `#define CAS_H` |
| `CasCtx` | variable | `src/canything/runtime/cas.h:25` | `extern "C" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;` |
| `CasCtx` | type_alias | `src/canything/runtime/cas.h:29` | `typedef struct CasCtx CasCtx;` |
| `CasValue` | type_alias | `src/canything/runtime/cas.h:86` | `typedef struct CasValue CasValue;` |
| `CasValue` | struct | `src/canything/runtime/cas.h:88` | `` |
| `cas_alloc` | function | `src/canything/runtime/cas.h:76` | `void *cas_alloc(CasCtx *ctx, size_t n);` |
| `cas_arg` | function | `src/canything/runtime/cas.h:44` | `const char *cas_arg(CasCtx *ctx, size_t i);` |
| `cas_arg_is_undefined` | function | `src/canything/runtime/cas.h:45` | `int cas_arg_is_undefined(CasCtx *ctx, size_t i);` |
| `cas_argc` | function | `src/canything/runtime/cas.h:40` | `size_t cas_argc(CasCtx *ctx);` |
| `cas_array_len` | function | `src/canything/runtime/cas.h:52` | `size_t cas_array_len(CasCtx *ctx, size_t i);` |
| `cas_bool` | function | `src/canything/runtime/cas.h:49` | `int cas_bool(CasCtx *ctx, size_t i, int *out);` |
| `cas_call` | function | `src/canything/runtime/cas.h:36` | `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));` |
| `cas_ctx_new` | function | `src/canything/runtime/cas.h:32` | `CasCtx *cas_ctx_new(void *user);` |
| `cas_ctx_user` | function | `src/canything/runtime/cas.h:33` | `void *cas_ctx_user(CasCtx *ctx);` |
| `cas_double` | function | `src/canything/runtime/cas.h:48` | `int cas_double(CasCtx *ctx, size_t i, double *out);` |
| `cas_double_array` | function | `src/canything/runtime/cas.h:55` | `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);` |
| `cas_dup` | function | `src/canything/runtime/cas.h:78` | `char *cas_dup(CasCtx *ctx, const char *text);` |
| `cas_dupn` | function | `src/canything/runtime/cas.h:79` | `char *cas_dupn(CasCtx *ctx, const char *text, size_t len);` |
| `cas_fn` | function | `src/canything/runtime/cas.h:42` | `const char *cas_fn(CasCtx *ctx);` |
| `cas_infinity` | function | `src/canything/runtime/cas.h:81` | `double cas_infinity(void);` |
| `cas_int` | function | `src/canything/runtime/cas.h:47` | `int cas_int(CasCtx *ctx, size_t i, long long *out);` |
| `cas_int_array` | function | `src/canything/runtime/cas.h:54` | `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);` |
| `cas_json_free` | function | `src/canything/runtime/cas.h:103` | `void cas_json_free(CasValue *value);` |
| `cas_json_get` | function | `src/canything/runtime/cas.h:105` | `const CasValue *cas_json_get(const CasValue *object, const char *key);` |
| `cas_json_parse` | function | `src/canything/runtime/cas.h:102` | `CasValue *cas_json_parse(const char *text, size_t len, const char **err);` |
| `cas_json_write` | function | `src/canything/runtime/cas.h:107` | `char *cas_json_write(const CasValue *value, size_t *len);` |
| `cas_json_write_string` | function | `src/canything/runtime/cas.h:111` | `void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);` |
| `cas_json_write_to` | function | `src/canything/runtime/cas.h:108` | `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);` |
| `cas_nan` | function | `src/canything/runtime/cas.h:80` | `double cas_nan(void);` |
| `cas_panic` | function | `src/canything/runtime/cas.h:71` | `void cas_panic(CasCtx *ctx, const char *message);` |
| `cas_return` | function | `src/canything/runtime/cas.h:63` | `void cas_return(CasCtx *ctx, const char *json);` |
| `cas_return_bool` | function | `src/canything/runtime/cas.h:67` | `void cas_return_bool(CasCtx *ctx, int value);` |
| `cas_return_double` | function | `src/canything/runtime/cas.h:66` | `void cas_return_double(CasCtx *ctx, double value);` |
| `cas_return_int` | function | `src/canything/runtime/cas.h:65` | `void cas_return_int(CasCtx *ctx, long long value);` |
| `cas_return_null` | function | `src/canything/runtime/cas.h:68` | `void cas_return_null(CasCtx *ctx);` |
| `cas_return_str` | function | `src/canything/runtime/cas.h:64` | `void cas_return_str(CasCtx *ctx, const char *text);` |
| `cas_str` | function | `src/canything/runtime/cas.h:46` | `const char *cas_str(CasCtx *ctx, size_t i);` |
| `cas_str_array` | function | `src/canything/runtime/cas.h:53` | `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);` |
| `cas_take` | function | `src/canything/runtime/cas.h:61` | `const char *cas_take(CasCtx *ctx, const void *text, size_t len);` |
| `cas_throw` | function | `src/canything/runtime/cas.h:70` | `void cas_throw(CasCtx *ctx, const char *type, const char *message);` |
| `selftest` | function | `src/canything/selftest.py:89` | `def selftest(verbose)` |
| `is_marker` | function | `src/canything/values.py:36` | `def is_marker(value)` |
| `kind` | function | `src/canything/values.py:53` | `def kind(value)` |
| `number` | function | `src/canything/values.py:49` | `def number(text)` |
| `undefined` | function | `src/canything/values.py:45` | `def undefined()` |
| `_limit_resources` | function | `src/canything/worker.py:23` | `def _limit_resources()` |
| `main` | function | `src/canything/worker.py:39` | `def main(argv)` |
| `_opts` | function | `tests/test_canything.py:55` | `def _opts()` |
| `_param` | function | `tests/test_canything.py:113` | `def _param(name, ty)` |
| `_write` | function | `tests/test_canything.py:150` | `def _write(path, text)` |
| `demo` | function | `tests/test_canything.py:227` | `def demo(tmp_path_factory)` |
| `test_analyze_c` | function | `tests/test_canything.py:178` | `def test_analyze_c(tmp_path)` |
| `test_analyze_python` | function | `tests/test_canything.py:156` | `def test_analyze_python(tmp_path)` |
| `test_bridge_writes_the_crate` | function | `tests/test_canything.py:238` | `def test_bridge_writes_the_crate(demo)` |
| `test_decode_markers` | function | `tests/test_canything.py:44` | `def test_decode_markers()` |
| `test_diff_fails_on_stubs` | function | `tests/test_canything.py:252` | `def test_diff_fails_on_stubs(demo)` |
| `test_diff_passes_on_a_correct_port` | function | `tests/test_canything.py:262` | `def test_diff_passes_on_a_correct_port(demo)` |
| `test_encode_markers` | function | `tests/test_canything.py:36` | `def test_encode_markers()` |
| `test_error_class_must_match` | function | `tests/test_canything.py:82` | `def test_error_class_must_match()` |
| `test_error_text_under_messages` | function | `tests/test_canything.py:90` | `def test_error_text_under_messages()` |
| `test_float_tolerance` | function | `tests/test_canything.py:64` | `def test_float_tolerance()` |
| `test_gate_catches_a_wrong_port` | function | `tests/test_canything.py:280` | `def test_gate_catches_a_wrong_port(demo)` |
| `test_gate_passes_on_a_correct_port` | function | `tests/test_canything.py:272` | `def test_gate_passes_on_a_correct_port(demo)` |
| `test_generator_avoids_duplicates` | function | `tests/test_canything.py:133` | `def test_generator_avoids_duplicates()` |
| `test_generator_is_deterministic` | function | `tests/test_canything.py:117` | `def test_generator_is_deterministic()` |
| `test_generator_pairs_lengths_with_arrays` | function | `tests/test_canything.py:126` | `def test_generator_pairs_lengths_with_arrays()` |
| `test_grouping_folds_indexes` | function | `tests/test_canything.py:103` | `def test_grouping_folds_indexes()` |
| `test_harness_builds` | function | `tests/test_canything.py:245` | `def test_harness_builds(demo)` |
| `test_key_order` | function | `tests/test_canything.py:76` | `def test_key_order()` |
| `test_nan_and_negative_zero` | function | `tests/test_canything.py:70` | `def test_nan_and_negative_zero()` |
| `test_numbers_match_by_value` | function | `tests/test_canything.py:59` | `def test_numbers_match_by_value()` |
| `test_perturb_changes_one_argument` | function | `tests/test_canything.py:139` | `def test_perturb_changes_one_argument()` |
| `test_raw_number_keeps_what_python_loses` | function | `tests/test_canything.py:30` | `def test_raw_number_keeps_what_python_loses()` |
| `test_raw_numbers_round_trip` | function | `tests/test_canything.py:25` | `def test_raw_numbers_round_trip()` |
| `test_recorded_cases_replay` | function | `tests/test_canything.py:288` | `def test_recorded_cases_replay(demo)` |
| `test_returned_where_recorded_threw` | function | `tests/test_canything.py:97` | `def test_returned_where_recorded_threw()` |
