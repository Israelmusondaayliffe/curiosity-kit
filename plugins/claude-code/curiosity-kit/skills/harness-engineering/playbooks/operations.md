# Operations

Use this guide for setting changes the one-line helper route cannot handle. These are a file that does not exist yet, a section of several lines, a field inside an app or website, and a plan that touches several places and may be interrupted. For one exact line in an existing local file, use [change.md](change.md). Everything here is done by hand. Working by hand gives no automatic redaction and no write guarantee, so the checks below are what keep the work safe.

## Decide the route

- **One line in an existing local file, using the helper:** use [change.md](change.md).
- **A missing file, a section, an app field, or more than one target:** use this guide.
- **Already working:** if the user's goal is already met where it counts, say so and change nothing. [locate.md](locate.md) finds which setting actually applies.
- **Stopped route:** a route that stopped stays stopped. If the helper refused or a check here failed, that target waits until the cause is fixed or the user drops it. Doing the same edit by hand is not a second attempt. Other targets in the plan can still go ahead.
- **Credentials:** a field that holds a password, key or token is out of scope. Stop that target and suggest a credential-safe place instead.

## Map each target

The user may keep a private plan log. This guide says what to record if they do, and never assumes a log or any entry in it exists. Each target has a nickname, such as "project file". The conversation uses only the nickname and never repeats the target's location or its contents.

For each target, the user finds out today:

- the owner, meaning which account, machine or project holds it
- the surfaces it reaches, such as web and desktop for an account field
- the supported way to change it, taken from the client itself or from first-party help ([../references/hosts.md](../references/hosts.md), [../references/apps.md](../references/apps.md))
- its real location, opened fresh in the client or file browser, not taken from memory, an old note or a guess

The user opens the files and fields. Ask for yes or no answers and for short harmless excerpts they choose. They remove names, keys and private paths before pasting anything. Raw settings never pass through the agent.

Saved content shows only what one file or field held. A backup, an after copy or a pasted excerpt cannot show that a setting is shared across surfaces, or that one client can read another client's files or account. Those stay documented or unknown until a fresh session on each surface shows them. When you reason only from records the user supplied, add no product claims they do not contain. Offer any other explanation as a check to run, such as "if desktop reads this field, a new desktop chat will show the change."

Stop a target when any of these is true:

- its location is unknown, or it is a shortcut, alias or link
- the change needs a mode the client does not offer, or the client marks the setting as managed or locked
- something else could write to it during the change, such as sync, a teammate, a scheduled job or another agent
- the user cannot see its whole current contents

## Check the route fits

- **New file:** the user needs a trusted way to create it only if nothing is there, such as the client's own new-file command that refuses or warns when a file already exists. Without one, stop.
- **Section:** its heading appears exactly once, as a plain heading, outside any code block, quote or list. The section ends at the next heading of the same or higher level. If the heading repeats, sits inside a fenced block, or the end is unclear because of nested headings, stop.
- **Setting of several lines:** change it only in the client's own editor, and only where reopening that editor shows the whole saved text unchanged. Otherwise hold the target and keep its proposal for later.
- **One-line app field:** use the client's own field and save button.

## Make one proposal

Before anything is copied, show one proposal for the whole plan. For each target, show its nickname, owner and route, the exact new text, and how undo would work. For a section, show exactly which lines go and which arrive. Name the stages it covers: back up, build the after copy, compare, apply, read back and, if a log is kept, log. Where the client has its own preview or confirm screen, use that too. Offer only settings the client actually has.

Each proposed new text must itself carry every duty that still applies to what it governs. That includes each separate duty and each independent check in the original. It also includes any separate review the user requires elsewhere, such as in another file or an earlier instruction. A required review stays a line of its own, apart from the approval, because approving a change is not reviewing it. This holds for a shortening or simplification too. Merging two duties, dropping one because it looks repeated, or leaving one only in a comment or in the proposal's notes changes the setting. Quoted wording stays exactly as written.

When the new text removes work, such as a step, a check or a review, the proposal also says how the cut will be judged. Compare the actual outputs before and after, side by side, on the same task, with one example that should pass and one that should be caught. Measure the effort saved rather than estimate it. Keep the cut only when both examples give their expected results and the saving is real. Otherwise change nothing, or restore under Undo selectively with the user's approval. [unhobble.md](unhobble.md) covers testing a cut.

The user approves once, under a name they choose, such as "group style-dec". That name covers only the listed targets and stages. It does not cover trusting hooks, spending money, sharing outside the account, scheduling, deleting stored memory or handling credentials. Each of those needs its own decision ([controls.md](controls.md) covers hooks and enforcement). A confirmed decision stays confirmed unless its target, its source or its scope changes.

## Secure the original

After approval, every target gets one of three labels:

- **Backed up.** For a file or section, the user copies the whole file to a private folder only they can read. That folder sits outside any synced, shipped or committed folder. They reopen the copy and confirm it matches the original. For an app field, they save the whole current text in a private file that is not synced and compare it with the field.
- **Proven absent.** For a new file, the user confirms in the client or file browser that nothing exists at that exact location.
- **Unknown.** Anything else. An unknown target does not change.

## Preview the after copy

The user makes a second private copy of the backup and applies only the approved change to it. This after copy is the whole file or field exactly as it should look when the work is done. For a new file, it is the approved text.

In their own view, the user compares the after copy with the backup, including blank lines and the end of the file. The only difference must be the approved change. Any other difference stops that target. They also note the file's identity: its name, its real location, and that it is the file the client actually uses, not a copy or a replacement.

A prepared edit is only a draft. Nothing counts as applied until it is saved and read back.

## Apply one target at a time

