# Codex, Claude Code and Antigravity

The linked pages were reviewed on 28 December 2026. That is the date of the review, not the date a page was published or last changed. These notes describe the products, not your machine. Open the linked page again before relying on a detail, and confirm the behavior in the client you use.

Read the lookup below, then only the section for your client. For ChatGPT, Claude Chat, Cowork, Dot or Duet, use [apps.md](apps.md). To bundle a skill as a plugin, read the packaging section near the end.

## Look up any setting

Settle these points before proposing a change. The client giving advice may differ from the client being fixed.

| Point | What to establish |
|---|---|
| Client | The product and surface that misbehaves: app, IDE, terminal or remote. Include the version if visible. |
| Owner and place | The account, machine, project root and folder the session started in. |
| Trigger | What should make the setting apply: session start, opening a file, a matching path, a typed command or an event. |
| Layers | Every source that could supply the setting, and which one wins or adds to the others. |
| Proof | A visible result that differs when the setting is active. |
| Way back | The exact earlier text or value, or a record that the file did not exist. |
| Status | A label for each point above, with the date you last checked it in this client. |

Label each finding **proposed**, **documented**, **observed**, **verified**, **unavailable** or **unknown**, and write the date of the check beside it. **Unavailable** means this client, this account or an administrator shows that the control is not offered here. A help page alone can only document that. **Unknown** means nothing has settled the point yet. A file in the right place is only eligible to load. It becomes observed when a session shows its effect, and verified when a fresh session passes the check you chose.

Written guidance asks the model to behave a certain way. Permissions, sandboxes and hooks can limit or act on what happens. If a rule must hold every time, see [controls.md](../playbooks/controls.md).

## Codex

