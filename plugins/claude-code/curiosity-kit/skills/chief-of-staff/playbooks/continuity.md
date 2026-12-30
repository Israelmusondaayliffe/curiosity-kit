# Continuity

Use this when work must survive an absence or interruption, when it repeats, or when the user wants help keeping track of their own days. Permissions and stops come from [the main entry](../SKILL.md). Where a line below names another owner, open it through [the neighbor list](../references/neighbors.md).

Read only the section the request needs.

## Hand work over before the user leaves

Finishing a job while the user is away is one request. Installing or scheduling something is another.

1. **Agree the scope first.** If the build is not yet scoped, run [intake](intake.md) while the user is still here. Start only work the user has agreed to. Unagreed work waits for their return.
2. **Name the limits.** State the finish line, the places that may change, the attempts, time and cost allowed, and what stops the work.
3. **Say what keeps it running.** Name the mechanism you observed. If you observed none, say the work may pause when the session or computer stops, and rely on the restart point.
4. **Pass worker runs to Agent Ops.** It owns run control, run budgets and run recovery. Check what comes back through [delegation](delegate.md).

If a required answer is still missing after the user has gone, mark the affected part **held** and keep going on the agreed parts that do not depend on it. A held part is never reported as approved or ready.

## Keep a restart point

Update it after each completed step and each outside effect, so an interruption loses little. Save it only where the user allowed. Otherwise return it in the reply.

Record:

- the outcome and its acceptance test
- what is finished, where it is, which version, and how it was checked
- any effect whose result is uncertain
- attempts, time and cost used and left, each with its source. Mark an unprovided limit or balance unknown.
- permissions and refusals, with their scope and expiry. Approval of a copy grants no permission to send it. If prior authority is unstated, record it as unknown. A one-off permission ends when its action is done.
- active workers, with their real IDs, what each was given and its last verified state
- a pending interview: the waiting question, the counts of questions asked and answered, and any extension the user granted
- changes made in earlier sessions, and where each landed
- the next step and any decision that is waiting. While an effect is uncertain, the record ends on the next authorized read for that effect, with its identifiers.

When the user returns, give a catch-up they can read in a minute: what is done, what changed, each uncertain effect listed separately with its own next authorized read, and the one decision needed, if any. When you replaced a superseded or unchecked version, include one sentence of proof from the comparison you actually made: "The worker returned [old version], which [current source] supersedes. I compared [replacement] with [current source] myself: [result for the changed parts], and [result for the protected wording]." Drop any part that does not apply. If you could not make the comparison, say so and name what was unavailable. Keep a worker's unsaved check, your own check and any independent acceptance still required as separate facts. Ask for no resend decision while the effect is uncertain. End on the next authorized read for the most important uncertain effect, with its identifiers.

> The programme is finished and checked: `programme-v3.docx`. The caterer's final number is held because two emails disagree, 42 and 46. Which is right?

## Restart

Recovery of real worker runs goes to Agent Ops. Chief's own parts, and a direct takeover with no worker to manage, follow these steps.

1. **Look at the live state.** The restart point says where to look. The files and destinations say what is true. Check each carried worker and permission there too. A worker recorded as running may have stopped, and a permission past its expiry no longer holds.
2. **Confirm the version by content.** A filename proves nothing, and only content you have read shows a file preserved. Preserve available copies without assuming others exist, find the current one by content, reject superseded ones and hold unchecked work. Separately from effects, recover the approved content of any absent, partial or mismatched file from the governing version within existing permission. Compare it and verify protected wording, or explicitly name both the recovery and comparison still needed before use. Advice grants no write. Note what you observed, what is pending and any missing or partial worker checks, and claim no unperformed write. Keep verified repairs and send unconfirmed effects to step 3. Continuity Vault owns a disputed history.
3. **Resolve uncertain effects before other outside effects.** Check the exact action, destination or account, recipient, item, revision and request ID together, then label each one:

   | Label | Evidence | Action |
   |---|---|---|
   | Confirmed | The destination shows it | Keep it. Do not repeat it. |
   | Absent | The destination would show it, and a complete check made after the action, late enough to catch an in-flight or delayed effect, does not | Repeat only if the original permission covers this version and an attempt remains. A used attempt stays used, even when nothing arrived. |
   | Unknown | Anything else | Leave it, with no retry or remedy before the user authorizes one. Report what was checked, the next authorized read for this effect, what that check can and cannot establish, and who can make it. If inconclusive, keep the effect unknown. |

