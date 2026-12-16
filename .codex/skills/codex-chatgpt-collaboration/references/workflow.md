# Collaboration state machine

Use the following states literally for the consultation portion of a task.

| State | Entry condition | Allowed work | Exit condition |
| --- | --- | --- | --- |
| `CONNECTING` | First authorized use after installation, or a previously verified browser session became invalid; disclosure authorization passes | Open or reuse one managed tab, prepare the unsent gate message, establish composer readiness and current model evidence, submit once, and verify the complete reply | All connection checks pass, or a concrete failure occurs |
| `CONNECTED` | The current connection gate succeeded, or read-only checks confirm a previously verified session remains accessible | Prepare the bounded task envelope in one new conversation for an independent task, or continue the active conversation for a same-task follow-up | A complete envelope is ready |
| `CONSULTING` | The complete envelope was sent | Wait for completion, read the response, preserve its URL and question count | A complete response was captured, or recovery fails |
| `REVIEWING` | A complete response was captured | Compare with repository constraints, inspect source, implement authorized changes, and verify | Acceptance evidence passes, a correction is needed, or verification cannot proceed |
| `VERIFIED` | Every relevant acceptance criterion has supporting evidence | Produce the final report | Terminal |
| `BLOCKED` | A required capability, authorization, complete response, or verification result is unavailable | Preserve evidence and report the exact blocker | Resume only after the missing condition changes |

## Task routing before consultation states

An explicit user request always takes priority over automatic routing. When the user explicitly requests ChatGPT, select `chatgpt_web` even if local evidence is sufficient. This selects the route only and does not authorize disclosure.

When there is no explicit request, the default route is `local_only`. Use the Codex native workflow for ordinary coding, small bug fixes, file search, call-chain analysis, routine logs, local tests, simple documentation, deterministic processing, and questions answered by available local evidence. Consider `chatgpt_web` only when current external research, multiple meaningful architecture tradeoffs, or high-impact independent review makes outside advice materially useful. This local-evidence rule applies only when the user has not explicitly requested ChatGPT. Use native Explorer/Implementer/Reviewer agents when they help; their roles are separate from the task route. Host Skill matching is conditional discovery, not a guaranteed router.

The `local_only` route stays outside this consultation state machine: do not open ChatGPT, enter `CONNECTING`, construct an outbound payload, or invoke Browser communication. Only authorized `chatgpt_web` tasks may run the initial/recovery gate or reuse a still-valid session.

## Disclosure-authorization gate

Run this gate on the first authorized `chatgpt_web` use after installation, or when prior browser-session validation is invalid. Do not repeat the fixed connection message for every task. The need for external review and permission to disclose are separate decisions.

1. For automatic/implicit route selection, obtain the user's approval for the proposed disclosure before any Browser communication. Present its purpose, transport, exact task payload, local file/attachment scope, and sensitivity assessment. Include the fixed connection-test message only when the initial/recovery gate is required.
2. An explicit request to consult ChatGPT authorizes the user-provided task text and the minimum question needed to answer it. It does not authorize repository-derived facts, source code, logs, or attachments. Obtain separate task-specific approval for any such local content.
3. Default to a concise, verified prose summary. Never transmit credentials, cookies, authentication headers, private keys, recovery codes, passwords, raw production data, browser profiles, or other prohibited material. Do not attach files unless the exact file set has explicit approval and passes the existing file-selection rules.
4. Build the final canonical payload first. Verify the approval covers its actual text and scope, then record the authorization basis, task, purpose, transport, approved file scope, and the existing marker/hash in the current task record or final report. Do not create a database or Journal for this record.
5. If the payload changes after approval, recheck the new canonical payload against the approved scope and obtain renewed approval when it adds or changes disclosed information. Stop immediately if authorization is withdrawn. A scanner `PASS` is not authorization.
6. If required approval is absent, do not enter `CONNECTING` or send any message. Report the exact missing approval. Continue local work only if it still satisfies the user's request without pretending that external consultation occurred.

## Required transitions

```text
CONNECTING -> CONNECTED -> CONSULTING -> REVIEWING -> VERIFIED
     |             |             |             |
     +-------------+-------------+-------------+-> BLOCKED

REVIEWING -> CONSULTING  when contradictory evidence is sent for correction
BLOCKED   -> CONNECTING  after the user completes authentication or browser access is restored
```

