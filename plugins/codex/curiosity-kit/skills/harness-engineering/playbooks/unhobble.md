# Unhobble

Remove instructions that held back weaker models and now make capable ones slower, costlier or worse, without losing anything the work relies on. This playbook changes files only after a frozen baseline and, on the plain route, only after the user says yes. Anti-patterns, their costs and their keep exceptions are in [unhobbling patterns](../references/unhobbling-patterns.md).

## When to run

- After the user adopts a new model for this harness.
- After new published guidance on writing instructions for current models.
- On request.
- On a schedule the user chooses. A scheduled run reports; it applies nothing without approval.

## Two routes

**Plain route (no code needed).** The AI runs the audit, then shows the user, for each proposed group: the file and line, what the text says now, what it would say after (or that it would be deleted), which pattern it matches, why the change should help, and which test cases will show whether it did. Nothing changes until the user says yes to that group. After applying a group, show the before and after evidence below in plain words, and say how to undo it in one sentence. A yes to one group is not a yes to the next.

**Builder route.** The same steps, run by someone who edits and tests the files directly. Approval still binds to named groups and files.

## Steps

1. **Scope the files.** Name every file to be judged: skill entry files, playbooks, references, templates, instruction files, and copied-in or vendored reference text. Record the source revision and each file's hash.
2. **Freeze the affected-case baseline.** For a routine anti-pattern wording cut, bind the scoped source hashes to the affected cases, their written criteria and baseline evidence. Use cases drawn from real use; keep them outside shipped files and keep expected answers out of reach of the tested run. Record matching model, reasoning setting, host/version, tools and scorer using [skill evaluation](skill-evaluation.md). A routine cut does not need a whole installed listing, cache or context inventory. For a measured reduction or a change touching a keep-list item, use "Freeze first" in the [subtraction protocol](../references/subtraction-protocol.md) and keep its full evidence requirements.
3. **Scan.** Run the local scanner over the scoped files:

```text
python3 scripts/hectl.py context-scan PATH... --output SCAN.json
```

A flag is a question, not a verdict. No line changes because it was flagged. Judge what the scanner cannot see as [context subtraction](context-subtraction.md) describes.

4. **Judge each flag.** Check the keep list first, then apply the triage ladder:
   - Keep: user policy, authority and approval gates, privacy and safety rules, explicit-selection gates, exact scripts for fragile operations, non-obvious domain knowledge and gotchas, final checks against written criteria, license notices and credits, and safety stops such as a no-progress stop. Keep items need evidence before any change, and a change to authority, approval, privacy or safety wording needs the owner's decision.
   - Delete text that tells the model to do what it already does unprompted.
   - Move exact, checkable requirements into a script, template or test.
   - Rewrite judgment as one line that says when and why.
   Record the decision and reason for every flag, including "keep".
5. **Change one coherent group at a time.** A group is lines that share one pattern and one purpose, small enough to undo alone. Do not mix a defect repair with a removal in the same group. Make each group its own commit, or its own backup set where there is no version control.
6. **Rerun the affected cases.** Rebuild the candidate from the changed source and load that build, not an installed copy. Rerun every case that exercises the changed files, with the same model, reasoning setting, host version, tools and scorer as the baseline.
7. **Decide per group.** Accept the group when every critical case passes and no case is worse than baseline. If a case regresses, revert the whole group, then either leave it or add back one narrow line that targets the behavior the failing case shows. Never restore the old block wholesale, and never weaken a criterion to make a case pass.
8. **Verify the finished candidate** with [verification](verification.md), including a final check against the written criteria.

## Before and after evidence

Each group gets one cut log row before it is committed:

```text
group: G2 boosters, playbooks/report.md
before: rev a1b2c3d  sha256 9f4e...  line 14: "CRITICAL: You MUST ALWAYS double-check every figure."
after:  rev e5f6a7b  sha256 2c8d...  line 14: "Check each figure against its source table before you report it."
pattern: booster plus verification ritual (ladder: rewrite as when and why)
cases rerun: report-03, report-07 (same model, reasoning setting, host version, tools, scorer)
result: report-03 pass -> pass; report-07 pass -> pass; no case worse
decision: accepted
undo: revert e5f6a7b, then rerun report-03 and report-07
```

Size savings are a claim like any other: report them only when measured as the subtraction protocol says. A shorter file is not evidence by itself.

## Undo

Undo is one step: revert the group's commit, or restore its backup set, then rerun the affected cases and confirm the baseline results return. Undo in reverse order of application. Keep every cut log row, including reverted groups and their failing evidence.

## Review limits

Before the first review round, set a review limit for this task from its risk and record it. Use one reviewer over a few rounds, with checks the change cannot edit, cheapest checks first. Judge each finding on its merits: keep reasoning that holds, investigate when unsure, and fix a real mistake. When the limit is reached with findings still open, hand them to the user with the evidence; reaching the limit never marks the work done.

## When a blocker hits part of the work

Do not stall or fake completion. When an approach hits an obstacle, change approach within the approved scope and continue. Ask the user before substituting a different result for the one requested. When a blocker affects only part of the work, finish the groups it does not touch, leave the blocked group unapplied rather than half-applied, and report what was done, what was not, why, and what would unblock it.

If a pass makes no progress toward the target state, stop under the run's existing no-progress stop. This method does not loosen that stop.

## Output

The scoped file list and baseline record, the scan with a decision for every flag, the cut log with before and after evidence for every group, the accepted, reverted and narrowed groups, anything blocked or left for the owner's decision, and the verification verdict. Close with one line on what worked and one line on what to change next time.
