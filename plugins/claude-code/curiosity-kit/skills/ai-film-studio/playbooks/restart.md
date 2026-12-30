# Restart

Resume a production that stopped after a closed session, a crash, a swapped drive or a handoff. Read before writing. Give every effect one label:

- **confirmed:** its destination shows it.
- **absent:** an authoritative check proves it was never made.
- **unknown:** anything else.

An unknown is never a pass. Leave it untouched and report it. Three things look like proof but are not:

- **Positive paperwork:** a manifest, log, checkpoint or job page that says done. It may be stale. It tells you where to look, and the destination decides.
- **A partial or temp file:** a half-written, staged or incoming copy. Quarantine it where it is. It is never promoted and never deleted.
- **An uninspected final:** a file at its final name that nobody has read since the stop. It stays unknown until its whole bytes are checked against the expected digest or the earlier approved bytes.

When a destination and a record disagree, quarantine the conflict in place and leave both as found. Compare the real destination with the earlier approved bytes. Neither side wins on its own say.

## 1. Confirm the real working root

Two locations matter, and they are separate:

- **The project root.** It holds the project file and the `--out` folder that [scripts/film.py](../scripts/film.py) compiles into.
- **The media store.** It holds the kept takes.

Neither tool keeps or repairs the other's files.

Settle both before any local read and before any status run:

1. Take each candidate from the person or from the working folder this session actually runs in. Paths in old notes, logs or a manifest are leads. Offer only the leads the person confirms, and leave unnamed folders alone.
2. Check each candidate path itself, not its contents. It exists, it resolves to a real path with no link or alias along the way, and that real path sits on the drive or volume the person names. A path that resolves somewhere else is a different location, so show the person both paths.
3. When two candidates both look current, keep both as confirmed candidates. Step 3 reads each one, and the person picks.

Done when the person has confirmed, by real path, the project root or the candidates to compare, its `--out` folder and one store, and nothing inside them has been read yet.

## 2. Jobs and charges first

Before reading any local file, list every job submitted since the last confirmed checkpoint. Read each one in the service's own job history and record:

- the request: surface, shot and prompt version
- its label
- its charge: an amount the service shows as settled, or "unsettled". A status such as a timeout is not a charge.
- for an unsettled charge, its cap: the most it could still cost, as the surface states for that request, or "no stated cap"

Then work out the money against the ceiling the person gave. Each line is a number or unknown:

- **spent:** the sum of settled charges
- **exposure:** the sum of the caps of unsettled charges. A charge with no stated cap makes exposure unknown. Unknown is a missing number, not a charge, so it adds nothing to spent.
- **remaining:** ceiling minus spent minus exposure
- **usable:** remaining minus the reserve for checks and export

An unknown line makes every line below it unknown. Without a ceiling the person has confirmed, the reserve has nothing to come out of, so remaining and usable are unknown.

Spend only while usable is a number above 0. While usable is unknown, spend nothing. That holds until the service settles the charge or states its cap, or the person confirms a ceiling.

- **Unknown job:** it gets no resubmission.
- **Absent job:** it may be resubmitted inside the go-ahead in step 6, when its price fits the usable amount.

Done when every job has a request, a label and a charge entry, and usable is either a number or marked unknown with the line that made it so.

## 3. Text outputs, read only

Run film.py `status --project FILE --out DIR` only inside the confirmed real root, or in each confirmed candidate. Use the same `--targets FILE` and `--target ID` values as the last compile. Status never writes. Its exit codes:

- 0: current
- 1: needs work
- 2: blocked or invalid, with a message

| File state | Next step |
|---|---|
| current | Leave it as found. |
| missing | Report it. The recovery compile under step 6 builds it. |
| stale-source | Leave it as found. The recovery compile under step 6 builds the current version. |
| modified-output | Leave the edit as found and report it. The recovery compile under step 6 builds the compiled version beside it, and the person decides later which to keep. |
| unowned-conflict | Leave it as found and report it. |

A recovery compile goes to a fresh `--out` folder the person approves in step 6, and it builds every expected output there, current ones included. The original `--out` tree, its manifest and any mixed set left by an interrupted compile stay as found, and none of their files counts as current. The previous cut stays. A missing manifest grants no overwrite. A present manifest proves nothing alone, because status checks each file's real bytes. An ordinary compile outside a restart follows [references/project-format.md](../references/project-format.md).

With two confirmed candidates, show the person how their states differ and let the person pick one project root. The other stays as found.

## 4. Takes: identity and bytes

Identity is the scene, shot, take and version. A label is display only:

- A renamed label keeps its ID and digest.
- A retired ID stays retired and donates nothing.

For each kept take, verify its record against the confirmed store. The record is kept outside the store. Follow [references/media-ledger.md](../references/media-ledger.md) for the exact command. Verify never changes the store.

- **`verified`, pin present:** confirmed approved bytes.
- **`verified`, pin absent:** saved, but not approved.
- **`mismatch` or `error`:** unknown. Leave the store as found.

Then hash the working file the cut actually uses, as a whole file. If that digest differs from the record's, it is different footage, whatever its name, size or length.

