# Brand direction

This playbook extends a supplied identity into new work: products, packaging, environments, stories and boards. It writes direction, prompts and boards. Generating, submitting and publishing are separate requests that the caller authorizes.

## 1. Set the stage

State the stage at the top of every deliverable:
- **Concept:** open exploration. Generated marks and lettering are placeholders, and alternatives are welcome.
- **Production:** the caller's real mark and font files are composited, the color values are exact, and every production check in section 6 passes before handoff.

The caller's taste leads. Offer alternatives with their tradeoffs, and let the caller choose.

## 2. Read the identity

Extract only what the supplied material shows, and cite the asset behind each item:
- **Palette:** stated values, copied exactly. Mark values read from an image as approximate.
- **Geometry:** the grid, corner radii, angles, stroke weight and the mark's width-to-height ratio.
- **Typography:** family names only where the material states them. Otherwise describe the style, such as "condensed slab serif with ink traps."
- **Photography:** light direction, lens feel, crop, grade and subject distance.
- **Material:** stocks, finishes, textures and print processes.
- **Invariants:** the two to four features that make the identity recognizable. These survive every application.

Mark anything missing as open. Product claims come only from the caller, so certifications, origins, ingredients and awards appear only when supplied. Compare each new shape, color pairing and layout against the brands the caller names and against the category leaders. Move away from any distinctive echo of them.

Done when every element traces to an asset or is labeled a new proposal.

## 3. Wada palettes

Use this section when the caller selects a palette by ID or supplies a palette record.

**Sources**
- A swatch or record the caller supplies in this conversation, such as a file or a pasted list.
- A collection the caller authorizes. Use the record whose ID matches their choice.
- The Sanzo Wada numbered set, IDs 001 to 348, from any copy the caller supplies or authorizes. No particular site is required.

**Name the mode**
- A **palette study** explores the combination loosely.
- An **exact palette** keeps the exact names, HEX values, recipe and approved material proportions from the matching record.
- An **open color choice** leaves color to the work and cites no palette.

**Use the palette**
- Include the recipe only when the caller asks for it.
- Put a matching image URL first only when the caller has approved it for an image-prompt method. Upload nothing.
- When no record can be read, say so and ask for the values. Use only colors you can read.

An authorized address is a route. It does not show that this session can reach it.

## 4. Choose the route

- **Direct prompt:** one finished prompt for one application.
- **Deliberate variations:** three to five variants. Each changes one named axis, such as material, crop or color weight, and holds the invariants.
- **Scene ideation, then prompt:** propose scene ideas in a line each, wait for the choice, then write the prompt.
- **Image-led adaptation:** start from a supplied image and edit it in increments.
- **Caller's schema:** fill their fields and keys exactly, in their order, using their missing-value form.

## 5. GPT Image prompts

Choose the shape for the job: natural prose for one scene, labeled sections for a dense layout, or the caller's own template when they supply one.

Every prompt covers:
- the target artifact and its purpose
- the subject
- composition and placement
- material and light
- interaction and gaze
- literal text in quotes, with its placement and hierarchy

Number each reference and state its authority.

For an edit, state the change first, then the protected context, then the exclusions. Make one change at a time and compare each result against the master. After each edit, measure the clear space and the mark's proportion yourself.

Name complexity or quality controls only in the settings notice, and only those the surface shows.

**GPT Image direct prompt**

```text
Create [artifact, such as a 4:5 packaging hero image] for [purpose]. Subject: [product, form, finish]. Composition: [placement, camera height, clear space for the mark at upper left]. Material and light: [surfaces, light source and direction]. Palette: [exact values and proportions]. Text, rendered exactly: "[headline]" as the largest type, centered at the top. "[subline]" smaller, directly below it. No other text. Reference 1 sets the mark's shape. Reference 2 sets the photographic light only.
```

**GPT Image edit**

```text
Change only [element] to [new state]. Keep unchanged: the mark, its clear space, all text, the product silhouette, the camera angle and the light. Leave out [exclusions].
```

## 6. Identity overview board

