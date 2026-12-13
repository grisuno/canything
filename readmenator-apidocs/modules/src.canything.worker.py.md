# `src.canything.worker`

> Source: [src/canything/worker.py:1](../../src/canything/worker.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

The worker: runs one original call in a subprocess and prints its answer.

[`record`](src.canything.record.py.md#record) starts one worker per unit and writes one call line at a time to its
stdin; the worker imports the original once and answers each call on stdout:

    {"fn": "slugify", "args": ["A b"], "ok": "a-b"}

A call that crashes the process (a segfault, a runaway allocation) is seen by
the parent as a dead worker and reported as a dropped input instead of
ending the recording.

## Contents

- **Functions:** [`main`](#main)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_worker_py__main(["main"])
    n_src_canything_codec_py__decode["codec.decode"]
    n_src_canything_codec_py__encode["codec.encode"]
    n_src_canything_worker_py__main -.-> n_src_canything_codec_py__decode
    n_src_canything_worker_py__main -.-> n_src_canything_codec_py__encode
```

## Functions

<a id="main"></a>

### `main`

`function` | [src/canything/worker.py:39](../../src/canything/worker.py#L39)

```python
def main(argv: list[str]) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` | `list[str]` |  |  |

**Returns:** `int`

*Calls:* [`decode`](src.canything.codec.py.md#decode), [`encode`](src.canything.codec.py.md#encode)

---
