# Trim a reference set

Before a costly run, shrink the reference set so that each upload earns its place. Judge each reference by what it alone contributes.

## Audit unique contribution

For each reference, write down the one detail that no other reference in the set carries. Then give it one of four labels.

- **Keep** it when its unique detail is strong and central.
- **Crop** it when its unique detail is real but small. Crop down to the detail so it stays visible instead of getting lost in the rest of the frame. Never remove a reference only because its unique detail is weak.
- **Reserve** it when its unique detail matters only if the first run misses that detail. A reserved reference stays out of the upload but keeps its place in the list.
- **Remove** it when it has no unique detail. Name the reference that already covers what it shows, or give the specific reason it is excluded.

When a reference carries unwanted content alongside its unique detail, try cropping it before you consider removing it.

## Paper challenger

Write a second set that differs from the trimmed set in exactly one decision, the one you are least sure of. Compare the two sets part by part. Mark each part as covered, covered by crop, reserve only, or missing.

The trimmed set wins unless the challenger covers a part that the trimmed set leaves missing. When the two sets differ only on a part marked reserve only, keep the trimmed set, because the reserve is already the recovery. When neither set covers a part, report the gap before any run.

## Preview, only with the operator's go-ahead

If the operator permits a cheap preview of each set, fix the whole design before anything runs:

- the same prompt and settings for both sets
- the same number of outputs per set
- one named part to judge
- the point at which previews stop

Judge only the named part, and report counts for each set. Pick a set only when every output was judged, that set shows the part in all of its outputs, and the other set misses the part in at least two outputs. Anything closer counts as no separation. In that case, state what remains uncertain and decide from the paper comparison. Run nothing past the agreed previews.

## Return shape

```text
Keep: <ref>, for <detail>
Crop: <ref> to <region>, for <detail>
Reserve: <ref>, for <detail>, use when <miss is observed>
Remove: <ref>, covered by <ref> | excluded because <specific reason>
Open parts: <parts no set covers>
Uncertain: <the one decision the challenger tests>
```

## Worked example (synthetic)

There are nine references for a waxed cotton jacket, and the first trim leaves four. Reference 6, a dim workshop photo, is removed as covered by reference 2.

The paper challenger restores reference 6. The comparison shows that reference 6 is the only source for the contrast stitching at the collar, which reference 2 never shows. The trimmed set marks that stitching as missing, so the removal is rejected.

To recover, crop reference 6 to the collar seam and add it back as a fifth upload. The workshop clutter stays out of the set. The other eight decisions stand.

## Done when

Every reference has one label. Each kept, cropped or reserved reference names its unique detail. Each removed reference names the reference that covers it or a specific reason it is excluded. Every needed part is covered, covered by crop or reserve only, or listed as open.
