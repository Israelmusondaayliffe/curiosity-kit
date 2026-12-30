# Record format

## Plain notes (default)

Write one block per record. Include only the fields that matter for the request. A consequential line needs at least `by`, a date, `scope` and `source`.

```
R1 decision, concerns 2026-12-04
says: Cap batch at 400 rows, except tenant=west at 250 until the index rebuild.
by: L. Okafor, data lead
scope: project=ledger tenant=all target=import-job
recorded: 2026-12-05 10:20 Africa/Maputo (08:20Z)
source: review-notes.txt#L18 (read)
links: none
status: open, owner L. Okafor
```

### IDs

An ID is 1 to 3 capital ASCII letters followed by 1 to 4 digits. Examples: R1, MT204.

### Kinds

- observation
- decision
- inference
- proposal
- attempt
- result
- dissent
- uncertainty

### Source field

The source field is where the record's evidence lives: `document#locator`, followed by how it is known.

| Label | Meaning |
|---|---|
| read | taken from that source |
| hand-checked | worked by hand |
| observed | seen at the target, with time |
| ran | executed, with the output shown |

- Write `source: missing` when there is none. Never leave it out silently.
- A document with no locator is "unlocated".

### Links

- `supports R2`
- `corrects R4`
- `depends R6`
- `disputes R5`

### Status

| Status | Write it with |
|---|---|
| open | the owner |
| blocked | what it is blocked on |
| stale | since when, and why |
| obsolete | what superseded it |
| resolved | the evidence |
| claimed-unverified | nothing extra |

A status is trusted only as far as its source shows. "done" with no target evidence is claimed-unverified.

## Time and zone arithmetic

### Two dates

Keep the date a line concerns separate from the date it was recorded or copied. If only the copy date is known, write: "concerns unknown, copied 2026-12-20".

### Known zone

Convert to UTC using the offset in force on that date.

| Zone | Offset | Example |
|---|---|---|
| Africa/Maputo | +02:00 all year | 10:20 local is 08:20Z |
| Europe/Berlin | +01:00 in winter, +02:00 in summer time | 2026-12-20 with no time is 2026-12-19 23:00Z to 2026-12-20 23:00Z |

### Unknown zone

The true UTC time lies between local time minus 14 hours and local time plus 12 hours.

- A date with no time spans UTC from the previous day 10:00Z to the next day 12:00Z.
- Two times are in a known order only if their windows do not overlap.

**Example:** an attempt logged "2026-12-20 23:30, zone unknown" falls in the window 2026-12-20 09:30Z to 2026-12-21 11:30Z.

- A target read at 2026-12-21 09:00Z falls inside that window, so it cannot confirm the attempt.
- A target read at 2026-12-21 12:00Z can.

## Batch format for the optional checker

Use this only when checking a batch. Plain notes stay the default.

### Input

The input is one JSON array on stdin. Each element is an object with exactly these four keys:

| Key | Content |
|---|---|
| `id` | an ID in the format above |
| `date` | the date the record concerns: a real `YYYY-MM-DD` date, or `unknown` when it is not known. Never put a copy date here. The checker reports `unknown` as "date is blank or not YYYY-MM-DD", so an undated record always shows up as a finding. |
| `source` | `document#locator`. Document characters: `A-Z a-z 0-9 . _ : / -`, 1 to 80 characters. Locator characters: the same without `/`, 1 to 40 characters. The literal `missing` is allowed and is always flagged. |
| `supports` | an array of IDs that this record cites as support. It may be empty. |

Limits: 262144 bytes, 1000 records, 50 supports per record, and nesting depth 3.

### Invocation

Run from `skills/continuity-vault/`. The script takes no arguments and opens no files. On macOS or Linux:

```
python3 -I scripts/check_records.py < batch.json
```

In Windows Command Prompt (PowerShell has no `<` redirection):

```
py -3 -I scripts\check_records.py < batch.json
```

### Exit meanings

| Exit | Meaning |
|---|---|
| 0 | PASS: the structure is consistent. It does not show that any claim is true, authorized or current. |
| 1 | FAIL: findings are listed by record position. Nothing in the batch passed. |
| 2 | REJECT: the input could not be checked. This covers arguments given, nothing piped, too large, too deep, not UTF-8, not JSON, wrong shape, extra or missing keys, repeated keys, or wrong types. |

Messages name record positions only. They never repeat input values.

### Valid sample

```
[
  {"id": "R1", "date": "2026-12-04", "source": "review-notes.txt#L18", "supports": []},
  {"id": "R2", "date": "2026-12-05", "source": "ops-log.txt#L42", "supports": ["R1"]}
]
```

Expected output (hand-traced), exit 0:

```
PASS: 2 record(s) are structurally consistent. This does not show that any claim is true, authorized or current.
```

### Contrasting sample

This sample uses the R7 and R8 records from the handoff example. The date R7 concerns is unknown, so its date is `unknown`, not its copy date.

```
[
  {"id": "R7", "date": "unknown", "source": "wiki-certs.md#rotation", "supports": ["R8"]},
  {"id": "R8", "date": "2026-11-31", "source": "missing", "supports": ["R7"]}
]
```

Expected output (hand-traced), exit 1:

```
record 1: date is blank or not YYYY-MM-DD
record 2: date is not a real calendar date
record 2: source is explicitly missing
record 1: support passes through a cycle
record 2: support passes through a cycle
FAIL: 5 finding(s) in 2 record(s). Nothing in this batch passed.
```

### Manual equivalent

1. Each record has exactly the keys `id`, `date`, `source` and `supports`, and no key repeats.
2. Each ID fits the format, and no ID repeats.
3. Each date is `YYYY-MM-DD` and exists on the calendar. Flag `unknown` and any blank date.
   - April, June, September and November have 30 days.
   - February 29 exists only in leap years.
4. Each source is `document#locator`. Flag `missing`, a blank source, and a document with no locator.
5. In each record's `supports`:
   - every ID fits the format and exists among the records
   - no ID is repeated
   - the record does not cite itself
6. Check for cycles:
   1. Cross out every record whose `supports` is empty.
   2. Then cross out every record whose supports are all crossed out.
   3. Repeat step 2 until nothing changes.
   4. Any record left is in a cycle, or rests on one.

### What this cannot check

- whether a claim is true
- whether `by` held that authority
- whether the source says what the record claims
- recorded times and zones
- the target's actual state
- consent, permission and replay safety
- whether incidents are independent
- whether a cited support really supports the claim

Do those by hand, using [precedence](precedence.md) and the playbooks.
