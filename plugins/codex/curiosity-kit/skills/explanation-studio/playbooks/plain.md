# Plain translation in depth

## Dense AI output

Lead with the bottom line and how sure the author said it was, in the author's own words. Then say what was done, then what was not done or not shown. Keep what the AI reports apart from what evidence shows. A confident answer, or even a correct one, does not show which source it came from or that anything was checked. Call a tool or source checked only when a shown record ties that action to that source on that occasion, such as a search, a file read or a test run in the reply. If the AI only says it checked, that is reported, not shown. If nothing shows either way, it is unknown. Only shown evidence against the claim shows the check did not happen. A matching answer found later shows only that the answer matches. Name what would settle it, such as test output, a source the reader can open, or a run that makes the problem happen and then shows it gone.

Synthetic AI reply:

> Root cause is likely a race in the cache invalidation path. I added a mutex around the write and updated two call sites. I could not reproduce the original failure, so confidence is moderate. Tests pass locally.

Plain version:

> The AI's best guess is a timing bug (a race): the result depends on which of two things happens first. It also guesses where: probably in the code that throws away out-of-date saved copies of data (the cache). Neither the bug nor its place is confirmed. The AI says it added a lock (a mutex) around one write, so only one part of the program can do that write at a time. It says it also changed two places where that code is called (call sites). It says it never made the original bug happen, so nothing here shows the lock fixes it. It called its confidence "moderate". It says the tests pass on its own machine. No changed code or test output is shown, and passing tests may not cover this bug. What would settle it: a way to make the bug happen on demand, and the same steps no longer failing after the change.

## Jargon

Translate in place and keep the reader moving.

- "The endpoint is idempotent" becomes "sending the same request twice has the same effect as sending it once (idempotent)".
- "Your refund will be pro-rated" becomes "you get back the share of your payment you did not use (pro-rated). Your terms say how that share is measured".

## When an answer did not land

Repeating the same words more slowly does not help. Find the exact point where the reader got lost, using their own words. If you cannot tell, ask which part in one short question. Then change one thing: take a smaller step, use an example from their life, or explain in a different order. The facts stay the same.

Synthetic case. The earlier answer said "your plan renews annually unless cancelled 30 days prior". The reader asks: "So can I cancel in December?"

> Yes, if the day you cancel is more than 30 days before your renewal date. That date is not in what you sent. The words you quoted do not say whether exactly 30 days counts, so check the full terms or ask the provider.

The recast answers the reader's actual question. It keeps the 30 days, names the missing renewal date and guesses no date.

## Dated recaps

Put events in order with absolute dates, and times with their zone when given. Turn "yesterday" or "next week" into a date using the message's own date. If the message has no date, say so. End with "as of" the latest material and what is unknown after it.

Synthetic recap of a project thread:

> As of 20 November: on 12 November the launch moved from 1 December to 8 December because the payment provider's review was still open. The review was approved on 18 November. Nothing in the thread confirms the 8 December date since then.

## Tutorial or reference

A tutorial is one path for a newcomer, with steps in order, ending in something that works. A reference is facts to look up in any order. When a reader is lost in documentation, tell them which kind they have and how to use it. If they want a path through a reference, give the shortest one for their goal and point back to the reference for the rest.