Do not transition directly from `CONSULTING` to `VERIFIED`.

## Connection gate

Require all of the following:

1. The intended ChatGPT page is visible and usable.
2. The selected model and the visible UI evidence for choosing it are readable.
3. The intended message is present after sending.
4. ChatGPT produced a complete response.
5. Codex can read the response verbatim.

A visible and selectable `Pro` option may prove the selected tier for that moment. If `Pro` is unavailable, use the current visible, selected model when its state is readable, even when the UI does not label it the strongest tier. Record its exact label and do not claim a global capability ranking. If the UI explicitly reports that the selected model has reached a usage limit or is unavailable, enter `BLOCKED` when the send control is disabled or a submission fails for that reason. Do not infer model rank from product memory or a prior task, and do not buy or upgrade a plan.

## Reuse a verified browser session

The fixed connection test proves that the browser transport worked; repeating it before every task adds a duplicate message without improving the task-specific checks. After one successful installation gate, reuse that validation while the Codex side browser remains available and authenticated. Before each new independent task, use one DOM/accessibility snapshot to check ChatGPT access, authentication, the `Codex Advisory` project, one usable chat input, and the current model label. If a signal is still loading, recheck only that signal within a finite bound. Start one clean project conversation for the new task, but do not send another `CONNECTION_OK` test. Same-task follow-ups continue in the existing conversation.

After those read-only checks pass, enter `CONNECTED` using the prior successful gate as session evidence and proceed directly to the task-payload workflow. Each new independent task must still establish a clean baseline, verify its current model label, and validate its own payload before submission; prior session validation does not authorize reuse of a previous draft or conversation. Same-task follow-ups do not repeat the page access checks or start another conversation unless the browser session becomes invalid.

Repeat the fixed gate only for the first authorized use after installation, when the user explicitly requests a connection test, or after concrete evidence invalidates the browser session: authentication expiry, unavailable side browser, inaccessible project, or an actual transport failure. A model usage limit is not by itself a browser-session failure. If read-only checks fail, enter `BLOCKED` or restore access first; do not send a test message to bypass an unresolved blocker.

## Browser and conversation reuse

Use only Codex's built-in side browser (the in-app browser exposed in the current Codex session) for ChatGPT pages. For each new independent user task, use the user's `Codex Advisory` project and start one new conversation inside it with the project-scoped new-chat control. Continue the current conversation for same-task follow-up questions, corrections, or revisions. Do not reuse a conversation for unrelated tasks, use a default/personal chat, or switch to system Chrome, Edge, or another external browser. If the Codex side browser or the `Codex Advisory` project is unavailable, enter `BLOCKED` and report the missing capability; do not fall back to another browser or project. Maintain one tab in that side browser across tasks when possible. Prefer a tab created by the Skill's browser session and record it as `SKILL_RESERVED_TAB`; do not claim or relabel a user's shared/manual tab for disposable-task cleanup. A new independent task expires prior task-draft provenance and starts a clean project conversation so unrelated context does not leak. A new-chat route does not prove that same-origin composer storage is empty. Stable residual text in a provably reserved tab is managed automation state and must be reset before new input; content in a shared or ownership-uncertain tab retains the narrower ownership rules below.

Include a deterministic `CODEX_TASK_ID:<marker>` in the submitted envelope. After interruption, search the current conversation for that marker before retrying. If the message exists, recover or wait for its response; do not resend it.

## Interaction checkpoints

Use these substates for both the connection message and the task envelope. They refine the top-level collaboration state without replacing it.

