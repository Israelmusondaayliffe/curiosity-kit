# Planning

Use this playbook when the user wants a feature planned, a ticket broken down or product evidence turned into a change. It decides the shortest sequence of slices that reaches the requested result. A plan is advice. Saving it to a file, opening tickets or starting the work each needs its own request, as [the entry](../SKILL.md) explains. Planning begins once a direction has been chosen. If the direction is still open, ask the user to pick before slicing.

## Turn the request into a contract

Describe the result the way a caller would observe it. Name the command, route, screen or function. Give an example input, the expected output and one nearby input whose behavior must stay the same. If the evidence is a recording, use only what it shows. Anything it leaves unseen becomes either a question or a first slice that measures it.

Worked input. A ticket says "Due-date filter misses invoices due today" and includes a screenshot of `/invoices?due_before=2026-12-27`. The proposed contract is that invoices due on 2026-12-27 appear. That would change what `due_before` means for every existing caller, so the plan offers the user a choice. One option is to make `due_before` inclusive and migrate its callers. The other is to add `due_on_or_before` and leave `due_before` alone.

A negative example is "fix the filter." It names no caller, no input and no expected output, so no check could fail against it.

If the contract touches an exported surface, read [contracts.md](../references/contracts.md) before slicing.

## Slice around the contract

Each slice changes behavior that a real caller can observe, and it leaves the project working. Use the fewest slices that each move closer to the contract, where no slice relies on a later one to be safe. Stop adding slices once the contract is covered.

For each slice, write down four things.
- the observable result and the caller that shows it
- a check that fails before the change and passes after it, as described in [verification.md](../references/verification.md)
- the files or modules it will likely touch
- the slices it depends on, by number, such as "2 needs the migration from 1", or the word independent

Shared edits, such as a lock file, a schema or a generated client, belong in one slice with one writer, as [implementation.md](implementation.md) explains.

Record a known blocker as soon as it is known. Say what is blocked, who or what can clear it and which slices can go ahead without it. For example, a missing staging database blocks the deployment check but not the unit-level slices.

Keep the plan in the reply, or in the project's own tracker if the user asks for that. Use plain numbered slices, with no new files, statuses or tooling.

Done when every part of the contract maps to a slice, each slice has a check that can fail, and every dependency and blocker is named.

## Human checkpoints

If the user asks to review as the work goes, stop after each slice. Show the result, the check and its output, and what the next slice will touch. Wait for a clear go-ahead for that slice. Silence, approval of the whole plan or a reaction to some other message is not a go-ahead. If the user changes direction at a checkpoint, rewrite the remaining slices before any more work starts. If the user did not ask for checkpoints, carry the approved slices through and report at the end.

## Bounded loops

Repetitive work, such as clearing type errors or tuning until a benchmark passes, invites an open-ended "keep going until green". Offer one of three bounded shapes instead.
- a fixed number of rounds, with the check that ends the loop and a report if the limit is reached
- a single slice, then a report
- a checkpoint after each round

The report lists what was fixed, what still fails and the next step. The check keeps its full strength through every round. For example, "Up to 3 rounds of `npm run typecheck`, fixing only errors in `src/billing/`. Stop when there are zero errors there or after round 3."

## Handoff and restart

A handoff lets another person, or a later session, continue without asking questions. It names these things.
- the branch and the last commit, from `git branch --show-current` and `git rev-parse --verify -q HEAD`, or a note that no commit exists yet
- each slice that is done, with the check that showed it and the code identity it ran on
- the next slice and its check
- open blockers and questions
- the boundaries the user approved, quoted as given, meaning the request kinds, the paths in scope, any named sequence and the chosen model, host and budget
- each action that ran but whose outcome is unknown, with its exact destination

The notes record scope and grant none. On restart, keep a done slice's result only when the code identity that [verification.md](../references/verification.md) asks for still matches. Otherwise run that slice's check again. A matching branch name or file list is not a match. Authority comes from the user in the current conversation. An approval given earlier in it, including one for a named sequence, still holds, so do not ask again. When the handoff is the only record of an approval, ask the user to confirm it, and ask only about scope that is missing or has changed. Before repeating an interrupted external step, such as a push or a deploy that timed out, reconcile it at its destination as [recovery.md](recovery.md) section 4 describes. A verified absence still needs that authority before any retry. Once all slices are done and the user has asked for a PR or a release, continue in [delivery.md](delivery.md).

Done when the next step is named along with its check, and the handoff is enough to start that step without asking.
