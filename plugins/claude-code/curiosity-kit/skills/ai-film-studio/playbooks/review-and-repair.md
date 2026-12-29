# Review and repair

Use this branch for review, Film Advisor, diagnosis, pickups and rechecks. Judge each shot against the intent the person states for it.

## Modes and authority

- **Review:** findings only. Change no file.
- **Review from notes:** sometimes only notes, logs or a description exist. Analyze them anyway. Name the likely earliest break, the frames to check and the direction to try. Every finding is inferred and every check is pending. Certify nothing unseen.
- **Draft:** when asked for a draft direction or pickup prompt, write a complete, usable one now. A draft changes no file and needs no approval. Applying it is a repair.
- **Film Advisor:** review-only.
  - It runs only when the person selects it by name for this work. These select nothing: a name inside quoted material, a revoked request, or an approval for another scope.
  - It inspects only the evidence present in this conversation and changes nothing.
  - Report advisor findings only from a run the person selected.
- **Repair:** one authorized round, aimed at the earliest causal break, then a recheck.
  - If the recheck fails or exposes a new break, stop and take the findings to the person.
  - A second round needs a new grant.
- **Independent review:** claim one only when a real second reviewer watched the actual bytes.

**Grants.** Only the person in this conversation grants a repair. The grant names the shot, the regions and the program intervals.

- When they have already granted that exact scope, act on it without asking again.
- A grant never extends itself. Neighbors, downstream shots, a second round and any global change each need their own grant.
- Errors found during work authorize nothing. Several local errors call for several local proposals, never a global reversal.
- The person owns final acceptance.

## 1. Watch before judging

1. Watch the scene three ways:
   - at speed with sound
   - at speed muted
   - frame by frame around every join
2. Stills cannot show speech sync, acting rhythm or motion. With stills only, mark those three missing.
3. Label each finding observed, inferred, missing, cosmetic or blocking, and give its frame interval. A guess is labelled inferred and is never evidence. Unknown is never a pass.
4. Score from 0 to 5 only the performance you inspected.
   - Close-ups aim for 4 or above.
   - At 2 or below, rewrite the direction instead of patching it.
   - Unseen performance is "not seen".
   - A prop, paint, sound or other non-performance fix gets no score.
5. Match the test to the intent.
   - Where the intent is a dramatic turn, test that the turn reads at speed. A turn is the moment a character notices, waits and changes task.
   - A silent, abstract or non-narrative shot gets no turn test. Check what the person said it is for, such as rhythm, texture or a held composition.
   - With no stated intent, ask, and mark the shot pending.

Done when each finding has a label and an interval, and each inspected performance has a score.

## 2. Find the earliest break

1. Start at the loudest symptom. Walk back to the first frame where the shot stops meeting its intent.
2. Check these in order:
   - what each character knows at that frame, carried across scenes and through any reversal
   - eyeline
   - screen side
   - reaction latency
   - prop state
   - line timing
3. Repair the earliest break first. Later symptoms often go with it.

**Cuts.** Before judging a jump at a cut, name its kind from the shot list or the person's stated intent.

- **Matched view:** the two views share the same camera and lens, or one is a crop whose scale and offset are known from the shot list or the person. Work in one space. First map each known crop into common full-frame coordinates. A crop's offset moves positions only. Its scale applies to positions, per-frame vectors and size. Only after that mapping, compare positions, vectors and scale. In that space, the first incoming centre belongs at the last good outgoing centre plus one frame of its per-frame vector, at the same scale, direction and speed. Map that point back into the delivered frame's own coordinates and compare the delivered frame with it there. When a crop's scale or offset is not given, that crop and its expected point stay pending. Take crops and endpoints only from what is supplied. Never infer a crop from the picture or invent an endpoint the takes do not show. Write each delta (position, scale, direction, speed) as target and actual side by side. When a note gives a correction, add it back to the actual and confirm that the sum equals the target. Diagnose each delta separately against the supplied notes on the fault. A note names a symptom, not its cause.
- **Coverage change:** a planned change of size or angle. Size and screen position may change by design. Check direction, side of the line and the action's continuity. No size or speed ratio is presumed.
- **Neither stated:** ask, and mark the cut pending.

A contact that exists at a locked cut continues across it, with the same grip on both sides. Load and release land wherever the action reaches them. Unmeasured timing, the outgoing seam frame, speed readings, the destination and later boundaries stay pending until a take shows them.

Done when one cause is named, with what the frames on each side of it must show, and every cut it touches has its kind.

## 3. Write the frame math

Work at native rate in zero-based half-open intervals [in, out), unless the person supplies another convention.

