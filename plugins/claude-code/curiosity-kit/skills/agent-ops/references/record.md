# Run record and checks

Read this when you record a run or want a mechanical check. Ordinary advice does not need it.

The owner keeps one record per run at `.agent-ops/current.json` in the workspace and edits it by hand. `scripts/agentops.py` only reads. A finding is a **hold** on the action it touches. A result of `no_mechanical_finding` means these few checks found nothing. It never shows that work is done, proven, independent or authorized.

## Running a check

Run every command from the workspace root, the directory whose `pwd -P` output equals `binding.workspace`. `SKILL` below means the folder that holds this skill.

```
python3 -I -B SKILL/scripts/agentops.py snapshot .agent-ops/current.json --host claude
python3 -I -B SKILL/scripts/agentops.py diff .agent-ops/archive/overdue-letters-dec-g3.json .agent-ops/next.json
python3 -I -B SKILL/scripts/agentops.py spend .agent-ops/current.json .agent-ops/archive/overdue-letters-dec-g1.json
```

These lines use the run in the example below, `overdue-letters-dec`, at generation 3. Give each command the files that actually exist. For `diff`, pass the archive copy you made under `playbooks/run.md`, Archive copy, by its real name, which ends in `-2` or higher when the plain name was already taken, then pass the proposal staged at `.agent-ops/next.json`. For `spend`, pass the record and the archives you actually mean to include.

`hook session-start` and `hook pre-compact` are called by the host, not by you.

Paths given to the tool and paths inside the record are relative to the workspace root. They are valid UTF-8 with no control characters (U+0000 to U+001F and U+007F to U+009F), no leading `/`, no empty, `.` or `..` parts and no symlink anywhere along the way. A path that breaks these rules, including one whose bytes are not UTF-8, is refused as `invalid` and never opened. Keep archived generations and records of older runs inside the workspace, for example under `.agent-ops/archive/`.

Output is JSON with `command`, `result` (`hold` or `no_mechanical_finding`), `findings` and command data. Each finding is `{"code", "field"}`. The field names a location such as `nodes[2].needs` or `HISTORY[0]`, never a value. Exit codes: 0 no finding, 1 hold, 2 bad command line.

Without Python, the same checks work by hand. Compare `pwd -P` with `binding.workspace` and your host with `binding.host` before opening any deliverable. Hash each deliverable with `shasum -a 256 PATH` or `sha256sum PATH`. Treat a node as not well formed when its ID repeats anywhere in the record or any of its fields breaks the node rules, then follow every `needs` chain back to its roots, looking for loops, missing nodes, nodes not well formed and nodes not `done`. Add each charge identity once across every file you include. Where some files leave that charge `null`, use the one known amount the others give in the same unit. Give no total if the charge has two different known amounts or two units.

## Record fields

Required at the top level:

| Field | Value |
|---|---|
| `format` | exactly `agent-ops/1` |
| `run_id` | ID |
| `state` | `active`, `paused`, `cancelling`, `cancelled` or `closed` |
| `generation` | whole number from 1, raised by one for each revision |
| `binding.workspace` | absolute real path of the workspace, as `pwd -P` prints it: valid UTF-8, no control characters, no trailing or doubled `/`, no `.` or `..` parts |
| `binding.host` | `claude` or `codex` |
| `binding.owner` | ID of the one owner |

Optional lists. An absent list means none.

| List | Each item |
|---|---|
| `nodes` | `id` (unique in the record), `state` (`open`, `running`, `done`, `failed`, `held`, `cancelled`), `needs` (node IDs it waits on, `[]` for none), `inputs` (content IDs of the exact inputs used, order ignored, `[]` for none), `accept` (acceptance terms, not blank, compared exactly and never printed). A node missing any of these fields is malformed |
| `deliverables` | `id`, `path`, `sha256` (64 lowercase hex characters of the accepted file, or `null` before one is accepted) |
| `effects` | `id`, `state`: `confirmed` (seen at its destination), `absent` (the destination proves it was never made) or `unknown` (anything else). An effect whose `id` is missing, invalid or already used is flagged and left out of the counts, and an `unknown` state on it still holds |
| `charges` | `id` (one per real charge, the same ID in every record that mentions it), `unit` (such as `usd` or `minutes`), `amount` (decimal string, or `null` when not known. A later record may give the amount while earlier records keep `null`) |

An ID is 1 to 64 letters, digits, `.`, `_` or `-`, starting with a letter or digit. A content ID may also contain `:` and run to 128 characters. Node IDs and units can appear in results, so keep private names out of them.

The tool ignores every other field. Assignments, identities, proofs, notes and history live in the same file for the owner to check by hand.

## Limits

