# Contributing (local preview)

Use Python 3.11+ in an isolated environment. Run:
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 scripts/check_release.py
```
Edit canonical knowledge under knowledge/ and regenerate skill references with `python3 scripts/sync_skill.py`. Add tests for behavior, not just happy paths. Do not submit cluster jobs in unit tests. Do not add credentials or private data. Record compatibility and evidence in docs/VALIDATION.md. Keep version fields aligned. Contributions are licensed under MIT; do not include private research material.
