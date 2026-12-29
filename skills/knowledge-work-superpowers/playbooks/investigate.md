# Investigate: plan, retrieve, verify

## Plan evidence

When asked what evidence is needed, deliver a plan the person can act on. Write one row per open question. Order the rows so that the cheapest and most decisive checks come first. End with the single first check. If the person has ended questioning, this overrides the frame's rule on asking. Deliver the plan at once. No part of it may ask for confirmation, correction, further input or a choice, or make an offer. Keep unknown facts unknown and give them no assumed value. Where a row's order or bound depends on one, state a labeled provisional planning assumption about the plan only. Rows are research questions for the investigation, not questions to the person. Take no action on the plan. For a check of an explicit condition, name the exact prescribed record, with its form and issuing authority where supplied. Never invent or substitute a record.

Synthetic example, based on the shift-note case in [analyze.md](analyze.md):

| Question | Best source | Access | Changes the decision if |
|---|---|---|---|
| Is the target "at least" or "more than" 85%? | Target document | Supplied | The answer is "more than", which makes the pending stop decisive |
| How many unique stops are there? | Exports A and B, matched on stop ID and date | Supplied | Status disagrees between exports for a shared stop |
| Does the correction cover stops logged before 14:00? | Depot correction record | Unavailable | Either a yes or a no settles stop S072 |

First check: the target wording, because it may make S072 irrelevant to the decision.

## Retrieve

- **Default scope.** Work only from supplied material. Search only when asked. For public research, choose relevant public sources within the scope of the question; the person does not have to name each one. Use internal or private sources only when the person approved them. Record the bound you used, for example "searched the policy site and the March to June board minutes".
- **Reading.** Read the part that bears on the claim, and record how much you read.
- **Contrary evidence.** Search for the opposite of the expected answer. Check for:
  - the newest version
  - any correction or retraction
  - a source with a different population or definition
  - the strongest critic
- **Stopping.** Stop when another source would not change the answer, or when you reach the bound.

## Record each source

| Field | Meaning | Synthetic example |
|---|---|---|
| Location | The exact place | Correction notice, paragraph 2 |
| Extent read | Full, named sections, or search hits only | Full, one page |
| Applicability | Whether the population, period and definitions match | Zone Z, this shift |
| Authority | Who made it, and whether it is primary or secondary | Depot supervisor; primary record of the correction |
| Disclosure | Who may see the content in this output | Shareable in the shift note |
| Effective date | When the content applies | From 14:00, depot local time |
| Copied date | When this copy was made or retrieved | Forwarded at 16:10 |
| Relationship | Any known link to other sources | None stated |
| Access | read, denied, unavailable, missing or unreviewed | Read |

Keep the effective date and the copied date apart. An old copy of a current policy and a current copy of an old policy are different evidence.

## Verify a claim

1. Write the claim exactly and note where it appears. If its wording is private or restricted for this output, describe the claim without the protected detail.
2. Open the cited source at the cited place. If nothing is cited, look for the primary record directly.
3. Check applicability. The source must cover the same population, period, definition and unit.
4. Label the status and answer with the locator.

If the source cites another source for the point, follow the chain with [trace.md](trace.md).

## Access gaps

| Status | Meaning | How to report it |
|---|---|---|
| Denied | You asked and were refused | Name who refused only if that is safe to share |
| Unavailable | The source exists but was not provided or could not be reached | Say it was not available |
| Missing | No such record appears in the material searched | Say what you looked for and where. This does not show that no such document exists, or that the event did or did not occur |

Synthetic example: "The call recording was not provided, so whether the customer agreed on the call is unknown. The ticket notes, which I read in full, do not mention agreement." Neither statement is disproof.

Done when every material assertion has a source row or a status label, and the search for contrary evidence is reported.
