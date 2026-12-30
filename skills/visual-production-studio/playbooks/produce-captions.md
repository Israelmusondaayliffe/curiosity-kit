# Embedded captions playbook

## embedded-captions

**Decision.** Pick one caption identity before authoring.

- **Cinematic.** The live cinematic engine runs the ten column-flow DNAs: cream, ink, editorial, keynote, documentary, loud, neon, glitch, chrome and velocity.
- **Theme.** The theme engine runs the themed identities listed in the identities list in `styles.json`. `anchor` is the quiet verbatim rail.
- **Standard.** Standard is retired and anchor serves its role. No Standard compiler is available, so do not revive one.

If the user names an identity, use it as a standalone selection. Otherwise shortlist two or three identities that fit the scene, recommend one and let the user choose. A custom look the user describes is mapped to the nearest registry identity, with its differences stated. It stays unvalidated until it passes the checks below. Respect each identity's delivery qualification, including `rail: unvalidated`.

**Needs.** A speech-bearing clip that the user supplied or that is cleared or synthetic. Also the audience, platform, reading priority and output format. The footage and voice stay authoritative: never generate replacement speech or rebuild the video.

**Admit the shot.** Probe the clip with ffprobe and view frames at 20, 50 and 80 percent.

- **Accept** a steady single speaker with intelligible speech, at least three seconds long, with free text space.
- **Reject or propose splitting** a clip with silence, an untrustworthy transcript, several speakers, cuts or heavy baked text.
- **Place captions** inside the actual content rectangle. A region with luminance under about 60 takes light type. From 60 to 180 it needs a scrim. Above 180 it needs opaque type or ink.

**Setup.** Use an approved local HyperFrames checkout. Set `HYPERFRAMES_ROOT` to its absolute path before transcription, layout and rendering. Missing dependencies leave those steps unrun. Check model availability before any download.

**Steps.**

1. Copy the approved clip to `source.mp4` and record its SHA-256 and tool versions.
2. Prepare and transcribe, then fill timings.
3. Build with the selected engine, matte if needed, then render and composite.
4. Keep every spoken word unless the user approves editorial coverage. Store the full transcript separately.

**Commands.** In order: `prepare.sh`, `transcribe.cjs`, `fill-timings.cjs`, then `make-cinematic.cjs` or `make-theme.cjs`, then `matte.cjs`, then `render-and-composite.sh` or `render-theme.sh`. The checks are `check-timing.cjs`, `check-overflow.cjs`, `check-occlusion.cjs`, `preview-frames.cjs` and `verify-media.cjs`. Run these only when rendering is authorized.

**Output.** A prompt-only request gets a caption plan. Otherwise deliver a preview or a rendered composite with its source receipt.

**Fails when.** Words drift from the speech, text overflows or covers the subject, a font or stroke is missing, or an archived example is treated as a tested route.

**Check.** Timing proof: every caption word matches the transcript at its spoken time. Render proof: decoded first, middle and last frames show readable captions inside safe zones over the unchanged source.

Use [the 36 style definitions](../assets/captions/styles.json) to choose a visual identity. Check [font requirements](../assets/captions/PUBLIC-RELEASE.md) for Nightcity. Preserve the original transcript. `make-cinematic.cjs` builds the plan from `cinematic.json` and then calls `make-composition.cjs`, so use `make-composition.cjs` directly only for a prepared timed plan. Check a designated hero in the base composition `index.html` separately from any `rail.html`, which may omit it by design. For the 26 theme definitions run make-theme.cjs on a project with theme.json and transcript.json. Set CAPTION_GSAP_PATH to an approved local GSAP runtime before compiling. The supplied runtime is under assets/music/motion-primitives/assets. Verify index.html and any separate rail.html at the first word, at a transition and at the last word. A manifest alone proves neither visible text nor delivery.