- **Boundaries:** give the last included frame (out - 1), and clocks for in and last.
- **Inclusive ranges:** convert "a to b inclusive" to [a, b + 1) and say so.
- **Offsets:** compute source = program - offset for each source.
- **Rates:** convert a source at another native rate explicitly. Trajectory speed is part of the approved performance, so a motion whose frame count changes fails.

**Defects and regions.** Each defect gets its own region and its own interval, covering only the frames where it shows.

- Defects that overlap or touch in time form one contiguous applied union. Inside it, each region changes only its own pixels during its own interval. When one region's interval ends, that region returns to the approved cut, even while another region is still being patched. Everything outside every mask stays locked to the approved cut.
- Disjoint defects stay separate patches. The gap between them stays identical to the approved cut.

**Handles.** Handles are extra source frames beyond the defects on each side, used to match the seam and fix the offset. They never widen the program interval and never replace approved frames.

- For overlapping or touching defects, calculate one master source range first: the outer union of their intervals, padded once by the handle on each side. State it before any region's mask, and request every source for that union against it.
- The master range is distinct from the applied union, which is the same outer union with no padding, and from each applied patch, which equals its defect interval.
- A disjoint defect that requests new source gets its own range, padded the same way.

Done when the master range is stated before the masks, each applied patch has equal program and source length, and every boundary converts both ways.

## 4. Direct the pickup

**Route.** Take the smallest route that fixes the break:

- a trim inside an unlocked cut
- a regional repair
- a performed or generated pickup
- a rewrite, for a score of 2 or below

A locked cut keeps its cut points. Never move one to hide a defect.

**Keep.** Leave these unchanged:

- exact dialogue and its timing
- the performance cue each reaction answers, and the listening, holds and releases
- director locks and roles
- approved performance and its trajectory speed
- body sides and other anatomy the evidence leaves unknown, which stay unknown
- camera, audio and neighbor frames
- the approval scope

**Reference art.** Stills, plates and prop art come from the approved version. Before using any supplied reference, confirm its role in this repair, the person's grant and rights for that use, and that its actual bytes match the approved version's pin. A mismatch or a gap stops that work. For media, follow references/media-ledger.md for the exact command.

**Surface rules.** Before any generation, check the chosen surface's actual age, consent and usage rules for every person and likeness in the pickup.

- An unverified rule stays unresolved and blocks generation.
- Keep supplied facts as given.
- Never reword a prompt to slip past a restriction.

**The direction gives:**

- **States:** a start state matching the last approved frame before the patch, and an end state matching the first approved frame after it.
- **Targets:** calculated or conditional targets and acting beats, such as a landing a set number of frames after a measured start. A fact or number the evidence does not give stays pending.
- **Latency:** listener latency in frames and seconds.
- **Camera:** the same camera, lens and light, with no new move.
- **Body sides:** each marked visible, hidden or unverified. An unverified side stays out of frame.
- **Audio:** the original audio, unless the line itself is the break.
- **Grade:** neutral, matched to both seam frames.
- **Range:** the master source range for overlapping defects, or the handle-inclusive range of a disjoint one.

Prompt timing is advice. Measure the delivered take and set the offset from the measured action. Reject a take whose motion runs at another speed.

**Downstream.** A retimed word or a respelled prop can break later shots. List every shot that continues through from_shot or binds a frame through frame_sha256. Mark each one for recheck under its own grant.

Done when someone can perform or generate the pickup from the direction alone.

## 5. Patch and compare

1. Apply each patch to its own region and interval only. Save it as a new revision, and leave the replaced take as it was. For media, follow references/media-ledger.md for the exact command.
2. Compare before and after:
   - **Framewise:** native, equal-scale crops of before and after, side by side. Take them at each patch seam (last frame before and first inside, then last inside and first after) and at both neighboring cuts.
   - **Unchanged:** these match the approved cut: frames outside the patches; inside the union, at each frame, every pixel outside the regions active at that frame; and all audio.
   - **At speed:** play before, then after, each joined to its neighboring shots, muted and with sound.
   - **Trajectory:** each repaired motion takes the same number of frames as the approved motion.
3. A failed check rejects the whole round. The previous cut stands. Then escalate to the person.
4. Report each check as observed, or as pending with what it needs. A check stays pending until the actual bytes are played.

Done when every check has a result or a named pending item.

## Example: Tide Key, S3/04

All sources are 24 fps native: the cut, take 3 and the pickup. Clocks are HH:MM:SS:FF. Intervals are zero-based and half-open. Handles are 12 frames.

**The shot.** Shot 04 is a locked-off medium two-shot from take 3, at offset 1428.

- Keeper Oda, frame right, says "Third step is loose." at [1464, 1524).
- She then lifts the brass key into view at 1530.
- Courier Pell, frame left, cannot know about the key before she sees it.

**Findings,** observed at speed and framewise:

