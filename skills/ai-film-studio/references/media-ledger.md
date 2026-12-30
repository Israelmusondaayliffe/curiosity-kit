# Media ledger

Use [takes.py](../scripts/takes.py) to keep the exact bytes of a clip and prove later that they are still those bytes. It handles media only. Compiled prompts and shot lists have their own manifest, described in [project-format.md](project-format.md), and neither tool repairs the other.

`save` and `pin` write, so run each only when the director asks for it. A saved take is not an approved take. `verify` changes nothing.

## The record

Write one small JSON file per take version and keep it **outside the store**. It is your independent statement of what the store should hold.

| Key | Value |
|---|---|
| `scene`, `shot`, `take` | Text IDs. First character an ASCII letter or digit, then letters, digits, `_` or `-` |
| `version` | Integer, 1 or higher |
| `sha256` | 64 lowercase hex characters, taken from the clip you reviewed |
| `label` | Optional display text. It is never stored or compared |

Scene, shot, take and version together reserve one digest for good. `B04` and `b04` count as the same name, and the second spelling is refused. A regrade, trim or re-export has new bytes, so give it a new version.

## Commands

| Command | What it does | Success |
|---|---|---|
| `save --store DIR --record FILE --source MEDIA` | Hashes the source, copies it, rereads the copy, then writes the take entry | `saved` |
| `verify --store DIR --record FILE` | Compares your record with the take entry and any pin, and rehashes the whole stored clip | `verified` |
| `pin --store DIR --record FILE` | Repeats every `verify` check, then writes a permanent pin for that version | `pinned` |

Each run prints one JSON report. `sha256` is the digest your record expects. `found_sha256` appears when a hashed file differs from it. A successful report also gives the stored file's path in `blob`, and `pin` as `present` or `absent`.

| Exit | Meaning |
|---|---|
| 0 | The named result is true |
| 1 | `mismatch`: evidence is missing, conflicting or altered |
| 2 | `error`: a bad record, an unreadable input, a symlink or a disk problem |

Repeating a successful `save` or `pin` checks everything again and adds nothing.

The folder that will contain the store must already exist. Use a macOS or Linux disk with hard links, such as APFS or ext4. An exFAT card or drive is refused. Symlinks are refused anywhere in a path, so on a Mac use a folder under your home rather than `/tmp`.

## Try it with a stand-in file

Run these in order from the skill's folder. The "clip" is one line of text, enough to exercise the storage but not playback. On Linux, use `sha256sum` in place of `shasum -a 256`.

```sh
D="$HOME/bell-yard-demo"
mkdir "$D"
printf 'Stand-in for the bell rope shot, third take.\n' > "$D/rope.mov"
SUM=$(shasum -a 256 "$D/rope.mov" | cut -d ' ' -f 1)
printf '{"scene":"bell-yard","shot":"B04","take":"t3","version":1,"sha256":"%s","label":"rope slips, she looks up"}\n' "$SUM" > "$D/rope.json"

python3 scripts/takes.py save --store "$D/store" --record "$D/rope.json" --source "$D/rope.mov"
python3 scripts/takes.py verify --store "$D/store" --record "$D/rope.json"
python3 scripts/takes.py pin --store "$D/store" --record "$D/rope.json"
```

Expect `saved`, then `verified` with `"pin": "absent"`, then `pinned`. The store then holds:

```text
store/blobs/<sha256>                      the clip, byte for byte
store/takes/bell-yard.b04.t3.v1.json      which take owns those bytes
store/pins/bell-yard.b04.t3.v1.json       the approved version and digest
store/incoming/                           copies in progress, normally empty
```

Now try to pass different bytes off as version 1:

```sh
printf 'A later export.\n' > "$D/rope-new.mov"
python3 scripts/takes.py save --store "$D/store" --record "$D/rope.json" --source "$D/rope-new.mov"
```

Expect `mismatch`, exit 1 and an unchanged store.

## Restore an approved clip

1. Open `pins/SCENE.SHOT.TAKE.vN.json` in the store (the name is all lowercase). Its IDs, version and `sha256` must equal those in your own record outside the store. If they differ, stop: the approval is in doubt.
2. Run `verify` with your record. Continue only on `verified` with `"pin": "present"`.
3. Copy the blob to a new name, then hash the copy:

```sh
cp -n "$D/store/blobs/$SUM" "$D/rope-restored.mov"
shasum -a 256 "$D/rope-restored.mov"
```

The restore is done when the printed digest equals the one in your record. `cp -n` leaves an existing file alone, so a different digest can mean the name was already taken. Play the copy before it goes into a cut: matching bytes prove identity, not quality.

## Recover an interrupted save

The clip is stored first and its take entry second. A stop between the two leaves a blob that no entry claims. The tool reports this and waits for you. To see it safely, build that state by hand:

```sh
mkdir -p "$D/cut-short/blobs"
cp "$D/rope.mov" "$D/cut-short/blobs/$SUM"
python3 scripts/takes.py verify --store "$D/cut-short" --record "$D/rope.json"
```

Expect `mismatch` and a message that there is no take entry but the blob is present. An unclaimed blob proves nothing about which take it was, so work from your record:

1. Confirm the record was written before the interruption and names the take you meant to save.
2. Hash the original clip. It must equal the record's `sha256`.
3. If the director still wants the take saved, run the same `save` again. It rehashes the source and the existing blob in full, and writes the entry only if both match.
4. Run `verify`. Recovery is complete on `verified`. Pinning is still a separate decision.

```sh
python3 scripts/takes.py save --store "$D/cut-short" --record "$D/rope.json" --source "$D/rope.mov"
python3 scripts/takes.py verify --store "$D/cut-short" --record "$D/rope.json"
```

**Original clip lost, record intact:** hash the blob yourself. If it equals the record's `sha256`, pass the blob's path as `--source` in step 3.

**Record lost too:** the take's identity is unknown. Watch the clip, and have the director assign it a new version.

## Other failures

| Report | What to do |
|---|---|
| No take entry, blob absent | Check the store path and the IDs. If both are right, this take was never fully stored, or its files were removed. Ask before saving it. |
| Stored bytes missing or altered | The store lost evidence. Leave it as it is and save a matching source into a new store folder. |
| Pin exists, take entry gone | Treat it the same way. The pin still tells you which digest was approved. |
| Conflicting or damaged entry | Read the named file. If it is intact and holds another digest, that version is taken, so use the next one. If it is torn, keep it and move to a new store. |
| Unexplained file in the journal | `save` and `pin` stop for the whole store, while `verify` still works on healthy takes. Find out how the file got there. If you cannot, verify each healthy take and save it into a new store, with its blob as `--source`. |

A new store starts without pins, so approve again there and keep the old store. Files left in `incoming/` are unfinished copies and never count as evidence. After a crash or power cut, run `verify` before using any clip saved around that time.

The pin sits in the same store as the clip. Someone who can edit the whole store can forge both, which is why your record belongs on another disk or in the production's own files.
