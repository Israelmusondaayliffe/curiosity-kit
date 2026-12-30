# Shot modes

Pick one mode by what the input is and what must stay fixed. The shot design itself comes from [direct-shots.md](direct-shots.md).

## Rules for every mode

- **Roles.** Give every attached input exactly one role: identity, first frame, last frame, intermediate state, trajectory plate or audio source. A trajectory plate supplies path and timing only, and the look comes from identity inputs.
- **Attached only.** Cite only inputs that are actually attached. Name any supplied input you are not using as unused.
- **Counts.** State the number of people, the hands in frame and the key objects.
- **Language.** Write direction in the surface's working language. Keep speech exact, in the project's language.
- **Guides.** Name every guide in an input, such as tape, proxies, grids, arrows or panel numbers, and say it is removed from the result.
- **Seam.** An extension joins an approved take at one frame: forward from its last used frame, or backward to its first used frame. Bind the request to that frame's digest, then compare it with the returned clip's joining frame at native equal scale. Without approval and a digest, stop and ask for them.
- **Preserve.** Every edit names what stays unchanged.

The examples continue The Second Bell from direct-shots.

## Image master

A still of a shot's opening state, built from the floor map and identity references. A location reference passes on composition, camera and colour only when the project's inheritance_clause says so.

```text
Still frame, 16:9. Caretaker's workroom, workbench under the west window, low sun from frame left. Exactly two people. Ama at the bench end, frame left, gaze on Joss. Joss 1.2 m from her toward the door, frame right, gaze on Ama. A brass hand bell on the bench at frame left, handle up. Camera at chest height on the corridor side, square to the line between them, 40 mm equivalent. Input 1 sets Ama's identity, input 2 Joss's, input 3 the bell's. None of them sets the camera.
```

## Surgical image edit

One region of an approved still changes and everything else holds. When two or more regions need changing, rebuild the master instead.

```text
In input 1, change only the bell on the bench: turn it so the handle points up. Both people, their gaze, the window light, the bench and the frame edges stay as they are. Exactly two people and one bell.
```

## Moving subject edit

Use this for a local fix inside an approved take, with handles. Example: the defect is [30, 37), 1.25 to 1.542 s, last included frame 36. When the real cause sits earlier in the take, such as an eyeline, take it to review instead.

```text
Input 1 is approved take 2B. Regenerate only frames [24, 43), 1.0 s to 1.792 s, last included frame 42. Across that range the bell's handle stays up while Joss's fingers close on it at frame 30 and the weight transfers through frame 35. Frames 24 and 42 match input 1 so the repair joins cleanly. Joss's eyes stay frame left. Sound stays as in input 1.
```

The editor cuts in only [30, 37).

## Audio edit

Replace or retime one sound within a stated interval, keeping room tone continuous across it.

```text
Input 1 is approved take 2B with its sound. Change only the audio in [36, 48), 1.5 s to 2.0 s, last included frame 47. Replace the clapper tick there with one faint, dry brass tick that starts at frame 36 and has faded by frame 40. Room tone runs unbroken through the interval and matches input 1 on both sides of it. The handle creak, every other sound and the whole picture stay exactly as in input 1. Ama and Joss stay silent.
```

Retiming a word moves every reaction timed from it. If Ama's line in 2A ends later, Joss's nod, timed half a second after it, moves too. Respelling a prop's name changes every downstream prompt that names it. Recheck both before calling the edit done.

## Forward extension

The new clip begins on the approved last frame. Seam: 2B frame 83 and its approved digest.

```text
Input 1 is the approved last frame of take 2B, frame 83. Begin exactly on it and continue for 3.0 s. Joss turns toward the door with the bell at waist height, clapper still, and walks out of frame right. Exactly one person. Ama stays out of frame left. Same window light from frame left. Joss is silent. Room tone and his footsteps only.
```

## Backward extension

The new clip ends exactly on the approved first frame. Seam: 2A frame 0 and its approved digest.

```text
Input 1 is the approved first frame of take 2A, frame 0. End exactly on it at 2.0 s. Before it, Joss steps in from frame right and stops 1.2 m from Ama, and Ama looks up from the bench to him. The bell rests on the bench, handle up, throughout. Exactly two people.
```

## Ordered endpoints and intermediate states

States are given in time order. When no possible path joins two endpoints, split the move into two shots at the handoff, cutting while the object travels or at contact as [direct-shots.md](direct-shots.md) sets out.

```text
Input 1 is the first frame and input 2 the last frame of a 4.0 s shot. Intermediate state at 1.5 s: the bell at chest height midway between them, Ama's palm over the clapper. Reach the states in that order and at those times. Joss's eyes stay on Ama's face throughout.
```

## Rough and detailed blockout

- **Rough blockout:** proxies, a camera path and timing. Use it to test cut points and durations.
- **Detailed blockout:** adds contact dots, hand placement and eyeline tape. Use it when load and release matter.

Either one is a trajectory plate and never a style source.

```text
Input 1 is a detailed blockout plate. Use it for the bell's path, the timing and the camera only. Inputs 2, 3 and 4 set the identity of Ama, Joss and the bell. Remove the grey proxy figures, the orange floor tape and the contact dots, and render real people and a brass bell. Exactly two people. Input 5, an earlier board, is unused.
```

## Board

A board has exact panels, each tied to a shot interval.

| Panel | Shot and frames | Size | Screen sides | Motion |
|---|---|---|---|---|
| 1 | 2A [0, 36) | medium two-shot | Ama left, Joss right | Ama lifts the bell |
| 2 | 2A [36, 60) | same | same | bell travels right |
| 3 | 2B [12, 84) | medium close-up on Joss | hand and bell enter left | bell settles in his grip |

```text
Exactly three panels in one row, equal size, numbered 1 to 3 below each panel. Pencil and grey wash. Panel 1: medium two-shot, Ama frame left lifting a hand bell, Joss frame right. Panel 2: same framing, the bell midway between them, an arrow pointing right. Panel 3: medium close-up of Joss, a hand and the bell entering from frame left, his eyes frame left. Two people in panels 1 and 2. One person and one hand in panel 3.
```

When a still specialist skill is available, hand it the panel table. Check that the returned panels match the table's count, order and screen sides.

## Done when

Each mode used lists all of the following:

- inputs by role, and any unused inputs
- counts
- removed guides
- the preserve list
- each interval, with its last included frame and clock times
- for an extension, the seam take, its frame, its direction (forward or backward) and its digest

Each result is labelled observed or pending. For media files, follow references/media-ledger.md for the exact command.
