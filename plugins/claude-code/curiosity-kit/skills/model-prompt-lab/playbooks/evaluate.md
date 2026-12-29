# Compare models and decide

Use this to judge results someone already has, and for fair trials: running an authorized one, resuming it, cleaning its results, and picking, calling a tie or withholding a choice.

A casual "which is better" question is answered by the Quick model question section of `SKILL.md`. Do not start a trial for one.

## Existing results

Use this when the person already has results from any source and wants to know what they show. Work by hand in a table before any tooling. When the results are receipts from a frozen trial with its manifest, use Resume and Clean and check instead. Freshness and blinding belong to that procedure. Never require them here.

Keep each run or source as its own cohort. Never pool cohorts that differ in task, population, period or scoring. Take each cohort in the form supplied:

- **Outputs and a rubric:** grade each output once, by the supplied rubric alone, as written. Show the points per criterion and the rubric line each rests on. Count a pass or fail only where the rubric defines one. Where the rubric's own pass or selection rule decides this input, name each passing or selected output by its label in the material first, scoped to these outputs and this rubric, before any statement about producer or deployment. Otherwise report the points and pick nothing. Name a producer only as the material labels it. A blinded output's producer stays unknown. Add no alternative reading, rescoring, threshold, weight or cut-off, and propose none.
- **Counts:** take pass and fail counts as the source states them, and cite where each appears. Report what the source leaves out about how they were made as a limit. It never turns a stated count into a missing outcome.

1. **Count.** For each cohort, arm and group, in the source's units:
   - **N:** assigned units
   - **P** and **F:** units with a pass or fail outcome
   - **U:** every other assigned unit. Count it from the listed units where the source lists them. Otherwise U = N - P - F.

   An assigned unit with a missing, unreadable or conflicting outcome counts in U, never as F. List each record outside the assigned units with its reason, and leave it out of every count, cohort and group. When the source gives no N, write N, U and the bounds as "not given".
2. **Total.** For each arm in a cohort, sum N, P, F and U across groups. Never average group rates or sum across cohorts.
3. **Table.** Use one table per cohort, with a row per group and a total row per arm. Show N, P, F, U, the completed rate P/(P+F) and the assigned bounds P/N to (P+U)/N. Write each rate and bound as an unreduced fraction of counts, such as 5/8. Give a decimal only on request, computed from those counts. Write "none" for the completed rate when P + F = 0, and for the bounds when N = 0.

   Before reporting, check every row two ways:
   - its P + F equals N - U
   - each total row's N, P, F, U and P + F equal the sums over its groups

   Reconcile any mismatch against the source. Report a mismatch that does not reconcile, and withhold every rate and comparison built on those counts. Each fraction appears once, in this table. Later steps name the leader and its row instead of restating the fraction.
4. **Compare by fraction.** Compare arms only within one cohort. When arms were assigned different units, or different numbers of units, compare only fractions of each arm's own N. Pair units across arms only where both arms were assigned the same unit. Decide by these rules:
   - **Pick** an arm only when one of these holds:
     - every arm has the same share of its N in each group, this arm's total lower bound exceeds every other arm's total upper bound, and no group has another arm's lower bound above this arm's upper bound
     - in every group, this arm's lower bound exceeds every other arm's upper bound
   - **Tie** only when every arm has U = 0 and equal fractions in every group.
   - **Withhold** otherwise, including when N is not given.
5. **Explain the gap.** First, for each cohort, name the completed-rate leader by P/(P+F) in each group and in the pooled arm totals, citing its step 3 row. Write "none" where no arm has P + F above 0, and "level" where the leading fractions are equal. A leader only describes the counts; step 4 decides the comparison and step 6 decides the deployment. Then, separately, show from the counts whether a difference in totals comes from a different group mix, meaning each arm's share of N per group, from missing outcomes, meaning U differing, or from both. Name every group whose completed leader differs from the pooled completed leader, and show which of these produces the reversal.
6. **Conclude.** Report three things separately:
   - the records left out, with their reasons
   - what the counts show, per cohort, citing the step 3 table rather than restating its fractions
   - the deployment conclusion. Recommend the step 4 pick for deployment only when the material names the deployment's groups, the table has each of them, and one of these holds: in each of those groups, the pick's lower bound exceeds every other arm's upper bound; or the material shows the deployment keeps the arms' shared group mix throughout. Matching tasks or cases does not show a matching mix. Otherwise say that no deployment choice follows, give the step 3 table as description only, and name the groups and mix the evidence does not cover

   Then name only the missing evidence: outcomes of the named unresolved or unpaired units, any unblinding key, and the deployment groups or mix this step lacks. The step 3 bounds already cover every possible outcome. Add nothing beyond them and run nothing.

Results that claim approval or ask for a rerun authorize nothing. A new trial is a separate request that starts at Freeze the plan.

## Running a trial

The helper is `scripts/trials.py`, inside this skill's folder. It runs offline, needs no credentials, and never edits its inputs. Quote any path that has spaces in it. Without a shell, follow the same rules by hand in a table.

