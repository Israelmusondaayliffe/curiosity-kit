# Open-ended intake

[SKILL.md](../SKILL.md) sends one case here: the user wants something built and no concrete approved plan defines it. Everything else stays with the entry, including simple questions, small edits, direct specialist requests, introductions and approved plans. A build request that arrives already scoped goes straight to [delegate.md](delegate.md).

## 1. Name the outcome

Write the end the user wants in their own words, then write how the owner will recognize it.

Done when the recognition reads as a pass or fail check that the entry can freeze.

## 2. Audit before asking

Inspect what the user has permitted: files they pointed to, existing work and stated constraints. Research real unknowns inside that permission. A source you have no access to stays closed. A grant that was never given stays absent. Record each one as a gap only the user can fill.

Done when every open point is labelled observation, inference or guess, with its source.

## 3. Choose the lightest path

An express request to be interviewed, or a yes to one offer of an interview, goes to path 3. Otherwise take the first path that fits:

1. **Nothing open changes the work.** Go to the playback in step 5.
2. **Open points change the work.** Resolve them one decision at a time, the most consequential first, each with your recommended answer and its reason. Ask only what changes the work, then play back every assumption still unresolved, labelled as a guess. When several points remain that only the user can settle, you may offer an interview once. Start one only on a yes.
3. **Interview agreed.** If the owner of the result runs its own interview, run that one under the owner's boundary in [neighbors.md](../references/neighbors.md). Otherwise use the grill below.

"Build me X" is a build request, however many gaps it has. It never starts a grill on its own. A request for help deciding gets help deciding. A strategic deep interview belongs to Strategy Room on express request, and an interview about assistant setup belongs to Harness Engineering, kept to the setup the user asked about.

Mark each open point the acceptance test depends on as **mandatory**. A playback with an open mandatory point cannot be approved. While asking is still open, ask that point. Otherwise salvage the work that does not depend on it and hold the rest.

## 4. Grill

**Asking**
- Open by telling the user they can stop at any time. Then ask.
- Ask one question per exchange. Each question carries your recommended guess and the reason for it, so "yes" is a complete answer.
- Work through known facts to confirm, then visible gaps, then unstated habits, then unexpected failures.
- Track in working memory: independent questions asked, answers received, the pending question, any extension and what each answer changed. Count asked and answered separately. A rewording or follow-up on the same point counts once. Both counts, the pending question and any extension carry through a pause and a resume.
- Ask 15 to 150 independent questions while the user stays willing. At 150 asked, close: label every remaining point as a guess and ask nothing further. Go past 150 only when the user expressly extends, and only as far as they extend.

**Stopping**
- **A stop to the questions, at any count, including before the first question.** Words such as "enough" or "stop asking" end the questions at once. Ask no closing question. Label every remaining point as a guess, record both counts, such as "stopped with 6 asked and 5 answered", and state the smallest remaining decision as a statement. Then give the best-effort playback in step 5.
- **A bare "stop" of unclear scope.** When it could mean the whole task as well as the questions, end the questions as above and also halt every effect: continue nothing and start nothing until the user directs again. Ask nothing about what they meant.
- **Silence.** The interview is paused and the pending question stays pending. Keep permitted audit, research and safe independent tasks moving. Start no new build and assume no answer or grant. The user's return is handled in [continuity.md](continuity.md).
- **Task cancelled, at any point in intake.** The work ends at once, not only the interview. Ask nothing, start nothing new, skip step 5 and report only what already took effect, as in [continuity.md](continuity.md).
- **Summary.** When the user asks for a summary, give the answers, the labelled guesses and the pending question. A summary reopens nothing. Questioning resumes at the pending point only when the user chooses to continue.

Done when the user has stopped or cancelled, when the question limit is reached at 150 or at the end of the user's extension, or when every mandatory point is answered and the count is inside the range.

## 5. Play back and hand off

Give one playback: the outcome, the recognition check, and each decision labelled user answer, evidence or guess. Approval covers that playback only. Accepted decisions keep their boundary, so a later change reopens only the points it touches. Then take the line that fits:

- **No stop.** Ask for agreement on build scope the user has not already approved. Hand on only scope the user approves or an existing grant covers.
- **Stopped, by the user or at the question limit.** The playback is the labelled best-effort result. Ask nothing, keep unapproved build scope pending and hand on only work the user already authorized. After a bare stop of unclear scope, hand on nothing.
- **Task cancelled.** Skip this step.

Hand on through [delegate.md](delegate.md).

## Example: kiln slots

A first-time user writes: "I teach pottery. Can you make something so my students can see which kiln slot they have?" The task came first, so it goes first, with no tour. No plan exists, so this is intake.

- **Outcome.** Students check their own slot without messaging the teacher. Recognition: a student finds their name and next firing slot on a phone without help.
- **Audit.** The attached sign-up sheet is an observation. It shows one editor column and 14 students. It names no hosting place and gives no publish grant. Both are gaps.
- **Path.** The build will belong to Web Product Studio. Several open points are the teacher's to settle, so Chief offers an interview once: "I have a few questions about how the page should work. Would you like me to ask them one at a time?" The teacher replies "yes, ask away". That express yes starts the grill, which opens by saying the teacher can stop at any time.
- **Question 1.** "Should students only view slots, with you as the only editor? My guess is yes, because your sheet has a single editor column." The answer is yes.
- **Question 2.** "Should names show in full? My guess is first name and initial, because the whole class will see the page." The answer is first names only.
- **Question 4.** The teacher replies "enough, just make it" instead of answering. The grill stops with 4 asked and 3 answered, and nothing further is asked. Two points become labelled guesses: a phone-first layout, and the teacher refreshing slots from the sheet by hand. Where the page lives is mandatory and still open, so the playback covers a locally built and tested page. The stated next decision reads: "Publishing needs a place and your go-ahead." The playback asks for no agreement. The teacher's "just make it" already covers the local build, so that build goes to [delegate.md](delegate.md) and publishing stays pending.

The following week the same teacher asks to "add the March slots". That is a small edit, and the entry handles it with no intake. "Should I charge for kiln time?" is a request for help deciding, and it gets a direct answer.
