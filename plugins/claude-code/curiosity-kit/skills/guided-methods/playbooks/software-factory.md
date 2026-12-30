# Software factory

Use this to design a system in which named tasks start from triggers and run to a finite end on disposable runners. The result is a design in the reply. Building, configuring or deploying any part of it is a separate request that needs the person to name the action and the destination.

What a task does inside its run, such as implementing or reviewing code, belongs to the person's own practice, or to Coding Studio when it is installed. This playbook designs the machinery around that work.

## Parts and boundaries

Name the product the person actually uses for each part. Where they have not said, write the role and mark the product open.

- **Ticket tracker:** holds the state of work. The factory reads tickets and writes only the fields the design names, such as a status or a link.
- **Ticket sources:** where tickets come from, such as a form, a review comment or a person. Each source writes to the tracker and never straight to a runner.
- **Git host:** holds code, branches and change requests. A runner writes only to the branches the design names for it.
- **Orchestrator:** turns triggers into runs, holds the run records and enforces limits. It is the only part that starts a runner.
- **Runner:** a fresh environment for one run that keeps nothing afterwards. Anything that must survive goes into a durable record.
- **Observability:** logs and metrics read from every part. It changes nothing.

With no orchestrator in place, a person can play that role by hand, reading the run record before each launch. The design holds either way.

## Steps

1. **Name each task** with its input, its output and its finite end, such as "implement-ticket: from a ready ticket to an open change request, or a recorded stop". Done when every task has an end a run can reach.
2. **Name each trigger:** the event, the task it starts and the run key, made of task name, ticket ID and ticket revision. Done when two identical events produce the same key.
3. **Define the durable record** for each run: key, attempt, state, each external effect with where it lives, and the end reason. Done when a new runner could continue from the record alone.
4. **Make each effect idempotent.** Before an effect, read the record, then the destination. Act only when both show the effect absent. Done when replaying any step after a crash adds no duplicate.
5. **Handle manual changes.** At each checkpoint the runner compares the ticket revision and the branch head with what the run started from. A mismatch ends the run as superseded and leaves the person's change untouched. The change is itself an event that triggers a fresh run. Done when no run writes over a human edit.
6. **Set limits:** attempts per key, time per run and total cost. A run that reaches a limit ends with its reason recorded. Done when every limit has a number or is marked open.

## Example event sequence

1. Ticket T-42 reaches revision 3 and is marked ready. Key: implement-ticket, T-42, r3.
2. The orchestrator writes record R-1 as started, attempt 1, and launches a runner.
3. The runner pushes branch factory/T-42-r3. R-1 records the push.
4. **Failure:** the runner is lost before opening a change request. R-1 reads "pushed, change request unknown".
5. Attempt 2 starts on a fresh runner. It reads R-1, asks the git host for a change request from that branch, finds none and opens one. R-1 records it.
6. While attempt 2 waits on checks, a person edits T-42 to revision 4. At the next checkpoint the revision differs, so R-1 ends as superseded and the change request and the edit stay as they are.
7. The edit triggers key implement-ticket, T-42, r4 as run R-2 on a fresh runner. Observability shows R-1 superseded and R-2 started.

A plausible wrong design has attempt 2 open a change request without asking the git host. If attempt 1 had opened one before its response was lost, the ticket would end up with two.

## Check

- Every task has a finite end and every trigger yields a key.
- Replaying each step of the sequence against its record adds no duplicate effect.
- Every manual change ends the current run and starts a new one.
- The design claims no deployment and names no write beyond the reply.
