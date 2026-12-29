# Borrow one feature

In this job, the operator supplies an example pair of a before image and an after image. They want one change from the pair carried to a different target. The work is a full inventory of differences, followed by a narrow transfer. Work only with images the operator supplied and is entitled to use.

## Confirm the pair

Both images must be present. If only the after image is supplied, there is no pair, so say so plainly. Offer to treat the after image as a style reference instead. Warn the operator that wanted and unwanted edits cannot be told apart without a before image. Leave the before state undescribed. It was not supplied, so there is nothing to report.

## Inventory every difference

Compare the two images region by region and list every change you can see. Give each change one tag.

- **Wanted.** The operator named this change or pointed at it.
- **Unwanted.** A change the operator excluded or did not ask for.
- **Scene-bound.** A change that only makes sense in the example's own scene. Examples are a shadow cast by the example's window, a reflection of its sky, or a rim light from a light source the edit added. These stay with the example, even when they look like part of the wanted feature.
- **Unsure.** A change you cannot separate from another change. Ask about it in one line.

Describe people in the pair only by visible pose, clothing and placement.

Rewrite each wanted change in terms the target can hold. Write the change itself. Never point at the example image as a whole, because a pointer carries the whole scene with it.

## Contamination check

Inspect every result before it reaches the operator. Look for anything that exists only in the example scene, such as its sky, objects, signage, light sources or clothing colours. Each one you find is contamination. Trace it to the prompt line that let it in, and change only that line.

## Return shape

```text
Pair: <before label>, <after label>
Wanted: <change, rewritten for the target>
Unwanted: <change>
Scene-bound: <change>, tied to <element in the example>
Unsure: <change>, question: <one line>
Contamination found: <element>, entered through <prompt line>
```

## Worked example (synthetic)

The example pair is a street portrait. The after image adds a teal and amber grade, replaces an overcast sky with a sunset, and softens the background. The operator wants only the grade. The target is a bakery interior with a window.

The inventory reads as follows. The grade is wanted. The sky replacement is unwanted. The background softening is unsure. The warm rim light on the person's shoulder is scene-bound, because it comes from the new sunset.

First draft:

```text
Apply the look of the example after image to the bakery image.
```

The result shows a sunset through the bakery window, so it is rejected. The sunset exists only in the example after image. The pointer line carried a scene-bound change into the target.

To recover, replace the pointer with the written grade and protect the window:

```text
Grade the bakery image with shadows cooled toward teal, neutral midtones and highlights warmed toward amber. Keep every object, surface and the view through the window exactly as they are in the bakery image.
```

## Done when

Every visible difference carries a tag. No transfer line points at an example image. Every result has passed the contamination check.
