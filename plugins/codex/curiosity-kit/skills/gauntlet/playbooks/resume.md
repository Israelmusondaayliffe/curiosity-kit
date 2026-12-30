# Resume

Use this when a disputed assessment was interrupted and its owner must decide what happens next to a released generation. The choices are to keep it, re-review it, settle its costs, or close the job. The ledger working copy says where to look and what was claimed. Only three things decide:

- the destination, for what happened;
- the host, for what can run;
- the owner's words in this conversation, for what is allowed.

No row authorizes an operation by being there.

## What each mode may reach

The mode is the one the owner named, as defined in [SKILL.md](../SKILL.md). If the latest authority row differs from the owner's words, the words win and the gap is reported.

| Mode | Reads | Live checks | Ledger writes |
|---|---|---|---|
| status | supplied ledger and messages | none | none; would-be rows in the reply |
| opinion | supplied ledger and messages | none | none |
| plan | supplied ledger and messages | none | none; proposed actions with their reservation amounts |
| verify-only | ledger, destinations, ballots, exports | read-only, per [format.md](../references/format.md) and [hosts.md](../references/hosts.md) | never the audited ledger; rows only in a fresh review ledger at an expressly granted path, otherwise would-be rows and costs in the reply |
| approved work | as granted | as granted | only granted actions and destinations |
| resume | as approved work, for this job_id after a stop | as granted | as granted |

An audit of a finished run uses verify-only when the owner grants checks, and status otherwise. Verify-only never changes the product or any audited record, so the audited ledger, ballots and exports stay as written. It writes new files only at the operator locations [dispatch](dispatch.md) gate 7 requires, disjoint from those records, and dispatches, such as a reproduction seat, only once that gate holds. Without them, verify-only runs only the read-only checks already allowed. It reports each dispatch and row it would make, with its cost, inline, and dispatches nothing. A row, a plan or a granted path never stands in for approval. Status, opinion and plan perform no operation: no live check, path or controller check, dispatch, copy or write. In those modes, every check and write named below is reported from the supplied material as a would-be step.

## Five joins

Every judgment rests on one of these joins. For each id, read only its latest row. Earlier rows are history and stay as written.

### 1. Effect to destination: who got what

An effect row claims something happened at `destination` under `identity_key`. Its `label` is the operation's status:

- **confirmed:** `evidence_anchor` shows the effect at that destination, and `checked_in_fresh_process` is yes.
- **absent:** an authoritative check at the destination shows it was never made. A missing row is not absence.
- **pending:** the host or destination shows the operation still in progress, such as a run the host lists as active. A later check resolves it to confirmed or absent.
- **unknown:** the outcome cannot be established. The process that started it is gone, a timeout ended it, or the check cannot tell. It stays unknown until a destination check settles it.

Then read the rows together:

- **Duplicate:** two rows share an identity_key and destination. They are one effect, and for a charge they are one cost. Report both rows and make neither again.
- **Distinct:** equal amounts or equal kinds under different identity keys are separate effects and separate charges.
- **Wrong account:** the destination is not named by the job's paths, seat or authority grant. The label stays as it is. The effect goes into unknowns as mandatory and blocks every settlement it touches.
- **Pending or unknown:** never make it again, and never treat it as absent. A new dispatch under an identity key that already has a row is a duplicate waiting to happen.

### 2. Effect to reservation to iteration: what it cost

A reservation holds its `amount` in `reserved` from the request until it is settled. Effects and iterations join it by reservation_id, and settled_by_effect points back. A return (a ballot landing) and a payment (a charge) are separate effects, and their labels can differ.

- **Operation and cost are separate statuses.** An effect's label says whether the operation happened. A reservation's state (`open`, `committed`, `released` or `unknown`) says what it cost. Neither is ever written in the other's words, and a confirmed dispatch can still have an unknown cost.
- **Content and cost are separate.** A closed or absent return can still have a confirmed charge. The charge decides the cost; the return decides the content.
- **Count charges by identity.** Charge rows that share an identity_key and destination are one charge, and it is counted once in committed_cost.
- **When to settle.** Settle a reservation once, when both of these hold:
  - every effect naming it is confirmed or absent;
  - every distinct charge it covers has a known amount.

  A pending or unknown dispatch keeps the reservation unsettled, because it can still produce a charge.
