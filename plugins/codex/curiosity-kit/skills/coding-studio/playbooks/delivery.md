# Delivery

Use this playbook when the user asks you to commit, push, open or update a pull request, answer review comments, watch checks, merge or hand a change to release. [SKILL.md](../SKILL.md) sets what a local change and a commit request allow. Every other effect here needs authority that names the action and what it acts on. That includes a push, a new pull request, a comment, a resolved thread, a merge, a tag, a publish and a deploy. The authority can come from the request itself or from an earlier yes in this conversation. That includes a named sequence such as "commit it, push to origin fix-export and open a PR". Act inside it without asking again, and show the pinned values in your report. Ask only in two cases. One is a step the user did not name. The other is a pinned value that contradicts the user's words or changes before the action. A handoff note, a missing response or an old branch never grants a step and never shows that one failed.

Staging and committing compare against the raw record that [recovery.md](recovery.md) section 1 takes before any first edit. When a path you changed has no such record, say so and treat the user's state of that path as unknown.

## 1. Read the whole index

A commit takes everything staged, so inspect all of it, not only your files.

```sh
git status --porcelain=v2 --branch
git diff --cached --stat --summary
git diff --cached
git diff
```

This step is done when you can name every staged path, mode change, rename, deletion and submodule pointer, and say who made it. Staged work that you did not stage blocks the commit. Leave it staged and ask the user whether it belongs in this commit. Then write down the intended scope, meaning each path the commit will carry and how it changes that path.

## 2. Build an exact commit

Stage only your own changes, and only within an approved commit. Quote each path and pass it after `--`. Give every Git command in this playbook that takes a path the `--literal-pathspecs` flag, so a name holding `*`, `?`, `[`, a space or a leading dash means only itself.

Before staging, read each path's type and modes. These commands write nothing.

```sh
ls -ld -- 'desk file*.txt'
git --literal-pathspecs ls-files --stage -- 'desk file*.txt'
git --literal-pathspecs diff --raw -- 'desk file*.txt'
git --literal-pathspecs add --dry-run -- 'desk file*.txt'
```

Stage only when all of these hold.

- The dry run lists exactly the paths in your scope. Without the flag, the same quoted name also matches a neighboring `desk fileX.txt`.
- Each path is a regular file, shown by a leading `-` from `ls -ld`, or a deletion your scope intends.
- Each index and working-tree mode is `100644` or `100755`, and any mode change is one your scope intends. A new file has no index entry yet.

A symlink (`120000`), a submodule (`160000`), a type change (`T`), a directory or a path Git reports as beyond a symbolic link stops staging. Report it and leave the index as it is.

After staging, compare the index with the same scope.

```sh
git diff --cached --raw -z
git --literal-pathspecs ls-files --stage -z -- 'desk file*.txt'
```

The cached list must hold exactly your scope, byte for byte, with the modes you read before staging. Record each staged mode and blob id for the commit check. If anything differs, stop and report it. Changing the index back is a further effect, so leave that to the user.

- **Your change is alone in its files.** Stage those files as above.
- **Your change shares a file with someone else's unstaged edits.** The index cannot take your part without theirs unless it is rewritten by hand, so leave the index and the file untouched. Show the user both changes and let them choose. They can commit or set aside their own edit, approve one commit that carries both with their part credited to them, or ask for an isolated candidate.

**Isolated candidate.** With the user's yes, make one new empty directory outside the project with `mktemp -d`. If that fails or prints no path, stop, report it and create nothing else. Otherwise add a linked worktree inside it on a new local branch the user names, starting at the current commit, with `git worktree add -b <name> <that directory>/candidate HEAD`. Make only your change there, run the project's checks there and commit there. Ignored dependencies such as `node_modules` are not present there. A check that cannot load them is reported as not run, and nothing is installed. The user's branch, index and files stay as they were. Report the candidate branch and its commit, and leave to the user how it reaches their branch. Remove the worktree with `git worktree remove` once the user is done with it.

**Worked case.** You fixed the row loop in `export.py`. The user has an unstaged edit in `README.md`. Before staging, `export.py` is a regular file with `100644` on both sides of the raw diff, and the dry run lists only `export.py`. After staging, the cached list holds only `export.py` at `100644`, and `git diff` still shows the user's `README.md` edit as in step 1.

**Stop case.** The user also has an unstaged docstring edit on line 12 of `export.py`. Staging the file would carry it. Stop and offer the three choices above.

**Authorship.** Commit with the identity the repository already has configured. Match the message style shown by `git log --format='%an%n%s%n%b' -10`. Keep any attribution trailer the user supplied, such as `Co-authored-by`, and credit any part someone else wrote. If the user asks you to amend or rebase a commit someone else wrote, keep its author.

