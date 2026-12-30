# Inspect a work frontier

Use this to find out what could start now and what is waiting, without starting anything. The inspection edits no state, makes no reservation and launches nothing. If it fails partway, the record stays as it was and the frontier is reported as unknown.

## Steps

1. **Bind.** Compare the output of `pwd -P` with `binding.workspace`, and your host with `binding.host`. On a mismatch, report it and stop. If the record is unreadable, the frontier is unknown.
2. **Candidates.** A candidate is an `open` node whose every `needs` entry is `done`. `snapshot` lists these as `ready`. Without it, read the `needs` of each open node by hand. A need that names no node is a missing predecessor, so its node waits.
3. **Current, not just done.** For each `done` predecessor of a candidate:
   - hash its deliverable and compare the result with the recorded `sha256`
   - confirm that the inputs it recorded are still the ones present

   Any difference makes the predecessor stale, and the candidate waits. Direct evidence outranks notes: a remark saying a file is final does not outweigh a hash that differs. A stale predecessor is not cleared by recording a new hash. The owner revises, then reopens it, runs it again and accepts it afresh under `playbooks/revise.md` and `playbooks/run.md`. This inspection reports the stale node and does neither.
4. **Running or reserved.**
   - A node is running when its launch was confirmed and its assignment identity is recorded.
   - A name noted beside an open node is a reservation. Nobody is working on it yet.
   - A node marked running with no return and no live sign is unconfirmed. Never dispatch it a second time.
5. **Run state.** A run hold makes nothing dispatchable, but the frontier is still reported. The run holds when it is `paused` or `cancelling`, or when the selection or generation is uncertain. An `unknown` effect is a branch hold. It blocks replaying the node that made it and any node that writes its destination. Unrelated ready nodes stay ready.

## Case

A charity is preparing its spring grant bid (`grant-spring`).

- `budget` is done.
- `narrative` needs `budget`, and Priya's name is noted beside it.
- `support-letters` is running under a recorded assignment.
- `assemble` needs all three, plus `cover-page`.

`snapshot` lists `narrative` as ready. It also holds on two findings:
- `nodes[3].needs` with `node.unknown_need`, because no `cover-page` node exists
- `deliverables[0].path` with `deliverable.changed`, because finance edited the budget sheet after it was accepted

What follows from that:
- **Plausible wrong reading:** "narrative is ready, so start Priya." Its predecessor is stale, so it waits.
- **Positive outcome:** if the budget hash had matched, the report would mark `narrative` as dispatchable and reserved for Priya, so nobody else takes it.

## Finish

Report four lists, by public node ID:
- dispatchable
- waiting, with the reason
- running
- reserved

Add each hold as its code and field, never as record text. Name the one decision the owner faces next. In this case, the decision is whether to revise for the budget change. If the owner revises, `budget` reopens, runs again and is accepted afresh before `narrative` can start. `assemble` also waits on the missing `cover-page`, a branch hold that leaves `support-letters` running. The report describes one moment, so read the frontier again before any launch.
