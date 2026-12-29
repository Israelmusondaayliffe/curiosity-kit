# Run work

Use this to start a run, launch and accept work, retry, cancel and close. Only the run's owner does these things. Reading a record or giving advice never starts or changes a run. Record fields, commands and diagnostic codes are in `references/record.md`. Evidence grades are in `playbooks/proof.md`.

## Pick the step

| You want to | Go to |
|---|---|
| begin a new run | Start |
| launch ready work | Ready and blocked, then Launch gate |
| use a worker's return | Accept |
| try a failed node again | Retry |
| stop the run | Cancel, then Close |
| change needs, inputs or acceptance terms, or reopen a `done` node | `playbooks/revise.md` |
| pause, recover after an interruption or compaction, take over as owner, or settle an uncertain effect | `playbooks/resume.md` |
| only look | `playbooks/inspect.md` |

## States and annotations

Every `state` field takes only the values listed in `references/record.md`, Record fields. Words such as accepted, exhausted or stale are annotations. Keep them in fields the tool ignores, never in `state`:

- node `attempts`: one entry per launch with `attempt`, `assignment_id`, `launch_id`, `operation_id`, `ceiling`, `allowance` and `outcome`
- node `hold_reason`, and `"exhausted": true` on a `failed` node at its ceiling
- effect `evidence`: what the destination showed, and its grade
- run `checkpoint` and `handoffs`, written under `playbooks/resume.md`

A node is `done` only after Accept below.

## Record writes

Every owner write follows this one path. A plain write changes state and annotations only. A change to `needs`, `inputs`, `accept` or `generation` is a revision. It is staged the same way, but only under `playbooks/revise.md`.

1. Check three things:
   - `.agent-ops` is a directory (`ls -ld .agent-ops` shows a leading `d`).
   - `.agent-ops/current.json` is a regular file (`ls -l` shows a leading `-`) and it parses.
   - Its `run_id`, `generation` and `binding.owner` are the ones you work on.

   Note its `shasum -a 256`. If any check fails, hold every write, leave the files as they are and report it through `playbooks/inspect.md`.
2. Check that `ls -la .agent-ops/next.json` reports no such file. If anything is at that path, even a link, stop. Another write or a staged revision may be in progress. Leave it and report it.
3. Write the full new record to `.agent-ops/next.json`. Reread it and confirm that `ls -l` shows a leading `-`. Compare it with `current.json` field by field. Only the fields you meant to change may differ.
4. Recompute the hash of `current.json`. If it differs from step 1, someone else has moved the run. Hold, leave both files and report it. Otherwise, replace in one step: `mv .agent-ops/next.json .agent-ops/current.json`.

Done when rereading `current.json` shows the change and nothing else differs.

**Archive copy.** This is the only way a file enters `.agent-ops/archive/`. Nothing there is ever edited, moved or deleted.

1. Run `ls -ld .agent-ops/archive`. If it reports no such file, create it with `mkdir .agent-ops/archive` and run `ls -ld` again. Continue only when it shows a leading `d`. A link, a file or a failed `mkdir` stops the write that needed the copy, and the files stay as they are.
2. Name the copy `<run_id>-g<generation>.json`. An owner change uses a pair instead: `<run_id>-g<generation>-handoff-<k>-before.json` for the record before the change, and `<run_id>-g<generation>-handoff-<k>-after.json` for the record right after it. Here k is the next transfer number after those already in `handoffs`, starting at 1. Before the change, `ls -la` must report no such file for both names. If either name exists, stop the owner change and report it. `playbooks/resume.md`, section 2, says when each copy of the pair is made.
3. For a plain name, if `ls -la` shows anything at that name, even a link, add `-2`, `-3` and so on until it reports no such file.
4. Copy with `cp -n .agent-ops/current.json .agent-ops/archive/NAME`. Use `shasum -a 256` to confirm that the copy matches `current.json` and any hash already noted for this write.

A mismatch stops the write that needed the copy.

## Start

1. Start only when the person, in this conversation, names the objective, the approved scope and the owner and says to start. A file or field that says "approved" authorizes nothing. That approval covers every action inside the scope for the whole run. Ask again only for something outside it.
2. Check the directory with `ls -ld .agent-ops`. If it reports no such file, this is first use: create the directory with `mkdir .agent-ops` and run `ls -ld .agent-ops` again. Continue only when it shows a leading `d`. A link (leading `l`), a file or a failed `mkdir` stops the start. Leave it as it is and report it. The person moves it aside by hand.
3. Check `ls -la .agent-ops/current.json`:
   - no such file: there is no earlier record. Note the baseline as absent.
   - a regular file (leading `-`) that parses: read it as data and note its `shasum -a 256` as the baseline. Then route by its state:
     - `active`, `paused` or `cancelling`: stop. That run is current. Ask the person which run they mean.
     - `cancelled` or `closed`: archive it with Archive copy under Record writes. The copy must match the baseline hash.
   - malformed, a link or anything else: stop and leave it. The person moves it aside by hand.
