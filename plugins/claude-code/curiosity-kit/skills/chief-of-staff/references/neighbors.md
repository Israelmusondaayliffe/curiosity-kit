# Neighbors: who owns which result

Read this when a request needs a specialist, or when two specialists look plausible. Permissions and restricted choices are set in the [main entry](../SKILL.md). This file adds what each owner takes, what it does not take, and what must survive the handoff.

## Choose

Match the result the user wants, not the words they used. Give each result one owner. A mixed request may need several owners, but only for results the user asked for.

Chief keeps work that fits no row, plus two kinds that resemble specialist work:

- An open-ended build that still needs scoping: [intake](../playbooks/intake.md).
- Personal restarts, commitments, reviews and offers to repeat work: [continuity](../playbooks/continuity.md).

## Owners

In the Start column, **Open** means you may select the owner when its result is needed. Any other entry is a condition to meet first.

| Owner | Takes | Near miss and where it goes | Must survive the handoff | Start |
|---|---|---|---|---|
| `model-prompt-lab` | "Write instructions a smaller model can follow to pull totals from scanned receipts." | "The assistant keeps ignoring my folder's rules." Goes to `harness-engineering`. | The prompt comes with a case it should fail. Standing instructions stay unchanged. | Open |
| `harness-engineering` | "Why do replies arrive in English in this one project when I set Welsh?" Also interviews about assistant setup. | "Tighten this one-time prompt for a podcast summary." Goes to `model-prompt-lab`. | Name the setting that actually wins before proposing a change. Prove an authorized fix in a fresh session. | Open for diagnosis. A setup change needs the user's direct request. |
| `shelf-check` | "Run Shelf Check on these two exported skill lists and show me the overlaps." | "What can you help me with?" Answer directly. | Read only the inventory the user pointed to. An overlap is a finding, not a removal. | Deliberate inventory request only: `shelf-check` |
| `continuity-vault` | "Which of these three meeting logs holds the refund rule we follow now?" | "Should we change the refund rule?" Goes to `strategy-room`. | Each reversal keeps its date and source. Gaps, past attempts and unsettled effects stay visible. | Open |
| `knowledge-work-superpowers` | "Which figures in this grant report do the attachments back up?" | "Turn the confirmed figures into a thank-you letter that sounds like me." Goes to `writing-like-me`. | Two citations of one origin count once. Return findings and leave the report's wording alone. | Open |
| `last30days` | "Using these dated bulletins, what changed in bus fares since the first of the month?" | "Do these two undated fare leaflets contradict each other?" Goes to `knowledge-work-superpowers`. | State the window, time zone and missing coverage. Date the event, not its repost. A supplied packet is the search limit. | Open |
| `strategy-room` | "Second oven or second shift for the bakery, given these costs?" | "We picked the second shift. Get it running." Goes to `outcome-engine`. | Constraints and interview status travel together: answered, paused or stopped. | Open for a decision. Its deep interview needs an express request: `strategy-room` |
| `outcome-engine` | "We chose the new membership tiers. Carry them through the form, price sheet and welcome email." | "The helpers building those files died halfway." Goes to `agent-ops`. | Trace everything that relies on the change, including summaries of it, and recheck what seems untouched. Pass a named engine packet whole or hold it. | Open |
| `agent-ops` | "Pick up last night's tagging run. It timed out after 40 of 90 files." Also creating, changing or stopping agent schedules. | "Reviewers still disagree about the tags. I want a fresh panel." Offer `gauntlet`. | One run record and one allowance. Used attempts stay used. Settle uncertain effects before repeating anything. | Open |
| `practice-compiler` | "We attached the wrong file four times this quarter. Is an extra step worth it?" | "Pause the Friday attachment check." Goes to `agent-ops`. | Count real occurrences. Any trial has a pass mark and a way back. The finding automates nothing. | Open |
| `coding-studio` | "The importer crashes on surnames with an apostrophe. Fix it." | "Which of these two signup pages works better on a phone?" Goes to `web-product-studio`. | Check the failing input and an ordinary one. The user's other edits and staged files stay as they were. | Open |
| `guided-methods` | "Use guided-methods to coach me while I write this eulogy." | "Write the eulogy the way I talk." Goes to `writing-like-me`. | The user does the writing, by the method they chose, and it ends where they said. | User launch only: `guided-methods` |
| `writing-like-me` | "Here are my old letters and this year's facts. Write the parents' letter as I would." | "Are the facts in my letter right?" Goes to `knowledge-work-superpowers`. | Fixed wording stays exact. The letter is not sent and the voice is not saved. | Open |
| `founder-revenue-engine` | "Find ten clinics that might be first to pay for our booking tool, and say why." | "Which of these clinics posted jobs this month?" Goes to `last30days`. | Report interest, promises and money received separately. List each prospect once with evidence. Contact nobody. | Open |
| `charts-and-reports` | "This complaint rate divides by visits. It should divide by patients. Fix the graph and its alt text." | "What does a rate per 1,000 mean?" Goes to `explanation-studio`. | Compare matching periods and redo the arithmetic. Correct every conclusion that leaned on the old figure. | Open |
| `explanation-studio` | "What does a 30% chance of rain actually mean?" | "Make a worksheet that teaches this to my class." Goes to `guide-production-studio`. | Keep the depth the user asked for. Add no quiz or worksheet. | Open |
| `guide-production-studio` | "Make a one-page first-aid practice sheet with a ten-minute drill and a trainer's answer sheet." | "In two lines, what is the recovery position for?" Goes to `explanation-studio`. | Learner and trainer copies agree on order, timing and answers. Both work on paper and for readers with access needs. | Open |
| `visual-production-studio` | "Give me an image prompt for a jazz night poster in these three colors." | "Show the trumpet passing between players over two shots." Goes to `ai-film-studio`. | Say what changes and what stays, and compare with the reference. A prompt request does not cover generating the image. | Open |
| `ai-film-studio` | "The umbrella is open in shot 4 and shut in shot 5. Repair the join." | "Fix the typo on this one still." Goes to `visual-production-studio`. | Shot IDs and approved cuts stay. Judge motion and sound only from media the host can really play, or mark them unchecked. | User launch only. Film Advisor requires its own explicit choice. |
| `web-product-studio` | "Build a page where visitors can filter our seed collection, and test it at phone width." | "Explain how seed dormancy works." Goes to `explanation-studio`. | Use the real controls, reload, then check again. A preview is not a launch. | Open |
| `gauntlet` | "Use Gauntlet to settle whether this entry meets the published contest rules." | "My checking job was cut off. Carry on." Goes to `agent-ops`. | Fix the standard first. Critics work in distinct sessions on the actual entry. The verdict states what it does not cover. | User launch only: `gauntlet` |