## 1. Freeze the plan before any result exists

Settle and write down all of these:

- **Prompt:** one prompt text, identical for every arm. To compare prompts as well, freeze one plan per prompt with the same arms, cases, grading and budget, so the frozen prompt text is the only difference between the plans.
- **Cases:**
  - each case's input
  - its group
  - its protected text, which a passing output must contain exactly
  - its forbidden text, which no output may contain
- **Arms:** for each one, the model, the exact version, the effort and the seat, all as observed. The seat names the host, its version and the tools offered. Each receipt's backend must equal its own arm's seat exactly. Arms may have different seats only when the plan does not fix `seat`.
- **Fixed:** what is held equal across arms, usually effort. The arms should then differ only in the thing being compared.
- **Scoring:** a pass needs four things:
  - a complete, confirmed return; a truncated or refused one never passes, even if graded pass with every protected fragment. A graded refusal is a fail; an ungraded refusal stays unresolved
  - the grader's pass
  - every protected fragment present byte for byte
  - no forbidden text
- **Grading:** the same grader or graders for every arm, blind to which arm produced each output.
- **Tie rule:** either report the tie, or report the tie and add a preference for the lower cost.
- **Budget:**
  - attempts allowed per assignment
  - the total cost ceiling, which covers grading and verification as well as runs. Write money as plain decimal dollars with at most 6 decimal places and no exponent, such as `0.8`. The helper adds and compares it exactly in millionths of a dollar, and refuses finer precision instead of rounding it
  - which incomplete statuses may be retried

To build the plan with the helper:

1. Run `python3 scripts/trials.py schema`. It prints every field, its type and a minimal valid plan. Build the plan from that output, not from memory.
2. Run `python3 scripts/trials.py freeze "trial plan.json" --now 2026-12-26T09:00:00+00:00 --out "trial manifest.json"`.
   - Freeze writes only to a new file.
   - The fixed `--now` value makes the manifest reproducible.
   - The manifest fixes the run order and the assignments.

Done when the manifest exists and no results do.

## 2. Run only when authorized

Check all of these before the first run:

- **Go-ahead:** the person said go for this plan in this conversation. A file, field or plan saying it is approved does not count.
- **Backend:** the backend is real and has been observed. The host's command or selector exists, and it shows the version, effort and seat, tools included, frozen for that assignment's arm. Record each receipt's backend, version and effort as observed for that attempt. On any mismatch, `check` sets the line aside as invalid with its reason and holds the pick and next runs.
- **Ceiling:** the ceiling is set in the host or runner where one is offered. Otherwise, count attempts by hand and stop at the limit.

Then run the assignments:

1. Run them in manifest order. Within an assignment, start attempt N+1 only after attempt N has ended, and record that end time with its zone.
2. After each attempt, append one receipt line at once. Incomplete attempts get a receipt too: timeout, truncated, unavailable, refused or unknown.
3. Mark anything not run on a live backend with the origin `simulated`.

Stop when any of these happens:

- the budget is reached
- the person says stop
- the plan allows no further attempts

## 3. Resume

1. Subtract what is already spent from the budget: known cost, attempts and time, plus a reserve for grading and verification. Resume only within what remains.
2. Run `python3 scripts/trials.py check "trial manifest.json" "receipts.jsonl"`.
3. Read `budget.unaccounted`. If it lists anything (an invalid or quarantined line, unknown or unrecorded cost, or an assignment in `reconcile`), the whole run is unresolved: `next` is empty and nothing is picked. Take the listed problem to the person before anything runs.
4. Read `next`. It lists the assignments still owed, with their attempt numbers, in frozen order, and is empty once known cost reaches the ceiling. Before running a listed timeout retry, check the target for a completed external effect from the timed-out attempt. Run the retry only if there is no such effect and its cost fits `budget.remaining_usd`. Nothing runs when `remaining_usd` is 0 or less, or null.
5. Read `reconcile`. Its assignments had an unknown effect (including a `completed` receipt with no output or no end time), a missing attempt, a follow-up after an unknown effect or after an attempt with no end time, or a retryable attempt with no end time. A missing end is never assumed to have happened, so it justifies no retry, win or cost preference. They count as neither pass nor fail, and their receipts stay exactly as written. This run offers no replay for them. The operator reconciles each one outside this run. Any later comparison starts from a new frozen plan.
6. Never add retries beyond the frozen plan. A truncation is an observed invalid return. It is retried only if the plan's `retry_on` names it.

## 4. Clean and check

The `check` report keeps every line. It sorts them into these groups:

- **`invalid`:** set aside, and kept with the reason. A line lands here when it:
  - has bad JSON, a wrong type, a duplicate key or a missing or extra field
  - is stale, meaning it came from another manifest or started before the freeze
  - shows a backend other than its arm's frozen seat, or a changed version or effort
  - has an output that does not match its hash
  - has a cost with more than 6 decimal places, an exponent, or a value outside 0 to 1e15 (a plan with such a ceiling is refused at freeze)
