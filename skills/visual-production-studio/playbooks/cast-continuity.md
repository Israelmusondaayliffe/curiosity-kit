# Cast continuity

Use this route to design a cast that must hold across shots, or to audit supplied frames where people, creatures and props drift. It decides who is who, which side every feature sits on, what is hidden, the order of fixes, and when the problem belongs to the film lead.

## First choice

- **Cast sheet or continuity prompts:** deliver portable prompts and stop.
- **Supplied frames to check:** run the audit below. Return a findings table and a fix plan. Applying a fix needs authorized tools and goes through [selective-edit.md](selective-edit.md).
- **Movement, blocking across cuts or model-ready motion:** use [motion-shots.md](motion-shots.md).
- **Engine wording and reference controls:** read [../references/engines.md](../references/engines.md). Keep the model, template and settings the user chose.

Track characters by the names or role labels the user gives, and describe design features only. Recognizing real people, scoring faces and guessing age or sensitive traits stay outside this route. Each character keeps the complexion, anatomy and skin texture they were designed or supplied with.

## Build the cast bible

Write one record per character, creature and controlling prop. The bible is done when every lateral feature has a body side and every hidden feature names the view that reveals it.

- **Silhouette and proportion:** the shapes that read at thumbnail size, and the proportion relations the user set or the design sheet shows.
- **Fixed marks:** each one written with the character's own side. "Brass buckle, her left hip."
- **Materials:** fiber or surface, sheen, and response to light. Wool shows nap and soft falloff. Oilskin throws long specular streaks.
- **Hidden details:** what sits behind, under or inside, and the views that show it. A tattoo on the left shoulder blade appears only in back and rear three-quarter views.
- **Creature anatomy:** limbs per side, joints per limb, digits per foot, horns, tail, wing attachment. Record designed asymmetry by body side.
- **Controlling props:** the hand that holds each prop and what the prop drives. A leash fixes the distance between dog and owner. A lantern fixes the key light and the shadow side. A sword in the right hand lifts the right shoulder.
- **States through time:** a table of scene against state. Mud on the coat hem from scene 4 on. A bandage on the right forearm after the fall. Change written in this table is continuity, never drift.

Make turnarounds in front, three-quarter, profile and back views, plus one close view per hidden detail. Deliver each reference view as its own file so it keeps full resolution.

A reference view names only what its angle shows, so the engine holds the subject at that angle. A shot prompt that can be used on its own opens with the fixed design of every character and controlling prop in it: traits, counts, marks with their own side, materials and props, including the ones out of view. It then gives the current pose, what the camera sees and what blocks the rest. It lists features out of view as hidden in this shot. A profile can still show far-side hands, legs, feet or horns past the body, so describe what the pose actually shows. A prompt states the design and proves nothing. Visible features and contacts are checked in matched crops under the evidence labels below, even when only notes describe the frame. Each supplied reference governs only the character or attribute assigned to it.

## Side rule

Body side belongs to the character. Screen side belongs to the frame. Convert for every shot:

- **Facing camera:** her left reads on screen right.
- **Back to camera:** her left reads on screen left.
- **Profile facing screen right:** the camera sees her right side. Left-side features are hidden.
- **Profile facing screen left:** the camera sees her left side.
- **Three-quarter:** the side turned toward camera is near. Far-side features show partly, foreshortened, or not at all.

Write every finding with both sides. "Buckle, her left hip, expected screen right, seen screen left."

## Evidence labels

- **seen:** visible in a matched crop at the frame's native resolution.
- **described:** reported in words by the user or a brief. It stays described and never becomes seen.
- **inferred:** expected from the bible and the pose, but not resolvable in the crop.
- **unknown:** occluded, out of frame, too small, in deep shadow, or blurred.

An occluded feature is unknown, never missing. Findings rest on seen evidence. Described, inferred and unknown items become questions or recheck items.

## Audit supplied frames

1. **Index.** For each frame, record the shot id and the characters present. For each character, record facing, screen position and scale. Record the key light's direction and quality. Done when every character in every frame has a facing.
2. **Crop.** Cut the same region for each character from every frame at a matching on-screen size. Note what pose and light change legitimately before comparing. Warm practicals shift hue. Hard light raises texture and speculars. Foreshortening shortens a limb. Motion blur softens marks.
3. **Check, in this order, for each character:**
   - **Count:** characters, limbs, digits and horns, against the bible minus what is occluded.
   - **Swaps:** decide whether each attribute travels with the character or with the screen position. Compare whole attribute sets. A scarf that stays on screen left while two similar characters trade places is a swap.
   - **Sides:** convert each lateral feature with the side rule and record each inverted one as its own local finding, even when several invert at once. Sides on characters alone do not show a mirrored frame. When seen lettering, set and screen direction also read reversed against the approved reference and neighboring shots, add one finding: suspected whole-frame reversal, for the user to confirm as a separate scope.
   - **Occlusion and contact:** who is in front, where hands meet props, and whether contact shadows agree.
   - **Props:** hand, grip, state, and everything the prop drives.
   - **Materials and texture:** sheen, weave and wear, compared within the same class of light.
   - **States:** against the time table.