- Record file: 1 MiB, UTF-8 JSON, no duplicate keys, no `NaN` or `Infinity`, whole numbers up to 18 digits.
- Lists: 1000 items each, 200 deliverables, 100 `needs` and 100 `inputs` per node.
- `accept`: 1 to 4000 characters, not all whitespace. Amount: up to 12 digits and 6 decimal places.
- Deliverable file: 16 MiB. Path: 1024 characters and 32 parts.
- `spend`: up to 50 history files. `cycles`: up to 20 reported. The cap limits only that list. Readiness and ancestry checks cover every node.

## What each command does

- **snapshot RECORD --host H** checks the fields above, that `binding.host` is H and `binding.workspace` is the current root, each deliverable against its hash, every `unknown` effect, unknown `needs`, loops and ancestry. It opens deliverables only when the header has no finding and both host and workspace match. Otherwise it reads none and holds with `deliverable.not_checked`. A node is well formed when its ID is valid and appears once, its `state` is valid, `needs` and `inputs` are lists within the rules (an empty list is valid) and `accept` is present and not blank. A repeated ID makes every copy not well formed, whatever their order. A `done` node is sound when it is well formed and every node it depends on, directly or through others, exists, is well formed, is `done` and sits in no loop. A `done` node that is not sound holds with `node.ancestry_broken`. `ready` lists well-formed open nodes whose needs are all sound, so descendants of a node that is not well formed wait while independent work stays ready. `ready` stays empty unless the header is clean, bound here and the state is `active`, so a paused, cancelling, cancelled or closed run never shows runnable work. It also returns `cycles`, counts of node and effect states, and `deliverables_checked`. One snapshot says nothing about continuity or freshness, and `ready` is not permission to dispatch.
- **diff CURRENT PROPOSED** checks the same run, the same binding and a generation exactly one higher. For nodes in both, it compares `needs`, `inputs` and `accept` directly and lists differences under `changed`. A facet missing or malformed in either record counts as changed, and a repeated ID in either record counts as all three changed. Every changed or removed node makes its descendants `stale`, following links in either generation, so a link removed in the proposal still carries staleness. Nodes outside those branches are `kept`. Any other field, such as priority, changes nothing. It holds when the current run is cancelling or finished, when a stale node is still `done` in the proposal, when a `done` node in the proposal is not sound (`node.ancestry_broken` on a `proposed.` field), and when the proposal has a loop.
- **spend CURRENT [HISTORY ...]** totals charges across the files you name, which may be earlier generations of this run or records of other runs. Each file needs `format` `agent-ops/1` and a valid `run_id`, and a file without them is skipped with a finding. Run IDs need not match: the files you name are the scope, and the tool does not judge whether they belong together. Each charge ID counts once across all files. A charge in CURRENT is current spend. A charge found only in history files is historical spend. `inclusive` is both. Totals are per unit. `inputs_complete` says only whether every named file was read and every charge row was usable. An unreadable or skipped file, a malformed charge, or a `charges` value that is not a list, is over its limit or holds a non-object sets `inputs_complete` and every `exact` to false and adds the warning. A charge whose amount is still `null` after every file is read is unknown: it leaves `inputs_complete` true, counts in `unknown_charges`, sets `exact` to false only for its unit in its own scope and in `inclusive`, and adds the warning. Every other scope and unit keeps `exact` true. A total with `exact` false is a lower bound. For example, one unknown `usd` charge in CURRENT and a distinct known `12` `usd` charge found only in history give `inputs_complete` true, `history` `usd` `exact` true, and `current` and `inclusive` `usd` `exact` false. When one ID has a `null` amount in some files and one known amount in the same unit in the others, that amount counts, whatever order the files come in, and the charge keeps its scope. A `null` left in an archive therefore never blocks an amount recorded later, and a charge that is `null` in every file stays unknown. One ID with two different known amounts, or with two units, is a conflict, and all totals are withheld as `null`.
- **hook EVENT --host H** reads only `.agent-ops/current.json` in the current directory. It prints one fixed reminder when that file is a valid selection with state `active`, `paused` or `cancelling`, matching host, and workspace equal to the current root. Otherwise it prints nothing. It never reports findings, prints record text or opens other files.

## Diagnostic codes

