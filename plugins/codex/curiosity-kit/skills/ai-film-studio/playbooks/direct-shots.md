# Direct shots

This playbook turns a scene's beats into shots that can be built by hand, compiled, or sent to a generation surface. The scene's turn must survive every cut.

## Steps

1. **Decide four things per shot, separately.**
   - World state: who and what is where, and in which asset state.
   - Camera: axis, side of the line, size, lens and move.
   - Acting: intention and timing for each person, the listener included.
   - Recorded source: which take, frame interval and audio the shot is cut from.

   A reference image fixes identity, never camera. Before using a supplied reference, confirm its role, the person's grant and rights for that use, and that its actual bytes match the approved version. Done when each shot has all four written and none borrows its answer from another.
2. **Choose single or multi-cut.** Keep one continuous move only when every pose it passes through is possible and every prop stays accounted for. When a move would bridge two impossible poses, split it at the handoff, as the Handoffs section below sets out. Done when the shot list names each cut point, its kind (matched view or coverage change) and its moment (travel or contact), or says why the move stays whole.
3. **Open and close every shot.**
   - A shot opens on its first_frame state and closes on a stated last state.
   - A shot continuing another shot's end waits for that take's approval and the digest of its last included frame (from_shot plus frame_sha256).
   - A shot that ends on another shot's opening waits for that take's approval and the digest of its first used frame.
   - A matched-view shot waits for the approved take it matches. Its position, size and speed come from that take's last good frame, measured in the common coordinates the Handoffs section sets, so a new take means remeasuring first.

   Done when each shot lists its opening state, its closing state and what it waits for, or "waits for nothing".
4. **Direct speaker and listener apart.** Give the speaker the line, the action and the intention. Give the listener a reaction with a latency in frames from a named event, plus its clock time. A good read with a wrong reaction keeps the read; repair the reaction only. Done when every active character in a dialogue shot has a timed behaviour.
5. **Plan each handoff across a cut** with the Handoffs table. Done when every row holds a measured value, a planned target, or a pending mark that names what it waits for.
6. **Write each prompt standalone.**
   - Use the project's layout and headings verbatim. With no layout, use one `[block_name]` heading per line in this order: scene_context, references, location_map, first_frame, format, optics, camera, action, physics, lighting, audio, acting, style, quality, constraints, technical.
   - Copy descriptors, voices and the style_constant byte for byte.
   - Audio gives the locked voice, then the exact quoted line, then the action and the reaction. Non-speakers are silent, sound effects are diegetic and music is for post.
   - Constraints state what holds. Name every prop that matters inside the prompt itself.

   Done when someone holding only this prompt could build the frame.
7. **Fit the target.**
   - With a selected profile, the compiler places that profile's tokens.
   - By hand, write the generic tags. Where the surface numbers its image inputs, number them in the order of the references block.
   - When generation is unavailable, deliver the prompts, the cut table and the checks as direction, and mark every take check pending.

   Done when each target has its own prompt and nothing claims a take exists.

For edits, boards, extensions and blockouts, use [shot-modes.md](shot-modes.md). For media files, follow references/media-ledger.md for the exact command.

## Body side

Name a hand or side only when the floor map, a reference or an approved take shows it. Otherwise write "the hand holding the bell" and record the side as unverified. Travel direction, nearness and screen side never establish a body side. A side seen in a take carries forward only after that take is approved.

## Frames

Intervals are zero-based and half-open, at 24 fps unless the project states another rate. [a, b) holds frames a to b-1 and runs from a/24 s to b/24 s. An inclusive "frames 12 to 30" becomes [12, 31). A locked cut stays where it is. Repair the shot instead of moving the cut to hide a defect.

## Handoffs

First name the kind of cut. The two kinds follow different rules.

- **Matched view:** the incoming view is registered to the outgoing one, with the same camera and lens or a crop of known scale and offset. Before any rule below, fix the common coordinates: the outgoing delivery frame, with each incoming reading mapped into it by the scale and offset in the camera or crop record. With the same camera and lens the mapping changes nothing. Take scale and offset only from that record, never from the faulty object's size. In those coordinates the object continues with no visible change: its first incoming centre is the last good outgoing centre plus one frame of its per-frame vector, at the same scale, direction and speed. A jump at this cut is a continuity error. When notes report one, convert every observation into the common coordinates first, then diagnose position, scale, direction and speed one at a time against those notes, measuring only there. Set each observed value beside its target, and when an edit offset is needed, add it to the observed point and confirm the sum lands on the target. Then convert the corrected point back into the incoming delivery frame and apply the edit there.
- **Coverage change:** a planned change of size or angle that the shot list names. Size and screen position follow the new framing. Direction and side of the line still hold. No size or speed ratio is presumed. Measure the incoming speed on its take, or derive it only from a known registration between the views.

