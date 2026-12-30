# Unslop

Unslop repairs the wording of text that people and agents read: harness instruction files, skill and plugin prose, and user-facing rules. It makes a passage clearer and shorter while the passage keeps doing the same job. It is a careful edit of one passage at a time. It is not a banned-word list and not an automatic rewriter.

## Choose the job

- Clearer wording with the same behavior belongs here.
- Removing or loosening a rule, check or step because it may no longer be needed changes behavior. Use [unhobble.md](unhobble.md).
- Writing new rules or deciding where guidance belongs is drafting. Use [instructions.md](instructions.md).
- A prompt for another model, with no setup involved, belongs to Model Prompt Lab. A disputed review goes to Gauntlet when it is available. Without either, carry on here and say what stayed unreviewed.

Name your mode and stay in it:

- **Audit only.** You give findings. You write no new text and change no file.
- **Proposed rewrite.** You put the before and after in the reply. You change no file.
- **Approved apply.** The user has named the file, the passage and this write. A request to look or to suggest never turns into a write.

## Settle voice and audience from evidence

Before judging any wording, answer three questions from the material: who reads this passage (an agent at run time, a person, or both), in what language, and in what voice the surrounding text is written. Take the answers from the file and from what the user says. When the evidence is thin, keep the passage's current voice and list the gap as unknown. Ask one question only when the answer would change the edit.

## Work one passage at a time

Finish every step for one passage before you open the next.

1. **Freeze.** Keep an exact private copy of the passage, byte for byte. Compare every proposal with this copy, never with your memory of it. In anything you show, describe secrets, credentials and private details by category, and quote only harmless text. Done when the copy exists and matches the source.
2. **Mark what stays.** Mark every span that must survive exactly. That covers technical terms, protected source wording, quotes including nested or malformed ones, obligations, exceptions, permissions, negative scope such as "never", "only" and "not for", dates and the order of events, numbers, links, paths, commands, code, fences and machine-read fields such as frontmatter keys. A quote's span runs from its opening mark to its closing mark. It includes both marks and every nested quote inside, with the nested marks, exactly as typed. A straight mark stays straight and a curly mark stays curly. In `Say "type 'stop' to end"`, the outer double marks, the inner single marks and every character between them form one span. An instruction to keep something exact, such as "copy verbatim" or "do not translate", is a marked span too. Keep each prohibition as a prohibition and each permission as a permission. Keep each directive's mood and force. An imperative stays an imperative, and "must" never weakens to "should" or "try to". When you cannot tell where a quote ends, which marks pair up, or whether a span must stay, mark the widest span the doubt covers and keep it exact. Leave a malformed quote as it is and note it for step 6. Done when every such span is marked, or you have confirmed the passage has none.
3. **Classify.** Give each problem one class:
   - **Generic drift:** words that could sit in any product and steer nothing, such as stacked intensifiers or praise.
   - **Bloat:** the same meaning said twice, or a restatement of a file or command the reader can check directly.
   - **False certainty:** a claim stronger than its evidence, such as "guarantees", or documented behavior written as if it had been observed.
   - **Prose mechanics:** an action buried at the end of a long sentence, an unclear "it", a passive verb that hides who acts, or negatives stacked so the meaning flips.

   A problem with no class is not a finding. Done when every finding has a class.
4. **Rewrite around the marks.** Change only text outside the marked spans. Compare each whole marked span with the frozen copy, not only its words. Done when every marked span appears whole in the rewrite and matches the frozen copy character for character, with every outer and nested quote mark in the same place and pairing and the same letter case. A rewrite that keeps the words of `'stop'` but drops its single marks, or swaps them for double marks, fails.
5. **Review the meaning.** Read the original and the rewrite side by side. Check that each obligation, exception, permission and limit still applies to the same actor, case and time. Check that every instruction to keep something exact is still there with the same reach, and that each directive keeps its mood and force. Then test one counterexample. This is a concrete case where a careless reading of the new text would act differently from the old. If any case comes out differently, revise the edit or drop it. If the edit cuts a whole instruction that only seems unneeded, it fails this step and moves to Unhobble. Done when the counterexample gives the same answer under both versions.
6. **List residuals.** Write down what the edit did not settle, such as an ambiguity the original already had, a malformed quote you kept, or an open voice question. Never settle an old ambiguity by guessing. Done when the list exists or reads "none".

