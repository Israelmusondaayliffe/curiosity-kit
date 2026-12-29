# Wayfinder

Use this to steer a large plan through a durable map and linked decision tickets, so the plan survives interruptions and every open choice has one home.

The person owns every strategic judgement in the plan: what to aim for, what to trade away and which option wins. Strategy Room can help them make those calls when it is installed. Without it, the person decides directly. This playbook records each call and keeps the map honest. It never makes the call itself.

## Two kinds of unknown

- A **question** is precise but unanswered. Its options can be listed, and its answer would unblock named work. It becomes a decision ticket.
- **Fog** is future scope that nobody can yet describe well enough to ask about. It stays on the map as unresolved territory, with a trigger that says when to look again. It becomes a ticket only after it sharpens into a question.

Test: can the item be written as one sentence with at least two concrete options? If yes, it is a question. If not, it is fog.

## Steps

1. **Draft the map** in the reply with five sections: destination, out of scope, decisions, unresolved territory and tickets. Take each entry from what the person said or supplied, and mark anything inferred as an assumption. Ask one question at a time, and only when the answer would change the map. Done when every section has an entry or the word "none".
2. **Sort the unknowns.** Apply the test to every open item. Done when each item is a question or fog, and each fog item has a trigger.
3. **Write tickets** of three types:
   - **Decision:** one question, its options, who decides and what it blocks.
   - **Probe:** a bounded investigation that gathers evidence for a decision. It names a time limit and the decision it feeds.
   - **Build:** work that starts once its blocking decisions are resolved.

   Give each ticket an ID and list what blocks it and what it blocks. Done when no build ticket depends on fog and no dependency points to a missing ID.
4. **Choose where it lives.** The default is a safe draft in the reply. A local tracker is a file or folder the person names. An external tracker is a system outside this session. Writing to either needs the person to name the action and the destination here. For an external tracker, show the exact ticket text first, write only what they approve and read each item back. An item that does not read back correctly stays a draft. Done when every ticket is labelled draft, written and read back, or written but unverified.
5. **Resolve.** When the person decides, record their answer in their words on the decision ticket and in the map's decisions section, then unblock its dependents. New scope revealed by the answer goes in as a question or as fog. Done when no resolved decision still blocks anything.

## Reconciling after an interruption

Read the map and every ticket at its current home before changing anything. The tracker holds ticket status and the map holds structure. List each mismatch, such as a ticket closed in the tracker but open on the map, a mapped ticket the tracker lacks, or a dependency that no longer matches. Propose a fix for each and apply only the fixes the person approves. When a write's outcome is unknown, check the tracker before writing again. When the tracker cannot be read, keep the map in the reply and mark every status unverified.

## Example

A school wants parents to sign trip permission online by spring term.

```text
Destination: parents sign trip permission online by spring term
Out of scope: trip payments, staff timesheets
Decisions: none yet
Unresolved territory: after-school clubs might want the same form.
  Revisit when a club leader asks.
Tickets:
  D1 Decision: typed name or drawn signature? Decides: head teacher. Blocks B1
  P1 Probe: does the school's policy accept typed names? 2 days. Feeds D1
  B1 Build: signature step on the form. Blocked by D1
```

The head teacher answers "typed name is fine". D1 records those words, the decisions section gains them and B1 is unblocked. The clubs item stays fog, because nobody can yet say what a club form would need.

## Check

- Every decision ticket lists at least two options and names who decides.
- No build ticket is blocked by fog.
- Every ticket called written has a matching readback.
- After reconciliation, the map and the tracker agree on every ticket, or each difference is listed.
