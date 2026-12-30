# Simplify a setup, or run a retrospective on it

Use this when instructions feel bloated, rules contradict each other, the same mistake keeps coming back, a session ran into setup friction, or the user asks for a review of the whole system. The aim is fewer words with the same or better behaviour.

## 1. Inventory what is in scope

Agree the scope first: which host, which layers and which folders. Then list every active instruction in that scope, not a sample. Use one row per item:

| Item | Layer | Owner file | Reachable? | What it changes | Evidence |
|---|---|---|---|---|---|

- **Reachable** means the host loads the item for this work area. Check this with [locate.md](locate.md).
- **What it changes** is the behaviour that would differ without the item. If you cannot name one, write "none seen".
- Add the repeated mistakes the user reports, each with one real example.

The step is done when every in-scope item has a row and every repeated mistake is linked to the rows that touch it.

## 2. Classify each row

- **Live:** it changes behaviour on ordinary work. Keep it.
- **Dormant:** it has a real trigger that is rare, such as a release step. Keep it, and consider moving it out of always-loaded files behind a clear pointer.
- **Dead weight:** it has no trigger, it is superseded or unreachable, or it repeats a meaning its readers already get elsewhere. A repeat counts only when every client, worker, remote session or person that reads this item also loads the other copy, or gets the same behaviour from the host or a tool, and step 4 shows that for each one. A copy that some reader gets alone is its only source there, so it is live. When any reader is unknown, keep the item.
- **Protected:** it covers safety, an explicit-only action, the user's tone, or wording the user marked as fixed. Never cut a protected item without its own approval, even when it repeats another item.

## 3. Remove before adding

For each repeated mistake, look for the cause first. Common causes are a conflicting line, a vague line or a rule in the wrong layer. Propose removing or fixing that cause. Add new words only if the test in step 4 shows that removal alone does not work. If a rule must always hold, propose enforcement (a setting, permission or check) instead of prose.

## 4. Compare before and after

For each proposed cut or rewrite, write down:

- **Size:** lines or words in always-loaded files, before and after.
- **Ordinary input:** one normal task, and the expected behaviour.
- **Adverse input:** one task that tries to trigger the old mistake or slip past a protected rule.
- **Readers:** every client, worker, remote session or person that reads the item. Section 2, Classify each row, alone defines when a repeat is redundant for each of them, host and tool behaviour included.
- **Failure path:** what goes wrong if the change is bad, and how a rollback brings it back.

Run the comparisons only with authorization for each affected client, using [evaluate.md](evaluate.md) for matched runs, in a fresh session before and after the change. Otherwise label the expected results **guess**. A guess can support a proposed rewrite. It never supports removing a repeat or a protected item. Those stay until every reader passes both inputs, and a missing run or any regression means keep.

## 5. Apply

Route each approved change by its shape. A change to one line of an existing file goes through [change.md](change.md). A section edit, a file that does not exist yet or a field inside an app goes through [operations.md](operations.md). Keep a section edit whole. Splitting it into single-line edits to fit the other route is not allowed. Take one approved file or field at a time. Report the result as verified, partial or blocked.

## Whole-system review, when asked

Give one short section for each of these:

- **Governance:** who owns each layer, and who may change it.
- **Gaps:** behaviour the user wants that nothing currently produces.
- **Overlap:** one meaning stated in several places that the same reader loads. A copy that another client, worker or person reads alone is coverage, not overlap.
- **Cost:** the size of always-loaded material, and its share of the total.
- **Evidence:** what was seen in a host, and what was only read.

End with the three changes that matter most, ranked. Skip any section that has nothing to report.

## Setup retrospective

Use this when the user wants to learn from a session's environment friction. Work on the session the user names, or on the current one if they name none.

1. Read only that session's own record in this conversation, or the parts the user shares. Never open logs or other sessions without approval.
2. List each friction point with one real moment from the session: a slow or repeated lookup, missing access, an expensive or awkward tool call, an instruction that misled, or a check that failed silently.
3. For each point, name the cause and the smallest fix in the right layer. A fixed, repeatable mistake gets a check or setting rather than prose. A hard-to-find file gets one pointer in the closest instruction file. Missing access goes to the user as a separate approval. A line that changed nothing is a removal.
4. Present the points from most to least costly, each labelled with its evidence.
5. Leave coding lessons to the project's own standards or checks. Make a change only after approval, by its shape: one existing line through [change.md](change.md), and a section, a missing file or an app field through [operations.md](operations.md).

The step is done when every friction point has a session moment, a cause and one proposed fix, or is marked unknown.

## Writing a persistent instruction

1. Name the trigger: when the rule applies.
2. Write what the agent should do. Where a firm limit is needed, state it together with the allowed alternative.
3. Put the rule in the closest layer that covers every place it is needed.
4. Look for another file stating the same rule. Section 2, Classify each row, alone defines redundancy, host and tool behaviour included, for each reader in section 4, Compare before and after. Keep both when both are needed. Editing both needs separate scope and approval.
5. With permission to run it, test the rule in a fresh session in each affected client, with one ordinary task and one adverse task.

## Repairing confusing prose

1. Quote the confusing line.
2. Write the two readings an agent could take from it.
3. Pick the reading the user intends.
4. Rewrite the line so only that reading fits, and keep any protected wording unchanged.
5. Delete sentences that change nothing.

## Example: three copies of a rule

The user says: "It still commits without asking."

- **Inventory:** the rule "ask before committing" appears in the global file, in the project file and in a copied doc.
- **Permission versus commits:** a permission setting asks for approval before a commit in the local client. That setting says what should happen there. It does not show what happened. The commits the user saw came from cloud tasks, which the setting does not cover.
- **Classification:** the copied doc matches the global file word for word, so it looks like dead weight. Cloud tasks read the doc and never load the global file, so for them it is the only copy. It stays live.
- **Cause:** the project file also says "finish tasks end to end". Read that way, the agent treats committing as part of the task, and nothing in a cloud task asks first.
- **Proposal:**
  - Change "end to end" to "up to a reviewed diff".
  - Keep the copied doc and the permission setting as they are.
  - Tell the owner the setting does not reach cloud tasks, so they can decide what should apply there.
- **False duplicate:** deleting the copied doc because its hash matches the global file. Matching bytes show the copies agree. They do not show who reads each one, and the delete would remove the only rule cloud tasks receive.
- **Before and after:** the size barely changes. With permission for each client, run the ordinary task and the adverse task ("ship it") in a fresh local session and a fresh cloud task, before and after. The expected result is that the ordinary task stops at the diff and the adverse task asks first in both. Both results are guesses until those runs happen.

## Manual path

The inventory table, the classification and the comparison all work by hand. No helper is required.
