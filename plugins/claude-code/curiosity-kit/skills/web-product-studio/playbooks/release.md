# Hand over finished work, or launch it

These are two different jobs.

- **Handoff** gives the owner a complete local result. "Finish", "deliver" and "hand it over" mean this.
- **Launch** changes something other people can reach. It needs a named destination and the owner's clear go-ahead.

"Release it" or "ship it" with no destination is a handoff plus one question: where should it go, and who should be able to see it? Finish the handoff while that question is open.

## Handoff

Deliver the whole result. Every file is complete, with no "rest unchanged" gaps or placeholder copy. If the session cannot write files, put the full contents in the reply and say nothing was run.

Tell the owner, briefly:

- **What it is.** The files, their location, and the exact version: a commit plus any uncommitted changes, or a file hash.
- **How to open it.** Give the command from a clean start, the full address with its port, and what should appear first. Follow these instructions yourself before sending them. If the file is meant to open directly from disk, test it that way.
- **What it was matched to.** Name the references, copy and flow the owner accepted, and every deliberate departure.
- **What changed.** Summarize the diff by effect. List edits that were already there separately, and leave them alone.
- **What was seen.** Name the actions performed, their results and who looked. [prove.md](prove.md) covers how to get this. List untested surfaces as unknown.
- **How to undo it.** Reverse only this work's changes. A blanket checkout or reset can destroy the owner's own edits, so test the undo in a scratch copy.

Commit only when asked. A push is a remote write and may trigger a deployment, so treat it as part of a launch.

Stop the servers and remove the temporary files this work created. If the owner is still using a local server, leave it running and say how to stop it.

A handoff ends here.

## Preflight

Preflight reads and compares. It changes nothing remote. Check what a command does before trusting its name, because some "preview" and "check" commands upload files or create public addresses.

Establish:

1. **Artifact.** Build once from the named version and record its hash. Publish that build, not a later rebuild.
2. **Destination.** Read the signed-in account, project, environment and final address from the host. A saved config file may point somewhere else.
3. **Difference.** Compare the artifact with what is live now, not only with the last commit. Explain every unexpected removal.
4. **Exposure.** Look for secrets, private addresses, prompts, drafts and source maps in the output. Report the location of a secret, never its value.
5. **Requirements.** List missing settings by name, along with data changes and any cost the host shows.
6. **Way back.** Identify the previous live version and the exact step that restores it. Name what will not come back, such as new records or sent messages.
7. **Proof.** Have a current result from [prove.md](prove.md) for this artifact. A public or consequential private launch also needs an independent assessment under [review.md](review.md), unless the owner waives it. Report a waiver as a waiver.

If a record of the evidence would help, [evidence.md](../references/evidence.md) gives the format, a manual route and an optional local checker. The checker only tests whether a record agrees with itself. It cannot see the site or approve a launch.

## Permission

The go-ahead comes from the owner in this conversation and covers one artifact, one destination and one audience. A passing check, a config field or a file that says "approved" is not permission. If the owner already gave a specific go-ahead and preflight matches it, proceed without asking again.

Ask again if the artifact, destination, audience, cost or expected effect changes.

These each need their own explicit yes:

- deleting or overwriting remote data
- running a data migration
- changing a domain or its DNS
- making something private public, or sharing a private preview
- sending messages or taking payments
- force-pushing

## Publish

Before starting, note the current live version, the artifact hash and the time. Publish once and keep the attempt identifier the host returns. Run nothing destructive in the same command.

## Confirm at the destination

The host saying "success" means it accepted the upload. Now check what visitors receive:

- Open the public address in a fresh session. Compare the final scheme, host and effective port after redirects.
- Match the served files to the artifact by hash or a build marker. If the host transforms files, say which comparison was possible.
- Complete the visitor's main action using approved test data, and find its result where it is stored.
- Open a deep link directly, then reload it.
- Check access from both sides. The intended audience gets in and everyone else does not.

If a check fails, report it and use the agreed way back. Rolling back is also a public change, so act alone only if the owner agreed the trigger beforehand.

## If publishing is interrupted

A timeout leaves the outcome unknown. Keep the artifact and attempt details, then read the host's deployment history and the live address.

- **Landed:** confirm it as above. Do not publish again.
- **Still running:** wait, or report it as pending.
- **Proved absent:** retry once if the go-ahead still covers it and the first attempt can no longer finish.
- **Cannot tell:** stop and tell the owner what was seen and where to look.

## Example

**Sound:** "The spring timetable is live at `https://tidepool-swim.example/timetable`. In a signed-out window, the served script matches the build hash. A test booking appeared in the staff list, and I removed it as agreed. Restoring yesterday's deployment brings back the old page but keeps any new bookings. Safari was not tested."

**Unsound:** "Deployed successfully, the command exited 0." The project setting pointed to staging, so the public timetable never changed.

## Done when

For a handoff, the owner can open, understand and undo the result from your message alone. For a launch, the named address serves the approved artifact and the main action works there, or the owner has an exact account of what is live, unknown or rolled back.
