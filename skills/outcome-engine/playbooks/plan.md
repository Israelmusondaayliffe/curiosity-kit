# Plan

Use this when the owner asks for a plan. The plan is a finished result in its own right. Carrying out the planned work belongs to [deliver](deliver.md).

## Steps

1. **Name the result.** Write one sentence saying what the owner will be able to inspect when everything is done, and who accepts it. Take it from the brief. If the brief leaves the result open, ask that one question and nothing else.

2. **Slice into units.** Work backward from the result. A unit is the smallest piece of work whose success someone other than its doer can see. Give each unit a short name that will not change. Record the fields below that the brief gives or the unit needs. A simple brief can use one line per unit naming what it depends on and its evidence. A requested work order can serve as this record in place of a separate table.

   | Unit | Doer | Decision owner | Policy owner | Governing inputs, version and where the text is | Depends on | Allowed action | Evidence of success | Back-out |
   |---|---|---|---|---|---|---|---|---|

   Cite each input by document, version or date, and the place in it that governs the unit. Write the allowed action as the most the doer may do, such as draft, measure or send. Write the back-out as the way to return to the state before the unit began. Keep every dependency the brief implies, even when other fields are thin. When a value the plan needs cannot be filled from the brief, write unknown where it belongs so the gap stays visible. An unknown holds a unit back only as step 3 describes.

3. **Sort by readiness.** Put each unit in exactly one list:
   - **Ready:** every unit it depends on is done or present, and nothing it needs to start is missing. A unit with no dependencies is ready even when other units are blocked or cyclic. An unknown that does not bear on starting it, such as a doer name or who may file, is listed as an open item.
   - **Waiting:** it depends on units in the plan that are not yet done, and none of them is blocked or cyclic. It follows them in the order.
   - **Blocked:** it needs a decision, input or permission that is genuinely missing, or it depends on a blocked or cyclic unit. Name what is missing, or the unit it waits behind, and who can supply it. A unit whose allowed action needs permission the owner has not given is blocked on that permission, and the pause in step 5 is where the owner gives it.
   - **Cyclic:** units that each need another's result before they can start. Only the units in the loop are cyclic. Name the decision that would cut the loop and who can make it.

   Order ready units first, then waiting units by dependency. Ready means schedulable in the proposed order. It gives no one authority to carry the work out, which happens only through [deliver](deliver.md) with the owner's go-ahead.

4. **Plan the integration.** Name each place where units meet and one check that proves the combined result works there. Say who runs the check and at which point. Each unit passing its own check does not prove the pieces fit.

5. **Place the pauses.** Mark the points where work can stop and later resume with nothing half done. At each pause, list what is done, what is held and what comes next. Put a pause before every action that reaches outside the work, so the owner decides it there.

6. **Write the work order when asked.** If the owner wants tickets or a work order, give one ticket per unit with ID, title, doer, inputs, depends on by ticket ID, allowed action, evidence, back-out and the person who may file it, writing unknown where the brief gives no value. The tickets then stand in for the step 2 table. List the ready, waiting, blocked and cyclic tickets separately, sorted as in step 3. The work order lives in the reply or in a place the owner names. Filing it in a tracker is delivery work and happens only through [deliver](deliver.md) with the owner's permission. If the owner wants a tracker that cannot be reached, the local work order is the alternative, and the owner or a named person can enter it by hand later.

7. **Hand over.** Give the plan with its assumptions, blockers and open items. The owner's acceptance is a separate statement from the plan being complete.

## Done when

Every dependency the brief implies points to a unit in the plan. Every gap the plan needs is visible as unknown. Each unit sits in exactly one of the ready, waiting, blocked and cyclic lists, and any summary of the plan agrees with those lists. Every blocked unit names the missing decision, input or permission, or the unit it waits behind, and who can supply it. Every cyclic group names the decision that would cut it and who can make it. Every unknown that holds no unit back appears as an open item. Each unit's evidence can be checked using only its governing inputs and the units it depends on. Each meeting point has a named integration check. Every outward action sits behind a pause. If a work order was requested, each unit has exactly one ticket and no separate table repeats them.

## Example fragment

This is a work order fragment only, kept in the reply. It shows one dependency shape and is not a full plan.

| ID | Title | Doer | Inputs | Depends on | Allowed action | Evidence | Back-out | May file |
|---|---|---|---|---|---|---|---|---|
| W1 | Measure the room | A | Floor plan v2, sheet 1 | none | Measure and report | Measured width and depth set beside the sheet 1 figures | Nothing to undo | owner |
| W2 | Measure the stage | B | Stage drawing v1, sheet 2 | none | Measure and report | Measured width and depth set beside the sheet 2 figures | Nothing to undo | unknown |
| W3 | Draft the layout | A | W1 result, W2 result | W1, W2 | Draft | Draft places the W2 stage size inside the W1 room size | Discard the draft | owner |

Ready are W1 and W2, in either order. W3 waits on W1 and W2 and follows them. Nothing is blocked or cyclic. Who may file W2 is unknown and stays listed as an open item for the owner; it does not hold W2 back. Ready here means schedulable in this order, not permission to start.