| Decision | Outgoing side | Incoming side |
|---|---|---|
| Trajectory | path, direction across frame, height | same direction, same side of the line |
| Position and size | centre, and height as a share of frame height, at the last good frame, with the per-frame vector. For a matched view these readings are the common coordinates | matched view, in common coordinates: last good centre plus one vector, same size, then converted into the incoming delivery frame. Coverage change: set by the planned framing |
| Speed | measured on the approved take, in common coordinates for a matched view | matched view: the same in common coordinates, converted into the incoming delivery frame by the record's scale. Coverage change: measured on the incoming take |
| Contact | who holds the object at the cut | a hold that exists at the cut continues |
| Load | frame where the receiver's fingers close, and the frames of weight transfer, if they fall here | the same, if they fall here |
| Release | frame where the giver lets go, and the frame the hand clears, if they fall here | the same, if they fall here |
| Audio | last sound event and its end | first sound event, with room tone continuous |

Cut while the object travels toward the receiver, or on the frame of contact. A contact that already exists at a locked cut continues across it, with the same grip on both sides. Load and release land in whichever shot the action reaches them. Unmeasured timing, the outgoing seam frame, speed readings, the destination and later boundaries stay pending until an approved take shows them.

## Example: The Second Bell

Ama, the school caretaker, hands the hand bell to Joss, a new teacher, and warns him about it. The turn: Joss keeps his eyes on her face instead of the bell, and she sees that he is listening.

This cut is a planned coverage change. 2A is a two-shot and 2B a closer single on Joss, so the bell's size and screen position change by design. Its direction and side of the line hold, and Ama's hold on the bell continues across the cut.

The room: a workbench under the west window, with Joss 1.2 m from Ama toward the door. The camera is on the corridor side of the line. Ama is frame left and Joss frame right in both shots.

| Join | Picture | Sound |
|---|---|---|
| 2A out | Planned used [0, 60): last frame 59, 0 to 2.5 s. [60, 96) is handle. At frame 59 the bell is planned at about 9% of frame height, its centre about 60% across, moving right in Ama's hand. Its speed is pending until the approved 2A take is measured. | Ama speaks over [12, 42), last frame 41, 0.5 to 1.75 s, then room tone only. |
| 2B in | Planned used [12, 84): last frame 83, 0.5 to 3.5 s. [0, 12) and [84, 96) are handle. At frame 12 the bell is planned at about 18% of frame height, about 30% across, still in Ama's hand and moving right. Its speed is measured on the 2B take, not derived from the size change. | Room tone continues, with no new event before frame 36. |
| 2B load and release | Planned: fingers close at frame 30 (1.25 s). Weight transfers over [30, 36). Ama's palm leaves the clapper at frame 36 (1.5 s). Her hand clears frame left by frame 54 (2.25 s). | One faint tick starts at frame 36. |
| 2B out | Planned: the bell lowers from frame 54 and is at rest at Joss's waist by frame 83, the last frame before 3.5 s, clapper still, his gaze frame left. The handle [84, 96), 3.5 to 4.0 s, holds that pose for an extension. | Room tone. 2C waits for frame 83 of the approved take and its digest. |

Had 2B been a matched view of 2A, its frame 12 in common coordinates would keep the 2A size and put the bell's centre one per-frame step right of where frame 59 left it.

The bell ends 2B in Joss's hand, but 2B still lists the bell as Ama holds it. 2C is the first shot to list the bell in Joss's hand in `active`, so 2C carries the state change. At each join, check native equal-scale crops of the two frames on either side, and play the audio across the join at speed. Every planned value above stays pending until those checks run on approved takes.

