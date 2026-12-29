# Follow-ups, rewrites, updates and exports

Use this when the user builds on an earlier answer, asks for a rewrite or a handoff, works with a saved topic, or wants a file or a public version.

## Follow-up questions

- Carry the parent answer's subject, window, scope, exclusions and the visibility of each item.
- A follow-up that narrows within the parent's evidence is answered from that evidence, with no new requests.
- A follow-up that widens the work, with a new channel, period or entity, is new scope. Restate the window, set new caps and label which parts are new.
- If any parent evidence was restricted or of unknown visibility, the follow-up is treated the same way, even when its wording sounds general.

## After the user says stop

Make no more requests. If routes to more evidence remain, list them as facts about evidence, not as questions or offers. Write "The raw survey sheet would confirm the tally", not "Shall I contact the coordinator?". Never imply that anything will be sent.

## Requested rewrites

- Use only claims already cleared, and add none.
- Keep uncertainty in headlines and summaries. Write "Survey tally corrected", not "Interest falls".
- Unknowns stay unknown.
- When dates matter, give each instant's exact UTC next to its local time, with the arithmetic. A date-only value stays a date.
- Do not rank candidates that were not measured the same way.
- A rewrite for a wider audience follows the public version rules below.

## Prompt handoffs

When the user asks to hand the work to another owner, write the prompt and include:

- the decision
- the window in local time and UTC, with the arithmetic
- each cleared claim with its record label and how it was obtained
- the unknowns and gaps, with what each blocks
- the user's exclusions
- if the owner is one the user authorized to know about it, a plain statement that private material exists and is not included, with no hint of its content or of anything inferred from it; for any other owner, no mention at all
- only the permissions the user granted for this handoff

Deliver the prompt in the conversation and stop. That is a handoff, not sending or publishing, and the prompt is not run.

## Saved topics

A saved topic holds a subject, a scope, exclusions, a window kind and visibility. It is configuration and never runs by itself.

