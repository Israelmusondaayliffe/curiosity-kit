# Local helper

`scripts/last30days.py` does the mechanical parts: exact windows, attempt coverage, an append-only library, saved topics with deltas, and exports. It is one Python 3.9+ file using only the standard library. It reads only the files you name, writes only inside `--root` or to a new `--out` file, and opens no network connection.

Run `python3 scripts/last30days.py --help` or `python3 scripts/last30days.py COMMAND --help` from the skill folder to see every option.

## Limits

- No searching, fetching, provider access or scheduling. Attempts and snapshots are records you supply. A saved topic never runs by itself; repeated runs need separate authority and a real scheduler you confirm. Attempt times are checked only against the snapshot's own `as_of` and the stored snapshots, never against this computer's clock, and a retrieval time says nothing about when an event happened.
- Time zones come from the host's IANA database. If it is missing, `window` reports an unknown zone; use the manual steps below.
- One user on one trusted machine. A lock file stops two writes at once. Each write rewrites the whole file, so very large libraries are slow.
- Exports need a file system with hard links (normal on macOS and Linux).
- The export check matches literal text, emails and web addresses from excluded records and your private terms file. It cannot see a paraphrase. Give every derived claim a `depends_on` list so the structural rule can exclude it.
- Channel names match exactly. `instagram` and `Instagram` are different channels.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Done. |
| 1 | Unexpected internal error. A one-line message, no traceback. |
| 2 | Invalid input or usage. Nothing changed. |
| 3 | Refused for safety: conflict, stale revision or snapshot, busy store, existing destination, taken temporary name, private content, amended or missing support behind a selected record, or coverage problems. Nothing changed. |

Error messages name fields and positions (`record 2`, `attempt 3`), never the rejected values.

## Commands

| Command | Use |
|---|---|
| `window --as-of T --zone Z [--days N]` | N elapsed days (default 30) ending at the as-of instant. |
| `window --dates FIRST LAST --zone Z` | Whole local dates; ends at the next local midnight. |
| `coverage --plan F [--private-terms F]` | Per-channel disposition, unknowns, caps and private-term check. |
| `import --root DIR --file F [--batch L] [--at T]` | Append records; all or nothing. |
| `search --root DIR [--subject] [--source] [--text] [--visibility] [--clock C --start T --end T]` | Find saved records. |
| `watch set\|show\|list\|pause\|resume\|archive\|restore\|refresh --root DIR --topic NAME --expect-rev N` | Saved topic state and deltas. |
| `export --root DIR --format md\|json\|html\|atom --out NEW [--ids A,B] [--private-terms F] [--include-private]` | Write a new file. Public projection by default. |

Instants carry an offset: `2026-11-14T15:00:00Z` or `2026-11-14T10:00-05:00`. A local time without an offset needs `--zone`. The helper never assumes a zone.

## Shapes

### Attempt (in a coverage plan or a snapshot)

| Field | Required | Values |
|---|---|---|
| `id` | yes | 1-80 letters, digits, `.`, `_`, `:` or `-`. Repeating an identical attempt counts it once; reusing an id for different content is rejected. |
| `channel` | yes | channel name |
| `purpose` | yes | why this attempt exists, so repeated queries stay distinct |
| `status` | yes | `result`, `empty` (a completed search that found nothing), `partial`, `denied`, `failed`, `timeout`, `cancelled` (never launched), `wrong_entity`, `unexamined` |
| `kind` | no | `search` (default), `page`, `read` |
| `query`, `note` | no | text |
| `at` | no | instant. In a snapshot it must be no later than `as_of` and later than every stored snapshot. A retry cannot be timed before the attempt it retries. |
| `results` | no | whole number or null (unknown). `empty` allows only 0 or null; `denied`, `failed`, `timeout`, `cancelled` and `unexamined` allow only null. |
| `retry_of` | no | id of an earlier launched attempt (not `cancelled` or `unexamined`) with the same channel and purpose |