```text
[scene_context]
Late afternoon in a school caretaker's workroom. Ama hands the school hand bell to Joss for the first time and warns him about it.
[references]
@ama, @joss and @bell set identity only. Camera position comes from the location map.
[location_map]
Workbench under the west window. Ama stands at the bench end. Joss stands 1.2 m from her toward the door. Camera on the corridor side of the line between them.
[first_frame]
@ama, woman in her sixties, cropped grey hair, navy work coat with a brass whistle on a cord: at the bench, frame left, gaze on Joss. @joss, man in his late twenties, dark curly hair, rust cardigan over a white shirt: 1.2 m from Ama, frame right, gaze on Ama. @bell, brass hand bell with a black wooden handle: on the bench at frame left, handle up.
[format]
16:9, 4.0 seconds, 24 fps.
[optics]
40 mm equivalent, both faces sharp.
[camera]
Locked-off medium two-shot at chest height, square to the line between them. At 2.46 s the bell is about a tenth of frame height, just right of centre.
[action]
0.0 to 1.5 s: Ama lifts the bell off the bench with her palm closed over the clapper. 1.5 to 2.5 s: She extends the bell toward Joss at chest height, travelling toward frame right. 2.5 to 4.0 s: The bell keeps travelling into Joss's reach.
[physics]
The bell is heavy for its size. The hand holding it rises slowly and stays level. The clapper stays pressed against the inner wall.
[lighting]
Single source: low sun through the west window, warm, from frame left.
[audio]
Ama, voice: low, unhurried, slight rasp. "It sticks after the third ring." Spoken from 0.5 s to 1.75 s as she lifts the bell. Reaction: Joss holds her gaze, then gives one small nod at 2.25 s, half a second after the line ends. Joss is silent. Diegetic sound: room tone, coat fabric. Music is added in post.
[acting]
Ama: matter of fact, watching whether he listens. Joss: still and attentive, eyes on her face throughout.
[style]
Photochemical 35 mm look, soft halation, muted greens and brass.
[quality]
Natural skin texture, faces stable in motion.
[constraints]
The bell stays silent. Exactly two people in frame. Joss's eyes stay on Ama's face.
[technical]
1920x1080, 24 fps.
```

```text
[scene_context]
Late afternoon in a school caretaker's workroom. Joss takes the school hand bell from Ama while keeping his eyes on her.
[references]
@ama, @joss and @bell set identity only. Camera position comes from the location map.
[location_map]
Workbench under the west window. Ama stands at the bench end. Joss stands 1.2 m from her toward the door. Camera on the corridor side of the line, closer to Joss.
[first_frame]
@ama, woman in her sixties, cropped grey hair, navy work coat with a brass whistle on a cord: at the bench, out of frame left except the forearm and the hand holding the bell at the left edge, gaze on Joss. @joss, man in his late twenties, dark curly hair, rust cardigan over a white shirt: 1.2 m from Ama, right of centre, gaze frame left on Ama. @bell, brass hand bell with a black wooden handle: in Ama's hand at the left edge, chest height, handle up.
[format]
16:9, 4.0 seconds, 24 fps.
[optics]
50 mm equivalent, Joss's eyes sharp.
[camera]
Locked-off medium close-up on Joss, chest up, from the corridor side of the line. At 0.5 s the bell is about a fifth of frame height, a third of the way in from the left edge.
[action]
0.0 to 1.25 s: The bell travels in from the left edge at chest height, slowing into Joss's grip. 1.25 to 1.5 s: His fingers close on the handle and his wrist dips slightly as he takes the weight. 1.5 to 2.25 s: Ama's palm lifts off the clapper and her hand withdraws out of frame left. 2.25 to 3.5 s: Joss lowers the bell to waist height, where it comes to rest, clapper still, by 3.5 s. 3.5 to 4.0 s: He holds the bell motionless at his waist.
[physics]
The bell's weight shows in his wrist for a quarter second. The clapper swings once and settles.
[lighting]
Single source: low sun through the west window, warm, from frame left.
[audio]
Ama and Joss are silent. Diegetic sound: steady low room tone of a quiet workroom, one faint clapper tick at 1.5 s, the handle creaking in his grip. Music is added in post.
[acting]
Joss: eyes on Ama's face frame left the whole time, a small breath after the release.
[style]
Photochemical 35 mm look, soft halation, muted greens and brass.
[quality]
Natural skin texture, faces stable in motion.
[constraints]
The tick is the only bell sound. The handle stays up. Joss's gaze stays frame left.
[technical]
1920x1080, 24 fps.
```

The examples prove no take. Every check above is pending until a real take is reviewed.
