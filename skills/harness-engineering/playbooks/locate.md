# Locate the rule that is actually in effect

Use this when a setup does something other than what its owner expects, and you need to know which setting or instruction is responsible. Locating only reads and reasons. It ends in one of two decisions. Either it names the layer at fault and proposes a correction, or it finds that no setup change is needed.

## Labels

Keep two questions apart: what state a layer is in, and how you know it.

The state of a layer:

- **Eligible**: the conditions for the layer hold in this case. Examples are the right account, machine, folder and trust state.
- **Loaded**: the client read the layer in this session.
- **In effect**: the layer changed what the session did.

How you know it:

- **Documented**: a first-party source for this client says so.
- **Observed**: seen in the client's own interface or in a real session.
- **Verified**: a fresh session on the target surface shows the intended behavior, and the inverse check holds. Only the effect of a change can be verified.
- **Unknown**: no evidence yet.

Pair them, as in "eligible: documented, loaded: unknown". Eligible is not loaded, and loaded is not in effect. Give each the strongest evidence you actually have. When the owner tells you what they saw, record it in their words as their report, not as your observation. A correction that has not been made yet is **proposed**, and it says nothing about any layer's state.

## 1. Pin the case

Settle these:

- **Symptom**: what happened and what was expected, in the owner's words. Keep the facts they supply as they supplied them.
- **Running client and target surface**: the running client is where this conversation is happening. The target surface is where the behavior happened. They are often different.
- **Access**: whether you can see the target session yourself or only have the owner's report of it. From a chat app you cannot see a coding client's session, so what you learn about it is their report. Access decides which evidence you can collect. It says nothing about whether a layer is eligible, loaded or in effect.
- **Owner**: the account, machine and project the target session used.
- **Trigger**: what started that session. Examples are opening a folder, starting a chat inside a project, or a scheduled run.

Done when each line is settled or marked unknown. If the target surface is unknown, ask that one question first.

## 2. List the layers this client can read

Look up the client in the dated reference. Then confirm in the client's own settings screens or first-party help. Never infer a location from another client or from memory.

- **Codex, in a local terminal, Desktop or remote**: settle which machine runs the session and which folder it opened. Whether Desktop and the terminal share one personal layer is a question for [hosts](../references/hosts.md), not something to guess.
- **Claude Code, local, Desktop or remote**: settle the same two things. Also check whether this folder has been accepted as trusted on that machine.
- **Antigravity App, IDE, CLI or remote**: there are four ways in. Settle which one started the session before you compare layers.
- **ChatGPT**: account preferences, a project's own instructions, and any workspace admin layer are separate places. See [apps](../references/apps.md).
- **Claude Chat and Cowork**: personal preferences, project instructions and organization settings are separate places. Use apps to see which Cowork layers come from the account and which come from the computer it works on.
- **Dot and Duet**: use apps. Where it says nothing, treat the client as unfamiliar.
- **Any remote session**: the files and trust decisions on the remote machine are what count, not the ones on your laptop.

Done when each candidate layer is labelled documented, with its source and date, or unknown.

## 3. Check eligibility, then loading

For each documented layer, ask whether it is eligible in this case. A correct layer usually fails at this point for one of three reasons:

- **Trust**: some clients hold back a project's settings, hooks or tools until the folder is trusted on that machine. Being allowed to edit a file is not the same as the client trusting what that file runs. How tools, hooks and enforced settings work is in [controls.md](controls.md).
- **Wrong place**: the layer belongs to another folder, branch, machine, workspace or signed-in account.
- **Higher authority**: an organization or admin layer turns it off or replaces it.

Then look for loading. Use what the client shows about the instructions and settings it read, through its own interface or first-party help. If the client shows nothing, loading stays unknown. A model saying it can see a rule is a weak observation. It does not prove the rule was loaded.

Read only what the case needs. Read a matching line in its context before counting it. A line inside a quotation, an example or a negation, such as "never use bullet points", says something different from its bare words. Quote harmless lines, and describe everything else by name and purpose. Raw settings, credentials and private paths stay out of reports and out of any agent's input. The local helper's read-only audit can show structure with redaction, as [audit.md](audit.md) explains. Running it takes the owner's grant for that audit on that folder. Reading by hand works too, but then you do the redaction yourself.

Done when each candidate layer has an evidence label for eligible and for loaded.

## 4. Name the kind of conflict

- **Override**: settings usually resolve to one winner by order of precedence. Confirm that order for this client in the reference.
- **Missing override**: the layer that should win is absent, empty or not eligible here, so a lower layer decides. Confirm the winning layer exists and is eligible before blaming the one below it.
- **Stacking**: guidance from several layers can add together. Two lines that each read fine on their own can contradict each other. Results then flip between runs, because neither line clearly wins.
- **Masking across clients**: either one file or account setting is read by more than one client, or a personal layer on one machine hides what a project layer says. A fix for one surface then changes the others. Resolve the shared setting once, and plan a check for each surface that reads it.
- **Wrong copy**: an earlier edit landed somewhere the target never reads. A common case is editing the laptop copy when the session ran remotely.
- **No setup cause**: every relevant layer is eligible, loaded and consistent, and the behavior still varies. That points to the request itself or to ordinary variation. Say so and propose nothing.

