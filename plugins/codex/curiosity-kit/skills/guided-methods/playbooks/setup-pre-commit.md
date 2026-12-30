# Set up a pre-commit check

Use this when someone wants commits checked locally before they land, using checks the repository already trusts.

## Authority

Inspection is read-only. Each action below needs its own yes, and that yes covers only the action and the place it names:

- cloning into a scratch folder and installing dependencies there
- writing a hook file or editing manager config, in the clone or in the real checkout
- changing git config, in the clone or in the real checkout
- running a hook or making a trial commit in the clone
- each rollback step

Installing in the real checkout is its own yes after the trials. Trial commits happen only in the disposable clone. In the person's own checkout, setup stages, unstages and commits nothing, so its staged and unstaged state stays as it was.

## Inspect

1. **Hook path.** Run `git config --show-origin --get core.hooksPath` and `git rev-parse --git-path hooks`, then compare the two outputs.
2. **Existing hook.** Read any `pre-commit` file at that path. Note whether a manager generated it.
3. **Manager.** Look for a hook manager's config, such as `.pre-commit-config.yaml`, `.husky/`, `lefthook.yml` or hook settings in `package.json`. When a manager owns the hook, the new check goes into the manager's config. Follow the manager's documentation or the `--help` output installed in this repository.
4. **CI.** Read the workflow files and copy the exact check commands they run.
5. **Staged-file policy.** Decide whether the checks read the working tree or only staged content. Note any tool that rewrites files.

Done when all five have a written answer and its source.

## Setup

1. Choose the CI checks that are fast enough for every commit. Slow checks stay in CI, and a comment in the hook says so.
2. Keep every existing check in its current order and add new lines after it. The clean-tree guard shown below goes directly before the new lines, so existing checks run as they did. Keep a manager's stub as it is.
3. Use report-only checks. A fixer that rewrites files and then stages them can sweep unstaged edits into the commit. Run it in check mode.
4. Save a copy of any existing hook or manager config outside the repository. Also save the exact lines this job adds, since rollback removes only those.
5. Write the hook and make it executable with `chmod +x`.

In the example below, CI runs `npm run lint`, `npm run typecheck` and `npm test`. Both copied checks read the working tree, not the index, so a staged lint error hidden under a clean unstaged edit would pass them. The guard refuses the commit while any tracked file has unstaged changes or any untracked file is present. The checks then see exactly what is committed. The plain git hook is:

```sh
#!/bin/sh
# Fast checks copied from CI. npm test stays in CI.
set -e
# lint and typecheck read the working tree, so it must match the index
if ! git diff --quiet || [ -n "$(git ls-files --others --exclude-standard)" ]
then
  echo "pre-commit: unstaged or untracked changes present. Checks would read them instead of the commit. The index was not changed." >&2
  exit 1
fi
npm run lint
npm run typecheck
```

## Trial in a disposable clone

Clone with `git clone <repo> <scratch>/pre-commit-trial`. Local hooks and config stay behind in a clone. Copy the hook into the clone's hook path, or set `core.hooksPath` inside the clone only. Install dependencies there the way the repository's docs describe.

1. **Success.** Edit a comment, stage it and commit. Expect exit 0 and a new commit.
2. **Deliberate failure.** Add a lint error, stage it and commit. Expect a nonzero exit, and expect `git log -1` to be unchanged.
3. **Hidden staged error.** Add a lint error and stage it, then remove the error in the working tree without staging that fix, and commit. Expect the guard's message, a nonzero exit and an unchanged `git log -1`. Afterwards, `git diff --cached` still shows the error and `git diff` still shows the fix, so the hook changed no staging.
4. **Untracked file.** Stage a clean edit, create a new file without adding it, and commit. Expect the guard's message and no new commit. The new file is still untracked.

After the trials pass and the person says yes, install the hook in the real checkout at the inspected path. A tracked hook file left unstaged there trips the guard on the next commit, so tell the person to commit the hook file first.

## Bypass limits

`git commit --no-verify` skips the hook. A hook in `.git/hooks` exists on one machine only. A tracked hook folder works only after each clone sets its hook path. The hook gives fast feedback, and CI stays the gate.

## Rollback

Rollback touches only bytes this job wrote.

- **New hook file:** when `cmp` reports no difference between it and the saved copy of what this job wrote, delete it. When it differs, remove only this job's lines and leave the rest.
- **Edited hook:** remove only the lines this job added. When nobody else changed the file, `cmp` against the saved original then reports no difference.
- **Changed hook path:** when `git config --get core.hooksPath` still shows the value this job set, restore the recorded earlier value, or run `git config --unset core.hooksPath` when none was set. Read it back with `git config --get core.hooksPath`. When it shows another value, leave it and report it.
- **Manager config:** remove only the lines that setup added.

## Fallback

Without a shell, the person can do the inspection by reading the files, write the hook by hand and run the four trials themselves. When no local hook is possible, the CI job is the only guardrail, and that fact is the finding.

## Check

- Each check that ran before setup still runs, in the same order.
- The success trial made a commit, and the failure, hidden-error and untracked trials each left none.
- `git status --porcelain` in the real checkout shows the same lines before and after setup, apart from a tracked hook file. The report states that setup changed no staged content.
