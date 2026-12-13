# Project Memory

> Cross-session context for agents. Sections 1-6 are regenerated from the source tree with zero LLM tokens: declared rules are quoted verbatim with `file:line`, measured baselines come from the scan. Section 7 is written by agents and humans and is preserved across rebuilds.

Generated from 25 files at commit `927fb21585e6`. Read this first, then `readmenator-wiki/index.md`, then `readmenator . ask "<question>"` for anything specific.

## 1. Purpose and domain

- What it is: canything is a C-targeted take on [rust-anything](https://github.com/erkamyaman/rust-anything): (`README.md:5`)
- Domain vocabulary (term, files): `canything` (20), `one` (15), `port` (14), `line` (13), `json` (12), `call` (12), `recorded` (12), `its` (11), `original` (10), `answer` (10), `recording` (10), `argument` (10), `text` (9), `harness` (9), `number` (9)
- Subsystem `src/canything: record`: 6 files, core `src/canything/record.py`: Recording what the original does.
- Subsystem `example/c/textutil-py-c`: 5 files, core `example/c/textutil-py-c/cas.c`: arena_check: }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) {...
- Subsystem `src/canything: compare`: 5 files, core `src/canything/compare.py`: Comparing a recorded answer with what the port answered.
- Subsystem `src/canything/runtime`: 2 files, core `src/canything/runtime/cas.c`: arena_check: }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) {...
- Business rules that the code cannot show live in section 7: record them there.

## 2. Workflow

Detected commands:
- `python -m pytest -q` (pyproject.toml)
- `canything --help` (pyproject.toml [project.scripts])
- `CI workflow github-actions-demo.yml` (workflows/github-actions-demo.yml)

Session protocol:
1. Start: read this file, then `readmenator . fresh` (exit 1 means run `readmenator . --rebuild`).
2. Orient: `readmenator-wiki/index.md`; for a question use `readmenator . ask "<question>"` (local = entities + sources, `--global` = community reports).
3. Before editing a file: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md`.
4. After the change: run the tests above, then `readmenator . --rebuild` so the maps, wiki, and this file stay true.
5. End: record decisions, business rules, and gotchas with `readmenator . remember "<note>" --kind decision`.

## 3. Rules and constraints

Declared:
- **Zero Assumption** — No value is assumed. No constant, type, signature, (`CLAUDE.md:21`)
- **Evidence over Intuition** — Every behavioral claim — a constant, an offset, (`CLAUDE.md:29`)
- **Safe by Default** — The unsafe configuration must not be representable in (`CLAUDE.md:35`)
- **Non-Interference** — A component must not break what another component owns. (`CLAUDE.md:42`)
- **Traceability (Immutable Nomenclature)** — Names that encode provenance are (`CLAUDE.md:49`)
- **Extensible by Design** — Code is written for the 100th case, not just the (`CLAUDE.md:55`)
- Apply the full cycle of §3 **in order**: spec → red test → green code → (`CLAUDE.md:264`)
- **Zero Assumption.** When a constant or contract is uncertain, ask for (`CLAUDE.md:269`)
- **Fail closed.** When a safety guarantee (bounds, pointer, ownership, I/O (`CLAUDE.md:274`)
- **Non-Interference.** A component does not break what another owns. Verify the (`CLAUDE.md:278`)
- **Immutable nomenclature.** Keep provenance-encoding names as they are. Do not (`CLAUDE.md:281`)
- Be honest about what is not verified: code that could not be exercised here (`CLAUDE.md:284`)
- Verify that every symbol, flag, and constant exists before recommending it (`CLAUDE.md:288`)
- New commands go in the **build file** (single source of truth), not in stray (`CLAUDE.md:292`)
- **Boyscout mode:** extinguishing technical debt and security failures is never (`CLAUDE.md:295`)
- **Lateral thinking** when the environment demands it (missing dependency, (`CLAUDE.md:300`)
- When unsure between two approaches, prefer the one with the smaller blast (`CLAUDE.md:304`)

Measured baseline:
- Security findings at medium or above: 0 (see `readmenator-agent/SECURITY.md`); do not add new ones.
- Dependency cycles: 1; layer violations: 0 (see `readmenator-agent/GOTCHAS.md`).

## 4. Style norms

Declared:
- **Language and stack:** <_primary language, runtime/framework, and version. (`CLAUDE.md:73`)
- **Identifiers and strings in code: English.** Comments explain a non-obvious (`CLAUDE.md:77`)
- **Naming:** consistent prefix or namespace per module. No global mutable state (`CLAUDE.md:80`)
- **Formatting:** whatever the project's formatter enforces, enforced (`CLAUDE.md:83`)
- **Headers / interface definitions:** document the contract — inputs, outputs, (`CLAUDE.md:85`)

Measured baseline:
- py: 17 files, 211 symbols; docstrings on 20% of symbols; functions snake_case (100%); types PascalCase (100%); median file 268 lines, max 492.
- c: 4 files, 143 symbols; docstrings on 4% of symbols; functions snake_case (100%); types PascalCase (100%); median file 1019 lines, max 1019.
- h: 3 files, 84 symbols; docstrings on 39% of symbols; functions snake_case (100%); types PascalCase (100%); median file 118 lines, max 118.
- sh: 1 files, 0 symbols; median file 4 lines, max 4.
- Tests: 1 files under tests; follow the existing naming (e.g. `test_canything.py`).

## 5. Minimum deliverables

Declared:
- none declared in instruction files (add them to AGENTS.md or record them in section 7)

Measured baseline:
- Tests pass: `python -m pytest -q`.
- Docstring coverage stays at or above 18%.
- No new security findings at medium or above (current: 0).
- No new dependency cycles (current: 1).
- Files stay under 300 lines where possible (`readmenator . lint`).
- Docs refreshed: `readmenator . --rebuild`, and decisions recorded in section 7.

## 6. Risks to respect

- God nodes (changes ripple widely): `src/canything/casvals.py`, `src/canything/record.py`, `src/canything/bridge.py`, `example/c/textutil-py-c/cas.c`, `src/canything/runtime/cas.c`
- Hotspots (complex and central): `src/canything/record.py`, `example/c/textutil-py-c/cas.c`, `src/canything/runtime/cas.c`, `src/canything/harness.py`, `tests/test_canything.py`
- Cycle: `src/canything/cworker.py` -> `src/canything/record.py` -> `src/canything/cworker.py`
- Full blast radius: `readmenator-agent/GOTCHAS.md`; findings: `readmenator-agent/SECURITY.md`.

## 7. Session log (preserved across rebuilds)

Append with `readmenator . remember "<note>" --kind <kind> --sem "synonym, synonym"` (kinds: business, decision, rule, workflow, style, deliverable, gotcha, todo, note) or the MCP tool `readmenator.remember`. Record business rules, decisions and their reasons, workflow changes, and anything the next session must not rediscover. `--sem` seeds 3-5 synonyms at write time so `readmenator . recall` finds the note without embeddings.

<!-- readmenator:memory:notes:begin -->
<!-- readmenator:memory:notes:end -->
