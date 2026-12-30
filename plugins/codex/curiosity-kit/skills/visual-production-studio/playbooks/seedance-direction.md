# Seedance direction

This playbook turns a request into Seedance prompts for a fresh clip, an edit, an extension or a long scene. It writes prompts and notices. Generating, uploading and submitting are separate requests that the caller performs or authorizes.

## 1. Record the seat

1. Write down what the caller reports: surface, version, duration, aspect ratio and the controls they can see. Mark everything else unknown.
2. Write the prompt so it reads correctly as plain text, whatever controls exist. Put control choices in a separate settings notice, and name only controls the caller has seen.
3. Keep an explicit version or setting pin exactly as given.
4. When the caller asks for sd25-pe, read it as the name of the optimizer technique associated with Seedance 2.5, and return the default answer in section 2. The request names a technique. It does not show which version is running.
5. Report a generation, a file read or an applied setting only when the caller has shown it.

Done when each seat fact is either reported or marked unknown.

## 2. Default answer

Return one strong, clean prompt in a code block. Order its content as subject and look, action, camera, light and style, sound and speech, rules, and end-state. Write it as continuous direction, not as a form.

After the block, add a notice only when it carries something:
- **Asset notice:** each file tag with its role and authority, the excluded files, and any inferred assignments awaiting confirmation.
- **Settings notice:** the values the caller stated, plus the controls to set where the caller has seen them.

Use the timed four-beat form in section 7 only when the caller selects it.

## 3. Turn narrative into observable action

Rewrite every story sentence as something the camera sees or the microphone hears. Keep six facts intact:
- **Cause:** what produces each change. Write "the gust snaps the tarp loose," not "the tarp comes loose."
- **Holder:** who holds each prop at every moment. Show each handoff by hand and direction.
- **Counts:** the exact numbers of people, objects and repetitions.
- **Timing:** seconds only where the caller gave them. Otherwise use order words such as first, then and as soon as. A global duration setting describes the clip length. It gives no beat timing, so derive none from it.
- **Dialogue:** verbatim in quotes, with the speaker and the language.
- **Result:** the visible state at the end.

Replace inner states with behaviour. "He doubts her" becomes "he looks at the ledger, not at her, and leaves the pen on the table."

Done when every story fact appears as a visible or audible line, or is listed in the reply as dropped with its reason.

## 4. Assign media in two passes

**Pass one, inventory.** List every supplied file under its actual tag, copied exactly as the caller wrote it, such as `@Image1` or `@Audio2`. Keep the case, spelling and numbering. Note what each file visibly contains.

**Pass two, assignment.** Give each file one role and one authority:
- **Frame-specific:** the output matches this image at a stated moment, as the first frame or the last frame.
- **Reference:** the output borrows identity, wardrobe, product shape, environment, motion, camera move, style or voice, and composes freely.

Then settle four cases:
- **Unused files:** list them in the asset notice as excluded, and keep their tags out of the prompt.
- **Unavailable labels:** when files arrive without tags, describe each one by its content, such as "the photo of the copper kettle," and note that the caller inserts the real tags. Use only tag names the caller supplied.
- **Spatially separate subjects:** give each referenced person or product its own screen position and its own sentence, such as "the woman from @Image1 stands at frame left by the door." Separate positions keep traits from blending.
- **Confidence:** mark each assignment confirmed when the caller stated it, or inferred when you read it from the content. Inferred assignments go in the notice for the caller to confirm.

Done when every file has a role and an authority, or appears as excluded.

## 5. One staged request or linked calls

Use one native staged request when the caller confirms that the seat accepts several shots or beats in one generation, and the scene fits within its length.

Use linked independent calls when the scene runs past that length, when the seat is unknown, or when one beat needs its own retake. Make each call stand alone. Repeat the identity anchors, wardrobe, props in hand, light and palette, and open each call on the previous call's end-state. Where the seat takes a frame input, the last frame of one call becomes the first-frame reference of the next.

## 6. Performance, speech and product motion

- **Lip sync:** write one quoted line per speaker and name the language. Keep the mouth unobstructed and the face turned toward camera. Fit each line to the moment it is spoken.
- **Language:** keep each line in the language given. Translate only on request.
- **Performance:** give the gaze target, pace and posture, with one physical action per sentence.
- **Product motion:** state what moves, what force moves it, its direction and speed, and what stays rigid. Keep the label or logo face oriented as stated. Keep the physics plausible: liquid lags behind the container, then settles.

## 7. Templates

Replace each bracket. Keep every tag exactly as supplied.

