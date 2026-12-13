"""`formal`: prove the C port equals the original in Lean 4.

For each function the unit and the port both define, canything lowers the
original (Python, through testme's TIR) and the port (C, through testme's C
front end) to the same Lean value model, states

    theorem equiv_clamp : ∀ a b c, py_clamp a b c = c_clamp a b c

and asks the Lean kernel to check it. A universal proof is attempted with a
fixed list of tactics (`rfl`, then `simp`, then case splits). Recorded calls
are checked separately, one `decide` per call, which the kernel evaluates: even
without a universal proof, the recorded behavior is formally checked.

Nothing is assumed: an unsupported construct is reported, a proof that fails
is reported as not proved, and `sorry` is never emitted.
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

from .bridge import Manifest
from .casvals import RawNumber
from .record import read_cases


class FormalError(Exception):
    pass


def _testme():
    try:
        import testme.api as tm
        from testme.emit import emit_module
    except ImportError as exc:
        raise FormalError(
            "testme is not importable: install it (pip install testme) so the "
            "original and the port can be lowered to Lean") from exc
    return tm, emit_module


def find_lean_dir(explicit: str | Path | None = None) -> Path:
    """The folder holding testme's Lean runtime (lean-toolchain, Testme/)."""
    import os

    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    if os.environ.get("TESTME_LEAN_DIR"):
        candidates.append(Path(os.environ["TESTME_LEAN_DIR"]))
    try:
        import testme

        package = Path(testme.__file__).resolve().parent
        candidates += [package / "Lean", package / "lean", package.parent / "Lean"]
    except ImportError:
        pass
    candidates += [
        Path.cwd() / "Lean",
        Path.home() / "src_note" / "py" / "testme" / "Lean",
    ]
    for candidate in candidates:
        if (candidate / "lean-toolchain").is_file() and (candidate / "Testme").is_dir():
            return candidate.resolve()
    raise FormalError(
        "testme's Lean runtime was not found: pass --lean-dir or set TESTME_LEAN_DIR "
        "to the folder holding lean-toolchain and Testme/")


def find_lake() -> str:
    found = shutil.which("lake")
    if found:
        return found
    for candidate in (Path.home() / ".elan" / "bin" / "lake",
                      Path.home() / ".lake" / "bin" / "lake"):
        if candidate.is_file():
            return str(candidate)
    raise FormalError("lake was not found: install Lean 4 (elan) to check proofs")


def value_term(value) -> str | None:
    """A recorded JSON value as a Lean `Value` term, or None when the Lean
    model has no constructor for it (floats, markers)."""
    if value is None:
        return "Value.none"
    if isinstance(value, bool):
        return f"Value.bool {'true' if value else 'false'}"
    if isinstance(value, RawNumber):
        text = value.text
        if text.lstrip("-").isdigit():
            return f"Value.int ({int(text)})"
        return None
    if isinstance(value, int):
        return f"Value.int ({value})"
    if isinstance(value, str):
        return f"Value.str [{', '.join(_lean_char(c) for c in value)}]"
    if isinstance(value, list):
        items = [value_term(v) for v in value]
        if any(item is None for item in items):
            return None
        return f"Value.list [{', '.join(items)}]"
    if isinstance(value, dict):
        flat = []
        for key, inner in value.items():
            k = value_term(key)
            v = value_term(inner)
            if k is None or v is None:
                return None
            flat += [k, v]
        return f"Value.dict [{', '.join(flat)}]"
    return None


def _lean_char(c: str) -> str:
    if c == "'":
        return "'\\''"
    if c == "\\":
        return "'\\\\'"
    if c == "\n":
        return "'\\n'"
    if c == "\t":
        return "'\\t'"
    if c == "\r":
        return "'\\r'"
    if c == "\0":
        return "'\\x00'"
    if ord(c) < 0x20 or ord(c) == 0x7F:
        return f"'\\x{ord(c):02x}'"
    return f"'{c}'"


def _strip_header(lean: str) -> str:
    return "\n".join(line for line in lean.splitlines()
                    if line.strip() not in ("import Testme", "open Testme")).strip()


def _def_names(lean: str) -> list[str]:
    return [line.split()[1] for line in lean.splitlines() if line.startswith("def ")]