List attempts in the order they happened. Each attempt is its own operation unless `retry_of` links it to an earlier one; the latest attempt in a linked chain decides that operation. A channel is complete only when every operation on it ended `result` or `empty`, so a success for one purpose or one page never settles a failure for another purpose or a pending page. An unlinked repeat does not settle an earlier failure; link it with `retry_of`. Otherwise the channel carries the status of its latest unsettled operation, and a scope channel with no attempt is `unexamined`. `timeout` stays unknown; it is never read as empty, and a `result` without a count is reported as unknown, never as zero.

Coverage plan: `{"scope": [channels], "caps": {"calls": N, "pages": N, "reads": N, "retries": N}, "attempts": [...]}`. Caps are totals for the whole task across all channels. Calls count every attempt except `cancelled` and `unexamined`, which were never launched; pages, reads and retries count launched attempts only. A missing cap, a cap overrun, an out-of-scope channel or a query containing a private term is a problem: the JSON still prints and the exit code is 3.

### Record (library)

| Field | Required | Values |
|---|---|---|
| `id` | yes | same rule as attempts; saved ids are immutable |
| `kind` | no | `observation` (default) or `claim` |
| `subject` | yes | text up to 200 characters |
| `source` | observations | channel or document type |
| `text` | yes | what was read, or the claim |
| `title`, `url`, `provenance` | no | text; `provenance` is the original origin of the material |
| `origin` | no | shared-origin label; reposts and syndication carry the same label |
| `event` | no | common event label; several observers of one event carry the same label |
| `visibility` | no | `public`, `restricted`, `unknown` (default) |
| `read` | no | `full`, `partial`, `snippet`, `referenced`, `failed`, `unknown` (default) |
| `dates` | no | object with any of `event`, `published`, `changed`, `retrieved`, `attention` |
| `depends_on` | claims | ids this record relies on, including indirect private inputs |
| `amends` + `change` | together | an earlier id and one of `correction`, `withdrawal`, `update`, `removed` |

Date values keep their stated precision: `2026`, `2026-10`, `2026-10-20`, `2026-10-20T09:00` or `2026-10-20T09:00-04:00`. A value without an offset is placed by its widest reading, UTC-12 to UTC+14. Search marks each match `in` the window or at its `edge`; `edge` means the stated precision cannot settle it. `removed` records that material is gone; it says nothing about whether the underlying thing ended.

The helper adds `imported: {"at", "batch"}` as import provenance. It never stores the import file path.

### Topic spec

```
{"subject": "...", "channels": ["..."], "window": {"mode": "rolling", "days": 30}, "notes": "..."}
{"subject": "...", "channels": ["..."], "window": {"mode": "fixed", "start": INSTANT, "end": INSTANT}}
```

### Snapshot

```
{"as_of": INSTANT, "window": {"start": INSTANT, "end": INSTANT}, "attempts": [...],
 "metrics": {"name": {"value": 9, "unit": "loans", "denominator": null, "channel": "checkout log"}}}
```

A rolling topic needs a window of exactly `days` elapsed days ending at `as_of`. A fixed topic needs exactly its saved window. A stored snapshot also records the purposes attempted on each channel, so a later delta can tell when a purpose was dropped or changed.

## Rules the helper applies

- **Refresh.** Allowed only for an `active` topic, with the current `--expect-rev`, and with an `as_of` later than any stored snapshot.
  - A snapshot is complete when every topic channel is complete and no attempt falls outside the scope.
  - A complete snapshot becomes the baseline only when there is no baseline yet, the spec was edited since the baseline, or the delta is `comparable`. The old baseline moves to `previous`.
  - Every other snapshot is stored as `last_attempt`, and the baseline is `kept` (`none` if there is none yet). A changed unit, a missing measure, a dropped purpose or a partial refresh never replaces the last good baseline.
- **Delta.** The delta compares against the baseline only, so two incomplete samples are never compared with each other.
  - `overall` is `comparable` only when the topic scope is unchanged, the new snapshot is complete, every channel has the same purposes as in the baseline, and every measure is comparable.
  - A measure is comparable only when its channel is complete in both snapshots with the same purposes, and its unit and denominator are the same. A measure in only one snapshot is not comparable. Comparable measures are the only slices that support a stated change.
  - `coverage_changes` reports changed coverage separately from sampled change.
  - A rolling window move is reported as `rolling window moved N h`.
  - Editing the spec makes the next delta `topic scope changed since the baseline`; the first complete snapshot after the edit becomes the new baseline.
