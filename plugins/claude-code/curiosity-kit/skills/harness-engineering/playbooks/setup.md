# First setup

Use this guide when someone wants a working AI setup built around their real work, starting from little or nothing. It ends with a proposal the person can accept or reject item by item. Writing and checking happen afterwards, through the routes in Hand over.

## Optional routing

Use this section alone when the person asks to route Curiosity Kit work through Chief of Staff. Skip the setup interview for this request. For other jobs skip this section. Chief needs no rule, so manual use always remains through `$chief-of-staff` in Codex or `/curiosity-kit:chief-of-staff` in Claude Code, in the form the local namespace shows.

```text
Optional Curiosity Kit routing. Answer simple questions directly, without Chief. A mention, quote or denial selects nothing. For a direct request to use one available skill, open its SKILL.md and follow it. For substantial mixed, open-ended or recurring work, open the installed Curiosity Kit Chief of Staff SKILL.md, then each relevant specialist's SKILL.md and needed procedures, and apply them to the real work. Naming a skill is not applying it. For every route, only the user's own host command unlocks a user-only skill. Never open one by path to get around that limit. This rule grants no permission.
```

Codex reads a project AGENTS.md and Claude Code reads a project CLAUDE.md. Never presume which file wins when both exist. Setup needs only the one client in use. Within the authorized scope only, read the instructions in effect, including anything that shadows the chosen home, and check for duplicates or conflicting owners. If an equivalent rule applies, say so and stop, adding no duplicate or global default. Show any conflict and let the person choose. Confirm the backup or proof of absence against the original before writing. Show the exact text, the one scope and its undo, then write only after approval. A refusal ends setup with zero file changes. Follow Writes in [../SKILL.md](../SKILL.md). In a fresh session inside that scope, confirm through actual reads that the rule persists, that Chief and then a real specialist open, that a named skill opens its own entry, that a simple question bypasses both, and that this rule stays out of a separate session outside the chosen scope. On undo, confirm in a fresh session that the rule no longer loads.

## Pick the starting point

Take the first case that fits.

- **The person explicitly asks for a grill or an interview.** Run it with [grill.md](grill.md). Their request comes first, even when they also gave an exact task, an accepted plan, or a setup that already does the job. Its close is a working draft. Use it as the proposal below and fill any part it lacks.
- **The person gave an exact task or has already accepted a plan.** Skip the interview and go to Place each piece with what they gave.
- **The current setup already does the job.** Take the no-change path. Say what works, what you looked at, and whether that is documented or observed. Then stop. Offer a first deliverable as a test only if they want one.
- **Anything else.** Run a grill with [grill.md](grill.md) and use its close the same way.

## Gather what is known

Start from what the conversation already holds: apps, accounts, devices, projects, current instructions and tools tried before. Leave out any question that is already answered and hand the real gaps to the interview. A partial record of earlier answers is not the whole set, and a question you cannot see was not necessarily skipped. A tool, space or permission someone mentions is not one they adopted until they say so. Open a file or setting only when the person points you to it.

Done when each of these is known, or marked unknown with the reason:

- the app the person is using now, and the app or surface the setup is for
- who owns the account, the device and each project
- what the person allows to change, and who has the final say

## Map the work

Write one row for each real job the person does. Rows describe jobs, not app features.

| Job | Information it needs | What gets produced or done | How a mistake gets noticed |
|---|---|---|---|

A job with an empty last column is usually the first thing to fix. A short check the person reads often fixes it without any new tool.

Done when every job the person named has all three cells filled or marked unknown.

## Place each piece

Give each fact or behaviour one home:

- **Personal level:** true in all of the person's work, such as tone, language or spelling.
- **Project level:** true for one body of work.
- **The message itself:** a one-off fact.

Facts that change on their own, such as a list the person keeps updating, go in one attached file or note rather than in the wording, so an update is a one-place change.

Draw a project boundary wherever mixing would cause harm, such as two clients, work and private life, or shared and solo work.

Find what the target client documents in [../references/hosts.md](../references/hosts.md) for coding and local clients, or in [../references/apps.md](../references/apps.md) for account apps. For a client neither covers, use its own settings screens and the maker's own help pages. A date in a reference is when that file was reviewed, not a check of this person's account. Cite it as the reference's finding, never as a review you made. Word each placement as a condition to check in the client, such as "if the project settings show an instruction field, paste it there". Name a path or menu only when one of those sources shows it. What you learn stays documented until a fresh session shows it working, and a setting eligible to load has not yet been seen loading.

When one setting follows the account to several surfaces, such as desktop and phone, decide it once and plan a check on each surface the person uses.

## Keep it small

