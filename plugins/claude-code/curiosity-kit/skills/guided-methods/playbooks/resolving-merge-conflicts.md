# Resolve merge conflicts

Use this when a merge, rebase, cherry-pick, revert, stash apply or similar command has stopped with unmerged paths.

## What needs the person's yes

Reading state and explaining a resolution change nothing. Status commands here use `git --no-optional-locks` so they do not refresh the index. Each of these needs a yes from the person:

- writing a backup outside the repository, to a place they accept
- editing files to resolve the conflicts they name
- staging or removing the paths they name
- running tests or builds, which can write files
- continuing, aborting, committing, resetting, dropping a stash, pushing or creating a branch

A yes covers what it names until that work is done. Ask again only when the paths or the content differ from what was shown. Unrelated staged and unstaged work, untracked and ignored files, and stash entries stay as they are.

## 1. Read the operation

```sh
git --no-optional-locks status
git rev-parse -q --verify MERGE_HEAD
git rev-parse -q --verify CHERRY_PICK_HEAD
git rev-parse -q --verify REVERT_HEAD
git rev-parse -q --verify REBASE_HEAD
ls -d "$(git rev-parse --git-path rebase-merge)" "$(git rev-parse --git-path rebase-apply)"
git stash list
```

Each `rev-parse` prints a hash only when that ref exists. `ls` reports a missing folder as an error, which only means it is absent. A rebase or `git am` leaves one of those folders. Write down only what actually printed. When none of the refs or folders exists, the cause may be a stash apply, a squash merge, `git checkout -m` or `git apply --3way`. Ask the person which command they ran rather than guess.

Write down the start point as hashes, which allows a later rollback without a new branch. `git rev-parse HEAD` gives the current commit. For a rebase, the original branch tip is in `orig-head` inside the rebase folder, readable with `cat "$(git rev-parse --git-path rebase-merge/orig-head)"` or the same path under `rebase-apply`.

Done when the operation, the commit on each side and the start hashes are written down, or each gap is named.

## 2. Record and back up

Read-only record:

```sh
git ls-files -u
git diff --cached --raw
git --no-optional-locks status --porcelain=v1 --untracked-files=all
```

`git ls-files -u` lists every unmerged stage with its blob hash. `git diff --cached --raw` lists the staged content of other paths by hash, so a later comparison proves content and not only names. For each modified file outside the conflicts, `git hash-object -- 'path'` prints a hash of its current content without writing anything. Keep this output in the reply, or beside the backup.

The record holds no copy of unstaged edits or untracked files. For a complete current backup of the index, operation state, stash, unrelated work and untracked and ignored files, copy the whole repository folder in one command once the person agrees. Set `dest` to an empty folder they name, or let `mktemp` make one:

```sh
top=$(git rev-parse --show-toplevel) && dest=$(mktemp -d) && cp -a -- "$top" "$dest/" && echo "complete: $dest"
```

The copy has no per-file loop, so spaces, quotes, newlines and leading dashes in names come through unchanged and symlinks stay links. Each part runs only after the one before it succeeds. When `complete:` does not print, the backup is partial or missing. Say so and keep the operation paused. To confirm it, run `git --no-optional-locks -C "$dest/$(basename "$top")" status --porcelain=v1` and compare it with the original. When `git rev-parse --absolute-git-dir` prints a folder outside the top level, as in a linked worktree or a submodule, the copy lacks the index and operation state. Name that gap. Copying that folder too needs its own yes.

Git prints a name holding quotes, backslashes, tabs, newlines or unusual bytes inside double quotes with escapes. In commands, pass the real name in single quotes, never the printed form.

Done when the record is kept and the backup printed `complete:` with matching status, or the person declined the backup and that is written down.

## 3. Read each conflicted path

Set `f` to one path from `git ls-files -u`, as in `f='invoice.py'`. Then `git ls-files -u -- "$f"` shows which stages exist. Stage 1 is the base, stage 2 is ours and stage 3 is theirs.

- No stage 1: both sides added the file.
- No stage 2: ours deleted or renamed it.
- No stage 3: theirs deleted or renamed it.

Read each stage that exists with `git show ":1:$f"`, `git show ":2:$f"` or `git show ":3:$f"`. An error for a missing stage is the answer. When `git merge-base --all HEAD MERGE_HEAD` prints more than one hash, stage 1 is a merged base that no single commit holds.

Markers do not prove a conflict or its end. Renames, deletions, binary files, mode changes, symlinks (mode 120000), submodules (mode 160000) and resolutions that rerere filled in can all leave a path unmerged with no markers. A rename can put the other side's content at a different path, which `git status` names. With `rerere.autoUpdate`, a recorded resolution can already be staged, so read `git diff --cached -- "$f"` for any path in the record that is no longer unmerged.

To learn why each side changed the path, use the refs from step 1:

