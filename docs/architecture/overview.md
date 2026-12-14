# Architecture overview

## Components

| Component | Responsibility | Evidence boundary |
|---|---|---|
| Codex host | Finds and selects Skills, runs local work, and provides any Browser-control surface | Discovery and selection depend on host configuration and behavior; this repository does not implement the host |
| `SKILL.md` | Routes tasks and defines the collaboration and safety procedure | It is an instruction contract, not a deterministic router or service |
| Skill references | Define the workflow, message format, composer representation, disclosure boundary, and reporting fields | These are the canonical protocol documents and should be changed together when a protocol update is authorized |
| `composer_contract.py` | Canonicalizes transport line endings, derives identity fields, validates task envelopes, and reconstructs supported editor structures | It handles local text/HTML snapshots; it does not send messages |
| `audit_context.py` | Performs a read-only pattern check on explicitly named files | It is a lightweight additional gate, not a complete secret scanner or disclosure approval |
| Project runtime mirror | Makes the Skill package available in this repository's project scope | It is a checked-in mirror of `skills/codex-chatgpt-collaboration` |
| Tests | Check helper behavior and selected policy/documentation invariants | Passing tests do not establish host discovery or live Browser behavior |

## Execution paths

### Local path

Codex handles routine code changes, file search, tests, and tasks answered by local evidence in its normal workflow. The local route does not open ChatGPT, construct an outbound payload, or invoke Browser communication.

### External collaboration path

When the user explicitly requests ChatGPT, the Skill selects `chatgpt_web`. Automatic selection is limited to cases where current outside research or an independent comparison materially helps. Before any external communication, the Disclosure Gate checks the purpose, transport, exact content, file scope, and authorization. Route selection and disclosure authorization remain separate.

After the gate, the procedure establishes a clean conversation baseline, prepares a canonical payload, records a task-local identity, checks the visible composer and model evidence, submits once, observes delivery, and captures a complete stable response. Codex remains responsible for local implementation and verification. The state transitions and recovery conditions are specified in `skills/codex-chatgpt-collaboration/references/workflow.md`.

## Message lifecycle

```text
route -> disclosure authorization -> clean baseline -> canonical payload
     -> readiness evidence -> one submission -> delivery observation
     -> complete response capture -> local review and verification
```

An uncertain send enters `SEND_UNKNOWN`. Recovery observes the same conversation and permits at most the one guarded fallback defined by the workflow. The Browser interface exposes no server idempotency key, so the process cannot claim server-enforced exactly-once delivery.

## Failure handling

Missing approval, ambiguous ownership, unsupported editor structure, changed task identity, duplicate messages, unavailable completion evidence, or an exhausted recovery bound fail closed. The Skill records the blocker and does not infer that an action succeeded from a visible draft or a send attempt alone.

## Explicit non-components

There is no Bridge Runtime, independent communication service, persistent Journal, deterministic host router, or project-owned Browser driver in this repository. Browser operation is procedural and depends on the host surface available in the active environment.