- Keep whatever already works and list it as kept.
- Leave out tools the person rejected, and say so in one line.
- Add a tool, connector or automation only where wording alone cannot meet a job's row, and prefer changes that grant no new access. Tools, hooks and enforcement go through [controls.md](controls.md). Spending, sending anything outside, scheduling, credentials and memory deletion each need their own named approval.
- Nobody needs a standard set of files. Some people need one sentence in one field.

## Write the proposal

Keep the person's own facts and choices, in their words, apart from what you propose. For each proposed change, give:

- **Where:** the client, surface, owner, project, and exact field or file, labelled documented or observed.
- **Wording:** the exact text, ready to paste and marked proposed. A choice made for a gap the person never answered is also marked provisional, with its reason.
- **Why:** the job row it serves.
- **When it applies:** what makes it take effect.
- **Proof:** a fresh session inside the scope shows the behaviour and one outside it does not. Give each direction its own invented sample with a different made-up marker, so one result cannot pass for the other. The person's ordinary work outside the scope should stay as it was. Say what counts as failure.
- **Undo:** how the current state gets saved first, or its absence shown, and how to put it back. Every change has one, including access granted and files or other context added.

Then add the first deliverable, one small real piece of the person's work that shows the setup doing its job, and maintenance: when to look again and who looks. Good triggers are a new project, a new client or the same correction made twice.

Done when the person can approve or reject each change on its own.

## Hand over

After approval, send each approved change to its route. A one-line edit to an existing file goes to [change.md](change.md). A new file, a section, or an app settings field goes to [operations.md](operations.md). Then confirm the result in a fresh session with [verify.md](verify.md).

One approval can cover several stages when each stage is named. If a route refuses or a safety check fails, hold that change as it is and keep going with the unrelated parts. Leave the refused result unreached rather than getting there by another route.

## Corrections and early stops

When the person corrects an answer or supplies a fact, update only the rows and proposal items that depend on it, and show what changed. Their words replace any guess or provisional choice they touch. When they stop the interview early, the grill's close already holds a working draft with labelled provisional choices for the gaps. Keep each label until the person adopts, changes or rejects that item. Carry on from where things stand, without starting the interview over. When they stop the whole job, drop the draft and end.

## Out of scope

Before handing over, check for parts that belong to another skill and name each in one line:

- a prompt written for another model goes to Model Prompt Lab
- a full list of what is installed goes to Shelf Check, only when the person asks for one
- changes to stored memory go to Continuity Vault
- running a job goes to Agent Ops
- an independent challenge to the result goes to Gauntlet
- coordinating several skills goes to Chief of Staff in Curiosity Kit, when this session shows it is available

When that skill is not available, give plain guidance instead.

## Worked example

Dara runs a home bakery and takes cake orders by text and email. She uses one chat app on her laptop and her phone, signed in to her own account. She wants help turning order messages into quotes and a bake-day list.

Her answers give two jobs, quotes and bake lists. Each needs her price list, her allergy rule and her short, warm style. She reads every quote before sending it, and wrong prices have slipped through before. She turned down an email connector because she wants nothing sent on her behalf. She already keeps order chats in a project she named Orders and says its instruction field is empty.

The proposal changes no access and leaves her existing personal instruction for short replies as it is. It puts the allergy rule and the price list in Orders, apart from her family recipe chats. Placement reads: if Orders shows an instruction field and a way to attach files, paste the wording below and attach the price list. She checks both on screen first.

Proposed wording for the Orders project instruction:

> When I paste an order, draft a quote using only the prices in the attached price list. Show each item with its price, then the total. For any item missing from the list, write "price needed". If the order does not mention allergies, ask about nuts. Draft only. I send everything myself.

Proof uses fresh chats on the laptop and then the phone. Inside Orders she pastes an invented order with one made-up item missing from the list. The quote should show "price needed" for it and a correct total. In an ordinary chat outside Orders she pastes a second invented order with a different made-up item. The reply should stay short but use neither the price list nor the allergy rule. An invented price inside, or her prices or rule showing outside, counts as failure. Undo is clearing the instruction field, which she says is empty today, and removing the attached price list. Her first deliverable is the quote for Saturday's order. Proposed maintenance is to look again when prices change or she fixes the same mistake twice.

## When it looks done but is not

**False positive:** the saved text shows in the settings. That proves it was saved. It does not prove that a fresh session reads it or any attached file.

**Remedy:** call a change verified only after its proof passes in both directions on each surface the person uses. Until then it stays observed as saved. If the proof fails, treat it as a loading problem and use [locate.md](locate.md). Leave the wording unchanged while you do.

## For developers

The same map, placement, proof and undo apply. Instructions can live in user-wide or project instruction files. Tools and hooks go through [controls.md](controls.md). Find which homes your coding client documents in [../references/hosts.md](../references/hosts.md) and check each in the client before naming a path.