| Control | Documented behavior | Check locally |
|---|---|---|
| Personal guidance | Read from the active Codex home, which `CODEX_HOME` can move. `AGENTS.override.md` is considered before `AGENTS.md`. | The home this session uses, and whether an override exists there. |
| Project guidance | [Discovery](https://developers.openai.com/codex/guides/agents-md) runs from the project root to the launch folder, using one file per level. | The root, the launch folder, configured fallback names and the current size limit. |
| Settings | Personal settings are in `config.toml` in the active Codex home, which is `~/.codex` unless moved. A project's `.codex/config.toml` can be [skipped when the project is untrusted](https://developers.openai.com/codex/config-basic). | Launch options, selected profile, trust state and any managed limits. |
| Hooks | Local [hooks](https://developers.openai.com/codex/hooks/) need trust unless they are managed. | Whether this hook is trusted, and whether its event occurred. |
| Delegated workers | [Subagents](https://developers.openai.com/codex/subagents/) are configured separately. | Which guidance and tools a worker received. |

**If a rule is ignored,** check in this order:

1. Look for an `AGENTS.override.md` beside the `AGENTS.md` you edited. With one file per level, the override hides its neighbor.
2. Compare the launch folder with the file's folder. A file below the launch folder is outside the startup chain.
3. Check whether the combined guidance exceeds the size limit, which can cut off text.
4. Check for a second Codex home.

**App and remote.** The [app settings](https://developers.openai.com/codex/app/settings/) page describes a personal instruction editor for the selected machine. Before using it and a file edit together, confirm whether both change the same source. Run your check in the app, in the terminal and in any cloud task, each in its own new session. A pass in one of them says nothing about the others, and a personal file on your laptop can work locally while a cloud task never receives it.

**Safe check.** Start a new session in the affected folder and give it a harmless read-only task that the rule should change. Repeat from a folder the rule should not reach.

**Undo.** Restore the earlier line in the same source, then start another new session. If you added an override, removing it exposes the `AGENTS.md` it was hiding, so read that file first. Leave project and hook trust as they are unless the owner separately decides to change them.

## Claude Code

| Control | Documented behavior | Check locally |
|---|---|---|
| Guidance | [Memory files](https://code.claude.com/docs/en/memory) include personal, project and local `CLAUDE.md` variants, plus imports. Parent folders contribute. Narrower subfolder guidance loads when that area is accessed. | Launch folder, parent files, `CLAUDE.local.md` and each import target. |
| Path rules | Files in `.claude/rules/` can apply to particular paths. | Whether the path pattern matches the file being worked on. |
| Settings | [Settings](https://code.claude.com/docs/en/settings) follow an order of precedence. Guidance accumulates instead. | The same key in personal, project, `.claude/settings.local.json` and managed settings. |
| Permissions | [Permission rules](https://code.claude.com/docs/en/permissions) are separate from guidance. | The rule that matched the refused or allowed action. |
| Hooks | [Hooks](https://code.claude.com/docs/en/hooks) run on named events. | The event, any matching condition and a harmless visible result. |

**If a rule is ignored,** find out when it should load. A subfolder rule may be absent at startup and appear once Claude works with a file there. For a path rule, test one matching file and one sibling that should not match. If two loaded files disagree, fix the disagreement. Adding a third file rarely helps.

Auto memory is another source of context. If a behavior continues after you remove its rule, check memory before editing more files. A delegated worker's access and memory can also differ from its parent's.

**Desktop and remote.** Check [desktop](https://code.claude.com/docs/en/desktop) local, desktop remote and terminal sessions separately. For a remote session, confirm which copy of the project it opened. Treat personal files, `CLAUDE.local.md` and local settings as absent there until you observe them.

**Safe check.** In a new session, ask for a small read-only task on a file in the affected subfolder, then on a sibling. For a permission, use a harmless action covered by the same rule, never the risky action itself.

**Undo.** Restore the changed line or value in the layer you edited, then repeat both tasks in a new session. If the earlier behavior does not return, another layer supplies it.

## Antigravity

First identify the App, IDE, CLI or remote session.

| Control | Documented behavior | Check locally |
|---|---|---|
| Rules | [Rules](https://antigravity.google/docs/rules/) can come from global, repository and workspace sources, and several can accumulate. | Every active source, including `AGENTS.md` and `GEMINI.md`. |
| Modular rules | `.agents/rules/*.md` files use a settings block at the top of the file. | The activation condition in that block, and whether this client honors it. |
| Workflows | [IDE workflows](https://antigravity.google/docs/ide/workflows/) are distinct from rules and skills. | How this client starts one, if it offers them. |
| Skills | [Skills](https://antigravity.google/docs/skills/) are a separate feature. | Whether this client lists the skill. |
| Permissions | [Permissions](https://antigravity.google/docs/permissions/) are separate from written rules. | The setting shown in this client for this project. |

**If a rule is ignored,** check the project root and activation condition. The CLI starts from its launch folder, so opening it one level too high or low can change what it finds. A rule started by hand in the IDE may not work the same way in the CLI.

**Remote.** Confirm the remote folder, its copy of the rules and its permissions. A local result proves nothing about the remote session.

**Safe check.** In a new session, run one read-only task that meets the activation condition and one that does not. Repeat in each Antigravity client you use.

**Undo.** Restore the earlier rule text or activation condition. If you added a rule file, remove it only if it still matches what you created. Then repeat both tasks.

## Example: one file, two clients

A project's `AGENTS.md` says "Write dates as 28 December 2026." Codex follows it. The owner thinks Antigravity needs its own copy and plans to add the line to `GEMINI.md`.

Test first. Open a new Antigravity session at the project root and ask for a one-line dated note. If the format is right, make no change. A second copy would add nothing and could later contradict the first.

If the format is wrong, that still does not prove `AGENTS.md` was missed. A global rule may ask for another date style. Compare the active rules, then correct the conflicting line where it lives.

**A misleading pass:** the session opens `AGENTS.md` during the task and then follows it. That shows the file is readable, not that it loaded automatically. Repeat with a task that gives no reason to open the file, and check which files the session read.

## Make the change

Agree on the exact source and preview the edit. Keep a private copy of the original outside synced, shared and committed folders.

- To find the source that is winning, use [locate.md](../playbooks/locate.md).
- To replace one line in an existing file, use [change.md](../playbooks/change.md).
- To add a file or section, or change a setting in an app, use [operations.md](../playbooks/operations.md).
- To confirm the result, use [verify.md](../playbooks/verify.md).

If a client refuses an edit, stop that edit and report the refusal. Another client or an app screen is not a way around it.

## Package a skill as a plugin

A plugin is an optional wrapper. A plain skill folder works without one, so leave the skill unbundled for any client whose layout is not settled.

- **Starting points:** the [Claude Code plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference) and the [Codex plugins page](https://developers.openai.com/codex/plugins/). Their details are not summarized here. Read the current page for each client, and take field names and folder rules from it or from the client itself.
- **One observed layout:** one private bundle was observed with a single shared `skills/<name>/SKILL.md` tree, plus `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`, both at the package root. This shows the layout can exist. It does not show the layout is required, that either client loads the skill from it, or that anyone may install, enable or reach it.
- **Decide per client:** use a layout for a client only when its current docs describe it, or when you observed it and can say where and when. Write that source next to the package. Otherwise mark that client's layout **unknown** and ship the plain skill folder for it.

**Example.** Suppose the current Claude Code page documents the folder you need, and nothing current settles Codex. Bundle for Claude Code with that page named as the source. Give Codex the plain skill folder and note the open point.

**A misleading pass:** the client lists the plugin. A listing shows the package was found, not that the skill runs. Check with a real request in a fresh session, as [build.md](../playbooks/build.md) describes, and keep install and rollback as separate approved steps.

## When the interface is unfamiliar or has changed

1. Record the product name, visible version and wording on the screen.
2. Look for the control in the product's own settings and help.
3. Decide which case applies: you can change it here, another client you are authorized to use can change it, you can prepare the text for someone to paste, or an administrator must act.
4. If this client or an administrator shows that the control is not offered, mark it **unavailable** and date it. If no current official source or visible control settles the setting, mark it **unknown**. Either way, name the one screen, help page or administrator answer that would settle it.

Do not guess a file path from another product's layout. For example: "I can see a Rules screen, but I cannot tell whether it covers the remote workspace. Open that workspace and check whether the same rule appears there." You can still draft the rule while that is unknown.
