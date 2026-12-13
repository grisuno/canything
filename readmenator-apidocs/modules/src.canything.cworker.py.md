# `src.canything.cworker`

> Source: [src/canything/cworker.py:1](../../src/canything/cworker.py#L1) | language `py` | coverage 66.7% | [API index](../index.md)

The C worker: runs one original C call in a subprocess and prints its answer.

[`record`](src.canything.record.py.md#record) compiles the C original into a shared library and starts this worker
with the crate's manifest. Calls arrive on stdin as the Python worker's do;
pointer arguments are recorded JSON arrays, converted to C arrays, and a
parameter named after its length (`n`, `len`, [`count`](src.canything.compare.py.md#group-count), `size`) is paired with
the array before it. A call that segfaults the original ends this process, and
the parent drops that input instead of the whole recording.

## Contents

- **Functions:** [`main`](#main), [`decode_c_string`](#decode_c_string)
- **Constants:** [`LENGTH_NAMES`](#length_names)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_cworker_py__main(["main"])
    n_src_canything_cworker_py__decode_c_string(["decode_c_string"])
    n_src_canything_bridge_py__Manifest_load["bridge.Manifest.load"]
    n_src_canything_codec_py__decode["codec.decode"]
    n_src_canything_codec_py__encode["codec.encode"]
    n_src_canything_cworker_py__main --> n_src_canything_cworker_py__decode_c_string
    n_src_canything_cworker_py__main -.-> n_src_canything_bridge_py__Manifest_load
    n_src_canything_cworker_py__main -.-> n_src_canything_codec_py__decode
    n_src_canything_cworker_py__main -.-> n_src_canything_codec_py__encode
```

## Functions

<a id="main"></a>

### `main`

`function` | [src/canything/cworker.py:22](../../src/canything/cworker.py#L22)

```python
def main(argv: list[str]) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` | `list[str]` |  |  |

**Returns:** `int`

*Calls:* [`Manifest.load`](src.canything.bridge.py.md#manifest-load), [`decode`](src.canything.codec.py.md#decode), [`encode`](src.canything.codec.py.md#encode), [`decode_c_string`](#decode_c_string)

---

<a id="decode_c_string"></a>

### `decode_c_string`

`function` | [src/canything/cworker.py:142](../../src/canything/cworker.py#L142)

```python
def decode_c_string(data: bytes) -> str
```

Bytes as the C harness prints them: valid UTF-8 kept, one U+FFFD per byte that is not part of a valid sequence.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `bytes` |  |  |

**Returns:** `str`

*Called by:* [`main`](#main)

---

## Constants

<a id="length_names"></a>

### `LENGTH_NAMES`

`constant` | [src/canything/cworker.py:66](../../src/canything/cworker.py#L66)

```python
LENGTH_NAMES = {'n', 'len', 'length', 'count', 'size', 'num', 'cnt', 'l'}
```

---
