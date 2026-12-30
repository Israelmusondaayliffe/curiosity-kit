# Pilot a practice

Use this when the operator wants to try a proposed practice before deciding whether to keep it. A pilot is a bounded experiment that one named owner approves for one scope. Its result is evidence for [revisit.md](revisit.md). It is never a decision on its own. A pilot built from one incident or a few examples tests a guess and stays provisional.

Return the card and baseline in the reply. Store them only where the owner asks.

## 1. Remove before adding

Check whether deleting or narrowing an existing step, instruction or tool call would end the friction. If it would, pilot that removal instead of a new practice.

Done when the card names the work it removes, or says why nothing can be removed.

## 2. Write the practice card

- **Actor:** who performs it: a person, an automation or a delegated agent.
- **Trigger:** the observable event that starts it.
- **Behavior:** what the actor does, in one or two sentences.
- **Exception:** when it must not fire.
- **Outcome:** the measured result it should change.
- **Evidence:** the source that will count the outcome. It must be something other than the actor's or the owner's own report.
- **Approval:** the owner who said yes, the scope and the date.
- **Expiry:** an end date and a run limit. Whichever comes first ends the pilot.

Done when someone who did not write the card can tell from it alone when the practice applies.

## 3. Freeze the baseline

Before the first pilot run, record from the evidence source:

- the window, the unit (request, run, ticket) and how many units it holds
- the outcome count as a fraction of those units, such as 10/40
- the cost per unit, in the measure the pilot will also use

The pilot uses the same unit and counting rule. Every pilot unit stays in the denominator, including adverse results, incomplete runs and runs where the actor skipped the practice. If no observed baseline exists, the pilot cannot show improvement. Say so and offer to collect a baseline window first.

Done when another person could recompute the baseline fraction and cost from the source.

## 4. Set the cases

- **Positive case:** a unit where the practice should fire and help.
- **Near-miss:** a similar unit where the exception applies.
- **Defective-version control:** a deliberately broken form of the behavior that the evidence must flag.
- **Unaffected good case:** a unit already handled well, which must stay unchanged.

Take the practice "before closing a refund ticket, the agent quotes the amount from the payment record". The positive case is a refund ticket. The near-miss is a ticket closed with no refund. The defective version quotes the amount from the customer's message, and a ticket where the customer names the wrong amount catches it. The unaffected good case is a refund ticket that already matched.

Done when the evidence would flag the defective version. If it cannot, fix the measurement before the pilot starts.

## 5. Set guards and stops

- **Quality guard:** the outcome level at which the pilot stops, and when it is read: per unit, at a named checkpoint, or only at the end of the window.
- **Cost guard:** the most added cost per unit the owner accepts, with the same statement of when it is read.
- **Reading guards:** a guard read per unit or at a checkpoint stops the pilot at the first reading that shows a breach. A threshold read only at the end of the window decides the revisit, not the run.
- **Hard stops:** events that end the pilot at once, the moment they are seen, such as one harmful result reaching a customer. A breached hard stop defeats any apparent improvement.
- **Rollback owner:** the person who withdraws the practice, and the restoration check they will run: what must be absent afterwards and what must still be present. Rollback covers only the practice's own lines or steps. If a later unrelated edit touches them, the rollback owner stops and asks the owner how to reconcile instead of overwriting.

Done when every guard is a number or an observable event, with when it is read.

## 6. Approve, apply and run

The owner approves this card for this scope only. Approval is not application. Record the practice as applied only when the owner shows it in place. Any change to the card or to the evidence it rests on returns it to proposed and needs fresh approval. That includes a repair to a failing step. Whether a repair fixed the fault stays unknown until a separate observation shows it.

Count every unit while the pilot runs. Counts collected as the card plans are observations for the revisit. They neither renew approval nor permit running past a stop. After a hard stop, or a guard breach at its reading, the practice runs on no further unit and the rollback owner withdraws it. A partial batch counts as incomplete, never as a finished pilot. The pilot never extends itself.

Done when the end date or run limit is reached, or a stop has fired, and the record goes to [revisit.md](revisit.md).
