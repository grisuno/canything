# Recipe: Fix a Dependency Cycle

Target cycle: `src/canything/cworker.py` -> `src/canything/record.py` -> `src/canything/cworker.py`

1. Read the imports between these files: `grep -n '^import\|^from\|#include' src/canything/cworker.py`, `grep -n '^import\|^from\|#include' src/canything/record.py`
2. Move the shared symbols into a new leaf module both sides import
3. Verify: `readmenator . && grep -c 'Dependency Cycles' readmenator-agent/GOTCHAS.md`
