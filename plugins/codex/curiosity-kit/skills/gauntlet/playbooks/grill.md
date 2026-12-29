# Grill

Ask the one question that would most change the bar, then wait for the answer.

## Decisions first

- Run a grill only when the owner explicitly invites one, for example "grill me first" or "interview me before you plan". Talking about grilling is not an invitation. Without an invitation, go straight to [bar.md](bar.md) and list what is unknown there.
- Ask one question per turn. Each question carries exactly one reason and one provisional guess.
- "Stop" works at any count, including zero.
- A guess never grants authority.
- Scope the owner has already given stays closed.

## Each turn

Choose the question whose answer would most change one of these: the decision, the user outcome, the failure threshold, the vetoes or the acceptance owner. Write it in this form:

```
Q7 · blind spot
Who reconciles the export against last month's figures?
Why: a person comparing totals by hand and a script diffing bytes fail on different changes, so the reconciler decides which threshold matters.
Guess: a finance analyst.
```

A turn holds one answerable thing. "Who accepts the result, by when, and in what format?" is three questions. Ask "Who accepts the result?" now and keep the other two for later turns.

## Four kinds of knowledge

Tag every question with its kind. Across the interview, cover all four. The examples below show only the question line. Each one still goes out with its own single Why and Guess.

| Kind | What it hunts | Example |
|---|---|---|
| Known fact | Something the material implies, confirmed before you build on it | "The brief says the 3.2 export is correct. Is that the version users trust today?" |
| Recognized gap | Something the owner knows is missing | "You said the timeout is somewhere around a minute. What is the real limit?" |
| Unstated expertise | Something the owner knows from doing the work and has not written down | "When this report was right in the past, what did you look at first?" |
| Blind spot | Something neither of you has raised | "If the fix makes imports faster, what downstream job assumes they are slow?" |

Blind spots come from rival explanations, from users downstream of the one named, and from the inverse of the stated failure.

## Challenge premises, keep scope

When the material contradicts a premise, put the evidence in the question and let the owner decide.

> Q3 · known fact
> The run log shows the input cut off at the 8,000-token mark (line 212). Should the bar require a full-input test before any model change?
> Why: if the input is truncated, switching models fixes nothing.
> Guess: yes.

Compare these two cases:

- **The owner excluded mobile layouts.** Do not ask whether to include them. You may ask how the exclusion affects a criterion that is still in scope.
- **The owner stated a premise without evidence and the logs contradict it.** Ask, as shown above.

## Count

- A willing guest gets at least 15 and at most 150 questions.
- Count every question across sessions and resumes.
  - Record the count in the [ledger](../assets/ledger.json) when the current mode writes state.
  - When it does not, show the Q-number in each question so a resume can recover the count from the transcript.
- A pending question that is asked again keeps its number. Corrections do not count as questions.
- Only the owner's explicit invitation extends the grill past 150 or restarts it after a stop or a cancel.
- If useful questions run out before 15, look for blind spots first. If none are useful, say so and offer to deliver. The owner chooses.

## Answers

- **An answer:** record it under its Q-number and update the draft bar.
- **"Yes" or "go with the guess":** the guess becomes the owner's answer for that fact or preference.
- **A correction of an earlier answer:**
  1. The newest answer wins.
  2. Keep the old answer, marked superseded.
  3. Recheck every guess and bar line that relied on it.
  4. Say what changed in one line.
  5. Ask the next question, unless the grill has ended.
- **"Skip", or "that's beside the point":** drop the question and mark its item unknown.
- **An answer that opens a new gap:** the next question may follow that gap.

## Ending

| Owner signal | Effect |
|---|---|
| "Stop", "enough" or "go ahead", at any count | Deliver now. The draft bar marks each unconfirmed guess as a guess and each unasked item as unknown, and notes "stopped at N". The delivery contains no question, and no question follows it, pending ones included. |
| Silence | Pause. Deliver nothing and assume nothing. The next session asks the pending question again under the same number. |
| "Cancel" | Unlike a stop, deliver nothing: hand no draft bar to bar.md, promote no guess and ask nothing further. Keep the recorded answers and the count, so an invited restart continues the numbering. Cancelling ends only the interview. |
| 150 reached | Deliver as for a stop. Continue only if the owner explicitly invites it. |

## Authority

Answers settle facts and preferences. They never permit an action. Permission to run work, change setup, accept a result or publish comes only from the owner's own words in the host conversation, for that action.

- Never place a permission inside a guess. When the work reaches an action, ask for the permission as its own plain request.
- A guess left on a mandatory bar item keeps that item unknown, so the bar cannot be approved.

Deliver to [bar.md](bar.md).