**Hooks.** A hook that fails on commit is a failing check. Fix the cause and stage again within the same scope. Skip hooks only when the user explicitly asks. A hook can change files or the index while it runs, so check the commit it produced rather than the index you prepared.

**After the commit.** The commit command's exit status and message settle nothing. Before committing, record the current commit with `git rev-parse --verify -q HEAD`, or note that the branch has no commit yet. Afterwards read the new commit by its full id.

```sh
git rev-parse --verify HEAD
git rev-list --parents -n 1 <new-sha>
git diff-tree --root -r --raw -z --no-commit-id <new-sha>
```

The parent list must name exactly the commit you recorded, or no parent for a first commit. The tree listing must hold exactly the recorded scope with the modes and blob ids you staged, which also catches a hook that changed a file. The user's files must still match step 1 and the raw record from [recovery.md](recovery.md). If anything differs, stop and report it, and leave the commit as it is for the user to decide.

## 3. Leave stacked and later work in place

Before any change to an existing commit, list what is built on it. These commands only read.

```sh
git branch -a --contains <commit>
gh pr list --state open --json number,headRefName,baseRefName
```

When another branch or open pull request contains the commit, add a new commit on top. Amending, rebasing and force pushing happen only when the user names the action and the exact branches. Change only those branches, one at a time, and report every other branch and pull request that still holds the old commit, unmoved, for the user to decide. A branch that still exists is not evidence of what was pushed or merged.

## 4. Push one pinned commit

A remote can read from one URL and write to one or more others. A push goes to every push URL, while `git ls-remote <remote>` reads only the fetch URL. Pin and read the write side itself. These commands only read.

```sh
git remote get-url --push --all <remote>
git config --get-all remote.<remote>.mirror
git config --get-all push.pushOption
git rev-parse --git-path hooks/pre-push
```

A request that names the remote approves its push URL only when exactly one is listed. Several push URLs need the user's approval of that exact set. Hold, and quote no credential, when a URL carries a password or token, or when the listed set is not what the user approved. Show the user each push URL with any password or token removed. The fetch URL never stands in for a push URL. Also hold when the mirror setting is true, when any push option is configured, or when a pre-push hook exists at the printed path and its body or a script it calls could push, tag or reach a remote. Hold the same way when any of these cannot be read or judged. The push always runs with its hooks.

```sh
git rev-parse --verify '<commit>^{commit}'
git ls-remote --refs <push-url>
```

Run the last line once per push URL, and pin these values.

- each push URL
- the full destination ref, such as `refs/heads/fix-export`
- the full commit id to send
- the ref's current value at each push URL, or that it does not exist yet
- every other ref each push URL lists, with its value

Just before the push, read the same values again. If any changed or cannot be read, hold and ask. Otherwise push that commit id to that ref by name, with tag following and submodule pushing switched off, so only the pinned commit reaches the pinned ref whatever `push.followTags` or `push.recurseSubmodules` say. A later local commit or another current branch then cannot change what is sent. Substitute only the pinned remote, full id and branch, and add no other ref or flag.

```sh
git push --no-follow-tags --recurse-submodules=no <remote> <full-sha>:refs/heads/<branch>
```

Then read the full listing at each push URL with the same `git ls-remote` line, instead of trusting the push output, and label each URL on its own.

- **Confirmed** when the ref shows the pinned commit and every other listed ref matches its pinned value.
- **Absent** when the whole listing still matches its pinned values and nobody else can have moved the ref in between.
- **Unknown** in every other case, including a read that fails and any other ref that appeared, vanished or moved. Name each such ref in the report.

The push is done only when every push URL is confirmed. A timeout, an unclear result or any label other than confirmed goes to the interrupted effects section of [recovery.md](recovery.md). Leave any unexpected ref where it is. Push nothing again until that section settles it and the user's authority still covers the retry.

## 5. Write the pull request from evidence

The description covers five things. Say what changes for the user. Give each check with its command, tree and commit. Name what was not checked and why. State the risk and the rollback. List open follow-ups.

```text
Export keeps the last CSV row.
Checked `app export rows.csv` at 3f2c1ab in the working tree. The base drops row 40, the fix keeps it, and empty input still writes only the header.
Windows line endings were not checked because no Windows runner was available.
Roll back by reverting 3f2c1ab. No schema or data change.
```