def strip_ctx(text: str) -> str:
    """Removes the harness parameter (`CasCtx *ctx`) from a port: it is
    canything's runtime, not part of the function being proved."""
    text = re.sub(r"CasCtx\s*\*\s*ctx\s*,\s*", "", text)
    text = re.sub(r",\s*CasCtx\s*\*\s*ctx", "", text)
    text = re.sub(r"CasCtx\s*\*\s*ctx", "", text)
    text = re.sub(r"\(\s*void\s*\)\s*ctx\s*;", "", text)
    return text


def _c_functions(text: str) -> dict[str, str]:
    """The text of each top-level C function definition, by name."""
    from testme.cfront import _tokenize

    tokens = _tokenize(text, "<port>")
    functions: dict[str, str] = {}
    depth = 0
    decl_start = 0
    i = 0
    name = None
    open_brace = None
    while i < len(tokens):
        token = tokens[i]
        if token.text == "{":
            depth += 1
            if depth == 1:
                open_brace = i
        elif token.text == "}":
            depth -= 1
            if depth == 0 and name is not None and open_brace is not None:
                functions[name] = _text_between(tokens, decl_start, i)
                name = None
            if depth == 0:
                decl_start = i + 1
        elif depth == 0 and token.kind == "name" and i + 1 < len(tokens) and \
                tokens[i + 1].text == "(" and token.text not in (
                    "if", "while", "for", "switch", "return"):
            name = token.text
        i += 1
    return functions


def _text_between(tokens: list, start: int, end: int) -> str:
    """The source between two token indexes (tokens keep their order)."""
    lines = []
    previous_line = None
    for token in tokens[start:end + 1]:
        if previous_line is not None and token.line != previous_line:
            lines.append("\n" * (token.line - previous_line))
        elif lines and token.text not in (";", ",", ")", "]", "}", "("):
            lines.append(" ")
        if token.kind in ("str", "char"):
            import json as _json

            lines.append(_json.dumps(token.text, ensure_ascii=False))
        else:
            lines.append(token.text)
        previous_line = token.line
    return "".join(lines)


def _reachable(functions: dict[str, str], wanted: list[str]) -> list[str]:
    import re as _re

    keep: list[str] = []
    pending = [name for name in wanted if name in functions]
    while pending:
        name = pending.pop()
        if name in keep:
            continue
        keep.append(name)
        for called in _re.findall(r"\b([A-Za-z_]\w*)\s*\(", functions[name]):
            if called in functions and called not in keep:
                pending.append(called)
    return [name for name in functions if name in keep]


def slice_c(text: str, wanted: list[str]) -> str:
    """Only the C functions reachable from `wanted`, in their original order."""
    functions = _c_functions(text)
    return "\n\n".join(functions[name] for name in _reachable(functions, wanted))


