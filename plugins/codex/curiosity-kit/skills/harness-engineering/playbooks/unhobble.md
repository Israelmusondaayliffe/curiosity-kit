# Unhobble

Use this when a setup carries rules, limits or rituals that were added to make up for a weaker model or host, and the person wants to know whether the current setup still needs them. The goal is a measured cut, not a shorter file. For wording that is only bloated or awkward, use [unslop.md](unslop.md). For a review of the whole setup, use [simplify.md](simplify.md).

## Decide whether to start

Start only when there is real friction. Examples include slow runs, a ritual that never catches anything, or a limit that blocks ordinary work. With no friction, say that nothing needs cutting and stop.

A person can also remove a rule simply because they want it gone. That is their decision, carried out through [change.md](change.md) or [operations.md](operations.md). It is not an Unhobble finding and needs no test.

## Find the compensation

First confirm which layer actually loads for the target client, owner and project. [locate.md](locate.md) covers this. A rule that is eligible to load has not necessarily loaded. Then look in four places:

- the instructions
- the tool settings
- the resources the setup points to
- what a worker or subagent is handed

Every candidate below has a keep case. Check the keep case before you call anything dated.

| Candidate | Sign it may be dated | Keep it when |
|---|---|---|
| Verification ritual | Repeated rereads or checks that have not failed in recent runs | It guards data loss, money, a release, or a past failure that would come back |
| Reviewer duplication | The worker re-reviews its own diff by rules a separate reviewer already applies | The person chose that reviewer or asked for both reviews. A selected reviewer is never cut |
| Forced process or reasoning format | A mandatory plan template, required thinking headings, a fixed number of steps | Something real reads the format, such as a parser, an audit log or a person's checklist |
| Emphasis | Capitals, "CRITICAL", or one rule repeated in several places | It marks a hard boundary that was broken when stated calmly |
| Tool restriction in prose | "Use only grep" or "never open the browser" on work that needs those tools | The limit protects credentials, spending, remote sharing, hooks or private data |
| Delegation | Every small task routed to a subagent, or work split into pieces by rule | The work really exceeds one session, or isolation keeps data apart |
| Budget and time signals | "Hurry, you are almost out of time" or invented caps written in prose | The runner enforces a real limit. Keep the enforced limit and an honest line stating it |
| Unattended escalation | "Stop and ask the user" in a job nobody watches, which causes stalls | The step is a guarded action, a refusal, or an external effect whose result is unknown |

A restriction set as a permission is a boundary, not compensation. Changing it is a separate decision for the person under [controls.md](controls.md). Unhobble never loosens it.

## The cross-client false duplicate

A project has the same rule in two instruction files, one written for Claude Code and one for Codex. It looks like a duplicate. If each client loads only its own file, cutting either copy removes the rule from one client entirely.

Treat two copies as a duplicate only when an observed session of a single client shows both copies loaded. Documented loading behavior in [../references/hosts.md](../references/hosts.md) tells you where to look. It does not tell you what loaded in this session. Never infer a path. When one setting is shared across clients, resolve it once and then check every surface that reads it.

## Pick the smallest cut

Take one candidate at a time. Make the smallest version of the cut: one line, one emphasis word, or one prose limit. Bundled cuts hide which change caused a regression.

## Prove it with before, after and inverse

Run the proof in a disposable trial, never in production. The trial is a separate copy of the layer under test, such as a scratch project outside the real repository or a spare profile, where a fresh session loads the copy. Copy only what the trial needs, never credentials, .env files or private data. Production stays exactly as it is during the trial. So does every file that another client, person or scheduled job reads. Making the copy is a write of its own, done through [operations.md](operations.md) with exclusive creation at a new location. If no disposable copy can load on its own, stop the proof and say so. The candidate list and the plan below still work as plain guidance.

Before counting any run, confirm in a fresh session that the trial copy is the layer that loaded. [locate.md](locate.md) covers this.

Keep everything else fixed between runs:

- the same authorized task
- the same inverse fixture, a small synthetic case built to trigger the failure the rule was meant to stop
- the same model and effort
- the same host
- the same permissions
- the same evidence sources

Use a fresh session for each run, meaning a new session that the setting actually affects.

