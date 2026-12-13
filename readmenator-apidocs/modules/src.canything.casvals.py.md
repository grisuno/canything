# `src.canything.casvals`

> Source: [src/canything/casvals.py:1](../../src/canything/casvals.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

A faithful value for a recording: JSON plus the markers it cannot hold.

Python's ``json`` loses things a recording must keep: ``-0.0`` prints as
``-0.0`` but round-trips as ``0``, ``NaN`` is not JSON, and an ``int`` is
unbounded. `[`loads`](#loads)` reads a case line with its numbers kept exactly as
written, and `[`dumps`](#dumps)` writes it back byte for byte.

## Contents

- **Classes:** [`RawNumber`](#rawnumber), [`JsonObject`](#jsonobject)
- **Functions:** [`loads`](#loads), [`dumps`](#dumps), [`plain`](#plain)
- **Constants:** [`MARKERS`](#markers)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class RawNumber
    RawNumber : __init__()
    RawNumber : value()
    class JsonObject
```

## Classes

<a id="rawnumber"></a>

### `RawNumber`

`class` | [src/canything/casvals.py:20](../../src/canything/casvals.py#L20)

```python
class RawNumber
```

A JSON number kept as written (``1e400``, ``-0``, ``12345678901234567890``).

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#rawnumber-__init__) | constructor |  |
| [`value`](#rawnumber-value) | property |  |

<a id="rawnumber-__init__"></a>

#### `RawNumber.__init__`

`constructor` | [src/canything/casvals.py:25](../../src/canything/casvals.py#L25)

```python
def __init__(self, text: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

*Called by:* [`encode`](src.canything.codec.py.md#encode)

<a id="rawnumber-value"></a>

#### `RawNumber.value`

`property` | [src/canything/casvals.py:29](../../src/canything/casvals.py#L29)

Decorators: `@property`

```python
def value(self)
```

---

<a id="jsonobject"></a>

### `JsonObject`

`class` | [src/canything/casvals.py:47](../../src/canything/casvals.py#L47)

```python
class JsonObject(dict)
```

Bases: `dict`

An object that remembers its keys' order (dict already does) and whether it looked like a marker (a one-key object whose key starts with ``$``).

---

## Functions

<a id="loads"></a>

### `loads`

`function` | [src/canything/casvals.py:52](../../src/canything/casvals.py#L52)

```python
def loads(text: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

*Called by:* [`Replayer.replays`](src.canything.harness.py.md#replayer-replays), [`read_cases`](src.canything.record.py.md#read_cases)

---

<a id="dumps"></a>

### `dumps`

`function` | [src/canything/casvals.py:57](../../src/canything/casvals.py#L57)

```python
def dumps(value) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |

**Returns:** `str`

*Called by:* [`call_line`](src.canything.codec.py.md#call_line), [`compare_values`](src.canything.compare.py.md#compare_values), [`record_key`](src.canything.compare.py.md#record_key), [`show`](src.canything.compare.py.md#show), [`Replayer.replays`](src.canything.harness.py.md#replayer-replays), [`known_failures`](src.canything.harness.py.md#known_failures)

---

<a id="plain"></a>

### `plain`

`function` | [src/canything/casvals.py:95](../../src/canything/casvals.py#L95)

```python
def plain(value)
```

The value as ordinary Python (RawNumber becomes int or float).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |

*Called by:* [`plain_answer`](src.canything.compare.py.md#plain_answer)

---

## Constants

<a id="markers"></a>

### `MARKERS`

`constant` | [src/canything/casvals.py:13](../../src/canything/casvals.py#L13)

```python
MARKERS
```

---
