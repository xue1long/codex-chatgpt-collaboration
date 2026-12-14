# Codex ChatGPT Collaboration

**Codex ChatGPT Collaboration** is a Codex Skill for controlled, task-based collaboration with ChatGPT. It keeps ordinary work local and provides a documented Browser workflow for tasks where the user requests ChatGPT or outside research and independent review materially help.

The project packages a Skill and two small Python helpers. It does not provide a standalone Bridge Runtime, communication service, deterministic router, or Browser driver. The host decides whether a Skill is discovered or selected; the Skill describes the collaboration procedure once selected.

普通任务由 Codex 本地完成。用户明确要求 ChatGPT 时，优先进入外部协作流程；实际披露仍须通过授权门禁。

## Goals

- Keep ordinary coding, search, tests, and other locally answerable tasks on the `local_only` route.
- Honor an explicit request to consult ChatGPT by selecting `chatgpt_web`, while keeping route selection separate from permission to disclose local information.
- Require a disclosure check before external transmission and explicit approval for local files or repository-derived context.
- Preserve task identity and canonical message content, and require exactly-once visible delivery evidence.
- Treat ambiguous sends as `SEND_UNKNOWN`; inspect the original conversation and use guarded recovery instead of blindly resending.
- Fail closed when input, authorization, delivery, or response completion cannot be verified.

## What is included

- A progressive-disclosure Skill with routing, disclosure, Browser workflow, recovery, and reporting rules.
- References for the composer contract, task envelope, security boundary, workflow, and reports.
- `composer_contract.py`, which validates task markers and fingerprints and reconstructs a closed set of supported editor structures.
- `audit_context.py`, a read-only, pattern-based check for files proposed as ChatGPT context. It is not a trusted secret scanner and cannot prove that a file is safe to disclose.
- A project-level runtime copy under `.codex/skills/`, kept byte-identical to the canonical package under `skills/`.
- Unit and contract tests for the helpers and documented policy.

## What is and is not verified

The test suite checks local helper behavior and textual contracts. It does not prove that a particular Codex host discovers or selects the Skill, that implicit selection works, or that Browser actions succeed in a future session. The recorded practical validation documents specific Browser scenarios from 2026-08-07; it is historical evidence, not a guarantee for a new task epoch.

R4-A.1 Desktop discovery remains unverified in the available record. R4-B protocol review is documented, while a fresh, complete R4-B Browser E2E and formal deployment acceptance remain outstanding. The Skill's model-control and message handling require a compatible host Browser-control surface and an authenticated ChatGPT session. Authentication and human verification remain user actions.

## Install in a project

This repository already includes a project-scoped copy at `.codex/skills/codex-chatgpt-collaboration`. To refresh that copy from the canonical source, run in PowerShell from the repository root:

```powershell
python -B scripts/sync_skill_runtime.py --sync
python -B scripts/sync_skill_runtime.py --check
```

To install into another project, copy the package directory `skills/codex-chatgpt-collaboration` to that project's `.codex/skills/codex-chatgpt-collaboration`. For example:

```powershell
$target = Join-Path (Get-Location) '.codex\skills\codex-chatgpt-collaboration'
New-Item -ItemType Directory -Force -Path $target | Out-Null
Copy-Item -Path '.\skills\codex-chatgpt-collaboration\*' -Destination $target -Recurse -Force
```

Then verify `SKILL.md`, `agents/openai.yaml`, every referenced file, and the host's Skill list. Host discovery is environment-dependent; the project metadata does not guarantee automatic invocation. Invoke explicitly with `$codex-chatgpt-collaboration` when the host supports named Skills.

To compare an installed copy with this package in PowerShell:

```powershell
(Get-FileHash '.\skills\codex-chatgpt-collaboration\SKILL.md' -Algorithm SHA256).Hash
(Get-FileHash (Join-Path $target 'SKILL.md') -Algorithm SHA256).Hash
```

The hashes should match. The project mirror can be checked as a complete file set with `python -B scripts/sync_skill_runtime.py --check`.

## Routing and disclosure

Ordinary local tasks use `local_only`. A user request to consult ChatGPT takes priority and selects `chatgpt_web`. This selection alone does not authorize repository-derived facts, source files, logs, or attachments. Follow the Skill's Disclosure Gate before opening ChatGPT or transmitting content. File uploads require separate, exact, task-specific authorization. Do not send credentials, cookies, private keys, passwords, raw production data, or browser profiles.

## Message integrity and recovery

The Skill uses task epochs, a task marker, a draft fingerprint, and canonical transport text. A visible draft is not enough to establish readiness. Before retrying an ambiguous send, inspect the same conversation. The Browser workflow has no server-side idempotency key; the protocol records that limitation and blocks if delivery remains ambiguous or duplicated.

The canonical protocol text is in `skills/codex-chatgpt-collaboration/SKILL.md` and its `references/`. The overview in `docs/protocol/overview.md` is navigational and does not replace those rules.

## Repository layout

```text
skills/codex-chatgpt-collaboration/  Canonical installable Skill package
.codex/skills/                       Project-scoped runtime mirror
tests/                                Unit and contract tests
scripts/                              Runtime mirror maintenance
docs/architecture/                    Component and route overview
docs/protocol/                        Protocol map and state summary
docs/development/                     Setup, provenance, history, roadmap
docs/testing/                         Test strategy and verified limits
docs/release/                         Publication evidence
```

## Requirements and tests

- Python 3.10 or newer; the current implementation uses only the Python standard library.
- No network access or third-party Python packages are required for local tests.

From the repository root in PowerShell:

```powershell
python -B -m unittest discover -s tests -v
python -B scripts/sync_skill_runtime.py --check
```

See [the development guide](docs/development/guide.md), [test strategy](docs/testing/test-strategy.md), and [architecture overview](docs/architecture/overview.md).

The initial publication checks and remaining limitations are recorded in the [GitHub publication report](docs/release/github-publication-report.md).

## Current status and limitations

- Local routing, explicit ChatGPT route priority, disclosure constraints, canonicalization, and guarded recovery are documented and covered by local contract tests.
- Skill discovery and implicit selection are host behavior and are not guaranteed by `allow_implicit_invocation: true`.
- Browser collaboration depends on host capabilities and current UI state; the repository is not a Browser automation runtime.
- The tests do not substitute for a fresh Browser E2E or deployment acceptance.
- No persistent Journal or task database is implemented. The workflow uses task-local records and defers persistent journaling.
- This community project is not an official OpenAI project.

## Upstream and license

This project adapts the MIT-licensed Codex Skill from [AlexZander-666/codex-chatgpt-collaboration-skill](https://github.com/AlexZander-666/codex-chatgpt-collaboration-skill) and concepts/text from [manwithshit/codex-chatgpt-collaboration-prompt](https://github.com/manwithshit/codex-chatgpt-collaboration-prompt). See [upstream source notes](docs/development/upstream-sources.md), [NOTICE](NOTICE), and [LICENSE](LICENSE) for attribution and provenance.
