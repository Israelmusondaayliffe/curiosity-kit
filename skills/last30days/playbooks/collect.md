# Collect evidence

Use this when the work needs live research, when a supplied research log has to be read, when a local library or selected document collection is the input, or when the question concerns job listings. The decision and window are already fixed in the entry file.

## Plan live research before the first request

1. **Scope.** Write the subject as the user names it, its aliases, what it could be confused with, the region, the audience, the channels the user named and anything excluded. Done when a result about a similarly named entity could be rejected by reading this line.

2. **Private terms.** List every term that comes from the user's own identity or private material: their name and employer, addresses, internal project names, unpublished text and figures from private files. No query may contain any of them, including paraphrases. A public subject the task names, such as a company or its official site, may be searched. If part of the question cannot be asked without a private term, do no fresh research on that part and say it must come from supplied material. Done when each planned query has been checked against the list.

3. **Dispositions.** Go through every class in [the source reference](../references/sources.md), every channel the user named and any other channel that bears on the decision. Give each one of these:
   - **unavailable here:** the host cannot reach it, or access needs credentials the user has not provided for this task
   - **out of scope:** with a one-line reason
   - **applicable, pending**
   - **attempted:** with its attempt IDs and their results

   Classes that share a reason may share a line. Done when no class is missing and none is marked attempted without an attempt record.

4. **Budget.** Estimate the subqueries and give each a purpose, such as locating the primary record, finding counterevidence, finding reposts or checking for a later correction. Estimate pages per subquery, bodies to read and retries. Then set task-wide caps on total calls, result pages, body reads and retries for the whole task. Each request counts once toward calls. It also counts toward pages when it asks for a page of search results, toward reads when it asks for a document body, whatever the result, and toward retries when it repeats an earlier attempt. Where useful, add per-query caps on pages and retries. Zero is a valid cap. Zero retries rules out repeats but never a query's first request. Paid calls and logins need the user's authorization for this task. Done when the caps are written down before any call.

5. **Order.** Go to the primary record first, then the strongest likely counterevidence and the less convenient channels, then the convenient aggregators. Done when the first planned call targets a primary record, or the plan says why none exists.

## Record each attempt

One request is one attempt. Each attempt carries:

- an ID unique within the task, containing no private term
- its purpose
- the channel
- the query or address exactly as sent
- the UTC time it was sent
- any access limitation met
- its result type, from the list below
- its effect: what the result lets the answer say and what it blocks

The same query sent again for a different purpose is a new attempt with its own purpose. A retry is a new attempt that names the one it repeats. It counts toward the calls and retries caps, and toward pages or reads when its request is a page or a body, so a page retry needs room under calls, pages and retries. No attempt may go past any cap it counts toward. Reaching the calls cap, or a stop from the user, ends every request. Reaching the pages, reads or retries cap stops only further attempts of that kind, on every query, and other attempts continue while calls remain. Reaching a per-query cap ends only that query, and its last attempt keeps its result. Mark everything not reached as pending or unexamined.

**Result types and what each blocks:**

- **Read in full:** supports claims drawn from that body.
- **Partial page or truncated body:** supports only the part read. Nothing can be said about the rest.
- **Snippet only:** a lead that supports no claim.
- **Completed, empty:** that wording found nothing on that channel at that time. It does not show the thing did not happen.
- **Denied** (login, paywall, region): that channel is unknown. Other channels are unaffected.
- **Timeout or failed retry:** unknown, never empty.
- **Cancelled before launch:** nothing was attempted.
- **Wrong entity:** about something else. Exclude it and note it so it is not reused.
- **Unexamined:** in scope but not reached before a cap.

## Read a supplied research log

1. Count each entry as its own attempt with its own result, retries included. An entry marked planned or cancelled is not an attempt.
2. Confine each result to the channel, wording and time it shows. A denial or timeout leaves that channel unknown. A partial success supports the part read. An entry with no reliable time places nothing in the window. A later supplied record is its own finding, and the failed entry stays failed.
3. Compare each summary line, such as "done" or "covered", with the entries beneath it.
4. List each channel the intended scope named and find its entries. A channel with no entry is unexamined, even when two summaries agree it was covered.
5. Report only what the entries show. Add no searches, results or counts. One observed attempt does not show current or later access, how long an outage lasted or what a different check would return.
6. When asked for a decision, give it for each version. That includes any version after a correction, and an earlier accepted baseline stays its own version beside the corrected one. If the user proposed repeating or monitoring a check, say in each version whether to start, defer or decline it. Give the reason from the cited entries and apply only thresholds the user gave. Then name one concrete next evidence check aimed at the decisive gap, and do not run it. Give an address or exact wording only when a record or the user supplied it. Otherwise, name the channel and what to look for. Carry each partial success, failed attempt and stated limit into every version. If the user said to stop, make no request, offer or question, and state the next check only as a fact about what evidence would settle the gap.

