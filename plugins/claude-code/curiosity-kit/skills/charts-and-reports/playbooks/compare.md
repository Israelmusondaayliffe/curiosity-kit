# Compare

Use this when the answer depends on how numbers relate to each other. The inputs come prepared by [data.md](data.md). It is done when the comparison, its form and its headline are fixed and checked.

## Choose the smallest honest comparison

Pick the one comparison the question or decision turns on. That is usually this option against that one, this period against its matched prior period, or this group against its target. Both sides need the same measure, unit, window and definition. When it needs several comparisons, lead with the one that would change the answer.

Then choose the form. When the user asks for a form, such as a chart of a single value, deliver that form, and mention a plainer one in a line if it would read better. Otherwise:

- **No comparison:** use this when the windows cannot be matched, the definition broke, or the bounds allow any ordering. Report any matched part that can be compared, withhold the unmatched total, and say what would settle it. This is a complete answer.
- **Text:** use this for one or two numbers or a single difference. One sentence carries it.
- **Table:** use this when the reader needs exact values, the columns differ in unit, or there are many cells to look up.
- **Chart:** use this when the shape across three or more categories or periods carries the point. Continue in [chart.md](chart.md).

## State differences in the right unit

A share moving from 12% to 15% is 3 points and 25% higher in relative terms. Lead with points for shares. Give relative change only with both ends shown. A count that "doubled" from 2 to 4 is still 4 events, so show the counts.

Against a target, apply the threshold reading from [data.md](data.md). A result equal to an "at least 95%" target meets it, and a result equal to a "more than 95%" target misses it. When the bounds straddle the target, the answer is "not determined by these records".

## Pooled and subgroup directions

When the pooled number moves one way and the subgroups move the other way, test whether composition accounts for the difference before you report either direction. The split needs groups that are exclusive, exhaustive and stable across both periods, each with integer hits and totals. A group with a zero total in either period has no rate there, so this split does not apply: keep the group in the table with its counts and report the pooled change without a split. Exposure rates, such as incidents per hour, need a different method.

Hold the first period's group shares fixed, then compute:

- **Counterfactual:** each group's first-period total times its second-period rate, summed and divided by the first-period grand total.
- **Within:** the counterfactual minus the first pooled rate. This is the rate change at the fixed mix.
- **Mix:** the second pooled rate minus the counterfactual. This is the mix change at second-period rates.
- **Check:** within plus mix equals the total change.

Run `python3 scripts/mix.py GROUP OLD_HITS OLD_TOTAL NEW_HITS NEW_TOTAL [...]`. It returns the totals, per-group rates, the first-mix counterfactual and the within and mix point split. Without the script, compute the same values by hand as fractions in a table.

The split is accounting. It shows how much of the pooled change the mix accounts for under the fixed mix you chose, and a different fixed mix gives a different split. Name the mix you used. The split says nothing about why the mix moved.

### Worked example (synthetic)

First-contact resolution for a support team, Q1 against Q2:

| Channel | Q1 | Q2 |
|---|---|---|
| Chat | 300/400 (75%) | 165/200 (82.5%) |
| Email | 60/200 (30%) | 140/400 (35%) |
| Pooled | 360/600 (60%) | 305/600 (about 51%) |

Command: `python3 scripts/mix.py chat 300 400 165 200 email 60 200 140 400`

At the Q1 mix with Q2 rates, chat gives 400 × 0.825 = 330 and email gives 200 × 0.35 = 70. The counterfactual is 400/600.

- Within: 400/600 minus 360/600 = +40/600, about +7 points.
- Mix: 305/600 minus 400/600 = -95/600, about -16 points.
- Total: -55/600, about -9 points. Check: 40 - 95 = -55.

**Headline:** "From Q1 to Q2, first-contact resolution rose in both chat and email, but the team's overall rate fell from 60% to 51% while email's share of tickets rose from one third to two thirds."

**Counterexamples:**

- "Support resolution fell 9 points." This is true for the pooled rate but misleading on its own.
- "Shifting to email cut resolution by 16 points." This is causal, and the 16 depends on the fixed mix.
- "Resolution improved 7 points." This reports the counterfactual as if it had happened.

## Headlines

A headline must stay honest when copied alone into a slide or an email. Read the headline by itself and confirm it carries five things:

- the measure
- the direction
- the size, with both ends or the unit
- the population and the period
- any qualifier that would flip the reader's decision, such as straddling bounds, a partial period or a definition break
