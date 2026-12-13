"""What a repo holds and what to port first: units, exports, C signatures.

Reads a repository without running it or changing it. For each source file it
finds the exported functions and classes, maps each parameter's type to the C
type the port will take, and ranks the units by how much of the code depends
on them. Python is read with ``ast``, C with a small declaration scanner, and
Go and TypeScript/JavaScript with line-level heuristics.
"""

from __future__ import annotations

import ast
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv", "env",
    "target", "build", "dist", ".canything", ".mypy_cache", ".pytest_cache",
    "vendor", ".tox", "site-packages", "rust",
}

LANGUAGE_BY_EXT = {
    ".py": "python",
    ".c": "c",
    ".h": "c",
    ".go": "go",
    ".ts": "ts", ".tsx": "ts", ".js": "ts", ".mjs": "ts", ".cjs": "ts", ".jsx": "ts",
}

SOURCE_EXTS = set(LANGUAGE_BY_EXT)


@dataclass
class Param:
    name: str
    ts_type: str
    c_type: str
    native: bool = False  # the C signature already names the exact type

    def to_json(self):
        return {"name": self.name, "type": self.c_type, "origin": self.ts_type}


@dataclass
class Export:
    name: str
    returns: str
    c_return: str
    params: list = field(default_factory=list)
    doc: str = ""
    line: int = 0
    class_name: str = ""

    def to_json(self):
        return {
            "name": self.name,
            "returns": self.c_return,
            "origin": self.returns,
            "params": [p.to_json() for p in self.params],
            "doc": self.doc,
            "class": self.class_name or None,
        }


@dataclass
class Unit:
    id: str
    path: str
    language: str
    exports: list = field(default_factory=list)
    classes: list = field(default_factory=list)
    imports: list = field(default_factory=list)
    lines: int = 0

    def score(self) -> float:
        return float(len(self.exports) + len(self.classes))


@dataclass
class Analysis:
    root: str
    language: str
    units: list
    warnings: list = field(default_factory=list)

    def unit_by_id(self, unit_id: str):
        for u in self.units:
            if u.id == unit_id:
                return u
        for u in self.units:
            if u.path == unit_id or unit_id.startswith(u.id + ":") or unit_id.startswith(
                    u.id + "."):
                return u
        return None


def _prune(dirpath: str, dirnames: list) -> None:
    """Skips hidden, vendored and generated folders (crates with a manifest)."""
    keep = []
    for d in dirnames:
        if d in SKIP_DIRS or d.startswith("."):
            continue
        if os.path.isfile(os.path.join(dirpath, d, "canything.json")):
            continue
        keep.append(d)
    dirnames[:] = keep


def detect_language(root: Path) -> str:
    counts: dict[str, int] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        _prune(dirpath, dirnames)
        for name in filenames:
            ext = os.path.splitext(name)[1]
            lang = LANGUAGE_BY_EXT.get(ext)
            if lang:
                counts[lang] = counts.get(lang, 0) + 1
    if not counts:
        return "python"
    return max(counts, key=lambda k: counts[k])


def analyze(root: Path, language: str | None = None) -> Analysis:
    root = root.resolve()
    language = language or detect_language(root)
    units = []
    for dirpath, dirnames, filenames in os.walk(root):
        _prune(dirpath, dirnames)
        dirnames.sort()
        for name in sorted(filenames):
            path = Path(dirpath) / name
            ext = path.suffix
            if LANGUAGE_BY_EXT.get(ext) != language:
                continue
            text = _read(path)
            if text is None:
                continue
            rel = str(path.relative_to(root))
            if language == "python":
                unit = _python_unit(rel, text)
            elif language == "c":
                unit = _c_unit(rel, text)
            elif language == "go":
                unit = _go_unit(rel, text)
            else:
                unit = _ts_unit(rel, text)
            if unit and (unit.exports or unit.classes):
                units.append(unit)
    units.sort(key=lambda u: (-u.score(), u.id))
    return Analysis(str(root), language, units)


def _read(path: Path):
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if b"\0" in data[:4096]:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1")


# ---------------------------------------------------------------------------
# types -> C
# ---------------------------------------------------------------------------

