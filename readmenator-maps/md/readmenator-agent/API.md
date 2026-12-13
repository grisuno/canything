# API

## example/c/textutil-py-c/cas.c
Depends on: `example/c/textutil-py-c/cas.h`
- `buf_init` (function) `example/c/textutil-py-c/cas.c:23` `static void buf_init(Buf *b)`
- `buf_free` (function) `example/c/textutil-py-c/cas.c:29` `static void buf_free(Buf *b)`
- `buf_grow` (function) `example/c/textutil-py-c/cas.c:34` `static int buf_grow(Buf *b, size_t extra)`
- `buf_putn` (function) `example/c/textutil-py-c/cas.c:46` `static int buf_putn(Buf *b, const char *s, size_t n)`
- `buf_puts` (function) `example/c/textutil-py-c/cas.c:54` `static int buf_puts(Buf *b, const char *s)`
- `buf_putc` (function) `example/c/textutil-py-c/cas.c:56` `static int buf_putc(Buf *b, char c)`
- `buf_printf` (function) `example/c/textutil-py-c/cas.c:58` `static int buf_printf(Buf *b, const char *fmt, ...)`
- `arena_free` (function) `example/c/textutil-py-c/cas.c:105` `static void arena_free(CasCtx *ctx)`
- `arena_check` (function) `example/c/textutil-py-c/cas.c:117` `static const char *arena_check(CasCtx *ctx)` -- }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next = e->next...
- `cas_ctx_new` (function) `example/c/textutil-py-c/cas.c:128` `CasCtx *cas_ctx_new(void *user)`
- `cas_ctx_user` (function) `example/c/textutil-py-c/cas.c:137` `void *cas_ctx_user(CasCtx *ctx)`
- `cas_alloc` (function) `example/c/textutil-py-c/cas.c:139` `void *cas_alloc(CasCtx *ctx, size_t n)`
- `cas_dupn` (function) `example/c/textutil-py-c/cas.c:155` `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)`
- `cas_dup` (function) `example/c/textutil-py-c/cas.c:163` `char *cas_dup(CasCtx *ctx, const char *text)`
- `cas_take` (function) `example/c/textutil-py-c/cas.c:168` `const char *cas_take(CasCtx *ctx, const void *text, size_t len)`
- `skip_ws` (function) `example/c/textutil-py-c/cas.c:186` `static void skip_ws(Parser *ps)`
- `hex4` (function) `example/c/textutil-py-c/cas.c:192` `static int hex4(Parser *ps, unsigned *out)`
- `put_utf8` (function) `example/c/textutil-py-c/cas.c:207` `static size_t put_utf8(char *dst, unsigned cp)`
- `dup_n` (function) `example/c/textutil-py-c/cas.c:230` `static char *dup_n(const char *s, size_t n)`
- `parse_string_raw` (function) `example/c/textutil-py-c/cas.c:238` `static char *parse_string_raw(Parser *ps, size_t *len_out)`
- `value_new` (function) `example/c/textutil-py-c/cas.c:316` `static CasValue *value_new(CasKind kind)`
- `push_item` (function) `example/c/textutil-py-c/cas.c:322` `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)`
- `parse_value` (function) `example/c/textutil-py-c/cas.c:341` `static CasValue *parse_value(Parser *ps, int depth)`
- `cas_json_parse` (function) `example/c/textutil-py-c/cas.c:505` `CasValue *cas_json_parse(const char *text, size_t len, const char **err)`
- `value_clear` (function) `example/c/textutil-py-c/cas.c:512` `static void value_clear(CasValue *value)`
- `cas_json_free` (function) `example/c/textutil-py-c/cas.c:528` `void cas_json_free(CasValue *value)`
- `cas_json_get` (function) `example/c/textutil-py-c/cas.c:534` `const CasValue *cas_json_get(const CasValue *object, const char *key)`
- `valid_utf8` (function) `example/c/textutil-py-c/cas.c:545` `static int valid_utf8(const unsigned char *s, size_t len, size_t *step)`
- `cas_json_write_string` (function) `example/c/textutil-py-c/cas.c:586` `void cas_json_write_string(const char *text, size_t len,
                           void (*sink)(...`
- `buf_sink` (function) `example/c/textutil-py-c/cas.c:628` `static void buf_sink(void *user, const char *data, size_t len)`
- `write_number` (function) `example/c/textutil-py-c/cas.c:632` `static void write_number(Buf *b, double d, const char *raw)`
- `write_value` (function) `example/c/textutil-py-c/cas.c:657` `static void write_value(Buf *b, const CasValue *v)`
- `cas_json_write_to` (function) `example/c/textutil-py-c/cas.c:684` `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),
       ...`
