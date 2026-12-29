# Midjourney creation prompts

Use this playbook when the job is a new Midjourney image made from text, references or both. It produces prompts for the person to submit. Submission, spending and publication stay with the person.

## 1. Pin the brief

Write five lines before choosing any prompt words:

- **Task:** the artifact and where it will live. "Square album cover for a streaming thumbnail" decides more than "cool image".
- **Medium:** the physical or digital process, such as 35mm color negative, risograph print, cast bronze, gouache on cold-press paper or product render.
- **Intent:** what the viewer should feel or understand in one glance.
- **Action:** what the subject is doing at the captured instant. A verb gives pose, weight and gesture.
- **Pins:** any version, profile, style code, URL, template or palette the person named. These are copied exactly and never upgraded quietly.

Done when every line is filled from the brief or listed as one open question for the person.

## 2. Describe the scene in physical terms

Write the prompt as a picture someone could stage. Cover each layer the brief needs, in roughly this order.

- **Subject and action.** Give one clear subject one clear verb. "A beekeeper lifts a frame heavy with comb" beats "beekeeper, bees, honey".
- **Composition.** State framing distance, subject position, horizon height and where empty space sits. Name any space reserved for type, such as "open sky in the top third for a title".
- **Lens behavior.** Describe the optical effect. Long lens compression that stacks hills, shallow focus that melts the background, wide-angle bend at the frame edge, a slow shutter that streaks lanterns. A focal length helps only when the effect is also named.
- **Physical material.** Surfaces carry realism. Chalky limewash, oiled walnut, crazed glaze, wet slate, felted wool. Add wear where the story implies use.
- **Time and palette.** Hour, weather and season set the light. Then name colors by object, such as "ochre awnings, bottle-green shutters, a single vermilion door".

Done when a stranger could sketch the frame from the words alone.

## 3. Choose sparse or complex

**Sparse** prompts suit jobs where references or a profile carry the look, or where the person wants Midjourney's own interpretation. In a short prompt each word carries more weight, so cut adjectives that only repeat a mood.

**Complex** prompts suit jobs with several fixed relations: who stands where, what is lettered, which color sits on which object. Write them as short plain sentences, each holding one relation. Length carries information, never padding.

Done when every word either names something visible or controls how it looks.

## 4. Exclusions and lettering

- **Exclusions** go in `--no` as plain nouns, such as `--no watermark, crowd, lens flare`. Writing "no crowd" inside the prompt text names the crowd and invites it.
- **Lettering** goes in double quotes, exactly as it must read, with its placement and its role, such as `the word "OSTERIA" in tall gold serif capitals on the awning`. Keep each lettered phrase short. One headline plus one small line is a practical ceiling for a single pass.
- **Spelling** in the result is checked letter by letter. A near miss goes to a local edit of the lettering region, which keeps the rest of the frame intact.

Done when every exclusion is a plain noun in `--no`, and every lettered phrase sits in double quotes exactly as it must read, with its placement and role.

## 5. Select references and mode

Number every reference and give it one job.

1. **Image prompt.** A URL at the start of the prompt shapes content and composition. `--iw` sets how hard it pulls. Use it when the frame itself should echo the source.
2. **Style reference.** `--sref` with a URL or a code shapes look only: rendering, color handling and texture. It carries no subject. `--sw` sets its strength.
3. **Personalization profile.** `--profile` applies the person's trained taste. One or several codes may follow it.
4. **Subject reference.** Use only the route the compatibility note below allows for the pinned version.

When references disagree, write the arbitration into the brief, such as "image 1 governs layout, the style code governs surface, the text governs clothing". Drop any reference with no job.

**Mode.** `--raw` reduces Midjourney's house styling and reads the prompt more literally. Choose it for product, documentary and lettering jobs. Leave it off when the person wants an interpretive, painterly default.

Done when each reference has exactly one stated authority.

## 6. Write the control suffix

Parameters go at the very end, after all prose, in a stable order the person can scan:

```text
[image URLs] [scene prose] --ar W:H --raw --stylize N --chaos N --no X, Y --sref CODE-or-URL --sw N --profile CODE CODE --v N
```

- Include only the parameters the job needs.
- Check every parameter's spelling and range against the [Midjourney parameter list](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List) for the selected surface. A parameter that surface lacks is removed and named to the person.
- After submission, the person reads the loaded prompt shown with the job. When it differs from what was written, the loaded version is the record.

## 7. Keep exact strings exact

Copy profile codes, style codes, URLs and seeds byte for byte from the person's message. Keep their order and spacing. A URL stays full length, two codes stay two codes, and a named code is never swapped for a similar one.

