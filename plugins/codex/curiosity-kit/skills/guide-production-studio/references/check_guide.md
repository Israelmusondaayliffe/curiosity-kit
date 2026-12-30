# Check a guide with check_guide.py

Use this reference to build a record or review file, run a check, or act on a finding. The script reads files and prints a report. It needs Python 3.9 or later and nothing else.

Contents: Commands, Record, Review, Scan, Links, Worked example, Results and recovery, Import, Limits.

## Commands

Run from the folder that contains `scripts/`. Quote paths that contain spaces.

```text
python3 scripts/check_guide.py record FILE [--root DIR]
python3 scripts/check_guide.py review FILE [--root DIR]
python3 scripts/check_guide.py scan FILE [--audience AUDIENCE] [--exclude-file FILE]
python3 scripts/check_guide.py links FILE [--root DIR]
```

| Command | Question it answers |
|---|---|
| `record` | Do the declared source permissions cover every use, including indirect use? |
| `review` | Does the review support its own verdict, and are the reviewed files unchanged? |
| `scan` | Does this text contain a listed warning pattern or a supplied private literal? |
| `links` | Do simple local links in this Markdown file reach files inside the root? |

`--root` defaults to the current folder. Paths inside a record or review start from the root. `FILE` and `--exclude-file` start from the current folder. `--audience` defaults to `participant` and affects only `scan`. If you pass `--root`, it must name an existing folder, even with `scan`, which does not otherwise use it.

Audiences are `author`, `presenter`, `participant` and `public`. They are separate names, not levels. Permission for `public` does not include `participant`, so list every audience that applies.

## Record

A record is one JSON object with three arrays: `sources`, `artifacts` and `items`. Every entry needs an `id`, a nonblank string that is unique within its array. All fields below are required unless marked optional.

**Source:** material the guide draws on.

| Field | Value |
|---|---|
| `may_inform` | Boolean. `false` blocks every use, direct or indirect. |
| `attribution_required` | Boolean. `true` means every item that reaches this source needs `attribution`. |
| `direct_audiences` | Audiences who may receive the material as it stands. |
| `transform_audiences` | Audiences who may receive reworked material. |

An empty audience list permits nobody in that mode. Permission in one mode never implies the other.

**Artifact:** a file someone will receive.

| Field | Value |
|---|---|
| `audience` | One audience. |
| `path` | An existing regular file, relative to the root. |

**Item:** one claim, example or visual placed in one or more artifacts.

| Field | Value |
|---|---|
| `kind` | `claim`, `example` or `visual` |
| `state` | `observed`, `documented`, `derived`, `illustrative` or `unresolved` |
| `mode` | `direct` or `transform` |
| `source_ids` | Source ids this item uses itself. May be empty. |
| `evidence_ids` | Other item ids this item relies on. May be empty. |
| `artifact_ids` | One or more artifact ids. |
| `observation` | Optional text. Must be nonblank when `state` is `observed`. |
| `attribution` | Optional text. Must be nonblank when any reached source requires it. |

An item reaches its own sources and every source behind its evidence, at any depth. The checker applies the final item's mode, artifact audiences and attribution to all of them. Rewording a claim in between does not clear the original source's limits.

Only an `illustrative` item may reach no source. An `unresolved` item still needs one, because the state means the question is open, not that support is absent.

A guide's status words map onto `state` like this: **ran** becomes `observed`, **read** becomes `documented`, **illustrative** stays `illustrative`, and an **unknown** outcome becomes `unresolved`. `derived` covers a claim worked out from other items. Drafted, previewed and published describe whole artifacts and have no item state.

When a permission is unknown, ask the person who holds it. Record `may_inform` as `false` until they answer. Changing a permission just to clear a finding makes the record false.

## Review

A review is one JSON object about exact file bytes.

| Field | Value |
|---|---|
| `kind` | `author`, `independent` or `human` |
| `verdict` | `draft`, `ready` or `blocked` |
| `evidence` | Array of nonblank strings. Needs an entry when `kind` is `independent` or `human`, or `verdict` is `ready`. |
| `unresolved_criticals` | Array of nonblank strings. Must be empty when `verdict` is `ready`. |
| `learner_observed` | Boolean. `true` needs nonblank text in `learner_evidence`. |
| `human_approved` | Boolean. `true` needs the `human_decision` object below. |
| `artifacts` | One or more objects, each with `path` and `sha256`. |

`human_decision` holds nonblank strings `by`, `date` and `evidence`, plus `decision` set to `approved`. Write it only after that person made that decision about these files. The checker sees the text, not the person.