4. **Carry the used attempts, time and cost forward.** A restart does not refill them, and a used attempt stays used. Report prior authorization, limits and remaining attempts as unknown unless the evidence establishes them. Approved content does not grant authority to act, and a logged request does not prove an allowance or its exhaustion. When the user grants a new attempt, make it under its own reference and confirm at the destination that it landed once, separate from the first.
5. **Check for changed inputs.** Redo what depended on a change and leave the rest.
6. **Continue every part that does not rely on an unknown.**

A paused interview resumes through [intake](intake.md) at its pending question, with the asked and answered counts and any extension carried over. A restart never resets them.

### Worked case: did the booking arrive?

The user allowed one hall booking request, version 2, for 14 March. The connection dropped during sending.

| What the check finds | Label | Next step |
|---|---|---|
| The hall's portal shows version 2 for 14 March with a reference | Confirmed | Report the reference. Send nothing. |
| The portal lists every request on receipt, was read in full after the drop, and has none from the user | Absent | Send nothing. The one allowed request was used when sending began. Report the check and ask whether the user grants a new request. |
| Same as above, and the user has since granted one new request for version 2 | Absent | Send it as a new request, then read the portal again. Expect exactly one request with its own reference. If two appear, the first was only delayed, so report both and send nothing more. |
| Same as above, but the request has since been edited to version 3 | Absent | Ask before sending. Any grant covered version 2. |
| The portal will not load and the Sent folder is empty | Unknown | Send nothing. Report that the hall's own record of version 2 for 14 March would settle it, and carry on with the seating plan. |

An empty Sent folder shows what the mail app recorded. It does not show what the hall received.

## Stop, pause or change direction

- **Cancelled:** the job ends. Start nothing new and stop any active worker. Before saying the work has stopped, check each worker and pending effect where you can, and name any you could not confirm. List what already took effect and what remains, then end there with no question or task for the user.
- **Redirected:** keep finished work that still fits, mark what the change made stale, and update the finish line.
- **Asked about paused work:** answer the question and leave the work paused.
- **Monitoring paused:** stop checks and alerts. If a schedule drives them, Agent Ops pauses it. Report the pause only after reading back that no check is still due. Direct requests still get a normal answer.

## Offer to repeat work

Finish today's job first. Count earlier occurrences only when each has its own date and source. Drafts, retries and corrections of one job count as one occurrence.

On the third occurrence, make one offer after delivery. If the user asked for exact output only, leave the offer out of that reply. After a decline, raise it again only if the user reopens the subject.

State what would run, how often, what it would read or change, likely usage, a review or end date, and how to stop it. Base usage on earlier occurrences. If it was not measured, say so.

> This is the third Friday rota summary, after 4 and 11 December. I could propose a weekly one that reads only the rota and drafts the summary for you. Usage has not been measured. It would end on 26 March, and you could stop it at any time by telling me. Would you like that?

Agreement to discuss a watch creates nothing. When the user authorizes a schedule:

1. Look for an existing one that does the same job, including under another name or in the other app. If that check is incomplete, hold creation and say what could not be seen.
2. Hand Agent Ops the job, frequency, time zone, scope, limits, end date, stop method and any match found.
3. Report the result from what was read back, keeping three facts apart:
   - **Configured:** the schedule exists with the agreed settings.
   - **Ran:** a dated run record exists.
   - **Received:** the result is visible where the user expects it.

If the setup cannot persist on this host, say so and give the user a short request they can paste next time.

## Track commitments

A commitment needs evidence that someone agreed to do something. "I'll bring the keys on Tuesday" is one. "I could look at that" is a possibility, so label it that way. An invitation is not attendance. "You're invited on Thursday" records an invitation, and attendance needs an acceptance or the user's word.

