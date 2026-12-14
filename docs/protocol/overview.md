# Protocol overview

The detailed protocol lives in the Skill package. This page maps the concepts to their canonical files; it intentionally does not restate every safety rule.

| Concept | Canonical source |
|---|---|
| Route decision and task epoch | `skills/codex-chatgpt-collaboration/SKILL.md`, `references/workflow.md` |
| Connection Gate and Browser baseline | `SKILL.md`, `references/workflow.md` |
| Disclosure Gate and permitted information | `references/security-boundary.md` |
| Task Envelope | `references/task-envelope.md` |
| Task marker, draft fingerprint, canonical composer text | `references/composer-contract.md`; local helper `scripts/composer_contract.py` |
| `SEND_UNKNOWN` and guarded recovery | `references/workflow.md` |
| Completion and reply capture | `SKILL.md`, `references/workflow.md`, `references/report-template.md` |

## State summary

The workflow distinguishes `local_only` from `chatgpt_web`. External route selection does not grant disclosure permission. When authorized external collaboration proceeds, its connection and consultation stages have separate messages and evidence. A task is complete only after the required delivery and response evidence is observed and local review is finished.

On an ambiguous send, inspect the original conversation. Do not bypass the recovery contract with a new conversation, marker, or task epoch. If delivery cannot be established within the documented finite checks, stop in a blocked state. The Browser UI does not expose a server idempotency key.

## Change control

Treat `SKILL.md` and its references as a single protocol set. A change to message identity, route priority, disclosure scope, send recovery, or completion evidence requires review of the corresponding contract tests and all linked documents. This overview is explanatory; it cannot override the canonical Skill instructions.
