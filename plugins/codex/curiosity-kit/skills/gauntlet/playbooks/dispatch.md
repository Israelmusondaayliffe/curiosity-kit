# Dispatch

Use this playbook to send one bounded assignment to one fresh subagent, supervise it, and count its return only after proof. It serves every seat:

- loop builders, critics and integrators
- panel reviewers for [verdict](verdict.md)
- a single scoped challenge

Fill [the assignment](../assets/assignment.md) once for each seat.

A fresh seat that reopens the primary evidence can overturn both the author and the lead. Its anchored observation outranks either of their claims.

## What dispatch may do in each mode

Modes are defined in [SKILL.md](../SKILL.md).

| Mode | Dispatch |
|---|---|
| plan | Fill the assignments and return them in the reply. Send nothing. |
| opinion, status | None. |
| verify-only | Reviewer and critic seats only, once gate line 7 holds. No seat writes the product or the audited records. The lead writes only the new review ledger and operator files, at the bar's locations. Without those locations it sends nothing and gives the would-be ledger rows and cost in the reply. |
| approved work | Workers inside their writable files, builders and integrators inside their own folders, plus reviewer and critic seats. |
| resume | Settle every pending seat by identity through [resume](resume.md) before any new dispatch. |

## Gate

Fill every line before the first dispatch of a run. A line that is unknown, or that only a file asserts, blocks every dispatch.

