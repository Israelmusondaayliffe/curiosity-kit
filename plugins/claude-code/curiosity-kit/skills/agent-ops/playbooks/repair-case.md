# Repair case: hand off what you could not resolve

Use this when inspection, intake, portfolio or calibration leaves a discrepancy you cannot settle within your scope. It produces a handoff for an owner who can act. Writing the handoff changes nothing and approves no repair, including one you would make yourself.

## Decide which ending you reached

- **Escalation:** someone outside your scope must decide or act. Examples are an owner who can reopen a node and a reviewer who can accept a file again. Name the person and the decision.
- **Exhaustion:** your allowed reads, time or spend ran out and the cause is still open. Record how much you spent of what you were allowed. Further investigation needs new budget from the owner.

Either ending stops your work on this item. Unrelated permitted work continues.

## Write the handoff

- **Discrepancy:** one sentence that uses field names and no private values.
- **Location:** the run ID, the generation, the node or deliverable ID, the path and any criterion.
- **Evidence:** each item, its grade under `playbooks/proof.md` and how to observe it again.
- **Uncertainty:** what is unknown and why. List every `unknown` effect as a replay blocker.
- **Bound:** what the repairer may touch, what stays out of scope, the budget and the stop.
- **Reproducing check:** a check that shows the discrepancy now and would pass after a correct repair. Also give one false repair that could pass it and state that it must not count.
- **Ending:** escalated to whom, or exhausted at what spend.

## Example

- **Discrepancy:** deliverable `fare-table` differs from its accepted hash.
- **Location:** run `ferry-timetable`, generation 9, `deliverables[1]`, `out/fares.csv`.
- **Evidence:** `snapshot` reports `deliverable.changed`, and `shasum -a 256 out/fares.csv` confirms the mismatch by hand. The file time is three days after acceptance.
- **Uncertainty:** who changed the file is unknown. Effect `publish-web` is `unknown`, so it is also unknown whether the changed file went public.
- **Bound:** read the file and the web destination and change nothing. The limit is two readbacks and 20 minutes.
- **Reproducing check:** the hash of `out/fares.csv` equals the recorded hash, or a new acceptance with a named independent reviewer exists for the new hash. Editing the recorded hash alone does not count.
- **Ending:** exhausted at 2 of 2 readbacks and 18 of 20 minutes, with the cause still open.

Had the readback shown the changed file live on the web, the ending would be escalation, because the owner must decide whether to withdraw it.

A good handoff lets the receiver run the check and see the same mismatch. If you cannot name a location or a check, the handoff is not ready. Keep the item as a hold and report what is missing.

## Done when

Every field is filled or marked unknown with a reason. The receiver can run the reproducing check and see the same result. No input changed.
