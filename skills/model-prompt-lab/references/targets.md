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

## Provider checks

Use this after verifying the seat. A control applies only where the provider documents it for that seat. A chat app, a hosted API and a local deployment of one family are separate targets. Never ask a model to write out its private reasoning. Preserve only the continuation fields required and permitted by the target API. Treat the checks below as possibilities to verify against the exact version and deployment, never as proof of current availability. Use supplied traces or synthetic examples. Live trials and tool calls need their own authorization.

### Claude
- **Adapt** · drop requests to show reasoning and ask for a short action summary.
- **Watch** · in the API, a refusal stop reason is a normal answer, and a request to reproduce reasoning can trigger one. Never reword to get past it. A text-only end of turn does not prove completion. Apparent silence may be a client rendering only text blocks.
- **Check** · after one run, confirm every requested deliverable exists before trusting the clean stop.
- **Recheck** · [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### GPT
- **Adapt** · replace generic quality scaffolding with task limits such as "keep the layout and add no unrelated controls".
- **Watch** · ChatGPT, Codex and an API client expose different controls, and tool support depends on the endpoint. An asynchronous call is still pending work. JSON mode is not a strict schema, so ambiguity and error fields belong in the schema itself.
- **Check** · pass fifty items through a top-twenty step and confirm all fifty keep a status.
- **Recheck** · [structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

### Gemini
- **Adapt** · put long sources first and the question last, with critical behavior in the system instruction.
- **Watch** · required structured text right before a function call can produce a malformed call. Stateless clients replay thought signatures unchanged. Gems hold product instructions, not API fields. A Live voice session needs its own prompt with flow and guardrails.
- **Check** · run one tool turn with and without the required pre-call text and see whether the malformed call disappears.
- **Recheck** · [function calling](https://ai.google.dev/gemini-api/docs/function-calling)

### DeepSeek
- **Adapt** · in JSON mode, say JSON in the prompt, give the target shape and use null for missing fields.
- **Watch** · JSON mode can return empty content. With thinking on, temperature may be ignored, so changing it tests nothing. With tools, dropping earlier reasoning fields can fail the request. Local weights need the official encoder, and the local developer role is not an API role.
- **Check** · feed the parser an empty reply and confirm it reports an error, not an empty result.
- **Recheck** · [JSON output](https://api-docs.deepseek.com/guides/json_mode/)

### Kimi
- **Adapt** · use delimiters, examples and source-only answers instead of "think harder".
- **Watch** · thinking may be always on with fixed sampling, so omit sampling fields. A strict schema constrains visible content only. A large tool library starts with tool search, and models allowing only auto or none cannot copy a forced first call. Built-in and standalone search are separate paths.
- **Check** · send one public image URL and see whether the endpoint demands base64 or file IDs instead.
- **Recheck** · [thinking models](https://platform.kimi.ai/docs/guide/use-thinking-models)

### Meta
- **Adapt** · treat the Muse Spark API, Muse products, local Glimmer and local Llama as separate targets. For UI work, set narrow reversible goals and inspect a fresh render after each change.
- **Watch** · Spark strict schema is off by default, and its Chat Completions reasoning is redacted, so it carries no state. Glimmer allows one tool call per turn with its own turn tags. Never paste Glimmer syntax into a Llama prompt.
- **Check** · request a named tool choice on Spark and see whether only auto is accepted.
- **Recheck** · [tool calling](https://dev.meta.ai/docs/tool-calling)

### Mistral
- **Adapt** · state precedence for overlapping rules, such as exclusions before eligibility. A user-message fallback lacks system priority.
- **Watch** · documented identifiers can disagree, so confirm the one the endpoint accepts. A third-party model on Mistral hosting also needs its own family entry. One tool result is not completion. Local weights need Mistral parsers and the processor template, and weak long context may be deployment configuration.
- **Check** · send a case where an exclusion collides with a general rule and confirm the exclusion wins.
- **Recheck** · [prompting guide](https://docs.mistral.ai/inference/prompting)

### Qwen
- **Adapt** · for multimodal HTTP, put instructions and media in one user content array and ask for timestamps and speaker labels. In Realtime, state speaking length in session instructions.
- **Watch** · hosted and open-weight models with similar names differ in modality and thinking options, and control placement differs by route. Old slash commands are not controls. Never combine effort with a thinking budget. In Realtime, tools and web search may exclude each other.
- **Check** · ask a Realtime session for a long answer and see whether speech cuts off at the token cap.
- **Recheck** · [Realtime guide](https://www.alibabacloud.com/help/en/model-studio/realtime)

### Grok (xAI)
- **Adapt** · require retrieval for current facts and separate announced changes from verified behavior.
- **Watch** · product, coding tools and API are separate, and a product speed label may not be an API model. Responses returns encrypted reasoning for replay while Chat Completions does not, and a summary is not replay state. Some schema constraints are best effort. Voice prompts shape words, not acoustics.
- **Check** · send a reasoning request with a stop sequence and see whether it is rejected.
- **Recheck** · [reasoning](https://docs.x.ai/developers/model-capabilities/text/reasoning)

### GLM (Z.ai)
- **Adapt** · give goal, context, constraints and completion criteria, then inspect the rendered result. A text-only target gets a written description of visual references.
- **Watch** · reasoning may not switch off, so never copy another provider's levels. Preserved thinking defaults differ by plan, API and local card. Third-party hosts change request placement.
- **Check** · stream one tool call and confirm the client runs it only after the joined argument fragments parse completely.
- **Recheck** · [thinking mode](https://docs.z.ai/guides/capabilities/thinking-mode)
