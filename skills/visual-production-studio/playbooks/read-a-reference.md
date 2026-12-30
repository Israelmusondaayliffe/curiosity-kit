# Read a reference

This playbook turns one reference image into a build spec that an operator can act on. The spec keeps what the frame shows apart from what it only suggests. A later run then copies the evidence and treats every guess as adjustable.

## Grade every claim by what would overturn it

Write one claim per line and give it one of three grades.

- **Seen.** A region of the frame shows the claim directly. Name the region, for example "lower left, linen weave, warm grey." Material observations belong here, such as gloss against matte, translucent edges, wear and weave.
- **Read.** A judgement you reach by comparing parts of the frame. Crop intent, horizon height, placement and lighting ratio belong here. To estimate the ratio, compare the lit plane of one surface with its own shadow side in stops, and name that surface.
- **Guessed.** Anything the pixels cannot settle, such as focal length, aperture, sensor, film stock, retouching or styling choices. Each guess names the cue it rests on and the cue that would overturn it.

Leave camera fields empty unless the operator supplies metadata. If metadata is supplied, quote it, mark it as supplied and check it against the frame. A stated 24mm with flat perspective is a conflict to report. Do not repeat it as a value.

Describe people by pose, clothing, gesture and position in the frame. Keep identity, age and protected traits out of the spec.

Decide whether the frame is the whole composition or a fragment of one. Several elements clipped at one edge, with visual weight pulling toward that edge, point to a deliberate crop. A hand cut at the wrist with empty space on the opposite side points to a loose source. Record which reading you chose and why.

## Return shape

```text
Reference: <operator's label>
Seen:
- <region>: <observation>
Read:
- crop: <deliberate or fragment>, because <cue>
- light: key from <direction>, about <n> stops over shadow on <surface>
Guessed:
- <claim>, rests on <cue>, overturned by <cue>
Not recorded: lens, aperture, shutter, sensor
```

## Worked example (synthetic)

The reference shows a pale celadon teapot on folded linen beside a window. The first draft of the spec includes the line "Shot on 85mm at f/1.8."

That line is rejected. The frame records no focal length, and the soft background could come from distance as easily as from aperture. The line names no cue and no overturning cue, so it fails the Guessed grade.

To recover, replace only that line with "Moderate telephoto look. Rests on the near-equal ellipses of the lid rim and base rim. Overturned by visible convergence in the window frame." Every other line stands.

## Portable reconstruction

Write this only when the operator asks for it. Build it from the Seen and Read lines first. Add Guessed lines last, phrased as looks rather than settings. Use no single family's syntax, so the text can be pasted into any tool. For the synthetic teapot:

```text
A pale celadon ceramic teapot with a glossy glaze rests on loosely folded warm grey linen. Soft window light comes from the left, about two stops brighter than the shadow side of the pot. Square framing, with the spout cropped at the right edge on purpose. A moderate telephoto look with gentle background softness. A muted, cool palette with one warm highlight on the lid knob.
```

## Done when

Every line carries a grade. Every Guessed line names both of its cues. Camera fields are empty or quoted from supplied metadata.
