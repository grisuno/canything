# `example/c/textutil-py-c/cas.h`

> Source: [example/c/textutil-py-c/cas.h:1](../../example/c/textutil-py-c/cas.h#L1) | language `h` | coverage 35.9% | [API index](../index.md)

## Contents

- **Structs:** [`CasValue`](#casvalue)
- **Type Aliases:** [`CasCtx`](#casctx), [`CasValue`](#casvalue)
- **Functions:** [`cas_ctx_new`](#cas_ctx_new), [`cas_ctx_user`](#cas_ctx_user), [`cas_call`](#cas_call), [`cas_argc`](#cas_argc), [`cas_fn`](#cas_fn), [`cas_arg`](#cas_arg), [`cas_arg_is_undefined`](#cas_arg_is_undefined), [`cas_str`](#cas_str), [`cas_int`](#cas_int), [`cas_double`](#cas_double), [`cas_bool`](#cas_bool), [`cas_array_len`](#cas_array_len), [`cas_str_array`](#cas_str_array), [`cas_int_array`](#cas_int_array), [`cas_double_array`](#cas_double_array), [`cas_take`](#cas_take), [`cas_return`](#cas_return), [`cas_return_str`](#cas_return_str), [`cas_return_int`](#cas_return_int), [`cas_return_double`](#cas_return_double), [`cas_return_bool`](#cas_return_bool), [`cas_return_null`](#cas_return_null), [`cas_throw`](#cas_throw), [`cas_panic`](#cas_panic), [`cas_alloc`](#cas_alloc), [`cas_dup`](#cas_dup), [`cas_dupn`](#cas_dupn), [`cas_nan`](#cas_nan), [`cas_infinity`](#cas_infinity), [`cas_json_parse`](#cas_json_parse), [`cas_json_free`](#cas_json_free), [`cas_json_get`](#cas_json_get), [`cas_json_write`](#cas_json_write), [`cas_json_write_to`](#cas_json_write_to), [`cas_json_write_string`](#cas_json_write_string)
- **Variables:** [`CasCtx`](#casctx)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class CasCtx
    <<type_alias>> CasCtx
    class CasValue
    <<type_alias>> CasValue
    class CasValue
    <<struct>> CasValue
```

## Structs

<a id="casvalue"></a>

### `CasValue`

`struct` | [example/c/textutil-py-c/cas.h:88](../../example/c/textutil-py-c/cas.h#L88)

```c
struct CasValue
```

---

## Type Aliases

<a id="casctx"></a>

### `CasCtx`

`type_alias` | [example/c/textutil-py-c/cas.h:29](../../example/c/textutil-py-c/cas.h#L29)

```c
typedef struct CasCtx CasCtx;
```

---- the context of one harness process ----

---

<a id="casvalue"></a>

### `CasValue`

`type_alias` | [example/c/textutil-py-c/cas.h:86](../../example/c/textutil-py-c/cas.h#L86)

```c
typedef struct CasValue CasValue;
```

---

## Functions

<a id="cas_ctx_new"></a>

### `cas_ctx_new`

`function` | [example/c/textutil-py-c/cas.h:32](../../example/c/textutil-py-c/cas.h#L32)

```c
CasCtx *cas_ctx_new(void *user);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `user` | `void *` |  |  |

**Returns:** `CasCtx *`

---

<a id="cas_ctx_user"></a>

### `cas_ctx_user`

`function` | [example/c/textutil-py-c/cas.h:33](../../example/c/textutil-py-c/cas.h#L33)

```c
void *cas_ctx_user(CasCtx *ctx);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

**Returns:** `void *`

---

<a id="cas_call"></a>

### `cas_call`

`function` | [example/c/textutil-py-c/cas.h:36](../../example/c/textutil-py-c/cas.h#L36)

```c
int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));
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

---

<a id="cas_argc"></a>

### `cas_argc`

`function` | [example/c/textutil-py-c/cas.h:40](../../example/c/textutil-py-c/cas.h#L40)

```c
size_t cas_argc(CasCtx *ctx);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

**Returns:** `size_t`

---

<a id="cas_fn"></a>

### `cas_fn`

`function` `const` | [example/c/textutil-py-c/cas.h:42](../../example/c/textutil-py-c/cas.h#L42)

```c
const char *cas_fn(CasCtx *ctx);
```

The name of the function being called.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

**Returns:** `char *`

---

<a id="cas_arg"></a>

### `cas_arg`

`function` `const` | [example/c/textutil-py-c/cas.h:44](../../example/c/textutil-py-c/cas.h#L44)

```c
const char *cas_arg(CasCtx *ctx, size_t i);
```

The i-th argument as a JSON value (NULL when it is missing or [`undefined`](src.canything.values.py.md#undefined)).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `char *`

---

<a id="cas_arg_is_undefined"></a>

### `cas_arg_is_undefined`

`function` | [example/c/textutil-py-c/cas.h:45](../../example/c/textutil-py-c/cas.h#L45)

```c
int cas_arg_is_undefined(CasCtx *ctx, size_t i);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `int`

---

<a id="cas_str"></a>

### `cas_str`

`function` `const` | [example/c/textutil-py-c/cas.h:46](../../example/c/textutil-py-c/cas.h#L46)

```c
const char *cas_str(CasCtx *ctx, size_t i);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `char *`

---

<a id="cas_int"></a>

### `cas_int`

`function` | [example/c/textutil-py-c/cas.h:47](../../example/c/textutil-py-c/cas.h#L47)

```c
int cas_int(CasCtx *ctx, size_t i, long long *out);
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

`function` | [example/c/textutil-py-c/cas.h:48](../../example/c/textutil-py-c/cas.h#L48)

```c
int cas_double(CasCtx *ctx, size_t i, double *out);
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

`function` | [example/c/textutil-py-c/cas.h:49](../../example/c/textutil-py-c/cas.h#L49)

```c
int cas_bool(CasCtx *ctx, size_t i, int *out);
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

`function` | [example/c/textutil-py-c/cas.h:52](../../example/c/textutil-py-c/cas.h#L52)

```c
size_t cas_array_len(CasCtx *ctx, size_t i);
```

Array arguments: the recorded JSON array converted to a C array in the call's arena; *len holds its length.

NULL when the argument is missing.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |

**Returns:** `size_t`

---

<a id="cas_str_array"></a>

### `cas_str_array`

`function` `const` | [example/c/textutil-py-c/cas.h:53](../../example/c/textutil-py-c/cas.h#L53)

```c
const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `char **`

---

<a id="cas_int_array"></a>

### `cas_int_array`

`function` | [example/c/textutil-py-c/cas.h:54](../../example/c/textutil-py-c/cas.h#L54)

```c
long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `long long *`

---

<a id="cas_double_array"></a>

### `cas_double_array`

`function` | [example/c/textutil-py-c/cas.h:55](../../example/c/textutil-py-c/cas.h#L55)

```c
double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `i` | `size_t` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `double *`

---

<a id="cas_take"></a>

### `cas_take`

`function` `const` | [example/c/textutil-py-c/cas.h:61](../../example/c/textutil-py-c/cas.h#L61)

```c
const char *cas_take(CasCtx *ctx, const void *text, size_t len);
```

Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) into the answer arena and returns the stable pointer.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `void *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

---

<a id="cas_return"></a>

### `cas_return`

`function` | [example/c/textutil-py-c/cas.h:63](../../example/c/textutil-py-c/cas.h#L63)

```c
void cas_return(CasCtx *ctx, const char *json);
```

Answers `ok: value`; value is copied as raw JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `json` | `char *` |  |  |

---

<a id="cas_return_str"></a>

### `cas_return_str`

`function` | [example/c/textutil-py-c/cas.h:64](../../example/c/textutil-py-c/cas.h#L64)

```c
void cas_return_str(CasCtx *ctx, const char *text);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |

---

<a id="cas_return_int"></a>

### `cas_return_int`

`function` | [example/c/textutil-py-c/cas.h:65](../../example/c/textutil-py-c/cas.h#L65)

```c
void cas_return_int(CasCtx *ctx, long long value);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `long long` |  |  |

---

<a id="cas_return_double"></a>

### `cas_return_double`

`function` | [example/c/textutil-py-c/cas.h:66](../../example/c/textutil-py-c/cas.h#L66)

```c
void cas_return_double(CasCtx *ctx, double value);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `double` |  |  |

---

<a id="cas_return_bool"></a>

### `cas_return_bool`

`function` | [example/c/textutil-py-c/cas.h:67](../../example/c/textutil-py-c/cas.h#L67)

```c
void cas_return_bool(CasCtx *ctx, int value);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `int` |  |  |

---

<a id="cas_return_null"></a>

### `cas_return_null`

`function` | [example/c/textutil-py-c/cas.h:68](../../example/c/textutil-py-c/cas.h#L68)

```c
void cas_return_null(CasCtx *ctx);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |

---

<a id="cas_throw"></a>

### `cas_throw`

`function` | [example/c/textutil-py-c/cas.h:70](../../example/c/textutil-py-c/cas.h#L70)

```c
void cas_throw(CasCtx *ctx, const char *type, const char *message);
```

Answers `error: message` with the class `type` (e.g.

"ValueError").

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `type` | `char *` |  |  |
| `message` | `char *` |  |  |

---

<a id="cas_panic"></a>

### `cas_panic`

`function` | [example/c/textutil-py-c/cas.h:71](../../example/c/textutil-py-c/cas.h#L71)

```c
void cas_panic(CasCtx *ctx, const char *message);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `message` | `char *` |  |  |

---

<a id="cas_alloc"></a>

### `cas_alloc`

`function` | [example/c/textutil-py-c/cas.h:76](../../example/c/textutil-py-c/cas.h#L76)

```c
void *cas_alloc(CasCtx *ctx, size_t n);
```

Allocates n bytes (zeroed) from the arena of the current call.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `n` | `size_t` |  |  |

**Returns:** `void *`

---

<a id="cas_dup"></a>

### `cas_dup`

`function` | [example/c/textutil-py-c/cas.h:78](../../example/c/textutil-py-c/cas.h#L78)

```c
char *cas_dup(CasCtx *ctx, const char *text);
```

Duplicates text into the arena of the current call.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |

**Returns:** `char *`

---

<a id="cas_dupn"></a>

### `cas_dupn`

`function` | [example/c/textutil-py-c/cas.h:79](../../example/c/textutil-py-c/cas.h#L79)

```c
char *cas_dupn(CasCtx *ctx, const char *text, size_t len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

---

<a id="cas_nan"></a>

### `cas_nan`

`function` | [example/c/textutil-py-c/cas.h:80](../../example/c/textutil-py-c/cas.h#L80)

```c
double cas_nan(void);
```

**Returns:** `double`

---

<a id="cas_infinity"></a>

### `cas_infinity`

`function` | [example/c/textutil-py-c/cas.h:81](../../example/c/textutil-py-c/cas.h#L81)

```c
double cas_infinity(void);
```

**Returns:** `double`

---

<a id="cas_json_parse"></a>

### `cas_json_parse`

`function` | [example/c/textutil-py-c/cas.h:102](../../example/c/textutil-py-c/cas.h#L102)

```c
CasValue *cas_json_parse(const char *text, size_t len, const char **err);
```

Parses one JSON document from text; returns NULL on error and sets *err.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `char *` |  |  |
| `len` | `size_t` |  |  |
| `err` | `char **` |  |  |

**Returns:** `CasValue *`

---

<a id="cas_json_free"></a>

### `cas_json_free`

`function` | [example/c/textutil-py-c/cas.h:103](../../example/c/textutil-py-c/cas.h#L103)

```c
void cas_json_free(CasValue *value);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `CasValue *` |  |  |

---

<a id="cas_json_get"></a>

### `cas_json_get`

`function` `const` | [example/c/textutil-py-c/cas.h:105](../../example/c/textutil-py-c/cas.h#L105)

```c
const CasValue *cas_json_get(const CasValue *object, const char *key);
```

Looks up a key in an object (NULL when absent or not an object).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `object` | `CasValue *` |  |  |
| `key` | `char *` |  |  |

**Returns:** `CasValue *`

---

<a id="cas_json_write"></a>

### `cas_json_write`

`function` | [example/c/textutil-py-c/cas.h:107](../../example/c/textutil-py-c/cas.h#L107)

```c
char *cas_json_write(const CasValue *value, size_t *len);
```

Writes value as JSON into a fresh buffer (free with free()).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `CasValue *` |  |  |
| `len` | `size_t *` |  |  |

**Returns:** `char *`

---

<a id="cas_json_write_to"></a>

### `cas_json_write_to`

`function` | [example/c/textutil-py-c/cas.h:108](../../example/c/textutil-py-c/cas.h#L108)

```c
void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `CasValue *` |  |  |
| `size_t` | `void (*sink)(void *, const char *, )` |  |  |
| `user` | `void *` |  |  |

---

<a id="cas_json_write_string"></a>

### `cas_json_write_string`

`function` | [example/c/textutil-py-c/cas.h:111](../../example/c/textutil-py-c/cas.h#L111)

```c
void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);
```

Appends a JSON-escaped string to the sink.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `char *` |  |  |
| `len` | `size_t` |  |  |
| `size_t` | `void (*sink)(void *, const char *, )` |  |  |
| `user` | `void *` |  |  |

---

## Variables

<a id="casctx"></a>

### `CasCtx`

`variable` `extern` | [example/c/textutil-py-c/cas.h:25](../../example/c/textutil-py-c/cas.h#L25)

```c
extern "C" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;
```

ifdef __cplusplus

---
