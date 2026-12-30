# Curiosity Kit

**Version 2.0.0** · [Install](#install) · [Update from V1](#upgrade) · [Check your installation](#your-first-task) · [Find a skill](#the-22-skills) · [Troubleshooting](#troubleshooting)

Curiosity Kit is a plugin for research, writing, design, coding and more. A **skill** gives your AI instructions for one kind of work. The **plugin** brings 22 skills together so you can install and update them in one go.

Start with **Chief of Staff** if you know what you want to accomplish and need help choosing skills. Pick a specialist directly when you know which one you need.

- **New to plugins?** [Follow the installation guide](https://typhoon-ceramic-c75.notion.site/Curiosity-Kit-beta-install-guide-and-check-in-40f8f54141668139a141eec99bb89da5) for the basics, app-specific setup and an optional review of your AI’s instructions.
- **Already set up?** [Try the 28 office-hours lessons](https://typhoon-ceramic-c75.notion.site/Curiosity-Kit-Lessons-41d8f541416681b6b6a7d1ae9f7db802) for practical help with prompts, files, long chats and usage.

## Install

Choose **one** option for the app you already use. A marketplace is the list of plugins that app can install. If the Kit is installed, [update the existing copy](#upgrade).

For Codex or Claude Code, copy the entire box into that app’s chat. It includes the commands. Check the source before approving installation. Leave your settings alone if the app reports missing access.

### Codex

```text
Hey Codex, install Curiosity Kit 2.0.0 for me. Keep my other plugins and personal settings intact.

Check this app first.
codex plugin list
codex plugin marketplace list

If it’s already installed, report the version and stop. Skip the marketplace add command if this exact source is already registered. Stop on a conflict, missing access or error and tell me what to do next.

codex plugin marketplace add https://github.com/Israelmusondaayliffe/curiosity-kit
codex plugin add curiosity-kit@curiosity-kit
codex plugin list

Show me whether there’s one enabled copy at 2.0.0. If you can’t check, say so.
```

### Claude Code

```text
Hey Claude Code, install Curiosity Kit 2.0.0 for me. Keep my other plugins and personal settings intact.

Check this app first.
claude plugin list
claude plugin marketplace list

If it’s already installed, report the version and stop. Skip the marketplace add command if this exact source is already registered. Stop on a conflict, missing access or error and tell me what to do next.

claude plugin marketplace add Israelmusondaayliffe/curiosity-kit
claude plugin install curiosity-kit@curiosity-kit
claude plugin list

Show me whether there’s one enabled copy at 2.0.0. If you can’t check, say so.
```

### ChatGPT and Claude chat

If your account offers plugin imports, open **Plugins** and check your library first. Choose the ZIP for your app and keep it zipped. Attaching it to a chat won’t install it.

- **ChatGPT** · [ChatGPT ZIP](https://github.com/Israelmusondaayliffe/curiosity-kit/releases/download/v2.0.0/curiosity-kit-chatgpt.zip) · [Import steps](INSTALL.md#chatgpt-work)
- **Claude chat or Cowork** · [Claude ZIP](https://github.com/Israelmusondaayliffe/curiosity-kit/releases/download/v2.0.0/curiosity-kit-claude.zip) · [Import steps](INSTALL.md#claude-app--cowork)

[Local installation and upgrades were tested](READINESS.md) in Codex and Claude Code. Both ZIPs passed local checks. Imports into signed-in cloud accounts remain unverified.

## Your first task

Look for one enabled copy of **Curiosity Kit 2.0.0**. Start a fresh chat in the same account and project. Choose `$chief-of-staff` in Codex or `/curiosity-kit:chief-of-staff` in Claude Code. In other apps, use the skill menu if available.

```text
Chief of Staff, check whether you can open your installed skill from Curiosity Kit in this chat. Show me where I can see that it opened. If you can’t confirm it, tell me what’s missing. Don’t change anything.
```

Look for activity showing that Chief of Staff opened from Curiosity Kit. A plugin listing confirms availability. An answer alone can’t tell you which skill ran.

**Next**, [pick a skill](#the-22-skills) or use steps 4 and 5 in the [setup guide](https://typhoon-ceramic-c75.notion.site/Curiosity-Kit-beta-install-guide-and-check-in-40f8f54141668139a141eec99bb89da5) to review your instructions, approve selected changes and test them. [Automatic routing](skills/harness-engineering/playbooks/setup.md#optional-routing) is optional.

## Upgrade

Save your work and keep a copy of the previous version before updating. Pause running Kit tasks. Use the same source you used to install the Kit.

<details>
<summary>Update in Codex</summary>

```text
Hey Codex, update my existing copy of Curiosity Kit to 2.0.0. Keep my other plugins and personal settings intact.

Check this app first.
codex plugin list
codex plugin marketplace list

Only update one older copy from https://github.com/Israelmusondaayliffe/curiosity-kit. If it’s current, just verify it. Stop if it’s missing, came from a ZIP, has unfinished work or anything fails. Tell me the next step.

codex plugin marketplace upgrade curiosity-kit
codex plugin add curiosity-kit@curiosity-kit
codex plugin list

Show me whether there’s one enabled copy at 2.0.0. If you can’t check, say so.
```

</details>

<details>
<summary>Update in Claude Code</summary>

```text
Hey Claude Code, update my existing copy of Curiosity Kit to 2.0.0. Keep my other plugins and personal settings intact.

Check this app first.
claude plugin list
claude plugin marketplace list

Only update one older copy from Israelmusondaayliffe/curiosity-kit. If it’s current, just verify it. Stop if it’s missing, came from a ZIP, has unfinished work or anything fails. Tell me the next step.

claude plugin marketplace update curiosity-kit
claude plugin update curiosity-kit@curiosity-kit
claude plugin list

Show me whether there’s one enabled copy at 2.0.0. If you can’t check, say so.
```

</details>

For ZIP installs, choose the [matching file](#chatgpt-and-claude-chat) and the existing plugin’s update option. If you can’t replace the old copy, stop before adding another. [Check the installation](#your-first-task) before resuming work.

<details>
<summary>Where did the V1 skills go?</summary>

- **Agent Ops** includes [LoopKit](skills/agent-ops/playbooks/checkpoints.md), [Loop Observatory](skills/agent-ops/playbooks/observatory.md) and [Operating Graph](skills/agent-ops/playbooks/graph.md).
- **Gauntlet** includes [ProofLoop](skills/gauntlet/playbooks/proofloop.md).
- For Memory choose **Continuity Vault**. For Data Storytelling Studio choose **Charts and Reports**. For the Matt Pocock methods choose **Guided Methods**.

[Check old scripts and saved work before resuming](INSTALL.md#automation-callers).

</details>

## The 22 skills

The links open each skill’s instructions. To **use** a skill, select its command in your app and describe what you want. See step 6 of the [Notion guide](https://typhoon-ceramic-c75.notion.site/Curiosity-Kit-beta-install-guide-and-check-in-40f8f54141668139a141eec99bb89da5) for a copyable prompt for each skill.

**Start these four yourself** using your app’s skill menu or the command below. AI Film Studio, Gauntlet, Guided Methods and Shelf Check require direct selection. For Shelf Check, specify what to inspect.

### Set up your AI and get better answers

- **[Chief of Staff](skills/chief-of-staff/SKILL.md)** · Bring several skills together when you know what you want to achieve.<br>
  Codex `$chief-of-staff` · Claude Code `/curiosity-kit:chief-of-staff`
- **[Harness Engineering](skills/harness-engineering/SKILL.md)** · Find the rule behind an unwanted habit and propose a fix.<br>
  Codex `$harness-engineering` · Claude Code `/curiosity-kit:harness-engineering`
- **[Explanation Studio](skills/explanation-studio/SKILL.md)** · Make sense of an unfamiliar word, instruction or error.<br>
  Codex `$explanation-studio` · Claude Code `/curiosity-kit:explanation-studio`
- **[Model Prompt Lab](skills/model-prompt-lab/SKILL.md)** · Turn a request that keeps missing the mark into one you can reuse.<br>
  Codex `$model-prompt-lab` · Claude Code `/curiosity-kit:model-prompt-lab`
- **[Shelf Check](skills/shelf-check/SKILL.md)** · Identify installed add-ons and possible duplicates.<br>
  Codex `$shelf-check` · Claude Code `/curiosity-kit:shelf-check`

### Make a decision or check the facts

- **[Strategy Room](skills/strategy-room/SKILL.md)** · Choose between options when the trade-offs are unclear.<br>
  Codex `$strategy-room` · Claude Code `/curiosity-kit:strategy-room`
- **[Last30Days](skills/last30days/SKILL.md)** · Find recent changes and trace each one to its source.<br>
  Codex `$last30days` · Claude Code `/curiosity-kit:last30days`
- **[Knowledge Work Superpowers](skills/knowledge-work-superpowers/SKILL.md)** · See which claims your sources actually support.<br>
  Codex `$knowledge-work-superpowers` · Claude Code `/curiosity-kit:knowledge-work-superpowers`
- **[Founder Revenue Studio](skills/founder-revenue-engine/SKILL.md)** · Find potential first customers and ways to test whether they’ll pay.<br>
  Codex `$founder-revenue-engine` · Claude Code `/curiosity-kit:founder-revenue-engine`
- **[Charts and Reports](skills/charts-and-reports/SKILL.md)** · Turn numbers into a comparison you can explain.<br>
  Codex `$charts-and-reports` · Claude Code `/curiosity-kit:charts-and-reports`

### Pick up a task, write or teach

- **[Continuity Vault](skills/continuity-vault/SKILL.md)** · Carry the decisions and unfinished work from a long chat into a new one.<br>
  Codex `$continuity-vault` · Claude Code `/curiosity-kit:continuity-vault`
- **[Outcome Engine](skills/outcome-engine/SKILL.md)** · Carry a correction through all the places it affects.<br>
  Codex `$outcome-engine` · Claude Code `/curiosity-kit:outcome-engine`
- **[Writing Like Me](skills/writing-like-me/SKILL.md)** · Write a draft using your own words and tone as a guide.<br>
  Codex `$writing-like-me` · Claude Code `/curiosity-kit:writing-like-me`
- **[Guide Production Studio](skills/guide-production-studio/SKILL.md)** · Turn a process you know into instructions a newcomer can follow.<br>
  Codex `$guide-production-studio` · Claude Code `/curiosity-kit:guide-production-studio`

### Make something visual or fix a page

- **[Visual Production Studio](skills/visual-production-studio/SKILL.md)** · Plan an image or specify what must stay unchanged in an edit.<br>
  Codex `$visual-production-studio` · Claude Code `/curiosity-kit:visual-production-studio`
- **[AI Film Studio](skills/ai-film-studio/SKILL.md)** · Plan a video and keep people, places and props consistent.<br>
  Codex `$ai-film-studio` · Claude Code `/curiosity-kit:ai-film-studio`
- **[Web Product Studio](skills/web-product-studio/SKILL.md)** · Design or improve a page around what a visitor needs to do.<br>
  Codex `$web-product-studio` · Claude Code `/curiosity-kit:web-product-studio`
- **[Coding Studio](skills/coding-studio/SKILL.md)** · Understand a software problem and narrow down what caused it.<br>
  Codex `$coding-studio` · Claude Code `/curiosity-kit:coding-studio`

### Improve a routine or check a result

- **[Practice Compiler](skills/practice-compiler/SKILL.md)** · Decide whether a repeated task needs a checklist, a template or a skill.<br>
  Codex `$practice-compiler` · Claude Code `/curiosity-kit:practice-compiler`
- **[Guided Methods](skills/guided-methods/SKILL.md)** · Use a named method while keeping the decisions in your hands.<br>
  Codex `$guided-methods` · Claude Code `/curiosity-kit:guided-methods`
- **[Agent Ops](skills/agent-ops/SKILL.md)** · Keep track of work split into steps, especially after an interruption.<br>
  Codex `$agent-ops` · Claude Code `/curiosity-kit:agent-ops`
- **[Gauntlet](skills/gauntlet/SKILL.md)** · Challenge an important result against the criteria you set.<br>
  Codex `$gauntlet` · Claude Code `/curiosity-kit:gauntlet`

## Troubleshooting

- **Can’t find the Kit?** Check the account and plugin version, then open a new chat. Don’t reinstall until you’ve checked for an existing copy.
- **No upload option?** Your account may not support it. Uploading a single skill is different from importing a plugin.
- **Two versions or a failed command?** [Check the source and follow the recovery steps](INSTALL.md#troubleshooting) before you retry. Remove private details from any error you share.

## Requirements and limits

Codex and Claude Code need plugin commands, Git and access to this repository. Your app controls which files and tools your AI can use. Installation alone doesn’t connect other services, set up backups or authorize changes to your instructions.

[Optional tools and requirements](INSTALL.md#requirements-and-limits) · [How data is handled](INSTALL.md#data-handling) · [Automatic actions and workers](INSTALL.md#hooks-and-workers) · [What was tested](READINESS.md)

## Remove or roll back

[Disable, remove or restore the Kit](INSTALL.md#remove-or-roll-back) using the same app and source. Save unfinished work first. If you approved changes to your instructions, use their backup to undo just those changes.

## Build and contribute

<details>
<summary>Contributor instructions and package checks</summary>

Make changes in `skills/` and `adapters/`. Keep one source for each method. The builder generates full packages and standalone test fixtures, then writes reproducible ZIPs. Run from the repository root in an isolated checkout with Python 3 and Node.js.

```sh
python3 -B build/package.py --out build/out --zips downloads
diff -qr build/out/codex/curiosity-kit plugins/codex/curiosity-kit
diff -qr build/out/claude-code/curiosity-kit plugins/claude-code/curiosity-kit
python3 -B -m unittest discover -s build -p 'test_*.py' -v
```

A difference means the committed copy is stale. Review the generated changes and update both committed payloads from the same source before distribution. Keep test packages out of the release. See [contributor notes](AGENTS.md) and [package checks](.github/workflows/package.yml).

</details>

## Credits and licenses

Original contributions use the [MIT license](LICENSE). The Kit draws on Pstack and Poteto Mode, Matt Pocock, Emil’s design guidance and the contributors identified in the notices. Keep all applicable third-party notices, attribution and source terms, including Apache, CC BY-SA, font and vendor terms. Check asset-specific rights before using or redistributing media.

[Sources and influences](https://typhoon-ceramic-c75.notion.site/Curiosity-Kit-beta-install-guide-and-check-in-40f8f54141668139a141eec99bb89da5) are in the guide’s “Learn more” section.
