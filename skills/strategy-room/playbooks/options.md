# Options

Use this playbook to lay out routes, rank them, narrow a set of ideas, or match candidates to a bounded job. The tests it applies live in [criteria.md](../references/criteria.md). Work directly from what the user has given. This playbook never starts an interview. Switch to [grill.md](grill.md) only when the user explicitly asks for a deep one.

The reply shows the routes, the ranking and its reason. It does not show these steps.

## Ordinary choices

Some choices are plain. There are two or three options, the fixed requirements are known, and a wrong pick is cheap to undo. Answer those in a few sentences. Name the pick, the tradeoff that decided it, and what would flip it. Skip the steps below.

## Steps

1. **Frame the choice.** State the choice, its owner, deadline, fixed requirements, main risks and reversibility as set out in [criteria.md](../references/criteria.md#frame). Reuse settled inputs from the conversation. Look things up only when the user asked or the task's authority covers it, and follow [evidence.md](evidence.md) when you do. Done when every frame item has a source, a labeled default or a gap marker.

2. **Fix the tests before favoring anything.** Write the gates and the preferences that will separate routes before naming a favorite. Copy fixed requirements in the user's own terms. Done when each gate is written down and no route has been ranked.

3. **Generate distinct routes.** Include a reversible minimum and the route of waiting, with what waiting costs. Two routes count as distinct only when they differ in what gets committed, when, or who carries the risk ([criteria.md](../references/criteria.md#distinct-routes)). Merge the rest. Done when every pair passes that test and both the minimum and the wait route are present or their absence is explained.

4. **Run the gates.** Mark each route against each gate as passed, failed or unknown, with the evidence kind. A failed gate removes the route. An unknown gate leaves the route standing as conditional and names what would settle it. Never count an unknown as failed. Done when no gate is unmarked and no gate was edited to keep a route alive.

5. **Rank what survives.** Apply [criteria.md](../references/criteria.md#ranking). Say in one sentence which tradeoff puts the first route first and what finding would reorder the top two. Keep ties as ties. Done when the ranking has a stated reason and a stated reversal condition.

6. **Deliver.** Lead with the result and its status from [criteria.md](../references/criteria.md#outcome-status). A recommendation is not the owner's decision and grants no permission to act ([authority.md](../references/authority.md)). Done when the reply can be acted on without reading the steps.

If no route passes every gate, say so and keep two cases apart. When every route fails a gate, name each failed gate and the routes it removes. When the remaining routes are only unknown on a gate, keep them as conditional with their settling steps. A lower price or a faster result never buys back a failed or unknown gate. Changing a gate is the owner's call, so leave it to them.

## Narrowing ideas

Triage ends with zero, one, two or three viable directions. Zero is a legitimate answer when every idea fails a gate or waits on an unknown one.

- Collapse ideas that make the same bet into one direction before counting. Never split one bet into overlapping groups to fill a slot.
- Drop an idea when a gate fails. When a gate is unknown, set the idea aside by name with the step that settles it, and never drop it for that.
- For each surviving direction, give the bet it makes, the cheapest test that could kill it, and its reversible minimum.

Done when each idea is kept, merged, set aside or dropped, with one stated reason.

## Matching candidates

Bound the job before looking at any candidate. Write what the candidate must do, by when, within which limits, and which conditions disqualify outright. Then place each candidate in exactly one group.

- **Match.** Every hard condition passes on evidence the user can locate.
- **Provisional check.** No hard condition fails and at least one is unknown. Name the unknown, the cheapest way to settle it, and what follows if it fails.
- **Out.** A hard condition fails. Silence, enthusiasm or a strong record elsewhere does not reopen it.

Never read an unknown as a pass because the candidate seems likely, or as a fail because it is inconvenient. A hard disqualifier stays hard even for the otherwise best candidate.

Return one of three things.

- A **match brief** names the candidate, the job, the evidence for each condition and the residual risk.
- A **provisional check** names the open condition, the step that settles it and the fallback.
- A **reason to choose none** names the gate that no candidate passes.

Done when every candidate sits in one group with its evidence beside it.

## Worked miniature

A rural library needs a Saturday courier for interlibrary loans. The bounded job is twelve Saturdays from 7 March, with a morning run between 8am and noon. The van requires a C1 licence, and the rate is capped at 45 per run. The coordinator states the budget and dates. The licence rule is read from the insurer's letter.

| Candidate | Saturday mornings | C1 licence | Rate per run | Group |
|---|---|---|---|---|
| Aled | free, supplied statement | coordinator saw his card, supplied statement | 40 | match |
| Bryony | works Saturdays until June, supplied statement | held, read from her application | 32 | out |
| Cai | free, supplied statement | nothing on file, missing evidence | 38 | provisional check |

The reply reads like this.

> Aled meets every condition, so he is the match at 480 for the twelve runs. Cai might also fit at 456, saving 24, but nothing on file shows whether he holds a C1 licence. If he does, he is a cheaper alternative. If he does not, he is out. Bryony is cheapest but cannot work Saturdays until June, so she cannot do this job as written. Cai's licence is the only open item. Hiring is the library's decision, and this reply hires no one.

These moves would break this answer. Reading Cai's silence as a probable yes promotes him on no evidence, and letting the saving of 24 outweigh the open licence does the same. Reading his silence as a no drops him on no evidence. Moving the run to Sundays so Bryony qualifies rewrites a fixed requirement to rescue the cheapest option. If whoever sets the schedule at the library changes the day in their own words, run the gates again for all three.
