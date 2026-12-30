# Review a workflow as a system

Use this when the operator asks why a process stalls, repeats work or loses things, and wants advice from facts they supply. The review is read-only. Deliver a diagnosis and a recommendation, never a blank form.

## 1. Fix the facts

List only what the operator supplied: steps, inputs, outputs, owners, handoffs, timings and incidents. Mark each gap unknown. Fill nothing from typical practice. When a gap would change the diagnosis, name it first in the report as the thing to find out.

Done when every fact is either supplied or marked unknown.

## 2. Map inputs, outputs and owners

For each step, write what enters, what leaves, who owns it and who receives it. Flag a step whose output nobody uses, a step that receives what it already has, and a handoff where the receiver only forwards.

Done when every step has an input, output and owner, or an explicit unknown.

## 3. Find unnecessary work

A handoff is unnecessary when the receiver adds no check, decision or transformation. Look for duplicated checks, approvals that have never rejected anything, and repair work caused by an earlier step.

## 4. Keep the controls

List the steps that caught a real problem. A step that caught a material problem stays, even when it is slow. A step that prevented one serious incident also stays, without any claim that the incident recurs.

## 5. Diagnose

Name the mechanism, the independent events behind it, at least one alternative cause and the observation that would separate them. Count events as described in [decision.md](decision.md).

## 6. Choose the change

Consider removal first. Then choose the role: give each step to the owner who holds the information and the authority to act on it. Write the before and after in plain lines. State the measurable effect the change predicts, so that it can be shown wrong.

## 7. Size the trial

Pick the smallest trial that can show the predicted effect against a frozen baseline, such as the next few cycles of one team. Name the invalidator, meaning the observation that shows the change is wrong. Name the hard stop, which ends the trial at once and hands restoration to the rollback owner. Run it through [pilot.md](pilot.md).

## 8. Report directly

Tell the operator, in sentences, the diagnosis, the change, its owner, the alternative, the trial, the invalidator and what is still unknown. When facts change, reassess. An earlier approval covers only what it approved.

## Example

Facts supplied: posts go writer, editor, legal, editor, publisher. Fourteen posts last quarter waited a median of six days, four of them in legal. Legal returned one post with a material correction about a competitor claim. The editor's second pass changed nothing in all fourteen.

Before decision: the editor's second pass is an unnecessary handoff, since it changed nothing in all fourteen posts. Legal is a positive control and stays for every post. Diagnosis of the legal wait: queue volume. Alternative: legal batches its work on one day. Unknown: legal's schedule, and how long posts wait for the second pass. Change: legal sends straight to the publisher, owned by the managing editor. Prediction: the median wait falls by the second pass's own duration, which is still to be found. Trial: the next four posts. Invalidator: no drop in the median wait. Hard stop: any post published with an error the editor would have caught. The hard stop ends the trial at once, and the managing editor restores the second pass and checks that the next post goes through it. The managing editor approved this removal for those four posts.

New evidence: legal reviews only on Mondays.

After decision: the legal wait comes from batch timing, not volume. The second-pass removal rests on its own evidence, which did not change. The managing editor's approval therefore still covers exactly that removal for the next four posts, and nothing more. A second legal review day is a separate change. It needs the legal lead's own approval and runs as its own trial on the four posts after those, so each effect can be read alone. Its invalidator: legal wait stays above three days. Its hard stop and rollback owner are still to be set with the legal lead. If the new evidence had undercut the removal's own basis, or both changes had been put on the same four posts, the earlier approval would not carry over. Both owners would then need to approve afresh.
