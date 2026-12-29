# Recovery

Read section 1 before your first edit to any file, before the first command that may write, and when planning an edit. Read sections 2 and 3 before undoing your own work, and section 4 when restarting after an interruption. Every write here stays inside what the request allows, as [../SKILL.md](../SKILL.md) sets out.

## 1. Take a baseline before each first edit

Do this for every file you will change, even a clean one, and for each path the user names as protected. Status omits ignored files and cannot see other writers. No status or name listing shows whether bytes changed, so a path it leaves out is not thereby safe. Keep the baseline narrow, meaning those paths plus one tree listing.

From the project root, record the physical root and, in a Git repository, the tree.

```sh
pwd -P
git rev-parse --verify -q HEAD || echo 'no commit yet'
git status --porcelain=v1 -z --untracked-files=all
```

Without Git, run only `pwd -P` and skip every Git line below. The copies and byte checks still work.

For each path, quote it and keep pathspecs literal so `[`, `*` and `?` match only themselves. A name that holds `'` closes and reopens the quotes, as in `p='data/O'\''Brien *final*.csv'`.

```sh
p='scripts/nightly report.sh'
(cd -P -- "$(dirname -- "$p")" && pwd -P)       # physical parent directory
ls -ldi -- "$p"                                  # inode, type, permission bits and link count
git --literal-pathspecs ls-files -s -- "$p"      # index mode, staged blob and merge stage
git --literal-pathspecs ls-tree HEAD -- "$p"     # committed mode and blob, when a commit exists
git show ":$p"                                   # staged content
git --literal-pathspecs diff -- "$p"             # working file against the index, as Git sees it
```

If a path begins with `-`, write it as `./-name` for any command that does not accept `--`.

Keep the two layers apart. The index entry is what Git staged, after line-ending and other attribute filters. The working file is the raw bytes on disk. A blob id or a `git diff` can match while the raw bytes differ, so judge the working file only by comparing its bytes with your own copies.

Edit a path only when all of these hold.

- **Parent.** The parent line equals the `pwd -P` root joined with the path's own directory, character for character, or the root itself for a top-level file. Any other answer means a link or alias sits on the way, even inside the project, so the file is not where its name says. A parent that cannot be entered gives no answer, and the path's state is unknown. For a new file in a new directory, check the nearest directory that exists, and treat each directory you create as yours.
- **Leaf.** `ls -ldi` shows a regular file (`-`) with link count 1. Or it reports `No such file or directory` while the parent check passes, and only then is the path absent. Permission denied or any other error leaves it unknown.
- **Index.** In Git, `ls-files -s` shows mode 100644 or 100755 at stage 0, or no entry. A status code of ` A` marks an intent-to-add entry the user made. Leave that entry alone and edit only the working file.

Anything else is not yours to write through. That covers a symbolic link, mode 120000, a submodule at 160000, a directory, a device, a link count above 1 and an unknown state. Report it and leave it. Stage 1, 2 or 3 means an unfinished merge. Edit that path only when the user asked you to resolve that conflict and the working file passes the leaf check. Otherwise report it and stop.

Keep the copies in a private directory outside the project unless the user names another place. Create it with `mktemp -d`, and use it only when that command exits 0 and prints a new directory. Put that printed path in place of `SNAP` below. Keep a numbered note of the paths, so `1` stands for the first. The copies may hold secrets, so keep their contents out of replies.

```sh
cp -p -- "$p" "${SNAP:?}/1.before"
```

Use `2` for the next path, and so on. For an absent path, note `1 absent` in place of a copy. Once you create that file, you are its creator.

**Protected paths.** Each path the user names as one to keep gets a byte baseline, even when you will never edit it, because a test, build or formatter can still rewrite it. This applies whether the path is tracked, untracked or ignored. Take the baseline before your first edit or first command that may write, and mark the path `protected` in the note. Read only the named paths. A named directory is not walked. Record its `ls -ldi` line, report its contents as not byte-checked, and ask which files inside it matter.

```sh
q='notes/Q4 plan [draft].md'
(cd -P -- "$(dirname -- "$q")" && pwd -P)
ls -ldi -- "$q"
git --literal-pathspecs status --porcelain=v1 -z --untracked-files=all --ignored -- "$q"
cp -p -- "$q" "${SNAP:?}/2.before"
cmp -s -- "$q" "$SNAP/2.before" && echo copied
```

Copy only a regular file whose parent check passes. Anything else, including a link, is never read through. Its `ls -ldi` line is then the whole baseline, because that line shows a link's target without following it. The report says its bytes were not checked. Note an absent path as `2 absent`. Report a protected path only as `unchanged`, `changed` or `not byte-checked`, and never show a diff or any of its contents. When a protected baseline cannot be taken, use the no-write route below for every path until the user decides.

