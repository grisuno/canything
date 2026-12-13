# `src.canything.generate`

> Source: [src/canything/generate.py:1](../../src/canything/generate.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

Choosing inputs: the edge cases and traps a recording runs each function on.

The seed comes from the function's name, so recording again draws the same
calls. Each parameter is filled from its declared type: strings get the empty
string, case variants, separators, unicode, emoji and a BOM; numbers get the
edges of doubles and integers; structured values get small objects, lists and
a wrong-shaped value now and then so error paths are recorded too.

## Contents

- **Classes:** [`Param`](#param)
- **Functions:** [`split_type`](#split_type), [`base_of`](#base_of), [`kind_of`](#kind_of), [`generate`](#generate), [`wrong_shape`](#wrong_shape), [`cases_for`](#cases_for), [`pair_lengths`](#pair_lengths), [`traps_for`](#traps_for), [`traps_of`](#traps_of), [`perturb`](#perturb)
- **Constants:** [`STRINGS`](#strings), [`STRING_TRAPS`](#string_traps), [`NUMBERS`](#numbers), [`NUMBER_TRAPS`](#number_traps), [`INTEGERS`](#integers), [`INTEGER_TRAPS`](#integer_traps), [`HUGE`](#huge), [`ANY_VALUES`](#any_values), [`LISTS`](#lists), [`DICTS`](#dicts), [`DATES`](#dates), [`LENGTH_NAMES`](#length_names)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_generate_py__kind_of(["kind_of"])
    n_src_canything_generate_py__base_of(["base_of"])
    n_src_canything_generate_py__generate(["generate"])
    n_src_canything_generate_py__split_type(["split_type"])
    n_src_canything_generate_py__wrong_shape(["wrong_shape"])
    n_src_canything_generate_py__cases_for(["cases_for"])
    n_src_canything_generate_py__pair_lengths(["pair_lengths"])
    n_src_canything_generate_py__traps_for(["traps_for"])
    n_src_canything_generate_py__traps_of(["traps_of"])
    n_src_canything_generate_py__kind_of --> n_src_canything_generate_py__base_of
    n_src_canything_generate_py__generate --> n_src_canything_generate_py__base_of
    n_src_canything_generate_py__generate --> n_src_canything_generate_py__kind_of
    n_src_canything_generate_py__generate --> n_src_canything_generate_py__split_type
    n_src_canything_generate_py__generate --> n_src_canything_generate_py__wrong_shape
    n_src_canything_generate_py__cases_for --> n_src_canything_generate_py__generate
    n_src_canything_generate_py__cases_for --> n_src_canything_generate_py__pair_lengths
    n_src_canything_generate_py__cases_for --> n_src_canything_generate_py__traps_for
    n_src_canything_generate_py__cases_for --> n_src_canything_generate_py__traps_of
    n_src_canything_generate_py__pair_lengths --> n_src_canything_generate_py__kind_of
    n_src_canything_generate_py__traps_for --> n_src_canything_generate_py__kind_of
    n_src_canything_generate_py__traps_of --> n_src_canything_generate_py__kind_of
```

## Classes

<a id="param"></a>

### `Param`

`class` | [src/canything/generate.py:56](../../src/canything/generate.py#L56)

```python
class Param
```

A parameter as the generator reads it: a name and its source type.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#param-__init__) | constructor |  |
| [`from_manifest`](#param-from_manifest) | classmethod |  |

<a id="param-__init__"></a>

#### `Param.__init__`

`constructor` | [src/canything/generate.py:59](../../src/canything/generate.py#L59)

```python
def __init__(self, name: str, ts_type: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `ts_type` | `str` |  |  |

<a id="param-from_manifest"></a>

#### `Param.from_manifest`

`classmethod` | [src/canything/generate.py:64](../../src/canything/generate.py#L64)

Decorators: `@classmethod`

```python
def from_manifest(cls, param: dict) -> 'Param'
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `param` | `dict` |  |  |

**Returns:** `'Param'`

*Called by:* [`record`](src.canything.record.py.md#record)

---

## Functions

<a id="split_type"></a>

### `split_type`

`function` | [src/canything/generate.py:69](../../src/canything/generate.py#L69)

```python
def split_type(text: str) -> list[str]
```

Splits a union type at its top-level ``|`` or ``,``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `list[str]`

*Called by:* [`generate`](#generate)

---

<a id="base_of"></a>

### `base_of`

`function` | [src/canything/generate.py:90](../../src/canything/generate.py#L90)

```python
def base_of(text: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `str`

*Called by:* [`generate`](#generate), [`kind_of`](#kind_of)

---

<a id="kind_of"></a>

### `kind_of`

`function` | [src/canything/generate.py:99](../../src/canything/generate.py#L99)

```python
def kind_of(text: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `str`

*Calls:* [`base_of`](#base_of)

*Called by:* [`generate`](#generate), [`pair_lengths`](#pair_lengths), [`traps_for`](#traps_for), [`traps_of`](#traps_of)

---

<a id="generate"></a>

### `generate`

`function` | [src/canything/generate.py:137](../../src/canything/generate.py#L137)

```python
def generate(param_type: str, rng: random.Random, traps: bool = False)
```

One value of the declared type.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `param_type` | `str` |  |  |
| `rng` | `random.Random` |  |  |
| `traps` | `bool` | `False` |  |

*Calls:* [`base_of`](#base_of), [`kind_of`](#kind_of), [`split_type`](#split_type), [`wrong_shape`](#wrong_shape)

*Called by:* [`cases_for`](#cases_for)

---

<a id="wrong_shape"></a>

### `wrong_shape`

`function` | [src/canything/generate.py:175](../../src/canything/generate.py#L175)

```python
def wrong_shape(rng: random.Random)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rng` | `random.Random` |  |  |

*Called by:* [`generate`](#generate)

---

<a id="cases_for"></a>

### `cases_for`

`function` | [src/canything/generate.py:179](../../src/canything/generate.py#L179)

```python
def cases_for(name: str, params: list, count: int, seed_extra: str = '') -> list[list]
```

[`count`](src.canything.compare.py.md#group-count) calls for one function: generated calls, then traps.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `params` | `list` |  |  |
| `count` | `int` |  |  |
| `seed_extra` | `str` | `''` |  |

**Returns:** `list[list]`

*Calls:* [`generate`](#generate), [`pair_lengths`](#pair_lengths), [`traps_for`](#traps_for), [`traps_of`](#traps_of)

*Called by:* [`record`](src.canything.record.py.md#record)

---

<a id="pair_lengths"></a>

### `pair_lengths`

`function` | [src/canything/generate.py:208](../../src/canything/generate.py#L208)

```python
def pair_lengths(args: list, params: list) -> list
```

A length parameter (`n`, `len`, [`count`](src.canything.compare.py.md#group-count)) takes the length of the array before it, so a pointer and its length agree; a pointer gets a list.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `list` |  |  |
| `params` | `list` |  |  |

**Returns:** `list`

*Calls:* [`kind_of`](#kind_of)

*Called by:* [`cases_for`](#cases_for)

---

<a id="traps_for"></a>

### `traps_for`

`function` | [src/canything/generate.py:227](../../src/canything/generate.py#L227)

```python
def traps_for(param_type: str) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `param_type` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`kind_of`](#kind_of)

*Called by:* [`cases_for`](#cases_for)

---

<a id="traps_of"></a>

### `traps_of`

`function` | [src/canything/generate.py:231](../../src/canything/generate.py#L231)

```python
def traps_of(param_type: str) -> list
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `param_type` | `str` |  |  |

**Returns:** `list`

*Calls:* [`kind_of`](#kind_of)

*Called by:* [`cases_for`](#cases_for)

---

<a id="perturb"></a>

### `perturb`

`function` | [src/canything/generate.py:242](../../src/canything/generate.py#L242)

```python
def perturb(args: list, rng: random.Random) -> list
```

A recorded call with one argument changed (for gate's held-out step).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `list` |  |  |
| `rng` | `random.Random` |  |  |

**Returns:** `list`

---

## Constants

<a id="strings"></a>

### `STRINGS`

`constant` | [src/canything/generate.py:16](../../src/canything/generate.py#L16)

```python
STRINGS
```

---

<a id="string_traps"></a>

### `STRING_TRAPS`

`constant` | [src/canything/generate.py:24](../../src/canything/generate.py#L24)

```python
STRING_TRAPS
```

---

<a id="numbers"></a>

### `NUMBERS`

`constant` | [src/canything/generate.py:28](../../src/canything/generate.py#L28)

```python
NUMBERS
```

---

<a id="number_traps"></a>

### `NUMBER_TRAPS`

`constant` | [src/canything/generate.py:33](../../src/canything/generate.py#L33)

```python
NUMBER_TRAPS
```

---

<a id="integers"></a>

### `INTEGERS`

`constant` | [src/canything/generate.py:36](../../src/canything/generate.py#L36)

```python
INTEGERS
```

---

<a id="integer_traps"></a>

### `INTEGER_TRAPS`

`constant` | [src/canything/generate.py:39](../../src/canything/generate.py#L39)

```python
INTEGER_TRAPS = [-7, 2 ** 31, -2 ** 31 - 1, 2 ** 53 + 1]
```

---

<a id="huge"></a>

### `HUGE`

`constant` | [src/canything/generate.py:42](../../src/canything/generate.py#L42)

```python
HUGE = {2 ** 63 - 1, -2 ** 63, 2 ** 53 + 1, 2 ** 31, 2 ** 31 - 1}
```

---

<a id="any_values"></a>

### `ANY_VALUES`

`constant` | [src/canything/generate.py:44](../../src/canything/generate.py#L44)

```python
ANY_VALUES
```

---

<a id="lists"></a>

### `LISTS`

`constant` | [src/canything/generate.py:47](../../src/canything/generate.py#L47)

```python
LISTS
```

---

<a id="dicts"></a>

### `DICTS`

`constant` | [src/canything/generate.py:50](../../src/canything/generate.py#L50)

```python
DICTS
```

---

<a id="dates"></a>

### `DATES`

`constant` | [src/canything/generate.py:53](../../src/canything/generate.py#L53)

```python
DATES = ['1970-01-01T00:00:00Z', '1969-07-20T20:17:00Z', '2024-02-29T12:00:00.123Z']
```

---

<a id="length_names"></a>

### `LENGTH_NAMES`

`constant` | [src/canything/generate.py:134](../../src/canything/generate.py#L134)

```python
LENGTH_NAMES = {'n', 'len', 'length', 'count', 'size', 'num', 'cnt', 'l'}
```

---
