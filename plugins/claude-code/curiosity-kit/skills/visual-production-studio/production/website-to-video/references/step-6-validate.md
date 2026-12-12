> Current qualification contract: read METHOD.md first. This detailed source procedure preserves the original review depth; static checks, skipped architectures, inaccessible previews and unreviewed motion/audio must remain UNKNOWN/UNRUN. Deliver the full report as an attachment where supported. Export scope follows the actual user request and selected runtime flags, not an assumed command below.

# Step 6: Validate & Deliver

This is the quality gate. Before the user sees anything, YOU verify that the video matches the storyboard, the creative direction from Step 2, and DESIGN.md. Deliver something you'd be proud to post with your name on it.

## Final check against the brief

Before declaring readiness, check the actual artifact against the brief, DESIGN.md and STORYBOARD.md. Reuse Step 5's per-beat evidence; refresh changed beats and adjacent checks. An accessible preview can be shared as incomplete with its exact gaps labeled.

- Check current-file lint/validation, relevant contrast and visible brand/layout evidence.
- Attach the full verifier report, preserving failed and incomplete states. If optional external animation-map is absent, record it UNRUN and use runtime seeks and timeline reads for the evidence they provide.
- For an audiovisual pass, observe actual-speed playback with both motion and sound. Silent frame samples are visual-only, NEVER an audiovisual pass; label any unobserved modality.
- Fix blocking defects within the task-specific repair budget; hand back the evidence and the next decision if repeated fixes to one cause do not help or require authority outside the brief.

### w2h-verify: the source of truth

The skill ran for months on agents reading "REQUIRED" and skipping anyway. The verify script ends that. It computes facts the agent cannot fudge:

