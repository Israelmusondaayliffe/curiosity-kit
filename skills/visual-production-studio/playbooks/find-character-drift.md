# Find character drift

Use this when a series of one character has started to wander and the operator wants the frame where it first broke. The inputs are the approved master card or image, and the series in order with its version labels. This playbook reads and reports. Each repair is a proposal the operator runs.

## Hold every version against master

Each step of drift is small, so a frame compared with its neighbour almost always looks fine. Walk the series from the first version and compare each frame with master alone. The first break is the earliest version where any master trait reads differently.

Give every trait in every version one reading:

- **match:** the trait is visible and agrees with master.
- **break:** the trait is visible and differs.
- **not visible:** an angle, a crop or an overlapping object hides it. A trait hidden from v3 to v5 and broken at v6 may have broken anywhere in that run, so report the whole run.

Compare only traits written on master: colors, materials, marks, props, and sides named from the character's body. Faces enter the report only as listed design traits, such as "stitched smile, three stitches." Leave out any judgment of who a face resembles or whose it is.

## Report one row per break

```text
FIRST BREAK: <version, or first and last version of a hidden run>
TRAIT: <master wording, quoted>
SIDE: <character's own left | character's own right | centre | none>
SEEN: <what the frame shows instead>
CONFIDENCE: observed | range-bounded | uncertain
SEVERITY: identity | continuity | cosmetic
REPAIR, PROPOSED: <region, target state, what stays untouched>
RECHECK AGAINST MASTER: pass | fail | not run
```

Use identity when a viewer would read a different character, continuity when a fact changes between shots, and cosmetic for everything else.

After the operator runs a repair, recheck the repaired frame against the full master list. A repair that fixes one trait while moving another counts as fail.

## Worked example (synthetic)

Master: Pell, an original tin robot, with a copper rivet ring on the robot's own left shoulder as its signature mark, a blue enamel chest plate, and a wrench in its own right hand.

Versions v1 and v2 match. In v3 and v4, back views show the shoulders but hide the chest. In v5 the chest plate is teal. In v6 the rivet ring sits on the right shoulder.

The operator's first read compared v6 with v5 and logged one break. The master walk logs two: the chest plate, range v3 to v5, range-bounded, continuity, and the rivet ring at v6, observed, identity.

```text
Edit only the shoulders. Move the copper rivet ring to the robot's own left shoulder and leave the other shoulder plain tin. Keep the pose, the wrench in the right hand, the chest plate, the lighting and the background unchanged.
```

The recheck rejects the result. The ring is correct, but the wrench is now in the robot's own left hand, on frame right. In this front-facing frame, master puts the wrench in the robot's own right hand, which is on frame left. The cause is "right hand," which the model read as frame right. The recovery narrows the region and names the side from the body:

```text
Edit only the two shoulder plates. Place the copper rivet ring on the robot's own left shoulder plate and leave the robot's own right shoulder plate plain tin. The wrench stays in the robot's own right hand. Change nothing outside the shoulder plates.
```

On the recheck against master, every listed trait reads match except the chest plate, which waits for its own repair.

## Done when

A report is done when each broken trait has its own row, starting at the earliest version seen broken or at the hidden run that leads to it. A repaired frame is done when its recheck against the full master list reads match on every trait except breaks still listed open.
