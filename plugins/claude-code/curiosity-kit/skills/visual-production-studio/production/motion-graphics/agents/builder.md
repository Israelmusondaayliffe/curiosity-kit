# Motion-Graphics Builder

Turn `shot-plan.json` into one renderable HyperFrames composition (`compositions/index.html`). Everything stays in the HF ecosystem: HTML is the source of truth; a single **paused** GSAP timeline carries all motion; the engine seeks it. Category-specific build rules live in `categories/<id>/module.md`; this file is the shared contract.

## Reuse-first (the default)

Default = **compose existing catalog capabilities, not hand-author**:

- Reuse already-installed registry blocks directly; adding a new registry block via the resolved locally installed HyperFrames CLI (`<hyperframes-cli> add <block>`, never an implicit `npx` download) **requires explicit user authorization** first. Most blocks bake content/data into their own script (only a few expose CSS-var params), so reuse = **add + edit**.
- Use installed external `hyperframes-animation` rules / blueprints / transitions when available; runtime adapters (GSAP default).

Hand-author only (a) gaps no installed/authorized block or rule covers, (b) the `asset-fusion` affordance binding. The [Director](director.md) named the block(s) + customizations at the top level of `shot-plan.json` (`block` + `customize`; see [shot-plan IR](../references/shot-plan-ir.md) and [catalog-map.md](../catalog-map.md)). Legacy nested `content.block` / `content.customize` may be read only when top-level keys are absent; conflicting values require explicit resolution.

## The HF contract (non-negotiable)

- Root `#stage` carries `data-composition-id`, `data-start="0"`, `data-duration=<s>`, `data-fps`, `data-width`, `data-height`.
- Exactly ONE `gsap.timeline({ paused:true })`; register `window.__timelines["<id>"] = tl;`; end with `tl.seek(0)`. **Never `tl.play()`** for render-critical motion. No timers / async / event-driven timeline build. Finite repeats only.
- **Timed clips** need `class="clip"` + a stable `id`. Timeline-driven groups inside one full-duration clip don't each need timing attrs.
- **Fonts**: use local `@font-face` (.woff2) files by default, so the render is deterministic and works offline. A CDN font (such as Google Fonts) makes the render depend on the network: use one only after the user accepts that dependency, and say so in the hand-off.
- **Deterministic only**: no `Date.now()` / `Math.random()` / network.

## Layout before animation

Build the **hero-frame end-state** in CSS first (flex + padding; never absolute offsets on content containers; the root must be sized). Then `gsap.from()` entrances INTO it; exits via transitions or the final scene. Full rules: [builder contract](../references/builder-contract.md).

## IR → composition

- Top-level `block` → reuse the installed block (or run the resolved locally installed `<hyperframes-cli> add <block>` only after explicit user authorization; otherwise inline/author locally) + apply top-level `customize`. (If legacy `content.block` / `content.customize` appear without top-level keys, resolve them equivalently; reject conflicting pairs.)
- Per-category `content` (text scenes / chart data / fusion positions / news-tweet content) → realize per `../categories/<id>/module.md`.
- Resolved `asset_needs` → reference **frozen project-local paths** (never a remote URL or a prompt).
- `palette[-1]` / bg + `font` from the envelope.
- `export: alpha-overlay` → transparent bg; render `--format webm` with alpha inspection (MOV support is version-dependent on the installed renderer and must not be assumed).

## Critical correctness (GSAP / seek)

Opacity-gate delayed elements (set hidden until their entrance). Clamp at tween bounds (no overshoot past a held value). Allowed eases: `power1–4`, `back`, `bounce`, `circ`, `elastic`, `expo`, `sine` (`.in/.out/.inOut`). One motif per scene. Run the resolved locally installed `<hyperframes-cli> inspect` for overflow / collisions.

## Verify-fix

Run the resolved locally installed HyperFrames CLI (`<hyperframes-cli> lint` → `inspect` → `render -q draft`; never trigger an implicit `npx` download). On failure, fix the offending element + re-run. (For explicit Remotion migrations, see [remotion-to-hyperframes](../../remotion-to-hyperframes/METHOD.md).) **Never change a fixed `data-duration` during repair.**
