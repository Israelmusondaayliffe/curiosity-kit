# Install Curiosity Kit 2.0.0

[Choose your app](#install) · [First task](#your-first-task) · [Upgrade](#upgrade) · [Troubleshooting](#troubleshooting) · [Remove or roll back](#remove-or-roll-back) · [Automation callers](#automation-callers) · [All 22 skills](README.md#the-22-skills)

## Before you begin

A **plugin** bundles skills, the instructions and tools an assistant uses for particular jobs. A **marketplace** is a list of plugins the app can install. You only need one supported app, one account with available usage and permission to install. A paid media service, a linked calendar and a saved writing profile are unnecessary for the first check.

If the command-line plugin features are unavailable, choose a supported app importer instead. If neither route is available, stop and report the app and account type. Never send a password, key or private configuration to get help.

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

## Automation callers

If you use ordinary chat, skip this section. If you maintain scripts, find each reference in your own scheduled jobs, commands, project rules and hook registrations. Record the exact source, arguments, working directory, owner and last confirmed state before editing. Change only the caller you control. Use a disposable profile, compare help and one safe output, then keep or undo the change. Do not translate run state by hand.

Paths below start at the installed plugin root. The application registers its hooks from the package. Do not copy a V1 hook registration forward. Use the single current callback and check the actual host after sync.

| Earlier file | File in 2.0.0 |
| --- | --- |
| `skills/ai-film-studio/scripts/film.py` | [`skills/ai-film-studio/scripts/film_record.py`](skills/ai-film-studio/scripts/film_record.py) |
| `skills/data-storytelling-studio/scripts/chart.py` | [`skills/charts-and-reports/scripts/chart_record.py`](skills/charts-and-reports/scripts/chart_record.py) |
| `skills/explanation-studio/scripts/check_html.py` | [`skills/explanation-studio/scripts/html_record.py`](skills/explanation-studio/scripts/html_record.py) |
| `skills/guide-production-studio/scripts/check_guide.py` | [`skills/guide-production-studio/scripts/guide_record.py`](skills/guide-production-studio/scripts/guide_record.py) |
| `skills/loop-observatory/scripts/loop_observatory.py` | [`skills/agent-ops/scripts/loop_observatory.py`](skills/agent-ops/scripts/loop_observatory.py) |
| `skills/loopkit/scripts/loopkit.py` | [`skills/agent-ops/scripts/loopkit.py`](skills/agent-ops/scripts/loopkit.py) |
| `skills/loopkit/scripts/loopkit_hook.py` | [`skills/agent-ops/scripts/loopkit_hook.py`](skills/agent-ops/scripts/loopkit_hook.py) |
| `skills/matt-pocock-knowledge-work/resources/diagnosing-bugs/scripts/hitl-loop.template.sh` | [`skills/coding-studio/scripts/hitl-loop.template.sh`](skills/coding-studio/scripts/hitl-loop.template.sh) |
| `skills/matt-pocock-knowledge-work/resources/git-guardrails-claude-code/scripts/block-dangerous-git.sh` | [`skills/guided-methods/scripts/block-dangerous-git.sh`](skills/guided-methods/scripts/block-dangerous-git.sh) |
| `skills/matt-pocock-knowledge-work/resources/setup-ts-deep-modules/dependency-cruiser.config.cjs` | [`skills/guided-methods/scripts/dependency-cruiser.config.cjs`](skills/guided-methods/scripts/dependency-cruiser.config.cjs) |
| `skills/matt-pocock-knowledge-work/resources/wizard/template.sh` | [`skills/guided-methods/scripts/wizard.template.sh`](skills/guided-methods/scripts/wizard.template.sh) |
| `skills/memory/scripts/memory_health.py` | [`skills/continuity-vault/scripts/memory_health.py`](skills/continuity-vault/scripts/memory_health.py) |
| `skills/operating-graph/scripts/graphctl.py` | [`skills/agent-ops/scripts/graphctl.py`](skills/agent-ops/scripts/graphctl.py) |
| `skills/proofloop/scripts/proofloop.py` | [`skills/gauntlet/scripts/proofloop.py`](skills/gauntlet/scripts/proofloop.py) |
| `skills/visual-production-studio/image/scripts/validate_prompt_pack.py` | [`skills/visual-production-studio/scripts/validate_prompt_pack.py`](skills/visual-production-studio/scripts/validate_prompt_pack.py) |
| `skills/visual-production-studio/image/scripts/validate_prompt_payload.py` | [`skills/visual-production-studio/scripts/validate_prompt_payload.py`](skills/visual-production-studio/scripts/validate_prompt_payload.py) |
| `skills/visual-production-studio/production/embedded-captions/modes/standard/fonts/build-fonts-css.cjs` | [`build/build-fonts-css.cjs`](build/build-fonts-css.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/audio-envelope.cjs` | [`skills/visual-production-studio/scripts/captions/audio-envelope.cjs`](skills/visual-production-studio/scripts/captions/audio-envelope.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/check-occlusion.cjs` | [`skills/visual-production-studio/scripts/captions/check-occlusion.cjs`](skills/visual-production-studio/scripts/captions/check-occlusion.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/check-overflow.cjs` | [`skills/visual-production-studio/scripts/captions/check-overflow.cjs`](skills/visual-production-studio/scripts/captions/check-overflow.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/check-rail-climax.cjs` | [`skills/visual-production-studio/scripts/captions/check-rail-climax.cjs`](skills/visual-production-studio/scripts/captions/check-rail-climax.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/check-timing.cjs` | [`skills/visual-production-studio/scripts/captions/check-timing.cjs`](skills/visual-production-studio/scripts/captions/check-timing.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/contracts.cjs` | [`skills/visual-production-studio/scripts/captions/contracts.cjs`](skills/visual-production-studio/scripts/captions/contracts.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/fill-timings.cjs` | [`skills/visual-production-studio/scripts/captions/fill-timings.cjs`](skills/visual-production-studio/scripts/captions/fill-timings.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/fit-fonts.cjs` | [`skills/visual-production-studio/scripts/captions/fit-fonts.cjs`](skills/visual-production-studio/scripts/captions/fit-fonts.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/gen-stroke-path.py` | [`skills/visual-production-studio/scripts/captions/gen-stroke-path.py`](skills/visual-production-studio/scripts/captions/gen-stroke-path.py) |
| `skills/visual-production-studio/production/embedded-captions/scripts/inject-fonts.cjs` | [`skills/visual-production-studio/scripts/captions/inject-fonts.cjs`](skills/visual-production-studio/scripts/captions/inject-fonts.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/lib-dna.cjs` | [`skills/visual-production-studio/scripts/captions/lib-dna.cjs`](skills/visual-production-studio/scripts/captions/lib-dna.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/make-cinematic.cjs` | [`skills/visual-production-studio/scripts/captions/make-cinematic.cjs`](skills/visual-production-studio/scripts/captions/make-cinematic.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/make-composition.cjs` | [`skills/visual-production-studio/scripts/captions/make-composition.cjs`](skills/visual-production-studio/scripts/captions/make-composition.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/make-theme.cjs` | [`skills/visual-production-studio/scripts/captions/make-theme.cjs`](skills/visual-production-studio/scripts/captions/make-theme.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/matte.cjs` | [`skills/visual-production-studio/scripts/captions/matte.cjs`](skills/visual-production-studio/scripts/captions/matte.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/measure-layout.cjs` | [`skills/visual-production-studio/scripts/captions/measure-layout.cjs`](skills/visual-production-studio/scripts/captions/measure-layout.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/prepare.sh` | [`skills/visual-production-studio/scripts/captions/prepare.sh`](skills/visual-production-studio/scripts/captions/prepare.sh) |
| `skills/visual-production-studio/production/embedded-captions/scripts/preview-frames.cjs` | [`skills/visual-production-studio/scripts/captions/preview-frames.cjs`](skills/visual-production-studio/scripts/captions/preview-frames.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/render-and-composite.sh` | [`skills/visual-production-studio/scripts/captions/render-and-composite.sh`](skills/visual-production-studio/scripts/captions/render-and-composite.sh) |
| `skills/visual-production-studio/production/embedded-captions/scripts/render-theme.sh` | [`skills/visual-production-studio/scripts/captions/render-theme.sh`](skills/visual-production-studio/scripts/captions/render-theme.sh) |
| `skills/visual-production-studio/production/embedded-captions/scripts/safe-zones.cjs` | [`skills/visual-production-studio/scripts/captions/safe-zones.cjs`](skills/visual-production-studio/scripts/captions/safe-zones.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/transcribe.cjs` | [`skills/visual-production-studio/scripts/captions/transcribe.cjs`](skills/visual-production-studio/scripts/captions/transcribe.cjs) |
| `skills/visual-production-studio/production/embedded-captions/scripts/verify-media.cjs` | [`skills/visual-production-studio/scripts/captions/verify-media.cjs`](skills/visual-production-studio/scripts/captions/verify-media.cjs) |
| `skills/visual-production-studio/production/graphic-overlays/assets/vendor/gsap.min.js` | [`skills/visual-production-studio/assets/overlays/gsap.min.js`](skills/visual-production-studio/assets/overlays/gsap.min.js) |
| `skills/visual-production-studio/production/graphic-overlays/scripts/compile-animations.js` | [`skills/visual-production-studio/scripts/compile-animations.js`](skills/visual-production-studio/scripts/compile-animations.js) |
| `skills/visual-production-studio/production/graphic-overlays/scripts/geometry.mjs` | [`skills/visual-production-studio/scripts/geometry.mjs`](skills/visual-production-studio/scripts/geometry.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/adopt.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/adopt.mjs`](skills/visual-production-studio/scripts/media-use/lib/adopt.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/bgm-provider.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/bgm-provider.mjs`](skills/visual-production-studio/scripts/media-use/lib/bgm-provider.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/brand-provider.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/brand-provider.mjs`](skills/visual-production-studio/scripts/media-use/lib/brand-provider.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/cache.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/cache.mjs`](skills/visual-production-studio/scripts/media-use/lib/cache.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/freeze.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/freeze.mjs`](skills/visual-production-studio/scripts/media-use/lib/freeze.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/heygen-search.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/heygen-search.mjs`](skills/visual-production-studio/scripts/media-use/lib/heygen-search.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/image-provider.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/image-provider.mjs`](skills/visual-production-studio/scripts/media-use/lib/image-provider.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/index-gen.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/index-gen.mjs`](skills/visual-production-studio/scripts/media-use/lib/index-gen.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/manifest.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/manifest.mjs`](skills/visual-production-studio/scripts/media-use/lib/manifest.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/probe.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/probe.mjs`](skills/visual-production-studio/scripts/media-use/lib/probe.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/providers.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/providers.mjs`](skills/visual-production-studio/scripts/media-use/lib/providers.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/lib/sfx-provider.mjs` | [`skills/visual-production-studio/scripts/media-use/lib/sfx-provider.mjs`](skills/visual-production-studio/scripts/media-use/lib/sfx-provider.mjs) |
| `skills/visual-production-studio/production/media-use/scripts/resolve.mjs` | [`skills/visual-production-studio/scripts/media-use/resolve.mjs`](skills/visual-production-studio/scripts/media-use/resolve.mjs) |
| `skills/visual-production-studio/production/motion-graphics/categories/maps/bake-basemap.mjs` | [`skills/visual-production-studio/scripts/bake-basemap.mjs`](skills/visual-production-studio/scripts/bake-basemap.mjs) |
| `skills/visual-production-studio/production/motion-graphics/grounding/locate.mjs` | [`skills/visual-production-studio/scripts/locate.mjs`](skills/visual-production-studio/scripts/locate.mjs) |
| `skills/visual-production-studio/production/music-to-video/references/motion-primitives/assets/catalog-recipes.js` | [`skills/visual-production-studio/assets/music/motion-primitives/assets/catalog-recipes.js`](skills/visual-production-studio/assets/music/motion-primitives/assets/catalog-recipes.js) |
| `skills/visual-production-studio/production/music-to-video/references/motion-primitives/assets/composition-runtime.js` | [`skills/visual-production-studio/assets/music/motion-primitives/assets/composition-runtime.js`](skills/visual-production-studio/assets/music/motion-primitives/assets/composition-runtime.js) |
| `skills/visual-production-studio/production/music-to-video/references/motion-primitives/assets/gsap.min.js` | [`skills/visual-production-studio/assets/music/motion-primitives/assets/gsap.min.js`](skills/visual-production-studio/assets/music/motion-primitives/assets/gsap.min.js) |
| `skills/visual-production-studio/production/music-to-video/scripts/analyze-beatgrid.py` | [`skills/visual-production-studio/scripts/music-to-video/analyze-beatgrid.py`](skills/visual-production-studio/scripts/music-to-video/analyze-beatgrid.py) |
| `skills/visual-production-studio/production/music-to-video/scripts/assemble-index.mjs` | [`skills/visual-production-studio/scripts/music-to-video/assemble-index.mjs`](skills/visual-production-studio/scripts/music-to-video/assemble-index.mjs) |
| `skills/visual-production-studio/production/music-to-video/scripts/lib/music-plan.mjs` | [`skills/visual-production-studio/scripts/music-to-video/lib/music-plan.mjs`](skills/visual-production-studio/scripts/music-to-video/lib/music-plan.mjs) |
| `skills/visual-production-studio/production/music-to-video/scripts/stage-assets.mjs` | [`skills/visual-production-studio/scripts/music-to-video/stage-assets.mjs`](skills/visual-production-studio/scripts/music-to-video/stage-assets.mjs) |
| `skills/visual-production-studio/production/music-to-video/scripts/stage-recipe.mjs` | [`skills/visual-production-studio/scripts/music-to-video/stage-recipe.mjs`](skills/visual-production-studio/scripts/music-to-video/stage-recipe.mjs) |
| `skills/visual-production-studio/production/music-to-video/scripts/validate-plan.mjs` | [`skills/visual-production-studio/scripts/music-to-video/validate-plan.mjs`](skills/visual-production-studio/scripts/music-to-video/validate-plan.mjs) |
| `skills/visual-production-studio/production/pr-to-video/scripts/captions.mjs` | [`skills/visual-production-studio/scripts/pr-to-video/captions.mjs`](skills/visual-production-studio/scripts/pr-to-video/captions.mjs) |
| `skills/visual-production-studio/production/pr-to-video/scripts/fetch-people-avatars.mjs` | [`skills/visual-production-studio/scripts/pr-to-video/fetch-people-avatars.mjs`](skills/visual-production-studio/scripts/pr-to-video/fetch-people-avatars.mjs) |
| `skills/visual-production-studio/production/pr-to-video/scripts/fetch-pr.mjs` | [`skills/visual-production-studio/scripts/pr-to-video/fetch-pr.mjs`](skills/visual-production-studio/scripts/pr-to-video/fetch-pr.mjs) |
| `skills/visual-production-studio/production/pr-to-video/scripts/ingest.mjs` | [`skills/visual-production-studio/scripts/pr-to-video/ingest.mjs`](skills/visual-production-studio/scripts/pr-to-video/ingest.mjs) |
| `skills/visual-production-studio/production/product-launch-video/scripts/stage-assets.mjs` | [`skills/visual-production-studio/scripts/product-launch-video/stage-assets.mjs`](skills/visual-production-studio/scripts/product-launch-video/stage-assets.mjs) |
| `skills/visual-production-studio/production/remotion-to-hyperframes/scripts/clock-map.mjs` | [`skills/visual-production-studio/scripts/remotion-to-hyperframes/clock-map.mjs`](skills/visual-production-studio/scripts/remotion-to-hyperframes/clock-map.mjs) |
| `skills/visual-production-studio/production/remotion-to-hyperframes/scripts/compare_media.py` | [`skills/visual-production-studio/scripts/remotion-to-hyperframes/compare_media.py`](skills/visual-production-studio/scripts/remotion-to-hyperframes/compare_media.py) |
| `skills/visual-production-studio/production/remotion-to-hyperframes/scripts/frame_strip.sh` | [`skills/visual-production-studio/scripts/remotion-to-hyperframes/frame_strip.sh`](skills/visual-production-studio/scripts/remotion-to-hyperframes/frame_strip.sh) |
| `skills/visual-production-studio/production/remotion-to-hyperframes/scripts/lint_source.py` | [`skills/visual-production-studio/scripts/remotion-to-hyperframes/lint_source.py`](skills/visual-production-studio/scripts/remotion-to-hyperframes/lint_source.py) |
| `skills/visual-production-studio/production/remotion-to-hyperframes/scripts/render_diff.sh` | [`skills/visual-production-studio/scripts/remotion-to-hyperframes/render_diff.sh`](skills/visual-production-studio/scripts/remotion-to-hyperframes/render_diff.sh) |
| `skills/visual-production-studio/production/route-planning/scripts/validate_route.py` | [`skills/visual-production-studio/scripts/validate_route.py`](skills/visual-production-studio/scripts/validate_route.py) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/assemble-index.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/assemble-index.mjs`](skills/visual-production-studio/scripts/shared-storyboard/assemble-index.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/audio.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/audio.mjs`](skills/visual-production-studio/scripts/shared-storyboard/audio.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/build-frame.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/build-frame.mjs`](skills/visual-production-studio/scripts/shared-storyboard/build-frame.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/captions.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/captions.mjs`](skills/visual-production-studio/scripts/shared-storyboard/captions.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/lib/assets.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/lib/assets.mjs`](skills/visual-production-studio/scripts/shared-storyboard/lib/assets.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/lib/dimensions.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/lib/dimensions.mjs`](skills/visual-production-studio/scripts/shared-storyboard/lib/dimensions.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/lib/safety.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/lib/safety.mjs`](skills/visual-production-studio/scripts/shared-storyboard/lib/safety.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/lib/storyboard.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/lib/storyboard.mjs`](skills/visual-production-studio/scripts/shared-storyboard/lib/storyboard.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/lib/tokens.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/lib/tokens.mjs`](skills/visual-production-studio/scripts/shared-storyboard/lib/tokens.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/lib/transition-registry.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/lib/transition-registry.mjs`](skills/visual-production-studio/scripts/shared-storyboard/lib/transition-registry.mjs) |
| `skills/visual-production-studio/production/shared-storyboard/scripts/transitions.mjs` | [`skills/visual-production-studio/scripts/shared-storyboard/transitions.mjs`](skills/visual-production-studio/scripts/shared-storyboard/transitions.mjs) |
| `skills/visual-production-studio/production/slideshow/scripts/standalone-support.js` | [`skills/visual-production-studio/scripts/standalone-support.js`](skills/visual-production-studio/scripts/standalone-support.js) |
| `skills/visual-production-studio/production/video-delivery-qc/scripts/inspect_delivery.py` | [`skills/visual-production-studio/scripts/inspect_delivery.py`](skills/visual-production-studio/scripts/inspect_delivery.py) |
| `skills/visual-production-studio/production/website-to-video/scripts/w2h-verify.mjs` | [`skills/visual-production-studio/scripts/w2h-verify.mjs`](skills/visual-production-studio/scripts/w2h-verify.mjs) |
| `skills/visual-production-studio/video/builder/scripts/validate_video_prompt.py` | [`skills/visual-production-studio/scripts/validate_video_prompt.py`](skills/visual-production-studio/scripts/validate_video_prompt.py) |
| `skills/visual-production-studio/video/previs/scripts/extract_panel_grid.py` | [`skills/visual-production-studio/scripts/extract_panel_grid.py`](skills/visual-production-studio/scripts/extract_panel_grid.py) |
| `skills/visual-production-studio/video/previs/scripts/recommend_panel_count.py` | [`skills/visual-production-studio/scripts/recommend_panel_count.py`](skills/visual-production-studio/scripts/recommend_panel_count.py) |
| `skills/visual-production-studio/video/previs/scripts/validate_stage1_prompt.py` | [`skills/visual-production-studio/scripts/validate_stage1_prompt.py`](skills/visual-production-studio/scripts/validate_stage1_prompt.py) |
| `skills/visual-production-studio/video/previs/scripts/validate_stage2_prompt.py` | [`skills/visual-production-studio/scripts/validate_stage2_prompt.py`](skills/visual-production-studio/scripts/validate_stage2_prompt.py) |

The contributor font builder is in the repository under `build/`. Use the shipped fonts at runtime. For the full production list and optional dependencies, see the [media tool index](skills/visual-production-studio/references/tools.md).

For example, a V1 command to read LoopKit status used the path below. Use it only inside a verified V1 package, with the path of the run you intend to inspect.

```sh
python3 -IB skills/loopkit/scripts/loopkit.py status "/path/to/run"
```

For the same read in 2.0.0, keep the original workspace and run path. Use the new owner.

```sh
python3 -IB skills/agent-ops/scripts/loopkit.py status "/path/to/run"
```

Compare run ID and generation. If either differs, stop. A successful read authorizes no retry. For an uncertain effect such as an interrupted delivery, inspect the intended destination before any further action.
