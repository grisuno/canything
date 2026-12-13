# `src.canything.selftest`

> Source: [src/canything/selftest.py:1](../../src/canything/selftest.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

[`selftest`](#selftest): checks the checking.

Builds a scratch crate from a tiny built-in original, records it, then writes
a correct port and several wrong ones and requires [`diff`](src.canything.harness.py.md#diff)/[`gate`](src.canything.gate.py.md#gate) to pass the
correct port and refuse each wrong one. A checker that passes a wrong port is
worse than no checker, so this runs on demand and in CI.

## Contents

- **Functions:** [`selftest`](#selftest)
- **Constants:** [`ORIGINAL`](#original), [`CORRECT_PORT`](#correct_port), [`BROKEN_PORTS`](#broken_ports)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_selftest_py__selftest(["selftest"])
    n_src_canything_bridge_py__Manifest_load["bridge.Manifest.load"]
    n_src_canything_bridge_py__make_crate["bridge.make_crate"]
    n_src_canything_manifest_py__analyze["manifest.analyze"]
    n_src_canything_record_py__record["record.record"]
    n_src_canything_selftest_py__selftest -.-> n_src_canything_bridge_py__Manifest_load
    n_src_canything_selftest_py__selftest -.-> n_src_canything_bridge_py__make_crate
    n_src_canything_selftest_py__selftest -.-> n_src_canything_manifest_py__analyze
    n_src_canything_selftest_py__selftest -.-> n_src_canything_record_py__record
```

## Functions

<a id="selftest"></a>

### `selftest`

`function` | [src/canything/selftest.py:89](../../src/canything/selftest.py#L89)

```python
def selftest(verbose: bool = False) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `verbose` | `bool` | `False` |  |

**Returns:** `bool`

*Calls:* [`Manifest.load`](src.canything.bridge.py.md#manifest-load), [`make_crate`](src.canything.bridge.py.md#make_crate), [`analyze`](src.canything.manifest.py.md#analyze), [`record`](src.canything.record.py.md#record)

---

## Constants

<a id="original"></a>

### `ORIGINAL`

`constant` | [src/canything/selftest.py:19](../../src/canything/selftest.py#L19)

```python
ORIGINAL
```

---

<a id="correct_port"></a>

### `CORRECT_PORT`

`constant` | [src/canything/selftest.py:38](../../src/canything/selftest.py#L38)

```python
CORRECT_PORT
```

---

<a id="broken_ports"></a>

### `BROKEN_PORTS`

`constant` | [src/canything/selftest.py:74](../../src/canything/selftest.py#L74)

```python
BROKEN_PORTS
```

---