A partial save is quarantined. It counts as no evidence and stays where it is. Partials include:

- a blob that no take entry claims
- a file in `incoming/`
- an unexplained journal file, which stops save and pin for the whole store

Recovery follows that reference's section on interrupted saves, and runs only under step 6.

Done when every take is marked verified, mismatched or not checked, and every mismatch and partial is listed.

## 5. Write the restart in dependency order

Write the restart as one numbered list. Every item names the parent it uses, and that parent sits higher in the list:

1. **Each parent take.** Name its record and its state: verified in step 4, or to be restored.
2. **Each dependent's frame binding.** For an extension, find the frame it was actually built from. Hash it and match it to its `frame_sha256` in the verified parent bytes (see [references/project-format.md](../references/project-format.md)). A matching file name or note is not a binding.
3. **Downstream work.** List the recovery compile, then the dependent takes, repairs and further extensions built from that, each after every input it uses. A current prompt does not clear the footage made from it, so verify each dependent take as in step 4.
4. **Assembly.** The cut placements and the export come last.

Hold each item until every item it uses is clear. Clear means the bytes are verified, the frame binding matches and the check has passed. Once an item is clear, it proceeds with no new ask: assembly under step 7, everything else under step 6. A pin records the person's approval. Report each parent's pin state, and leave acceptance to the person.

When no files are at hand, write the same list and mark each check pending. The order stays the same, and nothing pending counts as clear.

Untouched scenes, independent takes and the approved audio keep their approvals and their place. Several local failures never justify resetting the film.

Done when every item names its parent above it, and every item is held, released or pending.

## 6. One go-ahead, then act

Propose the step 5 list as the shortest set of writes: which restores, saves, compiles and resubmissions, into which folders, within which usable amount. Before any write, give the status of the earlier cut. It is **verified** when its whole-file hash, read since the stop, equals the digest recorded when it passed its checks. It is **none** when no export ever passed. Anything else is **unverified**: an unread file, no recorded digest, or a different hash, which you report as a mismatch. Only a verified cut can serve as a fallback. Report an unverified cut as unverified. The check only reads. The cut's bytes, name and place stay as found, and the proposal's scope stays the same. The person answers once. Inside that answer, act in list order without asking again, and leave the assembly items for step 7. Report anything outside it.

Every write follows three rules:

- **New target.** It goes to a target that collides with nothing: a new file name, the next free take version or a fresh `--out` folder. Nothing is written over an original, a kept take or an earlier cut.
- **Fixed identity.** It is identified by scene, shot, take and version, never by its file name.
- **Durable completion.** A write is done only when it is written in full under its new name, read back, and its whole-file hash equals the expected digest. A recovery compile is done when status on its fresh `--out` folder reports every expected file current. Anything not read back is unknown.

When an item fails, stop that branch. Its children stay held. Items that use none of it go on.

- **Restore from the store.** Follow the restore steps in the media-ledger reference:
  - the pin must equal your own record
  - verify must report the pin present
  - the copy goes to a new name, and its hash must equal the record's digest
  - the failed working file stays as it is
- **The store itself failed.** Hash the candidate copies at places the person names. When exactly one matches as a whole file, save it into a new store folder. Pinning it there is the person's call. Keep the old store. When none matches, the approved bytes are missing. Report that.
- **New bytes the director keeps.** They get the next free version. When save reports `mismatch`, read the entry it names:
  - intact and holding another digest: that version is taken, so record the next one
  - torn: keep it and move to a new store

Done when four things hold. The earlier cut's status was given before the first write. Every item in the go-ahead above assembly is done or has failed, and each failed item's children are held. Every write was read back against its digest. Everything outside the go-ahead is reported.

## 7. Assemble and inspect the export

Assembly runs only when every item above it is clear. Independent shots and the approved audio stay as they are, in sync. A locked cut keeps its cut points.

1. Export to a new file that collides with nothing. The earlier cut stays untouched under its own name, with the status given in step 6: verified, none or unverified.
2. Inspect the finished export itself, not the timeline or a render log. Check every place where a restored, replaced or new take sits:
   - the take's frame count equals its interval in the cut
   - each join, in and out, plays clean in picture
   - the audio across each join holds sync, with no clipped word, no level jump, and continuous room tone and music
3. On any failure, keep the failed export and report the failing check. When the earlier cut is verified, it stays the cut in use. When it is none or unverified, there is no verified fallback: keep both files as found, put neither into use, hold assembly and report that. Each file keeps its bytes, name and place, and the cut in use is only ever a verified file. Send a changed length or a bad join to review-and-repair.

Done when the new export has passed every check, or it failed and either the verified earlier cut is named as the cut in use or, with none or unverified, both files are kept as found, assembly is held and the report says there is no verified fallback.

## 8. Checkpoint

Return the checkpoint in the reply. Save it only where the person permitted. It records:

- the folders
- the jobs, with their charges, exposure and usable amount
- file and take states
- the ordered restart, with each item held, released, done or pending
- restores and new versions, with their read-back digests
- the earlier cut's step 6 status, and which cut is in use or that assembly is held
- every unknown
- the next valid step

