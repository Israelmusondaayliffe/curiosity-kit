# Deliver

Use this when the owner asked for a finished result and authorized producing it. The work ends with the real artifact at its real destination, or with a partial result that says so plainly. The shared rules in [SKILL.md](../SKILL.md) apply throughout.

## Start from what already exists

Read the authorization, the destination and whatever is already there. Keep earlier work that still matches current inputs and build on it. If an earlier run left effects you cannot account for, follow [recover](recover.md) for those effects first. Parts that do not depend on them can go ahead.

When an effort allowance is set, it continues from where it stood. Subtract the time, attempts and cost already spent from the original allowance, and plan within what remains. A new session or a larger figure in an old record does not refill it. Without a set allowance, the record carries no allowance line.

Before writing to a shared location, compare its current content with the version you started from. When someone else has changed it, keep their change. Add your work beside it where the two do not touch. Where they do touch, hold that part and show the owner both versions.

## Check the artifact in each form

Each check looks at the artifact itself, and each result notes where it was seen.

### While building

Compare each part with the input that governs it, including that input's version. Then look at content nobody sees on screen, such as alt text, captions, file properties and titles, comments, tracked changes, speaker notes, hidden rows, layers or slides, embedded copies and linked data. Old values often survive there after the visible text is fixed.

### In final form

Open the exported or built file the way its consumer will, whether that is a PDF, a published page, a printed proof or a packaged release. Search it for retired values. Check that fonts, links and attachments resolve from inside the file rather than from your own machine. A passing source document does not mean the export passes.

### After transfer

Look at the destination. Confirm the item is there, sits in the right place for its audience, matches what you made by size, checksum or a distinctive passage, and opens from there. A send confirmation or upload notice shows an attempt, not an arrival. When the destination cannot be read, mark the transfer unverified and give the owner one workable alternative, such as the finished file and its checksum to place themselves.

## During a migration

When consumers move from an old source to a new one in stages, list each consumer with the version it reads today. Report which have moved, which still read the old version and what would break if the old one were removed now. Keep the old source in place until every consumer has moved and been checked. A handoff in the middle of a migration names the unfinished consumers. Changes discovered along the way go through [correct](correct.md).

## Working an approved ticket graph

Take the tickets as approved in [plan](plan.md) and work them in dependency order. The local path needs no tracker. Keep the tickets in the reply, or in one plain text file where the owner allows writing, each with its ID, current status and evidence. Whoever holds filing authority can copy them into a tracker later.

Preparing a ticket does not file it, and putting a name on it does not assign it. Report a ticket as filed or assigned only after seeing that state in the tracker.

Each finished ticket keeps three things. The implementation proof shows the change at its target with the ticket's success evidence holding there. The review comes from someone other than the writer when one is available, and otherwise from a self-check that names what it could not judge. The back-out says what undoes the change and whether that was tested. Roll back in reverse dependency order, and only tickets whose back-out was tested or approved.

## Prove the whole

Three proofs close a delivery. The integration proof uses the assembled result at its destination the way its consumer would. The failure proof exercises one named failure path and shows the back-out restoring the prior state, on a copy or staged version when the live destination must stay untouched. The pause proof shows the work can be resumed by listing what is done, what is held and what comes next. Any proof that could not be produced is marked unverified with the reason.

When any part is held, the record says partial on its first line.

## The record

A school replaced last year's term dates. The calendar image's alt text and the PDF title still named the previous year until the check of unseen content caught them. The newsletter template is the unfinished consumer, so the old dates file stays in place.

```
status      partial
delivery    autumn term dates
done        PDF calendar, website term page
held        newsletter template, still reads the old dates file
evidence    PDF opened from the site's files area, size matches local export
            term page shows half term from 27 October
            PDF title property and calendar alt text show the new year
unverified  printed copy at the front desk
proofs      integration done, failure path done on staged page, pause listed
tickets     T3 newsletter template, prepared in this reply, not filed
allowance   3 h total, 2 h 10 m spent, 50 m left
next        owner files T3 or approves the template edit
```

## Done when

The artifact is at its destination with transfer evidence or is marked unverified. Every form and every unseen location has been checked. Every consumer in a migration has a named version. Each ticket has its proof, review and back-out. All three closing proofs are present or marked unverified.