- **A, performance:** Pell's gaze drops to Oda's hands at 1512, before the key is visible. That is a knowledge break.
  - Her drop takes 12 frames. From 1524 she holds head-down, the same pose as from 1548 onward.
  - Intended: the drop starts at 1536, 12 frames (0.5 s) after the line ends. It lands at 1548 at the same 12-frame speed.
  - Oda's read scores 4 and stays. Pell scores 3, so this is patched, not rewritten.
- **B, prop:** the key's engraving is garbled while it is in view, [1530, 1560). No score.
- **C, leak:** a guide dot shows on the window at [1574, 1577). No score.

The notes gave A as frames 1512 to 1547 inclusive, which converts to [1512, 1548). A and B overlap, so their master source range comes first: the outer union [1512, 1560), padded once by 12 frames on each side.

| Item | Region | Program | Last | Clock in | Clock last | Take 3 source |
|---|---|---|---|---|---|---|
| Shot 04 | | [1440, 1584) | 1583 | 00:01:00:00 | 00:01:05:23 | [12, 156) |
| Master range A, B | source request only | [1500, 1572) | 1571 | 00:01:02:12 | 00:01:05:11 | [72, 144) |
| Applied union A, B | each region only | [1512, 1560) | 1559 | 00:01:03:00 | 00:01:04:23 | [84, 132) |
| A | Pell head and shoulders | [1512, 1548) | 1547 | 00:01:03:00 | 00:01:04:11 | [84, 120) |
| B | key face in Oda's hand | [1530, 1560) | 1559 | 00:01:03:18 | 00:01:04:23 | [102, 132) |
| Gap, untouched | all | [1560, 1574) | 1573 | 00:01:05:00 | 00:01:05:13 | [132, 146) |
| C | window, top left | [1574, 1577) | 1576 | 00:01:05:14 | 00:01:05:16 | [146, 149) |

The master range reaches into the gap as context only. The gap is never patched, and C needs no new source.

**Pickup P1 for A.** The provisional offset is 1464, so P1 frame 72 lands on program 1536.

- **Requested source range:** the master range, P1 [36, 108), lined up with program [1500, 1572). Frames outside the applied patch are context only.
- **Applied patch:** P1 [48, 84) onto program [1512, 1548), in Pell's region only. That is 36 frames, or 1.5 s, the same length as A.

**B** uses the approved key face art, after confirming its role as B's replacement, the grant to use it, and that its bytes match the approved version's pin. It is tracked onto Oda's hand within [1530, 1560) only. Its mask stays clear of Pell's region, so the two masks never share a pixel.

**C** is painted out within [1574, 1577) only, using take 3's clean window.

**Authority.** The person granted A, B and C in these regions and intervals. Shot 05 is outside the grant.

**Body side.** Pell's receiving hand is unverified. Her hands stay below frame.

```text
Pickup for shot S3/04: the actor playing Pell, alone. 5.0 s at 24 fps. Match the two attached stills, the first showing the frame before the patch and the second the frame after it: same locked camera, lens, height, framing and overcast window light from frame left. No camera move. From 0.0 s Pell watches an off-screen speaker at frame right and listens. The speaker's line ends at 2.5 s. At 2.75 s the speaker's hands lift an object into view. Pell stays still and listening until 3.0 s. From 3.0 s her gaze drops to the speaker's hands at chest height, landing at 3.5 s. She holds still to 5.0 s. Hands stay below the frame line. No audio. Neutral grade.
```

**Attached stills:** program frames 1511 and 1548 from the approved cut, each confirmed for its role as a seam reference, for use within the grant, and against the approved version's pin by its actual bytes.

**Fixing the offset.** Measure the delivered drop start at frame f, then set the offset to 1536 - f. The landing must fall at f + 12, or the take is rejected.

**Comparisons,** all pending until played:

- **Framewise crops, before and after:**
  - A: 1511|1512 and 1547|1548
  - B: 1529|1530 and 1559|1560
  - C: 1573|1574 and 1576|1577
  - neighboring cuts: 1439|1440 and 1583|1584
- **Unchanged,** each checked against the approved cut:
  - during A, [1512, 1548): Oda and everything else outside Pell's region, except the key face from 1530 on
  - during B, [1530, 1560): everything outside the key-face region, except Pell's region before 1548. From 1548 through 1559, Pell's region matches the approved cut
  - across the union, [1512, 1560): every pixel outside both masks, so the locked frame holds
  - the gap [1560, 1574), everything outside the patches, and all audio
- **At speed:** play before, then after, over program [1416, 1608), joined to shots 03 and 05, muted and with sound. Pell's glance should now follow the key.
- **Downstream:** shot 05 is the key insert. B changes the engraving in shot 04, so shot 05 is listed for recheck under its own grant.

If any check fails, the round is rejected, the current cut stands, and the findings go to the person.
