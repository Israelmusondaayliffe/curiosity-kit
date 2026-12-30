# Motion and authored video playbook

## motion-graphics

**Decision.** First decide whether the shot needs real source material.

- **Form categories** use supplied content: kinetic type, stat, charts, logo reveal and lower thirds.
- **Source-led categories** need authentic supplied or captured evidence before the design locks: news, tweet, webpage, asset fusion and maps.

These shots usually run 3 to 10 seconds, with no narration arc.

**Needs.** Category, duration, fps, canvas, palette, font and exact text or data. Retrieval, capture and model localization each need authorization.

**Steps.**

1. Draft `shot-plan.json`.
2. Adopt or source assets, then review the candidates and record provenance and rights.
3. For asset fusion, measure the regions and visually verify the marked box.
4. Lock the design around the real assets, then build, inspect and render.

**Commands.** `locate.mjs` for grounding. `bake-basemap.mjs` for real-basemap maps.

**Output.** One short render.

**Fails when.** A coordinate, value or post is invented, or an asset-dependent shot is quietly made asset-free.

**Check.** The final frame holds correct labels, values and attribution, and the easing settles on the planned end state.

## graphic-overlays

Stage [the composition](../assets/overlays/composition.html) as `composition.html` in a fresh, approved project. From `assets/overlays/`, place the three WOFF2 files in the project's `project/assets/fonts/`, `gsap.min.js` in `project/assets/vendor/` and the circle example beside the composition if used. Place `scripts/compile-animations.js` at `project/scripts/compile-animations.js`. Check those local requests before reviewing motion. Preserve the license notices.

**Decision.** Use this job for cards over a complete source clip that keeps playing. Plain subtitles belong to embedded-captions, and a standalone sting belongs to motion-graphics. Recutting or retiming the source is a separate request.

**Needs.** Source clip, ratio, style, density, and whether the user wants a plan or an MP4. Ask once about any missing choices.

**Steps.**

1. Probe the clip into `metadata.json`, reading the frame rate as a fraction.
2. Extract the audio and transcribe it locally into `transcript.json`.
3. Correct the words without moving their times.
4. Plan the cards in `storyboard.json`.
5. Author each card fragment and assemble one deterministic GSAP composition.
6. Render and keep the source audio in `output.mp4`.

**Commands.** `ffprobe`, `ffmpeg` and an installed `hyperframes`. Never use a downloading npx. Use `compile-animations.js` and `geometry.mjs`.

**Fails when.** The renderer is missing. In that case deliver the fragments and name the unrun stage. An FFmpeg diagnostic is not a HyperFrames render.

**Check.** Each card appears at its transcript time, the subject stays readable at both ratios, and the full duration and source audio are preserved.

## slideshow

**Decision.** Build an interactive HTML deck only when that format is wanted. If PPTX, Slides or a video could be meant, ask. Main-path video export and notes-to-TTS are unimplemented.

**Needs.** Audience, purpose, claim order, canvas, assets, notes, main path and branches. The engine, player, GSAP and browser must already be installed.

**Steps.**

1. Write one claim and one visual per slide.
2. Give each scene a unique composition ID, a finite start and a positive duration.
3. Register the paused timelines.
4. Add exactly one literal slideshow JSON island holding slides, slideSequences and hotspots. Keep each hotspot region within 0 to 100, and escape `<` in serialized values.

**Commands.** `standalone-support.js`, for the bare-player adapter only.

**Output.** The authored composition plus a runnable presenter entrypoint.

**Fails when.** A runtime is missing, in which case deliver the source with status UNRUN or BLOCKED. It also fails when the continuous composition is rendered and called main-path export.

**Check.** Keyboard navigation works, one branch can be entered and left, and presenter notes stay hidden in the audience view.

## remotion-to-hyperframes

**Decision.** Migrate only on an explicit request to port existing Remotion source. The conversion is one-way, and the original project stays intact.

**Needs.** The selected composition, its props, fps, durationInFrames, dimensions and versions. Work in an authorized isolated copy, with no installs and no imported project scripts.

**Steps.**

1. Inspect the registry, components, media and timing.
2. Scan the source. Stop on blockers: state-driven animation, effects with dependencies, unresolved async metadata, or third-party React UI.
3. Map each component.
4. Resolve scene boundaries in integer frames.
5. Record approximations and losses.

**Commands.** `lint_source.py` is an advisory regex scan: 0 means no blockers, 1 means blockers, 2 means a setup error. Also `clock-map.mjs`, `frame_strip.sh`, `render_diff.sh` and `compare_media.py`.

**Output.** A separate HyperFrames project, the mapping, `TRANSLATION_NOTES.md`, and comparison evidence when renderers exist.

**Fails when.** An empty scan is called compatible, the clock shifts or a layer is missing.

**Check.** Matched frames, timing and media agree before and after the conversion.

## general-video

**Decision.** This is the native authoring fallback when no specialist fits. Build only the requested piece and keep the engine the user selected.

**Needs.** Length, format, style, brand documents and rights. For a vague brief, clarify only the audience, platform, content priority and whether variations are wanted.

**Steps.**

1. Read `frame.md` or `DESIGN.md`.
2. Write a one-sentence visual idea and a compact design spec.
3. Plan scenes for multi-scene work. Use modular subcompositions at three or more hard boundaries.
4. Lay out each hero moment, then animate with explicit start and end states.
5. Use no render-time network, wall clock or unseeded randomness.

**Commands.** None bundled.

**Output.** The requested aspect, duration and export.

**Fails when.** Unrequested scenes appear, elements collide, or data is fabricated.

**Check.** The start, end and one scene boundary match the request, and seeking forward and back gives identical frames.

## Build and attribution

Choose the resolved locally installed runtime. Registry downloads require user authorization. For a shot, read top-level `block` and `customize`. Accept an older nested directive only when the top-level one is missing or identical. Stop on conflicting values. Use the chosen block to drive the build. Verify the renderer actually offers the requested format before promising transparency or a codec.

Map attribution follows the selected provider. For example, Esri, Maxar, Earthstar Geographics on the imagery they supply, or © CARTO, © OpenStreetMap where those layers apply. Preserve the actual visible credit. Locate only the requested region using the approved grounding source (RSVP, ACL 2025). A [circle highlight](../assets/overlays/circle.html) demonstrates the asset overlay.
