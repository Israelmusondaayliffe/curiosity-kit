# Inventory

You reach this file from [../SKILL.md](../SKILL.md) after the request check. Host views, redaction rules and the record format are in [../references/hosts.md](../references/hosts.md).

## Steps

1. **List the surfaces.**
   - Take the surfaces in scope for the pinned host: plugins, skills, hooks, servers, account connectors or apps, permission records, loose copies and leftovers.
   - Remove any surface the user excluded.

   Done when each in-scope surface appears once.

2. **Assign a reader.**
   - You read a surface yourself when a supported read-only view is available to you now.
   - Otherwise the owner reads it, following the host steps, and gives you a sanitized summary.

   Done when every surface has a reader.

3. **Observe fresh.**
   - Read each surface in this session, not from memory or an old report.
   - Give each surface one status: observed, denied, skipped, stale, unavailable or conflict.

   Done when every surface has exactly one status.

4. **Capture the items.**
   - For each item on an observed surface, fill in the fields below.
   - Fill in only what the view shows.

   Done when every visible item has at least an alias, kind, surface, scope side and evidence level.

5. **Sort.** Keep these groups apart:
   - project overrides and home defaults
   - active entries and catalog listings, caches, copies and history
   - entries that share a label

   Done when no item sits in two groups.

6. **Report.**
   - Use the report shape in section 5 of SKILL.md.
   - If a later comparison is likely, also write a record in the format given in hosts.md.

   Done when every gap has a reason and a next check.

## Item fields

| Field | Notes |
|---|---|
| alias | One alias per registration. Two "Import calendar" entries get two aliases. |
| kind | plugin, skill, hook, server, connector, loose, grant or leftover |
| scope side | home default, project override, account or unknown |
| provider, source key | Use aliases. Add "remote, may change" for a marketplace, repository or URL source. |
| version | As shown. |
| auto-update | on, off or unknown. Fill in only if shown. |
| market label | Fill in only when actually shown. |
| destination | Where it acts: local files, shell, network service, account app or other. |
| affects | Apps or users, by alias, when known. |
| enabled | As shown. This does not prove the source is reachable. |
| evidence | registered, loaded or executed: the highest level actually seen. |
| count, time | When known. |
| confidence | high, medium or low |

## Example (synthetic)

```
Shelf Check · claude-code · user u-1 · project proj-a · 2026-12-26 09:40Z
Observed: plugins 2, skills 1, hooks 0
Gaps: account connectors, denied (owner did not open the account page)
      permissions, skipped (outside the request)
- plugin cal-import-a · project override · source mkt-1 (remote, may change)
  · 1.2.0 · enabled · registered · observed · high
- plugin cal-import-b · home default · source mkt-2 (remote, may change)
  · 1.2.0 · disabled · registered · observed · high
  Same label "Import calendar" and same version as cal-import-a. Ownership not shown.
- skill notes-sum · home default · local · version unknown · loaded · reported · medium
Not counted: 1 catalog listing, 1 cached copy of cal-import-a
Next check: open the entry details for cal-import-a to see whether its source is reachable.
```