- **Merge:** `git log --oneline --left-right HEAD...MERGE_HEAD -- "$f"`, where `<` is ours and `>` is theirs.
- **Rebase:** `git show REBASE_HEAD -- "$f"` for the commit being replayed and `git log --oneline 'REBASE_HEAD^..HEAD' -- "$f"` for the side it lands on.
- **Cherry-pick:** the same two commands with `CHERRY_PICK_HEAD`.
- **Revert:** `git show REVERT_HEAD -- "$f"` for the change being undone and `git log --oneline REVERT_HEAD..HEAD -- "$f"` for the later work it meets.
- **Stash apply:** `git diff 'stash@{0}^1' 'stash@{0}' -- "$f"`, using the entry that was applied.

When a ref is absent, skip its command and ask the person for that side's intent. In a rebase, ours is the branch being rebased onto and theirs is the commit being replayed. Write branch names in notes.

Done when each path has one sentence of intent for each existing side, or an open question.

## 4. Resolve and stage

- **Markers:** edit inside them, keep both intents and remove the markers. Lines outside stay as they are.
- **No markers:** take one whole side with `git checkout --ours -- "$f"` or `git checkout --theirs -- "$f"`, which fails when that stage is absent. For a symlink or submodule, settle the target with the person.
- **One side deleted:** keep the file with `git add -- "$f"` or accept the deletion with `git rm -- "$f"`. `git rm` also deletes the working file, so use it once the backup exists or the person confirms nothing in the file is needed.

Before staging, compare the working file with each side separately. The plain `git diff -- "$f"` on an unmerged path is a combined diff that hides hunks where the result matches one side.

```sh
git diff --ours -- "$f"
git diff --theirs -- "$f"
git diff ":1:$f" ":3:$f"
```

Against ours, every hunk should be either theirs' change, which the third command shows, or the resolution of a conflict. A hunk that is neither came from outside the operation, such as an editor reformatting on save. Show it and stage nothing for that path until the person decides.

Done when each named path is staged by name, or held with its reason.

## 5. Check before continuing

1. `git ls-files -u` prints nothing.
2. `git diff --check` reports no leftover markers, and this finds none in each resolved file:

```sh
grep -n -E '^(<<<<<<<|[|]{7}|=======|>>>>>>>)( |$)' -- "$f"
```

   A `conflict-marker-size` attribute makes markers longer, and a real `=======` line can exist, so read each hit.
3. For each resolved path, `git ls-files -s -- "$f"` shows one stage 0 line, or nothing for an accepted deletion. `git diff --cached -- "$f"` shows exactly what will be committed against HEAD. Empty output means the result equals HEAD, which is right only when the person chose ours.
4. In `git diff --cached --raw`, every path outside the conflicts has the same hashes as in the record.
5. Each unrelated modified file has the same `git hash-object` hash, and status lists the same untracked files.
6. The tests the person approved pass and cover both intents.

## 6. Finish or roll back

Take each of these only on the person's named action.

- **Continue:** `git merge --continue`, `git rebase --continue`, `git cherry-pick --continue` or `git revert --continue`. A rebase can stop again, so go back to step 1. A stash apply has nothing to continue, and `git stash drop` removes its fallback, so it waits for the checks and a yes.
- **Abort:** the matching `--abort`. `git merge --abort` may not restore edits made before the merge, so compare status with the record. A stash apply has no abort, and restoring from the backup or the stash entry is the person's call.
- **Undo after finishing:** the start hashes from step 1 identify the earlier state. A reset discards uncommitted work, so it needs its own yes and a current backup.

## Resuming

Git keeps the conflict state between sessions. Rerun step 1 and the record from step 2, compare them with what was kept, and report which paths are resolved, staged or still unmerged before going on.

## Without a shell

Open each file in an editor that shows base, ours and theirs, then follow steps 3 to 5 by eye. When an intent stays unclear, leave the conflict in place and write the open question for both authors.

## Example

A merge of `fix/rounding` into `main` stops. `git ls-files -u` prints stages 1, 2 and 3 for `invoice.py` and stages 1 and 2 only for `rates/old.csv`, so `fix/rounding` deleted the CSV that `main` edited. The person approves a backup, and `complete:` prints.

In `invoice.py`, `main` renamed `vat` to `tax` and has `return round(subtotal * (1 + tax), 1)`. `fix/rounding` has `return round(subtotal * (1 + vat), 2)`. The resolution is `return round(subtotal * (1 + tax), 2)`.

`git diff --ours -- invoice.py` shows that line and also a reflowed docstring that neither branch changed. The editor did it on save. The person asks to undo the reflow, and after that edit the only hunk is the rounding change.

The person says "stage invoice.py and remove rates/old.csv". That one yes covers `git add -- invoice.py` and `git rm -- 'rates/old.csv'`. `git ls-files -u` then prints nothing. `git diff --cached` shows `1)` becoming `2)` in `invoice.py` and the CSV deletion, and no other path. The unstaged edit to `config/local.toml` has the same `git hash-object` hash as before. The approved rounding and tax tests pass, and the merge waits for the person to say continue.