Named advisors have no ownership role. Start one only when the user chooses it for this job.

## Old names

A request may use a name from an earlier setup. An old name is a clue to intent, never an active entry or alias. Confirm the current owner in the active host, use that owner's entry and apply its Start condition.

- **LoopKit**, **Loop Observatory** and **Operating Graph** go to Agent Ops. Loop Observatory work stays read-only. Build the operating graph only on explicit request.
- **ProofLoop** goes to Gauntlet for verdict or inspection, only when the user selects and launches it for this job. Recording lessons needs separate permission.
- **memory** goes to Continuity Vault.
- **matt-pocock-knowledge-work** goes to Guided Methods, launched explicitly by the user.
- **data-storytelling-studio** goes to Charts and Reports.
- **Scribe** or **cw-scribe** goes to `writing-like-me`.

If the owner is hidden, use Begin a restricted owner below. Never simulate a missing skill.

## Apply an owner

1. Find the owner in the active host's current skill list. A remembered path or old name does not count. Read an old name as described under Old names. A user-only owner can be installed and still missing from that list, as Begin a restricted owner explains.
2. Open its `SKILL.md`, then only the linked files your slice needs.
3. Give it the slice, the exact source versions and the row's handoff conditions. When the owner defines its own typed packet, that packet is the input. Follow its procedure on the real deliverable. Naming the owner or summarizing its method is not applying it. If a worker takes the slice, brief it through [delegate](../playbooks/delegate.md) and hand the run itself to `agent-ops`.
4. Run the owner's own check on what came back, then the row's conditions. Then, before combining it, check the result against the user's request, in mixed work and in each follow-up correction: its sources carry the current dates and versions, each prerequisite it relies on holds when checked on its own, and every other wording of the same fact, in this result and the others, agrees. Placing parts side by side is not integration. If a required fact or check is still unknown, hold that slice as unapproved and say what would settle it.

For the bakery that chose a second shift, `outcome-engine` carries the change through the rota and shop sign. If the user also wants the staff letter in their own voice, `writing-like-me` takes that letter alone. Nothing calls for a new `strategy-room` decision.

## Begin a restricted owner

- **Already open and authorized:** continue. Do not ask the user to invoke it again.
- **Chosen by the user and open to you:** apply it as above.
- **Chosen by the user but reserved for their own command:** give the exact command, hold only that slice and keep the rest moving. A user-only entry can be hidden from the skill list while installed, so its known command stands without a listing. For Shelf Check that is `$shelf-check` in Codex, and `/curiosity-kit:shelf-check` in Claude Code when the plugin is installed. Check the local namespace first and give the form it shows. Report it missing as below only after observing that it is not installed. A hidden entry is unknown, never missing, and gets its command, not a substitute.
- **Useful but not chosen:** finish what you can without it. If it would still change the result, say in one sentence what it would add and let the user choose.

**Must not fire:** "My sister said Gauntlet tore her grant draft apart. Can you fix the typos in mine?" Fix the typos. The sister's story does not select `gauntlet`, and a typo pass does not need a panel.

## Report a missing owner

First check whether the owner is absent, switched off, refused or only hidden, and report the one you observed. If you observed none of these, the state is unknown. Say so, and for a user-only owner give its command instead of a fallback. A refusal is final for that route.

Shape the fallback from that owner's row above. Its handoff cell becomes your own check, and its near miss marks where you stop.

Then tell the user which slice is affected, what you can still do with ordinary skills, and what that leaves unproved. Label the fallback as your own work. Do not recreate the owner's procedure from memory, use its name on the result or claim its checks. Finish the slices that do not depend on it.

> "Charts and Reports isn't installed here. I recalculated the rate and rewrote the alt text myself. I haven't run that skill's checks, and I couldn't view the finished graph."

Say only what is true of the job in hand. If ordinary work cannot meet the user's acceptance test, leave that slice open and name the smallest thing that would unblock it.
