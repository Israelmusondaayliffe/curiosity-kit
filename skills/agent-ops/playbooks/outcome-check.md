# Outcome check

Use this after separate parts have been joined into one deliverable. Proving a single artifact is `playbooks/independent-proof.md`. Here you trace the integrated result back to every promise in the original request, including what the recipient will actually see.

## Case

A primary school asked for a spring newsletter. The original request promised a section for every class, term dates that match the governors' letter, no faces of pupils on the photo opt-out list, and an email whose link opens the final PDF.

## Steps

1. Copy each promise from the original request, not from a later summary. Each becomes one row.
2. Give every row its prerequisites and acceptance evidence.

| Promise | Prerequisites | Acceptance evidence |
|---|---|---|
| Every class has a section | Current class list, with class identifiers | Each section mapped to one class identifier. Every class on the current list has exactly one section, and every section names a class on that list. A missing, repeated, extra or superseded class holds the row even when the counts match. Checked by someone who did not assemble it |
| Term dates match | Latest governors' letter | Date by date comparison with the letter |
| Opt-out pupils not shown | Current opt-out list | Office staff check each photo by number against the list |
| Email link opens the PDF | Final PDF hash, email draft | Test send to an inbox the school controls, link opened, downloaded file hash matches |

3. Confirm each prerequisite is current. If the class list changed after assembly, every row built on it is stale even though the file name is unchanged.
4. Check the delivered copy. Open the file the email link returns, not the working copy, and hash it with `shasum -a 256`.
5. Mark each row accepted, held or unknown. An unverified note such as "photos done" counts for nothing against direct evidence. A helper or snapshot reporting no findings does not discharge any row.

## Outcomes

- Positive: all four rows accepted, each naming its verifier and evidence.
- Negative: the test email links to last week's draft. The assembly is right but parents would see the wrong file. Hold that row and the whole deliverable. After the link is fixed and the row rechecked, the school's existing approval to send this newsletter still covers the send. Ask again only if the recipients or content scope changed.
- Negative: the current class list is A, B and C, and the newsletter has sections A, A and C. The counts match, but B is missing and A repeats. Hold that row and the whole deliverable until each class has exactly one section and the row is rechecked.

Record photo checks by photo number and never by pupil name.

## Finish

Done when every promise in the original request has a row, each row is accepted with evidence or held with its reason, and the checks were made on the copy the recipient receives.
