# Curiosity Kit

Turn a page of rough notes into a decision, a chart and a message you can review. Curiosity Kit gives you 22 skills. Start with **Chief of Staff** when the work crosses several skills, or pick the specialist you need. You can try the first task with made-up notes and no connected accounts.

**Version 2.0.0** · [Install](#install) · [Try it](#your-first-task) · [Choose a skill](#the-22-skills) · [Upgrade](#upgrade) · [Fix a problem](#troubleshooting) · [Remove or roll back](#remove-or-roll-back)

[Step-by-step guide](INSTALL.md) · [What has been tested](READINESS.md)

## Install

**Verified locally.** Codex CLI and Claude Code can install all 22 skills from the GitHub marketplace. Start the first task by choosing Chief of Staff explicitly.

**Cloud imports unverified.** ChatGPT and Claude each have a separate ZIP below. Use the matching file if your account offers plugin uploads. Both packages passed local checks. Neither cloud import was tested in a signed-in account.

Choose one route for the app and workspace where you want to work. Check the installed list first. If you see **Curiosity Kit**, [upgrade that copy](#upgrade). For a shared account, check whether it already appears in your other app before adding a second copy.

| Where you work | Use this route | Example |
| --- | --- | --- |
| Codex | [Codex marketplace](#codex) | Review a change in a local project |
| Claude Code | [Claude Code marketplace](#claude-code) | Fix a test and inspect the diff |
| ChatGPT or ChatGPT Work | [ChatGPT web](#chatgpt-work) | Turn notes into an agenda |
| Claude chat or Cowork | [Claude plugin library](#claude-app--cowork) | Draft a guide or work on authorized files in Cowork |

### Ask your AI to help

Give your assistant this request. It may need you to choose a file or confirm a permission.

```text
Help me install Curiosity Kit from https://github.com/Israelmusondaayliffe/curiosity-kit in this app. First check the account, workspace and existing copies. If already installed, tell me the version and stop before changing it. Otherwise follow the official steps for this app only. Keep my other plugins and settings. Show me any permission I need to review. Then check the version and help me try one skill.
```

### Codex

Ask Codex to run the commands in order. The first registers the source, the second installs the Kit and the last lists plugins.

```sh
codex plugin marketplace add https://github.com/Israelmusondaayliffe/curiosity-kit
codex plugin add curiosity-kit@curiosity-kit
codex plugin list
```

### Claude Code

Ask Claude Code to register the repository, install its plugin and list what is active.

```sh
claude plugin marketplace add Israelmusondaayliffe/curiosity-kit
claude plugin install curiosity-kit@curiosity-kit
claude plugin list
```

For either route, stop at the first error. If the marketplace is already present, verify its source before skipping that step. A successful installation should leave one enabled `curiosity-kit@curiosity-kit` at **2.0.0** in the intended profile. If the list omits the version, inspect the installed plugin details. Restart the app if prompted and [test the skill](#your-first-task).

### ChatGPT Work

**Account import unverified.**

You can start on the web even if you plan to use the plugin in another ChatGPT surface. Availability [depends on your account and workspace](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

Use [curiosity-kit-chatgpt.zip](https://raw.githubusercontent.com/Israelmusondaayliffe/curiosity-kit/main/downloads/curiosity-kit-chatgpt.zip) with [ChatGPT Plugins](https://chatgpt.com/plugins).

1. Sign in to the ChatGPT account you plan to use and open ChatGPT on the web.
2. Open Plugins and look at your library first. If the Kit is present, inspect its source and version. Use [Upgrade](#upgrade) for an older copy. For a current copy go to [the first task](#your-first-task).
3. For a first import, choose Add, then Upload plugin archive or Add ZIP file. Labels can vary by account.
4. Pick `curiosity-kit-chatgpt.zip`. The Claude file is a different package. Review the source and permissions before continuing.
5. If upload is missing, stop and report the app and account type to your workspace admin or support.
6. Open a new session and [check the skill and its work](#your-first-task).

### Claude app / Cowork

**Account import unverified.**

Use [curiosity-kit-claude.zip](https://raw.githubusercontent.com/Israelmusondaayliffe/curiosity-kit/main/downloads/curiosity-kit-claude.zip) with [Claude Plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).

1. Sign in to the Claude account you plan to use.
2. Open Plugins and look at your library first. If the Kit is present, inspect its source and version. Use [Upgrade](#upgrade) for an older copy. For a current copy go to [the first task](#your-first-task).
3. For a first import, choose Add, then Upload plugin where it is available. Labels can vary by account.
4. Pick `curiosity-kit-claude.zip`. The ChatGPT file is a different package. Review the source and permissions before continuing.
5. If upload is missing, stop and report the app and account type to your workspace admin or support.
6. Open a new Claude chat or Cowork session, use `/` or **+** to select the Kit skill, and [check the skill and its work](#your-first-task).

Use the ZIP for the app you chose, never GitHub’s whole-repository archive. Attaching a file to a conversation does not install a plugin. A control labeled **Upload Skill** takes a single skill. It cannot replace the plugin importer. Keep an import private, verify the source and review requested capabilities. Stop if the app asks you to publish or change workspace policy.

## Your first task

Open a **fresh session** in the intended account. Select **Chief of Staff** from **Curiosity Kit**. In Codex use the skill picker or `$chief-of-staff`. In Claude Code choose `/curiosity-kit:chief-of-staff`. If names overlap, confirm the plugin before continuing.

```text
Our demo moved from Monday to Thursday. We have 30 minutes and three volunteers. Give me a timed agenda and a two-line update for the volunteers. Do not send it or save anything. Name the plugin and skill you actually opened. If you cannot open it, say so.
```

Check both parts.

1. **The right skill opened.** Look for an activation card, source path or session trace identifying Curiosity Kit and `chief-of-staff`. If the app only shows the answer, record activation as unconfirmed. A convincing answer or a plugin listing alone cannot prove it.
2. **The result works.** The agenda totals 30 minutes, the update names Thursday and nothing was sent. If you still see Monday as the event day, correct the draft before using it.

### Try a specialist

Select Charts and Reports directly, then give it a small comparison.

```text
Compare 18 completions out of 20 in April with 24 out of 40 in May. Show the rates, the difference in percentage points and one sentence for my team.
```

The count rose by six but the rate fell from 90% to 60%, a drop of 30 percentage points. No spreadsheet or chart library is needed for this check.

### Optional routing

Manual selection works without changing any rules. To have Chief handle mixed requests automatically, ask Harness Engineering to inspect the effective project instructions and propose the [routing rule](skills/harness-engineering/playbooks/setup.md#optional-routing). Review the file, backup and undo before approving. Use one effective rule per project and host. Codex reads `AGENTS.md` and Claude Code reads `CLAUDE.md`. Test in a new session with an unnamed mixed request and a simple typo fix. The first should open Chief and the second should stay simple.

**Four skills require your direct launch.** Select AI Film Studio, Gauntlet, Guided Methods or Shelf Check yourself. For Shelf Check, also state exactly what to inventory. A hidden entry may be installed. If your app has no way to launch it, use a supported host. Opening a file by hand does not bypass that choice.

| Skill | Codex | Claude Code |
| --- | --- | --- |
| AI Film Studio | `$ai-film-studio` | `/curiosity-kit:ai-film-studio` |
| Gauntlet | `$gauntlet` | `/curiosity-kit:gauntlet` |
| Guided Methods | `$guided-methods` | `/curiosity-kit:guided-methods` |
| Shelf Check | `$shelf-check` | `/curiosity-kit:shelf-check` |

## The 22 skills

Choose by the result you want. Follow the linked name for the full procedure. For a direct-launch skill, choose its command first and then give it the example request.

[Start or decide](#start-or-decide) · [Research and explain](#research-and-explain) · [Write and produce](#write-and-produce) · [Build and improve](#build-and-improve) · [Run and check](#run-and-check)

### Start or decide

| Skill and ID | Try asking | What to expect | When to switch | Access and approval |
| --- | --- | --- | --- | --- |
| [Chief of Staff](skills/chief-of-staff/SKILL.md)<br>`chief-of-staff`<br>Coordinates mixed work and uses Ponytail to test a simpler fix | “Prepare my day and list open follow-ups” | One checked result with support and limits | Ask a specialist directly for single-skill work | No setup needed. Connecting a calendar or saving a preference is optional and requires consent. |
| [Strategy Room](skills/strategy-room/SKILL.md)<br>`strategy-room`<br>Helps you choose under uncertainty with option maps, evidence checks and reversible experiments | “Help me decide between these two offers” | A shortlist, decision brief or experiment plan | Founder Revenue Studio suits pricing and first customers | A decision can start with notes. Request an interview explicitly and stop it anytime. |
| [Outcome Engine](skills/outcome-engine/SKILL.md)<br>`outcome-engine`<br>Carries a direction you already chose to a result you can inspect and accept | “Apply this correction across the plan” | An inspectable result ready for your acceptance | Strategy Room suits choosing the direction first | Agree on the outcome. Use connected tools only for authorized actions. Approve delivery separately. |
| [Founder Revenue Studio](skills/founder-revenue-engine/SKILL.md)<br>`founder-revenue-engine`<br>Finds prospective buyers and checks what they have committed to | “Build a lead list for our first pilot” | Lead lists, discovery notes, offers, outreach drafts and commitment counts | Strategy Room suits a broader choice under uncertainty | Choose sources first. Current prospect research needs search access. No outreach without approval. |

### Research and explain

| Skill and ID | Try asking | What to expect | When to switch | Access and approval |
| --- | --- | --- | --- | --- |
| [Last30Days](skills/last30days/SKILL.md)<br>`last30days`<br>Finds what changed about a subject recently and how reliable that is | “What changed about this topic in the past 30 days?” | A dated change summary with reliability and next steps | Continuity Vault suits recovering facts from old notes | Fresh research needs accessible sources. Agree before any paid search, saved watch or schedule. |
| [Knowledge Work Superpowers](skills/knowledge-work-superpowers/SKILL.md)<br>`knowledge-work-superpowers`<br>Turns evidence into a sound decision and a usable written result | “Check the claims in this draft against these sources” | An audited draft, reconciled numbers or an interview guide | Strategy Room suits choosing between options | Provide the evidence. External lookups need access. Approve sharing separately. |
| [Charts and Reports](skills/charts-and-reports/SKILL.md)<br>`charts-and-reports`<br>Builds and audits charts and reports for a named reader | “Turn these sales numbers into a board brief” | A chart, brief or audit answering the reader's question | Writing Like Me suits prose with no data behind it | Approve exports separately. Charts need the underlying data and a renderer. |
| [Explanation Studio](skills/explanation-studio/SKILL.md)<br>`explanation-studio`<br>Explains terms, AI output, code changes or decisions in plain words at your chosen depth | “Explain this error message simply” | A plain explanation, with practice or a drawing on request | Guide Production Studio suits a lasting manual | Plain explanations need only the material. Ask before building an interactive file. |
| [Continuity Vault](skills/continuity-vault/SKILL.md)<br>`continuity-vault`<br>Recovers trusted facts and next steps from messy notes and logs | “What did these notes decide, and what is next” | A trusted digest or handoff with gaps marked | Last30Days suits what changed in a recent window | Supply the records you want read. A memory connection is optional. Approve any new save. |

### Write and produce

| Skill and ID | Try asking | What to expect | When to switch | Access and approval |
| --- | --- | --- | --- | --- |
| [Writing Like Me](skills/writing-like-me/SKILL.md)<br>`writing-like-me`<br>Drafts, edits and checks writing so it sounds like you | “Draft a LinkedIn post from these notes in my voice” | A draft for your approval, with voice checks | Guide Production Studio suits a how-to or README | Supply a sample for a close voice match. Saving a voice guide or sending a draft needs approval. |
| [Guide Production Studio](skills/guide-production-studio/SKILL.md)<br>`guide-production-studio`<br>Writes, revises and reviews guides, READMEs, command references and workshop packs | “Write a README a newcomer can follow” | A guide a newcomer can follow and recover from | Model Prompt Lab suits a prompt on its own | Provide the command source. Approve any live installation test separately. |
| [Visual Production Studio](skills/visual-production-studio/SKILL.md)<br>`visual-production-studio`<br>Produces images, edits and motion with engine-ready prompts and cast continuity | “Write a Midjourney prompt for this product shot” | Field-based prompts, storyboards, retouch notes or a delivery review | AI Film Studio suits a film's story and cut | Directions need only a brief. Rendering requires a compatible tool and permission to use the assets. |
| [AI Film Studio](skills/ai-film-studio/SKILL.md)<br>`ai-film-studio`<br>Develops, directs and finishes AI-made films, series and shorts | “Develop this short and check its production package” | A shot plan and continuity checks, with render status where available | Visual Production Studio suits still-only images | Launch it yourself. Generation needs a suitable media tool and rights to the inputs. |
| [Web Product Studio](skills/web-product-studio/SKILL.md)<br>`web-product-studio`<br>Designs, builds, fixes and proves web pages and apps | “Make this landing page work on phones” | Responsive code, a review or visitor-path proof with a handoff | Coding Studio suits work with no visitor surface | Preview needs a browser. Publishing, deployment and external uploads need separate approval. |

### Build and improve

| Skill and ID | Try asking | What to expect | When to switch | Access and approval |
| --- | --- | --- | --- | --- |
| [Coding Studio](skills/coding-studio/SKILL.md)<br>`coding-studio`<br>Plans, builds, debugs, reviews and ships changes in a real project | “Find why this test fails and fix it” | A focused change and a note on what it touched | Web Product Studio suits visitor-facing pages | Use an authorized project. Agree on the edit scope and available test tools before changing files. |
| [Guided Methods](skills/guided-methods/SKILL.md)<br>`guided-methods`<br>Guides a named method, including a Retro on one coding session | “Run issue triage on this backlog with me in control” | Steps and drafts that wait for your choices | Chief of Staff suits work with no named method | Launch Guided Methods yourself. A tracker is optional. Approve changes before filing anything. |
| [Practice Compiler](skills/practice-compiler/SKILL.md)<br>`practice-compiler`<br>Decides whether repeated workflow friction justifies a change, then pilots it reversibly | “This handoff keeps breaking. Is a fix worth it?” | A keep, revise or retire call based on fresh evidence | Outcome Engine suits a one-off delivery | Choose which examples may be read. Approve any saved procedure, pilot or rollout. |
| [Model Prompt Lab](skills/model-prompt-lab/SKILL.md)<br>`model-prompt-lab`<br>Writes, ports and audits prompts for other models | “Write a resume prompt for this interrupted job” | A prompt with a check, a diagnosis or a reasoned model pick | Agent Ops suits running the job itself | Prompt drafting needs only a goal. Live comparisons need model access and a separate allowance. |

### Run and check

| Skill and ID | Try asking | What to expect | When to switch | Access and approval |
| --- | --- | --- | --- | --- |
| [Agent Ops](skills/agent-ops/SKILL.md)<br>`agent-ops`<br>Designs, runs, changes, recovers or inspects bounded agent work from one accountable run record | “Plan a bounded cleanup. Do not run it yet.” | Scope, stop conditions and the evidence to collect | Model Prompt Lab suits needing only the prompt text | Approve the scope and any dispatch. Durable runs require Python and local storage. |
| [Gauntlet](skills/gauntlet/SKILL.md)<br>`gauntlet`<br>Challenges a result against the evidence and your acceptance criteria | “Verify this task against these explicit criteria” | A verdict with evidence, limits and any blocking failure | Outcome Engine suits carrying a chosen direction to a result | Launch it yourself. Independent review needs a fresh reviewer, with scope and spend agreed first. |
| [Harness Engineering](skills/harness-engineering/SKILL.md)<br>`harness-engineering`<br>Sets up, diagnoses and maintains your AI setup and its permissions | “Why is my project rule being ignored?” | A read-only audit, one-line change, rollback plan or graded evaluation | Shelf Check suits an inventory of installed extensions | Review can start with redacted examples. Approve each live setting change and backup. |
| [Shelf Check](skills/shelf-check/SKILL.md)<br>`shelf-check`<br>Checks installed plugins, skills, hooks and connections | “Give me a read-only inventory of my extensions” | An inventory or before and after comparison | Harness Engineering suits fixing a rule that is ignored | Launch it yourself and specify scope. Inventory requires access to that profile. Removal is separate. |

## Useful combinations

Each example works in one app. For the examples with prompts, give one at a time and read the result before continuing.

### Fix a recurring mistake

When an office assistant keeps filing "can we move Friday's meeting" as Urgent, ask Chief of Staff to use Retro to compare examples you share. Apply Ponytail by testing a copy without the rule that marks every date as urgent. Use Model Prompt Lab only if the prompt caused the error. Check both cases before and after the change. "Move Friday's meeting" should lose the Urgent label and "the server room is flooding" should keep it.

### A first task for a newcomer

Start with Chief of Staff and say what you want in plain words. It looks at what you gave it, does the job and tells you what it checked.

```text
My notes say I promised a summary by Friday, Lee booked the room, and the catering budget is unknown. Turn them into a short list of what I promised and what is still open.
```

Check that the booking is complete and the budget is still open. Now give Chief a correction.

```text
I sent the summary today. Update the list, leaving the unresolved question open.
```

### A professional combination with corrections

Several specialists can share one job in the same app. Here Knowledge Work Superpowers checks the numbers, Charts and Reports builds the brief and Writing Like Me drafts the cover note. Hand the whole chain to Chief of Staff at the start if you want one lead to keep it consistent.

```text
Check the figures in the attached sheet against the summary in this draft brief and list every mismatch.
```

```text
Turn the corrected numbers into a one-page board brief with one chart that answers whether churn is improving.
```

When something is wrong, say so plainly and ask for the fix to reach every place it applies.

```text
Correction. The board counts churn by account, not by seat. Redo the chart and carry the same fix into every place the brief mentions churn.
```

```text
Draft a short cover note for this brief in my voice. Do not send it.
```

Supply a writing sample if you want a close match. Review the figures and voice in the draft. Sending stays a separate decision.

### An interrupted job with an uncertain effect

A long job stopped partway and you cannot tell whether its last step changed anything. Ask for a careful read of the current state before any retry. Agent Ops works from the run record, and Model Prompt Lab can write recovery instructions for another agent.

```text
My overnight cleanup job stopped partway. Do not run anything. Read the run record and the current state of the files, then tell me which steps clearly finished, which clearly did not and which you cannot tell.
```

```text
Resume only the steps you confirmed did not run. For anything uncertain, show me what you would check and wait for my go-ahead.
```

If another agent will continue the work, ask for a written handoff instead.

```text
Write a recovery prompt so another agent can continue this job from where it stopped without repeating finished steps.
```

## Upgrade

Keep your unfinished work, the original run records, your current version number and a restorable copy of the previous package. Pause scheduled callers first. Check which account or marketplace owns this install. Use the same route.

**Codex** with the Git marketplace

```sh
codex plugin marketplace upgrade curiosity-kit
codex plugin add curiosity-kit@curiosity-kit
codex plugin list
```

**Claude Code** with the Git marketplace

```sh
claude plugin marketplace update curiosity-kit
claude plugin update curiosity-kit@curiosity-kit
claude plugin list
```

**ChatGPT or Claude** users should download the matching ZIP above again. Use the existing plugin’s update or replacement action if offered. Check which account will receive it. If only a new installation is offered, stop before creating a duplicate. A file imported earlier may not update automatically.

Restart if prompted, then repeat [your first task](#your-first-task) in a new session. Only resume automated work once the active copy, its hooks and its saved-state path agree. If there are two copies, compare the source, scope and version. Disable only the unintended one with your approval.

### Moving from 0.1.5

The Kit now has 22 entries. The following jobs changed address. Use the new skill and include the old job name in the request. A retired slash command may no longer exist.

| Earlier ID | Select now | First safe request |
| --- | --- | --- |
| `loopkit` | [Agent Ops](skills/agent-ops/playbooks/checkpoints.md) | Show the status of my named LoopKit run without executing a unit. |
| `loop-observatory` | [Agent Ops](skills/agent-ops/playbooks/observatory.md) | Use Loop Observatory to compare these frozen records and flag missing evidence. |
| `operating-graph` | [Agent Ops](skills/agent-ops/playbooks/graph.md) | Use Operating Graph to inspect this graph without launching work. |
| `proofloop` | [Gauntlet](skills/gauntlet/playbooks/proofloop.md) | Launch Gauntlet yourself and request a ProofLoop evidence report only. |
| `memory` | [Continuity Vault](skills/continuity-vault/playbooks/local-records.md) | Check this older record without connecting a memory service. |
| `data-storytelling-studio` | [Charts and Reports](skills/charts-and-reports/playbooks/local-records.md) | Check the denominator in this CSV before drafting the chart. |
| `matt-pocock-knowledge-work` | [Guided Methods](skills/guided-methods/SKILL.md) | Launch Guided Methods yourself and ask for issue triage. |

For scripts, [check the caller paths in the install guide](INSTALL.md#automation-callers). Leave existing records in their original format. A reader can show state without being the controller that writes it.

## Requirements and limits

For the sample task you need an app that supports the plugin, an account with available usage and permission to use it. For the command routes you also need a current Codex or Claude Code CLI with plugin support, Git and access to the repository. Check the [Codex plugin format](https://developers.openai.com/codex/plugins/build/) or [Claude Code installation guide](https://code.claude.com/docs/en/discover-plugins) if your commands differ.

Local checks and callbacks can require Python 3. Use 3.11 or newer for the memory diagnostic. Some helpers need POSIX file locking. Media work may need Node.js, FFmpeg, ffprobe, a browser and supporting libraries. For captions, set `HYPERFRAMES_ROOT` to an approved local HyperFrames checkout. A missing tool leaves the affected step unverified. You can still ask for a brief, storyboard or prompt.

### Data handling

Curiosity Kit supplies skill instructions, local support files and host integration. Your app supplies the models, permissions, worker tools, file access and connected services. Some skills use optional tools such as search, a browser, a media provider or a separately installed Claude Mem engine. Each skill states what it needs, and the Kit does not connect accounts or supply credentials.

Skills can read files you authorize and save local drafts, logs and checkpoints. These may hold personal information and stay until you or your environment removes them. Requests can send selected content to providers such as OpenAI Images, Google Gemini or Midjourney when you use those tools. Some media templates reference external scripts or fonts. Check their network requirements and use approved local resources for offline work. The Kit has no creator data-collection endpoint and no bundled analytics.

You can use Continuity Vault with supplied notes alone. A connected memory service has its own retention and sync rules. Keep private exports outside your repository. Review the destination and data before any upload, paid request, save or external action. Deleting the Kit does not necessarily delete a record, remote job or schedule.

### Hooks and workers

The Kit registers one Agent Ops callback each for `SessionStart` and `PreCompact`. Both use `skills/agent-ops/scripts/loopkit_hook.py` in the installed package. Review the actual source, event and command before accepting any trust prompt. Leave hooks disabled if unsure. Do not register a second copy by hand.

An idle workspace needs no checkpoint. An explicitly bound LoopKit run can refresh a checkpoint and supply recovery context. A current Agent Ops record can produce a reminder. Neither event starts the next unit. Check the selected workspace, host and generation before continuing. If two bindings compete or a delivery is uncertain, inspect the destination before authorizing a retry.

A chat may offer instructions without local callbacks or independent workers. In Claude, use Claude Code or Cowork for supported hook and worker features. Check what the active session actually exposes. You can work alone. A self-check cannot serve as an independent verdict.

## Troubleshooting

| Problem | Safe next step |
|---|---|
| Stale session | A chat opened before the install may not see the Kit. Start a fresh chat and run the check again. |
| No upload option | Plugin upload may not be offered for this account or workspace. Upload Skill is not a substitute. Ask your workspace admin or check the app's help. |
| Wrong ZIP | Use `curiosity-kit-chatgpt.zip` in ChatGPT and `curiosity-kit-claude.zip` in Claude. If an upload is rejected, confirm the filename matches the app. |
| Missing optional tool | A step needs search, a browser, a media provider or a memory engine that is not connected. Ask the skill what it needs, then decide whether to grant access or skip that step. |
| Hooks or workers missing | ChatGPT and Claude chat may lack hooks and worker tools. A skill step that needs them only works in a host that supports them. |
| Skill conflict | Two skills claim the same job. Choose the exact plugin and skill in the picker. If the wrong one still opens, compare source and version before disabling anything. |
| Wrong account | The Kit appears in one account but not another. Confirm which account is signed in before importing, and check its library first because sync can cross apps. |
| Install succeeds but no skill appears | Start a fresh chat and look in the slash or + menu. If it is still missing, check the library for the install source and visible version. |
| Where to find usage | Try `/status` in the [Codex CLI](https://developers.openai.com/codex/cli/slash-commands) or the app’s Usage control. In [Claude Code](https://code.claude.com/docs/en/commands) use `/usage` for plan limits. `/context` shows conversation context. |
| Allowance ran out during a check | Wait until the allowance returns, then continue with the first unfinished check. Do not install again. |
| Two active copies | Check local and account libraries separately. Record the plugin names, source, version and workspace. Keep one intended owner per route. Never delete another plugin just to test this one. |
| The marketplace command fails | Confirm the repository URL and access. If the CLI lacks the command, check its version and supported plugin routes. Do not retry an installation whose outcome is unknown. |
| The new version still looks old | Check the active account and install source. Restart the app, then open a fresh session. Compare the installed ID and version before reinstalling. |

If you need help, share the app, step, version, expected result and redacted error. Omit credentials, personal records and private paths.

## Remove or roll back

First pause any jobs you own and keep a copy of unfinished records. Confirm the active account, source and scope. If you only want to turn the Kit off, use the plugin’s disable control where offered. In Claude Code, you can disable the user installation without removing it.

```sh
claude plugin disable curiosity-kit@curiosity-kit
```

To turn it back on, use the same scope.

```sh
claude plugin enable curiosity-kit@curiosity-kit
```

**Remove a Codex marketplace installation**

```sh
codex plugin remove curiosity-kit@curiosity-kit
codex plugin list
```

**Remove a Claude Code user installation**

```sh
claude plugin uninstall curiosity-kit@curiosity-kit
claude plugin list
```

For an uploaded copy, use the plugin controls for that account. A change may sync to other apps. Check a fresh session to confirm the selected copy and its callbacks are inactive. A marketplace listing can remain after uninstall. If you added a routing rule, restore only that change from the backup, keeping any later edits.

**Return to the previous version.** Save the current state separately. Use the previous verified ZIP through the same importer if replacement is supported. For a marketplace, use a separate profile and a verified checkout of the [0.1.5 source](https://github.com/Israelmusondaayliffe/curiosity-kit/tree/f25042e43b34750ab2ad7f74444cbd3ccaeba59b). From its root, use the local commands below. Do not register this over a same-named marketplace or mix it with another active copy.

Codex

```sh
codex plugin marketplace add ./
codex plugin add curiosity-kit@curiosity-kit
codex plugin list
```

Claude Code

```sh
claude plugin marketplace add ./
claude plugin install curiosity-kit@curiosity-kit
claude plugin list
```

Verify the earlier version in a fresh session. Inspect the original record read-only at its original path before continuing. A LoopKit snapshot can reject a moved copy with `run-moved`. Keep the backup separate. Never overwrite a newer record or edit the binding to force a match. If the version, data format or hook owner is uncertain, keep the original intact and stop.

## Build and contribute

Make changes in `skills/` and `adapters/`. Keep one source for each method. The builder generates full packages and standalone test fixtures, then writes reproducible ZIPs. Run from the repository root in an isolated checkout with Python 3 and Node.js.

```sh
python3 -B build/package.py --out build/out --zips downloads
diff -qr build/out/codex/curiosity-kit plugins/codex/curiosity-kit
diff -qr build/out/claude-code/curiosity-kit plugins/claude-code/curiosity-kit
python3 -B -m unittest discover -s build -p 'test_*.py' -v
```

A difference means the committed copy is stale. Review the generated changes and update both committed payloads from the same source before distribution. Keep test packages out of the release. See [contributor notes](AGENTS.md) and [package checks](.github/workflows/package.yml).

## Credits and licenses

Original contributions use the [MIT license](LICENSE). The Kit draws on Pstack and Poteto Mode, Matt Pocock, Emil’s design guidance and the contributors identified in the notices. Keep all applicable third-party notices, attribution and source terms, including Apache, CC BY-SA, font and vendor terms. Check asset-specific rights before using or redistributing media.