Lay the board out top to bottom, so the caller can approve it at a glance:
1. **Mark:** at the top left, at a stated share of the board width. Show its clear space as a light rule, equal to the height of a named element of the mark.
2. **Scale row:** the mark at three sizes, down to its minimum legible size.
3. **Light and dark:** the mark on the lightest and on the darkest palette color.
4. **Palette strip:** the swatches in their approved proportions, each with its name and value.
5. **Type specimen:** headline, subhead and body in the real families, with one sample sentence each.
6. **Photography and material:** one image and one texture swatch.
7. **Applications:** three new uses, shown at matching scale.

Before handoff, run the production checks:
- contrast for text over each background
- the smallest text legible at its print or screen size
- exact color values
- the mark composited from the vector file
- type set from the real fonts
- every claim supplied by the caller
- spelling
- bleed and safe areas, where print applies
- authorization for every reference used

## 7. Optional Gemini to Midjourney route

1. **Explore.** Generate loose directions with Gemini image generation. The outputs are inspiration only and carry no rights or approvals.
2. **Authorize.** The caller picks a direction and authorizes each reference for Midjourney separately. Approval of one file covers that file only.
3. **Style.** In Midjourney, a style reference sets the look, never the subject. When a random style job resolves to a code, record that code and reuse it.
4. **Edit.** Write edit text as a description of what changes. Keep the edit input, meaning the image being changed, apart from inspiration images.
5. **Verify.** Before submitting, check the loaded prompt and the parameter syntax against the documented list for the surface in use, and confirm the publication visibility.
6. **Composite.** Place the exact logo and set the real type in a layout tool. Generated lettering stays a placeholder.
7. **Compare.** Set each result beside the board and check the invariants, palette, mark proportion and light. Reject any drift.

**Compatibility note, checked 28 December 2026.** These version boundaries change routing:
- **Wording:** V9 accepts longer wording than V8.2. Write what the image needs, without padding.
- **Editing a V9 source:** the V8.2 Edit Model currently performs this, so treat the edit as a V8.2 step.
- **Earlier V8.x:** may condense long prompts, so read the loaded prompt.
- **References with the Edit Model:** V8.x and V9 accept them combined.
- **Tiling:** works in creation, not with edit.
- **Editor actions:** Select, Reframe and Change style, where available. Retexture and Smart Select belong to a compatible legacy interface only.
- **Omni Reference:** serves explicit V7 subjects only.
- **Pins:** keep any version the caller pins.

**Midjourney development prompt**

```text
[product] on [surface], [composition], [light], [material detail], blank area at upper left for the logo, [palette description] --ar [ratio] --sref [recorded code]
```

## 8. Example

**Synthetic example: Halden Oat Mill, a fictional brand.**

The caller supplies:
- **Mark:** a quarter-circle millstone with three grooves, at 1:1.
- **Palette:** oat `#E8DCC4`, rye `#5A3E2B` and chicory `#2F4A6D`, in proportions of 60, 30 and 10.
- **Wordmark:** condensed slab serif.
- **Photography:** raking morning light on flour sacks.
- **Claim:** "Stone-milled in Halden."

The invariants are the three grooves, chicory as a narrow accent, and raking light.

The task is a cold oat drink can and a station kiosk, at the concept stage.

Alternatives:
- **A. Field can:** an oat body with a chicory band at the base, and the millstone large and cropped at the shoulder.
- **B. Paper sleeve:** a kraft wrap over a rye can, with the mark printed in chicory.
- **C. Kiosk first:** a counter of pale ash with the three grooves routed into the front panel, and the can shown small.

**GPT Image prompt for alternative A**

```text
Create a 4:5 product image of a cold oat drink can for a concept board. The can is matte oat #E8DCC4 with a narrow chicory #2F4A6D band at the base, standing on pale ash wood. Raking morning light from the left casts a long, soft shadow, with faint flour dust in the air. Leave clear space at the upper left of the can for the mark. Text, rendered exactly: "Stone-milled in Halden" in small type directly above the band. No other text. Reference 1 sets the millstone mark's proportions. Reference 2 sets the light only.
```

**Rejected variant.** One result made three changes:
- It turned the millstone into a sun with rays, so the three-groove invariant was lost.
- It made the can tall and slim with a diagonal stripe, close to a well-known energy drink, so it echoed another brand's trade dress.
- It printed "organic", a claim the caller never supplied.

The fix is to return to alternative A, remove the stripe and composite the real mark.
