# Performance

Use this playbook to direct acting and voice. Everything here is direction, not footage. Score a take only after you have actually watched and heard it.

## 1. Cause, hold, change

Each beat has three parts:

- **Intention:** what the character wants.
- **Obstacle:** what stands in the way.
- **Tactic:** what the character does about it.

Behavior changes only when the other person's tactic lands. Write each turn in three parts:

- the cause, as something visible on screen
- the hold, as a duration
- the change, as a new task

Done when every turn names its cause, its hold and its change.

## 2. Direct listener and speaker separately

Give the listener a task during the other character's line. Name where they look, what their hands do and the exact frame where they stop. "Listens" on its own is not a task.

Treat listener and speaker as separate passes. That way a good read and a good reaction can each be kept on their own.

Done when every non-speaker in every beat has a task and a stop point.

## 3. Latency, restraint and ensemble

- **Latency:** measure it in frames from the cause frame, using zero-based half-open intervals. A hold that is too short reads as if the character already knew. One that is too long reads as lag. Set the length per character.
- **Restraint:** allow one physical change per beat. Say what stays still. When a character hides something, give exactly one leak.
- **Ensemble:** name the focus in each beat. Give everyone else a task that does not compete with it. Off-camera pressure needs three things: the person, where they are, and what they are doing to the scene. Overlap exists only where start times are written for it.

Done when each beat has one focus, one change and a latency stated in frames.

## 4. Voice

- Copy each character's `voice` text byte for byte into every prompt for that character.
- Speak each `dialogue.line` exactly as written.
- Direct delivery through pace, volume, breath and where the pause falls.
- Keep the character's cause, hold and change frames fixed when the shot size changes. Only the size of the gestures scales.

A respelled or retimed word can invalidate later shots. Fix acting in the reaction and leave a locked line and a locked cut exactly as they are.

Done when the voice text and the line text match the project bytes in every prompt for that character.

## 5. Correct the cause, not the symptom

| Symptom | Cause to check | Correction |
|---|---|---|
| Right words, wrong timing | The reply was cued from the cause frame | Cue the reply from the end of the hold |
| Reaction comes before the cause | The cause is not visible, or the prompt states the outcome | Give the cause its own beat and write the reaction after it |
| Frozen face | Stillness was written as "do nothing" | Name one live element: breath, or eyes moving along the hem |
| Broad acting | The direction uses emotion words | Replace each one with a task plus one leak |
| A non-speaker's mouth moves | Silence was not stated | Write that the non-speaker is silent with mouth closed |
| Voice drifts between shots | The voice text was paraphrased | Paste the `voice` field exactly |
| Eyeline misses the other person | The gaze target is missing | Give `first_frame` gaze a person or a landmark |

Done when each symptom found names the cause checked and one correction written as new direction, with every locked line and locked cut left as it is.

## 6. Rating, 0 to 5

Score each character in each take, with listener and speaker scored separately.

| Score | What it means | What to do |
|---|---|---|
| 5 | Cause, hold and change all read at speed, latency is within 2 frames of the direction, voice matches the lock | Keep |
| 4 | All three read, with one slip a viewer misses at speed | Keep |
| 3 | The turn reads but one part is weak | Repair locally |
| 2 | The turn misreads | Rewrite the direction |
| 1 | The wrong action | Rewrite the direction |
| 0 | Missing | Rewrite the direction |

Limits on scoring:

- Close-ups aim for 4 or higher.
- A still frame cannot score speech, rhythm or motion.
- Check audio on its own.
- Every score cites the frames it rests on.
- A take you have not seen gets "not scored: not seen".

Done when every character in every take has a score with cited frames, or is marked not scored.

## 7. Exemplar: Hem Line, shot s03

These are the acting fields only. The full shot also needs `active`, `first_frame`, `light` and the other fields in references/project-format.md.

```json
{
  "id": "s03",
  "duration": 6,
  "beats": [
    {"start": 0, "end": 2.5, "action": "Hana lays the gown flat on the counter, hem toward Abel. Abel reaches for the hem."},
    {"start": 2.5, "end": 3.25, "action": "Abel's thumb stops on the bright new stitches. He holds still, eyes on the hem."},
    {"start": 3.25, "end": 6, "action": "Abel lifts his eyes to Hana and draws the gown toward himself. Hana presses her scarred left hand flat on the velvet."}
  ],
  "dialogue": [
    {"speaker": "hana", "line": "Same as it left.", "action": "smooths the velvet once", "reaction": "Abel's thumb keeps travelling along the hem"},
    {"speaker": "abel", "line": "Then you won't mind me counting the beads.", "action": "draws the gown toward himself", "reaction": "Hana presses her hand flat on the velvet"}
  ],
  "acting": {
    "hana": "Breezy, wants the deposit back quickly. When the gown slides away her smile stops and she holds the gown in place.",
    "abel": "Files returns by habit. Finding the stitches, he hides suspicion behind politeness and stalls."
  }
}
```

Timing at 24 fps. The shot covers frames [0, 144), so the last included frame is 143.

| Event | Frames | Last included | Clock |
|---|---|---|---|
| Hana's line | [12, 42) | 41 | 0.500 s to 1.750 s |
| Cause: thumb stops | [60, 61) | 60 | 2.500 s |
| Abel's hold | [60, 78) | 77 | 2.500 s to 3.250 s |
| Abel's eyes rise | [78, 79) | 78 | 3.250 s |
| Abel's line | [84, 132) | 131 | 3.500 s to 5.500 s |

```text
Acting: Abel's thumb runs along the gown's hem and stops on a strip of bright new stitches at 2.5 seconds. He holds completely still for three quarters of a second, eyes on the stitches, face polite. At 3.25 seconds he lifts his eyes to Hana and draws the gown toward himself. Hana's smile stops. She presses her left hand flat on the velvet and keeps it there.
Audio: Hana, low alto, unhurried, clipped consonants: "Same as it left." Abel, light tenor, soft and precise, beginning at 3.5 seconds: "Then you won't mind me counting the beads." Each character stays silent, mouth closed, while the other speaks. Rain on the street window, a faint lamp hum. Music added in post.
```

Score reasoning on an invented take. This is example data, not footage. Suppose a take shows the thumb stopping at frame 60, Abel's eyes rising at frame 70 and his line starting at frame 74. Nobody has yet watched Hana's part of it at speed with sound.

- **Abel scores 3.** His hold is [60, 70), last included frame 69, which is 10 frames or 0.417 s, against the directed [60, 78), last included frame 77, which is 18 frames or 0.750 s. His line follows his eyes after 4 frames instead of 6, so the suspicion reads as already settled.
  - **Cause:** both the eyes and the line were cued from the cause frame.
  - **Correction:** hold still through frame 77, raise the eyes at frame 78 (3.250 s), and start the line at frame 84 (3.500 s) in its locked span [84, 132), last included frame 131.
- **Hana: not scored: not seen.** Her part is neither graded nor kept until her read and her press are watched at speed with sound.
- Abel misses the close-up target of 4. Repair only his eyes and line inside [60, 132), last included frame 131, 2.500 s to 5.500 s. That repair runs in the review-and-repair playbook.
