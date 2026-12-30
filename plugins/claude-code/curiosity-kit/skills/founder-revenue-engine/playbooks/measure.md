# Measure commitments, cash and repeat business

## Commitment facts

Record each buying unit by its purchasing_id: one independent purchasing budget shown by evidence. Branches under one legal ID that each approve and pay from their own budget are separate units, with the shared legal ID in a note. Sites bought for by one central payer are one unit. Count units, not people.

Record these facts side by side for each unit. Several can hold at once. A new fact never overwrites another.

| Fact | Record | Evidence |
|---|---|---|
| praise | words and date. Learning only | quote and source |
| signup | form, list or waitlist entry | timestamped record |
| trial use | active use as the measure sheet defines it | usage record |
| commitment document | every kind shown (letter of intent, written approval, signed agreement) and every term as written. Record the approval date only as the document shows it, apart from undertaking dates such as delivery windows. An undated approval of a dated undertaking has its approval date missing. Signed only when a signature shows. Beside a visible quote, a short classification names only the requested category, buyer count and decisive limits | the document |
| conditions | each condition, its state (open, met or failed) and the date the state changed | the document and the record that changed the state |
| obligations | who owes what, how much and by when, such as "pay 60,000 KES by 2027-02-01" or "export three months of records" | the clause or message that states it |
| commercial units | sites, seats or periods bought | the document or invoice |
| signer authority | verified, unverified or lacks authority, with its evidence | see Signer authority |
| cash | the lines in Cash | processor and bank lines |
| reversal | refund, chargeback, cancellation or non-renewal notice, dated, beside the fact it reverses | the dated record |
| delivery | what has been delivered against each obligation, as of a date | delivery record |
| retention | still paying or using at a stated checkpoint | payment or usage on that date |

A signed agreement needs no payment. A payment shows no agreement, no met condition and no authority. Record each missing fact as missing.

### Signer authority

Authority is verified by read evidence that this person may commit this unit to these terms at this amount. Accepted evidence: the buyer's own confirmation, a written delegation or a contract record. Founder-supplied documents and discovery notes count once read. A find record is one possible source, never a requirement. A job title, an ownership share or owner listing, a domain, a registry or legal ID, a tender contact for questions, a director listing, or a commercial signal such as a payment, tender or purchase order alone leaves authority unverified.

- **verified:** evidence as above. Commercial decisions may count the commitment as verified.
- **unverified:** no evidence either way. The document keeps its written terms, conditional or unconditional, and carries the open test "signer authority".
- **lacks authority:** evidence shows the signing falls outside a documented limit, such as a delegation limit below the amount. Record "exceeds documented limit" and leave the commitment out of verified outcomes until authority is confirmed. This is a fact about the signer, never a condition of the agreement.

## Cash

Tie each money movement to a purchasing_id and to its agreement or invoice reference when one exists. Money not yet tied sits on its own unmatched line and counts for no unit until tied. Keep each currency on its own line unless the measure sheet names a conversion source.

For each unit, as of cutoff, from the evidence read:

- **gross received:** buyer payments at face amount, before fees.
- **reversed:** amounts returned to the buyer by refund or chargeback, from any account.
- **fees:** processor fees kept, including fees not returned on a reversal, as shown on processor lines. A fee not shown is `unknown`, never estimated, and leaves cash held `unknown`.
- **cash held:** gross received minus reversed minus fees, across bank and processor balance.
- **retained:** gross received minus reversed. Each retained amount carries one refund state: `refundable until <date>`, `nonrefundable from outset` (written terms say so), `refund right expired on <date>` or `terms unknown`.
- **refundable exposure:** retained amounts still refundable at cutoff.
- **qualifying amount:** the retained amount the measure sheet's qualifying rule counts. `terms unknown` follows the sheet's missing-data rule.

Check each unit's cash lines against the processor and bank lines tied to that unit. Report a mismatch with its amount and hold only the figures built on that line until it matches. Untied statement lines stay on the unmatched line and create no gap for any unit.

Cash, refund state and delivery stay separate facts. Neither a payment nor an expired refund right makes money earned. Quote earned revenue only from the founder's bookkeeping, labeled as read from it.

## Precommit

Before the first offer or pilot starts, write and date the measure sheet. `assets/pilot.md` holds the blank form.

- **Outcome:** the facts that must all hold by cutoff for a unit to count, such as `signed agreement + authority verified + no open condition` or `qualifying amount > 0`.
- **Unit:** what one count is, by default a buying unit by purchasing_id.
- **Denominator:** the fixed set, such as units offered or pilots started, listed by purchasing_id.
- **Operator and threshold:** for example `units with qualifying amount > 0 / units offered >= 2/10`.
- **Qualifying rule:** which refund states count, when the outcome uses cash.
- **Time zone, window start and cutoff:** a named zone and exact times.
- **Data source:** where each fact is read.
- **Missing data:** how a unit with an unknown required fact at cutoff is reported. It stays in the denominator and never counts as meeting the outcome.
- **Accountable role:** who reads the result and records the branch.
- **Follow-up:** dates and what happens on each.
- **Decision branches:** one action for every possible result, including a zero denominator and missing data.

