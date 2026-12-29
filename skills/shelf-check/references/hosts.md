# Hosts

The playbooks share this file. It covers who reads what, where to look on each host, redaction rules and the record format.

## Before you look

- **Confirm names.** Command and view names change between builds. Confirm each one in the host's own help: type `/` in a session, or run the CLI with `--help`.
- **Missing views.** If a view is not offered, give that surface the status `unavailable`. Never assume an unobserved setting exists.
- **No parity.** The hosts differ. Do not fill a gap on one host with the other host's answer.
- **Look, do not act.**
  - While observing, never press install, enable, disable, update, trust or remove.
  - Skip any check that starts, connects to or tests a server or an account. Use views that only display.

## Who reads

- **The agent** reads a surface itself when a supported read-only view or tool is available and authorized in this session.
- **The owner** reads a surface in any of these cases:
  - the surface needs access the agent lacks
  - it lives on an account page
  - it shows private content
- **The owner's summary** gives the surface, its status and, for each item, the record fields below, using aliases.
- Raw settings files, logs and screenshots stay with the owner.

## Claude Code

These facts were observed in version 2.1.346.

- **Installed list.**
  - Open the plugin manager (`/plugin`, where help lists it) and go to the installed plugins.
  - The list shows each plugin's registry scope and state.
  - A disabled record can still appear, shown as disabled. Judge a disable by that state, not by whether the row is listed.
  - An entry can show as enabled while its source is unavailable. Check the entry's source, and any error shown, before trusting "enabled".
- **Entry details.**
  - Select one entry and note its version, source and scope as displayed.
  - Turn the source into an alias. Mark it remote if it comes from a marketplace or repository.
- **Scope selection.**
  - Use the scope words the list displays.
  - Project entries are project overrides. Entries from the user's home are home defaults.
- **Project and user sources.** Skills, hooks, servers and permission rules can come from the project or from the user's home. Record which side, never the path.
- **Permissions and trust.**
  - The permissions view (`/permissions`, where listed) shows allow and deny rules. Record each rule as a `grant`, with its side.
  - The decision to trust the project folder is a separate record.
- **Hooks and servers.**
  - Use the hooks view (`/hooks`) and the server view (`/mcp`), where listed.
  - A configured hook or server is not proof of use.
- **Account and cloud apps.**
  - Connectors linked to the Claude account may appear in the server view.
  - The account's own settings page is a separate surface, and the owner reads it.
  - Do not assume one shows what the other shows.
- **Fresh observation.** End the session, start a new one, then reopen each view. Note the time.

## Codex

These facts were observed in version 0.180.0-alpha.5.1.

- **Installed list.**
  - The plugin list command reports what a marketplace makes available. It does not show what is installed.
  - Find installed items in the installed view this build offers.
  - If there is no such view, mark installed plugins `unavailable`, not empty.
- **Entry details.**
  - Use what the installed view shows for an entry.
  - Record any field it does not show as unknown.
- **Scope selection.** Note user level or project level, as the build displays it.
- **Project and user sources.**
  - Skills and configuration can come from the user's home or from the repository. The official skills page lists the locations.
  - Record which side, never the path.
- **Permissions and trust.**
  - Approval settings, sandbox settings and project trust appear wherever the session's help lists them.
  - Record each as a `grant`, with its side.
- **Hooks and servers.**
  - Use the server view (`/mcp`, where listed).
  - Record hooks only if help shows a hooks view. Otherwise mark them `unavailable`.
- **Account and cloud apps.** Apps linked to the ChatGPT account are a separate surface. The owner reads them in that account.
- **Fresh observation.** Quit, start a new session, then reopen each view. Note the time.

## Redaction

- **What to replace.** Before anything leaves the owner, replace each of these with an alias:
  - people
  - projects and repositories
  - private plugin names
  - paths and hostnames
  - URLs
  - account or organisation IDs
  - tokens
  - server commands, arguments and environment values
- **Alias format.** 1 to 40 characters of a to z, 0 to 9 and hyphen, starting with a letter or digit, with no run of 12 or more hex characters and no unbroken run of 25 or more letters and digits. Token-like or digest-like strings are refused. Never put a real identifier in an alias, even shortened. Examples: `proj-a`, `cal-import-b`.
- **One alias per registration.**
  - Keep the same alias for that registration in every frame, and never give it to another registration. A registration from a different source gets a new alias.
  - Two entries with the same display name get two aliases.
- **The alias map.** The owner keeps it private. It never goes into a record, a report or the chat.
- **Market labels.** Include them only when actually shown and not private.
- **Fingerprints.**
  - Add one only when the owner already has a trusted way to hash the material.
  - The method alias names the algorithm and what was covered, for example `sha256-plugin-folder`.
  - A method starting with `sha256` or `sha-256` takes the full digest: exactly 64 lowercase hex characters, never a prefix. Other methods take 8 to 128 lowercase hex characters.
  - Content is equal only when both sides use the same method over the same material.
  - Otherwise use null.

## Record format (`shelf-check/1`)

```json
{
  "schema": "shelf-check/1",
  "host": "claude-code",
  "scope": "proj-a",
  "date": "2026-12-26T09:40Z",
  "sources": [
    {"surface": "plugins", "status": "observed"},
    {"surface": "hooks", "status": "skipped"}
  ],
  "items": [
    {"surface": "plugins", "key": "cal-import-a", "kind": "plugin",
     "version": "1.2.0", "enabled": true, "evidence": "registered",
     "fingerprint": {"method": "sha256-plugin-folder", "value": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"}}
  ]
}
```

- **host:** `claude-code` or `codex`.
- **date:** `YYYY-MM-DD`, or that date followed by `THH:MMZ`.
- **status:** observed, denied, skipped, stale, unavailable or conflict.
- **Items:**
  - Items appear only on observed surfaces.
  - Each key is unique on its surface.
  - **kind:** plugin, skill, hook, server, connector, loose, grant or leftover.
  - **version:** 1 to 40 characters of A to Z, a to z, 0 to 9, dot, plus, underscore and hyphen, starting with a letter or digit, or null.
  - **enabled:** true, false or null.
  - **evidence:** registered, loaded, executed or null.
- **What stays out.** Provider, source, auto-update, destination and the other report fields belong in the report, not the record.
- **Comparing records.** Every record you plan to compare must use the same host, scope and surface list.
- **Comparator input.** Give it only minimized records like the one above, never raw settings, logs, screenshots or sensitive values. Its output shows only validated aliases, dates, enum words and structure such as statuses, counts and changed field names. Its errors name a field and an index, never a value or a path. Pass plain regular files on a local disk, kept in a stable local folder. It refuses UNC network paths on Windows, or a link or `..` in any part of either path, including the first, so give the actual resolved location. On macOS, for example, `/tmp` is a link and `/private/tmp` is the accepted form.
