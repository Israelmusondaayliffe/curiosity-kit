# Build a look

Use this playbook when someone describes a look in words, such as "late autumn" or "faded film", and wants that look on an image. You produce a grade proposal checked patch by patch and a color-only edit prompt. Generate or edit nothing until the user says go for a named image and a named tool.

## Pick patches first

Choose four to six small regions the user can find again:
- one neutral, such as a gray card, a white wall or paper
- one highlight
- one deep shadow
- one or two saturated materials that carry the mood

Name each patch by what it is and where it sits. Where a person appears, refer only to an area the user points to. Draw no conclusion about that person.

Label every number:
- **observed**: read from an image present in this conversation, or supplied by the user
- **proposed**: your target value
- **measured**: read from an output the user ran

If no image is present, ask for patch values or work in words. Report only readings you could see or were given.

## Sort each wish

For each part of the intent, ask one question: could a single color transform, applied the same way to every pixel, produce this?

- **Chromatic**: yes. This covers hue, saturation, white balance, tone curve and split toning. Grade it.
- **Light direction**: a shadow must move or appear. No grade can do this.
- **Spatial**: the change depends on where a pixel sits. This covers vignette, haze, bloom and local dodge.
- **Grain**: texture laid on top. It needs a separate pass after the grade.
- **Clipped channel**: a patch sits at 255 or 0 in a channel. That channel holds nothing to recover. Say so.
- **Material**: the surface must read as a different substance, such as matte to gloss or linen to silk.

Only chromatic rows enter the grade. Put every other row on an open list with its cheapest route. Offer regeneration for open rows only after the user has seen the color-only result.

## Return

| Patch | Observed RGB | Proposed RGB | Class | Check after edit |
|---|---|---|---|---|

Put the color-only prompt in its own block after the table. The open list comes last.

## Worked example (synthetic)

A user shares a studio shot of a ceramic mug and asks for "golden hour".

The first proposal warmed every patch. The user ran it and measured the backdrop card at 214, 192, 151. The observed value had been 200, 200, 198. The user rejected the result. The card had turned mustard, and the shadow still dropped short and straight down, so nothing read as evening.

The recovery changes only what failed:
- Hold the card to a gap of 6 or less between its highest and lowest channel.
- Push warmth into the highlights and the glaze patch.
- Move "long low shadow from the left" to the open list as light direction.

```text
Apply a color grade only to the attached image. Keep every shape, shadow and texture where it is. Warm the highlights and the orange glaze toward amber. Keep the gray backdrop card neutral gray. Tint the shadows slightly toward warm brown without brightening them. Add no light, no new shadow, no haze and no grain.
```

Open list: long shadow from the left, classed as light direction. Offer relighting or regeneration only if the user asks for it after seeing this grade.
