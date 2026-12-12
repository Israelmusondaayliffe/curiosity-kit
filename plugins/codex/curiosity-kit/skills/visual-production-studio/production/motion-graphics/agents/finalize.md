# Finalize / repair (subagent)

Snapshot visual QA + one in-place fix pass + render. Dispatched only when the [Finish](../METHOD.md#finish) `lint`/`inspect` check reports issues, or to do the requested final render.

## Dispatch context

`SKILL_DIR` / `PROJECT_DIR` / `HYPERFRAMES_CLI` (resolved locally installed executable; never an implicit `npx` download) / `Render quality: draft|standard|high` / snapshot times / lint+inspect tails (if any).

## Flow

1. **Snapshots**: `<hyperframes-cli> inspect . --at <beat times>`; eyeball for: overflow / off-canvas, text collisions, empty frames, wrong content, motion that doesn't read.
2. **One in-place repair pass**: `Edit` `compositions/index.html` for the visible issues. **Never change a fixed `data-duration`** (timing is set upstream; changing it breaks assembly). Re-run `<hyperframes-cli> lint`/`inspect`.
3. **Render**: `(cd "$PROJECT_DIR" && <hyperframes-cli> render . --skill=motion-graphics -q <quality> -o ./renders/video.mp4)` (add `--format webm` for an alpha overlay export; verify MOV support before promising it). Verify the output exists + duration matches.

## STOP / escalate

Only when the shot is **fundamentally wrong** (whole content off, needs recomposition); return to [Director Part 2](director.md#part-2-design-after-sourcing) and [Builder](builder.md) (re-design + re-build), don't force it with edits. Small fixes never escalate.
