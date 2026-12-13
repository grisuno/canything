# canything

**Port anything to C, one verified piece at a time.**

canything is a C-targeted take on [rust-anything](https://github.com/erkamyaman/rust-anything):
it records how the original program behaves, replays the same inputs against a C port, and shows
you exactly where the two differ. It runs locally, with no account and no telemetry.

The tool is written in Python (the implementation language does not matter; the *target* is C),
and it generates the C harness, the runtime and the port stubs itself.

```
analyze ──> bridge ──> record ──> port.c ──> build ──> diff ──> gate
 what to     the C      what the   you or      compile   every     done means
 port first  crate and  original   your agent  the       recorded  this passes
             harness    does       writes it   harness   case
```

## Why

A C port can compile, pass the old unit tests, and still be wrong on inputs nobody wrote
down: a string with an emoji, a negative zero, a list where a number was expected. The hard
part of a migration is deciding **which behavior must stay the same** and picking inputs that
catch a change. canything does that part mechanically:

- `record` runs the original on generated edge cases (and on calls from its own tests) and
  saves every answer, including the errors it threw.
- `diff` replays those calls against the C port and compares answers with the same rules.
- `gate` refuses to call the port done until it matches the recording, survives fresh
  inputs, and passes the source checks.

## Install

From this repository (Python 3.10+ and a C compiler):

```sh
pip install -e .
canything --help
```

## Try it

`example/textutil.py` is a small Python module with a reference C port in
`example/c/textutil-py-c/port.c`.

```sh
canything analyze example
canything bridge example textutil.py
canything record example/c/textutil-py-c
canything diff   example/c/textutil-py-c     # every recorded case
canything gate   example/c/textutil-py-c     # the full check
```

## Commands

| Command | What it does |
| --- | --- |
| `analyze <repo>` | Reads the repo without running it: units, exported functions and classes, each parameter's C type, and the port order. `--json` for the machine-readable report. |
| `bridge <repo> <unit>` | Writes `c/<unit>-c/` with the manifest (`canything.json`), `port.h`, `port.c` stubs, the harness, the C runtime and a Makefile. |
| `record <crate>` | Runs the original on generated edge cases, traps and `--inputs` calls (and `--from-tests`), saving `cases.jsonl`. `--again` repeats the last run. |
| `build <crate>` | Compiles the harness (`make`). |
| `diff <crate>` | Replays every recorded case against the port; lists mismatches by JSON path and groups them by likely cause. `--all`, `--group`, `--messages`, `--float-tolerance`, `--ignore-key-order`, `--redact`, `--json`. |
| `gate <crate>` | build, behavior, recording not stale or altered, held-out inputs (`--held-out-cases`), source checks, size. Prints pass or fail per check. |
| `fuzz <crate>` | Fresh inputs from a new seed through the original and the port; `--keep` appends the mismatching ones to the recording. |
| `bench <crate>` | Times the recorded cases on the original and on the port (through the harness, so the crossing is included). |
| `cases <crate>` | What the recording holds: per function, cases, how many threw, the errors thrown most; `--stats` for the kinds of arguments and results. |
| `formal <crate>` | Proves the C port equals the original in Lean 4 (through `testme`): a universal theorem per shared function, plus a kernel-checked `decide` per recorded call. `--lean-dir` points at testme's Lean runtime. |
| `selftest` | Checks the checking: plants wrong ports and requires `diff`/`gate` to refuse each, and a correct port to pass. |

## What is supported

- **Sources that can be recorded today:** Python (run in a worker subprocess, so a crash or a
  runaway allocation is a dropped input, not a dead recording) and C (compiled to a shared
  library and called with `ctypes`). Go and TypeScript/JavaScript can be analyzed, but `record`
  refuses them with a clear message until their workers exist.
- **Target:** C11, through a harness that speaks JSON-lines: one recorded call in, one answer
  out. The port takes C types (`const char *`, `double`, `long long`, arrays with a length) and
  answers with `cas_return_*` or `cas_throw`.

## How a call is compared

The recording is the spec. The answer must match it: objects key by key in order (unless
`--ignore-key-order`), floats by value (within `--float-tolerance`), `NaN` as `NaN`, `-0`
distinct from `0`, and errors by class (`--messages` also compares the text; C and Go originals
always compare text, since their errors have no class). Values JSON cannot hold travel as
markers (`{"$num":"NaN"}`, `{"$undefined":true}`, ...), so nothing is lost on the way.

## Formal proofs (Lean 4)

`diff` and `gate` are evidence over the inputs that were run. `formal` goes further
where it can: it lowers the original (Python, through
[testme](https://github.com/grisuno/testme)'s TIR) and the port (C, through testme's C front
end) to the same Lean value model and asks the Lean kernel to check

```lean
theorem equiv_clamp : ∀ a b c, py_clamp a b c = c_clamp a b c
```

A universal proof is attempted first (`rfl`, `simp`, case splits). Independently, every
recorded call is checked one by one with `decide`, which the kernel evaluates:

```lean
example : (py_clamp (Value.int 1) (Value.int 2) (Value.int 3)).same
          (c_clamp (Value.int 1) (Value.int 2) (Value.int 3)) = true := by decide
```

Example run on `example/c/textutil-py-c`:

```
initials: cannot lower to Lean yet
  python: TM1002: method call 'append' is not in the pure allowlist
  c: TM1100: array indexing is not supported
clamp                    PROVED       by simp
has_at                   PROVED       by simp
cases                    285 checked by the kernel (`decide`), 0 skipped
```

The trust sits in the two front ends, not in a solver: both lower to the same core
semantics, and the kernel checks the result. Nothing is assumed: a construct the model
does not cover is reported, a failed proof is reported as not proved, and `sorry` is never
emitted. `formal` needs testme and a Lean 4 toolchain (`elan`); `TESTME_LEAN_DIR` or
`--lean-dir` points at testme's Lean runtime when it is not installed.

## What a pass means

`diff` passing means the port matched every recorded case under the chosen rules. `gate`
passing means it also matched fresh held-out inputs, left no stubs, stayed within the size
budget, and the recording was neither stale nor hand-edited. Untested inputs can still behave
differently: widen the domain with `--inputs`, `--from-tests`, or `fuzz --generator`.

## Layout

```
src/canything/          the tool (Python)
src/canything/runtime/  cas.h, cas.c: the C runtime the harness and the port use
example/                a small original and a reference port
tests/                  pytest suite
```

## Limits and next steps

- `record` for Go and TypeScript/JavaScript (analyze and bridge already work for them).
- `shadow` (running both versions side by side), `enable`/`disable`, `--pin-clock`, classes with
  state exploration, and the MCP server that rust-anything offers.
- Structs by value at the boundary: today a structured argument crosses as JSON text.

## License

MIT.

<!-- readmenator-kb-link -->
## Knowledge Base

This project has been analyzed by [ReadMenator](https://github.com/grisuno/ReadMenator),
a zero-token polyglot static analysis tool. Regenerate with
`pip install readmenator && readmenator . --rebuild`. Analysis outputs:

- **[KNOWLEDGE_BASE.md](./KNOWLEDGE_BASE.md)** -- Full architecture reference with all
  classes, functions, imports, dependency graphs, UML class diagrams, security
  audit findings, community analysis, taint paths, hotspots, cycles, and more.
- **[readmenator-agent/](./readmenator-agent/)** -- Agent-friendly, grep-optimized index.
  - `INDEX.md` -- Quick reference: what each file does
  - `SYMBOLS.md` -- Every symbol with file:line
  - `ARCHITECTURE.md` -- Internal dependency pairs + external imports
  - `API.md` -- Public function contracts
  - `GOTCHAS.md` -- Change warnings (blast radius, cycles, hotspots)
  - `SECURITY.md` -- Findings by severity with fix hints
  - `MEMORY.md` -- Rules, workflow, style, deliverables, session log
  - `MANIFEST.json` -- Freshness (git_commit + source_fingerprint) + read order
  - `KB_<subsystem>.md` -- Per-subsystem context
  - `recipes/*.md` -- Grounded task guides (add-function, fix-cycle, ...)
- **[readmenator-wiki/](./readmenator-wiki/)** -- Navigable wiki (start here for the big picture).
  - `index.md` -- Entry point: overview, reading order, god nodes, connections
  - `community_*.md` -- One synthesis page per code community
  - `connections.json` -- Typed bridges between communities
  - `queries.md` -- Suggested questions + answer log
  - `REPORT.md` -- Honest audit: coverage, confidence, limits
- **[readmenator-graphrag/](./readmenator-graphrag/)** -- Zero-token GraphRAG index.
  - `index.json` + `REPORTS.md` -- Query with `readmenator . ask "<question>"`
- **[readmenator-apidocs/](./readmenator-apidocs/)** -- API reference (Sphinx/Doxygen style).
  - `index.md` + `modules/*.md` -- Signatures, parameters, returns, raises, examples, call graphs
  - `architecture.md` -- Tiered architecture + execution flows (control flow, call tree, sequence)
  - `classes.md`, `genindex.md`, `COVERAGE.md` -- Hierarchy, A-Z index, doc coverage + warnings
  - `index.html` + `api/` -- Offline searchable browser and machine-readable model (`api/index.json`, `api/modules/*.jsonl` one entity per line)
- **[readmenator-maps/](./readmenator-maps/)** -- Interactive gallery (`index.html`).
  - 5 system maps: architecture, workflow, sequence, dataflow, lifecycle
  - `graph-force.html` -- Force-graph explorer (2D/3D, reach, paths, lenses)
  - `graph-bundle.html` -- Edge bundle explorer (circle + sphere)
  - `components.html` -- Component diagrams
- **[docs/](./docs/)** -- Static site (GitHub Pages ready).
  - Gallery copy + `llms.txt` (agent entry point) + `md/` docs + video
- **[readmenator-diagrams/](./readmenator-diagrams/)** -- Component diagrams.
  - `analysis.json` + `graph LR` markdown + per-component pages + `index.html`
- **[readmenator-rules/](./readmenator-rules/)** -- Suggested Semgrep rules (`*.yml`),
  `yara_rules.yar` (YARA-lite) + `exclusions.yaml` (false-positive blocklist)
- **[readmenator.mp4](./readmenator.mp4)** -- Cinematic synthwave overview video
- **[.cursorrules](./.cursorrules)** -- Generated AI assistant rules
- **[readmenator_audit.sarif](./readmenator_audit.sarif)** -- SARIF v2.1.0 audit (when security scan is on)

Cache (`.readmenator_cache/`), packaged agent skills (`.claude/skills/`), and the
GitHub wiki mirror are also produced on `run`/`--rebuild`.

AI agents: Read `readmenator-wiki/index.md` first for the big picture, then `readmenator-agent/INDEX.md` for grep-friendly lookup.
Developers: Read `KNOWLEDGE_BASE.md` for full architecture reference, open `readmenator-maps/index.html` for the visual gallery.
<!-- /readmenator-kb-link -->

<!-- deploynator-footer -->

---

Deployed with [deploynator](https://github.com/grisuno/deploynator)

<!-- /deploynator-footer -->
