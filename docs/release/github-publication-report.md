# GitHub initial publication report

**Status:** `PUBLICATION_PASSED_WITH_WARNINGS`

**Date:** 2026-12-14

**Repository:** [xue1long/codex-chatgpt-collaboration](https://github.com/xue1long/codex-chatgpt-collaboration)

**Project:** Codex ChatGPT Collaboration

The initial publication was pushed to the requested repository's `main` branch. The project, license, test, file-integrity, and security gates passed. The warnings at the end identify host and Browser work that remains unverified.

## Project and delivered behavior

The project packages a Codex Skill for controlled task-based ChatGPT collaboration. Ordinary local work stays on `local_only`; an explicit ChatGPT request selects `chatgpt_web`; disclosure authorization remains a separate gate. The package documents task identity, canonical composer content, guarded `SEND_UNKNOWN` recovery, and response capture.

Included implementation consists of the Skill package, `composer_contract.py`, the read-only pattern helper `audit_context.py`, a project runtime mirror, a mirror synchronization/check tool, and local unit/contract tests. There is no Bridge Runtime, independent communication service, deterministic router, Browser driver, or persistent Journal.

## Directory and asset changes

The canonical package remains at `skills/codex-chatgpt-collaboration/`; its files were not moved or rewritten. The already-present `.codex/skills/codex-chatgpt-collaboration/` runtime copy was retained as a project-scoped mirror and is now checked byte-for-byte against the canonical package. The release adds one-way synchronization with manual review for stale runtime files.

The release adds root project guidance, architecture and protocol overviews, development and testing guides, source provenance, a roadmap, and sanitized R4-A.1/R4-B history summaries. The supplied R4-B source report, which contained machine paths and internal test identifiers, was kept in the local preservation snapshot and excluded from the public tree. No caches, environments, authentication files, logs, or unrelated worktrees were included.

The public repository contains 41 tracked files after this report was added:

| Asset | Count |
|---|---:|
| Canonical Skill package files | 9 |
| Project runtime mirror files | 9 |
| Python files, including tests and sync helper | 8 |
| Test files | 3 |
| YAML metadata files | 2 |
| Markdown files, including Skill instructions and references | 27 |

## R3.1 baseline file integrity

The six files recorded by the R4-A comparison were re-hashed. Five remain byte-identical to that baseline. `README.md` was intentionally expanded and restructured as the public project entry point; routing meaning remains covered by the existing contract tests.

| File | Recorded baseline SHA-256 | Published SHA-256 | Result |
|---|---|---|---|
| `README.md` | `7AE5E0AB8B49185B71C4B19D7C0975CBFEC418A0188B8A366FD6D5589754A094` | `E1FA2A1F2D8B4479C2E50E08085A3FF4068C42F1EABD3F3D66A384DAD79BF4B4` | Updated for public project documentation |
| `skills/codex-chatgpt-collaboration/SKILL.md` | `6D2EC1A6EA8BF5FEFB684F314E04D0FBF5C67134CE09BF87187A9E7F22D54BF1` | `6D2EC1A6EA8BF5FEFB684F314E04D0FBF5C67134CE09BF87187A9E7F22D54BF1` | Unchanged |
| `skills/codex-chatgpt-collaboration/agents/openai.yaml` | `36EFF5B723B65E13067F1CF2BAAF32130ECF8B18380B421B357729FFCBF02A70` | `36EFF5B723B65E13067F1CF2BAAF32130ECF8B18380B421B357729FFCBF02A70` | Unchanged |
| `skills/codex-chatgpt-collaboration/references/workflow.md` | `FF6A2FAA92FF0D81EB26A39F0C53712558659C03838D629F27A533BEE0AB0F5D` | `FF6A2FAA92FF0D81EB26A39F0C53712558659C03838D629F27A533BEE0AB0F5D` | Unchanged |
| `skills/codex-chatgpt-collaboration/references/security-boundary.md` | `C4A71245158652D2E1ECC6AD71EBBF6D4FE079D1D5DFB11F8641405EFFB7A9A6` | `C4A71245158652D2E1ECC6AD71EBBF6D4FE079D1D5DFB11F8641405EFFB7A9A6` | Unchanged |
| `tests/test_skill_contract.py` | `9B8CBB10103B008AEBC3BB669AE7A860FDADE40F86E2F01941D3CE05088C4508` | `9B8CBB10103B008AEBC3BB669AE7A860FDADE40F86E2F01941D3CE05088C4508` | Unchanged |

## Upstream and license

- Skill base: [AlexZander-666/codex-chatgpt-collaboration-skill](https://github.com/AlexZander-666/codex-chatgpt-collaboration-skill), commit `2d6fb4aed314411db70e749594269d8f2bfbae10`.
- Prompt source: [manwithshit/codex-chatgpt-collaboration-prompt](https://github.com/manwithshit/codex-chatgpt-collaboration-prompt), commit `21c1b57a52ba8841d302ad2057f791ddb074142f`.
- Both relevant upstream licenses are MIT. The original Skill license names both upstream copyright holders; the prompt license retains its author notice. The repository's `LICENSE` and `NOTICE` preserve these attributions.
- No other third-party code, vendored package, or binary is included. The Python tools use only the standard library.

The source Git history contained six commits through the pinned Skill base. That history was preserved as the parent history of the initial release; the empty destination repository was not force-overwritten.

## Test and install results

- Existing suite preserved: 44 Skill contract tests and 18 composer contract tests.
- Added one project layout test for source/runtime mirror equality.
- Final local run: **63/63 tests passed** using `python -B -m unittest discover -s tests -v`.
- Runtime mirror: **9/9 files match** after sync and check.
- `skill-creator` quick validator: canonical package and isolated installed copy both valid.
- Isolated install copy: all 9 package files matched by SHA-256.
- Markdown check: 27 files and no broken local links.
- `git diff --check`: passed before commit.

These are local contract and package checks. They are not evidence of future host discovery or a live Browser run.

## Security and public content review

- Gitleaks 8.30.1 was obtained from its official release and its archive SHA-256 matched the published checksum.
- Gitleaks found no leaks in the final publication tree or the 8-commit history after the report commit.
- The bundled `audit_context.py` gate returned `PASS` with no findings for the final 41-file tree. This helper is supplementary and is not treated as a trusted secret scanner.
- Public documentation was checked for machine-specific absolute paths and source-report test identifiers; none were found.
- The package retains `.codex/skills/` while excluding local authentication/session files, environments, bytecode, caches, and logs.
- The new commit uses the repository owner's GitHub noreply identity, avoiding the machine-local Git email.

Scanner results are pattern-based evidence, not proof against every possible secret or privacy issue.

## Git publication and remote verification

| Field | Result |
|---|---|
| Publish remote | `github-publish` → `https://github.com/xue1long/codex-chatgpt-collaboration.git` |
| Existing upstream remote | `origin` remains `https://github.com/AlexZander-666/codex-chatgpt-collaboration-skill.git` |
| Local publication branch | `release/github-initial-publication` |
| Published branch | `main` |
| Initial content commit | `c372f446963d4223b406f251c74bf0c9d645dc73` |
| Push | Successful; created `main` in the previously empty destination |
| Remote fetch verification | The initial content push matched at 40 paths; a second push of this report was fetched and compared with local `HEAD` at 41 paths |
| Remote tree review | No cache, environment, bytecode, log, or raw internal R4-B report paths found |

The publication remote is configured only for the release worktree. The existing upstream URL was not changed. No force push, visibility change, or unrelated repository operation was performed.

## Current feature and verification boundaries

| Capability | Current status |
|---|---|
| Skill package and metadata | Present; package validator passed |
| Explicit invocation | Documented; actual host invocation not verified in this release run |
| Implicit Skill selection | Metadata allows the host to consider the Skill; selection is conditional and not verified |
| Local-first and explicit ChatGPT route policy | Documented and covered by contract tests; not a deterministic host router |
| Disclosure Gate | Documented and covered by contract tests; local files still require task-specific authorization |
| Browser workflow | Procedural Skill instructions; relies on the active host Browser-control surface |
| Canonical message identity and composer checks | Implemented in the local helper and covered by unit tests |
| `SEND_UNKNOWN` and guarded recovery | Documented and contract-tested; no current live recovery E2E is claimed |
| Reply capture | Completion requirements are documented; the current R4-B response-capture E2E is not complete |
| Persistent Journal | Not implemented; deferred |

## Warnings and open work

- R4-A.1 Desktop discovery and runtime remain `NOT_VERIFIED` because the available record lacked an observable Desktop inspection surface.
- A fresh R4-B Browser E2E, including a new task epoch and complete response-capture evidence, remains outstanding. The 2026-08-07 practical-validation record is historical and does not satisfy that acceptance.
- Formal R4-C deployment acceptance and host implicit-selection validation remain open.
- Separate R0/R1, R2, R3, and R3.1 reports were not present in the inspected project tree. Their available outcomes are indexed without fabricating missing reports.

These open items do not block publication of the verified Skill package and its documentation; they remain explicit follow-up work in [the roadmap](../development/roadmap.md).