| Substate | Required evidence | Allowed next step |
| --- | --- | --- |
| `BASELINE_UNSET` | The active page, conversation, or composer identity is new or changed | Observe without input until the stabilization bound passes, or classify pre-input content |
| `BASELINE_STABLE` | At least three empty, attachment-free, non-sendable reads span at least five seconds after the last identity change | Freeze the transport payload and attachment manifest, create write-ahead provenance, then use one semantic input action |
| `SAME_TASK_SKILL_DRAFT` | A `WRITTEN` provenance record from the current task epoch and every exact recovery check prove this unsent draft was placed by this Skill before an interruption | Resume canonical readiness validation without rewriting or clearing |
| `MANAGED_TASK_DRAFT` | Stable pre-input text exists in a recorded `SKILL_RESERVED_TAB`, with zero attachments and zero canonical user turns in the new conversation | Re-read and perform one `MANAGED_TASK_DRAFT_RESET`; never submit or reuse the residual text |
| `MANAGED_TASK_DRAFT_RESET` | Reserved-tab identity, exact canonical text, zero attachments, and zero user turns still match immediately before the action | Perform one semantic clear, one reload, and one complete stabilization cycle; never retry |
| `STALE_CODEX_DRAFT` | At a new task epoch, zero attachments and zero canonical user turns accompany an exact connection payload or a complete validated Codex task envelope | Re-read and perform one `STALE_CODEX_DRAFT_RESET`; never reuse or submit the stale content |
| `STALE_CODEX_DRAFT_RESET` | The stale classifier still matches immediately before the action | Perform one semantic clear, one reload, and one complete stabilization cycle; never retry |
| `PERSISTED_UNOWNED_DRAFT` | Pre-input text or attachments exist without complete write-ahead ownership proof | Preserve unchanged; request exact task-local removal authorization or enter `BLOCKED` |
| `DRAFT_RESET_AUTHORIZED` | The user explicitly authorized removal of the exact observed unowned text and there are zero attachments | Perform one semantic clear, one reload, and one complete stabilization cycle; never retry |
| `INPUT_UNREADY` | Canonical payload equality, attachment equality, stable composer identity, or a send-ready structural state has not yet been established | Wait and recheck; do not use raw DOM serialization as a multiline equality gate |
| `DRAFT_CONTAMINATED` | After Skill input, the canonical draft has an unknown prefix/suffix, duplicate, stale content, IME residue, unsupported topology, identity replacement, or an unexpected attachment | Do not clear or send; use the one clean-conversation initialization retry if still available |
| `INPUT_READY` | Canonical composer plaintext exactly matches the transport payload by code points, UTF-8 SHA-256, length, marker count, attachment manifest, and stable identity, and the composer is structurally send-ready with current model evidence | Attempt one submission |
| `SEND_ATTEMPTED` | One send action was issued | Observe the conversation; do not issue a second send action |
| `SEND_CONFIRMED` | The exact user payload or task marker appears exactly once in canonical user-authored turns | Wait for the response |
| `POST_SEND_PHANTOM_DRAFT` | Unexpected composer text appears only after delivery was confirmed | Do not focus, clear, overwrite, or send it; continue observing the already-sent response and record the draft separately |
| `SEND_UNKNOWN` | The send action timed out, errored, navigated, or was interrupted before its outcome was established | Reacquire and inspect the same conversation |
| `SEND_RETRY_READY` | At least three canonical user-turn absence reads spanning at least five seconds confirm absence while the exact Skill-owned unsent payload, composer identity, conversation identity, enabled send control, and inactive-generation state remain unchanged | Immediately recheck, then issue at most one fallback submission |
| `FALLBACK_ATTEMPTED` | The single permitted fallback send action was issued | Observe the conversation; never issue another send action |
| `FALLBACK_UNKNOWN` | The fallback action had an ambiguous outcome | Reacquire and inspect; confirm delivery or enter `BLOCKED` |
| `RESPONSE_OBSERVED` | An assistant response exists and active generation has ended | Confirm stable completion and read final content |
| `CONTENT_VERIFIED` | The complete response is readable and satisfies any exact-content requirement | Continue to review |

Use this transition graph as the normative recovery contract:

<!-- CONTRACT_TRANSITIONS_START -->
```text
BASELINE_UNSET -> BASELINE_STABLE | SAME_TASK_SKILL_DRAFT | MANAGED_TASK_DRAFT | STALE_CODEX_DRAFT | PERSISTED_UNOWNED_DRAFT | BLOCKED
SAME_TASK_SKILL_DRAFT -> INPUT_UNREADY | INPUT_READY | BLOCKED
MANAGED_TASK_DRAFT -> MANAGED_TASK_DRAFT_RESET | BLOCKED
MANAGED_TASK_DRAFT_RESET -> BASELINE_UNSET | BLOCKED
STALE_CODEX_DRAFT -> STALE_CODEX_DRAFT_RESET | BLOCKED
STALE_CODEX_DRAFT_RESET -> BASELINE_UNSET | BLOCKED
PERSISTED_UNOWNED_DRAFT -> DRAFT_RESET_AUTHORIZED | BLOCKED
DRAFT_RESET_AUTHORIZED -> BASELINE_UNSET | BLOCKED
BASELINE_STABLE -> INPUT_UNREADY | BLOCKED
INPUT_UNREADY -> INPUT_READY | DRAFT_CONTAMINATED | BLOCKED
DRAFT_CONTAMINATED -> BASELINE_UNSET | BLOCKED
INPUT_READY -> SEND_ATTEMPTED | BLOCKED
SEND_ATTEMPTED -> SEND_CONFIRMED | SEND_UNKNOWN | BLOCKED
SEND_UNKNOWN -> SEND_CONFIRMED | SEND_RETRY_READY | BLOCKED
SEND_RETRY_READY -> FALLBACK_ATTEMPTED | BLOCKED
FALLBACK_ATTEMPTED -> SEND_CONFIRMED | FALLBACK_UNKNOWN | BLOCKED
FALLBACK_UNKNOWN -> SEND_CONFIRMED | BLOCKED
SEND_CONFIRMED -> POST_SEND_PHANTOM_DRAFT | RESPONSE_OBSERVED | BLOCKED
POST_SEND_PHANTOM_DRAFT -> RESPONSE_OBSERVED | BLOCKED
RESPONSE_OBSERVED -> CONTENT_VERIFIED | BLOCKED
```
<!-- CONTRACT_TRANSITIONS_END -->

Never transition directly from `SEND_UNKNOWN` to `SEND_ATTEMPTED`. A fallback submission is allowed only after at least three canonical absence reads span at least five seconds and the conversation identity, composer identity, exact unsent payload, enabled send control, and inactive-generation state remain unchanged through an immediate pre-fallback recheck. This browser-only grace gate cannot create a server idempotency key; record that residual limitation instead of claiming one. `SEND_RETRY_READY` is consumed by `FALLBACK_ATTEMPTED` and cannot be re-entered. `FALLBACK_UNKNOWN` permits observation only, never another send. Exactly-once delivery is the invariant; a confirmed failed initial action followed by one fallback may produce two send attempts but still only one canonical user message. More than one matching user message is a duplicate-send violation and requires `BLOCKED`.

An unresolved send remains tied to its original task, task epoch, marker, and conversation. Do not create a replacement consultation, increment that epoch, replace its marker, or switch conversations to escape checking the original outcome. If the original conversation or delivery state cannot be established, enter `BLOCKED`. After the one permitted fallback fails or remains unknown, observe only; do not retry again.

Canonical message evidence counts only user-authored conversation turns in the active conversation. Exclude composer drafts, assistant content or echoes, sidebar and navigation text, accessibility duplicates, and repeated presentation nodes. The task marker is the preferred canonical key for an envelope; use the exact payload for the connection gate.

Use [composer-contract.md](composer-contract.md) as the normative payload, editor-extraction, and provenance contract. Normalize only `CRLF` and `CR` to `LF` before hashing and input; do not trim or apply Unicode normalization. Reconstruct canonical composer plaintext from semantic editor blocks. Raw `innerText` and `textContent` are diagnostics only because rich-text layout can respectively add or remove newlines. Exact canonical code-point equality, UTF-8 SHA-256, code-point length, marker count, attachment manifest, and stable composer identity are the readiness gate.

The baseline bound begins after the last page, conversation, or composer-DOM identity change and requires at least three empty text-and-attachment reads spanning at least five seconds; every read must also show a non-sendable composer. The combined session-access snapshot may be read one if it captures route and composer identity, canonical composer text, attachments, and send-control state. Use targeted identity, route, composer, attachment, and send-state reads for the remaining samples rather than repeating a full page inspection; a composer node replacement restarts the bound. A first empty render, reload, same-URL navigation, placeholder text, or two rapid empty reads does not establish a reset. Revalidate identity, ownership, canonical payload, attachments, and send readiness immediately before submission.