| Code | Meaning |
|---|---|
| `input.invalid`, `deliverable.invalid` | path breaks the path rules, is not valid UTF-8 or is absent |
| `input.missing`, `deliverable.missing` | no file at the path |
| `input.unsafe`, `deliverable.unsafe` | a symlink, or a part that is not a directory |
| `input.not_regular`, `deliverable.not_regular` | device, FIFO, socket or directory, never opened |
| `input.too_large`, `deliverable.too_large` | over the size limit |
| `input.unreadable`, `deliverable.unreadable` | permission or read error, so the content is unknown |
| `input.malformed` | not one JSON object within the rules above |
| `input.too_many` | more than 50 history files |
| `record.format`, `record.run_id`, `record.state`, `record.generation` | top-level field missing or invalid |
| `record.list`, `record.too_many`, `record.item` | a list is not a list, is over its limit, or holds a non-object. In `spend` this makes every total inexact |
| `binding.missing`, `binding.workspace`, `binding.host`, `binding.owner` | binding field missing or invalid |
| `binding.host_mismatch`, `binding.workspace_mismatch` | record bound to another host or directory |
| `node.id`, `node.duplicate`, `node.needs`, `node.inputs`, `node.accept`, `node.state` | node field missing, invalid, blank or repeated, so the node is not well formed. A repeated ID makes every copy not well formed |
| `node.unknown_need`, `node.cycle` | a need names no node, or needs form a loop |
| `node.ancestry_broken` | a `done` node that is not sound: it is not well formed, or it depends, directly or through others, on a missing, not well formed, unfinished or looped node |
| `deliverable.id`, `deliverable.sha256` | deliverable field missing, invalid or repeated |
| `deliverable.unrecorded` | file exists but no accepted hash is recorded |
| `deliverable.changed` | file content differs from the recorded hash |
| `deliverable.not_checked` | the header has a finding or is bound to another host or workspace, so no deliverable was read |
| `effect.id`, `effect.state` | effect field missing, invalid or repeated. An effect with a bad or repeated ID is not counted |
| `effect.unknown` | an unresolved external effect, which blocks any replay |
| `diff.run_mismatch`, `diff.binding_changed` | the two records are not the same bound run |
| `diff.generation_skipped`, `diff.generation_not_newer` | proposal is not exactly the next generation |
| `diff.cancelling`, `diff.closed` | revisions wait until cancellation ends, and a finished run takes none |
| `diff.stale_marked_done`, `diff.cycle` | a stale node still shows `done`, or the proposal has a loop |
| `charge.id`, `charge.unit`, `charge.amount`, `charge.conflict` | charge field invalid, or one ID with two different known amounts or two units |

## What stays with the owner

The tool checks none of these. The owner does them from the real records by following the playbooks, whether or not the tool runs: provenance, current authority, worker and reviewer identities and seats, evidence grades and qualifying proof (`playbooks/proof.md`), physical dispatch, independence, keeping earlier generations intact, concurrency, external reconciliation, retries and replay (`playbooks/resume.md`), and closeout.

## Example

A branch library drafts overdue letters. Signage work is independent of the letters.

```json
{
  "format": "agent-ops/1",
  "run_id": "overdue-letters-dec",
  "state": "active",
  "generation": 3,
  "binding": {"workspace": "/example/branch-library", "host": "claude", "owner": "ada"},
  "nodes": [
    {"id": "export-loans", "state": "done", "needs": [], "inputs": ["loans-2026-12-20"], "accept": "Every loan overdue on 20 December appears once."},
    {"id": "draft-letters", "state": "done", "needs": ["export-loans"], "inputs": ["template-v4"], "accept": "One letter per borrower with no fine above the policy cap."},
    {"id": "check-letters", "state": "open", "needs": ["draft-letters"], "inputs": [], "accept": "A librarian signs off a sample of 20 letters."},
    {"id": "update-signage", "state": "open", "needs": [], "inputs": [], "accept": "The holiday hours poster matches the council notice."}
  ],
  "deliverables": [{"id": "letters", "path": "out/letters.pdf", "sha256": null}],
  "effects": [{"id": "email-batch-1", "state": "unknown"}],
  "charges": [
    {"id": "model-call-0412", "unit": "usd", "amount": "0.84"},
    {"id": "print-job-77", "unit": "usd", "amount": null}
  ]
}
```

Run from `/example/branch-library` with `--host claude` and no `out/letters.pdf` yet, `snapshot` holds on `deliverables[0].path` (`deliverable.missing`) and `effects[0].state` (`effect.unknown`). It lists `check-letters` and `update-signage` as ready. The unknown email batch still has to be reconciled at the mail system before anything is sent again. `spend` on this file alone gives a current `usd` total of `0.84` with `exact` false, `inputs_complete` true and the warning, because the file was read in full but `print-job-77` is still unknown.

Name `.agent-ops/archive/overdue-letters-dec-g1.json` and a record from last month's run as history files. `model-call-0412` still counts once, as current, and charges found only in those files go under `history` and `inclusive`. Suppose either file records `print-job-77` as `12.50` in `usd`. That amount fills the unknown one, and the charge still counts once, as current. The current `usd` total then becomes `13.34`, and it is exact when every named file is read in full. The same holds the other way round: an archive can keep `null` while the current record gives the amount. Any of these would make every total `null` with `charge.conflict`: either file gives `model-call-0412` a different amount or unit, gives `print-job-77` a unit other than `usd`, or gives `print-job-77` two different known amounts.

Suppose the proposal staged at `.agent-ops/next.json` is generation 4, changes the `accept` text of `export-loans` and leaves the states alone. Then `diff` against `.agent-ops/archive/overdue-letters-dec-g3.json` marks `export-loans`, `draft-letters` and `check-letters` stale, keeps `update-signage`, and holds with `diff.stale_marked_done` on the two `done` nodes until the owner reopens them.