INT_TYPES = {"int", "long", "short", "size_t", "ssize_t", "unsigned", "int32_t",
             "int64_t", "uint32_t", "uint64_t", "int8_t", "int16_t", "uint8_t",
             "uint16_t", "bool", "_Bool", "char"}

C_SCALARS = {
    "int": "int", "long": "long", "short": "short", "char": "char",
    "unsigned": "unsigned", "size_t": "size_t", "ssize_t": "ssize_t",
    "float": "float", "double": "double", "void": "void", "bool": "_Bool",
    "_Bool": "_Bool", "int32_t": "int32_t", "int64_t": "int64_t",
    "uint32_t": "uint32_t", "uint64_t": "uint64_t", "int8_t": "int8_t",
    "int16_t": "int16_t", "uint8_t": "uint8_t", "uint16_t": "uint16_t",
}


def c_type_for(ts_type: str) -> str:
    """The C type a port parameter takes for a source-language type."""
    t = (ts_type or "").strip()
    t = re.sub(r"\s+", "", t)
    if not t or t in ("any", "unknown", "object", "?", "Any"):
        return "const char *"
    base = t.rstrip("?")
    optional = base != t
    if base in ("string", "str", "String", "Text", "bytes", "bytearray"):
        return "const char *"
    if base in ("number", "float", "Float", "float64", "f64", "number.float"):
        return "double"
    if base in ("int", "integer", "Int", "int32", "int64", "i32", "i64", "uint",
                "uint32", "uint64", "u32", "u64", "usize", "isize", "rune", "byte"):
        return "long long"
    if base in ("boolean", "bool", "Bool"):
        return "int"
    if base in ("void", "None", "null", "undefined", "nil"):
        return "void"
    if base in C_SCALARS:
        return C_SCALARS[base]
    if base.startswith("*") or base.endswith("*"):
        return "const char *"
    if base.startswith("[") or base.startswith("[]") or base in ("list", "List",
                                                                 "array", "[]byte"):
        return "[list]"
    if base.startswith("dict") or base in ("map", "Map", "object{}"):
        return "[map]"
    if optional:
        return "const char *"
    return "const char *"


def is_native_c_type(c_type: str) -> bool:
    return c_type in C_SCALARS or c_type in (
        "constchar*", "char*", "constchar**", "struct", "void*", "constvoid*")


# ---------------------------------------------------------------------------
# Python
# ---------------------------------------------------------------------------

PY_SCALARS = {"int": "int", "float": "float", "bool": "bool", "str": "str",
              "bytes": "bytes", "bytearray": "bytes", "complex": "complex"}


def _annotation(node) -> str:
    if node is None:
        return "any"
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Constant):
        return repr(node.value)
    if isinstance(node, ast.Attribute):
        return _annotation(node.value) + "." + node.attr
    if isinstance(node, ast.Subscript):
        inner = _annotation(node.slice)
        return f"{_annotation(node.value)}[{inner}]"
    if isinstance(node, ast.BinOp):
        return _annotation(node.left) + "|" + _annotation(node.right)
    if isinstance(node, ast.Tuple):
        return ",".join(_annotation(e) for e in node.elts)
    if isinstance(node, ast.List):
        return "list[" + ",".join(_annotation(e) for e in node.elts) + "]"
    if isinstance(node, ast.ListComp):
        return "list"
    return "any"


def _py_params(fn: ast.FunctionDef) -> list:
    args = fn.args
    all_args = list(args.posonlyargs) + list(args.args)
    defaults = [None] * (len(all_args) - len(args.defaults)) + list(args.defaults)
    params = []
    for a, d in zip(all_args, defaults):
        if a.arg == "self":
            continue
        ts = _annotation(a.annotation)
        if ts == "any" and d is not None and isinstance(d, ast.Constant):
            ts = type(d.value).__name__
        params.append(Param(a.arg, ts, c_type_for(ts)))
    for a in args.kwonlyargs:
        ts = _annotation(a.annotation)
        params.append(Param(a.arg, ts, c_type_for(ts)))
    for a in (args.vararg, args.kwarg):
        if a is not None:
            params.append(Param(a.arg, "any", "const char *"))
    return params


