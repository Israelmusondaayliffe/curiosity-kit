# Guided settings wizard

Use this when a person wants named settings placed in a private local file, in GitHub Actions, or both, and wants to type every value themselves. You draft the plan and the command. The person does all setup themselves, including installing python3 and signing in with `gh auth login`. They run the wizard in their own terminal, so values never pass through the chat. Never ask for a value. Name rules, quoting and size limits are in [the wizard dialect](../references/wizard-dialect.md).

## 1. Scope from the names

Ask only for the setting names the person already uses, such as `API_BASE_URL` or `PAYMENT_API_KEY`. With their permission, check coverage against the app's example settings file and any workflow files that reference `secrets.` or `vars.`. Never check against a file that holds values. Settle four fields with them for each name and write one plan row:

- **required** if the app fails without it, otherwise **optional**
- **secret** if a leak would cost them anything, otherwise **plain**
- **local** if their machine reads it, **ci** if a workflow reads it, **local+ci** for both
- the public https page where they find the value, taken from the provider's own documentation and confirmed by the person, or `-`. Agree a manual route from the provider's home page as the fallback.

This step is done when every name has a row, no row holds a value, and the person has read the plan. A reserved or exported name makes the wizard refuse the whole run, whether the name sits in the plan or on any line already in the target. When the app requires such a name, leave its row out and keep the name out of the target. The person sets it by hand outside the target, as listed in Cutover below.

## 2. Choose how to run it

For one use, the person types the command directly in their own terminal:

    python3 -IB path/to/scripts/settings_wizard.py plan.txt .env.local --github OWNER/REPO

Without `--github`, ci steps report unavailable. For repeat runs, the person keeps three files together in one directory: a copy of `scripts/settings_wizard.py`, the plan, and this launcher saved as `run-wizard.sh`:

```bash
#!/usr/bin/env bash
# Usage: run-wizard.sh WIZARD PLAN TARGET [OWNER/REPO]
set -u
if [ "$#" -lt 3 ] || [ "$#" -gt 4 ] || [ ! -f "$1" ]; then
  echo "usage: $0 WIZARD PLAN TARGET [OWNER/REPO]" >&2
  exit 2
fi
if [ ! -t 0 ] || [ ! -t 1 ]; then
  echo "Run this from your own terminal window." >&2
  exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 was not found." >&2
  exit 2
fi
args=("$2" "$3")
if [ "$#" -eq 4 ]; then args+=(--github "$4"); fi
python3 -IB "$1" "${args[@]}"
rc=$?
case "$rc" in
  0) echo "Exit 0. Optional steps may still be skipped. Read the totals above." ;;
  130) echo "Stopped. Read the summary before running again." ;;
  *) echo "Some steps are not done (exit $rc). Read the totals above." ;;
esac
exit "$rc"
```

They set the directory and the launcher to mode 700 and the plan to 600 with `chmod`, then run `./run-wizard.sh settings_wizard.py plan.txt /path/to/app/.env.local OWNER/REPO` from that directory. The bundle, plan and target must each sit in a directory reached without symlinks. On macOS that rules out `/tmp`. After the last run they delete the launcher and plan by name, or keep the bundle for reruns.

## 3. Guide the run

Steps come one at a time as `Step i of N`, which shows progress. When a step shows a page, the person opens it in their own browser and checks that the address bar shows the provider's own host before signing in. If the page has moved, they reach it by hand along the route agreed in step 1. They copy the value and type or paste it at the hidden prompt. Answers cannot be edited. Backspace or arrow keys make the answer unreadable and end the run. Enter skips a step. Nothing is written until they answer y to the write question, which names every setting. The wizard then reads back its result before replacing the target. Each GitHub send asks again, so the person approves each remote separately. Ctrl-C or Ctrl-D stops at any prompt. Runs are interactive only, from the person's own terminal, never from a pipe or CI job.

## 4. Verify and read partial effects

The person keeps the summary private. They send only the exit code and the count of each outcome per destination, such as `local: saved 2, skipped 1` and `ci: accepted 1, unconfirmed 1`. Ask for no names, values or raw summary lines. Exit 0 means the wizard counted nothing as not done, yet optional steps may have been skipped. 1 means some steps are not done. A stop with Ctrl-D also ends with 1, and the launcher reports it as not done, so the person says they pressed Ctrl-D beside the code. 2 means nothing was asked or written. 130 means the run was stopped with Ctrl-C or a TERM signal.

**saved** means this run wrote the value to the local file. **kept** means the file already held a value and the run left it in place. **accepted** means GitHub took the submission, not that its contents were checked. **unconfirmed** is unknown. Every other outcome means not done. After a write, the person opens the target in their own editor, checks each line against what they typed, and runs `ls -l` on it to see `-rw-------`. They never source or eval the file to test it. For each accepted or unconfirmed remote, the person opens the repository's Actions settings page before any rerun. They check that the entry's updated time matches this run, because an older entry with the same name proves nothing.

The local file changes in one replacement before any GitHub step. GitHub sends happen one by one, so a stop partway leaves earlier sends in place. Before each run, the person makes a fresh, empty private directory outside the checkout, reached without symlinks, and checks that its mode is 0700. If the target exists, they place a private copy there as a regular file with mode 0600, overwriting nothing. They proceed only when `cmp` of that copy against the intended target exits 0. If the target is absent, they record only that it was absent.

After a failure, they compare that same copy with the target using `cmp`. Exit 0 proves only that the bytes are identical. Exit 1 means they differ. Any other result, or a missing file, means unknown. A difference or a newly appearing file never shows who made the change. Every recovery file stays until it is reconciled. Nothing is deleted, rolled back or replayed automatically. A rerun sends only what the person confirms again.

## 5. Hand off a failure

Hand off only the exit code, the per destination counts and one next step. When the cause is unclear, list the likely ones for the person to check privately: an exported name, a reserved name in the plan or already in the target, a symlinked directory, an existing target whose mode is not 0600, or a missing gh login.

## Storage lifetime

Typed values live only in the wizard's memory during one run. The local file stays until the person deletes it, so keep it out of version control. Actions secrets and variables stay until removed in the repository settings. A hard kill during the write can leave a `.settings-*.tmp` file beside the target that may hold values. The person first checks the target with `cmp` or their editor, then deletes only that one file by its exact name, never with a wildcard.

## Cutover and work outside the wizard

The wizard only places values. A move from an older setup keeps the old file exactly as it is. Use a new target only when the app itself lets the person choose which settings file it reads, through a setting or option the app documents. The person picks a private target name that no file uses yet, runs the wizard against it, and compares the two files privately in their editor. They find where the app is really started, such as its start script, service definition or launch settings, and point that place at the new file. They start the app that way once and confirm it works. If it fails, they point that same place back at the old file and start the app again. When the app offers no way to choose a different file, stop here and leave the migration manual.

Some tasks stay manual: a migration when the app cannot choose a different file, a reserved or exported name the app requires, any other name or value the wizard refuses, revoking an old token at the provider, or deleting an old Actions secret on the repository settings page. A required reserved or exported name goes only in a place the app already reads besides the wizard target, because one such line in the target makes every later run refuse the whole file. If the app reads that name only from the target, that file stays manual too. For each task, give the page or place, the exact name and what the person should see when it is done. Ask them to reply done or not done before the next task.

## Example

Plan row: `SEARCH_TOKEN required secret local -`. The person runs the command without `--github`, types the token at `Step 1 of 1`, answers y to `Write 1 setting(s) (SEARCH_TOKEN) to .env.local?` and sees `SEARCH_TOKEN local: saved` with exit 0.
