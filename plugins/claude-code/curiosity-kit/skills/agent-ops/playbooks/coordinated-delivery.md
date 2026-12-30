# Coordinated delivery through disruption

Use this to carry a delivery with dependent parts from first dispatch to accepted result. It covers the moment something upstream changes partway through. The playbook is optional. A delivery of one or two steps goes faster as plain solo work.

## Set up

1. **Solo or parallel.** Run two nodes at once only when all three conditions hold: neither needs the other, they write different paths, and a second worker is really available. Otherwise one owner works the nodes in order. Record the choice and the reason.
2. **One writer per path.** If more than one node would write a path, give that path to a single node. The other nodes hand their content to it.
3. **Feedback ceiling.** Give each reviewed node an attempt limit, such as two.

## Work the frontier

1. Before each dispatch, read the frontier as in `playbooks/readiness.md`. Then launch only through `playbooks/run.md`, Ready and blocked and Launch gate. The dispatch entry is written before the worker starts, and a name noted against an `open` node is only a reservation.
2. A node that shows `running` with no return may be live, whether or not its start was acknowledged. Never dispatch it again. Reconcile it with `playbooks/resume.md`.
3. When a worker returns, reconcile the actual output under `playbooks/run.md`, Accept, not the message. An acknowledgement without the file is not a result.
4. Rework stays within the ceiling and follows `playbooks/run.md`, Retry, including its rule at the ceiling. Keep working unrelated nodes.

## When a prerequisite changes

1. Stop new dispatch on the affected branch. Unaffected nodes continue.
2. Cancel each affected running node and wait until it has stopped or returned. Keep what it produced as evidence and mark the node `cancelled`. If it may have made an external effect, that effect stays `unknown` until its destination shows otherwise.
3. Let unaffected running nodes finish, and reconcile them. Publish nothing while any node is running.
4. Publish the change through `playbooks/revise.md`, under the authority given for that change.

## Accept and close

Trace each promised output to its node, its predecessors and its evidence. Every mandatory output must be present, must match its accepted hash and must carry an approval that names that hash. Grade the evidence by `playbooks/proof.md`. A snapshot with no finding proves none of this. Close the run only when every effect is `confirmed` or proven `absent`.

## Worked case

A school assembles its term-start pack (`term-pack`), owned by `lee`, at generation 3.

- **The plan.** `timetable` is done. `bus-routes` and `welcome-letter` each need only `timetable`. They write `out/routes.pdf` and `out/welcome.docx`, so they can run in parallel. Both also wanted to add rows to `shared/contacts.csv`, so that file belongs to `assemble-pack` alone. `head-signoff` needs `assemble-pack`.
- **Running and reserved.** `bus-routes` is running. Mo's offer to write the letter is only a reservation, so `welcome-letter` stays `open`. The owner then writes its dispatch entry, with assignment `welcome-letter-a1` and launch `WL-1`, and sets it `running` before Mo starts. Mo's acknowledgment that the work has started is noted in that entry. Had the session ended between that write and Mo's acknowledgment, the node would stay `running` and go to `playbooks/resume.md`, and nobody would dispatch the letter again.
- **Feedback.** Mo's first draft comes back with edits from the head and fails its accept term, so the node is `failed`. Through `playbooks/run.md`, Retry, it reopens. At midday, attempt two of two is running, with assignment `welcome-letter-a2` and launch `WL-2`.
- **The change.** At midday the bus company replaces route file v3 with v4, and the head authorizes the change.
  - The owner cancels `bus-routes`, waits for its return and keeps the partial PDF.
  - `welcome-letter` is unaffected. Its second attempt's return names `term-pack`, generation 3, owner `lee`, assignment `welcome-letter-a2` and launch `WL-2`. It gives the sha256 of `out/welcome.docx` as its candidate and `evidence_id` `head-review-a2`, the head's sign-off naming that hash. The owner recomputes the hash, reads that sign-off and reconciles the node as `done`.
- **The revision.** Generation 4 sets the `bus-routes` input to v4. `bus-routes`, `assemble-pack` and `head-signoff` reopen. `timetable` and `welcome-letter` keep their results.
- **Negative outcome.** Someone offers the old `out/routes.pdf` because the node name never changed. Its recorded input is v3, so reconciliation refuses it.
- **Finish.**
  - `head-signoff` records the sha256 of `out/pack.pdf`.
  - The school's mail system shows the parents' email as sent, so its effect is `confirmed` and the run closes.
  - If the mail system had been unreadable, the effect would stay `unknown` and nothing would be resent.
