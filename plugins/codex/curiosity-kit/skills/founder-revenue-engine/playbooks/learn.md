# Learn from buyers and from the founder

Pick the route from the founder's words.

- **Ordinary request**, such as "give me interview questions", "summarize these call notes" or "what did she mean by this": answer it directly with Customer discovery.
- **Founder grill**, only when the founder asks to be grilled, interviewed or questioned one at a time: follow Founder grill.

## Customer discovery

### Before the calls

Write the decision this round informs and the answer that would change it. Synthetic example: "Decide whether practice owners or office managers are the first buyer. An owner naming the spend as theirs moves the frame to owners."

### Questions

Ask about real past events.

- **Last time:** "Tell me about the last time you <did the workflow>. What happened first?"
- **Cost:** "How long did that take, and who did it?" "What did it cost when it went wrong?"
- **Tried:** "What have you tried for this, and what happened with it?"
- **People:** "Who else was involved? Who approved the spend?"
- **Trigger:** "What made you look for something different, if anything did?"
- **Data:** "Where does the information for this live, and who can export it?"

Rewrite each leading question into a past event.

| Leading | Past event |
|---|---|
| "Would you pay for a faster rota tool?" | "Walk me through the last rota you built. How long did it take?" |
| "Is reconciling deliveries a big pain?" | "When did a delivery count last fail to match? What did you do?" |
| "Do you like our idea?" | "What are you using for this today?" |

Discovery calls carry no pitch. Praise goes in the log as praise.

### Recording

One line per claim: verbatim quote, speaker role, buying unit, date, and the question that drew it. Put your interpretation on its own line marked `reading`.

### Contradictions and corrections

- **One speaker, two claims:** keep both with their times. Ask for the specific instance and its cause before calling them a conflict. Record a contradiction only when both cannot be true, and keep it open until the speaker settles it.
- **A speaker corrects themselves:** the correction holds for that claim. Keep the original line marked `corrected on <date>`.
- **Two people in one unit disagree:** keep both under their roles. The account of the person whom a document or their own words show holding the budget decides budget facts, the user's decides workflow facts, and the data owner's decides data facts. When roles overlap or are not shown, record the disagreement as open.
- Keep each claim as said. Two claims stay two claims.

Synthetic example: a pharmacy owner says "we never lose stock to temperature". Ten minutes later she says "we binned two vaccine trays in March". Both lines stay. The follow-up asks why the trays were binned. Expiry leaves both claims true. A temperature fault opens a contradiction, kept with both lines until she settles it. Then ask what the trays cost.

### User, purchasing authority, data access

For each unit record three fields:

- **User:** who does the work.
- **Purchasing authority:** who can commit money, and up to what amount without further sign-off, as stated or seen in a document.
- **Data access:** who controls the data the offer needs and who can grant access.

One person may hold all three. Record that only when they say so or a document shows it.

### Workarounds

Describe each workaround by what it is, time spent, money spent, errors, and who maintains it. A workaround, however costly, establishes no pain, desire, authority or budget on its own. Staff time already paid for shows no money free to spend. A buyer content with a smooth workaround counts against urgency. Ask whether the buyer treats it as a problem worth paying to change, and record the answer with its speaker.

### After the round

Return claims by unit, open contradictions, the three roles per unit, workarounds, and which way the decision moved. Commitments seen during calls go to `playbooks/measure.md`.

Done when every claim has a speaker role, unit, date and question.

## Founder grill

### Start

Confirm what the grill feeds: the find frame, the offer, a pilot plan, or another deliverable the founder names. Number from Q1, or resume from the log.

### Each turn

Ask one question. Add your tentative guess and the reason for it, so the founder can answer yes, no, or correct it. Then wait.

Synthetic example:

> Q4. Who signs for this in a two-dentist practice? My guess is the senior dentist, because the price you gave sits above what office managers usually approve alone. Correct me if your calls showed otherwise.

### What to ask, in order

Cover the gaps of the target deliverable first. Then walk:

1. buying unit and ICP
2. exclusions and opt-outs already known
3. trigger events
4. the current workaround and its cost
5. user, purchasing authority and data access
6. price basis and stage limits
7. channels where these buyers can be found
8. objections already heard
9. what would make the founder drop this market

### Four quadrants

Tag each answer:

- **Known known:** the founder states it and can point to evidence.
- **Known unknown:** the founder knows it is open or says it depends. Record what it depends on.
- **Unknown known:** something the founder does or believes without having said it. Draw these out with "What would surprise someone watching you sell this?" and "What do you check that you have never written down?"
- **Unknown unknown:** a gap neither of you saw until a comparison or a question exposed it. Each becomes a field test or a frontier item.

### Count

Ask at least 15 questions unless the founder stops. After Q150, ask nothing more, not even whether to continue. Finish as in Stop with `paused at Q150`. Ask Q151 only when the founder explicitly asks to continue.

Log each turn: `Q<n> | question | guess | answer | quadrant | change to the deliverable`.

### Resume

When the founder returns, read the log, state the last question number and the next open gap in one line, and ask Q<n+1>.

### Stop

When the founder says stop or enough, stop asking at once. Then:

1. Fill each open gap with a labeled guess: `guess, not confirmed: <guess>, because <reason from the log>`. A guess draws only on the founder's answers and the reasons already stated.
2. Leave every fact the founder never gave as `unknown`. Numbers, names, customers and quotes appear only when the founder supplied them.
3. Write `stopped at Q<n>`, or `paused at Q150`.
4. Produce only the deliverable the founder asked for, with no next tasks and no further question.

Done when every gap in the deliverable is answered, guessed with a label, or marked unknown, and the question count is recorded.
