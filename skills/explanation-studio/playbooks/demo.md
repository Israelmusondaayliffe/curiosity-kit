# Demo plans

A demo plan is a script. Writing it runs nothing. Each live action, recording, screenshot, publication, network call or setup change needs the person's go-ahead for that action in this conversation.

## The script

Build it only from steps, timings and results the person supplied or a supplied log shows. Mark everything else untested.

Each beat has three parts:

- **Time:** start and length. Keep supplied timings exactly.
- **Tell:** the exact words to say. Keep supplied cue wording exactly.
- **Show:** the exact action, what should appear, and how long to hold on it.

Fill each beat. At an unhurried pace of about two words a second, the Tell words plus the hold should come close to the beat's length. A short line followed by unexplained silence is a gap. Add words that say what to watch, or shorten the beat when the timing is yours. Treat the result as an estimate.

Write one recovery and attach it where failure would show: one action, or every action when any of them can fail. It gives the visible sign, the exact line to say, and the move. End the script with what is untested and how it could be checked later.

Done when every beat has all three parts and is filled, the beats add up to the slot, the recovery is written once, and the script ends on what is untested.

**Privacy.** Script only screens that, as supplied, show no real names, email addresses, account numbers, tokens, notifications, other tabs or history. Where that is not known, list it with the untested items.

**Fallback.** The recovery may fall back to a spoken walkthrough or material that already exists. Its line says out loud that it is not live before any of its content.

## Planned versus observed

Keep the plan and the record of what happened apart. A debrief lists what was seen, beat by beat. Where nobody saw a result, write "not seen", never the planned result.

A later check proves less than it seems. Rerunning the demo tomorrow shows how the system behaves tomorrow. It does not prove the demo-day run worked, and it does not show what the audience saw.

## Actions that may have taken effect

A step might send a message, create a record or charge a card, and then fail or time out. Before anything else:

1. Find the original at its destination by what identifies it, such as an ID, a recipient or a time. Count exactly how many copies exist.
2. Retry only with the person's go-ahead, and only when the system doing the work shows the first try was never accepted. An empty inbox or list right now is not that proof, because a delayed copy may still arrive.
3. After the retry, count again at the destination before refreshing the screen or moving on.
4. After a reset, look at the destination to confirm it is back to its start state. A "reset complete" message is not enough.

## Example (synthetic)

A fixed one-minute slot to show the kitchen timer page, [assets/try.html](../assets/try.html), described in [visual.md](visual.md). It counts in steps, not real time, and sends or saves nothing.

| Time | Tell | Show |
|---|---|---|
| 0:00, 20 s | "This kitchen timer page counts in steps, not real time, and sends or saves nothing. It should open at 45 seconds." | Then open the page, allowing about 3 s. It reads 45 seconds. Hold about 6 s. |
| 0:20, 20 s | "Each step takes away 10 seconds, so after one step the reading should go from 45 to 35." | Then take one 10-second step, allowing about 2 s. It reads 35 seconds. Hold about 7 s. |
| 0:40, 20 s | "Reset puts it back where it started, so after one press the reading should return to 45 seconds." | Then press reset, allowing about 2 s. It reads 45 seconds. Hold about 7 s, then end. |

**Recovery, at any beat.** Sign, right after the action: the page does not open within its allowance, or the reading differs from the Show column. In place of that beat's hold, say "Live demo stopped. Expected:" followed by that beat's reading, such as "35 seconds". For each later beat, say only its Tell line and take no action.

This is a plan, not a record. Untested: how long the page takes to open on the demo machine, and whether the readings appear as described. A run on that machine would show both.
