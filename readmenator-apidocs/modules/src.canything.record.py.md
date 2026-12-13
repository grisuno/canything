# `src.canything.record`

> Source: [src/canything/record.py:1](../../src/canything/record.py#L1) | language `py` | coverage 33.3% | [API index](../index.md)

Recording what the original does.

[`record`](#record) loads the unit's original module (or compiles its C), calls every
exported function on generated edge cases and on `--inputs` calls, and saves
each answer as one line of `cases.jsonl`:

    {"fn": "slugify", "args": ["A b"], "ok": "a-b"}

A call that threw is saved with its error class and message. `--from-tests`
also records the calls the original's own test suite makes, `--again` repeats
the last run with the same flags.

## Contents

- **Classes:** [`Recorder`](#recorder)
- **Functions:** [`record`](#record), [`read_cases`](#read_cases)
- **Constants:** [`CASES`](#cases), [`RECORDED_FROM`](#recorded_from)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_record_py__Recorder_load_in_process(["Recorder.load_in_process"])
    n_src_canything_record_py__Recorder_load(["Recorder.load"])
    n_src_canything_record_py__record(["record"])
    n_src_canything_record_py__Recorder___init__(["Recorder.__init__"])
    n_src_canything_record_py__Recorder_call(["Recorder.call"])
    n_src_canything_record_py__Recorder_close(["Recorder.close"])
    n_src_canything_bridge_py__Manifest_export_names["bridge.Manifest.export_names"]
    n_src_canything_generate_py__Param_from_manifest["generate.Param.from_manifest"]
    n_src_canything_generate_py__cases_for["generate.cases_for"]
    n_src_canything_record_py__read_cases(["read_cases"])
    n_src_canything_casvals_py__loads["casvals.loads"]
    n_src_canything_record_py__Recorder_load_in_process --> n_src_canything_record_py__Recorder_load
    n_src_canything_record_py__record --> n_src_canything_record_py__Recorder___init__
    n_src_canything_record_py__record --> n_src_canything_record_py__Recorder_call
    n_src_canything_record_py__record --> n_src_canything_record_py__Recorder_close
    n_src_canything_record_py__record --> n_src_canything_record_py__Recorder_load
    n_src_canything_record_py__record -.-> n_src_canything_bridge_py__Manifest_export_names
    n_src_canything_record_py__record -.-> n_src_canything_generate_py__Param_from_manifest
    n_src_canything_record_py__record -.-> n_src_canything_generate_py__cases_for
    n_src_canything_record_py__read_cases -.-> n_src_canything_casvals_py__loads
```

## Classes

<a id="recorder"></a>

### `Recorder`

`class` | [src/canything/record.py:32](../../src/canything/record.py#L32)

```python
class Recorder
```

Calls the original's functions and encodes their answers.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#recorder-__init__) | constructor |  |
| [`load`](#recorder-load) | method |  |
| [`load_in_process`](#recorder-load_in_process) | method | Loads the original into this process, for timing: no memory or CPU limits, and a crash takes the caller down with it. |
| [`close`](#recorder-close) | method |  |
| [`call`](#recorder-call) | method |  |

<a id="recorder-__init__"></a>

#### `Recorder.__init__`

`constructor` | [src/canything/record.py:35](../../src/canything/record.py#L35)

```python
def __init__(self, manifest: Manifest, crate_dir: Path | None = None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `Manifest` |  |  |
| `crate_dir` | `Path \| None` | `None` |  |

*Called by:* [`bench`](src.canything.harness.py.md#bench), [`record`](#record)

<a id="recorder-load"></a>

#### `Recorder.load`

`method` | [src/canything/record.py:44](../../src/canything/record.py#L44)

```python
def load(self)
```

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Called by:* [`Recorder.load_in_process`](#recorder-load_in_process), [`record`](#record)

<a id="recorder-load_in_process"></a>

#### `Recorder.load_in_process`

`method` | [src/canything/record.py:55](../../src/canything/record.py#L55)

```python
def load_in_process(self)
```

Loads the original into this process, for timing: no memory or CPU limits, and a crash takes the caller down with it.

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`Recorder.load`](#recorder-load)

*Called by:* [`bench`](src.canything.harness.py.md#bench)

<a id="recorder-close"></a>

#### `Recorder.close`

`method` | [src/canything/record.py:66](../../src/canything/record.py#L66)

```python
def close(self)
```

*Called by:* [`bench`](src.canything.harness.py.md#bench), [`record`](#record)

<a id="recorder-call"></a>

#### `Recorder.call`

`method` | [src/canything/record.py:72](../../src/canything/record.py#L72)

```python
def call(self, name: str, args: list, kwargs: dict | None = None) -> dict
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `args` | `list` |  |  |
| `kwargs` | `dict \| None` | `None` |  |

**Returns:** `dict`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Called by:* [`bench`](src.canything.harness.py.md#bench), [`record`](#record)

---

## Functions

<a id="record"></a>

### `record`

`function` | [src/canything/record.py:277](../../src/canything/record.py#L277)

```python
def record(manifest: Manifest, crate_dir: Path, count: int = 200, inputs: Path | None = None, again: bool = False, from_tests: bool = False, test_command: list | None = None, allow_dropped: int | None = None) -> dict
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `Manifest` |  |  |
| `crate_dir` | `Path` |  |  |
| `count` | `int` | `200` |  |
| `inputs` | `Path \| None` | `None` |  |
| `again` | `bool` | `False` |  |
| `from_tests` | `bool` | `False` |  |
| `test_command` | `list \| None` | `None` |  |
| `allow_dropped` | `int \| None` | `None` |  |

**Returns:** `dict`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`Manifest.export_names`](src.canything.bridge.py.md#manifest-export_names), [`Param.from_manifest`](src.canything.generate.py.md#param-from_manifest), [`cases_for`](src.canything.generate.py.md#cases_for), [`Recorder.__init__`](#recorder-__init__), [`Recorder.call`](#recorder-call), [`Recorder.close`](#recorder-close), [`Recorder.load`](#recorder-load)

*Called by:* [`selftest`](src.canything.selftest.py.md#selftest)

---

<a id="read_cases"></a>

### `read_cases`

`function` | [src/canything/record.py:451](../../src/canything/record.py#L451)

```python
def read_cases(crate_dir: Path)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `crate_dir` | `Path` |  |  |

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`loads`](src.canything.casvals.py.md#loads)

*Called by:* [`replay`](src.canything.harness.py.md#replay)

---

## Constants

<a id="cases"></a>

### `CASES`

`constant` | [src/canything/record.py:28](../../src/canything/record.py#L28)

```python
CASES = 'cases.jsonl'
```

---

<a id="recorded_from"></a>

### `RECORDED_FROM`

`constant` | [src/canything/record.py:29](../../src/canything/record.py#L29)

```python
RECORDED_FROM = 'recorded-from.json'
```

---