- **States.** `pause` and `resume` switch between `active` and `paused`. `archive` works from either state. `restore` returns an archived topic to `paused`. An archived topic cannot be edited.
- **Public projection.** A record is exported only when:
  - it and every record in its amendment family are `public`, and
  - everything it depends on qualifies under the same rule.

  Missing or cyclic dependencies fail closed. `provenance` and import batches are left out. The file is written to a new, randomly named temporary file in the `--out` folder and read back. If it contains text, emails or web addresses from excluded records, or any private term, it is deleted and the export is refused. Otherwise it is linked to `--out`. An existing `--out` is never replaced, and a file the helper did not create is never removed.
- **Selected records.** With `--ids`, each selected record brings its own corrections, withdrawals and updates. If anything it depends on, directly or through other records, was later amended or is missing, the export is refused unless every record in that chain is also selected. This holds for both projections. An export without `--ids` already carries every saved record in the chain.
- **Escaping.** Markdown and HTML escape markup. HTML links only `http` and `https` addresses and loads nothing external. Atom is built with an XML writer. JSON keeps text exactly as saved.

## Worked example

Set `H` to the real path of `scripts/last30days.py`. Everything happens in a new temporary folder.

```
H=/path/to/skills/last30days/scripts/last30days.py
D=$(mktemp -d); mkdir "$D/store"
```

### 1. Windows

```
python3 "$H" window --as-of 2026-11-14T10:00 --zone America/New_York
```

```
{
  "mode": "elapsed",
  "zone": "America/New_York",
  "start_local": "2026-10-15T11:00:00-04:00",
  "start_utc": "2026-10-15T15:00:00Z",
  "end_local": "2026-11-14T10:00:00-05:00",
  "end_utc": "2026-11-14T15:00:00Z",
  "bounds": "start inclusive, end exclusive at the as-of instant",
  "elapsed_hours": 720,
  "offset_change": true,
  "arithmetic": "2026-11-14T15:00:00Z minus 30 x 24 h = 2026-10-15T15:00:00Z"
}
```

```
python3 "$H" window --dates 2026-10-15 2026-11-14 --zone America/New_York
```

```
{
  "mode": "calendar",
  "zone": "America/New_York",
  "first_date": "2026-10-15",
  "last_date": "2026-11-14",
  "start_local": "2026-10-15T00:00:00-04:00",
  "start_utc": "2026-10-15T04:00:00Z",
  "end_local": "2026-11-15T00:00:00-05:00",
  "end_utc": "2026-11-15T05:00:00Z",
  "bounds": "start inclusive, end exclusive at the next local midnight",
  "calendar_dates": 31,
  "elapsed_hours": 745,
  "offset_change": true,
  "arithmetic": "2026-10-15 00:00 local to 2026-11-15 00:00 local = 745 h over 31 dates"
}
```

The 31 calendar dates cover 745 hours, because clocks fell back on 2026-11-01.

Two negative cases, each exiting 2:

```
python3 "$H" window --as-of 2026-11-01T01:30 --zone America/New_York
last30days: ambiguous local time: it occurs at 2026-11-01T05:30:00Z and at 2026-11-01T06:30:00Z; give --as-of 2026-11-01T01:30:00-04:00 or 2026-11-01T01:30:00-05:00

python3 "$H" window --as-of 2026-03-08T02:30 --zone America/New_York
last30days: nonexistent local time: clocks skip it in this zone; choose a time that exists
```

### 2. Coverage

