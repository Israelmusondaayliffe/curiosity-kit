## Casebook operations
Use practice_compiler.py with the --manifest for the selected exports. Run scan with --stage and read the output before adding --casebook to persist it. Add --retain-other-sources only when the user asks. Run report with --scope current or cumulative to read findings. revise, decide and handoff each change one --record or --proposal-id and need --expected-digest from the latest state, so a stale view is refused. A handoff does not apply the change. Check by running report again and comparing the record with its source excerpts. New reading uses pc_read.py.

Use the [record examples](../assets/records.json) for field names. Retain the source evidence behind the actual decision.
