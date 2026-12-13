# `example/c/textutil-py-c/port.c`

> Source: [example/c/textutil-py-c/port.c:1](../../example/c/textutil-py-c/port.c#L1) | language `c` | coverage 100.0% | [API index](../index.md)

port.c - a reference port of example/textutil.py.

## Contents

- **Functions:** [`has_at`](#has_at), [`clamp`](#clamp), [`initials`](#initials)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_example_c_textutil_py_c_port_c__initials(["initials"])
    n_src_canything_codec_py__decode["codec.decode"]
    n_example_c_textutil_py_c_port_c__initials -.-> n_src_canything_codec_py__decode
```

## Functions

<a id="has_at"></a>

### `has_at`

`function` | [example/c/textutil-py-c/port.c:6](../../example/c/textutil-py-c/port.c#L6)

```c
int has_at(CasCtx *ctx, const char *text)
```

True when text contains an @.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `text` | `char *` |  |  |

**Returns:** `int`

> **Inherited:** Documentation from [`has_at`](#has_at) (example/c/textutil-py-c/port.h:8).

---

<a id="clamp"></a>

### `clamp`

`function` | [example/c/textutil-py-c/port.c:11](../../example/c/textutil-py-c/port.c#L11)

```c
long long clamp(CasCtx *ctx, long long value, long long low, long long high)
```

value kept between low and high.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `value` | `long long` |  |  |
| `low` | `long long` |  |  |
| `high` | `long long` |  |  |

**Returns:** `long long`

> **Inherited:** Documentation from [`clamp`](#clamp) (example/c/textutil-py-c/port.h:10).

---

<a id="initials"></a>

### `initials`

`function` `const` | [example/c/textutil-py-c/port.c:42](../../example/c/textutil-py-c/port.c#L42)

```c
const char *initials(CasCtx *ctx, const char *name)
```

The first character of each word: "ada lovelace" -> "al".

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `CasCtx *` |  |  |
| `name` | `char *` |  |  |

**Returns:** `char *`

> **Inherited:** Documentation from [`initials`](#initials) (example/c/textutil-py-c/port.h:12).

*Calls:* [`decode`](src.canything.codec.py.md#decode)

---
