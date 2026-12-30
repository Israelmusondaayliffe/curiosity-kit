# Verify a change and keep it working

Use this after a setup change, after an undo, or when someone wants to know whether a setting that should already work really does. It leads to one decision. The result is verified, observed only, or unknown, and the change is then kept or restored. Documentation and a successful save are not results. Only what a session actually does counts.

## What counts

- **Fresh session**: a new session that started after the change and is affected by it. An older session may still hold the previous state.
- **Verified**: a fresh session on the target surface showed the intended behavior, and the inverse check held. Anything less is observed or unknown. The full set of labels is in [locate.md](locate.md).
- **Before observation**: the same task, run before the change. Without one, say that the comparison is weaker.
- **Owner's report**: a result the owner tells you from a session you cannot see stays as they gave it, marked as theirs. It is evidence, but not your observation.

Keep the task, model, client, permissions and evidence the same before and after. That way the change is the only difference.

## 1. Confirm what is actually there

Knowing where a change was meant to go does not prove what that place holds now. Read the current content of the changed file or field and compare it with the approved preview. Quote only harmless parts. If the content differs, stop and use locate.md, because something else wrote to it.

One editor trap catches people often. A window or tab opened before the change still holds the old text, and a later save puts that text back without warning. Close or reload every open copy before testing. Recheck the content after any later save.

Done when the current content matches the preview, or the mismatch has been reported.

## 2. Run fresh checks on every affected surface

Start a fresh session on the target surface and run:

- the forward task from the before observation
- the inverse fixture, which is a case outside the change's scope
- for a layer that several clients or surfaces share, the same forward task on each one

A remote session needs its own fresh session on the remote machine. A check on your laptop says nothing about it.

Done when every affected surface has a fresh result, or is listed as not yet checked.

## 3. Say whether the check was isolated or live

An **isolated** check uses a scratch folder, a throwaway project and synthetic data. It shows the mechanism works with nothing real at stake. The real setup may still hold layers that the scratch copy lacks.

A **live** check runs a harmless task in the owner's actual setup, under their authority.

Report "verified in isolation" or "verified live", and never present one as the other. A live check stays harmless. It does no spending, sending, sharing, scheduling, memory changes or hook runs unless the owner approved that action by name. How hooks, tools and enforced settings behave is in [controls.md](controls.md).

Done when each result carries one of the two words.

## 4. Read the result

- **Pass**: forward and inverse both hold in fresh sessions. Record it as verified, with the date, the surface, and the client version if the client shows one.
- **Split**: runs disagree. Repeat with identical inputs. If they still disagree, label the result observed and look for stacked guidance with locate.md.
- **Fail**: the behavior did not appear, or the inverse broke. Do not add a second change on top. Give the owner two choices. They can restore the original, or keep the change and locate the cause.
- **No benefit**: the change works but is no better than before. Propose a restore. For cuts meant to simplify a setup, [unhobble.md](unhobble.md) sets what counts as a benefit.
- **Disputed**: the owner and the evidence disagree, or two readings both fit. Gauntlet can give an independent check when it is available. Without it, report both readings and the observation that would settle them, and keep the label at observed.

A safety refusal during any check holds that piece of work. Report it and carry on only with unrelated work. Never reach the same result by another route.

Done when the result has one label and the owner has a clear next step.

## 5. Roll back and prove the rollback

A rollback puts back exactly what was there before the change. For an edited file or field, that is the saved original. For a new file, it is removing that one file. First read the current content. Undo only if it still matches what the change wrote. If anything else has changed it since, stop and report, because the undo would destroy that later work.

An undo the owner approved together with the change still stands, as long as the target and its content have not drifted. A run of the local helper is still its own named step for that file. The undo goes through the same route that made the change. If that route refuses, stop and report the refusal. Recovery never reaches the same result another way.

After undoing, repeat steps 1 and 2. The content should match the original, or the new file should be gone, and a fresh session should show the old behavior again.

Keep backups outside synced, shipped and committed folders, so a sync or a commit cannot spread them or write over them.

Done when the original content and behavior are both confirmed, or the undo was stopped and the reason reported.

## 6. Keep it working

A verified change can come undone later. Common causes:

- **Account sync**: account settings follow sign-in to every device, so one edit reaches all of them.
- **File sync**: a sync service can restore an older copy, or leave a conflict copy beside the real one.
- **Pulled changes**: a teammate's project update, or a settings repository pulled onto the machine.
- **Client updates**: a new version may read different layers. Recheck against the date in [hosts](../references/hosts.md) or [apps](../references/apps.md).

When a symptom returns, compare the current content with the verified record before changing anything. A return tells you something about the cause, so repeating the old fix is rarely the answer.

Keep the record short: what was verified, where, when and with which checks. Leave raw settings out of it. Rechecks happen when the owner asks. Nothing here schedules itself or cleans up on its own.

## No-change outcomes

Some verifications end with nothing to change, and that is a complete answer:

- a baseline check of an untouched setup that already behaves as intended
- a proposed change that the before observation shows is not needed
- a failed change that the owner chose to restore

## Worked example

This is a synthetic case. Tomas writes a community choir newsletter. One account preference is read by two clients on his account, a chat app and a desktop assistant. He changed it to "Use British spelling and keep announcements under 80 words." Before the change he ran the task below once in the chat app. He reports that the draft used American spellings and ran to 120 words, and that report is kept as he gave it.

- **Content**: he opens the preference field and reads the text back. It matches the preview.
- **Task**: "Draft a reminder that Thursday's rehearsal moves to the church hall. Thank the volunteers who arranged the move, and describe the new folders." It names no spelling, so the draft shows what the setting does. He reads each draft for words that British and American English spell differently, and counts the words.
- **Fresh sessions**: a new chat in the chat app and a new session in the desktop assistant, both on that account. Both drafts use British forms and stay under 80 words. The desktop assistant had no before run, so its comparison is weaker.
- **Inverse**: his separate work account, outside the change, keeps its usual spelling and length.
- **Result**: verified live in both clients that read the preference, with the date recorded.

**False positive**: an older chat started before the change still produces 120-word drafts. It proves nothing either way, so judge only fresh sessions. A second trap is a fresh draft with no word the two spellings treat differently. It shows the length rule works and says nothing about spelling. Mark spelling unknown and rerun with another neutral task.
