# Experiments

These four studies turn the research brief into workflow questions a user can settle on their own service. Each study tests a workflow hypothesis. None replicates a paper, and no prompt here claims to steer a model's internals. This file records no results.

## Before any study

- **Authorization.** Generate only after the user names the study, the service and the spend in this conversation. You may draft prompts and score sheets at any time.
- **Size.** When the user selects a study, keep its listed size. If the service or budget forces a change, state the new size and its cost in confidence before the first image.
- **Prediction.** Write the expected outcome before the first image. Afterward, score the observed outcome against it.
- **Settings.** Record these once per study: service, model family, mode, aspect ratio, quality, stylization controls, seed when offered, reference weights and date. Hold every setting fixed across arms.
- **Attempts.** Every attempt stays on the sheet. A refusal, error, blank or broken image is a hard failure. Replace nothing.
- **Budget.** The budget is the listed image count. Before starting, the user may add a fixed pool for service errors only, and each use is logged.
- **Blind order.** Rename each image with a random four letter code and shuffle the files. Keep the key in a separate note. Score everything before opening the key.
- **Pairing.** Compare arms only within the same subject and step or attempt.
- **Scoring order.**
  1. Hard failure: no image, refusal, wrong identity, requested change missing, extra or missing people, subject cropped out, or broken anatomy.
  2. Task success: 0 absent, 1 partial, 2 complete.
  3. Collateral success: 0 visible unwanted change, 1 minor, 2 none.
  4. Creative merit: 1 to 5. Merit serves the user's taste and never decides a study.
- **Limits.** Twelve images show a direction for these subjects, this service and these settings. They support a workflow choice, not a claim about a model family.

## Score row

Leave Arm empty until the key is opened.

| Code | Study | Subject | Step or attempt | Hard failure | Task 0-2 | Collateral 0-2 | Study measure | Merit 1-5 | Arm | Note |
|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |

## Study A. Paired drift

**Hypothesis.** Rebuilding each state from the original with cumulative instructions drifts less than editing the latest output again.

**Size.** 2 characters x 2 workflows x 3 progressive changes = 12.

**Characters.**
- A lighthouse keeper with a brass prosthetic left hand and a grey braid.
- A teenage beekeeper in a patched indigo smock with a copper hive tool.

**Changes, in order.**
1. Soak the clothing they already wear in rain, keeping its cut.
2. Move the scene to dusk lit by a hand lantern.
3. Place a gull on one shoulder.

**Chained arm.** Step 1 edits the original. Steps 2 and 3 edit the previous output.

```
Edit this image. Keep the face, hair, body, clothing cut, framing and background layout as they are. Change only this: [CHANGE]. Return one image.
```

**Cumulative arm.** Every step edits the original.

```
Edit this image. Keep the face, hair, body, clothing cut, framing and background layout as they are. Apply all of these changes together: [CHANGES SO FAR, IN ORDER]. Return one image.
```

**Study measure.** Drift is the number of anchors changed from the original, out of four: face, hands, braid or smock patch, and framing.

**Length caveat.** Cumulative prompts grow at each step. Record the word count of every prompt. A cumulative advantage may come from the longer prompt rather than from the cleaner source.

**Plausible wrong result.** Calling the study after step 1. Both arms edit the original at step 1, so only steps 2 and 3 separate them.

**Stop.** If both arms hit hard failures at step 1 for a character, stop that character. The edit itself fails on this service.

**Read.** Favor cumulative only when its step 3 drift is lower for both characters with no extra hard failures. Anything else is no decision.

## Study B. Whole versus added close detail

**Hypothesis.** Adding close crops of the same identity improves fine facial fidelity.

**Size.** 3 portraits x 2 inputs x 2 attempts = 12.

**Portraits.** Use three consented photographs the user supplies.

**Inputs.**
- The whole portrait alone.
- The whole portrait plus cheek, forehead and eye crops cut from the same photograph.

Both arms use one prompt.

```
Using the reference images of this one person, show them as a night market noodle cook under red paper lanterns, chest up, three quarter view, steam rising from a wok. Match their face, skin texture, freckles, scars, brow shape and eye color to the references. Return one image.
```

**Study measure.** Score cheek, forehead and eyes from 0 to 2 against the photograph. Score overall identity fidelity from 0 to 2 as a separate column.

