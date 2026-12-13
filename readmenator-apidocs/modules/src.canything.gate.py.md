# `src.canything.gate`

> Source: [src/canything/gate.py:1](../../src/canything/gate.py#L1) | language `py` | coverage 16.7% | [API index](../index.md)

[`gate`](#gate): the checks a port must clear before it counts as done.

gate runs, in order: the build (with warnings counted), the diff (every
recorded case matches, no known difference added since the last pass), the
recording (not stale: the original did not change since record; not altered:
every case still as recorded), held-out inputs (fresh calls from a new seed
and recorded calls with one argument changed), the source checks (stubs left,
`unsafe` audits in C: unchecked casts of recorded strings), and the size
check. It prints each check with pass or fail and exits non-zero when any
fails.

## Contents

- **Classes:** [`Check`](#check)
- **Functions:** [`gate`](#gate)
- **Constants:** [`SETTINGS`](#settings), [`HISTORY`](#history)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_gate_py__gate(["gate"])
    n_src_canything_gate_py__Check___init__(["Check.__init__"])
    n_src_canything_gate_py__Check_fail(["Check.fail"])
    n_src_canything_gate_py__Check_note(["Check.note"])
    n_src_canything_harness_py__build["harness.build"]
    n_src_canything_harness_py__diff["harness.diff"]
    n_src_canything_gate_py__gate --> n_src_canything_gate_py__Check___init__
    n_src_canything_gate_py__gate --> n_src_canything_gate_py__Check_fail
    n_src_canything_gate_py__gate --> n_src_canything_gate_py__Check_note
    n_src_canything_gate_py__gate -.-> n_src_canything_harness_py__build
    n_src_canything_gate_py__gate -.-> n_src_canything_harness_py__diff
```

## Classes

<a id="check"></a>

### `Check`

`class` | [src/canything/gate.py:30](../../src/canything/gate.py#L30)

```python
class Check
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#check-__init__) | constructor |  |
| [`fail`](#check-fail) | method |  |
| [`note`](#check-note) | method |  |

<a id="check-__init__"></a>

#### `Check.__init__`

`constructor` | [src/canything/gate.py:31](../../src/canything/gate.py#L31)

```python
def __init__(self, name: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

*Called by:* [`gate`](#gate)

<a id="check-fail"></a>

#### `Check.fail`

`method` | [src/canything/gate.py:36](../../src/canything/gate.py#L36)

```python
def fail(self, note: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `note` | `str` |  |  |

*Called by:* [`gate`](#gate)

<a id="check-note"></a>

#### `Check.note`

`method` | [src/canything/gate.py:40](../../src/canything/gate.py#L40)

```python
def note(self, text: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

*Called by:* [`gate`](#gate)

---

## Functions

<a id="gate"></a>

### `gate`

`function` | [src/canything/gate.py:44](../../src/canything/gate.py#L44)

```python
def gate(manifest: Manifest, crate_dir: Path, held_out: int = 50, accept_known: int | None = None) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `Manifest` |  |  |
| `crate_dir` | `Path` |  |  |
| `held_out` | `int` | `50` |  |
| `accept_known` | `int \| None` | `None` |  |

**Returns:** `bool`

*Calls:* [`Check.__init__`](#check-__init__), [`Check.fail`](#check-fail), [`Check.note`](#check-note), [`build`](src.canything.harness.py.md#build), [`diff`](src.canything.harness.py.md#diff)

---

## Constants

<a id="settings"></a>

### `SETTINGS`

`constant` | [src/canything/gate.py:26](../../src/canything/gate.py#L26)

```python
SETTINGS = 'gate-settings.json'
```

---

<a id="history"></a>

### `HISTORY`

`constant` | [src/canything/gate.py:27](../../src/canything/gate.py#L27)

```python
HISTORY = '.canything/gate-history.jsonl'
```

---
