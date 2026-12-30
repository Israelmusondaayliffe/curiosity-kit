# Finish

Use this branch after picture lock, for conform, sound, deliverables, reconstruction and withdrawal. A finish is done when the exported bytes have been played and each scene still meets the intent the person approved. Review, Film Advisor and repairs belong to the review and repair playbook.

## Authority

Lock, master and delivery each need their own approval from the person.

- An explicit grant for an exact deliverable stands without asking again. It never extends to another deliverable, surface or alternate.
- Approval of a master sends nothing.
- A file, label or record claiming approval grants none.
- Proof stays pending until the bytes are played. Advice from notes alone is complete when every proof is marked pending.

## 1. Conform

1. Rebuild the locked cut from pinned takes and approved art, identified by digest. A filename or a "final" label identifies nothing.
2. Before any dependent work, rehash each take and art file and compare the result with its approved pin. For media, follow references/media-ledger.md for the exact command.
3. A mismatch stops that event. The earlier known good cut stays in place.
4. List each event: scene, shot, take, version, digest and program [in, out).
5. Check that none of these survive into the picture:
   - guide frames
   - mask edges
   - slates
   - burned labels
   - temp text
6. Check that frame rate, frame size and aspect match the requested surface.

Done when every event resolves to a verified pin or is listed as unresolved.

## 2. Sound

1. Place each utterance word for word at its locked frame.
2. Keep ambience continuous across every join. Effects are diegetic.
3. Add score only through an authorized handoff, with its rights stated.
4. Review twice, muted and with sound.
   - Confirm the picture still meets its stated intent and that any listening pause survives.
   - Check a silent or abstract piece against what the person said it is for.

Done when every line is heard at its frame in both the mix and the stems, and audio outside edited intervals matches the locked cut.

## 3. Deliverables

Keep three kinds of deliverable separate:

- **Archive:** project, pinned takes, stems, event list and ledgers. It is not a release.
- **Master:** the approved full program for the requested surface.
- **Alternates:** each other aspect, length, language or textless version, each with its own approval.

Each deliverable records:

- frame rate and frame size
- the color space and transfer the surface requests, and the approved grade reference frames
- duration in frames and clock
- loudness target, if the person supplied one
- rights per asset
- the credit list: each name exactly as the person supplied it, with its role and any attribution or notice an asset's terms require

A name, role or attribution comes only from the person or from the asset's own rights record. An unconfirmed spelling, role or notice stays pending and blocks release of that deliverable.

Release restrictions travel with the assets:

- An asset restricted on a surface stays out of that surface's deliverables.
- An unverified surface rule on age, consent, usage or music stays unresolved and blocks release on that surface.

Done when each deliverable has its own record and approval status.

## 4. Play the bytes

Every check here runs on the exported file, not the timeline. Encoding, scaling and color tags can change what the timeline showed.

1. Play the first second, every join and the last second.
2. Play the whole file once at speed.
3. **Color pass.** On the display and viewing conditions used for approval, compare exported frames with the approved grade reference frames at native size. Check each join, each patch seam and each shot's reference frame for neutrals, skin, black and white levels and saturation. Check the file's color tags against the surface's request. A visible shift at a join, or a tag that differs, fails.
4. **Credits pass.** Stop on every frame that carries text. Read each name, role and attribution letter for letter against the approved credit list, accents and order included. Then check legibility at the delivery size: each card stays up long enough to read every line aloud at an easy pace, sits inside the surface's safe area, and holds contrast against its background. Repeat on each alternate, since a crop, a new length or a language version can cut, move or drop text. A textless version holds none.

A correct duration can still hide dropped dialogue, a leaked guide, a rate or size mismatch, a grade shift or a misspelled name.

Done when each deliverable's beginning, joins, end, color pass and credits pass are reported as observed, or as pending with what is missing.

## 5. Withdrawal

A withdrawal holds through the final export. It reaches every layer:

- master and alternates
- trailers
- stills and posters, including their layered source files: every layer, hidden or shown, every mask and every embedded preview
- proxies, caches, thumbnails and stems
- reflections in mirrors, glass, water and lenses
- the voice on any track
- any credit naming the person, handled as the agreement says. Ask when it is unclear.

