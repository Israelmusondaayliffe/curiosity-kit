# Portfolio: reconcile totals and compare runs

Use this to total cost and outcomes across several runs and to state which comparisons the numbers support. It only reads. For totals or a comparison across the population, start from the generations that `playbooks/intake.md` settled, list a run whose generation or state is not given as not given, and do every step below. For a narrower question, use Direct questions.

## Direct questions

For a question about a transcript or supplied lines, answer that question from those lines: the decision first, then the facts shown, then the handoff.

- A state, generation or outcome the lines do not show is not given. Never infer it.
- A line repeated word for word is one item shown twice, never a disagreement.
- A total asked for here is only a total, not a portfolio analysis. It covers only the supplied lines and counts charges as step 2 does, so it is a lower bound only while an amount stays unknown. Add a rate, ratio or interval only when asked.
- Several supplied records are no request for statistics. Count outcomes or compare runs only when asked.
- Suggest a change only when a supplied line shows the problem it fixes.
- Report findings with the lines they rest on, and state what stays uncertain. Leave out the reading itself, the files or procedures consulted and other routine steps.
- To show nothing changed, hash each actual input file with `shasum -a 256 PATH` before and after, and give both hashes. Without both, say the check was not done. Pasted text has no file to hash, so that check is the owner's to run on the real files.

## Steps

1. **Fix the population.** List every run in scope with its applicable generation, and group the runs into cohorts. Compare two cohorts only when they share the task, the period and the acceptance terms, and differ in the one thing being compared, such as the worker setup. Report any other cohort beside them without comparing it.
2. **Total cost.**
   - **One run:** run `spend` with the run's current record first and its archived generations after it (`references/record.md`).
   - **A cohort or the portfolio:** name one current record first and every other record in scope after it, up to 50 history files. `inclusive` then counts each charge ID once across runs.
   - **Shared IDs:** an ID found in two runs is one real charge. A repeated identical line is that charge once. A different amount or unit is a conflict (below). Find which runs share it by hand, and flag both.
   - **Too many files:** more than 50 history files gives `input.too_many`. Total by hand instead, because separate calls cannot see each other's IDs.
   - **Units:** keep them separate.
   - **Unknown amounts:** a `null` amount resolves from a known amount with the same ID and unit, in either file order. Anything left `null` makes the total a lower bound.
   - **Conflicts:** two known amounts or two units for one ID withhold every total in that call. Run each run alone to find which runs still have a total, and report the rest as withheld.
3. **Count outcomes.** Start from each run's state, then check the run against its evidence.
   - **P:** `closed` runs whose every mandatory output you confirmed as accepted with its required evidence under `playbooks/proof.md`.
   - **C:** `cancelled` runs. They are finished and will never be accepted. Record why each one stopped, such as failed checks or a person's stop.
   - **U:** every other run, whose outcome is not yet known. That includes `active`, `paused`, `cancelling` and unreadable runs, and any `closed` run without checkable evidence.
   - **N:** the runs in scope. Confirm that N = P + C + U.

   Every run's spend counts, whatever its outcome.
4. **Ratios.** Write each ratio as an unreduced fraction, or as "none" when its denominator is 0.
   - **Acceptance:** from P/N to (P+U)/N.
   - **Cost per accepted run:** the total spend of all runs, cancelled ones included, divided by accepted runs. When U is above 0, it lies between spend/(P+U) and spend/P.
     - When P is 0, the upper limit is none.
     - When P + U is 0, the ratio is none. Report the total spend and say that nothing was accepted.
     - When the spend is a lower bound, the upper limit is unknown.
     - When the spend is withheld, the ratio is withheld.
5. **Compare** only cohorts that step 1 allows. Call one cohort's acceptance higher only when its P/N exceeds the other's (P+U)/N, which makes it higher however the open runs end. Call its cost per accepted run lower only when its upper limit is below the other's lower limit. Otherwise, neither is shown higher or lower. These statements describe these runs only, and few runs say little about future ones.
6. **Sampling spread, on request only.** For one cohort with U = 0 and N above 0, give a 95% Wilson interval. With p = P/N and z = 1.96, the centre is (p + z²/(2N)) / (1 + z²/N), and the half-width is z × √(p(1-p)/N + z²/(4N²)) / (1 + z²/N). The interval assumes the runs are independent and come from one unchanging process. It is not a test between cohorts. Never set it against another cohort's interval or bounds to name a better cohort.

## Example

**Cohort A** has ten runs: P 7, C 2 (both stopped after failed checks) and U 1 (paused).
- **Spend:** one `spend` call over all ten runs' records gives 63.00 usd known, with `exact` false because two charges are `null`. Adding each run's own total instead gives 65.40, because charge `review-0918` at 2.40 usd appears in two runs' records.
- **Acceptance:** from 7/10 to 8/10.
- **Cost per accepted run:** at least 63.00/8, which is 7.875 usd. Its upper limit stays unknown until the `null` charges are found.

**Cohort B** has the same task, period and acceptance terms with a different worker setup. It has six runs: P 5, C 1 and U 0, with exact spend of 36.00 usd.
- **Acceptance:** 5/6.
- **Cost per accepted run:** 36.00/5, which is 7.20 usd.

**Comparison.**
- B's 5/6 is above A's upper limit of 8/10, so for these runs B's acceptance is higher however A's paused run ends.
- B's 7.20 is below A's lowest possible 7.875, so B also cost less per accepted run. A's `null` charges can only raise A's figure.
- Neither statement shows that B will do better on later runs. If asked, B's Wilson interval is 0.44 to 0.97. A has no interval while a run is open.

**Variations.**
- Had A ended with P 0 and U 0, its acceptance would be 0/10 and its cost per accepted run none, with 63.00 usd reported as total spend.
- Had one of A's charges shown two known amounts, A's spend and cost per accepted run would be withheld. Only the acceptance comparison would stand.

## Done when

Each run has an exact total, a lower bound or a stated hold. Each ratio names its numerator, its denominator and its limits, or says none. N = P + C + U holds for every cohort. No input changed.
