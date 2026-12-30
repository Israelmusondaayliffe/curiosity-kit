# Run a small recurring service end to end

Use this when one owner runs a short repeating service that must stay inside its contract, change course when it deteriorates and end cleanly. Every step works by hand. The commands in `references/record.md` are optional and never certify that a week is done.

## Case

Bea runs a hardware shop. Each Monday a worker turns the supplier's price sheet into the shop's web price list. Bea checks the draft, then publishes it. She approves eight weeks, $20 of model spend and 30 minutes of her own review a week. That approval covers every weekly run inside this scope until the scope changes.

## Steps

1. **Contract.** Before week 1, add nodes for each week, such as `draft-w1`, `check-w1` and `publish-w1`. Give each check an `accept` that Bea can test: "15 random lines match the supplier sheet times the markup, to the cent." Write the stop terms beside them: eight weeks complete, the $20 used up, any week's 30 review minutes used up, two failed checks in a row, or Bea says stop. The first term met stops the run at that point. Going past a limit needs Bea's new approval in this conversation, and an unused balance of another limit approves nothing. An `unknown` publish effect does not stop the run. It holds the next publish until the live page settles it.
2. **Start of each week.** Confirm that the record is `active` and that `pwd -P` matches `binding.workspace`. A `paused` or `cancelling` run starts nothing. If a publish effect is still `unknown`, drafting and checking may run. Nothing publishes or retries until the live page settles that effect.
3. **Draft and check.** Bea compares her 15 lines herself. That is direct observation (E2 in `playbooks/proof.md`). A worker note saying "all prices verified" is an annotation and decides nothing.
4. **Publish** only after a passing check. Open the live page, confirm it matches the accepted file and record the effect as `confirmed`.
5. **Account.** Record each model call and Bea's review minutes as charges. Add each charge ID once, by hand or with `spend`. Before each check, note the money and the week's review minutes left. When either reaches zero, stop there under step 1, even mid-check. Nothing publishes, and an unfinished check is not a pass.

## Worked path

Weeks 1 to 3 pass and publish. In week 4 the supplier adds a pack-size column, and the draft reads it as the price on 23 lines. Bea's sample hits 3 of them, so `check-w4` fails and nothing publishes. She corrects the column mapping as generation 2. The fix stays inside her approved scope, so it needs no new approval. The correction makes `draft-w4` and `check-w4` stale. Both reopen, the redraft runs, and a fresh 15-line check passes. Her two week-4 checks take 25 of her 30 minutes.

The publish then times out, and the site does not load for an hour. The effect is `unknown`, so Bea neither retries nor republishes. When the site loads, the live list matches the accepted file. The effect becomes `confirmed`, nothing was sent twice, and week 5 runs normally.

In week 6, a new supplier change breaks the draft again. Bea's sample already shows wrong prices when her review reaches 30 minutes, so `check-w6` fails and her week-6 review allowance is used up. That is the first limit exhausted, so she stops reviewing at that point. Nothing publishes, and no week 7 work starts. Unused money does not override the stop, and Bea gives no new approval. Bea sets the run to `cancelling`. She sets every open or held node, including all of weeks 7 and 8, to `cancelled`. She confirms that no publish is pending and no effect is `unknown`, then sets the run to `cancelled`. It cannot be `closed`, because weeks 6 to 8 never produced an accepted list.

## Finish

The close-out lists each week as published and confirmed, or as cancelled with its reason. It gives the total spend and the stop reason. The spend is marked as a lower bound if any amount is unknown, or as withheld if a charge conflicts. It names the next human step: ask the supplier for a stable sheet, or price by hand. The week 5 list stays live, which is the correct result.
