# Hosts and fresh reviewers

Read this before sending work to another agent, session or host. It helps you choose a route the current host can really provide and describe the independence it gives.

## Capability check

Use the live session's tool list, controls, help text and returned metadata. Do not spend a model call just to discover a feature. A setting's default, a model's description of itself and a name typed into a prompt do not confirm anything.

| Confirm | Accept as evidence | If it is missing |
|---|---|---|
| Dispatch | An agent or session tool available now | Use a person-opened session, or work alone |
| Fresh context | The host shows or documents that this route starts without the current conversation | Do not call the review blind |
| Identity | A distinct agent or session ID supplied by the host | The review cannot count toward a verdict |
| Model and effort | Values the host reports for that worker | Write "requested <value>, not confirmed" |
| Rights | The worker's actual tools and write access | If read-only is only an instruction, say so and compare file identities before and after |
| Return | A reply that can be tied to the worker's ID | Do not dispatch |
| Progress and cancellation | A visible status or stop control | Tell the owner what cannot be supervised or stopped before starting |
| Cost | A host limit or usage report | Count dispatches against the allowance and mark actual cost unknown |

Record what you found:

```text
Host and version: <shown by host | unknown>
Checked: <date and time with zone>
Worker and session ID: <host-supplied | unknown>
Model: <confirmed value | requested value, not confirmed>
Effort: <confirmed value | requested value, not confirmed>
Rights: <enforced read-only | instructed read-only | writable paths>
Not available: <list>
```

If a missing capability needs an install, setting or permission change, name the gap and refer it to Harness Engineering.

## Dated starting points

These entries were recorded on 26 December 2026. They tell you where to look. The live session decides.

| Host | Recorded | Check in your session |
|---|---|---|
| Codex; version not recorded | A coordinator could choose a subagent's model and effort, including High. That choice did not itself grant terminal access or another model. [Codex documentation](https://developers.openai.com/codex/plugins/) | Fresh context, returned identity, tools and cancellation. Desktop and cloud may differ. |
| Claude Code CLI 2.1.346 | Controls for model, effort, allowed tools, structured output and non-interactive print mode. [CLI reference](https://code.claude.com/docs/en/cli-reference) | Subagent dispatch, fresh context, returned identity and cancellation. Take exact option names from the installed version's help. |

## Choose a route on one host

Take the first route that meets the agreed proof. More reviewers cost more, so add them only when the agreement calls for them.

| Situation | Route | What you may claim |
|---|---|---|
| One important piece needs a challenge | One fresh subagent from the same model family. This is the default. | One independent finding within its scope |
| The owner agreed to a panel | A different fresh subagent for each role, as set out in [panel rules](evidence.md) | Only the panel shape that was completed |
| The owner authorized another model family, and this host offers it | A fresh subagent with that model confirmed | The same as above, plus family diversity |
| The host has no dispatch tool, but a person can open a new session | The person pastes the completed [assignment](../assets/assignment.md) and returns the full reply with the session ID | One independent finding if fresh context and identity are confirmed |
| No independent worker is available | Run the authorized deterministic checks, complete the assignment and state the exact question still open | Check results only. Any verdict that needs independent review stays BLOCKED. |

Send and validate the work through [dispatch](../playbooks/dispatch.md).

## Work across hosts

Use a second host when the owner wants a model, tool or environment the first one lacks. The owner must approve the named destination and the material it will receive. Existing access to an account or connection is not that approval.

1. Run the capability check on the receiving host.
2. Remove material the destination may not receive. If the review cannot work without it, stop and report the gap.
3. Send the completed assignment and the exact candidate and evidence files. Use a connection already authorized for this transfer, or have a person carry them.
4. Have the receiver confirm each file's identity before reviewing. A mismatch ends the attempt.
5. Return the full original reply with the host-supplied identity. A summary or retyped score cannot replace it.
6. Compare the returned identities with the assignment, then repeat the [peer check](../playbooks/advise.md#peer-check) before any handoff.

The first host's lead keeps the goal, allowance, assignments and decision. The receiving worker completes one assignment and returns. It does not start its own Gauntlet run, recruit helpers or send work onward.

## Name the independence you have

These are three separate properties. Report each as yes, no or unknown.

| Property | What creates it | What it can reveal | What it does not show |
|---|---|---|---|
| Separate judgment | A fresh worker who sees neither the author's reasoning nor earlier verdicts | A mistake the author or lead has stopped noticing | That the evidence itself is right |
| Different sources | Evidence with another origin, such as a new measurement, an original recording or a direct user observation | A faulty source or a shared false premise | That the reviewer is unbiased |
| Different model family | A confirmed model from another family | A blind spot particular to one family | Separate judgment, different sources or a correct answer |

A fresh same-family worker can overturn both the author and the lead by reopening the primary evidence. Two families reading the same flawed summary still share one source.

```text
Separate judgment: <yes | no | unknown>, because <host evidence>
Different sources: <yes | no | unknown>, because <origins>
Different family: <yes | no | unknown>, because <confirmed models>
```

## If a capability disappears mid-run

Stop new dispatches and tell the owner which capability was lost. Keep every completed reply. Mark unfinished reviews unknown, and do not fill them in yourself.

A lost connection does not prove that a worker stopped. Find each pending job by its identity through [resume](../playbooks/resume.md) before replacing it. Changing to another route needs new approval if it changes the destination, data shared, model family or allowance.