At every new independent task entering this consultation workflow, mint a new task epoch and discard all earlier provenance before inspecting the composer. Same-task follow-ups stay in the current epoch, but each new outbound message receives its own in-memory `PREPARED` provenance record immediately before semantic input. Promote that message's record to `WRITTEN` only after its post-write canonical checks pass. Never backfill authorship from content discovered later. After a conversation or composer change inside the same epoch, exact content restored from a current-epoch `WRITTEN` record with zero send actions and zero matching canonical user turns is `SAME_TASK_SKILL_DRAFT`; continue without another fill or clear. Draft recovery authorization expires at the next independent task boundary even if the payload and marker are identical.

In a recorded `SKILL_RESERVED_TAB`, any stable composer text discovered before the first input of a new clean conversation is `MANAGED_TASK_DRAFT` only when canonical user turns and attachments are both zero. Stabilize and record the exact text before classification. Revalidate the reserved-tab identity immediately before the semantic clear and again before the post-clear reload; any ownership uncertainty aborts without another action. `MANAGED_TASK_DRAFT_RESET` permits one semantic clear, followed by empty-text, zero-attachment, disabled-send verification, exactly one reload, and the full baseline bound. If ownership of the tab is uncertain, text changes, an attachment or user turn exists, clearing is ambiguous, or content reappears, enter `BLOCKED`; never retry, overwrite with the new payload, or clear site storage. This state applies only to a browser-session-owned disposable collaboration tab and must never be inferred from the ChatGPT domain, route, login, model label, or the fact that Codex can control the tab.

Outside a provably reserved tab, at a new task epoch an exact fixed connection payload or complete validated Codex envelope is `STALE_CODEX_DRAFT`, not same-task state and not a candidate for submission. Require zero attachments, zero canonical user turns in the new conversation, and the complete classifier in [composer-contract.md](composer-contract.md). Fingerprinted envelopes must recompute exactly. Legacy envelopes without fingerprints must have exactly two non-empty top lines containing one valid hexadecimal marker and one recognized Codex external-review preamble, followed by the six core headings exactly once in order; the older optional evidence heading may be present or absent. This narrow legacy path removes drafts made before the fingerprint upgrade without accepting a marker alone.

`STALE_CODEX_DRAFT_RESET` allows one semantic clear only. Immediately before clearing, re-read the canonical draft and require the same classifier result, zero attachments, and zero canonical user turns. Then require empty canonical text, zero attachments, and a disabled send control; reload exactly once and run the full baseline bound. A mismatch, attachment, action error, reappearance, or sendable empty editor is `BLOCKED`. Do not retry, submit the stale content, or clear broader site storage.

All other content appearing before the first Skill input in a shared or ownership-uncertain tab is `PERSISTED_UNOWNED_DRAFT`. Opening another tab or new-chat route does not isolate same-origin draft persistence. Do not loop on tabs, clear site storage, use keyboard selection/deletion, overwrite the draft with the payload, relabel a shared tab as reserved, or relabel the content as a stale Codex draft from a marker or partial structure. Without exact task-local authorization, preserve it and enter `BLOCKED`. General urgency, permission to continue, or the fact that the draft matches the current topic is not deletion authorization.

When the user explicitly identifies and authorizes removal of the exact observed draft, `DRAFT_RESET_AUTHORIZED` permits one clear attempt only. Immediately before clearing, require exact canonical code-point equality with the authorized text and zero attachments. Use a semantic editor replacement action that produces normal editor events, then require empty text, zero attachments, and a disabled send control. Reload the Skill-created page exactly once and run the complete baseline bound again. A changed draft, attachment, action error, reappearance, or sendable empty editor is `BLOCKED`; do not retry or clear broader site data.

After `BASELINE_STABLE`, prefer a locator-level fill action. Do not use coordinate typing, paste, or keyboard shortcuts as the primary path because they can interact with IME composition or the wrong focused node. If unexpected canonical content or a composer-DOM replacement appears after Skill input, use `DRAFT_CONTAMINATED` and abandon it without clearing. Retry once in a genuinely new conversation only after establishing another stable baseline. Across one gate or task, the initial page/conversation initialization plus one automatic initialization retry is the hard maximum. A failed baseline consumes that attempt; recovery cannot recurse, create more tabs, or reset the exactly-once send-action ledger.

