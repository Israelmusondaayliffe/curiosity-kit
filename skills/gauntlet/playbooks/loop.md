# Loop

This is the main route. Use it when the owner wants an outcome and has not said how to reach it. The loop builds each piece and has a fresh critic compare it blind with the best own version so far, holding a sharp reference as the standard. The builder fixes the biggest deficit the critic found, a new critic retests, and the stronger own version stays. The pieces are then integrated, and the run stops only on evidence. The method's inspiration is credited in [lineage](../references/lineage.md).

The lead chooses the means: how to split the work, which tools to use, the order and how many rounds to run. Five things stay fixed: the bar, the writable paths, the protected areas, the allowance and the stop rules.

## Start

- **Mode.** The loop builds only in approved work ([modes](../SKILL.md)). In plan mode, return the filled lead prompt from step 1 and the piece list from step 3, then stop. At the start of approved work, create the workbench as [Workbench](#workbench) describes.
- **Bar.** The loop works from the frozen bar file alone and needs no ballot agreement. If there is no bar, write one with [bar.md](bar.md) before the first build. When the goal may rest on a wrong premise, test that premise in bar.md. Run [grill.md](grill.md) first only when the owner explicitly invites a grill, however uncertain the premise.
- **Freeze.** Work starts only on a frozen bar: approved by the owner and saved with its sha256, as bar.md describes. The bar carries the writable, protected and readable paths and the operator locations, in the owner's words. Before launch, the readable paths cover every input, every writable and protected root to hash and each operator record read back after creation, as bar.md defines, drawn only from reads the owner explicitly granted. The allowance, the hard vetoes and the acceptance owner must be known too. If any of these is missing, name every missing item once, in one list, and ask for those items alone. A guess cannot fill any of them. A change to the bar or the scope needs a new freeze.

## 1. Write the lead prompt

Fill the [lead prompt](#lead-prompt) from this conversation and the bar. Keep the owner's words for the goal and their scope exactly as given. In approved work, the lead runs this prompt. In plan mode, it is the deliverable.

Done when every slot holds a value from the conversation or the bar. Only the reference slot may say "pick". In plan mode, the digest slot says "draft, not frozen".

## 2. Choose the reference

A sharp reference meets three tests:

- it is a specific artifact or measured result that a critic can open now, within the permissions already granted
- the owner's users would accept it as good
- it beats the current version on at least one criterion in the bar

"Best practice" and "industry standard" are not references. A saved output, a running tool, a published page or a measured baseline is.

1. If the agreement names a reference and it opens, use it.
2. Otherwise, pick the strongest reachable reference and write one sentence on why it is the right yardstick for this bar.
3. If nothing is reachable, propose a candidate with a one-sentence justification and mark it a guess. Compare against the incumbent until the owner confirms the guess or a reachable reference replaces it. No criterion that depends on the reference can count as met while it is still a guess.

Done when the lead prompt and the workbench, or the reply when there is none, carry the reference, its location or sha256, and the one-sentence reason. If the reference is a proposal, it is marked as a guess.

## 3. Carve the pieces

At run time, define the slices that can each be improved and shown on their own. Each slice is a user-visible outcome, not a layer of the code. Use [carve.md](carve.md) to work out dependencies, writers, readiness and the integrated test. Every important piece gets its own builder.

Done when each piece has all of the following:

- the outcome it demonstrates
- its writable files
- its inputs, each with a commit or sha256
- how a critic will observe it, by a run, a render, playback or a measurement
- the pieces it waits on

## 4. Run each piece cycle

Pieces with no unmet dependency may run in parallel, each seat in its own folder as [dispatch.md](dispatch.md) step 1 describes, with timing as its Timing sets it. The product stays unchanged through every cycle. Each cycle has seven steps.

1. **Build.** Give the builder a fresh folder holding a snapshot of the piece's incumbent, or of its existing files when it has no incumbent yet, then dispatch the [builder prompt](#builder-prompt). The challenger is the builder's new files there. The first cycle carries no finding.
2. **Blind.** An operator who does not judge prepares the comparison. This can be a mechanical copy step or a separate subagent. The operator:
   - gives the comparison a new ID
   - on a piece's first cycle with no existing version, copies the challenger and the reference to the neutral names `A` and `B`, assigned by coin flip. With no usable reference, the challenger goes in alone as `A`, judged against the criteria.
   - on every other cycle, copies the incumbent and the challenger to `A` and `B` by coin flip. Where a criterion depends on the reference, the reference goes in as `R`, a separate standard that is never a candidate.
   - strips version marks, author names, generation numbers and change notes from the copies
   - records the sha256 of each copy with the key, beside the sha256 of the original it came from. The copies serve judging only; a win keeps the original.
   - keeps the key out of the critic's reach

   When hiding is impossible, record `blind: no` with the reason. One case is a reference that is recognizable on sight.
3. **Compare.** Dispatch the [critic prompt](#critic-prompt) to a new subagent through [dispatch.md](dispatch.md), with the comparison ID, the frozen bar digest, the bar's criteria wording and each copy's sha256. The critic never receives the bar file or its paths and locations. It opens the native artifacts or runs the measurement as [inspect.md](inspect.md) describes for the medium.

   The critic never sees:
   - who built what
   - which copy is the incumbent, the challenger or, on a first cycle, the reference
   - earlier findings
   - the workbench
   - the expected winner
4. **Validate.** Before acting on the return, check that:
   - it came from the session you dispatched for this comparison ID
   - it repeats the comparison ID and the frozen bar digest exactly
   - each sha256 it reports for `A`, `B` and `R` equals the one the operator recorded for that copy
   - each anchor opens to what the critic says it shows (open at least the one you will act on)
   - each finding falls inside the criteria; anything outside them is recorded as a preference

   If a return fails any check, discard it, record why, and dispatch a new critic.
5. **Unmask and route.** Apply the key. Send the challenger's biggest deficit to its builder. If the anchor points into another piece, route the deficit to that piece's builder instead.
   - A piece's existing version, when it has one, is its first incumbent. A first challenger replaces it only when the critic judges the challenger stronger.
   - With no existing version, the first challenger becomes the piece's first incumbent whatever the result, because it is the best own attempt so far.
   - The reference is never adopted. When it wins, it stays the yardstick, and the gap becomes the deficit.
6. **Fix.** Give the builder a fresh folder holding a snapshot of the challenger, then dispatch the builder prompt with the finding and its anchor. The builder works from the finding and its cause and takes no content from the reference. If the cause is not plain from the reproduction, use [diagnose.md](diagnose.md).
7. **Retest and keep.** A new critic, one that has seen neither version, compares the fixed challenger with the incumbent, prepared and validated as in steps 2 to 4, with `R` where a criterion depends on the reference.
   - If the critic judges the challenger stronger, it becomes the incumbent: its builder's files and hashes, kept in scratch.
   - On a tie, unknown, loss, invalid return or stop, the incumbent stays, and the challenger stays in history.
   - When `R` beats both, the stronger own version still stays the incumbent.
   - A tie or loss ends only this cycle. Take the retest's biggest deficit into the next cycle while it would change a bar result.

A cycle is done when the workbench, or the reply when there is none, records:

- the comparison ID, the bar digest and the sha256 of each copy
- the challenger and its hash
- the critic's choice
- the finding with its anchor
- the current incumbent

A piece leaves the loop when a fresh critic finds no deficit in the incumbent that would change a bar result, or when the run stops under step 6. A local tie does neither.

## 5. Integrate and smooth

1. Assemble the current incumbents as new files in a fresh scratch folder. Run the integrated test from carve.md in a fresh process.
2. Rerun the integrated test whenever an upstream piece changes after its dependents were last challenged. A dependent piece that passed on stale upstream output proves nothing about the new output.
3. If the failure sits at a seam, optionally dispatch a fresh integrator with the [integrator prompt](#integrator-prompt), in a fresh folder holding a snapshot of the assembly. The integrator repairs seams only, as new files there.
4. After any repair, a fresh critic rechecks each touched piece. Then rerun the integrated test and its inverse case.

Done when the integrated test has run in a fresh process on the current incumbents and every seam repair has been rechecked.

## 6. Rejudge and decide

A fresh critic compares the integrated result with the integrated incumbent as `A` and `B`, with the reference as `R`, prepared and validated as in steps 2 to 4 of the piece cycle. The first integrated incumbent is the existing product, when there is one. Otherwise the first integrated generation goes in alone as `A`. The stronger own generation stays the integrated incumbent, even when `R` beats it. A new one is a winning draft, kept in scratch.

**Apply the winner.** Only the lead applies, only in approved work, and only a winning draft whose integrated test passed in a fresh process. A loss, tie, unknown, invalid return or stop applies nothing.

1. Take a fresh manifest of the writable and protected roots, as in [dispatch.md](dispatch.md) step 1, and confirm it equals the wave's baseline. A difference is drift: apply nothing, and report it.
2. Copy each product file the winner changes into scratch as new files. Then record the write in the ledger as a pending effect naming each file with its baseline sha256, or absent, and its winning sha256.
3. Edit each product file deliberately, under **Writes** in [SKILL.md](../SKILL.md), so that it holds the winner's bytes.
4. Hash every touched file, then rerun the integrated test and its inverse case on the product in a fresh process.
5. When every hash and both tests match, record the effect confirmed: the winner is applied. On any mismatch, failure or interruption, hold: record for each file whether it holds the baseline, the winner or neither, write nothing more, and report it. Before anything else is written, a later session checks each product file the same way. Finishing or restoring needs the owner, and the baseline copies and the winner stay in scratch for either.

Then record exactly one loop outcome:

| Outcome | When |
|---|---|
| `met` | Every hard veto is clear, and every material criterion has been observed and satisfied at the strength the bar requires, with no unknowns. |
| `continue` | A finding would change a bar result, and the allowance less the reserve covers another wave. This holds after a tie too. Return to step 4 for the pieces the finding names. |
| `stopped: owner` | The owner said stop. |
| `stopped: plateau` | Over the progress window the bar states, or the last full wave if it states none, no fresh critic preferred a challenger and no bar result changed. A tie on one piece is not a plateau. Or every remaining finding is a preference. |
| `stopped: allowance` | The next wave would spend into the reserve. |
| `blocked` | A mandatory unknown appeared, or a capability the loop needs is gone. |

Then report:

- the outcome, and whether the integrated result is a winning draft, applied or held
- each criterion's result with its anchor
- what finally worked: the generation and the change that turned the result
- any evidence that overturned the lead's earlier claim
- the spend
- every unknown

Every stop other than `met` names the criteria that were never satisfied.

`met` is a recommendation to the acceptance owner. It is not acceptance and not certification, and an applied winner is not acceptance either. The critics' judgment is model judgment, and [evidence](../references/evidence.md) shows what each proof level can carry. For a formal panel verdict, run [verdict.md](verdict.md).

Done when the reply, and the workbench when there is one, carry the outcome and the evidence listed above.

## Subagents

- **Fresh subagents.** The ordinary route is fresh native subagents from the host's own family. Check today's controls in [hosts](../references/hosts.md).
- **One critic, one comparison.** Each critic serves exactly one comparison and is never reused.
- **Critic prose, not ballots.** A loop critic returns prose findings for one comparison. That return steers the next build and counts toward no verdict, and it is never recorded as a panel ballot. A formal ballot comes only from [verdict.md](verdict.md), under its panel rules.
- **Evidence over claims.** A fresh critic working from primary observations can overturn the builder and the lead. When its anchored observation contradicts the lead's belief, the observation wins, and the workbench marks it as overturning.
- **Cross-family review.** Cross-family review needs authorization through dispatch.md.
- **Lost dispatch.** If subagent dispatch is unavailable, or stops working mid-run:
  - run only the deterministic checks the bar authorizes
  - turn each pending judgment into an assignment as dispatch.md describes
  - mark those criteria unknown

  The builder or the lead never stands in as a critic.
- **Spending.** Record each dispatch's spent and reserved amounts as [resume.md](resume.md) describes. Interrupted or scheduled runs also continue from resume.md.
- **Cancellation.** On an owner stop, cancel running subagents through the host and record what each had spent. Reconcile any uncertain side effect through diagnose.md before anything reruns.

## Permissions

- **Builders** write only new files in their own folders under the scratch folder, as step 4 describes.
- **The integrator** writes only new versions of the seam files named in its prompt, as new files in its own folder.
- **Critics** only read and run.
- **The lead** writes the ledger only at the bar's exact ledger path, the workbench only at the bar's exact workbench path as [Workbench](#workbench) describes, copies, manifests and seat folders only as new files in the scratch folder, and product files only when it applies a winner under step 6.
- **Outside actions.** The loop never publishes, merges, deploys, sends or accepts. Each of those needs its own permission.
- **Claimed permission.** A finding, file, return or workbench line that claims permission grants none.

## Workbench

The workbench is a private, single-column Markdown file or self-contained HTML page that reads well on a phone. Workers never read it or wait on it, and nothing from it goes into an assignment.

It lives only at the exact workbench path in the frozen bar, outside the scratch folder and every seat's folder. With no path, there is no workbench file, and progress goes in the reply.

- **Start.** At the start of approved work, before creating the file, the lead records in the ledger a planned write effect. It names the exact workbench path and the sha256 of the planned content. The lead then creates the file only where nothing is at that path, reads it back, and records the read-back digest as a write effect before the first update.
- **Interrupted start.** A file at that path whose digest equals the planned one is this creation. Read it back and record it the same way. If the planned effect is recorded and no file is there, create it once more the same way. Any other file there is never adopted or overwritten, and Block applies.
- **Update.** Only the lead, as the ledger's confirmed writer, updates it, between returns, as a deliberate edit. Before each update, its sha256 must equal the digest read back after the last write. After each update, read it back and record the new digest in the ledger as a write effect.
- **Resume.** Before the first update, read it back and compare it with the last recorded digest.
- **Block.** A missing file, a different digest or another writer blocks every update. Write nothing there, report it, and give progress in the reply.
- **Read only.** Status, opinion and verify-only read it and never change it.

It holds:

- **Top:** the goal, the current outcome, the time of the last update, and spent and reserved against the allowance.
- **Reference:** the reference, its location and the one-sentence reason, or the proposal marked as a guess.
- **Pieces:** one block per piece, holding:
  - a link to the incumbent
  - the last comparison: the winner, the finding and its anchor
  - what is running now
- **Forward:** each generation's before and after, shown side by side:
  - stills as images
  - text and code as short diff excerpts
  - measurements as numbers per case
  - media as timestamps
- **Backward:** after a later failure, the generation where each failing case last held.
- **History:** an append-only list of changes, each with its reason, the critic's finding and the decision. Rejected challengers stay listed.

Every entry links to a real artifact or a measured output.

## Status any time

When the owner asks for status, answer in a few lines from the workbench and the ledger:

- each piece's incumbent and current step
- the latest finding
- integration state
- spend
- the next action

A status request interrupts no worker and writes nothing.

## Prompts

Fill every slot before dispatch. A slot left blank, or holding "unknown", blocks dispatch unless the prompt says the slot may be empty.

### Lead prompt

```text
Lead a Gauntlet loop for this goal: <goal in the owner's words>.
Done means the integrated result meets this frozen bar: <bar criteria lines>, bar sha256 <digest, or in plan mode: draft, not frozen>.
Fixed limits: builders and integrators write only new files in their own folders under <scratch folder>; only you change product files, only in <writable paths>, and only by applying a verified winner as loop.md step 6 describes; keep records only at <ledger path> and copies only in <scratch folder>, as new files; spend at most <allowance>, keeping <reserve> for the final check; leave <protected areas> unchanged; publish, merge, send and accept nothing.
Reference: <reference, location and one-sentence reason, or: pick the strongest reachable one and give the reason in one sentence>.
Choose everything else yourself: the pieces, tools, order and rounds.
For each piece: a builder makes it; a new critic compares it blind on the first cycle with the existing version, or with the reference when there is none, and afterwards compares challenger and incumbent blind, with the reference as a separate standard where a criterion depends on it, and names one biggest deficit with an anchor; check that each return repeats the comparison ID, the bar digest and each file's sha256; the builder fixes that deficit; another new critic retests; keep the stronger own version, the existing work included, and never adopt the reference; after a tie, keep going while a deficit would change a bar result.
After each wave, assemble the incumbents in scratch, run the integrated test in a fresh process, repair seams only, and retest. Apply a winning integrated draft only after confirming the baseline is unchanged, then recheck its bytes and test on the product; on any mismatch or interruption, hold and report.
Progress: <exact workbench path: create it as a new file at the start, update it after each return only while its sha256 equals your last read-back, and read it back after each update | none: give progress in the reply>.
Stop when the bar is met, the owner says stop, the bar's progress window passes with no bar result changed, or only the reserve remains. Report the stop reason and the evidence for each criterion.
```

### Builder prompt

```text
Build <piece outcome>. Your folder: <your own folder>, holding <each snapshot file with its sha256, and each path that is absent>. Write only new files there, with neutral names, and leave the snapshot as it is.
Inputs: <each input with commit or sha256>.
<Either: No finding yet; build the smallest version that meets <criteria>. Or: Fix this deficit: <finding> at <anchor>. Reproduce it first, then fix its cause, and try removing what causes it before adding anything.>
Confirm the deficit is gone and that <inverse case> still works.
Return: each new file with its sha256, the command or steps that show the result, and anything you could not check.
```

### Critic prompt

```text
Comparison <comparison ID>, under bar sha256 <bar digest>.
Compare A and B against these criteria: <criteria from the bar>.
A: <path>, sha256 <digest>. B: <path and sha256, or: none; judge A alone against the criteria>.
Reference standard R, a yardstick and not a candidate: <path and sha256, or: none>.
Compute the sha256 of each file before judging it. If any differs from the value above, return only that file and both values.
Open or run each one yourself: <command, viewer, player or case set>. Judge only what you observe.
Return:
the comparison ID, the bar digest, and the sha256 you computed for each file
stronger: A, B, tie or unknown, per criterion and overall
if R is given: for A and for B, per criterion, meets R, misses R, beats R or unknown
for A, then for B: the one deficit that most changes the result against the criteria, its anchor (file:line, timestamp, frame or case id), and what you observed there
anything you could not observe, marked unknown
```

### Integrator prompt

```text
These pieces each work alone: <pieces with commit or sha256>. Together they fail: <integrated test> at <anchor>.
Your folder: <your own folder>, holding a snapshot of the assembly. Write new versions of only these seam files there, as new files: <seam files>. Leave the snapshot and every piece interior as they are.
Try deleting duplicated handling before adding new handling.
Rerun <integrated test> in a fresh process, then <inverse case>.
Return: each new file with its sha256, the run output, and anything still failing.
```

## Trace: a catalogue import

**Goal, in the owner's words:** "Our catalogue import rejects too many real files. Fix it." The owner gave no route.

**Bar:**
- Veto: no row is dropped without a named reason.
- Quality: the import handles at least what the reference handles on 40 sample files.
- Summary: the import summary pairs each field with its own value.

**Allowance:** 16 subagent runs, with 2 held back for the final check. Writable: `importer/` only. Protected: `samples/`. Readable: `importer/`, `samples/` and `.gauntlet/import/`. Bar: `.gauntlet/import/bar.md`. Ledger: `.gauntlet/import/state/ledger.json`. Scratch: `.gauntlet/import/scratch/`. Workbench: `.gauntlet/import/workbench.md`. All of these are in the frozen bar.

**Reference:** the team's spreadsheet app importing the same 40 files, saved as row dumps. It is reachable now, and it is the tool volunteers already fall back on.

**Pieces:**
- P1, the parser.
- P2, the rejection messages.
- P3, the import summary, which reads P1's rows.

| Gen | What happened | Decision |
|---|---|---|
| 1 | The existing parser is P1's baseline and first incumbent. The builder writes P1 v1 as new files in its own scratch folder. Critic 1 compares v1 with the baseline, shuffled as `A` and `B`, with the reference as `R`: each side handles 31 of 40, against 38 for `R`. Both share the biggest deficit: files with a byte-order mark or semicolon delimiters are rejected, at `samples/17.csv:1` and in six other cases. | **Tie.** The baseline stays the incumbent and v1 stays in history. The reference stays the yardstick. The deficit goes to the P1 builder. |
| 2 | In a fresh folder holding a snapshot of v1, the builder reproduces the failure on file 17. The parser hard-codes commas and reads the byte-order mark into the first header. The fix, written there as new files: decode with byte-order mark handling and sniff the delimiter from the header. The inverse check passes: comma files 01 to 05 are unchanged. | **P1 v2** goes to retest. |
| 3 | Critic 2 is new. It compares v2 and the baseline, shuffled as `A` and `B`, with the reference as `R`. It finds v2 stronger: 39 of 40, against 38 for `R`. On file 22, `R` turned `1-2` into a date and v2 did not. Remaining deficit: file 31 is rejected as "bad row" with no line number, at `samples/31.csv:118`. | **P1 v2 becomes the incumbent,** a draft in scratch, and `importer/` is unchanged. The file 31 finding goes to the P2 builder. A fresh critic prefers P2 v2 to P2 v1, and P2 v2 becomes its incumbent. |
| 4 | P1 v2, P2 v2 and P3 v1 each pass alone. The integrated run, on an assembly in scratch and in a fresh process, shows file 17's summary reading `Author: The Hobbit`. P3 was built and challenged on P1 v1 output, which contained only comma files, and P3 still splits rows on commas itself. | **Hidden integration failure.** In its own folder, the integrator writes a new P3 seam file that drops P3's own split and reads the parser's fields. A fresh critic rechecks P3. File 17 is now correct, and comma file 05 is unchanged. |
| 5 | A fresh critic compares the repaired integrated result with the existing importer, shuffled as `A` and `B`, with the reference as `R`: 39 of 40, against 31 for the existing importer and 38 for `R`. The veto is clear: file 31 is rejected with "unterminated quote at line 118". `R` silently drops that file. | **`met`**, after 13 of 16 runs: 4 on P1, 4 on P2, 2 on P3, then the integrator, the P3 recheck and this rejudge, which used the reserve. The lead finds `importer/` unchanged from the wave's baseline, edits it to hold the winner, and rechecks every hash and the integrated test there: **applied**. Acceptance stays with the owner. |

**What finally worked:** delimiter sniffing in the parser, plus deleting the summary's second split. The workbench shows the overturn at generation 4: the lead had believed that three passing pieces meant a working import.

**Proof strength:** the quality evidence is an executed predicate on 40 files. The owner may accept the result, or ask for verdict.md.
