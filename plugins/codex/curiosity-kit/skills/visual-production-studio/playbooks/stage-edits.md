# Stage edits

Use this when one brief holds several changes. The technique is the dependency ledger. Before any render, sort the changes into independent jobs and sequential passes, price each one in renders, and fix the image each one starts from.

## Sort the changes

A change is **independent** when its region and every traced consequence stay clear of every other change. An independent job starts from the approved source and never uses another job's output.

A change is **dependent** when another change must be in place first. A relight needs the new backdrop. A reflection needs the object it reflects. Dependent changes form a chain of passes, and each pass starts from the last approved checkpoint.

When the relationship is unclear, treat the pair as dependent. A false dependency costs a render or two. A false independence produces two outputs that cannot be joined.

## Price and order the chain

Give every job and pass a render count. Keep the total at or under the maximum the person set. Put the pass most likely to fail at the head of its chain, so a failure costs the fewest renders. Reserve renders for a retry only when the maximum leaves room for one.

## Checkpoint and stop

Review each pass for completion and for collateral damage. Once the person approves a pass, it becomes a checkpoint, recorded by file name and pixel size. A failed pass is set aside. The next attempt starts from the last approved checkpoint, or from the approved source, and never from the failed output.

A failure halts every pass that depends on it. Independent jobs continue, because nothing they use has changed. Each pass is submitted only after the person gives the go-ahead for it.

## Worked example (synthetic)

The brief for a product still has four changes: recolor the jacket, swap the backdrop to a dusk sky, relight to warm dusk and add steam from the cup. The maximum is 10 renders.

```text
pass 1  dusk backdrop    head of chain         from source        3 renders
pass 2  jacket recolor   queued after pass 1   from checkpoint 1  2 renders
pass 3  warm relight     needs passes 1 and 2  from checkpoint 2  3 renders
pass 4  cup steam        needs pass 3          from checkpoint 3  2 renders
total                                                             10 of 10
```

The warm relight falls on the jacket, so the recolor is dependent. It must be in place before pass 3, so it runs inside the chain, and the final checkpoint carries all four changes. It needs nothing from the backdrop. It sits second so that a backdrop failure costs only the backdrop's renders. If the brief had no relight, the recolor would be an independent job. Its region and its consequences would stay clear of the sky and the steam. It would start from source and join the final checkpoint through the jacket mask.

Pass 1 is rejected because every candidate draws the horizon through the cup at y 940. Passes 2 to 4 wait, because each one starts from a checkpoint that does not exist yet.

For recovery, check the budget first. Three renders are spent and seven remain, and passes 2 to 4 need all seven. A retry of pass 1 would breach the maximum, so put the choice to the person:

```text
Pass 1 failed. The dusk horizon crossed the cup at y 940 in all 3 candidates. Renders used: 3 of 10. Options: raise the maximum to 12 and retry pass 1 with 2 renders and the horizon at y 600, above the cup, or drop the steam pass and spend its 2 renders on that retry, or stop with no change approved.
```

## Return shape

```text
ledger: job or pass | depends on | starts from | renders | status
checkpoints: name | file | pixel size | approved by person yes/no
renders: spent, remaining, maximum
next: the pass the approvals and budget allow, or the choice awaiting the person
```
