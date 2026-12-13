# Polyglot Codebase Knowledge Graph

> Generated offline by **readmenator**. 25 files, 438 symbols, 134 imports. Supports C, C++, Python, Go, Rust, JS/TS, Java, C#, Shell, PHP, Dart, GDScript, Nim, ASM, Ruby, Swift, Kotlin, Scala, Lua, Elixir.
> No LLMs. No tokens. Pure static analysis. See more [here](https://github.com/grisuno/ReadMenator)

**Start here:** Statistics Dashboard for scope, God Nodes for blast radius, Architecture Reference for per-file API. Agents: prefer `readmenator-agent/INDEX.md` + `SYMBOLS.md`.

**Wiki:** prefer `readmenator-wiki/index.md` for progressive disclosure: one synthesis page per community, `connections.json` with EXTRACTED vs INFERRED confidence, `queries.md` log, `REPORT.md` audit.

**Confidence:** EXTRACTED = parsed from source, INFERRED = heuristic bridge, AMBIGUOUS = reported, never hidden. See `readmenator-wiki/REPORT.md`.

**Total Files Parsed:** 25 | **Total Symbols Extracted:** 438 | **Total Imports:** 134
 | **Resolved Imports:** 26

<!-- ranking_model: v1.0 | weights: {ppr:0.45,auth:0.2,test:0.15,doc:0.1,fresh:0.1} | alpha:0.85 | commit:927fb21 | date:2026-07-18 -->


## Table of Contents

1. [Statistics Dashboard](#statistics-dashboard)
2. [Architectural Layers](#architectural-layers)
3. [Architecture Overview](#architecture-overview)
4. [Execution Flows](#execution-flows)
5. [Ranked Context](#ranked-context)
6. [God Nodes](#god-nodes)
7. [Community Analysis](#community-analysis)
8. [Surprising Connections](#surprising-connections)
9. [Suggested Questions](#suggested-questions)
10. [Force-Graph Explorer](#force-graph-explorer)
11. [Corpus Analytics](#corpus-analytics)
12. [Taint Propagation Map](#taint-propagation-map)
13. [Hotspot Analysis](#hotspot-analysis)
14. [Dependency Cycles](#dependency-cycles)
15. [Change Impact Analysis](#change-impact-analysis)
16. [Suggested Linting Rules](#suggested-linting-rules)
17. [Concept Graph](#concept-graph)
18. [Orphans](#orphans)
19. [Query Recipes](#query-recipes)
20. [Structural Knowledge Map](#structural-knowledge-map)
21. [UML Class Diagram](#uml-class-diagram)
22. [Code Property Graph](#code-property-graph)
23. [Architecture Reference](#architecture-reference)
    - [C (4 files)](#c-4-files)
    - [H (3 files)](#h-3-files)
    - [PY (17 files)](#py-17-files)
    - [SH (1 files)](#sh-1-files)

---

## Statistics Dashboard

| Metric | Value |
|--------|-------|
| Total Files | 25 |
| Total Symbols | 438 |
| Total Imports | 134 |
| Call Edges | 1677 |
| Inheritance Edges | 1 |
| Languages | 4 |
| Avg Symbols/File | 17.5 |
| Avg Imports/File | 5.4 |
| Resolved Imports | 26 |

### Top Files by Import Count (Fan-Out)

| File | Imports | Symbols | Language |
|------|---------|---------|----------|
| `record.py` | 17 | 28 | py |
| `harness.py` | 13 | 20 | py |
| `test_canything.py` | 12 | 29 | py |
| `gate.py` | 11 | 13 | py |
| `compare.py` | 8 | 18 | py |
| `cas.c` | 7 | 68 | c |
| `bridge.py` | 7 | 19 | py |
| `cli.py` | 7 | 16 | py |
| `cworker.py` | 7 | 5 | py |
| `cas.c` | 7 | 68 | c |

---

## Architectural Layers

Auto-detected from path patterns, naming conventions, and imported frameworks.

| Layer | Files |
|-------|-------|
| utility | 24 |
| testing | 1 |

### utility

- `cas.c` (c, 68 symbols)
- `cas.h` (h, 40 symbols)
- `harness.c` (c, 2 symbols)
- `port.c` (c, 5 symbols)
- `port.h` (h, 4 symbols)
- `textutil.py` (py, 3 symbols)
- `install.sh` (sh, 0 symbols)
- `__init__.py` (py, 0 symbols)
- `bridge.py` (py, 19 symbols)
- `casvals.py` (py, 11 symbols)
- `cli.py` (py, 16 symbols)
- `codec.py` (py, 3 symbols)
- `compare.py` (py, 18 symbols)
- `cworker.py` (py, 5 symbols)
- `gate.py` (py, 13 symbols)
- *... and 9 more*

### testing

- `test_canything.py` (py, 29 symbols)

---

## Architecture Overview

7 components stacked in 2 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 0 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

```mermaid
flowchart TB
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    subgraph lane_0["Tier 1 - entry / orchestration"]
        direction LR
        n_c0["src/canything: record<br/>6 files, 111 symbols<br/>Core / utility"]:::default
        n_d_src["src<br/>5 files, 20 symbols<br/>Core / utility"]:::default
        n_d_example["example<br/>1 files, 3 symbols<br/>Core / utility"]:::default
        n_d__root_["(root)<br/>1 files, 0 symbols<br/>Core / utility"]:::default
        n_c3["src/canything/runtime<br/>2 files, 108 symbols<br/>Core / utility"]:::default
        n_c1["example/c/textutil-py-c<br/>5 files, 119 symbols<br/>Core / utility"]:::default
    end
    subgraph lane_1["Tier 2 - foundation"]
        direction LR
        n_c2["src/canything: compare<br/>4 files, 48 symbols<br/>Core / utility"]:::entry
    end
    n_c0 ==>|"6"| n_c2
    n_c0 ~~~ n_c2
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `harness.main`

`example/c/textutil-py-c/harness.c:31`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_example_c_textutil_py_c_harness_c__main["harness.main<br/>harness.c:31"]:::entry
    n_example_c_textutil_py_c_harness_c__main -.->|"recursion"| n_example_c_textutil_py_c_harness_c__main
    linkStyle 0 stroke:#f87171,stroke-width:2px;
```

### `cli.main`

`src/canything/cli.py:28`, score 9: entry-style name `main`; defined in entry file `cli.py`; called from the `__main__` guard.

Control flow:

```mermaid
flowchart TB
    classDef decision fill:#1e1b4b,stroke:#a78bfa,color:#ede9fe;
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_s1(["start cli.main"]):::entry
    n_s2["_parser()"]:::default
    n_s3[/"try"/]:::default
    n_s4(["return"]):::entry
    n_s5{"isinstance(exc.code, str)?"}:::decision
    n_s6(["return"]):::entry
    n_s7(["return"]):::entry
    n_s8(["return"]):::entry
    n_s1 --> n_s2
    n_s2 --> n_s3
    n_s3 --> n_s4
    n_s3 -->|"except SystemExit"| n_s5
    n_s5 -->|"yes"| n_s6
    n_s5 -->|"no"| n_s7
    n_s3 -->|"except KeyboardInterrupt"| n_s8
```

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_src_canything_cli_py__main["cli.main<br/>cli.py:28"]:::entry
    n_src_canything_cli_py___parser["cli._parser<br/>cli.py:42"]:::default
    n_src_canything_selftest_py__selftest["selftest.selftest<br/>selftest.py:89"]:::external
    n_src_canything_manifest_py__analyze["manifest.analyze<br/>manifest.py:125"]:::external
    n_src_canything_manifest_py__detect_language["manifest.detect_language<br/>manifest.py:111"]:::external
    n_src_canything_manifest_py___prune["manifest._prune<br/>Skips hidden, vendored and generated folders...<br/>manifest.py:99"]:::external
    n_src_canything_manifest_py___read["manifest._read<br/>manifest.py:155"]:::external
    n_src_canything_manifest_py___python_unit["manifest._python_unit<br/>manifest.py:280"]:::external
    n_src_canything_manifest_py___c_unit["manifest._c_unit<br/>manifest.py:383"]:::external
    n_src_canything_manifest_py___go_unit["manifest._go_unit<br/>manifest.py:414"]:::external
    n_src_canything_manifest_py___ts_unit["manifest._ts_unit<br/>manifest.py:482"]:::external
    n_src_canything_manifest_py__Analysis["manifest.Analysis<br/>manifest.py:82"]:::external
    n_src_canything_bridge_py__make_crate["bridge.make_crate<br/>bridge.py:80"]:::external
    n_src_canything_bridge_py___sanitize["bridge._sanitize<br/>bridge.py:104"]:::external
    n_src_canything_bridge_py__Manifest["bridge.Manifest<br/>bridge.py:28"]:::external
    n_src_canything_bridge_py__render_header["bridge.render_header<br/>bridge.py:131"]:::external
    n_src_canything_bridge_py__render_port_stubs["bridge.render_port_stubs<br/>bridge.py:175"]:::external
    n_src_canything_bridge_py__render_harness["bridge.render_harness<br/>bridge.py:281"]:::external
    n_src_canything_bridge_py__render_makefile["bridge.render_makefile<br/>bridge.py:338"]:::external
    n_src_canything_bridge_py__runtime_dir["bridge.runtime_dir<br/>bridge.py:76"]:::external
    n_src_canything_bridge_py__save["bridge.Manifest.save<br/>bridge.py:51"]:::external
    n_src_canything_bridge_py__load["bridge.Manifest.load<br/>bridge.py:40"]:::external
    n_src_canything_record_py__record["record.record<br/>record.py:277"]:::external
    n_src_canything_record_py__Recorder["record.Recorder<br/>Calls the original's functions and encodes th...<br/>record.py:32"]:::external
    n_src_canything_record_py___saved_invocation["record._saved_invocation<br/>record.py:425"]:::external
    n_src_canything_record_py__load["record.Recorder.load<br/>record.py:44"]:::external
    n_src_canything_generate_py__cases_for["generate.cases_for<br/>#96;count#96; calls for one function: generated cal...<br/>generate.py:179"]:::external
    n_src_canything_generate_py__from_manifest["generate.Param.from_manifest<br/>generate.py:64"]:::external
    n_src_canything_record_py__call["record.Recorder.call<br/>record.py:72"]:::external
    n_src_canything_record_py___unrecordable["record._unrecordable<br/>record.py:343"]:::external
    n_src_canything_bridge_py__export_names["bridge.Manifest.export_names<br/>bridge.py:72"]:::external
    n_src_canything_record_py___from_tests["record._from_tests<br/>Records the calls the original's own tests ma...<br/>record.py:353"]:::external
    n_src_canything_record_py__close["record.Recorder.close<br/>record.py:66"]:::external
    n_src_canything_record_py___write_cases["record._write_cases<br/>record.py:416"]:::external
    n_src_canything_record_py___runtime_identity["record._runtime_identity<br/>record.py:435"]:::external
    n_src_canything_record_py___now["record._now<br/>record.py:445"]:::external
    n_src_canything_cli_py__main -->|"1"| n_src_canything_cli_py___parser
    n_src_canything_cli_py___parser -->|"1"| n_src_canything_selftest_py__selftest
    n_src_canything_selftest_py__selftest -->|"1"| n_src_canything_manifest_py__analyze
    n_src_canything_manifest_py__analyze -->|"1"| n_src_canything_manifest_py__detect_language
    n_src_canything_manifest_py__analyze -->|"2"| n_src_canything_manifest_py___prune
    n_src_canything_manifest_py__analyze -->|"3"| n_src_canything_manifest_py___read
    n_src_canything_manifest_py__analyze -->|"4"| n_src_canything_manifest_py___python_unit
    n_src_canything_manifest_py__analyze -->|"5"| n_src_canything_manifest_py___c_unit
    n_src_canything_manifest_py__analyze -->|"6"| n_src_canything_manifest_py___go_unit
    n_src_canything_manifest_py__analyze -->|"7"| n_src_canything_manifest_py___ts_unit
    n_src_canything_manifest_py__analyze -->|"8"| n_src_canything_manifest_py__Analysis
    n_src_canything_selftest_py__selftest -->|"2"| n_src_canything_bridge_py__make_crate
    n_src_canything_bridge_py__make_crate -->|"1"| n_src_canything_bridge_py___sanitize
    n_src_canything_bridge_py__make_crate -->|"2"| n_src_canything_bridge_py__Manifest
    n_src_canything_bridge_py__make_crate -->|"3"| n_src_canything_bridge_py__render_header
    n_src_canything_bridge_py__make_crate -->|"4"| n_src_canything_bridge_py__render_port_stubs
    n_src_canything_bridge_py__make_crate -->|"5"| n_src_canything_bridge_py__render_harness
    n_src_canything_bridge_py__make_crate -->|"6"| n_src_canything_bridge_py__render_makefile
    n_src_canything_bridge_py__make_crate -->|"7"| n_src_canything_bridge_py__runtime_dir
    n_src_canything_bridge_py__make_crate -->|"8"| n_src_canything_bridge_py__save
    n_src_canything_selftest_py__selftest -->|"3"| n_src_canything_bridge_py__load
    n_src_canything_selftest_py__selftest -->|"4"| n_src_canything_record_py__record
    n_src_canything_record_py__record -->|"1"| n_src_canything_record_py__Recorder
    n_src_canything_record_py__record -->|"2"| n_src_canything_record_py___saved_invocation
    n_src_canything_record_py__record -->|"3"| n_src_canything_record_py__load
    n_src_canything_record_py__record -->|"4"| n_src_canything_generate_py__cases_for
    n_src_canything_record_py__record -->|"5"| n_src_canything_generate_py__from_manifest
    n_src_canything_record_py__record -->|"6"| n_src_canything_record_py__call
    n_src_canything_record_py__record -->|"7"| n_src_canything_record_py___unrecordable
    n_src_canything_record_py__record -->|"8"| n_src_canything_bridge_py__export_names
    n_src_canything_record_py__record -->|"9"| n_src_canything_record_py___from_tests
    n_src_canything_record_py__record -->|"10"| n_src_canything_record_py__close
    n_src_canything_record_py__record -->|"11"| n_src_canything_record_py___write_cases
    n_src_canything_record_py__record -->|"12"| n_src_canything_record_py___runtime_identity
    n_src_canything_record_py__record -->|"13"| n_src_canything_record_py___now
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_src_canything_cli_py as cli.py
    participant p_src_canything_selftest_py as selftest.py
    participant p_src_canything_manifest_py as manifest.py
    participant p_src_canything_bridge_py as bridge.py
    participant p_src_canything_record_py as record.py
    participant p_src_canything_generate_py as generate.py
    p_src_canything_cli_py->>p_src_canything_selftest_py: selftest()
    p_src_canything_selftest_py->>p_src_canything_manifest_py: analyze()
    p_src_canything_selftest_py->>p_src_canything_bridge_py: make_crate()
    p_src_canything_selftest_py->>p_src_canything_bridge_py: Manifest.load()
    p_src_canything_selftest_py->>p_src_canything_record_py: record()
    p_src_canything_record_py->>p_src_canything_generate_py: cases_for()
    p_src_canything_record_py->>p_src_canything_generate_py: Param.from_manifest()
    p_src_canything_record_py->>p_src_canything_bridge_py: Manifest.export_names()
```

### `cworker (__main__)`

`src/canything/cworker.py:167`, score 8: `if __name__ == "__main__"` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_src_canything_cworker_py___main_["cworker (__main__)<br/>cworker.py"]:::entry
    n_src_canything_cworker_py__main["cworker.main<br/>cworker.py:22"]:::default
    n_src_canything_bridge_py__load["bridge.Manifest.load<br/>bridge.py:40"]:::external
    n_src_canything_record_py___load_c_library["record._load_c_library<br/>Builds the C original as a shared library (on...<br/>record.py:192"]:::external
    n_src_canything_record_py___ctype_of["record._ctype_of<br/>record.py:248"]:::external
    n_src_canything_cworker_py___pair["cworker._pair<br/>The same pairing the harness does: a pointer...<br/>cworker.py:69"]:::default
    n_src_canything_cworker_py___to_c["cworker._to_c<br/>A recorded argument as the C value the origin...<br/>cworker.py:91"]:::default
    n_src_canything_cworker_py___element["cworker._element<br/>cworker.py:127"]:::default
    n_src_canything_cworker_py__decode_c_string["cworker.decode_c_string<br/>Bytes as the C harness prints them: valid UTF...<br/>cworker.py:142"]:::default
    n_src_canything_codec_py__encode["codec.encode<br/>A Python value as a recording holds it.<br/>codec.py:16"]:::external
    n_src_canything_casvals_py__RawNumber["casvals.RawNumber<br/>A JSON number kept as written (#96;#96;1e400#96;#96;, #96;#96;-...<br/>casvals.py:20"]:::external
    n_src_canything_cworker_py___main_ -->|"1"| n_src_canything_cworker_py__main
    n_src_canything_cworker_py__main -->|"1"| n_src_canything_bridge_py__load
    n_src_canything_cworker_py__main -->|"2"| n_src_canything_record_py___load_c_library
    n_src_canything_cworker_py__main -->|"3"| n_src_canything_record_py___ctype_of
    n_src_canything_record_py___ctype_of -.->|"recursion"| n_src_canything_record_py___ctype_of
    n_src_canything_cworker_py__main -->|"4"| n_src_canything_cworker_py___pair
    n_src_canything_cworker_py__main -->|"5"| n_src_canything_cworker_py___to_c
    n_src_canything_cworker_py___to_c -.-> n_src_canything_record_py___ctype_of
    n_src_canything_cworker_py___to_c -->|"1"| n_src_canything_cworker_py___element
    n_src_canything_cworker_py__main -->|"6"| n_src_canything_cworker_py__decode_c_string
    n_src_canything_cworker_py__main -->|"7"| n_src_canything_codec_py__encode
    n_src_canything_codec_py__encode -->|"1"| n_src_canything_casvals_py__RawNumber
    n_src_canything_codec_py__encode -.->|"recursion"| n_src_canything_codec_py__encode
    linkStyle 4,12 stroke:#f87171,stroke-width:2px;
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_src_canything_cworker_py as cworker.py
    participant p_src_canything_bridge_py as bridge.py
    participant p_src_canything_record_py as record.py
    participant p_src_canything_codec_py as codec.py
    participant p_src_canything_casvals_py as casvals.py
    p_src_canything_cworker_py->>p_src_canything_bridge_py: Manifest.load()
    p_src_canything_cworker_py->>p_src_canything_record_py: _load_c_library()
    p_src_canything_cworker_py->>p_src_canything_record_py: _ctype_of()
    p_src_canything_cworker_py->>p_src_canything_codec_py: encode()
    p_src_canything_codec_py->>p_src_canything_casvals_py: RawNumber()
```

---

## Ranked Context

Files ranked by composite score for the current query context. The ranking combines Personalized PageRank (query relevance), global authority, test coverage, documentation coverage, and code freshness. Model: v1.0.

| Rank | File | Composite | PPR | Authority | Test | Doc |
|------|------|-----------|-----|-----------|------|-----|
| 1 | `casvals.py` | 0.1528 | 0.1792 | 0.1792 | 0.00 | 0.36 |
| 2 | `port.h` | 0.1516 | 0.0795 | 0.0795 | 0.00 | 1.00 |
| 3 | `textutil.py` | 0.1333 | 0.0000 | 0.0000 | 0.00 | 1.33 |
| 4 | `codec.py` | 0.1191 | 0.0294 | 0.0294 | 0.00 | 1.00 |
| 5 | `cas.h` | 0.1168 | 0.1220 | 0.1220 | 0.00 | 0.38 |
| 6 | `cworker.py` | 0.1080 | 0.0430 | 0.0430 | 0.00 | 0.80 |
| 7 | `selftest.py` | 0.1000 | 0.0000 | 0.0000 | 0.00 | 1.00 |
| 8 | `worker.py` | 0.1000 | 0.0000 | 0.0000 | 0.00 | 1.00 |
| 9 | `port.c` | 0.0791 | 0.0294 | 0.0294 | 0.00 | 0.60 |
| 10 | `manifest.py` | 0.0784 | 0.0911 | 0.0911 | 0.00 | 0.19 |

---

## God Nodes

Most architecturally central files ranked by combined import/export degree and symbol richness.

| File | Score | Connections | PageRank |
|------|-------|-------------|----------|
| `casvals.py` | 15.1 | | 0.1792 |
| `record.py` | 12.8 | | 0.0000 |
| `bridge.py` | 11.9 | | 0.0000 |
| `cas.c` | 8.8 | | 0.0000 |
| `cas.c` | 8.8 | | 0.0000 |
| `cas.h` | 8.0 | | 0.1220 |
| `harness.py` | 8.0 | | 0.0000 |
| `gate.py` | 7.3 | | 0.0000 |
| `port.h` | 6.4 | | 0.0795 |
| `cas.h` | 6.0 | | 0.0000 |

---

## Community Analysis

Files grouped by import-based community detection. Cohesion measures how tightly connected each community is internally.

### src/canything: record (Cohesion: 0.73)

**6 files** in this community:

- `bridge.py` (py, 19 symbols)
- `cworker.py` (py, 5 symbols)
- `gate.py` (py, 13 symbols)
- `harness.py` (py, 20 symbols)
- `manifest.py` (py, 26 symbols)
- `record.py` (py, 28 symbols)

### example/c/textutil-py-c (Cohesion: 1.00)

**5 files** in this community:

- `cas.c` (c, 68 symbols)
- `cas.h` (h, 40 symbols)
- `harness.c` (c, 2 symbols)
- `port.c` (c, 5 symbols)
- `port.h` (h, 4 symbols)

### src/canything: compare (Cohesion: 0.57)

**5 files** in this community:

- `casvals.py` (py, 11 symbols)
- `cli.py` (py, 16 symbols)
- `codec.py` (py, 3 symbols)
- `compare.py` (py, 18 symbols)
- `test_canything.py` (py, 29 symbols)

### src/canything/runtime (Cohesion: 1.00)

**2 files** in this community:

- `cas.c` (c, 68 symbols)
- `cas.h` (h, 40 symbols)

---

## Surprising Connections

Files in different communities connected through 3+ indirect hops.

- `cli.py` <-> `manifest.py` (4 hops, across 2 communities)
- `codec.py` <-> `manifest.py` (4 hops, across 2 communities)
- `compare.py` <-> `manifest.py` (4 hops, across 2 communities)
- `manifest.py` <-> `test_canything.py` (4 hops, across 2 communities)
- `bridge.py` <-> `cli.py` (3 hops, across 2 communities)

---

## Suggested Questions

Auto-generated exploration prompts based on graph structure:

- What does casvals.py depend on, and what depends on it? (7 connections)
- What does record.py depend on, and what depends on it? (5 connections)
- What does bridge.py depend on, and what depends on it? (5 connections)
- How are the 6 files in 'src/canything: record' related to each other?
- Why are cli.py and manifest.py connected through 4 hops across 2 communities?

---

## Force-Graph Explorer

Heterogeneous explorer payload (files, communities, layers, externals) rendered with force-graph physics, stable family colors, log2 node sizing, and convex-hull community overlays. Open `readmenator-maps/graph-force.html` (linked from the maps gallery) or run `explorer`.

- Nodes: 67 (community: 4, external: 36, file: 25, layer: 2)
- Edges: 177

---

## Corpus Analytics

Attribution funnel and distributions for the explorer dashboard.

- Files: 25 | With symbols: 23 | Attributed: 18 | God nodes: 10 | Symbols: 438

- Layer `utility`: 24 files
- Layer `testing`: 1 files

- Language `py`: 17 files
- Language `c`: 4 files
- Language `h`: 3 files
- Language `sh`: 1 files

---

## Taint Propagation Map

Taint analysis traces how dangerous imports propagate through the codebase via transitive dependencies. Source files import dangerous modules directly; sink files receive the danger indirectly.

**Taint Sources:** 2 | **Taint Sinks:** 6 | **Propagation Paths:** 12

- `harness.py` imports `subprocess` (0 hop to `harness.py`) [high]
  Path: harness.py
- `harness.py` imports `subprocess` (1 hop to `bridge.py`) [high]
  Path: harness.py -> bridge.py
- `harness.py` imports `subprocess` (1 hop to `casvals.py`) [high]
  Path: harness.py -> casvals.py
- `harness.py` imports `subprocess` (1 hop to `record.py`) [high]
  Path: harness.py -> record.py
- `harness.py` imports `subprocess` (2 hops to `manifest.py`) [high]
  Path: harness.py -> bridge.py -> manifest.py
- `harness.py` imports `subprocess` (2 hops to `cworker.py`) [high]
  Path: harness.py -> record.py -> cworker.py
- `record.py` imports `subprocess` (0 hop to `record.py`) [high]
  Path: record.py
- `record.py` imports `subprocess` (1 hop to `bridge.py`) [high]
  Path: record.py -> bridge.py
- `record.py` imports `subprocess` (1 hop to `casvals.py`) [high]
  Path: record.py -> casvals.py
- `record.py` imports `subprocess` (1 hop to `cworker.py`) [high]
  Path: record.py -> cworker.py
- `record.py` imports `subprocess` (2 hops to `manifest.py`) [high]
  Path: record.py -> bridge.py -> manifest.py
- `record.py` imports `subprocess` (2 hops to `record.py`) [high]
  Path: record.py -> cworker.py -> record.py

---

## Hotspot Analysis

Files ranked by combined complexity (symbol count) and centrality (connection count). High-scoring files are architecturally critical and may need refactoring attention.

| File | Complexity | Centrality | Combined | Symbols | Connections |
|------|-----------|------------|----------|---------|-------------|
| `casvals.py` | 0.162 | 0.520 | 0.377 | 11 | 13 |
| `port.h` | 0.059 | 0.160 | 0.119 | 4 | 4 |
| `textutil.py` | 0.044 | 0.000 | 0.018 | 3 | 0 |
| `codec.py` | 0.044 | 0.240 | 0.162 | 3 | 6 |
| `cas.h` | 0.588 | 0.160 | 0.331 | 40 | 4 |
| `cworker.py` | 0.073 | 0.400 | 0.269 | 5 | 10 |
| `selftest.py` | 0.015 | 0.240 | 0.150 | 1 | 6 |
| `worker.py` | 0.029 | 0.240 | 0.156 | 2 | 6 |
| `port.c` | 0.073 | 0.120 | 0.101 | 5 | 3 |
| `manifest.py` | 0.382 | 0.280 | 0.321 | 26 | 7 |
| `record.py` | 0.412 | 1.000 | 0.765 | 28 | 25 |
| `cas.c` | 1.000 | 0.320 | 0.592 | 68 | 8 |
| `cas.c` | 1.000 | 0.320 | 0.592 | 68 | 8 |
| `harness.py` | 0.294 | 0.720 | 0.550 | 20 | 18 |
| `test_canything.py` | 0.426 | 0.520 | 0.483 | 29 | 13 |

---

## Concept Graph

Semantic second-brain layer: nouns are concept nodes, verbs are edges. Each noun maps atomically to a file set (EXTRACTED); each verb aggregates structural imports, calls, and inherits into consumes, invokes, extends, depends_on, or bridges (INFERRED).

**50 concepts, 100 relations.**

| Concept | Files | Mentions |
|---------|-------|----------|
| `canything` | 20 | 37 |
| `one` | 15 | 43 |
| `value` | 14 | 116 |
| `port` | 14 | 51 |
| `line` | 13 | 19 |
| `json` | 12 | 92 |
| `call` | 12 | 45 |
| `recorded` | 12 | 23 |
| `when` | 11 | 33 |
| `its` | 11 | 21 |
| `original` | 10 | 23 |
| `answer` | 10 | 21 |
| `recording` | 10 | 15 |
| `argument` | 10 | 14 |
| `text` | 9 | 57 |
| `int` | 9 | 44 |
| `harness` | 9 | 22 |
| `number` | 9 | 14 |
| `runs` | 9 | 13 |
| `each` | 9 | 11 |
| `len` | 8 | 47 |
| `values` | 8 | 15 |
| `cas` | 7 | 356 |
| `array` | 7 | 43 |
| `write` | 7 | 23 |
| `raw` | 7 | 21 |
| `string` | 7 | 11 |
| `writes` | 7 | 9 |
| `holds` | 7 | 7 |
| `ctx` | 6 | 158 |

### Verb Edges

| Source | Verb | Target | Strength | Evidence |
|--------|------|--------|----------|----------|
| `canything` | `depends_on` | `its` | 1.00 | 10 |
| `canything` | `depends_on` | `json` | 0.88 | 10 |
| `canything` | `depends_on` | `value` | 0.88 | 10 |
| `canything` | `depends_on` | `reads` | 0.82 | 10 |
| `one` | `depends_on` | `canything` | 0.82 | 10 |
| `original` | `depends_on` | `canything` | 0.82 | 10 |
| `recorded` | `depends_on` | `canything` | 0.82 | 10 |
| `canything` | `depends_on` | `line` | 0.76 | 10 |
| `canything` | `depends_on` | `one` | 0.76 | 10 |
| `canything` | `depends_on` | `writes` | 0.76 | 10 |
| `one` | `depends_on` | `its` | 0.76 | 10 |
| `original` | `depends_on` | `its` | 0.76 | 10 |
| `call` | `depends_on` | `canything` | 0.71 | 10 |
| `call` | `depends_on` | `its` | 0.71 | 10 |
| `calls` | `depends_on` | `canything` | 0.71 | 10 |
| `canything` | `depends_on` | `write` | 0.71 | 10 |
| `recorded` | `depends_on` | `its` | 0.71 | 10 |
| `answer` | `depends_on` | `canything` | 0.65 | 10 |
| `answer` | `depends_on` | `its` | 0.65 | 10 |
| `call` | `depends_on` | `json` | 0.65 | 10 |
| `calls` | `depends_on` | `its` | 0.65 | 10 |
| `canything` | `depends_on` | `int` | 0.65 | 10 |
| `canything` | `depends_on` | `not` | 0.65 | 10 |
| `canything` | `depends_on` | `recording` | 0.65 | 10 |
| `canything` | `depends_on` | `when` | 0.65 | 10 |
| `its` | `depends_on` | `canything` | 0.65 | 10 |
| `line` | `depends_on` | `its` | 0.65 | 10 |
| `one` | `depends_on` | `value` | 0.65 | 10 |
| `original` | `depends_on` | `json` | 0.65 | 10 |
| `port` | `depends_on` | `canything` | 0.65 | 10 |

### Dialectic Prompts

- Thesis: `answer` centralizes 10 files; Antithesis: `argument` pulls 10 files with 6 shared (Jaccard 0.43); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `array` pulls 7 files with 6 shared (Jaccard 0.55); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `call` pulls 12 files with 10 shared (Jaccard 0.83); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `canything` pulls 20 files with 8 shared (Jaccard 0.36); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `cas` pulls 7 files with 5 shared (Jaccard 0.42); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `ctx` pulls 6 files with 4 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `error` pulls 6 files with 4 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `function` pulls 6 files with 5 shared (Jaccard 0.45); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `harness` pulls 9 files with 5 shared (Jaccard 0.36); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `answer` centralizes 10 files; Antithesis: `holds` pulls 7 files with 4 shared (Jaccard 0.31); Synthesis: should they merge, split by layer, or keep `bridges` explicit?

---

## Dependency Cycles

Circular dependencies detected in the resolved import graph. Cycles increase coupling and make refactoring harder.

| Cycle | Length | Files |
|-------|--------|-------|
| `cworker.py -> record.py -> cworker.py` | 2 | 2 |

---

## Change Impact Analysis

Files sorted by how many other files would be affected if they changed. High-impact files should be changed with caution.

| File | Direct Dependents | Transitive Dependents | Total Impact |
|------|------------------|----------------------|--------------|
| `casvals.py` | 7 | 1 | 8 |
| `manifest.py` | 1 | 4 | 5 |
| `cas.h` | 2 | 2 | 4 |
| `bridge.py` | 4 | 0 | 4 |
| `cworker.py` | 1 | 2 | 3 |
| `record.py` | 3 | 0 | 3 |
| `port.h` | 2 | 0 | 2 |
| `cas.h` | 1 | 0 | 1 |
| `cas.c` | 0 | 0 | 0 |
| `harness.c` | 0 | 0 | 0 |
| `port.c` | 0 | 0 | 0 |
| `textutil.py` | 0 | 0 | 0 |
| `install.sh` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |
| `cli.py` | 0 | 0 | 0 |

---

## Suggested Linting Rules

Automatically suggested linting and security rules based on patterns detected in the codebase. These can be exported as Semgrep rules using the `--export-rules` flag.

| Rule ID | Severity | Description | Language | Matches |
|---------|----------|-------------|----------|---------|
| `RM001` | info | Large number of functions in c: 129 total | c | 129 |
| `RM002` | info | Large number of functions in h: 73 total | h | 73 |
| `RM003` | info | Large number of functions in py: 195 total | py | 195 |
| `RM004` | info | Print statement found (consider logging instead) | python | 41 |

---

## Orphans

Files with no documentation or low connectivity. These are candidates for documentation investment or cleanup.

- `install.sh` (0 symbols, no doc)

---

## Query Recipes

Example queries you can run against this knowledge base using the ranking engine:

```
# Find files most relevant to a concept
readmenator query "Where is the import resolver implemented?"

# Rank files by relevance to a topic
readmenator query "How does documentation generation work?"

# Explain why a file ranks highly
readmenator query "explain readmenator/_documentation.py"

# Trace dependency paths with ranked context
readmenator query "path from CLI to exporter"
```

The ranking model uses the following signals:

- **Personalized PageRank** (45% weight): query-specific relevance via seed propagation
- **Global Authority** (20% weight): structural importance via standard PageRank
- **Test Coverage** (15% weight): fraction of symbols referenced in test files
- **Doc Coverage** (10% weight): presence of docstrings and file-level docs
- **Freshness** (10% weight): recent modification activity

Results include score decomposition and justification paths for each ranked item.

---

## Structural Knowledge Map

> **Note:** The visual graph below has been intelligently pruned to the top 300 most relevant nodes to prevent rendering crashes. Full details of all files are documented in the Architecture Reference.

```mermaid
graph LR
    classDef mod fill:#1e1e1e,stroke:#ff6666,stroke-width:2px,color:#fff;
    classDef cls fill:#2d2d2d,stroke:#4ec9b0,stroke-width:2px,color:#fff;
    classDef fn fill:#333,stroke:#dcdcaa,stroke-width:1px,color:#dcdcaa;
    classDef ext fill:#111,stroke:#666,stroke-dasharray:5 5,color:#aaa;
    subgraph community_0 ["src/canything: record"]
    src_canything_record_py["record.py (py)"]
    class src_canything_record_py mod;
    src_canything_record_py_Recorder["Recorder"]
    class src_canything_record_py_Recorder cls;
    src_canything_record_py --> src_canything_record_py_Recorder
    src_canything_record_py__Worker["_Worker"]
    class src_canything_record_py__Worker cls;
    src_canything_record_py --> src_canything_record_py__Worker
    src_canything_record_py__package_root["_package_root"]
    class src_canything_record_py__package_root fn;
    src_canything_record_py --> src_canything_record_py__package_root
    src_canything_record_py__import_file["_import_file"]
    class src_canything_record_py__import_file fn;
    src_canything_record_py --> src_canything_record_py__import_file
    src_canything_record_py__load_c_library["_load_c_library"]
    class src_canything_record_py__load_c_library fn;
    src_canything_record_py --> src_canything_record_py__load_c_library
    src_canything_harness_py["harness.py (py)"]
    class src_canything_harness_py mod;
    src_canything_gate_py["gate.py (py)"]
    class src_canything_gate_py mod;
    end
    subgraph community_2 ["src/canything: compare"]
    tests_test_canything_py["test_canything.py (py)"]
    class tests_test_canything_py mod;
    src_canything_compare_py["compare.py (py)"]
    class src_canything_compare_py mod;
    src_canything_cworker_py["cworker.py (py)"]
    class src_canything_cworker_py mod;
    end
    subgraph community_1 ["example/c/textutil-py-c"]
    example_c_textutil_py_c_cas_c["cas.c (c)"]
    class example_c_textutil_py_c_cas_c mod;
    end
    subgraph community_3 ["src/canything/runtime"]
    src_canything_runtime_cas_c["cas.c (c)"]
    class src_canything_runtime_cas_c mod;
    src_canything_bridge_py["bridge.py (py)"]
    class src_canything_bridge_py mod;
    src_canything_cli_py["cli.py (py)"]
    class src_canything_cli_py mod;
    src_canything_manifest_py["manifest.py (py)"]
    class src_canything_manifest_py mod;
    src_canything_codec_py["codec.py (py)"]
    class src_canything_codec_py mod;
    src_canything_worker_py["worker.py (py)"]
    class src_canything_worker_py mod;
    src_canything_selftest_py["selftest.py (py)"]
    class src_canything_selftest_py mod;
    src_canything_generate_py["generate.py (py)"]
    class src_canything_generate_py mod;
    example_c_textutil_py_c_harness_c["harness.c (c)"]
    class example_c_textutil_py_c_harness_c mod;
    example_c_textutil_py_c_port_c["port.c (c)"]
    class example_c_textutil_py_c_port_c mod;
    example_c_textutil_py_c_cas_h["cas.h (h)"]
    class example_c_textutil_py_c_cas_h mod;
    src_canything_runtime_cas_h["cas.h (h)"]
    class src_canything_runtime_cas_h mod;
    src_canything_casvals_py["casvals.py (py)"]
    class src_canything_casvals_py mod;
    example_c_textutil_py_c_port_h["port.h (h)"]
    class example_c_textutil_py_c_port_h mod;
    src_canything_values_py["values.py (py)"]
    class src_canything_values_py mod;
    example_textutil_py["textutil.py (py)"]
    class example_textutil_py mod;
    install_sh["install.sh (sh)"]
    class install_sh mod;
    src_canything___init___py["__init__.py (py)"]
    class src_canything___init___py mod;
    end
    src_canything_worker_py ~~~ src_canything___init___py
    example_c_textutil_py_c_cas_c -- resolved_imports --> example_c_textutil_py_c_cas_h
    example_c_textutil_py_c_harness_c -- resolved_imports --> example_c_textutil_py_c_port_h
    example_c_textutil_py_c_port_c -- resolved_imports --> example_c_textutil_py_c_port_h
    example_c_textutil_py_c_port_h -- resolved_imports --> example_c_textutil_py_c_cas_h
    src_canything_bridge_py -- resolved_imports --> src_canything_manifest_py
    src_canything_cli_py -- resolved_imports --> src_canything_casvals_py
    src_canything_codec_py -- resolved_imports --> src_canything_casvals_py
    src_canything_codec_py -- resolved_imports --> src_canything_casvals_py
    src_canything_compare_py -- resolved_imports --> src_canything_casvals_py
    src_canything_cworker_py -- resolved_imports --> src_canything_bridge_py
    src_canything_cworker_py -- resolved_imports --> src_canything_record_py
    src_canything_gate_py -- resolved_imports --> src_canything_bridge_py
    src_canything_gate_py -- resolved_imports --> src_canything_casvals_py
    src_canything_gate_py -- resolved_imports --> src_canything_record_py
    src_canything_gate_py -- resolved_imports --> src_canything_casvals_py
    src_canything_harness_py -- resolved_imports --> src_canything_bridge_py
    src_canything_harness_py -- resolved_imports --> src_canything_casvals_py
    src_canything_harness_py -- resolved_imports --> src_canything_record_py
    src_canything_harness_py -- resolved_imports --> src_canything_casvals_py
    src_canything_harness_py -- resolved_imports --> src_canything_record_py
    src_canything_record_py -- resolved_imports --> src_canything_bridge_py
    src_canything_record_py -- resolved_imports --> src_canything_casvals_py
    src_canything_record_py -- resolved_imports --> src_canything_casvals_py
    src_canything_record_py -- resolved_imports --> src_canything_cworker_py
    src_canything_runtime_cas_c -- resolved_imports --> src_canything_runtime_cas_h
    tests_test_canything_py -- resolved_imports --> src_canything_casvals_py
    ext_cas_h["cas.h"]
    class ext_cas_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_cas_h
    ext_math_h["math.h"]
    class ext_math_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_math_h
    ext_stdarg_h["stdarg.h"]
    class ext_stdarg_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_stdarg_h
    ext_stdint_h["stdint.h"]
    class ext_stdint_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_stdint_h
    ext_stdio_h["stdio.h"]
    class ext_stdio_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_stdio_h
    ext_stdlib_h["stdlib.h"]
    class ext_stdlib_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_stdlib_h
    ext_string_h["string.h"]
    class ext_string_h ext;
    example_c_textutil_py_c_cas_c -.->|imports| ext_string_h
    ext_stddef_h["stddef.h"]
    class ext_stddef_h ext;
    example_c_textutil_py_c_cas_h -.->|imports| ext_stddef_h
    example_c_textutil_py_c_cas_h -.->|imports| ext_stdlib_h
    example_c_textutil_py_c_harness_c -.->|imports| ext_stdio_h
    example_c_textutil_py_c_harness_c -.->|imports| ext_string_h
    ext_port_h["port.h"]
    class ext_port_h ext;
    example_c_textutil_py_c_harness_c -.->|imports| ext_port_h
    example_c_textutil_py_c_port_c -.->|imports| ext_string_h
    example_c_textutil_py_c_port_c -.->|imports| ext_port_h
    example_c_textutil_py_c_port_h -.->|imports| ext_cas_h
    ext___future__["__future__"]
    class ext___future__ ext;
    src_canything_bridge_py -.->|imports| ext___future__
    ext_json["json"]
    class ext_json ext;
    src_canything_bridge_py -.->|imports| ext_json
    ext_os["os"]
    class ext_os ext;
    src_canything_bridge_py -.->|imports| ext_os
    ext_shutil["shutil"]
    class ext_shutil ext;
    src_canything_bridge_py -.->|imports| ext_shutil
    ext_dataclasses["dataclasses"]
    class ext_dataclasses ext;
    src_canything_bridge_py -.->|imports| ext_dataclasses
    ext_pathlib["pathlib"]
    class ext_pathlib ext;
    src_canything_bridge_py -.->|imports| ext_pathlib
    ext_manifest["manifest"]
    class ext_manifest ext;
    src_canything_bridge_py -.->|imports| ext_manifest
    src_canything_casvals_py -.->|imports| ext___future__
    src_canything_casvals_py -.->|imports| ext_json
    src_canything_cli_py -.->|imports| ext___future__
    ext_argparse["argparse"]
    class ext_argparse ext;
    src_canything_cli_py -.->|imports| ext_argparse
    src_canything_cli_py -.->|imports| ext_json
    ext_random["random"]
    class ext_random ext;
    src_canything_cli_py -.->|imports| ext_random
    ext_sys["sys"]
    class ext_sys ext;
    src_canything_cli_py -.->|imports| ext_sys
    src_canything_cli_py -.->|imports| ext_pathlib
    ext_casvals["casvals"]
    class ext_casvals ext;
    src_canything_cli_py -.->|imports| ext_casvals
    src_canything_codec_py -.->|imports| ext___future__
    ext_math["math"]
    class ext_math ext;
    src_canything_codec_py -.->|imports| ext_math
    src_canything_codec_py -.->|imports| ext_casvals
    src_canything_codec_py -.->|imports| ext_casvals
    src_canything_compare_py -.->|imports| ext___future__
    ext_hashlib["hashlib"]
    class ext_hashlib ext;
    src_canything_compare_py -.->|imports| ext_hashlib
    src_canything_compare_py -.->|imports| ext_json
    src_canything_compare_py -.->|imports| ext_math
    ext_re["re"]
    class ext_re ext;
    src_canything_compare_py -.->|imports| ext_re
    src_canything_compare_py -.->|imports| ext_dataclasses
    src_canything_compare_py -.->|imports| ext_casvals
    ext_unicodedata["unicodedata"]
    class ext_unicodedata ext;
    src_canything_compare_py -.->|imports| ext_unicodedata
    src_canything_cworker_py -.->|imports| ext___future__
```

---

## UML Class Diagram

Auto-generated Mermaid class diagrams from parsed class-level symbols, split into groups of at most 6 classes so each diagram stays readable. Per-module class diagrams with exact members live in `readmenator-apidocs/modules/`.

#### `example/c/textutil-py-c/cas.c`, `example/c/textutil-py-c/cas.h`, `src/canything/bridge.py`

```mermaid
classDiagram
  direction LR
  class cas_c_ArenaEntry {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_c_CasCtx {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_c_Buf {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_c_Parser {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_h_CasValue {
    <<struct>>
    +cas_ctx_new(void *user);
    +cas_ctx_user(CasCtx *ctx);
    +cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));
    +cas_argc(CasCtx *ctx);
    +cas_fn(CasCtx *ctx);
    +cas_arg(CasCtx *ctx, size_t i);
    +cas_arg_is_undefined(CasCtx *ctx, size_t i);
    +cas_str(CasCtx *ctx, size_t i);
    +cas_int(CasCtx *ctx, size_t i, long long *out);
    +cas_double(CasCtx *ctx, size_t i, double *out);
  }
  class bridge_py_Manifest {
    <<class>>
    +runtime_dir()
    +make_crate(root, unit, out, name)
    +_sanitize(text)
    +c_ident(name)
    +_param_list(export)
    +render_header(manifest)
    +_stub_body(export)
    +_default_value(c_type, origin)
    +render_port_stubs(manifest)
    +_conv_arg(ctx, index, param, array_len)
  }
```

#### `src/canything/casvals.py`, `src/canything/compare.py`, `src/canything/gate.py`

```mermaid
classDiagram
  direction LR
  class casvals_py_RawNumber {
    <<class>>
    +loads(text)
    +dumps(value)
    +_write(value)
    +_float(value)
    +plain(value)
    +__init__(self, text)
    +value(self)
    +__eq__(self, other)
    +__repr__(self)
  }
  class casvals_py_JsonObject {
    <<class>>
    +loads(text)
    +dumps(value)
    +_write(value)
    +_float(value)
    +plain(value)
    +__init__(self, text)
    +value(self)
    +__eq__(self, other)
    +__repr__(self)
  }
  class compare_py_CompareOptions {
    <<class>>
    +show(value, limit)
    +_number(value)
    +_same_number(a, b, tolerance)
    +_is_undefined(value)
    +compare_values(expected, actual, path, diffs, opts)
    +_quote(text)
    +_key(path, key)
    +_string_cause(expected, actual)
    +compare_call(expected, actual, opts)
    +group_id(diff)
  }
  class compare_py_Diff {
    <<class>>
    +show(value, limit)
    +_number(value)
    +_same_number(a, b, tolerance)
    +_is_undefined(value)
    +compare_values(expected, actual, path, diffs, opts)
    +_quote(text)
    +_key(path, key)
    +_string_cause(expected, actual)
    +compare_call(expected, actual, opts)
    +group_id(diff)
  }
  class compare_py_Group {
    <<class>>
    +show(value, limit)
    +_number(value)
    +_same_number(a, b, tolerance)
    +_is_undefined(value)
    +compare_values(expected, actual, path, diffs, opts)
    +_quote(text)
    +_key(path, key)
    +_string_cause(expected, actual)
    +compare_call(expected, actual, opts)
    +group_id(diff)
  }
  class gate_py_Check {
    <<class>>
    +gate(manifest, crate_dir, held_out, accept_known)
    +_settings(crate_dir)
    +_check_recording(manifest, crate_dir)
    +_held_out(manifest, crate_dir, count, check, settings)
    +_plain(value)
    +_check_source(crate_dir, check, accept_known, result)
    +_check_size(manifest, crate_dir, check, settings)
    +_finish(checks, crate_dir)
    +_now()
    +__init__(self, name)
  }
```

#### `src/canything/generate.py`, `src/canything/harness.py`, `src/canything/manifest.py`

```mermaid
classDiagram
  direction LR
  class generate_py_Param {
    <<class>>
    +split_type(text)
    +base_of(text)
    +kind_of(text)
    +generate(param_type, rng, traps)
    +wrong_shape(rng)
    +cases_for(name, params, count, seed_extra)
    +pair_lengths(args, params)
    +traps_for(param_type)
    +traps_of(param_type)
    +perturb(args, rng)
  }
  class harness_py_Replayer {
    <<class>>
    +build(crate_dir, quiet)
    +replay(crate_dir, cases)
    +diff(manifest, crate_dir, ignore_key_order, messages, float_tolerance, all_mismatches, group, show)
    +_diff_json(d)
    +_json(value)
    +_group_entries(mismatches)
    +_print_diff(result, mismatches, all_mismatches, group, show)
    +known_failures(crate_dir)
    +bench(manifest, crate_dir, min_ms)
    +_replay_all(crate_dir, calls)
  }
  class manifest_py_Param {
    <<class>>
    +_prune(dirpath, dirnames)
    +detect_language(root)
    +analyze(root, language)
    +_read(path)
    +c_type_for(ts_type)
    +is_native_c_type(c_type)
    +_annotation(node)
    +_py_params(fn)
    +_is_public(name)
    +_python_unit(rel, text)
  }
  class manifest_py_Export {
    <<class>>
    +_prune(dirpath, dirnames)
    +detect_language(root)
    +analyze(root, language)
    +_read(path)
    +c_type_for(ts_type)
    +is_native_c_type(c_type)
    +_annotation(node)
    +_py_params(fn)
    +_is_public(name)
    +_python_unit(rel, text)
  }
  class manifest_py_Unit {
    <<class>>
    +_prune(dirpath, dirnames)
    +detect_language(root)
    +analyze(root, language)
    +_read(path)
    +c_type_for(ts_type)
    +is_native_c_type(c_type)
    +_annotation(node)
    +_py_params(fn)
    +_is_public(name)
    +_python_unit(rel, text)
  }
  class manifest_py_Analysis {
    <<class>>
    +_prune(dirpath, dirnames)
    +detect_language(root)
    +analyze(root, language)
    +_read(path)
    +c_type_for(ts_type)
    +is_native_c_type(c_type)
    +_annotation(node)
    +_py_params(fn)
    +_is_public(name)
    +_python_unit(rel, text)
  }
```

#### `src/canything/record.py`

```mermaid
classDiagram
  direction LR
  class record_py_Recorder {
    <<class>>
    +_package_root()
    +_import_file(path)
    +_load_c_library(manifest, crate_dir)
    +_ctype_of(ctypes, c_type)
    +record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)
    +_unrecordable(case)
    +_from_tests(manifest, command)
    +_write_cases(crate_dir, rows)
    +_saved_invocation(crate_dir)
    +_runtime_identity(manifest)
  }
  class record_py__Worker {
    <<class>>
    +_package_root()
    +_import_file(path)
    +_load_c_library(manifest, crate_dir)
    +_ctype_of(ctypes, c_type)
    +record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)
    +_unrecordable(case)
    +_from_tests(manifest, command)
    +_write_cases(crate_dir, rows)
    +_saved_invocation(crate_dir)
    +_runtime_identity(manifest)
  }
  class record_py__CInProcess {
    <<class>>
    +_package_root()
    +_import_file(path)
    +_load_c_library(manifest, crate_dir)
    +_ctype_of(ctypes, c_type)
    +record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)
    +_unrecordable(case)
    +_from_tests(manifest, command)
    +_write_cases(crate_dir, rows)
    +_saved_invocation(crate_dir)
    +_runtime_identity(manifest)
  }
```

#### `src/canything/runtime/cas.c`, `src/canything/runtime/cas.h`

```mermaid
classDiagram
  direction LR
  class cas_c_ArenaEntry {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_c_CasCtx {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_c_Buf {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_c_Parser {
    <<struct>>
    +buf_init(Buf *b)
    +buf_free(Buf *b)
    +buf_grow(Buf *b, size_t extra)
    +buf_putn(Buf *b, const char *s, size_t n)
    +buf_puts(Buf *b, const char *s)
    +buf_putc(Buf *b, char c)
    +buf_printf(Buf *b, const char *fmt, ...)
    +arena_free(CasCtx *ctx)
    +arena_check(CasCtx *ctx)
    +cas_ctx_new(void *user)
  }
  class cas_h_CasValue {
    <<struct>>
    +cas_ctx_new(void *user);
    +cas_ctx_user(CasCtx *ctx);
    +cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));
    +cas_argc(CasCtx *ctx);
    +cas_fn(CasCtx *ctx);
    +cas_arg(CasCtx *ctx, size_t i);
    +cas_arg_is_undefined(CasCtx *ctx, size_t i);
    +cas_str(CasCtx *ctx, size_t i);
    +cas_int(CasCtx *ctx, size_t i, long long *out);
    +cas_double(CasCtx *ctx, size_t i, double *out);
  }
```

---

## Code Property Graph

Machine-readable Code Property Graph (CPG) in JSON-LD format. This block allows AI agents to parse the full structural graph without additional file reads. Compatible with GraphRAG pipelines.

```json
{"@context": "https://schema.org", "analysis": {"communities": [{"cohesion": 0.727, "id": 0, "label": "src/canything: record", "size": 6}, {"cohesion": 1.0, "id": 1, "label": "example/c/textutil-py-c", "size": 5}, {"cohesion": 0.571, "id": 2, "label": "src/canything: compare", "size": 5}, {"cohesion": 1.0, "id": 3, "label": "src/canything/runtime", "size": 2}], "god_nodes": [{"node_id": "src/canything/casvals.py", "score": 15.1}, {"node_id": "src/canything/record.py", "score": 12.8}, {"node_id": "src/canything/bridge.py", "score": 11.9}, {"node_id": "example/c/textutil-py-c/cas.c", "score": 8.8}, {"node_id": "src/canything/runtime/cas.c", "score": 8.8}, {"node_id": "example/c/textutil-py-c/cas.h", "score": 8.0}, {"node_id": "src/canything/harness.py", "score": 8.0}, {"node_id": "src/canything/gate.py", "score": 7.3}, {"node_id": "example/c/textutil-py-c/port.h", "score": 6.4}, {"node_id": "src/canything/runtime/cas.h", "score": 6.0}], "surprising_connections": [{"hops": 4, "source": "src/canything/cli.py", "target": "src/canything/manifest.py"}, {"hops": 4, "source": "src/canything/codec.py", "target": "src/canything/manifest.py"}, {"hops": 4, "source": "src/canything/compare.py", "target": "src/canything/manifest.py"}, {"hops": 4, "source": "src/canything/manifest.py", "target": "tests/test_canything.py"}, {"hops": 3, "source": "src/canything/bridge.py", "target": "src/canything/cli.py"}]}, "edges": [{"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "cas.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "math.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "stdarg.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/cas.h", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/harness.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/harness.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/harness.c", "target": "port.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/port.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/port.c", "target": "port.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "example/c/textutil-py-c/port.h", "target": "cas.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/bridge.py", "target": "manifest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/casvals.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/casvals.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cli.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/codec.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/codec.py", "target": "math"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/codec.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/codec.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "math"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/compare.py", "target": "unicodedata"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "ctypes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "bridge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "record"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/cworker.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "calendar"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "bridge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "record"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/gate.py", "target": "datetime"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/generate.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/generate.py", "target": "math"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/generate.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/generate.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "bridge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "record"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "record"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "select"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/harness.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/manifest.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/manifest.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/manifest.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/manifest.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/manifest.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/manifest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "importlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "importlib.util"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "bridge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "ctypes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "datetime"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "ctypes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "cworker"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/record.py", "target": "runpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "cas.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "math.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "stdarg.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/runtime/cas.h", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/selftest.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/selftest.py", "target": "contextlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/selftest.py", "target": "io"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/selftest.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/selftest.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/selftest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/worker.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/worker.py", "target": "importlib.util"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/worker.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/worker.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/worker.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/canything/worker.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything.casvals"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canything.py", "target": "canything"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "example/c/textutil-py-c/cas.c", "target": "example/c/textutil-py-c/cas.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "example/c/textutil-py-c/harness.c", "target": "example/c/textutil-py-c/port.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "example/c/textutil-py-c/port.c", "target": "example/c/textutil-py-c/port.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "example/c/textutil-py-c/port.h", "target": "example/c/textutil-py-c/cas.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/bridge.py", "target": "src/canything/manifest.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/cli.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/codec.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/codec.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/compare.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/cworker.py", "target": "src/canything/bridge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/cworker.py", "target": "src/canything/record.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/gate.py", "target": "src/canything/bridge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/gate.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/gate.py", "target": "src/canything/record.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/gate.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/harness.py", "target": "src/canything/bridge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/harness.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/harness.py", "target": "src/canything/record.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/harness.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/harness.py", "target": "src/canything/record.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/record.py", "target": "src/canything/bridge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/record.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/record.py", "target": "src/canything/casvals.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/record.py", "target": "src/canything/cworker.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/canything/runtime/cas.c", "target": "src/canything/runtime/cas.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_canything.py", "target": "src/canything/casvals.py"}], "generator": "readmenator", "metadata": {"edge_count": 1838, "file_count": 25, "language_count": 4, "symbol_count": 438}, "nodes": [{"id": "example/c/textutil-py-c/cas.c", "kind": "module", "label": "cas.c", "language": "c", "sha256": "480f6e645235c172", "symbol_count": 68, "symbols": [{"kind": "struct", "line": 86, "name": "ArenaEntry"}, {"kind": "struct", "line": 92, "name": "CasCtx"}, {"kind": "struct", "line": 17, "name": "Buf"}, {"kind": "struct", "line": 180, "name": "Parser"}, {"kind": "function", "line": 23, "name": "buf_init", "signature": "static void buf_init(Buf *b)"}, {"kind": "function", "line": 29, "name": "buf_free", "signature": "static void buf_free(Buf *b)"}, {"kind": "function", "line": 34, "name": "buf_grow", "signature": "static int buf_grow(Buf *b, size_t extra)"}, {"kind": "function", "line": 46, "name": "buf_putn", "signature": "static int buf_putn(Buf *b, const char *s, size_t n)"}, {"kind": "function", "line": 54, "name": "buf_puts", "signature": "static int buf_puts(Buf *b, const char *s)"}, {"kind": "function", "line": 56, "name": "buf_putc", "signature": "static int buf_putc(Buf *b, char c)"}, {"kind": "function", "line": 58, "name": "buf_printf", "signature": "static int buf_printf(Buf *b, const char *fmt, ...)"}, {"kind": "function", "line": 105, "name": "arena_free", "signature": "static void arena_free(CasCtx *ctx)"}, {"doc": "}; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next = e->next; free(e->ptr); free(e); e = next; } ctx->arena = NULL; } /* Names the first allocation whose guard was overwritten, or NULL.", "kind": "function", "line": 117, "name": "arena_check", "signature": "static const char *arena_check(CasCtx *ctx)"}, {"kind": "function", "line": 128, "name": "cas_ctx_new", "signature": "CasCtx *cas_ctx_new(void *user)"}, {"kind": "function", "line": 137, "name": "cas_ctx_user", "signature": "void *cas_ctx_user(CasCtx *ctx)"}, {"kind": "function", "line": 139, "name": "cas_alloc", "signature": "void *cas_alloc(CasCtx *ctx, size_t n)"}, {"kind": "function", "line": 155, "name": "cas_dupn", "signature": "char *cas_dupn(CasCtx *ctx, const char *text, size_t len)"}, {"kind": "function", "line": 163, "name": "cas_dup", "signature": "char *cas_dup(CasCtx *ctx, const char *text)"}, {"kind": "function", "line": 168, "name": "cas_take", "signature": "const char *cas_take(CasCtx *ctx, const void *text, size_t len)"}, {"kind": "function", "line": 186, "name": "skip_ws", "signature": "static void skip_ws(Parser *ps)"}, {"kind": "function", "line": 192, "name": "hex4", "signature": "static int hex4(Parser *ps, unsigned *out)"}, {"kind": "function", "line": 207, "name": "put_utf8", "signature": "static size_t put_utf8(char *dst, unsigned cp)"}, {"kind": "function", "line": 230, "name": "dup_n", "signature": "static char *dup_n(const char *s, size_t n)"}, {"kind": "function", "line": 238, "name": "parse_string_raw", "signature": "static char *parse_string_raw(Parser *ps, size_t *len_out)"}, {"kind": "function", "line": 316, "name": "value_new", "signature": "static CasValue *value_new(CasKind kind)"}, {"kind": "function", "line": 322, "name": "push_item", "signature": "static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)"}, {"kind": "function", "line": 341, "name": "parse_value", "signature": "static CasValue *parse_value(Parser *ps, int depth)"}, {"kind": "function", "line": 505, "name": "cas_json_parse", "signature": "CasValue *cas_json_parse(const char *text, size_t len, const char **err)"}, {"kind": "function", "line": 512, "name": "value_clear", "signature": "static void value_clear(CasValue *value)"}, {"kind": "function", "line": 528, "name": "cas_json_free", "signature": "void cas_json_free(CasValue *value)"}, {"kind": "function", "line": 534, "name": "cas_json_get", "signature": "const CasValue *cas_json_get(const CasValue *object, const char *key)"}, {"kind": "function", "line": 545, "name": "valid_utf8", "signature": "static int valid_utf8(const unsigned char *s, size_t len, size_t *step)"}, {"kind": "function", "line": 586, "name": "cas_json_write_string", "signature": "void cas_json_write_string(const char *text, size_t len,\n                           void (*sink)(..."}, {"kind": "function", "line": 628, "name": "buf_sink", "signature": "static void buf_sink(void *user, const char *data, size_t len)"}, {"kind": "function", "line": 632, "name": "write_number", "signature": "static void write_number(Buf *b, double d, const char *raw)"}, {"kind": "function", "line": 657, "name": "write_value", "signature": "static void write_value(Buf *b, const CasValue *v)"}, {"kind": "function", "line": 684, "name": "cas_json_write_to", "signature": "void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),\n       ..."}, {"kind": "function", "line": 693, "name": "cas_json_write", "signature": "char *cas_json_write(const CasValue *value, size_t *len)"}, {"kind": "function", "line": 706, "name": "read_line", "signature": "static int read_line(FILE *in, Buf *line)"}, {"kind": "function", "line": 719, "name": "arg_text", "signature": "static const char *arg_text(const CasValue *v)"}, {"kind": "function", "line": 723, "name": "cas_argc", "signature": "size_t cas_argc(CasCtx *ctx)"}, {"kind": "function", "line": 725, "name": "cas_fn", "signature": "const char *cas_fn(CasCtx *ctx)"}, {"kind": "function", "line": 727, "name": "cas_arg", "signature": "const char *cas_arg(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 732, "name": "cas_arg_is_undefined", "signature": "int cas_arg_is_undefined(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 740, "name": "cas_str", "signature": "const char *cas_str(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 754, "name": "cas_int", "signature": "int cas_int(CasCtx *ctx, size_t i, long long *out)"}, {"kind": "function", "line": 785, "name": "cas_double", "signature": "int cas_double(CasCtx *ctx, size_t i, double *out)"}, {"kind": "function", "line": 803, "name": "cas_bool", "signature": "int cas_bool(CasCtx *ctx, size_t i, int *out)"}, {"doc": "The items of argument i: the array itself, or the array inside a * {\"$set\": [...]} marker.", "kind": "function", "line": 829, "name": "array_items", "signature": "static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 842, "name": "cas_array_len", "signature": "size_t cas_array_len(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 848, "name": "cas_str_array", "signature": "const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 865, "name": "cas_int_array", "signature": "long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 881, "name": "cas_double_array", "signature": "double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 896, "name": "cas_nan", "signature": "double cas_nan(void)"}, {"kind": "function", "line": 897, "name": "cas_infinity", "signature": "double cas_infinity(void)"}, {"kind": "function", "line": 899, "name": "answer_raw", "signature": "static void answer_raw(CasCtx *ctx, const char *json)"}, {"kind": "function", "line": 906, "name": "cas_return", "signature": "void cas_return(CasCtx *ctx, const char *json)"}, {"kind": "function", "line": 908, "name": "cas_return_str", "signature": "void cas_return_str(CasCtx *ctx, const char *text)"}, {"kind": "function", "line": 919, "name": "cas_return_int", "signature": "void cas_return_int(CasCtx *ctx, long long value)"}, {"kind": "function", "line": 926, "name": "cas_return_double", "signature": "void cas_return_double(CasCtx *ctx, double value)"}, {"kind": "function", "line": 933, "name": "cas_return_bool", "signature": "void cas_return_bool(CasCtx *ctx, int value)"}, {"kind": "function", "line": 937, "name": "cas_return_null", "signature": "void cas_return_null(CasCtx *ctx)"}, {"kind": "function", "line": 939, "name": "cas_throw", "signature": "void cas_throw(CasCtx *ctx, const char *type, const char *message)"}, {"kind": "function", "line": 948, "name": "cas_panic", "signature": "void cas_panic(CasCtx *ctx, const char *message)"}, {"kind": "function", "line": 952, "name": "cas_call", "signature": "int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))"}, {"kind": "macro", "line": 83, "name": "CAS_GUARD", "signature": "#define CAS_GUARD"}, {"kind": "macro", "line": 84, "name": "CAS_GUARD_BYTE", "signature": "#define CAS_GUARD_BYTE"}, {"kind": "macro", "line": 178, "name": "CAS_MAX_DEPTH", "signature": "#define CAS_MAX_DEPTH"}]}, {"id": "example/c/textutil-py-c/cas.h", "kind": "module", "label": "cas.h", "language": "h", "sha256": "16d5ef0cf929d7ea", "symbol_count": 40, "symbols": [{"kind": "struct", "line": 88, "name": "CasValue"}, {"doc": "port may return pointers into static buffers, into the arena of another function or into freshly allocated memory.  #ifndef CAS_H #define CAS_H #include <stddef.h> #include <stdlib.h> #ifdef __cplusplus extern \"C\" { #endif /* ---- the context of one harness process ----", "kind": "type_alias", "line": 29, "name": "CasCtx", "signature": "typedef struct CasCtx CasCtx;"}, {"kind": "type_alias", "line": 86, "name": "CasValue", "signature": "typedef struct CasValue CasValue;"}, {"kind": "function", "line": 32, "name": "cas_ctx_new", "signature": "CasCtx *cas_ctx_new(void *user);"}, {"kind": "function", "line": 33, "name": "cas_ctx_user", "signature": "void *cas_ctx_user(CasCtx *ctx);"}, {"doc": "Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line.", "kind": "function", "line": 36, "name": "cas_call", "signature": "int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));"}, {"kind": "function", "line": 40, "name": "cas_argc", "signature": "size_t cas_argc(CasCtx *ctx);"}, {"doc": "Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called.", "kind": "function", "line": 42, "name": "cas_fn", "signature": "const char *cas_fn(CasCtx *ctx);"}, {"doc": "Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called. const char *cas_fn(CasCtx *ctx); /* The i-th argument as a JSON value (NULL when it is missing or `undefined`).", "kind": "function", "line": 44, "name": "cas_arg", "signature": "const char *cas_arg(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 45, "name": "cas_arg_is_undefined", "signature": "int cas_arg_is_undefined(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 46, "name": "cas_str", "signature": "const char *cas_str(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 47, "name": "cas_int", "signature": "int cas_int(CasCtx *ctx, size_t i, long long *out);"}, {"kind": "function", "line": 48, "name": "cas_double", "signature": "int cas_double(CasCtx *ctx, size_t i, double *out);"}, {"kind": "function", "line": 49, "name": "cas_bool", "signature": "int cas_bool(CasCtx *ctx, size_t i, int *out);"}, {"doc": "Array arguments: the recorded JSON array converted to a C array in the * call's arena; *len holds its length. NULL when the argument is missing.", "kind": "function", "line": 52, "name": "cas_array_len", "signature": "size_t cas_array_len(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 53, "name": "cas_str_array", "signature": "const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);"}, {"kind": "function", "line": 54, "name": "cas_int_array", "signature": "long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);"}, {"kind": "function", "line": 55, "name": "cas_double_array", "signature": "double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);"}, {"doc": "Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer.", "kind": "function", "line": 61, "name": "cas_take", "signature": "const char *cas_take(CasCtx *ctx, const void *text, size_t len);"}, {"doc": "Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON.", "kind": "function", "line": 63, "name": "cas_return", "signature": "void cas_return(CasCtx *ctx, const char *json);"}, {"kind": "function", "line": 64, "name": "cas_return_str", "signature": "void cas_return_str(CasCtx *ctx, const char *text);"}, {"kind": "function", "line": 65, "name": "cas_return_int", "signature": "void cas_return_int(CasCtx *ctx, long long value);"}, {"kind": "function", "line": 66, "name": "cas_return_double", "signature": "void cas_return_double(CasCtx *ctx, double value);"}, {"kind": "function", "line": 67, "name": "cas_return_bool", "signature": "void cas_return_bool(CasCtx *ctx, int value);"}, {"kind": "function", "line": 68, "name": "cas_return_null", "signature": "void cas_return_null(CasCtx *ctx);"}, {"doc": "Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. \"ValueError\").", "kind": "function", "line": 70, "name": "cas_throw", "signature": "void cas_throw(CasCtx *ctx, const char *type, const char *message);"}, {"kind": "function", "line": 71, "name": "cas_panic", "signature": "void cas_panic(CasCtx *ctx, const char *message);"}, {"doc": "/* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. \"ValueError\"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call.", "kind": "function", "line": 76, "name": "cas_alloc", "signature": "void *cas_alloc(CasCtx *ctx, size_t n);"}, {"doc": "void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. \"ValueError\"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call. void *cas_alloc(CasCtx *ctx, size_t n); /* Duplicates text into the arena of the current call.", "kind": "function", "line": 78, "name": "cas_dup", "signature": "char *cas_dup(CasCtx *ctx, const char *text);"}, {"kind": "function", "line": 79, "name": "cas_dupn", "signature": "char *cas_dupn(CasCtx *ctx, const char *text, size_t len);"}, {"kind": "function", "line": 80, "name": "cas_nan", "signature": "double cas_nan(void);"}, {"kind": "function", "line": 81, "name": "cas_infinity", "signature": "double cas_infinity(void);"}, {"doc": "struct CasValue { CasKind kind; int boolean; double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err.", "kind": "function", "line": 102, "name": "cas_json_parse", "signature": "CasValue *cas_json_parse(const char *text, size_t len, const char **err);"}, {"kind": "function", "line": 103, "name": "cas_json_free", "signature": "void cas_json_free(CasValue *value);"}, {"doc": "double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object).", "kind": "function", "line": 105, "name": "cas_json_get", "signature": "const CasValue *cas_json_get(const CasValue *object, const char *key);"}, {"doc": "char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()).", "kind": "function", "line": 107, "name": "cas_json_write", "signature": "char *cas_json_write(const CasValue *value, size_t *len);"}, {"kind": "function", "line": 108, "name": "cas_json_write_to", "signature": "void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);"}, {"doc": "char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()). char *cas_json_write(const CasValue *value, size_t *len); void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user); /* Appends a JSON-escaped string to the sink.", "kind": "function", "line": 111, "name": "cas_json_write_string", "signature": "void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);"}, {"doc": "ifdef __cplusplus", "kind": "variable", "line": 25, "name": "CasCtx", "signature": "extern \"C\" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;"}, {"kind": "macro", "line": 19, "name": "CAS_H", "signature": "#define CAS_H"}]}, {"doc": "harness.c - generated by canything bridge. Replays recorded calls", "id": "example/c/textutil-py-c/harness.c", "kind": "module", "label": "harness.c", "language": "c", "sha256": "55a463047e0c8c64", "symbol_count": 2, "symbols": [{"kind": "function", "line": 8, "name": "dispatch", "signature": "static int dispatch(CasCtx *ctx)"}, {"kind": "function", "line": 31, "name": "main", "signature": "int main(void)"}]}, {"doc": "port.c - a reference port of example/textutil.py.", "id": "example/c/textutil-py-c/port.c", "kind": "module", "label": "port.c", "language": "c", "sha256": "ebaae08fc449e3a1", "symbol_count": 5, "symbols": [{"kind": "function", "line": 6, "name": "has_at", "signature": "int has_at(CasCtx *ctx, const char *text)"}, {"kind": "function", "line": 11, "name": "clamp", "signature": "long long clamp(CasCtx *ctx, long long value, long long low, long long high)"}, {"doc": "int has_at(CasCtx *ctx, const char *text) { (void)ctx; return text && strchr(text, '@') != NULL; } long long clamp(CasCtx *ctx, long long value, long long low, long long high) { (void)ctx; if (value < low) return low; if (value > high) return high; return value; } /* One UTF-8 code point at p, its bytes in *len.", "kind": "function", "line": 19, "name": "decode", "signature": "static unsigned decode(const unsigned char *p, size_t *len)"}, {"doc": "} /* One UTF-8 code point at p, its bytes in *len. static unsigned decode(const unsigned char *p, size_t *len) { unsigned cp; if (p[0] < 0x80) { *len = 1; return p[0]; } if ((p[0] & 0xE0) == 0xC0) { *len = 2; cp = p[0] & 0x1F; } else if ((p[0] & 0xF0) == 0xE0) { *len = 3; cp = p[0] & 0x0F; } else { *len = 4; cp = p[0] & 0x07; } for (size_t i = 1; i < *len; i++) cp = (cp << 6) | (p[i] & 0x3F); return cp; } /* Python's str.split() splits on Unicode whitespace", "kind": "function", "line": 30, "name": "is_space", "signature": "static int is_space(unsigned cp)"}, {"kind": "function", "line": 42, "name": "initials", "signature": "const char *initials(CasCtx *ctx, const char *name)"}]}, {"doc": "port.h - generated by canything bridge. The port's own declarations.", "id": "example/c/textutil-py-c/port.h", "kind": "module", "label": "port.h", "language": "h", "sha256": "d0c110e98c8ab29b", "symbol_count": 4, "symbols": [{"doc": "/* port.h - generated by canything bridge. The port's own declarations. #ifndef PORT_H #define PORT_H #include \"cas.h\" /* True when text contains an @.", "kind": "function", "line": 8, "name": "has_at", "signature": "int has_at(CasCtx *ctx, const char * text);"}, {"doc": "/* port.h - generated by canything bridge. The port's own declarations. #ifndef PORT_H #define PORT_H #include \"cas.h\" /* True when text contains an @. int has_at(CasCtx *ctx, const char * text); /* value kept between low and high.", "kind": "function", "line": 10, "name": "clamp", "signature": "long long clamp(CasCtx *ctx, long long value, long long low, long long high);"}, {"doc": "/* port.h - generated by canything bridge. The port's own declarations. #ifndef PORT_H #define PORT_H #include \"cas.h\" /* True when text contains an @. int has_at(CasCtx *ctx, const char * text); /* value kept between low and high. long long clamp(CasCtx *ctx, long long value, long long low, long long high); /* The first character of each word: \"ada lovelace\" -> \"al\".", "kind": "function", "line": 12, "name": "initials", "signature": "const char * initials(CasCtx *ctx, const char * name);"}, {"kind": "macro", "line": 3, "name": "PORT_H", "signature": "#define PORT_H"}]}, {"doc": "A small original to port to C, used by the README walkthrough.", "id": "example/textutil.py", "kind": "module", "label": "textutil.py", "language": "py", "sha256": "b1985d59fe527985", "symbol_count": 3, "symbols": [{"doc": "True when text contains an @.", "kind": "function", "line": 4, "name": "has_at", "signature": "def has_at(text)"}, {"doc": "value kept between low and high.", "kind": "function", "line": 9, "name": "clamp", "signature": "def clamp(value, low, high)"}, {"doc": "The first character of each word: \"ada lovelace\" -> \"al\".", "kind": "function", "line": 18, "name": "initials", "signature": "def initials(name)"}]}, {"id": "install.sh", "kind": "module", "label": "install.sh", "language": "sh", "sha256": "c907d80fd6734993", "symbol_count": 0, "symbols": []}, {"doc": "canything: port anything to C, one verified piece at a time.", "id": "src/canything/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "579ae133f55c0d0b", "symbol_count": 0, "symbols": []}, {"doc": "A bridge: a C crate that loads the original's exports and holds the port.  ``bridge`` writes ``<root>/c/<unit>-c/`` with:  - ``canything.json``: the manifest (source root, unit, exports, C signatures) - ``port.h`` / ``port.c``: the declarations and stubs to port - ``harness.c``: the driver - reads each recorded call, converts its arguments, dispatches on the function name and prints the answer - ``cas.h`` / ``cas.c``: the C runtime (JSON, markers, the call loop) - ``Makefile``: builds ``build/harness``", "id": "src/canything/bridge.py", "kind": "module", "label": "bridge.py", "language": "py", "sha256": "a4db45b20c6b7497", "symbol_count": 19, "symbols": [{"kind": "class", "line": 28, "name": "Manifest", "signature": "class Manifest"}, {"kind": "function", "line": 76, "name": "runtime_dir", "signature": "def runtime_dir()"}, {"kind": "function", "line": 80, "name": "make_crate", "signature": "def make_crate(root, unit, out, name)"}, {"kind": "function", "line": 104, "name": "_sanitize", "signature": "def _sanitize(text)"}, {"kind": "function", "line": 114, "name": "c_ident", "signature": "def c_ident(name)"}, {"kind": "function", "line": 124, "name": "_param_list", "signature": "def _param_list(export)"}, {"kind": "function", "line": 131, "name": "render_header", "signature": "def render_header(manifest)"}, {"kind": "function", "line": 150, "name": "_stub_body", "signature": "def _stub_body(export)"}, {"kind": "function", "line": 163, "name": "_default_value", "signature": "def _default_value(c_type, origin)"}, {"kind": "function", "line": 175, "name": "render_port_stubs", "signature": "def render_port_stubs(manifest)"}, {"doc": "A C declaration and the expression that fills it from argument `index`.\n\n`array_len` names the length variable of the array before this argument:\na length parameter takes it from the array, so the two always agree.", "kind": "function", "line": 194, "name": "_conv_arg", "signature": "def _conv_arg(ctx, index, param, array_len)"}, {"doc": "When parameter `index` is a length paired with the array before it,\nthe C expression for that array's length.", "kind": "function", "line": 242, "name": "_length_var", "signature": "def _length_var(params, index)"}, {"kind": "function", "line": 256, "name": "_answer", "signature": "def _answer(ctx, export)"}, {"kind": "function", "line": 274, "name": "_declare_result", "signature": "def _declare_result(export)"}, {"kind": "function", "line": 281, "name": "render_harness", "signature": "def render_harness(manifest)"}, {"kind": "function", "line": 338, "name": "render_makefile", "signature": "def render_makefile(crate_name)"}, {"kind": "method", "line": 40, "name": "load", "signature": "def load(cls, crate_dir)"}, {"kind": "method", "line": 51, "name": "save", "signature": "def save(self, crate_dir)"}, {"kind": "method", "line": 72, "name": "export_names", "signature": "def export_names(self)"}]}, {"doc": "A faithful value for a recording: JSON plus the markers it cannot hold.  Python's ``json`` loses things a recording must keep: ``-0.0`` prints as ``-0.0`` but round-trips as ``0``, ``NaN`` is not JSON, and an ``int`` is unbounded. ``loads`` reads a case line with its numbers kept exactly as written, and ``dumps`` writes it back byte for byte.", "id": "src/canything/casvals.py", "kind": "module", "label": "casvals.py", "language": "py", "sha256": "2acd8c184f4a02ff", "symbol_count": 11, "symbols": [{"doc": "A JSON number kept as written (``1e400``, ``-0``, ``12345678901234567890``).", "kind": "class", "line": 20, "name": "RawNumber", "signature": "class RawNumber"}, {"doc": "An object that remembers its keys' order (dict already does) and whether\nit looked like a marker (a one-key object whose key starts with ``$``).", "kind": "class", "line": 47, "name": "JsonObject", "signature": "class JsonObject(dict)"}, {"kind": "function", "line": 52, "name": "loads", "signature": "def loads(text)"}, {"kind": "function", "line": 57, "name": "dumps", "signature": "def dumps(value)"}, {"kind": "function", "line": 61, "name": "_write", "signature": "def _write(value)"}, {"kind": "function", "line": 84, "name": "_float", "signature": "def _float(value)"}, {"doc": "The value as ordinary Python (RawNumber becomes int or float).", "kind": "function", "line": 95, "name": "plain", "signature": "def plain(value)"}, {"kind": "method", "line": 25, "name": "__init__", "signature": "def __init__(self, text)"}, {"kind": "method", "line": 29, "name": "value", "signature": "def value(self)"}, {"kind": "method", "line": 38, "name": "__eq__", "signature": "def __eq__(self, other)"}, {"kind": "method", "line": 43, "name": "__repr__", "signature": "def __repr__(self)"}]}, {"doc": "The command line: the same steps as rust-anything, aimed at C.  canything analyze <repo>             plan: units, exports, C signatures canything bridge <repo> <unit>       scaffold the C crate and the harness canything record <crate>            run the original, save cases.jsonl canything build <crate>             compile the harness canything diff <crate>              replay the cases against the port canything gate <crate>              every check before the port counts as done canything fuzz <crate>              fresh inputs, original against port canything bench <crate>             time the port on the recorded cases canything cases <crate>             what the recording holds canything selftest                  check the checking", "id": "src/canything/cli.py", "kind": "module", "label": "cli.py", "language": "py", "sha256": "de2d8456c2904d60", "symbol_count": 16, "symbols": [{"kind": "function", "line": 28, "name": "main", "signature": "def main(argv)"}, {"kind": "function", "line": 42, "name": "_parser", "signature": "def _parser()"}, {"kind": "function", "line": 132, "name": "_crate_dir", "signature": "def _crate_dir(arg)"}, {"kind": "function", "line": 140, "name": "_root", "signature": "def _root(arg)"}, {"kind": "function", "line": 147, "name": "_analyze", "signature": "def _analyze(args)"}, {"kind": "function", "line": 157, "name": "_analyze_markdown", "signature": "def _analyze_markdown(analysis)"}, {"kind": "function", "line": 188, "name": "_analyze_json", "signature": "def _analyze_json(analysis)"}, {"kind": "function", "line": 207, "name": "_bridge", "signature": "def _bridge(args)"}, {"kind": "function", "line": 221, "name": "_record", "signature": "def _record(args)"}, {"kind": "function", "line": 235, "name": "_build", "signature": "def _build(args)"}, {"kind": "function", "line": 242, "name": "_diff", "signature": "def _diff(args)"}, {"kind": "function", "line": 254, "name": "_gate", "signature": "def _gate(args)"}, {"kind": "function", "line": 262, "name": "_fuzz", "signature": "def _fuzz(args)"}, {"kind": "function", "line": 299, "name": "_bench", "signature": "def _bench(args)"}, {"kind": "function", "line": 306, "name": "_cases", "signature": "def _cases(args)"}, {"kind": "function", "line": 332, "name": "_stats", "signature": "def _stats(rows)"}]}, {"doc": "Encoding values into a recording and back.  Shared by the recorder (in this process) and the worker (a subprocess that runs the original, so a crash or a runaway allocation stays contained).", "id": "src/canything/codec.py", "kind": "module", "label": "codec.py", "language": "py", "sha256": "b3100b1dcdfa81a6", "symbol_count": 3, "symbols": [{"doc": "A Python value as a recording holds it.", "kind": "function", "line": 16, "name": "encode", "signature": "def encode(value)"}, {"doc": "A recorded argument back to the Python value a call receives.", "kind": "function", "line": 44, "name": "decode", "signature": "def decode(value)"}, {"kind": "function", "line": 70, "name": "call_line", "signature": "def call_line(case)"}]}, {"doc": "Comparing a recorded answer with what the port answered.  The recording is the spec: a port passes a case when its answer means the same thing. Error classes must match (error text too under ``--messages``, and always for C and Go originals, whose errors have no class), object keys keep their order unless ``--ignore-key-order``, and floats match within ``--float-tolerance``. Every mismatch is located by its JSON path, and mismatches are grouped by likely cause so 40 failing cases from one bug read as one line.", "id": "src/canything/compare.py", "kind": "module", "label": "compare.py", "language": "py", "sha256": "1265133cdd7fd664", "symbol_count": 18, "symbols": [{"kind": "class", "line": 27, "name": "CompareOptions", "signature": "class CompareOptions"}, {"kind": "class", "line": 35, "name": "Diff", "signature": "class Diff"}, {"kind": "function", "line": 46, "name": "show", "signature": "def show(value, limit)"}, {"kind": "function", "line": 53, "name": "_number", "signature": "def _number(value)"}, {"kind": "function", "line": 61, "name": "_same_number", "signature": "def _same_number(a, b, tolerance)"}, {"kind": "function", "line": 77, "name": "_is_undefined", "signature": "def _is_undefined(value)"}, {"kind": "function", "line": 81, "name": "compare_values", "signature": "def compare_values(expected, actual, path, diffs, opts)"}, {"kind": "function", "line": 194, "name": "_quote", "signature": "def _quote(text)"}, {"kind": "function", "line": 198, "name": "_key", "signature": "def _key(path, key)"}, {"kind": "function", "line": 203, "name": "_string_cause", "signature": "def _string_cause(expected, actual)"}, {"doc": "Compares one recorded case's answer (``ok`` or ``error``) with the port's.", "kind": "function", "line": 215, "name": "compare_call", "signature": "def compare_call(expected, actual, opts)"}, {"kind": "class", "line": 254, "name": "Group", "signature": "class Group"}, {"doc": "A stable id for the likely cause of a difference, so cases from one bug\nshare a group: the cause, and where it happened with list indexes folded.", "kind": "function", "line": 270, "name": "group_id", "signature": "def group_id(diff)"}, {"kind": "function", "line": 287, "name": "group", "signature": "def group(diffs)"}, {"kind": "function", "line": 300, "name": "same", "signature": "def same(expected, actual, opts)"}, {"doc": "The identity of a recorded call: function, class and arguments.", "kind": "function", "line": 306, "name": "record_key", "signature": "def record_key(case)"}, {"kind": "function", "line": 312, "name": "plain_answer", "signature": "def plain_answer(case)"}, {"kind": "method", "line": 42, "name": "line", "signature": "def line(self)"}]}, {"doc": "The C worker: runs one original C call in a subprocess and prints its answer.  `record` compiles the C original into a shared library and starts this worker with the crate's manifest. Calls arrive on stdin as the Python worker's do; pointer arguments are recorded JSON arrays, converted to C arrays, and a parameter named after its length (`n`, `len`, `count`, `size`) is paired with the array before it. A call that segfaults the original ends this process, and the parent drops that input instead of the whole recording.", "id": "src/canything/cworker.py", "kind": "module", "label": "cworker.py", "language": "py", "sha256": "fb5cfe20a1518ec3", "symbol_count": 5, "symbols": [{"kind": "function", "line": 22, "name": "main", "signature": "def main(argv)"}, {"doc": "The same pairing the harness does: a pointer argument is a list, and a\nlength parameter is the length of the array before it.", "kind": "function", "line": 69, "name": "_pair", "signature": "def _pair(args, params)"}, {"doc": "A recorded argument as the C value the original's signature wants.\n\n`kept` holds the converted values of this call, so a length parameter can\nbe taken from the array before it.", "kind": "function", "line": 91, "name": "_to_c", "signature": "def _to_c(ctypes, c_type, value, kept)"}, {"kind": "function", "line": 127, "name": "_element", "signature": "def _element(ctypes, base, value)"}, {"doc": "Bytes as the C harness prints them: valid UTF-8 kept, one U+FFFD per\nbyte that is not part of a valid sequence.", "kind": "function", "line": 142, "name": "decode_c_string", "signature": "def decode_c_string(data)"}]}, {"doc": "`gate`: the checks a port must clear before it counts as done.  gate runs, in order: the build (with warnings counted), the diff (every recorded case matches, no known difference added since the last pass), the recording (not stale: the original did not change since record; not altered: every case still as recorded), held-out inputs (fresh calls from a new seed and recorded calls with one argument changed), the source checks (stubs left, `unsafe` audits in C: unchecked casts of recorded strings), and the size check. It prints each check with pass or fail and exits non-zero when any fails.", "id": "src/canything/gate.py", "kind": "module", "label": "gate.py", "language": "py", "sha256": "0c7b6b03325476e7", "symbol_count": 13, "symbols": [{"kind": "class", "line": 30, "name": "Check", "signature": "class Check"}, {"kind": "function", "line": 44, "name": "gate", "signature": "def gate(manifest, crate_dir, held_out, accept_known)"}, {"kind": "function", "line": 92, "name": "_settings", "signature": "def _settings(crate_dir)"}, {"kind": "function", "line": 102, "name": "_check_recording", "signature": "def _check_recording(manifest, crate_dir)"}, {"kind": "function", "line": 131, "name": "_held_out", "signature": "def _held_out(manifest, crate_dir, count, check, settings)"}, {"kind": "function", "line": 192, "name": "_plain", "signature": "def _plain(value)"}, {"kind": "function", "line": 204, "name": "_check_source", "signature": "def _check_source(crate_dir, check, accept_known, result)"}, {"kind": "function", "line": 230, "name": "_check_size", "signature": "def _check_size(manifest, crate_dir, check, settings)"}, {"kind": "function", "line": 247, "name": "_finish", "signature": "def _finish(checks, crate_dir)"}, {"kind": "function", "line": 265, "name": "_now", "signature": "def _now()"}, {"kind": "method", "line": 31, "name": "__init__", "signature": "def __init__(self, name)"}, {"kind": "method", "line": 36, "name": "fail", "signature": "def fail(self, note)"}, {"kind": "method", "line": 40, "name": "note", "signature": "def note(self, text)"}]}, {"doc": "Choosing inputs: the edge cases and traps a recording runs each function on.  The seed comes from the function's name, so recording again draws the same calls. Each parameter is filled from its declared type: strings get the empty string, case variants, separators, unicode, emoji and a BOM; numbers get the edges of doubles and integers; structured values get small objects, lists and a wrong-shaped value now and then so error paths are recorded too.", "id": "src/canything/generate.py", "kind": "module", "label": "generate.py", "language": "py", "sha256": "f8fd6ad6ab278a87", "symbol_count": 13, "symbols": [{"doc": "A parameter as the generator reads it: a name and its source type.", "kind": "class", "line": 56, "name": "Param", "signature": "class Param"}, {"doc": "Splits a union type at its top-level ``|`` or ``,``.", "kind": "function", "line": 69, "name": "split_type", "signature": "def split_type(text)"}, {"kind": "function", "line": 90, "name": "base_of", "signature": "def base_of(text)"}, {"kind": "function", "line": 99, "name": "kind_of", "signature": "def kind_of(text)"}, {"doc": "One value of the declared type.", "kind": "function", "line": 137, "name": "generate", "signature": "def generate(param_type, rng, traps)"}, {"kind": "function", "line": 175, "name": "wrong_shape", "signature": "def wrong_shape(rng)"}, {"doc": "`count` calls for one function: generated calls, then traps.", "kind": "function", "line": 179, "name": "cases_for", "signature": "def cases_for(name, params, count, seed_extra)"}, {"doc": "A length parameter (`n`, `len`, `count`) takes the length of the array\nbefore it, so a pointer and its length agree; a pointer gets a list.", "kind": "function", "line": 208, "name": "pair_lengths", "signature": "def pair_lengths(args, params)"}, {"kind": "function", "line": 227, "name": "traps_for", "signature": "def traps_for(param_type)"}, {"kind": "function", "line": 231, "name": "traps_of", "signature": "def traps_of(param_type)"}, {"doc": "A recorded call with one argument changed (for gate's held-out step).", "kind": "function", "line": 242, "name": "perturb", "signature": "def perturb(args, rng)"}, {"kind": "method", "line": 59, "name": "__init__", "signature": "def __init__(self, name, ts_type)"}, {"kind": "method", "line": 64, "name": "from_manifest", "signature": "def from_manifest(cls, param)"}]}, {"doc": "Building and replaying the harness: `build`, `diff`, `bench`.  The crate's harness is compiled with `make` (the Makefile is generated by `bridge`), then every recorded case is written to its stdin as one JSON line and its answer read back. A port that crashes the harness on a case is restarted for the next one, and the case is answered as a panic.", "id": "src/canything/harness.py", "kind": "module", "label": "harness.py", "language": "py", "sha256": "b7a97224c359bc0e", "symbol_count": 20, "symbols": [{"kind": "function", "line": 25, "name": "build", "signature": "def build(crate_dir, quiet)"}, {"kind": "class", "line": 43, "name": "Replayer", "signature": "class Replayer"}, {"kind": "function", "line": 129, "name": "replay", "signature": "def replay(crate_dir, cases)"}, {"kind": "function", "line": 145, "name": "diff", "signature": "def diff(manifest, crate_dir, ignore_key_order, messages, float_tolerance, all_mismatches, group, show)"}, {"kind": "function", "line": 193, "name": "_diff_json", "signature": "def _diff_json(d)"}, {"doc": "JSON for a report that may hold recorded values (RawNumber).", "kind": "function", "line": 198, "name": "_json", "signature": "def _json(value)"}, {"kind": "function", "line": 214, "name": "_group_entries", "signature": "def _group_entries(mismatches)"}, {"kind": "function", "line": 232, "name": "_print_diff", "signature": "def _print_diff(result, mismatches, all_mismatches, group, show)"}, {"kind": "function", "line": 266, "name": "known_failures", "signature": "def known_failures(crate_dir)"}, {"doc": "Times the recorded cases on the original and on the port (through the\nharness, so the crossing is included).", "kind": "function", "line": 285, "name": "bench", "signature": "def bench(manifest, crate_dir, min_ms)"}, {"kind": "function", "line": 322, "name": "_replay_all", "signature": "def _replay_all(crate_dir, calls)"}, {"doc": "Milliseconds per call, over enough rounds to reach min_ms.", "kind": "function", "line": 331, "name": "_time_calls", "signature": "def _time_calls(run, min_ms)"}, {"kind": "method", "line": 44, "name": "__init__", "signature": "def __init__(self, binary, cwd, timeout)"}, {"doc": "Caps the harness's memory so a runaway port fails instead of\nswapping the machine out.", "kind": "method", "line": 52, "name": "_limit", "signature": "def _limit(self)"}, {"kind": "method", "line": 69, "name": "start", "signature": "def start(self)"}, {"doc": "The harness's next answer, or \"\" when it died or took too long.", "kind": "method", "line": 75, "name": "_read_line", "signature": "def _read_line(self)"}, {"doc": "The port's answer for one recorded call.", "kind": "method", "line": 86, "name": "replays", "signature": "def replays(self, case)"}, {"kind": "method", "line": 116, "name": "close", "signature": "def close(self)"}, {"kind": "function", "line": 202, "name": "plain", "signature": "def plain(v)"}, {"kind": "function", "line": 61, "name": "apply", "signature": "def apply()"}]}, {"doc": "What a repo holds and what to port first: units, exports, C signatures.  Reads a repository without running it or changing it. For each source file it finds the exported functions and classes, maps each parameter's type to the C type the port will take, and ranks the units by how much of the code depends on them. Python is read with ``ast``, C with a small declaration scanner, and Go and TypeScript/JavaScript with line-level heuristics.", "id": "src/canything/manifest.py", "kind": "module", "label": "manifest.py", "language": "py", "sha256": "c9f0100d981b288e", "symbol_count": 26, "symbols": [{"kind": "class", "line": 36, "name": "Param", "signature": "class Param"}, {"kind": "class", "line": 47, "name": "Export", "signature": "class Export"}, {"kind": "class", "line": 68, "name": "Unit", "signature": "class Unit"}, {"kind": "class", "line": 82, "name": "Analysis", "signature": "class Analysis"}, {"doc": "Skips hidden, vendored and generated folders (crates with a manifest).", "kind": "function", "line": 99, "name": "_prune", "signature": "def _prune(dirpath, dirnames)"}, {"kind": "function", "line": 111, "name": "detect_language", "signature": "def detect_language(root)"}, {"kind": "function", "line": 125, "name": "analyze", "signature": "def analyze(root, language)"}, {"kind": "function", "line": 155, "name": "_read", "signature": "def _read(path)"}, {"doc": "The C type a port parameter takes for a source-language type.", "kind": "function", "line": 186, "name": "c_type_for", "signature": "def c_type_for(ts_type)"}, {"kind": "function", "line": 219, "name": "is_native_c_type", "signature": "def is_native_c_type(c_type)"}, {"kind": "function", "line": 232, "name": "_annotation", "signature": "def _annotation(node)"}, {"kind": "function", "line": 255, "name": "_py_params", "signature": "def _py_params(fn)"}, {"kind": "function", "line": 276, "name": "_is_public", "signature": "def _is_public(name)"}, {"kind": "function", "line": 280, "name": "_python_unit", "signature": "def _python_unit(rel, text)"}, {"kind": "function", "line": 332, "name": "_strip_c_comments", "signature": "def _strip_c_comments(text)"}, {"kind": "function", "line": 337, "name": "_c_params", "signature": "def _c_params(text)"}, {"doc": "A C type as written: `const int*` -> `const int *`.", "kind": "function", "line": 364, "name": "_canonical_c", "signature": "def _canonical_c(text)"}, {"doc": "The type a pointer points at, normalized (`const int *` -> `int`),\nor None when the type is not a pointer.", "kind": "function", "line": 373, "name": "pointee_of", "signature": "def pointee_of(c_type)"}, {"kind": "function", "line": 383, "name": "_c_unit", "signature": "def _c_unit(rel, text)"}, {"kind": "function", "line": 414, "name": "_go_unit", "signature": "def _go_unit(rel, text)"}, {"kind": "function", "line": 454, "name": "_ts_params", "signature": "def _ts_params(text)"}, {"kind": "function", "line": 482, "name": "_ts_unit", "signature": "def _ts_unit(rel, text)"}, {"kind": "method", "line": 42, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 56, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 77, "name": "score", "signature": "def score(self)"}, {"kind": "method", "line": 88, "name": "unit_by_id", "signature": "def unit_by_id(self, unit_id)"}]}, {"doc": "Recording what the original does.  `record` loads the unit's original module (or compiles its C), calls every exported function on generated edge cases and on `--inputs` calls, and saves each answer as one line of `cases.jsonl`:  {\"fn\": \"slugify\", \"args\": [\"A b\"], \"ok\": \"a-b\"}  A call that threw is saved with its error class and message. `--from-tests` also records the calls the original's own test suite makes, `--again` repeats the last run with the same flags.", "id": "src/canything/record.py", "kind": "module", "label": "record.py", "language": "py", "sha256": "ad09e7e7882f4eeb", "symbol_count": 28, "symbols": [{"doc": "Calls the original's functions and encodes their answers.", "kind": "class", "line": 32, "name": "Recorder", "signature": "class Recorder"}, {"doc": "The original, running in a subprocess so a crash stays contained.", "kind": "class", "line": 113, "name": "_Worker", "signature": "class _Worker"}, {"kind": "function", "line": 171, "name": "_package_root", "signature": "def _package_root()"}, {"kind": "function", "line": 175, "name": "_import_file", "signature": "def _import_file(path)"}, {"doc": "Builds the C original as a shared library (once) and loads it.", "kind": "function", "line": 192, "name": "_load_c_library", "signature": "def _load_c_library(manifest, crate_dir)"}, {"doc": "The C original loaded into this process with ctypes.", "kind": "class", "line": 216, "name": "_CInProcess", "signature": "class _CInProcess"}, {"kind": "function", "line": 248, "name": "_ctype_of", "signature": "def _ctype_of(ctypes, c_type)"}, {"kind": "function", "line": 277, "name": "record", "signature": "def record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)"}, {"kind": "function", "line": 343, "name": "_unrecordable", "signature": "def _unrecordable(case)"}, {"doc": "Records the calls the original's own tests make to the unit's functions.\n\nRuns the test command in this process (so the calls can be seen) with a\nprofile hook that saves every call into a function defined in the unit.", "kind": "function", "line": 353, "name": "_from_tests", "signature": "def _from_tests(manifest, command)"}, {"kind": "function", "line": 416, "name": "_write_cases", "signature": "def _write_cases(crate_dir, rows)"}, {"kind": "function", "line": 425, "name": "_saved_invocation", "signature": "def _saved_invocation(crate_dir)"}, {"kind": "function", "line": 435, "name": "_runtime_identity", "signature": "def _runtime_identity(manifest)"}, {"kind": "function", "line": 445, "name": "_now", "signature": "def _now()"}, {"kind": "function", "line": 451, "name": "read_cases", "signature": "def read_cases(crate_dir)"}, {"kind": "method", "line": 35, "name": "__init__", "signature": "def __init__(self, manifest, crate_dir)"}, {"kind": "method", "line": 44, "name": "load", "signature": "def load(self)"}, {"doc": "Loads the original into this process, for timing: no memory or CPU\nlimits, and a crash takes the caller down with it.", "kind": "method", "line": 55, "name": "load_in_process", "signature": "def load_in_process(self)"}, {"kind": "method", "line": 66, "name": "close", "signature": "def close(self)"}, {"kind": "method", "line": 72, "name": "call", "signature": "def call(self, name, args, kwargs)"}, {"kind": "method", "line": 116, "name": "__init__", "signature": "def __init__(self, path, crate)"}, {"kind": "method", "line": 121, "name": "start", "signature": "def start(self)"}, {"doc": "The answer to one call, or None when the worker died on it.", "kind": "method", "line": 134, "name": "call", "signature": "def call(self, case)"}, {"kind": "method", "line": 157, "name": "close", "signature": "def close(self)"}, {"kind": "method", "line": 219, "name": "__init__", "signature": "def __init__(self, manifest, crate_dir)"}, {"kind": "method", "line": 225, "name": "load", "signature": "def load(self)"}, {"kind": "method", "line": 231, "name": "call", "signature": "def call(self, name, args)"}, {"kind": "function", "line": 370, "name": "profile", "signature": "def profile(frame, event, arg)"}]}, {"id": "src/canything/runtime/cas.c", "kind": "module", "label": "cas.c", "language": "c", "sha256": "8acf461087058cbf", "symbol_count": 68, "symbols": [{"kind": "struct", "line": 86, "name": "ArenaEntry"}, {"kind": "struct", "line": 92, "name": "CasCtx"}, {"kind": "struct", "line": 17, "name": "Buf"}, {"kind": "struct", "line": 180, "name": "Parser"}, {"kind": "function", "line": 23, "name": "buf_init", "signature": "static void buf_init(Buf *b)"}, {"kind": "function", "line": 29, "name": "buf_free", "signature": "static void buf_free(Buf *b)"}, {"kind": "function", "line": 34, "name": "buf_grow", "signature": "static int buf_grow(Buf *b, size_t extra)"}, {"kind": "function", "line": 46, "name": "buf_putn", "signature": "static int buf_putn(Buf *b, const char *s, size_t n)"}, {"kind": "function", "line": 54, "name": "buf_puts", "signature": "static int buf_puts(Buf *b, const char *s)"}, {"kind": "function", "line": 56, "name": "buf_putc", "signature": "static int buf_putc(Buf *b, char c)"}, {"kind": "function", "line": 58, "name": "buf_printf", "signature": "static int buf_printf(Buf *b, const char *fmt, ...)"}, {"kind": "function", "line": 105, "name": "arena_free", "signature": "static void arena_free(CasCtx *ctx)"}, {"doc": "}; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next = e->next; free(e->ptr); free(e); e = next; } ctx->arena = NULL; } /* Names the first allocation whose guard was overwritten, or NULL.", "kind": "function", "line": 117, "name": "arena_check", "signature": "static const char *arena_check(CasCtx *ctx)"}, {"kind": "function", "line": 128, "name": "cas_ctx_new", "signature": "CasCtx *cas_ctx_new(void *user)"}, {"kind": "function", "line": 137, "name": "cas_ctx_user", "signature": "void *cas_ctx_user(CasCtx *ctx)"}, {"kind": "function", "line": 139, "name": "cas_alloc", "signature": "void *cas_alloc(CasCtx *ctx, size_t n)"}, {"kind": "function", "line": 155, "name": "cas_dupn", "signature": "char *cas_dupn(CasCtx *ctx, const char *text, size_t len)"}, {"kind": "function", "line": 163, "name": "cas_dup", "signature": "char *cas_dup(CasCtx *ctx, const char *text)"}, {"kind": "function", "line": 168, "name": "cas_take", "signature": "const char *cas_take(CasCtx *ctx, const void *text, size_t len)"}, {"kind": "function", "line": 186, "name": "skip_ws", "signature": "static void skip_ws(Parser *ps)"}, {"kind": "function", "line": 192, "name": "hex4", "signature": "static int hex4(Parser *ps, unsigned *out)"}, {"kind": "function", "line": 207, "name": "put_utf8", "signature": "static size_t put_utf8(char *dst, unsigned cp)"}, {"kind": "function", "line": 230, "name": "dup_n", "signature": "static char *dup_n(const char *s, size_t n)"}, {"kind": "function", "line": 238, "name": "parse_string_raw", "signature": "static char *parse_string_raw(Parser *ps, size_t *len_out)"}, {"kind": "function", "line": 316, "name": "value_new", "signature": "static CasValue *value_new(CasKind kind)"}, {"kind": "function", "line": 322, "name": "push_item", "signature": "static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)"}, {"kind": "function", "line": 341, "name": "parse_value", "signature": "static CasValue *parse_value(Parser *ps, int depth)"}, {"kind": "function", "line": 505, "name": "cas_json_parse", "signature": "CasValue *cas_json_parse(const char *text, size_t len, const char **err)"}, {"kind": "function", "line": 512, "name": "value_clear", "signature": "static void value_clear(CasValue *value)"}, {"kind": "function", "line": 528, "name": "cas_json_free", "signature": "void cas_json_free(CasValue *value)"}, {"kind": "function", "line": 534, "name": "cas_json_get", "signature": "const CasValue *cas_json_get(const CasValue *object, const char *key)"}, {"kind": "function", "line": 545, "name": "valid_utf8", "signature": "static int valid_utf8(const unsigned char *s, size_t len, size_t *step)"}, {"kind": "function", "line": 586, "name": "cas_json_write_string", "signature": "void cas_json_write_string(const char *text, size_t len,\n                           void (*sink)(..."}, {"kind": "function", "line": 628, "name": "buf_sink", "signature": "static void buf_sink(void *user, const char *data, size_t len)"}, {"kind": "function", "line": 632, "name": "write_number", "signature": "static void write_number(Buf *b, double d, const char *raw)"}, {"kind": "function", "line": 657, "name": "write_value", "signature": "static void write_value(Buf *b, const CasValue *v)"}, {"kind": "function", "line": 684, "name": "cas_json_write_to", "signature": "void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),\n       ..."}, {"kind": "function", "line": 693, "name": "cas_json_write", "signature": "char *cas_json_write(const CasValue *value, size_t *len)"}, {"kind": "function", "line": 706, "name": "read_line", "signature": "static int read_line(FILE *in, Buf *line)"}, {"kind": "function", "line": 719, "name": "arg_text", "signature": "static const char *arg_text(const CasValue *v)"}, {"kind": "function", "line": 723, "name": "cas_argc", "signature": "size_t cas_argc(CasCtx *ctx)"}, {"kind": "function", "line": 725, "name": "cas_fn", "signature": "const char *cas_fn(CasCtx *ctx)"}, {"kind": "function", "line": 727, "name": "cas_arg", "signature": "const char *cas_arg(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 732, "name": "cas_arg_is_undefined", "signature": "int cas_arg_is_undefined(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 740, "name": "cas_str", "signature": "const char *cas_str(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 754, "name": "cas_int", "signature": "int cas_int(CasCtx *ctx, size_t i, long long *out)"}, {"kind": "function", "line": 785, "name": "cas_double", "signature": "int cas_double(CasCtx *ctx, size_t i, double *out)"}, {"kind": "function", "line": 803, "name": "cas_bool", "signature": "int cas_bool(CasCtx *ctx, size_t i, int *out)"}, {"doc": "The items of argument i: the array itself, or the array inside a * {\"$set\": [...]} marker.", "kind": "function", "line": 829, "name": "array_items", "signature": "static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 842, "name": "cas_array_len", "signature": "size_t cas_array_len(CasCtx *ctx, size_t i)"}, {"kind": "function", "line": 848, "name": "cas_str_array", "signature": "const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 865, "name": "cas_int_array", "signature": "long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 881, "name": "cas_double_array", "signature": "double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)"}, {"kind": "function", "line": 896, "name": "cas_nan", "signature": "double cas_nan(void)"}, {"kind": "function", "line": 897, "name": "cas_infinity", "signature": "double cas_infinity(void)"}, {"kind": "function", "line": 899, "name": "answer_raw", "signature": "static void answer_raw(CasCtx *ctx, const char *json)"}, {"kind": "function", "line": 906, "name": "cas_return", "signature": "void cas_return(CasCtx *ctx, const char *json)"}, {"kind": "function", "line": 908, "name": "cas_return_str", "signature": "void cas_return_str(CasCtx *ctx, const char *text)"}, {"kind": "function", "line": 919, "name": "cas_return_int", "signature": "void cas_return_int(CasCtx *ctx, long long value)"}, {"kind": "function", "line": 926, "name": "cas_return_double", "signature": "void cas_return_double(CasCtx *ctx, double value)"}, {"kind": "function", "line": 933, "name": "cas_return_bool", "signature": "void cas_return_bool(CasCtx *ctx, int value)"}, {"kind": "function", "line": 937, "name": "cas_return_null", "signature": "void cas_return_null(CasCtx *ctx)"}, {"kind": "function", "line": 939, "name": "cas_throw", "signature": "void cas_throw(CasCtx *ctx, const char *type, const char *message)"}, {"kind": "function", "line": 948, "name": "cas_panic", "signature": "void cas_panic(CasCtx *ctx, const char *message)"}, {"kind": "function", "line": 952, "name": "cas_call", "signature": "int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))"}, {"kind": "macro", "line": 83, "name": "CAS_GUARD", "signature": "#define CAS_GUARD"}, {"kind": "macro", "line": 84, "name": "CAS_GUARD_BYTE", "signature": "#define CAS_GUARD_BYTE"}, {"kind": "macro", "line": 178, "name": "CAS_MAX_DEPTH", "signature": "#define CAS_MAX_DEPTH"}]}, {"id": "src/canything/runtime/cas.h", "kind": "module", "label": "cas.h", "language": "h", "sha256": "c256409da2d2a6c7", "symbol_count": 40, "symbols": [{"kind": "struct", "line": 88, "name": "CasValue"}, {"doc": "port may return pointers into static buffers, into the arena of another function or into freshly allocated memory.  #ifndef CAS_H #define CAS_H #include <stddef.h> #include <stdlib.h> #ifdef __cplusplus extern \"C\" { #endif /* ---- the context of one harness process ----", "kind": "type_alias", "line": 29, "name": "CasCtx", "signature": "typedef struct CasCtx CasCtx;"}, {"kind": "type_alias", "line": 86, "name": "CasValue", "signature": "typedef struct CasValue CasValue;"}, {"kind": "function", "line": 32, "name": "cas_ctx_new", "signature": "CasCtx *cas_ctx_new(void *user);"}, {"kind": "function", "line": 33, "name": "cas_ctx_user", "signature": "void *cas_ctx_user(CasCtx *ctx);"}, {"doc": "Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line.", "kind": "function", "line": 36, "name": "cas_call", "signature": "int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));"}, {"kind": "function", "line": 40, "name": "cas_argc", "signature": "size_t cas_argc(CasCtx *ctx);"}, {"doc": "Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called.", "kind": "function", "line": 42, "name": "cas_fn", "signature": "const char *cas_fn(CasCtx *ctx);"}, {"doc": "Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called. const char *cas_fn(CasCtx *ctx); /* The i-th argument as a JSON value (NULL when it is missing or `undefined`).", "kind": "function", "line": 44, "name": "cas_arg", "signature": "const char *cas_arg(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 45, "name": "cas_arg_is_undefined", "signature": "int cas_arg_is_undefined(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 46, "name": "cas_str", "signature": "const char *cas_str(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 47, "name": "cas_int", "signature": "int cas_int(CasCtx *ctx, size_t i, long long *out);"}, {"kind": "function", "line": 48, "name": "cas_double", "signature": "int cas_double(CasCtx *ctx, size_t i, double *out);"}, {"kind": "function", "line": 49, "name": "cas_bool", "signature": "int cas_bool(CasCtx *ctx, size_t i, int *out);"}, {"doc": "Array arguments: the recorded JSON array converted to a C array in the * call's arena; *len holds its length. NULL when the argument is missing.", "kind": "function", "line": 52, "name": "cas_array_len", "signature": "size_t cas_array_len(CasCtx *ctx, size_t i);"}, {"kind": "function", "line": 53, "name": "cas_str_array", "signature": "const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);"}, {"kind": "function", "line": 54, "name": "cas_int_array", "signature": "long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);"}, {"kind": "function", "line": 55, "name": "cas_double_array", "signature": "double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);"}, {"doc": "Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer.", "kind": "function", "line": 61, "name": "cas_take", "signature": "const char *cas_take(CasCtx *ctx, const void *text, size_t len);"}, {"doc": "Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON.", "kind": "function", "line": 63, "name": "cas_return", "signature": "void cas_return(CasCtx *ctx, const char *json);"}, {"kind": "function", "line": 64, "name": "cas_return_str", "signature": "void cas_return_str(CasCtx *ctx, const char *text);"}, {"kind": "function", "line": 65, "name": "cas_return_int", "signature": "void cas_return_int(CasCtx *ctx, long long value);"}, {"kind": "function", "line": 66, "name": "cas_return_double", "signature": "void cas_return_double(CasCtx *ctx, double value);"}, {"kind": "function", "line": 67, "name": "cas_return_bool", "signature": "void cas_return_bool(CasCtx *ctx, int value);"}, {"kind": "function", "line": 68, "name": "cas_return_null", "signature": "void cas_return_null(CasCtx *ctx);"}, {"doc": "Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. \"ValueError\").", "kind": "function", "line": 70, "name": "cas_throw", "signature": "void cas_throw(CasCtx *ctx, const char *type, const char *message);"}, {"kind": "function", "line": 71, "name": "cas_panic", "signature": "void cas_panic(CasCtx *ctx, const char *message);"}, {"doc": "/* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. \"ValueError\"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call.", "kind": "function", "line": 76, "name": "cas_alloc", "signature": "void *cas_alloc(CasCtx *ctx, size_t n);"}, {"doc": "void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. \"ValueError\"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call. void *cas_alloc(CasCtx *ctx, size_t n); /* Duplicates text into the arena of the current call.", "kind": "function", "line": 78, "name": "cas_dup", "signature": "char *cas_dup(CasCtx *ctx, const char *text);"}, {"kind": "function", "line": 79, "name": "cas_dupn", "signature": "char *cas_dupn(CasCtx *ctx, const char *text, size_t len);"}, {"kind": "function", "line": 80, "name": "cas_nan", "signature": "double cas_nan(void);"}, {"kind": "function", "line": 81, "name": "cas_infinity", "signature": "double cas_infinity(void);"}, {"doc": "struct CasValue { CasKind kind; int boolean; double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err.", "kind": "function", "line": 102, "name": "cas_json_parse", "signature": "CasValue *cas_json_parse(const char *text, size_t len, const char **err);"}, {"kind": "function", "line": 103, "name": "cas_json_free", "signature": "void cas_json_free(CasValue *value);"}, {"doc": "double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object).", "kind": "function", "line": 105, "name": "cas_json_get", "signature": "const CasValue *cas_json_get(const CasValue *object, const char *key);"}, {"doc": "char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()).", "kind": "function", "line": 107, "name": "cas_json_write", "signature": "char *cas_json_write(const CasValue *value, size_t *len);"}, {"kind": "function", "line": 108, "name": "cas_json_write_to", "signature": "void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);"}, {"doc": "char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()). char *cas_json_write(const CasValue *value, size_t *len); void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user); /* Appends a JSON-escaped string to the sink.", "kind": "function", "line": 111, "name": "cas_json_write_string", "signature": "void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);"}, {"doc": "ifdef __cplusplus", "kind": "variable", "line": 25, "name": "CasCtx", "signature": "extern \"C\" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;"}, {"kind": "macro", "line": 19, "name": "CAS_H", "signature": "#define CAS_H"}]}, {"doc": "`selftest`: checks the checking.  Builds a scratch crate from a tiny built-in original, records it, then writes a correct port and several wrong ones and requires `diff`/`gate` to pass the correct port and refuse each wrong one. A checker that passes a wrong port is worse than no checker, so this runs on demand and in CI.", "id": "src/canything/selftest.py", "kind": "module", "label": "selftest.py", "language": "py", "sha256": "8c86412979770caf", "symbol_count": 1, "symbols": [{"kind": "function", "line": 89, "name": "selftest", "signature": "def selftest(verbose)"}]}, {"doc": "Marker helpers for values JSON cannot hold.  A recording line is JSON, with one-key objects standing in for the values JSON lacks: ``{\"$undefined\": true}``, ``{\"$num\": \"NaN\"}``, ``{\"$bigint\": \"123\"}``, ``{\"$int\": \"123\"}``, ``{\"$bytes\": [...]}``, ``{\"$object\": {...}}``. This module names the markers the C runtime and the harness understand.", "id": "src/canything/values.py", "kind": "module", "label": "values.py", "language": "py", "sha256": "873666c5b2612f28", "symbol_count": 4, "symbols": [{"doc": "True when value is a one-key object naming a known marker.", "kind": "function", "line": 36, "name": "is_marker", "signature": "def is_marker(value)"}, {"kind": "function", "line": 45, "name": "undefined", "signature": "def undefined()"}, {"kind": "function", "line": 49, "name": "number", "signature": "def number(text)"}, {"doc": "A short name for the kind of a decoded value: the marker's name, or JSON's.", "kind": "function", "line": 53, "name": "kind", "signature": "def kind(value)"}]}, {"doc": "The worker: runs one original call in a subprocess and prints its answer.  `record` starts one worker per unit and writes one call line at a time to its stdin; the worker imports the original once and answers each call on stdout:  {\"fn\": \"slugify\", \"args\": [\"A b\"], \"ok\": \"a-b\"}  A call that crashes the process (a segfault, a runaway allocation) is seen by the parent as a dead worker and reported as a dropped input instead of ending the recording.", "id": "src/canything/worker.py", "kind": "module", "label": "worker.py", "language": "py", "sha256": "7f97c81049b045f4", "symbol_count": 2, "symbols": [{"doc": "Caps one call's memory and CPU so a runaway input fails instead of\ntaking the machine: the recording keeps the failure and moves on.", "kind": "function", "line": 23, "name": "_limit_resources", "signature": "def _limit_resources()"}, {"kind": "function", "line": 39, "name": "main", "signature": "def main(argv)"}]}, {"doc": "Tests for canything: the codec, the comparison, the generator and the loop.  Run with `pytest` (or `python -m pytest tests`).", "id": "tests/test_canything.py", "kind": "module", "label": "test_canything.py", "language": "py", "sha256": "003fd6d8ad87b88b", "symbol_count": 29, "symbols": [{"kind": "function", "line": 25, "name": "test_raw_numbers_round_trip", "signature": "def test_raw_numbers_round_trip()"}, {"kind": "function", "line": 30, "name": "test_raw_number_keeps_what_python_loses", "signature": "def test_raw_number_keeps_what_python_loses()"}, {"kind": "function", "line": 36, "name": "test_encode_markers", "signature": "def test_encode_markers()"}, {"kind": "function", "line": 44, "name": "test_decode_markers", "signature": "def test_decode_markers()"}, {"kind": "function", "line": 55, "name": "_opts", "signature": "def _opts()"}, {"kind": "function", "line": 59, "name": "test_numbers_match_by_value", "signature": "def test_numbers_match_by_value()"}, {"kind": "function", "line": 64, "name": "test_float_tolerance", "signature": "def test_float_tolerance()"}, {"kind": "function", "line": 70, "name": "test_nan_and_negative_zero", "signature": "def test_nan_and_negative_zero()"}, {"kind": "function", "line": 76, "name": "test_key_order", "signature": "def test_key_order()"}, {"kind": "function", "line": 82, "name": "test_error_class_must_match", "signature": "def test_error_class_must_match()"}, {"kind": "function", "line": 90, "name": "test_error_text_under_messages", "signature": "def test_error_text_under_messages()"}, {"kind": "function", "line": 97, "name": "test_returned_where_recorded_threw", "signature": "def test_returned_where_recorded_threw()"}, {"kind": "function", "line": 103, "name": "test_grouping_folds_indexes", "signature": "def test_grouping_folds_indexes()"}, {"kind": "function", "line": 113, "name": "_param", "signature": "def _param(name, ty)"}, {"kind": "function", "line": 117, "name": "test_generator_is_deterministic", "signature": "def test_generator_is_deterministic()"}, {"kind": "function", "line": 126, "name": "test_generator_pairs_lengths_with_arrays", "signature": "def test_generator_pairs_lengths_with_arrays()"}, {"kind": "function", "line": 133, "name": "test_generator_avoids_duplicates", "signature": "def test_generator_avoids_duplicates()"}, {"kind": "function", "line": 139, "name": "test_perturb_changes_one_argument", "signature": "def test_perturb_changes_one_argument()"}, {"kind": "function", "line": 150, "name": "_write", "signature": "def _write(path, text)"}, {"kind": "function", "line": 156, "name": "test_analyze_python", "signature": "def test_analyze_python(tmp_path)"}, {"kind": "function", "line": 178, "name": "test_analyze_c", "signature": "def test_analyze_c(tmp_path)"}, {"kind": "function", "line": 227, "name": "demo", "signature": "def demo(tmp_path_factory)"}, {"kind": "function", "line": 238, "name": "test_bridge_writes_the_crate", "signature": "def test_bridge_writes_the_crate(demo)"}, {"kind": "function", "line": 245, "name": "test_harness_builds", "signature": "def test_harness_builds(demo)"}, {"kind": "function", "line": 252, "name": "test_diff_fails_on_stubs", "signature": "def test_diff_fails_on_stubs(demo)"}, {"kind": "function", "line": 262, "name": "test_diff_passes_on_a_correct_port", "signature": "def test_diff_passes_on_a_correct_port(demo)"}, {"kind": "function", "line": 272, "name": "test_gate_passes_on_a_correct_port", "signature": "def test_gate_passes_on_a_correct_port(demo)"}, {"kind": "function", "line": 280, "name": "test_gate_catches_a_wrong_port", "signature": "def test_gate_catches_a_wrong_port(demo)"}, {"kind": "function", "line": 288, "name": "test_recorded_cases_replay", "signature": "def test_recorded_cases_replay(demo)"}]}], "type": "CodePropertyGraph", "version": "1.0"}
```

---

## Architecture Reference

### C (4 files)

#### `cas.c`
**Path:** `example/c/textutil-py-c/cas.c`

**Functions:**
- `buf_init` (line 23) `static void buf_init(Buf *b)`
- `buf_free` (line 29) `static void buf_free(Buf *b)`
- `buf_grow` (line 34) `static int buf_grow(Buf *b, size_t extra)`
- `buf_putn` (line 46) `static int buf_putn(Buf *b, const char *s, size_t n)`
- `buf_puts` (line 54) `static int buf_puts(Buf *b, const char *s)`
- `buf_putc` (line 56) `static int buf_putc(Buf *b, char c)`
- `buf_printf` (line 58) `static int buf_printf(Buf *b, const char *fmt, ...)`
- `arena_free` (line 105) `static void arena_free(CasCtx *ctx)`
- `arena_check` (line 117) `static const char *arena_check(CasCtx *ctx)` - *}; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next = e->next; free(e->ptr); free(e); e = next; } ctx->arena = NULL; } /* Names the first allocation whose guard was overwritten, or NULL.*
- `cas_ctx_new` (line 128) `CasCtx *cas_ctx_new(void *user)`
- `cas_ctx_user` (line 137) `void *cas_ctx_user(CasCtx *ctx)`
- `cas_alloc` (line 139) `void *cas_alloc(CasCtx *ctx, size_t n)`
- `cas_dupn` (line 155) `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)`
- `cas_dup` (line 163) `char *cas_dup(CasCtx *ctx, const char *text)`
- `cas_take` (line 168) `const char *cas_take(CasCtx *ctx, const void *text, size_t len)`
- `skip_ws` (line 186) `static void skip_ws(Parser *ps)`
- `hex4` (line 192) `static int hex4(Parser *ps, unsigned *out)`
- `put_utf8` (line 207) `static size_t put_utf8(char *dst, unsigned cp)`
- `dup_n` (line 230) `static char *dup_n(const char *s, size_t n)`
- `parse_string_raw` (line 238) `static char *parse_string_raw(Parser *ps, size_t *len_out)`
- `value_new` (line 316) `static CasValue *value_new(CasKind kind)`
- `push_item` (line 322) `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)`
- `parse_value` (line 341) `static CasValue *parse_value(Parser *ps, int depth)`
- `cas_json_parse` (line 505) `CasValue *cas_json_parse(const char *text, size_t len, const char **err)`
- `value_clear` (line 512) `static void value_clear(CasValue *value)`
- `cas_json_free` (line 528) `void cas_json_free(CasValue *value)`
- `cas_json_get` (line 534) `const CasValue *cas_json_get(const CasValue *object, const char *key)`
- `valid_utf8` (line 545) `static int valid_utf8(const unsigned char *s, size_t len, size_t *step)`
- `cas_json_write_string` (line 586) `void cas_json_write_string(const char *text, size_t len,
                           void (*sink)(...`
- `buf_sink` (line 628) `static void buf_sink(void *user, const char *data, size_t len)`
- `write_number` (line 632) `static void write_number(Buf *b, double d, const char *raw)`
- `write_value` (line 657) `static void write_value(Buf *b, const CasValue *v)`
- `cas_json_write_to` (line 684) `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),
       ...`
- `cas_json_write` (line 693) `char *cas_json_write(const CasValue *value, size_t *len)`
- `read_line` (line 706) `static int read_line(FILE *in, Buf *line)`
- `arg_text` (line 719) `static const char *arg_text(const CasValue *v)`
- `cas_argc` (line 723) `size_t cas_argc(CasCtx *ctx)`
- `cas_fn` (line 725) `const char *cas_fn(CasCtx *ctx)`
- `cas_arg` (line 727) `const char *cas_arg(CasCtx *ctx, size_t i)`
- `cas_arg_is_undefined` (line 732) `int cas_arg_is_undefined(CasCtx *ctx, size_t i)`
- `cas_str` (line 740) `const char *cas_str(CasCtx *ctx, size_t i)`
- `cas_int` (line 754) `int cas_int(CasCtx *ctx, size_t i, long long *out)`
- `cas_double` (line 785) `int cas_double(CasCtx *ctx, size_t i, double *out)`
- `cas_bool` (line 803) `int cas_bool(CasCtx *ctx, size_t i, int *out)`
- `array_items` (line 829) `static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)` - *The items of argument i: the array itself, or the array inside a * {"$set": [...]} marker.*
- `cas_array_len` (line 842) `size_t cas_array_len(CasCtx *ctx, size_t i)`
- `cas_str_array` (line 848) `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_int_array` (line 865) `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_double_array` (line 881) `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_nan` (line 896) `double cas_nan(void)`
- `cas_infinity` (line 897) `double cas_infinity(void)`
- `answer_raw` (line 899) `static void answer_raw(CasCtx *ctx, const char *json)`
- `cas_return` (line 906) `void cas_return(CasCtx *ctx, const char *json)`
- `cas_return_str` (line 908) `void cas_return_str(CasCtx *ctx, const char *text)`
- `cas_return_int` (line 919) `void cas_return_int(CasCtx *ctx, long long value)`
- `cas_return_double` (line 926) `void cas_return_double(CasCtx *ctx, double value)`
- `cas_return_bool` (line 933) `void cas_return_bool(CasCtx *ctx, int value)`
- `cas_return_null` (line 937) `void cas_return_null(CasCtx *ctx)`
- `cas_throw` (line 939) `void cas_throw(CasCtx *ctx, const char *type, const char *message)`
- `cas_panic` (line 948) `void cas_panic(CasCtx *ctx, const char *message)`
- `cas_call` (line 952) `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))`

**Macros:**
- `CAS_GUARD` (line 83) `#define CAS_GUARD`
- `CAS_GUARD_BYTE` (line 84) `#define CAS_GUARD_BYTE`
- `CAS_MAX_DEPTH` (line 178) `#define CAS_MAX_DEPTH`

**Structs:**
- `ArenaEntry` (line 86)
- `CasCtx` (line 92)
- `Buf` (line 17)
- `Parser` (line 180)

#### `harness.c`
**Path:** `example/c/textutil-py-c/harness.c`
**File Doc:** *harness.c - generated by canything bridge. Replays recorded calls*

**Functions:**
- `dispatch` (line 8) `static int dispatch(CasCtx *ctx)`
- `main` (line 31) `int main(void)`

#### `port.c`
**Path:** `example/c/textutil-py-c/port.c`
**File Doc:** *port.c - a reference port of example/textutil.py.*

**Functions:**
- `has_at` (line 6) `int has_at(CasCtx *ctx, const char *text)`
- `clamp` (line 11) `long long clamp(CasCtx *ctx, long long value, long long low, long long high)`
- `decode` (line 19) `static unsigned decode(const unsigned char *p, size_t *len)` - *int has_at(CasCtx *ctx, const char *text) { (void)ctx; return text && strchr(text, '@') != NULL; } long long clamp(CasCtx *ctx, long long value, long long low, long long high) { (void)ctx; if (value < low) return low; if (value > high) return high; return value; } /* One UTF-8 code point at p, its bytes in *len.*
- `is_space` (line 30) `static int is_space(unsigned cp)` - *} /* One UTF-8 code point at p, its bytes in *len. static unsigned decode(const unsigned char *p, size_t *len) { unsigned cp; if (p[0] < 0x80) { *len = 1; return p[0]; } if ((p[0] & 0xE0) == 0xC0) { *len = 2; cp = p[0] & 0x1F; } else if ((p[0] & 0xF0) == 0xE0) { *len = 3; cp = p[0] & 0x0F; } else { *len = 4; cp = p[0] & 0x07; } for (size_t i = 1; i < *len; i++) cp = (cp << 6) | (p[i] & 0x3F); return cp; } /* Python's str.split() splits on Unicode whitespace*
- `initials` (line 42) `const char *initials(CasCtx *ctx, const char *name)`

#### `cas.c`
**Path:** `src/canything/runtime/cas.c`

**Functions:**
- `buf_init` (line 23) `static void buf_init(Buf *b)`
- `buf_free` (line 29) `static void buf_free(Buf *b)`
- `buf_grow` (line 34) `static int buf_grow(Buf *b, size_t extra)`
- `buf_putn` (line 46) `static int buf_putn(Buf *b, const char *s, size_t n)`
- `buf_puts` (line 54) `static int buf_puts(Buf *b, const char *s)`
- `buf_putc` (line 56) `static int buf_putc(Buf *b, char c)`
- `buf_printf` (line 58) `static int buf_printf(Buf *b, const char *fmt, ...)`
- `arena_free` (line 105) `static void arena_free(CasCtx *ctx)`
- `arena_check` (line 117) `static const char *arena_check(CasCtx *ctx)` - *}; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next = e->next; free(e->ptr); free(e); e = next; } ctx->arena = NULL; } /* Names the first allocation whose guard was overwritten, or NULL.*
- `cas_ctx_new` (line 128) `CasCtx *cas_ctx_new(void *user)`
- `cas_ctx_user` (line 137) `void *cas_ctx_user(CasCtx *ctx)`
- `cas_alloc` (line 139) `void *cas_alloc(CasCtx *ctx, size_t n)`
- `cas_dupn` (line 155) `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)`
- `cas_dup` (line 163) `char *cas_dup(CasCtx *ctx, const char *text)`
- `cas_take` (line 168) `const char *cas_take(CasCtx *ctx, const void *text, size_t len)`
- `skip_ws` (line 186) `static void skip_ws(Parser *ps)`
- `hex4` (line 192) `static int hex4(Parser *ps, unsigned *out)`
- `put_utf8` (line 207) `static size_t put_utf8(char *dst, unsigned cp)`
- `dup_n` (line 230) `static char *dup_n(const char *s, size_t n)`
- `parse_string_raw` (line 238) `static char *parse_string_raw(Parser *ps, size_t *len_out)`
- `value_new` (line 316) `static CasValue *value_new(CasKind kind)`
- `push_item` (line 322) `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)`
- `parse_value` (line 341) `static CasValue *parse_value(Parser *ps, int depth)`
- `cas_json_parse` (line 505) `CasValue *cas_json_parse(const char *text, size_t len, const char **err)`
- `value_clear` (line 512) `static void value_clear(CasValue *value)`
- `cas_json_free` (line 528) `void cas_json_free(CasValue *value)`
- `cas_json_get` (line 534) `const CasValue *cas_json_get(const CasValue *object, const char *key)`
- `valid_utf8` (line 545) `static int valid_utf8(const unsigned char *s, size_t len, size_t *step)`
- `cas_json_write_string` (line 586) `void cas_json_write_string(const char *text, size_t len,
                           void (*sink)(...`
- `buf_sink` (line 628) `static void buf_sink(void *user, const char *data, size_t len)`
- `write_number` (line 632) `static void write_number(Buf *b, double d, const char *raw)`
- `write_value` (line 657) `static void write_value(Buf *b, const CasValue *v)`
- `cas_json_write_to` (line 684) `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),
       ...`
- `cas_json_write` (line 693) `char *cas_json_write(const CasValue *value, size_t *len)`
- `read_line` (line 706) `static int read_line(FILE *in, Buf *line)`
- `arg_text` (line 719) `static const char *arg_text(const CasValue *v)`
- `cas_argc` (line 723) `size_t cas_argc(CasCtx *ctx)`
- `cas_fn` (line 725) `const char *cas_fn(CasCtx *ctx)`
- `cas_arg` (line 727) `const char *cas_arg(CasCtx *ctx, size_t i)`
- `cas_arg_is_undefined` (line 732) `int cas_arg_is_undefined(CasCtx *ctx, size_t i)`
- `cas_str` (line 740) `const char *cas_str(CasCtx *ctx, size_t i)`
- `cas_int` (line 754) `int cas_int(CasCtx *ctx, size_t i, long long *out)`
- `cas_double` (line 785) `int cas_double(CasCtx *ctx, size_t i, double *out)`
- `cas_bool` (line 803) `int cas_bool(CasCtx *ctx, size_t i, int *out)`
- `array_items` (line 829) `static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len)` - *The items of argument i: the array itself, or the array inside a * {"$set": [...]} marker.*
- `cas_array_len` (line 842) `size_t cas_array_len(CasCtx *ctx, size_t i)`
- `cas_str_array` (line 848) `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_int_array` (line 865) `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_double_array` (line 881) `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len)`
- `cas_nan` (line 896) `double cas_nan(void)`
- `cas_infinity` (line 897) `double cas_infinity(void)`
- `answer_raw` (line 899) `static void answer_raw(CasCtx *ctx, const char *json)`
- `cas_return` (line 906) `void cas_return(CasCtx *ctx, const char *json)`
- `cas_return_str` (line 908) `void cas_return_str(CasCtx *ctx, const char *text)`
- `cas_return_int` (line 919) `void cas_return_int(CasCtx *ctx, long long value)`
- `cas_return_double` (line 926) `void cas_return_double(CasCtx *ctx, double value)`
- `cas_return_bool` (line 933) `void cas_return_bool(CasCtx *ctx, int value)`
- `cas_return_null` (line 937) `void cas_return_null(CasCtx *ctx)`
- `cas_throw` (line 939) `void cas_throw(CasCtx *ctx, const char *type, const char *message)`
- `cas_panic` (line 948) `void cas_panic(CasCtx *ctx, const char *message)`
- `cas_call` (line 952) `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx))`

**Macros:**
- `CAS_GUARD` (line 83) `#define CAS_GUARD`
- `CAS_GUARD_BYTE` (line 84) `#define CAS_GUARD_BYTE`
- `CAS_MAX_DEPTH` (line 178) `#define CAS_MAX_DEPTH`

**Structs:**
- `ArenaEntry` (line 86)
- `CasCtx` (line 92)
- `Buf` (line 17)
- `Parser` (line 180)

### H (3 files)

#### `cas.h`
**Path:** `example/c/textutil-py-c/cas.h`

**Functions:**
- `cas_ctx_new` (line 32) `CasCtx *cas_ctx_new(void *user);`
- `cas_ctx_user` (line 33) `void *cas_ctx_user(CasCtx *ctx);`
- `cas_call` (line 36) `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));` - *Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line.*
- `cas_argc` (line 40) `size_t cas_argc(CasCtx *ctx);`
- `cas_fn` (line 42) `const char *cas_fn(CasCtx *ctx);` - *Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called.*
- `cas_arg` (line 44) `const char *cas_arg(CasCtx *ctx, size_t i);` - *Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called. const char *cas_fn(CasCtx *ctx); /* The i-th argument as a JSON value (NULL when it is missing or `undefined`).*
- `cas_arg_is_undefined` (line 45) `int cas_arg_is_undefined(CasCtx *ctx, size_t i);`
- `cas_str` (line 46) `const char *cas_str(CasCtx *ctx, size_t i);`
- `cas_int` (line 47) `int cas_int(CasCtx *ctx, size_t i, long long *out);`
- `cas_double` (line 48) `int cas_double(CasCtx *ctx, size_t i, double *out);`
- `cas_bool` (line 49) `int cas_bool(CasCtx *ctx, size_t i, int *out);`
- `cas_array_len` (line 52) `size_t cas_array_len(CasCtx *ctx, size_t i);` - *Array arguments: the recorded JSON array converted to a C array in the * call's arena; *len holds its length. NULL when the argument is missing.*
- `cas_str_array` (line 53) `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_int_array` (line 54) `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_double_array` (line 55) `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_take` (line 61) `const char *cas_take(CasCtx *ctx, const void *text, size_t len);` - *Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer.*
- `cas_return` (line 63) `void cas_return(CasCtx *ctx, const char *json);` - *Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON.*
- `cas_return_str` (line 64) `void cas_return_str(CasCtx *ctx, const char *text);`
- `cas_return_int` (line 65) `void cas_return_int(CasCtx *ctx, long long value);`
- `cas_return_double` (line 66) `void cas_return_double(CasCtx *ctx, double value);`
- `cas_return_bool` (line 67) `void cas_return_bool(CasCtx *ctx, int value);`
- `cas_return_null` (line 68) `void cas_return_null(CasCtx *ctx);`
- `cas_throw` (line 70) `void cas_throw(CasCtx *ctx, const char *type, const char *message);` - *Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. "ValueError").*
- `cas_panic` (line 71) `void cas_panic(CasCtx *ctx, const char *message);`
- `cas_alloc` (line 76) `void *cas_alloc(CasCtx *ctx, size_t n);` - */* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. "ValueError"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call.*
- `cas_dup` (line 78) `char *cas_dup(CasCtx *ctx, const char *text);` - *void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. "ValueError"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call. void *cas_alloc(CasCtx *ctx, size_t n); /* Duplicates text into the arena of the current call.*
- `cas_dupn` (line 79) `char *cas_dupn(CasCtx *ctx, const char *text, size_t len);`
- `cas_nan` (line 80) `double cas_nan(void);`
- `cas_infinity` (line 81) `double cas_infinity(void);`
- `cas_json_parse` (line 102) `CasValue *cas_json_parse(const char *text, size_t len, const char **err);` - *struct CasValue { CasKind kind; int boolean; double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err.*
- `cas_json_free` (line 103) `void cas_json_free(CasValue *value);`
- `cas_json_get` (line 105) `const CasValue *cas_json_get(const CasValue *object, const char *key);` - *double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object).*
- `cas_json_write` (line 107) `char *cas_json_write(const CasValue *value, size_t *len);` - *char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()).*
- `cas_json_write_to` (line 108) `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);`
- `cas_json_write_string` (line 111) `void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);` - *char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()). char *cas_json_write(const CasValue *value, size_t *len); void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user); /* Appends a JSON-escaped string to the sink.*

**Macros:**
- `CAS_H` (line 19) `#define CAS_H`

**Structs:**
- `CasValue` (line 88)

**Type_Aliases:**
- `CasCtx` (line 29) `typedef struct CasCtx CasCtx;` - *port may return pointers into static buffers, into the arena of another function or into freshly allocated memory.  #ifndef CAS_H #define CAS_H #include <stddef.h> #include <stdlib.h> #ifdef __cplusplus extern "C" { #endif /* ---- the context of one harness process ----*
- `CasValue` (line 86) `typedef struct CasValue CasValue;`

**Variables:**
- `CasCtx` (line 25) `extern "C" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;` - *ifdef __cplusplus*

#### `port.h`
**Path:** `example/c/textutil-py-c/port.h`
**File Doc:** *port.h - generated by canything bridge. The port's own declarations.*

**Functions:**
- `has_at` (line 8) `int has_at(CasCtx *ctx, const char * text);` - */* port.h - generated by canything bridge. The port's own declarations. #ifndef PORT_H #define PORT_H #include "cas.h" /* True when text contains an @.*
- `clamp` (line 10) `long long clamp(CasCtx *ctx, long long value, long long low, long long high);` - */* port.h - generated by canything bridge. The port's own declarations. #ifndef PORT_H #define PORT_H #include "cas.h" /* True when text contains an @. int has_at(CasCtx *ctx, const char * text); /* value kept between low and high.*
- `initials` (line 12) `const char * initials(CasCtx *ctx, const char * name);` - */* port.h - generated by canything bridge. The port's own declarations. #ifndef PORT_H #define PORT_H #include "cas.h" /* True when text contains an @. int has_at(CasCtx *ctx, const char * text); /* value kept between low and high. long long clamp(CasCtx *ctx, long long value, long long low, long long high); /* The first character of each word: "ada lovelace" -> "al".*

**Macros:**
- `PORT_H` (line 3) `#define PORT_H`

#### `cas.h`
**Path:** `src/canything/runtime/cas.h`

**Functions:**
- `cas_ctx_new` (line 32) `CasCtx *cas_ctx_new(void *user);`
- `cas_ctx_user` (line 33) `void *cas_ctx_user(CasCtx *ctx);`
- `cas_call` (line 36) `int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));` - *Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line.*
- `cas_argc` (line 40) `size_t cas_argc(CasCtx *ctx);`
- `cas_fn` (line 42) `const char *cas_fn(CasCtx *ctx);` - *Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called.*
- `cas_arg` (line 44) `const char *cas_arg(CasCtx *ctx, size_t i);` - *Runs one call: reads it from `in`, answers on `out`. Returns 0 when done, * 1 when the input ended, -1 on a malformed input line. int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)); /* ---- reading the arguments ---- size_t cas_argc(CasCtx *ctx); /* The name of the function being called. const char *cas_fn(CasCtx *ctx); /* The i-th argument as a JSON value (NULL when it is missing or `undefined`).*
- `cas_arg_is_undefined` (line 45) `int cas_arg_is_undefined(CasCtx *ctx, size_t i);`
- `cas_str` (line 46) `const char *cas_str(CasCtx *ctx, size_t i);`
- `cas_int` (line 47) `int cas_int(CasCtx *ctx, size_t i, long long *out);`
- `cas_double` (line 48) `int cas_double(CasCtx *ctx, size_t i, double *out);`
- `cas_bool` (line 49) `int cas_bool(CasCtx *ctx, size_t i, int *out);`
- `cas_array_len` (line 52) `size_t cas_array_len(CasCtx *ctx, size_t i);` - *Array arguments: the recorded JSON array converted to a C array in the * call's arena; *len holds its length. NULL when the argument is missing.*
- `cas_str_array` (line 53) `const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_int_array` (line 54) `long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_double_array` (line 55) `double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);`
- `cas_take` (line 61) `const char *cas_take(CasCtx *ctx, const void *text, size_t len);` - *Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer.*
- `cas_return` (line 63) `void cas_return(CasCtx *ctx, const char *json);` - *Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON.*
- `cas_return_str` (line 64) `void cas_return_str(CasCtx *ctx, const char *text);`
- `cas_return_int` (line 65) `void cas_return_int(CasCtx *ctx, long long value);`
- `cas_return_double` (line 66) `void cas_return_double(CasCtx *ctx, double value);`
- `cas_return_bool` (line 67) `void cas_return_bool(CasCtx *ctx, int value);`
- `cas_return_null` (line 68) `void cas_return_null(CasCtx *ctx);`
- `cas_throw` (line 70) `void cas_throw(CasCtx *ctx, const char *type, const char *message);` - *Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen) * into the answer arena and returns the stable pointer. const char *cas_take(CasCtx *ctx, const void *text, size_t len); /* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. "ValueError").*
- `cas_panic` (line 71) `void cas_panic(CasCtx *ctx, const char *message);`
- `cas_alloc` (line 76) `void *cas_alloc(CasCtx *ctx, size_t n);` - */* Answers `ok: value`; value is copied as raw JSON. void cas_return(CasCtx *ctx, const char *json); void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. "ValueError"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call.*
- `cas_dup` (line 78) `char *cas_dup(CasCtx *ctx, const char *text);` - *void cas_return_str(CasCtx *ctx, const char *text); void cas_return_int(CasCtx *ctx, long long value); void cas_return_double(CasCtx *ctx, double value); void cas_return_bool(CasCtx *ctx, int value); void cas_return_null(CasCtx *ctx); /* Answers `error: message` with the class `type` (e.g. "ValueError"). void cas_throw(CasCtx *ctx, const char *type, const char *message); void cas_panic(CasCtx *ctx, const char *message); /* ---- helpers ---- /* Allocates n bytes (zeroed) from the arena of the current call. void *cas_alloc(CasCtx *ctx, size_t n); /* Duplicates text into the arena of the current call.*
- `cas_dupn` (line 79) `char *cas_dupn(CasCtx *ctx, const char *text, size_t len);`
- `cas_nan` (line 80) `double cas_nan(void);`
- `cas_infinity` (line 81) `double cas_infinity(void);`
- `cas_json_parse` (line 102) `CasValue *cas_json_parse(const char *text, size_t len, const char **err);` - *struct CasValue { CasKind kind; int boolean; double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err.*
- `cas_json_free` (line 103) `void cas_json_free(CasValue *value);`
- `cas_json_get` (line 105) `const CasValue *cas_json_get(const CasValue *object, const char *key);` - *double number; /* numbers as written, so integers beyond a double survive char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object).*
- `cas_json_write` (line 107) `char *cas_json_write(const CasValue *value, size_t *len);` - *char *raw; char *text; size_t text_len; CasValue *items; /* array items / object values char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()).*
- `cas_json_write_to` (line 108) `void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user);`
- `cas_json_write_string` (line 111) `void cas_json_write_string(const char *text, size_t len, void (*sink)(void *, const char *, size_t), void *user);` - *char **keys;     /* object keys size_t count; }; /* Parses one JSON document from text; returns NULL on error and sets *err. CasValue *cas_json_parse(const char *text, size_t len, const char **err); void cas_json_free(CasValue *value); /* Looks up a key in an object (NULL when absent or not an object). const CasValue *cas_json_get(const CasValue *object, const char *key); /* Writes value as JSON into a fresh buffer (free with free()). char *cas_json_write(const CasValue *value, size_t *len); void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t), void *user); /* Appends a JSON-escaped string to the sink.*

**Macros:**
- `CAS_H` (line 19) `#define CAS_H`

**Structs:**
- `CasValue` (line 88)

**Type_Aliases:**
- `CasCtx` (line 29) `typedef struct CasCtx CasCtx;` - *port may return pointers into static buffers, into the arena of another function or into freshly allocated memory.  #ifndef CAS_H #define CAS_H #include <stddef.h> #include <stdlib.h> #ifdef __cplusplus extern "C" { #endif /* ---- the context of one harness process ----*
- `CasValue` (line 86) `typedef struct CasValue CasValue;`

**Variables:**
- `CasCtx` (line 25) `extern "C" { #endif /* ---- the context of one harness process ---- */ typedef struct CasCtx CasCtx;` - *ifdef __cplusplus*

### PY (17 files)

#### `textutil.py`
**Path:** `example/textutil.py`
**File Doc:** *A small original to port to C, used by the README walkthrough.*

**Functions:**
- `has_at` (line 4) `def has_at(text)` - *True when text contains an @.*
- `clamp` (line 9) `def clamp(value, low, high)` - *value kept between low and high.*
- `initials` (line 18) `def initials(name)` - *The first character of each word: "ada lovelace" -> "al".*

#### `__init__.py`
**Path:** `src/canything/__init__.py`
**File Doc:** *canything: port anything to C, one verified piece at a time.*

*No symbols extracted*

#### `bridge.py`
**Path:** `src/canything/bridge.py`
**File Doc:** *A bridge: a C crate that loads the original's exports and holds the port.  ``bridge`` writes ``<root>/c/<unit>-c/`` with:  - ``canything.json``: the manifest (source root, unit, exports, C signatures) - ``port.h`` / ``port.c``: the declarations and stubs to port - ``harness.c``: the driver - reads each recorded call, converts its arguments, dispatches on the function name and prints the answer - ``cas.h`` / ``cas.c``: the C runtime (JSON, markers, the call loop) - ``Makefile``: builds ``build/harness``*

**Classes:**
- `Manifest` (line 28) `class Manifest`

**Functions:**
- `runtime_dir` (line 76) `def runtime_dir()`
- `make_crate` (line 80) `def make_crate(root, unit, out, name)`
- `_sanitize` (line 104) `def _sanitize(text)`
- `c_ident` (line 114) `def c_ident(name)`
- `_param_list` (line 124) `def _param_list(export)`
- `render_header` (line 131) `def render_header(manifest)`
- `_stub_body` (line 150) `def _stub_body(export)`
- `_default_value` (line 163) `def _default_value(c_type, origin)`
- `render_port_stubs` (line 175) `def render_port_stubs(manifest)`
- `_conv_arg` (line 194) `def _conv_arg(ctx, index, param, array_len)` - *A C declaration and the expression that fills it from argument `index`.

`array_len` names the length variable of the array before this argument:
a length parameter takes it from the array, so the two always agree.*
- `_length_var` (line 242) `def _length_var(params, index)` - *When parameter `index` is a length paired with the array before it,
the C expression for that array's length.*
- `_answer` (line 256) `def _answer(ctx, export)`
- `_declare_result` (line 274) `def _declare_result(export)`
- `render_harness` (line 281) `def render_harness(manifest)`
- `render_makefile` (line 338) `def render_makefile(crate_name)`

**Methods:**
- `load` (line 40) `def load(cls, crate_dir)`
- `save` (line 51) `def save(self, crate_dir)`
- `export_names` (line 72) `def export_names(self)`

#### `casvals.py`
**Path:** `src/canything/casvals.py`
**File Doc:** *A faithful value for a recording: JSON plus the markers it cannot hold.  Python's ``json`` loses things a recording must keep: ``-0.0`` prints as ``-0.0`` but round-trips as ``0``, ``NaN`` is not JSON, and an ``int`` is unbounded. ``loads`` reads a case line with its numbers kept exactly as written, and ``dumps`` writes it back byte for byte.*

**Classes:**
- `RawNumber` (line 20) `class RawNumber` - *A JSON number kept as written (``1e400``, ``-0``, ``12345678901234567890``).*
- `JsonObject` (line 47) `class JsonObject(dict)` - *An object that remembers its keys' order (dict already does) and whether
it looked like a marker (a one-key object whose key starts with ``$``).*

**Functions:**
- `loads` (line 52) `def loads(text)`
- `dumps` (line 57) `def dumps(value)`
- `_write` (line 61) `def _write(value)`
- `_float` (line 84) `def _float(value)`
- `plain` (line 95) `def plain(value)` - *The value as ordinary Python (RawNumber becomes int or float).*

**Methods:**
- `__init__` (line 25) `def __init__(self, text)`
- `value` (line 29) `def value(self)`
- `__eq__` (line 38) `def __eq__(self, other)`
- `__repr__` (line 43) `def __repr__(self)`

#### `cli.py`
**Path:** `src/canything/cli.py`
**File Doc:** *The command line: the same steps as rust-anything, aimed at C.  canything analyze <repo>             plan: units, exports, C signatures canything bridge <repo> <unit>       scaffold the C crate and the harness canything record <crate>            run the original, save cases.jsonl canything build <crate>             compile the harness canything diff <crate>              replay the cases against the port canything gate <crate>              every check before the port counts as done canything fuzz <crate>              fresh inputs, original against port canything bench <crate>             time the port on the recorded cases canything cases <crate>             what the recording holds canything selftest                  check the checking*

**Functions:**
- `main` (line 28) `def main(argv)`
- `_parser` (line 42) `def _parser()`
- `_crate_dir` (line 132) `def _crate_dir(arg)`
- `_root` (line 140) `def _root(arg)`
- `_analyze` (line 147) `def _analyze(args)`
- `_analyze_markdown` (line 157) `def _analyze_markdown(analysis)`
- `_analyze_json` (line 188) `def _analyze_json(analysis)`
- `_bridge` (line 207) `def _bridge(args)`
- `_record` (line 221) `def _record(args)`
- `_build` (line 235) `def _build(args)`
- `_diff` (line 242) `def _diff(args)`
- `_gate` (line 254) `def _gate(args)`
- `_fuzz` (line 262) `def _fuzz(args)`
- `_bench` (line 299) `def _bench(args)`
- `_cases` (line 306) `def _cases(args)`
- `_stats` (line 332) `def _stats(rows)`

#### `codec.py`
**Path:** `src/canything/codec.py`
**File Doc:** *Encoding values into a recording and back.  Shared by the recorder (in this process) and the worker (a subprocess that runs the original, so a crash or a runaway allocation stays contained).*

**Functions:**
- `encode` (line 16) `def encode(value)` - *A Python value as a recording holds it.*
- `decode` (line 44) `def decode(value)` - *A recorded argument back to the Python value a call receives.*
- `call_line` (line 70) `def call_line(case)`

#### `compare.py`
**Path:** `src/canything/compare.py`
**File Doc:** *Comparing a recorded answer with what the port answered.  The recording is the spec: a port passes a case when its answer means the same thing. Error classes must match (error text too under ``--messages``, and always for C and Go originals, whose errors have no class), object keys keep their order unless ``--ignore-key-order``, and floats match within ``--float-tolerance``. Every mismatch is located by its JSON path, and mismatches are grouped by likely cause so 40 failing cases from one bug read as one line.*

**Classes:**
- `CompareOptions` (line 27) `class CompareOptions`
- `Diff` (line 35) `class Diff`
- `Group` (line 254) `class Group`

**Functions:**
- `show` (line 46) `def show(value, limit)`
- `_number` (line 53) `def _number(value)`
- `_same_number` (line 61) `def _same_number(a, b, tolerance)`
- `_is_undefined` (line 77) `def _is_undefined(value)`
- `compare_values` (line 81) `def compare_values(expected, actual, path, diffs, opts)`
- `_quote` (line 194) `def _quote(text)`
- `_key` (line 198) `def _key(path, key)`
- `_string_cause` (line 203) `def _string_cause(expected, actual)`
- `compare_call` (line 215) `def compare_call(expected, actual, opts)` - *Compares one recorded case's answer (``ok`` or ``error``) with the port's.*
- `group_id` (line 270) `def group_id(diff)` - *A stable id for the likely cause of a difference, so cases from one bug
share a group: the cause, and where it happened with list indexes folded.*
- `group` (line 287) `def group(diffs)`
- `same` (line 300) `def same(expected, actual, opts)`
- `record_key` (line 306) `def record_key(case)` - *The identity of a recorded call: function, class and arguments.*
- `plain_answer` (line 312) `def plain_answer(case)`

**Methods:**
- `line` (line 42) `def line(self)`

#### `cworker.py`
**Path:** `src/canything/cworker.py`
**File Doc:** *The C worker: runs one original C call in a subprocess and prints its answer.  `record` compiles the C original into a shared library and starts this worker with the crate's manifest. Calls arrive on stdin as the Python worker's do; pointer arguments are recorded JSON arrays, converted to C arrays, and a parameter named after its length (`n`, `len`, `count`, `size`) is paired with the array before it. A call that segfaults the original ends this process, and the parent drops that input instead of the whole recording.*

**Functions:**
- `main` (line 22) `def main(argv)`
- `_pair` (line 69) `def _pair(args, params)` - *The same pairing the harness does: a pointer argument is a list, and a
length parameter is the length of the array before it.*
- `_to_c` (line 91) `def _to_c(ctypes, c_type, value, kept)` - *A recorded argument as the C value the original's signature wants.

`kept` holds the converted values of this call, so a length parameter can
be taken from the array before it.*
- `_element` (line 127) `def _element(ctypes, base, value)`
- `decode_c_string` (line 142) `def decode_c_string(data)` - *Bytes as the C harness prints them: valid UTF-8 kept, one U+FFFD per
byte that is not part of a valid sequence.*

#### `gate.py`
**Path:** `src/canything/gate.py`
**File Doc:** *`gate`: the checks a port must clear before it counts as done.  gate runs, in order: the build (with warnings counted), the diff (every recorded case matches, no known difference added since the last pass), the recording (not stale: the original did not change since record; not altered: every case still as recorded), held-out inputs (fresh calls from a new seed and recorded calls with one argument changed), the source checks (stubs left, `unsafe` audits in C: unchecked casts of recorded strings), and the size check. It prints each check with pass or fail and exits non-zero when any fails.*

**Classes:**
- `Check` (line 30) `class Check`

**Functions:**
- `gate` (line 44) `def gate(manifest, crate_dir, held_out, accept_known)`
- `_settings` (line 92) `def _settings(crate_dir)`
- `_check_recording` (line 102) `def _check_recording(manifest, crate_dir)`
- `_held_out` (line 131) `def _held_out(manifest, crate_dir, count, check, settings)`
- `_plain` (line 192) `def _plain(value)`
- `_check_source` (line 204) `def _check_source(crate_dir, check, accept_known, result)`
- `_check_size` (line 230) `def _check_size(manifest, crate_dir, check, settings)`
- `_finish` (line 247) `def _finish(checks, crate_dir)`
- `_now` (line 265) `def _now()`

**Methods:**
- `__init__` (line 31) `def __init__(self, name)`
- `fail` (line 36) `def fail(self, note)`
- `note` (line 40) `def note(self, text)`

#### `generate.py`
**Path:** `src/canything/generate.py`
**File Doc:** *Choosing inputs: the edge cases and traps a recording runs each function on.  The seed comes from the function's name, so recording again draws the same calls. Each parameter is filled from its declared type: strings get the empty string, case variants, separators, unicode, emoji and a BOM; numbers get the edges of doubles and integers; structured values get small objects, lists and a wrong-shaped value now and then so error paths are recorded too.*

**Classes:**
- `Param` (line 56) `class Param` - *A parameter as the generator reads it: a name and its source type.*

**Functions:**
- `split_type` (line 69) `def split_type(text)` - *Splits a union type at its top-level ``|`` or ``,``.*
- `base_of` (line 90) `def base_of(text)`
- `kind_of` (line 99) `def kind_of(text)`
- `generate` (line 137) `def generate(param_type, rng, traps)` - *One value of the declared type.*
- `wrong_shape` (line 175) `def wrong_shape(rng)`
- `cases_for` (line 179) `def cases_for(name, params, count, seed_extra)` - *`count` calls for one function: generated calls, then traps.*
- `pair_lengths` (line 208) `def pair_lengths(args, params)` - *A length parameter (`n`, `len`, `count`) takes the length of the array
before it, so a pointer and its length agree; a pointer gets a list.*
- `traps_for` (line 227) `def traps_for(param_type)`
- `traps_of` (line 231) `def traps_of(param_type)`
- `perturb` (line 242) `def perturb(args, rng)` - *A recorded call with one argument changed (for gate's held-out step).*

**Methods:**
- `__init__` (line 59) `def __init__(self, name, ts_type)`
- `from_manifest` (line 64) `def from_manifest(cls, param)`

#### `harness.py`
**Path:** `src/canything/harness.py`
**File Doc:** *Building and replaying the harness: `build`, `diff`, `bench`.  The crate's harness is compiled with `make` (the Makefile is generated by `bridge`), then every recorded case is written to its stdin as one JSON line and its answer read back. A port that crashes the harness on a case is restarted for the next one, and the case is answered as a panic.*

**Classes:**
- `Replayer` (line 43) `class Replayer`

**Functions:**
- `build` (line 25) `def build(crate_dir, quiet)`
- `replay` (line 129) `def replay(crate_dir, cases)`
- `diff` (line 145) `def diff(manifest, crate_dir, ignore_key_order, messages, float_tolerance, all_mismatches, group, show)`
- `_diff_json` (line 193) `def _diff_json(d)`
- `_json` (line 198) `def _json(value)` - *JSON for a report that may hold recorded values (RawNumber).*
- `_group_entries` (line 214) `def _group_entries(mismatches)`
- `_print_diff` (line 232) `def _print_diff(result, mismatches, all_mismatches, group, show)`
- `known_failures` (line 266) `def known_failures(crate_dir)`
- `bench` (line 285) `def bench(manifest, crate_dir, min_ms)` - *Times the recorded cases on the original and on the port (through the
harness, so the crossing is included).*
- `_replay_all` (line 322) `def _replay_all(crate_dir, calls)`
- `_time_calls` (line 331) `def _time_calls(run, min_ms)` - *Milliseconds per call, over enough rounds to reach min_ms.*
- `plain` (line 202) `def plain(v)`
- `apply` (line 61) `def apply()`

**Methods:**
- `__init__` (line 44) `def __init__(self, binary, cwd, timeout)`
- `_limit` (line 52) `def _limit(self)` - *Caps the harness's memory so a runaway port fails instead of
swapping the machine out.*
- `start` (line 69) `def start(self)`
- `_read_line` (line 75) `def _read_line(self)` - *The harness's next answer, or "" when it died or took too long.*
- `replays` (line 86) `def replays(self, case)` - *The port's answer for one recorded call.*
- `close` (line 116) `def close(self)`

#### `manifest.py`
**Path:** `src/canything/manifest.py`
**File Doc:** *What a repo holds and what to port first: units, exports, C signatures.  Reads a repository without running it or changing it. For each source file it finds the exported functions and classes, maps each parameter's type to the C type the port will take, and ranks the units by how much of the code depends on them. Python is read with ``ast``, C with a small declaration scanner, and Go and TypeScript/JavaScript with line-level heuristics.*

**Classes:**
- `Param` (line 36) `class Param`
- `Export` (line 47) `class Export`
- `Unit` (line 68) `class Unit`
- `Analysis` (line 82) `class Analysis`

**Functions:**
- `_prune` (line 99) `def _prune(dirpath, dirnames)` - *Skips hidden, vendored and generated folders (crates with a manifest).*
- `detect_language` (line 111) `def detect_language(root)`
- `analyze` (line 125) `def analyze(root, language)`
- `_read` (line 155) `def _read(path)`
- `c_type_for` (line 186) `def c_type_for(ts_type)` - *The C type a port parameter takes for a source-language type.*
- `is_native_c_type` (line 219) `def is_native_c_type(c_type)`
- `_annotation` (line 232) `def _annotation(node)`
- `_py_params` (line 255) `def _py_params(fn)`
- `_is_public` (line 276) `def _is_public(name)`
- `_python_unit` (line 280) `def _python_unit(rel, text)`
- `_strip_c_comments` (line 332) `def _strip_c_comments(text)`
- `_c_params` (line 337) `def _c_params(text)`
- `_canonical_c` (line 364) `def _canonical_c(text)` - *A C type as written: `const int*` -> `const int *`.*
- `pointee_of` (line 373) `def pointee_of(c_type)` - *The type a pointer points at, normalized (`const int *` -> `int`),
or None when the type is not a pointer.*
- `_c_unit` (line 383) `def _c_unit(rel, text)`
- `_go_unit` (line 414) `def _go_unit(rel, text)`
- `_ts_params` (line 454) `def _ts_params(text)`
- `_ts_unit` (line 482) `def _ts_unit(rel, text)`

**Methods:**
- `to_json` (line 42) `def to_json(self)`
- `to_json` (line 56) `def to_json(self)`
- `score` (line 77) `def score(self)`
- `unit_by_id` (line 88) `def unit_by_id(self, unit_id)`

#### `record.py`
**Path:** `src/canything/record.py`
**File Doc:** *Recording what the original does.  `record` loads the unit's original module (or compiles its C), calls every exported function on generated edge cases and on `--inputs` calls, and saves each answer as one line of `cases.jsonl`:  {"fn": "slugify", "args": ["A b"], "ok": "a-b"}  A call that threw is saved with its error class and message. `--from-tests` also records the calls the original's own test suite makes, `--again` repeats the last run with the same flags.*

**Classes:**
- `Recorder` (line 32) `class Recorder` - *Calls the original's functions and encodes their answers.*
- `_Worker` (line 113) `class _Worker` - *The original, running in a subprocess so a crash stays contained.*
- `_CInProcess` (line 216) `class _CInProcess` - *The C original loaded into this process with ctypes.*

**Functions:**
- `_package_root` (line 171) `def _package_root()`
- `_import_file` (line 175) `def _import_file(path)`
- `_load_c_library` (line 192) `def _load_c_library(manifest, crate_dir)` - *Builds the C original as a shared library (once) and loads it.*
- `_ctype_of` (line 248) `def _ctype_of(ctypes, c_type)`
- `record` (line 277) `def record(manifest, crate_dir, count, inputs, again, from_tests, test_command, allow_dropped)`
- `_unrecordable` (line 343) `def _unrecordable(case)`
- `_from_tests` (line 353) `def _from_tests(manifest, command)` - *Records the calls the original's own tests make to the unit's functions.

Runs the test command in this process (so the calls can be seen) with a
profile hook that saves every call into a function defined in the unit.*
- `_write_cases` (line 416) `def _write_cases(crate_dir, rows)`
- `_saved_invocation` (line 425) `def _saved_invocation(crate_dir)`
- `_runtime_identity` (line 435) `def _runtime_identity(manifest)`
- `_now` (line 445) `def _now()`
- `read_cases` (line 451) `def read_cases(crate_dir)`
- `profile` (line 370) `def profile(frame, event, arg)`

**Methods:**
- `__init__` (line 35) `def __init__(self, manifest, crate_dir)`
- `load` (line 44) `def load(self)`
- `load_in_process` (line 55) `def load_in_process(self)` - *Loads the original into this process, for timing: no memory or CPU
limits, and a crash takes the caller down with it.*
- `close` (line 66) `def close(self)`
- `call` (line 72) `def call(self, name, args, kwargs)`
- `__init__` (line 116) `def __init__(self, path, crate)`
- `start` (line 121) `def start(self)`
- `call` (line 134) `def call(self, case)` - *The answer to one call, or None when the worker died on it.*
- `close` (line 157) `def close(self)`
- `__init__` (line 219) `def __init__(self, manifest, crate_dir)`
- `load` (line 225) `def load(self)`
- `call` (line 231) `def call(self, name, args)`

#### `selftest.py`
**Path:** `src/canything/selftest.py`
**File Doc:** *`selftest`: checks the checking.  Builds a scratch crate from a tiny built-in original, records it, then writes a correct port and several wrong ones and requires `diff`/`gate` to pass the correct port and refuse each wrong one. A checker that passes a wrong port is worse than no checker, so this runs on demand and in CI.*

**Functions:**
- `selftest` (line 89) `def selftest(verbose)`

#### `values.py`
**Path:** `src/canything/values.py`
**File Doc:** *Marker helpers for values JSON cannot hold.  A recording line is JSON, with one-key objects standing in for the values JSON lacks: ``{"$undefined": true}``, ``{"$num": "NaN"}``, ``{"$bigint": "123"}``, ``{"$int": "123"}``, ``{"$bytes": [...]}``, ``{"$object": {...}}``. This module names the markers the C runtime and the harness understand.*

**Functions:**
- `is_marker` (line 36) `def is_marker(value)` - *True when value is a one-key object naming a known marker.*
- `undefined` (line 45) `def undefined()`
- `number` (line 49) `def number(text)`
- `kind` (line 53) `def kind(value)` - *A short name for the kind of a decoded value: the marker's name, or JSON's.*

#### `worker.py`
**Path:** `src/canything/worker.py`
**File Doc:** *The worker: runs one original call in a subprocess and prints its answer.  `record` starts one worker per unit and writes one call line at a time to its stdin; the worker imports the original once and answers each call on stdout:  {"fn": "slugify", "args": ["A b"], "ok": "a-b"}  A call that crashes the process (a segfault, a runaway allocation) is seen by the parent as a dead worker and reported as a dropped input instead of ending the recording.*

**Functions:**
- `_limit_resources` (line 23) `def _limit_resources()` - *Caps one call's memory and CPU so a runaway input fails instead of
taking the machine: the recording keeps the failure and moves on.*
- `main` (line 39) `def main(argv)`

#### `test_canything.py`
**Path:** `tests/test_canything.py`
**File Doc:** *Tests for canything: the codec, the comparison, the generator and the loop.  Run with `pytest` (or `python -m pytest tests`).*

**Functions:**
- `test_raw_numbers_round_trip` (line 25) `def test_raw_numbers_round_trip()`
- `test_raw_number_keeps_what_python_loses` (line 30) `def test_raw_number_keeps_what_python_loses()`
- `test_encode_markers` (line 36) `def test_encode_markers()`
- `test_decode_markers` (line 44) `def test_decode_markers()`
- `_opts` (line 55) `def _opts()`
- `test_numbers_match_by_value` (line 59) `def test_numbers_match_by_value()`
- `test_float_tolerance` (line 64) `def test_float_tolerance()`
- `test_nan_and_negative_zero` (line 70) `def test_nan_and_negative_zero()`
- `test_key_order` (line 76) `def test_key_order()`
- `test_error_class_must_match` (line 82) `def test_error_class_must_match()`
- `test_error_text_under_messages` (line 90) `def test_error_text_under_messages()`
- `test_returned_where_recorded_threw` (line 97) `def test_returned_where_recorded_threw()`
- `test_grouping_folds_indexes` (line 103) `def test_grouping_folds_indexes()`
- `_param` (line 113) `def _param(name, ty)`
- `test_generator_is_deterministic` (line 117) `def test_generator_is_deterministic()`
- `test_generator_pairs_lengths_with_arrays` (line 126) `def test_generator_pairs_lengths_with_arrays()`
- `test_generator_avoids_duplicates` (line 133) `def test_generator_avoids_duplicates()`
- `test_perturb_changes_one_argument` (line 139) `def test_perturb_changes_one_argument()`
- `_write` (line 150) `def _write(path, text)`
- `test_analyze_python` (line 156) `def test_analyze_python(tmp_path)`
- `test_analyze_c` (line 178) `def test_analyze_c(tmp_path)`
- `demo` (line 227) `def demo(tmp_path_factory)`
- `test_bridge_writes_the_crate` (line 238) `def test_bridge_writes_the_crate(demo)`
- `test_harness_builds` (line 245) `def test_harness_builds(demo)`
- `test_diff_fails_on_stubs` (line 252) `def test_diff_fails_on_stubs(demo)`
- `test_diff_passes_on_a_correct_port` (line 262) `def test_diff_passes_on_a_correct_port(demo)`
- `test_gate_passes_on_a_correct_port` (line 272) `def test_gate_passes_on_a_correct_port(demo)`
- `test_gate_catches_a_wrong_port` (line 280) `def test_gate_catches_a_wrong_port(demo)`
- `test_recorded_cases_replay` (line 288) `def test_recorded_cases_replay(demo)`

### SH (1 files)

#### `install.sh`
**Path:** `install.sh`

*No symbols extracted*
