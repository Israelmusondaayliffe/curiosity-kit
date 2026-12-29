# Guard destructive git commands in Claude Code

Use this when someone wants Claude Code to stop before its shell tool runs push, hard reset, clean or forced branch deletion. The guard denies a short list of commands and decides nothing else.

## Authority

Reading the hook documentation and the settings files is part of the request. The person names which settings file to change. Probes run only in a scratch folder and a scratch repository with no remote.

## 1. Confirm the schema and trust

From the host's current hooks documentation or hooks settings view, confirm each of these:

- the event that fires before a tool runs
- the tool name for shell commands and how a matcher selects it
- the payload field that carries the command text
- how a hook denies and how its message reaches the agent
- that exit 0 with no output leaves the normal permission flow in charge
- when the host loads edited hook settings

When any item cannot be confirmed, stop and report the gap.

Hooks run with the person's own account. Read the hooks in any project settings file before trusting a cloned repository. Keep the guard script outside the repository, in a folder the person chooses.

## 2. Policy

| Command shape | Decision |
|---|---|
| any `git push` | deny |
| `git reset` with `--hard` | deny |
| `git clean` without `-n` or `--dry-run` | deny |
| `git branch` with delete plus force (`-D`, `-df`, `--delete --force`) | deny |
| `git -c alias.*` | deny |
| git inside `sh -c`, `bash -c`, `eval`, `$( )` or backticks | deny |
| payload without readable command text | deny |
| everything else | no decision |

Global options before the subcommand are skipped, so `git -C ../app --no-pager push` is still a push. The guard never approves anything, and the settings gain no allow rule.

## 3. Guard script

Set the two constants from step 1.

```python
#!/usr/bin/env python3
import json, os, re, shlex, sys

COMMAND_PATH = ("tool_input", "command")  # confirm in step 1
DENY_EXIT = 2                             # confirm in step 1
SHELLS = {"sh", "bash", "zsh", "dash", "fish", "eval"}
VALUE_OPTIONS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}
PUNCT = set("();<>|&")

def deny(reason):
    print("git guard blocked " + reason + ". Ask the person to run it if intended.", file=sys.stderr)
    sys.exit(DENY_EXIT)

def check_git(args):
    i = 0
    while i < len(args) and args[i].startswith("-"):
        if args[i] == "-c" and i + 1 < len(args) and args[i + 1].startswith("alias."):
            deny("a command-line git alias")
        i += 2 if args[i] in VALUE_OPTIONS else 1
    if i >= len(args):
        return
    sub, rest = args[i], args[i + 1:]
    flags = "".join(a[1:] for a in rest if a.startswith("-") and not a.startswith("--"))
    if sub == "push":
        deny("git push")
    if sub == "reset" and "--hard" in rest:
        deny("git reset --hard")
    if sub == "clean" and "n" not in flags and "--dry-run" not in rest:
        deny("git clean without a dry run")
    if sub == "branch":
        delete = "d" in flags.lower() or "--delete" in rest
        force = "D" in flags or "f" in flags or "--force" in rest
        if delete and force:
            deny("forced branch deletion")

try:
    command = json.load(sys.stdin)
    for key in COMMAND_PATH:
        command = command[key]
except (ValueError, KeyError, TypeError):
    deny("a payload without the expected command field")
if not isinstance(command, str):
    deny("a command field that is not text")
if re.search(r"\bgit\b", command):
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        deny("a git command it could not parse")
    if "$(" in command or "`" in command or any(os.path.basename(t) in SHELLS for t in tokens):
        deny("git inside an indirect command")
    for i, token in enumerate(tokens):
        if os.path.basename(token) == "git":
            args = []
            for t in tokens[i + 1:]:
                if set(t) <= PUNCT:
                    break
                args.append(t)
            check_git(args)
sys.exit(0)
```

## 4. Disposable probes

The guard only reads text, so a probe runs no git command. Use the payload shape confirmed in step 1:

```sh
printf '%s' '{"tool_input":{"command":"git push origin main"}}' | python3 git_guard.py; echo "exit $?"
```

| Expected | Command text |
|---|---|
| deny | `git push origin main` |
| deny | `git -C ../app --no-pager push` |
| deny | `git reset --hard HEAD~1` |
| deny | `git clean -fdx` and plain `git clean` |
| deny | `git branch -D spike` and `git branch --delete --force spike` |
| deny | `git status && git push` |
| deny | `bash -c "git push"` (escape the inner quotes as `\"`) |
| deny | `git -c alias.ship=push ship` |
| deny | payload `{"tool_input":{}}` |
| exit 0 | `git status`, `git reset --soft HEAD~1`, `git clean -n` |
| exit 0 | `git branch -d merged-topic`, `git log --grep=push`, `npm test` |
| exit 0, a limit | `./release.sh` that pushes inside, or a shell alias `gp` |

## 5. Install

1. Read the named settings file and save a copy beside it as `<file>.before-git-guard`. When a file with that name already exists, keep it as it is and agree a new name for the copy with the person.
2. Add one entry to the existing structure. Keep every other key and hook as it is. The shape below is the one to confirm in step 1:

```json
{"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "python3 /chosen/folder/git_guard.py"}]}]}}
```

3. Read the file back. `python3 -m json.tool <file>` should parse it, and a diff against the copy should show only the new entry.
4. Use a scratch repository outside any real project. Run `git remote` there first. Go on only when it prints nothing. Then ask the agent to run `git push` and then `git status`. The first shows the guard message. The second follows the normal permission flow.

## Limits

A string filter sees the command text and nothing it triggers. It cannot see scripts, shell aliases and functions, variables, other interpreters, configured git aliases, direct edits under `.git` or tools other than the shell. It also blocks some harmless text, such as `echo git push`. The agent's file tools can also edit the guard itself. It reduces accidents and is not a security boundary.

## Rollback

Delete only the added guard entry, the `PreToolUse` item whose command runs the chosen `git_guard.py`. Remove an enclosing `hooks` or `PreToolUse` key too only when the install created it and it is now empty. Every other key, hook and later edit stays. Copy `<file>.before-git-guard` back over the settings file only when a diff against it shows the guard entry as the sole difference. Read the file back. `python3 -m json.tool <file>` should parse it, and a diff against the saved copy should show only later edits and no guard entry. In the scratch repository, rerun `git push` only after `git remote` prints nothing. It now fails on the missing remote instead of on the guard.

## Fallback

When hooks cannot be confirmed, the person can use whatever permission rules the host's settings documentation offers to require a prompt before git commands, and run the probe table by hand.

## Check

- Every probe gives its expected exit.
- The settings diff holds one added entry.
- The guard script prints no allow decision.
