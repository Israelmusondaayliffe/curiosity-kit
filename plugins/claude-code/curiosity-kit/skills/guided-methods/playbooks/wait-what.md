# Wait, what?

Use this when the person did not follow the last explanation and wants it again, with words like "wait, what?", "you lost me" or "say that simpler". It is a short local rescue for one explanation. A full rebuild of a document or a course belongs to Explanation Studio, the broader Curiosity Kit explanation product, when the person calls it. Whether it is available in this session must be checked. This rescue writes nothing to any file.

## Steps

1. **Find the sticking point.** Take the last explanation the person did not follow. When they quoted a phrase, start there. When two passages are equally likely and the choice would change the answer, ask which one, with a guess. Otherwise take the most recent.
2. **List the facts.** Write down each fact the original stated. This list is the meaning the rewrite keeps.
3. **Reset the context.** Assume only what the person has shown they know. Set aside terms that came up earlier in the conversation unless the person used them back.
4. **Use the project's words.** When the project has a glossary or a map of its parts that this session can open, use its terms and its names for components. Define each term the first time it appears, in one short clause.
5. **Rewrite in controlled English.**
   - One idea per sentence, about 20 words at most.
   - Active voice, with the actor first.
   - One word for one thing, used the same way every time.
   - Steps in the order they happen.
   - A concrete case wherever a rule is abstract.

   This is a writing style. The reply never claims it meets a certified standard.
6. **Check the meaning.** Every listed fact appears in the rewrite, and the rewrite adds no new claim. Where a simpler word would make a fact untrue, keep the precise word and explain it.
7. **Deliver.** Give the new explanation first. Then add one line naming the likely snag. End there.

## Worked example

Original: "The worker dequeues jobs idempotently, so a redelivered message after a visibility timeout is a no-op."

The project glossary defines *job* and *queue*. The project map names the *worker*.

Facts to keep:

- The worker takes jobs from the queue.
- The queue can deliver a job again when the worker has not finished in time.
- A second delivery changes nothing.

Rewrite:

"The worker takes a job from the queue. The queue gives the worker a set time to finish it. If that time runs out, the queue sends the same job again. The worker is built so that doing one job twice has the same effect as doing it once. So the second delivery changes nothing."

Likely snag: *visibility timeout*, which the rewrite explains as the set time the queue gives the worker.

The rewrite does not say how the worker avoids a repeat effect, because the original did not say.

## Fallback

When there is no glossary or map, or this session cannot open one, use plain words and give the original term once in brackets, so the person can match it later. When the person is still lost after the rewrite, ask which sentence lost them, with a guess, and rescue that one sentence.

## Check

- Every fact from the list appears in the rewrite.
- No fact in the rewrite is new.
- Every project term matches the glossary in spelling and meaning.
- Each sentence holds one idea.
- The reply makes no claim of certified simplified English.