Done when every scoped channel and every verdict sentence traces to a cited entry, and no sentence states a result that no entry shows.

## Read a local library or selected documents

- Read only what the user selected for this task. Selecting one folder or library does not approve reading another, and reading does not approve disclosure.
- Search by subject, source, time and text, and say which of these a match used.
- Keep both provenance dates: when the material originated and when it was imported. The import date is a retrieval clock, not an event clock.
- For a partial import, report what came in and what did not. Missing items are unexamined, not absent.
- Records older than the window keep their provenance and serve only as labelled background.
- A failed read is attempted but unread, with its reason. An item never opened is not attempted. Keep that difference in the answer. Do not infer content from a file name or title.
- Changed or removed material becomes a new observation that points to the earlier one, which stays as it was. Never edit a saved observation.
- Carry each item's visibility as public, restricted or unknown. Anything derived from restricted or unknown material, including an indirect inference, inherits that visibility.
- The helper saves only to a destination the user names. What it accepts and how it stores things is in [the local manual](../references/local.md). Without the helper nothing is saved, so say that instead of describing a save.

## Job listings

- **Identity:** the employer name as shown, which office or legal entity, the role title, the location or remote terms and any listing reference shown. A similar title at a sister company is a wrong entity.
- **Dates:** creation date if shown, repost or refresh date, and your observation time. A "posted" date may mean either creation or repost, so say which only when the page says.
- **Disappearance:** a listing that can no longer be seen is unobserved, not closed. Closure needs the employer's statement or the listing marked closed.
- **Limits:** never estimate applicant numbers, interview stage, unlisted pay or a total of open roles beyond those read. Never apply or contact anyone.
- **Copies:** job boards and mirrors that copy a listing share its origin.

## Source diagnostics

When the user asks why coverage was thin or a channel failed, give per channel: the disposition, the attempts by ID, their result types, which cap stopped work and what each gap blocks. Keep private terms, private file names and write destinations out of the diagnosis.

## Worked outcome: is a role still open?

Illustrative records, invented to show the shape of an answer.

**Task as given (2026-12-02 10:00, Lisbon):** "Is Fenwick Analytics still hiring a senior data engineer in Lisbon? I saw a listing on 28 October. Public information only, and keep my name and current employer out of any search."

**Plan before any call:**

- Scope: Fenwick Analytics, Lisbon office; not Fenwick Analytic Systems. Role: Senior Data Engineer, Lisbon or remote in Portugal.
- Private terms: the user's name and current employer. Fenwick Analytics, the employer being asked about, is a public subject and may be searched.
- Window: Portugal left summer time on 2026-10-25, so Lisbon is on UTC+00:00 at both boundaries. The end is 2026-12-02 10:00 WET (2026-12-02T10:00Z), exclusive, and the start is 720 hours earlier at 2026-11-02 10:00 WET (2026-11-02T10:00Z).
- Dispositions, before any call:
  - applicable, pending: employer careers; general web, including any job-board copies it turns up; LinkedIn, for the company page; original journalism; specialist forums; Reddit
  - unavailable here: DripStack, whose identity is not established
  - out of scope, because they hold filings, research, code, market prices or product reviews rather than one office's listings: primary or official records, scholarly papers, GitHub, Stocktwits, Polymarket, user reviews, Trustpilot
  - out of scope, because they relay others' material and the planned channels reach it at its origin: AI summaries, newsletters, Techmeme, Digg
  - out of scope, because a listing there would be a reshared copy of the careers page: X, Bluesky, Threads, Truth Social, Hacker News, YouTube, podcasts, other long video, Instagram, TikTok, Pinterest, Xiaohongshu
- Budget: purposes are locating the listing, checking for a hiring announcement or freeze, finding reposts and mirrors, finding counterevidence on office changes and reading any lead worth opening. Task-wide caps are 6 calls, 3 result pages, 5 body reads and 2 retries. Per query, the caps are 1 result page and 1 retry.

