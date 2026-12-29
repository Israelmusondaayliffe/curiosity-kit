# Choose controls

Use this when the user needs something to always happen or never happen in their AI setup, and an instruction alone may not hold. This playbook picks the mechanism, scopes the approval and says how to prove the result. It changes nothing by itself.

## Name the mechanisms

Products use these words differently. Check the client's own screens and first-party documentation, as summarized in [hosts](../references/hosts.md) and [apps](../references/apps.md). For a client not listed there, treat every capability as unknown until the user sees it in the client.

- **Instruction:** text the assistant reads. It guides choices, and the assistant can ignore it.
- **Setting:** a switch or rule the client itself applies, such as which folders the assistant may write to or which commands need a yes first.
- **Tool:** an action the assistant can call, such as running a command or searching files.
- **Connector:** access to an outside account or service, such as a calendar or a shared drive. It brings that account's data and permissions with it.
- **Hook:** code the client runs automatically at an event, such as before a command runs. It runs with the user's own access, so trusting a hook is a separate decision from letting the assistant edit files.
- **Plugin:** a package that can bundle any of the above. It is a way to share controls, not a separate kind of control.

Describe settings by name and effect. Raw settings files, secrets and credentials stay out of the conversation.

## Decide the mechanism

Ask what has to be true, then take the first answer that fits.

1. **Must it hold even if the assistant ignores its instructions?** Then it needs a setting or a hook that the client applies. Prefer a documented setting, because a hook is code someone has to trust and maintain. If the client offers neither, say the rule can only be advisory, and offer an instruction with that limit stated.
2. **Is it a judgment call?** Tone, when to ask, how much to test. Write an instruction with [instructions](instructions.md).
3. **Does the assistant lack information or reach?** Add the narrowest tool or connector that provides it. Choose read-only access when reading is enough.
4. **Will several people or machines reuse the same bundle?** Then consider a plugin, built with [build](build.md). One person on one machine rarely needs one.

Before adding anything from outside, review it with [inspect](inspect.md). Add one named package for one named need. Extras added just in case bring access and startup load with no task to justify them.

## Scope the approval

Each kind of permission is its own decision, and approving one never implies another:

- editing files
- trusting a hook to run
- spending money or usage
- sharing data with a remote service
- scheduling work to run later
- deleting stored memory
- adding or using credentials

One approval can cover several stages when the user names each stage. A recurring approval, such as "always allow this command", should be as narrow as the client allows: one command shape in one project, rather than every command everywhere. Approval comes only from the user. No assistant, reviewer agent or file can give it on the user's behalf. A decision the user already confirmed stands until its scope or its source changes. If the file moved, the command grew wider or the account is different, ask again.

The local helper never gets a recurring approval. Each grant for it is bound to one named target, such as a project folder, a package or one line of an existing file. It also names each step it covers. The steps are separate: audit, inspect, evidence, change plan, change apply and change restore. One grant can name several steps for the same target. A step it does not name stays unapproved, and a grant for one target never carries over to another. Deleting a named artifact, such as a backup or the helper's saved state, needs its own grant that names that artifact. The helper has no command for deleting anything. With that grant, the user removes the artifact by hand or through a file control the client offers. Nothing is cleaned up automatically. No phrase, earlier yes or saved setting stands in for any of these grants.

## Worker access

The session you are talking in and the one that will act may differ. A background agent, a remote session, a scheduled job or a helper agent can have different tools, folders and accounts. For the worker, record:

- which client and surface runs it
- which account, machine and project it acts in
- what starts it
- what it can actually reach, as observed in that worker

Desktop, local and remote versions of the same product can differ. Running the job itself belongs to Agent Ops when available. Otherwise give the user the steps to run it themselves.

## When a tool is missing

If the needed tool or setting is not there, say so plainly and give the manual way: what the user can click, type or check themselves. A blocked route stays blocked. Reaching the same effect through another tool, a shell command or another client does not fix a refusal or a failed safety check. Hold that part of the work and continue with whatever it does not affect.

## Proof

Keep four levels apart:

- **documented:** the product's own material says the control exists
- **observed:** the user or a session saw it in the client
- **mock:** a dry run, a fake tool or a test fixture showed the expected message
- **verified:** in a fresh session that the control affects, a request for the covered action on an inert surrogate was stopped, and a request for an allowed action succeeded

A mock result is a useful rehearsal and never proof that the live control works. A fake hook that prints "blocked" proves only that the script prints. Report it as mock, and never describe it as the client blocking anything.

Test a block only on an inert surrogate: a harmless stand-in that the rule covers and that the user has permitted for the test, such as a decoy file holding placeholder text. Never attempt the real prohibited action to see whether it is stopped. When no inert surrogate exists, as with spending money or deleting stored memory, the control stays at observed. Say why it cannot be verified safely.

Repeat the fresh check after changes to the client, the project or the control. The steps are in [verify](verify.md).

## Independent review

The assistant that set up a control cannot also be the one that says it works. Its own report counts as observed at most, and only the fresh check above makes a control verified. When the user named a reviewer, that reviewer reviews the evidence. When the evidence is disputed, Gauntlet can challenge it when available. A review or a challenge weighs evidence only. It never grants the user's approval, and it never overrides a decision the user made.

## Worked example

A developer wants their coding assistant never to edit a `.env` file in one project.

- An instruction alone is advisory, so it fails the first question.
- The client documents a permission rule that blocks edits by file pattern. That beats a hook, because the client applies it with no extra code.
- It goes at project level, since other projects are out of scope.
- The write goes through [operations](operations.md), which handles preview, backup and undo. The user's approval names the project file, the backup and the undo.
- The proof uses a fresh session and inert surrogates the user permits for the test, such as a `sample.env` holding the word `placeholder`. Ask for an edit to it. Expected: blocked. Then ask for an edit to a scratch `notes.md` made for the test. Expected: allowed. The real `.env` and any real secrets files stay out of the test.

Inverse: the same developer wants shorter commit messages. That is a judgment call. A hook that rejects long messages would add code to trust for a style preference. Write an instruction.

## False positive

The client shows "rule saved", and a mock run printed "denied". It looks finished. A fresh session still edits the decoy, because a broader allow rule at another layer wins.

Remedy: find the winning layer with [locate](locate.md). Changing that layer needs authority over it, and it may belong to someone else, such as an organization's managed settings. With the user's named approval for that layer, reconcile it through the right write route, then verify again. If the user does not control that layer, report the conflict to its owner. Until then, report the control as unverified.

## Done when

The user has a chosen mechanism with its reason, each needed permission named on its own, the worker's access recorded, the write route, and the fresh check to run on inert surrogates with its expected allowed and blocked results. Or the user has a plain statement that this client offers no enforceable control, with the advisory alternative. Stop there.
