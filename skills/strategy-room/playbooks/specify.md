# Specify

Use this playbook to write a buildable draft specification. The draft describes what to build. It authorizes nothing. Never act on it, which means never building, configuring, sending or deploying any part. An approving reply leaves the status at draft, and a request to build is a separate task on the active user's own instruction ([authority.md](../references/authority.md)). Write it directly. This playbook never starts an interview.

## Sections of the draft

Every draft carries these sections, in this order.

1. **Status**, which reads draft and not approved for building
2. **Purpose** in one or two sentences
3. **Scope and non-goals**
4. **Fixed requirements**, in the owner's words with their source
5. **Behavior**, the rules a builder implements
6. **Failure cases**, each with trigger, expected handling and how to detect it
7. **Examples**, both positive and negative
8. **Acceptance criteria**, each checkable as pass or fail
9. **Dependencies**, each with status and the effect if it fails
10. **Evidence**, each claim with its kind from [criteria.md](../references/criteria.md#evidence-kinds)
11. **Open items**, each with a labeled default and what would overturn it

## Steps

1. **Collect the inputs.** Gather settled decisions with their status, fixed requirements and labeled evidence. When the underlying choice is still open, settle or label it with [decide.md](decide.md) first. A spec may rest on a provisional decision if it says so. Done when every input has a status and a source.

2. **Write the behavior.** State rules a builder can implement without guessing, with quantities and limits written out. Done when no rule depends on unwritten knowledge.

3. **Write failure cases.** Cover conflicting requests, missing data, a failed dependency and misuse. Done when each case names its trigger, expected handling and detection.

4. **Write examples.** Each positive example shows input and the correct outcome. Each negative example shows input that must be refused or handled differently, with that outcome. Done when every fixed requirement has at least one negative example.

5. **Write acceptance criteria.** Someone who did not write the spec must be able to mark each criterion pass or fail. Done when every fixed requirement and failure case maps to at least one criterion.

6. **List dependencies and evidence.** Give each dependency held, provisional or unknown status. Done when no claim in the spec lacks an evidence kind.

7. **Check fixed requirements.** Name who can change each requirement, from its source, or record that as unknown. When a requirement conflicts with another fact, record the conflict as an open item and mark the affected criteria and examples blocked. Never rewrite the requirement. Done when every conflict is either open or resolved in the sourced words of whoever can change that requirement.

When a prerequisite changes, follow [decide.md](decide.md#correcting-a-premise) and update every section it reaches.

## Worked miniature

A neighborhood tool library wants members to reserve power tools.

> **Status.** Draft and not approved for building.
>
> **Purpose.** Let a member reserve a power tool so it waits on the shelf for them.
>
> **Scope.** Power tools only. Hand tools stay walk-in. Payments and text reminders are non-goals.
>
> **Fixed requirements**, read from the lending policy sheet. The sheet does not name who may change it.
> R1. A member may hold one power tool reservation at a time.
> R2. A member with any overdue item cannot reserve.
> R3. The lending period is three days.
>
> **Behavior.** A power tool reservation is confirmed only for a listed member with no overdue flag and no other active hold. It holds the tool until it is collected or the hold expires. A tool is ready when it is on the shelf for that hold, and the hold expires 24 hours later. A loan falls due three days after collection, and no longer loan is given.
>
> **Failure cases.**
> F1. Two members reserve the last unit at once. The first confirmed request wins and the second sees the tool as unavailable. Detection is that no tool ever has two active holds.
> F2. A held tool goes to repair. Once the repair log marks it, the hold is released and the member's reservation shows why. Detection is that no active hold points at a tool the log marks in repair. This rests on D2.
> F3. Missing data or a failed member list. The requester is not on the list, has no overdue flag, or the list cannot be read. The request stays pending, the tool is not held, and staff see it to check. Detection is that every active hold belongs to a listed member with a clear flag.
> F4. Misuse. A member tries to reserve a hand tool. The request is refused and the message says hand tools are walk-in. Detection is that no hand tool ever has a hold.
>
> **Examples.**
> E1, positive. Priya has no overdue items and no other hold, and reserves the orbital sander on Wednesday. It is held for her.
> E2, negative, R1. Tom already holds the jigsaw and asks for the drill. He is refused, and the message names his jigsaw hold.
> E3, negative, R2. Ana has a ladder overdue and asks for the sander. She is refused.
> E4, negative, R3. Leo collects the sander on a Saturday and asks to keep it until the next Saturday. He is refused, and the loan falls due on Tuesday.
> E5, F1. Jo and Sam ask for the last drill at once. Jo's request is confirmed first, so Jo holds it and Sam sees it as unavailable.
> E6, F2. Priya's held sander is logged for repair. Her hold is released and her reservation shows why.
>
> **Acceptance.**
> A1. A reservation request from a member with an active hold is refused and names that hold.
> A2. A request from a member with any overdue item is refused.
> A3. An uncollected hold is released 24 hours after the tool is ready, and the tool shows as available.
> A4. Loans fall due three days after collection, and a longer loan is refused.
> A5. When two requests arrive for one unit, exactly one hold is created and the other requester sees the tool as unavailable.
> A6. A hold on a tool the repair log marks in repair is released and shows why. Blocked until D2 is settled.
> A7. A request from an unlisted member, from a member without a flag, or made while the list cannot be read stays pending and holds nothing.
> A8. A request for a hand tool is refused.
>
> **Dependencies.**
> D1. The member list with overdue flags. Provisional, because the coordinator says it is updated weekly. If flags lag, a member overdue since the last update could reserve, and A2 would fail. If the list cannot be read, F3 applies.
> D2. The repair log. Unknown, since nobody has said whether one is kept. Without it, F2 has no trigger and A6 stays blocked.
>
> **Evidence.** R1 to R3 are read from the policy sheet. The weekly update is a supplied statement from the coordinator. Whether a repair log exists is missing evidence. The hold length and F3's pending rule are design choices of this draft, open as O1 and O2.
>
> **Open items.**
> O1. Hold length. Default 24 hours after the tool is ready. Overturned if members cannot collect within it.
> O2. Missing data. Default pending, not refused, since an unread flag is not an overdue one. Overturned if the policy's owner decides otherwise.
> O3. Who may change the lending policy. Default that no one in this draft can, since the coordinator relays the sheet but is not named as its owner. Overturned when the sheet or the library names its owner.

**Correction.** The coordinator says the shelf is staffed only on Saturdays from 10am to 1pm, a supplied statement. That overturns O1, since a tool ready at noon on Saturday would lose its hold on Sunday, before anyone could collect it.

- Behavior changes. A hold now runs until 1pm on the first Saturday whose session starts after the tool is ready, so a reserved tool can sit unused for just over a week. O1 is superseded with that reason.
- A3 changes to say the hold is released at 1pm on that Saturday.
- E7, positive, is added. Mo reserves the drill at 12.30 on a Saturday while it is on the shelf. The hold runs until 1pm the following Saturday.
- R3 now conflicts with opening hours. Counting three days from a Saturday collection gives Tuesday, when the shelf is closed. The draft adds open item C1, with the default that R3 stands as written until the policy's owner says otherwise in their own words. It marks A4 and E4 blocked. Under O3 nobody named can change R3 yet. A seven-day loan or a return box are proposed options for the policy's owner, not choices for this draft.
- Evidence adds the opening hours as a supplied statement and the Tuesday due date as a calculation from R3 and those hours.
- F3 keeps its handling, but staff now check pending requests only on Saturdays, so one can wait up to a week.
- R1, R2, F1, F2, F4, E1 to E3, E5, E6, A1, A2, A5 to A8, D1 and D2 are unchanged, because none rests on opening hours.

**Counterexample.** The coordinator replies "sounds good." The spec stays a draft, and the reply is noted in their words as feedback. It does not resolve C1, since it does not address R3 and O3 leaves the coordinator's authority over the policy unknown. Nothing gets configured. If the active user later asks to build it into the booking sheet, the draft still authorizes nothing. Building is a separate task on that user's instruction, and the reply first says that A4 and A6 cannot pass while C1 and D2 stay open.
