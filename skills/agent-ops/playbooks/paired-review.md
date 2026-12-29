# Paired review

Use this to compare two attempts at the same work and say what the difference actually shows. Pair only matched work: the same input, the same acceptance terms and the same grader. Grade meanings live in `playbooks/proof.md`.

## Case

A plumbing supplier has two versions of an invoice-matching rule. Both ran on the same 40 supplier invoices from November.

## Steps

1. List the units. One pair is one invoice handled by version A and by version B. The denominator is every invoice in the set, here 40.
2. Confirm each pair is matched. Compare the invoice content IDs, acceptance terms and grader directly. A matching file name proves nothing. An invoice reissued between the two runs makes that pair noncomparable.
3. Grade each attempt against the acceptance terms, blind to the version where you can.
4. Put each pair in exactly one class:
   - beneficial: B passes and A fails
   - harmful: B fails and A passes
   - neutral: both pass or both fail
   - unresolved: an outcome is missing, unreadable or disputed
   - noncomparable: input, terms or grader differ
5. Count. Effective count is the denominator minus noncomparable pairs. Resolved count is the effective count minus unresolved pairs.
6. Decide. B is better only when beneficial exceeds harmful plus unresolved. A is better only when harmful exceeds beneficial plus unresolved. Otherwise there is no defensible ranking.

## Outcomes

- Positive: noncomparable 2, unresolved 1, beneficial 8, harmful 2, neutral 27. Effective 38, resolved 37. Since 8 exceeds 3, B is better on these November invoices. Say nothing about other months.
- Negative: noncomparable 1, unresolved 4, beneficial 5, harmful 2, neutral 28. Effective 39, resolved 35. Since 5 does not exceed 6, report no defensible ranking with every count. "B wins 5 to 2" looks right and is wrong because it drops the 4 unresolved pairs.

Never move a pair between classes to tidy the numbers. When an automated grader and a human reviewer disagree on a pair, keep it unresolved and record both judgements by invoice position, never by supplier detail.

## Finish

Done when every invoice in the denominator sits in one class, the five class counts sum to the denominator, the effective and resolved counts follow from them, and the conclusion follows the decision rule.