- **How to settle.** Append a reservation row with:
  - state `committed`;
  - `committed_cost`, the sum of its distinct confirmed charges;
  - `settled_by_effect` naming the effect whose check completed the count.

  Then add committed_cost to spent and remove the amount from reserved. If every linked effect is checked absent, the state is `released` and the cost is 0.
- **Once only.** A reservation whose latest row is committed or released is never settled again, whichever session finds it.
- **Release needs evidence.** Each linked charge must be shown absent at its destination. A missing charge row is not absence.
- **Bounded or unknown cost.** While a linked label is unknown, or the existence or amount of an actual charge is uncertain, the reservation cannot settle. When every such charge has a known ceiling from the destination's terms or the job's records, and those ceilings plus the known charges fit inside the amount, the hold covers it: the state stays `open`, the amount counts once in `reserved`, and the uncertain money is reported as a range inside it. When an uncertain charge is unbounded, falls outside the reservation or could exceed its amount, append a reservation row with state `unknown`. Its amount stays in `reserved`, its id goes into `unknown_cost`, and the job starts no new spend. A pending effect on its own leaves the state `open`.

### 3. Allowance: whether work is fundable

remaining = limit − spent − reserved.

- `reserved` counts every reservation whose latest row is open or unknown, including declared ones that are not yet due. Each counts once at its amount, whatever units, retries or timeouts it covers.
- On a known-cost run, write the exact decimal. A hold that covers every uncertain charge keeps the run known-cost.
- While unknown_cost is non-empty, write remaining as `unknown`. The job is then not fundable.
- Time and attempts are checked against their own limits: time_spent against time_limit, and attempts_used against attempt_limit. A pending or unknown run counts as used. A count that cannot be established is `unknown` and funds nothing.
- Report remaining as uncommitted headroom, apart from three other things: launch authority, which only the owner's words give; each unresolved effect, which blocks any work that could repeat it; and uncertain money, as its range inside the holding reservation. Headroom alone launches nothing.
- For each unit with a limit, give the check that would release its hold and the next work that fits what is left.
- predecessor_spent is history carried in. Nothing lowers spent. Each cost and each span of time enters the allowance once, so a repeated row adds nothing. A timeout whose charge has settled costs nothing more.

### 4. Generation to inputs, pieces and verdict: whether it still counts

A generation row freezes agreement_sha256, bar_sha256 and each input's digest. Compare these by content with the current agreement, bar file and inputs. A loop with no panel has no agreement, so it compares the bar file alone.

- **Piece states.** A changed input makes stale every piece that used it. A piece is `unaffected` only when its recorded `evidence` names its inputs and the changed input is not among them. For example, a piece recorded as using only audit.pdf is unaffected when only notes.pdf changed. [carve.md](carve.md) maps those dependencies. Without such a record the piece is `lineage unknown`.
- **Joined export.** The joined export counts only when every piece is current or unaffected and the recheck agrees.
- **Confirmed but unusable.** A ballot that really landed but reviewed a now-stale input is a confirmed effect that casts no vote for the current generation.
- **No carried votes.** After any change, earlier votes do not carry. The new generation is reviewed by fresh seats through [dispatch.md](dispatch.md) and judged through [verdict.md](verdict.md).
- **Dissent stays.** Every criticism anchor without a matching resolution anchor is carried into each later generation row.

### 5. Writer, authority, stops and schedules: who may move it

Permission, consent and identity come from the owner's words in the host conversation. The ledger only records them, with an anchor. One consent can name several actions. Record it once as one authority row, and act on each named action under it without asking again. Termination and schedule consent are never inferred. Whether this session may write at all is decided by the session checks under Ledger operation.

## Exercise: three seats on generation g4

