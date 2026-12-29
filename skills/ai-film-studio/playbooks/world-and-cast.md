# World and cast

Use this playbook when a scene needs characters, states, props or a location that later shots must repeat exactly. Field names follow references/project-format.md. Every proof described here stays pending until its bytes exist and the director has looked at them.

Running example (invented), *Hem Line*: Hana returns a borrowed gown to Abel at a costume rental counter. The turn: Abel's thumb finds new stitches in the hem. He holds still, then switches from filing the return to stalling her.

## 1. Clear permissions before any generation

On the chosen surface, read the age rules, consent rules for any real likeness, and usage terms for the output. Record each one as cleared, blocked or unresolved, with where you read it and the date.

- An invented person needs no likeness consent.
- A real person needs their own consent for this specific use.
- Rewording a prompt to get past a restriction does not clear it.
- If a permission is withdrawn later, remove that asset from every shot through the final export. This includes old layers, plates and reflections.

Done when every asset is cleared, or is listed as blocked or unresolved with no generation planned for it.

## 2. Build masters and states

A master is the identity's base state, with `parent` set to null. Every other state names its parent, so each change is one step from something known. A shot's `active` lists one state per identity, so a switch between states always falls between two shots (see step 6).

| id | identity | state | parent | kind | change from parent |
|---|---|---|---|---|---|
| hana_base | hana | base | null | character | none |
| hana_rain | hana | rain | hana_base | character | coat dark at both shoulders, hair flattened |
| gown_folded | gown | folded | null | prop | none |
| gown_hung | gown | hung | gown_folded | prop | on hanger, hem visible |

Raise `version` whenever the descriptor or the reference bytes change. Set `reference_sha256` to the digest of the approved file. A file that keeps its name but has new bytes is a new version.

Mark each defining feature as visible, hidden or unverified in every state. Hana's healed burn is on the back of her LEFT hand. A mirrored reference silently moves it to the right, so always state the side in words.

Done when every identity has one master, every state chains back to it, and every asymmetric feature has a named side and a visibility mark.

## 3. Write asset prompts

These prompts make reference views, not shots. A reference fixes identity only. Viewpoint, framing and head count come from each shot.

```text
Reference sheet of one woman, Hana, about 35, tall, close-cropped hair streaked grey, a healed burn scar on the back of her LEFT hand. Charcoal wool coat, mustard scarf. Five views of this same woman on a plain mid-grey ground: front, three-quarter left, three-quarter right, left profile, full body standing. Soft even light from camera left, mouth closed, neutral face. Exactly one person in each view.
```

```text
The woman in the attached reference, Hana, in her rain state: charcoal coat darkened by rain across both shoulders, hair flattened to the scalp, scarf damp and heavy. The burn scar stays on the back of her LEFT hand. Front and three-quarter left views on plain mid-grey ground, soft even light from camera left, one person in each view.
```

```text
One floor-length green velvet gown alone on a wooden hanger, hem turned outward to show a 20 cm strip of newer, brighter green stitching at the left side seam. Front and back views on plain mid-grey ground, soft even light.
```

```text
Empty costume rental counter at dusk, seen from the customer side: oak counter 2.4 m long at waist height, brass bell at its right end, a floor-to-ceiling rack of hanging costumes 1.5 m behind it, one pendant lamp above the bell giving warm light. Wide, eye level.
```

```text
The same empty counter seen from the clerk side, looking toward the street: oak counter in the foreground, brass bell at frame left, a street window 3 m beyond the counter with rain on the glass. One pendant lamp above the bell giving warm light. Wide, eye level.
```

Done when each active asset has a prompt, each state differs from its parent only by its listed change, and both views of the location exist as separate prompts.

## 4. Stress-test identity under real light

Run every condition under the scene's own `light.source`. Each condition is a separate deliverable proof. To record each file by scene, shot, take and version, follow references/media-ledger.md for the exact command.

1. Front, neutral face
2. Three-quarter left
3. Three-quarter right
4. Profile on the scar side
5. Full body at 6 m
6. Backlit by the street window, face in shadow
7. Mid-turn (needs a clip, because a still proves pose only)
8. Speaking (needs a clip with sound, because a still cannot prove speech)
9. Hand partly covering the face
10. Beside Abel at contact distance

Grade each condition pass, fail or unknown. A pass needs all four of these:

- The face reads as the same person at native scale.
- The scar is on the left.
- The costume matches the active state.
- Exactly one Hana appears, with no merged features.

Compare each proof with the master crop at equal scale. Unknown counts as not passed. A match claim may cite only the conditions that passed.

Done when ten proofs exist, each with a grade.

## 5. Map the location and its reverse

| field | Hem Line value |
|---|---|
| `geography.text` | The customer side faces the counter, with the street window 3 m behind. The counter runs left to right, with the bell at its right end. The rack wall stands 1.5 m behind the clerk side. |
| `geography.landmarks` | street window, counter, bell, rack wall |
| `camera_side` | bell side of the line between Hana and Abel |
| `reverse_rule` | Hana holds frame left and Abel frame right in every view. Abel's single shows the rack wall behind him with the bell at frame right. Hana's single shows the street window behind her with the bell at frame left. |

Write each landmark in `geography.text` with exactly the casing it has in `landmarks`, even at the start of a sentence.

Opening positions in `first_frame`:

| asset | landmark | distance_m | frame_side | gaze |
|---|---|---|---|---|
| hana | counter | 0.4 | left | Abel's hands |
| abel | counter | 0.3 | right | the gown |
| gown | counter | 0 | left | hem toward Abel |

The location reference sets the room only. Composition, camera and color come from each shot unless the asset's `inheritance_clause` says otherwise.

Split the gown's passage like any handoff. The cut falls while the gown travels or on the frame it touches the counter, and the receiving shot plays the rest whole:

- **Approach:** Hana owns the shot as she lays the gown down.
- **Contact and release:** Abel owns the shot from the gown landing flat, through his thumb on the hem, to the lift.

At the cut, check both neighbouring views for the same hand, the same hem side and the same distance. Show every hand arriving on screen rather than implying it from camera travel.

Done when every landmark appears in the text with its listed casing, both reverses state screen sides and backgrounds, and the views on either side of the cut match on hand, hem side and distance.

## 6. Transfer costumes and props, and keep counts

A prop that moves changes state, not identity. Write the move as an on-screen action in a beat. Abel hangs the gown in a shot that still lists `gown_folded`. The first shot that lists `gown_hung` in `active` carries `state_changes` {"gown": "gown_hung"}, even when that shot opens a later scene. Write every handover the same way.

Named cast appear in `first_frame` exactly once each. Background people are a separate count, for example "two customers browsing the rack at frame right, backs to camera." Recount them in every shot. An insert with no characters lists only props. A hand in an insert belongs to an active character.

Done when each new state is declared on the first shot that lists it in `active`, and every shot carries an explicit background count.

## 7. Hand off and verify the return

When Visual Production Studio is present, send it still-only asset work: asset id, state, version, prompt and scar side. When it is absent, use the prompts above yourself.

Check every returned file on three points:

- **Source:** its digest, recorded through the media ledger.
- **Use:** the asset and state it serves.
- **Revision:** it is the version you requested.

A familiar filename is not a sign-off. The director gives final approval.

Done when every reference in use has a digest in `reference_sha256`, a version and the director's approval.