**Attempts:**

- A1, 2026-12-02T10:03Z, locate the listing, employer careers, `https://careers.fenwick.example/jobs/senior-data-engineer-lisbon`: read in full. The title and city match, the page shows "Posted 20 November 2026", and it gives no closing date or application status. Effect: shows the listing was visible at 10:03Z. It says nothing about whether applications are open.
- A2, 2026-12-02T10:04Z, check for a hiring announcement or freeze, LinkedIn, company page `https://network.example/company/fenwick-analytics`: denied, login required. Effect: LinkedIn stays unknown. Other channels are unaffected.
- A3, 2026-12-02T10:05Z, find reposts and mirrors, general web, query `"Fenwick Analytics" "Senior Data Engineer" Lisbon`, result page 1: snippets only. One job-board snippet says "posted 30+ days ago". Effect: a lead that supports no claim.
- A4, 2026-12-02T10:06Z, read that job-board page, general web, `https://jobs.board.example/listing/48213`: timeout. Effect: that page is unknown.
- A5, 2026-12-02T10:07Z, retry of A4, same address: timeout. That query has used its one retry, so the page stays unread and other attempts continue.
- A6, 2026-12-02T10:08Z, counterevidence on office changes, general web, query `"Fenwick Analytics" Lisbon office`, result page 1: completed, empty. Effect: that wording found nothing on the general web at 10:08Z. Other wordings and channels are untouched.

Totals after A6: 6 of 6 calls, 2 of 3 result pages (A3, A6), 4 of 5 body reads (A1, A2, A4, A5) and 1 of 2 retries (A5). The call cap was reached at A6, so all work stopped. Employer careers (A1), LinkedIn (A2) and general web (A3 to A6) are attempted. Original journalism, specialist forums and Reddit stay applicable but unexamined.

**What the user receives:**

> At 2026-12-02 10:03 WET (2026-12-02T10:03Z), just after your 10:00 question, Fenwick Analytics' own careers page showed a Senior Data Engineer listing for Lisbon, marked "Posted 20 November 2026" (A1, read in full). The page gives no closing date or application status. It shows the listing was visible at that read. It does not show that the listing was visible at 10:00 or that recruitment is active.
>
> - The window runs from 2026-11-02 10:00 WET (2026-11-02T10:00Z) to 2026-12-02 10:00 WET (2026-12-02T10:00Z), end exclusive. The listing you saw on 28 October is before it. The 20 November date may be a repost of that role or a new listing; the page does not say which.
> - A job-board search snippet (A3) says "posted 30+ days ago". That page timed out twice (A4, A5), so the snippet is an unread lead, not a confirmed conflict.
> - The company's page on a professional network needed a login (A2) and was not read. A search on the Lisbon office (A6) found nothing for that wording, which says nothing about other wordings or channels. News reporting, specialist forums and Reddit were not reached before the call limit.
> - Unknown: whether applications are open, how many people applied and whether interviews are under way.
> - Your name and current employer appeared in no search.
>
> What would settle it: the listing marked open or closed, or a dated statement from the employer.

## Worked outcome: reading a supplied log

**Task as given:** "Here is last week's log for the Millbrook river cleanup research. Our scope was local social channels and the council noticeboard. Did we cover social media? The summary says 'social: done' and a teammate wrote 'covered all socials'."

**Log entries as supplied:**

- E1, 2026-11-03 14:02Z, regional forum, "Millbrook cleanup": completed, 0 results.
- E2, 14:05Z, short-video platform, same query: denied, login.
- E3, 14:06Z, short-video platform, retry of E2: denied.
- E4, 14:10Z, photo platform, "Millbrook cleanup": page 1 of 3 read, 2 posts.
- E5, microblog search: cancelled before launch.

**What the user receives:**

> No. The log has five entries: four attempts across three channels, and one search cancelled before launch.
>
> - Regional forum (E1): finished with no results for that wording. That does not show nobody discussed the cleanup.
> - Short-video platform (E2, E3): two attempts, both denied, so that channel is unknown. The denial says nothing about the other channels.
> - Photo platform (E4): page 1 of 3 read, so only those 2 posts count. Pages 2 and 3 are unexamined.
> - Microblog (E5): never ran.
> - Council noticeboard: in your scope but absent from the log, so unexamined.
>
> The summary line and your teammate's note agree, but both describe this same incomplete log. Their agreement does not make coverage complete.