- **Required artifacts present** (STORYBOARD.md, DESIGN.md, SCRIPT.md, index.html)
- **Brand visuals used**: at least 1 beat must reference a captured `hero-*`, `image-*`, or `svgs/*.svg` asset (logo doesn't count). Catches the "9% asset usage / brand isn't visually present" failure.
- **Headline font-size**: per-beat, the largest CSS `font-size` must reach the canvas floor: 80px on a 1080px short side, scaled to the root canvas's shorter side (`round(80 × short side ÷ 1080)`, using the root `data-width`/`data-height` in index.html). So the floor is 80px at 1920×1080 or 1080×1920, 53px at 1280×720 (a 60px headline passes) and 160px at 3840×2160. With no usable root size the verifier assumes 1920×1080 and says so in its report. Catches the "headlines too small to read" failure that surfaces later as inspect `clipped_text` errors.
- **Timeline coverage**: per-beat, GSAP event positions must span ≥70% of the beat's `data-duration`. Catches "webpage not shot" failures where the beat has entrance tweens then goes static.
- **Shader transitions consistency**: shaders declared in STORYBOARD.md must appear in index.html (with HyperShader runtime present, not just as SFX file references).
- **SFX timestamp drift**: storyboard `t=X.Xs` vs index.html `data-start=X.X`, picks the closest index timestamp per file for multi-timestamp SFX.
- **Beat duration consistency**: storyboard's beat ranges (`B4 - Name | 16.600 – 21.000s |`) must match `data-duration` in index.html within ±0.5s. Catches storyboard staleness.
- **Rendered MP4 existence**: INFO only; flagged when claiming verified motion without rendering.

Run it as the LAST static gate in your DoD pass, after fixing everything else, resolving `<METHOD_DIR>` directly from this skill's `website-to-video` directory (where `METHOD.md` lives, even in deep plugin installations — never search `$HOME`):

```bash
node <METHOD_DIR>/scripts/w2h-verify.mjs <project-dir>
# or machine-readable JSON:
node <METHOD_DIR>/scripts/w2h-verify.mjs <project-dir> --json
```

**The script's output is static-source evidence, not the deliverable or proof of motion/audio.** Paste the entire report verbatim into your final user-facing summary, in the "What I verified" / "What I did NOT verify" section: the table, the `SUMMARY:` counts (including `PASS`, `FAIL`, `UNKNOWN`, `BLOCKED`, `UNRUN`, and `INFO`), and any FAIL/UNKNOWN/BLOCKED/UNRUN lines. The user will read it directly. You don't get to summarize, simplify, or omit rows.

**If any row says FAIL:**

- Either fix the underlying issue and re-run until the row says PASS
- Or include the FAIL row verbatim in your final summary's "What I did NOT verify" section with a one-sentence explanation of why you chose not to fix it

**Forbidden:**

- Hand-writing your own verification summary that doesn't match the script's output
- Cherry-picking which rows to include
- Replacing percentages with adjectives ("most assets used" instead of "8%")
- Running the script, seeing FAIL or exit 3, and reporting a complete PASS

**Exit codes (matching `METHOD.md`, `DEPENDENCIES.md`, and `w2h-verify.mjs`):**

- `2` = usage / CLI error (missing or invalid arguments, or nonexistent `<project-dir>`)
- `1` = one or more static verification gates returned `FAIL`
- `3` = incomplete verification (no `FAIL`, but one or more `UNKNOWN`, `BLOCKED`, or `UNRUN` checks remain — static runs always report `Motion/audio review: UNRUN` and exit `3` until independent playback/seek evidence is attached; never turn an unrun playback into a pass)
- `0` = all gates pass (unreachable on static-only runs while playback is `UNRUN`)

If you ship with exit 1, the user knows from the report what failed; if you ship with exit 3, the user sees which static checks passed and which dynamic/playback checks remain unverified unless backed by separate observed playback evidence.

### Reuse the per-beat evidence

Use Step 5’s evidence block. Refresh only affected evidence after a change; keep its original-file provenance. Compare snapshot observations to the sampled frames and storyboard; stills cannot establish motion or audio.

## Lint + Validate + Snapshot

The `hyperframes` skill (which you loaded in Step 5) already covers the mechanics of linting, validating, and snapshotting. Follow those rules: run lint, validate, take snapshots scaled to the video length (formula: `max(beats × 3, ceil(duration_seconds / 2))`). Fix errors. This step adds the **pipeline-specific verification** on top of that.

**Errors:** Fix ALL of them. These are real problems: missing timeline registration, broken scripts, missing assets.

**Warnings:** Read each one and decide. Some are real quality issues you must fix:

- **GSAP tween overlaps**: elements fighting over the same property = visual glitches
- **Unscoped selectors**: will target elements in ALL compositions when bundled, causing data loss
- **Missing `class="clip"`**: element visible for entire video instead of its scheduled time
- **Missing `data-start` on root**: playback won't begin

Some are style suggestions you can safely ignore:

- **File too large**: composition works fine, just harder to read
- **Deprecated attributes** (data-layer, data-end): still work, just not preferred
- **Dense tracks**: informational, not a bug

**WCAG contrast warnings: per-warning verification, not blanket dismissal.**

The validator samples text colors at fixed timestamps. Elements at `opacity: 0` (pre-entrance) or mid-fade get measured as if fully visible. Real false positives exist. BUT this is a per-warning judgment, not a blanket excuse.

**For EACH warning the validator emits, paste this block in your verdict:**

```
Warning N: <quote the validator output verbatim>
  Element: <selector>
  Sampled timestamp: t=<n>
  At t=<n>, is this element on-screen at full opacity? (yes/no; confirm by viewing snapshot at that timestamp)
  Verdict: REAL ISSUE / SAMPLING ARTIFACT (justify in one sentence)
  Action: <hex change at line N>  OR  NONE because <reason>
```

**Forbidden:** writing "the N warnings are mostly transition-window false positives" without per-warning evidence. That phrasing alone fails the gate. The validator does not report 158 warnings as a group. It reports them individually, and you verify them individually.

Don't blindly ignore. Don't blindly fix. Verify each.

## Visual Verification (snapshot)

After lint and validate pass, capture snapshot frames to SEE your own output. **Take many snapshots, as many as you can actually read and view without hitting diminishing returns**. This is your only visual feedback before the user sees the project. You wanna be honored and proud of what you give to the user.

Scale snapshot count to the video, not a fixed number. Formula: `max(beats × 3, ceil(duration_seconds / 2))`. A 3-beat 10s video: max(9, 5) = 9 frames. An 8-beat 60s video: max(24, 30) = 30 frames. Aim for at least 3 frames per beat: entrance, hold, and near-exit.

```bash
# Use the verified installed CLI to capture local snapshot frames (no cloud vision required):
hyperframes snapshot <project-dir> --frames <N>

# Optional: ONLY when the user explicitly selects and authorizes sending frames to a
# cloud vision provider (such as Gemini) with approved budget and secure credentials:
hyperframes snapshot <project-dir> --frames <N> \
  --describe "Is the brand logo visible in every beat? Is any beat showing a black or blank frame?"
```

Output lands in `<project-dir>/snapshots/`.

**Approved local image review is a first-class primary route — never require Gemini when local inspection is available.** Inspect each frame in `snapshots/` directly with your local image-reading capability (no external transmission, no API key, no credential changes) and write one concrete sentence per frame to `snapshots/descriptions.md` covering blank/dark frames, brand asset presence, text legibility, and layout accuracy. Label `snapshots/descriptions.md` explicitly with its actual author/source (e.g., local direct inspection). Use optional cloud descriptions (such as Gemini) only when explicitly chosen and authorized by the user; do not change credential setup or transmit frames to satisfy this checklist.

**A dark first or last frame is acceptable only if deliberately storyboarded; never assume these are harmless:**

- `frame-00-at-0.0s.png`: inspect whether content should already be visible
- The last frame of the video: inspect the intended ending; do not add an unnecessary dummy scene

Every other frame described as "black," "blank," "no visible content," or "loading screen" in the middle of the video IS a bug. Investigate and fix it.

**Two required reads. Both, not one. Then a per-beat verdict.**

1. **Read `snapshots/descriptions.md`** (authored via your approved local frame inspection or, only when explicitly authorized, a selected cloud vision provider). Read every line and keep the author/source explicit. Do not skim.

2. **View `snapshots/contact-sheet.jpg` cell-by-cell.** Not a glance. Look at every cell, name what's in it. Past agents have reported "contact sheet looks good" after a single scan and missed: a beat that was visually black for 80% of its duration, a logo placed off-screen, a headline clipped at the canvas edge, captions running off the bottom. The contact sheet is the only place these failures are visible together. **For each cell, write one sentence: what's in frame, what's moving, which brand assets are present, anything that looks wrong.** If you find yourself wanting to summarize the contact sheet as a whole, stop and go back to cell-by-cell.

After reading both, write a per-beat verdict for every beat:

```
Beat 1 (0.0s-4.5s): [frame description observation + source (local or authorized provider)] | [what contact sheet shows] | PASS / NEEDS FIX
Beat 2 (4.0s-9.5s): ...
Beat 3 ...
CTA beat: ...
```

A beat PASSES only if:

- Observed frame descriptions (from local inspection or an authorized vision provider) match what STORYBOARD.md says should be happening
- Contact sheet shows visible content (not black, not blank, not loading)
- Brand colors/fonts visible
- No elements clipped or mispositioned

A beat that "has some content" does not automatically pass. Compare against what was _planned_, not just "something is there."

**If any beat fails: fix it, re-snapshot, and refresh the affected beat and neighbours.** Keep compatible observations for unchanged beats.

**Task-specific review and repair limits (not a global round count):** Fix blocking defects (such as a black CTA beat, missing assets, broken sync, or clipped headlines) before claiming the video is ready, and set review/repair limits **per task** based on beat count, defect severity, user time/cost constraints, and whether each pass produces measurable improvement — never run an unbounded "no time limit" loop and never apply one rigid global round count to every project. If a defect stops improving or hits the task's practical budget, stop iterating and report the exact remaining defect, timestamp, and evidence in "What I did NOT verify".

## Optional critic

Use one fresh reviewer when an independent view would materially help against the brief and the user’s review budget supports it. Give them the actual draft and written criteria; ask for the biggest evidence-linked gap, if any. Do not prime a failure or replace the final checks above. Apply a warranted fix, or record why it was declined.

## Audio + motion verification: actual-speed playback vs. partial visual checks

Snapshots and extracted PNGs are silent stills. 18 PNG snapshots from a 30s 30fps video = 18/900 = 2% of frames; even a silent 5fps sample from a rendered MP4 covers only 150/900 = 16.7% of frames and **zero audio**. **Never call a static snapshot or silent frame sample (including 5fps PNG extracts) an audiovisual pass.**

### Full audiovisual PASS (only route that verifies both motion and audio): Actual-speed 1.0× visual+audio playback

Play the full preview (or rendered video) front-to-back at **actual 1.0× speed** with **both visuals and audio observed** — either via a supported browser/player with working audio observation or manual watch-and-listen playback (NOT scrubbed, and NOT silent headless playback alone):

```
[ ] Played full video front-to-back at 1.0× with both visuals and audio observed (not scrubbed, not silent)
[ ] For each SFX in STORYBOARD.md: sound lands at the visual moment within ±0.1s
    (Beat N SFX `<file>`: storyboard says t=<x>s → heard at t=<y>s → drift <z>s)
[ ] Narration delivers the right line per beat (no off-by-one, mispronunciation, or missing lines)
[ ] No moments where audio is present but visual is mid-transition unintentionally
[ ] Audio audible and not clipped/peaked; motion and transitions smooth at full frame rate
```

If browser playback is visual-only (no audio listening capability in the session), record visual motion as observed in playback and keep audio listening explicitly **UNRUN** in the disclosure below.

### Optional visual-only check (NOT an audiovisual pass): Render a check MP4 and inspect sampled frames

When real-time visual+audio playback isn't available in this session, you may still render a 540p check clip using the verified installed HyperFrames CLI and inspect sampled frames (e.g. 5fps via `ffmpeg -i <mp4> -r 5 frames/frame-%04d.png`) to catch mid-beat visual glitches, black frames, or visual-only transition breaks:

```bash
hyperframes render <project-dir> \
  --width 960 --height 540 --quality medium
```

**Strict boundary:** Silent 5fps (or any rate) PNG frame samples inspect sampled visuals only — they **cannot** verify audio audibility, mix levels, clipping, narration pronunciation/sync, SFX timing, or full-rate motion between sampled frames. Running this visual-only check does **NOT** pass `Audio + motion verification` and MUST be paired with the deferred disclosure below listing audio and full-rate playback as **UNRUN**.

### Deferred audiovisual disclosure (REQUIRED whenever 1.0× visual+audio playback was not run)

Whenever actual-speed 1.0× visual+audio playback was not observed in this session (including when only snapshots or silent 5fps rendered frame samples were inspected), your final summary MUST include this verbatim block with exact numbers:

```
**Audio + motion verification: UNRUN / PARTIAL in this session (not an audiovisual pass).**
- Visual frames inspected: <N> frames out of <video_duration × fps> total (<percentage>% coverage; state snapshots vs. silent 5fps samples)
- NOT verified: actual-speed 1.0× visual+audio playback, full-rate motion between sampled frames, SFX audibility and audiovisual sync, audio mix levels/clipping, spoken narration intelligibility and sync
- Recommended user action: play the verified preview URL or rendered video start-to-end at 1.0× with audio on; flag anything that feels off
```

**Forbidden everywhere:**

- Calling static snapshots or silent 5fps PNG extracts an audiovisual pass
- Claiming audio was verified from silent browser playback, `ffprobe` stream presence, or frame-timestamp math alone
- "Confirmed via snapshot" or "snapshots look right" as audio/motion evidence
- "Preview is running, looks good" without actually playing it
- Deferred disclosure that omits the quantified coverage gap (the percentage is mandatory) or hides that audio was unverified

## Preview (when requested or as a verified review step)

When an editable preview is requested (or helpful before a separate export), start the preview with the verified installed CLI:

```bash
hyperframes preview
```

Verify that the user can actually reach the preview before presenting a Studio URL — cloud or container `localhost` is not automatically the user's `localhost`. When reachable, include the actual port and project name from the preview command output:

```text
http://localhost:<port>/#project/<project-name>
```

Do NOT present `index.html` as a running preview link. If the preview is inaccessible, disclose that. Export only when the user requested or authorized it.

### Honest disclosure: REQUIRED in your final summary

Your final message to the user MUST end with these two sections, even if everything passed. Both sections appear AFTER the preview URL, BEFORE you stop talking.

```
**What I verified:**
- <one bullet per DoD item that passed, with the actual evidence cited inline>
  (e.g. "Lint: zero errors, output pasted above")
  (e.g. "Per-beat read: 7/7 beats PASS, evidence blocks above")
  (e.g. "WCAG: 3 warnings flagged, all 3 verified as sampling artifacts, see verdicts above")

**What I did NOT verify (spot-check these):**
- <one bullet per item you skipped, deferred, or could not complete, and why>
  (e.g. "Audio + motion verification UNRUN: no 1.0× visual+audio playback in this session (18 snapshots / 2.0% of frames; silent frame samples do not verify audio). SFX timing is computed but unconfirmed in playback.")
  (e.g. "animation-map check UNRUN: optional external helper not installed; verified timeline coverage via per-beat reads and runtime seeks instead.")
  (e.g. "Beat 5 has a 0.4s window where the doc card is visible but contents are still opacity 0. Sub-agent flagged it, I chose not to fix because it was below my threshold; worth your eye.")
```

The user reads this section to know what to spot-check.

**UNACCEPTABLE final summaries:**

- "Looks great, ready to ship" (no disclosure)
- "All checks pass" (when one was actually skipped)
- "Sub-agents confirmed everything" (delegating trust without verifying)
- Omitting the "What I did NOT verify" section because you happened to verify everything (still include it, write "None" if true, but the section header must appear).

Lying or omitting here is worse than skipping a check honestly. A short user spot-check beats a hidden broken video every time.

## Render / Final Export (match the user's request)

Follow the user's requested deliverable (aligned with `METHOD.md`):

- **When the user requests a finished video or final export** (e.g., "render it", "make the final", "export the MP4", "deliver a finished video"): **run the export when supported** using the verified installed HyperFrames CLI and explicit flags, then probe and inspect the fresh rendered media (duration, dimensions, frame rate, codecs, streams, and representative frames/audio) before delivery. Do not stop at a preview URL or refuse export when the user asked for a finished export.
- **When the user requests only a preview, plan, or editable source**: do NOT render automatically — deliver the verified preview/source and offer rendering as a next step.
- **When a requested export is unsupported** (missing verified renderer, browser, or FFmpeg): report the exact missing dependency as `BLOCKED`/`UNRUN` rather than treating preview or an unprobed `.mp4` filename as a finished export.

When rendering, **always specify quality and resolution explicitly** (using verified flags for the installed version). Don't use defaults silently. Pick the right settings for the use case and tell the user what you're rendering:

```bash
# Standard quality, 1080p landscape (default for most videos)
hyperframes render --skill=website-to-video --output renders/<name>.mp4 --quality standard --fps 30

# High quality for final delivery
hyperframes render --skill=website-to-video --output renders/<name>.mp4 --quality high --fps 30

# Portrait for Instagram Stories / TikTok
hyperframes render --skill=website-to-video --output renders/<name>.mp4 --quality standard --fps 30 --resolution portrait

# 4K for premium output
hyperframes render --skill=website-to-video --output renders/<name>.mp4 --quality high --fps 30 --resolution 4k
```

**Available options:**

| Flag              | Values                                                                                     | Notes                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| `--quality`       | `draft`, `standard`, `high`                                                                | draft = fast/low, standard = balanced, high = slow/best                            |
| `--fps`           | `24`, `30`, `60`                                                                           | 30 is standard, 24 for cinematic feel, 60 for smooth motion                        |
| `--resolution`    | `landscape` (1920×1080), `portrait` (1080×1920), `landscape-4k` (3840×2160), `portrait-4k` | Aliases: `1080p`, `4k`, `uhd`                                                      |
| `--format`        | `mp4`, `webm`, `mov`, `png-sequence`                                                       | mp4 default. mov/webm for transparency. png-sequence for AE/Nuke                   |
| `--output`        | path                                                                                       | Always set to `renders/<project-name>.mp4` for readable names                      |
| `--gpu`           | flag                                                                                       | Use GPU encoding if available (faster)                                             |
| `--crf`           | integer                                                                                    | Override encoder quality (lower = better, mutually exclusive with --video-bitrate) |
| `--video-bitrate` | e.g. `10M`                                                                                 | Target bitrate (mutually exclusive with --crf)                                     |

Tell the user what you're rendering and why: "Rendering at standard quality, 1080p landscape, 30fps. This gives good quality with reasonable render time. Want me to use high quality or 4K instead?"
