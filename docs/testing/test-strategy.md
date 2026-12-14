# Test strategy

## Local test layers

| Layer | Coverage | Command / limits |
|---|---|---|
| Helper unit tests | Transport line ending normalization, task markers and fingerprints, supported rich-editor reconstruction, fail-closed unsupported structures | `python -B -m unittest discover -s tests -v` |
| Skill contract tests | Routing priority, local-only cases, disclosure scope, task identity, `SEND_UNKNOWN`, guarded recovery, completion evidence, report fields, local reference integrity | Same unittest command; these are source-text and state-table checks, not host execution |
| Package mirror check | Canonical package and project runtime mirror file lists and bytes | `python -B scripts/sync_skill_runtime.py --check` |
| Skill metadata validation | Frontmatter and package structure | A host-provided `skill-creator` validator may be run when available; it is not bundled here |
| Browser E2E | Live host discovery, model control, composer behavior, send, recovery, and complete response capture | Not part of the local unittest suite; requires a fresh authorized task epoch and a usable host Browser surface |

## Current baseline

The inspected project snapshot passes 62 local unit and contract tests: 44 in `test_skill_contract.py` and 18 in `test_composer_contract.py`. The initial publication adds a project layout/mirror contract test, so the expected final total is 63. The final report records the actual rerun count.

`PRACTICAL_VALIDATION.md` records a set of live Browser scenarios dated 2026-08-07. Those results are historical and do not verify a later task epoch. The R4-A.1 record is blocked on observable Desktop host evidence. A fresh R4-B Browser E2E and formal deployment acceptance remain unverified.

## Coverage boundaries

- The tests do not establish that Codex discovers or implicitly selects the Skill.
- The tests do not exercise a live ChatGPT page, model menu, authentication state, or Browser send.
- The bundled context audit is not a secret scanner and does not authorize disclosure.
- A successful local `SEND_UNKNOWN` contract test does not create a server-side idempotency guarantee.
- No test claims that a persistent Journal or independent communication service exists.

Do not remove a failing test or relax its assertion to create a passing baseline. Fix only a verified implementation defect that can be corrected without changing the approved protocol, then run the complete suite.
