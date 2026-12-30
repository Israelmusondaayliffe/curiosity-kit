# Frozen trial

Use this only when the person explicitly asks for a fixed-criteria trial of a candidate. A request to review or check something is ordinary review. Answer it directly or use `playbooks/independent-proof.md`. Approval the person already gave for this exact trial stays valid, so do not ask again for the same scope.

## Case

A vet clinic asks for a frozen trial of a revised phone triage script against the current one.

## Steps

1. **Freeze.** Before any result exists, write down the baseline (the current script and its hash), the cases (12 recorded call summaries, 3 of them held out and never shown to the drafter), the criteria (each case's correct urgency band, and every bleeding case routed to a vet during the call), the grade each criterion needs from `playbooks/proof.md`, one change per cycle and a ceiling of three cycles. Criteria stay fixed from here.
2. **Baseline.** Score the current script on all 12 cases and record each result.
3. **Bounded draft.** The drafter makes one candidate with one named change and records its hash.
4. **Evaluate.** A reviewer who did not draft scores the candidate on the 9 visible cases with the frozen criteria. Run two controls first. A case the baseline already handles must pass. A copy of the candidate with the bleeding rule removed must fail. If either control misbehaves, the reviewer cannot score this trial.
5. **Change.** A failed visible case allows one change in the next cycle. The drafter sees the failing criterion, never the held-out cases.
6. **Settle.** Score all 12 once. Accept when every criterion holds and no case the baseline passed is lost. Reject when any held-out case fails. Withhold when a case is unscored, a control misbehaved or the ceiling is reached.

## Failure

A failed check stops the cycle where it is. Keep the baseline, every candidate, every score and the failure exactly as recorded. Nothing from the trial is saved for future runs unless the person asks separately.

## Outcomes

- Positive: the cycle 2 candidate passes all 12, including the held-out three. Accept, citing both hashes and the reviewer.
- Negative: cycle 3 passes the visible cases but sends a held-out bleeding call to a callback list. Reject. Loosening the criteria to rescue it would be a new trial with a new freeze.

This playbook never starts a formal adversarial campaign. That belongs to Gauntlet when the person asks for it by name.

## Finish

Done when the record shows the frozen criteria, baseline scores, each candidate with its one change, the reviewer, both controls and exactly one settlement.
