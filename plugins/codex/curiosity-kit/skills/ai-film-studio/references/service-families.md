# Service families

Pages reviewed 28 December 2026. Nothing here was tested on a service. "Published" means the linked company page says it. "Direction" is this studio's working advice. Anything else is unknown until you see it on the surface you will use.

Read this after the shot is directed. Read it before its prompt is adapted, and before any tool in this session makes or checks a still, clip or sound. For shot types, use [shot modes](../playbooks/shot-modes.md). For routes, spending and queued jobs, use [produce](../playbooks/produce.md).

## Tools in this session

The tools working with you may be able to make or check media themselves. Use a real ability when it answers a question the director has and the user has authorized that use. Each row is a lead to check. It is not a promise, and no tool is required.

| Tool | May offer |
|---|---|
| Codex | image generation, audio generation, image inspection, inspection of video with its sound |
| Claude Code | image inspection |
| Antigravity | image, video or music creation |
| A multimodal reviewer | image inspection, hearing sound |

What a tool offers depends on the client, account and settings in use today. Choose by the ability you observed, never by a model version. Record the client and what it displays.

### What each kind of access settles

| Access | Settles | Leaves open |
|---|---|---|
| One still | Appearance, positions, framing and text in that frame | Movement, timing, sound |
| Sampled frames | The pose at each sampled frame | What happens between samples, sound |
| Moving video | Motion, timing and continuity across the range it played | Sound, unless it also reports hearing the track |
| Hearing | Words, voice, sound events and their times | What is on screen, whose mouth moved |
| Waveform | Loudness, and when sound starts and stops | Words, whose voice, what made the sound |
| Generating | Nothing about existing work. It makes a new candidate | Approval. The candidate stays unreviewed until checked |

Sync between a mouth and a line needs picture and sound in one pass, from one tool or from a person playing the clip.

### Check the tool before you rely on it

On the client you will use, find out by trying:

- whether the tool appears and is enabled for this account
- what it sees of an attachment: the whole clip playing, sampled frames, or one still
- whether it hears the sound track or only sees picture
- its limits: length, file size, formats, frame rate, cost, and whether attaching sends the file to an outside service

Probe with a small approved item whose answer you already know. For example, ask it for a clip's duration and to quote the spoken line, without giving the line. A tool that cannot report what it received has not shown that it received it. Ask the user only when an answer changes an action they authorized. Examples are a probe that would spend, upload, or send a person's face or voice to a new service.

### Making media with a tool

An image, sound, video or music made by a tool is external generation. It needs the user's grant, with its spend and count, as set out in the [skill's grants](../SKILL.md). Music from a tool is a score service under the same rule. Check the tool's rules on age, likeness, voice and use first, as listed at the end of this file. A tool that makes images can draft a first-frame candidate. Any generated still or clip is a candidate and replaces nothing until the director approves it. Bind a kept clip as a take; follow [media ledger](media-ledger.md) for the exact command.

### Hand off a check

Each handoff has one owner, the person or session that sends it, receives the answer and records it. The owner:

1. Picks the tool by what the question needs: picture, sound, or both at once.
2. Sends only approved media to a tool approved for it, cut to the frames in question, with the interval written out.
3. Writes the expected findings first and keeps them out of the request.
4. Has the tool prove its access before it judges.
5. Records each answer as observed by that tool, and each unanswered question as unchecked.

The receiving tool reads and reports. It edits, shares, regenerates and reruns nothing. After a timeout or an empty reply, look for any output before deciding on a new attempt, and count that attempt against the grant. A refusal is reported, not sent to another tool. Unknown is never a pass.

Keep the user's chosen service and route. Use a tool to make or check what that route needs. Picking a different generator because its sample looks nicer is a change of service, and that stays the director's decision.

### Example: picture and sound check different things

A take of the clock-shop beat below raises one question: does her stop answer the end of his line? At 24 fps the range to check is [48, 102), frames 48 through 101, from 2.000 s up to 4.250 s.

- A tool that hears the clip reports his line ending at about 3.5 s. It cannot see her hands.
- A tool that inspects stills shows her hands at rest on frames 84 and 101, lips closed. It cannot show that the hands stayed still between those frames, or when he stopped speaking.
- A waveform shows sound stopping near 3.5 s. It cannot show that the sound was his voice.

None of these settles the stop. Use a tool whose probe shows it plays this range and hears its track, if the user authorized that tool for this clip. Otherwise mark the timing pending and have the director play the range.

Expected findings, kept by the owner: his line ends near frame 84, her hands stop on frame 84, her lips stay closed throughout, and her eyes stay on the screw through frame 101.

