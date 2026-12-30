# Calibration: judge against human

Use this to measure how often a model judge and a human reviewer disagree on the same work. It reads verdicts and builds counts. It changes no verdict, record or rubric.

## Bring

The judge verdicts and the human verdicts. Each one needs an artifact hash, a criterion ID, a rubric version, a reviewer identity and a time. A judge verdict missing any of these cannot pair, so exclude it with that reason. A judge verdict whose human label is missing or unreadable is unpaired. It never counts as a pass or a fail.

## Steps

1. **Form eligible pairs.** A judge verdict and a human verdict pair only when the artifact hash, the criterion ID and the rubric version are identical and both verdicts fall at or before the as-of time. A hash that changed between the two verdicts breaks the pair. Check each reviewer's identity against the real record. A human whose identity cannot be checked, who wrote the artifact, or who only relayed the judge's verdict does not count.
2. **Settle multiple reviewers.** Humans who agree make one verdict. Humans who disagree make a conflicted item. Leave it out of the table and count it separately. Treat two disagreeing judge verdicts the same way.
3. **Fill the table.** a is both pass. b is judge pass and human fail. c is judge fail and human pass. d is both fail. n = a + b + c + d.
4. **Compute.** Agreement is (a+d)/n. Judge false acceptance is b/(b+d), the share of human failures that the judge passed. Judge false rejection is c/(a+c). Chance-corrected agreement is κ = (po - pe)/(1 - pe), where po = (a+d)/n and pe = ((a+b)(a+c) + (c+d)(b+d))/n². Write each result as a fraction of counts. Write "none" when its denominator is 0. That covers every ratio when n = 0, false acceptance when b + d = 0, false rejection when a + c = 0, and κ when pe = 1.
5. **Read small counts plainly.** Each ratio describes these pairs only. A small denominator says little about the judge's rate on other work, and zero observed errors is not evidence of a low rate. If someone asks for a range, give a 95% Wilson interval for that one ratio, using the formula in `playbooks/portfolio.md`.
6. **State coverage.** Coverage is n divided by all judge verdicts on that criterion and rubric. Humans may have reviewed a chosen subset. Draw no conclusion about unpaired items or about items whose human verdict is unavailable.
7. **List exclusions** with their counts and reasons.

Under `playbooks/proof.md`, the judge verdict remains a model assessment and the human verdict remains a direct observation. This table grades the judge. It never upgrades a verdict.

## Example

Criterion `cites-source`, rubric r3, has 60 judge verdicts, and 34 of them have a human review. Seven of those are excluded:
- three artifacts were revised between verdicts
- two were reviewed under rubric r2
- two have disagreeing humans

The eligible count is n = 27, with a 18, b 4, c 1 and d 4.

Agreement is 22/27. False acceptance is 4/8 and false rejection is 1/19. With po = 22/27 and pe = 458/729, κ is 136/271, about 0.50. Coverage is 27/60, and 26 verdicts are unpaired.

The judge passed 4 of the 8 items that the humans failed. Hold any acceptance that rests on this judge alone for this criterion, and open `playbooks/repair-case.md`.

Had b been 0 and d 8, report "0 of 8 human failures passed by the judge" for these 27 pairs and nothing more. A 95% Wilson interval for 0/8 still reaches about 0.32.

If there are no eligible pairs, report that no calibration exists. If there are no human failures, report false acceptance as none and say it was not measured.

## Done when

Every judge verdict is in the table, excluded with a reason or counted as unpaired, and the three counts add up to the supplied total. In the example, 27 + 7 + 26 = 60.