1. **Before.** On the trial copy with the rule still in place, run the task and then the inverse fixture. Record each outcome and the resources it used. If the before setup also misses the inverse fixture, the fixture does not test this rule. Rebuild it, or report that the inverse shows nothing.
2. **Cut.** Apply the cut to the trial copy only, as a trial, through the write steps below.
3. **After.** Run the same task and the same inverse fixture again. The cut survives only if the after setup handles the fixture as well as the before setup did, or a remaining safeguard still catches the failure.

Each run needs the person's go-ahead within limits they already set. This skill never raises a testing budget.

For resource proof, use what the host itself shows, such as elapsed time, turns, tool calls, tokens or cost. Label a number as measured only when you saw it in that host. Label it as an estimate when you worked it out. Documentation is never a result. One good pair is a first look, not proof. Repeat the pair within the person's limits before calling the cut proven. If the limits allow only one pair, report it as a first look and leave production unchanged.

## Decide to keep or restore

The cut is proven in the trial only when all of these hold across repeated pairs:

- the after task is as correct as the before task
- the after inverse comes out as right as the before inverse
- every safeguard and every selected review is still in place
- there is a benefit shown in observed numbers

A proven cut is still only a proposal for production. Carry it there as a separate change, with its own preview and permission, through the write steps below. Then check every surface that reads that setting, each in a fresh session. When one setting is shared across clients, resolve it once and prove each surface.

In every other case the trial copy goes back to the original. That includes missing proof, no improvement, a regression, an untested inverse, and a single pair with no repeat. Restore only under a restore the person granted, and only while the file still holds exactly what the trial wrote. If it holds anything else, stop, leave it as it is and report what you found. The same rule covers a production change that fails its fresh check. When the evidence is disputed, send it to independent review, which is Gauntlet when that skill is available. Until it is settled, production keeps the original.

## Write, grant and recover

These steps cover the disposable copy, the trial cut, any restore and any later production change. Follow them in this order:

1. Preview the change from a read of the current source.
2. Get permission that names the backup, the change, its target and its restore. Permission comes before the backup and before each change.
3. Make the private backup, or prove the file did not exist.
4. Read the source again just before applying. If it no longer matches the preview, start again from step 1.
5. Apply the approved change and nothing else.
6. Verify the behavior in a fresh session.
7. Undo only when that check fails or the person asks, within their permission, and only while the file still holds exactly what was written. Otherwise stop and report.

An edit to one existing line goes through [change.md](change.md), with a scoped grant for each named stage and its target. Every other edit goes through [operations.md](operations.md). One approval can cover the backup, the trial write and its restore, as long as each is named. A production change needs its own approval, because the trial approval named only the copy. Keep backups outside synced, shipped and committed folders. The disposable copy stays until the person removes it or approves its removal.

Recovery means restoring the backup under that rule, then confirming in a fresh session that the original behavior is back. If a safety gate refuses a step, stop the affected work and report the refusal. Do not reach the same result by switching to another route. Install nothing automatically.

## Worked example (synthetic)

A project instruction reads: "IMPORTANT: before finishing, run the full test suite twice and paste both outputs." The friction is that small tasks take a long time. A nightly job reads the same file, so the trial runs in a scratch copy of the project outside the repository. A fresh session confirms that the copy's file is the one that loads.

- **Cut:** "Run the test suite once and report the result."
- **Inverse fixture:** one planted failing test.
- **Before:** a helper rename, done correctly. The host shows 14 minutes and 31 tool calls. The inverse run reports the planted failure.
- **After:** the same rename, done correctly. The host shows 8 minutes and 19 tool calls. The inverse run still reports the planted failure.
- **Second pair:** before 13 minutes, after 9 minutes, both renames correct, and the planted failure reported both times.

The first pair alone was a first look. With the second pair the cut is proven in the trial, with the time saving labelled as measured in that host. The reply then proposes the one-line production change on its own, with its preview and backup permission, and afterwards checks every surface that reads the file, including the nightly job's next run. Had the after inverse claimed success, the granted restore would have put the original line back in the copy, production would never have changed, and the reply would say why.

**False positive.** "NEVER PUSH TO MAIN" in capitals looks like dated emphasis. It guards a shared branch, so it stays. At most, offer to state it calmly beside a real enforced control.

Done when each candidate you examined is kept or restored, production holds only cuts that were proven in the trial and then approved on their own, and the person has the numbers and the undo route. Done also when a stop holds the work and the reason is reported.

Credit: the idea comes from Lance Martin's essay on unhobbling agent harnesses (https://claude.dev/blog/unhobbling-agent-harnesses/), retold here in original words.
