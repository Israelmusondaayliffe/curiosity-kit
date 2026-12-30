# Build a character

Use this when the operator wants one character that holds across new poses, new light and new shots. The result is an identity card the operator pastes into every later prompt. This playbook writes text only. The operator runs any generation and decides what becomes master.

## Sort each trait by what can move it

Read only the references the operator supplied. Place each trait in one row:

- **Fixed:** true in every pose and every light. This covers silhouette, proportions against the character's own head ("legs about two heads long"), materials, colors under neutral light, marks, and the side each asymmetric detail sits on.
- **Light-bound:** how a fixed trait answers light. Write the material, not the shade. "Matte wool that goes near-black in shadow" survives dusk. "Dark coat" invites a repaint.
- **Pose-bound:** what swings, folds or hides, such as coat tails or a hood that falls back.

Name every side from the character's own body. "Satchel on her own left hip" stays true after a turn. "Satchel on frame right" breaks at the first turn.

Give each held prop an owner line with the hand, the grip and the idle position.

Record age, ancestry or any protected trait only when the operator states it as a design choice. Leave anything a reference merely suggests off the card.

## Fill missing views honestly

List every view no reference shows, such as back, crown, soles, or the inside of a prop. Mark each one unknown. Beside it, write one proposal labelled proposed, plus a turnaround prompt the operator may choose to run. A proposal joins the card only after the operator approves an image of it. That approved image is the evidence.

```text
CHARACTER: <name>
FIXED: <traits, sides named from the body>
LIGHT-BOUND: <material and how it shifts>
POSE-BOUND: <what moves or hides>
PROPS: <prop>: <hand>, <grip>, <idle position>
OBSERVED IN: <supplied reference names>
PROPOSED, AWAITING APPROVAL: <view>: <proposal>
UNKNOWN: <view or trait>
```

## Worked example (synthetic)

Wren Bramble is an original felt puppet lamplighter. Two front references show an ochre felt coat, three brass buttons, a patch on her left elbow and a lantern in her right hand. No reference shows her back.

The first card said "ochre coat, shiny buttons, lantern." The operator ran a dusk shot. The rejection was visible in the image: the buttons read silver, and after a three-quarter turn the lantern sat in her left hand.

The recovery rewrites only those two lines:

- "three polished brass buttons that stay warm gold in blue dusk light"
- "lantern in her own right hand, fist over the top ring, hanging at knee height"

Her back stays unknown, with this proposal: plain ochre back with a single centre seam.

```text
Wren Bramble, an original felt puppet lamplighter, seen from directly behind, standing straight in flat neutral light. Ochre matte felt coat with one vertical centre seam and no hood. Brass lantern in her own right hand, fist over the top ring, hanging at knee height. Felt patch on her own left elbow. Plain grey background.
```

The card is done when every trait sits in one row, every side is named from the body, every prop has an owner line, and every missing view reads unknown or approved.