1. **Check the whole current state.** Confirm the right account, machine and project, and the same real location. Compare the whole current file or field with the after copy first, then with the backup.
   - **Matches the after copy:** it already holds the approved result. Note that in the log, if there is one, and move on. Matching text does not show who wrote it, so it grants no authority, including for undo.
   - **Matches the backup, or still absent:** the backup still holds the current original, or nothing is there yet. Go on.
   - **Matches neither:** drifted. Stop, keep every edit in it, and take the drift route in Resume after an interruption.
   - **Cannot be seen in full:** unknown. Stop without writing.
2. **Change only what was approved.**
   - **New file:** create it with the trusted create method.
   - **Section:** replace only the approved lines.
   - **App field:** paste the exact text and save with the client's own button.
3. **Read back.** Close and reopen the file, or reload the app and reopen the field. Compare the whole saved result with the after copy. A match means **applied**. A mismatch is drifted. Stop, do not save again, and take the drift route in Resume after an interruption.
4. **Log it now,** if the user keeps a log, before touching the next target. Record what was done and whether this run created a file. A log helps a resume find its place. The live check in step 1 is what keeps it safe.

Applied is not verified. A setting can be eligible and still not be loaded. Prove each surface in a fresh session with [verify.md](verify.md). Change a setting documented as shared once, and check it in a fresh session on every surface it is meant to reach.

## Resume after an interruption

If the user kept a log, read it first. A log can be missing, partial or wrong, so treat any target it does not list as unrecorded. Then check every target live, exactly as in step 1. When a log and a target disagree, the target wins. A log says where to look, never what to redo. Saved steps are never replayed.

- **Matches the after copy:** done. Do not apply it again. Go on to verification. Unless a log entry shows this run saved it, record who wrote it as unknown.
- **Matches the backup, or still absent:** not started. Continue at step 1 only if the approval still covers it and it still has one writer.
- **Matches neither:** drifted. Take the drift route below.
- **Cannot be seen in full:** unknown. It waits.

**Drift route.** A drifted target keeps everything in it, including anyone else's edits. Its old approval, backup and after copy no longer cover it. Any recovery plan for it includes all of these, in this order, for that target alone:

1. A fresh proposal built from its current contents, under Make one proposal.
2. The user's permission for that proposal.
3. A new backup of the current contents, reopened to confirm it matches them exactly. Every older backup stays where it is.
4. A new after copy made from the new backup and compared with it, as in Preview the after copy.
5. Step 1 of Apply one target at a time, using the new backup and after copy.

## Undo selectively

Undo covers one named target, and only with the user's specific approval for that undo. The whole current file or field must still match the after copy exactly, at the same real location. Only then does the user restore by hand the backup taken just before this run's change, and compare the result with that backup.

If anything else has changed since, even far from the edited lines, the target has drifted. Do not restore over it. Show the user what differs and take the drift route, with a narrow proposal that takes back only this run's change and keeps the later one.

Remove a created file only when a log entry made at the time shows this run created it at a proven absent location, it still matches its after copy exactly, and the user asks. Without such an entry, leave the file in place. Delete private copies only when the user says so. Nothing is cleaned up automatically.

## Worked example

Ana wants shorter, plainer replies everywhere she works. Her plan has three targets:

- **A.** The account-wide instructions field of her chat app. Its help pages say web and desktop share the field. That is documented, not yet observed.
- **B.** A new project instructions file in her "garden-planner" project, which has none.
- **C.** A six-line "Reviews" section in her machine-wide coding agent file.

The routes fit. Reopening A's editor shows the whole saved text. Her editor's new-file command warns when a file exists. "Reviews" appears once, as a plain heading outside any code block. Nothing else writes to the three targets this evening. Her proposed Reviews lines are shorter but keep each duty the old six held on a line of its own, including a separate review that another of her files requires, kept apart from her approval. She approves the proposal as "group plain-dec".

Only then does she secure the originals. She saves A's text to a private file that is not synced and compares it with the field, confirms B's location is empty, and copies C's whole file to a private folder outside the project. She builds an after copy for each and compares them privately. Only the approved lines differ.

A's current text still matches its backup, so she saves A, reloads the app and reopens the field. It matches the after copy. She logs it, confirms B's location is still empty, creates B, and her laptop runs out of power before the log records B.

The next morning she checks each target whole:

- **A** matches its after copy. She does not save it again.
- **B** holds the new text plus "Use metric units", which a teammate pushed overnight. It matches neither the after copy nor absence, so it has drifted. Ana keeps the teammate's line and takes the drift route for B alone. She approves a fresh proposal built from B as it now stands, saves a new backup of B, reopens it to confirm it matches B exactly, and keeps her earlier records. She makes a new after copy from that backup, compares the two, and only then starts again at step 1. Removing B is no longer an option for undo.
- **C** first gets a whole-file comparison, not just a look at the section. The whole file matches the backup, so nothing has started. She replaces only the Reviews section, closes and reopens the file, and compares the whole file with the after copy. It matches.

She then opens a new chat on web, a new chat on desktop and a new project session, and checks the reply style in each. Her saved copy of A cannot show that desktop reads the same field, so only the desktop chat can.

**False positive.** Right after saving A, a desktop chat she already had open replied briefly once, and she nearly called A verified. That chat started before the change, so its reply proves nothing about the setting. The remedy is a new conversation on each surface, asking something the old instructions would have answered at length.

A week later Ana approves undoing C alone. The whole file no longer matches the after copy, because a tool added a line at the end since. Restoring the backup would erase that line, so she does not. C has drifted, so she takes the drift route: a narrow proposal that puts back only the old Reviews lines and keeps the new one, her approval, a new backup of the current file checked against it, her older backup kept, and a new after copy compared with it, before she starts again at step 1. A and B stay as they are.
