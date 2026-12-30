# Carve

Turn a frozen bar into ready slices. Each slice is a user-demonstrable outcome with one writer per file and its own check.

## Decisions first

- Carve only from a frozen bar.
  - A draft bar gets a provisional table in the reply.
  - Mark no slice ready until the bar is frozen.
- One accountable lead holds the whole allowance. Every helper's share comes out of it.
- Each file has one writer per wave. Two writers on one file is contention. Resolve contention before dispatch.
- Independent slices may run in parallel, with timing as [dispatch.md](dispatch.md) Timing sets it. The integrated result is its own slice, with its own test.
- Show every conflict in the reply. Never resolve one silently.

## Find slices

A slice is the smallest piece a user could see change that can still be improved on its own. Invent slices for each run from the bar.

Compare these cases:

- **"Refactor the parser":** no user sees this change. It is not a slice.
- **"A CSV with quoted commas imports correctly":** a user sees this change. It is a slice.

Adjust the size:

- **Split** a slice when judging it needs two critics with different expertise.
- **Merge** a slice when no user-visible change remains on its own.

## Trace each slice

Record these items for each slice:

- **Outcome and check:** the observation that passes or fails it.
- **Inputs:** each pinned by commit or sha256, with any input that changed since the last generation marked. A slice that read a changed input is stale and gets rechecked.
- **Writes:** the files the slice changes.
- **Reads:** the files the slice depends on.
- **Depends on:** the slices that must land first.
- **Ready:** yes, or the item that blocks it.

## Writers, aliases, contention

Resolve each path to its real file before counting writers. Watch for:

- symlinks
- relative and absolute forms of the same path
- names that differ only by case on a case-insensitive volume
- generated copies. The writer of a generated file is the writer of its source.

Keep one writer per file per wave.

- Readers may be many.
- A reader of a file that is being written in the same wave would read stale bytes. Record that as a dependency.

Resolve contention in one of three ways:

- merge the slices
- serialize them
- move the shared change into its own slice that lands first

## Dependencies and cycles

Order the slices by their dependencies. A cycle means the slices are not independent. Break it in one of two ways:

- freeze the shared interface as its own first slice
- merge the slices in the cycle

## Controllers

List every party that can direct this work, for example:

- the owner
- the lead
- another coordinator
- a scheduled job
- an existing agent plan
- CI that rewrites files

Two controllers claiming the same slice, file or allowance is a conflict.

- Add a conflict row for it.
- Dispatch nothing in that scope until the owner picks one controller.

Gauntlet does not share control.

## Ready

A slice is ready only when all of these hold:

- the bar is frozen
- its inputs are pinned and current
- its writer set is disjoint from every other slice in the wave
- its dependencies have landed and been verified
- its check names a decisive observation
- its share of the allowance is reserved within the lead's remaining amount
- no controller conflict is open

Any unknown means the slice is not ready.

## Lead and allowance

- The lead assigns each helper a share.
- The shares plus the verification reserve must not exceed the remaining allowance.
- A helper that reaches its share stops and reports. The lead then either reallocates or stops.

## Example: a slow, wrong report export

| Slice | User sees | Writes | Reads | Depends on | Ready |
|---|---|---|---|---|---|
| A | A 50k-row export finishes under 90 s | `src/export/stream.py` | `src/export/schema.py` | none | yes |
| B | Dates show in the buyer's timezone | `src/format/dates.py`, `config/locale.json` | `src/export/schema.py` | none | blocked: contention with C |
| C | Currency symbols match the buyer's region | `src/format/money.py`, `config/locale.json` | none | none | blocked: contention with B |
| I | The full report matches the 3.2 yardstick in a fresh process | none | outputs of A, B and C | A, B, C | no |

| Conflict | Kind | Resolution |
|---|---|---|
| B and C both write `config/locale.json` | contention | B lands first, then C reads its result |
| `build/report.html` is generated from `templates/report.html` | alias | only the writer of the template may change the report |
| A nightly job rewrites `config/locale.json` | controller | owner decision needed before B or C is dispatched |

## Handoff

Send ready slices to [loop.md](loop.md). There, each important slice gets a builder and a fresh critic. The integrated slice runs last.

When the mode writes state, record the slice table in the [ledger](../assets/ledger.json).
