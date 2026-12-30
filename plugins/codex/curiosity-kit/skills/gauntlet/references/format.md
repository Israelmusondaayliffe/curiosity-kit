# Ballot check format

Read this when filling [agreement.json](../assets/agreement.json) or [ballot.json](../assets/ballot.json), or when running [gauntlet_check.py](../scripts/gauntlet_check.py). The check proves bookkeeping only. A PASS is a recommendation to the acceptance owner, never authority to act.

## Layout

- **Agreement folder:** the agreement file plus every frozen file it names, side by side.
- **Ballot folder:** a separate real folder holding the rostered ballots and nothing else. Any other entry blocks as an extra return, and the agreement folder blocks as a ballot folder.
- **Names:** flat, starting with a letter or digit, then letters, digits, `.`, `_` or `-`, up to 128 characters. Each must be a regular file. Paths, symlinks and subfolders block.
- **JSON:** strict UTF-8, one object, exact key sets, exact types (`true`, never `"true"`), no duplicate keys. Every text value holds 1 to 200 characters. An unfilled template blocks.
- **Identifiers:** each `excluded`, `reviewer` and `session` value is the canonical ID the host issues, written exactly as issued: 1 to 200 visible ASCII characters from letters, digits and `@ : / _ . + -`, starting with a letter, digit or `/`, ending with a letter or digit, with no `//`, `.` or `..` segment. UUIDs, emails and agent paths such as `agents/review/q1` fit. Spaces, padding, hidden and control characters block. IDs that differ only in letter case count as one for repeats and exclusions, while each ballot repeats its roster entry exactly.
- **Binding:** an ID stands for one real reviewer or one real session. Where the host issues no ID in this form, the coordinator assigns one discrete ID per reviewer and per session before any work starts and gives the owner the mapping. Display names and aliases are never IDs.
- **Paths:** give `AGREEMENT`, `BALLOT_DIR` and `EXPORT` relative to the working folder or as absolute physical paths. Every component is checked before any read, so a `..` or a symlink anywhere blocks, including a linked folder given with a trailing slash. On macOS write `/private/tmp` and `/private/var`, because `/tmp` and `/var` are links.

## Agreement

Freeze it before dispatch. Its sha256 goes into every assignment (see [dispatch](../playbooks/dispatch.md)). Editing it afterwards makes every ballot stale.

| Key | Fill with |
|---|---|
| `schema` | `gauntlet-agreement/1` |
| `scope` | `full` for certification. `scoped` for a smaller challenge, reported as `limited: true` |
| `excluded` | the ID of every author and coordinator identity and of each of their sessions; none may review |
| `files` | each frozen candidate and evidence file name, mapped to the sha256 of its bytes |
| `criteria` | id mapped to `group` (`quality` or `integrity`) and `material`. Integrity is always `true`. Set `false` only for a quality criterion the owner froze as nonmaterial |
| `roster` | one entry per expected ballot: `ballot` file name, `group`, `duty` (`acceptance`, `correctness` or `adversarial-integration`), `reviewer`, `session` |

Full scope needs at least 2 reviewers per group (default 3 and 3) and all three duties. Reviewers and sessions are unique, ignoring letter case, so nobody crosses groups. Each group with criteria needs a reviewer, and each rostered group needs criteria. A scoped roster may hold one reviewer, so list only the criteria that reviewer covers.

## Ballot

One file per roster entry, under its rostered name.

| Key | Fill with |
|---|---|
| `schema` | `gauntlet-ballot/1` |
| `agreement_sha256` | the frozen agreement's digest |
| `group`, `duty`, `reviewer`, `session` | exactly the roster entry |
| `observations` | every criterion of the ballot's group, each with `result` (`pass`, `fail` or `unknown`) and `anchors` |
| `verdict` | `fail` if any result fails, else `unknown` if any is unknown, else `pass` |

Each anchor names a file from `files`, repeats its frozen sha256 and gives `at`: a line, timestamp, frame or cell. Pass and fail need at least one anchor. An unknown may have none.

## Run

```
python3 -I scripts/gauntlet_check.py verdict AGREEMENT BALLOT_DIR
python3 -I scripts/gauntlet_check.py recheck AGREEMENT BALLOT_DIR EXPORT
```

`verdict` prints the report and exits 0 PASS, 1 FAIL, 2 BLOCKED, 3 for wrong arguments. When the operator is authorized to write, save stdout as the export under a new name per generation, outside both input folders. `recheck` recomputes the report and byte-compares it with EXPORT. It prints `MATCH` (exit 0) or `MISMATCH` and the first differing top-level key, including a key present on only one side (exit 1). An EXPORT path that breaks the path rules or sits directly in either input folder prints `MISMATCH export`. Rechecks cover every outcome, failures included.

## Decision

1. Any input error, or any `unknown` anywhere: BLOCKED. This covers stale or changed bytes, missing, extra or invalid ballots, repeated or excluded identities, uncovered duties and anchors outside the agreement.
2. Any fail on a material criterion, or a majority fail on a nonmaterial one: FAIL.
3. An even split on a nonmaterial criterion: BLOCKED.
4. Otherwise PASS. A nonmaterial criterion with a strict pass majority lists its dissent in `carried_dissent`.

## Report keys

`outcome`, `scope`, `limited`, `agreement_sha256`, `inputs` (sha256 of every byte read), `errors`, `unknowns`, `tally`, `overturned_by` (every fail with its anchors), `carried_dissent`, `ties` and `external_checks`. An early input error leaves only `outcome`, `errors`, `inputs`, `tool` and `external_checks`. The [verdict playbook](../playbooks/verdict.md) turns the report into the owner packet.

## Positive recipe

1. Make a working folder holding `run/` and an empty `ballots/` side by side, and put `candidate.md` in `run/`. Run every command below from the working folder.
2. Hash it: `python3 -I -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" run/candidate.md`. Call the result H.
3. Copy the agreement template to `run/agreement.json`. Set `scope` to `scoped`, `excluded` to `["author-1", "author-session-1", "coordinator-1", "coordinator-session-1"]` (the author and coordinator IDs and their session IDs), and `files` to `{"candidate.md": H}`. Set `criteria` to `{"answers-question": {"group": "quality", "material": true}}` and the roster to one entry: `q1.json`, `quality`, `acceptance`, reviewer `reviewer-1`, session `review-session-1`.
4. Hash `run/agreement.json` the same way. Call the result A.
5. The reviewer fills `ballots/q1.json` from the ballot template: A, the roster fields, `answers-question` as `pass` with the anchor `candidate.md`, H, `line 3`, and `verdict` `pass`.
6. Run `verdict run/agreement.json ballots`. It exits 0 with `"outcome":"PASS"` and `"limited":true`. Save it as `export-1.json` in the working folder. Then `recheck run/agreement.json ballots export-1.json` prints `MATCH`.

## Negative recipe

From the positive state, append one character to `run/candidate.md`. `verdict` now exits 2 with `files.candidate.md: bytes differ from the agreement`, and `recheck` of `export-1.json` prints `MISMATCH errors`. Restoring the original bytes restores `MATCH`.

## Outside the check

The host or a person must confirm that reviewers and sessions are real and fresh, that each ID is bound to that real reviewer or session, that approval came from the conversation, and that each observation is true at its anchor. The check cannot play media, judge meaning or measure human preference. Matching bookkeeping proves none of these.

The check also assumes stable, authorized local folders that nothing writes to while it runs. It checks paths before reading, so a concurrent writer could swap an entry in between.