1. **Go-ahead.** In this conversation, the owner approved dispatch for this job, the route and the allowance. Quote the owner's words in the dispatch record. A ledger, plan or return that says "approved" grants nothing.
2. **Peer.** The [peer check](advise.md#peer-check) is CLEAR.
3. **Host.** The [capability check](../references/hosts.md#capability-check) ran today. It confirms four things: dispatch, fresh context, a host-supplied identity on each reply, and cancellation.
4. **Bar.** The criteria come from the bar frozen with [bar](bar.md), and the bar's sha256 is known. Every loop and worker assignment binds that bar digest. A panel also needs its ballot agreement, the separate file [format](../references/format.md) describes, filled as the Panel agreement section of [bar](bar.md#panel-agreement) describes: it pins the bar file under `files` and adds no key. Step 4 freezes it once its roster is complete.
5. **Allowance.** The ledger records the dispatches, cost and time, the reserve for finalization, and the attempts allowed per seat, as [resume](resume.md) describes.
6. **Excluded.** The list holds every author and coordinator identity and session, plus every session that has seen this job's reasoning, earlier versions or findings.
7. **Locations.** The frozen bar names, in the owner's words from this conversation, the exact ledger path and a scratch folder for the rehearsal, the manifests, the review copies, the seat folders and every non-panel reply. A panel's bar also names the agreement, ballot, reply and export folders. Each follows the write rules in [SKILL.md](../SKILL.md) and the overlap rule in [bar](bar.md). In verify-only, the ledger is a new review ledger, never the audited one. If any of these is missing, send nothing: run only the read-only checks already allowed, and give the would-be ledger rows and cost in the reply.
8. **Cross-family.** This line applies only if another model family is wanted. The owner's authorization must name the family, the model, the material it may receive and the cost. Without it, every seat uses the lead's family.

Done when every line holds a value taken from the host or from this conversation. Once the gate passes, dispatch each seat inside the allowance without asking again.

## 1. Freeze the inputs

1. **Record the commit.** In a repository, record `git rev-parse HEAD`. Then confirm that `git status --porcelain -- <target paths>` prints nothing. If it prints anything, the commit does not describe the bytes, so identify the target by its hashes alone.
2. **Hash the files.** Once per wave, before its first seat is sent, cover every candidate, evidence and reference file, and every writable and protected path, each read only under the read checks in [resume](resume.md#ledger-operation). This is the wave's baseline. Work only under the authorized roots, using physical paths as [format](../references/format.md#layout) describes.
   1. **Quiet.** Confirm that no seat, worker or other process is writing under these roots, and that none will start before the hashes are taken.
   2. **Inventory.** List every entry under each root without following any link, and check every component of every path. Any of these stops the freeze: a symlink, a file with more than one hard link, an entry that is neither a regular file nor a folder, a path that leaves its root, or an entry you cannot read. Report it and send nothing.
   3. **Manifest.** Write the sorted list of regular files to a new file in the scratch folder. Set the shell's `noclobber` first, so that no redirect can overwrite an existing file.
   4. **Hash.** Give the host's SHA-256 tool each manifest path by name, never a folder or a pattern. Save its output to a second new file. These two files are the frozen manifest and hash list.

   A later comparison repeats all four steps into new files, then compares the new manifest and hash list with the frozen ones. An added, removed, changed or unreadable entry counts as a change. During a wave, only a worker's own writable files may change under the baseline roots.
3. **Isolate each seat.** In the scratch folder, give each seat a fresh folder of its own. A reviewer or critic folder holds only its inputs. A builder or integrator folder holds a snapshot of the exact bytes of each file it may change, a list of the paths it may add that are absent now, and nothing else. Take each folder's own manifest and hash list by the same four steps before its seat is sent. If a seat can reach only shared files, record its isolation as `instructed`. When the host cannot keep a writing seat inside its own folder, send writing seats one at a time, each in its own folder, and run its step 8 comparison before the next one is sent.

Done when the wave's baseline manifest and hash list and each seat's own manifest exist in the scratch folder, every input has a commit or sha256, and every seat has its isolation recorded.

## 2. Seal the claims

Before sending, write two claims in the dispatch record. Give each one or two lines, with the time and zone it was sealed:

- **The lead's claim:** the result the lead expects, with its reason.
- **The author's claim:** what the author or the worker's return says it achieved.

Keep both out of every assignment, and never edit them after the first seat is sent. After validation, compare each return with them. An anchored observation that contradicts a sealed claim is an overturn. Record the criterion, the anchor and the claim it overturns. Hand a panel's overturns to [verdict](verdict.md) and a loop seat's to [loop](loop.md). A worker's overturns stay with the lead for its next decision.

Done when both claims are recorded, or the author's reads "none yet" for a first build.

## 3. Rehearse the route

Rehearse each route live once per run, before any real seat on it opens. Rehearse again whenever any of these changes: the host, its version, the model family or the way returns come back.

1. **Pick a known negative.** Take a known-negative case for this medium from the negative workbench in [products](../references/products.md). It has one planted defect at a known place. Copy it into the scratch folder.
2. **Dry-run the rest locally.** Hand the filled rehearsal assignment to yourself as a dry handoff. Run the save and hash steps on the scratch copy, and on a ballot route also run `verdict` and `recheck`. This covers everything except what only the host can show: dispatch, the host session ID, the token echo and the return path. Spend the one live rehearsal seat on those. A new role or template on a route already rehearsed live in this run needs only the dry handoff.
3. **Set up.** Reserve, bind and fill the rehearsal seat as steps 4 and 5 describe.
   - **Ballot route:** set up the case as steps 1 to 4 of the format [positive recipe](../references/format.md#positive-recipe) describe, with one criterion the defect breaks.
   - **Loop route:** pair the defective copy with a clean copy as `A` and `B`. Write that one criterion as the rehearsal's bar, and hash it.
4. **Send.** Send the rehearsal through the same route, the same template and the same return path the real seats will use.
5. **Check the results.** Every one of these must hold:
   - The host returns an ID tied to the reply.
   - The reply's first line echoes the seat's session value.
   - The reply's hash lines equal the frozen hashes.
   - On a ballot route:
     - The ballot fails the criterion, anchored at the planted defect.
     - `verdict` exits 1, and the saved export rechecks `MATCH`.
     - After one byte of the case changes, `verdict` exits 2 and `recheck` prints `MISMATCH`.
   - On a loop route, the critic prefers the clean side and anchors the defect.
6. **On any other result,** the route is unusable and real dispatch waits. Find the cause with [diagnose](diagnose.md), then rehearse again.

Rehearsal seats count against the allowance. They never serve as real seats.

Done when every check in step 5 held, and the dispatch record names the rehearsal's route, time and result.

## 4. Bind each seat's identity

Reserve each seat's cost in the ledger before launch. Then give every seat one one-time token as its session value:

1. Make the token with `python3 -I -c "import secrets;print(secrets.token_hex(8))"`.
2. Confirm that no other seat or excluded value uses the token.
3. Before launch, put the token in the assignment. For a panel, also put it in the roster. Each seat opens once and receives its assignment once.
4. On return, record the host-supplied session ID beside the token.

**Panel roster.** Each entry's `session` is the token. Its `reviewer` is one discrete ID fixed before launch, such as an agent path the host lets you name, or else one you assign to this seat alone. Both values follow the identifier rules in [format](../references/format.md#layout), and a seat label is never one. When every entry holds both values, freeze the agreement and compute its sha256. Send no panel assignment before that digest exists. As returns arrive, give the owner the mapping from each reviewer ID and token to its host session ID.

**Loop and worker seats** need no roster entry. They still get a token, and they carry the bar digest.

The host-supplied session ID is the identity. Labels and tokens only tie a return to its seat. Step 8 checks the host ID on each return.

Done when every seat has a reserved amount, a neutral label and a unique token. For a panel, the agreement digest must also have been computed after the last roster value was written.

## 5. Fill the assignment

Copy the template once per seat. Fill the header, then the body for the seat's role:

- **Panel reviewer:** the reviewer body, holding only its own group's criteria, worded as in the bar, and the agreement digest. Quality seats and integrity seats get separate assignments.
- **Worker:** the worker body, for an outcome from [carve](carve.md) or an approved repair. A repair carries the finding and its anchor.
- **Loop builder, critic or integrator:** the header, followed by the filled prompt from [loop](loop.md). A loop critic gets the comparison ID, the bar digest, the bar's criteria wording and the neutrally named copies, never the bar file.

Fill "How to observe" from [inspect](inspect.md) for the medium. Some criteria need a human preference, or an observation no subagent can make. Give each such criterion to a person seat, or leave its result unknown. [Evidence](../references/evidence.md) gives the proof strength each kind of seat can carry.

Read the exact outgoing text once, end to end.

**Reviewer or critic text.** Files the bar assigns as evidence go in as evidence, and the seat treats them as claims. Outside those files, confirm that none of these appear, including in seat labels and file names:

- any earlier verdict, score, finding or ballot
- either sealed claim, or any hint of the expected result
- which file is newer, which side is incumbent, challenger or reference, who made what, or change notes
- the author's or the lead's identity or reasoning
- other seats' identities or returns
- the ledger, the workbench, the bar file, the agreement file, a ballot path, or any permission, path or location the bar records

**Worker or builder text.** It carries the finding and anchor it must fix, plus its own writable files, or for a builder or integrator its own folder. It leaves out the sealed claims, other seats' returns, the ledger, the workbench and every other operator location.

Done when every slot is filled and the read found nothing that the seat's role excludes.

## 6. Send

Give each seat its own new subagent. Each subagent receives exactly one assignment.

- **Timing.** Read-only seats go out together. Builders and integrators also go out together when the host keeps each one inside its own scratch folder. Otherwise, send them one at a time, as step 1 describes. A worker that may change a baseline file goes out alone, with no other seat out. Send the next seat only after its return passes checks 1 to 7 and a new baseline is frozen. After an invalid return, send nothing on that baseline until the owner settles it.
- **Subagent tool.** Use this route on either host when the capability check found the tool.
  1. Open a new subagent with the tool this session lists.
  2. Set the model and effort explicitly wherever the host offers them.
  3. Record the values the host reports back.
  4. Give the filled assignment as the subagent's whole task.
- **Fresh CLI session.** Run the installed CLI in its non-interactive print mode. Pass the assignment as the prompt, and set the model, effort and allowed tools with the options its own `--help` names. Keep the full output.
- **Person-opened session.** Follow the matching row in [hosts](../references/hosts.md#choose-a-route-on-one-host).
- **Cross-family seat.** Use one only under gate line 8. A different family adds diversity alone. Record [the three independence lines](../references/hosts.md#name-the-independence-you-have) for every seat.
- **Worker writes.** Enforce writable paths through the host where it can. Where the host can only instruct, the step 1 comparison is what detects a write outside them.

Once sent, the assignment is frozen. To correct it, cancel the seat and send a fresh one.

Done when each seat's record holds:

- the route
- the token
- the send time
- the model and effort, each either confirmed or "requested, not confirmed"
- the independence lines
- the reserved amount

## 7. Supervise

- **Progress.** Watch each seat through the host's status or wait control, and record each progress point in the ledger. Updates to the [workbench](loop.md#workbench) never reach a seat.
- **Reviewers and critics.** Send a running reviewer or critic nothing except a cancellation. If one asks a question, answer only by quoting its own assignment, or say "unknown", and record the exchange. If an answer would need new information, cancel the seat, fix the assignment and send a fresh seat.
- **Workers.** A worker may receive a fact that is already inside its scope. Widening a worker's scope needs the owner.
- **Limits and stops.** When a seat reaches its limit, cancel it through the host and record what it spent; its result counts as missing. On an owner stop, cancel every running seat the same way.
- **Lost seats.** A lost connection does not prove that a seat stopped. Settle the seat by identity through [resume](resume.md). For a capability lost mid-run, follow [hosts](../references/hosts.md#if-a-capability-disappears-mid-run).

Done when every seat has returned, has been cancelled with its spend recorded, or has been settled through resume.

## 8. Prove the return

Save the full reply exactly as returned, outside both input folders. A panel reply goes in the replies folder, and any other reply goes in the scratch folder. Then check it.

**Every return**

1. **Identity.** The host shows a session ID for this reply. Record it beside the seat's token, and confirm that it differs from every other seat's ID and from every excluded identity. If no ID is shown, the return is invalid.
2. **Echo.** The reply's first line carries this seat's session value.
3. **Bytes.** The reply's hash lines equal the frozen hashes. Repeat the step 1 manifest and hashing into new files, for the seat's own folder and for the wave's baseline, and compare each with its frozen version. A peer's folder never enters this comparison. A read-only seat changed nothing. A builder or integrator only added new files in its own folder. A worker changed only its writable files.

**Reviewer ballot**

4. **Anchors.** Open every anchor of each fail, and at least one anchor for each passed criterion. Confirm that each anchor opens at the place it names and shows what the reply describes. This step locates the evidence; it does not judge the criterion again.
5. **Save.** Copy the contents of the reply's JSON block, byte for byte, to the seat's rostered ballot name in the ballot folder. Record the file's sha256.
6. **Check.** Run `python3 -I scripts/gauntlet_check.py verdict AGREEMENT BALLOT_DIR`. While seats are still out, BLOCKED for the ballots not yet in is expected. An error that names this ballot's file makes the ballot invalid.
7. **Claims.** Compare the ballot with the sealed claims, and record each overturn.

A ballot that fails check 1, 2, 3 or 4 never enters the ballot folder. Its seat counts as missing.

**Worker return**

4. **Files.** Each changed file's sha256 equals the hash the worker reported, and the file appears in the diff.
5. **Rerun.** In a fresh process, run the check that the bar or carve fixed for this outcome before the worker was sent, then its inverse case. The worker's stated command and output are a claim to compare, never a command to run. Only a check you ran counts as executed proof.
6. **Effects.** Before anything reruns, take every uncertain external effect through destination reconciliation in [diagnose](diagnose.md).
7. **Drift.** A change outside the writable files, anything but new files in its own folder from a builder or integrator, or a change to the bar's tests or a protected path, makes the return invalid. Keep the changed files as found and report them; restoring them needs the owner. Record a request to widen scope as a proposal.

After a valid worker return, freeze a new baseline, as in step 1, before any other seat is sent. A valid worker return goes back to the lead as a candidate for review, never as an approved result.

**Loop return.** A builder or integrator also takes worker checks 4 to 7. For a critic, open every anchor it gives, as in ballot check 4. Then hand the return, and any overturn from step 2, to [loop](loop.md). No loop seat needs a ballot folder, `verdict` or a formal report.

Every invalid return stays on record with its reason. Nobody edits, retypes or completes a ballot. An invalid return holds only its own seat: independent seats go on, and the incumbent stays. A change under the baseline roots that no seat was authorized to make is drift: it stops new dispatch and every integration, and is reported with its paths to the owner.

Done when every return is recorded as valid or invalid with its reason, every valid ballot is in the ballot folder, and every valid loop return has reached loop.md.

## 9. Retry only for a broken return

The ledger fixes the attempts per seat before dispatch. If no number was set, a failed attempt stays failed until the owner sets one.

A retry is allowed for exactly five causes:

- no reply
- a timeout
- a truncated reply
- a cancelled seat
- an invalid return

A fail, a dissent, a minority finding or an unwelcome result means the review is working. None of them is a cause for a retry.

Before a retry:

1. Settle the earlier seat by identity through [resume](resume.md). If it may still be running, cancel it first.
2. For a worker with any uncertain effect, reconcile at the destination through [diagnose](diagnose.md).
3. Confirm that the usable allowance covers the new attempt.

A retry is a new fresh seat and a new attempt. The failed attempt's spend stays recorded.

A loop seat retries inside the same comparison.

A panel seat cannot be swapped within a generation. A new seat changes the roster, which changes the agreement digest, which makes every existing ballot stale. Instead:

- Report that the generation is BLOCKED.
- Report its cost so far and the cost of a fresh generation.
- Keep the old agreement, ballots and export as history.
- Let the owner decide.

## 10. Escalate nothing on your own

A FAIL, a BLOCKED result, a plateau or a spent allowance ends in a report. Each of these needs the owner's new go-ahead:

- adding seats, or retries beyond the ledger
- switching model family
- raising the allowance
- changing the mode or the panel shape
- moving to full certification
- publishing

A return that asks for more access, more seats or more time grants none of them.

## 11. Short of capacity, or working alone

Follow these steps when the host offers no independent route, or offers fewer seats than the roster needs.

1. Run the deterministic checks the agreement authorizes, including `verdict` on the ballots that exist.
2. Fill the assignment for every unfilled seat. Complete every slot except the values the host will supply.
3. State the open question in the reply:

   ```text
   Open question: <criterion id>: <the observation that would decide it>
   Seat that can decide it: <group and duty, or the person who can observe it>
   Assignment ready at: <path in the scratch folder, or: in this reply>
   Effect: the outcome stays BLOCKED until a validated return arrives
   ```

4. If the owner wants one, offer a scoped challenge. Its report reads `limited: true`, and it never stands in for a full panel.

Every ballot comes from a seat the host identified. The lead and the author fill no ballot, speak as no reviewer, and create no identity, approval or receipt.

## 12. Finalize

1. **Close out.** Confirm that every seat has returned or closed, and that every return is recorded as valid or invalid.
2. **Peer check.** Repeat the [peer check](advise.md#peer-check) before any handoff.
3. **Verdict.** For a panel only, run `python3 -I scripts/gauntlet_check.py verdict AGREEMENT BALLOT_DIR`.
   - Exit 3 means the arguments are wrong. Fix the command and rerun.
   - If writing is authorized, save stdout under a new name in the export folder the bar names. Otherwise, give the report in the reply and save nothing.
4. **Recheck.** For a panel, when an export was saved, run `python3 -I scripts/gauntlet_check.py recheck AGREEMENT BALLOT_DIR EXPORT`. It must print `MATCH`. `MISMATCH` means the inputs or the export changed since the verdict run; find out which before reporting anything. With no saved export, recheck cannot run. Report "recheck: not run, no export", and claim no match.
5. **Ledger.** Record the spent cost and time, the reserved amount, the attempts per seat and each seat's final state, each once. Record them at the ledger's exact path, or in the reply when no ledger path was authorized.
6. **Hand over.** Give [verdict](verdict.md) a panel's export, dispatch records, full replies and overturn records. Give the loop seats' records and overturns to [loop](loop.md). Worker returns stay with the lead as candidates for review.

Done when:

- for a panel, `recheck` printed `MATCH` on the saved export, or the reply gives the report and says "recheck: not run, no export"
- the ledger, or the reply, shows the final spend
- every record has reached its destination from item 6
