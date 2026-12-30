# Label map

The only list of job names and older aliases, and where each leads. The [router](../playbooks/router.md) reads it.

## Lookup

1. Ignore letter case and one leading slash or dollar sign.
2. Match the whole label first. If nothing matches, remove one leading `matt-` and try again.
3. A label found only inside quoted or pasted material selects nothing.
4. If nothing matches, the label is unknown. The router's unknown-label step applies.

## Local jobs

| Label | Job |
|---|---|
| triage | [triage](../playbooks/triage.md) |
| domain-modeling, ubiquitous-language | [domain-modeling](../playbooks/domain-modeling.md) |
| grill-with-docs | [grill-with-docs](../playbooks/grill-with-docs.md) |
| teach | [teach](../playbooks/teach.md) |
| writing-fragments | [writing-fragments](../playbooks/writing-fragments.md) |
| writing-shape | [writing-shape](../playbooks/writing-shape.md) |
| writing-beats | [writing-beats](../playbooks/writing-beats.md) |
| loop-me | [loop-me](../playbooks/loop-me.md) |
| wizard | [wizard](../playbooks/wizard.md) |
| handoff | [handoff](../playbooks/handoff.md) |
| retro | [retro](../playbooks/retro.md) |
| to-tickets, to-plan, to-issues | [to-tickets](../playbooks/to-tickets.md) |
| implement-spec | [implement-spec](../playbooks/implement-spec.md) |
| router, ask-matt, matt-pocock-knowledge-work, Matt's library, Matt method library | [router](../playbooks/router.md), which shows the whole catalog |
| codebase-design | [codebase-design](../playbooks/codebase-design.md) |
| improve-codebase-architecture | [improve-codebase-architecture](../playbooks/improve-codebase-architecture.md) |
| setup-ts-deep-modules | [setup-ts-deep-modules](../playbooks/setup-ts-deep-modules.md) |
| Repository Setup, repository-setup, setup-matt-pocock-skills | [Repository Setup](../playbooks/router.md#repository-setup) |
| setup-pre-commit | [setup-pre-commit](../playbooks/setup-pre-commit.md) |
| resolving-merge-conflicts | [resolving-merge-conflicts](../playbooks/resolving-merge-conflicts.md) |
| git-guardrails-claude-code | [git-guardrails-claude-code](../playbooks/git-guardrails-claude-code.md) |
| migrate-to-shoehorn | [migrate-to-shoehorn](../playbooks/migrate-to-shoehorn.md) |
| scaffold-exercises | [scaffold-exercises](../playbooks/scaffold-exercises.md) |
| perfect-docs | [perfect-docs](../playbooks/perfect-docs.md) |
| wait-what | [wait-what](../playbooks/wait-what.md) |
| wayfinder, decision-mapping | [wayfinder](../playbooks/wayfinder.md) |
| to-spec, to-prd | [to-spec](../playbooks/to-spec.md) |
| software-factory | [software-factory](../playbooks/software-factory.md) |
| claude-handoff | [claude-handoff](../playbooks/claude-handoff.md) |
| ea, chief-of-staff | [ea](../playbooks/ea.md) |
| writing-for-agents, writing-great-skills | [writing-for-agents](../playbooks/writing-for-agents.md) |

## External jobs

Check that the owner is available before sending the person there. The fallback runs when it is not.

| Label | Owner | Fallback |
|---|---|---|
| code-review | Coding Studio | [code-review](../playbooks/router.md#code-review) |
| diagnosing-bugs, diagnose | Coding Studio | [diagnosing-bugs](../playbooks/router.md#diagnosing-bugs) |
| implement | Coding Studio | [implement](../playbooks/router.md#implement) |
| pr | Coding Studio | [pr](../playbooks/router.md#pr) |
| prototype | Coding Studio | [prototype](../playbooks/router.md#prototype) |
| tdd | Coding Studio | [tdd](../playbooks/router.md#tdd) |
| grilling, batch-grill-me | Strategy Room | [grilling](../playbooks/router.md#grilling) |
| grill-me | Strategy Room | [grill-me](../playbooks/router.md#grill-me) |
| research | Knowledge Work Superpowers | [research](../playbooks/router.md#research) |
| to-questionnaire | Knowledge Work Superpowers | [to-questionnaire](../playbooks/router.md#to-questionnaire) |

## Labels that are easy to confuse

- handoff writes a portable note for a fresh agent. claude-handoff moves work into a new Claude Code session. Both are local.
- implement is an external job for one bounded change. implement-spec is local and builds tickets from an accepted spec.
- grill-with-docs is local and writes to authorized documents. grilling and grill-me are external and keep the result in the reply.
- The label chief-of-staff selects the local ea job. The product Chief of Staff is part of Curiosity Kit, its availability in this session must be checked, and a request that names the product keeps that choice.
- The label wait-what selects the local job. The product Explanation Studio is part of Curiosity Kit, its availability in this session must be checked, and a request that names the product keeps that choice.

## Inventory

There are 41 rows for 41 jobs: 31 local jobs in 30 playbooks and ten external jobs. Two local jobs, router and Repository Setup, share the router playbook. Each of the other 29 local jobs has its own playbook. No label is retired. Aliases never count as rows. [Sources](sources.md) records where the names come from.
