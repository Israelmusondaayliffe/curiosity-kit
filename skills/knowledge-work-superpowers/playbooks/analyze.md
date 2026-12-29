# Analyze: numbers, synthesis and decisions

## Normalize before combining

For each source, write down:

- **Unit and rate basis:** count, percent or per 1,000. Name the numerator and the denominator.
- **Population and definition:** who counts, and what the condition means.
- **Period and time basis:** which dates, which clock, and whether times are logged or effective.
- **Exclusions:** what the rule removes, and why.
- **Identity:** the key that makes two rows the same record, such as stop ID plus date.
- **Overlap:** records that appear in more than one source.
- **Nested subsets:** a zone inside the total is part of the total. Never add the two.
- **Unresolved:** records whose status is not settled.

If two sources use different definitions, do not combine them. Report each one separately.

## Arithmetic rules

- **Unique records.** Count each unique record once. If there is no shared identifier, overlap is unknown. In that case, give bounds: the unique total is at least the larger source and at most the sum of both. Do not estimate within that range.
- **Disjoint buckets.** Sort records into three buckets: confirmed in, unresolved, and confirmed out. The buckets must add up to the eligible total.
- **Range.** At the first report of an uncertain count, including a headline, give the confirmed and outstanding counts with the range, for example "C confirmed and U outstanding, so C to C + U". Later statements that depend on the same outstanding records can give the range alone, using the same labels. If nothing is outstanding, report a single confirmed count.
  - Lower endpoint = confirmed in. This count is confirmed.
  - Upper endpoint = confirmed in + unresolved. This count is possible, and it is confirmed only when nothing is unresolved.
  - Width = unresolved. This is the outstanding count.
- **Zero eligible.** If nothing is eligible, say so. Do not divide.
- **Compare exact values before rounding.** For example, 84 of 99 is 84.85%. That rounds to 85% but fails "at least 85%", because 84 × 100 = 8,400 is less than 85 × 99 = 8,415.
- **Convert a rate threshold to a count.** For "at least 85%" of E eligible records, find the smallest k with k × 100 >= 85 × E. For E = 97, 85 × 97 = 8,245, so k = 83. For "more than 85%", use k × 100 > 85 × E.
- **Keep percent, points and counts apart.** On a fixed base of 100, a move from 83 to 86 is 3 points, a 3.6% relative increase, and 3 stops. On any other base, points and stops differ. On 200 records, for example, 3 points is 6 records. Relative change from a base of zero is undefined, not 0%.
- **Report each change.** Compare each endpoint with the earlier value separately. Give the sign, direction and size of each change. State whether the population and measure are unchanged when the sources show it. Otherwise, do not call the values comparable.
- **Report every total.** State the eligible total and the excluded count. Report any reviewed or corrected subset by itself and also within the overall result. Do this even when the headline is about a threshold.
- **State the threshold consequence.** Name the operator and the cutoff count. Give the result for every attainable count, whether below, at or above the cutoff, including both endpoints. Group counts with the same result, for example "85 or 86 of 100: met". Treat a count between the endpoints as attainable only if the records allow it. A single confirmed count has one result.
- **Check subgroups.** Compare the overall result with each relevant subgroup, and say when one subgroup drives the change.
- **Stay within the evidence.** Do not extrapolate beyond the period, guess intent, or treat a possibility as established. A cause needs evidence of cause.

## Qualitative synthesis

- **Organize by claim.** Group the evidence by claim, not by source.
- **Assess each claim.** Give its independent support, its contrary evidence and its status. Count observations, not mentions; see [trace.md](trace.md).
- **Keep minority findings.** A well-supported minority finding stays visible.
- **Separate observation from interpretation.** Keep what sources observed apart from how they interpret it.

## Decide

State all of these:

- the decision
- the decisive evidence
- the alternatives, and why they were not chosen
- what would change the decision
- the smallest next check for anything still unsettled: the question, who can answer it, and the record or statement that would show the answer. If the evidence names no one, say the authority is not identified. If a claim depends on a condition, name what would settle each condition, including any prescribed record or form and its issuing authority. The format of an earlier document, even one from that authority, does not prescribe a form, and neither does a suggested safeguard. If no form is prescribed, state only what is known about the authorization. A related or supporting record does not replace a prescribed record, even in a footer or next check, and an unsupported alternative is not a way to meet it. Treat the requirement as changed only when evidence shows its authority changed it.

If the evidence does not settle the question, the decision is "not yet", together with the check that would settle it.

## Worked example: a shift note (synthetic)

### Supplied facts

- **Export A:** stops S001 to S060, 51 on time.
- **Export B:** stops S041 to S100, 50 on time.
- **Date and identity:** every row in both exports is for the same shift date. Each stop ID appears at most once per export.
- **Shared stops:** S041 to S060 have the same status in both exports: 18 on time and 2 late.
- **Target:** "at least 85% of eligible stops on time".
- **Eligible:** a scheduled stop with a delivery attempt. Every stop in both exports is scheduled and had a delivery attempt.
- **Time basis:** all times are depot local time.
- **Zone Z:** 25 stops, all in export B only. Before the correction, 17 of the 25 were on time.
- **Depot correction notice:** issued after both exports were produced.
  - It lists stops S072, S085 and S093 in Zone Z, all late in export B, and reclassifies them as on time "effective from 14:00".
  - The 14:00 boundary is measured against logged time. Export B logs the three stops at 13:40, 14:20 and 15:05.
  - The notice does not say whether a listed stop logged before 14:00 is covered.