```text
Check the attached clip. Change nothing and send it nowhere.

The clip runs at 24 fps. Its first frame is frame 48 of the shot and its last is frame 101. A man speaks one line. A woman at a workbench is working a screw.

First report what you received: the duration, whether you watched it play or saw separate frames, and whether you heard a sound track. Quote the man's line as you hear it.

Then answer each question with a shot frame number:
1. When does his line end?
2. When do her hands stop?
3. Do her lips stay closed for the whole clip?
4. Do her eyes stay on the screw from the moment her hands stop to the end?

Answer only what your access lets you see or hear. Write "unchecked" for the rest.
```

## Start from what you hold

| Input | It settles | The prompt carries |
|---|---|---|
| Text only | Nothing | Everything: people, room, positions, light, action, sound |
| Approved first frame | Appearance, positions, light, lens | Movement, timing, sound |
| Several reference images | Identity and design | A role for each image, plus viewpoint and action |
| Recorded performances | Timing, face, voice | Little text. Direct the actor instead |
| Drawn blockout | Positions, path, timing | Final appearance, and removal of guide marks |
| Approved take | Nearly everything | One change, its time range, and what stays |

Keep one full master per shot. Each shorter version is cut from it, so a lock missing from a motion prompt still exists somewhere.

## The beat used below

Tamsin repairs clocks. Dov has brought one in. She is about to open it when he says who last wound it. She stops, then puts the tool down.

At 24 fps, using zero-based half-open frames:

| Frames | Seconds | Event |
|---|---|---|
| [0, 48) | 0.0 to 2.0 | Blade settles in the screw slot |
| [48, 84) | 2.0 to 3.5 | Dov speaks |
| [84, 102) | 3.5 to 4.25 | Her hands stop. Eyes stay on the screw |
| [102, 144) | 4.25 to 6.0 | Tool goes down. She looks up at him |

The last included frame is 143. The 18-frame pause is the shot. If a surface cannot make 6 seconds and the cut is still open, split at frame 84: his line, then her listening. Keep the speech at its own pace.

## Portable master, text only

The headings follow the default block names in [project format](project-format.md).

```text
[scene_context]
A clock repair shop on a wet afternoon. A customer names the last person to wind the clock just as the repairer is about to open it.
[references]
@Tamsin: woman in her fifties, cropped grey hair, brown canvas apron, brass loupe pushed up on her forehead.
@Dov: man in his thirties, black curly hair, wet green raincoat.
@MantelClock: walnut mantel clock, white dial, one brass screw in the back plate.
@Screwdriver: short steel blade, red wooden handle.
[location_map]
@ClockShop: narrow shop with a workbench between the two people. The street window is at frame right. The camera stays at the near end of the bench.
[first_frame]
@Tamsin stands frame left, 0.4 m from the bench, eyes on the screw, @Screwdriver in her right hand. @Dov stands frame right, 0.6 m from the bench, eyes on her hands. @MantelClock sits on the bench between them, back plate toward @Tamsin.
[format]
One continuous shot, two people from the waist up.
[optics]
Normal lens, both faces readable, shop shelves slightly soft.
[camera]
Locked at bench-top eye level.
[action]
0.0-2.0 s: @Tamsin settles the blade in the screw slot.
2.0-3.5 s: @Dov speaks. Her wrist begins to turn.
3.5-4.25 s: Her hands stop. Her eyes stay on the screw.
4.25-6.0 s: She lays @Screwdriver on the bench, then looks up at @Dov.
[physics]
The blade stays seated until she lifts it. The clock stays planted on the bench.
[lighting]
Overcast daylight from the street window at frame right.
[audio]
@Dov, low dry voice: "My brother wound it last." @Tamsin is silent, lips closed. Clock tick, light rain on glass, wood tapping wood as the handle lands.
[acting]
@Tamsin: precise hands, guarded face; the news reaches her hands before her eyes. @Dov: says it lightly, then waits with his lips closed.
[style]
Naturalistic live action, muted greens and browns.
[quality]
Natural skin texture, stable hands, steady wood grain.
[constraints]
Exactly two people, one clock and one screwdriver. Each person keeps their side of the bench.
[technical]
16:9, 24 fps, 6.0 s
```

## Runway

**Published:** The [image-to-video guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) lets the supplied frame establish appearance while the prompt directs movement.

**Direction:** Approve the frame first. Its blade must already be near the slot, because a wrong starting pose costs you the opening beat.

Input: one approved first frame.

