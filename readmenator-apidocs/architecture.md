# canything Architecture and Execution Flows

[Back to index](index.md)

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
