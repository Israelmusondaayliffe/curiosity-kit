# Independent proof

Use this when one finished product must be qualified before anyone relies on it and at least one claim about it is disputed. This is a standalone investigation. You check the product as it exists. If the person explicitly asks for fixed criteria, a baseline and candidate cycles, use `playbooks/frozen-trial.md` instead. Grade meanings live in `playbooks/proof.md`.

## Case

A sailing club's worker produced `tides-2027.pdf` and says every high-water time matches the harbour authority table. The race officer says late March looks an hour off.

## Steps

1. Pin the product. Record its path and hash with `shasum -a 256 tides-2027.pdf`. Every result below applies to that hash only.
2. Write the proof matrix before checking anything. Use one row per claim.

| Claim | Grade needed | Verifier resource | Known-good control | Broken control |
|---|---|---|---|---|
| High water matches the authority | E3 | Authority's published table, compared by a person or script that did not make the PDF | 14 June, already confirmed by the harbourmaster | A copy with every March time shifted one hour |
| Clock change handled | E2 | Race officer reading the authority table directly | 1 March | A copy with the 30 March row moved an hour |

3. Choose a verifier who shares no draft, notes or prompt with the maker. A maker rereading its own output is a self check, not independent proof.
4. Run both controls first. Keep the broken copies outside the deliverable path. If the verifier passes a broken copy or fails the known-good date, it cannot judge this product. Replace the verifier and start again.
5. Check the product row by row. The authority table wins over any annotation in the PDF or the worker's notes.
6. Settle the disputed claim from that evidence alone.

## Outcomes

- Positive: both controls behave, every row matches, and each matrix row records the grade, verifier and hash.
- Negative: rows after 29 March are one hour early. Record the failing dates, keep the PDF unchanged and hold the claim. A corrected PDF is new work with a new hash and a fresh check.

A run record snapshot with no mechanical finding only shows the recorded hash still matches. It never proves a claim. This playbook does not start a formal adversarial campaign. That belongs to Gauntlet when the person asks for it by name.

## Finish

Done when every row has its required grade from a named independent verifier, both controls behaved as expected, and each disputed claim is accepted or held with its evidence.
