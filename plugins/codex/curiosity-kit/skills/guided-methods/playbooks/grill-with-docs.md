# Grill with docs

Question the person about a real plan, and use the terms that emerge to expose where the plan is vague. Fold confirmed terms and qualifying decisions into the working documents they authorized, one change at a time.

Read the [interview policy](../references/interview-policy.md) before the first question. It sets the reply shape, the count, guesses, stops, pauses, the state block and the line between records and suggestions. This playbook adds only what is particular to plans and documents.

## Set up

1. **Get the plan.** The plan is real text that the person supplies or names and that this session can open. Without a plan there is nothing to test against, so ask for it once. If the person wants to be questioned without any document, use the [selector](router.md).
2. **Read before asking.** Read the plan and any glossary or decision records the person supplied. List the facts you found, the open gaps and the plan's key terms. A key term is one that is undefined, used in two ways, or carries the plan's logic. Done when the list exists and each item cites where it appears.
3. **State the default.** In the first reply, say that every change stays a suggestion in the reply until the person names a document and the kind of change allowed there. Permission for the glossary does not cover the plan. Then ask Q1.

## The loop

Follow the reply shape in the policy. In addition, apply these rules:

- **Choose the question from the terms.** Prefer a concrete scenario in which a plan term could mean two things. A plan step that depends on a term nobody has defined is also a good target.
- **Classify each confirmed answer.** It is one of four things:
  - a glossary term
  - a decision that passes the record test in [domain-modeling](domain-modeling.md) step 6
  - a plan change
  - nothing to write
- **Write one change at a time.** When you have authority for that document and that kind of change, write only this change and read it back. Report it as a record in the next reflection. Without authority, add it to the suggestions with its exact text and target.
- **Keep guesses out of documents.** Only confirmed answers become records or suggestions. A suggestion that depends on an assumption carries that label.
- **Correct by adding.** When a correction overturns something already recorded, the fix is a new change. Write it under the same authority and read it back. The reflection names the earlier record that the fix alters. A replaced decision keeps its text and gains a forward link.
- **Stop writing after a failure.** When a write fails or a readback does not match, report the change as not recorded and keep it as a suggestion. Leave that document alone until the person says to try again.

## Finish

End the interview at the point the policy sets. Then deliver these items:

- What the plan now settles and what is still open, with question numbers.
- The records, each with its document, the change and the readback result.
- The suggestions, each with its exact proposed text and target.
- The assumptions, each labeled with the question it came from.
- The state block, when the interview stopped before its natural end.

## Example

A bakery shares a one-page plan for online preorders and an empty `glossary.md`. The person says: "You may add terms to glossary.md. Don't touch the plan." The plan uses "order" for both a phone order and an online preorder. It also says "slots fill up" without saying what happens next.

```text
Agent:
Confirmed in Q3: a Preorder is paid at checkout. R2 added Preorder to glossary.md, and the readback matches.
Q4 When a pickup slot is full, what does the next customer see? My guess: only later slots, because the plan never mentions a waitlist and a waitlist needs someone to follow up.

Person: A waitlist. We already keep one by phone, and someone rings people when there's a cancellation.

Agent:
Corrected Q4: a full slot offers a waitlist, which already runs by phone. R3 added Waitlist Entry to glossary.md, and the readback matches. S2 for the plan, under Pickup slots: "A full slot offers a waitlist. Staff call the next entry when a Preorder is cancelled." Not applied, because the plan is not open to edits.
Q5 Is a phone order a Preorder, or a separate thing? My guess: separate, since phone orders are paid at pickup and Q3 settled that a Preorder is paid at checkout.
```

Later the agent asks Q9, and the person replies with a stop:

```text
Person: Stop, I have to open the shop.

Agent:
Stopped at 9 questions asked, below the minimum of 15.
Settled: a Preorder is paid at checkout (Q3). A full slot offers a waitlist (Q4, corrected). A phone order is separate from a Preorder (Q5).
Records: R2 Preorder, R3 Waitlist Entry and R4 Phone Order in glossary.md. Each readback matches.
Suggestions, not applied: S2, the waitlist line for the plan. S3, a Cancellations section for the plan saying refunds go back to the card. That refund rule is an assumption from Q8 and is unconfirmed.
Open: Q7 slot capacity. The person said "probably twenty, I'd have to check the trays", so the answer is hedged. Q9 Who may cancel a Preorder? My guess: staff only. Unanswered.
The state block follows in this same reply.
```

The reply ends there. It offers no prompt to continue.

## Wrong turn and fallback

At Q7, an agent holding glossary authority might write "Slot capacity: 20" into `glossary.md`. That entry is wrong in two ways. A capacity is not a term, and "probably twenty" is a hedge, not a confirmation. Keep a hedged answer open in the person's own words. Carry any change that depends on it as a suggestion labeled as an assumption. Return to the hedge with one new question only if a later answer depends on it.
