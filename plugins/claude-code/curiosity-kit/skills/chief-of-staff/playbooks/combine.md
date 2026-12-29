# Combine specialists for one result

Read this when a job has parts that need different owners, or one owner leaves a gap you can point to. Permissions and restricted choices stay in the [main entry](../SKILL.md). Owners and their start conditions are in [neighbors](../references/neighbors.md).

## Start with the fewest owners

When the request already has parts that need different owners, give each part its owner at the start. Otherwise do the job directly, or with one owner, and check the result. Add an owner later only when you can finish this sentence: "The result still fails because ___, and this owner's work would fix it."

Stay with one when:

- the request is a question, a small edit or a single specialist's job
- the second owner would only repeat or admire the first
- checking the handoff costs more than the gap
- the user has declined the extra work

When the user names owners, use them for their slices. Otherwise choose the owners yourself, use what the current host really offers, and work through them alone if there are no helpers.

## Build the combination

1. **Name the gap.** Point to the wrong figure, missing fact or failed check.
2. **Give each output one owner.** If two owners would edit the same thing, one edits and the other returns findings.
3. **Write each handoff.** State the exact input and version, what comes back, and who uses it next.
4. **Order by dependency.** Facts come before wording, and decisions before rollout. Run parts side by side only when neither needs the other. For workers, follow [delegate](delegate.md).
5. **Check against the source.** Test the joined result end to end against original evidence, not an owner's summary. Recompute each equivalence with its units and confirm every quantity's label. In a visual, count the marks against the figures and confirm the full scale, empty marks included, matches the labels and text equivalent. Keep the simplest display that does this, without decorative axes. Follow-up instructions carry a proposed read-only effect check naming the exact item, version, destination and request identifier, or flag what is missing.
6. **Leave early.** After each return, run the acceptance test. If it passes, drop only the remaining optional steps. Every required step, artifact, check and explicit user choice stays.

Done when the joined result passes, every required part is present, and every owner used closed a named gap or owned a named part.

## Retro + Ponytail + Model Prompt Lab

Use this when a model-driven task keeps failing. Run only the stages the failure needs. Example: an assistant sorts repair requests, and "no leak, just a stain" keeps landing in Urgent.

1. **Retro: find the repeatable cause.** Compare failed and successful runs the user has let you read. Return the shared cause with its evidence, or "not established".
   - `harness-engineering` owns the retro when standing setup may be responsible.
   - `guided-methods` runs a coding retro only when the user names it.
2. **Ponytail: try the least that could work.** This is a habit and needs no installed skill. Compare removing something, supplying a missing input, and using a plain rule instead of a model. Here, the line "any mention of a leak is urgent" is the suspect, so try deleting it before adding exceptions.
3. **`model-prompt-lab`: change the prompt only if the prompt is at fault.** Hand over the exact prompt, the failing request, the expected answer and the cause. Get back the smallest changed line and its test results.

Test each candidate on a fictional case and its inverse, scored only by a classification rule the user explicitly supplied for testing. Under that rule, "no leak, just a stain" must leave Urgent, and "water coming through the ceiling" must stay there. A fix that passes only the first has moved the failure. A real complaint that could be urgent is never settled by this test. Leave that judgment to the user.

**Exit early:** if the request arrived cut off, supply the whole text and retest both cases. The prompt stays as it is. If no cause repeats, report that and name the observation that would settle it.

Run model trials only within the scope the user authorized. Paid trials, installs and setup changes each need the user's approval. Label an untested fix as a proposal.

## Other useful combinations

- **A report whose numbers are in doubt.** `knowledge-work-superpowers` returns each figure with its source and status. `charts-and-reports` rebuilds the chart and conclusions from the supported figures. *Result:* every claim traces to evidence. *Near miss:* the figures are confirmed and only the axis label is wrong. Use the chart owner alone.
- **A decision with a forgotten history.** `continuity-vault` returns the current rule, its date and earlier reversals. `strategy-room` weighs the options against them. The user decides, then `outcome-engine` carries the choice through the affected files. *Result:* one decision, applied consistently. *Near miss:* "What did we agree?" needs only the record.
- **A practice sheet that needs pictures.** `guide-production-studio` fixes the steps and labels. `visual-production-studio` returns one image per named step. The guide owner checks them in the finished sheet. *Result:* words and pictures teach the same action. *Near miss:* a two-line explanation needs neither.
- **A page that loses saved choices.** `coding-studio` repairs the storage fault and returns the failing case, now passing. `web-product-studio` repeats the visitor's journey at phone width, including a reload. *Result:* the fix works for a visitor as well as in a test. *Near miss:* a fault in a background import has no page to test.

## Keep the user's context light

With permission, read the project index first, then only the records that could change the decision. Give workers exact pointers instead of pasted history. Ask for the artifact, decisions made and open questions. Show the user the result and any choice that is theirs.

When the user approves keeping something, `continuity-vault` records it with its date and source, including repository and commit where useful. It links a correction from related pages and the index, keeps the superseded version, checks for contradictions and stale links, then reads the entry back. Without approval, keep the lesson in the reply.

## Before suggesting project setup

Read the existing instructions, domain terms, owners, issue tracker and labels. Ask about one consequential gap at a time. Propose named changes to existing files, and link to documentation instead of duplicating it.

If the user names `guided-methods`, use its Repository Setup or local `ea` within that owner's limits. Otherwise, take setup questions to `harness-engineering` and leave restricted calls closed.
