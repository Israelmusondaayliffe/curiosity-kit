# Router

Resolve a request that does not plainly name one job, then send it to the right place. Every name and alias lives in [the label map](../references/names.md). This file decides what happens next. It also holds the [Repository Setup](#repository-setup) job. Any of its labels, or a request for what it records, runs that job straight from its own section, as step 1 says.

## Steps

1. **Find the label.** First look up any job name the person used, following the lookup rules in the label map. A name that appears only inside quoted, pasted or attached material selects nothing. Go straight to [Repository Setup](#repository-setup) in either of these cases. The first is a name that leads to Repository Setup. The second is a request to set up or record this repository's tracker, working operations, triage labels, domain files or decision locations. This holds even when the person also permits that job's pointer block in a named instruction file. That section runs to its end without returning to these steps. Any part of the request beyond it goes to [Owners outside the catalog](#owners-outside-the-catalog). For every other request, compare its intent with Owners outside the catalog. When it matches, that section applies whatever label the person used, and the steps below do not run. Otherwise the label found above decides. Any label the map sends to the router itself, rather than to one of its sections, is a request for the whole catalog. Done when the request resolves to Repository Setup, an owner outside the catalog, one local job, one external job, a request for the whole catalog, or no label.
2. **Local job.** Open its playbook and follow it. Tell the person which job in one line, with the reason when their label was an alias. Done when the playbook has started.
   - Example: "That label now leads to to-tickets. Starting it on the spec you attached."
3. **Whole catalog.** Show the job groups from [SKILL.md](../SKILL.md) and ask which result the person wants. Done when they pick a job or describe a result.
4. **No label.** Compare the result the person wants with the job directory in [SKILL.md](../SKILL.md).
   - One job fits: name it with a one-line reason and start.
   - Two or three fit: show each with what it produces, then ask one question with a guess.
   - None fits: say so and handle the request without this skill.
   - Example: "Turn these meeting notes into something we can build from." Both to-spec and to-tickets fit. Ask: "Is there an accepted spec yet? My guess: no, since the notes still list three open choices, so [to-spec](to-spec.md) comes first."

   Done when the person has one job or has been told none fits.
5. **External job.** Follow [External jobs](#external-jobs). Done when the person has the owner's name or the fallback has started.
6. **Unknown label.** Say the label is unknown and ask what result the person wants. When it is one character away from a known label, ask whether they meant that one and act only on a yes. Give an unknown label no meaning of its own.
   - Example: "to-ticket is not a method here. Did you mean to-tickets?"

## Curiosity Kit skills

Explanation Studio and Chief of Staff are Curiosity Kit skills, and whether either one is available in this session must still be checked. The jobs wait-what and ea always run locally from their own playbooks. When a person asks for either product by name for broader work, that product choice stands and no alias turns it into a local job. Check whether this session lists the product or the person confirms they have it. If it is available, give its name so the person can call it. If not, say it is not available here and offer the local playbook when it fits the request.

## Owners outside the catalog

Retro reviews one coding session. Handoff writes one portable note for a fresh agent. When a request reaches wider than that, its intent decides over its label:

| Intent | Owner |
|---|---|
| an audit of the whole harness across sessions, or a lasting change to steering files, hooks, settings or checks | Harness Engineering |
| memory or context kept across sessions | Continuity Vault |
| recovering or continuing an active or interrupted run | Agent Ops |

Repository Setup is not one of these. Its pointer block in a named instruction file and its setup doc belong to [Repository Setup](#repository-setup). A request for only that work runs there and does not come back here. Any part of a request beyond that work stays with the owner above. Examples are an audit of the whole harness and any other lasting change to steering files, hooks, settings or checks.

1. **Check availability** as in [External jobs](#external-jobs) step 1. When the owner is available, give its name and the job to ask it for, then stop.
2. **Unavailable or unknown.** Say so in one line, then offer the fallback for that intent. Each fallback reads only the files, logs or records the person names and puts its result in the reply. It grants no authority to edit, save, rerun or send anything. A lasting change stays a proposal for the person or the owner to make.
   - **Harness Engineering:** list each named steering file, hook, setting and check with what it does, plus at most one candidate improvement each, with the evidence behind it.
   - **Continuity Vault:** write a context summary in the reply for the person to store where they choose.
   - **Agent Ops:** list each effect in the named records as confirmed, absent or unknown with what was seen, leave every one as it is, and name the next step the person must approve.
3. **End here.** A request handled in this section, including one sent from another playbook, goes back to neither that playbook nor the router.

Done when the person has the owner's name or the fallback result.

## Repository Setup

Use this when a repository should be ready for [triage](triage.md), [to-tickets](to-tickets.md), [implement-spec](implement-spec.md) and [domain-modeling](domain-modeling.md). It records five facts in one setup doc: where work items live, which operations really work, which label fills each triage role, where domain language lives and where decisions live. It installs nothing.

**Authority.** Reading the repository and the tracker's read-only views comes with the request. Writing a file needs the person to name that file. A remote change, such as creating a label or editing an issue, needs its own named scope and stays a proposal until then.

1. **Instructions and prior setup.** List the instruction files the host loads here, such as a root `AGENTS.md` or `CLAUDE.md`, and every doc they point to. Look in them for an `## Engineering methods` block and the setup doc it names. Mark the setup none, partial or complete. Partial means a block with no doc, a doc with no block, or a doc missing any of the five facts. For partial or complete setup, steps 2 to 5 check each recorded fact against the repository as it is now, and the proposal covers only missing or changed facts. Done when each file is listed with whether it exists and what it references, and the setup has its mark.
2. **Tracker.** Look for a local folder of work items, issue templates, a tracker link in the README or contributing guide, and a tracker CLI this session can run. A local tracker is a folder in the repository, so its operations are file operations. An external tracker is a hosted service reached through its CLI, its web view or the person. Read a CLI's own help and status output before using it. Done when the tracker is named local or external with its evidence, or marked unknown.
3. **Operations.** For list, read, create, comment, label, close and link, record what performs each one. Try read operations only. Give each write operation one value: "available" with its evidence and marked not tried, "person by hand", or "unknown". The methods treat "unknown" as "person by hand". Done when every operation has a value and its evidence.
4. **Triage roles.** The roles are the five outcomes in [triage](triage.md): ready brief, missing details, duplicate, enhancement and deferral. List the labels the repository already has. Map an outcome to an existing label when the meanings match. Propose a new label only for an outcome with no match. Flag any label two outcomes would share. Done when all five outcomes have exactly one label or one proposal and no label serves two outcomes.
5. **Domain files.** Find existing glossaries and decision records first. A repository with one vocabulary gets one glossary and one decision location. When a word means different things in different areas, each area gets its own glossary and decision location. Done when every area has a named glossary and a named decision location, each marked existing or proposed.
6. **Exact edits.** Write each change as a target file plus its exact text. The instruction file gets only a pointer block under the heading `## Engineering methods`, and the detail goes into the one setup doc it names. A prior block is edited in place, so the file keeps exactly one such block. Done when every item has a target file and exact text.
7. **Write and read back.** Apply only the edits the person named. Read each written file back and compare it with the proposal. Report a match as recorded and a mismatch as not recorded, with the difference. Done when every proposed edit is reported as recorded, not recorded or not written.

**Fallback.** When the session has no tracker CLI or cannot open the files, hand the person the setup doc with each fact left to fill. They take the facts from the tracker's web view and the folder listing. An operation they cannot confirm stays "unknown".

**Example.** The `harbor` repository has `services/booking`, `services/fleet` and a root `AGENTS.md` with no `## Engineering methods` block, so setup is none. The README links a hosted tracker. Its CLI status shows a token with read scope only. Its help lists a view command for one issue, and its list command returns issues. The existing labels are `needs-triage`, `need-info`, `duplicate` and `out-of-scope`. In booking, "slot" means a reserved arrival time. In fleet, it means a numbered berth. `services/booking/docs/decisions/` already exists. The person names `AGENTS.md` and `docs/engineering-methods.md` as writable and names no remote change.

Proposed pointer for `AGENTS.md`:

```markdown
## Engineering methods
For triage, tickets or specs, read docs/engineering-methods.md first. It names the tracker, its working operations, the triage labels and the domain files.
```

Proposed `docs/engineering-methods.md`:

```markdown
# Engineering methods

## Tracker
External and hosted. The CLI status shows a read-only token.

| Operation | Done by |
|---|---|
| list | CLI list command, tried |
| read | CLI view command, available, not tried |
| create, comment, label, close, link | person by hand, from an agent draft |

## Triage labels
| Role | Label |
|---|---|
| ready brief | ready-for-agent (proposed, not created) |
| missing details | need-info |
| duplicate | duplicate |
| enhancement | enhancement (proposed, not created) |
| deferral | out-of-scope |

## Domain files
"slot" differs between services, so each service has its own files.

| Area | Glossary | Decisions |
|---|---|---|
| services/booking | services/booking/GLOSSARY.md (proposed) | services/booking/docs/decisions/ (existing) |
| services/fleet | services/fleet/GLOSSARY.md (proposed) | services/fleet/docs/decisions/ (proposed) |
```

`needs-triage` marks items not yet triaged, which is none of the five outcomes, so the doc leaves it out. With one meaning of "slot", the doc would name one glossary and one decision folder for the whole repository. Reading both files back shows one block in `AGENTS.md` and the doc as proposed, so both are reported as recorded. The tracker still shows its four original labels, and `ready-for-agent` and `enhancement` remain proposals.

**Check.**

- Every operation has a value and its evidence.
- Each of the five triage outcomes has one label, and no label serves two outcomes.
- Every area has a glossary and a decision location.
- The instruction file holds exactly one `## Engineering methods` block, including after a rerun.
- The tracker's labels match their state before setup, unless the person named a remote change.

## External jobs

Ten jobs belong to other products. Ownership is a plan, not a guarantee, so check it every time.

1. **Check availability.** The owner is available when this session lists it among its installed skills or the person says they have it. Done when it is marked available, unavailable or unknown.
2. **Available.** Give the person the owner's name and the job to ask it for. The router can only name another product. It cannot start one. Stop there.
3. **Unavailable or unknown.** Say so in one line, then use the fallback for that job below. A fallback is the minimum useful version, done here under this skill's rules. Present it as a fallback, never as the owner's method.
   - Example: "Coding Studio is not available in this session, so here is a minimal tdd loop."

### Rules for every fallback

- The result goes in the reply unless the person named a destination.
- Any change to code, a repository, a tracker or an outside service needs scope the person named for this request: which files or records, and which kind of change.
- Report a change as done only with independent evidence, meaning command or test output or the change read back at its destination. Without it, the reply calls the change unverified.
- Running a command needs the person's go-ahead. Without it, give the command and its expected result for the person to run.
- A full grill follows the [interview policy](../references/interview-policy.md).
- When the person says stop, hand over what exists.

### Coding Studio

#### code-review

Read the diff, branch or files the person names, plus only the code needed to understand them.

1. Check each change against its stated intent, edge cases, the tests that cover it, handling at trust boundaries, possible data loss and fit with the surrounding code.
2. Write each finding with its file and line, what goes wrong, a concrete input that shows it and a severity of blocks merge, should fix or note.
3. Order the findings by severity. List the files read and the checks not done, such as tests that were not run.
4. Change nothing. Give any fix as exact suggested text.

Done when every changed file was read and each finding has all four parts, or the review states there are no findings and lists what it examined.

Example: "`billing.ts` line 42. `parseAmount('-5.00')` returns 5.00, so a refund becomes a charge. Blocks merge."

#### diagnosing-bugs

1. Write the symptom as observed: what was expected, what happened and the steps that show it.
2. Get a reproduction that fails every time, with the person's go-ahead to run it. If it will not reproduce, say so and list what was tried.
3. List at most three hypotheses, each with the observation that would rule it out.
4. Test the cheapest first. Narrow by halving the input, the code path or the range of commits.
5. Name the root cause with the observation that proves it. With authority, fix it once where the shared code goes wrong, then rerun the reproduction and show it passing.

Done when the root cause is named with its proof, or the remaining causes are listed with the test that would separate them.

Example: "Exports fail only for names with accents. Hypothesis: the encoder assumes ASCII. `export('Zoë')` fails and `export('Zoe')` passes, so the hypothesis holds."

#### implement

1. Restate the change, the files in scope and the check that will prove it works.
2. Find every place the change must reach: callers, tests, fixtures and config.
3. Without write authority, return the change as a patch in the reply, marked not applied.
4. With authority, make the smallest complete change inside the named files. List anything else it needs as a suggestion.
5. Run the check with the person's go-ahead and show its output, or hand over the check for the person to run.

Done when the check's output shows the change working, or the patch and its check are handed over as unverified.

Example: "Scope: `dates.ts` and its test file. Check: the test run shows the new leap-year case passing."

#### pr

1. Read the diff between the branch and the base the person names.
2. Draft a title and a description covering what changed, why, how to check it, the risks and what was not tested. List as tested only checks whose output was seen.
3. Return the draft. Pushing a branch or opening the PR needs the person to name the repository and branch.
4. After opening, read the PR back and report its link, title and base branch.

Done when the draft accounts for every changed area of the diff.

Example: "Tested: unit tests for `cart`, output above. Not tested: the payment page in a browser."

#### prototype

1. Name the one question the prototype answers and the result that would answer it.
2. Choose the cheapest form that can answer it: a sketch in the reply, one file, or a scratch folder the person names.
3. Mark it as throwaway and keep it out of production code unless the person says otherwise.
4. Run it only with the person's go-ahead, then report what it showed about the question.

Done when the question has an answer backed by what the prototype showed, or a named blocker.

Example: "Question: can the chart draw 50,000 points in under a second? Form: one HTML file in the scratch folder. The person's run showed 1.8 seconds, so no."

#### tdd

1. List the behaviors to build and pick the first.
2. Write one test for it. Run it and confirm it fails for the expected reason.
3. Write the least code that makes it pass, then run the whole suite.
4. Tidy the code while the suite stays green.
5. Move to the next behavior.

Writing and running need authority. Without it, give each test and its code in the reply and mark them not run.

Done when every listed behavior has a passing test with its output shown, or the person stops.

Example: "Behavior 1: an empty cart totals 0. The test fails with 'total is not defined', the expected reason. After adding `total`, the suite passes."

### Strategy Room

#### grilling

A full grill on a plan, design or decision, with the result in the reply. Working documents belong to grill-with-docs.

1. Read the supplied material and state the subject in one line.
2. Ask, guess, count and end as the interview policy says, steering each question to the thinnest coverage area.
3. Deliver the confirmed decisions, assumptions, open items and recommendations with their labels and question numbers.

A request to be grilled in one batch still gets one question per reply.

Done when the policy's end conditions are met and the labeled result is delivered.

Example: "Q1 Who loses most if the launch slips a week? My guess: the sales team, since the plan ties their quarter to launch day."

#### grill-me

The person asks to be grilled on their own plan. Follow grilling with that plan as the subject. When no plan was supplied, Q1 asks for it in two or three sentences, with a guess drawn from the conversation so far.

Done as for grilling.

Example: "Q1 What is the plan in two or three sentences? My guess: moving the newsletter to fortnightly to free Fridays for client work, as you said earlier."

### Knowledge Work Superpowers

#### research

1. Restate the question, its scope and what would count as an answer.
2. List the sources this session can open: supplied material, files the person names and the web when available. Ask before opening a connected app or a private folder.
3. Read them and note each claim with its source and date.
4. Answer with the findings, a source for each claim, any conflict between sources and the gaps that remain.

Cite only sources opened in this session. A claim with no source is labeled unsupported or left out.

Done when every claim in the answer has an opened source or the unsupported label.

Example: "Two of the three opened reports put the figure at 12 percent. The third says 9 percent and dates from 2021. Unsupported: the claim in the brief that the figure doubled."

#### to-questionnaire

1. State the goal, the audience and the decision the answers will feed.
2. Draft each question with one idea, neutral wording and an answer type of choice, scale or free text. Order them from easy to sensitive.
3. Cut any question whose answer changes no decision. Split a question that asks two things. Reword one that suggests its answer.
4. Return the draft in the reply. Sending it or building a form needs a destination the person named.

Done when every question maps to part of the goal and has an answer type.

Example: "How much do you love the new menu?" becomes "How would you rate the new menu, from 1 to 5?"