`sha256` is the lowercase digest of the whole file. Take it from the version that was reviewed.

## Scan

`scan` reads any UTF-8 text file and reports a line number and category. It never repeats the matched text. A category appears at most once per line.

| Category | What matches |
|---|---|
| `private-path` | Absolute `/Users/`, `/home/`, `/workspace/` or `/workspaces/` paths, a Windows drive followed by `Users`, `.codex/`, `.claude/`, `CODEX-OUTPUTS/`, `CLAUDE-OUTPUTS/` |
| `unfinished-placeholder` | Uppercase `TODO` or `TBD`, and an opening `[INSERT` or `[insert ` |
| `possible-production-note` | "internal reviewer", "author-only" or "private presenter", in any case, for `participant` and `public` only |
| `excluded-text` | A literal from the exclude file |

The exclude file holds one private literal per line. Blank lines are ignored and outer spaces are removed. Matching is exact, including case, so list each spelling. Keep this file out of the published folder.

Open each reported line and judge it. A guide that teaches people about `TODO` markers will match correctly and need no change.

## Links

`links` checks inline link and image destinations, meaning the part in parentheses directly after a link's closing bracket. Destinations start from the guide's own folder and must end at a regular file inside the root.

- Percent encoding is decoded, so `safety%20card.md` finds `safety card.md`. Angle brackets and raw spaces also work.
- A quoted title after the destination is ignored. Anything after `#` or `?` is dropped before the file check.
- Destinations starting with `http://`, `https://`, `mailto:`, `tel:` or `#` are skipped.
- Other schemes, a leading `/`, empty destinations and links to folders are reported.

## Worked example

This synthetic example describes an invented tide pool walk. Save the block as a Python file outside your project and run it. It writes only to a new temporary folder and prints that folder's path.

```python
import hashlib
import json
import tempfile
from pathlib import Path

root = Path(tempfile.mkdtemp(prefix="tide walk "))
card = root / "safety card.md"
handout = root / "walk handout.md"
card.write_text("Turn back when the marker post is wet.\n", encoding="utf-8")
handout.write_text(
    "# Low tide walk\n\nRead the [safety card]" "(safety%20card.md) first.\n",
    encoding="utf-8",
)

credit = "Adapted from the Marram Bay walk notes (synthetic)"
record = {
    "sources": [{
        "id": "walk-notes",
        "may_inform": True,
        "attribution_required": True,
        "direct_audiences": ["author", "presenter"],
        "transform_audiences": ["author", "presenter", "participant"],
    }],
    "artifacts": [{
        "id": "handout",
        "audience": "participant",
        "path": "walk handout.md",
    }],
    "items": [
        {
            "id": "limpet-zone",
            "kind": "claim",
            "state": "documented",
            "mode": "transform",
            "source_ids": ["walk-notes"],
            "evidence_ids": [],
            "artifact_ids": ["handout"],
            "attribution": credit,
        },
        {
            "id": "pool-route",
            "kind": "example",
            "state": "derived",
            "mode": "transform",
            "source_ids": [],
            "evidence_ids": ["limpet-zone"],
            "artifact_ids": ["handout"],
            "attribution": credit,
        },
    ],
}
review = {
    "kind": "independent",
    "verdict": "ready",
    "evidence": ["Synthetic note: read the handout beside the safety card"],
    "unresolved_criticals": [],
    "learner_observed": False,
    "human_approved": False,
    "artifacts": [{
        "path": "walk handout.md",
        "sha256": hashlib.sha256(handout.read_bytes()).hexdigest(),
    }],
}
for name, data in (("record.json", record), ("review.json", review)):
    (root / name).write_text(json.dumps(data, indent=2), encoding="utf-8")
print(root)
```

Put the printed path in `DEMO`, then run:

```sh
DEMO="/the/printed/path"
python3 scripts/check_guide.py record "$DEMO/record.json" --root "$DEMO"
python3 scripts/check_guide.py review "$DEMO/review.json" --root "$DEMO"
python3 scripts/check_guide.py links "$DEMO/walk handout.md" --root "$DEMO"
python3 scripts/check_guide.py scan "$DEMO/walk handout.md" --audience participant
```

Expected: the first three report `consistent`, the scan reports `no-pattern-warnings`, and each exits 0.

Two changes show what the checks catch:

1. In `record.json`, set the mode of `pool-route` to `direct`. That item names no source itself, yet it reaches the walk notes through its evidence. Expect exit 1 and this finding:

   ```text
   example: items[1] reaches sources[0], which disallows direct use for participant
   ```

2. Add a sentence to `walk handout.md` and rerun `review`. Expect a finding at `artifacts[0].sha256` saying the file changed.

