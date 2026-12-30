# Audit, relationship map, insights and promotion

Goal: show which claims actually hold, how the records connect, and which lessons have earned the right to be proposed as lasting.

## Support audit

1. **List the claims and the bound.** Name the stores and the period you audited. List every area you did not audit or were denied.
2. **Trace each claim to a root.** Follow its supports until you reach one of these:
   - a primary with a locator
   - an observation or run at the real target, made after the attempt it is meant to confirm (see the time rules in [record format](../references/record-format.md))
   Copies of one origin count as one source. Finding the origin is not corroboration.
3. **Give each claim exactly one class:**
   - **rooted:** the chain ends in such a root
   - **unlocated:** the origin has no locator
   - **circular:** there is no root outside a cycle, even if one copy is newer
   - **claimed-unverified:** a status with no evidence at the target
   - **contradicted:** a stronger source says otherwise
   - **disputed:** an equal conflict
4. **Settle conflicts** with [precedence](../references/precedence.md).
5. **State the limits on each conclusion.** Give the class within its bound, for example "rooted within wiki; ops-log denied, could hold a correction". Where an unread area could change a decision, say so beside that decision. A changed input reopens every class that rested on it.
6. **For a batch (optional):** run the [checker](../scripts/check_records.py) for structure. Classify by hand either way.

Done when every audited claim has one class, the evidence that sets it and the bound it holds within, and every denied or unaudited area is named.

## Relationship map

Write the edges as plain lines, so the map works anywhere:

```
R2 supports R1
R9 corrects R4 (confirmed in ledger wiki, 2026-12-10)
R6 depends R2
R5 disputes R1
R8 supports R7 / R7 supports R8   cycle, no root
```

Mark any record whose input changed, and everything that depends on it, as "recheck". Its class stays open until someone reviews it. Offer links to the records, not just their IDs, and give a readable path for the claim in question. For example:

"Is the rotation done?" wiki-certs.md#rotation (R7) cites the ops log entry (R8), and that entry cites the wiki back. There is no primary and no target check, so the claim is claimed-unverified.

An edge records what one record says about another. It is not proof. A "supports" edge still needs its root, and a "related" link supports nothing.

## Extracting reusable insights

An insight is a pattern stated in the person's own terms, listed with the incidents it came from. Extraction produces a draft only.

- **Missing or ignored guidance.** Say which one it was, because each needs a different fix. Give one of these results:
   - **ignored:** a located line states the guidance, it was in effect for this scope before the incident, and the record shows the step was not done. Take the time from when the line took effect at its origin. A copy made or dated later does not move that time.
   - **missing:** the authorized lookup of every store that could hold the guidance was completed, or the responsible owner confirms there was none for this scope at that time. Give the bound with the result, for example "missing within policy store and wiki, 2026-11; ops-log not audited".
   - **undetermined:** a store that could hold the guidance was denied or only partly read, or it is unknown whether the line took effect before the incident. Name the gap. A denial or an unread area is never missing.
   - A located line alone proves neither result. If the rule was followed, or did not apply to the incident, it supports neither ignored nor missing. Record what happened, not why it happened.
   - If more than one result applies, report the one that controls and keep the rest as caveats, for example "ignored, per wiki#L12 in effect 2026-11-02; policy store denied, could hold a change".
   - If this audience may not see a source, the result says only that an area was not available to them.
   - The checker checks structure only. It does not set these results.
- **Partial workflow.** If you read only some steps of a workflow, the insight covers only those steps. Name the steps you did not read.
- **Usable form.** Write a scoped practice or goal with a stop condition, for example: "import-job, tenant=west: cut the batch to 250 when timeouts recur. Stop and ask the owner if they continue at 250." If the owner asked for a correction instead, write it as a dated correction to the record it fixes, marked pending until it is confirmed in that record's store.

## Proposing promotion

Propose turning an insight into a lasting rule only in one of two cases:

- **Owner direction:** the owner directed it, and you cite that direction.
- **Independent incidents:** at least two independent incidents support it. Incidents are independent when they are different events with different origins, and neither one was copied from the other or from a shared upstream source. Judge this by hand.

Present promotion as a proposal for the owner. Never install it.

**Counterexample:** three wiki pages say "retry fixes import timeouts". All three quote one chat message (chat-1102.txt#L3). That is one incident, so do not propose promotion.

**Positive case:** two on-call reports by different owners on different dates each have their own log locator. Both show the timeouts cleared after the batch size was reduced. Propose the rule and cite both reports.
