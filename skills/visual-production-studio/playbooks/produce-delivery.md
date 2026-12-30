# Media, route and delivery playbook

## media-use

**Decision.** Take the cheapest lane that meets the need, in this order:

1. Adopt a project-local asset.
2. Use an explicitly permitted cross-project cache.
3. Use an approved acquisition adapter.

Search, generation and capture are separate operations.

**Needs.** The asset's type, subject, role, aspect, duration, transparency and rights. A key or an installed binary shows capability, not permission. Transmission, payment and provider choice need approval, and there is no fallback across providers.

**Steps.**

1. Read the inventory.
2. Match by exact identity and verify the path.
3. Adopt without network access.
4. Freeze, inspect and register the accepted media, then regenerate `index.md`.

Run resolver calls one at a time per project.

**Commands.** `resolve.mjs`.

**Output.** Local frozen media recorded in `manifest.jsonl`.

**Fails when.** A missing provider is covered by an invented download, or a private asset is promoted by default.

**Check.** Every record lists its source, license, authorized use and local path. Unknown probe values stay unknown.

## route-planning

**Decision.** Save a route only when it helps. Choose one primary owner, add only the supporting methods that are needed, then choose the runtime after the deliverable and dependencies are known. Keep any engine or model the user requested.

**Needs.** Objective, audience, duration, dimensions, platform, supplied assets and delivery.

**Steps.**

1. Copy `route-template.json` into the task workspace and fill it in.
2. Validate the route.
3. Load only the selected method.
4. End any rendered delivery with video-delivery-qc.

**Commands.** `validate_route.py`. Exit 0 means valid structure, 1 means invalid structure, 2 means a read or JSON failure.

**Output.** A route file, which proves no media readiness.

**Fails when.** A dependency does not exist, or a fractional duration is rounded to pass the check.

**Check.** The route names the deliverable, the engine and the available inputs.

## video-delivery-qc

**Decision.** Bind the review to the exact current file and keep each check separate:

- technical
- visual and motion
- audio
- caption and source fidelity
- access

**Needs.** The file, the brief, and the requested dimensions, fps, duration tolerance, audio, captions and alpha.

**Steps.**

1. Hash the file.
2. Probe it.
3. Watch the start, the end, the transitions and the peaks.
4. Listen to the audio.
5. Compare the captions against the approved transcript.
6. Repair the smallest owned source, re-render, and inspect the new file.

**Commands.** `inspect_delivery.py`, using only the requirements the user requested. Start from `inspection.md` and `qc-report-template.md`.

**Output.** A report giving pass, fail, untested or blocked for each check. Publishing is a separate step.

**Fails when.** The duration is wrong, required audio is missing, a frame is unreadable, or the evidence is stale.

**Check.** Every requested value matches what was observed in the decoded file.

Run `python3 scripts/inspect_delivery.py --help` to check the local inspector before selecting inputs. No authorization to upload is implied.
