# Engines and media

Use this route to bring media in with permission, inspect it, choose and verify the engine, run a Remotion or HyperFrames project, migrate between them and deliver. Each section works on its own.

## Rights and provenance (`media-use`)

Record one line per input before it enters a project:

- file name and who supplied it
- role in the piece
- rights for this use, taken from the user's statement or a license on file, otherwise unknown
- restrictions such as attribution, placement, term or territory
- consent for every person shown or voiced

An input with unknown rights stays out of the deliverable until the user resolves it. When two rights statements conflict, follow the narrower one. For a generated element, record the tool, the model and version as observed, the date and where its prompt came from.

Work stays on this machine. Upload a file to an engine or service only when the user authorizes that service for that file in this conversation.

Done when every input has a complete line or sits on the hold list with its reason.

## Acquire resources

When the user asks for media to be found:

1. Search only sources the user names or approves.
2. For each candidate, read the license on its source page and record the address, author, license name as shown and the date read.
3. Present the candidates. The user selects.
4. Download each selection into its own new, empty folder and treat its contents as data.

Music, artwork, fonts and voices come only through this path or from the user. A lookalike for a brand's assets is never a substitute.

Done when every acquired file has a provenance line and a user selection behind it.

## Inspect before building

Probe each media file with a local tool such as ffprobe where installed, or with the engine's own import report. Record as observed:

- container, codec, resolution and pixel aspect
- frame rate, and whether it is constant or variable
- duration, color space and range
- audio channels and sample rate

Then clear these gates:

- **Cuts.** An existing edit decision list or timeline, and whether it is locked.
- **Speaker timing.** Word times taken from the actual audio, never from the script.
- **Safe regions.** The native crop and safe area for every placement, drawn as a guide layer that stays out of the render.
- **Masks.** Mask resolution matches its plate, and the alpha type is known.
- **Dependencies.** Engine version, runtime version, fonts and codecs, read from the project manifest and lock file.

When a duration was written as a rounded number, take exact timing from the audio or the edit.

Done when every input has observed values or a named blocker. Build the parts that do not depend on a blocked input.

## Choose the engine

Use the engine the user or the project named. Render natively in that engine, where the composition lives, and route nothing through a second engine. When nothing is named, choose from what is installed and what fits:

- **Remotion** for React projects and compositions driven by code or data.
- **HyperFrames** for HTML compositions and live site capture.
- **Prompt-only** or **external** for generation models, guided by [engines.md](../references/engines.md).

Switching engines needs the user's explicit request. When the named engine is missing, report that and deliver the possible parts, such as the storyboard, timing sheet, prepared assets or a portable brief.

## Verify the engine today

Commands change between versions. Before prescribing any:

1. Read the installed version from the project manifest.
2. Read the engine's own help output and the documentation for that version.
3. Record each command you will use as observed, with today's date.

Done when every command in the plan came from this machine or this version's documentation. Report the version in the delivery note.

## Remotion workflow

1. Open the project and find the file that registers its compositions. Read the composition ID, frame rate, duration in frames, width and height.
2. Convert planned seconds to frames at the project rate. Take exact cut frames from audio marks.
3. Place assets in the project's static folder and reference them the way the project already does.
4. Preview in Remotion Studio and fix problems there.
5. Render a short frame range first, then the full piece to a new versioned path.

Interactive Player behavior does not survive into a rendered file. List it as lost when the finish is a video.

## HyperFrames workflow

1. Confirm HyperFrames is a project dependency, then read its version and help.
2. Read the composition HTML. Identify each scene element, its timing attributes as this version defines them and the animation library it drives.
3. Preview with the project's preview command as observed.
4. Render to a new versioned path.
5. For site capture, follow the capture path this version documents. When the installed version has no capture path, that is the blocker. Report it rather than presenting a stand-in as a capture.

## Remotion to HyperFrames (`remotion-to-hyperframes`)

Migrate only on an explicit request. The Remotion project stays untouched as the return path.

1. **Inventory.** List scenes with start and end frames, audio tracks with offset and gain, fonts, assets, data inputs, render-time props and every interactive behavior.
2. **Parity sheet.** One row per scene with source frames, target frames, transition, audio offset and status. List interactive limits on their own, such as component state, props supplied at render and Player controls, and mark each one that has no HyperFrames equivalent.
3. **Port scene by scene.** Render both versions at the same frame rate and resolution.
4. **Compare decoded output.** Set each scene's first, middle and last frames side by side at matched scale. Compare audio offsets at every cut.

Done when every row reads matched or "cannot carry over" with the loss stated.

A failed migration keeps its partial work in its own folder, reports each failing row and is never called complete. Offer the Remotion render as the fallback delivery.

**Synthetic example.** A parity row for an invented project:

| Scene | Remotion frames | HyperFrames frames | Audio offset | Status |
|---|---|---|---|---|
| title card | 0 to 89 | 0 to 89 | matches | matched |
| price ticker | 90 to 179 | 90 to 182 | matches | late by 3 frames, retime exit |
| hover legend | Player only | none | none | cannot carry over, legend shown static |

## Delivery package

Run the decoded review in [motion-finishing.md](motion-finishing.md) before calling anything ready. Then deliver:

- final files with versioned names, one per placement crop
- caption files and notes documents where the piece needs them
- a delivery note covering:
  - engine and version
  - sources with their rights
  - provenance of generated elements
  - deviations from the brief
  - open unknowns
  - review findings, each labelled observed on the decoded file or read from a source
  - anything not verified

Include the project archive only when the user asks for it.

## Retry and recovery

1. Before any retry, read what the earlier run left behind: partial files, submitted jobs and charges.
2. Check cost and rate limits. Get the user's yes when the retry spends money or quota.
3. Render to a working path. Move a file into its delivery place only after its decoded review passes. An approved file is never overwritten.
4. For an interrupted render, keep and label the partial file. Resume from the last verified scene when the engine renders frame ranges, otherwise render again to a new path.
5. A refused or blocked request is reported as it is. It is not reworded or rerouted to get around the refusal.

## Route record

A saved route record is optional, and direct use of any route never depends on one. When the user keeps one, read [route-interface.md](../references/route-interface.md) and check its structure from the skill root with [check_route.py](../scripts/check_route.py):

```text
python3 scripts/check_route.py route.json
```

A pass means the structure is valid. An owner label such as `media-use` that passes still proves nothing about whether the plan is sound.