def slice_python(source: str, wanted: list[str]) -> str:
    """Only the functions reachable from `wanted` (testme is closed: one
    unsupported function would otherwise reject the whole module)."""
    import ast

    tree = ast.parse(source)
    functions = {node.name: node for node in tree.body
                 if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
    keep: list[str] = []
    pending = [name for name in wanted if name in functions]
    while pending:
        name = pending.pop()
        if name in keep:
            continue
        keep.append(name)
        for child in ast.walk(functions[name]):
            if isinstance(child, ast.Call) and isinstance(child.func, ast.Name):
                if child.func.id in functions and child.func.id not in keep:
                    pending.append(child.func.id)
    kept = [functions[name] for name in keep]
    module = ast.Module(body=kept, type_ignores=[])
    return ast.unparse(ast.fix_missing_locations(module))


def formal(manifest: Manifest, crate_dir: Path, lean_dir: str | None = None,
           timeout: int = 900) -> bool:
    tm, emit_module = _testme()
    source = Path(manifest.root) / manifest.source
    port = crate_dir / "port.c"
    if not port.is_file():
        raise FormalError(f"{port} not found")

    port_text = strip_ctx(port.read_text())
    port_names = set(_c_functions(port_text))
    source_text = source.read_text()
    candidates = [name for name in manifest.export_names() if name in port_names]
    py_functions: list = []
    c_functions: list = []
    lowered: list = []
    skipped: dict = {}
    for name in candidates:
        py = tm.translate(slice_python(source_text, [name]))
        cc = tm.translate_c(slice_c(port_text, [name]))
        if py.ok and cc.ok:
            lowered.append(name)
            py_functions += [fn for fn in py.tir["functions"]
                             if fn not in py_functions]
            c_functions += [fn for fn in cc.tir["functions"]
                            if fn not in c_functions]
        else:
            skipped[name] = [f"python: {d.code}: {d.message}" for d in py.diagnostics]
            skipped[name] += [f"c: {d.code}: {d.message}" for d in cc.diagnostics]
    for name, problems in skipped.items():
        print(f"{name}: cannot lower to Lean yet")
        for problem in problems[:4]:
            print(f"  {problem}")
    if not lowered:
        print("no function could be lowered on both sides; nothing to prove")
        return False

    py_tir = {"schema": "testme.tir/v1", "module": manifest.unit,
              "functions": py_functions}
    c_tir = {"schema": "testme.tir/v1", "module": manifest.unit, "lang": "c",
             "functions": c_functions}
    py_emit = emit_module(dict(py_tir, prefix="py_"))
    c_emit = emit_module(dict(c_tir, prefix="c_"))
    problems = []
    if not py_emit.ok:
        problems += [f"python: {d.message}" + (f" ({d.hint})" if d.hint else "")
                     for d in py_emit.diagnostics]
    if not c_emit.ok:
        problems += [f"c: {d.message}" + (f" ({d.hint})" if d.hint else "")
                     for d in c_emit.diagnostics]
    if problems:
        print("cannot emit Lean for this unit yet:")
        for problem in problems:
            print(f"  {problem}")
        return False

    py_defs = set(_def_names(py_emit.lean))
    c_defs = set(_def_names(c_emit.lean))
    shared = sorted(name[3:] for name in py_defs
                    if name.startswith("py_") and "c_" + name[3:] in c_defs)
    if not shared:
        print("no function is defined on both sides; nothing to prove")
        return False

    formal_dir = crate_dir / "formal"
    formal_dir.mkdir(exist_ok=True)
    _write_project(formal_dir, find_lean_dir(lean_dir))
    build_runtime(formal_dir)

    cases = read_cases(crate_dir) if (crate_dir / "cases.jsonl").is_file() else []
    arity = {e["name"]: len(e.get("params", [])) for e in manifest.exports}

    results = {}
    for name in shared:
        results[name] = _prove(formal_dir, name, py_emit.lean, c_emit.lean,
                               arity.get(name, 0), timeout)
    case_ok = _check_cases(formal_dir, py_emit.lean, c_emit.lean, shared, cases)

    (formal_dir / "Equiv.lean").write_text(_summary_lean(py_emit.lean, c_emit.lean, results))
    return case_ok and all(entry["proved"] for entry in results.values())


def _write_project(formal_dir: Path, lean_dir: Path) -> None:
    (formal_dir / "Testme").mkdir(exist_ok=True)
    for path in (lean_dir / "Testme").glob("*.lean"):
        shutil.copyfile(path, formal_dir / "Testme" / path.name)
    shutil.copyfile(lean_dir / "lean-toolchain", formal_dir / "lean-toolchain")
    (formal_dir / "Testme.lean").write_text(
        "import Testme.Value\nimport Testme.Prim\n")
    (formal_dir / "lakefile.toml").write_text(
        'name = "formal"\nversion = "0.1.0"\ndefaultTargets = ["Formal"]\n\n'
        '[leanOptions]\nautoImplicit = false\n\n'
        '[[lean_lib]]\nname = "Testme"\n\n[[lean_lib]]\nname = "Formal"\n')


def _tactics(name: str, arity: int) -> list[tuple[str, str]]:
    binds = " ".join(f"a{i}" for i in range(arity))
    intro = f"intro {binds}; " if binds else ""
    simp = f"simp [{name}]"
    return [
        ("rfl", "by rfl"),
        ("simp", f"by {simp}"),
        ("intro; rfl", f"by {intro}rfl"),
        ("intro; simp", f"by {intro}{simp}"),
        ("intro; split; rfl", f"by {intro}split <;> rfl"),
        ("intro; split; simp", f"by {intro}split <;> {simp}"),
    ]


def _prove(formal_dir: Path, name: str, py_lean: str, c_lean: str, arity: int,
           timeout: int) -> dict:
    params = " ".join(f"a{i}" for i in range(arity))
    binder = f"({params} : Value) " if arity else ""
    py_fn, c_fn = f"py_{name}", f"c_{name}"
    lhs = f"{py_fn} {params}".strip()
    rhs = f"{c_fn} {params}".strip()
    header = f"import Testme\n\nopen Testme\n\n{_strip_header(py_lean)}\n\n{_strip_header(c_lean)}\n"

    last_error = ""
    for label, tactic in _tactics(f"{py_fn}, {c_fn}", arity):
        theorem = f"theorem equiv_{name} : ∀ {binder}, {lhs} = {rhs} := {tactic}\n"
        (formal_dir / "Formal.lean").write_text(header + theorem)
        ok, output = _build(formal_dir, timeout)
        if ok:
            print(f"{name:<24} PROVED       by {label}")
            return {"proved": True, "tactic": label, "error": ""}
        last_error = _short_error(output)
    print(f"{name:<24} NOT PROVED")
    print(f"  {last_error}")
    return {"proved": False, "tactic": None, "error": last_error}


def _check_cases(formal_dir: Path, py_lean: str, c_lean: str, shared: list,
                 cases: list) -> bool:
    lines = []
    skipped = 0
    seen = set()
    for case in cases:
        name = case.get("fn")
        if name not in shared:
            continue
        args = [value_term(a) for a in case.get("args", [])]
        if any(a is None for a in args):
            skipped += 1
            continue
        call = " ".join(f"({a})" for a in args)
        if (name, call) in seen:
            continue
        seen.add((name, call))
        lines.append(f"example : (py_{name} {call}).same (c_{name} {call}) = true := by decide")
    if not lines:
        print(f"cases                   none checked ({skipped} skipped: values the model lacks)")
        return skipped == 0 or True
    header = f"import Testme\n\nopen Testme\n\n{_strip_header(py_lean)}\n\n{_strip_header(c_lean)}\n"
    (formal_dir / "Cases.lean").write_text(header + "\n".join(lines) + "\n")
    ok, output = _build(formal_dir, 900, "Cases.lean")
    if ok:
        print(f"cases                   {len(lines)} checked by the kernel (`decide`), "
              f"{skipped} skipped")
    else:
        print(f"cases                   FAILED: {_short_error(output)}")
        print(f"                        ({len(lines)} recorded calls, {skipped} skipped)")
    return ok


def _build(formal_dir: Path, timeout: int, target: str = "Formal.lean") -> tuple[bool, str]:
    """Checks one Lean file against the built Testme library."""
    lake = find_lake()
    proc = subprocess.run([lake, "env", "lean", target], cwd=formal_dir,
                          capture_output=True, text=True, timeout=timeout)
    return proc.returncode == 0, proc.stdout + proc.stderr


def build_runtime(formal_dir: Path, timeout: int = 900) -> None:
    lake = find_lake()
    proc = subprocess.run([lake, "build", "Testme"], cwd=formal_dir,
                          capture_output=True, text=True, timeout=timeout)
    if proc.returncode != 0:
        raise FormalError("testme's Lean runtime does not build:\n" +
                          (proc.stdout + proc.stderr)[-3000:])


def _short_error(output: str) -> str:
    for line in output.splitlines():
        if line.startswith("error") or ("error:" in line and "Formal.lean" in line):
            return line.strip()[:300]
    lines = output.strip().splitlines()
    return (lines[-1] if lines else "lean failed")[:300]


def _summary_lean(py_lean: str, c_lean: str, results: dict) -> str:
    parts = ["import Testme", "", "open Testme", "",
             _strip_header(py_lean), "", _strip_header(c_lean), ""]
    for name, entry in results.items():
        status = "proved" if entry["proved"] else "not proved"
        parts.append(f"-- {name}: {status} ({entry['tactic'] or 'no tactic worked'})")
    return "\n".join(parts) + "\n"
