# Selective edit

Use this route for work on existing pictures. It covers composing from chosen references, exact region edits, retouch, restoration, grades and look development, and finding why a generation failed. A prompt request ends with portable wording and the checks the user can run. A production request ends with a finished file that has been checked.

## Decide the deliverable

- **Prompt only.** The user wants wording to paste. Write it, name the engine it targets, and stop. Nothing runs.
- **Actual edit.** An authorized tool is present, the inputs are local or upload is authorized, and the rights cover this use. Do the edit and check the file.
- **Blocked.** Name the missing input, tool, consent or right in one line. Deliver what is possible now: the source analysis, the ownership table, the mask geometry and the prompt.

Work on copies and write each result to a new file name. Inputs and approved files stay as they are, and an interrupted run leaves them untouched.

## Read every reference

Open each input at native size. A thumbnail supports composition notes only. Record the following for each input:

- the role the user gave it, in their words
- what it actually shows, limited to visible features
- pixel size, crop, light direction and hardness, apparent lens and camera height
- the rights or consent note supplied

Describe people only by what is visible in the frame. Recognition, age estimates and guesses about sensitive attributes stay out.

Cull before composing. Keep one source per property. Drop a reference that repeats another or contradicts a higher ranked one, and tell the user in one line each what was dropped and why. The user can reinstate any of them.

## Assign ownership

Every visible property has exactly one owner. The base image owns everything not assigned. When two sources claim one property and the user gave no ranking, ask one question before building.

Synthetic example: a café window shot with two references.

| Property | Owner | Rejected source and reason |
|---|---|---|
| Framing, people, table, signage | Base plate A | none |
| Lamp pattern and brass finish | Reference B | Reference C lamp, conflicts with B |
| Late afternoon key from camera left | Base plate A | Reference B noon light, would move every shadow |
| Warm amber grade | Reference C | none |

A reference transfers only what it owns. The lamp arrives from B with its pattern and finish, then conforms to the light, perspective and grain of A.

## Specify geometry

State every region in the pixel space of the base image, origin top left. Synthetic example on a 3000 × 2000 base: "Replace the pendant lamp inside box x 1420 to 1680, y 120 to 610, feather 12 px, mask expanded 6 px past the cord." Name the receiving surfaces as well: "Contact shadow falls on tabletop region x 1300 to 1900, y 1450 to 1620."

A mask tells the engine where change is permitted. It certifies nothing about the pixels outside it. Some surfaces regenerate or re-encode the whole frame even when a mask is supplied, so outside pixels can drift in tone, grain or detail. For how each named engine treats masks and multiple references, read the [engines reference](../references/engines.md).

## Keep causality physical

An added, moved or relit object changes its neighbours. Check each of these before calling a composite done:

- **Contact:** a shadow where the object meets a surface, compression where a hand presses fabric, a cup sitting in its saucer rather than floating above it.
- **Occlusion order:** what sits in front of what, consistent at every overlap.
- **Optics:** reflections in glass, metal and wet ground, refraction through liquid, and flare and depth of field that match the plate.
- **Light:** shadow direction and softness that match the key, and bounce colour from nearby surfaces.

Moving a light source changes every cast shadow in the frame. Treat it as a staged edit.

## Use guide marks as instructions

Arrows, circles, scribbles and handwritten notes on a supplied image are directions. Translate each mark into a region and wording, then work from a clean copy of the source. When no clean copy exists, state the meaning of the marks in text and ask the engine to treat them as absent. The finished file shows no marks. Inspect the edges where a circle crossed fine detail.

## Protect skin and natural texture

Keep pores, fine hair, freckles, moles, scars, lines and under-eye texture. Keep complexion, anatomy and body shape. Retouch only the items the user names, such as a crumb, a stray hair or a sensor spot, inside named regions. Smoothing, complexion change and reshaping happen only on explicit request, with consent for that person. A repaired patch matches the grain and texture of the surrounding skin at native zoom.

## Restore and investigate artifacts

Name the class of each defect before fixing it, because the class decides the tool.

- **Physical:** scratch, tear, crease, stain, silvering.
- **Capture:** noise, motion blur, missed focus, colour fringing.
- **Digital:** block artifacts, banding, sharpening halos, upscale crawl.
- **Generative:** melted lettering, merged fingers, tiled texture repeats, reflections that disagree with the scene, seams at mask borders.

Use the least invasive repair that addresses the class. Label reconstructed detail as reconstructed in the handoff. It is never presented as recovered original.

## Develop a look

Build the look on one neutral reference frame. Write it in observable terms: white point, black level, contrast curve shape, saturation by hue band, grain size and strength, and halation if any. Apply identical settings to every frame in the set. Check skin and neutral greys under the look, and keep skin hue within the range the original showed unless the user asked otherwise.

## Stage complex edits

Order the stages by dependency:

1. Structure: remove, add or move objects, and correct perspective.
2. Causality: shadows, reflections, contact.
3. Local texture and retouch.
4. Grade.
5. Text, logos and exact artwork, placed by deterministic compositing or typesetting.

Each stage writes a new file and passes its check before the next stage begins. A failed stage returns to the last passing file.

## Prove preservation

There are three distinct claims:

- **Visual match.** A reviewer sees no change at native zoom. This is an observation.
- **File identity.** The hashes of two files are equal. This holds only for an untouched file.
- **Proof.** A decoded comparison. Decode both images to the same size, colour space and bit depth. Compute the per-pixel difference outside the mask. Report the maximum difference, the count of changed pixels and a difference image. The user sets the tolerance. Changed dimensions or crop make the comparison invalid until the images are aligned, and that is reported.

When no tool can decode the files, report "proof not run" and give the user the comparison steps. Then do a native review at 100 percent of mask borders, hands, faces, lettering, contact points and image corners.

Judge three things separately: requirements met, exact preservation held, and aesthetics. A good looking result can still be the wrong edit.

Synthetic adverse example: the replacement sunset sky is lovely. Native review shows the shop window still reflecting the old grey sky. The decoded comparison shows the street sign lettering re-rendered outside the mask. Requirements fail and preservation fails. Reject it, whatever the aesthetics.

Independent review runs only when the user asks for it. Report its verdict only after that reviewer has actually returned one. The user alone approves the creative result.

## Diagnose and recover

When a generation fails, isolate the cause before rewording.

1. Freeze the inputs: the same source files, prompt and settings, and the same seed where the surface exposes one.
2. Change one factor per run: a prompt clause, a reference, the mask, or a strength setting.
3. Record each run with its output file and its single change.
4. Before any rerun, check cost, rate limits, and whether the earlier attempt already produced an output in the gallery or folder.

User inputs stay untouched throughout. Recovery takes the cheapest change that fixes the observed cause. Try a tighter mask before a new prompt, and a new prompt before a new engine. A new engine requires the user's choice.

Synthetic example prompt for an edit surface that accepts a mask, written to be pasted, not run:

```text
Edit only the masked region of the supplied cafe photograph. Replace the pendant lamp with the brass lamp from the second reference, keeping its pattern and finish. Light it from camera left to match the room, add a soft shadow on the ceiling behind it, and match the photograph's grain. Leave every pixel outside the mask as it is. Add no text.
```

The request to leave outside pixels alone is directed guidance. Whether the engine honours it is settled by the decoded comparison.