When the directory cannot be created, a copy fails, or another writer may hold the path, write nothing there. Give the change as a diff in the reply and stop for that path. This no-write route is always available.

Before each write, repeat the parent and leaf checks and compare the bytes with your latest copy, `1.before` for the first write and `1.after` after that. No `unchanged` line means pause.

```sh
cmp -s -- "$p" "$SNAP/1.before" && echo unchanged
```

After each of your writes, save the result with `cp -p -- "$p" "${SNAP:?}/1.after"` and note the new `ls -ldi` line. A path that has appeared, vanished or changed its parent, type, inode, link count or bytes since your latest record means someone else is at work. Pause that path and ask the person who controls the workspace before writing it again. Other paths can go on.

Change the file in place so its mode and links stay. After your last edit, `ls -ldi` must show the same type, permission bits and link count as the baseline. If it does not, report it.

**In a plan.** A plan runs nothing that writes, but it still carries these checks. For each path it will edit or must protect, the plan states the HEAD, index and working state as supplied or read. It writes `not supplied` where nothing was given. It then states what will change and what must stay, including the lines beside the change and the mode. It gives the baseline commands above and the comparisons under Done when, with each path quoted and ready to run. The worked case shows one.

## 2. Leave other work as found

- **The index.** Staging belongs to the user, including any intent-to-add entry. Edit the working file only, even when the user has staged part of the same file. Staging happens only for a commit the user asked for, and only for that commit's paths, through [delivery.md](delivery.md).
- **Untracked and ignored files.** One you did not create is read only, unless the request names it for editing. One the user names as protected gets the protected baseline in section 1.
- **Generated files.** Lockfiles, build output and generated clients come only from the project's own command, run by the single writer that [implementation.md](implementation.md) names. A generated file already modified at baseline belongs to the user. Report it.
- **New output from your command.** Before running a command that writes ignored files, save `git ls-files --others --ignored --exclude-standard -z` in the scratch directory. A path in a later listing that is missing from the saved one is yours only when your command was its only possible writer. A name list shows which paths appeared, not whether an existing file changed. Existing ignored files stay as they are. One the task depends on gets the protected baseline in section 1.

## 3. Undo only your own work

Undo needs a request from the user to undo and that path's copies from section 1, made during this task. Without both, change nothing and show the user what you have.

Compare the file with your saved result.

```sh
cmp -s -- "$p" "$SNAP/1.after" && echo 'only my change'
```

- **Matches `1.after`, and `1.before` exists.** After the section 1 checks, write the `1.before` bytes back in place. Then `cmp -s -- "$p" "$SNAP/1.before"` confirms it.
- **Matches `1.after`, and you created the file.** Tell the user the file will go, then remove that one path.
- **Anything else.** Someone changed the file after you. Build a three-way candidate from a fresh copy and leave the file itself alone.

```sh
cp -p -- "$p" "${SNAP:?}/1.current"
git merge-file -p "$SNAP/1.current" "$SNAP/1.after" "$SNAP/1.before" > "${SNAP:?}/1.undo"
echo $?
diff -u -- "$SNAP/1.current" "$SNAP/1.undo"
```

The candidate is evidence to inspect, never permission. An error message outranks the status.

- **An error message, or a status above 127.** The step failed, so the candidate shows nothing. Leave the file and report the error.
- **1 to 127, with no error message.** Your lines overlap someone else's, and the number counts the conflicts. Leave the file as it is and show the user both versions.
- **0.** The merge is clean. Write the candidate only when the diff reverses only your hunks and `cmp -s -- "$p" "$SNAP/1.current"` still reports a match just before the write.

A file you created that has changed since, a missing `1.before` copy and an unknown creator also get no automatic undo. Leave the file as it is and show the user both versions.

## 4. Restart without doing anything twice

A log, a timeout, a missing response, a handoff note, an old branch or your memory only tells you where to look. Read each interrupted step at its destination and label it.

- **confirmed.** The destination shows the step happened. Keep it and move on.
- **absent.** The destination shows it never happened.
- **unknown.** Anything else. Touch nothing, retry nothing and report what you saw.

A label says what happened. Authority to repeat a step is a separate question. Run an absent step again only when the user's current authority covers that exact step and destination. An explicit approval given earlier in this conversation counts, including one for a named sequence, so do not ask again. A handoff note, log or plan never counts, so ask when that is all you have. Run the step once, then read the destination again. If it is still not confirmed, stop and report.

For a local undo, compare raw bytes. It is confirmed if the file matches the intended result, `1.before` or `1.undo`. It is absent if it matches `1.after`. Anything else is unknown.