- `cas_json_write` (function) `example/c/textutil-py-c/cas.c:693` `char *cas_json_write(const CasValue *value, size_t *len)`
- `read_line` (function) `example/c/textutil-py-c/cas.c:706` `static int read_line(FILE *in, Buf *line)`
- `arg_text` (function) `example/c/textutil-py-c/cas.c:719` `static const char *arg_text(const CasValue *v)`
- `cas_argc` (function) `example/c/textutil-py-c/cas.c:723` `size_t cas_argc(CasCtx *ctx)`
- `cas_fn` (function) `example/c/textutil-py-c/cas.c:725` `const char *cas_fn(CasCtx *ctx)`
- `cas_arg` (function) `example/c/textutil-py-c/cas.c:727` `const char *cas_arg(CasCtx *ctx, size_t i)`
- `cas_arg_is_undefined` (function) `example/c/textutil-py-c/cas.c:732` `int cas_arg_is_undefined(CasCtx *ctx, size_t i)`
- `cas_str` (function) `example/c/textutil-py-c/cas.c:740` `const char *cas_str(CasCtx *ctx, size_t i)`
- `cas_int` (function) `example/c/textutil-py-c/cas.c:754` `int cas_int(CasCtx *ctx, size_t i, long long *out)`
- `cas_double` (function) `example/c/textutil-py-c/cas.c:785` `int cas_double(CasCtx *ctx, size_t i, double *out)`
- `cas_bool` (function) `example/c/textutil-py-c/cas.c:803` `int cas_bool(CasCtx *ctx, size_t i, int *out)`
- `array_items` (function) `example/c/textutil-py-c/cas.c:829` `static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)` -- The items of argument i: the array itself, or the array inside a * {"$set": [...]} marker.
- `cas_array_len` (function) `example/c/textutil-py-c/cas.c:842` `size_t cas_array_len(CasCtx *ctx, size_t i)`
- `cas_str_array` (function) `example/c/textutil-py-c/cas.c:848` `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_int_array` (function) `example/c/textutil-py-c/cas.c:865` `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_double_array` (function) `example/c/textutil-py-c/cas.c:881` `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_nan` (function) `example/c/textutil-py-c/cas.c:896` `double cas_nan(void)`
- `cas_infinity` (function) `example/c/textutil-py-c/cas.c:897` `double cas_infinity(void)`
- `answer_raw` (function) `example/c/textutil-py-c/cas.c:899` `static void answer_raw(CasCtx *ctx, const char *json)`
- `cas_return` (function) `example/c/textutil-py-c/cas.c:906` `void cas_return(CasCtx *ctx, const char *json)`
- `cas_return_str` (function) `example/c/textutil-py-c/cas.c:908` `void cas_return_str(CasCtx *ctx, const char *text)`
- `cas_return_int` (function) `example/c/textutil-py-c/cas.c:919` `void cas_return_int(CasCtx *ctx, long long value)`
- `cas_return_double` (function) `example/c/textutil-py-c/cas.c:926` `void cas_return_double(CasCtx *ctx, double value)`
- `cas_return_bool` (function) `example/c/textutil-py-c/cas.c:933` `void cas_return_bool(CasCtx *ctx, int value)`
- `cas_return_null` (function) `example/c/textutil-py-c/cas.c:937` `void cas_return_null(CasCtx *ctx)`
- `cas_throw` (function) `example/c/textutil-py-c/cas.c:939` `void cas_throw(CasCtx *ctx, const char *type, const char *message)`
- `cas_panic` (function) `example/c/textutil-py-c/cas.c:948` `void cas_panic(CasCtx *ctx, const char *message)`
- `cas_call` (function) `example/c/textutil-py-c/cas.c:952` `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))`