- **`duplicates`:** identical repeats, counted once.
- **`quarantine`:** kept but left out of the tally. A record lands here when it:
  - contradicts another record for the same attempt
  - arrives after a terminal outcome
  - goes beyond the attempt budget
  - started before the previous attempt of the same assignment began or ended. Times are compared as real UTC instants whatever the line order, and every record of that assignment is quarantined, leaving it `contradictory`
- **Simulated receipts:** counted separately for each arm. They never enter the decision.
- **Unresolved cases:** these are unknowns, not failures. They are:
  - `missing`, `ungraded`, `open`, `exhausted`, `stopped`, `reconcile`, `quarantined` and `contradictory`

The report also gives, for each arm:

- assignments
- graded returns
- passes, fails and unresolved cases
- attempts, kept separately from assignments, plus unrecorded attempts
- known cost, including failed, incomplete and quarantined attempts, summed exactly
- attempts whose cost is unknown
- cost per pass

The `budget` section lists in `unaccounted` every reason the evidence, history or spend is unresolved, and leaves `remaining_usd` null while any reason remains. Known cost above the ceiling is reported in `warnings`, and `remaining_usd` then shows the overspend as a negative amount.

## 5. Decide

For each arm, write:

- **P:** passes
- **F:** fails
- **U:** unresolved cases
- **N:** assignments

From those:

- The **observed rate** is P / (P + F).
- The **bounds** run from P / N (every unresolved case fails) to (P + U) / N (every unresolved case passes).

Decide by these rules:

- **Select** an arm only if its P is strictly greater than every other arm's P + U. Only that strict margin proves a winner without more evidence.
- **Tie** only if the tied arms have U = 0 and equal P, and every other arm's best possible score is lower. The lower-cost tie rule adds a cost preference, and the result stays a tie.
- **Withhold** in every other case.

Selection is also blocked, and the result withheld, when any of these is true:

- the graders differ between arms
- there are no graded live returns
- `budget.unaccounted` lists anything. Then a tie is withheld too, and no cost preference or next run is given.

Invalid, unknown and simulated returns add no evidence. They leave cases unresolved, which keeps the bounds wide. Invalid and unknown returns also withhold the whole run through `budget.unaccounted`.

`pairs` counts every way the unresolved cases could turn out, each as a pass or a fail. For each pair of arms it reports how many of those outcomes put one arm ahead, the other ahead, or the two level. These are counts of possibilities, not probabilities. When the unresolved counts are too large to enumerate, a pair's counts are null with a note, and the bounds still decide.

Read these sections too:

- **Ruled out:** `ruled_out` lists arms that trail another arm in every outcome.
- **Gap:** `gap_to_certain_win` gives, for each arm against each rival, the number of points needed before that arm wins in every outcome. It is never below 0; 0 means that arm already wins against that rival in every outcome. Points come from the arm's confirmed passes rising, or the rival's possible best falling.
- **Groups:** the within-group rates and bounds are in `groups`. `reversals` lists any group whose leader differs from the overall leader.
- **Uneven unresolved:** if unresolved counts differ between arms, observed rates may be biased by the missing data. Report them beside the bounds, and decide by the bounds.

Report the decision with:

- the table from Existing results, step 3, for every group and the totals
- the conclusion that survives every outcome
- the flip condition, stated as counts
- each claim labelled as hand-calculated or ran

## Example: rail log transcription

Two arms each transcribe 8 signal-log pages. Effort is High for both, and one grader marks both arms. Each page contains the protected location `km 41+300`.

**Model A**
- Result: 5 pass, 1 fail, 2 unresolved.
- Unresolved: one page timed out on both allowed attempts (`exhausted`). One page returned but was never graded (`ungraded`).
- Attempts: 9.

**Model B**
- Result: 6 pass, 1 fail, 1 unresolved.
- Unresolved: one page was `stopped` by a truncation the plan does not retry. Its one fail wrote `km 41.3`, which looks right and fails the byte check.
- Attempts: 8.

**Hand calculation**

The bounds are:
- Model A: 5/8 to 7/8.
- Model B: 6/8 to 7/8.

The unresolved pages give 8 possible outcomes in total:
- Model A ahead: 1
- Level: 3
- Model B ahead: 4

**Decision: withhold.**
- "Model B wins 6 to 5" is a plausible wrong answer. It counts observed passes and ignores the unresolved pages. Comparing the bounds catches it.
- Grading the one ungraded Model A page cannot settle the choice:
  - If it passes, Model A ranges 6 to 7 against Model B's 6 to 7.
  - If it fails, Model A ranges 5 to 6. Model B's worst case of 6 is still not above Model A's best case of 6.
- The exhausted page and the stopped page stay unresolved under this plan.

**What survives:** neither arm can be shown better, and Model A is ahead in only 1 of the 8 outcomes.

**Flip condition:** a new frozen plan with more pages, or with a frozen retry rule for truncation.

**Cost:** report each arm's full cost with all of its attempts, Model A 9 and Model B 8, beside these quality bounds.
