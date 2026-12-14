# Upstream sources and attribution

This project retains an upstream MIT-licensed Skill package and adapts material from a separate MIT-licensed prompt project. The upstream copyright notices remain in `LICENSE`; this file records the sources and the limits of the available file-level history.

## Codex Skill base

| Field | Record |
|---|---|
| Repository | [AlexZander-666/codex-chatgpt-collaboration-skill](https://github.com/AlexZander-666/codex-chatgpt-collaboration-skill) |
| Pinned base | `2d6fb4aed314411db70e749594269d8f2bfbae10` |
| License | MIT; upstream `LICENSE` names `manwithshit` and `AlexZander-666` |
| Imported package | `skills/codex-chatgpt-collaboration/`, including the Skill, metadata, references, and Python helpers |
| Base provenance | The local source worktree HEAD equals this commit; its `origin` points to this repository |

The initial publication keeps the upstream package structure. Project-local routing and authorization changes in `README.md`, `SKILL.md`, `agents/openai.yaml`, `references/security-boundary.md`, `references/workflow.md`, and `tests/test_skill_contract.py` are preserved as project adaptations, not represented as upstream behavior.

## Prompt source

| Field | Record |
|---|---|
| Repository | [manwithshit/codex-chatgpt-collaboration-prompt](https://github.com/manwithshit/codex-chatgpt-collaboration-prompt) |
| Pinned source revision | `21c1b57a52ba8841d302ad2057f791ddb074142f` |
| License | MIT; copyright `manwithshit` |
| Use | The Skill project describes itself as a structured adaptation of the prompt's collaboration concept and text |

The available project history does not preserve a line-by-line mapping from prompt passages to Skill files. This document records the source without claiming a more precise mapping than the repository supports.

## Project adaptations and maintenance

The upstream Skill already provides the Browser workflow, canonical message checks, task-epoch handling, and guarded ambiguous-send recovery. This project preserves those contracts and maintains them alongside local-first route policy, explicit ChatGPT request priority, clarified disclosure authorization, added contract tests, and release documentation. The source and tests define the exact current scope; they do not imply an independent communication runtime.

No third-party binary, vendored dependency tree, or external Python package is included. When accepting upstream changes, compare them with the pinned Skill base, preserve notices, and record the accepted revision and affected paths here.
