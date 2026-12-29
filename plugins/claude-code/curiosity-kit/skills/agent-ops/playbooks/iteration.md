# Run one feedback cycle

Use this when you improve a result in rounds and must decide after each one whether another is worth its cost. Acceptance terms stay fixed for the whole run. Comparing candidates under criteria frozen in advance is a different job, in `playbooks/frozen-trial.md`.

## Case

A small museum needs alt text for 120 collection images. Each round, curator Maya checks a fresh random 20 against three terms: it names the object, adds nothing that is not visible, and stays under 150 characters. Acceptance is 18 of 20. The budget is 4 rounds, $10 of model spend and 2 hours of Maya's time.

## One cycle

1. **Read what remains.** Add current and earlier charges, by hand or with `spend`. If any amount is unknown, the total is a lower bound, so at most the allowance minus that total remains. If a conflict withholds the total, what remains is unknown, so do not start. If what remains cannot cover a round plus its review, do not start. Report exhaustion.
2. **Change one thing** and write it down. A single change lets the result tell you something.
3. **Run the round** on all 120 images. Maya draws her sample after the drafts exist.
4. **Record** the change, the passes and every charge. Give each real charge its own ID, such as the provider's charge ID. A retry that the provider billed again is a new charge with a new ID. The same charge seen again, in a resent receipt or a later record, keeps its ID and counts once.
5. **Decide.**
   - 18 or more pass: stop, accepted.
   - Passes rose by at least 2: run another round if the budget allows.
   - Passes stayed level or fell: stop for no progress. An identical round only hopes for luck.
   - The round or budget limit is reached: stop and report the best round.

## Worked path

Round 1 passes 13. The change "describe only what is visible" gives 17 in round 2. A character-limit reminder gives 17 again in round 3, so the run stops for no progress with acceptance unmet. The round 2 drafts stay as the best result. The worker's note that round 3 "reads more clearly" has no count behind it and changes nothing.

Lowering acceptance to 17 at this point would be a revision, not a pass. It needs a new generation, and the earlier rounds keep their record under the original terms.

Spend is $6.40 known, with one charge unknown. Spend is therefore at least $6.40, and at most $3.60 of the budget is left. Maya used 95 of her 120 minutes.

## Finish

Hand over one line per round with the change, sample size, passes, charges and decision. Then give the best result, the reason the run stopped, the total spend and whether it is exact, and the next human choice. Here Maya reviews the three remaining failure patterns before anyone approves more rounds.

If no more rounds are approved, the run goes through cancelling and ends `cancelled`, because acceptance was never met. `closed` is only for a run whose every mandatory output is accepted.
