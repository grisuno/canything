# `src.canything.codec`

> Source: [src/canything/codec.py:1](../../src/canything/codec.py#L1) | language `py` | coverage 75.0% | [API index](../index.md)

Encoding values into a recording and back.

Shared by the recorder (in this process) and the worker (a subprocess that
runs the original, so a crash or a runaway allocation stays contained).

## Contents

- **Functions:** [`encode`](#encode), [`decode`](#decode), [`call_line`](#call_line)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_codec_py__encode(["encode"])
    n_src_canything_casvals_py__RawNumber___init__["casvals.RawNumber.__init__"]
    n_src_canything_codec_py__call_line(["call_line"])
    n_src_canything_casvals_py__dumps["casvals.dumps"]
    n_src_canything_codec_py__encode -.-> n_src_canything_casvals_py__RawNumber___init__
    n_src_canything_codec_py__call_line -.-> n_src_canything_casvals_py__dumps
```

## Functions

<a id="encode"></a>

### `encode`

`function` | [src/canything/codec.py:16](../../src/canything/codec.py#L16)

```python
def encode(value)
```

A Python value as a recording holds it.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |

*Calls:* [`RawNumber.__init__`](src.canything.casvals.py.md#rawnumber-__init__)

*Called by:* [`main`](src.canything.cworker.py.md#main), [`main`](src.canything.worker.py.md#main)

---

<a id="decode"></a>

### `decode`

`function` | [src/canything/codec.py:44](../../src/canything/codec.py#L44)

```python
def decode(value)
```

A recorded argument back to the Python value a call receives.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |

*Called by:* [`initials`](example.c.textutil-py-c.port.c.md#initials), [`main`](src.canything.cworker.py.md#main), [`main`](src.canything.worker.py.md#main)

---

<a id="call_line"></a>

### `call_line`

`function` | [src/canything/codec.py:70](../../src/canything/codec.py#L70)

```python
def call_line(case: dict) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `case` | `dict` |  |  |

**Returns:** `str`

*Calls:* [`dumps`](src.canything.casvals.py.md#dumps)

---