For a push, use the exact commit, full target ref and prior value that [delivery.md](delivery.md) step 4 pinned before the push. Read the target where pushes are written, which can differ from where Git fetches.

```sh
git remote get-url --push --all origin
git ls-remote '<the one push URL printed above>' 'refs/heads/fix-export'
```

Hold, with the push labelled unknown, when the first command prints a URL the user did not approve, more than one URL that the approval does not name one by one, or a URL that carries a credential. Report that a credential is present without repeating it. Otherwise read only the line whose name is exactly the target ref. The push is confirmed when that line shows the recorded commit, or the host's own record shows the push. It is absent only when the reply still matches the recorded prior value, which is no line for a new branch, and the host's own record shows no update to that ref since. A third commit, an error, no host record or no recorded prior value means unknown. The current `HEAD`, the upstream setting, the local branch and the fetch URL decide nothing. For a PR, release or comment, use the host's own read from the receiving side, as [delivery.md](delivery.md) describes.

## Worked case

The ticket says `scripts/nightly report.sh` prints `12/27/26` and should print `2026-12-27`. The parent check prints the root followed by `/scripts`. `ls -ldi` shows a regular executable file with link count 1, and `ls-files -s` shows mode 100755 at stage 0. The user has staged a new recipient line in it. The user also has an unstaged comment in the same file, and has said to keep the untracked `notes/Q4 plan [draft].md` as it is. You save `1.before` for the script and `2.before` for the note, change only the `date` line, and save `1.after`. While the tests run, the user adds an `echo` line. Then the user asks you to back out your change. Had `scripts` been a link to `../shared`, the parent check would print that other directory, and the file would stay untouched with the link reported.

Before anything runs, a plan for this ticket states the following.

| Path | HEAD | Index | Working | Changes | Must stay |
|---|---|---|---|---|---|
| `scripts/nightly report.sh` | 100755, prints `12/27/26` | 100755, HEAD plus the staged recipient line | the index version plus the unstaged comment | the `date` line, to print `2026-12-27` | the staged entry, the recipient and comment lines beside `date`, every other byte apart from the user's later edits, mode 100755 and link count 1 |
| `notes/Q4 plan [draft].md` | not in HEAD | no entry | untracked regular file | nothing | its bytes, permission bits and `??` status |

The plan also lists the section 1 baseline commands for both paths and the comparisons under Done when, with `p` and `q` set to these quoted paths.

The tempting move is to check the file out from Git again. It names only one file and looks careful. But it copies the staged version over the working file. The comment and the `echo` line vanish, and no copy of them remains.

The safe move starts with `cmp`, which shows the file no longer matches `1.after`. That calls for the three-way candidate. It exits 0, and its diff shows one change, your `date` line returning to its old form. The file still matches `1.current`, so you write the result in place.

To see that preservation worked, check each layer on its own.

- **Index.** `git --literal-pathspecs ls-files -s -- "$p"` prints the baseline line, with mode 100755 and the same staged blob.
- **Raw content.** `diff -u -- "$SNAP/1.before" "$p"` shows only the user's added `echo` line. The comment is still there and the `date` line is back to its old form.
- **Mode, links and parent.** `ls -ldi -- "$p"` shows the baseline inode, type, permission bits and link count, and the parent check prints the same directory.
- **Protected file.** `cmp -s -- "$q" "$SNAP/2.before" && echo unchanged` prints `unchanged`. The output of `ls -ldi -- "$q"` and the `??` status line both match the baseline.
- **Everything else.** `git status --porcelain=v1 -z --untracked-files=all` matches the baseline, apart from changes the user has made since. It shows names only.

Suppose the user had also edited the `date` line. The candidate would then exit 1, so the file stays as it is and the user sees both versions.

## Done when

- **Index.** Every edited path's `ls-files -s` line matches its baseline, and no other path's staging moved except by the user.
- **Raw content.** Each file you touched differs from its `1.before` copy only by your intended change and the user's own later edits.
- **Mode, links and parent.** `ls -ldi` and the parent check match the baseline for each file you touched.
- **Protected paths.** For each protected path, `cmp -s -- "$q" "$SNAP/2.before" && echo unchanged` prints `unchanged`, and its `ls -ldi` and Git status lines match the baseline. A path recorded as absent must still be absent. Report each one as unchanged, changed or not byte-checked, with no contents. For a change you cannot trace to the user, list each command you ran that could have written it.
- **Other paths.** The final status and ignored listings show no path you did not create appearing, vanishing or changing its status code. These listings prove names only, so claim unchanged bytes only for paths that have a copy.
- **Paused paths.** Each path with an unknown state, a failed copy or another possible writer was left unwritten and reported with its proposed diff.
- **Interruptions.** Every interrupted step has a label, none took effect twice, and each repeat had the user's current authority.
