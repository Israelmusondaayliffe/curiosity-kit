# Evidence records

Read this when a proof from [prove.md](../playbooks/prove.md) needs a durable record, or when someone brings an older record. A record lists the built files, the visitor states, one receipt per observed state and any independent judgment. `scripts/evidence.py` checks that the record agrees with itself and with its files. It never looks at the live site.

## Run

From the skill folder, with Python 3.9 or later:

```sh
python3 -I scripts/evidence.py RECORD.json --root BUILD_DIR
```

The only other accepted order is `--root BUILD_DIR RECORD.json`. The forms `--root=DIR`, an extra argument and a missing value are all usage errors. `BUILD_DIR` is any path to a real directory whose last part is not a link. `RECORD.json` and every path inside the record are relative to `BUILD_DIR`. The script only reads. Point it at a directory that nothing else is writing to.

| Exit | Prints | Meaning |
|---|---|---|
| 0 | `CONSISTENT` | Every listed file, receipt and judgment agrees. This does not show that anyone viewed or approved the page. |
| 1 | `FAILED:` | A contradiction. Examples are a changed file, a receipt from another state or build, a different destination, payload or clipboard, a builder judging their own work, or a `fail` verdict. Failures outrank gaps. |
| 2 | `UNRESOLVED:` | The evidence cannot be judged and is not accepted. Causes include malformed or oversized input, syntax outside the subset below, a version other than 2, a missing or unreadable record or file, a state with no receipt, a claim with no judgment, an `unsure` verdict, a value present on one side only, or an unexpected error. |
| 3 | `PLAN ONLY` | A plan record. Nothing beyond the record is read. When build files are listed, it also prints `binding STATE HASH` for each state. |
| 4 | usage text | Wrong arguments, a missing or linked root, or a record path outside the path syntax. |

A structural fault in the record stops the check at the first fault found. File and receipt faults are all listed.

## Accepted syntax

- **Path:** ASCII letters, digits, `.`, `_` and `-`, with parts joined by `/`. No part starts with `.` or `-`, so absolute paths, `./` and `..` are refused. Each part must be a plain directory or a plain file. Two listed files must differ by more than letter case.
- **Identifier** (state, builder, observer): a lowercase letter or digit, then lowercase letters, digits or `-`. Up to 64 characters.
- **Hash:** 64 lowercase hex characters of SHA-256.
- **Origin:** `http://` or `https://`, a lowercase dotted host and an optional port from 1 to 65535. Leave out a default port (`:80` for http, `:443` for https). User info, `xn--` labels and IPv6 are refused. A host ending in a numeric label must be a dotted quad such as `127.0.0.1`.
- **URL:** the origin, then a path that starts with `/` and uses only `A-Za-z0-9._~/-`. An optional `?query` uses `A-Za-z0-9._~=&-` and an optional `#fragment` may also hold `/`. A path holds no `//` and no `.` or `..` segment.
- **Text** (claims, methods): 1 to 500 printable characters with no outer spaces.
- **JSON:** UTF-8, one object, no repeated key, integers of at most 9 characters and no fractions or exponents. Records and receipts stay under 1,000,000 bytes and listed files under 64,000,000. Strings checked against a pattern are at most 2048 characters long.

Input outside this subset is reported as unresolved. The script never normalizes it.

## Record

A record is one object with exactly these fields:

- `version`: `2`.
- `kind`: `plan` before observation and `proof` after it. A plan has empty `observations` and `judgments`. A proof needs at least one build file. Both kinds need at least one state.
- `origin`: the scheme, host and port that were actually launched.
- `builder`: who made the build.
- `build` and `fixtures`: rows of `{"file", "sha256"}`. Build rows are the served files. Fixture rows are sample data that a state loads.
- `states`: rows of `{"id", "start", "expect", "fixture", "clipboard", "claim"}`.
  - `start` lies on `origin`.
  - `expect` is where the visitor should land, which may be elsewhere.
  - `fixture` is a listed fixture path or `null`.
  - `clipboard` is the exact clipboard text expected after the action, or `null` when the clipboard is not checked.
  - `claim` is the statement an independent observer must judge, or `null`.
- `observations`: rows of `{"state", "receipt", "sha256"}`, with at most one row per state. The receipt is a file under the root.
- `judgments`: rows of `{"state", "binding", "claim", "method", "observer", "verdict"}`, only for states that have a claim, with at most one row each. The verdict is `pass`, `fail` or `unsure`. The observer differs from the builder, and the claim repeats the state's claim exactly.

Rows form sets, and their order carries no meaning.

**Binding** ties a receipt or a judgment to one state of one build. It is the SHA-256 of the compact, key-sorted JSON of `{"build", "fixtures", "origin", "state", "version": 2}`, with each file list sorted by `file` and `state` holding the whole state row. Changing a file hash, the origin or any field of that state changes the binding.

A **receipt** is one JSON object with exactly these fields:

- `version`: `2`.
- `state`: the state id.
- `binding`: the binding of that state.
- `payload`: the hash of the fixture data that was seen, or `null`.
- `actual`: the URL the visitor reached.
- `clipboard`: the text actually read back, or `null`.

Only listed files and listed states are checked. Every unlisted page, file or control stays unknown.

## Worked positive

