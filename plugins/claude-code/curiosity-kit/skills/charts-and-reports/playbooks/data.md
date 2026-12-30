# Prepare the data

Use this before any comparison, chart or report built from records. It is done when every number you will use has a named measure, a unit, a denominator, a window, a count of unknowns or a note that the count is not known, and an arithmetic check.

## Name the measure

The wording of a result depends on what kind of measure it is:

- **Level:** a value at a point in time, such as 212 tickets open on 30 April.
- **Count:** events in a window, such as 372 resolved.
- **Share:** a part over a whole of the same unit, such as 372 of 480 requests.
- **Rate:** events over exposure, such as 4.1 incidents per 1,000 device-hours.
- **Relative change:** new minus old, divided by old. A move from 75% to 80% is 6.7% higher.
- **Point difference:** new minus old in the measure's own units. A move from 75% to 80% is 5 points.

Write "points" for a difference between percentages, and use "%" for relative change. A rate's exposure can grow while its count stays flat, so compare rates only when they share an exposure unit and window.

## Fix the unit and the denominator

Count once per unit that the decision is about: a customer, an order, a request. Retries, resubmissions and repeated attempts are the same unit again unless the source defines them otherwise. If 200 customers made 260 checkout attempts and 180 customers eventually paid, the customer share is 180/200. Report attempts per customer as a separate measure.

When a unit, definition or denominator changes partway through a series (for example, per order until June and per customer after), mark the break. Compare within each side of it, or restate one side from the records. Keep the two sides unjoined.

When a value can be read two ways, take the reading the source documents. Examples are 03/04 as a date, or a blank cell as zero or as missing. With no documented reading, keep the value unknown and ask if the choice would move the result.

## Match the windows

Matched windows have the same length, the same position and the same allowed follow-up. Unmatched windows include a short month against a long one, a period still open at the data cut, and a cohort observed for less time than its outcome needs. When only part of the data is matched, report the matched part with its counts and withhold any total that mixes in the unmatched part. Leave a missing period as a gap, and never fill it from its neighbours.

- **Incomplete follow-up.** For an outcome with a follow-up period, such as "renewed by day 30", a unit that already shows the outcome inside the window counts as P. A unit without it whose follow-up has not ended is unknown, not failed, whether its case is open or closed. Its completed rate then reads high, so lead with the bounds, or compare every cohort at the follow-up age the youngest has reached, such as renewal by day 10, without projecting to day 30.
- **Delayed updates.** When a source fills in late, recent periods can read low (late additions) or high (late reversals or removals) until the usual delay has passed. Compare them after that delay, compare each with earlier periods at the same age, or label them provisional. Show how much earlier periods moved after their first report when the records show it.

## Bound missing outcomes

For a yes or no outcome per unit, use these counts:

- **N:** eligible units
- **P:** units with the outcome
- **F:** units without the outcome
- **U:** units whose outcome is missing, unreadable or conflicting, so U = N - P - F

Report the completed rate P/(P+F) together with the bounds P/N to (P+U)/N. An unknown outcome is never counted as a failure. When P + F is 0 there is no completed rate. When N is not given, U and the bounds are not known either: say so and leave them uncomputed. When two sets of bounds overlap, these records cannot settle which is higher.

## Zeros, empty groups and unavailable values

- A zero the source records is a value. A blank or unavailable value stays unknown unless the source documents it as zero.
- A share or rate needs a base or exposure above zero. With a zero base write "none (0 of 0)", and with zero exposure write "no exposure". A zero count over a positive base is a real 0.
- Relative change from a zero base has no value. Give the counts and the difference in the measure's own units.
- Keep a group with no units in a period in every table, with its zeros, and say which comparisons it cannot support.

## Read thresholds exactly

"At least", "within", "up to" and "no more than" include the boundary value. "Over", "under", "more than" and "fewer than" exclude it. When the wording is ambiguous, state your reading and count the values that sit exactly on the boundary. "Within 3 days" could mean calendar days or 72 hours, for example. Give both counts when the reading changes the result.

## Check the arithmetic

Confirm that parts sum to totals, that counts match the source, and that each fraction and change recomputes from its two ends. Keep values as fractions of counts until display, then round once, to a precision the denominator supports. Denominators in the hundreds usually support whole percents, so write "about 81%" rather than 80.52%. Keep an extra digit when rounding would move a value onto or across a threshold, so 79.6% against an 80% target is not shown as 80%.

## Worked example (synthetic)

A refund desk asks what share of April requests were resolved within 3 days. The data cut is 1 May at 09:00.

- 520 requests were opened in April. The 40 opened after 28 April at 09:00 have less than 72 hours of follow-up, so they sit outside this full-window comparison. Any of them already resolved within 72 hours are known successes and can be reported by count; the rest are unknown.
- Of the 480 with full follow-up, 372 were resolved within 72 hours, 90 were resolved later, and 18 have no status after a sync delay. Check: 372 + 90 + 18 = 480.
- The completed rate is 372/462, about 81%. The bounds are 372/480 to 390/480, about 78% to 81%.
- 11 of the 372 closed at exactly 72:00. The policy says "within", so they count. Under a strict reading of "under 72 hours", the lower bound would be 361/480, about 75%.

**Counterexample:** "81% of April refunds were resolved within 3 days." This divides by the 462 requests with known outcomes, leaves out the 40 without a full window and the 18 unknown without saying so, and reads as settled.

**Honest version:** "Of April refund requests with a full 3-day window, 78% to 81% (372 to 390 of 480) were resolved within 3 days. 18 have no recorded status, and 40 were opened too recently for a full window."
