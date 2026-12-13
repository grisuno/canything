# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `src/canything/casvals.py` (score: 15.10, imported by 7 files)
- `src/canything/record.py` (score: 12.80, imported by 3 files)
- `src/canything/bridge.py` (score: 11.90, imported by 4 files)
- `example/c/textutil-py-c/cas.c` (score: 8.80)
- `src/canything/runtime/cas.c` (score: 8.80)
- `example/c/textutil-py-c/cas.h` (score: 8.00, imported by 2 files)
- `src/canything/harness.py` (score: 8.00)
- `src/canything/gate.py` (score: 7.30)
- `example/c/textutil-py-c/port.h` (score: 6.40, imported by 2 files)
- `src/canything/runtime/cas.h` (score: 6.00, imported by 1 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `src/canything/casvals.py` -- 7 direct, 8 total dependents
- `src/canything/manifest.py` -- 1 direct, 5 total dependents
- `example/c/textutil-py-c/cas.h` -- 2 direct, 4 total dependents
- `src/canything/bridge.py` -- 4 direct, 4 total dependents
- `src/canything/cworker.py` -- 1 direct, 3 total dependents
- `src/canything/record.py` -- 3 direct, 3 total dependents
- `example/c/textutil-py-c/port.h` -- 2 direct, 2 total dependents
- `src/canything/runtime/cas.h` -- 1 direct, 1 total dependents

## Hotspots (complexity + centrality)

- `src/canything/record.py` -- complexity: 0.4, centrality: 1.0, combined: 0.8
- `example/c/textutil-py-c/cas.c` -- complexity: 1.0, centrality: 0.3, combined: 0.6
- `src/canything/runtime/cas.c` -- complexity: 1.0, centrality: 0.3, combined: 0.6
- `src/canything/harness.py` -- complexity: 0.3, centrality: 0.7, combined: 0.5
- `src/canything/gate.py` -- complexity: 0.2, centrality: 0.6, combined: 0.4
- `src/canything/bridge.py` -- complexity: 0.3, centrality: 0.5, combined: 0.4
- `src/canything/casvals.py` -- complexity: 0.2, centrality: 0.5, combined: 0.4
- `example/c/textutil-py-c/cas.h` -- complexity: 0.6, centrality: 0.2, combined: 0.3
- `src/canything/compare.py` -- complexity: 0.3, centrality: 0.4, combined: 0.3
- `src/canything/manifest.py` -- complexity: 0.4, centrality: 0.3, combined: 0.3

## Dependency Cycles

Circular dependencies. Refactor to break the cycle.

- `src/canything/cworker.py` -> `src/canything/record.py` -> `src/canything/cworker.py`