4. **Record.** Each finding gives shot, character, feature, bible value, observation, label and likely cause. Done when every bible feature of every character in every frame carries a label.

## Plan fixes in dependency order

Fix what changes silhouette and pose before what sits on the surface, so later work survives:

1. count and anatomy
2. swaps
3. orientation, mirroring and sides
4. occlusion and contact
5. controlling props and what they drive
6. materials and texture
7. grade and palette
8. small marks

Within each step, take the cheapest repair that holds. A suspected whole-frame reversal stays a question for the user and is not part of any local repair. A single wrong side gets a masked region edit that keeps the camera, pose, lighting, lettering, contacts and every pixel outside the exact mask unchanged. Regenerate only when the pose itself is wrong. Before any retry, check cost, rate limits, and whether an earlier attempt already produced or charged for an output. Before accepting a fix, compare it with the approved reference in matched crops at native resolution and equal scale, and confirm each attachment point, such as strap ends, buckle, grips and contact shadows, is seen and correct. An attachment point that is not seen stays a recheck item, and the fix waits. Save every fix as a new version beside the approved frame. The user approves each result.

## Across shots and directions

Keep travel and eyelines on one side of the action line unless the board crosses it on purpose. A character who exits screen right enters the next shot from screen left. Carry the state table forward shot by shot, and check that light from a controlling prop moves with the prop.

## Hand back to the film lead

Return the problem with a table of sources and versions when any of these is true:

- The fix would change a story fact, such as which hand takes the letter or a costume state the script fixes.
- Two approved bible versions disagree.
- The engine cannot hold the cast count or a creature's anatomy across the shots, with the limit you observed.
- A take, cut or narrative choice decides the answer.

State what was seen, what was inferred, and the smallest decision you need.

## Worked example (synthetic)

**Cast.** The courier wears a rust wool coat, a brass buckle on her left hip, a satchel strap from her right shoulder to her left hip, and a pale scar on the back of her left hand. The keeper wears grey oilskin and round spectacles, with a key ring on a chain at his right wrist. The hound has six legs, three per side, one curled horn above its left eye and a dark tail tip. The lantern is in the courier's right hand in shots 1 and 2. It passes to the keeper's left hand in shot 3 and sets the key light in every shot. The front and three-quarter front views show the buckle and the scar. The back view shows the scar only. A profile showing her right side hides both. The hound's horn shows from the front and from its left side.

Optional overview sheet. Use it for a quick look only. It does not replace the separate views below:

```text
Character turnaround sheet for one original character, the courier. Four full-body views on a plain warm-grey ground, evenly spaced: front, three-quarter front, profile showing her right side, back. Same scale and same eye-level camera in every view, flat even light. Knee-length rust wool coat with visible nap, brass buckle on her left hip, satchel strap from her right shoulder to her left hip, short pale scar across the back of her left hand. Each feature stays on the same side of her body and appears only in the views that face it. Plain background with no lettering.
```

Separate reference views. Deliver each one as its own full-resolution file:

```text
Single reference image, front view, vertical 2:3. One original character, the courier, full body from head to feet filling nine tenths of the frame height, on a plain warm-grey ground with no lettering, eye-level camera, flat even light. Knee-length rust wool coat with visible nap, brass buckle on her left hip, satchel strap from her right shoulder to her left hip, short pale scar across the back of her left hand. She faces the camera with her arms relaxed at her sides. Her left side is on the right of the image. The buckle sits on the right of the image, the strap rises to her shoulder on the left of the image, and the back of her left hand turns slightly toward the camera on the right. Return one image.
```

```text
Single reference image, three-quarter front view, vertical 2:3. One original character, the courier, full body from head to feet filling nine tenths of the frame height, on a plain warm-grey ground with no lettering, eye-level camera, flat even light. Knee-length rust wool coat with visible nap, brass buckle on her left hip, satchel strap from her right shoulder to her left hip, short pale scar across the back of her left hand. She is turned so that her left side is nearer the camera and on the right of the image, and the buckle and the back of her left hand show clearly. Her right shoulder and the top of the strap sit farther away, on the left of the image. Return one image.
```

```text
Single reference image, full profile facing the right of the image, vertical 2:3. One original character, the courier, full body from head to feet filling nine tenths of the frame height, on a plain warm-grey ground with no lettering, eye-level camera, flat even light. Knee-length rust wool coat with visible nap, satchel strap crossing from her right shoulder. Her right side faces the camera and her left side faces away. The strap shows where it leaves her right shoulder. Return one image.
```

