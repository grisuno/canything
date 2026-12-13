```mermaid
graph LR
    src_canything_record["src/canything: record"]
    example_c_textutil_py_c["example/c/textutil-py-c"]
    src_canything_compare["src/canything: compare"]
    src_canything_runtime["src/canything/runtime"]
    src_canything_record -- "calls into" --> src_canything_compare
    src_canything_compare -- "calls into" --> src_canything_record
    src_canything_runtime -- "calls into" --> example_c_textutil_py_c
```

## Details

Static architecture map of 25 files (c, h, py, sh) in 4 components: src/canything: record, example/c/textutil-py-c, src/canything: compare, src/canything/runtime. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### src/canything: record (1)

src/canything: record groups 6 files (py) around Param, to_json, Export, to_json, Unit. A bridge: a C crate that loads the original's exports and holds the port.

**Related Classes/Methods**:

- <a href="../src/canything/manifest.py#L36-L41">src/canything/manifest.py::Param</a>
- <a href="../src/canything/manifest.py#L42-L46">src/canything/manifest.py::to_json</a>
- <a href="../src/canything/manifest.py#L47-L55">src/canything/manifest.py::Export</a>
- <a href="../src/canything/manifest.py#L56-L67">src/canything/manifest.py::to_json</a>
- <a href="../src/canything/manifest.py#L68-L76">src/canything/manifest.py::Unit</a>
- <a href="../src/canything/manifest.py#L77-L81">src/canything/manifest.py::score</a>
- <a href="../src/canything/manifest.py#L82-L87">src/canything/manifest.py::Analysis</a>
- <a href="../src/canything/manifest.py#L88-L98">src/canything/manifest.py::unit_by_id</a>

### example/c/textutil-py-c (2)

example/c/textutil-py-c groups 5 files (c, h) around CAS_H, CasCtx, CasCtx, cas_ctx_new, cas_ctx_user. arena_check: }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena...

**Related Classes/Methods**:

- <a href="../example/c/textutil-py-c/cas.h#L19-L24">example/c/textutil-py-c/cas.h::CAS_H</a>
- <a href="../example/c/textutil-py-c/cas.h#L25-L28">example/c/textutil-py-c/cas.h::CasCtx</a>
- <a href="../example/c/textutil-py-c/cas.h#L29-L31">example/c/textutil-py-c/cas.h::CasCtx</a>
- <a href="../example/c/textutil-py-c/cas.h">example/c/textutil-py-c/cas.h::cas_ctx_new</a>
- <a href="../example/c/textutil-py-c/cas.h#L33-L35">example/c/textutil-py-c/cas.h::cas_ctx_user</a>
- <a href="../example/c/textutil-py-c/cas.h#L36-L39">example/c/textutil-py-c/cas.h::cas_call</a>
- <a href="../example/c/textutil-py-c/cas.h#L40-L41">example/c/textutil-py-c/cas.h::cas_argc</a>
- <a href="../example/c/textutil-py-c/cas.h#L42-L43">example/c/textutil-py-c/cas.h::cas_fn</a>

### src/canything: compare (3)

src/canything: compare groups 5 files (py) around RawNumber, __init__, value, __eq__, __repr__. A faithful value for a recording: JSON plus the markers it cannot hold.

**Related Classes/Methods**:

- <a href="../src/canything/casvals.py#L20-L24">src/canything/casvals.py::RawNumber</a>
- <a href="../src/canything/casvals.py#L25-L28">src/canything/casvals.py::__init__</a>
- <a href="../src/canything/casvals.py#L29-L37">src/canything/casvals.py::value</a>
- <a href="../src/canything/casvals.py#L38-L42">src/canything/casvals.py::__eq__</a>
- <a href="../src/canything/casvals.py#L43-L46">src/canything/casvals.py::__repr__</a>
- <a href="../src/canything/casvals.py#L47-L51">src/canything/casvals.py::JsonObject</a>
- <a href="../src/canything/casvals.py#L52-L56">src/canything/casvals.py::loads</a>
- <a href="../src/canything/casvals.py#L57-L60">src/canything/casvals.py::dumps</a>

### src/canything/runtime (4)

src/canything/runtime groups 2 files (c, h) around CAS_H, CasCtx, CasCtx, cas_ctx_new, cas_ctx_user. arena_check: }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena...

**Related Classes/Methods**:

- <a href="../src/canything/runtime/cas.h#L19-L24">src/canything/runtime/cas.h::CAS_H</a>
- <a href="../src/canything/runtime/cas.h#L25-L28">src/canything/runtime/cas.h::CasCtx</a>
- <a href="../src/canything/runtime/cas.h#L29-L31">src/canything/runtime/cas.h::CasCtx</a>
- <a href="../src/canything/runtime/cas.h">src/canything/runtime/cas.h::cas_ctx_new</a>
- <a href="../src/canything/runtime/cas.h#L33-L35">src/canything/runtime/cas.h::cas_ctx_user</a>
- <a href="../src/canything/runtime/cas.h#L36-L39">src/canything/runtime/cas.h::cas_call</a>
- <a href="../src/canything/runtime/cas.h#L40-L41">src/canything/runtime/cas.h::cas_argc</a>
- <a href="../src/canything/runtime/cas.h#L42-L43">src/canything/runtime/cas.h::cas_fn</a>
