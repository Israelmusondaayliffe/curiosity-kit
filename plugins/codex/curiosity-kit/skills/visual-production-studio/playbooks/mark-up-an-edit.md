# Mark up an edit

Use this playbook when a local change is easier to point at than to describe, such as removing an object, moving one or protecting an edge. You design the marks and write the instruction. The user draws the marks and runs the edit in the tool they chose. Report only images that are present in this conversation as existing.

## Marks are verbs

Each mark stands for one action. Its shape carries the direction, and its number links it to one legend line.

- **Solid outline**: protect this and leave it untouched.
- **Dashed outline**: replace what is inside.
- **Arrow**: move the object from the tail to the head.
- **Cross**: remove.
- **Number tag**: place one beside every mark.

Choose one mark color that appears nowhere near the targets. A magenta stroke on a sunset blends into the sky, while cyan on red brick stands apart. Keep strokes thin. Place each one at least a stroke width outside any boundary being edited.

Describe locations by objects and position only.

## Order the images on purpose

1. Send the clean image first and call it the edit target.
2. Send the annotated copy second and call it a guide.
3. Put the text instruction after both images.

Tools that accept several images may treat the first as the base and copy what they see in it. If that happens, marks placed on the base can survive into the output.

## Words carry the whole edit

The text instruction must stand alone. A screen reader user, or a model that ignores the guide, should get the same edit from the words. Each legend line names the mark, where it sits in plain terms, the action and the size.

## Return

1. The legend, with one line per mark.
2. Drawing notes for the user: mark color, stroke width and placement.
3. The image order.
4. The text instruction, in its own block.
5. The three checks below.

## Check three things separately

- **Edge**: zoom in on each boundary. Look for halos, seams, doubled lines and tone steps.
- **Marks**: search the output for the mark color and the stroke shapes. Any trace is a failure, even when the edit itself is good.
- **Intended change**: walk through the legend one line at a time and confirm each action happened.

When one check fails, fix that check alone. Keep a change that passed exactly as it is. Then run all three checks again on the new output.

## Worked example (synthetic)

A user wants a parked scooter removed from a street photo, the curb continued and the shop sign kept.

1. Cross over the scooter in the lower right: remove it.
2. Dashed outline along the curb behind it: continue the curb and pavement.
3. Solid outline around the sign in the upper left: protect it.

The user sent only the annotated image. In the result, the scooter was gone, the sign was intact and the curb continued. A faint cyan dashed line also traced the new curb. The edge and intended change checks passed. The marks check failed.

The recovery targets the marks alone. Resend with the clean image first as the target and the annotated copy second as the guide, using this instruction:

```text
Edit the first image. The second image is a guide showing where to work. Render none of its lines, crosses or numbers. Remove the scooter in the lower right. Continue the curb and pavement through that space so they match the surrounding stone. Leave the shop sign in the upper left exactly as it is.
```

On the new result, the user repeats all three checks: every boundary for halos and seams, every legend line including the protected sign, and no trace of the cyan marks.
