# Seedance 2.5 optimizer forms

Working forms for the [optimizer procedure](seedance.md#optimizer-procedure). They are written for this kit. The publisher's own `sd25-pe` optimizer text is not bundled here because its redistribution terms could not be verified; if you want that wording, get it from the publisher's documentation.

## Ground rules

- Read the whole brief before writing. Keep who appears, how many, who owns what, what happens in what order, and how it ends.
- One request, one primary task: generation, a localized edit, or an extension. Split anything else into a sequence of prompts with a stated handoff.
- Every readable asset gets one job. An asset you do not use is listed as unused, so a later rewrite cannot quietly bring it back.
- Describe what can be seen and heard. Do not claim detail from an attachment you could not open.
- Return one best prompt unless the user asked for options. Controls such as duration, ratio and resolution go beside the prompt, not inside it.

## Input states

| State | What to do |
|---|---|
| Text only | Write a text-to-video prompt. Do not invent references. |
| References named but not attached | Keep the user's labels exactly. Write roles from their description and say the assets were not seen. |
| Assets readable | Inspect each one. Note size, length and content before assigning roles. |
| Assets attached but unreadable here | Keep labels, ask for a short description of anything role-critical, and avoid appearance claims. |

Before choosing a task, check source dimensions and duration where the surface exposes them. An edit or extension usually inherits the source's ratio and timing; a new generation guided by a reference video does not have to.

## Asset map

Fill one row per asset, in upload order.

| Label | Role | Borrow | Do not borrow |
|---|---|---|---|
| Image 1 | Lead character | Face, hair, outfit | Background, lighting |
| Image 2 | Location | Room layout, window light | Any people in frame |
| Video 1 | Camera reference | Push-in speed and height | Subject, colour grade |
| Audio 1 | Score | Tempo and mood | Lyrics |

Unused: list each label with a one-line reason.

Rules for the map:
- The user's own mapping wins over your guess. When you guess, say how confident you are.
- One single-person reference defines one character, never two at once.
- With several subjects, define each subject once near the top, then say which scene each one enters and where they stand relative to the others.

## Task forms

Replace the bracketed parts. Drop any line the brief does not need.

**Generation**
```text
[Subject, with asset labels] in [setting]. [Ordered actions, one clause each]. Camera: [move, framing, speed]. Light: [source and quality]. Sound: [ambience, music, exact dialogue with speaker]. Ends on [final visible state].
```

**Localized edit (visual or audio)**
```text
In [master video label], change only [element] during [time range or event] to [new state]. Keep everything else unchanged, including [faces, motion, dialogue or soundtrack to protect].
```

**Extension**
```text
Continue [master video label] [forward from its last frame | backward from its first frame]. At the join, match [position, motion direction, sound]. The new segment shows [ordered events] and ends on [state].
```

**Keyframes, storyboards and blockout**
- First frame plus references: the first frame fixes the opening composition; the references supply identity or style only.
- First and last frame: describe the motion that connects them; do not restate either frame in detail.
- Ordered keyframes: number them and give the event that carries the shot from each to the next.
- Storyboard grid: treat panels as a sequence guide, not as hard frames. Name the reading order.
- Blockout: say whether it is rough (positions and timing only) or fine (also framing and pose), and what the final render should add.

**Long or segmented sequences**
- Break the story into segments that each fit the surface's maximum length.
- Give every segment the same character and location definitions, then only its own events.
- State the join: last state of one segment is the first state of the next.
- If the user sets a target length, follow it over any default; do not invent timestamps the user did not give.

## Performance, camera and sound

- Turn feelings into visible behaviour: "she hesitates, glances at the door, then sits" rather than "she feels unsure".
- Name one camera move per shot, with direction and pace. Add lens or height only when it matters.
- Dialogue: quote it exactly, name the speaker and where they are in frame, and say when they speak. Add language or accent only if the user did.
- Products and processes: show each physical step in causal order, with who is holding what.

## Output form

```text
Prompt:
[clean prompt]

Settings (outside the prompt):
[task, ratio, duration, resolution, asset roles as the surface asks for them]

Notes:
[unseen assets, assumptions, conflicts between the brief and the surface]
```

## Final check

- Same people, count, order of events and ending as the brief.
- Every asset has one role and one exclusion; unused assets are listed.
- One primary task; controls sit outside the prompt.
- No detail claimed from an asset you could not see.
- Dialogue, speaker and language are exactly as given.
- Nothing irrelevant added just to fill a template.
