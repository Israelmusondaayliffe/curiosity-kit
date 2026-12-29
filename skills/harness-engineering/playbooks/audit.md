# Audit a setup, read-only

Use this playbook when the user wants to know which instruction and settings files exist for Claude Code, Codex or an app surface, and how much of each was covered. Secrets are never shown. An audit proves that a file is present. It does not prove that a host loads the file or obeys it.

## 1. Scope every read first

1. List the layers separately for each host:
   - personal preference (user-said)
   - persistent global guidance
   - project instructions
   - subtree instructions
   - active session and host settings
   - enforcement, such as hooks, permissions or policy
   - prompt wording
2. Take candidate locations from [../references/hosts.md](../references/hosts.md) for Codex, Claude Code and Antigravity, or from [../references/apps.md](../references/apps.md) for account clients such as ChatGPT, Claude Chat, Cowork, Dot and Duet. A layer with no row in the matching file is **unknown**. Check current official sources only if the user authorizes it. Never guess precedence or cross-account sync.
3. Pick one root folder per layer, as narrow as possible. A narrow root keeps each file id meaningful.

Done when every root has a host, a layer and the user's yes to read it.

## 2. Run the helper

Verify the setup first. Replace the `SKILL_DIR` value with the real folder that holds SKILL.md.

```bash
SKILL_DIR="/absolute/path/to/harness-engineering"
H="$SKILL_DIR/scripts/harness.py"
test -f "$SKILL_DIR/SKILL.md" && test -f "$H" && echo found
python3 -I -c 'import sys; print(sys.version_info >= (3, 9))'
python3 -I "$H"
echo "$?"
```

The expected output is `found`, then `True`, then the usage line, then `2`. Any other output means the helper is absent or unsupported here. In that case, say so and offer the manual path below.

```bash
python3 -I "$H" audit --root "$ROOT"
```

`--max-files N` is optional. N runs from 1 to 5000, and the default is 200. The root must be a real folder, with no symlink and no `..` anywhere in its path. On macOS, use `/private/tmp`, not `/tmp`.

Exit codes:
- 0: results printed.
- 2: usage error. This includes an N outside 1 to 5000.
- 3: unsupported root. The path has a symlink or `..`, or the root is not a plain, readable directory. Ask the user for the real folder. Never audit through a link.
- 4: operating-system error. Nothing further ran. Report the audit as **blocked**.

**Throwaway example.** Run it only with the user's go-ahead to run commands. If the first line does not print `ready`, stop.

```bash
W="$(mktemp -d)" && W="$(cd "$W" && pwd -P)" && echo ready
mkdir "$W/demo"
printf '# rules\nuse tabs\n' > "$W/demo/AGENTS.md"
printf 'model = "x"\n' > "$W/demo/config.toml"
python3 -I "$H" audit --root "$W/demo"
rm -r "$W"
```

Expected output after `ready`:

```
{"class": "instructions", "id": "f1", "keys": 0, "lines": 2, "secret_like": 0}
{"class": "settings", "id": "f2", "keys": 1, "lines": 1, "secret_like": 0}
{"coverage": {"capped": false, "files": 2, "links": 0, "not_observed": 0, "read": 2, "special": 0, "unlisted_dirs": 0}}
```

The last line deletes only the throwaway folder.

## 3. Read the result

Read the output in this order.

1. **Coverage line.** The audit is complete only when the exit code is 0, `capped` is false, and `not_observed`, `links`, `special` and `unlisted_dirs` are all 0. Otherwise the audit is **partial**. Name each non-zero count.
   - `capped: true` means files past the first N, in walk order, were never listed.
   - To fix a capped audit, narrow the root or raise `--max-files`.
2. **`not_observed` rows.** Each row gives one reason: `unreadable`, `not-regular`, `oversize`, `binary` or `not-utf8`. Such a file is unseen. It is not empty.
3. **Secret flags.** A file with `secret_like` above 0 stays out of the chat. The test is a pattern match:
   - It flags harmless words such as "author" or "key", and any run of 32 or more characters, such as a hash.
   - It misses short secrets that carry no keyword.
   - So a count of 0 is not proof that the file holds no secret.
4. **Class and keys.** Class comes from the file name only:
   - `.md` and `.mdc` files are "instructions".
   - `.json`, `.jsonc`, `.toml`, `.yaml`, `.yml`, `.ini`, `.cfg`, `.conf` and `.env` names are "settings".
   - Anything else is "other".

   `keys` counts lines shaped like `name:` or `name =`. Prose lines such as "Note:" count too. These counts describe shape. They never reveal a setting's value.
5. **File ids.** No names are printed, and ids follow walk order:
   - Within a folder, names are sorted by character code, so uppercase comes before lowercase.
   - A folder's files come before its subfolders.
   - Links and special files get no id.

   If the user needs names, they list the root in their own terminal and keep that list out of the chat. Leave unattributed any id you cannot match to a file.

## 4. Check effect separately

- Use a host's own status view only when you have observed it in this client, or a current official page documents it for this client. Say which of the two applies.
- Otherwise use a harmless probe:
  1. Open a fresh session.
  2. Ask one question whose answer depends on the rule.
  3. Compare the reply with what the rule requires.
- Label the result **seen-in-host**. A probe that was not run leaves the effect **unknown**.
- **Mirror or owner.** Two copies are identical when their content hashes match. Compare them in the user's terminal with `shasum -a 256 < FILE` on macOS, or `sha256sum < FILE` on Linux, which print only the hash. Which copy is the owner is decided by what the host loads (seen-in-host) or by what the user says (user-said), never by the hash.

## 5. Report

Give one table per host with these columns:
- layer
- file id with lines and keys (file-read)
- coverage
- effect (seen-in-host, or unknown)

End with **verified**, **partial** or **blocked**, and name every unknown. **Verified** covers presence and full coverage only. It never covers effect.

## Manual path (no helper)

Use this path only when the helper is absent or the setup check fails, and only after the user approves the manual route. The user runs it in their own terminal, once for each file, and counts every file in each root. Only counts come back to the chat. A link or a non-regular file is reported as `skipped` and never read.

```bash
if test -L "$F" || ! test -f "$F"
then echo skipped
else wc -l < "$F"; grep -cE '^[[:space:]]*[A-Za-z0-9_.-]+[[:space:]]*[:=]' < "$F"; grep -ciE 'secret|token|passw|api.?key|private|credential|bearer|auth|cookie' < "$F"
fi
```

Any skipped file, or any file that was not counted, makes the audit **partial**.

## Limits

The helper cannot see any of these:
- host settings outside the root
- environment variables, launch flags or managed policy
- files over 1 MiB, binary files or files that are not UTF-8
- files past the `--max-files` cap
- the content behind a link

Each of these stays **unknown** until it is observed.
