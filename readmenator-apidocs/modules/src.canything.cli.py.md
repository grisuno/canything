# `src.canything.cli`

> Source: [src/canything/cli.py:1](../../src/canything/cli.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

The command line: the same steps as rust-anything, aimed at C.

canything analyze <repo>             plan: units, exports, C signatures
canything bridge <repo> <unit>       scaffold the C crate and the harness
canything record <crate>            run the original, save cases.jsonl
canything build <crate>             compile the harness
canything diff <crate>              replay the cases against the port
canything gate <crate>              every check before the port counts as done
canything fuzz <crate>              fresh inputs, original against port
canything bench <crate>             time the port on the recorded cases
canything cases <crate>             what the recording holds
canything selftest                  check the checking

## Contents

- **Functions:** [`main`](#main)

## Functions

<a id="main"></a>

### `main`

`function` | [src/canything/cli.py:28](../../src/canything/cli.py#L28)

```python
def main(argv: list[str] | None = None) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` | `list[str] \| None` | `None` |  |

**Returns:** `int`

---