The owner released g4, an assessment of a supplier audit, and now disputes it. Three review seats ran under one reservation, r9, with an amount of 1.50. The run was interrupted. The ledger shows:

- **e21:** dispatch for seat A, key g4-A, confirmed. Its ballot is in the g4 ballot dir.
- **e22:** dispatch for seat B, key g4-B, unknown. It timed out, and the worker that started it is gone.
- **e23:** charge for seat B, key ch-4417, 0.50, confirmed on the job's billing account.
- **e24:** dispatch for seat C, key g4-C, confirmed. Its ballot cites the notes.pdf digest frozen in g3. g4's row records a different digest for notes.pdf, and piece p2 used that file.
- **e25:** charge for seat A, key ch-4416, 0.50, confirmed. There is no charge row for seat C.
- **e26:** charge, key ch-4417, 0.50, confirmed, written again by the restarted worker.
- **r9:** latest row `open`, amount 1.50. The billing account charges each seat at most once, at a fixed 0.50, so r9 holds the most these three seats can cost.
- **Allowance:** limit 4.00, spent 1.10, reserved 1.50, unknown_cost empty, remaining 1.40.

Work it out before reading on.

**Who got what:**
- A's ballot is a vote for g4, provided A's pieces are current.
- B cast no vote. g4-B is unknown, not pending, because nothing is still running it. It is not dispatched again until its destination shows it absent.
- C's ballot is confirmed but unusable, because it reviewed a stale p2. Its criticism anchors stay; its vote does not count.

**What it cost:**
- e23 and e26 share key ch-4417. They are one charge for B, counted once.
- A and B each cost 0.50. These are two keys, two equal charges and two costs, so the known cost is 1.00.
- B's attempt timed out without a return and was still charged. That charge counts once. The timeout adds no cost, and g4-B stays unknown only as an effect.
- C's charge is uncertain, because a missing charge row is not absence. It is 0 or 0.50. e22 is unknown. So r9 cannot settle yet.
- The hold caps the liability: r9's 1.50 already covers C's worst case, and B cannot be billed again. r9 stays `open`, reserved stays 1.50, unknown_cost stays empty, and remaining is exactly 1.40. Report apart from it the uncertain money (0 to 0.50, inside r9), the unresolved effect (g4-B) and that no launch is authorized.
- Release condition: C's charge is found or shown absent, and g4-B is confirmed or absent at its destination. r9 then settles once. With no charge for C: committed_cost 1.00, spent 2.10, reserved 0, remaining 1.90. With C charged: committed_cost 1.50, spent 2.60, reserved 0, remaining 1.40.
- Affordable next work: new reservations up to 1.40, each under the owner's words. The open effect still blocks dispatching g4-B again. The rows set no time or attempt limit, so money is the only unit to show.
- Without the per-seat ceiling, C's charge would be uncovered. Under approved work r9 would get a row with state `unknown`, and in any other mode a would-be row. r9 would go into unknown_cost, remaining would become `unknown`, and nothing new would be funded.
- Releasing r9 now because "C probably wasn't billed" would be a refund by guess.

**The plausible wrong reading:** "Two seats returned and 2.40 is left (4.00 − 1.10 − 0.50), so rerun B." This makes four mistakes:
- it counts C's stale vote;
- it merges A's and B's equal charges into one;
- it subtracts that one charge in place of the open reservation;
- it dispatches a duplicate of g4-B.

The opposite mistake writes remaining as `unknown` because C might be billed. r9 already holds C's worst case, so the headroom is known.

**The owner's real decision:** approve, in one consent, read-only verify-only checks of C's charge and of g4-B's destination, or stop here. Neither check writes to the audited ledger. Any other new work within the 1.40 needs its own approval.

## Jobs

Each job draws on the joins it needs. The only fixed order is the one its writes require.

### Status and handoff prompt

Interpret the supplied material only. For each join, return what holds, what is unknown, and the would-be rows.

