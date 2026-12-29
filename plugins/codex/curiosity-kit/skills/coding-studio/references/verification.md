# Verify a behavior

Read this before you say a behavior works. A claim is only as strong as the caller that produced it.

## Evidence identity

Every claim that something ran carries a receipt that names exactly what ran. Record the actual values. Record a secret setting or secret file by name and presence only, never by value or hash.
- the tool, its version and the exact command with its arguments
- the revision, which is the commit from `git rev-parse HEAD`, "no commit" in a repository with none, or "not under Git" for a folder outside Git
- the tree, meaning every path that differs from that revision in the status listing in [../SKILL.md](../SKILL.md), each recorded by its type. `ls -ld -- "path"` shows the type. Hash a regular file's raw bytes, such as `shasum -a 256 -- "src/export.ts"`. Record a symlink by its target text from `readlink -- "path"`, a submodule by its checked-out commit, and a deleted path as deleted. When a check reads the index, as a pre-commit check does, also record each staged entry from `git ls-files -s -- "path"`. Outside Git, hash each file the run reads. A path list alone never identifies content, and `git hash-object` or `git diff` can give the same answer for different bytes because they apply attribute filters.
- the ignored and generated inputs the run reads, which status leaves out. Hash each build output or non-secret local config file the run loads. For installed packages, record the lockfile hash and the resolved path and version of each package the run loads, rather than hashing the whole install.
- the code and test that actually loaded. A run can import an installed copy instead of the working tree. `python -c "import app; print(app.__file__)"` or `node -p "require.resolve('app')"` shows which copy ran.
- the environment, such as runtime versions from `node --version` or `python --version`, and any setting the behavior reads
- the input, as the literal arguments or the path and raw-byte hash of each input file
- the exit status, stdout and stderr, each recorded on its own. A pipe reports only its last command's status, so read the producer's status from an unpiped run.

When an item cannot be known, write unknown rather than leave it out. An unknown stays unknown until a check settles it.

A receipt belongs to the identity it records. Reuse it on a later tree only when every input it read is shown unchanged by that identity, with the same tool, environment and dependencies. Rerun each check whose inputs changed or cannot be shown unchanged, including a test whose own file did not change but whose code did. A check shown to read none of the changes keeps its receipt.

Someone else's result, such as a CI run or a teammate's log, counts only when it names the same commit, tree and command. Otherwise treat it as a lead and rerun the check. When another person or specialist will use your evidence, give them the receipt and its limits so they can decide what to recheck on their side.

## Static proof and execution

Label every claim with one of these:
- **Supplied**: the user pasted the code, log or output. Quote it and say it was supplied. It is not something you observed.
- **Read**: you inspected the code or config. This shows what code exists, not what it does.
- **Static check**: a type checker, linter or compiler passed. This proves the shape of the code and rules out some kinds of error.
- **Ran**: the behavior executed through a real caller, with a receipt.

Only a "ran" claim supports "it works." State the other claims as exactly what they are.

## Checks scaled to the change

Choose the checks the change calls for. Not every change needs every kind of test.
- A change meant to alter behavior runs the five checks below through the real caller.
- A change meant to alter nothing, such as a refactor, runs the pinned tests from [../playbooks/implementation.md](../playbooks/implementation.md) before and after your edits, compared as Before and after below describes. Both must pass with the same outputs. It has no failing control.
- An optimization uses the same-work comparison in [../playbooks/implementation.md](../playbooks/implementation.md) section 4, with identical outputs on both trees.
- A question about supplied text needs only a read claim.

The five checks for one behavior are these.
1. **Failing control.** On the before run under Before and after below, the bug appears or the feature is missing. Without this, a pass proves nothing about the change.
2. **Repaired result.** On the changed tree, the same command with the same inputs gives the right result.
3. **Adjacent counterexample.** The nearest input that must keep its old behavior still does.
4. **Error path.** A bad input fails the way the contract says, with a clear message.
5. **Process outputs.** Read the exit status, stdout and stderr separately, then any status code and files written. Count or compare output rows only after the producer's own status and stderr are known.

**Before and after.** This is the one rule for comparing a check across your edits. It covers the failing control and every failure on the final tree. The before run is the original working state as you found it, clean or dirty, with the check unchanged. It matches the after run on every relevant input. That means every byte outside your own edits, shown by the baselines from [../playbooks/recovery.md](../playbooks/recovery.md) section 1, plus the ignored inputs, test, tool, environment and dependencies. A CI receipt or isolated checkout of the base commit counts as the before run only when all of those match. Otherwise it shows the base commit, not the effect of this change.

A before result is observed when a receipt on matched inputs records a pass, or a failure with its signature, meaning the same check and error. A check never run on matched inputs before your edits is unobserved. Mixed results on the same tree and inputs make it unreliable, so report the counts as for the Nondeterministic class in [../playbooks/debugging.md](../playbooks/debugging.md). Each failure on the final tree takes one label.
- **Predates this edit:** the before run failed reliably with the same signature. Only a matching base-commit run places it on the base commit.
- **Regression:** the before run passed, or the failure is new or worse, such as a changed signature. Find the cause and fix it within your authorized edits, even when the test lives elsewhere. Leave the test and the user's work as they are. If the fix needs more authority, stop and report it as blocking.
- **Unknown:** the before result is unobserved or unreliable. It stays unresolved. Rerun the check with only your own edits undone from their baselines, then restored. If the other inputs cannot be matched, report it as unknown.

