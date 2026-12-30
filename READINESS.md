# Curiosity Kit release readiness

## Version 2.0.0

This version has 22 skills. [Installation and migration](INSTALL.md) explains how to move existing callers. The supported distribution paths are a Git marketplace and the matching app archive, subject to host permissions. Public directory submission is a different process.

Both host manifests and the full and single-skill builds passed local package checks. The two archives were extracted and matched against the generated files, including executable flags. Claude Code accepted the plugin manifest and the marketplace. An isolated Git mirror exercised the marketplace commands on Codex and Claude Code. Each upgraded from 0.1.5 to 2.0.0 and ran the selected callback commands and a bounded local example. Each could remove the installation and read the earlier record after restoring 0.1.5 in a separate profile.

Those checks cover local clients and files. They cannot certify account imports, automatic host event delivery, access to a private service or a completed media export. Check the active plugin in a new session. Do not use an earlier release’s results as evidence of current support.

## Earlier releases

These notes describe older versions and their original names. For current requirements and data handling, use the [README](README.md#requirements-and-limits).

## Version 0.1.5

This release changes only the version number. The December 12, 2026 refinements were published as 0.1.4, the same number as the November 27 release. Claude Code and Codex compare version numbers, so a November 27 installation reported itself as current and kept the older files. Version 0.1.5 carries the same skill content under a new number, so the standard update commands deliver it.

The December 12 refinements:

- Harness Engineering gained an Unhobble playbook for instructions that now hold capable models back. Its plain route needs no code: the AI shows each proposed change and why, and nothing changes until the user says yes to that group. A local scanner reports candidate patterns.
- LoopKit gained recovery and duplicate-effect checks for interrupted work.
- Instructions across the skills were simplified after a review of both editions, keeping approval, safety and explicit-selection rules.
- Publication writing keeps two independent reviewers.
- The video tools and guides agree on headline sizing, local dependencies and the limits of automated playback checks.
- Verified credits are preserved, and uncleared text and assets stay excluded.
- The hook notes describe the locally verified Codex hook run.

Checks for 0.1.5: every CI suite passed locally on Python 3.9 and 3.12, and GitHub's package checks passed on 3.9, 3.11 and 3.13. The builder validated both combined packages and all 52 standalone packages, the committed payloads matched the build, and each ZIP matched its host package file for file. In clean local profiles, the documented commands installed 0.1.5 fresh and updated 0.1.4 installations to 0.1.5 in both Claude Code and Codex, with installed files matching the committed packages exactly. A fresh installation in a ChatGPT or Claude account, skill loading and hook execution were outside this check.

## Version 0.1.4

This release repairs four findings from the review of release f36c937.

- Agent Ops refuses an optional launch, or a reservation whose children would spend the slots required work and the fresh critic still need. The run stays open, and the required work can still finish. Optional work, meaning an optional task or another critic after a current acceptance, is also refused when it has no repair unit or runtime, or when every concurrency slot is in use. The same gaps on required work, or a balance that cannot fund the approved scope, still stop the run. Identical launch replays stay idempotent.
- Harness Engineering compares receipt times as instants, whatever their UTC offsets. It refuses a receipt time that is malformed, has no offset, predates the last step or lies in the future.
- Harness Engineering refuses malformed check names and evidence on every stop before it writes state. Status stays readable for states saved by older versions with malformed checks or a step time without an offset.
- Memory's diagnostic finds a Python 3.11+ named plain `python3` or any numbered `python3.N`, on PATH or in common install folders, and confirms the version before it relaunches.

The Agent Ops and receipt tests pass on Python 3.9 through 3.13, the Memory tests on 3.11 through 3.13, and the documented Memory command runs under Python 3.9. Both combined packages and all 52 standalone packages passed the repository builder. Each downloadable ZIP matches its committed host package file for file. The ChatGPT download link kept its earlier URL and serves the 0.1.4 package. A fresh installation in a user account was outside this review.

## Version 0.1.3

Agent Ops checks the reviewer’s actual handoff, candidate revision, evidence files and remaining budget before dispatch. Harness Engineering ties its closeout to the requested target and the verifier’s recorded outcome. Memory can run its diagnostic from an older default Python when a compatible interpreter is installed.

Both host packages and both downloadable ZIPs carry these changes. Verification covers local CLI behavior and package content. A fresh installation in a user account remains a separate check.

## Initial public release verification

- Existing package validation passes for both combined packages and all 52 standalone packages. Fifty unaffected standalone results carry from the initial build; the two affected Visual standalone packages and both complete combined packages were checked after two resource-reference corrections.
- Final payloads at initial release: Codex 1,287 files; Claude Code 1,263 files. Source runtime at initial release: 26 skills and 1,260 files. All five explicit-only policies and both hook declarations are unchanged.
- The five packaging/provenance tests that existed at initial release pass. Visual’s focused supplied-mask staging, repeat staging, JavaScript syntax and input/path guards pass. No new test framework was added.
- Focused scans covered 1,227 UTF-8 files before this receipt update. No checked personal identifiers, private source locators or recognizable credential values remain. Ten name-pattern hits were the public jewelry brand Tiffany & Co.; generic privacy-detection expressions remain intentionally. Pattern scans are not an absolute secret-free guarantee.
- Asset review inspected texture pixels, font metadata including embedded CSS font payloads, and audio metadata/decoding. Uncleared textures, sound clips and two fonts are excluded. Excluded audio was not listened to. Retained third-party asset bytes and notices remain intact.

No native model campaign, provider generation, production installation or user-state change is claimed.

## Capability preservation

- `agent-ops`: Agent/tool design, audits, recovery, handoffs, reusable loops, explicit advisor delegation.
- `ai-film-studio`: Story, assets, performance, shots, prompt modes, review and compiler/checker.
- `chief-of-staff`: Cross-domain routing, oversight, commitments and capability governance.
- `coding-studio`: Explore, plan, implement, debug, refactor, review, verify, deliver, operate, learn, optimize.
- `continuity-vault`: Handoffs, extraction, promotion, session outputs, search/digests, trust and relationships.
- `data-storytelling-studio`: Evidence framing, narrative, exhibits, formats and revision.
- `explanation-studio`: Clear explanation, familiar bridges, diagrams/HTML and bounded practice.
- `founder-revenue-engine`: Signals, customer/ICP work, offers, positioning, outreach and revenue experiments.
- `gauntlet`: Explicit artifact improvement, critics, verification and recovery.
- `guide-production-studio`: Practical, workshop and prompting guides, examples and recovery.
- `harness-engineering`: Harness/skill authoring, audits, evaluation, context reduction and guarded apply/rollback.
- `knowledge-work-superpowers`: Research, plan, write, review feedback and verify deliverables.
- `last30days`: Recent research, source library, comparisons, watches, deltas and briefs.
- `loop-observatory`: Evidence ingestion, cross-run comparison, cost/coverage and paired judgments.
- `loopkit`: Bounded loops, feedback, checkpoints, interruption/recovery and requested schedules.
- `matt-pocock-knowledge-work`: 39 named methods across interviews, specs, code, research, teaching and writing.
- `memory`: Scoped recall, project work state and engine health/recovery.
- `model-prompt-lab`: Prompt creation/migration/diagnosis, comparisons, fallback and selected working modes.
- `operating-graph`: Explicit typed workflow graphs, execution, inspection, rewriting and verification.
- `outcome-engine`: Accepted-goal briefs, action slices, assumption tests, delivery and resumption.
- `practice-compiler`: Selected-export analysis, redaction, improvement proposals and revision-bound handoffs.
- `proofloop`: Explicit bounded tasks, criterion proof, quarantined lessons and audits.
- `strategy-room`: Interviews, wayfinding, challenges, options, synthesis, assumptions, triage, matching and product mapping.
- `visual-production-studio`: Image/video prompts, model profiles, references, storyboards, captions, motion and rendering.
- `web-product-studio`: Web planning/build/redesign/debug/review, source-to-code, Sites and browser verification.
- `writing-like-me`: Full writing/editing methods, voice learning, named lenses, cleanup and guide maintenance.

## Asset and host limits

Uncleared stock texture images, sound-effect clips, two font binaries and a collection of nine community Seedance 2.5 prompt templates are excluded. Their texture, cue/timing, overlay and font-selection methods remain, using the existing supplied-asset routes. Supply appropriately licensed assets when those routes need them. Retained vendor/font/CC BY-SA terms are not replaced by the original-contribution MIT grant. The excluded template collection credited PJ Ace, Knightama, TechHalla and ByteDance formulas as its sources; this records that historical credit only and claims no rights, permission or endorsement from them.

The source edition had bounded local Codex and Claude Cloud behavior proof and local installation/removal proof. This edited candidate does not inherit a new native pass. Persistent Cloud installation and Codex Cloud execution remain unverified. A local check of the installed Codex package published here, in a test profile with both hook definitions explicitly trusted, ran native SessionStart and PreCompact events from start to completion and rewrote a workspace checkpoint during PreCompact. That is bounded local proof for this package only; it does not show shared or cloud hook behavior. External engines, browsers, renderers, providers and account permissions remain explicit prerequisites.

The owner approved publication of the cleaned export, and the GitHub repository is public. The data-handling disclosure is in README.md. Publication does not establish directory acceptance or a fresh native workflow pass.
