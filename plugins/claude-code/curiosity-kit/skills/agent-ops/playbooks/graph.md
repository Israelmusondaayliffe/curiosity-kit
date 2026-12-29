# Graph

Use this only when the person currently and genuinely asks to use Operating Graph, on a run directory they named or on a new graph. A mention, a question about how it works or a complex task starts nothing. Answer those without creating run state.

## Read, then dispatch

```
python3 -I -B scripts/graphctl.py resume-check --json <run_directory>
python3 -I -B scripts/graphctl.py status --json <run_directory>
python3 -I -B scripts/graphctl.py dispatch-preview --json <run_directory> --available-slots 1 --lane inline
python3 -I -B scripts/graphctl.py prepare-dispatch --json <run_directory> --operation-id <op> --expected-generation <N> --node <node> --lane inline --available-slots 1
python3 -I -B scripts/graphctl.py begin-launch --json <run_directory> --operation-id <op> --expected-generation <N> <invocation_id>
python3 -I -B scripts/graphctl.py record-launch --json <run_directory> --operation-id <op> --expected-generation <N> <record>
python3 -I -B scripts/graphctl.py ingest-return --json <run_directory> --operation-id <op> --expected-generation <N> <packet>
```

Use a lane the person actually has. A ready node is not permission to dispatch it.

## Changed inputs and dependent reopening

A changed input or acceptance term is a rewrite.

1. Submit it with `propose-rewrite` and the `<proposal>` file.
2. Apply it with `apply-rewrite` and the `<proposal_id>`, only after the person approves.
3. Run `status` and confirm every dependent is reopened. No dependent may stay done on old evidence.

To back out, run `withdraw-rewrite` with the `<proposal_id>` and `--reason <text>`.

## Partial writes

After an interrupted write, run `recover --json <run_directory>`, then `verify --json <run_directory>`. Do not register an artifact whose bytes are uncertain. Read any external destination before you relaunch.

## Prohibited

- Editing files in the run directory.
- Using `transition` to mark work done without its return.
- Using `omit-node` to hide a failure.
- An unrequested `cancel-run`.
- Converting the run to the V2 record.

Run `finalize` only after `verify` shows every deliverable is current.

To start with explicit approval, validate a chosen graph and inspect its inputs. Try the [shared-parent example](../assets/diamond-graph.json) and its [contract](../assets/diamond-run-contract.json) on disposable copies. A shared input is not a cycle. For a failed save, preserve a copy first. Recover projections from committed records only on request. Check generation, original hashes and actual output again. Never resume a side effect by guessing whether it happened.

For a new run, start with the [graph](../assets/graph.json), [run contract](../assets/run-contract.json) and [policies](../assets/policies.json). Compare the generated [task packet](../assets/node-task-packet.json), observed [launch record](../assets/thread-launch-record.json) and [return packet](../assets/node-return-packet.json) against their examples. Replace every sample identifier and hash with the actual value. A sample cannot stand in for a launch.
