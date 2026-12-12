# Install and start using Curiosity Kit

Curiosity Kit gives your AI 26 methods for research, writing, decisions, software, websites, creative work and finishing projects. Start with Chief of Staff, or choose a specialist directly. You do not need to memorise the catalog.

We recommend **ChatGPT Work, Codex or Claude Code** for work that needs files, scripts and tools. The Claude app also accepts plugins; use its Cowork workspace for heavier tasks. The Kit works across models, but each task still needs an app with the right tools and permissions. Ordinary chat is not our recommended setup for the full Kit.

Ask the AI in your chosen app to install the Kit. It handles fetching the package, running commands or installing the ZIP, and checking the result. If a step requires your own approval or a control it cannot operate, it should explain that step and guide you through it.

## Pick your app

| App | What the AI uses |
| --- | --- |
| Claude Code | Marketplace and plugin commands |
| Codex | Marketplace and plugin commands |
| ChatGPT Work | The Work ZIP from this repository |
| Claude app / Cowork | The Claude ZIP from this repository |

Paste the message for your app below.

## Claude Code

Open Claude Code and paste:

```text
Install Curiosity Kit from its official repository. Run:

claude plugin marketplace add Israelmusondaayliffe/curiosity-kit
claude plugin install curiosity-kit@curiosity-kit

Then run claude plugin list and confirm the installed version and enabled state. Preserve my other plugins and settings. If a command fails, explain the actual error and help me resolve it. Tell me when to open a fresh session.
```

Review any permission request before approving it. You should see `curiosity-kit@curiosity-kit` installed and enabled. Open a fresh session, select `/curiosity-kit:chief-of-staff`, then try the check below.

## Codex

Open Codex and paste:

```text
Install Curiosity Kit from its official repository. Run:

codex plugin marketplace add https://github.com/Israelmusondaayliffe/curiosity-kit
codex plugin add curiosity-kit@curiosity-kit

Then run codex plugin list and confirm the installed version and enabled state. Preserve my other plugins and settings. If a command fails, explain the actual error and help me resolve it. Tell me when to open a fresh session.
```

Review any permission request before approving it. You should see `curiosity-kit@curiosity-kit` in the installed plugin list. Open a fresh session and select Chief of Staff from the installed skill catalog.

If you already have the repository, open its root directory. Run `claude plugin marketplace add ./` in Claude Code or `codex plugin marketplace add ./` in Codex, then run the corresponding plugin installation command above.

There are 26 packaged skills. Codex may list only 21 for automatic selection: AI Film Studio, Gauntlet, Operating Graph, ProofLoop and the Matt method library require explicit selection. Review hooks separately through the host's controls. Trusting a hook permits it to run; it does not prove that it ran successfully.

## ChatGPT Work

Open a Work chat and paste:

```text
Install Curiosity Kit for me from https://github.com/Israelmusondaayliffe/curiosity-kit. Read its install instructions, fetch the Work plugin ZIP from the repository, and install it in this app. Preserve my existing plugins and settings. Check that Curiosity Kit is installed and enabled, then help me verify that its Chief of Staff skill loads. If a step requires my approval or a click you cannot do, explain exactly what I need to do and continue afterward.
```

