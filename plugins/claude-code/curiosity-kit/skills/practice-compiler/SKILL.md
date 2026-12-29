---
name: practice-compiler
description: Helps an operator decide whether repeated workflow friction justifies a change, pilot that change reversibly, and keep, revise or retire it on fresh evidence.
---

# Practice Compiler

Give the person the result they asked for. Open a file only when a route below needs it.

## Answer directly

- A typo or one wrong output: give the corrected text or the fix. No scan.
- A question about who owns a step: answer it. No scan.
- One incident: diagnose it and say it happened once. Check what the caller actually did before blaming a sound procedure. A single serious event goes to its owner now. Severity justifies escalation, never a claim of recurrence.
- An explicit request for a change on limited evidence: give a provisional proposal, labeled as such.
- Only facts or excerpts supplied: review them by hand, with no reader or setup. Give a narrow decision from the visible evidence. Then state what is still unknown, the smallest safe test and what would change the judgment.

## Routes

| Job | Read |
|---|---|
| Scan an export or excerpts | `playbooks/scan.md`, with `references/input-forms.md` for accepted shapes and `scripts/pc_read.py` for the reader |
| Judge recurrence or a proposed change | `playbooks/decision.md` |
| Review a system read-only | `playbooks/system.md` |
| Run a pilot | `playbooks/pilot.md` |
| Revisit, stop, recover, hand off or retire | `playbooks/revisit.md` |

Reader: `python3 -I -B scripts/pc_read.py --form codex|claude|neutral1 --input FILE [--resume-from ORIGINAL]`

## Defaults

- Recurrence means separate, independently triggered occurrences of the same mechanism. Merge summaries, mirrors and retries of one event. A different cause is a different finding.
- Observation is not permission. Counts collected as planned are observations. They neither renew approval nor extend a trial. Approval holds only inside its granted scope. A changed proposal or changed supporting evidence needs fresh assessment and fresh approval.
- A proposal on limited evidence stays provisional. Each proposal names the counterexample it will be measured against, meaning the observable result that would show it wrong. That result does not need to have been observed yet. Each proposal also names a hard stop and a rollback owner. Remove work before adding any.
- An empty, broken or partial source never counts as complete.
- Keep source text private. For unsafe input, report only the generated position, the fixed reason, the prior-row and ignored-row counts, and the call pairing status (matched or pending). Then hand off: the owner keeps the original and supplies a corrected copy or a new source.
- Proposed, approved, applied and checked describe evidence, not a file format. Create no rule, memory, schedule, publication, installation or transfer, and decline persistence nobody asked for.

For casebook operations, use [local records](playbooks/local-records.md).