```text
Single reference image, back view, vertical 2:3. One original character, the courier, full body from head to feet filling nine tenths of the frame height, on a plain warm-grey ground with no lettering, eye-level camera, flat even light. Knee-length rust wool coat with visible nap, satchel strap from her right shoulder to her left hip, short pale scar across the back of her left hand. Her back is to the camera, so her left side is on the left of the image. The strap crosses her back from her right shoulder, on the right of the image, to her left hip, on the left of the image. The back of her left hand shows on the left of the image. Return one image.
```

Shot 1:

```text
Wide shot, horizontal 16:9, eye-level camera at a distance with a normal lens look. Dusk on a cobbled harbor lane, cool blue ambient light.
Fixed design: the courier, an original character, in a knee-length rust wool coat with soft matte nap, a brass buckle on her left hip, a satchel strap from her right shoulder to her left hip, and a short pale scar on the back of her left hand. The hound, an original creature, with six legs, three per side, one curled horn above its left eye and a dark tail tip. A lit brass lantern.
This shot: the courier walks toward the right of the frame in full profile, her right side toward the camera. The strap shows where it leaves her right shoulder. The lantern hangs from her right hand on the near side and pools warm light on the cobbles. Ahead of her the hound trots right with its right side toward the camera. Its three near legs are clear, its far legs show partly between them, its dark tail tip is visible, and its horn shows only where it curls above its head. Soft contact shadows under every foot and paw.
Hidden in this shot: the buckle, behind her body, and the scar, on her far hand with its back turned away.
```

Shot 2:

```text
Medium-wide shot, horizontal 16:9, camera at chest height, framed from just above her head to the cobbles around her feet. Dusk on a cobbled harbor lane.
Fixed design: the courier, an original character, in a knee-length rust wool coat with soft matte nap, a brass buckle on her left hip, a satchel strap from her right shoulder to her left hip, and a short pale scar on the back of her left hand. The hound, an original creature, with six legs, three per side, one curled horn above its left eye and a dark tail tip. A lit brass lantern.
This shot: the courier stands facing the camera. The strap crosses her front from her right shoulder, on the left of the image, down to her left hip, on the right of the image, where the buckle sits. She holds the lantern in her right hand, on the left of the image, and its warm light rises across her coat. Her left hand hangs at her side on the right of the image, and the scar on its back is small at this distance. The hound sits at her feet on the left of the image, in profile facing right with its right side toward the camera. Its three near legs are clear, its far legs show partly behind them, its dark tail tip is visible, and its horn shows only where it curls above its head. Warm key from the left of the image, cool blue fill.
```

Shot 3:

```text
Over-the-shoulder shot, horizontal 16:9.
Fixed design: the courier, an original character, in a knee-length rust wool coat with soft matte nap, a brass buckle on her left hip, a satchel strap from her right shoulder to her left hip, and a short pale scar on the back of her left hand. The keeper, an original character, in a grey oilskin coat, with round spectacles and a key ring on a short chain at his right wrist. A lit brass lantern.
This shot: in the right foreground, the keeper stands with his back to the camera, softly out of focus. The key ring hangs at his right wrist, on the right of the image. Beyond his left shoulder, left of center, the courier faces the camera. The strap crosses her front from her right shoulder, on the left side of her body in the image, toward her left hip, on the right side of her body in the image. She holds out the lantern in her right hand, on the left of the image, and the keeper reaches forward to take the handle with his left hand. Her left hand hangs at her side in shadow, too small here to show the scar. Lantern light falls on her face and his left shoulder. The key ring sits in cooler shadow.
Hidden in this shot: his spectacles, on his face turned away, and the buckle, where his left shoulder overlaps her left hip.
```

**Selected rows from a larger audit of the returned frames, synthetic observations from matched crops. A feature with no row here is simply not shown, not approved:**

| Shot | Feature | Expected | Observed | Label | Finding |
|---|---|---|---|---|---|
| 2 | buckle | her left hip, screen right | screen left | seen | local side error |
| 2 | lantern | her right hand, screen left | screen left | seen | correct, so the frame is not mirrored |
| 2 | hound legs | six | three near, two far, one behind the coat hem | seen and unknown | consistent |
| 2 | coat | matte nap | smooth leather-like speculars under soft light | seen | texture drift |
| 3 | key ring | his right wrist, screen right | his left wrist, screen left | seen | local side error |
| 3 | scar | back of her left hand | hand small and in shadow | unknown | recheck in a closer shot |

**Plan.** Fix the two side errors first, then the shot 2 coat texture with the buckle excluded from the mask. Leave the scar unknown. Flipping shot 2 looks like a quick fix, but it would move the lantern to her left hand and break the direction set in shot 1. The lantern check rejects it.

Repair for shot 2:

```text
Edit only the two masked areas at the courier's waist. In the area on the left of the image, remove the brass buckle and continue the rust wool coat with the same nap, folds and warm lantern light. In the area on the right of the image, which is her left hip, place the same brass buckle at the same height and size, lit warm from the left of the image. Keep everything outside the masks unchanged.
```

Compare the unmasked pixels against the previous version before showing the result.
