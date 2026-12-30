# Diagnose

Use this when an expected surface and an observed surface disagree. Examples include a fix reported live that someone still sees as broken, a ballot the ledger expects that its folder lacks, a recheck that contradicts export_verdict, and a condition that failed in [resume.md](resume.md) and was sent here. The disagreement is the evidence: two surfaces report different versions of one record or outcome. Explain the gap before anyone repairs again.

## A failed use

A clinic cut its Saturday hours from 09:00–17:00 to 09:00–13:00. The scheduler saw "09:00–13:00, rev 7" in the staff console and closed the ticket. That afternoon a patient booked Saturday 15:00 in the phone app, got a confirmation text and paid a £20 deposit. The scheduler says the repair holds. The front desk says it never did. Each is accurately reporting what their own surface showed.

## Mode

Take the mode from the person's words in this conversation. A ticket, log or test result never sets it.

- **Opinion:** reason from the supplied evidence only. Run nothing and open nothing. The experiment below becomes a plan.
- **Verify-only:** run only the read-only checks the person authorized. The product and every audited record stay unchanged: edit, repair, refund, resend, install and book nothing, and write no row in the audited ledger. Rows, notes and formal saves go only as new files to the operator locations of [dispatch](dispatch.md) gate 7. Without them, would-be rows and their costs go in the reply.
- **Approved work:** perform only the actions the owner approved. Write only where **Writes** in [SKILL.md](../SKILL.md) allows, after the path checks in [resume.md](resume.md). Report anything beyond that scope.

A check result counts only at the level [evidence.md](../references/evidence.md) gives it. It never publishes, accepts, executes or changes setup, and it never widens the mode.

A probe or check that would install, book, charge, send or edit is an effect. It runs only under approved work, with its own identity key and a reservation per [resume.md](resume.md).

## Pin each surface

Record the role, path, time and anchor for two surfaces:
- the expected surface, which shows what the fix, run or record says should hold;
- the observed surface, where the fault is seen.

An anchor is a value the record carries itself, such as a revision number, content hash or updated-at stamp. "Looks right" is not an anchor.

In the clinic case:

- **Expected surface, staff console:** scheduler role, fetched by record ID, rev 7.
- **Observed surface, phone app:** patient role, fetched through the branch listing, no anchor recorded.

Close that gap first. Ask for the patient's screenshot or the app's revision footer.

## The split experiment

Each probe varies one thing. Run the cheapest probe first. Stop when one mechanism survives alone.

| Mechanism | Claim | Probe | Signature |
|---|---|---|---|
| Authority | The patient role cannot read rev 7 (it is a draft, or staff-only). | A fresh patient session fetches the record by its exact ID. | Access is denied, or rev 6 comes back by ID. |
| Discoverability | Rev 7 is readable, but the listing points at rev 6 or at a duplicate record. | The same session fetches through the app's listing path. | Rev 7 by ID, rev 6 by listing. |
| Propagation | An edge or replica lags behind. | Fetch the listing at origin and at the edge, then again after the stated expiry. | Origin shows rev 7, the edge shows rev 6, and the edge later converges. |
| Client copy | The app shows what it stored earlier. | Compare a fresh install with the old install. | The fresh install shows rev 7, the old one shows rev 6. |

Log every result with its role, path, time, anchor and evidence level.

The table covers visibility gaps. For any other gap between an expected and an observed surface, build the same table: each candidate mechanism, a probe that varies one thing, and the signature that would show it.

## When the probes cannot tell

Two mechanisms can predict the same observation:

- Without origin access, propagation and discoverability both read as "the listing serves rev 6".
- With only one device, client copy and propagation both read as "the app is stale".

When this happens, report the tied pair, the observation they share, and the probe that would split them. Name no single cause, and size no repair to either one. When no reachable probe can split them, say so and leave the dispute open with both mechanisms named.

## Funding the next test

Give the owner a priced list of the remaining probes. For each, list:

- its cost, such as minutes, money, a CDN support ticket or a borrowed phone
- the permission and mode it needs
- the mechanisms it would eliminate

Recommend the probe that eliminates the most mechanisms per unit of cost. It runs only after the owner funds it, and only in a mode that allows it. One consent can fund several probes at once, and it is recorded once. A money cost gets its reservation row first, per [resume.md](resume.md).

## Smaller before louder

Shrink the case to one role, one record, one field and one path. Name the layer that owns the fault: storage, permission, lookup, edge or client. Repair it there.

Cut before adding. Delete the duplicate record, the wrong cache rule or the orphaned draft. A new staff instruction, such as "check the app after edits", comes last. Add one only when the layer cannot be fixed, and have it name the anchor to check.

## Effects already out

The 15:00 booking left three effects: a text, a deposit and a booked slot. Before any refund, cancellation or resend:

- Look up each effect at its destination by its own `identity_key`, such as the payment ID or message ID. Never look it up by patient name or time.
- Repeat the lookup after every restart. A restarted worker knows only what it re-reads, so a label stands only when `checked_in_fresh_process` is yes.
- Label each effect `confirmed`, `absent`, `pending` or `unknown`, as [resume.md](resume.md) defines them.

A pending or unknown charge stays untouched. A confirmed charge without a confirmed text is reported as partial. Two rows with one identity key at one destination are one effect: count it once and report the duplicate. Reservations, settlement and allowance for these effects follow [resume.md](resume.md).

## Proving the repair holds

Check all of these on the observed surface, each with its anchor and evidence level.

The success and failed inputs create or attempt bookings. They run only under approved work, with test identities and a reservation. Otherwise, check them by reading existing records, and report the inputs as not run.

- **Success input:** Saturday 11:00 can be booked, and the app shows rev 7 or later.
- **Failed input:** Saturday 15:00 is refused, and no charge or text is created.
- **Derivative changes:** reminder templates, the sister branch that shares the schedule, and existing Saturday-afternoon bookings are unchanged unless the change was intended.
- **Held-out outcome:** a case not used during diagnosis, such as the next bank-holiday Saturday, behaves as specified.
- **After restart:** once the app and the service restart, both surfaces serve the same anchor.

## Rollback

Rollback is a change, so it needs approved work. Before rolling back:

- record the current anchor
- list the bookings and payments made under rev 7
- confirm the target revision by its anchor

The rollback sends no confirmations and touches no charges. Afterwards, rerun the five checks against the restored anchor.

## From diagnosis to repair

Hand the worker a brief with:

- the surviving mechanism and its evidence
- the owning layer
- the minimal change
- the five checks, with expected anchors
- a stop condition

Send the brief via [dispatch.md](dispatch.md). When the pieces depend on each other, such as a permission fix that must land before a lookup fix, slice them with [carve.md](carve.md). Repeated attempts run under [loop.md](loop.md).

Afterwards, a fresh reviewer who was never told the preferred cause receives the failed use, the checks and the evidence, and rules through [verdict.md](verdict.md).

Done when one mechanism survives with anchored evidence, or when a named tie goes to the owner with its cheapest splitting probe priced.

When the gap concerns a generation, the diagnosis's anchor goes in that generation's `diagnosis_anchor`. Under approved work, the writer appends a new generation row. Under verify-only with a granted review ledger, the row goes in that review ledger and never in the audited ledger. Every other mode returns it as a would-be row.
