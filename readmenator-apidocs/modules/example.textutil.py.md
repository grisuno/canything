# `example.textutil`

> Source: [example/textutil.py:1](../../example/textutil.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

A small original to port to C, used by the README walkthrough.

## Contents

- **Functions:** [`has_at`](#has_at), [`clamp`](#clamp), [`initials`](#initials)

## Functions

<a id="has_at"></a>

### `has_at`

`function` | [example/textutil.py:4](../../example/textutil.py#L4)

```python
def has_at(text: str) -> bool
```

True when text contains an @.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `bool`

---

<a id="clamp"></a>

### `clamp`

`function` | [example/textutil.py:9](../../example/textutil.py#L9)

```python
def clamp(value: int, low: int, high: int) -> int
```

value kept between low and high.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `int` |  |  |
| `low` | `int` |  |  |
| `high` | `int` |  |  |

**Returns:** `int`

---

<a id="initials"></a>

### `initials`

`function` | [example/textutil.py:18](../../example/textutil.py#L18)

```python
def initials(name: str) -> str
```

The first character of each word: "ada lovelace" -> "al".

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `str`

---
