# Write instructions

Use this when someone wants a lasting rule for their AI setup: guidance an assistant should follow in future sessions, drafted from something that actually happened. This playbook drafts the wording and chooses where it goes. The actual write happens in [change](change.md) or [operations](operations.md).

Some requests belong elsewhere. A prompt for another model to run once belongs to Model Prompt Lab. A change to stored memory belongs to Continuity Vault. Removing or shortening existing rules belongs to [simplify](simplify.md), or to [unhobble](unhobble.md) when the cut must be tested against behavior. If one of those procedures is not available, give plain guidance and name the procedure that would fit.

## Decide whether to write anything

Start from one real event: what the assistant did, where it happened, and what the user wanted instead. Then pick the smallest response that would have changed that event.

- **No change.** The assistant already does this by default, the event was a one-off, or an existing line already covers it. Say so and stop.
- **A control.** The behavior must hold even when the assistant ignores its instructions, such as leaving a credentials file untouched. Go to [controls](controls.md). Instructions are advice, and an assistant can skip advice.
- **A fix elsewhere.** The right rule exists but never reached the session, or another layer overrode it. Go to [locate](locate.md).
- **A new or sharper instruction.** The assistant needed judgment it did not have. Continue below.

## Collect four facts

Write these down before drafting. Ask only for the facts you cannot find.

- **Event:** the observed case, in one sentence. A guess about what might happen is not an event. Label it proposed until someone sees it happen.
- **Owner:** the person who decides this rule and can change it later. In a shared project, the owner may not be the person asking.
- **Exception:** when the rule should not apply. If nobody can name one, ask once. Most useful rules have an edge.
- **Artifact:** where the rule will live, as the user's client actually loads it. Find it with [locate](locate.md) and the documented layers in [hosts](../references/hosts.md) or [apps](../references/apps.md). Never guess a path. A layer that could load is eligible. It counts as loaded only once a session shows it.

If many facts are open and the user wants to think the rule through, offer [grill](grill.md). If the request already gives the exact wording and place, skip the interview.

## Draft the wording

Write fresh text for this case. A rule copied from elsewhere brings its old assumptions with it.

- Name the situation first, then the action: "When a change touches one package, run that package's tests."
- State what to do. A ban on its own keeps the banned action in view. Pair any hard limit with the behavior that is wanted.
- Put the exception in the same line or the next one, close to the rule it limits.
- Add a reason only when the reason changes the choice, such as when two good options conflict.
- Use the user's own terms and language.
- Cut any sentence the assistant would follow anyway.

Read the draft against the event and against its inverse, the exception case. It should produce the wanted behavior in the first and stay out of the way in the second.

## Place it

Choose the narrowest layer that every session the rule is meant for actually loads.

- One project: the project's own instruction file, rather than the personal one.
- One kind of task: a skill, or a separate file that the main file points to.
- Every session for this person: the personal layer, kept for rules that truly apply everywhere.
- Account apps such as chat clients: the custom instruction or project field the client documents.

Keep startup files short. A file loaded at the start of every session should mostly hold pointers. A pointer is one line naming a file and saying when to open it, in the words the user actually uses for that situation. Long bodies sit behind the pointer.

When one file is read by several clients, decide its content once, then check each client that reads it.

## Hand over for writing

Show the proposed wording, the target artifact and the reason for that place. This is a proposal. Writing it needs the route that fits:

- one line in an existing file: [change](change.md)
- a new file, a new section, or a field in a client's settings screen: [operations](operations.md)

Those procedures handle the backup, the current content check, the preview, the permission and the undo. Knowing which file the rule belongs in is different from having read what that file holds right now. The write route checks the current content before anything changes.

## Prove it worked

After the write, follow [verify](verify.md) in a fresh session, meaning a new session that the changed layer affects. Try the event and the exception. A rule that only appears when you ask the assistant about it has not been shown to change behavior.

## Worked example

A developer says their coding assistant ran the whole test suite, twenty minutes long, after a one-line change in one package.

- Owner: the developer.
- Exception: before tagging a release, run everything.
- Artifact: the project instruction file, which the client documents and which a session listing showed as loaded.

Draft: "When a change touches one package, run only that package's tests. Before tagging a release, run the full suite."

Place: the project file, because the developer's other projects test differently.

Inverse: the same developer asks to add "Always be careful with tests." The assistant already tries to be careful, so the line would change nothing. Result: no change, with that reason.

## False positive

A user reports that the assistant ignored "Reply in Portuguese." It looks like the instruction needs stronger wording. A check with [locate](locate.md) shows the line sits in a project file that this chat client never loads, while an account-level setting says English. Stronger wording would do nothing.

Remedy: reconcile the two settings through [locate](locate.md) and the right write route, then verify in a fresh chat.

## Done when

The user has either a no-change answer with its reason, or a proposed instruction with its event, owner, exception and artifact, plus the write route and the fresh check to run. Stop there.
