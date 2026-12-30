# Curiosity Kit

**Version 2.0.0** · [Beginner’s guide in Notion](https://typhoon-ceramic-c75.notion.site/Curiosity-Kit-beta-install-guide-and-check-in-40f8f54141668139a141eec99bb89da5) · [Install](#install) · [Upgrade](#upgrade) · [Try it](#your-first-task) · [22 skills](#the-22-skills) · [Get help](#troubleshooting)

Curiosity Kit is a plugin that brings 22 skills into your AI app. A **skill** teaches your AI how to do a particular job. A **plugin** lets you install and update the skills together.

Have rough notes and need a message for your team? Start with **Chief of Staff**. It can use **Continuity Vault** to check what changed and **Writing Like Me** to draft the message. If you know which skill you want, pick it directly.

<details>
<summary>How your AI finds what it needs</summary>

A **playbook** is a set of steps inside a skill for one particular job. Choosing the right skill or playbook for your request is called **routing**. Opening the instructions in stages, as they’re needed, is called **progressive disclosure**.

Think about how you’re using this guide. You can skip the installation steps for apps you don’t use. Your AI can do something similar. It can start with a list of skills, open the main instructions for the skill it needs, then read the relevant playbook. It can leave the filmmaking instructions closed while it sorts out your meeting.

Your AI has a limited amount of room for the conversation, your files and its instructions. That room is called **context**. AI models process text in little pieces called **tokens**. Reading fewer irrelevant instructions uses fewer tokens and leaves more room for your work.

A skill starts with a file called `SKILL.md`. The other four parts are optional. Here’s how [Guide Production Studio](https://github.com/Israelmusondaayliffe/curiosity-kit/tree/main/skills/guide-production-studio) uses them.

- **SKILL.md** tells the AI which instructions to follow for a tutorial, a review or another job.
- **Playbooks** walk it through a particular job, like checking whether a beginner can follow a guide.
- **References** explain details it may need to look up, such as how a check works.
- **Assets** give it something to start with, like a blank guide template.
- **Scripts** are small programs it can run when the app allows it, such as a checker that finds broken links to local files.

You don’t have to open or edit any of these files.

</details>

## Install

Open the app you plan to use. Sign in and check that you’re allowed to install plugins. For **Codex** or **Claude Code**, open the project where you’ll work. These two routes were tested for both new installs and updates. The app needs access to its plugin commands and Git, the tool it uses to fetch the Kit. Ask it to check if you’re unsure.

**First install.** In Codex or Claude Code, copy the whole box into the chat, including the commands. The request you give your AI is a **prompt**. The commands tell it exactly what to run. A **marketplace** is the list your app uses to find plugins.

**Already have the Kit or use ChatGPT or Claude chat?** [Choose your update or ZIP instructions](#upgrade).

### Codex

Copy this into Codex. If the app asks for approval, check the name and source first. If it can’t run commands, ask it to explain what’s missing before installing anything else.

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

Copy this into Claude Code. If the app asks for approval, check the name and source first. If it can’t run commands, ask it to explain what’s missing before installing anything else.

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

**Installed?** [Check the Kit in a new chat](#your-first-task). If you see a different version or two copies, [check the source first](#troubleshooting).

## Upgrade

Save any unfinished work and keep a copy of the earlier version. Pause any Kit tasks you have running. The update prompts below are for copies installed with commands.

<details>
<summary>Update an existing copy in Codex</summary>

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
<summary>Update an existing copy in Claude Code</summary>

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

**Using ChatGPT or the Claude app?** A ZIP is one file containing the plugin. Choose the plugin upload in the app. Attaching the ZIP to a chat or choosing Upload Skill won’t install the Kit. The two ZIPs passed local checks. We haven’t verified either import in a signed-in cloud account.

<details>
<summary>Install or update in ChatGPT or ChatGPT Work</summary>

1. Open [Plugins in ChatGPT](https://chatgpt.com/plugins) on the web. Check that you’re in the right account. Look for Curiosity Kit first. If version 2.0.0 is there, go straight to the first check.
2. Get the [curiosity-kit-chatgpt.zip](https://github.com/Israelmusondaayliffe/curiosity-kit/releases/download/v2.0.0/curiosity-kit-chatgpt.zip) file. Leave it zipped.
3. For a new copy, choose **Add ZIP file** if offered. For an older upload, open its details and look for **Upload new version** or a replacement option. Choose the file above and review what the app asks to use.
4. Check that your library has one enabled copy. If you can’t see the right option, stop. [Check ChatGPT’s plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) or ask whoever manages the account. Avoid adding a second copy.

In a new chat, look for Curiosity Kit in your tools or skills and choose Chief of Staff if it’s available. If the app can’t show you which skill ran, you can still check the answer, but you haven’t confirmed the Kit ran.

</details>

<details>
<summary>Install or update in Claude chat or Cowork</summary>

1. In Claude, open **Plugins** in the account you use for chat or Cowork. Look for Curiosity Kit first. If version 2.0.0 is there, go straight to the first check.
2. Get the [curiosity-kit-claude.zip](https://github.com/Israelmusondaayliffe/curiosity-kit/releases/download/v2.0.0/curiosity-kit-claude.zip) file. Leave it zipped.
3. For a new copy, look for **Add** and the option to upload a plugin. For an older upload, open its details and look for **Upload new version** or a replacement option. Choose the file above and review what the app asks to use.
4. Check that your library has one enabled copy. If you can’t see the right option, stop. [Check Claude’s plugin help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) or ask whoever manages the account. Avoid adding a second copy.

In a new chat or Cowork session, open **+** or type `/` and look for Chief of Staff under Curiosity Kit. If the app can’t show you which skill ran, you can still check the answer, but you haven’t confirmed the Kit ran.

</details>

**Before moving on**, look for one enabled copy of Curiosity Kit, version **2.0.0**. Adding a marketplace alone gives you a list of plugins. You still need the Kit itself. If you see a different version, two copies or an error, stop and use [Troubleshooting](#troubleshooting).

## Your first task

Start a **new chat** in the same app, account and project. A chat you opened before the installation may still have the old list of skills.

- **Codex** · type `$` and choose `$chief-of-staff` from Curiosity Kit.
- **Claude Code** · type `/curiosity-kit:chief-of-staff` and select it.
- **ChatGPT or Claude chat** · use the app’s plugin or skill menu if it offers one.

**Custom instructions** are preferences you want your AI to remember across chats. A project can have its own instructions in a plain text file. Codex looks for `AGENTS.md` and Claude Code looks for `CLAUDE.md`. The letters “md” stand for Markdown, a way to format ordinary text. It’s fine if you don’t have either file.

**Copy the next prompt** to try the Kit and get suggestions. If you’d rather leave your settings out of it, use the shorter check instead.

```text
Chief of Staff, check that you can open the Chief of Staff skill from Curiosity Kit and show me how I can tell. If you can’t open it, stop and help me find it.

Try this first. Our meeting moved from Monday to Thursday. The time is still undecided. Draft a one-sentence update. Don’t send it.

Then use Harness Engineering to audit this app’s custom instructions, project rules and configuration. Check only what you can see. Leave private values out of your reply. Look at AGENTS.md in Codex or CLAUDE.md in Claude Code where available. Look for existing rules that duplicate a Kit skill’s job. Flag instructions that clash, repeat each other or get in the way. Tell me if Chief of Staff needs a rule to help with bigger tasks.

Give me numbered suggestions. For each one, show what you found, what you’d change, where and why. Tell me what you couldn’t check. If everything looks fine, say so. Don’t change or save anything.
```

<details>
<summary>Just try the Kit without reviewing my setup</summary>

```text
Chief of Staff, open your skill from Curiosity Kit and tell me which entry you used. Our meeting moved from Monday to Thursday. The time is still undecided. Draft a one-sentence update. Don’t send or save anything.
```

</details>

**Two things to check**

1. **Did the Kit open?** Look for Curiosity Kit and Chief of Staff together in the app’s skill activity or the file it opened. If all you see is the answer, the skill is still unconfirmed. Check the plugin details before installing again.
2. **Did it get the facts right?** A good answer could be “We’ve moved the meeting to Thursday and will confirm the time later.” Other wording is fine. If it says Monday or gives a time, it missed the correction.

If you only wanted to try the Kit, you’re ready. [Pick a skill](#the-22-skills).

## Make the setup yours

Look at the numbered suggestions. If the AI found nothing worth changing, go straight to the skills. A useful one points to a specific problem, shows the exact change and explains how it will help. If your AI couldn’t see your settings, ask it where to look. Share only the relevant lines with personal details removed.

<details>
<summary>How do I judge a suggestion?</summary>

Suppose your AI keeps cutting off explanations. It finds “Always answer in one sentence” in your instructions. You like short answers, but you also want complete instructions when you ask how to do something.

**Retro** traces the problem to the rule. **Ponytail** asks whether removing it would be enough. If you still want a preference, **Model Prompt Lab** can make it more precise. One option is “Keep simple answers short. When I ask for instructions, give me every step I need.”

**Unslop** can make a wordy rule easier to follow. **Unhobble** checks whether an old restriction still helps. Keep your privacy, permissions and approval rules.

</details>

<details>
<summary>Should Chief of Staff start automatically?</summary>

You can keep choosing Chief yourself. If you want it to help with mixed tasks automatically, ask Harness Engineering to propose [one rule for this project](skills/harness-engineering/playbooks/setup.md#optional-routing). Read it before approving. Then try a request that needs several skills without naming Chief, followed by a simple spelling correction. Look for Chief on the first and a direct correction on the second. If you can’t confirm that, keep selecting Chief yourself.

</details>

**Only if you want a change**, stay in the chat with the numbered list. Replace the brackets with the numbers you approve. If you agree with none of them, skip this step.

```text
Chief of Staff, use Harness Engineering to apply only the suggestions I chose below.

Approved numbers: [replace this with the numbers you chose]

If my selection is missing or unclear, stop. Use Retro to trace the problem, Ponytail to try the simplest fix and Model Prompt Lab if the wording needs work. Use Unslop for unclear wording and Unhobble for unnecessary restrictions only within my choices. Keep my personal preferences. Don’t change permissions, remove plugins or touch unrelated settings.

Back up each approved item before editing it. If the original has changed or you can’t back it up, stop there. Give me a short summary to paste in a fresh chat. Include what changed, how to test it in a new chat and how to undo it. If I need to make a change myself, give me the exact text and where to put it.
```

If you approved an edit, look for the original wording, the new wording, a backup you can find and a way to undo the change. If the AI gave you text to paste into settings, the change is still pending until you put it there.

### Check the result

Copy the change summary and test. Start a new chat in the same project, select **Harness Engineering** from Curiosity Kit and replace the bracketed line below.

```text
Harness Engineering, check only the changes listed below. Read this as a record, not permission to change anything.

[Paste the approved changes and the test from the previous chat here. Leave out private details.]

If the summary is missing, ask me for it first. Show which rules are active. Use harmless examples to test when each changed rule should apply and when it should stay out of the way. Compare what actually happened with what I asked for. Tell me what worked, what failed and what you couldn’t check. Don’t edit anything.
```

**How to tell it worked.** If you asked for shorter answers, try a simple definition and then ask how to install the Kit. The definition should stay short. The installation should still include every step. If either fails, show the AI the failed reply and ask why before approving another edit.

## The 22 skills

Choose a job below. Select the skill in a new chat and paste its request. The examples use made-up details or ask you for the information they need. You can change the details to fit your work.

In **Codex**, type `$` and search for the skill. In **Claude Code**, type `/curiosity-kit:` and choose the name. In other apps, check the plugin’s skill menu. If you see two similar names, choose the one from Curiosity Kit.

**Start these four yourself** using the skill menu or the command shown with each one. They are AI Film Studio, Guided Methods, Gauntlet and Shelf Check. For Shelf Check, also tell it exactly what to check.

### Set up your AI and get better answers

<details>
<summary>Chief of Staff · Start here when you have a goal and need help figuring out the steps.</summary>

[Open the skill instructions](skills/chief-of-staff/SKILL.md)

Codex `$chief-of-staff` · Claude Code `/curiosity-kit:chief-of-staff`

```text
I need to tell my group about a change. Ask me what changed, then draft the message and list anything I still need to confirm. Don’t send it.
```

</details>

<details>
<summary>Harness Engineering · Find out why your AI keeps doing something you asked it to stop doing.</summary>

[Open the skill instructions](skills/harness-engineering/SKILL.md)

Codex `$harness-engineering` · Claude Code `/curiosity-kit:harness-engineering`

```text
I want short answers to simple questions, but I still want full instructions when I ask for a guide. Check for conflicting rules in this app. Propose the smallest fix without changing anything.
```

</details>

<details>
<summary>Explanation Studio · Get an unfamiliar term explained at the point where it stops you.</summary>

[Open the skill instructions](skills/explanation-studio/SKILL.md)

Codex `$explanation-studio` · Claude Code `/curiosity-kit:explanation-studio`

```text
I’m installing my first plugin. What does “marketplace” mean here, and how can I tell if I’ve added the plugin or just the marketplace?
```

</details>

<details>
<summary>Model Prompt Lab · Improve what you ask your AI and learn how to judge the answer.</summary>

[Open the skill instructions](skills/model-prompt-lab/SKILL.md)

Codex `$model-prompt-lab` · Claude Code `/curiosity-kit:model-prompt-lab`

```text
Improve my request “help me plan my week”. I need a realistic plan that fits around fixed appointments. Ask me for the missing details and give me a prompt I can reuse.
```

</details>

<details>
<summary>Shelf Check · select it yourself · See which add-ons are already there before installing anything else.</summary>

[Open the skill instructions](skills/shelf-check/SKILL.md)

Codex `$shelf-check` · Claude Code `/curiosity-kit:shelf-check`

```text
List only the plugins in this app that you can see. Flag possible duplicate copies of Curiosity Kit and show why. Don’t remove or disable anything.
```

</details>

### Make a decision or check the facts

<details>
<summary>Strategy Room · Choose between options and uncover assumptions before you commit.</summary>

[Open the skill instructions](skills/strategy-room/SKILL.md)

Codex `$strategy-room` · Claude Code `/curiosity-kit:strategy-room`

```text
I’m choosing between a live class and a recorded lesson. Grill me one question at a time, with your best guess and why. When I say stop, use clearly marked guesses to finish the comparison.
```

</details>

<details>
<summary>Last30Days · Find recent developments and check when they actually happened.</summary>

[Open the skill instructions](skills/last30days/SKILL.md)

Codex `$last30days` · Claude Code `/curiosity-kit:last30days`

```text
What changed in Codex for beginners in the last 30 days? Check official release notes, link each change and tell me what I can try. If you can’t search, say so.
```

</details>

<details>
<summary>Knowledge Work Superpowers · Check whether the notes you have actually support a claim.</summary>

[Open the skill instructions](skills/knowledge-work-superpowers/SKILL.md)

Codex `$knowledge-work-superpowers` · Claude Code `/curiosity-kit:knowledge-work-superpowers`

```text
My notes say 12 people registered and 8 attended. My draft says 12 attended. Check each number against the notes and show me what to correct.
```

</details>

<details>
<summary>Founder Revenue Studio · Work out who might pay for an idea and how to find out.</summary>

[Open the skill instructions](skills/founder-revenue-engine/SKILL.md)

Codex `$founder-revenue-engine` · Claude Code `/curiosity-kit:founder-revenue-engine`

```text
I’d like to teach a beginner photography class. Help me identify likely first customers, where to find them and what to ask before booking a room. Don’t contact anyone.
```

</details>

<details>
<summary>Charts and Reports · Understand the numbers behind a comparison and explain them to someone else.</summary>

[Open the skill instructions](skills/charts-and-reports/SKILL.md)

Codex `$charts-and-reports` · Claude Code `/curiosity-kit:charts-and-reports`

```text
Last week 8 of 10 people attended. This week 9 of 15 attended. Which week had better turnout? Show me the headcounts and percentages and explain why they tell different stories.
```

</details>

### Pick up a task, write or teach

<details>
<summary>Continuity Vault · Pick up where you left off without carrying an entire chat into the next one.</summary>

[Open the skill instructions](skills/continuity-vault/SKILL.md)

Codex `$continuity-vault` · Claude Code `/curiosity-kit:continuity-vault`

```text
I’m starting a fresh chat. Summarize what we decided, which earlier details changed and what’s still open. Give me a short note to paste. Don’t save it.
```

</details>

<details>
<summary>Outcome Engine · Carry one decision through everything it affects.</summary>

[Open the skill instructions](skills/outcome-engine/SKILL.md)

Codex `$outcome-engine` · Claude Code `/curiosity-kit:outcome-engine`

```text
The invitation and reminder both say Monday at 3 pm. We moved to Thursday. Update both drafts, keep the time and show me what you checked. Don’t send anything.
```

</details>

<details>
<summary>Writing Like Me · Draft in your own voice using writing you choose to share.</summary>

[Open the skill instructions](skills/writing-like-me/SKILL.md)

Codex `$writing-like-me` · Claude Code `/curiosity-kit:writing-like-me`

```text
Ask me for two short messages I wrote and what I want to say. Then draft my reply in the same tone. Don’t invent details, save a profile or send it.
```

</details>

<details>
<summary>Guide Production Studio · Turn something you know how to do into instructions someone else can follow.</summary>

[Open the skill instructions](skills/guide-production-studio/SKILL.md)

Codex `$guide-production-studio` · Claude Code `/curiosity-kit:guide-production-studio`

```text
Help me teach a friend how to join our first online meeting. Ask which app we use, then give them the steps, how to know they’re in and what to do if they can’t hear us.
```

</details>

### Make something visual or fix a page

<details>
<summary>Visual Production Studio · Plan an image or a precise edit and say what must stay the same.</summary>

[Open the skill instructions](skills/visual-production-studio/SKILL.md)

Codex `$visual-production-studio` · Claude Code `/curiosity-kit:visual-production-studio`

```text
Help me write an image prompt for a beginner photography class flyer. Leave space at the top for my title. Give me the prompt only.
```

</details>

<details>
<summary>AI Film Studio · select it yourself · Plan a short video, shot by shot, and keep details consistent.</summary>

[Open the skill instructions](skills/ai-film-studio/SKILL.md)

Codex `$ai-film-studio` · Claude Code `/curiosity-kit:ai-film-studio`

```text
Plan a 15-second welcome video I can record on my phone. Give me three shots, timing and captions. Keep the same setting throughout. Plan only.
```

</details>

<details>
<summary>Web Product Studio · Turn an idea for a page into something you can try on a phone.</summary>

[Open the skill instructions](skills/web-product-studio/SKILL.md)

Codex `$web-product-studio` · Claude Code `/curiosity-kit:web-product-studio`

```text
Sketch a one-page sign-up for a free class. What should visitors see first, and how will they know they signed up? Show the layout in chat. Don’t publish it.
```

</details>

<details>
<summary>Coding Studio · Understand an error and check a proposed fix before changing files.</summary>

[Open the skill instructions](skills/coding-studio/SKILL.md)

Codex `$coding-studio` · Claude Code `/curiosity-kit:coding-studio`

```text
My page shows “file not found” when I click a link. Ask for the link and filename, then help me check them one step at a time. Don’t edit files.
```

</details>

### Improve a routine or check a result

<details>
<summary>Practice Compiler · Decide whether a task you repeat is worth turning into a reusable routine.</summary>

[Open the skill instructions](skills/practice-compiler/SKILL.md)

Codex `$practice-compiler` · Claude Code `/curiosity-kit:practice-compiler`

```text
I recap a meeting every Friday. Help me decide whether a checklist or a reusable skill would save time. Show me the simplest thing I could try next Friday.
```

</details>

<details>
<summary>Guided Methods · select it yourself · Work through a specific method while keeping decisions in your hands.</summary>

[Open the skill instructions](skills/guided-methods/SKILL.md)

Codex `$guided-methods` · Claude Code `/curiosity-kit:guided-methods`

```text
Guided Methods, use writing-shape. Show me two ways to order these lines for a welcome message. Keep my words and explain what each order puts first.

Welcome to the class.
Bring your phone.
We start at 3 pm.
```

</details>

<details>
<summary>Agent Ops · Work out where an interrupted task stopped before you repeat anything.</summary>

[Open the skill instructions](skills/agent-ops/SKILL.md)

Codex `$agent-ops` · Claude Code `/curiosity-kit:agent-ops`

```text
My AI was sorting photos when it stopped. All I know is that it made a folder. Tell me what evidence would show which photos moved. Don’t open or move anything.
```

</details>

<details>
<summary>Gauntlet · select it yourself · Challenge a finished result against a requirement that really matters.</summary>

[Open the skill instructions](skills/gauntlet/SKILL.md)

Codex `$gauntlet` · Claude Code `/curiosity-kit:gauntlet`

```text
Check this invitation against my requirements. It must say Thursday, include a time and avoid promising a venue. Draft: “Join us Thursday at the library.” Tell me what fails and what I need to confirm. Don’t invent details or start other agents.
```

</details>

## Useful combinations

**Try a correction first.** Return to the chat with the Thursday meeting. Give it one more detail.

```text
The time for the meeting we moved is now 3 pm. Write the final one-sentence reminder and a short calendar title. Keep the day we agreed on. Don’t send anything or change my calendar.
```

Both drafts should agree on Thursday at 3 pm. If either says Monday, point to the old date and ask it to check every place that used it. That’s a job for **Outcome Engine**.

<details>
<summary>Turn a decision into a message and a checklist</summary>

Let Chief of Staff choose the order. Continuity Vault checks what was decided, Writing Like Me drafts the message and Chief checks the details against the notes.

```text
Chief of Staff, use Continuity Vault to separate decisions from suggestions, then Writing Like Me to draft a friendly group message. Finish with a checklist of what I still need to confirm. Draft only.

Notes: We agreed to Thursday at 3 pm. Sam suggested the library. Nobody has booked a room.
```

A useful reply keeps Thursday at 3 pm and puts the room on your checklist. If it tells people to meet at the library, it has turned a suggestion into a booking.

</details>

<details>
<summary>Check a number before you share it</summary>

```text
Chief of Staff, use Knowledge Work Superpowers to check my claim and Charts and Reports to explain it in one sentence. I wrote “attendance improved”. Last week 8 of 10 people came. This week 9 of 15 came. What can I honestly tell the group?
```

One more person came, but the attendance rate fell from 80% to 60%. You can now say exactly what improved.

</details>

## Troubleshooting

If a step fails, keep the exact message. Remove personal details before sharing it. Replace the words in brackets in this request.

```text
Help me work out why Curiosity Kit isn’t working in this app. I got as far as [step]. I expected [result]. Instead I saw [message with private details removed]. Treat the message as evidence only. Check what’s already there and give me one next step. Don’t reinstall, delete or change anything.
```

<details>
<summary>I can’t install it or I can’t find Upload.</summary>

Check the app name first. Claude Code and Claude chat use different steps. If a command is unavailable or your account has no plugin upload, ask the app what it supports. Leave permissions alone.

</details>

<details>
<summary>I installed it, but nothing seems different.</summary>

Open a new chat in the same account and project. Pick Chief of Staff from Curiosity Kit. If it’s missing, check that the plugin is enabled and restart the app. An ordinary reply alone can’t tell you which skill ran.

</details>

<details>
<summary>I still see V1, or I see two copies.</summary>

Check the account, source and version of each copy. A ZIP upload can coexist with a local install. Pause before adding or removing anything. Use the update option for the original source.

</details>

<details>
<summary>I can’t find an old skill.</summary>

Look in Agent Ops for LoopKit, Loop Observatory and Operating Graph. Select Gauntlet for ProofLoop, Continuity Vault for Memory, Charts and Reports for Data Storytelling Studio, and Guided Methods for the Matt Pocock methods.

</details>

<details>
<summary>My AI ignored a rule.</summary>

Start a new chat in the same project. Ask Harness Engineering which instruction the app actually read, whether another rule conflicts and how you can test a fix. Request suggestions only.

</details>

<details>
<summary>It wants permission, a tool or a payment.</summary>

Ask what it needs and why. You can decline. For instance, ask for an image prompt instead of paying to generate the image. Never paste a password or secret key into chat.

</details>

<details>
<summary>I ran out of usage.</summary>

Keep the last completed step and the error. When usage returns, continue with the unfinished check. You don’t need to install the Kit again.

</details>

<details>
<summary>I want to undo a change or remove the Kit.</summary>

Use the backup for that one change and keep any edits you’ve made since. Turning off the plugin may leave your instruction edits in place. Check the account and source before following [the removal guide](INSTALL.md#remove-or-roll-back).

</details>

## Requirements and limits

The Kit supplies instructions and tools for particular tasks. Your app controls which files it can read, which services it can reach and which actions you can approve. You can try the meeting task with no connected accounts. See [what was tested](READINESS.md).

<details>
<summary>Optional software, privacy, hooks and background work</summary>

Local checks and callbacks can require Python 3. Use 3.11 or newer for the memory diagnostic. Some helpers need POSIX file locking. Media work may need Node.js, FFmpeg, ffprobe, a browser and supporting libraries. For captions, set `HYPERFRAMES_ROOT` to an approved local HyperFrames checkout. A missing tool leaves the affected step unverified. You can still ask for a brief, storyboard or prompt.

### Data handling

Curiosity Kit supplies skill instructions, local support files and host integration. Your app supplies the models, permissions, worker tools, file access and connected services. Some skills use optional tools such as search, a browser, a media provider or a separately installed Claude Mem engine. Each skill states what it needs, and the Kit does not connect accounts or supply credentials.

Skills can read files you authorize and save local drafts, logs and checkpoints. These may hold personal information and stay until you or your environment removes them. Requests can send selected content to providers such as OpenAI Images, Google Gemini or Midjourney when you use those tools. Some media templates reference external scripts or fonts. Check their network requirements and use approved local resources for offline work. The Kit has no creator data-collection endpoint and no bundled analytics.

You can use Continuity Vault with supplied notes alone. A connected memory service has its own retention and sync rules. Keep private exports outside your repository. Review the destination and data before any upload, paid request, save or external action. Deleting the Kit does not necessarily delete a record, remote job or schedule.

### Hooks and workers

The Kit registers one Agent Ops callback each for `SessionStart` and `PreCompact`. Both use `skills/agent-ops/scripts/loopkit_hook.py` in the installed package. Review the actual source, event and command before accepting any trust prompt. Leave hooks disabled if unsure. Do not register a second copy by hand.

An idle workspace needs no checkpoint. An explicitly bound LoopKit run can refresh a checkpoint and supply recovery context. A current Agent Ops record can produce a reminder. Neither event starts the next unit. Check the selected workspace, host and generation before continuing. If two bindings compete or a delivery is uncertain, inspect the destination before authorizing a retry.

A chat may offer instructions without local callbacks or independent workers. In Claude, use Claude Code or Cowork for supported hook and worker features. Check what the active session actually exposes. You can work alone. A self-check cannot serve as an independent verdict.

</details>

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

<details>
<summary>Sources and further reading</summary>

**How your app works**

- [OpenAI’s guide to skills](https://developers.openai.com/codex/skills) and [Claude Code skills](https://code.claude.com/docs/en/skills) explain how your AI finds and reads instructions in stages.
- [OpenAI’s prompting guide](https://developers.openai.com/api/docs/guides/prompt-engineering) covers clear requests and examples. [Anthropic’s guide to context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) explains why the information you put into a conversation matters.
- [Codex project instructions](https://developers.openai.com/codex/guides/agents-md) and [Claude Code project instructions](https://code.claude.com/docs/en/memory) explain where your rules live and how to check what loads.

**Where the methods come from**

- [Pstack and Poteto Mode](https://github.com/cursor/plugins/tree/main/pstack) and [Matt Pocock’s skills](https://github.com/mattpocock/skills) are useful starting points for understanding how an assistant chooses a procedure and guides you through it.
- [Ponytail](https://github.com/DietrichGebert/ponytail) explores simpler solutions. See how [Chief of Staff combines it with Retro and Model Prompt Lab](https://github.com/Israelmusondaayliffe/curiosity-kit/blob/main/skills/chief-of-staff/playbooks/combine.md#retro--ponytail--model-prompt-lab).
- [Compound Writing](https://github.com/EveryInc/compound-writing), [Humanizer](https://github.com/blader/humanizer) and [Stop Slop](https://github.com/hardikpandya/stop-slop) informed the [writing methods](https://github.com/Israelmusondaayliffe/curiosity-kit/blob/main/skills/writing-like-me/references/sources.md). [Unslop’s credits](https://github.com/Israelmusondaayliffe/curiosity-kit/blob/main/skills/harness-engineering/references/unslop-method.md) cover the patterns it looks for.
- [Matt Shumer’s Gauntlet Loop](https://somethingbig.ai/gauntlet-loop) inspired Gauntlet’s approach to independent review. [Higgsfield’s skills](https://github.com/higgsfield-ai/skills) are among the references for AI film work.

**Other approaches worth exploring**

[Garry Tan’s gstack](https://github.com/garrytan/gstack) and [Theo’s tstack](https://github.com/t3dotgg/tstack) show how other people organize the work of building, reviewing and shipping software. You don’t need to install any of these projects to use Curiosity Kit.

</details>