The handoff prompt names:
- the job_id and the working copy path;
- the ledger sha256 as supplied, or `unknown`;
- the latest decision seq;
- open unknowns and unsettled reservations;
- the next session's mode, the session checks it runs first, and the actions outside it;
- the single question for the owner.

### Opinion

Use the same input limits as status. Give the judgment the owner asked for, and name the join each claim rests on. When a peer view would help, propose it as a separate request through [advise.md](advise.md). Opinion itself consults no one.

### Audit of a finished run

Under verify-only:
1. From the skill folder, run `python3 -I scripts/gauntlet_check.py verdict AGREEMENT BALLOT_DIR`.
2. Where an export exists, run `python3 -I scripts/gauntlet_check.py recheck AGREEMENT BALLOT_DIR EXPORT`. Both commands are documented in [format.md](../references/format.md). A required export that is missing is never excused. Neither is a final integrated result that nobody has rechecked. Each is a mismatch, reported as a mandatory unknown.
3. Check each effect at its destination.
4. Compare the results with export_verdict, recheck_result, proof_level and the last stop row.

Report every mismatch, including the last reviewer's recorded cost. Correct nothing. Findings go in the reply. When the owner granted a fresh review ledger at an exact path, they may go there as rows instead. They never go in the audited ledger.

### Approved recovery

Act only on the actions and destinations in the latest authority row whose anchor resolves to owner words, and only after the session checks and path checks under Ledger operation pass. Before each new effect, all of these must hold:

- the identity key has no confirmed, pending or unknown row at its destination;
- the work is fundable, and its reservation row is written first;
- the seat and host capability are observed live, per [hosts.md](../references/hosts.md);
- each input the effect uses is compared, current digest against frozen digest;
- where the effect relies on a retained panel export, that export exists and passes recheck when it is relied on;
- unresolved criticism is carried forward.

An effect that produces the first export, or builds part of the integration, needs neither to exist beforehand. A required export that is missing, or a joined output not yet judged as a whole, is a mandatory unknown. It blocks every action that relies on it and every claim of a final result, and it is never excused. Before the generation is reported final, the joined output is judged as a whole.

A failed condition stops that action, and the failure goes to [diagnose.md](diagnose.md). Work continues on pieces that do not depend on it. Each new ballot comes from a fresh session through [dispatch.md](dispatch.md).

### Scheduling

A schedule exists only when both of these hold:
- the owner names the cadence, scheduled_mode, allowance_per_run and expiry in this conversation;
- [hosts.md](../references/hosts.md) shows the scheduler is live.

Then:
- Record the row with its consent_anchor. Add host_entry_id only after reading the entry back from the scheduler.
- A scheduled resume needs its own authority row.
- Each scheduled run is an effect of kind `scheduled run`, with its own reservation drawn from remaining.
- Revocation, expiry, a stop or exhaustion shuts every schedule down. When the host cannot shut one down, record `shutdown not possible` and tell the owner.

### Lead replacement

A new lead or writer needs a decision row anchored to owner words. The new writer block cites set_by_decision_seq. The outgoing writer's open and unknown reservations and all of its effects carry over unchanged. A takeover runs the session checks under Ledger operation.

Until Session check 2 passes, the new writer returns would-be rows only. Once it passes, each pending effect the old writer started is checked again at its destination in a fresh process. One that the check cannot settle gets a new row labelled `unknown`.

### Stops

A stop row records:
- last_reviewer and last_reviewer_cost;
- last_reviewer_cost_state: `committed` when that reviewer's reservation has settled, otherwise `reserved`, with last_reviewer_cost holding the reserved amount;
- every unsettled reservation, open or unknown, and every pending or unknown effect.

The row is never rewritten. What may follow depends on its state:

- **`stopped`:** resume the same job_id only when the owner says resume.
- **`exhausted`:** continue only after the owner raises the limit, recorded as an authority row.
- **`terminated`:** the job is closed. Further work needs a successor.
- **A "cancel":** halt new effects at once, ask whether the owner means stopped or terminated, then write the row their answer names.

A stopped run never restarts by schedule or timer unless the owner says so.