```text
The camera stays locked. The woman settles the screwdriver blade into the screw and starts to turn her wrist. The man says quietly, "My brother wound it last." Her hands stop. For a moment only her breathing moves, her eyes still on the screw. Then she lays the screwdriver on the bench and looks up at him. He waits with his lips closed.
```

If the surface makes no speech, replace the quoted sentence with "The man speaks one short sentence" and add the locked voice in the edit.

**Reverse case:** When the frame is wrong, fix the frame. Redescribing her apron in the motion prompt gives the model two competing sources.

## Two performers, recorded apart

**Published:** Runway's [Act-Two dialogue page](https://help.runwayml.com/hc/en-us/articles/41748090660499-Creating-Multi-Character-Dialogues-with-Act-Two) shows isolated performances over a common background.

**Direction:** Use one approved two-person frame as the shared plate. Record both people for the full 6 seconds against the same start mark. Play the locked line to the listener so her pause answers something real. These cards direct the recorded actors.

Input: Tamsin's performance recording.

```text
TAMSIN, silent, 6.0 s. Framed from the waist up, eyeline down to the screw.
Work the screw until you hear the line. Let it finish. Stop your hands first and keep your eyes down for a short breath. Put the tool down, then find his face, to your left. Keep your lips closed throughout.
```

Input: Dov's performance recording.

```text
DOV, one line, 6.0 s. Framed from the waist up, eyeline on her hands, to your right.
Watch her work for two seconds. Say, "My brother wound it last," as if it were a small thing. Then wait. Keep watching her hands until she looks up, and meet her eyes.
```

After reassembly, play it at speed and check:

- each voice belongs to the right mouth, and any overlap is intended
- the silent listener's mouth stays closed
- the two eyelines meet after frame 102
- mask edges hold along the bench, the sleeves and the clock
- grain, light and focus match across the join

**Reverse case:** Isolation suits this beat because the bench separates them and only Tamsin touches the clock. If Dov took the clock from her, film the contact as one shared shot, or cut at the contact. Two separate recordings cannot prove one object changed hands.

## Seedance

**Published:** ByteDance's [Seedance 2.5 page](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) documents time-directed changes and flexible reference use.

**Direction:** The version matters here because the reference syntax changes. Selecting the dated `seedance-2.5` profile in [targets](../assets/targets.json) writes image slots as `@Image` plus a number. It covers images only. Attach video or audio by hand, and name it with the token the live surface shows.

Give every image one job. Keep this upload list beside the prompt, not inside it: 1 Tamsin, 2 Dov, 3 clock, 4 screwdriver, 5 shop.

Input: five reference images.

```text
@Image 1 is the repairer's face, hair and apron. @Image 2 is the customer's face, hair and raincoat. @Image 3 is the clock. @Image 4 is the screwdriver. @Image 5 is the shop's layout and materials. Take the viewpoint, poses and framing from this text.

One locked shot from the near end of the bench. The repairer stands frame left, the customer frame right, the clock between them with its back plate toward her. Overcast daylight from the window at frame right.

0.0-2.0 s: The repairer settles the screwdriver blade in the back-plate screw.
2.0-3.5 s: The customer says in a low dry voice, "My brother wound it last."
3.5-4.25 s: Her hands stop. Her eyes stay on the screw.
4.25-6.0 s: She lays the screwdriver down, then looks up at him. He waits, lips closed.

Exactly two people, one clock, one screwdriver. Sound: clock tick, light rain, the handle touching wood.
```

**Reverse case:** Swap images 1 and 2 and you can get a handsome clip with the wrong person speaking. Compare the live slot order with the upload list before sending, then compare faces with the references afterward.

## Google Flow and Veo

**Published:** Google's [Flow tips](https://blog.google/innovation-and-ai/products/flow-video-tips/) describe reusable ingredients.

**Boundary:** That page is about Flow. It does not establish what a Veo control offers in another app or an API. Record the surface and the model name it displays.

**Direction:** Make clean, single-subject ingredients and reuse the same files across the scene. Name each subject by a visible trait, so the text and the picture point to the same person.

Input: ingredient images of both people, the clock and the shop.

```text
In the narrow clock shop, the grey-haired repairer in the canvas apron stands at the left of the workbench, and the curly-haired customer in the wet green raincoat stands at the right. The walnut clock sits between them, its back toward her. We watch from the end of the bench in one still, waist-up shot, lit by a grey window on the right.

She fits a red-handled screwdriver to the clock's back screw. He says softly, "My brother wound it last." Her hands stop, but she keeps looking at the screw. After a short pause she sets the screwdriver down and raises her eyes to his. He says nothing more. We hear ticking, light rain and the handle touching the bench.
```

