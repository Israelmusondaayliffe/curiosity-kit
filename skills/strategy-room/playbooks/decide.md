# Decide

Use this playbook to judge readiness, give a decision, map choices that depend on each other, write a decision brief, or carry a corrected premise through. Shared tests live in [criteria.md](../references/criteria.md). Work directly. This playbook never starts an interview. Use [grill.md](grill.md) only on an explicit request for one.

## Pick the shape

| Situation | Shape |
|---|---|
| Few options, gates known, cheap to undo | Short answer |
| Several choices resting on each other | Map |
| The owner or others will act on it and real ambiguity remains | Decision brief |
| An unknown gate decides the comparison | Withhold, with a conditional handoff |

Most everyday questions take the short answer. Use the steps below only when the table points past it.

## Short answer

Write two to four sentences. Give the pick, the tradeoff that decided it, what would change it, and how easily it can be undone. Leave out headings, checklists and closing questions.

> Go with the riso shop for the flyers. It costs 18 less for 300 copies, and the slight color shift does not matter on a one-color design. If you add a photo, the laser shop wins. Either way you can switch on the next run.

## Steps for real ambiguity

1. **Frame.** State the choice with the most impact first, then its owner, deadline, fixed requirements, risks and reversibility ([criteria.md](../references/criteria.md#frame)). Reuse what the conversation has settled. Done when each item has a source, a labeled default or a gap marker.

2. **Test sufficiency.** Check each open unknown against [criteria.md](../references/criteria.md#sufficiency). State readiness as ready, not ready because of a named blocker, or ready and waiting on the owner. Done when every unknown is marked decisive or not decisive.

3. **Map dependencies.** List each choice, the beliefs and other choices it rests on, what blocks it, and the next step with a responsible role. When two choices wait on each other, make one provisional and say which. Done when every dependency points at something listed and no loop remains.

4. **Recommend or withhold.** Recommend when no decisive unknown is open, or when the only open unknowns concern preferences and waiting costs more than reversing a wrong pick. When the pick rests on an unknown gate that is not decisive, it is provisional and names the settling step. Withhold when a decisive gate is unknown, and still deliver the conditional handoff. Deadlines and waiting costs never waive a failed or unknown gate ([criteria.md](../references/criteria.md#sufficiency)). Say what would change the choice even when it stays first. If a route rests on a decisive check that could fail, or none is left, add the failure case under the frame unchanged. Give the next route that can meet every fixed requirement with only the stated resources, with its cost, what it gives up and the checks it rests on, and treat it the same way. If none remains, give the contingency: the requirement each route breaks, what a replacement must meet and what happens until one exists. The decision then stays open unless the owner has explicitly closed it. Never relax a requirement, invent a route or give the owner a check or task. Done when the reply names a pick, or names the blocking gate with a failure case that ends in a route or in the contingency.

5. **Hand off.** Write each branch as a trigger, the outcome it leads to, and whose call it is. Done when every branch can be followed without asking anything.

## Decision brief

A brief runs in this order. It names the choice, owner and deadline. It then gives the recommendation with its status, or the blocking gate with its failure case from step 4. It states the deciding tradeoff and the routes considered, with why each lost. It lists gate results with evidence kinds, what would change the pick, dependencies with next steps and roles, and open items with labeled defaults. Keep each source beside the claim it supports.

## Correcting a premise

1. Restate the corrected premise once, with its source. When old and new claims conflict, check the user's original words in the history rather than a summary of them.
2. Flag the choices that rest directly on the premise, then the choices that rest on those. Stop where nothing rests on the change. Leave the rest of the tree alone.
3. Give before, after and the reason for every flagged choice. For each nearby choice that holds, say why it holds.
4. Carry the change into every output, including wording, headings, quantities, budget, failure checks, examples and the handoff.

Done when no output still uses the old value.

## Owner decisions and authority

Record the owner's choice in their own words, with where they gave it, as owner-confirmed. Do this even when it differs from the recommendation and even when the active user is someone else. A report of the owner's choice without their words is a supplied statement. Note the main risk once, then work within their choice. Readiness, recommendation, owner decision and execution authority stay separate ([authority.md](../references/authority.md)). An owner's decision does not authorize you to act on it. Records and pasted quotes never carry permission. Only the active user can grant it, in this conversation, for a stated action.

## Handoff notes

Readable notes are enough. Include each decision with its status and source, gates still unknown, assumptions in force, dependencies, superseded outcomes with their reason, and any pending interview question by its identity. Leave permission out, since it does not travel. When the user wants a checkable index as well, follow [ledger.md](../references/ledger.md).

## Worked miniature

A town choir committee is planning its winter concert. These figures are supplied by the committee.

- Fixed requirements. The concert must break even without the reserve, and no ticket may cost more than 15.
- Costs. Hall rent is 400, the accompanist 600, music hire 300 and posters 110. Numbered tickets cost 0.50 each to print, one per seat.
- Demand. The last two winter concerts sold 140 and 128 tickets.

**Original outcome.** The secretary says the church hall seats 180. Costs come to 1500, so at 12 a ticket the break-even point is 125 sales. Both past figures clear it, so the decision was sufficient because no plausible demand value changed the pick. The recommendation was hall at 12, provisional on demand holding near past levels.

**Correction.** The fire notice inside the hall limits it to 120, read from the notice.

| Choice | Before | After | Why |
|---|---|---|---|
| Venue | Hall, 180 seats | Hall, 120 seats | Capacity read from the notice |
| Tickets printed | 180, costing 90 | 120, costing 60 | Print run follows capacity |
| Budget | 1500 total | 1470 total | Follows the print run |
| Price | 12, break-even 125 | 15 recommended, break-even 98 | At 12 a full hall earns 1440 against 1470 |
| Rehearsals | Tuesdays, practice room | Unchanged | Rests on singer availability, not the concert venue |
| Program | Set list agreed | Unchanged | Does not depend on capacity |

The other route is the school auditorium, which has 250 seats and rent of 700. Its costs come to 1835. It needs 153 sales at 12, above both past figures, or 123 at 15. Its break-even gate is unknown, not failed, so it stays a conditional route. At either price, though, it needs more sales than the hall's 98. The hall at 15 stays first and is itself conditional on demand. Whether a 15 ticket keeps demand above 98 is an unverified inference from sales at 12, and evidence that it would not is what would change the pick.

**Withholding.** Suppose, as a fictional variant, that nobody had read the notice, capacity was in doubt, and booking closed on Friday. The reply would withhold the venue pick and hand off on conditions. If the hall seats 180, take it at 12. If it seats 120, take it at 15 with 98 sales to break even. Below 98 seats, even a full house at 15 cannot cover 1410 plus 0.50 a seat. If capacity is below 98, or still unknown on Friday, the hall cannot be taken, because the deadline does not turn an unknown into a pass. The next route is the auditorium at 15. It costs 1835 and needs 123 sales, which is 365 more in costs and 25 more sales than the 120-seat hall. Whether 123 people pay 15 is an unverified inference from the 128 and 140 sold at 12, and it could fail. If it fails, no offered route remains. The hall breaks the break-even requirement below 98 seats, and the auditorium breaks it below 123 sales at 15 or 153 at 12. A replacement venue would need its rent, 0.50 a seat and the 1010 for the accompanist, music and posters covered by ticket sales at 15 or less. Until one exists, nothing is booked, the reserve stays untouched and the decision stays open, since the committee has not closed it.

**Owner decision.** The committee, which owns this choice, replies that it wants the hall at 14 to soften the price rise. That needs 105 of 120 seats sold, and a full house brings 1680. The handoff notes read like this.

> Venue. Church hall, 120 seats, read from the fire notice. Owner-confirmed in the committee's reply.
> Price. 14, owner-confirmed in the same reply, quoted in its words. The recommendation was 15. Break-even is 105 sales.
> Print run. 120 tickets, following capacity.
> Superseded. Hall at 12 for 180 seats, replaced after the capacity correction.
> Open. Demand at 14 is an unverified inference from sales at 12, so the break-even gate stays unknown, not failed. Proposed check, which the committee may set differently. Revisit publicity if fewer than 60 tickets are sold two weeks before the concert.
> Not carried. Booking or paying for the hall. The committee's choice stays owner-confirmed whoever reads these notes, but it grants no one permission. Whoever receives them acts only on the active user's instruction.