### Working

1. **Identity and overlap.** All rows share one date, so stop ID identifies each record. Stops S041 to S060, 20 in total, appear in both exports. The supplied statuses for these 20 agree: 18 on time and 2 late. A shared stop with disagreeing status would be unresolved, never counted twice.
2. **Unique totals.**
   - Stops: 60 + 60 - 20 = 100.
   - On time: 51 + 50 - 18 = 83.
   - Cross-check by disjoint groups:

     | Group | Stops | On time |
     |---|---|---|
     | Export A only | 40 | 33 |
     | Export B only | 40 | 32 |
     | Shared | 20 | 18 |
     | Total | 100 | 83 |

3. **Eligibility.** Every stop is scheduled and had a delivery attempt, so no stops are excluded. Eligible: 100. Excluded: 0.
4. **Before the correction.** Both exports were produced before the notice, so they give the figure before the correction: 83 of 100, or 83%. The threshold count comes from k × 100 >= 85 × 100, so k >= 85. The target is not met: it is 2 stops short.
5. **Apply the correction.**
   - S085 was logged at 14:20 and S093 at 15:05. Both are at or after 14:00 by logged time, so the notice covers them. They are confirmed on time.
   - S072 was logged at 13:40, before 14:00. The notice does not say whether it covers listed stops logged earlier, so S072 is unresolved.
   - The corrected batch by itself: 3 stops listed, 2 changed to on time, 1 unresolved, 0 confirmed late.
   - Zone Z membership and the eligible total do not change.
   - Buckets: 85 confirmed on time, 1 unresolved, 14 confirmed late. These sum to 100.
   - Range: 85 to 86 of 100, which is 85% to 86%. Width: 1.
6. **Changes.**

   | Endpoint | Before | After | Change |
   |---|---|---|---|
   | Lower | 83 | 85 | Up 2 stops, 2 points, 2.4% relative |
   | Upper | 83 | 86 | Up 3 stops, 3 points, 3.6% relative |
   | Width | 0 | 1 | Up 1 stop. Relative change is undefined from 0 |

7. **Threshold.**
   - Lower endpoint: 85 >= 85, met.
   - Upper endpoint: 86 >= 85, met.
   - Decision: the target is met under "at least 85%", whatever S072 turns out to be.
   - Under "more than 85%", S072 would decide it: the lower endpoint of 85 fails and the upper endpoint of 86 passes.
8. **Subgroup check.**
   - Zone Z went from 17 of 25 (68%) before the correction to 19 to 20 of 25 (76% to 80%) after it.
   - Outside Zone Z: 66 of 75 (88%), unchanged.
   - The whole change comes from Zone Z, which stays below 85%. No zone target was supplied, so this is reported, not judged.
9. **Contrary evidence and limits.** Nothing supplied disputes the correction. The notice gives no reason for it, so no cause is stated.
10. **Decision and next step.**
    - Decision: report the target as met.
    - Alternatives rejected: reporting 85% alone would hide the pending stop. Waiting for the depot would delay a decision that does not depend on S072.
    - Next check: ask the depot whether its notice covers S072, which was logged at 13:40. A written confirmation from the depot, or a corrected notice that lists S072 with its coverage, would settle it. The answer fixes the exact figure at 85 or 86 of 100 but leaves the target met either way.

### The finished note

> **Shift note: on-time stops (synthetic example)**
>
> On time: 85 of 100 unique stops confirmed and 1 outstanding, so 85 to 86 of 100 (85% to 86%). Target of at least 85%: met at both ends of the range.
>
> Counting: exports A and B cover the same shift date. They share stops S041 to S060, which have the same status in both. Each stop is counted once. All 100 stops had a delivery attempt, so all 100 are eligible and none were excluded.
>
> Depot correction: the notice reclassifies three listed Zone Z stops from late to on time, effective from 14:00 depot time by logged time.
>
> - S085 (logged 14:20) and S093 (logged 15:05) are covered and now count as on time.
> - S072 (logged 13:40) is pending. It was logged before 14:00, and the notice does not say whether it is covered.
> - Of the 3 listed stops, 2 changed, 1 is pending and none are confirmed late.
>
> Change from 83 of 100 (83%) before the correction: the low end, 85, is up 2 stops, or 2 points. The high end, 86, is up 3 stops, or 3 points. The before and after figures cover the same 100 eligible stops and use the same on-time measure. With 100 stops, each stop is one point.
>
> Zone Z: 19 to 20 of 25 on time (76% to 80%), up from 17 of 25 (68%). Outside Zone Z: 66 of 75 (88%), unchanged. No zone target was supplied.
>
> Not established: why the stops were late, or why the correction was made.
>
> Open: whether the depot's correction covers S072. The depot issued the notice, and its answer, for example a written confirmation or a corrected notice, will set the exact figure at 85 or 86 of 100. It will not change the target result.

You can check the counts with the optional script. See [references/checks.md, Totals](../references/checks.md#totals).

Done when all of these are true:

- the buckets sum to the eligible total
- the eligible count, the excluded count and the corrected subset are stated
- each endpoint, change and threshold result is stated
- the output is delivered in the requested form
