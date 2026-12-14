# Development guide

## Requirements

- Windows PowerShell and Python 3.10 or newer are supported for the documented commands.
- The Python package and tests use only the standard library. There is no `requirements.txt` or build backend because no third-party runtime dependency is present.
- Live Browser collaboration additionally requires a compatible Codex host Browser-control surface and an authenticated ChatGPT session. Those are runtime prerequisites, not Python dependencies.

## Checkout and test

Run commands from the repository root:

```powershell
python -B -m unittest discover -s tests -v
python -B scripts/sync_skill_runtime.py --check
```

`-B` prevents Python from writing bytecode caches during these checks. Tests are local and do not open a browser or send external messages.

## Skill package and runtime mirror

`skills/codex-chatgpt-collaboration` is the canonical package used by tests and documented for installation. `.codex/skills/codex-chatgpt-collaboration` is the project-scoped runtime mirror. The source and mirror must contain the same files with identical bytes.

After editing the canonical package, review the change and then run:

```powershell
python -B scripts/sync_skill_runtime.py --sync
python -B scripts/sync_skill_runtime.py --check
```

The sync command refuses to remove stale files from the managed runtime copy. If it reports stale files, inspect them before removing them from that exact mirror. Never run a broad recursive delete or overwrite a user's separate daily Skill installation as part of project maintenance.

To install in another repository, copy only the canonical Skill package into that repository's `.codex/skills/codex-chatgpt-collaboration` directory. Verify the resulting Skill list in the target host; the presence of a directory alone does not prove host discovery.

## Updating upstream

Review the upstream sources listed in `upstream-sources.md`. Compare changes against the pinned base commit, preserve copyright and license notices, and map any accepted change to the canonical package. Do not replace local-first routing, disclosure authorization, or guarded recovery merely to match upstream behavior. Run the full test suite and update source notes when accepting upstream content.

## Release workflow

1. Work in a dedicated branch or worktree and preserve dirty user changes.
2. Review the staged file list, license attribution, local paths, and secret-scan results.
3. Synchronize and verify the runtime mirror.
4. Run tests, `git diff --check`, and the documented install check.
5. Confirm the exact remote and its history before the first push. Never force-push over remote work.
6. Record the commit and remote verification in `docs/release/github-publication-report.md`.

See [the test strategy](../testing/test-strategy.md), [upstream notes](upstream-sources.md), the [development history](history/README.md), and the [publication report](../release/github-publication-report.md).
