# Second Brain

*Last synthesized: 2026-12-13 | 25 files | 5 concept pages | offline, zero tokens*

> Raw sources -> readmenator wiki -> links (Karpathy LLM Wiki Pattern, deterministic).
> Start here, then open one community page. Prefer grep over full reads.

## Vault Overview

The codebase centres on `casvals.py`, `record.py`, `bridge.py`. Architecturally it is 2 layers, dominant utility (24 files) across 5 import-based communities. Recorded risk surface: 0 security findings and 1 dependency cycles.

Surprising tissue lives between src/canything: record, example/c/textutil-py-c, src/canything: compare: 1 extracted cross-community imports and 14 inferred bridges. Follow `connections.json` sorted by strength before refactoring.

Open work clusters around documentation (80% file coverage), 0 security findings, 12 taint paths, and 5 suggested exploration questions in `queries.md`.

## Stats

| Metric | Value |
|--------|-------|
| Files | 25 |
| Symbols | 438 |
| Resolved imports | 26 |
| Languages | c, h, py, sh |
| Communities | 5 |
| Doc coverage | 80% (20/25 files) |
| Security findings | 0 |
| Estimated read cost | ~8066 tokens (chars/4, offline so $0) |

## Reading Order

1. Skim Stats and God Nodes below for blast radius.
2. Open the largest community page first, then follow Connections.
3. Use `queries.md` for the next question; log the answer there.

```
grep -rn '<keyword>' index.md community_*.md
readmenator query "<question>" --target canything
```

## Concept Wiki

- [src/canything: record (6 files, cohesion 0.73)](./community_0_src_canything_record.md)
- [example/c/textutil-py-c (5 files, cohesion 1.00)](./community_1_example_c_textutil_py_c.md)
- [src/canything: compare (5 files, cohesion 0.57)](./community_2_src_canything_compare.md)
- [src/canything/runtime (2 files, cohesion 1.00)](./community_3_src_canything_runtime.md)
- [orphans (7 files, cohesion 0.00)](./community_4_orphans.md)

## God Nodes

| File | Score |
|------|-------|
| `src/canything/casvals.py` | 15.1 |
| `src/canything/record.py` | 12.8 |
| `src/canything/bridge.py` | 11.9 |
| `example/c/textutil-py-c/cas.c` | 8.8 |
| `src/canything/runtime/cas.c` | 8.8 |

## Strongest Connections

- 0 -> 2: depends_on (strength 0.9, EXTRACTED)
- 1 -> 3: duplicates (strength 0.76, INFERRED)
- 0 -> 2: bridges (strength 0.7, INFERRED)
- 2 -> 0: bridges (strength 0.6, INFERRED)
- 2 -> 0: bridges (strength 0.6, INFERRED)
- 2 -> 0: bridges (strength 0.6, INFERRED)
- 0 -> 2: bridges (strength 0.6, INFERRED)
- 0 -> 1: shares_context (strength 0.5, INFERRED)
- 0 -> 3: shares_context (strength 0.5, INFERRED)
- 0 -> 4: shares_context (strength 0.5, INFERRED)

## Navigation Tips

- Obsidian Graph View works: every community page links back here.
- `connections.json` is machine-readable for GraphRAG pipelines.
- `REPORT.md` states what was extracted vs inferred and current limits.
- Regenerate offline: `readmenator . --rebuild` (no network, no tokens).
