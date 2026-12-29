# Adapt a prompt across families

Use this playbook when one visual goal already has a brief and must run in a different image or video family. Each family receives direction in its own way, so rewrite the brief in that family's native form instead of translating it word for word. Source notes and dates sit in [evidence](../references/engines.md).

Write prompts only. Submit nothing.

## Steps

1. **Write the goal card once.** List the intent, the must-keep items (exact text, subject count, aspect, palette), each reference with its authority, and any user preset copied exactly. Done when every must-keep item can be confirmed by looking.
2. **Take one family.** Adapt for the family the user named. Prepare several only when the user asks for a comparison. An explicit release pin stands.
3. **Choose the input strategy.** Text only, references with roles, a source still, or a selection on an existing image. Use the strategy given for that family below.
4. **Write the native prompt.** Start from the family's micro-prompt and carry every must-keep item into it.
5. **Attach the peculiar check.** Each family below names the failure most likely in that situation and the check that catches it. Done when the check sits beside the prompt.
6. **Deliver.** Give the prompt alone in a code block, then the settings the user reported seeing, then the check. Surface specifics nobody has confirmed stay marked unknown.

## Synthetic goal used below

A ceramic teapot shaped like a sleeping fox, curled on a linen tablecloth, soft morning light from a window on the left, and a small folded card beside it reading "Kitsune Tea House". Square still. The motion version adds steam rising from the spout and a slow push toward the teapot.

## Image families

### Gemini image

Input strategy: conversational. Send the first prompt, then refine in plain follow-up messages and attach a reference with the turn that needs it. Inspect which model and surface the user has, since editing behaviour differs between them.

```text
Photograph a ceramic teapot shaped like a sleeping fox, curled on a linen tablecloth, soft morning light from a window on the left. Beside it stands a small folded card that reads "Kitsune Tea House". Square frame, close and calm.
```

Peculiar failure: a follow-up asking for one fix quietly reworks the whole scene. Check: compare each turn with the first accepted image, card text included.

### Seedream

Input strategy: a reference plus an edit instruction, relying on its edit continuity for a series. Continuity is a stated aim, not a guarantee.

```text
Keep the fox teapot, the tablecloth and the light from the reference. Change only the card text to "Kitsune Tea House", printed in small dark serif letters.
```

Peculiar failure: the teapot's face or glaze shifts between edits. Check: set before and after side by side and compare the eyes, the ears and the glaze crackle.

### FLUX

Input strategy: multiple input references, each with one job, written as description. Verify how many references the user's surface accepts.

```text
The teapot's shape and glaze come from image 1. The tablecloth weave comes from image 2. Show the teapot curled on that tablecloth in soft window light from the left, with a folded card reading "Kitsune Tea House". Square.
```

Peculiar failure: references blend, and the tablecloth weave migrates onto the glaze. Check: each attribute appears only where its reference was assigned.

### Ideogram

Input strategy: plain text or structured authoring, one or the other. Protect the copy from prompt expansion. Turn expansion off where the surface offers that, and read the prompt the surface actually used.

```text
A small folded tent card on a linen tablecloth reads "Kitsune Tea House" in clean serif lettering. Behind it rests a ceramic teapot shaped like a sleeping fox. Soft morning light. Square.
```

Peculiar failure: expansion rewrites or decorates the quoted name. Check: compare the used prompt and the rendered card letter by letter.

### Adobe Firefly

Input strategy: an explicit selection on an existing photo for a local generative edit. Describe only what belongs inside the selection. Confirm the behaviour of the user's current app.

```text
small folded white card with "Kitsune Tea House" in dark serif letters
```

Peculiar failure: describing the whole scene inside the selection plants a second teapot. Check: inspect the selection edge and confirm nothing outside it changed.

### Imagen

Input strategy: text only, composed as subject, then context, then style. Confirm the model is still current on the user's surface.

```text
A ceramic teapot shaped like a sleeping fox, resting on a linen tablecloth in a sunlit kitchen, morning light from the left, soft focus background, warm natural photograph. A small card beside it reads "Kitsune Tea House".
```

Peculiar failure: the card garbles as the printed phrase grows. Check: read the card, and if it fails, ask the user before shortening the copy.

### Recraft

Input strategy: a flat illustration first, then SVG conversion through its vectorizer when the user needs a scalable file.

```text
Flat vector illustration of a curled sleeping fox teapot on a simple tablecloth, limited palette of rust, cream and sage, clean shapes, small card reading "Kitsune Tea House".
```

Peculiar failure: the SVG looks right but holds thousands of tiny paths or an embedded raster. Check: open the file and inspect path count, closed shapes, and whether the lettering survived as clean outlines.

### Midjourney

Input strategy: short visual prose. A style reference carries the look, never the subject. Creation and the Editor are separate routes. When editing, name which model performs the edit and confirm what the Editor supports there, since tiling is unavailable with edit. Read back the loaded prompt and parameters on the user's surface.

Compatibility note, checked 28 December 2026: an image created with V9 is currently edited by the V8.2 Edit Model. V9 accepts longer wording, so write what the image needs and stop. Earlier V8 releases may condense a long submission.

```text
sleeping fox teapot in pale celadon ceramic, curled on rumpled linen, soft morning window light, small folded card reading "Kitsune Tea House", quiet kitchen still life
```

Peculiar failure: the style reference leaks its own subject, such as a cat, into the scene. Check: only the look transferred. Keep the resolved style code from any random job the user liked.

## Motion families

Start motion from the approved still where the family accepts one, so the look is already settled.

### Veo

Input strategy: text, with the still as a starting image where the surface accepts it. Describe subject, action, camera, light and sound. Controls differ by release, so list only those the user sees.

```text
Morning kitchen. Thin steam curls from the spout of a sleeping fox teapot. The camera pushes in slowly and steadily. The card stays still and legible. Quiet room tone and a faint kettle hiss.
```

Peculiar failure: an unrequested cut or a second camera move. Check: one continuous shot, one move, and a legible card in the last frame.

### Runway

Input strategy: the approved still as the source frame, with a prompt that describes motion only. Confirm the model, the duration and the source still limits.

```text
Steam rises gently from the spout. The camera pushes in slowly. Everything else holds still.
```

Peculiar failure: re-describing the scene makes it redraw the teapot. Check: the first frame matches the still.

### Kling

Input strategy: the public app lists media inputs, but exact operation documents were unreadable. Treat specifics as unknown and use the plainest image to video route the user can see.

```text
Slow push toward the fox teapot. Soft steam drifts up from the spout. The scene stays calm and unchanged.
```

Peculiar failure: an unconfirmed setting, such as length or motion strength, shapes the result. Check: record what the surface actually accepted before judging the clip.

### Seedance

Input strategy: references with roles. One carries the subject, one the camera movement, one the sound. Expect no later release to behave the same.

```text
Subject from image 1: the fox teapot on linen. Camera movement from video 1: a slow push in. Sound mood from audio 1. Steam rises from the spout.
```

Peculiar failure: the camera reference's own subject leaks into the shot. Check: only the movement transferred.

### Midjourney Video

Input strategy: start from a selected Midjourney image or an uploaded still, then describe the motion.

```text
steam curling upward from the spout, gentle slow push in, calm morning light
```

Peculiar failure: the card's letters warp as the frame moves. Check: step through the frames and read the card in each one.