The negative case is "Fixed export bug, all tests pass". It names no command, tree or commit, so rewrite it. Opening the pull request and each later edit are separate effects under the authority rule at the top. Pin the base branch, the head branch and the head commit first. For example, use `gh pr create --base main --head fix-export` when that is how the project opens pull requests. After either action, read the pull request back from the host, for example with `gh pr view <number> --json number,url,state,baseRefName,headRefName,headRefOid,title`. Confirm it is the intended pull request, open, on the pinned base, with `headRefOid` equal to the pinned commit and the title you wrote. The command's own output settles none of these.

## 6. Handle review feedback

Read every thread, including outdated and resolved ones. Give each comment one disposition and keep its link, so the record survives a force-push.

- **Changed** names the commit that addresses it.
- **Answered** gives the evidence or reason.
- **Deferred** names the owner and where it is tracked, and joins the open follow-ups in the handoff.
- **Declined** gives the reason.

Post replies, resolve threads or request re-review only with permission, and resolve only the threads the user names. Reload each thread after posting to confirm the reply is there. To judge whether a comment is right, use [review.md](review.md).

## 7. Watch checks on the pull request's actual commit

Before watching, set the interval, the limit and the stop states. For example, poll every two minutes, stop after 30 minutes, at the first failure, or when every check has passed. Discover the check source from the CI files (`.github/workflows/`, `.gitlab-ci.yml` or similar) and use the host's own tool, such as `gh pr checks <number>`. Read `headRefOid` before and after each poll. Results count for the pinned commit only when both reads equal it. If the head moved, report that the earlier results do not apply and start the watch again for the new commit. A check that reports late, or a required check that appears during the watch, joins the list for that commit. Report every check by name with its state, its link and the commit it ran on. A check still running at the limit is reported as unfinished, never as passed. Send a failure to [debugging.md](debugging.md). Rerun a check only with permission, after classifying the failure, and report the rerun.

## 8. Merge, confirm the effect and hand off the release

A merge needs authority that names it, such as "merge it once checks pass" for the pull request this playbook opened. Just before merging, read the pull request again. Confirm that it is open, on the intended base, and that `headRefOid` equals the commit whose checks you reported. If anything changed, report it and ask before merging. Merge with the host's guard that refuses any other head, for example `gh pr merge <number> --match-head-commit <full-sha>` with the merge method the user or the repository chose. If the merge times out or its result is unclear, follow [recovery.md](recovery.md) before any retry.

Then confirm the effect from the host rather than from the merge command. These commands only read.

```sh
gh pr view <number> --json state,mergeCommit,baseRefName
gh api 'repos/{owner}/{repo}/compare/<merge-sha>...<target>' --jq '.status'
```

The pull request is merged when the host shows it merged into the intended base and the comparison reports `identical` or `ahead`. Either result means the target contains the merge commit the host recorded. That holds for merge, squash and rebase merges alike. Any other result, or a read that fails, leaves the merge unknown. To find a later revert or overwrite, rerun the comparison with `--jq '.files[].filename'` and report any later change to your paths. A local branch, a branch name or the merge command's output is not the pull request's disposition. Deployment and health checks belong to [operations.md](operations.md).

A release handoff gives the receiver the commit range, any permitted tag, the pull request links, the check results with their evidence identity, what is unverified, the rollback, any migration notes, the open follow-ups with their owners, and who wrote each part. A specialist such as a security, docs or release owner gets the evidence for their own question.

## 9. Verify an optional developer guardrail

Do this only when the user asks you to add or test a guard such as a hook or branch rule. Start by finding what already exists. Read `git config --get core.hooksPath`, `.git/hooks/`, `.pre-commit-config.yaml`, `.husky/`, `lefthook.yml` and the CI jobs. A guard that exists but is not wired in is the first finding.

A proposed guard counts only after it blocks a simulated violation. With the user's approval, first read the hook's whole body and every script it calls. If it reaches the network, reads real credentials, or deletes or rewrites anything outside its own repository, leave it unrun and report it as not proved, with the reason.

Otherwise demonstrate it in a throwaway repository with a local bare remote. Put both inside one new empty directory outside the project. If that directory cannot be created, report the guard as not proved and write nothing anywhere. Copy in only the hook under test. Use a harmless fixture, such as a placeholder string shaped like the hook's secret pattern or a push to a protected-looking branch on the local bare remote. The hook must refuse the fixture and allow a clean control. Use fake values only, never a real destructive command. Report the result as blocked, allowed or not proved. Installing the guard in the user's repository is a separate permission. Afterwards remove only the directory you created, by the path you recorded.

Done when each approved action is confirmed from its receiving side against its pinned values, at every push URL for a push. Every commit must hold exactly its recorded scope and modes. The user's staged and unstaged work must match step 1 and the raw record from recovery. Every review comment must have a disposition. Anything left undone or unknown must be named with the authority or evidence it needs.
