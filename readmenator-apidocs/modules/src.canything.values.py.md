# `src.canything.values`

> Source: [src/canything/values.py:1](../../src/canything/values.py#L1) | language `py` | coverage 60.0% | [API index](../index.md)

Marker helpers for values JSON cannot hold.

A recording line is JSON, with one-key objects standing in for the values JSON
lacks: ``{"$undefined": true}``, ``{"$num": "NaN"}``, ``{"$bigint": "123"}``,
``{"$int": "123"}``, ``{"$bytes": [...]}``, ``{"$object": {...}}``. This module
names the markers the C runtime and the harness understand.

## Contents

- **Functions:** [`is_marker`](#is_marker), [`undefined`](#undefined), [`number`](#number), [`kind`](#kind)
- **Constants:** [`UNDEFINED`](#undefined), [`NUM`](#num), [`BIGINT`](#bigint), [`INT`](#int), [`BYTES`](#bytes), [`BUFFER`](#buffer), [`TYPED`](#typed), [`OBJECT`](#object), [`UTF16`](#utf16), [`DATE`](#date), [`MAP`](#map), [`SET`](#set), [`ERROR`](#error), [`PATH`](#path), [`FUNCTION`](#function), [`SYMBOL`](#symbol), [`CYCLE`](#cycle), [`REGEXP`](#regexp), [`NUMBERS`](#numbers), [`ARGUMENT_MARKERS`](#argument_markers), [`RESULT_MARKERS`](#result_markers)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_values_py__kind(["kind"])
    n_src_canything_values_py__is_marker(["is_marker"])
    n_src_canything_values_py__kind --> n_src_canything_values_py__is_marker
```

## Functions

<a id="is_marker"></a>

### `is_marker`

`function` | [src/canything/values.py:36](../../src/canything/values.py#L36)

```python
def is_marker(value)
```

True when value is a one-key object naming a known marker.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |

*Called by:* [`compare_values`](src.canything.compare.py.md#compare_values), [`kind`](#kind)

---

<a id="undefined"></a>

### `undefined`

`function` | [src/canything/values.py:45](../../src/canything/values.py#L45)

```python
def undefined()
```

---

<a id="number"></a>

### `number`

`function` | [src/canything/values.py:49](../../src/canything/values.py#L49)

```python
def number(text)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` |  |  |  |

---

<a id="kind"></a>

### `kind`

`function` | [src/canything/values.py:53](../../src/canything/values.py#L53)

```python
def kind(value)
```

A short name for the kind of a decoded value: the marker's name, or JSON's.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |

*Calls:* [`is_marker`](#is_marker)

---

## Constants

<a id="undefined"></a>

### `UNDEFINED`

`constant` | [src/canything/values.py:9](../../src/canything/values.py#L9)

```python
UNDEFINED = '$undefined'
```

---

<a id="num"></a>

### `NUM`

`constant` | [src/canything/values.py:10](../../src/canything/values.py#L10)

```python
NUM = '$num'
```

---

<a id="bigint"></a>

### `BIGINT`

`constant` | [src/canything/values.py:11](../../src/canything/values.py#L11)

```python
BIGINT = '$bigint'
```

---

<a id="int"></a>

### `INT`

`constant` | [src/canything/values.py:12](../../src/canything/values.py#L12)

```python
INT = '$int'
```

---

<a id="bytes"></a>

### `BYTES`

`constant` | [src/canything/values.py:13](../../src/canything/values.py#L13)

```python
BYTES = '$bytes'
```

---

<a id="buffer"></a>

### `BUFFER`

`constant` | [src/canything/values.py:14](../../src/canything/values.py#L14)

```python
BUFFER = '$buffer'
```

---

<a id="typed"></a>

### `TYPED`

`constant` | [src/canything/values.py:15](../../src/canything/values.py#L15)

```python
TYPED = '$typed'
```

---

<a id="object"></a>

### `OBJECT`

`constant` | [src/canything/values.py:16](../../src/canything/values.py#L16)

```python
OBJECT = '$object'
```

---

<a id="utf16"></a>

### `UTF16`

`constant` | [src/canything/values.py:17](../../src/canything/values.py#L17)

```python
UTF16 = '$utf16'
```

---

<a id="date"></a>

### `DATE`

`constant` | [src/canything/values.py:18](../../src/canything/values.py#L18)

```python
DATE = '$date'
```

---

<a id="map"></a>

### `MAP`

`constant` | [src/canything/values.py:19](../../src/canything/values.py#L19)

```python
MAP = '$map'
```

---

<a id="set"></a>

### `SET`

`constant` | [src/canything/values.py:20](../../src/canything/values.py#L20)

```python
SET = '$set'
```

---

<a id="error"></a>

### `ERROR`

`constant` | [src/canything/values.py:21](../../src/canything/values.py#L21)

```python
ERROR = '$error'
```

---

<a id="path"></a>

### `PATH`

`constant` | [src/canything/values.py:22](../../src/canything/values.py#L22)

```python
PATH = '$path'
```

---

<a id="function"></a>

### `FUNCTION`

`constant` | [src/canything/values.py:25](../../src/canything/values.py#L25)

```python
FUNCTION = '$function'
```

---

<a id="symbol"></a>

### `SYMBOL`

`constant` | [src/canything/values.py:26](../../src/canything/values.py#L26)

```python
SYMBOL = '$symbol'
```

---

<a id="cycle"></a>

### `CYCLE`

`constant` | [src/canything/values.py:27](../../src/canything/values.py#L27)

```python
CYCLE = '$cycle'
```

---

<a id="regexp"></a>

### `REGEXP`

`constant` | [src/canything/values.py:28](../../src/canything/values.py#L28)

```python
REGEXP = '$regexp'
```

---

<a id="numbers"></a>

### `NUMBERS`

`constant` | [src/canything/values.py:30](../../src/canything/values.py#L30)

```python
NUMBERS = {'NaN': None, 'Infinity': None, '-Infinity': None, '-0': None}
```

---

<a id="argument_markers"></a>

### `ARGUMENT_MARKERS`

`constant` | [src/canything/values.py:32](../../src/canything/values.py#L32)

```python
ARGUMENT_MARKERS
```

---

<a id="result_markers"></a>

### `RESULT_MARKERS`

`constant` | [src/canything/values.py:33](../../src/canything/values.py#L33)

```python
RESULT_MARKERS = ARGUMENT_MARKERS | {ERROR, FUNCTION, SYMBOL, CYCLE, REGEXP}
```

---