### Restart or successor

A restart keeps the job_id. It needs all of these:
- an unchanged agreement_sha256, or for a loop with no panel an unchanged bar_sha256;
- a stopped job, or an exhausted job with a raised limit;
- the owner's words.

A successor needs:
- a new working copy from [ledger.json](../assets/ledger.json), copied only after the path checks under Ledger operation;
- a new job_id;
- predecessor_job_id;
- predecessor_spent equal to the predecessor's final spent;
- each predecessor reservation still open or unknown, entered as a mandatory unknown.

A successor under a new agreement also needs authority that names that agreement.

## Ledger operation

Keep one working copy:
- at the exact path in paths.ledger_path, under paths.workspace_root;
- in its own folder, which holds nothing else and is separate from every ballot_dirs entry, from exports_dir, from every operator_scratch_dirs entry and from the agreement's folder, with none inside another.

A verify-only review ledger is a new file at its own expressly granted exact path. It is never the audited working copy. The template is never edited.

**Path checks.** Run these before reading, copying or writing the ledger or any local file:
- Resolve the path from workspace_root one component at a time, without following links. A `.`, `..` or empty component fails, and so does a link or an alias.
- Every ancestor must be a real folder.
- **Reads:** the target lies inside an explicit read grant, paths.read_only_inputs or a path listed under Readable paths in the frozen bar, and is an existing regular file with one hard link. Anything else is not read. An evidence file that cannot be read is reported unread and never listed as hashed.
- **Writes**, deletion and replacement included: the file itself is a regular file or does not yet exist, and a target in paths.protected, or inside a protected folder, fails. Protection grants no read.
- **Product writes:** the target passes **Writes** in [SKILL.md](../SKILL.md). Compare by component: the grant's components equal the target's leading components. A shared text prefix, a pattern or a parent of the grant fails.
- **Ledger writes:** the target equals paths.ledger_path exactly, and that path lies outside every operator_scratch_dirs entry.
- **Operator records:** the bar, panel files and reviewed operator records each go to their own location in the frozen bar; scratch goes under an operator_scratch_dirs entry. Each target lies outside the product and the ledger's folder and is a new file, per **Writes** in [SKILL.md](../SKILL.md). The workbench goes only to the bar's exact workbench path, as [loop.md](loop.md#workbench) describes.

A path that fails is not used, and the failure is reported.

**Session checks.** Run these on start, on takeover and before a handoff:
1. Check for a competing controller as [advise.md](advise.md) describes. If one is found, write nothing and report it.
2. Confirm no other writer is active. This holds only when the copy has no writer block, the recorded writer.host_session is this session, or the host shows that session ended.
3. Confirm exclusive ownership of the working copy. Either the host shows no other session holding it, or this session holds a lock observed per [hosts.md](../references/hosts.md).

Any check that cannot be completed blocks every write, and the session returns would-be rows.

Only writer.identity, in writer.host_session, appends rows and updates the current-value blocks. The one exception sets the writer. After every session check passes, the successor the owner designated confirms the copy still matches its last snapshot. It then writes its decision row and the new writer block together in one write and reads both back. After that, only that writer writes.
1. Read the copy and confirm its latest rows match your last read-back. A row you did not write means a competing writer: stop and report it.
2. Append the row.
3. Read the copy back and confirm the new row is the latest for its id.

Further rules:
- A correction is a new row with the same id. A decision correction names supersedes_seq.
- Use only the template's state words, and make sure every anchor and path resolves.
- Write `unknown` where a value cannot be established, and list it in unknowns.
- The ledger never holds its own digest. Compute the sha256 after the final write and give it in the reply and in the handoff prompt.
- questions.asked stays within invited_limit. At the limit, report what is blocked.

## Handing over the next step

End with one line for the owner containing:
- the decision they face;
- the single action a yes would start, with its mode, destination, and reservation amount or `unknown`;
- what holds if they say nothing: no spend, no dispatch, no schedule change.

That line is the input to the next-step decision. This procedure stops there.
