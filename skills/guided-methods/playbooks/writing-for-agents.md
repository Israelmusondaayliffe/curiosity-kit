# Writing for agents

Use this to write or tighten a document an agent follows. That might be a steering file loaded every session, a skill entry, a playbook or a single method instruction.

Changing a harness, installing a document and running formal evaluations belong to Harness Engineering when that specialist is installed. Without it, this playbook produces the text and a hand test, and the person installs the result. Writing into the person's files needs the destination named in this conversation. Otherwise return the text in the reply.

## Steps

1. **Read the host mechanics.** Find out how this host finds the entry, such as a file name, a folder or frontmatter fields. Find out what it loads every session, what it loads only when opened, and how the document reaches its resources, such as relative paths. Take each answer from the host's own documentation or from existing working files. Done when every mechanic you rely on has a source, and the rest are marked unknown.
2. **Sort always-on from on-demand.** Keep in the always-on part only what every run needs and the pointers to everything else. Move material that only some branches need behind a pointer. The pointer states the condition that fires it before it names the file. Done when each always-on line either applies on every run or is a pointer.
3. **Write branch conditions as events.** "When the change adds a file under db/migrations" fires reliably. "Database work" leaves it to chance. Done when two readers would agree on whether each condition holds for a given task.
4. **Time each prerequisite.** Say exactly when to read or check something, such as before the first edit, after tests pass or before anything is sent. Done when every prerequisite names its moment.
5. **End every step on a test.** Make it a condition you can observe, such as "the check command exits 0" or "every listed caller updated". Done when no step ends on a feeling.
6. **Split guardrail from judgement.** A mechanical rule, meaning a fixed pattern, a banned call or a naming scheme, becomes a proposed deterministic check for whoever owns the harness. Rules that need judgement, such as matching the surrounding style, go in reviewer-facing text. Done when each rule has one home.
7. **Prune.** Delete every sentence that would not change what the agent does, every restatement of what the environment already shows, and every second copy of a rule. State the target behaviour in positive terms. Done when each remaining sentence survives that test.

## Example

Before, as an always-on steering file:

```text
We care about quality, so please be careful.
Source lives in src. Always run the tests.
For migrations follow the guide: names start with a timestamp,
every migration is reversible, avoid locking large tables at peak hours.
```

After, as an always-on steering file:

```text
Migrations: before creating or editing a file under db/migrations, read docs/migrations.md.
Done means the project check command exits 0.
```

The guide keeps reversibility and locking as reviewer judgement. The timestamp naming becomes a proposed check that fails a misnamed file. The lines about care and the src folder are gone, since the first changes nothing and the second is visible in the tree.

**Near miss.** "Database: see docs/migrations.md" names the right file, but its trigger is a topic and its timing is missing. An agent editing seed data may read it for nothing. An agent generating a migration from a model change may never read it.

**Test.** Run three tasks: add a migration, edit seed data, and rename a column through the model layer. The improved pointer should fire before the first edit in the first and third tasks, and stay quiet in the second. The near miss misses at least one of those.

## Fallback

When no agent run is available, trace each test task through the document by hand. Note which line fires and at what moment, and report the trace as read through, not run.

## Check

- Each always-on line is a pointer or an every-run rule.
- Each step ends on an observable test.
- Each mechanical rule has a proposed check.
- The near miss fails the test that the final version passes.
