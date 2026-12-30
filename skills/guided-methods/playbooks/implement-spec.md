# Implement spec

Build an accepted spec through its tickets, one eligible ticket at a time, and only when the person has authorized the work. Each ticket closes on its own check. The assembled result then gets its own review against the spec.

## 1. Pin authorization and scope

Before any edit, write a scope sentence such as "Implement T2 and T3 in the local checkout, commit on branch saved-addresses, no push, no tracker changes." Take it from the person's request. If the request leaves out which tickets or where changes may go, ask that one question.

A request for advice or a plan authorizes no edits. Give the plan and stop.

Done when the scope sentence names the tickets, where changes go, and which effects beyond local edits are allowed or excluded. Those effects include pushes, tracker updates, migrations, deploys and messages.

## 2. Load the tickets and check them

Get the tickets from the tracker, a local list, or the [to-tickets](to-tickets.md) draft. Then check three things.

- **Checks:** every ticket has a yes or no check. If one is missing, propose a check, label it proposed, and ask the person to accept it.
- **Graph:** Needs form no cycle and each edge points the right way. A cycle or reversed edge stops work on the tickets involved. Report it, because fixing the cut is a ticket change for the person.
- **Coverage:** every spec requirement has a ticket. A requirement with no ticket is missing work. Raise it rather than building it unasked.

Done when each ticket in scope has an accepted check and the graph has no unresolved faults.

## 3. Read the current state

Status fields lag behind reality, so check what is actually there.

- **Done tickets:** run or read their checks. A ticket marked done whose check fails is not done. Report it before building on it.
- **Claimed tickets:** an item assigned to someone else or marked in progress stays theirs until the person says otherwise, even if the claim looks old.
- **Partial effects:** these include a branch, commits, a half-applied migration, a draft pull request or a tracker comment from an earlier run. Check each one at its destination and label it confirmed, absent or unknown.
  - Keep confirmed effects.
  - Leave unknown effects untouched. Report them and do not replay them.
  - Ask the person before rebuilding anything absent that lies outside the scope sentence.

Done when each ticket in scope has a verified state and each earlier effect has a label.

## 4. Pick one eligible ticket

A ticket is eligible when all four of these hold:

- every ticket it needs is done and verified
- its human step is complete
- nobody else holds it
- it is inside the scope sentence

Take the first eligible ticket in the agreed order unless the person picks another.

If nothing is eligible, report each blocker and the person or ticket that clears it. Starting a blocked ticket early, or stubbing what it waits on, produces work that has to be redone.

Done when one ticket is selected, or every ticket in scope has a named blocker.

## 5. Work the ticket

1. Claim the ticket in the tracker only if tracker updates are in scope. Read the claim back.
2. Change only what this ticket needs. Anything you notice that belongs to another ticket goes in a note for later.
3. Run the ticket's check. Record the command or steps and what happened. If you cannot run the check, say it was not run and give the person the exact steps.
4. The ticket is done when its check passes as written. Changing the check so that it passes is a spec change, so bring it to the person.
5. If the check keeps failing, stop. Leave the work as it is, and report the failing check and what you tried.
6. Update the tracker only if that is in scope, and read the update back.

After the ticket, report and stop, unless the person authorized a sequence of tickets. In a sequence, stop at the first failure, or at any effect the scope sentence does not cover.

Done when the check result is recorded and the ticket is either done or stopped with a reason.

## 6. Choose who reviews

- **Solo:** you work every ticket in order. At the end, do the integrated review in step 7 as a fresh pass. Start from the spec, not from your notes, and label the review as self-review, because an author reviewing their own work misses what they assumed.
- **Independent help:** use this only when the person authorizes it and a second agent or a human reviewer is available.
  - Give the reviewer the spec, the integrated result and the list of acceptance checks. Leave out your conclusions and any problems you suspect.
  - Independent tickets, meaning tickets with no path between them, can go to separate workers. Each worker gets its own scope. Merge their work one ticket at a time and rerun the checks after each merge.

Done when the reviewer for step 7 is chosen and labeled as self or independent.

## 7. Review the integrated result

Ticket checks prove each piece works. They do not prove the pieces work together. After all tickets in scope pass:

1. Walk each requirement end to end through the assembled result, acting as the user or operator the spec names.
2. Probe the seams where tickets meet. Look at shared data, places where one feature's output feeds another, and ordering and removal.
3. Report three things separately:
   - each ticket check and its result
   - the integrated review findings
   - who did the review

A finding that no ticket covered becomes a proposed new ticket for the person. Fix it only if they say so.

Done when each requirement in scope has an end-to-end observation or a stated gap, and the reviewer is labeled.

## Stopping and handing over

When the person stops the work, or the session must end, report the following:

- the tickets done, with their check results
- the ticket in progress and its exact state
- every effect, with its label
- the blockers
- the next eligible ticket

For a note that another agent can resume from, use [handoff](handoff.md).

## Worked miniature

This uses the "Saved addresses" tickets from [to-tickets](to-tickets.md). The person says "Implement T2 and T3 locally, commit on branch saved-addresses. Don't touch the tracker or push."

**State.**
- T1 is marked done. Its end-to-end test passes, so building on it is safe.
- T4 is waiting on the ops key, and T5 is waiting on the privacy lead.
- T2 and T3 are eligible and independent of each other.

**T2 first, by order.** While working in the checkout code, adding a delete control to the address picker looks like a five-minute job. That is a wrong turn, because deletion is T3's work and T3 puts it on the account page. Write a note and stay on T2. The check "returning customer picks a saved address" passes, so T2 is done.

**Interruption.** The session ends after a T3 commit lands but before T3's check runs. On resume:
- The commit is on the branch, so that effect is confirmed.
- The check never ran, so T3 is not done.
- Run the check now. It passes, and T3 is done.

**Not eligible.** T4 looks close, and a stub validator would turn its status green. The key is still missing, so T4 stays blocked and nothing is stubbed.

**Integrated review, labeled self-review.**
- Walk R1, R2 and R3 end to end.
- At the seam between T2 and T3, select a saved address at checkout in one tab, delete that address in another tab, then complete the order.
- The order uses the deleted address. Neither T2's check nor T3's check covers this.
- Report it as proposed ticket T6, "Checkout notices a deleted saved address", covering R2 and R3. Do not fix it unless the person says so.

**Report.**

```
T2 done, check passed. T3 done, check passed after resume.
Commits on branch saved-addresses confirmed. No push. Tracker untouched.
Integrated review (self): R1, R2, R3 observed end to end. Gap: an open checkout can still use a deleted address. Proposed T6.
R4 waiting on ops key. R5 waiting on privacy lead.
Next eligible ticket in scope: none.
```