**Reverse case:** Ingredients hold a design, not a moment. If this shot must begin on the previous shot's exact last pose, use a starting-frame control if one is present. Otherwise plan a cut.

## Higgsfield: studio, code and films

These share a name and little else. Decide which one you mean.

**Hosted studio.** Access, controls and price are whatever your account shows. The company's [animation account](https://higgsfield.ai/blog/inside-higgsfield-4-how-we-make-animated-films) reports artist work on unstable faces, drawn boards and rough 3D for hard movement, and a full cut before selective regeneration. Direction: test the look in motion, because a still can hide a face that drifts. Then put each decision in its own field if the surface has one.

Input: text with separate world, camera and performance decisions.

```text
WORLD: Narrow clock shop, wet afternoon, grey window at frame right. Grey-haired repairer in a canvas apron at the left of the bench, curly-haired customer in a wet green raincoat at the right. Walnut clock between them, back plate toward her. Red-handled screwdriver in her right hand.
CAMERA: Near end of the bench, eye level, normal lens, waist-up two-shot, locked for 6 seconds.
PERFORMANCE: She sets the blade in the screw. He says, "My brother wound it last." Her hands stop before her eyes move. A short pause. She puts the tool down and looks up. He waits.
```

**Code-based work.** The public [Video Engineer](https://github.com/higgsfield-ai/higgsfield-video-engineer/tree/082bfd7b7b0b863799fa9afcdfeb3e84ba72e015) separates world state from lens and camera functions, and can draw frames locally. The [skills](https://github.com/higgsfield-ai/skills/tree/27000402070db19d958789d05b3b52b6f4718d7c) and [CLI](https://github.com/higgsfield-ai/cli/tree/fd21e7cb550b5835cc00c6b4abfea0c02fe77ff2) have different scopes. A client can describe a workflow or estimate some jobs. It grants neither service access nor permission to spend. This studio needs none of them.

Drawn frames suit exact timing, diagrams, titles and blockouts. They are a poor test of a subtle face.

Input: a brief for any person or tool that draws a local blockout.

```text
Draw a 144-frame blockout at 24 fps, 16:9, flat grey, fixed camera.
World: bench centre; blue figure left; orange figure right; box on the bench; red stick in the blue figure's right hand.
Frames 0-47: stick tip moves to the box and rests.
Frames 48-83: orange figure's head marker lights up to show speech.
Frames 84-101: blue figure holds completely still.
Frames 102-143: stick goes down on the bench, then blue figure's head turns up to orange.
Print the frame number in the lower-left corner.
```

Frame ranges in that brief include both ends. If the chosen surface accepts a guide video, send the finished blockout with its job stated.

Input: the blockout video plus approved character images.

```text
Use the grey video only for positions, movement and timing. The blue figure is the repairer in her reference image, and the orange figure is the customer in his. The box is the walnut clock and the red stick is the red-handled screwdriver. Render a naturalistic clock shop in overcast window light, with a clean lower-left corner and real skin, cloth and wood throughout. Keep the repairer's full stillness after the customer speaks.
```

Check for leftover numbers, flat color and grey-model stiffness.

**Published films.** Each release has its own terms. One is linked to [OWL-P-NL](https://higgsfield.ai/licences/owl-p-nl-1.0), another to a [study-only license](https://higgsfield.ai/licences/hol-ro-1.0). Permission for one does not reach another, and a code license does not cover film material.

## Repairing an approved take

Use this on any surface that shows a video-edit control. Here the performance is right, but the screwdriver handle turns blue when she puts it down.

Input: the approved take.

```text
From 4.25 s to 6.0 s, make the screwdriver handle the same red painted wood seen at the start of the clip. Keep both performances, the hands, the clock, the camera, the light and all timing as they are.
```

Keep the original sound and lay it back under the repair. Compare native-size crops before and after frame 102, then play across the join. Check any later shot built from this one. If her pause changed, reject the repair even though the handle is now red. The approved take stays untouched; follow [media ledger](media-ledger.md) for the exact command. Diagnosis belongs in [review and repair](../playbooks/review-and-repair.md).

## Before anything is sent

Look at the live surface and write down what you see:

- date, product, displayed model name and input types
- reference order, duration, frame size, frame rate and sound
- price, rights, and its rules on age, likeness and consent
- the person's go-ahead for this job and this spend

Write "unknown" for anything you cannot see. An unknown policy holds that route; the master and the shot direction can still be delivered. If a request is refused, report the refusal and leave the wording alone. If the chosen service lacks a control, say which one and offer a cut, a recording or a local render. Changing service is the director's decision.

A finished prompt is direction. Only a played file shows that the pause survived.
