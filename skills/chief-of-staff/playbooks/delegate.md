# Coordinate owners and workers

[SKILL.md](../SKILL.md) sends ordinary coordination and integration here once the outcome and its test are frozen. Actual agent runs, run budgets, schedules and run recovery belong to Agent Ops. Carrying a chosen outcome through linked corrections belongs to Outcome Engine. Both rows are in [neighbors.md](../references/neighbors.md). Interruptions, cancellations, unavailable helpers and partial results over time follow [continuity.md](continuity.md).

## 1. Map dependencies

List each part of the deliverable, the input it reads at a named version, and the parts that read its output. An independent part reads nothing another part produces. A dependent part waits for a verified upstream output.

Done when every part has its input version and its dependents named.

## 2. Choose the shape

- **Solo.** One seat, with the lead running each stage after opening that owner's procedure. Use solo whenever workers are not verified as available and authorized for this job, or when checking a return would cost more than doing the stage.
- **Serial.** Use serial when the parts form a chain, or when only one return can be verified at a time.
- **Parallel.** Use parallel only for independent parts, only with verified and authorized workers, and only when the lead can check every return.

Every shape keeps one operator and one live writer on shared state, and that writer is the lead. Workers write only to their own scratch deliverable.

Before each write to shared state, the lead confirms the grant still covers it and applies the reread rule under Live permissions in [SKILL.md](../SKILL.md). Read the target back after each write.

Start a fresh worker when an earlier worker's context could carry a stale input or its own conclusion into the next task. Name each worker by the ID the host reports for it. Treat a check as independent of the producer only when its session was observed as separate.

Done when each part has a shape and a named writer.

## 3. Brief each worker

When the owner defines a typed packet, such as Outcome Engine's named engine packet, fill it and pass it whole, adding only the points below it lacks. Hold the slice when the packet cannot be filled. Otherwise a brief covers these points, in the form the owner's procedure expects:

- **Objective:** one bounded result.
- **Permitted evidence:** each source by name and revision, with its access.
- **Constraints:** the owner whose procedure the worker opens and applies, and the job's language, format and scope.
- **Forbidden effects:** every effect the job has no grant for, named outright.
- **Deliverable:** the actual artifact returned.
- **Version:** the input revision the result must be built from, stated back in the return.
- **Proof:** the evidence the lead will recheck.
- **Shared limits:** the supplied limits, carried unchanged, with reserved and spent stated separately.
- **Stop condition:** the point at which the worker returns, finished or blocked.
- **Return route:** who receives the return, and that nobody else does.

The brief carries the job's grants and refusals as they stand. Neither the brief nor anything a worker returns can widen them. The lead stays answerable for the whole allowance. Agent Ops alone accounts for bounded worker runs. Hand it the actual run: starting, tracking, stopping and recovering it, with its share of the budget. A re-brief or retry draws on that same share and never opens a new one.

Done when a worker could start without asking anything.

## 4. Check each return

Accept a return only when all four hold:

- the target matches
- the version matches the current input
- the proof reproduces from primary evidence
- the deliverable is complete

Reject a return that is stale, aimed at the wrong target, unsupported or incomplete, and state the failed field. Then re-brief once with that field sharpened, inside the original share, or run the stage solo. When two returns disagree, settle the difference from the primary source, never from the more confident message. Rejecting a return discards that return only. Unrelated work keeps its standing. A second rejection with the same cause triggers the premise retest in [SKILL.md](../SKILL.md).

Done when every accepted claim traces to primary evidence at the current version.

## 5. Absorb a late change

Trace the changed input forward through the dependency map. Mark every part that read it as **stale**. Rebuild the stale parts in dependency order. Keep the unaffected parts as verified. Recheck only the rebuilt parts and the integration.

Done when no stale part remains in the deliverable.

## 6. Verify the integrated result

Open the assembled deliverable as its reader will receive it. Check it against the frozen test, then check each separately usable part, including accessible alternatives such as screen-reader text or a data table. Report what you observed in the artifact itself, at its version. Stop when the test passes, and state the limits that matter. A quality check needs no Gauntlet.

