# Midjourney edits

Use this playbook when an existing image must change while parts of it survive. It writes change instructions and region plans for the person to run. Submission stays with the person.

## Ground rules for every edit

- **Edit input or inspiration.** The edit input is the image being changed. Inspiration only informs it: a style reference, a palette image, a second photo of the product. Label each source before writing, so an inspiration image never becomes the canvas.
- **Write the change.** The text describes what changes and its target state, such as "the red umbrella becomes a closed black umbrella held at her side". Restating the whole scene invites Midjourney to redraw it.
- **Name the anchors.** List what must hold: a face, a logo, a product silhouette, a horizon line, lettering, a hand position. Keep anchors outside the selected region wherever the surface allows.
- **Bind references by number.** "Image 1 is the edit input. Image 2 supplies the jacket pattern only." Each reference gets one authority.
- **One change per pass.** Edit in small increments. After each pass, compare against the untouched master. Comparing only neighboring passes lets drift pile up unseen.

For each pass, write three lines before handing it over: the change, the anchors, and how the person will see that the anchors held, such as an overlay, a side by side crop or an edge comparison.

## Replacement

1. Select the object together with its contact shadow and any reflection.
2. Describe the replacement in the scene's light and scale: material, color and how it sits.
3. Leave the rest of the frame unselected.

```text
a dented copper kettle sitting on the burner, warm side light from the window, soft shadow on the stovetop
```

**Repair.** A floating object means the selection missed the surface beneath it. Widen to that surface and name the contact, such as "resting flat on". A wrong size calls for the old footprint in words, such as "same width as the burner".

## Removal and rebuilding

1. Select the unwanted element with a margin around it.
2. Describe what belongs in that space, phrased as the thing that is there. "Weathered brick continuing across the wall" works where "remove the sign" fails.
3. Rebuild a large hole in two passes: structure first, then surface detail.

```text
plain weathered brick continuing the wall pattern, mortar lines level with the rows on either side
```

**Repair.** A ghost outline means the selection was too tight. Expand it and repeat from the master. A smeared patch means the description was vague. Name the pattern, its direction and its rhythm.

## Same object or character across images

1. Keep one canonical source image of the object or character and leave it unedited.
2. For each new scene, use the route the compatibility note allows for the pinned version.
3. Restate the traits that slip most easily: scar placement, freckle pattern, the cut of a collar, a logo's position.
4. Compare every output with the canonical image.

```text
the same courier in her olive rain jacket with the reflective stripe across the chest, short grey braid, now waiting under a bus shelter at night
```

**Repair.** When identity drifts, return to the canonical source, simplify the scene, and add one trait per pass until it holds.

## Viewpoint change

1. State the new camera position in words: height, angle and distance.
2. Name what comes into view and what leaves the frame.
3. Check anchors by shape and proportion, since pixels cannot match across a true camera move.

```text
the same reading nook seen from knee height, a quarter turn to the left, the window now at the right edge, the armchair's carved side panel facing the camera
```

**Repair.** When the room redesigns itself, halve the angle and reach the target in two passes.

## Background change, foreground kept

1. Select only the background. Keep the subject and its edges outside the selection.
2. Describe the new background with light that agrees with the subject's existing light.
3. Inspect edges, hair and transparent parts at full size.

```text
a quiet harbor at dusk behind her, low amber sun to the left matching the rim light on her hair, boats softly out of focus
```

**Repair.** A halo means the boundary sat on the subject. Pull the selection back to the background side. A lighting clash means the new sun disagrees with the subject. Take the direction from the foreground and name it.

## Relighting after a move

A moved subject carries its old shading with it.

1. Complete the move as its own pass.
2. In the next pass, select the moved subject's edges and the ground beneath it.
3. Name the scene's key light direction and color, and describe the shadow it casts.

```text
the lamp's warm light now falls on the cat from the right, a soft shadow stretching left across the rug
```

**Repair.** When the subject itself changes during relighting, narrow the selection to the shadow and the outer edge.

## Multi-source

1. Assign one edit input.
2. Number every other source and give each one job: pattern, pose, palette or prop.
3. Write the arbitration where sources disagree.

```text
image 2 supplies only the indigo shibori pattern for her scarf, image 3 supplies only the brass lantern in her hand, the rest of image 1 stays as it is
```

**Repair.** When a source bleeds past its authority, drop it from this pass and add its contribution later with a tighter selection.

## Retexture

1. Decide whether the job changes one surface or the whole style.
2. For one surface, select the object and describe the new material through its light response: gloss, roughness and grain direction.
3. For the whole style, use Change style where the surface offers it, with the composition anchors listed.

```text
the chair now carved from pale ash with visible straight grain, satin oil finish, same shape and joinery
```

**Repair.** When form changes along with surface, add "same shape" and name the anchor features, then shrink the selection.

## Expand without stretch

1. Use Reframe or the expansion control the surface offers, which adds canvas while content keeps its scale.
2. Hold the subject's size fixed.
3. Describe what fills the new area so it continues the existing perspective.

```text
the cliff path continues to the left, more sea and sky above, horizon held at the same height
```

**Repair.** When proportions look pulled, return to the master and expand one edge at a time in smaller steps.

## Local inpainting

1. Select the smallest region that holds the change, its shadows and its reflections.
2. Describe only what fills that region.
3. Keep faces and lettering outside the selection unless they are the change.

```text
the sign reads "BAKERY" in the same cream hand-painted letters, evenly spaced
```

**Repair.** A hard seam means the region was too small for the light falloff. Widen it by the length of its own shadow.

## Layered composite

1. Confirm the surface supports layers or compositing for this job. Where it does not, the person composites elsewhere and brings back one flattened image as the edit input.
2. Stack elements from back to front, one per layer.
3. Unify in a final pass: select only seams and contact areas, and describe one shared light and grade.

```text
blend the seams so the walker, the lamppost and the fog share one cold blue evening light, the walker's shadow falling toward the camera
```

**Repair.** When the unifying pass rewrites an element, deselect that element and repeat the pass from the composite master.

## Compatibility note (checked 28 December 2026)

These differences change how an edit is routed:

- A V9 source is currently edited by the V8.2 Edit Model. The result follows the Edit Model's behavior, so judge it as a V8.2 edit.
- V8.x and V9 surfaces support combining references with the Edit Model.
- Tiling is unavailable in Edit. A seamless tile is made in creation.
- The Editor's creation actions include Select, Reframe and Change style where available. Editor Retexture and Smart Select belong only to a compatible legacy interface.
- An explicit V7 subject reference uses Omni Reference. Keep it to that V7 case. It does not stand in for modern Edit or older character modes.
- Before relying on a feature, confirm on the person's surface which features appear, what compositing it allows, whether each source may be uploaded, and whether results become publicly visible.

A documented operation and the person's live access are separate. Treat a feature as available once the person sees it.

## Keeping the record

Store with every pass: the master, the edit input, each numbered reference with its authority, the change text, the anchors and what the anchor comparison showed. To save these as reusable checks, use [checks](../references/prompt-checks.md). A run of several edits submits only through a [batch](engine-translation.md) the person authorizes.
