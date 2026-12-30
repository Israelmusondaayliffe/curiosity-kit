# Compose from sources

When several references feed one image, each part of the result needs exactly one owner. Build an owner ledger before you write any prompt, then write the prompt from the ledger. Use only sources the operator supplied and is entitled to use.

## Build the ledger

List the parts of the result that the operator cares about. Typical parts are subject form, surface finish, light, palette, background, pose, lettering and camera height. For each part, name one owning source and the sources barred from it. One source may own several parts. No part has two owners.

Ownership comes from the operator. If the brief says the bottle shape is fixed, the bottle reference owns form and nothing overrides it. If the brief is silent and two sources both show a part strongly, that is a collision. Ask one question that names the part and both sources. Leave the part out of the prompt until the operator answers. Do not blend the two.

## Sequence and space

Upload the sources in ledger order, starting with the owner of the most protected part. In the prompt, refer to each source by its position and a short label, such as "image 1, the bottle." Whether a family gives earlier uploads more weight is something to observe in the operator's own setup. Until you have seen it, treat the order as a proposal.

Describe spatial relationships in frame terms. "Bottle centred in the lower two thirds, label facing camera" carries over cleanly. "Arranged like image 3" brings image 3's whole scene with it.

## Leakage bars

For every source, write down what it must not carry into the result. A lighting reference shot on someone in a red coat leaks red. A background plate with a shop sign leaks lettering. Phrase each bar as the target it protects, such as "label keeps its own ink, cream and black."

```text
Part | Owner | Barred | Leakage bar
form | image 1 bottle | 2, 3 | silhouette, cap and label ink as in image 1
light | image 2 portrait | 1, 3 | direction and softness only, coat colour stays out
background | image 3 plate | 1, 2 | plain stone wall, no lettering
```

## Worked example (synthetic)

The first prompt, written from the ledger above:

```text
Image 1 is the bottle, image 2 is the lighting, image 3 is the setting. Keep the bottle's silhouette, cap and cream-and-black label exactly as in image 1. Light it like image 2, with one soft key high on the left and deep falloff to the right. Set it against the weathered stone of image 3, shown as a plain wall. Place the bottle centred in the lower two thirds with the label facing camera.
```

The synthetic result shows a red border on the label, so it is rejected. The red comes from the coat in image 2. "Light it like image 2" let palette travel along with light.

To recover, change only the light sentence:

```text
Image 1 is the bottle, image 2 is the lighting, image 3 is the setting. Keep the bottle's silhouette, cap and cream-and-black label exactly as in image 1. Take only the direction and softness of the light in image 2, with one soft key high on the left and deep falloff to the right. Set it against the weathered stone of image 3, shown as a plain wall. Place the bottle centred in the lower two thirds with the label facing camera.
```

## Done when

Every part has one owner. Every source has a bar. Every collision is either answered or listed as open. No layout instruction points back at a source image.