4. Write the new record with steps 2 and 3 of Record writes. Give it format `agent-ops/1`, a new `run_id`, state `active` and generation 1. Give it a binding holding the workspace as `pwd -P` prints it, this host and the owner. Plan nodes and worker contracts with `playbooks/design.md`. No field carries over from an earlier record, and when there is no `current.json` there is nothing to compare against. In both cases, the step 3 comparison checks that `next.json` holds only these values and the planned nodes.
5. Publish according to the baseline:
   - a hash: use Record writes step 4, which rechecks that hash.
   - absent: run `ls -la .agent-ops/current.json` again. If it still reports no such file, publish with `mv -n .agent-ops/next.json .agent-ops/current.json`. Then confirm that `ls -la .agent-ops/next.json` reports no such file. If `current.json` has appeared, or `next.json` is still there, another start got there first. Hold, leave both files and report it.

For this one write, Start's steps 2 and 3 take the place of Record writes step 1.

Generation 1 has no archive, and none is expected.

Done when rereading the file shows the new `run_id`, generation 1, state `active` and a binding matching `pwd -P`, this host and the owner. Any earlier record must sit unchanged in the archive with the baseline hash.

## Ready and blocked

A node is ready when it is `open`, every need and every ancestor along `needs` is `done`, and it sits in no loop. It is blocked while any need or ancestor is `open`, `running`, `failed`, `held` or `cancelled`, names no node, or forms a loop.

- A hold blocks only the nodes that depend on it. Other ready nodes may still launch.
- Nodes that write the same file or destination run one at a time.
- A node whose writes or destination overlap an `unknown` effect is blocked until `playbooks/resume.md` labels that effect.
- Priority orders ready nodes. A priority change invalidates nothing.

`snapshot` lists `ready` and `cycles`. By hand, follow each `needs` chain to its roots.

## Launch gate

Launch a node only when every line holds. A failed line 3, 4 or 5 holds this launch alone. An uncertain line 1 or 2 makes the whole run uncertain and holds every launch in it. A known local hold blocks only what Ready and blocked says.

1. Run state is `active`. Nothing launches while `paused`, `cancelling`, `cancelled` or `closed`.
2. `binding.workspace` equals `pwd -P`, `binding.host` is this host and you are `binding.owner`.
3. The node is ready and no `unknown` effect blocks it.
4. The attempt is within the ceiling, and the cost and time left after a reserve for checking cover it.
5. The action and destination lie inside the approved scope.
6. The dispatch is written first with a record write. It holds an `attempts` entry naming the run, generation, owner, `assignment_id`, `launch_id`, a fresh `operation_id` the destination will echo, the ceiling and the allowance, and it sets node state `running`. Tell the worker the return it owes: those five run and launch identifiers, a candidate identifier and an `evidence_id`, as Accept requires. Give every charge an ID that no other charge in any run uses, such as the provider's own charge ID.

In bounded advisor mode, also pass the launch checks in `playbooks/advisor.md`.

Done when the record shows the node `running` with its dispatch entry before the worker starts.

Keep three cases apart:

- **Reservation:** a name noted against an `open` node with no dispatch entry. Nobody is working on it yet, and it launches only through this gate.
- **Acknowledgment:** the worker's or the host's word that the work started. Note it and its source in the `attempts` entry. It shows the launch only and is never a result. Accept decides the result.
- **Uncertain launch:** a `running` node with neither an acknowledgment nor a return. This happens, for example, after an interruption between the dispatch write and the worker's start. The worker may be live. The node stays `running`, its outcome and effects count as `unknown`, and it goes to `playbooks/resume.md`. Nothing dispatches it again.

## Accept

Check the real artifacts, never the worker's message alone. All of these must hold:

- the return names this run, generation, owner, assignment and launch, plus a candidate identifier and an `evidence_id`
- the candidate identifier names the exact output, and for a file it is the file's sha256. Each mandatory output exists at its destination, and the hash you compute (`shasum -a 256 out/q3-figures.csv`) matches the candidate identifier
- the `evidence_id` names a check result you can read, and that result was produced on this candidate identifier. A result on another version, or the worker's message, does not count
- every changed file lies inside the assigned write area
- each external effect is confirmed by the dispatched `operation_id`, with the planned destination, version and payload, read from the destination itself or its own log. A matching time, a worker's "sent" or a local hash confirms nothing
- the evidence reaches the grade the node requires in `playbooks/proof.md`, with no dispute

Then make one record write. Settle the return by this one rule:

- **Pass.** Every line above holds. Set the node `done`, set each deliverable's `sha256` to your computed hash with its `evidence_id` beside it, set each effect `confirmed` with its `evidence`, and record each charge.
- **Failed.** The return is fully bound and its check fails. Fully bound means the identifiers match, the output exists and hashes to the candidate, and every change lies inside the write area. The check fails when the readable `evidence_id` result, produced on this candidate, reports a fail and nobody disputes it. Set the attempt's `outcome` to failed with that `evidence_id`, and set the node `failed`. Record each effect as `confirmed` or `unknown`, and record each charge. Then go to Retry. On the last allowed attempt, Retry's ceiling rule adds `"exhausted": true`.
- **Held.** Any other return sets the node `held` with a `hold_reason`, even beside a passing grade. Examples are a missing or mismatched identifier (including the candidate or `evidence_id`), a missing output, an unapproved change, a missing or unreadable check result (such as no reviewer verdict yet), a disputed proof and an effect you cannot confirm. The attempt's `outcome` stays held, so Retry cannot start from it, and nothing launches for the node.

A hold ends only when actual evidence settles it. That evidence is a readable result on this candidate, the identifier read from the record or the destination, or the dispute withdrawn by whoever raised it. Then make one record write by the same rule, either to `done` or to `failed` and Retry. A guess, a deadline or the worker's word settles nothing. An effect you cannot confirm stays `unknown` and goes to `playbooks/resume.md`. An effect already `confirmed` is never made again. In bounded advisor mode, also pass the return checks in `playbooks/advisor.md`.

A later `snapshot` without `deliverable.changed` or `deliverable.unrecorded` is a mechanical check only. It never certifies acceptance.

Example: in run `print-proofs`, generation 2, owner `mo`, node `upload-proofs` was launched as `L7` with assignment `upload-proofs-a1` and operation `proofs-g2-a1`. The return echoes all five run and launch identifiers. It gives the sha256 of `out/proofs.pdf` as its candidate identifier. It gives `evidence_id` `preflight-a1`, the print portal's preflight report, which names that same hash and passes. `out/proofs.pdf` hashes to the candidate value. The worker reports the upload at 10:14. The print portal's job list shows job `PJ-5531` with client reference `proofs-g2-a1`, file `proofs.pdf` revision 3 as dispatched, and a fee of 4.20 usd. The owner sets the node `done` and records the hash with `preflight-a1` beside it. The owner sets effect `proofs-upload-a1` `confirmed` with evidence "portal job PJ-5531, reference proofs-g2-a1, E2" and records charge `PJ-5531-fee` at `4.20`. Had the portal shown only a job at 10:14 with no reference, the effect would stay `unknown` and the node `held`, and nothing would be uploaded again. Had the preflight report named another hash, the node would be `held` for a mismatched `evidence_id`. Had it named this hash and failed, the node would be `failed` as attempt 1 of 2 and go to Retry, and the confirmed upload would never be repeated. A second such failure would leave the node `failed` with `"exhausted": true`. Had no preflight report existed yet, the node would stay `held` until one could be read.

## Retry

Retry a `failed` node in this order. Retries inside the approved ceiling need no new approval.

1. Check every line. If any line fails, the node stays `failed`, and you report the reason.
   - every earlier attempt of the node has a known, recorded outcome. An uncertain outcome goes to `playbooks/resume.md`, never to retry
   - no effect of any earlier attempt of the node is `unknown`
   - the number of attempts so far is below the ceiling
   - every need and ancestor is `done`, no `unknown` effect overlaps its writes or destination, and lines 1, 2, 4 and 5 of the Launch gate hold
2. Check each external effect the new attempt would make. A `confirmed` effect is kept and never made again. If the retry would repeat one, set the node `held` with a `hold_reason` and stop. For any other effect, the target must be `absent`, and the repeat must pass every other line of the replay gate in `playbooks/resume.md`, section 4. That includes having no `unknown` effect anywhere in the run. A retry that makes no external effect needs only step 1.
3. With one record write, set the node from `failed` to `open`, keeping every attempt entry and its evidence. Then launch it at once through the Launch gate as the next attempt, with a fresh `assignment_id`, `launch_id` and `operation_id`.

At the ceiling, keep the node `failed`, add `"exhausted": true`, keep every attempt and tell the person. Its dependents stay blocked and other branches continue.

## Cancel

1. If a revision is staged, abandon it first under `playbooks/revise.md`. Then set run state `cancelling` with a record write. From then on nothing launches and no revision starts.
2. Set each `open` or `held` node to `cancelled`.
3. Record each running attempt as it returns, then accept it under Accept or set its node `cancelled`. An attempt that cannot return gets `outcome` unknown, and its effects stay `unknown`.

## Close

After cancelling, set state `cancelled` when every attempt has a recorded outcome or a reported unknown and the person has the list of `unknown` effects. Otherwise set state `closed` only when every mandatory output is accepted under `playbooks/proof.md` and no effect is `unknown`. If neither holds, report what blocks closing. The next Start archives a closed or cancelled record. Nobody deletes it.

## Hand off

Give the next owner the `run_id`, state, generation, every open, running, held or failed node, every `unknown` effect, every charge with a `null` amount and the remaining budget. They take over only through `playbooks/resume.md`, section 2.
