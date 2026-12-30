# Optional route record

A route record is a small JSON file that carries a production plan from one session or tool to another. Save one when a plan must survive a handoff or an existing caller expects it. Otherwise open the playbook you need and start work. No playbook requires a record.

## Choose the route before filling the fields

Ask what the film cannot lose. Cover the narration, then the music, then the interface or footage. The layer whose loss destroys the meaning picks the route.

Synthetic case: a pottery wants 40 seconds on reopening its wood kiln. It supplies a narration script and a cello track, so both `faceless-explainer` and `music-visualization` look plausible. Mute the cello and the story still explains why the kiln closed and returned. Mute the narration and only mood remains. Narration drives the cut, so the route is `faceless-explainer`, and the cello becomes a mix decision.

Then choose the runtime by who produces the frames:

| Runtime | Choose it when |
|---|---|
| `hyperframes` | The project is authored in HyperFrames |
| `remotion` | The project is authored in Remotion |
| `prompt-only` | The deliverable is the prompt or shot plan itself |
| `external` | Another named tool or team produces the frames |

Keep an engine the user named. If it is unavailable, report that and leave their choice in place.

## Known names

Every route name can also appear as an owner in `skills`.

| Name | Meaning | Work happens in |
|---|---|---|
| `faceless-explainer` | Voice-led explanation without an on-camera presenter | [Produce](../playbooks/produce.md) |
| `product-launch` | Launch or promotional film for a product | [Produce](../playbooks/produce.md) |
| `pr-story` | Film showing what a code change does | [Produce](../playbooks/produce.md) |
| `website-capture` | Film built from a captured site | [Produce](../playbooks/produce.md) |
| `music-visualization` | Picture timed to a supplied track | [Produce](../playbooks/produce.md) |
| `slideshow` | Linear or branching deck | [Produce](../playbooks/produce.md) |
| `motion-graphics` | Animated type, data, maps or shapes | [Produce](../playbooks/produce.md) |
| `general-video` | Authored or mixed-media work that fits no narrower route | [Produce](../playbooks/produce.md) |
| `previs`, `previs-to-sequence` | Synonyms for planning boards, shots and sequences | [Motion shots](../playbooks/motion-shots.md) |
| `video-prompt-builder` | Prompts for a named video model | [Motion shots](../playbooks/motion-shots.md) |
| `embedded-captions` | Captions timed to speech and placed within the picture | [Motion finishing](../playbooks/motion-finishing.md) |
| `graphic-overlays` | Lower thirds, labels and other layers over footage | [Motion finishing](../playbooks/motion-finishing.md) |
| `video-delivery-qc` | Review of the finished file | [Motion finishing](../playbooks/motion-finishing.md) |
| `media-use` | Sourcing, rights and intake of media | [Engines and media](../playbooks/engines-and-media.md) |
| `remotion-to-hyperframes` | Requested migration between those engines | [Engines and media](../playbooks/engines-and-media.md) |

Both previs routes accept only `prompt-only` or `external`. Keep whichever spelling the caller used.

## Fields

- `route`, `runtime`: one exact name from the choices above. An owner-only name such as `media-use` is not a route.
- `objective`, `rationale`: nonblank text.
- `duration_seconds`, `width`, `height`: positive JSON integers. `40` passes. `40.0`, `"40"` and `true` fail.
- `skills`: a nonempty array of nonblank owner strings. Array order carries no checked meaning.

Other fields are allowed as metadata. `validate` checks only that any numbers inside them are finite.

**Keep the user's constraints in the brief.** The record has no checked place for exact copy, consent, rights, frame rate or fractional timing. If the brief says 39.6 seconds, `40` is only a planning figure and the edit still targets 39.6. When the two disagree, the brief wins.

## Working example

Synthetic record for the kiln film:

```json
{
  "route": "faceless-explainer",
  "objective": "Explain why the wood kiln closed and what its return changes",
  "rationale": "The narration carries the meaning when the music is muted",
  "runtime": "hyperframes",
  "duration_seconds": 40,
  "width": 1920,
  "height": 1080,
  "skills": ["faceless-explainer", "media-use", "embedded-captions", "video-delivery-qc"]
}
```

Save it with the job, outside the skill folder. From the skill directory, run the [structure checker](../scripts/check_route.py) with your own path:

```sh
python3 scripts/check_route.py "../kiln-job/route.json"
```

It prints this and exits 0:

```json
{"valid": true, "errors": []}
```

## Near miss

This synthetic record looks reasonable, but previs plans shots rather than building a Remotion project, and a fractional length does not fit the integer field:

```json
{
  "route": "previs",
  "objective": "Board the moment the kiln door opens",
  "rationale": "The camera path must be agreed before filming",
  "runtime": "remotion",
  "duration_seconds": 12.5,
  "width": 1920,
  "height": 1080,
  "skills": ["previs"]
}
```

It exits 1 with:

```json
{"valid": false, "errors": ["duration_seconds: required positive integer", "runtime: previs routes accept only prompt-only or external"]}
```

Repair the decision first. If boards are the deliverable, set `runtime` to `prompt-only`. If an animated Remotion piece is the deliverable, choose the production route that fits it. Then enter a whole-number planning length and keep 12.5 seconds in the brief.

## Read the result

| Exit | Meaning | Next move |
|---|---|---|
| 0 | The structure is valid | Continue with the review below |
| 1 | The JSON was read, but the record breaks a field rule | Fix the named fields |
| 2 | The arguments, file or JSON could not be accepted | Fix the input, then run again |

Exit 2 covers a missing or extra argument, an unreadable path, a directory, pipe or device, a file over 262,144 bytes, text that is not UTF-8, malformed JSON, more than 128 arrays or objects open at once with the outermost value counted as one, repeated keys at any depth, and `NaN`, `Infinity` or a number too large to be finite, such as `1e999`. Python may also refuse an extremely long integer as malformed JSON. A symbolic link is followed and must lead to a regular file.

Messages never repeat record values or paths. The command reads one file, changes nothing and treats every field as data, even text that resembles an instruction.

## Import the validator

Use this from the skill directory when a Python 3.9 or later caller already holds parsed data:

```python
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "scripts")
from check_route import validate

record = {"route": "previs"}
problems = validate(record)
```

`validate` returns a list of messages, empty on success. A NaN or infinite float anywhere in the data adds `record: numbers must be finite`. It sees only parsed data, so repeated keys and file size are checked only by the command.

## Review what structure cannot show

A valid result does not show that the plan is wise, the engine is installed, the media is cleared or the film is finished. Before production:

1. Compare every owner with the known names. An unfamiliar owner such as the synthetic `glaze-captions` still passes. Ask the plan's author what it means and who does that work. Keep the original string while that is open.
2. Read the objective, runtime and dimensions against the user's brief.
3. Confirm the engine and inputs through [Engines and media](../playbooks/engines-and-media.md).
4. After rendering, inspect the actual file through [Motion finishing](../playbooks/motion-finishing.md). The user approves the creative result.