def _is_public(name: str) -> bool:
    return not name.startswith("_")


def _python_unit(rel: str, text: str):
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return None
    unit = Unit(rel, rel, "python", lines=text.count("\n") + 1)
    module_exports = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and _is_public(node.name):
            returns = _annotation(node.returns)
            module_exports.append(Export(node.name, returns, c_type_for(returns),
                                         _py_params(node),
                                         ast.get_docstring(node) or "", node.lineno))
        elif isinstance(node, ast.ClassDef) and _is_public(node.name):
            methods = []
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and \
                        _is_public(item.name) and item.name != "__init__":
                    returns = _annotation(item.returns)
                    methods.append(Export(item.name, returns, c_type_for(returns),
                                          _py_params(item), ast.get_docstring(item) or "",
                                          item.lineno, node.name))
            if methods:
                unit.classes.append({"name": node.name, "methods": [m.name for m in methods],
                                     "line": node.lineno})
                module_exports.extend(methods)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                unit.imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            unit.imports.append(node.module)
    has_main = "__main__" in text
    unit.exports = module_exports
    if has_main and "__main__" not in [e.name for e in module_exports]:
        unit.exports.append(Export("main", "None", "void", [], "the script's entry point"))
    return unit


# ---------------------------------------------------------------------------
# C
# ---------------------------------------------------------------------------

C_KEYWORDS = {"if", "for", "while", "switch", "return", "sizeof", "do", "else", "case",
              "goto", "break", "continue", "typedef", "struct", "union", "enum",
              "static", "inline", "extern", "register", "volatile", "const"}

_C_DECL = re.compile(
    r"^(?P<ret>(?:const\s+|unsigned\s+|signed\s+|struct\s+|enum\s+)*[A-Za-z_][A-Za-z0-9_]*(?:\s*\*+)?)\s*"
    r"(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\((?P<params>[^)]*)\)\s*(?P<end>[;{])",
    re.M)


def _strip_c_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def _c_params(text: str) -> list:
    params = []
    if not text.strip() or text.strip() == "void":
        return params
    for i, part in enumerate(text.split(",")):
        part = part.strip()
        if part == "..." or not part:
            continue
        name = f"arg{i}"
        rest = part
        m = re.search(r"([A-Za-z_][A-Za-z0-9_]*)\s*(\[[^\]]*\])?$", part)
        if m and m.group(1) not in C_KEYWORDS and not part.endswith("*"):
            name = m.group(1)
            rest = part[:m.start(1)].strip()
        if "[]" in part:
            rest = rest.replace("[]", "").strip() + " *"
        native = _canonical_c(rest)
        params.append(Param(name, native, native, True))
    return params


C_POINTEES = {"char", "int", "unsigned", "long", "short", "double", "float",
              "size_t", "ssize_t", "int32_t", "int64_t", "uint32_t", "uint64_t",
              "uint8_t", "int8_t", "unsignedint", "unsignedlong", "longlong",
              "unsignedlonglong", "unsignedchar", "void"}


def _canonical_c(text: str) -> str:
    """A C type as written: `const int*` -> `const int *`."""
    text = re.sub(r"\s+", " ", text.strip())
    stars = text.count("*")
    base = text.replace("*", "").strip()
    base = re.sub(r"\s+", " ", base)
    return (base + " " + "*" * stars).strip() if stars else base


def pointee_of(c_type: str) -> str | None:
    """The type a pointer points at, normalized (`const int *` -> `int`),
    or None when the type is not a pointer."""
    if "*" not in c_type:
        return None
    base = c_type.replace("*", "").replace("const", "").strip()
    base = base.replace("unsigned ", "unsigned").replace(" ", "")
    return base or "void"


def _c_unit(rel: str, text: str):
    unit = Unit(rel, rel, "c", lines=text.count("\n") + 1)
    clean = _strip_c_comments(text)
    for m in _C_DECL.finditer(clean):
        ret = m.group("ret").strip()
        name = m.group("name")
        if name in C_KEYWORDS or ret.split()[0] in ("typedef",):
            continue
        if ret.strip() in ("return", "else"):
            continue
        ret_type = _canonical_c(ret)
        params = _c_params(m.group("params"))
        unit.exports.append(Export(name, ret_type, ret_type, params))
    includes = re.findall(r'#include\s+"([^"]+)"', text)
    unit.imports.extend(includes)
    return unit