Unexpected composer text observed only after `SEND_CONFIRMED` is `POST_SEND_PHANTOM_DRAFT`. It cannot be cleared, overwritten, focused, or sent while observing the current response, and it does not retroactively invalidate the canonical sent turn or block completion reads. At a later clean-conversation baseline in a provably reserved tab, it may enter `MANAGED_TASK_DRAFT`; otherwise apply the full stale-Codex classifier and preserve unmatched content as `PERSISTED_UNOWNED_DRAFT`.

Model evidence may appear only after the composer becomes ready. Before each asynchronous wait, choose and record a finite deadline or maximum recheck count supported by the active browser surface. Record the chosen bound, observations, and exhaustion outcome. Do not infer the current conversation's selection from account tier, prior conversations, or product memory. If the input or model bound expires without evidence, enter `BLOCKED`; if a send-recovery bound expires, remain `SEND_UNKNOWN` and enter `BLOCKED`.

## Complete-response rule

Treat a response as incomplete while the page exposes an active-generation control, streaming text is still changing, an error banner is present, or the response terminates mid-structure. Before waiting, choose and record a finite completion bound. Treat the response as complete only when the assistant response exists, generation has ended, response actions or another structural completion signal are present, and two consecutive content reads separated by a state recheck are identical and readable. A localized or transient status string is supporting evidence only and must not be the sole completion test. Enter `BLOCKED` if the completion bound expires without stable evidence.

For an exact reply such as `CONNECTION_OK`, inspect the final assistant content after structural completion and then compare it verbatim. Do not convert a failed status-locator wait into a failed reply claim when the completed content can still be recovered.

If the page is interrupted:

1. Reacquire the same conversation when possible.
2. Count exact matches for the original user message or task marker in canonical user-authored turns only.
3. If one match exists, recover or wait for its response. If more than one exists, enter `BLOCKED` for a duplicate-send violation.
4. Do not resend until the message is confirmed absent; an action error is not evidence of absence.
5. Enter `BLOCKED` if the send outcome or response cannot be recovered reliably.

## Review and correction loop

Classify each material recommendation as `ACCEPT`, `REJECT`, or `NEEDS_EVIDENCE`.

- `ACCEPT`: local constraints and evidence support it.
- `REJECT`: source, authoritative documentation, or executed verification contradicts it.
- `NEEDS_EVIDENCE`: verification has not yet been performed or is inconclusive.

When a correction is useful, send only the conflicting evidence and necessary context. Keep the task in `REVIEWING` until the revised answer is captured; then reassess. Repeated disagreement does not override local evidence.

## Fail-closed cases

Enter `BLOCKED` for the consultation path when:

- the required browser surface is unavailable;
- authentication or human verification is required;
- the selected-model state cannot be identified from visible page evidence, or the model usage limit disables sending;
- a recognized stale Codex draft changes, fails its immediate pre-clear recheck, contains an attachment, coexists with a canonical user turn, or reappears after the one-shot reset;
- a managed-task draft is not in a recorded reserved tab, changes, has an attachment or user turn, or reappears after the one-shot reset;
- a pre-input draft matches neither current-epoch provenance nor the complete stale-Codex classifier and lacks exact task-local removal authorization;
- an authorized one-shot draft reset is ambiguous or the draft reappears during the post-reload stabilization window;
- canonical composer plaintext cannot be reconstructed unambiguously from the active editable root;
- canonical payload hash, code-point length, marker count, attachment manifest, or composer identity differs after the one permitted initialization retry;
- an occupied composer cannot be proven empty or Skill-owned;
- the message cannot be shown as sent;
- the submission outcome remains unknown or a matching message appears more than once;
- the response is partial, inaccessible, or lost;
- a requested upload lacks authorization or fails content review;
- a required external claim cannot be checked;
- implementation or verification lacks permission, dependencies, or reproducible evidence.

Codex may continue purely local work only when it remains within the user's request and does not pretend that external consultation succeeded.
