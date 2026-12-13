# `src.canything.compare`

> Source: [src/canything/compare.py:1](../../src/canything/compare.py#L1) | language `py` | coverage 30.8% | [API index](../index.md)

Comparing a recorded answer with what the port answered.

The recording is the spec: a port passes a case when its answer means the same
thing. Error classes must match (error text too under ``--messages``, and
always for C and Go originals, whose errors have no class), object keys keep
their order unless ``--ignore-key-order``, and floats match within
``--float-tolerance``. Every mismatch is located by its JSON path, and
mismatches are grouped by likely cause so 40 failing cases from one bug read
as one line.

## Contents

- **Classes:** [`CompareOptions`](#compareoptions), [`Diff`](#diff), [`Group`](#group)
- **Functions:** [`show`](#show), [`compare_values`](#compare_values), [`compare_call`](#compare_call), [`group_id`](#group_id), [`group`](#group), [`same`](#same), [`record_key`](#record_key), [`plain_answer`](#plain_answer)
- **Constants:** [`INTEGER`](#integer), [`CAUSE_ORDER`](#cause_order)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class CompareOptions
    CompareOptions : bool ignore_key_order
    CompareOptions : bool messages
    CompareOptions : float float_tolerance
    CompareOptions : bool text_errors
    class Diff
    Diff : str path
    Diff : str kind
    Diff : str expected
    Diff : str actual
    Diff : str cause
    Diff : line()
    class Group
    Group : str id
    Group : str cause
    Group : int count
    Group : list examples
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_compare_py__compare_values(["compare_values"])
    n_src_canything_compare_py__Diff(["Diff"])
    n_src_canything_compare_py__show(["show"])
    n_src_canything_compare_py__compare_call(["compare_call"])
    n_src_canything_compare_py__group(["group"])
    n_src_canything_compare_py__Group(["Group"])
    n_src_canything_compare_py__group_id(["group_id"])
    n_src_canything_compare_py__same(["same"])
    n_src_canything_casvals_py__dumps["casvals.dumps"]
    n_src_canything_values_py__is_marker["values.is_marker"]
    n_src_canything_compare_py__record_key(["record_key"])
    n_src_canything_compare_py__plain_answer(["plain_answer"])
    n_src_canything_casvals_py__plain["casvals.plain"]
    n_src_canything_compare_py__compare_values --> n_src_canything_compare_py__Diff
    n_src_canything_compare_py__compare_values --> n_src_canything_compare_py__show
    n_src_canything_compare_py__compare_call --> n_src_canything_compare_py__Diff
    n_src_canything_compare_py__compare_call --> n_src_canything_compare_py__compare_values
    n_src_canything_compare_py__compare_call --> n_src_canything_compare_py__show
    n_src_canything_compare_py__group --> n_src_canything_compare_py__Group
    n_src_canything_compare_py__group --> n_src_canything_compare_py__group_id
    n_src_canything_compare_py__same --> n_src_canything_compare_py__compare_values
    n_src_canything_compare_py__show -.-> n_src_canything_casvals_py__dumps
    n_src_canything_compare_py__compare_values -.-> n_src_canything_casvals_py__dumps
    n_src_canything_compare_py__compare_values -.-> n_src_canything_values_py__is_marker
    n_src_canything_compare_py__record_key -.-> n_src_canything_casvals_py__dumps
    n_src_canything_compare_py__plain_answer -.-> n_src_canything_casvals_py__plain
```

## Classes

<a id="compareoptions"></a>

### `CompareOptions`

`class` `dataclass` | [src/canything/compare.py:27](../../src/canything/compare.py#L27)

Decorators: `@dataclass`

```python
class CompareOptions
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ignore_key_order`](#compareoptions-ignore_key_order) | `bool` | `False` |  |
| [`messages`](#compareoptions-messages) | `bool` | `False` |  |
| [`float_tolerance`](#compareoptions-float_tolerance) | `float` | `0.0` |  |
| [`text_errors`](#compareoptions-text_errors) | `bool` | `False` |  |

---

<a id="diff"></a>

### `Diff`

`class` `dataclass` | [src/canything/compare.py:35](../../src/canything/compare.py#L35)

Decorators: `@dataclass`

```python
class Diff
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`path`](#diff-path) | `str` |  |  |
| [`kind`](#diff-kind) | `str` |  |  |
| [`expected`](#diff-expected) | `str` |  |  |
| [`actual`](#diff-actual) | `str` |  |  |
| [`cause`](#diff-cause) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`line`](#diff-line) | method |  |

<a id="diff-line"></a>

#### `Diff.line`

`method` | [src/canything/compare.py:42](../../src/canything/compare.py#L42)

```python
def line(self) -> str
```

**Returns:** `str`

---

<a id="group"></a>

### `Group`

`class` `dataclass` | [src/canything/compare.py:254](../../src/canything/compare.py#L254)

Decorators: `@dataclass`

```python
class Group
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`id`](#group-id) | `str` |  |  |
| [`cause`](#group-cause) | `str` |  |  |
| [`count`](#group-count) | `int` | `0` |  |
| [`examples`](#group-examples) | `list` | `field(default_factory=list)` |  |

---

## Functions

<a id="show"></a>

### `show`

`function` | [src/canything/compare.py:46](../../src/canything/compare.py#L46)

```python
def show(value, limit: int = 60) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` |  |  |  |
| `limit` | `int` | `60` |  |

**Returns:** `str`

*Calls:* [`dumps`](src.canything.casvals.py.md#dumps)

*Called by:* [`compare_call`](#compare_call), [`compare_values`](#compare_values)

---

<a id="compare_values"></a>

### `compare_values`

`function` | [src/canything/compare.py:81](../../src/canything/compare.py#L81)

```python
def compare_values(expected, actual, path: str, diffs: list, opts: CompareOptions) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `expected` |  |  |  |
| `actual` |  |  |  |
| `path` | `str` |  |  |
| `diffs` | `list` |  |  |
| `opts` | `CompareOptions` |  |  |

*Calls:* [`dumps`](src.canything.casvals.py.md#dumps), [`Diff`](#diff), [`show`](#show), [`is_marker`](src.canything.values.py.md#is_marker)

*Called by:* [`compare_call`](#compare_call), [`same`](#same)

---

<a id="compare_call"></a>

### `compare_call`

`function` | [src/canything/compare.py:215](../../src/canything/compare.py#L215)

```python
def compare_call(expected: dict, actual: dict, opts: CompareOptions) -> list[Diff]
```

Compares one recorded case's answer (``ok`` or ``error``) with the port's.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `expected` | `dict` |  |  |
| `actual` | `dict` |  |  |
| `opts` | `CompareOptions` |  |  |

**Returns:** `list[Diff]`

*Calls:* [`Diff`](#diff), [`compare_values`](#compare_values), [`show`](#show)

*Called by:* [`diff`](src.canything.harness.py.md#diff)

---

<a id="group_id"></a>

### `group_id`

`function` | [src/canything/compare.py:270](../../src/canything/compare.py#L270)

```python
def group_id(diff: Diff) -> str
```

A stable id for the likely cause of a difference, so cases from one bug share a group: the cause, and where it happened with list indexes folded.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `diff` | `Diff` |  |  |

**Returns:** `str`

*Called by:* [`group`](#group)

---

<a id="group"></a>

### `group`

`function` | [src/canything/compare.py:287](../../src/canything/compare.py#L287)

```python
def group(diffs: list[Diff]) -> list[Group]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `diffs` | `list[Diff]` |  |  |

**Returns:** `list[Group]`

*Calls:* [`Group`](#group), [`group_id`](#group_id)

---

<a id="same"></a>

### `same`

`function` | [src/canything/compare.py:300](../../src/canything/compare.py#L300)

```python
def same(expected, actual, opts: CompareOptions) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `expected` |  |  |  |
| `actual` |  |  |  |
| `opts` | `CompareOptions` |  |  |

**Returns:** `bool`

*Calls:* [`compare_values`](#compare_values)

---

<a id="record_key"></a>

### `record_key`

`function` | [src/canything/compare.py:306](../../src/canything/compare.py#L306)

```python
def record_key(case: dict) -> tuple
```

The identity of a recorded call: function, class and arguments.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `case` | `dict` |  |  |

**Returns:** `tuple`

*Calls:* [`dumps`](src.canything.casvals.py.md#dumps)

*Called by:* [`diff`](src.canything.harness.py.md#diff)

---

<a id="plain_answer"></a>

### `plain_answer`

`function` | [src/canything/compare.py:312](../../src/canything/compare.py#L312)

```python
def plain_answer(case: dict)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `case` | `dict` |  |  |

*Calls:* [`plain`](src.canything.casvals.py.md#plain)

---

## Constants

<a id="integer"></a>

### `INTEGER`

`constant` | [src/canything/compare.py:23](../../src/canything/compare.py#L23)

```python
INTEGER = re.compile('^-?\\d+$')
```

---

<a id="cause_order"></a>

### `CAUSE_ORDER`

`constant` | [src/canything/compare.py:261](../../src/canything/compare.py#L261)

```python
CAUSE_ORDER
```

---
