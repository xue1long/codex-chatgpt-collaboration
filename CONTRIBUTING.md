# Contributing

Keep changes focused and preserve the documented route, disclosure, message-integrity, and recovery contracts. Do not claim host or Browser behavior that has not been observed.

Before submitting a change, from the repository root run:

```powershell
python -B -m unittest discover -s tests -v
python -B scripts/sync_skill_runtime.py --check
git diff --check
```

If a canonical Skill file changes, review its references and tests, then synchronize the project runtime mirror with `python -B scripts/sync_skill_runtime.py --sync`. Inspect stale mirror files manually; the sync helper does not delete them. Preserve all upstream copyright and license notices. Do not include credentials, private conversation records, local environment paths, or unrelated user work.
