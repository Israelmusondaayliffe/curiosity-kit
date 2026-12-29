# Exploration

Use this playbook when the user wants to understand code, learn a codebase, make sense of a recorded problem, test an idea in scratch space or choose a direction. It decides what the user needs to know and the least work that shows it. Nothing here writes to the project. If the user asks for an edit, go to [implementation.md](implementation.md). If the change lands in a tree that already has work in it, go to [recovery.md](recovery.md) first.

## Answer from what was supplied

When the question is about pasted code, a diff, a log or an error, answer from that text alone. Cite the lines the answer rests on. If the answer depends on something outside the text, such as a caller or a config value, name it and say how it would change the answer. Open the repository only when the user points to it.

## Learn and teach a codebase

1. Find the entry points a real user reaches. Manifests show them quickly, for example `rg -n '"bin"|console_scripts|entry_points' package.json pyproject.toml setup.cfg` or the router file.
2. Choose one real request and follow it from entry to effect. Note the command or route, the functions it calls, the data it reads or writes and what the caller gets back. A search such as `rg -n 'def export_rows|exportRows' src` and the test that calls the function are usually faster than reading top-down.
3. Read history only where it explains a choice, with `git log --oneline -n 20 -- src/export/` or `git blame -L 40,60 src/export/csv.py`.
4. Teach in the same order: what the caller sees, the path the request takes, then the one or two places where behavior is decided. Give a file and line for each claim.

Use the project's own words. If the code says `Ledger`, say ledger. If one word means two things, such as `job` for a queued task and also for a cron entry, point that out once and keep the two meanings apart from then on. Create a new name only when the user asks for one, and define it the first time it appears.

Done when the user can open the cited files and lines and follow the traced request from entry to effect.

## Keep a lesson only with consent

A lesson goes in the reply by default. State what was learned, where it was seen and a check that would show it still holds. Write it into a project file only when three things are true: the user asks for it, the file already exists and the file does not already say the same thing. Show the exact lines before writing them.

## Reconstruct a request from recorded evidence

Screenshots, recordings, terminal transcripts, HAR files and exported logs show part of what happened. Sort what they offer into three lists:

- **Seen:** what the evidence shows, with a timestamp or line number.
- **Asked:** what the user wants to be true instead, in their own words.
- **Unseen:** what the evidence cannot show, such as server data, feature flags, the running version or other sessions.

Worked input: a recording shows an invoice table with 10 rows. At 0:42 the user clicks export, and the CSV opens with a header and 9 rows. Seen: 10 rows on screen, 9 in the file, the click at 0:42. Asked: the file matches the table. Unseen: which row is missing, what the server sent and which build was running.

Negative: "The paginator drops the last row." Nothing in the recording shows a paginator or identifies the missing row. A claim like that needs a reproduction, which [debugging.md](debugging.md) covers.

Done when every statement about the problem belongs to one list and nothing in Seen goes beyond the evidence.

## Prototype to learn, not to ship

A prototype answers one question, for example "can the parser stream a 2 GB file in under 1 GB of memory". Write the question down first. Build the prototype in a directory outside the project, such as one made with `mktemp -d`, and read project code from there without writing to it. Stop as soon as the question has an answer, whichever way it goes.

The prototype is disposable. Its result is the finding, reported with the command and the input that produced it. Prototype code enters the project only as a new edit through [implementation.md](implementation.md), with that playbook's tests. If the user wants to ship the prototype as is, list what it skipped, such as error handling, tests or real callers, and let the user decide.

Done when the question has a yes or no answer backed by a command and its output, and the project tree is unchanged.

## Decide when alternatives matter

When options differ only in taste, take the first one that fully works. Lay out alternatives only when they differ in something the user would notice or pay for. That means what callers see, data that must be migrated, a new dependency, running cost or how hard the choice is to reverse.

In a survey, give two or three options. For each, state what changes for the caller, what it costs, how it would be undone and the one fact that would settle the choice. Recommend one when the facts support it. The user makes the choice.

Worked input: store export settings in a new table or in a JSON column on `users`. The table needs a migration and a rollback. The column needs neither, but it rules out querying by setting. That is a real choice. Negative: `sorted()` versus `list.sort()` on a local list. Pick one and move on.

Done when the user has each option with its deciding fact, or the reply says in one line which option was taken and why.

## Release copy

1. Read the change and its delivery state. Merged, built, released and deployed are separate claims. If availability is unknown, write a preview and never say users have it now.
2. Say who can do what and the limit that matters. Back each metric with evidence, definition, denominator, source and window. Invent no endorsements or adoption figures.
3. Draft only the requested channels, adapted and labeled by destination.
4. Verify links, names, claims, audience access and timing.

These steps stand alone. Publishing follows [delivery.md](delivery.md), which pins the target and reads it back.

## Recorded product feedback

1. Check input type, length and any existing transcript first. Read an archive's manifest, reject absolute paths, traversal and links before extracting it into an isolated directory and never run its bundled scripts.
2. Use only a transcription or frame tool that is actually available. Receiving a file permits no upload, install or credentials. Without such a tool, use an authorized existing transcript or return a recording script.
3. Keep a private manifest of source, build, chunk offsets, events, frames and gaps.
4. One complaint gets one report: steps, expected result, observed result and timestamped evidence.
5. For several issues, give each bug, request and confusion a stable ID with its screen, timestamp and quote. Separate observed fact, inference and requested behavior. Map each item to source as direct, missing, indirect or unknown, with a reason and a confidence. Keep low-priority items, and return requirements with acceptance examples and open questions.

## Capture and sharing

1. Recording needs consent for the application, people and data captured. Remove credentials and unrelated private content.
2. Analysis follows [Recorded product feedback](#recorded-product-feedback). Usage numbers come from a permitted read-only source over a stated window. Report gaps instead of adding tracking.
3. Publishing needs the exact artifact, audience, access level and authority. A request for a write-up permits no upload. Inspect the destination before retrying an unclear publish.
