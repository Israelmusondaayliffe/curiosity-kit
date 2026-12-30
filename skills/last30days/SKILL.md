---
name: last30days
description: Find what changed about a subject in a recent window, how reliable that conclusion is and what to do next, using pasted notes, a selected local collection or live research. Also handles follow-ups, rewrites, saved-topic updates and private-safe reports.
---

# Last30Days

When the user faces a decision, say what changed, how far the evidence supports it, and what to do.

## Steps

1. **Name any decision.** State any choice the user faces in one line, with who makes it and any deadline the user gave. Carry over the user's subject name, aliases, region, audience, named sources and exclusions unchanged, and add nothing the user did not give or plainly imply.

2. **Decide whether dates matter.** Some questions do not turn on timing, such as what a document says, a rewrite or a definition. Answer those directly from the material, with no window and no research plan, even when no zone or time is known.

3. **Fix the window.** Run the checks under [Window checks](#window-checks). Give the start, the exclusive end and any cutoff in local time with offset and in UTC, and place each instant the answer relies on inside, outside or straddling a boundary. In the delivered answer, give each decisive instant in local time with offset and in UTC too, with its record cited beside it. A date-only value stays a date, with no time or zone added, and gets its widest UTC span only when a bound depends on it. If the zone is unknown, give the reading the record states and say the other is unknown.

4. **Classify the input.**
   - **Supplied:** pasted text, a log, an export, or files the user selected. Make no requests. Quote each finding in its record's exact words, with date and scope. A date fills a clock only when the record states that role. A private note dated 2 May naming a price change dates the note, not a public disclosure or effective date. A link inside a record was referenced, not visited. Describe no search, channel, retrieval or result count the records do not show.
   - **Fresh:** live research. First confirm the host can reach anything at all. If it cannot, say so and work from supplied material. A public subject the task names, such as a company or its official site, may be searched. A link found only in supplied material grants no visit by itself. Before the first request, give each source class a disposition and estimate subqueries, pages, body reads and retries. Then set task-wide caps on total calls, result pages, body reads and retries. Where useful, add per-query caps on pages and retries. Zero is allowed. Zero retries rules out repeats but never a first request. No request may go past any cap it counts toward. Reaching the calls cap ends every request. Reaching the pages, reads or retries cap stops only requests of that kind, across all queries. Reaching a per-query cap ends only that query.
   - **Mixed:** both, with every finding labelled supplied or fresh.

5. **Test the evidence.** Name each material claim's record and scope and, outside Supplied, the clock that placed it in the window (see [The five clocks](#the-five-clocks)) or mark it unknown. Count copies of one origin once. Keep the strongest contrary record, any date conflict and every gap with what it blocks. A claim without a record stays out.

6. **Answer.** Give a simple question two to four plain sentences citing the record behind each claim, and a decision only the parts it needs from: window, what changed, how reliable, what to do, open gap. Every version of a decision answer gives one concrete next action that fits the stakes, stays within what the user can do and has authorized, and rests on the stated evidence; apply only a threshold the user supplied, and give the action even without one. Name each open gap exactly, unread parts of material in scope first, as a gap in the review, not missing content, with the claim and advice resting on it; do not ask the user to fetch it. Name only evidence that can decide that claim on its own clock: the date a rule took effect comes from the issuing authority's own record, not later behaviour. Describe possible results only when the user asks for a gap check (see [When evidence is thin](playbooks/compare.md#when-evidence-is-thin)).

## Window checks

**As-of instant.** Use the moment the user asks, or the instant they state. Keep the precision they gave: a date stays a date and a minute stays a minute. Never assign a zone. The zone of the user or of a reporter is not the subject's location. If the zone is unknown and an instant decides the answer, ask, or give UTC only and say the local reading is unknown. An unknown zone does not block a date-only or undated request. Where a UTC bound matters, give the widest span the date allows, which runs from 10:00Z the day before to 12:00Z the day after, and say why.

**Ambiguous or nonexistent local times.** Around a clock change some local times happen twice and some never happen. Do not pick one. Ask for the offset or the intended moment, and compute nothing from that input until it is resolved.

**Elapsed window.** This is the default for "recent" or "last 30 days". The end is the as-of instant, exclusive. The start is 720 hours earlier, counted in UTC. Convert each boundary to local time with the offset in force at that boundary.

**Calendar window.** Use this when the user names whole dates. The start is the local midnight that begins the first date. The end is the local midnight that begins the day after the last date, and it is exclusive. Convert each boundary to UTC with its own offset. Keep this whole period. If it ends after the as-of instant, that instant is a separate cutoff, and the time after it is unobserved, not empty. A date or month that has elapsed is observed only as far as the records read reach.

**Placing an instant.** Convert it to UTC. It is inside when it is at or after the start and before the end. A date-only record is placed by date in a calendar window. In an elapsed window, a date-only record whose date contains a boundary straddles it, so say so rather than guessing.

**Future dates.** Anything whose event, first publication, substantive change or renewed attention is dated after the as-of instant is an announcement, a plan or a dating error. It is never an observed event, and it does not show the present state either way. A retrieval made after the as-of instant, including a live read during the task, is an observation at its own retrieval time. It shows what that copy said then. It does not make the event new, and it does not show what held at the as-of instant.

**Worked check: as-of 2026-11-12 09:00 in America/Chicago.**

- As-of: Chicago left daylight time on 2026-11-01, so the offset is UTC-06:00. 09:00 plus 6 hours gives 2026-11-12T15:00Z.
- Elapsed 30 days: 2026-11-12T15:00Z minus 720 hours gives 2026-10-13T15:00Z. On 13 October Chicago was on UTC-05:00, so the start reads 10:00 CDT. The window runs from 2026-10-13 10:00 CDT (2026-10-13T15:00Z) to 2026-11-12 09:00 CST (2026-11-12T15:00Z), end exclusive.
- Calendar dates 14 October to 12 November (30 dates): the start, 2026-10-14 00:00 CDT, is 2026-10-14T05:00Z. The end, 2026-11-13 00:00 CST, is 2026-11-13T06:00Z, exclusive, so the period spans 721 hours. The as-of instant falls on 12 November, so the cutoff is 09:00 CST (15:00Z), and the period's last 15 hours are unobserved. October's dates have elapsed, but each is observed only as far as the records read reach.
- Instant: a notice stamped 2026-10-13 09:30 CDT is 2026-10-13T14:30Z. That is 30 minutes before the elapsed start, so it is outside. It is also outside the calendar window, whose first date is 14 October.
- Refuse: local 2026-11-01 01:30 happens at 06:30Z and again at 07:30Z, so ask which. Local 2026-03-08 02:30 never happens there, so ask what the user meant.

## The five clocks

For fresh or mixed work, or a request explicitly about chronology or clock categories, read [five clocks](references/clocks.md). Supplied-only short work uses the given words, role and window alone. A repost inside the window stays renewed attention, not a new event.

## Rules for every answer

- What the records lack is unknown, not false. A completed empty search shows only that its wording found nothing on that channel at that time. A denied page or a timeout leaves that channel unknown. None of these reaches any other channel or wording.
- Respondents, readers and posters are not the wider population. Give the denominators you have and leave groups you did not hear from unknown.
- A plan or an announced date is not an outcome.
- Label how each piece was obtained: read, referenced only, calculated by hand, produced by the helper, attempted but unread (with the reason) or not attempted. Keep the label in short answers too. Never report a search, read, save, export or schedule that did not happen.
- Keep the user's identity, personal details, private file content and unpublished supplied text out of every query. Never send, share, publish or install anything. A saved topic or an offline watch is configuration, not a schedule. Schedule only when the user explicitly authorizes it and the host offers a supported scheduler. Call it scheduled only after reading the job back from that scheduler.
- After the user says stop, make no more requests. State any remaining route to evidence as a fact, with no offer and no question.

## Where things live

- [playbooks/collect.md](playbooks/collect.md): planning live research, budgets and attempt records, reading supplied logs, local libraries and document collections, job listings and source diagnostics.
- [playbooks/compare.md](playbooks/compare.md): challenging evidence, origins, numbers, media and quotations, corrections, comparisons, saved themes, recommendations, and a worked example with a counterexample.
- [playbooks/follow-up.md](playbooks/follow-up.md): follow-up questions, stopping, rewrites, prompt handoffs, saved topics and updates, and public-safe exports.
- [references/sources.md](references/sources.md): the source classes for live research, with tactics and access boundaries.
- [references/local.md](references/local.md): the helper's commands, inputs, outputs and format-specific limits.
- [scripts/last30days.py](scripts/last30days.py): the offline helper for clocks, attempt ledgers, deduplication, saved research and topics, deltas and exports. Read local.md before running it. Without it, use the manual checks in this file. Factual answers still work, but nothing is saved and no file is produced.

For saved research library, use [local records](playbooks/local-records.md).
