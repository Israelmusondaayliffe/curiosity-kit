# Lineage

## Source credit

Gauntlet adapts its central production loop from Matt Shumer's *How to Run a Gauntlet Loop* (https://somethingbig.ai/gauntlet-loop). The loop runs in this order:

1. A builder makes a piece.
2. A fresh critic who has not seen the builder's history finds the deficit that most changes the outcome.
3. The builder fixes that deficit.
4. A new critic retests the change.
5. The stronger version stays.

Gauntlet also takes two further ideas from the same piece: fixing the bar before work starts, and slicing the work into pieces that can each be shown on their own. The wording and examples here are written fresh for Gauntlet. Its ballot, panel, evidence-level and check rules are its own additions to the method, built on these ideas rather than claimed as new ones.

## Earlier method names

Some requests name earlier methods. Route each one by what the request is trying to do, never by the name alone. A name starts no engine, selects no separate skill and is not an alias.

| Request names | What it usually wants | Current owner |
|---|---|---|
| LoopKit | Build-and-critique iterations, or bounded serial iterations that survive interruption | Agent Ops |
| Loop Observatory | Progress, status or an audit of a run | Agent Ops, as read-only tracking that changes nothing |
| Operating Graph | Dependencies, write ownership and the order of work | Agent Ops, only when the owner explicitly asks for the graph |
| ProofLoop | A pass, fail or blocked [verdict](../playbooks/verdict.md) on actual artifacts, or [inspection](../playbooks/inspect.md) specific to a medium | Gauntlet, only when the owner selects and launches it. Recording lessons needs separate permission |
| memory | Context carried across sessions | Continuity Vault |
| matt-pocock-knowledge-work | A named knowledge-work method | Guided Methods, only when the owner launches it |
| data-storytelling-studio | Charts, dashboards or data reports | Charts and Reports |
| Scribe or cw-scribe | Writing in the owner's own voice | `writing-like-me` |

When the goal does not decide the row, ask the owner which outcome they want. If the current owner is not installed in this host, say so and do not imitate it.