A job made with `--sref random` resolves to a real code. Read that resolved code from the finished job and store it beside the image. The word "random" reproduces nothing.

## 8. Wada palette recipe (only when requested)

Use this only when the person asks for a Sanzo Wada combination. First name which of three jobs it is:

- **Palette study:** the combination inspires, and loose interpretation is welcome.
- **Exact palette:** names, HEX values and proportions hold as published.
- **Open color choice:** no Wada recipe. Choose colors in the prose as in section 2.

For a study or an exact palette:

1. Take the palette ID the person chose, such as a Sanzo Wada number from 001 to 348. Use the record with that ID from a swatch or file the person supplied or a collection they authorized.
2. Copy its prompt recipe, every color name and every HEX value exactly. Keep the approved material proportions as written.
3. When the person has approved an image URL with the same ID for the image-prompt method, place that URL first in the prompt. Upload nothing.
4. When the record cannot be read, stop and name what is missing. Colors come only from the record.

## 9. Batch variations

Vary one axis per batch so the person sees what changed: lens, hour, palette or composition. Permutation braces such as `{dawn, noon, dusk}` expand one prompt into several jobs, and each job spends. List the expanded set with its job count first. Submitting more than one job runs only through a [batch](engine-translation.md) the person authorizes for that set.

## 10. Preserve the person's template

When the person supplies a template, fill its slots and leave everything else as written: wording, order, punctuation, capitalization and parameter block. A slot the brief cannot fill stays visibly empty and becomes a question.

## Compatibility note (checked 28 December 2026)

Creation fundamentals in this playbook hold across releases. These differences change how a prompt is written or routed:

- V9 accepts longer wording than V8.2. Write only what the image needs on either.
- Earlier V8.x may condense a long submission. Read the loaded prompt before trusting the result.
- Tiling with `--tile` is a creation feature and is unavailable inside Edit.
- An explicit V7 subject reference uses Omni Reference (`--oref` with `--ow`). Keep Omni to that V7 case. It does not stand in for modern Edit or older character modes.
- A version pinned with `--v` stays pinned. A newer version is offered only as an option.

The documentation describes documented operations. Whether the person's account and surface show a feature is live access, confirmed only by what they see.

## Synthetic examples

Every example below is invented for this playbook.

**Sparse, look carried by a style code** (synthetic code)

```text
a lighthouse keeper's daughter rows into fog at first light --ar 3:2 --sref 2207815093 --sw 300 --stylize 150
```

**Complex, fixed relations and lettering**

```text
Poster for a night market. A cook tosses noodles over a roaring wok, flames lighting her face from below. Low camera at counter height, the wok in the lower third, steam rising into a dark top third. Wide lens with slight barrel bend at the edges. Wet cobblestones reflect strings of paper lanterns. Palette of sodium orange, soot black and jade green on the wok handle. The words "LATE FIRE" in heavy condensed white capitals across the top. --ar 2:3 --raw --stylize 50 --no watermark, extra text, logos
```

**Product still with material and lens control**

```text
studio photograph of a hand-thrown stoneware teapot with a crawling ash glaze, matte charcoal body, pale celadon pooling at the foot. 90mm macro behavior, focus on the spout tip, handle softly out of focus. Single window light from camera left, raking across the glaze, a linen cloth underneath. --ar 4:5 --raw --stylize 25
```

**Two profiles and a style URL, strings preserved** (synthetic codes and URL)

```text
a cartographer sketches a coastline at a candlelit desk, ink still wet --ar 16:9 --sref https://example.com/refs/inkwash-07.png --sw 150 --profile [approved profile codes] --stylize 400
```

**Exact palette shape** (synthetic ID 117. Replace each bracket with a value from the matching record the person supplied or authorized. Submit nothing while a bracket remains. Drop the first bracket and `--iw 1` unless the person approved an image URL.)

```text
[approved image URL for 117] [prompt recipe from record 117] a ceramic studio at noon, glazed tiles drying on racks, colors held to [name 1 HEX 1] [name 2 HEX 2] [name 3 HEX 3] in the approved proportions --ar 3:2 --iw 1
```

**Batch along one axis**

```text
a fox crosses a frozen river, telephoto compression, {pink dawn, flat white noon, blue dusk} --ar 16:9 --stylize 100
```

## Before handing over

Confirm each line:

- Every pinned string matches the person's message character for character.
- Each reference has one stated job.
- Lettering sits in double quotes with its placement.
- Every parameter appears in the selected surface's parameter list.
- A batch is listed in full with its job count.

To save these as reusable checks for a prompt set, use [checks](../references/prompt-checks.md). Saving is optional and happens only when the person asks.