## Example: a drive swap

*Salt Ledger*, 24 fps. After a drive swap the director says the project now lives on the laptop. The old checkpoint names `/Volumes/Cut2/salt-ledger`, and the laptop holds `~/films/salt-ledger`.

- **Real root, before any read.** This session runs in `~/films/salt-ledger`, a real folder on the laptop's disk with no link along the way. `/Volumes/Cut2/salt-ledger` is a real folder on the mounted drive. The store, `~/films/salt-ledger-takes/store`, resolves to itself on the laptop, outside both `--out` folders. The director confirms both candidates and the store before anything inside them is read.
- **Jobs.** One `pass3` generation since the checkpoint timed out. Its charge is unsettled with no stated cap, so exposure and usable are unknown. Nothing is resubmitted and no new spend starts.
- **Folders.** Status runs in each candidate with the same targets. The drive copy exits 0, everything current. The laptop copy exits 1, with shot `pass2` stale-source because its project retimes Mirek's refusal. The director recognizes the retime as today's edit and picks the laptop. Both `--out` trees stay as found.
- **Footage.** Verify on `dock/pass1/t4` version 2 reports `verified`, pin present, with a digest starting `5e1c`. Compare all 64 characters. The cut's working file for `pass1`, `dock_pass_final.mov`, hashes to `a907`. That proves only that its bytes differ, not why, so it is unknown footage. Verify on `dock/pass2/t2` version 1, the take made from the retimed prompt, reports `verified`, pin present, with a digest starting `c38b`.
- **Restart, in order.**
  1. `pass1` take: restore version 2 from the store to a new name.
  2. `pass2` frame binding: hash the frame `pass2` was built from and match it to its `frame_sha256` in the verified version 2 bytes.
  3. Recovery compile into the fresh folder `out-restart`, once item 2 is clear.
  4. `pass2` footage: hash the working file the cut uses for `pass2` and match it to its record, once item 3 is clear.
  5. Cut: relink `pass1` to the restored file, then export and inspect, once items 1 to 4 are clear.
- **Earlier cut, before any write.** The last export that passed is `salt-ledger_cut4.mov`. Its digest recorded when it passed is `7d2f9a41c06e8b35f1d47a90e2c6b813a5f04d7e9c21b68f3e0a95d4c7b12e60`. Read in full since the stop, it hashes to `7d2f9a41c06e8b35f1d47a90e2c6b813a5f04d7e9c21b68f3e0a95d4c7b12e60`. All 64 characters match, so its status is verified. The file stays as found.
- **Act, under one go-ahead.** The director approves items 1 to 5, the folder `out-restart` and the new file names. Items 1 to 4 run under step 6, item 5 under step 7.
  1. Version 2 is written to `dock_pass1_t4_v2.mov` and read back. Its whole-file hash is `5e1c`. `dock_pass_final.mov` stays as found.
  2. The `pass2` frame matches its `frame_sha256`.
  3. The compile writes every expected output into `out-restart`, and status there reports all of them current. The laptop's original `--out` stays as found, with `pass2` still stale-source.
  4. `dock_pass2_t2_v1.mov` hashes to `c38b` as a whole file, matching its record.
  5. The cut relinks `pass1` and exports to `salt-ledger_cut5.mov`. `salt-ledger_cut4.mov` stays untouched.
- **Kept apart: the unknown file.** The director also asks, in the same go-ahead, to keep `dock_pass_final.mov`. It is no one's parent and sits outside the list, so it waits for nothing and holds nothing up. A record claiming version 2 with `a907` gets `mismatch`. The entry named is intact and holds `5e1c`, so version 2 is taken. Version 3, with `a907`, saves and verifies. Its pin is absent, the cut does not use it, and approving it is the director's call.
- **Inspect the export.** In `salt-ledger_cut5.mov`, `pass1` sits at [312, 456) at 24 fps. Its last included frame is 455. It comes in at 13.000 s and goes out at 19.000 s, and its last frame starts at 18.958 s. It holds 144 frames. Both joins, at 13.000 s and at 19.000 s, are checked in picture and sound. Mirek's line crosses the second join and holds sync with no clipped word. The other shots are unchanged. Had any check failed, `salt-ledger_cut4.mov` would have stayed the cut in use, because it was verified. Had its hash differed, both files would have stayed as found, neither in use, with assembly held and no verified fallback reported.

## Done when

- One project root, its `--out` folder and one store are confirmed by real path before any local read.
- Every job is labelled with its charge or exposure, no request was submitted twice, and nothing was spent while usable was unknown.
- Every file and take has a state. Paperwork, partials and uninspected finals stayed unknown until their destination bytes were checked, and conflicts stayed quarantined in place.
- The restart is one ordered list with each parent above its child. Each item was held until clear, and pending checks are marked pending.
- Every write went to a new target that collides with nothing, and was read back against its digest. Originals, earlier versions, independent shots and the approved audio are untouched.
- The finished export itself was inspected, joins and audio included. The earlier cut stayed untouched, and it became the cut in use after a failure only when its step 6 status was verified. Otherwise both files were kept, assembly was held and no verified fallback was reported.
