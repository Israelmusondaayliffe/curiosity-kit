# GPT Image

Use this playbook when one image job targets the GPT Image family, as a new picture or as an edit of an existing one. The family reads natural language closely. The craft is deciding what to say, in what order, and what each supplied image may change. Source notes and dates sit in [evidence](../references/engines.md).

This playbook writes prompts and never submits them. Hand the finished prompt set to the user and stop.

## Pin the seat first

- Record the surface the user will paste into and any release they named. An explicit pin stands, even when a newer release exists.
- Separate a documented operation from live access. Write "documented" for what the guide shows. Write "seen" only for controls the user reports on their own screen.
- Quality, size and complexity controls are surface-specific. List only the ones the user reports, after the prompt and never inside it.

Compatibility note: when the user pins an earlier GPT Image release, or a surface whose editing differs from the current guide, keep the pin. Confirm how that surface takes masks and multiple images before reusing the edit wording below.

## 1. Start from one intent

Write one sentence that names the artifact, the subject and the purpose. "A square menu card photo of a single plum tart, for a bakery's spring launch post." Done when someone who never saw the request could say what the image is for and where it will appear.

## 2. Pick the prompt shape

- **Prose** for one scene with one or two subjects.
- **Labelled sections** for several subjects, printed copy or strict placement.
- **The user's own template** when they supply one. Treat a saved preset as exact text. Fill its slots and keep every fixed word, its order and its line breaks.

## 3. Fill the brief

Cover each field in the chosen shape:

- artifact and format, such as poster, product still or diagram
- subject, with the one detail that makes it specific
- purpose and audience
- composition, placement, framing and camera height
- material and light, with the light's direction and quality
- interaction and gaze for every figure
- literal text in double quotes, with position and size rank

Synthetic example, sectioned:

```text
Artifact: vertical poster for a community seed library swap.
Subject: a weathered oak card catalogue with three drawers pulled open, each holding paper seed packets.
Composition: catalogue centred in the lower two thirds, shot straight on at drawer height, warm plaster wall behind.
Light: late afternoon sun from the left, long soft shadows, dust visible in the beam.
Text: headline "SEED SWAP" across the top in tall condensed letters. Below it, smaller, "Saturday 14 March, Elm Street Library". No other words.
Mood: quiet, generous, handmade.
```

## 4. Bind references

Number every supplied image and give each one its own authority.

```text
Image 1 is the master. Keep its room, camera angle and lighting.
Image 2 sets the woman's face and short grey haircut only.
Image 3 sets the knitted cardigan's colour and stitch only.
Place the woman from Image 2, wearing the cardigan from Image 3, seated in the armchair of Image 1, looking toward the window.
```

Arbitration runs in this order. The user's words in this conversation outrank every image. A reference outranks another only for the attribute it was given. Any attribute without an assigned reference follows the master.

Colour authority comes in three kinds. An open choice leaves colour to the brief. A palette study borrows a mood loosely. An exact palette fixes names, HEX values and proportions. When the user selects a palette by ID, such as a Sanzo Wada number from 001 to 348, use the record with that same ID from a swatch or file the user supplied or a collection the user authorized. Attach the matching image first only when the user approved it and the surface accepts image input. Upload nothing. Copy names, HEX values and material proportions exactly. Add the record's prompt recipe only when the user asks for it. When no record can be read, say so and leave colour open.

## 5. Lay out several subjects

State the count as a number, give each subject a zone, then say how they relate.

Synthetic example:

```text
Exactly three people at a market stall, left to right.
Left: an older man in a flat cap weighing apples on a brass scale, eyes on the needle.
Centre: a teenage girl behind the counter handing a paper bag across, smiling at the man.
Right: a toddler on tiptoe, one hand on the counter edge, staring up at the hanging lemons.
Eye level camera, stall fills the frame, overcast morning light.
```

Done when every figure has a position, an action and a gaze target.

## 6. Exact text

- Put every string in double quotes, spelled exactly as it must print.
- Give each string a position, a size rank and a lettering character.
- Add "no other text" when stray words would hurt the piece.
- Keep strings short. Split long copy into separate lines.
- Read the output letter by letter against the brief, including capitals and punctuation.

## 7. Edit in controlled turns

Each edit turn states the change, the protected context and the exclusion as three separate lines.

Synthetic example:

```text
Change: replace the ceramic mug on the desk with a tall glass of iced tea with a lemon slice.
Keep: everything else exactly as it is, including the laptop screen, the window light, the desk grain and the framing.
Exclude: new objects, new text and any change to the person.
```

- Make one change per turn, so a bad result traces to one cause.
- Compare each result with the approved master as well as the previous turn. Small drifts add up across turns.
- A mask guides where change happens. It does not guarantee untouched pixels elsewhere. Measure the result: matching dimensions, the pixel difference outside the masked area, and close crops of faces, text and edges.
- After two failed corrections, return to the master and rewrite the turn.

Done when the change is present and the protected region holds. Report it unchanged only when same-size lossless files, registered and decoded the same way, match exactly outside the edit. Apply a tolerance only when the user agrees to one, and report the result as within that tolerance. Otherwise, report a visual review.

## 8. Factual and optical constraints

- State the optics: lens feel, such as "wide angle close to the subject" or "long lens compression", depth of field, and one light direction that every shadow obeys.
- For facts a model may guess, such as a flag, a map, a label layout or a mechanism, supply a reference and name what it governs. Prose alone invites a plausible wrong answer.
- Give counts and orientation outright: "five keys on the ring", "chain on the bicycle's right side".
- Geometry the user must keep, such as logo proportions or a product outline, is confirmed by measuring the output.

## 9. Keep a set consistent

Write a fixed block for character, palette, lens and light. Paste it byte for byte into every prompt of the set and vary one sentence per image. Use the approved first image as the reference for the rest.

Synthetic example:

```text
Fixed: a red felt fox puppet with one bent ear and brass button eyes, standard lens look, soft window light from the right, muted sage and rust palette.
This image: the puppet reading a tiny newspaper on a park bench.
```

## 10. Run style trials

Hold subject, layout and text fixed. Vary one axis, such as medium, era or lighting, across three prompts. Name the deciding criterion first, for example "the headline stays legible at thumbnail size". Pick by that criterion and fold the winning phrase into the fixed block.

## 11. Critique before the next turn

Read the output against the brief in this order: intent, subject count, text letter by letter, each reference's authority, protected areas, light and shadow agreement, then mood. Turn each finding into one next turn written as Change, Keep and Exclude. Stop when the output meets the brief or the user says it is enough.

## Deliver

Give each prompt alone in its own code block. When the user asks for only the prompts, end at the last closing fence. Otherwise follow with the surface settings the user reported, then the checks from steps 7 and 11 that still need their eyes. Nothing is submitted.
