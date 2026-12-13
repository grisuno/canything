# `example/c/textutil-py-c/cas.c`

> Source: [example/c/textutil-py-c/cas.c:1](../../example/c/textutil-py-c/cas.c#L1) | language `c` | coverage 32.6% | [API index](../index.md)

## Contents

- **Structs:** [`Buf`](#buf), [`ArenaEntry`](#arenaentry), [`CasCtx`](#casctx), [`Parser`](#parser)
- **Functions:** [`cas_ctx_new`](#cas_ctx_new), [`cas_ctx_user`](#cas_ctx_user), [`cas_alloc`](#cas_alloc), [`cas_dupn`](#cas_dupn), [`cas_dup`](#cas_dup), [`cas_take`](#cas_take), [`cas_json_parse`](#cas_json_parse), [`cas_json_free`](#cas_json_free), [`cas_json_get`](#cas_json_get), [`cas_json_write_string`](#cas_json_write_string), [`cas_json_write_to`](#cas_json_write_to), [`cas_json_write`](#cas_json_write), [`cas_argc`](#cas_argc), [`cas_fn`](#cas_fn), [`cas_arg`](#cas_arg), [`cas_arg_is_undefined`](#cas_arg_is_undefined), [`cas_str`](#cas_str), [`cas_int`](#cas_int), [`cas_double`](#cas_double), [`cas_bool`](#cas_bool), [`cas_array_len`](#cas_array_len), [`cas_str_array`](#cas_str_array), [`cas_int_array`](#cas_int_array), [`cas_double_array`](#cas_double_array), [`cas_nan`](#cas_nan), [`cas_infinity`](#cas_infinity), [`cas_return`](#cas_return), [`cas_return_str`](#cas_return_str), [`cas_return_int`](#cas_return_int), [`cas_return_double`](#cas_return_double), [`cas_return_bool`](#cas_return_bool), [`cas_return_null`](#cas_return_null), [`cas_throw`](#cas_throw), [`cas_panic`](#cas_panic), [`cas_call`](#cas_call)
- **Macros:** [`CAS_GUARD`](#cas_guard), [`CAS_GUARD_BYTE`](#cas_guard_byte), [`CAS_MAX_DEPTH`](#cas_max_depth)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Buf
    <<struct>> Buf
    class ArenaEntry
    <<struct>> ArenaEntry
    class CasCtx
    <<struct>> CasCtx
    class Parser
    <<struct>> Parser
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_example_c_textutil_py_c_cas_c__cas_dupn(["cas_dupn"])
    n_example_c_textutil_py_c_cas_c__cas_alloc(["cas_alloc"])
    n_example_c_textutil_py_c_cas_c__cas_dup(["cas_dup"])
    n_example_c_textutil_py_c_cas_c__cas_take(["cas_take"])
    n_example_c_textutil_py_c_cas_c__cas_arg_is_undefined(["cas_arg_is_undefined"])
    n_example_c_textutil_py_c_cas_c__cas_json_get(["cas_json_get"])
    n_example_c_textutil_py_c_cas_c__cas_str(["cas_str"])
    n_example_c_textutil_py_c_cas_c__cas_str_array(["cas_str_array"])
    n_example_c_textutil_py_c_cas_c__cas_int_array(["cas_int_array"])
    n_example_c_textutil_py_c_cas_c__cas_double_array(["cas_double_array"])
    n_example_c_textutil_py_c_cas_c__cas_return_str(["cas_return_str"])
    n_example_c_textutil_py_c_cas_c__cas_json_write_string(["cas_json_write_string"])
    n_example_c_textutil_py_c_cas_c__cas_panic(["cas_panic"])
    n_example_c_textutil_py_c_cas_c__cas_throw(["cas_throw"])
    n_example_c_textutil_py_c_cas_c__cas_call(["cas_call"])
    n_example_c_textutil_py_c_cas_c__cas_json_free(["cas_json_free"])
    n_example_c_textutil_py_c_cas_c__cas_json_parse(["cas_json_parse"])
    n_example_c_textutil_py_c_cas_c__cas_dupn --> n_example_c_textutil_py_c_cas_c__cas_alloc
    n_example_c_textutil_py_c_cas_c__cas_dup --> n_example_c_textutil_py_c_cas_c__cas_dupn
    n_example_c_textutil_py_c_cas_c__cas_take --> n_example_c_textutil_py_c_cas_c__cas_dupn
    n_example_c_textutil_py_c_cas_c__cas_arg_is_undefined --> n_example_c_textutil_py_c_cas_c__cas_json_get
    n_example_c_textutil_py_c_cas_c__cas_str --> n_example_c_textutil_py_c_cas_c__cas_json_get
    n_example_c_textutil_py_c_cas_c__cas_str --> n_example_c_textutil_py_c_cas_c__cas_take
    n_example_c_textutil_py_c_cas_c__cas_str_array --> n_example_c_textutil_py_c_cas_c__cas_alloc
    n_example_c_textutil_py_c_cas_c__cas_str_array --> n_example_c_textutil_py_c_cas_c__cas_take
    n_example_c_textutil_py_c_cas_c__cas_int_array --> n_example_c_textutil_py_c_cas_c__cas_alloc
    n_example_c_textutil_py_c_cas_c__cas_double_array --> n_example_c_textutil_py_c_cas_c__cas_alloc
    n_example_c_textutil_py_c_cas_c__cas_return_str --> n_example_c_textutil_py_c_cas_c__cas_json_write_string
    n_example_c_textutil_py_c_cas_c__cas_panic --> n_example_c_textutil_py_c_cas_c__cas_throw
    n_example_c_textutil_py_c_cas_c__cas_call --> n_example_c_textutil_py_c_cas_c__cas_json_free
    n_example_c_textutil_py_c_cas_c__cas_call --> n_example_c_textutil_py_c_cas_c__cas_json_get
    n_example_c_textutil_py_c_cas_c__cas_call --> n_example_c_textutil_py_c_cas_c__cas_json_parse
    n_example_c_textutil_py_c_cas_c__cas_call --> n_example_c_textutil_py_c_cas_c__cas_json_write_string
    n_example_c_textutil_py_c_cas_c__cas_call --> n_example_c_textutil_py_c_cas_c__cas_panic
```

## Structs

<a id="buf"></a>

### `Buf`

`struct` | [example/c/textutil-py-c/cas.c:17](../../example/c/textutil-py-c/cas.c#L17)

```c
typedef struct
```

---

<a id="arenaentry"></a>

### `ArenaEntry`

`struct` | [example/c/textutil-py-c/cas.c:86](../../example/c/textutil-py-c/cas.c#L86)

```c
typedef struct ArenaEntry
```

---

<a id="casctx"></a>

### `CasCtx`

`struct` | [example/c/textutil-py-c/cas.c:92](../../example/c/textutil-py-c/cas.c#L92)

```c
struct CasCtx
```

---

<a id="parser"></a>

### `Parser`

`struct` | [example/c/textutil-py-c/cas.c:180](../../example/c/textutil-py-c/cas.c#L180)

```c
typedef struct
```

---

## Functions

<a id="cas_ctx_new"></a>

### `cas_ctx_new`

`function` | [example/c/textutil-py-c/cas.c:128](../../example/c/textutil-py-c/cas.c#L128)

```c
CasCtx *cas_ctx_new(void *user)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `user` | `void *` |  |  |

**Returns:** `CasCtx *`

---

<a id="cas_ctx_user"></a>

### `cas_ctx_user`

`function` | [example/c/textutil-py-c/cas.c:137](../../example/c/textutil-py-c/cas.c#L137)

```c
void *cas_ctx_user(CasCtx *ctx)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

**Returns:** `void *`

---

<a id="cas_alloc"></a>

### `cas_alloc`

`function` | [example/c/textutil-py-c/cas.c:139](../../example/c/textutil-py-c/cas.c#L139)

```c
void *cas_alloc(CasCtx *ctx, size_t n)
```

Allocates n bytes (zeroed) from the arena of the current call.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `n` | `size_t` |  |  |

**Returns:** `void *`

> **Inherited:** Documentation from [`cas_alloc`](#cas_alloc) (example/c/textutil-py-c/cas.h:76).

*Called by:* [`cas_double_array`](#cas_double_array), [`cas_dupn`](#cas_dupn), [`cas_int_array`](#cas_int_array), [`cas_str_array`](#cas_str_array)

---

<a id="cas_dupn"></a>

### `cas_dupn`

`function` | [example/c/textutil-py-c/cas.c:155](../../example/c/textutil-py-c/cas.c#L155)

```c
char *cas_dupn(CasCtx *ctx, const char *text, size_t len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

*Calls:* [`cas_alloc`](#cas_alloc)

*Called by:* [`cas_dup`](#cas_dup), [`cas_take`](#cas_take)

---

<a id="cas_dup"></a>

### `cas_dup`

`function` | [example/c/textutil-py-c/cas.c:163](../../example/c/textutil-py-c/cas.c#L163)

```c
char *cas_dup(CasCtx *ctx, const char *text)
```

Duplicates text into the arena of the current call.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |

**Returns:** `char *`

> **Inherited:** Documentation from [`cas_dup`](#cas_dup) (example/c/textutil-py-c/cas.h:78).

*Calls:* [`cas_dupn`](#cas_dupn)

---

<a id="cas_take"></a>

### `cas_take`

`function` `const` | [example/c/textutil-py-c/cas.c:168](../../example/c/textutil-py-c/cas.c#L168)

```c
const char *cas_take(CasCtx *ctx, const void *text, size_t len)
```

Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) into the answer arena and returns the stable pointer.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `void *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

> **Inherited:** Documentation from [`cas_take`](#cas_take) (example/c/textutil-py-c/cas.h:61).

*Calls:* [`cas_dupn`](#cas_dupn)

*Called by:* [`cas_str`](#cas_str), [`cas_str_array`](#cas_str_array)

---

<a id="cas_json_parse"></a>

### `cas_json_parse`

`function` | [example/c/textutil-py-c/cas.c:505](../../example/c/textutil-py-c/cas.c#L505)

```c
CasValue *cas_json_parse(const char *text, size_t len, const char **err)
```

Parses one JSON document from text; returns NULL on error and sets *err.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `char *` |  |  |
| `len` | `size_t` |  |  |
| `err` | `char **` |  |  |

**Returns:** `CasValue *`

> **Inherited:** Documentation from [`cas_json_parse`](#cas_json_parse) (example/c/textutil-py-c/cas.h:102).

*Called by:* [`cas_call`](#cas_call)

---

<a id="cas_json_free"></a>

### `cas_json_free`

`function` | [example/c/textutil-py-c/cas.c:528](../../example/c/textutil-py-c/cas.c#L528)

```c
void cas_json_free(CasValue *value)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `CasValue *` |  |  |

*Called by:* [`cas_call`](#cas_call)

---

<a id="cas_json_get"></a>

### `cas_json_get`

`function` `const` | [example/c/textutil-py-c/cas.c:534](../../example/c/textutil-py-c/cas.c#L534)

```c
const CasValue *cas_json_get(const CasValue *object, const char *key)
```

Looks up a key in an object (NULL when absent or not an object).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `object` | `CasValue *` |  |  |
| `key` | `char *` |  |  |

**Returns:** `CasValue *`

> **Inherited:** Documentation from [`cas_json_get`](#cas_json_get) (example/c/textutil-py-c/cas.h:105).

*Called by:* [`cas_arg_is_undefined`](#cas_arg_is_undefined), [`cas_call`](#cas_call), [`cas_str`](#cas_str)

---

<a id="cas_json_write_string"></a>

### `cas_json_write_string`

`function` | [example/c/textutil-py-c/cas.c:586](../../example/c/textutil-py-c/cas.c#L586)

```c
void cas_json_write_string(const char *text, size_t len, void (*sink)(...
```

Appends a JSON-escaped string to the sink.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `char *` |  |  |
| `len` | `size_t` |  |  |
| `sink` | `void (* )(...` |  |  |

> **Inherited:** Documentation from [`cas_json_write_string`](#cas_json_write_string) (example/c/textutil-py-c/cas.h:111).

*Called by:* [`cas_call`](#cas_call), [`cas_return_str`](#cas_return_str)

---

<a id="cas_json_write_to"></a>

### `cas_json_write_to`

`function` | [example/c/textutil-py-c/cas.c:684](../../example/c/textutil-py-c/cas.c#L684)

```c
void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), ...
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `CasValue *` |  |  |
| `size_t` | `void (*sink)(void *, const char *, )` |  |  |
| `...` |  |  |  |

---

<a id="cas_json_write"></a>

### `cas_json_write`

`function` | [example/c/textutil-py-c/cas.c:693](../../example/c/textutil-py-c/cas.c#L693)

```c
char *cas_json_write(const CasValue *value, size_t *len)
```

Writes value as JSON into a fresh buffer (free with free()).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `CasValue *` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `char *`

> **Inherited:** Documentation from [`cas_json_write`](#cas_json_write) (example/c/textutil-py-c/cas.h:107).

---

<a id="cas_argc"></a>

### `cas_argc`

`function` | [example/c/textutil-py-c/cas.c:723](../../example/c/textutil-py-c/cas.c#L723)

```c
size_t cas_argc(CasCtx *ctx)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

**Returns:** `size_t`

---

<a id="cas_fn"></a>

### `cas_fn`

`function` `const` | [example/c/textutil-py-c/cas.c:725](../../example/c/textutil-py-c/cas.c#L725)

```c
const char *cas_fn(CasCtx *ctx)
```

The name of the function being called.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

**Returns:** `char *`

> **Inherited:** Documentation from [`cas_fn`](#cas_fn) (example/c/textutil-py-c/cas.h:42).

---

<a id="cas_arg"></a>

### `cas_arg`

`function` `const` | [example/c/textutil-py-c/cas.c:727](../../example/c/textutil-py-c/cas.c#L727)

```c
const char *cas_arg(CasCtx *ctx, size_t i)
```

The i-th argument as a JSON value (NULL when it is missing or [`undefined`](src.canything.values.py.md#undefined)).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `char *`

> **Inherited:** Documentation from [`cas_arg`](#cas_arg) (example/c/textutil-py-c/cas.h:44).

---

<a id="cas_arg_is_undefined"></a>

### `cas_arg_is_undefined`

`function` | [example/c/textutil-py-c/cas.c:732](../../example/c/textutil-py-c/cas.c#L732)

```c
int cas_arg_is_undefined(CasCtx *ctx, size_t i)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `int`

*Calls:* [`cas_json_get`](#cas_json_get)

---

<a id="cas_str"></a>

### `cas_str`

`function` `const` | [example/c/textutil-py-c/cas.c:740](../../example/c/textutil-py-c/cas.c#L740)

```c
const char *cas_str(CasCtx *ctx, size_t i)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `char *`

*Calls:* [`cas_json_get`](#cas_json_get), [`cas_take`](#cas_take)

---

<a id="cas_int"></a>

### `cas_int`

`function` | [example/c/textutil-py-c/cas.c:754](../../example/c/textutil-py-c/cas.c#L754)

```c
int cas_int(CasCtx *ctx, size_t i, long long *out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `out` | `long long *` |  |  |

**Returns:** `int`

---

<a id="cas_double"></a>

### `cas_double`

`function` | [example/c/textutil-py-c/cas.c:785](../../example/c/textutil-py-c/cas.c#L785)

```c
int cas_double(CasCtx *ctx, size_t i, double *out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `out` | `double *` |  |  |

**Returns:** `int`

---

<a id="cas_bool"></a>

### `cas_bool`

`function` | [example/c/textutil-py-c/cas.c:803](../../example/c/textutil-py-c/cas.c#L803)

```c
int cas_bool(CasCtx *ctx, size_t i, int *out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `out` | `int *` |  |  |

**Returns:** `int`

---

<a id="cas_array_len"></a>

### `cas_array_len`

`function` | [example/c/textutil-py-c/cas.c:842](../../example/c/textutil-py-c/cas.c#L842)

```c
size_t cas_array_len(CasCtx *ctx, size_t i)
```

Array arguments: the recorded JSON array converted to a C array in the call's arena; *len holds its length.

NULL when the argument is missing.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `size_t`

> **Inherited:** Documentation from [`cas_array_len`](#cas_array_len) (example/c/textutil-py-c/cas.h:52).

---

<a id="cas_str_array"></a>

### `cas_str_array`

`function` `const` | [example/c/textutil-py-c/cas.c:848](../../example/c/textutil-py-c/cas.c#L848)

```c
const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `char **`

*Calls:* [`cas_alloc`](#cas_alloc), [`cas_take`](#cas_take)

---

<a id="cas_int_array"></a>

### `cas_int_array`

`function` | [example/c/textutil-py-c/cas.c:865](../../example/c/textutil-py-c/cas.c#L865)

```c
long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `long long *`

*Calls:* [`cas_alloc`](#cas_alloc)

---

<a id="cas_double_array"></a>

### `cas_double_array`

`function` | [example/c/textutil-py-c/cas.c:881](../../example/c/textutil-py-c/cas.c#L881)

```c
double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `double *`

*Calls:* [`cas_alloc`](#cas_alloc)

---

<a id="cas_nan"></a>

### `cas_nan`

`function` | [example/c/textutil-py-c/cas.c:896](../../example/c/textutil-py-c/cas.c#L896)

```c
double cas_nan(void)
```

**Returns:** `double`

---

<a id="cas_infinity"></a>

### `cas_infinity`

`function` | [example/c/textutil-py-c/cas.c:897](../../example/c/textutil-py-c/cas.c#L897)

```c
double cas_infinity(void)
```

**Returns:** `double`

---

<a id="cas_return"></a>

### `cas_return`

`function` | [example/c/textutil-py-c/cas.c:906](../../example/c/textutil-py-c/cas.c#L906)

```c
void cas_return(CasCtx *ctx, const char *json)
```

Answers `ok: value`; value is copied as raw JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `json` | `char *` |  |  |

> **Inherited:** Documentation from [`cas_return`](#cas_return) (example/c/textutil-py-c/cas.h:63).

---

<a id="cas_return_str"></a>

### `cas_return_str`

`function` | [example/c/textutil-py-c/cas.c:908](../../example/c/textutil-py-c/cas.c#L908)

```c
void cas_return_str(CasCtx *ctx, const char *text)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |

*Calls:* [`cas_json_write_string`](#cas_json_write_string)

---

<a id="cas_return_int"></a>

### `cas_return_int`

`function` | [example/c/textutil-py-c/cas.c:919](../../example/c/textutil-py-c/cas.c#L919)

```c
void cas_return_int(CasCtx *ctx, long long value)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `long long` |  |  |

---

<a id="cas_return_double"></a>

### `cas_return_double`

`function` | [example/c/textutil-py-c/cas.c:926](../../example/c/textutil-py-c/cas.c#L926)

```c
void cas_return_double(CasCtx *ctx, double value)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `double` |  |  |

---

<a id="cas_return_bool"></a>

### `cas_return_bool`

`function` | [example/c/textutil-py-c/cas.c:933](../../example/c/textutil-py-c/cas.c#L933)

```c
void cas_return_bool(CasCtx *ctx, int value)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `int` |  |  |

---

<a id="cas_return_null"></a>

### `cas_return_null`

`function` | [example/c/textutil-py-c/cas.c:937](../../example/c/textutil-py-c/cas.c#L937)

```c
void cas_return_null(CasCtx *ctx)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

---

<a id="cas_throw"></a>

### `cas_throw`

`function` | [example/c/textutil-py-c/cas.c:939](../../example/c/textutil-py-c/cas.c#L939)

```c
void cas_throw(CasCtx *ctx, const char *type, const char *message)
```

Answers `error: message` with the class `type` (e.g.

"ValueError").

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `type` | `char *` |  |  |
| `message` | `char *` |  |  |

> **Inherited:** Documentation from [`cas_throw`](#cas_throw) (example/c/textutil-py-c/cas.h:70).

*Called by:* [`cas_panic`](#cas_panic)

---

<a id="cas_panic"></a>

### `cas_panic`

`function` | [example/c/textutil-py-c/cas.c:948](../../example/c/textutil-py-c/cas.c#L948)

```c
void cas_panic(CasCtx *ctx, const char *message)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `message` | `char *` |  |  |

*Calls:* [`cas_throw`](#cas_throw)

*Called by:* [`cas_call`](#cas_call)

---

<a id="cas_call"></a>

### `cas_call`

`function` | [example/c/textutil-py-c/cas.c:952](../../example/c/textutil-py-c/cas.c#L952)

```c
int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))
```

Runs one call: reads it from `in`, answers on `out`.

Returns 0 when done, 1 when the input ended, -1 on a malformed input line.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `in` | `void *` |  |  |
| `out` | `void *` |  |  |
| `ctx` | `int (*dispatch)(CasCtx * )` |  |  |

**Returns:** `int`

> **Inherited:** Documentation from [`cas_call`](#cas_call) (example/c/textutil-py-c/cas.h:36).

*Calls:* [`cas_json_free`](#cas_json_free), [`cas_json_get`](#cas_json_get), [`cas_json_parse`](#cas_json_parse), [`cas_json_write_string`](#cas_json_write_string), [`cas_panic`](#cas_panic)

---

## Macros

<a id="cas_guard"></a>

### `CAS_GUARD`

`macro` | [example/c/textutil-py-c/cas.c:83](../../example/c/textutil-py-c/cas.c#L83)

```c
#define CAS_GUARD
```

Each allocation ends with a guard of CAS_GUARD bytes.

A port that writes past the end of an allocation corrupts it, and the call answers with a harness error instead of passing on luck.

---

<a id="cas_guard_byte"></a>

### `CAS_GUARD_BYTE`

`macro` | [example/c/textutil-py-c/cas.c:84](../../example/c/textutil-py-c/cas.c#L84)

```c
#define CAS_GUARD_BYTE
```

---

<a id="cas_max_depth"></a>

### `CAS_MAX_DEPTH`

`macro` | [example/c/textutil-py-c/cas.c:178](../../example/c/textutil-py-c/cas.c#L178)

```c
#define CAS_MAX_DEPTH
```

---