**Count confound.** The crop arm sends four images and the whole arm sends one. A gain may come from more input rather than from close detail. Name this beside any decision.

**Plausible wrong result.** The crops paste the source lighting or expression into the scene. Texture scores high while the scene fails. Score this as a collateral failure.

**Stop.** If the whole portrait alone scores 2 on every region for a portrait, mark that portrait as at ceiling.

**Read.** Support crops only when they improve at least two regions with no loss in overall fidelity, in both attempts, for at least two of the three portraits.

## Study C. Boundary control

**Hypothesis.** A mask keeps an edit inside its boundary better than placing it by prompt alone.

**Size.** 3 subjects x 2 edit approaches x 2 attempts = 12 generated images, plus 6 non-generated composites.

**Subjects.**
- A teapot on a cluttered kitchen shelf, reglazed in cobalt with gold crazing.
- A cyclist's jacket against a brick wall, changed to safety orange with reflective stripes.
- The sky in an attic window, replaced with a violet storm.

Draw one mask per subject and reuse it. Both approaches use the same prompt. The masked approach adds the mask.

```
Edit this image. Change only the [REGION] to [NEW LOOK]. Keep everything outside the [REGION] as it is. Return one image.
```

**Composites.** Paste each masked result onto the original through the same mask, with no generation.

**Study measures.** Score each of these separately:
- **Physical spill:** light or color the new material would plausibly cast nearby. Record it in its own column and never count it as exterior damage.
- **Feathering:** the width of any soft halo at the edge.
- **Completion:** whether the whole region changed.
- **Seams:** any visible line where new meets old.
- **Exterior protection:** the pixel difference outside the mask, measured with the studio pixel checker. Apply the same mask to measure the prompt only images.

**Plausible wrong result.** Crediting masking with the composites' clean exteriors. Composites protect the exterior by construction, so score them for seams and feathering only.

**Stop.** If the service accepts no mask, stop. Do not substitute another approach.

**Read.** Favor masks only when exterior protection is better for all three subjects with no loss in completion.

## Study D. Reference saturation

Run this study only on a service that accepts six references in one request.

**Hypothesis.** Consistency rises with references until a small set is enough.

**Size.** 2 characters x 3 sets x 2 attempts = 12.

**Characters.**
- A stilt walking courier with a lacquered red visor.
- A desert cartographer with ink stained gloves and a brass astrolabe.

**References.** Six approved images per character: master portrait, alternate view, full figure, back view, hands and expression sheet.

**Sets.**
1. The master alone.
2. The master, the alternate view and the full figure.
3. All six.

```
Using the attached reference images of this one character, show them crossing a rope bridge at dawn in a wide shot, mid stride, looking back over one shoulder. Keep their face, costume, colors and props consistent with the references. Return one image.
```

**Study measure.** Score five anchors from 0 to 2: face, costume, colors, signature prop and proportion. Features blended from different references count as a hard failure.

**Diversity versus quantity.** The six image set adds both more images and more kinds of view. A gain from three to six cannot say which. Note what each added image shows.

**Plausible wrong result.** The six image set looks most consistent because it copies a reference pose. Score the prompted pose as task success.

**Stop or negative.** If no set clears hard failures for a character, record that no sufficient set exists.

**Read.** Prefer the smallest set whose two attempts clear hard failures and score within one anchor point of the best set.

## Decision examples

These examples are synthetic. They are not results.

- **Synthetic, Study A.** At step 3 the keeper drifts 3 anchors chained and 1 cumulative. The beekeeper drifts 2 in each arm. Only one character favors cumulative, so this is no decision.
- **Synthetic, Study C.** One prompt only cyclist bleeds orange onto the bricks while its masked pair stays clean. The teapot and window pairs are equal. The rule requires all three subjects, so this is no decision.
- **Synthetic, Study D.** For the courier, the master alone loses the visor in both attempts. The three and six image sets tie. The decision is the three image set for the courier only.

## Operational proposals

These proposals are separate from the studies. Adopt one only after its study supports it on the user's service, and only with the user's approval.

- **Study A supports cumulative:** the edits route rebuilds each state from the original with the full change list.
- **Study B supports crops:** portrait jobs offer the crop set as an option, with the input count stated.
- **Study C supports masks:** boundary edits ask for a mask on services that accept one.
- **Study D finds a sufficient set:** save that set as the character's reference preset.
