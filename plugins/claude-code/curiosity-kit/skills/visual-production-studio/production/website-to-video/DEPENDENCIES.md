# Website video dependencies

The workflow's stage references and full capability inventory are local; the HyperFrames engine/companion library is external. Preserve this distinction. No generic renderer, source snapshot or plugin description proves native feature parity.

Use an already approved installed executable and record its exact version/build; plain hyperframes commands in references stand for that verified executable. Do not let npx install an unpinned package. Check capture, auth status, init, lint, validate, snapshot, play/Studio, render, TTS and transcription help against the selected version. Record browser, GSAP/shader adapters, codecs and output alpha requirements. Provider auth/setup, downloads and transmissions require their normal authority; do not store keys in project .env or request them in chat.

## Local render assets and registry authority

For shader builds, stage the selected installed HyperFrames browser shader bundle and an approved, pinned local GSAP file before authoring the HTML. These original examples target GSAP 3.14.2; use another version only when the selected engine and workflow have already qualified it. Record versions, absolute source paths and verified hashes. Render from project-local files only; if a required local asset or its verified pin is unavailable, mark that route BLOCKED without CDN, install or download fallback. See [local staging](references/step-5-build.md#local-shader-staging).

A registry add or an example import that fetches content needs explicit user authorization for that dependency and download. Use the verified installed executable, not `npx`. If an item is absent and authorization is missing or denied, do not invoke an add, example import or network-dependent discovery; use an already available, authorized alternative if it meets the brief, or report BLOCKED and name the required dependency.

## External companion references

The pinned source expected the HyperFrames skill's techniques.md, text-effects.md, html-in-canvas-patterns.md, transitions.md and transitions/ recipes, css-patterns.md, audio-reactive.md, captions.md, typography.md, motion-principles.md, dynamic-techniques.md and video-composition.md. These actual bodies are not in this owner-local bundle. Their former relative links now point here rather than pretending those files exist. Use the actual installed official companion guidance for the selected technique; if absent, identify the specific technique as BLOCKED/UNRUN. The retained capabilities.md is a source inventory, not replacement execution documentation.

Other named external contracts: skills/hyperframes/scripts/animation-map.mjs; hyperframes-animation/rules/asr-keyword-glow.md; core/GSAP/captions/media/registry/contrast references; animate-text JSONs; registry blocks and 3D device assets. Record which are required by the chosen storyboard, and verify availability individually. Do not load all companions by default.

HTML-in-canvas drawElementImage/layoutSubtree needs the exact supported Chromium feature/flags and a real capability probe. A missing feature cannot be made available by prose. Shader names come from the selected runtime's supported registry; write runtime-capabilities.json {version,supportedShaders} when using them. Current root data-duration semantics differ from some legacy duration-anchor recipes; use the tested selected engine's contract.

## Assets and providers

Capture and Step 6 snapshot/beat review require no paid vision service. Local direct image inspection is a first-class approved route for both captured assets and beat descriptions, labelled with its actual author; never require Gemini when local review is available. Optional Gemini descriptions transmit images to a separate recipient and require explicit user provider choice, authority, budget and secure credential setup. HeyGen/ElevenLabs/Kokoro voice paths are separate; provider switching is not automatic permission to upload a script. Local model availability and first-load/download needs must be checked.

The 17 source MP3 payloads are excluded because per-track author/source URL/download-date/license evidence is absent. Historical attribution and exclusions remain in CREDITS.md and RIGHTS-STATUS.json. The 19 cue names remain in manifest.json as examples with unknown durations, not available audio. Supply licensed local clips, retain their terms/provenance and populate the project's `sfx/manifest.json` with actual filenames, measured durations and inspected descriptions. The existing cue, trigger, volume and duration interface is unchanged; source aliases need not be recreated. Missing requested SFX block delivery, while an explicitly SFX-free plan can proceed. Captured logos, imagery, fonts, UI, music and 3D assets also require appropriate intended-use rights.

## Verification boundary

`w2h-verify.mjs` (invoked relative to `<METHOD_DIR>/scripts/w2h-verify.mjs`, without searching `$HOME`) is static source analysis of both manifest-driven architectures. It never listens or renders. PASS rows apply to named static checks only; dynamic timelines, whole-beat pacing, actual brand visibility, audio and motion need fresh actual-speed 1.0× visual-plus-audio playback evidence (silent frame samples, including 5fps extracts, are visual-only checks and never an audiovisual pass). Exit codes are `2` for usage/CLI error, `1` for any static `FAIL`, and `3` for incomplete evidence (`UNKNOWN`, `BLOCKED`, or `UNRUN`, including unrun manual playback); unrun playback never becomes a pass. Complete delivery also requires actual artifact/access verification. Cloud localhost does not establish user-accessible preview.