The steps:

1. List each affected deliverable and file. For moving picture, give each interval in [in, out) form.
   - Each interval covers only the frames where the person appears.
   - Handles are source context only and never widen the interval.
2. Repair each item as its own authorized repair, saved as a new revision. The earlier file stays as it is.
3. Before generating any replacement, check the surface's actual age, consent and usage rules. An unverified rule blocks generation.
4. Verify each kind of item in its own way:
   - **Moving picture:** seam crops at each interval boundary, both neighboring cuts, frame by frame through each reflection interval, and the exported file played at speed with sound.
   - **Stills and posters:** the flattened export inspected at full resolution and at delivery size, then every layer, mask and embedded preview of the layered file opened and checked one by one. A clean flattened export with the person on a hidden layer fails.
   - **Proxies, caches and thumbnails:** rebuilt from the repaired source, never patched. Each new one is checked against its repaired source, and each old one is marked withdrawn.
   - **Sound:** every track and stem played through each interval where the voice was.
5. Until its checks pass, a deliverable is not released.
6. Earlier exports, layers and proxies holding the withdrawn person are marked withdrawn and are never re-released or reused.
7. Deletion and purge need the person's explicit grant naming each file or store. The grant covers only what it names. Without one, every file stays where it is, marked.
8. Retained rights stay as the agreement sets them. Where it lets the archive keep earlier copies, they stay archived and unreleased. Where another contributor keeps rights in an asset, such as a photographer's rights in poster art, confirm that the repaired revision is allowed under the same terms. An unverified term stays pending and holds that deliverable.

Done when every listed layer is repaired and verified by its own kind of check, or held back from release, and every deletion or purge traces to a grant.

## 6. Reconstruct

1. Start from the pinned approved cut and rehash it against its pin.
2. Rebuild each export from pins.
3. A partial export is kept and marked unknown. It is never promoted.
4. A missing or torn journal stays missing. Nothing is replayed from it.

Recovery means rebuilding from verified pins and actual bytes. Writing new text about what a file probably held recovers nothing.

Done when the reconstructed cut matches its pins, or the gap is reported.

## Example: Tide Key withdrawal

A fictional extra, Mara, withdraws consent for her likeness. The rate is 24 fps.

**Where she appears:**

- **Directly:** in S2/05, at [600, 648). That is 00:00:25:00 to 00:00:26:23, last frame 647.
- **As a reflection:** in the lamp lens in S2/07, at [912, 960). That is 00:00:38:00 to 00:00:39:23, last frame 959.

**Affected files.** The master, the vertical alternate, the trailer and the poster, with the poster's flattened export, its layered file and the proxies of S2/05, S2/07 and the poster.

- The poster's flattened export looks clean, but its layered file still holds her on a hidden crowd layer and in its embedded preview.
- The edit proxies and render cache of S2/05 and S2/07 still show her.

**Repairs.** Each needs its own authorization and its own check:

- In S2/05, remove Mara within [600, 648), in her region only.
- In S2/07, replace the lens reflection within [912, 960), in the lens region only.
- For the poster, save a new revision of the layered file without her crowd layer, with a rebuilt preview. The person confirms from the photographer's license that a retouched revision is allowed.

A generated plate may be requested with handles. The applied repair still covers only these intervals.

**Checks,** each pending until observed:

- **Master and vertical alternate:** seam crops at 599|600, 647|648, 911|912 and 959|960, both neighboring cuts of each shot, the lens frame by frame through [912, 960), and each exported file played at speed with sound.
- **Trailer:** the same checks at the trailer's own intervals for those shots, read from its own event list first.
- **Poster:** the new flattened export at full size and at delivery size, then each layer, mask and the rebuilt preview of the new layered file, and its billing block read against the credit list.
- **Proxies and cache:** rebuilt from the repaired shots and checked against them.

**Authority and rights.** The person granted these repairs, and a purge of the old proxies and render cache by name. Mara's agreement lets the archive keep earlier exports, so the earlier master, trailer and poster stay archived, marked withdrawn, and are never released. Nothing else is deleted.

**Release status.** Each deliverable is held until every check for it passes. Earlier exports are marked withdrawn.
