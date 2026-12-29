# Review and audit

Use this for chart and report audits, relabel-only requests, revised sources, and resuming stale or interrupted work. An audit is done when all seven angles have a verdict tied to the artifact. A requested change is done when it has been made and inspected again.

## Seven angles

For each angle, report three things: what you saw (quote the label, value or line), what a reader would conclude from it, and the fix. Order the findings by how much each could change the decision. Return findings only unless a change was asked for.

1. **Scope.** The population, period and filters must match the claim. A failure: "all customers" on a chart filtered to paid plans.
2. **Denominator.** The unit and base are stated and stay constant. A failure: a share whose base switches from orders to customers partway through.
3. **Encoding.** Position and length track value. A failure: bars on a nonzero baseline, or dual axes that imply a crossing.
4. **Comparability.** Windows, definitions and scales match. A failure: a partial month beside full months, or panels with different ranges.
5. **Uncertainty.** Unknowns, bounds and provisional periods are shown. A failure: a tidy rate with a fifth of its outcomes missing.
6. **Accessibility.** The chart meets the readability rules in [chart.md](chart.md). A failure: a legend that relies on hue alone.
7. **Decision fit.** The chart answers the reader's decision, and its title passes the headline test in [compare.md](compare.md). A failure: a handsome trend that never shows the option being chosen.

## Worked audit (synthetic)

The chart is titled "New editor drives 40% jump in active teams". It shows two bars, March at 800 and April at 1,120, on an axis starting at 750, colored red and green with no value labels. April includes 260 teams that joined through a free-seat promotion.

- **Decision fit:** the title "New editor drives 40% jump" tells a reader the editor caused the rise, but the material holds no designed comparison. Fix: describe the change, as in the title below.
- **Scope:** April's 1,120 includes 260 teams from a free-seat promotion, so a reader takes 40% as ordinary growth. Fix: show April without the promotion, 860 teams, 7.5% above March.
- **Encoding:** the axis starts at 750, so April's bar is drawn over seven times taller than March's and the rise looks far larger. Fix: start the axis at zero.
- **Accessibility:** red and green bars with no values leave a reader without hue, or in grayscale, unable to read the values. Fix: label each bar with its month and value.
- **Denominator, comparability, uncertainty:** these pass for a monthly count. The data cut is not stated. Fix: add it to the caption.

**Honest title:** "Active teams rose from 800 in March to 1,120 in April, or 860 excluding the free-seat promotion."

## Relabel-only

Change only the named text. Values, scales, order, colors and data stay as they are. If a requested label would misstate the data, such as "growth" on a fall, say so, keep the current label and offer the nearest accurate wording; a confirmation does not make the label true. List any evidence problems you noticed as notes, unfixed.

## Revised source and dependent outputs

When a source is corrected or replaced:

1. Keep the old version and record what changed. Use the source names the material gives, or "old" and "corrected" when it gives none. Give each corrected figure one line with these parts:
   - the old and corrected values, each with its base
   - the change, written with its sign: points for a percentage or share, change per unit of exposure for a rate, and the count's own unit for a count, such as teams or orders
   - the relative change as a percentage of the old value, naming the old value as its base. Write "not defined" when the old value is zero, and "not meaningful" when the old value is negative or the two values differ in sign; the signed change then carries the correction

   A corrected figure revises the same period, so call its change a correction, not growth. A gap to a target or policy goes on its own line.
2. List every output that used the changed part: text figures, tables, charts, headlines, summaries, decision lines, slides and notebook cells.
3. Mark those outputs stale, together with any approval given on them, and rebuild each one beside its original under a new name. An approval covers only the version it was given on, so ask for a new one on the rebuild.
4. When a decision rests on a threshold the material supplies, every title, decision line and executive summary from step 2 states the threshold, the corrected value, the side of the threshold it falls on, and the decision tied to that side. A value equal to the threshold takes the side the material assigns to equality. When the material does not assign one, say so and leave that decision to the user. This applies whether or not the correction moved the value across the threshold.
5. Run the format checks again. Then open each rebuilt output as it will be delivered, at its delivery size, using the render checks in [chart.md](chart.md), and compare it with its original. Confirm that the corrected values and their labels changed, that the text depending on them agrees, and that everything else is unchanged. When the render cannot be opened, mark the output "not inspected" and list what to check before use: the values, the labels, the dependent text and the unchanged content.

Call an output unaffected only when there is evidence that it used none of the changed records, and keep it as it is.

## Resume stale or interrupted work

Read before writing. Sort each planned output into one of four states by comparing its inputs with the current ones by content or digest:

- **Current:** keep it.
- **Stale or partial:** rebuild it beside the original.
- **Missing:** make it.
- **Delivered outside this session:** treat its state as the user's record and ask about it.

After any rebuild, run the headline test again.
