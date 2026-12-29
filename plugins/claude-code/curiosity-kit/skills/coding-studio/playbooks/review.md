# Review a change

Use this when the user asks you to judge a change. The change can be a diff, a branch, a commit range, a pull request or work you just finished. A review means inspecting and advising. Edit only when the user also asked for fixes, and then follow [implementation.md](implementation.md). If the tree holds user edits beside the change, read [recovery.md](recovery.md) before you touch anything.

## 1. Fix what is under review

Name the exact range, such as `git diff main...feature` or `git show 4e1a9c2`. Record what you reviewed with the identity items in [../references/verification.md](../references/verification.md). For a dirty tree, that is the commit plus the per-path identity it lists, not only the names. For a pasted diff or snippet with no repository, record that it was supplied and review it by reading alone, running nothing and changing no tree. Find the requirement the change answers. That can be the ticket, the user's own words or the failure report. If there is no requirement, ask once what the change should do for its user. Until they answer, review conformance only.

Done when the range, its identity and the stated requirement are written down.

## 2. Review on two separate axes

Give two verdicts. A change can pass one axis and fail the other, and a single verdict hides that.

**Conformance.** Does the code meet the project's own rules?
- Run the checks the project already defines. Look for them in `package.json` scripts, a `Makefile`, `pyproject.toml`, `Cargo.toml` or the CI workflow. Do not guess a command. Read each script body before you run it, and run only the checks that write no file. Run a check that writes, such as a lint with `--fix`, only in an isolated checkout that [../references/verification.md](../references/verification.md) allows, or report it as not run.
- The code is correct on edge cases: empty, one, many, boundary values, unicode and time zones.
- Error handling and validation survived when code was moved or merged.
- Every trust boundary validates its input.
- The change adds nothing nobody asked for, such as options, wrappers, extra layers or dead code.
- It fits the surrounding structure, naming and layering.
- For a change meant to alter behavior, its tests would fail if the change were reverted.
- If an exported surface changed, also read [../references/contracts.md](../references/contracts.md).

**User behavior.** Does the change do what the user asked, as seen from a real caller? Trace the request to an observable result through the CLI, endpoint, page or device a user actually touches. [../references/verification.md](../references/verification.md) explains how to check this and how to label what could not run.

Done when each axis has its own verdict: pass, fail, or not established with the reason.

## 3. Look past the diff

A change in behavior reaches further than the changed lines.
- Search for every caller of each changed function, for example `git grep -n "parse_rows("`. Confirm each caller still gets what it expects.
- Check the config, fixtures, migrations, serialized formats and generated files that depend on the change.
- Match adversarial testing to exposure. Input from files, networks or other users gets oversized, malformed, path traversal and injection cases. Input used only internally gets boundary and empty cases.
- Check for API misuse. Look for calls in the wrong order, a missing close or cancel, unchecked return values, wrong units or zones, and a library used against its documented contract.

Done when every caller and dependent is listed as either checked or a finding.

## 4. Write findings

Each finding has these parts:
- **ID**, such as R1. It keeps this ID for the whole review.
- **Where**: the file and line.
- **Exposing input** and **consequence**: what goes in, and what the user gets wrong as a result.
- **Axis** and **severity**.
- **Evidence**: read from the code, or ran, with the command and commit.
- **Suggested replacement**, with the check that proves it, whenever enough is known.

A question only a human can settle still gets a concrete proposal. Write "if the intent is X, replace line 40 with this, and `pytest tests/test_pager.py -k zero` should then pass." Do not write only "is this right?"

One finding and its negative:
- R2. `pager.py:40`. `page=0` returns the same rows as `page=1`, so a client that loops from 0 sees duplicates. Suggested replacement: reject `page < 1` with a 400. Proof: `curl -s -o /dev/null -w "%{http_code}" "localhost:8000/items?page=0"` prints `400`.
- The negative: `page=1` must still return `200` with the first rows. A fix that breaks this is a new finding, not a repair.

The proof should fit the surface the user touches:
- **CLI or function:** assert the exit status and the complete defined output.
- **API:** assert the status and the body fields the contract defines.
- **Page or device:** give the action and the visible result to check.

Assert on stderr only for what the contract defines, such as a documented message. Other stderr content can change. Give each finding the cases that prove it, not a full suite. One proof can cover several findings that share a cause.

When the user asks for executable proof, write a self-checking test that drives the existing target under review with the real input. For a CLI, run the specified program as a subprocess with the original arguments and capture its exit code, stdout and stderr. For a function, import it from the reviewed code. For an API, send the request to the running service. The test calls only that target, so a broken implementation fails it. It never re-creates the target's logic. Assert exact equality on the exit code or status and on every complete defined output, covering the exposing input, an adjacent control and each defined error. An empty or missing output is still a result to assert against. A printed value or a substring match is not an assertion. Run the test on the code as reviewed, confirm it fails, and report which assertion fails on the defect. Sometimes running is not allowed or not possible, the request is review-only, or there is not enough context to run. Then give that same test for the actual target in the response, label each expected result predicted, including which assertion would fail, and leave the tree as found. If the target's interface itself is missing, so no test can be written against it, state which step is unverified and the exact reason.

Done when every finding has all its parts or names the part that is still unknown. Every requested executable proof must also either be shown failing on the code as reviewed or be labeled predicted.

## 5. Carry findings through revisions

Every distinct finding stays on the list through each new revision until it reaches one of three states:
- **Fixed**: the exposing input was rerun on the new commit and now gives the right result, and its negative still passes.
- **Rebutted**: evidence shows the finding was wrong. Evidence can be a test, a line of the spec, or proof that no caller can reach the path. Disagreement alone keeps the finding open.
- **Open**: the problem is still there, or it has not been rechecked.

Merge two findings only when they share one cause and one fix. A new problem gets a new ID. After a new revision, a rebase or a change of base, an earlier result carries over only under the reuse rule in [../references/verification.md](../references/verification.md). Run `git diff <old-base> <new-base>` to see what a rebase brought in, recheck every caller and finding that touches it, and rerun each result whose inputs changed or cannot be shown unchanged. A check of an untouched file still reruns when it can reach changed code.

Done when the list shows every ID ever raised and its current state.

## 6. Independence

A complete review needs no other agent or person. Sections 1 to 5 done alone give a complete review. A review by the author of the change is a self-review. Label it that way, however careful it was. It never counts as independent approval.

Recommend independent confirmation when the change touches security, money, data deletion, a migration or an irreversible external effect, or when the user asks for sign-off. Offer it, and get the user's approval before involving any other person or session. Give the independent reviewer the range, its identity and the requirement, but not your findings, so their reading is fresh. Then compare results. A finding they raise that you missed joins the list with a new ID.

When the user asks whether a review was independent, check each condition instead of assuming it. The reviewer did not write the change, did not see your findings before reporting, and names the same range and identity you reviewed. Report each condition as confirmed, not confirmed or unknown.

Done when the review is labelled as a self-review or an independent one, and each independence condition the user asked about has its state.

## 7. Report

Start with the two verdicts. Then list the findings by severity, each with its state. Then say what was not checked and why. For each check that did not run, name the missing tool or access and the check it blocks. Examples are a shell, a running service, a browser or a device. Questions about whether the change merged or deployed belong to [delivery.md](delivery.md).

**Done:** the user has a verdict for each axis, every finding with its ID, evidence and state, and every check that did not run named as not run, together with what blocked it. No edit was made beyond what the user asked for.
