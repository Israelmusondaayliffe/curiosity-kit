# Diagnose a miss

Use this when an image missed its brief and someone wants the cause before spending again. The answer is a ranked list of causes and one cheap check. Any fix stays a proposal until the user approves it.

## Pin the miss

1. **Target.** Quote the brief line the image broke and say what the image shows instead. If no brief line names the missed property, the miss is a new requirement. Say so and stop.
2. **Evidence.** List what you can open: the saved prompt, settings, references and the output. Mark each item observed or reported.
3. **First changed input.** Find the nearest earlier result that met the same brief line. Compare its inputs with the failing run field by field: prompt text, reference files and their order, preset, seat, family. The first field that differs is the first changed input, and it leads the cause list. With no earlier good result, write "no baseline" and rank from evidence alone.

## Rank by likelihood and damage

Give each cause two marks. Likelihood comes from the evidence. Damage is the harm of acting on the cause if it turns out false: a wasted generation, a shared preset edited for every job, a private reference sent to a new seat. Order by likelihood, then lift a plausible high-damage cause one place so it is ruled out before anyone acts on its rival.

Label every claim about what happens inside the model. "The reference outweighs the text" is conjecture unless a published source states it or a controlled pair of runs shows it. Write `read: <source>`, `observed: <run>` or `conjecture`. A conjecture may rank, but it never justifies a change alone.

## Choose one falsifier

Take the cheapest check that would knock out the top cause. A free read beats a generation. Write the outcome you expect if the cause is real, the outcome that would disconfirm it, and the decision each leads to. A check that needs a generation is a proposal with its cost, and it waits for the user's yes.

```text
Target: <brief line> | shown instead: <what the image shows>
Evidence: <item: observed or reported>
First changed input: <field: old value -> new value> or no baseline
Causes:
  1. <cause> | likelihood <high/mid/low> | damage <high/mid/low> | <read, observed or conjecture>
  2. <cause> | ...
Falsifier: <one check, cost>
If confirmed: <decision>
If disconfirmed: <next cause to check>
```

## Synthetic example

Brief line: label text in brand red #C8102E. The GPT Image output shows the label in brick orange. The operator's first guess is that the family cannot hold that red.

Observation rejects the guess. Two days earlier the same family on the same seat rendered the label at a measured #C6122F. Comparing inputs, prompt and settings match, and the reference set gained a warm mood board. Ranking: reference color pulling the label first (observed change, high likelihood), a preset edit second (unchecked), a family color limit last (conjecture, contradicted by the earlier run).

Falsifier at no cost: sample the mood board with any color picker. Expected if cause 1 holds: wide areas near brick orange. Disconfirming: neutral tones, which moves the check to the preset record. The sample shows orange across most of the board.

Targeted recovery, proposed: drop the mood board for this shot, change nothing else, one generation at the usual cost. Wait for the user's yes before it runs.
