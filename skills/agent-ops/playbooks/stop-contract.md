# Write a stop contract

Use this before work starts, when it needs a finite end that someone other than the doer can observe. If you cannot fill a step below, hold the run instead of starting it.

## Case

A tenants' association translates its 36-page handbook into Portuguese. Lucia owns the run. A worker drafts, and Rui, a bilingual tenant who drafts nothing, reviews.

## Steps

1. **Finished state.** Write it as things a person can see. "A good translation" cannot be observed. "`out/handbook-pt.pdf` has 36 pages in source order and Rui signs off 6 pages he picks himself" can.
2. **Mandatory outputs.** Give each one a node with a concrete `accept` and a deliverable whose hash is recorded once accepted. Here that is the PDF and a glossary of 20 housing terms. A missing mandatory output means not done, however good the rest is.
3. **Evidence and independence.** Name who supplies each piece and its grade from `playbooks/proof.md`. The worker's self-check is at most E1. Rui's reading is E2. A grade never fills in for a missing output.
4. **Budget with review inside it.** $15 of model spend, 4 hours of Rui's time and 3 rounds. Reserve Rui's hours first. If drafting can use up the whole budget, the work has no way to finish.
5. **Every other end.** Write what happens when money or review hours run out, when round 3 ends with issues open, when a round closes no open issue, on cancellation, and on an `unknown` external effect such as a print order. Each ends in a report of what exists and what is missing.
6. **Approval.** Lucia approves this exact contract. The approval holds for every round while the contract is unchanged. Changing an `accept` term is a revision with a new generation.

## Outcomes

Round 1 ends with the worker's summary "all 36 pages translated". Lucia counts the pages in the file and finds 35, with page 31 missing. The file wins over the summary, so the round is not done. Rui also marks the word chosen for "deposit" as wrong in three places. Two issues are open.

Round 2 adds page 31 and fixes the term. Rui signs his 6 pages and the glossary, and Lucia records both hashes. The run is done with one round unused.

## Finish

Before starting, confirm the finished state is observable, every output is listed, each evidence source has a named person or check, the budget includes review, and every end other than success has an action. Afterwards, the report states which end was reached and the evidence for it.