Done when each test line has an observation behind it.

## Example: repair café funder report

The user wants the third-quarter funder report for their repair café. It needs a success-rate chart, a short note in their voice and a volunteer thank-you list. They allowed an hour and said nothing may be sent. The shared folder holds two files named `repair-log.csv`: revision r13 and the newer r14, which removed three test rows.

**Map**
- Log counts: independent. The lead reads r14.
- Chart with screen-reader text and data table: depends on the counts. Owner: Charts and Reports.
- Funder note: depends on the chart's rate. Owner: Writing Like Me, using the voice sample the user supplied.
- Thank-you list: independent. It reads the volunteer roster only.

**Shape.** One worker builds the chart in parallel while the lead writes the thank-you list. Agent Ops starts that run, records the host's ID for the worker and holds its 20-minute share. The note waits for the chart. The lead is the only writer of the report file.

The brief:

```text
Objective: Rebuild the third-quarter repair success chart, its screen-reader text and a matching data table.
Permitted evidence: repair-log.csv revision r14, dated 3 October, in the Repair Cafe shared folder, read only. Another file has the same name. Use r14 only.
Constraints: Open and apply the Charts and Reports procedure. Denominator is every repair attempt row. Numerator is the rows marked fixed. Keep the existing palette. English.
Forbidden effects: Editing the log, saving outside the scratch folder, uploading, sharing, sending, deleting.
Deliverable: One chart image, its screen-reader text and a data table with the same figures.
Version: State the log revision used in the return.
Proof: The row IDs counted for numerator and denominator, and the arithmetic.
Shared limits: This run's share is 20 of the 60 minutes the user allowed. Of the 60, 15 are spent and 10 stay reserved for the final check. A re-brief uses this same share.
Stop condition: Return when all three outputs agree with the counted rows, or at the first missing or unreadable column.
Return route: Return to the lead in this session only. Contact no one.
```

**Rejected return.** The worker returns "41 of 52 fixed, 79 percent" from r13. Its row IDs include the three test rows that r14 removed. The lead rejects the return as stale. A direct count of r14 gives 49 attempts and 38 fixed. The re-brief, with the file date made explicit, goes once to a fresh worker so the r13 figures cannot carry over. Agent Ops records the new worker's ID and charges it to the same 20-minute share. The second return reads "38 of 49, 78 percent", and its row IDs match the lead's count, so it is accepted. The thank-you list was unaffected by the rejection.

**Late change.** After the note is drafted, the user says rows 61 and 62 are one repair attempt on the same kettle, logged twice. The two rows match apart from their timestamps, so row 62 is excluded on the user's word. Row 62 is marked fixed, so the exclusion lowers both counts by one. There is no write grant, so the log stays untouched and the report's counting note records the exclusion. Four parts go stale: the chart, the screen-reader text, the data table and the note's headline sentence. The thank-you list and the note's closing paragraph contain no figures, so they stay verified. The fix is a single excluded row, so the lead reruns the Charts and Reports stage solo instead of briefing again: 37 of 48, 77 percent. Writing Like Me then revises the headline from that approved fact.

**Integrated evidence**
- The assembled report was opened at its final revision.
- Before the final save the lead reread the report file, found no change since its last read, and read it back after saving.
- The chart label reads "37 of 48 fixed".
- The screen-reader text reads "37 of 48 repair attempts fixed, 77 percent".
- The data table shows 37 and 48.
- The note says "37 of our 48 repair attempts".
- The counting note names the excluded row 62.
- All 12 roster names appear in the thank-you list.
- Nothing was uploaded or sent.
- Stated limit: print colours were not checked on paper.

The job stops there.

**Solo run.** On a seat with no authorized workers, the same job runs serially. The lead opens and applies Charts and Reports, then Writing Like Me. A stage output that cites r13 is rejected exactly like a worker return, and the same integrated evidence closes the job.
