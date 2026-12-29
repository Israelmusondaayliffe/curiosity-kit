# Build a reusable skill or plugin

Use this when the user wants their own repeated work, or a method, turned into a skill or plugin. Never install or enable anything without the user's explicit authority for that exact step.

## 1. Name the kind of build

| Kind | Source of truth | What to produce |
|---|---|---|
| Repeated workflow | The user's real runs | The steps they already take, with done-conditions |
| Expert or source method | Named sources and the user's corrections | A sourced map, then a skill built from it |
| Standalone skill authoring | The user's goal and examples | A skill drafted directly, with no map |

If a method-capture specialist such as Method Distiller is installed, offer it once. Whatever the user decides, the local method below still works.

## 2. Collect from real goals

- **Goals:** two or three real requests the skill must handle, in the user's own words.
- **Near-misses:** two or three requests that sound similar but belong elsewhere.
- **Conditions:** every rule, exception, exclusion, order of sources and limit the user or the sources state.
- **Privacy:** for each source, mark whether it is shareable or private, and who must be credited. Private text, names, client details and machine paths never go into a shareable package.
- **Held-out examples:** keep one or two of the user's own examples out of the draft. They test fidelity later.

## 3. Map, then pause, for a method build

Write a reviewable map. Use one line per rule or fact, each with:

- the condition it applies under
- its source
- whether it is known, unknown, or "depends on" a stated factor

The user's corrections outrank published sources. Record both, and note where they differ. Show the user the map with the open items listed. Write nothing until the user approves it.

The step is done when every material condition has a map line, and the user has approved the map in their own words.

## 4. Draft the package

Keep the package minimal and cross-host:

- `SKILL.md` contains a name and description, the steps, the rules, and the limits it does not cover.
- Add direct files one level down, in `playbooks/`, `references/`, `scripts/` or `assets/`, only when a step points to them.
- For a plugin bundle, read the packaging section of [../references/hosts.md](../references/hosts.md). Use a layout for a client only when that client's current docs, or an observed layout with its source written down, settle it. Otherwise ship the plain skill folder for that client. It keeps working without a bundle.
- Name the skill after the job a user would ask for. Codex may not show descriptions, which is unverified, so the name must carry the job by itself.
- Leave out fixtures, development notes, backups, private data, local paths and host identity. Leave out generator metadata.
- Never hardcode a model or effort.
- Add a user README only if the package will be shared.

## 5. Validate before any install

Check the package in this order:

1. **Shape:** every link resolves, no file sits unreferenced, and the frontmatter name matches the folder.
2. **Fidelity:** run the held-out examples against the draft. A wrong or missing answer disproves fidelity. Trace it to a map line or a missing condition.
3. **Delivery and recovery:** a real request reaches the skill. The skill handles a near-miss by saying it does not apply. A blocked step reports "blocked" rather than "done".
4. **Behaviour tests:** use [evaluate.md](evaluate.md) for any live or matched test. Each one needs its own authorization.
5. **Plugins or servers you did not write:** inspect them with [inspect.md](inspect.md).

## 6. Repair in stages

Fix one failed check at a time and rerun only that check. Change the line that caused the failure. Do not add rules for the single example that failed. If a repair leaves the same check failing, stop and report it with what was tried.

## 7. Release and install, as separate steps

- **Release check:** the package passes step 5 and contains no private material. The README states its limits.
- **Install:** only with explicit authority for the host, the location and the version. Before copying, keep the previous version untouched in a separate place the user approves, and list the files it holds. Never overwrite an existing folder silently. Backup and restore for a folder are done by hand.
- **After install:** in a fresh session, ask a real request and record what happened, seen-in-host or unknown.
- **Rollback:** with the user's approval for that exact scope, remove only the files this install added, restore the kept previous version, compare its file list with the one recorded, then confirm it with the same request.

## Example: a weekly dependency-notes workflow

The user says: "Every Friday I write dependency notes the same way. Make it a skill for both hosts."

- **Kind:** a repeated workflow.
- **Goals:** "draft this week's dependency notes", "summarise what changed in the lockfile".
- **Near-miss:** "upgrade the packages". That is a change, not notes.
- **Condition:** never name the internal mirror host. The user marked it private.
- **Held-out example:** last Friday's notes.
- **Draft:** a `SKILL.md` with four steps and one reference that holds the note layout. No scripts.
- **Validation:** the held-out week surfaced a missing "security-only" section, which became a new map line. The near-miss was declined correctly.
- **Install:** the user approved Claude Code only. Codex is left for a later approval.

## Manual path

Every step above works with a text editor and the user's examples. No helper or network is needed.