Write the branches before any result exists, from the decision the founder faces, and apply them as written.

Done when every field holds a value and every possible result maps to exactly one branch.

## Versions

The sheet freezes when the first offer goes out or the first pilot starts, whichever comes first. From then on, every field stays fixed for the open window. A change becomes a new dated version with its reason. It applies only to windows that start after it, each with a denominator listed at its start. Report each window under the version live when it started, and let earlier reports stand as written. An event after a window's cutoff is recorded with its date and counts in no later window automatically. It qualifies only where a later window's sheet has a rule that covers it and that window's listed denominator holds the unit.

## Boundary cases (synthetic)

- **Late in the sheet's zone.** Cutoff 2026-12-31 23:59 Africa/Nairobi. A payment shows 2026-12-31 21:30 UTC, which is 2027-01-01 00:30 in Nairobi. It lands after the cutoff, stays out of this window and is recorded as Versions sets out.
- **Frozen threshold.** Ten offers go out on 2027-01-04 under `2/10`. Three weeks later none has paid. The open window stays at 2/10. A 1/10 threshold can only be a new version for a later window with its own listed offers.
- **Supplied agreement, no find run.** The founder pastes an unconditional signed agreement and the owner's written delegation to the operations lead who signed. Authority is verified from those documents. The agreement is signed and unconditional.
- **Unverified signer.** An office manager signs an unconditional pilot agreement. The registry lists the owner as sole director and no delegation is seen. The terms stay unconditional, authority is unverified with the open test "signer authority", and the unit counts only where the outcome accepts unverified authority.
- **Deposit, nothing signed.** A clinic pays 500 USD, refundable until 2027-02-15, signs nothing, and its IT team blocks data access. Record retained 500 refundable, no commitment document, and the open condition "data access". The payment fills none of the missing facts.
- **Signed, conditional, unpaid.** A signer whose authority is verified by the buyer's written confirmation signs for five sites, conditional on security sign-off, and pays nothing. Record a signed agreement, verified authority, five commercial units, one open condition and no cash.
- **Refund from the bank.** A buyer pays 100. The processor keeps 3 and settles 97. The founder refunds 100 from the bank. Gross received 100, reversed 100, fees 3, cash held -3, retained 0, qualifying amount 0. The bank shows +97 and -100, which matches. No gap.
- **Nonrefundable setup, prepaid year.** A buyer pays 2,000 setup, nonrefundable from outset, and 12,000 for twelve months with a 14 day refund right. On day 15, retained is 14,000, refundable exposure is 0, and about half a month is delivered. Nothing is reported as earned. Whether either amount qualifies follows the qualifying rule.
- **Refund after the window.** Paid on day 20 of a 30 day window with a 14 day refund right, refunded on day 32. The window report shows `refundable until day 34` and stands as written. The reversal is recorded with its date as Versions sets out.
- **Terms unknown.** A 40,000 KES transfer reaches the bank. Without a unit reference it sits on the unmatched line. Once tied to a unit with no terms on file, it is retained with `terms unknown` and the unit follows the missing-data rule for any outcome that needs refund state.
- **Trial converts late.** A trial unit pays one day after cutoff. It counts as trial use in this window, and this window's decision stands as of cutoff. The payment is recorded as Versions sets out.
- **Two sites, one payer.** A clinic group pays centrally for two sites. One unit, with two sites noted. Two branches under one company number that each approve and pay from their own budget are two units with separate purchasing_ids and the shared number in a note.

## Report

Per window, under its version: the count of units meeting the outcome over the fixed denominator, the units under the missing-data rule, the cash lines per unit and in total, unmatched money, each mismatched unit line with its amount, the branch the result falls in, and the follow-up due. State the result first, then name the branch exactly as written.

## Repeat business and learning

- **Learning log:** `date | belief before | evidence | belief after`.
- **Repurchase:** a later payment or agreement from the same unit for a new period or scope. Record the purchasing_id and the earlier agreement or payment it follows.
- **Referral:** unit A names unit B. Record A, B and the date. Count it when B meets an outcome, under that outcome. Check B against exclusions and opt-outs before any contact. An opted-out contact is recorded as suppressed and never contacted, while research evidence about B within scope stays. Contacting B is an external action that needs the founder's yes.

Done when every count traces to a record, every reversal sits beside the fact it reversed, and each unit's cash lines match their tied processor and bank lines or show the mismatch.