A failure from an earlier tree that passes on the final tree is history only. A fail and a pass on the same tree make the check unreliable. The suite is failing while any failure remains. Done needs no regression and a label on every other failure. Change no code outside the request for a failure that predates your edits or is unknown.

**Isolated checkout.** Make one only when the request allows it and the host has given you a private temporary location, using a tool the project or host already provides for isolated work or one the user names. Creating one can register metadata in the repository, so on an inspect or advise request ask first. A writable folder shows capability, not authority. When permission is missing or no private location can be allocated, make nothing, use no fixed fallback path and never check out the base in the user's tree. Report the base-commit run as not run, with the reason.

An isolated checkout carries none of the ignored files the project needs, such as `node_modules`, a virtualenv or a local config. Install nothing there. A run that cannot load its dependencies is not run and says nothing about the base. When finished, remove only the checkout you made, with the tool that made it. If the tool refuses because the checkout holds changes, report that and leave it in place.

A worked example covers a new `--limit` flag on `app list`. Give both trees the same arguments, input and settings. Before each run, resolve `app` to the copy inside that tree with the path check above, and run that path. Run the command alone, with no pipe, and read its exit status from the tool that ran it or from `$?` right after it. When the host merges stdout and stderr, record them as not separated and count no rows from the mixed output.
- Control. On the comparable base, `app list --limit 2` writes five records to stdout or rejects the unknown flag.
- Repaired result. On the working tree, the same command exits 0, writes no error to stderr, and stdout holds exactly two records.
- Adjacent counterexample. `app list` with no flag still exits 0 with five records.
- Error path. `app list --limit -1` exits nonzero, writes a message to stderr and writes nothing to stdout.
- The negatives. Two records with exit 4, or with an error on stderr, is a failure however right the count looks. If `--limit 2` already writes two records on the base, the control did not fail and the change shows nothing observable. Find a control that fails before you claim anything.

## Real callers by surface

Use the caller a user actually touches. Find out how the project starts it from its README, scripts or CI before you invent a way. Read a project script or workflow before you run it. Run it only when it writes nothing beyond its own output, or run it in an isolated checkout. Otherwise report it as not run.
- **CLI.** Run the project's entry point from that tree, such as `python -m app`, the tree's own `./node_modules/.bin/app`, `cargo run --offline --` or `GOPROXY=off go run ./cmd/app`. Use the path check above to confirm the copy that ran belongs to that tree. When the tree has no local copy, report the check as not run rather than fetching one.
- **Service or API**: start the service the way the project does, then call it with `curl -sS -i "localhost:8000/items?page=2"`. Check the status, headers and body. Then make one call that must fail, such as a request with no auth header that should return 401.
- **Browser UI**: load the real page. Use the project's own end-to-end tool if it has one, such as Playwright or Cypress, or do it by hand. Check the rendered element, the network request it sent and the response. Confirm the console shows no new errors.
- **Native app**: run on the target simulator or device and name its OS version. Examples are `xcodebuild test -destination "platform=iOS Simulator,name=iPhone 16"` and `./gradlew connectedAndroidTest`. A desktop unit test does not cover platform behavior such as permissions, app lifecycle or file access.

For each check, tell the user how to repeat it: the command, what to look at and the expected result.

## Test strength

A test offered for a behavior change counts only if it fails without the change. Confirm it fails on the before run under Before and after above. A test that passes there is not evidence for the fix. The assertions should check what the user cares about, such as the row count or the status code. Checking only that no exception was raised is not enough.

## Rechecks at full strength

After each small edit, rerun the narrow check. Before you claim the work is done, run the project's full suite and checks once on the final tree. A receipt already taken on that exact final tree counts, so do not repeat it. Keep every check at full strength. Skipping tests, loosening assertions, raising timeouts, adding retries or marking a test as expected to fail would hide a real failure. Label every failure as Before and after above decides. Report the scoped behavior your checks verified, each remaining failure with its label, and the suite status.

## When a check cannot run

A check that did not run has neither passed nor failed. Report it as **not run**, with:
- the reason, such as no simulator in this host, no network in the sandbox, missing credentials or a service that is down
- what that leaves unproven
- the exact command or steps the user can run, and the result that would confirm the behavior

Model and host limits are reported the same way. A chat host with no shell can support only read and static claims. A sandbox may block ports, browsers or devices. Stay on the chosen model and host. Report the limit rather than moving to another host or widening access to get a check through.

## Safeguards and guards

A proposed safeguard, such as a pre-commit hook, a host permission rule or a guard script, stays a proposal until it has actually stopped something. Demonstrate it only with the user's explicit approval, and only with a harmless simulated request in a throwaway repository, such as one created with `git init` in a new temporary folder. Show both sides. The simulated violation is blocked with a clear message, and a legitimate action of the same kind still passes. Prove a guard only in that isolated setup, never with a real destructive action or inside a real repository. Until it has been demonstrated, report it as proposed, not active.

## Beyond this reference

Whether a change was accepted, merged, deployed and healthy is checked from the receiving side in [../playbooks/delivery.md](../playbooks/delivery.md). Checks on running systems belong to [../playbooks/operations.md](../playbooks/operations.md).

**Done:** every behavior claim has a complete receipt, a label and the checks its kind of change calls for, any check that did not run is named as not run, and the user has a way to repeat each one.
