# Prompting Claude, GPT and Gemini

Read this file when a claim about a model, host, setting or tool matters.

Verify the seat before assuming anything. Check the interface the person actually uses, its settings or `--help` output, and the provider's current prompting guide. Record what you see. Anything unseen is unverified, so say so and design a manual alternative. A capability in a provider API is not a capability of a desktop app or chat box. Offer a control only for the seat where it was seen.

## Claude

- Leave out generic reasoning exhortations.
- Point follow-ups at the work that changed rather than restating the whole job.
- Wrap each imported text in a fresh delimiter pair, using tags that do not occur in the text.
- A time goal in the prompt is advisory. Enforce real limits outside the prompt.
- **Controls to look for.** Claude Code CLI commonly offers model, effort, allowed tools, permission mode, structured output and non-interactive print. Take exact flag names from `--help`.
- **Not assumed.** Shell tools or model and effort selectors in chat.

## GPT

- When trimming broad style constraints, remove them one at a time and compare each removal at matched effort.
- **Controls to look for.** In Codex a coordinator may set a subagent's model and effort explicitly. That selector grants no terminal use and no other model.
- **Not assumed.** The same access across desktop, cloud and CLI.

## Gemini

- In the API, reasoning and response can share one combined limit. Check for truncation before judging that something was omitted.
- **Controls to look for.** Gemini command-line tools may offer model, thinking level and a print timeout. Take names from `--help`.
- **Not assumed.** That API fields can be set in a CLI or the chat app.

## One job across the three

The job is the unattended driver checklist from `playbooks/create.md`, with a protected tag, excluded buyer notes and a missing unit. The core prompt is the same for all three. Controls stay apart from the prompt.

| Target | Prompt wording | Controls | Likely failure | Check that catches it |
|---|---|---|---|---|
| Claude | Fresh delimiter pair, no "think carefully" lines | CLI model, effort, print and allowed tools. None assumed in chat | A time goal treated as a real limit | Byte-compare the tag and enforce the time limit in the runner |
| GPT | Test each removed style rule separately at the same effort | Codex subagent model and effort, set explicitly. No terminal granted | A removed rule quietly changes the output | Compare outputs with and without each rule |
| Gemini | Short output ending in a required END marker | CLI model, thinking level and print timeout. None assumed in chat | A truncation mistaken for an omission | Confirm the END marker is present before grading |