```
cat > "$D/plan.json" <<'EOF'
{"scope": ["newsletter", "specialist forum", "instagram"],
 "caps": {"calls": 4, "pages": 2, "reads": 2, "retries": 1},
 "attempts": [
  {"id": "a1", "channel": "newsletter", "purpose": "find the survey post", "kind": "read", "at": "2026-11-14T14:10:00Z", "status": "result", "results": 1},
  {"id": "a2", "channel": "specialist forum", "purpose": "find reposts", "kind": "search", "query": "tool library saturday hours", "at": "2026-11-14T14:20:00Z", "status": "result", "results": 1},
  {"id": "a3", "channel": "instagram", "purpose": "read member comments", "kind": "page", "at": "2026-11-14T14:30:00Z", "status": "denied", "note": "login wall"},
  {"id": "a4", "channel": "instagram", "purpose": "read member comments", "kind": "page", "at": "2026-11-14T14:35:00Z", "status": "timeout", "retry_of": "a3"}
 ]}
EOF
python3 "$H" coverage --plan "$D/plan.json"
```

```
{
  "scope_channels": 3,
  "complete": 2,
  "not_complete": 1,
  "channels": {
    "newsletter": "result",
    "specialist forum": "result",
    "instagram": "timeout"
  },
  "out_of_scope_channels": [],
  "attempts": 4,
  "duplicate_records_ignored": 0,
  "by_status": {
    "result": 2,
    "denied": 1,
    "timeout": 1
  },
  "unknown_result_counts": 0,
  "caps": {
    "calls": "4 of 4 used, exhausted",
    "pages": "2 of 2 used, exhausted",
    "reads": "1 of 2 used",
    "retries": "1 of 1 used, exhausted"
  },
  "problems": []
}
```

Instagram stays unknown. Caps are totals for the whole task. The exhausted `calls` cap is the one that stops every further call, on any channel. On their own, the exhausted `retries` and `pages` caps would stop only further retries and page fetches. A retry limit that a plan sets for a single query stops only that query, not unrelated work: if calls remained, the one read left under `reads` could still go ahead. The denial limits only what can be said about Instagram comments.

### 3. Import

```
cat > "$D/obs.json" <<'EOF'
[
 {"id": "tl-o1", "subject": "tool library Saturday hours", "source": "newsletter", "title": "Members want later Saturdays", "text": "12 of 18 survey respondents want Saturday open until 5 pm.", "visibility": "public", "read": "full", "origin": "survey-oct", "dates": {"published": "2026-10-20"}},
 {"id": "tl-o2", "subject": "tool library Saturday hours", "source": "specialist forum", "title": "Forum repost of the survey", "text": "Reposting the newsletter: 12 of 18 want later Saturdays.", "visibility": "public", "read": "full", "origin": "survey-oct", "dates": {"published": "2026-10-21T19:05-04:00"}},
 {"id": "tl-o3", "subject": "tool library Saturday hours", "source": "newsletter", "title": "Survey count corrected", "text": "Recount: 7 of 18 respondents want Saturday open until 5 pm.", "visibility": "public", "read": "full", "origin": "survey-oct", "amends": "tl-o1", "change": "correction", "dates": {"published": "2026-11-03T08:15-05:00"}},
 {"id": "tl-p1", "subject": "tool library Saturday hours", "source": "member email", "title": "Private note from a member", "text": "Write to canary.member@example.invalid about Saturday shifts.", "visibility": "restricted", "read": "full", "dates": {"retrieved": "2026-11-14"}},
 {"id": "tl-c1", "kind": "claim", "subject": "tool library Saturday hours", "text": "Volunteer cover for a later Saturday is unconfirmed.", "visibility": "public", "depends_on": ["tl-o3", "tl-p1"]}
]
EOF
python3 "$H" import --root "$D/store" --file "$D/obs.json" --batch oct-notes --at 2026-11-14T15:05:00Z
```

```
{
  "added": 5,
  "duplicates": 0,
  "records_total": 5,
  "batch": "oct-notes"
}
```

Running the same import again reports `"added": 0` and `"duplicates": 5`.

Importing `tl-o1` with different text exits 3:

```
last30days: rejected, nothing changed:
  record 1: this id is already used with different content; save the change as a new record that amends it
```

### 4. Search

```
python3 "$H" search --root "$D/store" --clock published --start 2026-10-15T15:00:00Z --end 2026-11-14T15:00:00Z
```

The output begins:

```
{
  "matched": 3,
  "undated_excluded": 2,
  "distinct_origins": 1,
  "no_origin": 0,
  "distinct_events": 0,
  "no_event": 3,
  "records": [
```