For each commitment keep who, what, for whom, the due date, the source and its date, the status, and the latest evidence. Store it only where the user agreed, then read it back. Mark each item private or shareable. Health, money, family and other sensitive details stay private. Anything prepared for someone else, such as a shared review or a follow-up draft, carries only shareable items and leaves private details out.

- **Keep identity stable.** Use the source's own ID. Without one, use the people, the promise and the original source date. A new order, title or due date does not make a new item.
- **Merge duplicates.** Two messages about one promise make one item with two sources.
- **Date late arrivals honestly.** Show when the item happened and when it surfaced.
- **Treat a missing item as missing.** It may have been moved, deleted or left out of the scan.
- **Separate the reminder from the promise.** Dismissing a reminder closes the reminder. The commitment closes on evidence that it was met, withdrawn or released, or on the user's word.

## Prepare the morning

Match the length to the day. A simple day gets a simple answer:

> One fixed thing today: dentist at 14:30. Nothing else is due in your calendar or task list.

On a fuller day, give fixed times first, then what is due, what changed, and what to start with. Do the useful preparation permission allows, such as finding the meeting paper or drafting the questions. Leave out items that need no attention today.

If a source could not be read, name it beside the claim it affects: "Nothing due in your task list. I could not open your calendar."

## Report what changed

The **baseline** is the last complete observation of the same sources, scope and filters. Record its date and coverage with it.

1. Read every agreed source to the end and note any that failed or stopped early.
2. Compare items by identity. Reordering, reformatting and duplicates are not changes.
3. Report real additions, changes and items no longer listed, with dates and sources.
4. Move the baseline only after a complete scan. Where saving is allowed, write the new observation beside the old one, read it back, then mark it current. If someone else has updated the record meanwhile, keep both versions and reconcile them first.

A partial scan can report what it saw. It cannot say what disappeared, it closes no commitment, and it never replaces the baseline. A newly added source starts its own baseline.

### Worked case: the same nine items, two meanings

Monday's complete scan of a calendar, a school mailbox and a task list found 14 items. Tuesday's scan returns nine: eight from Monday and one new.

| | Incomplete Tuesday | Complete Tuesday |
|---|---|---|
| Coverage | The mailbox stopped after its first page | All three sources were read to the end |
| Report | One new item. Six of Monday's items were not seen, so their status is unknown. | One new item. Six are no longer listed. Check each for completion, removal or a move. |
| Baseline | Stays at Monday | Moves to Tuesday |

After the incomplete Tuesday, a complete Wednesday scan finds 15 items: 13 of Monday's and two new. Compare it with Monday. One item is no longer listed. One addition is news, and the other was already reported on Tuesday. The baseline then moves to Wednesday.

## Notify without noise

Alert only through the agreed channel, about the agreed sources and events. Keep the last state reported for each item, and alert again only when that state changes or an agreed deadline alert falls due.

When a complete check finds nothing, stay quiet unless the user asked for an all-clear. When a check fails, say so once and again when it recovers, so silence is not mistaken for good news. If an alert's delivery is uncertain, use the labels under Restart before sending another.

## Review the week

Set the dates and time zone, then count each root outcome once. A grant application with three drafts, a review and a submission is one outcome. Place it by the date it happened, even if it was logged later.

Give:

- what was finished, with its date and evidence
- what moved but is still open
- what slipped or is waiting, and on whom
- the decisions that shape next week

Name any source or day the review could not cover. Activity without a result belongs under open work.

## Suggest opportunities and follow-up

Suggest an opportunity only when it serves a goal the user has stated. Give its source and date, why it fits, the deadline, the smallest next step and what is unconfirmed. If nothing fits, say so.

When a required fact such as eligibility, price or deadline is unknown, mark the opportunity **not ready to approve** and name the check that would settle it.

Before suggesting a follow-up, look for a reply in every agreed channel. Then draft it for the user, with the original message and date it refers to.

## Learn from a slip

Correct the current result, tell the user what the error affected, and apply the lesson for the rest of the job. Mention the lesson when it would help them later.

If the cause lies in the user's setup, describe the proposed change and where it would go, then leave the setup as it is. Harness Engineering owns diagnosing it. If dated evidence shows the same slip recurring, offer those occurrences to Practice Compiler, which tests whether a lasting change is worthwhile.
