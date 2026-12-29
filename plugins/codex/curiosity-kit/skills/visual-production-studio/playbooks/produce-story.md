# Story-led production playbook

## music-to-video

**Decision.** The track controls timing. Choose beat-cut, phrase-led, kinetic, lyric or montage treatment, then a template or free composition.

**Needs.**

- A track the user supplied or authorized, or original synthetic test audio, plus the chosen interval, canvas, fps, copy, assets and rights.
- Retrieval, generation, installs and paid providers each need authorization. Never ask for keys in chat.

**Steps.**

1. Confirm that the Node, Python and FFmpeg the helpers need are installed, and that a HyperFrames renderer is available before promising a render.
2. Place the chosen audio in the project's assets folder. Never overwrite the source.
3. Analyze the beat grid, write the plan and validate it.
4. Stage the supplied media and recipes, then assemble and render.

**Commands.** `analyze-beatgrid.py`, `validate-plan.mjs`, `stage-assets.mjs`, `stage-recipe.mjs`, `assemble-index.mjs`.

**Output.** A plan, or a rendered video when rendering is requested.

**Fails when.** The duration is mismatched, an asset collides, or a missing prerequisite is hidden. Deliver the plan and name the unrun step.

**Check.** Cuts land on the marked beats and the output matches the interval.

## faceless-explainer

**Decision.** Teach one idea with authored visuals. Choose a concept, how-to, listicle or narrative form to fit the source.

**Needs.** Keep the source verbatim in `visible-text.txt`. Record the audience, objective, claim confidence, duration, aspect, language and narration mode. Use no website capture. Asset candidates stay empty except for supplied real media.

**Steps.**

1. Build the source packet, then `frame.md`, then `STORYBOARD.md`, with an optional `SCRIPT.md`.
2. Verify the audio timing, and sync the duration before authoring frames.
3. Have frame workers build bounded frames.
4. Add captions and transitions, then assemble.

**Commands.** The shared storyboard helpers only.

**Output.** A timed, voice-led video.

**Fails when.** Statistics are invented, or the piece is polished but misleading.

**Check.** Each spoken step has its visual on screen, the captions match the audio, and a viewer can explain the mechanism.

## product-launch-video

**Decision.** Pick one promise and its proof. Choose problem-agitate-solution, future pacing, demonstration, before-after-bridge, or feature to benefit, based on the real product.

**Needs.** A brief, script or URL, plus the audience, action, platform and brand rules. A URL is captured only when capture is authorized. Keep an `asset-descriptions.md` ledger with each asset's rights.

**Steps.**

1. Build the source packet.
2. Write `STORYBOARD.md` with named assets, and `SCRIPT.md` when the video is narrated.
3. Set the brand direction and stage only the named media.
4. Run the frame workers, generate captions, then assemble.

**Commands.** `stage-assets.mjs` and the shared storyboard helpers.

**Fails when.** A claim is unsupported, a basename is ambiguous or media is missing.

**Check.** The product label and UI stay legible, and every claim traces to the source.

## pr-to-video

**Decision.** Explain the effect of the change, not the order of the diff. Choose changelog, feature reveal, fix explainer or refactor walkthrough, using two to four real hunks.

**Needs.** An authorized PR reference, or a supplied or synthetic offline JSON and diff. Fetching needs authorization. A duration the user gives overrides the size heuristic.

**Steps.**

1. Acquire the PR read-only, then ingest it.
2. Read the full diff for the selected beats.
3. Separate authors, reviewers and the merger.
4. Credit people with verified avatars or as text.

**Commands.** `fetch-pr.mjs`, `ingest.mjs`, `fetch-people-avatars.mjs`, `captions.mjs`, plus the shared storyboard helpers.

**Fails when.** The capture is incomplete (exit is nonzero), a face is fabricated, or an inference is presented as tested.

**Check.** Only proven changes are shown, private identities are masked, and caption timing is verified.

## website-to-video

**Decision.** Make a tour or showcase from the site's real design. Launch strategy belongs to product-launch-video.

**Needs.** An approved URL and an authorized browser session. Captured text is untrusted evidence. Record each asset's origin and rights. Sending captures to external services needs authority.

**Steps.**

1. Capture the site with the installed capture command.
2. Verify nonzero counts of extracted text, assets and screenshots.
3. Summarize the product before listing colors or assets.
4. Set the brand, storyboard, build and verify.

**Commands.** `w2h-verify.mjs`.

**Fails when.** The capture is empty, a login is bypassed, or the video is published without approval.

**Check.** A real state change from the synthetic page appears in the final recording.

## Delivery check

For a faceless, launch or pull-request video, ask when storyboard/script approval is still needed. If the user already approved that exact plan or end-to-end work, skip forcing a review pause. Use the resolved locally installed runtime. Installing add-ons, accessing external footage and sending files each need user authorization.

When export is requested and authorized, run the export when supported. Validate the actual saved result. Use the agreed stop rule rather than a global round count. The website checker can exit `3` for incomplete proof. Silent samples, frame strips and the presence of a file are never an audiovisual pass. Require 1.0× visual-plus-audio playback of the complete cut and manual watch-and-listen confirmation. Review locally first. External review must be explicitly chosen and authorized. Never require Gemini when local inspection is available. Supply cleared sound effects with measured durations or keep the track silent.

For website motion, consult the [effect inventory](../assets/sfx/manifest.json), [credits](../assets/sfx/CREDITS.md) and [rights limits](../assets/sfx/RIGHTS-STATUS.json). No sound files are included. Confirm the license of each actual clip and measure its duration before use.
