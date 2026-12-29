# Inspect

This is read-only Loop Observatory reporting on sources the person names. It never runs, schedules, accepts or repairs a loop. Producer records stay untouched. Derived files go only to an output folder the person named, kept separate from those records.

## Commands

```
python3 -I -B scripts/loop_observatory.py register-root <path> --manifest <manifest> --profile loopkit-snapshot-v2 --namespace <namespace> --coherence frozen-export
python3 -I -B scripts/loop_observatory.py ingest --manifest <manifest> --output <output> --as-of <time>
python3 -I -B scripts/loop_observatory.py report --manifest <manifest> --output <output> --as-of <time> --group-by engine
python3 -I -B scripts/loop_observatory.py audit --manifest <manifest> --output <output> --reference-reviewer <id> --machine-reviewer <id>
```

Choose the `--profile` that matches each source: `supplied-v1`, `loopkit-legacy`, `loopkit-snapshot-v2`, `operating-graph-legacy` or `operating-graph-v2`. A format outside these needs an explicit mapping. Leave out `--discover` and register each root by its path.

## Matched reporting

Compare like with like: the same cohort, the same `--as-of` basis, and for an audit the same artifact and criterion under the same rubric. A disagreement count alone condemns no judge. A copied run or a late human label is not another trial.

## Unknown cost and incomplete evidence

A missing cost is unknown, never zero. Any total that includes one is a lower bound, and the report must say so. Name each unreadable, stale or conflicting source and what it hides. A successful child node does not make the run a success.

## Recovery

If a source changes during a read, register a frozen export with `--coherence frozen-export` and ingest again.

## Hand off

Run `handoff --manifest <manifest> --output <output>` to pass the open evidence to the execution owner. Do not start or claim a repair.