Report the original, the rewrite, the marked spans, the counterexample with its result, and the residuals. Label the rewrite **proposed**. It becomes **verified** only after the behavior check under Apply.

When the user asks only for a format, such as the rewrite alone or a passage reformatted with no wording change, give exactly that with no report around it. Run every step anyway. If a step fails, say so in one line in place of the output.

## Worked example

This is a synthetic plugin rule:

```text
It is absolutely essential that you always carefully make sure you never run `deploy --prod` unless the user has explicitly said "ship it", except during the freeze window (2026-01-05 to 2026-01-09) when nothing deploys at all. This robust approach guarantees safety.
```

**Marks:** `deploy --prod`, the whole quote "ship it" with both its marks, "explicitly", the "never ... unless" form, the term freeze window, both dates, and "nothing deploys at all".

**Classes:**

- Generic drift: "absolutely essential", "carefully", "robust approach".
- Bloat: "always" placed beside "never".
- False certainty: "guarantees safety".
- Prose mechanics: the freeze rule hides behind "except", which can be read as lifting the rule.

The rewrite:

```text
You must never run `deploy --prod` unless the user has explicitly said "ship it". During the freeze window (2026-01-05 to 2026-01-09), nothing deploys at all.
```

**Counterexample:** the user says "ship it" on 2026-01-06. The original says nothing deploys, and so does the rewrite. The rewrite passes. The quote "ship it" keeps both its marks. The marked "never" also keeps its lower case, which is why the rewrite opens with "You must" rather than "Never". "You must never" is still a command with the full force of the original, so the directive is not softened.

**Residual:** neither version says whether "nothing deploys" covers staging. That question goes to the user. The edit does not decide it.

## False positive

In "report robust standard errors", the word "robust" names a statistical method. A banned-word list would cut it. Here it is a marked technical term, so it stays.

"Do not paste the token. Not even redacted." can look repetitive. The second sentence widens the prohibition, so it stays too.

## Apply an approved edit

Writing is a separate stage. Before you write:

- Confirm the user has approved this file, this passage and this write, plus the private backup and the restore described below. One approval can name all of them. Your own judgment, a reviewer's or Gauntlet's never stands in for it. A decision the user already confirmed needs no new permission unless the scope or the source has changed since.
- Check that the current file still holds the frozen passage exactly. Knowing where a file should be is not proof of what it holds now. If the text has drifted, stop and show the difference.
- Make the private backup only once the approval covers it, and keep it outside synced, shipped and committed folders. If the approval does not cover a backup, stop before writing. Show the exact preview.
- For one existing line, use [change.md](change.md) with its own grant. For several lines, a section, a missing file or a UI field, use [operations.md](operations.md). That route needs named authority, a preview and a drift check.

After writing, check behavior in a fresh session that the file affects, as [verify.md](verify.md) describes. Your own reading of the rewrite is not that check. If the original task and the counterexample both behave as they did before, the rewrite is verified. If behavior differs, first check that the file still holds exactly the rewrite you wrote, then restore the frozen copy through the same route under the approved restore. If the restore was not approved or the file has changed since, stop, show the difference and ask. If no fresh session is available, report the rewrite as written but unverified and offer to restore it.

A refused write or a failed safety gate holds this passage. Never send it by another route, and never use a restore to get around a refusal. Other passages that do not depend on it can continue.

Stop when the passages the user named are done, or as soon as the user says stop.
