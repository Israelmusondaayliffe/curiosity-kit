# Verify preservation

Use this to judge candidates for an edit that has a named change and named protected areas. The technique is two ledgers kept apart. One ledger records whether the change landed. The other records what else moved. Fill the collateral ledger before you read the completion ledger, so a striking success cannot excuse a quiet loss.

## Align first

Bring the approved source and each candidate to the same size and registration. Compare at 100 percent first. Then compare at 200 percent for fine geometry: thin rails, wire, text strokes, hair edges, stitching and grid lines. A thumbnail hides the damage this review exists to find.

Write down the limits of the files in hand:

- **Rescaled.** A size change may be a resample, a crop or padding. Register a crop or padding to the source and treat the overlap as the same size. After a resample, values can still match, as in a solid colour at two sizes, but a match proves nothing. Collateral rows then rest on visual comparison at matched scale and say so.
- **Lossy.** Re-encoding may change many values or none, so a match proves nothing. Use a tolerance only when the person sets one for approximate work, and write it down before looking. Treat only differences below it as noise. A tolerance never loosens an exact requirement the person stated. Without one, collateral rows rest on visual comparison and say so.
- **Lossless.** Only a registered same-size pair of native source and output, with decoding known to compare, supports an exact claim. Any differing pixel, even one, marks its region changed. No difference at all supports calling the region unchanged.

## Fill the ledgers

The completion ledger has one row per requested change. The collateral ledger has one row per region. Split the locked zone into the parts a viewer reads separately: each run of type, the frame edges, each named fine object and each person by position.

Mark every cell **pass**, **fail** or **untested**. A cell stays untested until someone looks. Each pass or fail names what was seen and where, such as "railing x 400 to 1100, 14 spindles in source, 13 in candidate". A row for a person records visible features only and never asserts identity, age or traits.

Label each cell by its source. A visual check is observed. A tool result is ran. A suggested fix is a proposal and fills no cell.

## Optional exact check

When the pair is local, the same size and lossless, the [pixel tool](../scripts/compare_pixels.py) can show which regions differ. Read the [usage](../references/exact-pixels.md) for its arguments and output first. Run it only when the person permits it in this session.

## Worked example (synthetic)

The request was to remove a litter bin beside a bicycle on a footbridge. There are three candidates, each a 3000 × 2000 PNG.

```text
row                  A          B          C
bin removed          pass       pass       fail, ghost at x 1830
rail spindles        pass 14    fail 13    untested
sign "PLATFORM 2"    pass       pass       untested
frame edges          pass       pass       untested
bicycle spokes       untested   pass       untested
```

B is rejected because it lost a spindle where the bin stood, even though its completion row is clean.

For recovery, inspect only the open row on A. Check the spokes at 200 percent before calling A preferred. C is already out on completion, so its untested rows stay untested.

## Return shape

```text
alignment: exact, same size lossless | approximate, tolerance the person stated | visual review, unmeasured
candidate: each row pass/fail/untested, location, label observed/ran
preferred: candidate or none, with the deciding row
open: every untested row still blocking a choice
```
