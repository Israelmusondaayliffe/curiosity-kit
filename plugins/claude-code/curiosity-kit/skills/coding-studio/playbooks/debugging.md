# Debugging

Use this playbook when something fails and the cause is not yet known.

## 1. Record the original failure

Record the failure as seen, with the receipt items in [../references/verification.md](../references/verification.md). They cover the command, the code identity including dirty and ignored inputs, the code that loaded, the environment, the input, and the exit status, stdout and stderr each on its own. A failure the user pasted is recorded as supplied until you observe it yourself. This record is what you replay at the end. Then give the failure a class, because each class has a different first check.

| Class | First check |
|---|---|
| Product defect | Valid input produces a wrong result on the code path. |
| Wrong code under test | The run loaded an installed package or stale build. Use the resolved-path check in [../references/verification.md](../references/verification.md). |
| Environment | Runtime versions differ from pinned ones in `.nvmrc`, `.python-version` or `rust-toolchain.toml`. |
| Nondeterministic | The same command on the same tree and input gives mixed results. Record every run's outcome. Mixed results settle the class. A run of passes only bounds how often it fails, so report the counts as a limit, never as a fix. |
| Bad data | The input breaks an assumption the code makes. See section 4. |
| Dependency unavailable | A service, network or credential is missing. Report what is missing and continue only on branches that do not need it. |
| Does not run | The build, install or start fails before the behavior is reached. That says nothing about the behavior. Report it as not run. |

Done when the failure is recorded with one class, or two classes and the check that separates them.

## 2. Reduce

Shrink the reproduction until every remaining part is needed:

- Halve the input and keep the half that still fails.
- Drop setup steps, flags and config one at a time.
- When a known good commit exists and the failure appears on every run, let Git find the first bad commit. Bisect checks out other commits, so run it only in an isolated checkout at the bad commit that [../references/verification.md](../references/verification.md) allows, never in the user's tree. Without one, report bisect as not run and give the known good and bad commits.

The harness is a short script you write and read in full. It runs only the reduced reproduction and writes nothing outside the isolated checkout. It exits 0 when the behavior is right, 1 when the failure appears, and 125 when that revision cannot be built or run, cannot load its dependencies, or gives an unclear outcome. Keep it in a private temporary folder outside the repository, and write no harness when such a folder cannot be allocated. Replace each placeholder below with the actual path or commit before running. Left as written, the shell rejects them.

```sh
git -C <isolated-checkout> bisect start <bad> <good>
git -C <isolated-checkout> bisect run <harness>
git -C <isolated-checkout> bisect reset
```

After the reset, remove the checkout as [../references/verification.md](../references/verification.md) describes.

Keep the three outcomes apart. A revision that exits 125 is unknown, neither good nor bad. When skips leave several candidates, report the range, not one commit. A nondeterministic failure is not bisected, because a lucky pass marks a bad commit good. Only a failure that reproduces on every run gives bisect a result to trust.

Done when one command fails in seconds and removing any part of it makes it pass.

## 3. Refute hypotheses

For each candidate cause, write a prediction that comes out false if the cause is wrong. Run the check most likely to refute it, changing one thing per run.

Example: a report drops rows. Hypothesis: the batch loop stops one short. It predicts that 200 rows, two full batches, lose one row and 199 rows lose none. The run shows 199 rows also losing one, so the hypothesis is refuted. The next hypothesis says the parser drops a final line with no newline. It predicts that adding a trailing newline to the 199-row file restores the row. It does, and that cause stands.

Done when one cause survives a check that could have refuted it, or two remain with the check that would separate them.

## 4. Data checks for diagnosis

When the class is bad data, inspect the input and leave it unchanged. Repairing data is a separate request.

- Encoding and byte order mark: `file input.csv` and `head -c 3 input.csv | xxd`
- Final newline and line endings: `tail -c 1 input.csv | xxd`
- Counts and duplicates: `wc -l input.csv` and `sort input.csv | uniq -d | head`
- Nulls or out-of-range values: a read-only query through the project's own client, against a copy or a database the user named for diagnosis. Checks on a production system belong to [operations.md](operations.md).

Done when each suspect assumption is confirmed or ruled out by a command and its output, and the report names which rows break which assumption.

## 5. Fix the cause and prove it

1. Fix the cause in the shared code where it lives, once, rather than at each caller showing the symptom.
2. Write the reduced reproduction as a check that covers the failing input and its nearest neighbours. For the dropped-row case, the failing input is a 199-row file with no final newline. Its neighbours are the same file with a final newline, and a file ending in a blank line, which must add no row. The check joins the project only when the request covers tests, such as a ticket that asks for one or a test path the user named. Otherwise, keep the check in a private temporary folder outside the repository and run it there against the project's code. Give it in the reply as a proposed test. If the project's runner cannot run it from that folder, report that and ask before writing it inside the project.
3. Every write in this step follows the section 1 checks in [recovery.md](recovery.md). Before undoing anything, save the fixed file with `cp -p -- "$p" "${SNAP:?}/1.fixed"`, using that file's number in the recovery note. Undo only your fix lines and run the check. It must go red. Restore the fix and confirm that `cmp -s -- "$p" "$SNAP/1.fixed" && echo restored` prints `restored`. Run the check again. It must go green. A check that passes with the cause back in place guards nothing.
4. Replay the original command and input from section 1 on the repaired tree. Reduction can hide a second cause, so the reduced test alone is not enough.
5. Fixing the code does not repair data the defect already wrote. List the stored records the defect may have altered, report them and leave them as they are. Repairing them is a separate request that needs a verified source of the correct values and the user's go-ahead. Anything on a live system follows [operations.md](operations.md).

Label every other test failing after the fix as Before and after in [../references/verification.md](../references/verification.md) decides.

Done when all of these hold:

- The regression check is red without the fix and green with it.
- The restored file matches its `.fixed` copy.
- The original replay passes.
- Any data the defect altered is listed for the user.
- Every other failure meets the done rule under Before and after in [../references/verification.md](../references/verification.md).
- The Done when list in [recovery.md](recovery.md) holds for every edited and protected path.

Then read the verification reference before reporting the fix.

## When the code has no tests

Write the reproduction with the language's built-in runner, or as a shell command with an expected exit code. Place it by the rule in section 5 step 2. Make it cover the inputs nearest the fixed one, so the fix moves nothing else.

## When it cannot be reproduced

1. List the differences between the reporter's run and yours: commit or version, runtime, OS, config, locale and time zone, data, load and concurrency.
2. Close each difference you can, one at a time, and record the result.
3. Ask for the single artifact most likely to separate what remains, such as the exact input file, the log around the failure or the version string.

A speculative fix may be offered, labelled unconfirmed, with the check that would confirm it.

Done when a reproduction exists, or the ruled-out differences are listed with the one artifact still needed.