Run this from the skill folder. It writes only into a new empty directory. It creates a two-file build, one fixture, three receipts and a proof covering three states:

- a copy after repeated label changes
- a denied copy that must leave seeded clipboard text in place
- a signed-out deep link that must land on sign-in

The Python stands in for the observers so that the check can be shown. Real receipts come from the visits in [prove.md](../playbooks/prove.md).

```sh
D=$(mktemp -d)
python3 -I - "$D" <<'PY'
import hashlib, json, pathlib, sys
root, o = pathlib.Path(sys.argv[1]), "http://127.0.0.1:8123"
sha = lambda data: hashlib.sha256(data).hexdigest()

def put(name, data):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return {"file": name, "sha256": sha(data)}

build = sorted([put("site/index.html", b"<button id=copy>Copy link</button>\n"),
                put("site/app.js", b"copy.onclick = () => navigator.clipboard.writeText(location.href)\n")],
               key=lambda row: row["file"])
fixtures = [put("fixtures/item-4.json", b'{"item": 4, "title": "Brass hinge"}\n')]
share = o + "/share?item=4"
states = [
    {"id": "copy-link", "start": share, "expect": share, "fixture": "fixtures/item-4.json",
     "clipboard": share, "claim": "After two label changes, the clipboard holds this item link"},
    {"id": "copy-denied", "start": share, "expect": share, "fixture": "fixtures/item-4.json",
     "clipboard": "seed-before-denial", "claim": "With clipboard access denied, seeded text survives and a manual copy field appears"},
    {"id": "deep-link", "start": o + "/orders/7", "expect": o + "/sign-in?next=orders-7",
     "fixture": None, "clipboard": None, "claim": None},
]
record = {"version": 2, "kind": "proof", "origin": o, "builder": "builder-a", "build": build,
          "fixtures": fixtures, "states": states, "observations": [], "judgments": []}
for state in states:
    bound = {"build": build, "fixtures": fixtures, "origin": o, "state": state, "version": 2}
    binding = sha(json.dumps(bound, sort_keys=True, separators=(",", ":")).encode())
    payload = fixtures[0]["sha256"] if state["fixture"] else None
    receipt = put(f"receipts/{state['id']}.json", json.dumps({
        "version": 2, "state": state["id"], "binding": binding, "payload": payload,
        "actual": state["expect"], "clipboard": state["clipboard"]}).encode())
    record["observations"].append({"state": state["id"], "receipt": receipt["file"], "sha256": receipt["sha256"]})
    if state["claim"]:
        record["judgments"].append({"state": state["id"], "binding": binding, "claim": state["claim"],
            "method": "Fresh signed-out window at start, real clicks, then read address and clipboard",
            "observer": "reviewer-b", "verdict": "pass"})
put("record.json", json.dumps(record, indent=1).encode())
PY
python3 -I scripts/evidence.py record.json --root "$D"; echo "exit $?"
```

It prints `CONSISTENT` and `exit 0`.

## Negatives

Start each negative from a fresh positive run.

**Deceptive port.** This relabels the evidence as covering a server on another port, one that nobody observed:

```sh
python3 -I -c 'import pathlib,sys; p = pathlib.Path(sys.argv[1], "record.json"); p.write_text(p.read_text().replace(":8123", ":8124"))' "$D"; python3 -I scripts/evidence.py record.json --root "$D"; echo "exit $?"
```

Every receipt and judgment prints as `FAILED` for belonging to another state, plan or build, then `exit 1`.

**Stale input.** This edits a build file after it was observed:

```sh
printf '// late\n' >> "$D/site/app.js"; python3 -I scripts/evidence.py record.json --root "$D"; echo "exit $?"
```

It prints `FAILED: site/app.js: content does not match its hash` and `exit 1`.

## Manual alternative

The same standard applies without the script. Fill in one row per state and accept the record only when every row passes.

1. Hash each build and fixture file with `shasum -a 256 FILE` or `sha256sum FILE`. Each hash must equal the recorded one.
2. For each state, collect a receipt made after the build was frozen. It names the state, the launched scheme, host and port, the fixture data shown, the URL reached and the clipboard text read back.
3. Mark a row failed when a value differs from the record. Mark it unresolved when a value is missing, or is present on only one side.
4. For each claim, find a judgment of this exact build by someone other than the builder, stating the method used. Only `pass` passes.

## Older records

The script reads version 2 only. Records from the route, flow, visual-contract, visual-review and sites families return exit 2, and no conversion command exists. Carry each record's human meaning forward by hand, then observe again on the current build.

| Older family | Meaning kept | Current form | Reconfirm by |
|---|---|---|---|
| route | which jobs a request needed | none, the current request decides | asking what the user wants now |
| flow | the steps a visitor took to finish | one state per step outcome | revisiting each start URL on the launched origin |
| visual-contract | protected details of an approved layout | claims on the states that show them | comparing with the current reference through [translate.md](../playbooks/translate.md) |
| visual-review | a verdict on how the build looked | a judgment on the new binding | an independent observer viewing the current build |
| sites | a source-grounded page and its permissions | states for visitor proof, with provenance in [sources.md](sources.md) | rechecking permission, then the served page |

An older pass that is bound to no build hash, or to a different hash, counts for nothing. An inherited record whose origin, build or observer is unclear stays unresolved until someone looks again.
