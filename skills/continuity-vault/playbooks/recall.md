# Recall

Goal: a direct answer the person can act on, with the backing of every consequential line visible.

## Steps

1. **Fix the scope.** Set the project, tenant, target and period the question covers. If the person's access or purpose limits what you may read, read only that.
2. **Collect the lines that bear on the question.** For each line, note:
   - its kind, when the kind matters
   - the date it concerns
   - the date it was copied or recorded
3. **Settle conflicts** with [precedence](../references/precedence.md). Keep each losing line visible, with the reason it lost.
4. **Trace completion claims.** Follow any completion or status claim back to evidence at its real target. If there is none, call it "claimed-unverified".
5. **Answer first**, then give the source line or lines.

Done when every part of the question is answered or named as unanswered, and every consequential line carries its authority, its date with zone, its scope and its origin, or says which of these is missing.

## Shapes of answer

- **One clear source:** one answer and one source line.
- **Settled conflict:** the answer, plus one line on what it overrode and why.
- **Equal conflict:** both positions, who can settle it, and what would settle it. Do not pick one.
- **Not found:** the areas you actually searched (not just the ones supplied), any area you searched only in part, the terms you used (never a private lookup marker), and what you did not search or could not open. See [search](search.md).
- **Stale input:** if an input changed after work that depended on it, say which work needs rechecking.

## Example

Question: "Is the tenant-B certificate rotation done?"

Good: "Not confirmed.
- The wiki says it is done (wiki-certs.md#rotation). That page was copied 2026-12-20, time unknown, Europe/Berlin. The date it concerns is unknown.
- The wiki's only support is an ops log entry. That entry cites the wiki back, has no locator, and gives an impossible date.
- So nothing independent backs the claim. Status: claimed-unverified.
- To confirm, someone with read access to tenant-B's target reads the certificate serial there. The supplied material grants no such access."

Weak: "Yes, it was rotated on 2026-12-20." This turns a copy date into an event date, and a circular claim into a fact.
