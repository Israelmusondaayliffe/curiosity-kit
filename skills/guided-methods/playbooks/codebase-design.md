# Codebase design

Use this to design a module, package or service boundary for one specific problem, comparing real options before any code exists. The design goes in the reply. Writing it to a file or changing code needs the person to name that action and its destination.

## Terms

- **Interface** is everything a caller must know: names, inputs, outputs, errors, ordering rules and side effects.
- **Implementation** is everything the caller never needs to know.
- **Depth** is how much implementation hides behind how little interface. A deep module does a lot behind a small interface. A shallow one hands its complexity to callers.
- **Change amplification** is the number of files one ordinary requirement change forces you to edit. Lower is better.
- **Seam** is a place where behaviour can be swapped without editing callers, such as a parameter, an injected dependency or a module boundary.

## Steps

1. **Name the consumer problem.** Write who calls the module, what they are trying to finish, and the call they would most like to write. Done when one sentence states the problem in the consumer's words and one code line shows the ideal call.
2. **List the likely changes.** Name the three changes most likely in the coming year, drawn from the person's tickets, plans or past diffs. Done when each change cites its source or is marked assumption.
3. **Draft three truly different options.** Each option either puts the boundary in a different place or hides a different decision. Renamed or reordered functions count as the same option. For each one, write the interface as signatures and say what it hides. Name its dependencies and say which way they point. Dependencies should point toward the decision that changes least. Mark where the seam sits. Done when no two options share both their interface and their hidden decision.
4. **Score each option.** For every likely change, count the files that change would touch. Give each module one responsibility, meaning one decision the business could change on its own. Done when a table shows the counts for every option.
5. **Choose and state the tradeoff.** Pick the lowest change amplification for the likely changes unless a named cost outweighs it. Done when the reply names the choice, what it gives up and the observation that would reverse it.
6. **Write tests against public behaviour.** Tests call only the interface. Done when every test would still pass after a full rewrite of the implementation.

## Worked micro-example

A bakery app quotes delivery fees in three places: checkout, the phone-order screen and the nightly invoice job. The ideal call is `quoteDelivery(order)`, returning a fee in cents or a reason delivery is impossible. Likely changes are a new zone, a weekend surcharge and free delivery over a threshold.

- **A, shallow helpers.** `zoneFor`, `baseFee` and `surcharge` are exported separately and every caller combines them.
- **B, deep function.** `quoteDelivery(order, clock)` hides zones, surcharges and thresholds. The clock parameter is the seam for tests.
- **C, rules table.** Fees live in a data file read by a small evaluator.

| Change | A | B | C |
|---|---|---|---|
| New zone | 1 | 1 | 1 data file |
| Weekend surcharge | 3 | 1 | 2 |
| Free over threshold | 3 | 1 | 2 |

The choice is B. It gives up editing fees without a release. Staff needing weekly fee edits would reverse it in favour of C.

```ts
test("weekend orders pay the surcharge", () => {
  const saturday = () => new Date("2026-12-26T10:00:00Z")
  const result = quoteDelivery(order({ postcode: "AB1 2CD" }), saturday)
  expect(result).toEqual({ ok: true, cents: 650 })
})
```

The test never names `zoneFor` or any other internal.

## Fallback

Without access to the code, work from the person's description of callers and changes, and label every count as estimated. Without a specialist, the scored table from step 4 is enough to choose.

## Check

Trace one likely change through the chosen interface by hand. If it reaches more files than the table claims, redo step 4. Confirm each test imports only the public entry point.
