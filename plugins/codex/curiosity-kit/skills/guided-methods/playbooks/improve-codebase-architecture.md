# Improve codebase architecture

Use this to survey existing code for boundaries that cost more than they give, rank them, choose one and settle it through a full interview. It ends with a recorded decision and the next test to write. It changes no code. A refactor is a separate request.

Reading code needs only this request. Writing the report file needs the person to name its destination. Saving the decision anywhere outside the reply also needs a named destination.

## Steps

1. **Survey actual code and callers.** List the modules in scope. For each exported function, class or type, search for its callers. Flag a boundary as shallow when callers do the module's job: calling several functions in a fixed order, converting its output, repeating its validation or reaching into its internal types. Done when each candidate names its files, the exported names involved and at least two quoted call sites.
2. **Gather change evidence.** When version history is readable, count how often the candidate's files changed in the same commit as their callers, over a period the person picks. Otherwise ask which areas hurt most and label that evidence as reported. Done when every candidate shows a caller count and either a co-change count or the label reported.
3. **Rank.** Order candidates by callers affected times co-changes. Reported evidence ranks below counted evidence of the same size. Done when three to five candidates are ordered with their numbers shown.
4. **Shape options.** For each candidate, propose a deeper interface and list what moves behind it, the files affected and the tradeoff. Give the top candidate a second option that draws the boundary elsewhere. Done when each option names files and a cost.
5. **Build the report.** Make one self-contained HTML file with inline CSS, no scripts and no external fonts, images or links. Escape every code sample before it goes inside `<pre>`: `&` becomes `&amp;`, `<` becomes `&lt;`, `>` becomes `&gt;` and `"` becomes `&quot;`. Each candidate gets its files, quoted call sites, numbers, a before and after diagram built from local HTML boxes, tradeoffs and a selection line. Done when the file opens offline and every sample shows its angle brackets as text.
6. **Chat fallback.** When no destination is named or no file can be written, put the same content in the reply: a ranked table plus a text diagram per candidate, such as `pay.ts -> checkHold -> lockSeat` becoming `pay.ts -> reserveSeat`.
7. **Select.** Recommend one candidate with its reason. The person chooses. Done when the person names a candidate and an option.
8. **Grill the selected option.** Run a full interview under the [interview policy](../references/interview-policy.md). Steer toward missed callers, unwritten conventions, callers outside the repository and migration order.
9. **Record the decision and next test.** Give the decision in the person's words with question numbers, the first public-behaviour test that would guard the new interface, and every open item. Then stop.

## Worked micro-example

In a ticketing service, `src/seats/index.ts` exports `checkHold`, `lockSeat` and `releaseSeat`. The files `src/checkout/pay.ts`, `src/admin/refund.ts` and `src/jobs/expire.ts` each call `checkHold` then `lockSeat` and catch the same `HoldExpired` error. History shows 9 of 12 commits touching `src/seats/` also touched two or more callers. Option one is a deep `reserveSeat(seatId, buyer)` returning a result. Option two is a `SeatHold` object that callers keep. The tradeoff for option one is that admin overrides need an explicit flag.

```html
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Architecture candidates</title>
<style>
body { font: 15px/1.5 sans-serif; max-width: 60rem; margin: 2rem auto }
.box { display: inline-block; border: 1px solid #333; padding: 4px 8px }
pre { background: #eee; padding: 8px; overflow: auto }
</style></head><body>
<h1>Architecture candidates</h1>
<section>
<h2>1. Seat holds</h2>
<p>Files: src/seats/index.ts, src/checkout/pay.ts, src/admin/refund.ts, src/jobs/expire.ts. Callers 3. Co-changes 9 of 12.</p>
<p>Before: <span class="box">pay.ts</span> → <span class="box">checkHold</span> → <span class="box">lockSeat</span></p>
<p>After: <span class="box">pay.ts</span> → <span class="box">reserveSeat</span></p>
<pre>if (await checkHold(id) &amp;&amp; hold.until &gt; now) await lockSeat(id)</pre>
<p>Tradeoff: admin overrides need an explicit flag.</p>
<p>Selection: recommended, highest co-change count.</p>
</section>
</body></html>
```

The next test from this example calls `reserveSeat` on an expired hold and expects a refusal result, with no mention of `checkHold`.

## Check

Open each quoted call site and confirm it matches the file. Search the report for a raw `<` inside `<pre>` and expect none. Confirm the recorded decision cites question numbers and that no source file changed.