- **Window kind:** rolling (a stated length ending at each update's as-of instant) or fixed (stated dates that never move). In a fixed window, records retrieved after its end are late additions, not new events.
- **One-off update:** run when the user asks, using the topic's scope and a new as-of instant.
- **Daily or weekly summary:** produced each time the user asks for one. A saved topic, the helper and any offline watch never schedule anything. If the user explicitly authorizes a repeat for this topic and the host offers a supported scheduler, set it up there. Call it scheduled only after reading the job back from that scheduler. Otherwise, say the summary runs only when asked.
- **Edits:** change only what the user names, and note the old value, the new value and when. Any scope edit starts a new baseline.
- **Pause and resume:** a paused topic produces nothing. Resuming does not fill the gap unless the user asks for a catch-up over a stated window.
- **Archive and restore:** an archived topic stays intact. Restoring it returns the topic and its last snapshot unchanged.

The helper's commands for these are in [the local manual](../references/local.md). Without the helper, the topic exists only in the conversation, so say that instead of describing a save.

## Run an update

1. **Refuse stale input.** If the update's as-of instant is not later than the last snapshot's, or its material was retrieved before that snapshot, refuse it and keep the snapshot.
2. **Set the window** from the topic's kind and confirm it matches what the user authorized.
3. **Label every difference** with one of:
   - **window move:** records entered or left only because the window moved
   - **scope change:** the topic was edited, so start a new baseline and report no delta
   - **sampled change:** the same channels with the same access produced new or changed records
   - **coverage change:** access or channels differ, such as newly read, newly denied or timed out
4. **Check comparability.** A channel is comparable only when its access matches the previous run. A timeout leaves the channel unknown, and its earlier content is shown as prior, not current.
5. **Keep the snapshot.** The previous snapshot stays current until an update is complete and comparable. When coverage changed or has a gap, keep the previous snapshot as the baseline and show the new material beside it, with its label. After a comparable update, the old snapshot remains as history.

Done when every difference carries exactly one label.

## Exports and public versions

- **When:** only when the user asks. The formats are a readable Markdown, JSON or HTML report, a searchable HTML library or a local Atom feed. Their limits and how to produce them are in [the local manual](../references/local.md).
- **Where:** a destination the user names. There is no default location and nothing is overwritten. If the destination exists, stop and ask.
- **Public projection:** a claim enters a public version only when every observation it depends on, directly or through a derivation, is public. Otherwise it leaves entirely: text, heading, link, metadata, caveat, footnote and count. When a dependency is unclear, leave the claim out.
- **No traces:** diagnostics, file names and identifiers carry no private terms, paths or rejected text. Nothing private appears in the public version or around it, and neither does anything inferred from private material. This covers prefaces, cover notes, summaries and any account of what was left out. If the user asks what was withheld, give only a neutral category and reason, outside the public copy. Deliver the public copy with no added narration.
- **Check the saved file:** open the written output and confirm each withheld claim is absent, including from metadata and headings, before saying the export is done. A success message or file size is not confirmation.
- **Without the helper:** give the text in the conversation and do not claim a file exists.

## Worked outcome: a weekly update with a private source

Illustrative records, continuing the tool library example in [the compare playbook](compare.md).

**Task as given (2026-11-17 18:00, London):** "Update the Saturday hours topic for this week. I've pasted the rota excerpt from the committee chat; it's for the committee only. Then give me a version for the public forum."

**State before:** a rolling 30-day topic with its last snapshot as of 2026-11-10 18:00 GMT. The newsletter and forum records are public. The new rota excerpt, dated 2026-11-13 19:40 GMT, is restricted: "Four of us can cover 13:00 to 16:00 on alternate Saturdays."

**Checks:** 18:00 GMT is 18:00Z. Minus 720 hours gives 2026-10-18T18:00Z, which London read as 19:00 BST. The newsletter (2026-10-14T07:00Z) and the forum post (2026-10-15T20:10Z) are now before the start. The correction (2026-10-29T12:00Z) and the rota excerpt (2026-11-13T19:40Z) are inside.

**What the user receives, for the committee:**

> **Window:** 30 elapsed days, 2026-10-18 19:00 BST (2026-10-18T18:00Z) to 2026-11-17 18:00 GMT (2026-11-17T18:00Z), end exclusive.
>
> **Since the 10 November snapshot** (still the baseline, because coverage changed):
> - Window move: the newsletter (14 October) and the forum post repeating it (15 October) now fall before the window. Nothing about them changed.
> - Unchanged: the 29 October correction is still the current survey count, with 13 of 34 respondents for 16:00, 15 for current hours and 6 with no preference.
> - Coverage change: your rota excerpt (13 November) says four volunteers can cover 13:00 to 16:00 on alternate Saturdays. Last week the rota was unread, so staffing has gone from unknown to partly known. This is new access, not a change in volunteers' willingness.
>
> **What to do:** Do not extend every Saturday yet. The excerpt offers cover on alternate Saturdays and says nothing about the others. A dated trial on the covered Saturdays would give evidence of use. This advice depends on the rota and is restricted.

**What the user receives, for the public forum:**

> Saturday hours survey, as of 17 November 2026 18:00 GMT (18:00Z): on 29 October at 12:00 GMT (12:00Z), the survey coordinator corrected the tally. Of 34 respondents to the active-members survey (3 to 10 October), 13 favour opening until 16:00, 15 prefer the current hours and 6 have no preference. Background from before the last 30 days: the 14 October newsletter, sent to 260 active members, reported 21 of 34 for extending. The coordinator says the 21 was a counting error.

The public version leaves out the staffing claim, the advice derived from it and any sign that a rota exists.

**Contrasting outcomes:**

- If the committee had added Sunday hours to the topic, that is a scope change. Start a new baseline and report nothing as "new since last week".
- An update built from notes exported on 9 November is refused. Those notes predate the 10 November snapshot, which stays current.
