# Unhobbling patterns

<!-- context-scan: catalogue -->

Instruction patterns that helped weaker models and now cost more than they help. Each entry gives the signal to look for, why it costs more on a capable model, the correction, and when to keep the text. A pattern match is a hypothesis to test with [the unhobble playbook](../playbooks/unhobble.md), not a reason to change a line by itself. A scanner flag never changes a file.

Before any entry, check the keep list: user policy, authority and approval gates, privacy and safety rules, explicit-selection gates, exact scripts for fragile operations, non-obvious domain knowledge and gotchas, final checks against written criteria, and license notices and credits.

## Boosters

- **Signal:** capitals, "CRITICAL", "IMPORTANT", bare "MUST" or "NEVER" on ordinary steps, "be careful", "be very careful", "extra careful".
- **Cost:** a capable model takes emphasis literally and over-applies it, which makes it rigid and buries the few rules that really matter.
- **Correction:** state the instruction plainly, with its reason.
- **Keep:** the rule itself when it is policy, authority, privacy or safety. Plain wording keeps the rule; only the emphasis goes.

## Verification rituals

- **Signal:** "double-check", "re-read", "look it up again", "re-check every", a check after each step, repeated "test your work" lines.
- **Cost:** extra turns and tokens with no accuracy gain, and churn from re-opening finished work.
- **Correction:** one final check against written criteria. Move exact checks into scripts or tests that the change cannot edit, and run the cheapest checks first.
- **Keep:** the final check against written criteria, real executable tests, checks around fragile operations and evidence-backed completion.

## Stacked reviewers

- **Signal:** "two independent reviewers", a reviewer for each step or part, "review after every", "after each step, review".
- **Cost:** cost multiplies, reviewers disagree on taste, and the extra passes do not find more real defects.
- **Correction:** one reviewer over a few rounds. Set a review limit per task from its risk and record it; reaching it hands open findings to the user and never marks the work done.
- **Keep:** independent review that the owner's policy requires for a specific kind of output, such as material that will be published, and review or consensus rules the owner set for an explicitly selected workflow.

## Reasoning scaffolds

- **Signal:** required thinking or brainstorm tags, "use the think tool", "write out your reasoning", mandatory step-by-step sections before an answer.
- **Cost:** current models reason without being told; forced visible reasoning adds length and leaks deliberation into deliverables.
- **Correction:** ask for the result with a concise rationale, calculations where they help, or observable evidence.
- **Keep:** a required output format the work relies on, and shown calculations a reader needs to check.

## Fixed step sequences without a reason

- **Signal:** many numbered "Step" or "Phase" headings that impose an order nothing depends on, with no line saying why.
- **Cost:** blocks a better path, forces steps that do not apply, and treats completing the list as completing the work.
- **Correction:** state the outcome and the one ordering that matters, with its reason.
- **Keep:** orderings that protect something, such as backup before write, freeze before review, approval before action and verify before reporting done, and exact scripts for fragile operations.

## Narrow tools

- **Signal:** wrappers or rules that expose one small slice of a capability, bans on general tools, or many single-purpose calls for one job.
- **Cost:** more turns, brittle workarounds, and failures when the task falls just outside the slice.
- **Correction:** give the general capability and state its boundaries as policy.
- **Keep:** a restriction that is an authority, privacy or safety boundary.

## Mis-calibrated sub-agents

- **Signal:** "always delegate", "spawn N", "at least N workers", fixed team sizes, workers briefed with too little context, or a smaller model required by rule rather than by fit.
- **Cost:** coordination overhead, lost context, duplicated work and weaker results than one capable agent would produce.
- **Correction:** delegate when the work splits into disjoint parts large enough to justify it, and brief each worker with the goal, scope and what is already known.
- **Keep:** separation a check depends on, such as a reviewer that must not see the answer key or the author's reasoning, and a model the user selected.

## Undersized limits and missing time or progress signals

- **Signal:** small fixed caps on turns, tokens, iterations or words with no stated reason; no elapsed-time signal in a long run; no rule on when to report progress.
- **Cost:** work stops before it finishes or rushes to fit, and the agent cannot tell how far along it is.
- **Correction:** choose finite bounds sized to the planned work plus a stated recovery margin. Expose elapsed time where a run is long. Say how often to update and what to report, and skip routine updates when nothing changed.
- **Keep:** limits the user sets, honored exactly; finiteness; no silent expansion of a bound; budget limits the owner sets.

## No problem-report path for unattended runs

- **Signal:** instructions that describe only success, with nothing on what to do when blocked.
- **Cost:** a blocked run stalls, quietly substitutes a different result, or reports done when it is not.
- **Correction:** define how to verify the result. When an approach hits an obstacle, change approach within scope and continue. Ask before substituting a different result. When a blocker affects only part of the task, finish the rest and report what was not done and why.
- **Keep:** stop conditions, fail-closed behavior on invalid state, and approval stops.

## Safety stops are not rituals

A no-progress stop, which ends a run when a pass makes no progress toward the target state, is a safety stop, not a review ritual. So is an owner-set consensus rule. Neither is an anti-pattern; leave both unchanged unless the owner decides otherwise.
