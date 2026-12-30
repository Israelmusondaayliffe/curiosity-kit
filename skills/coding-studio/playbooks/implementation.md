# Implementation

Use section 4 alone for performance diagnosis without an edit. The other steps require an edit request. It covers what to learn before editing, building behavior in vertical slices with tests, refactoring or migrating from observed callers, measured optimization and who writes shared files.

## 1. Before the first edit

1. Take each file's raw baseline as [recovery.md](recovery.md) section 1 describes before its first edit. This holds for a clean file in a clean tree and for a project without Git. When a file may hold someone else's work in progress, or another writer may touch it, pause edits to that file and follow recovery.md before touching it.
2. Find the project's own commands in `package.json` scripts, `Makefile`, `pyproject.toml`, `Cargo.toml` and the CI workflow. When several test commands exist, prefer the one CI runs.
3. List every caller of the code you will change:

```sh
git grep -n -w "formatInvoice"
```

   Then look for callers a symbol search misses: CLI entry points, route tables, plugin registries and config or template strings that name it. A caller counts as observed only when you have seen its file and line.
4. Write down the discriminating check. This is one command whose output differs between the current code and the requested behavior. If the current code already passes it, the check cannot tell them apart, so pick another.

Done when every file you will edit has its baseline, any file of uncertain ownership is paused, the project's commands are named, callers are listed by file and line, and the discriminating check is written down.

## 2. Vertical slices with tests

A slice is one observable behavior carried through every layer a real caller uses, from entry point to printed or stored result. Finish one slice before starting the next.

For each slice:

1. **Red.** Write one test that drives the behavior through the public entry, the way a caller would. Run it and read the failure. It is red only when it fails on the assertion about the behavior. An import error or missing fixture is not red yet.
2. **Green.** Make the smallest change that passes it. After each small edit, rerun this slice's test and the narrow checks for the code it touches.
3. **Counterexample.** Add a test for the nearest input that must keep its old result, such as the empty case, the boundary, or an input the change should ignore.

When the project has no test runner, use the one built into the language: `node --test`, `python -m unittest`, `go test` or `cargo test`. The dependency list stays unchanged.

Run the project's full suite once, on the final tree after the last slice. A receipt already taken on that exact tree counts. A passing slice test proves that slice, not a clean suite. Report the whole result and label every failure as Before and after in [../references/verification.md](../references/verification.md) decides.

Done when every slice has a test seen red for the right reason and then green, plus its counterexample, and the full suite has one receipt on the final tree that meets the done rule under Before and after in [../references/verification.md](../references/verification.md).

## 3. Refactor or migrate from observed callers

A refactor keeps behavior identical for every caller.

1. Make sure a test covers the path each observed caller uses. Where none exists, add a characterization test that records the current output. Run these on the unchanged code. They must pass there.
2. Restructure in small steps and rerun the pinned tests after each one. If a pinned test needs editing to pass, behavior changed. Stop and treat that part as a new slice.

A migration changes a signature, layout or data shape that callers depend on. Sort the callers found in section 1:

- **Inside this repository:** move every one in the same change.
- **Outside it or unknown:** keep the old form working until those callers move. Read [../references/contracts.md](../references/contracts.md) when the item is exported.

Example: `loadConfig(path)` becomes `loadConfig({ path, env })`. The search finds three callers in `src/` and the string `"loadConfig"` in `plugins/registry.json`. The three move with the change. The registry entry means a plugin calls it by name, so the one-argument form stays as a wrapper that calls the new form.

Done when the pinned tests passed before and after with no edits to them, and every observed caller is either moved or still served.

## 4. Measured optimization

For diagnosis, inspect existing measurements or time and profile the base within the approved scope. Name the limiting resource or the missing evidence, then stop. Edits need an edit grant.

Before runs that cost money or change state, write down the metric, workload, run and time limits, and the stop condition. Baseline runs count against them. When they run out, report the best confirmed result and the unmet target, never a relaxed target.

Find the bottleneck before patching. Profile apart from the timed runs. A long wait with low CPU points to I/O or contention, not the algorithm. A gain larger than the share of time the change touched points to a measurement or workload error. State one falsifiable hypothesis, such as "query count grows with row count", change one mechanism per experiment and keep disproved hypotheses.

For a multi-step run with permission to save, write the limits, base results, hypothesis and raw result locations to the task notes and read each back. On restart, compare the tree and settings with the notes. Never rerun a measured step only because its last note is missing.

A speedup counts only when both versions did the same work on the same workload. Faster output that skipped rows is a bug.

Measure the base tree before editing. Use one machine with nothing else heavy running, and the same input, flags and build mode on both sides. Set `runs` to a count that shows a stable spread on this machine, and use the same count for both trees. Each run writes to its own file in a fresh directory, so every timed run can be checked.

```sh
out="$(mktemp -d)" || exit 1
app export --in fixtures/orders-50k.csv --out "$out/warmup.csv"
for i in $(seq "$runs"); do
  /usr/bin/time -p app export --in fixtures/orders-50k.csv --out "$out/before-$i.csv"
done
shasum -a 256 "$out"/before-*.csv
# after the edit, run the same loop into "$out/after-$i.csv", then hash those files
```

Count CSV records with a CSV parser, not `wc -l`, because a quoted field can hold a line break. Use the project's own reader, or `python3 -c 'import csv, sys; print(sum(1 for _ in csv.reader(open(sys.argv[1], newline=""))))' FILE`.

Read the result three ways:

- **Same work:** every timed run, before and after, has the same hash as the first base run. The base output's record count equals the input's data records plus the header. If output carries timestamps or unordered sets, compare parsed records with those fields normalized, and say so. A run whose output differs is a failure, whatever its time.
- **Faster:** report the median and range of the `real` times for each tree. Claim a speedup only when the slowest run after beats the fastest run before. Overlapping ranges are inconclusive. Report them that way, never as a speedup or a slowdown.
- **Broken assumption:** repeat on one workload that defeats the optimization's assumption, such as unsorted or duplicate-heavy input. Every run's output must still match the base output for that workload.

When the project has a benchmark harness, use it with the same three readings. Remove `$out` once both trees are measured.

Done when every timed run's output matched on both workloads, the record counts agree, and the timing claim follows the range rule or is reported as inconclusive.

## 5. One writer for shared files

Lockfiles, generated code, schema snapshots and shared config get exactly one writer per change. Regenerate them with the generator command in the project's own scripts rather than by hand, and only when the request covers that file. A regeneration that would fetch or install packages, like a new dependency, changes the lockfile for everyone, so ask the user before running it. Before regenerating, check that no watcher, editor session or other agent is writing the same file. If one is, or you cannot tell, pause that file and ask who owns it.

Done when each shared file has one named writer and every changed path is one you planned, each compared against its baseline.

## Finish

Read [../references/verification.md](../references/verification.md) before reporting that the change works. A local edit ends at the working tree.