## example/c/textutil-py-c/cas.h
Imported by: `example/c/textutil-py-c/cas.c`, `example/c/textutil-py-c/port.h`
- `cas_ctx_new` (function) `example/c/textutil-py-c/cas.h:32` `CasCtx *cas_ctx_new(void *user);`
- `cas_ctx_user` (function) `example/c/textutil-py-c/cas.h:33` `void *cas_ctx_user(CasCtx *ctx);`
- `cas_call` (function) `example/c/textutil-py-c/cas.h:36` `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));` -- Runs one call: reads it from `in`, answers on `out`.
- `cas_argc` (function) `example/c/textutil-py-c/cas.h:40` `size_t cas_argc(CasCtx *ctx);`
- `cas_fn` (function) `example/c/textutil-py-c/cas.h:42` `const char *cas_fn(CasCtx *ctx);` -- Runs one call: reads it from `in`, answers on `out`.
- `cas_arg` (function) `example/c/textutil-py-c/cas.h:44` `const char *cas_arg(CasCtx *ctx, size_t i);` -- Runs one call: reads it from `in`, answers on `out`.
- `cas_arg_is_undefined` (function) `example/c/textutil-py-c/cas.h:45` `int cas_arg_is_undefined(CasCtx *ctx, size_t i);`
- `cas_str` (function) `example/c/textutil-py-c/cas.h:46` `const char *cas_str(CasCtx *ctx, size_t i);`
- `cas_int` (function) `example/c/textutil-py-c/cas.h:47` `int cas_int(CasCtx *ctx, size_t i, long long *out);`
- `cas_double` (function) `example/c/textutil-py-c/cas.h:48` `int cas_double(CasCtx *ctx, size_t i, double *out);`
- `cas_bool` (function) `example/c/textutil-py-c/cas.h:49` `int cas_bool(CasCtx *ctx, size_t i, int *out);`
- `cas_array_len` (function) `example/c/textutil-py-c/cas.h:52` `size_t cas_array_len(CasCtx *ctx, size_t i);` -- Array arguments: the recorded JSON array converted to a C array in the * call's arena; *len holds its length.
- `cas_str_array` (function) `example/c/textutil-py-c/cas.h:53` `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_int_array` (function) `example/c/textutil-py-c/cas.h:54` `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_double_array` (function) `example/c/textutil-py-c/cas.h:55` `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_take` (function) `example/c/textutil-py-c/cas.h:61` `const char *cas_take(CasCtx *ctx, const void *text, size_t len);` -- Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the...
- `cas_return` (function) `example/c/textutil-py-c/cas.h:63` `void cas_return(CasCtx *ctx, const char *json);` -- Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the...
- `cas_return_str` (function) `example/c/textutil-py-c/cas.h:64` `void cas_return_str(CasCtx *ctx, const char *text);`
- `cas_return_int` (function) `example/c/textutil-py-c/cas.h:65` `void cas_return_int(CasCtx *ctx, long long value);`
- `cas_return_double` (function) `example/c/textutil-py-c/cas.h:66` `void cas_return_double(CasCtx *ctx, double value);`
- `cas_return_bool` (function) `example/c/textutil-py-c/cas.h:67` `void cas_return_bool(CasCtx *ctx, int value);`
- `cas_return_null` (function) `example/c/textutil-py-c/cas.h:68` `void cas_return_null(CasCtx *ctx);`
- `cas_throw` (function) `example/c/textutil-py-c/cas.h:70` `void cas_throw(CasCtx *ctx, const char *type, const char *message);` -- Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the...
- `cas_panic` (function) `example/c/textutil-py-c/cas.h:71` `void cas_panic(CasCtx *ctx, const char *message);`
- `cas_alloc` (function) `example/c/textutil-py-c/cas.h:76` `void *cas_alloc(CasCtx *ctx, size_t n);` -- /* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void...
- `cas_dup` (function) `example/c/textutil-py-c/cas.h:78` `char *cas_dup(CasCtx *ctx, const char *text);` -- void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void...
- `cas_dupn` (function) `example/c/textutil-py-c/cas.h:79` `char *cas_dupn(CasCtx *ctx, const char *text, size_t len);`
- `cas_nan` (function) `example/c/textutil-py-c/cas.h:80` `double cas_nan(void);`
- `cas_infinity` (function) `example/c/textutil-py-c/cas.h:81` `double cas_infinity(void);`
- `cas_json_parse` (function) `example/c/textutil-py-c/cas.h:102` `CasValue *cas_json_parse(const char *text, size_t len, const char **err);` -- struct CasValue { CasKind kind; int boolean; double number; /* numbers as written, so integers beyond a double...
- `cas_json_free` (function) `example/c/textutil-py-c/cas.h:103` `void cas_json_free(CasValue *value);`
- `cas_json_get` (function) `example/c/textutil-py-c/cas.h:105` `const CasValue *cas_json_get(const CasValue *object, const char *key);` -- double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len...
- `cas_json_write` (function) `example/c/textutil-py-c/cas.h:107` `char *cas_json_write(const CasValue *value, size_t *len);` -- char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object...
- `cas_json_write_to` (function) `example/c/textutil-py-c/cas.h:108` `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);`
- `cas_json_write_string` (function) `example/c/textutil-py-c/cas.h:111` `void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);` -- char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and...

## example/c/textutil-py-c/harness.c
Depends on: `example/c/textutil-py-c/port.h`
- `dispatch` (function) `example/c/textutil-py-c/harness.c:8` `static int dispatch(CasCtx *ctx)`
- `main` (function) `example/c/textutil-py-c/harness.c:31` `int main(void)`

## example/c/textutil-py-c/port.c
Depends on: `example/c/textutil-py-c/port.h`
- `has_at` (function) `example/c/textutil-py-c/port.c:6` `int has_at(CasCtx *ctx, const char *text)`
- `clamp` (function) `example/c/textutil-py-c/port.c:11` `long long clamp(CasCtx *ctx, long long value, long long low, long long high)`
- `decode` (function) `example/c/textutil-py-c/port.c:19` `static unsigned decode(const unsigned char *p, size_t *len)` -- int has_at(CasCtx *ctx, const char *text) { (void)ctx; return text && strchr(text, '@') != NULL; } long long...
- `is_space` (function) `example/c/textutil-py-c/port.c:30` `static int is_space(unsigned cp)` -- } /* One UTF-8 code point at p, its bytes in *len. static unsigned decode(const unsigned char *p, size_t *len) {...
- `initials` (function) `example/c/textutil-py-c/port.c:42` `const char *initials(CasCtx *ctx, const char *name)`

## example/c/textutil-py-c/port.h
Depends on: `example/c/textutil-py-c/cas.h`
Imported by: `example/c/textutil-py-c/harness.c`, `example/c/textutil-py-c/port.c`
- `has_at` (function) `example/c/textutil-py-c/port.h:8` `int has_at(CasCtx *ctx, const char * text);` -- /* port.h - generated by canything bridge.
- `clamp` (function) `example/c/textutil-py-c/port.h:10` `long long clamp(CasCtx *ctx, long long value, long long low, long long high);` -- /* port.h - generated by canything bridge.
- `initials` (function) `example/c/textutil-py-c/port.h:12` `const char * initials(CasCtx *ctx, const char * name);` -- /* port.h - generated by canything bridge.

## example/textutil.py
- `has_at` (function) `example/textutil.py:4` `def has_at(text)` -- True when text contains an @.
- `clamp` (function) `example/textutil.py:9` `def clamp(value, low, high)` -- value kept between low and high.
- `initials` (function) `example/textutil.py:18` `def initials(name)` -- The first character of each word: "ada lovelace" -> "al".

## src/canything/bridge.py
Depends on: `src/canything/manifest.py`
Imported by: `src/canything/cworker.py`, `src/canything/gate.py`, `src/canything/harness.py`, `src/canything/record.py`
- `Manifest.load` (method) `src/canything/bridge.py:40` `def load(cls, crate_dir)`
- `Manifest.save` (method) `src/canything/bridge.py:51` `def save(self, crate_dir)`
- `Manifest.export_names` (method) `src/canything/bridge.py:72` `def export_names(self)`
- `runtime_dir` (function) `src/canything/bridge.py:76` `def runtime_dir()`
- `make_crate` (function) `src/canything/bridge.py:80` `def make_crate(root, unit, out, name)`
- `c_ident` (function) `src/canything/bridge.py:114` `def c_ident(name)`
- `render_header` (function) `src/canything/bridge.py:131` `def render_header(manifest)`
- `render_port_stubs` (function) `src/canything/bridge.py:175` `def render_port_stubs(manifest)`
- `render_harness` (function) `src/canything/bridge.py:281` `def render_harness(manifest)`
- `render_makefile` (function) `src/canything/bridge.py:338` `def render_makefile(crate_name)`

## src/canything/casvals.py
Imported by: `src/canything/cli.py`, `src/canything/codec.py`, `src/canything/compare.py`, `src/canything/gate.py`, `src/canything/harness.py`, `src/canything/record.py`, `tests/test_canything.py`
- `RawNumber.__init__` (method) `src/canything/casvals.py:25` `def __init__(self, text)`
- `RawNumber.value` (method) `src/canything/casvals.py:29` `def value(self)`
- `loads` (function) `src/canything/casvals.py:52` `def loads(text)`
- `dumps` (function) `src/canything/casvals.py:57` `def dumps(value)`
- `plain` (function) `src/canything/casvals.py:95` `def plain(value)` -- The value as ordinary Python (RawNumber becomes int or float).

## src/canything/cli.py
Depends on: `src/canything/casvals.py`
- `main` (function) `src/canything/cli.py:28` `def main(argv)`

## src/canything/codec.py
Depends on: `src/canything/casvals.py`
- `encode` (function) `src/canything/codec.py:16` `def encode(value)` -- A Python value as a recording holds it.
- `decode` (function) `src/canything/codec.py:44` `def decode(value)` -- A recorded argument back to the Python value a call receives.
- `call_line` (function) `src/canything/codec.py:70` `def call_line(case)`

## src/canything/compare.py
Depends on: `src/canything/casvals.py`
- `Diff.line` (method) `src/canything/compare.py:42` `def line(self)`
- `show` (function) `src/canything/compare.py:46` `def show(value, limit)`
- `compare_values` (function) `src/canything/compare.py:81` `def compare_values(expected, actual, path, diffs, opts)`
- `compare_call` (function) `src/canything/compare.py:215` `def compare_call(expected, actual, opts)` -- Compares one recorded case's answer (``ok`` or ``error``) with the port's.
- `group_id` (function) `src/canything/compare.py:270` `def group_id(diff)` -- A stable id for the likely cause of a difference, so cases from one bug share a group: the cause, and where it...
- `group` (function) `src/canything/compare.py:287` `def group(diffs)`
- `same` (function) `src/canything/compare.py:300` `def same(expected, actual, opts)`
- `record_key` (function) `src/canything/compare.py:306` `def record_key(case)` -- The identity of a recorded call: function, class and arguments.
- `plain_answer` (function) `src/canything/compare.py:312` `def plain_answer(case)`

## src/canything/cworker.py
Depends on: `src/canything/bridge.py`, `src/canything/record.py`
Imported by: `src/canything/record.py`
- `main` (function) `src/canything/cworker.py:22` `def main(argv)`
- `decode_c_string` (function) `src/canything/cworker.py:142` `def decode_c_string(data)` -- Bytes as the C harness prints them: valid UTF-8 kept, one U+FFFD per byte that is not part of a valid sequence.

## src/canything/gate.py
Depends on: `src/canything/bridge.py`, `src/canything/casvals.py`, `src/canything/record.py`
- `Check.__init__` (method) `src/canything/gate.py:31` `def __init__(self, name)`
- `Check.fail` (method) `src/canything/gate.py:36` `def fail(self, note)`
- `Check.note` (method) `src/canything/gate.py:40` `def note(self, text)`
- `gate` (function) `src/canything/gate.py:44` `def gate(manifest, crate_dir, held_out, accept_known)`

## src/canything/generate.py
- `Param.__init__` (method) `src/canything/generate.py:59` `def __init__(self, name, ts_type)`
- `Param.from_manifest` (method) `src/canything/generate.py:64` `def from_manifest(cls, param)`
- `split_type` (function) `src/canything/generate.py:69` `def split_type(text)` -- Splits a union type at its top-level ``|`` or ``,``.
- `base_of` (function) `src/canything/generate.py:90` `def base_of(text)`
- `kind_of` (function) `src/canything/generate.py:99` `def kind_of(text)`
- `generate` (function) `src/canything/generate.py:137` `def generate(param_type, rng, traps)` -- One value of the declared type.
- `wrong_shape` (function) `src/canything/generate.py:175` `def wrong_shape(rng)`
- `cases_for` (function) `src/canything/generate.py:179` `def cases_for(name, params, count, seed_extra)` -- `count` calls for one function: generated calls, then traps.
- `pair_lengths` (function) `src/canything/generate.py:208` `def pair_lengths(args, params)` -- A length parameter (`n`, `len`, `count`) takes the length of the array before it, so a pointer and its length agree...
- `traps_for` (function) `src/canything/generate.py:227` `def traps_for(param_type)`
- `traps_of` (function) `src/canything/generate.py:231` `def traps_of(param_type)`
- `perturb` (function) `src/canything/generate.py:242` `def perturb(args, rng)` -- A recorded call with one argument changed (for gate's held-out step).

## src/canything/harness.py
Depends on: `src/canything/bridge.py`, `src/canything/casvals.py`, `src/canything/record.py`
- `build` (function) `src/canything/harness.py:25` `def build(crate_dir, quiet)`
- `Replayer.__init__` (method) `src/canything/harness.py:44` `def __init__(self, binary, cwd, timeout)`
- `apply` (function) `src/canything/harness.py:61` `def apply()`
- `Replayer.start` (method) `src/canything/harness.py:69` `def start(self)`
- `Replayer.replays` (method) `src/canything/harness.py:86` `def replays(self, case)` -- The port's answer for one recorded call.
- `Replayer.close` (method) `src/canything/harness.py:116` `def close(self)`
- `replay` (function) `src/canything/harness.py:129` `def replay(crate_dir, cases)`
- `diff` (function) `src/canything/harness.py:145` `def diff(manifest, crate_dir, ignore_key_order, messages, float_tolerance, all_mismatches, group, show)`
- `plain` (function) `src/canything/harness.py:202` `def plain(v)`
- `known_failures` (function) `src/canything/harness.py:266` `def known_failures(crate_dir)`
- `bench` (function) `src/canything/harness.py:285` `def bench(manifest, crate_dir, min_ms)` -- Times the recorded cases on the original and on the port (through the harness, so the crossing is included).

## src/canything/manifest.py
Imported by: `src/canything/bridge.py`
- `Param.to_json` (method) `src/canything/manifest.py:42` `def to_json(self)`
- `Export.to_json` (method) `src/canything/manifest.py:56` `def to_json(self)`
- `Unit.score` (method) `src/canything/manifest.py:77` `def score(self)`
- `Analysis.unit_by_id` (method) `src/canything/manifest.py:88` `def unit_by_id(self, unit_id)`
- `detect_language` (function) `src/canything/manifest.py:111` `def detect_language(root)`
- `analyze` (function) `src/canything/manifest.py:125` `def analyze(root, language)`
- `c_type_for` (function) `src/canything/manifest.py:186` `def c_type_for(ts_type)` -- The C type a port parameter takes for a source-language type.
- `is_native_c_type` (function) `src/canything/manifest.py:219` `def is_native_c_type(c_type)`
- `pointee_of` (function) `src/canything/manifest.py:373` `def pointee_of(c_type)` -- The type a pointer points at, normalized (`const int *` -> `int`), or None when the type is not a pointer.

## src/canything/record.py
Depends on: `src/canything/bridge.py`, `src/canything/casvals.py`, `src/canything/cworker.py`
Imported by: `src/canything/cworker.py`, `src/canything/gate.py`, `src/canything/harness.py`
- `Recorder.__init__` (method) `src/canything/record.py:35` `def __init__(self, manifest, crate_dir)`
- `Recorder.load` (method) `src/canything/record.py:44` `def load(self)`
- `Recorder.load_in_process` (method) `src/canything/record.py:55` `def load_in_process(self)` -- Loads the original into this process, for timing: no memory or CPU limits, and a crash takes the caller down with it.
- `Recorder.close` (method) `src/canything/record.py:66` `def close(self)`
- `Recorder.call` (method) `src/canything/record.py:72` `def call(self, name, args, kwargs)`
- `_Worker.__init__` (method) `src/canything/record.py:116` `def __init__(self, path, crate)`
- `_Worker.start` (method) `src/canything/record.py:121` `def start(self)`
- `_Worker.call` (method) `src/canything/record.py:134` `def call(self, case)` -- The answer to one call, or None when the worker died on it.
- `_Worker.close` (method) `src/canything/record.py:157` `def close(self)`
- `_CInProcess.__init__` (method) `src/canything/record.py:219` `def __init__(self, manifest, crate_dir)`
- `_CInProcess.load` (method) `src/canything/record.py:225` `def load(self)`
- `_CInProcess.call` (method) `src/canything/record.py:231` `def call(self, name, args)`
- `record` (function) `src/canything/record.py:277` `def record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)`
- `profile` (function) `src/canything/record.py:370` `def profile(frame, event, arg)`
- `read_cases` (function) `src/canything/record.py:451` `def read_cases(crate_dir)`

## src/canything/runtime/cas.c
Depends on: `src/canything/runtime/cas.h`
- `buf_init` (function) `src/canything/runtime/cas.c:23` `static void buf_init(Buf *b)`
- `buf_free` (function) `src/canything/runtime/cas.c:29` `static void buf_free(Buf *b)`
- `buf_grow` (function) `src/canything/runtime/cas.c:34` `static int buf_grow(Buf *b, size_t extra)`
- `buf_putn` (function) `src/canything/runtime/cas.c:46` `static int buf_putn(Buf *b, const char *s, size_t n)`
- `buf_puts` (function) `src/canything/runtime/cas.c:54` `static int buf_puts(Buf *b, const char *s)`
- `buf_putc` (function) `src/canything/runtime/cas.c:56` `static int buf_putc(Buf *b, char c)`
- `buf_printf` (function) `src/canything/runtime/cas.c:58` `static int buf_printf(Buf *b, const char *fmt, ...)`
- `arena_free` (function) `src/canything/runtime/cas.c:105` `static void arena_free(CasCtx *ctx)`
- `arena_check` (function) `src/canything/runtime/cas.c:117` `static const char *arena_check(CasCtx *ctx)` -- }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next = e->next...
- `cas_ctx_new` (function) `src/canything/runtime/cas.c:128` `CasCtx *cas_ctx_new(void *user)`
- `cas_ctx_user` (function) `src/canything/runtime/cas.c:137` `void *cas_ctx_user(CasCtx *ctx)`
- `cas_alloc` (function) `src/canything/runtime/cas.c:139` `void *cas_alloc(CasCtx *ctx, size_t n)`
- `cas_dupn` (function) `src/canything/runtime/cas.c:155` `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)`
- `cas_dup` (function) `src/canything/runtime/cas.c:163` `char *cas_dup(CasCtx *ctx, const char *text)`
- `cas_take` (function) `src/canything/runtime/cas.c:168` `const char *cas_take(CasCtx *ctx, const void *text, size_t len)`
- `skip_ws` (function) `src/canything/runtime/cas.c:186` `static void skip_ws(Parser *ps)`
- `hex4` (function) `src/canything/runtime/cas.c:192` `static int hex4(Parser *ps, unsigned *out)`
- `put_utf8` (function) `src/canything/runtime/cas.c:207` `static size_t put_utf8(char *dst, unsigned cp)`
- `dup_n` (function) `src/canything/runtime/cas.c:230` `static char *dup_n(const char *s, size_t n)`
- `parse_string_raw` (function) `src/canything/runtime/cas.c:238` `static char *parse_string_raw(Parser *ps, size_t *len_out)`
- `value_new` (function) `src/canything/runtime/cas.c:316` `static CasValue *value_new(CasKind kind)`
- `push_item` (function) `src/canything/runtime/cas.c:322` `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)`
- `parse_value` (function) `src/canything/runtime/cas.c:341` `static CasValue *parse_value(Parser *ps, int depth)`
- `cas_json_parse` (function) `src/canything/runtime/cas.c:505` `CasValue *cas_json_parse(const char *text, size_t len, const char **err)`
- `value_clear` (function) `src/canything/runtime/cas.c:512` `static void value_clear(CasValue *value)`
- `cas_json_free` (function) `src/canything/runtime/cas.c:528` `void cas_json_free(CasValue *value)`
- `cas_json_get` (function) `src/canything/runtime/cas.c:534` `const CasValue *cas_json_get(const CasValue *object, const char *key)`
- `valid_utf8` (function) `src/canything/runtime/cas.c:545` `static int valid_utf8(const unsigned char *s, size_t len, size_t *step)`
- `cas_json_write_string` (function) `src/canything/runtime/cas.c:586` `void cas_json_write_string(const char *text, size_t len,
                           void (*sink)(...`
- `buf_sink` (function) `src/canything/runtime/cas.c:628` `static void buf_sink(void *user, const char *data, size_t len)`
- `write_number` (function) `src/canything/runtime/cas.c:632` `static void write_number(Buf *b, double d, const char *raw)`
- `write_value` (function) `src/canything/runtime/cas.c:657` `static void write_value(Buf *b, const CasValue *v)`
- `cas_json_write_to` (function) `src/canything/runtime/cas.c:684` `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),
       ...`
- `cas_json_write` (function) `src/canything/runtime/cas.c:693` `char *cas_json_write(const CasValue *value, size_t *len)`
- `read_line` (function) `src/canything/runtime/cas.c:706` `static int read_line(FILE *in, Buf *line)`
- `arg_text` (function) `src/canything/runtime/cas.c:719` `static const char *arg_text(const CasValue *v)`
- `cas_argc` (function) `src/canything/runtime/cas.c:723` `size_t cas_argc(CasCtx *ctx)`
- `cas_fn` (function) `src/canything/runtime/cas.c:725` `const char *cas_fn(CasCtx *ctx)`
- `cas_arg` (function) `src/canything/runtime/cas.c:727` `const char *cas_arg(CasCtx *ctx, size_t i)`
- `cas_arg_is_undefined` (function) `src/canything/runtime/cas.c:732` `int cas_arg_is_undefined(CasCtx *ctx, size_t i)`
- `cas_str` (function) `src/canything/runtime/cas.c:740` `const char *cas_str(CasCtx *ctx, size_t i)`
- `cas_int` (function) `src/canything/runtime/cas.c:754` `int cas_int(CasCtx *ctx, size_t i, long long *out)`
- `cas_double` (function) `src/canything/runtime/cas.c:785` `int cas_double(CasCtx *ctx, size_t i, double *out)`
- `cas_bool` (function) `src/canything/runtime/cas.c:803` `int cas_bool(CasCtx *ctx, size_t i, int *out)`
- `array_items` (function) `src/canything/runtime/cas.c:829` `static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)` -- The items of argument i: the array itself, or the array inside a * {"$set": [...]} marker.
- `cas_array_len` (function) `src/canything/runtime/cas.c:842` `size_t cas_array_len(CasCtx *ctx, size_t i)`
- `cas_str_array` (function) `src/canything/runtime/cas.c:848` `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_int_array` (function) `src/canything/runtime/cas.c:865` `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_double_array` (function) `src/canything/runtime/cas.c:881` `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_nan` (function) `src/canything/runtime/cas.c:896` `double cas_nan(void)`
- `cas_infinity` (function) `src/canything/runtime/cas.c:897` `double cas_infinity(void)`
- `answer_raw` (function) `src/canything/runtime/cas.c:899` `static void answer_raw(CasCtx *ctx, const char *json)`
- `cas_return` (function) `src/canything/runtime/cas.c:906` `void cas_return(CasCtx *ctx, const char *json)`
- `cas_return_str` (function) `src/canything/runtime/cas.c:908` `void cas_return_str(CasCtx *ctx, const char *text)`
- `cas_return_int` (function) `src/canything/runtime/cas.c:919` `void cas_return_int(CasCtx *ctx, long long value)`
- `cas_return_double` (function) `src/canything/runtime/cas.c:926` `void cas_return_double(CasCtx *ctx, double value)`
- `cas_return_bool` (function) `src/canything/runtime/cas.c:933` `void cas_return_bool(CasCtx *ctx, int value)`
- `cas_return_null` (function) `src/canything/runtime/cas.c:937` `void cas_return_null(CasCtx *ctx)`
- `cas_throw` (function) `src/canything/runtime/cas.c:939` `void cas_throw(CasCtx *ctx, const char *type, const char *message)`
- `cas_panic` (function) `src/canything/runtime/cas.c:948` `void cas_panic(CasCtx *ctx, const char *message)`
- `cas_call` (function) `src/canything/runtime/cas.c:952` `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))`

## src/canything/runtime/cas.h
Imported by: `src/canything/runtime/cas.c`
- `cas_ctx_new` (function) `src/canything/runtime/cas.h:32` `CasCtx *cas_ctx_new(void *user);`
- `cas_ctx_user` (function) `src/canything/runtime/cas.h:33` `void *cas_ctx_user(CasCtx *ctx);`
- `cas_call` (function) `src/canything/runtime/cas.h:36` `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));` -- Runs one call: reads it from `in`, answers on `out`.
- `cas_argc` (function) `src/canything/runtime/cas.h:40` `size_t cas_argc(CasCtx *ctx);`
- `cas_fn` (function) `src/canything/runtime/cas.h:42` `const char *cas_fn(CasCtx *ctx);` -- Runs one call: reads it from `in`, answers on `out`.
- `cas_arg` (function) `src/canything/runtime/cas.h:44` `const char *cas_arg(CasCtx *ctx, size_t i);` -- Runs one call: reads it from `in`, answers on `out`.
- `cas_arg_is_undefined` (function) `src/canything/runtime/cas.h:45` `int cas_arg_is_undefined(CasCtx *ctx, size_t i);`
- `cas_str` (function) `src/canything/runtime/cas.h:46` `const char *cas_str(CasCtx *ctx, size_t i);`
- `cas_int` (function) `src/canything/runtime/cas.h:47` `int cas_int(CasCtx *ctx, size_t i, long long *out);`
- `cas_double` (function) `src/canything/runtime/cas.h:48` `int cas_double(CasCtx *ctx, size_t i, double *out);`
- `cas_bool` (function) `src/canything/runtime/cas.h:49` `int cas_bool(CasCtx *ctx, size_t i, int *out);`
- `cas_array_len` (function) `src/canything/runtime/cas.h:52` `size_t cas_array_len(CasCtx *ctx, size_t i);` -- Array arguments: the recorded JSON array converted to a C array in the * call's arena; *len holds its length.
- `cas_str_array` (function) `src/canything/runtime/cas.h:53` `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_int_array` (function) `src/canything/runtime/cas.h:54` `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_double_array` (function) `src/canything/runtime/cas.h:55` `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_take` (function) `src/canything/runtime/cas.h:61` `const char *cas_take(CasCtx *ctx, const void *text, size_t len);` -- Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the...
- `cas_return` (function) `src/canything/runtime/cas.h:63` `void cas_return(CasCtx *ctx, const char *json);` -- Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the...
- `cas_return_str` (function) `src/canything/runtime/cas.h:64` `void cas_return_str(CasCtx *ctx, const char *text);`
- `cas_return_int` (function) `src/canything/runtime/cas.h:65` `void cas_return_int(CasCtx *ctx, long long value);`
- `cas_return_double` (function) `src/canything/runtime/cas.h:66` `void cas_return_double(CasCtx *ctx, double value);`
- `cas_return_bool` (function) `src/canything/runtime/cas.h:67` `void cas_return_bool(CasCtx *ctx, int value);`
- `cas_return_null` (function) `src/canything/runtime/cas.h:68` `void cas_return_null(CasCtx *ctx);`
- `cas_throw` (function) `src/canything/runtime/cas.h:70` `void cas_throw(CasCtx *ctx, const char *type, const char *message);` -- Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the...
- `cas_panic` (function) `src/canything/runtime/cas.h:71` `void cas_panic(CasCtx *ctx, const char *message);`
- `cas_alloc` (function) `src/canything/runtime/cas.h:76` `void *cas_alloc(CasCtx *ctx, size_t n);` -- /* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void...
- `cas_dup` (function) `src/canything/runtime/cas.h:78` `char *cas_dup(CasCtx *ctx, const char *text);` -- void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void...
- `cas_dupn` (function) `src/canything/runtime/cas.h:79` `char *cas_dupn(CasCtx *ctx, const char *text, size_t len);`
- `cas_nan` (function) `src/canything/runtime/cas.h:80` `double cas_nan(void);`
- `cas_infinity` (function) `src/canything/runtime/cas.h:81` `double cas_infinity(void);`
- `cas_json_parse` (function) `src/canything/runtime/cas.h:102` `CasValue *cas_json_parse(const char *text, size_t len, const char **err);` -- struct CasValue { CasKind kind; int boolean; double number; /* numbers as written, so integers beyond a double...
- `cas_json_free` (function) `src/canything/runtime/cas.h:103` `void cas_json_free(CasValue *value);`
- `cas_json_get` (function) `src/canything/runtime/cas.h:105` `const CasValue *cas_json_get(const CasValue *object, const char *key);` -- double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len...
- `cas_json_write` (function) `src/canything/runtime/cas.h:107` `char *cas_json_write(const CasValue *value, size_t *len);` -- char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object...
- `cas_json_write_to` (function) `src/canything/runtime/cas.h:108` `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);`
- `cas_json_write_string` (function) `src/canything/runtime/cas.h:111` `void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);` -- char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and...

## src/canything/selftest.py
- `selftest` (function) `src/canything/selftest.py:89` `def selftest(verbose)`

## src/canything/values.py
- `is_marker` (function) `src/canything/values.py:36` `def is_marker(value)` -- True when value is a one-key object naming a known marker.
- `undefined` (function) `src/canything/values.py:45` `def undefined()`
- `number` (function) `src/canything/values.py:49` `def number(text)`
- `kind` (function) `src/canything/values.py:53` `def kind(value)` -- A short name for the kind of a decoded value: the marker's name, or JSON's.

## src/canything/worker.py
- `main` (function) `src/canything/worker.py:39` `def main(argv)`