The three survey records share one origin. `tl-o1` lists `"superseded_by": ["tl-o3"]`.

The same window with `--clock retrieved` matches only `tl-p1`, with `"time": "edge"`. Its date `2026-11-14` has no zone, so it may fall either side of the end bound.

### 5. Export

```
python3 "$H" export --root "$D/store" --format html --out "$D/library.html" --at 2026-11-14T16:00:00Z
```

```
{
  "written": "library.html",
  "format": "html",
  "projection": "public",
  "records": 3,
  "not_included": 2,
  "check": "saved file reread; no text from excluded records or private terms found"
}
```

`tl-p1` is restricted. `tl-c1` depends on it, so the claim stays out as well.

The Atom feed uses the same command with `--format atom --out "$D/feed.xml"` and also holds 3 entries.

Two negative cases, each exiting 3:

- Repeating the HTML export fails with `last30days: the --out file already exists; choose a new name`.
- `--ids tl-c1` fails with `last30days: 1 selected record(s) cannot appear in a public export because they or something they depend on is restricted, unknown, missing or corrected privately; nothing was written`.

### 6. Saved topic

```
cat > "$D/topic.json" <<'EOF'
{"subject": "tool library Saturday hours", "channels": ["checkout log", "newsletter", "instagram"], "window": {"mode": "rolling", "days": 30}}
EOF
cat > "$D/snap1.json" <<'EOF'
{"as_of": "2026-11-07T15:00:00Z", "window": {"start": "2026-10-08T15:00:00Z", "end": "2026-11-07T15:00:00Z"},
 "attempts": [
  {"id": "w1-log", "channel": "checkout log", "purpose": "count Saturday 3-5 pm loans", "kind": "read", "status": "result", "results": 9},
  {"id": "w1-news", "channel": "newsletter", "purpose": "check for hours notices", "kind": "read", "status": "empty"},
  {"id": "w1-ig", "channel": "instagram", "purpose": "read member comments", "kind": "page", "status": "result", "results": 4}],
 "metrics": {"saturday_late_loans": {"value": 9, "unit": "loans", "denominator": null, "channel": "checkout log"}}}
EOF
cat > "$D/snap2.json" <<'EOF'
{"as_of": "2026-11-14T15:00:00Z", "window": {"start": "2026-10-15T15:00:00Z", "end": "2026-11-14T15:00:00Z"},
 "attempts": [
  {"id": "w2-log", "channel": "checkout log", "purpose": "count Saturday 3-5 pm loans", "kind": "read", "status": "result", "results": 14},
  {"id": "w2-news", "channel": "newsletter", "purpose": "check for hours notices", "kind": "read", "status": "result", "results": 1},
  {"id": "w2-ig", "channel": "instagram", "purpose": "read member comments", "kind": "page", "status": "denied", "note": "login wall"}],
 "metrics": {"saturday_late_loans": {"value": 14, "unit": "loans", "denominator": null, "channel": "checkout log"}}}
EOF
python3 "$H" watch set --root "$D/store" --topic saturday-hours --spec "$D/topic.json" --expect-rev 0
```

```
{
  "topic": "saturday-hours",
  "rev": 1,
  "state": "active",
  "schedule": "none; a saved topic never runs by itself"
}
```

```
python3 "$H" watch refresh --root "$D/store" --topic saturday-hours --snapshot "$D/snap1.json" --expect-rev 1
```

```
{
  "topic": "saturday-hours",
  "rev": 2,
  "state": "active",
  "complete": true,
  "baseline": "set",
  "channels": {
    "checkout log": "result",
    "newsletter": "empty",
    "instagram": "result"
  },
  "out_of_scope": [],
  "delta": {
    "overall": "no baseline",
    "reasons": [
      "no earlier complete snapshot to compare with"
    ]
  }
}
```

```
python3 "$H" watch refresh --root "$D/store" --topic saturday-hours --snapshot "$D/snap2.json" --expect-rev 2
```

