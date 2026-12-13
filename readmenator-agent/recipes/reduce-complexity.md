# Recipe: Reduce File Complexity

Target hotspot: `src/canything/record.py`
(complexity 0.4, centrality 1.0)

1. Read dependents: `grep -n 'src/canything/record.py' readmenator-agent/ARCHITECTURE*.md`
2. Extract functions/classes into new files in the same subsystem
3. Update imports
4. Regenerate: `readmenator .`
