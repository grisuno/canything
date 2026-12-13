# `src.canything.bridge`

> Source: [src/canything/bridge.py:1](../../src/canything/bridge.py#L1) | language `py` | coverage 8.3% | [API index](../index.md)

A bridge: a C crate that loads the original's exports and holds the port.

``bridge`` writes ``<root>/c/<unit>-c/`` with:

- ``canything.json``: the manifest (source root, unit, exports, C signatures)
- ``port.h`` / ``port.c``: the declarations and stubs to port
- ``harness.c``: the driver - reads each recorded call, converts its
  arguments, dispatches on the function name and prints the answer
- ``cas.h`` / ``cas.c``: the C runtime (JSON, markers, the call loop)
- ``Makefile``: builds ``build/harness``

## Contents

- **Classes:** [`Manifest`](#manifest)
- **Functions:** [`runtime_dir`](#runtime_dir), [`make_crate`](#make_crate), [`c_ident`](#c_ident), [`render_header`](#render_header), [`render_port_stubs`](#render_port_stubs), [`render_harness`](#render_harness), [`render_makefile`](#render_makefile)
- **Constants:** [`MANIFEST`](#manifest), [`SCHEMA`](#schema), [`LENGTH_NAMES`](#length_names)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_canything_bridge_py__make_crate(["make_crate"])
    n_src_canything_bridge_py__Manifest(["Manifest"])
    n_src_canything_bridge_py__Manifest_save(["Manifest.save"])
    n_src_canything_bridge_py__render_harness(["render_harness"])
    n_src_canything_bridge_py__render_header(["render_header"])
    n_src_canything_bridge_py__render_makefile(["render_makefile"])
    n_src_canything_bridge_py__render_port_stubs(["render_port_stubs"])
    n_src_canything_bridge_py__runtime_dir(["runtime_dir"])
    n_src_canything_bridge_py__c_ident(["c_ident"])
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__Manifest
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__Manifest_save
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__render_harness
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__render_header
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__render_makefile
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__render_port_stubs
    n_src_canything_bridge_py__make_crate --> n_src_canything_bridge_py__runtime_dir
    n_src_canything_bridge_py__render_header --> n_src_canything_bridge_py__c_ident
    n_src_canything_bridge_py__render_port_stubs --> n_src_canything_bridge_py__c_ident
    n_src_canything_bridge_py__render_harness --> n_src_canything_bridge_py__c_ident
```

## Classes

<a id="manifest"></a>

### `Manifest`

`class` `dataclass` | [src/canything/bridge.py:28](../../src/canything/bridge.py#L28)

Decorators: `@dataclass`

```python
class Manifest
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`schema`](#manifest-schema) | `str` |  |  |
| [`root`](#manifest-root) | `str` |  |  |
| [`unit`](#manifest-unit) | `str` |  |  |
| [`language`](#manifest-language) | `str` |  |  |
| [`crate_name`](#manifest-crate_name) | `str` |  |  |
| [`exports`](#manifest-exports) | `list` |  |  |
| [`classes`](#manifest-classes) | `list` | `field(default_factory=list)` |  |
| [`source`](#manifest-source) | `str` | `''` |  |
| [`settings`](#manifest-settings) | `dict` | `field(default_factory=dict)` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`load`](#manifest-load) | classmethod |  |
| [`save`](#manifest-save) | method |  |
| [`export_names`](#manifest-export_names) | method |  |

<a id="manifest-load"></a>

#### `Manifest.load`

`classmethod` | [src/canything/bridge.py:40](../../src/canything/bridge.py#L40)

Decorators: `@classmethod`

```python
def load(cls, crate_dir: Path) -> 'Manifest'
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `crate_dir` | `Path` |  |  |

**Returns:** `'Manifest'`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Called by:* [`main`](src.canything.cworker.py.md#main), [`selftest`](src.canything.selftest.py.md#selftest)

<a id="manifest-save"></a>

#### `Manifest.save`

`method` | [src/canything/bridge.py:51](../../src/canything/bridge.py#L51)

```python
def save(self, crate_dir: Path) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `crate_dir` | `Path` |  |  |

*Called by:* [`make_crate`](#make_crate)

<a id="manifest-export_names"></a>

#### `Manifest.export_names`

`method` | [src/canything/bridge.py:72](../../src/canything/bridge.py#L72)

```python
def export_names(self) -> list
```

**Returns:** `list`

*Called by:* [`record`](src.canything.record.py.md#record)

---

## Functions

<a id="runtime_dir"></a>

### `runtime_dir`

`function` | [src/canything/bridge.py:76](../../src/canything/bridge.py#L76)

```python
def runtime_dir() -> Path
```

**Returns:** `Path`

*Called by:* [`make_crate`](#make_crate)

---

<a id="make_crate"></a>

### `make_crate`

`function` | [src/canything/bridge.py:80](../../src/canything/bridge.py#L80)

```python
def make_crate(root: Path, unit: Unit, out: Path | None = None, name: str | None = None) -> Path
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` |  |  |
| `unit` | `Unit` |  |  |
| `out` | `Path \| None` | `None` |  |
| `name` | `str \| None` | `None` |  |

**Returns:** `Path`

*Calls:* [`Manifest`](#manifest), [`Manifest.save`](#manifest-save), [`render_harness`](#render_harness), [`render_header`](#render_header), [`render_makefile`](#render_makefile), [`render_port_stubs`](#render_port_stubs), [`runtime_dir`](#runtime_dir)

*Called by:* [`selftest`](src.canything.selftest.py.md#selftest)

---

<a id="c_ident"></a>

### `c_ident`

`function` | [src/canything/bridge.py:114](../../src/canything/bridge.py#L114)

```python
def c_ident(name: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `str`

*Called by:* [`render_harness`](#render_harness), [`render_header`](#render_header), [`render_port_stubs`](#render_port_stubs)

---

<a id="render_header"></a>

### `render_header`

`function` | [src/canything/bridge.py:131](../../src/canything/bridge.py#L131)

```python
def render_header(manifest: Manifest) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `Manifest` |  |  |

**Returns:** `str`

*Calls:* [`c_ident`](#c_ident)

*Called by:* [`make_crate`](#make_crate)

---

<a id="render_port_stubs"></a>

### `render_port_stubs`

`function` | [src/canything/bridge.py:175](../../src/canything/bridge.py#L175)

```python
def render_port_stubs(manifest: Manifest) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `Manifest` |  |  |

**Returns:** `str`

*Calls:* [`c_ident`](#c_ident)

*Called by:* [`make_crate`](#make_crate)

---

<a id="render_harness"></a>

### `render_harness`

`function` | [src/canything/bridge.py:281](../../src/canything/bridge.py#L281)

```python
def render_harness(manifest: Manifest) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `Manifest` |  |  |

**Returns:** `str`

*Calls:* [`c_ident`](#c_ident)

*Called by:* [`make_crate`](#make_crate)

---

<a id="render_makefile"></a>

### `render_makefile`

`function` | [src/canything/bridge.py:338](../../src/canything/bridge.py#L338)

```python
def render_makefile(crate_name: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `crate_name` | `str` |  |  |

**Returns:** `str`

*Called by:* [`make_crate`](#make_crate)

---

## Constants

<a id="manifest"></a>

### `MANIFEST`

`constant` | [src/canything/bridge.py:23](../../src/canything/bridge.py#L23)

```python
MANIFEST = 'canything.json'
```

---

<a id="schema"></a>

### `SCHEMA`

`constant` | [src/canything/bridge.py:24](../../src/canything/bridge.py#L24)

```python
SCHEMA = 'canything/manifest@1'
```

---

<a id="length_names"></a>

### `LENGTH_NAMES`

`constant` | [src/canything/bridge.py:239](../../src/canything/bridge.py#L239)

```python
LENGTH_NAMES = {'n', 'len', 'length', 'count', 'size', 'num', 'cnt', 'l'}
```

---
