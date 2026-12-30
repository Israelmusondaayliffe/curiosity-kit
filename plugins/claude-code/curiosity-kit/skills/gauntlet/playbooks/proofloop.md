# Proof

ProofLoop work runs only inside a Gauntlet the person launched with `$gauntlet` in Codex or `/curiosity-kit:gauntlet` in Claude Code. The word ProofLoop, a handoff or a quoted example starts nothing.

## Run and verify

```
python3 -I -B scripts/proofloop.py contract validate --input <contract>
python3 -I -B scripts/proofloop.py contract init --input <contract>
python3 -I -B scripts/proofloop.py contract check-action --input <action>
python3 -I -B scripts/proofloop.py step reserve --input <step>
python3 -I -B scripts/proofloop.py step record --input <step>
python3 -I -B scripts/proofloop.py verify --input <evidence>
python3 -I -B scripts/proofloop.py report --input <run>
```

Freeze the criteria before any work starts. For each action:

1. Run `check-action`.
2. Reserve the step.
3. Act.
4. Record what was observed.

`verify` judges the captured evidence against each criterion. A pass is a recommendation to the acceptance owner, never acceptance.

## Quarantined lesson

```
python3 -I -B scripts/proofloop.py lesson validate --input <lesson>
python3 -I -B scripts/proofloop.py lesson redact-preview --input <lesson>
python3 -I -B scripts/proofloop.py lesson conflicts --input <lesson>
python3 -I -B scripts/proofloop.py lesson preview --input <lesson>
```

Record a lesson only with the person's separate permission, then show them the preview. Run `lesson transition --input <decision>` only on their own decision for that exact revision. Until then the lesson stays quarantined, and no later work retrieves it.

## Recovery

If a reserved step's effect is uncertain, read the destination, then record what is there. Never reserve again as a retry.

## Refuse

- `transfer apply` without a separate approval that names it.
- Edits to a skill, policy or evaluator.
- Treating a passed check or an approved lesson as proof that later work improved.

Use the [fictional records](../assets/examples.json) to inspect the schema. Review paths and commands, pin the actual inputs and verify current authority before creating a run.
