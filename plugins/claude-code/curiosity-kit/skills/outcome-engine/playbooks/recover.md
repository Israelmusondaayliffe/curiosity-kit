# Recover

Use this when work stopped partway and its earlier effects are uncertain. The output is a ledger of every prior effect with its label and evidence, and the next step that current authority allows. The shared rules in [SKILL.md](../SKILL.md) apply throughout.

## List the possible effects

Gather every effect the earlier run might have made from the supplied records, logs, checkpoints, messages and the owner's account. Include attempts that failed. For each one, note the operation, the version it carried, the destination and when it would have happened. The run's own logs and checkpoints show where to look. They show nothing about what the destination did, and they permit nothing. Count attempts only from records of separate tries. An operation's number, sequence or ID names it and counts nothing.

Some reports of arrival do not come from the destination. These include a report from the owner or a third party, a generic "arrived" or "delivered" note that does not identify the operation and version, and a receipt from a queue or relay along the way. Record who made the report, when they made it, and what it leaves unverified. Label the effect unknown and hold it until the report is reconciled. A report is reconciled in one of two ways. A destination acknowledgement meets the test below, or an authoritative check proves absence and the owner rules that the check settles the report.

## Label each effect from the destination's evidence

Begin with the effect that would do the most harm if doubled or lost. The destination's evidence takes one of two forms. It is either an acknowledgement that the destination or recipient issued and that appears in the supplied records, or the destination's own view. Anyone else's copy or summary of either one is a report, as above.

An effect is confirmed when the destination's evidence identifies the same operation and the same version at the intended destination. A matching name or ID on its own does not count. If the evidence gives a time, that time must fall within the expected window. A time outside the window is contrary evidence.

A supplied acknowledgement that matches in this way is confirmed on that evidence. Record it as received, name where it appears, and do not describe it as a fresh check. A missing timestamp or an unavailable current view does not reopen it. Only contrary evidence reopens it.

An effect is absent only when an authoritative check fully covers its operation, version, destination and expected timing and shows that it was never made. A view that may be incomplete, delayed, filtered or only partly readable cannot show absence. Absence permits nothing on its own.

Every other case is unknown. Only unknown effects need new evidence. Hold that action and anything that depends on it, record what was seen, and let unrelated work continue.

## Hard cases

### Part of a batch acknowledged

When the destination shows some parts of a batch, label each part on its own. Keep the confirmed parts. Resending the whole batch to fill a gap would double what already arrived.

### Records that arrive late

Some destinations list new items after a delay. Until the stated delay has passed, a missing item is unknown rather than absent. Write down when to look again.

### An older version present

When the destination holds the item in an earlier or different version, an acknowledgement or view of that version records that version only, as of when it was made. It shows neither that the version still stands nor what a later operation did there. Label the intended version's operation on its own evidence, using its operation identity, version, target and expected timing, checked at that destination. A matching version alone does not identify it. Leave the earlier item as it stands, and assume no outcome for a new delivery, whether added beside it, written over it or anything else. A new delivery needs current authority for its own action and destination. It also needs authority to replace only where the supplied records or the destination's own evidence show that it would replace the earlier item. Where they do not show what it would do, record that as unverified. An unknown effect still meets every condition in Never repeat by accident before any new attempt.

### Evidence that disagrees

When two authoritative records conflict, or one record contradicts itself, label the effect unknown and record both. This includes a destination record that contradicts a supplied acknowledgement. Ask the owner which record settles it. An earlier log never breaks the tie.

### Authority withdrawn

Withdrawn or narrowed permission applies from the moment it changed. Make no new effect under the old permission, including one meant to finish or repair earlier work. Keep reading to label effects if reading is still allowed. Effects made before the withdrawal are reported as they stand.

### Received but not accepted

A confirmed effect shows receipt only. Acceptance is a separate decision by whoever decides, and it is seen as its own record. An automatic acknowledgement from the recipient is receipt only. A receipt from a queue or relay does not show receipt at the destination.

## Never repeat by accident

A confirmed effect is never made again. It is not checked again unless contrary evidence appears, and that settles the question for that effect alone. An unknown effect is never retried quietly. A new attempt needs all of the following together. An authoritative check fully covers the operation, version, destination and expected timing, and it shows the effect absent. Every earlier report or disagreement about that effect is settled. Current authority covers that action and destination. The cause of the earlier failure is resolved. There is protection against a duplicate if the earlier effect lands late. Where an allowance is set, enough of it remains, counted against the original allowance. Record every new attempt as soon as it ends, whatever its outcome, so the next recovery can find it.

## The record

```
recovery     <work that stopped>
sources      <records supplied and views read, and whether each is complete>
authority    <actions and destinations allowed now, and when that was set>
allowance    <total>, <spent>, <remaining>; leave this line out when no allowance is set

effect       <operation; one block per possible effect or batch part>
version      <version it carried>
target       <intended destination>
expected     <when it would have happened, or not given>
attempts     <each separate try, with its time and outcome>
basis        <the destination acknowledgement as received and where it appears; or the view read, when, and in which zone; or the report, who made it and when>
label        <confirmed, absent or unknown>
acceptance   <its own record, or not shown>
unresolved   <unknown only: what is unverified, what would settle it, and when to look again>

not checked  <what was not looked at, and why>
next         <none for confirmed effects; for each unknown, the step that current authority permits, within the remaining allowance where one is set, or what the owner must decide first>
```

## Done when

Every possible prior effect has a label and the basis behind it. Each confirmed effect names the acknowledgement or view it rests on, makes no claim of a fresh check, and stays settled unless contrary evidence appears. Every failed attempt is kept. Every report is carried with its source, its time, what it leaves unverified, and whether it is held or how it was reconciled. Each unknown names what would settle it. The next step uses only current authority, within the remaining allowance where one is set.