# ---------------------------------------------------------------------------
# Go
# ---------------------------------------------------------------------------

_GO_FUNC = re.compile(r"^func\s+(?:\([^)]*\)\s*)?(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*"
                      r"\((?P<params>[^)]*)\)\s*(?P<ret>[^{\n]*)\{", re.M)
_GO_TYPES = {
    "string": "string", "int": "int", "int64": "int64", "int32": "int32",
    "float64": "float64", "float32": "float32", "bool": "bool", "byte": "byte",
    "rune": "rune", "uint64": "uint64", "uint": "uint", "error": "error",
}


def _go_unit(rel: str, text: str):
    unit = Unit(rel, rel, "go", lines=text.count("\n") + 1)
    package = re.search(r"^package\s+(\w+)", text, re.M)
    for m in _GO_FUNC.finditer(text):
        name = m.group("name")
        if not name[:1].isupper():
            continue
        params = []
        for part in m.group("params").split(","):
            part = part.strip()
            if not part:
                continue
            bits = part.split()
            pname, ptype = bits[0], " ".join(bits[1:]) if len(bits) > 1 else bits[0]
            if len(bits) == 1:
                pname, ptype = f"arg{len(params)}", bits[0]
            params.append(Param(pname, ptype, c_type_for(_GO_TYPES.get(ptype, "any"))))
        ret = m.group("ret").strip()
        ret = ret.strip("()").strip()
        if ret.startswith("("):
            ret = ret.split(",")[0].strip(" )")
        unit.exports.append(Export(name, ret or "void", c_type_for(
            _GO_TYPES.get(ret, ret) if ret else "void"), params))
    unit.imports.extend(re.findall(r'^\s*"([^"]+)"\s*$', text, re.M))
    if package:
        unit.id = f"{package.group(1)}/{Path(rel).stem}"
    return unit


# ---------------------------------------------------------------------------
# TypeScript / JavaScript
# ---------------------------------------------------------------------------

_TS_EXPORT = re.compile(r"export\s+(?:async\s+)?function\s+(?P<name>\w+)\s*"
                        r"\((?P<params>[^)]*)\)\s*(?::\s*(?P<ret>[^{]+))?\{", re.M)
_TS_ARROW = re.compile(r"export\s+const\s+(?P<name>\w+)\s*(?::[^=]+)?=\s*"
                       r"(?:async\s*)?\((?P<params>[^)]*)\)\s*(?::\s*(?P<ret>[^=]+))?=>", re.M)
_TS_CLASS = re.compile(r"export\s+class\s+(?P<name>\w+)", re.M)


def _ts_params(text: str) -> list:
    params = []
    depth = 0
    current = ""
    parts = []
    for ch in text:
        if ch in "<([{":
            depth += 1
        elif ch in ">)]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(current)
            current = ""
        else:
            current += ch
    if current.strip():
        parts.append(current)
    for part in parts:
        part = part.strip().rstrip("?")
        if not part:
            continue
        name, _, ts = part.partition(":")
        name = name.strip().split("=")[0].strip().lstrip(".")
        ts = ts.split("=")[0].strip() or "any"
        params.append(Param(name or f"arg{len(params)}", ts, c_type_for(ts)))
    return params


def _ts_unit(rel: str, text: str):
    unit = Unit(rel, rel, "ts", lines=text.count("\n") + 1)
    for pattern in (_TS_EXPORT, _TS_ARROW):
        for m in pattern.finditer(text):
            ret = (m.group("ret") or "any").strip()
            unit.exports.append(Export(m.group("name"), ret, c_type_for(ret),
                                       _ts_params(m.group("params"))))
    for m in _TS_CLASS.finditer(text):
        unit.classes.append({"name": m.group("name"), "methods": [], "line": 0})
    unit.imports.extend(re.findall(r'from\s+[\'"]([^\'"]+)[\'"]', text))
    return unit
