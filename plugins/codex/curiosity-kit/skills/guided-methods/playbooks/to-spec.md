# To spec

Use this to turn a conversation that already happened into a testable spec, without taking the person through it again.

The conversation is the source. This playbook synthesizes what it holds. A fresh strategic decision that the conversation never made stays open in the spec. The person makes it, with Strategy Room if it is installed.

## Three separate jobs

The spec, the ticket split and publishing are separate jobs. This playbook produces the spec in the reply. Splitting it into tickets is [to-tickets](to-tickets.md), run only when the person asks. Publishing is a write that needs the person to name the action and the destination.

## Steps

1. **Read the whole conversation.** Note each decision, uncertainty, scope item and exclusion with the turn it came from. When only part of the conversation is visible, say which turns were read and mark the spec partial. Done when every noted item has a source turn.
2. **Keep the source's words.** Quote decisions as stated. A later turn that reverses an earlier one wins, and the spec notes the reversal. Two turns that conflict with no clear later word become one open item that names both.
3. **Write the spec** with these sections:
   - **Goal:** one or two sentences.
   - **In scope** and **out of scope:** deliberate exclusions stay listed so nobody adds them back by accident.
   - **Decisions:** each with its source turn.
   - **Behaviour:** each requirement as a testable statement with an input and an expected result.
   - **Open:** every uncertainty, with what it blocks.

   Fill gaps from the conversation alone. Done when every behaviour line could fail a test and every open item names what it blocks.
4. **Deliver despite gaps.** Work from the conversation without asking new questions. If a gap stops one section from being written, name the gap in one line and deliver the rest.

## Issue paths

The spec stays in the reply until the person names a destination.

- **Local:** a file or folder the person names. Read it first. If it already holds this spec or a related item, show the differences and propose an update.
- **Remote:** an external tracker. Read the items the person points to and any whose titles match. Show the exact text to submit, submit only what they approve and read it back from the tracker. A mismatch or a missing item is reported as not published.

An existing item is updated only when the person says to update it. Otherwise a new item is proposed beside it, with the overlap named.

## Ambiguous submission

A request such as "put it up" or "file this" with no destination, or with no word on whether the spec or tickets go, publishes nothing. Return the draft and name the possible readings in one line. When a submission's outcome is unknown, for example after a timeout, check the destination before submitting again.

## Example

A conversation about a recipe app's shopping list holds these turns:

- Turn 3: "Duplicate ingredients should merge."
- Turn 5: "Only when the units match. No unit conversion this round."
- Turn 8: "Not sure what to do with 'a pinch'."

The spec reads:

```text
Goal: the shopping list shows each ingredient once when units match.
In scope: merging same-unit duplicates (turns 3 and 5)
Out of scope: unit conversion (turn 5)
Behaviour:
  Given 200 g flour and 300 g flour, the list shows 500 g flour.
  Given 200 g flour and 1 cup flour, the list shows both lines.
Open: how "a pinch" merges (turn 8). Blocks the rule for unmeasured amounts.
```

A plausible wrong spec merges grams and cups into one line. The second behaviour line catches it, and the out of scope entry explains why.

## Check

- Every decision and exclusion cites a turn.
- Every behaviour line names an input and an expected result.
- Every uncertainty in the conversation appears under Open.
- Nothing is called published without a matching readback.
