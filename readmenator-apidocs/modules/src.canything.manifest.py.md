# `src.canything.manifest`

> Source: [src/canything/manifest.py:1](../../src/canything/manifest.py#L1) | language `py` | coverage 21.4% | [API index](../index.md)

What a repo holds and what to port first: units, exports, C signatures.

Reads a repository without running it or changing it. For each source file it
finds the exported functions and classes, maps each parameter's type to the C
type the port will take, and ranks the units by how much of the code depends
on them. Python is read with ``ast``, C with a small declaration scanner, and
Go and TypeScript/JavaScript with line-level heuristics.

## Contents

- **Classes:** [`Param`](#param), [`Export`](#export), [`Unit`](#unit), [`Analysis`](#analysis)
- **Functions:** [`detect_language`](#detect_language), [`analyze`](#analyze), [`c_type_for`](#c_type_for), [`is_native_c_type`](#is_native_c_type), [`pointee_of`](#pointee_of)
- **Constants:** [`SKIP_DIRS`](#skip_dirs), [`LANGUAGE_BY_EXT`](#language_by_ext), [`SOURCE_EXTS`](#source_exts), [`INT_TYPES`](#int_types), [`C_SCALARS`](#c_scalars), [`PY_SCALARS`](#py_scalars), [`C_KEYWORDS`](#c_keywords), [`C_POINTEES`](#c_pointees)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Param
    Param : str name
    Param : str ts_type
    Param : str c_type
    Param : bool native
    Param : to_json()
    class Export
    Export : str name
    Export : str returns
    Export : str c_return
    Export : list params
    Export : str doc
    Export : int line
    Export : str class_name
    Export : to_json()
    class Unit
    Unit : str id
    Unit : str path
    Unit : str language
    Unit : list exports
    Unit : list classes
    Unit : list imports
    Unit : int lines
    Unit : score()
    class Analysis
    Analysis : str root
    Analysis : str language
    Analysis : list units
    Analysis : list warnings
    Analysis : unit_by_id()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_manifest_py__analyze(["analyze"])
    n_src_canything_manifest_py__Analysis(["Analysis"])
    n_src_canything_manifest_py__detect_language(["detect_language"])
    n_src_canything_manifest_py__analyze --> n_src_canything_manifest_py__Analysis
    n_src_canything_manifest_py__analyze --> n_src_canything_manifest_py__detect_language
```

## Classes

<a id="param"></a>

### `Param`

`class` `dataclass` | [src/canything/manifest.py:36](../../src/canything/manifest.py#L36)

Decorators: `@dataclass`

```python
class Param
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`name`](#param-name) | `str` |  |  |
| [`ts_type`](#param-ts_type) | `str` |  |  |
| [`c_type`](#param-c_type) | `str` |  |  |
| [`native`](#param-native) | `bool` | `False` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#param-to_json) | method |  |

<a id="param-to_json"></a>

#### `Param.to_json`

`method` | [src/canything/manifest.py:42](../../src/canything/manifest.py#L42)

```python
def to_json(self)
```

---

<a id="export"></a>

### `Export`

`class` `dataclass` | [src/canything/manifest.py:47](../../src/canything/manifest.py#L47)

Decorators: `@dataclass`

```python
class Export
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`name`](#export-name) | `str` |  |  |
| [`returns`](#export-returns) | `str` |  |  |
| [`c_return`](#export-c_return) | `str` |  |  |
| [`params`](#export-params) | `list` | `field(default_factory=list)` |  |
| [`doc`](#export-doc) | `str` | `''` |  |
| [`line`](#export-line) | `int` | `0` |  |
| [`class_name`](#export-class_name) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#export-to_json) | method |  |

<a id="export-to_json"></a>

#### `Export.to_json`

`method` | [src/canything/manifest.py:56](../../src/canything/manifest.py#L56)

```python
def to_json(self)
```

---

<a id="unit"></a>

### `Unit`

`class` `dataclass` | [src/canything/manifest.py:68](../../src/canything/manifest.py#L68)

Decorators: `@dataclass`

```python
class Unit
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`id`](#unit-id) | `str` |  |  |
| [`path`](#unit-path) | `str` |  |  |
| [`language`](#unit-language) | `str` |  |  |
| [`exports`](#unit-exports) | `list` | `field(default_factory=list)` |  |
| [`classes`](#unit-classes) | `list` | `field(default_factory=list)` |  |
| [`imports`](#unit-imports) | `list` | `field(default_factory=list)` |  |
| [`lines`](#unit-lines) | `int` | `0` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`score`](#unit-score) | method |  |

<a id="unit-score"></a>

#### `Unit.score`

`method` | [src/canything/manifest.py:77](../../src/canything/manifest.py#L77)

```python
def score(self) -> float
```

**Returns:** `float`

---

<a id="analysis"></a>

### `Analysis`

`class` `dataclass` | [src/canything/manifest.py:82](../../src/canything/manifest.py#L82)

Decorators: `@dataclass`

```python
class Analysis
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`root`](#analysis-root) | `str` |  |  |
| [`language`](#analysis-language) | `str` |  |  |
| [`units`](#analysis-units) | `list` |  |  |
| [`warnings`](#analysis-warnings) | `list` | `field(default_factory=list)` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`unit_by_id`](#analysis-unit_by_id) | method |  |

<a id="analysis-unit_by_id"></a>

#### `Analysis.unit_by_id`

`method` | [src/canything/manifest.py:88](../../src/canything/manifest.py#L88)

```python
def unit_by_id(self, unit_id: str)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `unit_id` | `str` |  |  |

---

## Functions

<a id="detect_language"></a>

### `detect_language`

`function` | [src/canything/manifest.py:111](../../src/canything/manifest.py#L111)

```python
def detect_language(root: Path) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` |  |  |

**Returns:** `str`

*Called by:* [`analyze`](#analyze)

---

<a id="analyze"></a>

### `analyze`

`function` | [src/canything/manifest.py:125](../../src/canything/manifest.py#L125)

```python
def analyze(root: Path, language: str | None = None) -> Analysis
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` |  |  |
| `language` | `str \| None` | `None` |  |

**Returns:** `Analysis`

*Calls:* [`Analysis`](#analysis), [`detect_language`](#detect_language)

*Called by:* [`selftest`](src.canything.selftest.py.md#selftest)

---

<a id="c_type_for"></a>

### `c_type_for`

`function` | [src/canything/manifest.py:186](../../src/canything/manifest.py#L186)

```python
def c_type_for(ts_type: str) -> str
```

The C type a port parameter takes for a source-language type.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ts_type` | `str` |  |  |

**Returns:** `str`

---

<a id="is_native_c_type"></a>

### `is_native_c_type`

`function` | [src/canything/manifest.py:219](../../src/canything/manifest.py#L219)

```python
def is_native_c_type(c_type: str) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `c_type` | `str` |  |  |

**Returns:** `bool`

---

<a id="pointee_of"></a>

### `pointee_of`

`function` | [src/canything/manifest.py:373](../../src/canything/manifest.py#L373)

```python
def pointee_of(c_type: str) -> str | None
```

The type a pointer points at, normalized (`const int *` -> `int`), or None when the type is not a pointer.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `c_type` | `str` |  |  |

**Returns:** `str | None`

---

## Constants

<a id="skip_dirs"></a>

### `SKIP_DIRS`

`constant` | [src/canything/manifest.py:18](../../src/canything/manifest.py#L18)

```python
SKIP_DIRS
```

---

<a id="language_by_ext"></a>

### `LANGUAGE_BY_EXT`

`constant` | [src/canything/manifest.py:24](../../src/canything/manifest.py#L24)

```python
LANGUAGE_BY_EXT
```

---

<a id="source_exts"></a>

### `SOURCE_EXTS`

`constant` | [src/canything/manifest.py:32](../../src/canything/manifest.py#L32)

```python
SOURCE_EXTS = set(LANGUAGE_BY_EXT)
```

---

<a id="int_types"></a>

### `INT_TYPES`

`constant` | [src/canything/manifest.py:172](../../src/canything/manifest.py#L172)

```python
INT_TYPES
```

---

<a id="c_scalars"></a>

### `C_SCALARS`

`constant` | [src/canything/manifest.py:176](../../src/canything/manifest.py#L176)

```python
C_SCALARS
```

---

<a id="py_scalars"></a>

### `PY_SCALARS`

`constant` | [src/canything/manifest.py:228](../../src/canything/manifest.py#L228)

```python
PY_SCALARS
```

---

<a id="c_keywords"></a>

### `C_KEYWORDS`

`constant` | [src/canything/manifest.py:322](../../src/canything/manifest.py#L322)

```python
C_KEYWORDS
```

---

<a id="c_pointees"></a>

### `C_POINTEES`

`constant` | [src/canything/manifest.py:358](../../src/canything/manifest.py#L358)

```python
C_POINTEES
```

---
