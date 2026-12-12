# Run

Carry an approved multi-step harness build to a named terminal state, survive interruption, and never gain authority the plan did not grant.

## Requirements

An approved plan (validated with `hectl plan`), the allowed paths, caps and stop rules. Use Codex Goal mode only when explicitly requested. Otherwise stay in the current authorized task; use a supported long-running session only when needed. Chat/connected-folder work stores durable state only in an authorized persistent location. An installed loop framework may drive the iterations; the state below still records them.

## Loop

1. Create state once, next to the plan or in the connected folder:

```text
python3 scripts/hectl.py run init --state RUN.json --run-id ID --objective "..." \
  --plan PLAN.json --max-steps N --max-launches K
```

The plan must pass `hectl plan`; the launch cap cannot exceed the plan's `max_task_launches`, and the unresolved count starts from the plan's `outcome.unresolved_before` unless `--unresolved` sets it. Write `--objective` in the user's own terms for the exact target they asked about. Add one `--requirement "..."` for each item of their request, including privacy and preview conditions. Completion then needs a passing receipt check with exactly that name for every item.

2. Observe fresh state and choose one bounded action inside an approved group. Apply it through [build](build.md).
3. Run the checks for that change and record the step:

```text
python3 scripts/hectl.py run step --state RUN.json --action "..." --group GROUP \
  --delta "observable change in the target" --unresolved U --check "command: result"
```

An empty `--delta` means the wave changed nothing; one such wave ends the run as `exhausted` for re-planning. Exceeding the launch cap or reaching the step cap with work unresolved also ends it. A changed plan file blocks the run.
4. Continue only while steps report progress and caps remain.

## Resume

A fresh session starts with `python3 scripts/hectl.py run status --state RUN.json`. It reports the last step, unresolved count, seconds elapsed since the run started (`elapsed_seconds`, null when the record has no readable start time), whether the plan is unchanged, and the next allowed move. Re-observe the target before acting; do not repeat a recorded step.

## Stop

End with `run stop --as STATE --reason "..."`, where STATE is `waiting-input`, `blocked`, `exhausted`, `failed`, `cancelled` or `completed`. A terminal state is never renamed. `completed` is refused while unresolved work remains and needs a receipt from [verification](verification.md) via `--verifier-receipt`, shaped like `assets/templates/verifier-receipt.json`. The run refuses a receipt for another run, a failed functional or qualitative result, unresolved required items, any non-passing check, a requirement without a passing check, a changed plan, or a receipt dated before the last step or in the future. Supply a timezone-aware verification time, the candidate revision or digest, and the observed evidence for each named check. A passing receipt is still only as true as its evidence. On any other stop, pass the receipt when one exists. It must still be well formed, belong to this run and postdate the last step; failing and `unknown` checks are allowed, and the run records which checks did not pass. A stale receipt is refused, so it never supplies a current cause.

`run stop` and `run status` return `closeout`. Its `first_sentence` states the requested target and whether it is complete, and its `opening` adds the recorded outcome, the receipt's checks in order and any requested item still open. Start the reply with those facts. When the receipt's unresolved count differs from the run record, the opening states both and `closeout.unresolved` takes the receipt's count. The `--reason` text is shown as unverified when no receipt backs it. Figures outside the receipt's checks come after the opening.
