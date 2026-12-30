# Trace: citation paths, shared roots and loops

## Method

1. **Name the claim.** Write the claim's exact words and give it a short alias, such as M. If the wording is private or restricted for this output, describe the claim without the protected detail.
2. **Draw the arrows.** Open each source the claim cites for this point. Note what that source cites for the same point, not its whole reference list. Write each link as an arrow from the citing source to the cited one, for example M -> B.
3. **Follow every path to its end.** A path ends at one of these:
   - **a primary:** a source that contains the observation itself and that you read. Examples are a dataset, a log, a measurement or a firsthand record.
   - **a rootless end:** a source that cites nothing for the point and holds no observation.
   - **an access gap:** the next source is denied, unavailable or missing.
   - **a repeat:** a node already on the same path, which makes a loop.
4. **Classify what you drew.**
   - **Shared root:** several paths end at the same primary. It counts once.
   - **Independent support:** paths end at different primaries that are separate observations.
   - **Loop:** following the arrows returns to a node already on the path. Write the closed path in arrow direction, repeating the start node at the end.
   - **Tail:** the path that leads into a loop from outside. Tail nodes point into the loop but are not part of it.
   - **Branch-specific support:** a primary that only one of the claim's citations reaches.
5. **Count independent observations.** Do not count citations, arrows, paths, or how many outlets or accounts repeat one figure. Two write-ups of one study count once.
6. **Check that each primary applies.** It must cover the same population, period, definition and unit, and it must actually state the figure. When dates or order are supplied, show in the delivered path when the evidence was collected relative to when each account was published or republished, and which came later, even if only the order is known. Keep this apart from the observation period. Never assume a date or order that was not supplied. Citation direction, even around a loop, shows only who cites whom, not which came first. If no timing is supplied, say it is not given. A republication or later release of the same evidence adds no independent observation.

## Hard cases

- **Questionable labels.** A source labelled "primary data" or "official" is primary only if it contains the observation. A press release about a study is secondary.
- **Rootless chains.** If no path reaches a primary, the claim is unsupported by this chain. That is not disproof. Say what would settle it.
- **Cross-source disputes.** When primaries disagree, give both with their locators, definitions and periods, leaving out any detail that may not be disclosed. Check whether they measure the same thing. Prefer one source only when authority, scope or effective date settles the point, or when a later source explicitly replaces the other for that point. Otherwise report the point as disputed. Do not average the figures or pick one silently.
- **Mixed primary and secondary.** A secondary source can add interpretation, but only the primary supports the observation.
- **Access gaps.** A path that ends at an unavailable source stays open, labelled unavailable.

## Worked example (synthetic)

Memo M, as supplied: "Monthly returns fell 30% between March and June,³ and industry research confirms it."

- The clause "industry research confirms it" cites blog B and report R.
- Footnote 3 reads "Returns log, P2".
- Two claims are traced: the fall, and the clause saying that industry research confirms it.

### First reading: shared root, no loop

A first pass followed only the citations in the clause. The arrows are M -> B, M -> R, B -> R and R -> P1. P1 is a survey dataset and is primary.

- **Paths.** M -> R -> P1 and M -> B -> R -> P1.
- **Shared root.** Both paths end at P1, so this is one observation cited two ways.
- **Not a loop.** Drawn without arrows, this is a triangle. With arrows, nothing leads back to M, B or R, so there is no loop.

Prose: "The 30% figure rests on one source, survey P1. The memo cites blog B and report R, but B repeats R and R reports P1, so they are one source, not two."

### Corrected reading: a real loop, a tail and a direct primary

Two things change on a full reading:

- R's notes show that R cites newsletter N for this figure. P1 supports a different figure in R.
- Footnote 3, which the first pass skipped, cites P2, the company returns log, for the fall. P2 holds the observation itself: 400 returns in March and 280 in June.

The arrows are now M -> B, M -> R, M -> P2, B -> R, R -> N and N -> B.

- **Closed path, in arrow direction.** B -> R -> N -> B.
- **Tail.** M -> B. M also enters the loop at R. M is not part of the loop.
- **Leaving the loop.** Nothing leaves it, so no source on the loop reaches an observation.
- **Independent support.** One observation: P2, a primary reached directly from M. The loop adds none.
- **Direction matters.** If the arrow ran B -> N instead of N -> B, there would be no loop. B -> R -> N and B -> N would both end at N, which cites nothing.

Finished prose:

> The 30% fall is supported by one independent observation: the returns log P2, a primary source cited directly in footnote 3. P2 records 400 returns in March and 280 in June. That is a fall of 120, which is 30% of 400. The memo's other citations add no support. Its clause "industry research confirms it" cites blog B and report R. B cites R, R cites newsletter N, and N cites B, so the three form a closed loop with no observation behind it, and that clause is unsupported. An earlier check said both routes led to survey P1. That has changed: R cites P1 for a different figure, so P1 no longer counts for this claim. Status: the fall is proven for the returns log's population and period.

You can check both readings with the optional script. See [references/checks.md, Graph](../references/checks.md#graph).

## After a correction

1. Retrace from the changed link only, for every claim whose paths pass through it.
2. Update every statement that depended on the old result, including summaries, headings and conclusions.

In the example, support moves from P1 to P2, and "industry research confirms it" becomes unsupported.

Done when each material claim has its paths written in arrow direction and its independent observations counted, and every loop, tail, rootless end and access gap is named.
