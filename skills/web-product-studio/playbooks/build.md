# Build

Use this playbook when the owner asks to build, add or change working pages or features in a real project, or asks for a runnable local demo. Other requests go elsewhere:

- A plan with no code goes to [plan.md](plan.md).
- Appearance work and design alternatives go to [direct.md](direct.md).
- An approved layout or HTML source goes to [translate.md](translate.md).
- A one-document HTML file or a private Artifact goes to [portable.md](portable.md).

Each of those routes back here when the work needs real application integration. Decisions the owner approved there arrive settled: the chosen direction, protected details and locked interactions. Build them as given. When a project component, token or limit would alter one, show the owner the conflict before changing anything.

## 1. Fix the grant

State in one line which project, which surfaces and which behavior the owner asked you to write. Everything else stays read-only. This includes adjacent bugs, tidy-ups and the design system.

These decisions belong to the owner. An explicit answer already given for this work stands. Never infer a missing one:

- privacy
- availability
- billing
- identity
- anything irreversible

Build the reversible part. Stop at a decision that is still open with one question that gives your best guess and the tradeoff.

Done when you can name the files or surfaces in scope and every decision the owner still holds.

## 2. Read the project before writing

Find the machinery that already exists:

- the scripts in the package manifest
- routing, data fetching and form handling
- session and auth
- styling tokens and components
- how the project renders errors and loading
- the test setup

Run `git status --porcelain` and note the owner's uncommitted work. It stays exactly as found.

In an empty directory, use the stack the owner named. If they named none, use the least the job needs, often plain HTML, CSS and one small script. Name that choice in a line. Add a dependency only when the project lacks the capability and a few lines cannot supply it.

Done when each part of the change maps to an existing pattern, or to a named gap with the one thing you will add for it.

## 3. Settle what is uncertain

**Product logic.** When the risk is that nobody knows the rule, go to [plan.md](plan.md) for a throwaway model. Some examples are how a split payment rounds, or what "available" means across time zones. Come back with the settled rule. Code built on a guessed rule is a mock.

**Technical choices.** Take the option the project already uses. When you add something new, record one line with the reason and what would make you change it.

**Contract.** Write down the request and response shape before any UI. Name who owns each piece of data and where it persists. Name the source of truth, because a browser store is only a cache.

**Trust boundaries.** Validation that protects data runs on the server. Client validation only speeds up feedback. Check identity and permission on the server for every route the change exposes, including routes reached by a direct link.

**Security.**

- Keep secrets out of the client bundle.
- Escape user-supplied text where it renders.
- Follow the project's existing CSRF and CORS pattern.

Done when the contract is written, and every field has an owner, a validation site and a stated persistence location.

## 4. Slice toward the visitor's next real action

The first slice is the thinnest path that performs that action through the real data path, along with its failure state. One example is "submit the booking and see it in My bookings". Widen from there one slice at a time. Each slice leaves the project runnable.

Open [states.md](../references/states.md). Pick every row the feature touches and give each one its rendered outcome in this slice. That file also holds the accessibility and layout floor the slice meets.

Use the project's own components and tokens. Behavior and styling outside the grant stay unchanged.

Done when the slice performs the real action against the project's local or test backend, or against a live one the owner explicitly approved for this action, and each touched state renders.

## Worked example: an interrupted order

The rules and the pseudocode live in [states.md](../references/states.md), under Interrupted effects and Worked transition. Build from those. This order walks through them once.

The visitor taps Place order, and the connection drops after the request leaves.

1. The fields stay filled and Submit stays blocked. Nothing resends on its own. The screen says the order is being checked and never says it failed.
2. The page asks the server about the attempt key:
   - **Accepted:** the order page shows the server's live record. No retry is offered.
   - **Absent:** proven only as [states.md](../references/states.md) defines it. The same fields stay. Retry sends that identical order under the same key, only while the server still accepts that key, and only on a deliberate tap. Otherwise no retry is offered.
   - **Cannot tell:** this includes a key not found yet. The screen stays unknown and shows a reference the visitor can check later. The fields stay held, the key stays stored and Submit stays blocked.
3. When the visitor edits a field after a proven absence or a rejection, the next send gets a new key. An old key only ever names the order exactly as it was sent.

The server stores the key in the same transaction as the order, and answers a repeated key with the original result.

**Limitation.** That transaction stops a repeated key from making a second order. It never proves finality on its own, because a transaction still open hides its key from a lookup. The page treats a miss as absence only when the server proves absence as Interrupted effects item 5 in [states.md](../references/states.md) defines it. Without that proof, a miss stays unknown. If the API cannot honor or look up the key at all, look for a client reference field it already supports and use that. If none exists, unknown is a terminal state. Tell the owner before building the button.

**Negative.** A version that shows "Failed, try again" on any network error, and resends on tap, looks finished. Disconnect the network just after the request is sent, then tap the button again. The account now holds two orders, and the visitor was told the first one failed. A version that keeps the old key after an edit fails a quieter check. Fix the rejected field and send. The server replays the stored rejection for that key, and the corrected order never goes through.

## 5. Run a real demo

Start the project with its own dev command. Report the URL exactly as the server printed it, with its scheme and port.

Fixture data is synthetic, and the demo says so. Personal data never goes into a fixture.

When part of the path cannot run locally, such as a payment provider, name that part as not exercised. Leave the rest of the path real. The demo never shows an outcome the code did not produce.

Two kinds of preview belong elsewhere:

- A request for a native preview goes to [portable.md](portable.md). Building a local demo grants nothing there.
- A request to share or host the demo goes to [release.md](release.md).

Done when the owner can follow your exact steps and reach the action you built.

## 6. Review your own change and recover

1. Read your own diff:
   - Only in-scope files changed.
   - The owner's uncommitted work is untouched.
   - No duplicate machinery was added.
   - Throwaway code from [plan.md](plan.md) is gone.
2. Run the project's lint, typecheck and test commands. Report each one as passed, failed with the reason, or absent.
3. Add one small test for each new branch, parser or money or permission rule.

When a slice breaks something, revert only your own hunks. When work was interrupted partway, read the tree and the data store before continuing. A half-applied migration or a written file is a fact to reconcile, not a step to redo.

To claim the feature works for a visitor, hand off to [prove.md](prove.md). To deliver it, go to [release.md](release.md). Neither starts on its own.

## Done when

All of these hold:

- The requested feature performs the visitor's real action in the running project.
- Every touched state renders.
- The project's checks pass, or each failure is named.
- Only in-scope files changed.
- The reply says whether behavior was proven through [prove.md](prove.md) or remains unproven.