## Results and recovery

| Exit | Output | Meaning |
|---|---|---|
| 0 | JSON on stdout, `consistent` or `no-pattern-warnings` | This check found nothing. |
| 1 | JSON on stdout, `invalid` with `errors`, or `warnings` with `findings` | Read and resolve each entry. |
| 2 | JSON on stderr, `input-error` with `error_type` | The check did not finish. Treat the file as unchecked. |

Every stdout report also has a `limit` sentence. Carry it along when you pass on a result.

Positions count from zero, so `items[1]` is the second item. Lines and links on a line count from one. Permission findings begin with a kind word, `claim`, `example` or `visual`. It is the item's id when the id is exactly one of those words, and the item's `kind` otherwise. Other ids are withheld because an id can be private. Use the position to find the entry.

| Finding contains | What to do |
|---|---|
| `must be` | Correct the field's type or value. |
| `duplicate` | Rename one entry, then update the references meant for it. |
| `unresolved reference` | Correct the id or add the missing entry. |
| `cyclic` | Remove the evidence link that points back. An item cannot support itself. Items behind the cycle are listed too and clear with it. |
| `needs a supporting source` | Add the real source. Use `illustrative` only if the content is invented and labeled so for readers. |
| `leaves root` | Move the file inside the root or correct the path. Widen the root only if the user meant to include that folder. |
| `not an existing regular file` | Restore the file or fix the path. This also covers symlink loops and folders. |
| `not permitted` | Remove the use, including evidence that leads to it, or ask the rights holder. |
| `disallows` | Change the use or the destination, or ask the rights holder. Set `transform` only after the content was actually reworked. |
| `requires nonblank attribution` | Add the credit to the item and to the artifact that readers see. |
| `changed` | Review the current bytes again, then record a new digest. A new digest alone hides an unreviewed change. |
| `conflicts` | Resolve the critical points or withdraw the `ready` verdict. |
| `evidence: required` | Add what the reviewer actually examined, or return the review to an author draft. |
| `Learner observation`, `Human approval` | Add the real evidence, or set the flag to `false`. |

A permission finding names the lowest source position and counts any others with the same problem. Checks run in stages: field errors in a record or review hide later findings, and a cycle hides permission findings for the items it lists. Rerun until the exit code is 0.

| `error_type` | What to do |
|---|---|
| `usage` | Check the command, option names, audience and that the root is a folder. |
| `unreadable` | Check that each input is a regular file you may read. Pipes are not accepted. |
| `encoding` | Save the input as UTF-8. |
| `invalid-json` | Fix the syntax, a repeated key, a value such as `NaN`, or extreme nesting. |
| `unexpected` | Try a smaller copy of the input. If it persists, report the command name and this word, without the private file. |

Error output omits rejected arguments, paths and system messages on purpose. Compare your command with the forms above.

## Import

Load the file by location, then call any of its four checks:

```python
import importlib.util

spec = importlib.util.spec_from_file_location("check_guide", "scripts/check_guide.py")
guide = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guide)

warnings = guide.scan_text("TBD: meeting point", audience="public")
```

Expected value: `[{"line": 1, "category": "unfinished-placeholder"}]`.

- `check_record(data, root)`, `check_review(data, root)` and `check_links(path, root)` return lists of strings.
- `scan_text(text, audience="participant", excluded=())` returns a list of dictionaries. It raises `ValueError` with a fixed message for an unsupported argument.
- An empty list means no finding.
- Repeated JSON keys are caught only by the command line, because a parsed dictionary has already lost them.
- Python may write a bytecode cache on import. Start it with `-B` to prevent that.

## Limits

- **Declarations stay declarations.** The checker cannot confirm rights, identities, dates, observations or approvals. A clean result does not authorize publishing, sending or editing anything. That decision stays with the user.
- **Undeclared content is invisible.** A record with empty arrays is consistent and says nothing about the guide. Compare its items with the actual guide.
- **Extra fields are ignored.** A field named `approved` or `permission` grants nothing.
- **Attribution is checked for presence.** Read the text to confirm that it names every required source.
- **Digests cover listed files only.** They do not follow links or include images.
- **Scan is a pattern list.** It does not find names, contact details, credentials, paths in other forms such as `~/notes`, or reworded private facts. Read the text for those.
- **Links covers one line at a time.** Reference links, HTML links, bare addresses, destinations split across lines and unbalanced or nested parentheses are not recognized. Links inside code samples are checked like any others. Backslash escapes and titles in parentheses are treated as part of the file name. Headings and web addresses are never tested.