```
{
  "topic": "saturday-hours",
  "rev": 3,
  "state": "active",
  "complete": false,
  "baseline": "kept",
  "channels": {
    "checkout log": "result",
    "newsletter": "result",
    "instagram": "denied"
  },
  "out_of_scope": [],
  "delta": {
    "overall": "not comparable",
    "reasons": [
      "new snapshot incomplete: 1 of 3 channels not complete"
    ],
    "window": "rolling window moved 168 h",
    "coverage_changes": {
      "instagram": [
        "result",
        "denied"
      ]
    },
    "sampled_result_changes": {
      "newsletter": [
        "empty",
        "result"
      ]
    },
    "slices": {
      "saturday_late_loans": {
        "comparable": true,
        "before": 9,
        "after": 14,
        "change": 5,
        "unit": "loans",
        "denominator": null
      }
    }
  }
}
```

Only the checkout-log slice supports a stated change: 5 more late-Saturday loans. The newsletter was complete both times with the same purpose, so its move from `empty` to `result` is listed under `sampled_result_changes`. It means only that the same check for hours notices returned something this time and nothing last time. It does not measure a change in interest. A move between `empty` and `result` counts as sampled only when the channel was complete with the same purposes in both snapshots. Any other status change is a coverage change. Instagram moved from `result` to `denied`, which is lost coverage, so it stays under `coverage_changes`. That loss is why the overall picture is not comparable. `watch show --topic saturday-hours` still lists the baseline `as_of` as `2026-11-07T15:00:00Z`.

Negative cases, each exiting 3 with state unchanged:

- Rerunning snap2 with `--expect-rev 2` fails with `last30days: stale revision: the topic is at rev 3, not 2; nothing changed`.
- Rerunning snap2 with `--expect-rev 3` fails with `last30days: stale snapshot: as_of must be later than the stored 2026-11-14T15:00:00Z; nothing changed`.
- After `watch pause ... --expect-rev 3`, any refresh fails with `last30days: the topic is paused; resume it before refreshing`.

## Store and recovery

- `ROOT/library.jsonl` holds one line per saved record: `{"hash", "imported", "record"}`. Each line is checked against its hash on every read. A hand-edited line stops reads with `line N is damaged`, so restore the file from a copy.
- `ROOT/watch.json` holds topics with `rev`, `state`, `spec`, `spec_hash`, `baseline`, `previous`, `last_attempt` and `history`.
- Writes go to a new temporary file with a random name next to the target, which is then renamed over it, so a crash leaves the old file intact. If that name is already taken, the write stops and nothing changes; an existing file is never reused or removed. A hard crash can leave a `*.tmp` file behind; delete it only when no other run is active.
- A leftover `ROOT/.last30days.lock` after a crash reports `store is busy`. Delete it only when no other run is active.
- Back up by copying the folder.

## Manual fallback

Without Python, do the same work by hand and say that the work was done by hand.

- **Windows.**
  - Elapsed: convert the as-of time to UTC, then subtract `days x 24 h`.
  - Calendar: take local midnight of the first date and local midnight after the last date, each converted to UTC with the offset in force on that date.
  - If a local time is repeated or skipped, ask for the offset.
- **Coverage.**
  - Keep one row per attempt with id, channel, purpose, status, time and the id it retries.
  - A channel is complete only when every attempt on it, or the latest retry linked to it, ended `result` or `empty`. A success for one purpose or page never settles another.
  - Count unknowns: a result without a count is unknown, not zero. Count calls for the whole task, skipping `cancelled` and `unexamined` rows. Reaching the calls cap ends every request. Reaching the pages, reads or retries cap stops only further attempts of that kind, and a zero retries cap never blocks a first request.
- **Library.** Never edit a saved note. Write a correction as a new note naming the one it amends. Give reposts the same origin label.
- **Comparison.** Compare a measure only when its channel was complete both times, with the same purposes, unit and denominator. Anything else is coverage change, not sampled change. Move the baseline only to a complete run that compares, unless the topic itself was changed.
- **Public text.** Leave out restricted or unknown notes and anything built on them. Then search the finished text for each private name, email and address before sharing.

Manual work can support a factual answer. It cannot save state, protect revisions or schedule anything.