The package is [curiosity-kit-chatgpt.zip](https://raw.githubusercontent.com/Israelmusondaayliffe/curiosity-kit/main/downloads/curiosity-kit-chatgpt.zip). The AI can fetch it directly; you do not need to download it before asking.

If the AI needs you to complete an upload, it should guide you through the controls available in your account. In a personal account, open **Plugins** in ChatGPT on the web or in the ChatGPT desktop app, choose **Add**, then **Upload plugin archive**. Eligible workspace owners and administrators can use **Admin console > select workspace > Plugins > Add > Upload plugin**. Access varies by account, workspace and role. See [OpenAI's upload guidance](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

You should end with Curiosity Kit installed and selected in a fresh Work chat. A downloaded file or chat attachment alone does not establish installation. Use the check below to confirm skill loading.

## Claude app / Cowork

Open Claude, preferably a Cowork task for workspace access, and paste:

```text
Install Curiosity Kit for me from https://github.com/Israelmusondaayliffe/curiosity-kit. Read its install instructions, fetch the Claude plugin ZIP from the repository, and install it in this app. Preserve my existing plugins and settings. Check that Curiosity Kit is installed and enabled, then help me verify that its Chief of Staff skill loads. If a step requires my approval or a click you cannot do, explain exactly what I need to do and continue afterward.
```

The package is [curiosity-kit-claude.zip](https://raw.githubusercontent.com/Israelmusondaayliffe/curiosity-kit/main/downloads/curiosity-kit-claude.zip). The AI can fetch it directly. If it needs you to complete the upload, the custom-plugin controls are under **Customize > Plugins** on supported paid plans. A repository alternative is **Plugins > Add > Add marketplace > Add from a repository** with `Israelmusondaayliffe/curiosity-kit`; organisation policies may restrict sources.

You should end with Curiosity Kit installed and Chief of Staff available in a fresh session. Claude chat supports skill instructions, while hooks and sub-agents require Cowork or Claude Code. Supported account-installed plugins can sync to Claude Code; check the actual Code session before relying on that. See [Anthropic's plugin guidance](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).

## Update to a new version

Version 0.1.5 carries the December 12, 2026 changes. An installation made before that date shows version 0.1.4. Paste the message for your app.

Claude Code:

```text
Update Curiosity Kit. Run:

claude plugin marketplace update curiosity-kit
claude plugin update curiosity-kit@curiosity-kit

Then run claude plugin list and confirm the new version. If it still shows the old version, uninstall the plugin and install it again from the same marketplace. Preserve my other plugins and settings. Tell me when to open a fresh session.
```

Codex:

```text
Update Curiosity Kit. Run:

codex plugin marketplace upgrade curiosity-kit
codex plugin add curiosity-kit@curiosity-kit

Then run codex plugin list and confirm the new version. If it still shows the old version, remove the plugin and add it again from the same marketplace. Preserve my other plugins and settings. Tell me when to open a fresh session.
```

ChatGPT Work and the Claude app: replace the uploaded plugin with the current ZIP from this repository. Use **Upload new version** on the plugin's edit page where your app offers it. Otherwise uninstall and delete the old plugin, then upload the new ZIP, so only one copy remains. A repository marketplace in the Claude app updates from its source; check its version after syncing.

## Ask the AI for help

If any route stalls, paste:

```text
Help me install Curiosity Kit from https://github.com/Israelmusondaayliffe/curiosity-kit in this app. Read its README and check the installation options actually available here. Do the steps you can, and guide me through any clicks I must do. Preserve my existing setup. Verify the installed plugin and loaded skills before saying it is ready. Explain any missing tool or permission in plain language.
```

## Check it, then do one useful task

First check the installed plugin list. In a fresh session, select Chief of Staff and ask:

```text
Use the installed Curiosity Kit Chief of Staff skill. Open its instructions and tell me which installed entry you loaded. Then turn these notes into three action items: choose a topic, draft a one-page outline, and review the outline on Friday. Keep the deadline exact and save a draft if this app supports files. Explain any tool limitation you encounter.
```

Check that the app actually loads the installed skill and produces the requested work. Naming skills from memory or from this README is not proof of installation. A successful small task proves that route works for that task, not that every provider or workflow is ready.

For your next task, give the desired result, source material, constraints and permission to make any necessary changes. Ask the AI to explain unfamiliar steps as it goes.

## Quick fixes

- **I cannot see the skill.** Check that the plugin is installed and enabled, then open a fresh session. Use the exact installed namespace `curiosity-kit`.
- **A command failed.** Give the AI the error and ask it to diagnose that error. Do not paste passwords or tokens.
- **A tool is missing.** Memory needs a separately installed Claude Mem engine. Browser checks need a browser. Image or video generation needs an available provider. Installation does not supply those services.
- **A hook did not run.** Check its registration, trust and execution in that host. Cloud and local behavior can differ; see the [hook limits](README.md#cloud-and-hooks).
- **I have an older manually uploaded ZIP.** Use **Upload new version** on the plugin's edit page when available, or uninstall and delete the old plugin before uploading the new ZIP. Replacing the repository download does not update an existing account installation.
- **The update command says I already have the latest version.** Check the version in the plugin list. If it shows 0.1.4, update the marketplace first, then remove and reinstall the plugin.
- **Does the creator receive my work?** The Kit has no creator-operated collection endpoint. Your host, connected services and local workflow records have their own data handling. Read the [full disclosure](README.md#data-handling).

If you need help, record the app, step, exact error and what happened after the attempted fix. A fix is confirmed when it works on your own screen. Keep personal beta feedback private; publish only general fixes and quotations you have permission to share.

## What has been checked

The downloadable ZIPs contain version 0.1.5 and match the corresponding committed host packages file for file. The repository builder validates both combined packages and all standalone skill packages.

On December 12, 2026, in clean local profiles, the GitHub install commands above installed and enabled version 0.1.5 in Claude Code and Codex, and the installed files matched the committed host packages exactly. The update commands moved existing 0.1.4 installations in both CLIs to 0.1.5 with the same exact match. The ChatGPT download link served the 0.1.5 package.

On November 27, 2026, Claude Code and Codex each installed and enabled version 0.1.4 with all 26 skills in a clean local profile. Both the GitHub commands and the local-directory commands above worked. The documented removal commands also worked.

These checks do not establish a fresh native ZIP installation, skill loading or hook execution in your account. Read [READINESS.md](READINESS.md) for release evidence and limits, and use the small task above to check your own setup.
