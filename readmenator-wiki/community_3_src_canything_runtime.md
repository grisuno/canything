# src/canything/runtime

*Community 3 | 2 files | cohesion 1.00*

## Definition

This community groups 2 file(s) rooted at `src/canything/runtime` with dominant language c (cohesion 1.00). Central symbols: `ArenaEntry`, `Buf`, `CAS_GUARD`, `CAS_GUARD_BYTE`, `CAS_H`, `CAS_MAX_DEPTH`, `CasCtx`, `CasValue`. Core file: `src/canything/runtime/cas.c` (68 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/canything/runtime/cas.c` | c | utility | 68 | no |
| `src/canything/runtime/cas.h` | h | utility | 40 | no |

## Key Symbols

- `Buf` (struct, `src/canything/runtime/cas.c:17`)
- `buf_init` (function, `src/canything/runtime/cas.c:23`) `static void buf_init(Buf *b)`
- `buf_free` (function, `src/canything/runtime/cas.c:29`) `static void buf_free(Buf *b)`
- `buf_grow` (function, `src/canything/runtime/cas.c:34`) `static int buf_grow(Buf *b, size_t extra)`
- `buf_putn` (function, `src/canything/runtime/cas.c:46`) `static int buf_putn(Buf *b, const char *s, size_t n)`
- `buf_puts` (function, `src/canything/runtime/cas.c:54`) `static int buf_puts(Buf *b, const char *s)`
- `buf_putc` (function, `src/canything/runtime/cas.c:56`) `static int buf_putc(Buf *b, char c)`
- `buf_printf` (function, `src/canything/runtime/cas.c:58`) `static int buf_printf(Buf *b, const char *fmt, ...)`
- `CAS_GUARD` (macro, `src/canything/runtime/cas.c:83`) `#define CAS_GUARD`
- `CAS_GUARD_BYTE` (macro, `src/canything/runtime/cas.c:84`) `#define CAS_GUARD_BYTE`
- `ArenaEntry` (struct, `src/canything/runtime/cas.c:86`)
- `CasCtx` (struct, `src/canything/runtime/cas.c:92`)
- `arena_free` (function, `src/canything/runtime/cas.c:105`) `static void arena_free(CasCtx *ctx)`
- `arena_check` (function, `src/canything/runtime/cas.c:117`) `static const char *arena_check(CasCtx *ctx)` - }; static void arena_free(CasCtx *ctx) { ArenaEntry *e = ctx->arena; while (e) { ArenaEntry *next =
- `cas_ctx_new` (function, `src/canything/runtime/cas.c:128`) `CasCtx *cas_ctx_new(void *user)`
- `cas_ctx_user` (function, `src/canything/runtime/cas.c:137`) `void *cas_ctx_user(CasCtx *ctx)`
- `cas_alloc` (function, `src/canything/runtime/cas.c:139`) `void *cas_alloc(CasCtx *ctx, size_t n)`
- `cas_dupn` (function, `src/canything/runtime/cas.c:155`) `char *cas_dupn(CasCtx *ctx, const char *text, size_t len)`
- `cas_dup` (function, `src/canything/runtime/cas.c:163`) `char *cas_dup(CasCtx *ctx, const char *text)`
- `cas_take` (function, `src/canything/runtime/cas.c:168`) `const char *cas_take(CasCtx *ctx, const void *text, size_t len)`
- `CAS_MAX_DEPTH` (macro, `src/canything/runtime/cas.c:178`) `#define CAS_MAX_DEPTH`
- `Parser` (struct, `src/canything/runtime/cas.c:180`)
- `skip_ws` (function, `src/canything/runtime/cas.c:186`) `static void skip_ws(Parser *ps)`
- `hex4` (function, `src/canything/runtime/cas.c:192`) `static int hex4(Parser *ps, unsigned *out)`
- `put_utf8` (function, `src/canything/runtime/cas.c:207`) `static size_t put_utf8(char *dst, unsigned cp)`
- `dup_n` (function, `src/canything/runtime/cas.c:230`) `static char *dup_n(const char *s, size_t n)`
- `parse_string_raw` (function, `src/canything/runtime/cas.c:238`) `static char *parse_string_raw(Parser *ps, size_t *len_out)`
- `value_new` (function, `src/canything/runtime/cas.c:316`) `static CasValue *value_new(CasKind kind)`
- `push_item` (function, `src/canything/runtime/cas.c:322`) `static int push_item(CasValue *v, size_t *cap, CasValue item, char *key)`
- `parse_value` (function, `src/canything/runtime/cas.c:341`) `static CasValue *parse_value(Parser *ps, int depth)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 1
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] duplicates community 1 <-> 3 (strength 0.76): Inferred duplicated scope: communities 1 and 3 share 70 symbols (Jaccard 0.90), e.g. `ArenaEntry`, `Buf`, `CAS_GUARD`, `CAS_GUARD_BYTE`, `CAS_H`, `CAS_MAX_DEPTH`. Candidate for consolidation.
- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (src/canything: record) and community 3 (src/canything/runtime).
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (layer utility) with no import path between community 2 (src/canything: compare) and community 3 (src/canything/runtime).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 3 (src/canything/runtime) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 2 file(s) lack file-level docs (e.g. `src/canything/runtime/cas.c`)? What purpose do they serve?
- What would break if the most connected file in src/canything/runtime changed?
- Should src/canything/runtime be split, given cohesion 1.00?

## Sources

- `src/canything/runtime/cas.c`
- `src/canything/runtime/cas.h`