**Text or reference generation**

```text
[Subject with key visible traits], [location and time of day]. [Subject] [action in observable steps, with cause, holder and counts]. Camera: [shot size, angle, movement]. Light and style: [source and direction, color, texture, film look]. Sound: [ambience, effects]. [Speaker] says in [language]: "[line]". Keep [identity, prop holder, label orientation]. Ends with [visible end-state].
```

**Local picture edit**

```text
Edit [@Video tag] only in [region and time span]: change [element] to [new state]. Keep everything else unchanged, including faces, motion, camera path, timing, light and sound. The edited area matches the surrounding grain and light direction.
```

**Local audio edit**

```text
In [@Video tag], replace only [the sound or line at a time span or event] with [new sound, or quoted line in a named language]. Keep the picture, other dialogue, music and room tone unchanged. Lip movement matches the new line.
```

**Forward extension**

```text
Continue [@Video tag] from its final frame. [Subject] [next observable action]. The camera continues [movement] at the same speed. Light, wardrobe and props in hand stay as they are at the last frame. Ends with [end-state].
```

**Backward extension**

```text
Create what happens before the first frame of [@Video tag], ending exactly on that frame. [Subject] [preceding action], leading into the opening pose. Same light, lens and wardrobe.
```

**Anchors and rough-to-fine blocking**

```text
First frame [@Image tag]: [pose and position]. Last frame [@Image tag]: [pose and position]. Between them, block the movement in three moves: [move 1], [move 2], [move 3]. Camera: [fixed, or the move]. Identity from [@Image tag] throughout. Fine detail: [fabric motion, hand contact, breath, dust].
```

**Selected 30-second four-beat scene**

```text
0-6 s. Who: [ ]. Act: [ ]. Environment: [ ]. Camera: [ ]. Style and light: [ ]. Sound: [ ]. Rules: [ ]. End-state: [ ].
6-14 s. Who: [ ]. Act: [ ]. Environment: [ ]. Camera: [ ]. Style and light: [ ]. Sound: [ ]. Rules: [ ]. End-state: [ ].
14-24 s. Who: [ ]. Act: [ ]. Environment: [ ]. Camera: [ ]. Style and light: [ ]. Sound: [ ]. Rules: [ ]. End-state: [ ].
24-30 s. Who: [ ]. Act: [ ]. Environment: [ ]. Camera: [ ]. Style and light: [ ]. Sound: [ ]. Rules: [ ]. End-state: [ ].
```

Open each beat on the previous beat's end-state. Send the scene as one staged request when the seat takes 30 seconds in one generation. Otherwise send four linked calls, each carrying its own anchors.

## 8. Worked example and correction

**Synthetic example.** The caller writes: "Because the winch jams, Tomasz hands the hook to his daughter Ada. She climbs two rungs of the ladder and frees it with three sharp pulls. The rope runs taut and he says in Polish, 'Dobrze, trzymaj.'" The files are `@Image1`, a portrait of Tomasz, `@Image2`, the rope workshop, and `@Video1`, an unrelated dance clip. The duration setting is 10 seconds.

A first draft loses facts:

```text
In a rope workshop, Ada frees the jammed winch at 4 seconds while her father watches, pulling a few times. Warm cinematic light.
```

This draft has four faults:
- "At 4 seconds" is invented from the duration setting.
- "A few times" breaks the count of three.
- The handoff and the ladder vanish, so the holder and the cause are lost.
- The line of dialogue and the taut rope are missing.

The correction:

```text
A rope workshop as in @Image2, late afternoon light through high dusty windows. Tomasz from @Image1, grey stubble and a leather apron, stands at frame right beside an iron winch. He heaves on the crank, it stops dead, and he unhooks the iron hook and hands it up to Ada, a teenage girl in a green work shirt at frame left. Ada takes the hook in her right hand, climbs two rungs of a wooden ladder, and pulls the snagged rope three times, sharply. On the third pull the rope slips free and runs taut across the frame. Tomasz looks up at her and says in Polish: "Dobrze, trzymaj." Camera: medium wide, slow push in toward the ladder. Sound: the winch creaking, three rope snaps, the rope humming, his voice. From the handoff on, Ada holds the hook. Ends with Ada on the second rung, hook in hand, the rope tight.
```

**Asset notice:**
- `@Image1`: reference for Tomasz's identity, confirmed.
- `@Image2`: reference for the environment, confirmed.
- `@Video1`: excluded as unused.
- Ada has no reference, so her look comes from the text alone.

**Settings notice:** a 10-second duration, as stated.