## 5. Propose the smallest correction

Put the correction where the intent belongs.

- A personal preference goes in a personal layer. A project layer would carry it to teammates and to every other client that reads the project.
- A rule the project needs goes in the project layer. A personal layer would leave everyone else without it.

State one change at one scope. Make it conditional on the trigger, so behavior the owner did not question stays the same, even inside the same folder. Give the client, the layer, the harmless wording before and after, and the reason. Mark it proposed.

An edit to one existing line goes through [change.md](change.md). A missing file, a new section, or a field in the client's interface goes through [operations.md](operations.md). A new file starts with proof that nothing exists at that place yet.

A decision the owner has already confirmed stands, unless the target, scope or source has changed since. One approval can cover several steps when each is named, such as the edit and its undo. Nothing unnamed is covered. A run of the local helper is always its own named step, with its action and its exact target file. Plain words are enough, and no set phrase is needed.

Done when there is one proposed change at one scope, or a finding that no change is needed.

## 6. Write the three checks

- **Forward**: a synthetic task in a fresh session on the target surface now shows the intended behavior. For a shared layer, run it on every client and surface that reads that layer.
- **Inverse**: cases outside the change's scope stay the same. Include another task inside the same folder, and another project, account or machine that does not read the layer.
- **Reversible**: restoring the original wording brings the old behavior back in a fresh session. For a new file, removing exactly that file does.

Pick tasks that touch the cause. After a missing override, the forward task is one the lower layer would answer differently. After a quoted or negated line, include a task where reading that line literally would give the wrong behavior.

Run the checks with [verify.md](verify.md). Done when each check has a task and the result it should give.

## Report

Give the decision, not the search. When the owner sets a length or format limit, stay inside it. Write one short cause statement, one short clause per affected system with its mechanism and trigger, the exact conditional change, and one line for proof and safeguards. Leave out the layer inventory and give each reason once.

## Worked example

This is a synthetic case. Mina uses one coding client on her laptop and the same client's remote form on a cloud machine, both for one project. Her personal guidance says "Reply in bullet points." The project's shared guidance says "Write release notes as short paragraphs." On the laptop, release notes sometimes come out as bullets and sometimes as paragraphs. Remotely they are always paragraphs. She concluded that the remote setup was right and the laptop was broken.

- **Pin**: two target surfaces, one account, two machines, one project. You are working on her laptop, so you can see the laptop session yourself. The remote session you know only from what she reports.
- **Layers**: for this synthetic client, the reference documents both personal and project guidance. On the laptop, both are eligible and loaded: observed, because the client lists both. Her personal guidance exists only on the laptop, so remotely it is not eligible. She reports that the remote client lists only the project layer, and that stays her report.
- **Kind**: stacking. Neither machine is broken. The laptop simply loads two lines that contradict each other.
- **Proposed correction**: her personal line becomes "Reply in bullet points unless the project's guidance sets a format for that kind of reply." This is personal scope, because the bullet habit is hers. Editing the shared project file would reach her teammates and any other client that reads it. Copying her personal file to the remote machine would spread the conflict there.
- **Checks**: forward, release notes in a fresh laptop session come out as paragraphs on repeated runs. Inverse, an ordinary question in the same project and one in another project still get bullets, and remote release notes stay paragraphs. Reversible, restoring the original line brings the flipping back in a fresh session.
- **Capped report**: The laptop stacks two format lines. Laptop: her personal bullet line and the project's paragraph line both load, and a release-notes request triggers the clash. Remote, by her report: only the project line loads there. Proposed, with her permission and after a private backup: change her personal line to "Reply in bullet points unless the project's guidance sets a format for that kind of reply." Proof: fresh laptop release notes use paragraphs and other answers keep bullets. Undo only if the line is still as written, then confirm the old behavior returns.

## False positive

Finding a matching line in a file feels like an answer. Two traps are common. The conflicting rule sits in a file for a different project or on a different machine, and the client never reads it in this case. Or the line matches the words but sits inside a quotation, an example or a negation, so it asks for the opposite or for nothing. The remedy is to read the line in context and give the layer an eligibility label and a loading label before blaming it. Fixing a layer the client never reads, or a line that never meant what it seemed to, changes nothing.

## Unfamiliar client

Treat every layer's eligibility and loading as unknown. Find the client's settings through its own screens and first-party help, never by guessing paths from a similar product. Label what you find and observe one harmless session. Propose nothing until you have observed at least one layer loaded, or observed its effect.

## When the question grows

A request to list everything installed is an inventory. Shelf Check handles that when it is available. Without it, list only the layers this case needs and say the rest was not inventoried. When the owner disputes a finding and wants independent proof, Gauntlet handles that when available. Without it, state both readings and the one observation that would settle them. An ordinary locate needs neither.
