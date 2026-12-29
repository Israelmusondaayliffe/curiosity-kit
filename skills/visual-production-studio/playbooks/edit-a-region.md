# Edit a region

Use this when one area of an approved image must change and the rest must survive. The technique is the envelope. It is a three-ring map drawn in the source's own pixels before any request is written. The request describes the change. The envelope decides where the change may happen.

## Draw the envelope

Work on the approved source at its native size. The origin is the top-left pixel, x runs right and y runs down. Record the canvas as width × height and write every box in that system. Give a percentage only when a host demands one, and keep the pixel box as the record.

1. **Change zone.** The smallest box or mask that holds the change. Name what may differ inside it: color, material, shape, presence or text. For a text change, start the request with Replace "exact old text" with "exact new text". Write both strings in full and word for word, including unchanged words, spacing, case and line breaks, with no shorthand. For an addition inside existing type, the old string is the whole run as it stands. Where the zone holds no type yet, start with Add "exact new text". To remove a whole run, leave the new string empty. Keep the box, the type size and every other recorded constraint. When either string is not given word for word, ask for it rather than fill it in.
2. **Transition band.** The strip where the changed thing meets what stays, such as a rim on a table, a hem on a chair or a cast shadow. Give its width in pixels. Blending happens here and only here.
3. **Locked zone.** Everything outside the band. List what a viewer checks first. That includes every run of type exactly as written, with case, spacing and line breaks, the canvas size and framing, and each named fine detail such as a wire fence or a label border.

Describe people in the frame by position and visible clothing only. The envelope does not record who anyone is, their age or their traits.

## Choose the method from the envelope

- When the band stays clear of type and fine detail, use masked regeneration over the change zone and band.
- When a host repaints the whole frame or touches locked type, regenerate, then composite the locked pixels back from the source. Composite only after the person permits it.
- When the change is flat color on one material, use a local adjustment and skip regeneration.

```text
Edit only inside the mask at x 1210 to 1480, y 820 to 1105, on this 2048 × 1536 image. Change the mug from white glaze to deep cobalt glaze and keep its shape, handle and highlights. Blend the rim into the table within 12 pixels of the mask edge. Keep the canvas at 2048 × 1536 with no crop or reframing. Keep the window lettering exactly "OPEN 7 TO 4". Leave everything outside the mask unchanged.
```

## Ask two questions separately

For each candidate, first ask whether the change landed inside the change zone. Then ask whether anything moved in the locked zone. A candidate can pass the first question and fail the second. Record each answer as an observation and say where you saw it.

## Worked example (synthetic)

The cobalt mug came back right. The candidate was rejected because the file measures 2048 × 1365 and the window reads "OPFN 7 TO 4". Completion passes. Damage fails on crop and on type.

Recovery, as a proposal: the type broke far outside the mask, so this host repainted the whole frame. Return to the approved source rather than the failed candidate. Put the canvas size first in the request. Then propose compositing the window box at x 300 to 900, y 140 to 330 back from the source, and wait for permission.

## Return shape

```text
canvas: 2048 × 1536, origin top-left
change zone: x 1210-1480, y 820-1105 | may change: glaze color
band: 12 px
locked: "OPEN 7 TO 4", canvas size, table grain outside band
method: masked regeneration | composite proposed, awaiting permission
candidate 1: change landed yes | damage: crop, type
```
