# Develop: seed to pages

Use this playbook for story work: developing a seed, revising a draft or timing a locked script. Each scene carries one **turn**, unless it is built as observation with no turn. In a turn, someone or something notices a trigger, holds, and changes task. For feed shorts and recurring series, also read [serial-and-short.md](serial-and-short.md).

## 1. Intake

- **Settled decisions:** reuse every decision already made in this conversation or in the supplied files, and list them as settled. A direct answer, rejection or correction from the person overrides any guess, and any earlier answer or file text it supersedes. List the superseded item beside it.
- **Seed or draft:** develop it through steps 3 to 6.
- **Locked script:** keep every word, speaker and line order. Development appears beside the script as turn cards, timing and notes. A line that cannot fit becomes a proposal for the person to decide.

Done when the settled list, the open items and the script status (seed, draft or locked) are written.

## 2. Grill, only when asked

Run a grill only when the person asks to be questioned. Otherwise draft at once and label each assumption.

- **Count:** announce a planned count, usually 15 to 150. Plan near 15 for one spot and near 150 for a series bible. Number each question, as in "Q9 of 40".
- **One question per message:** give its class, your best guess, the reason for the guess and the tradeoff the guess accepts. The four classes are:
  - **known:** a fact the material states, put to the person to confirm
  - **unknown:** a gap the material leaves
  - **known unknown:** a choice that depends on something; name what it depends on
  - **unknown unknown:** a question found by comparing with similar films, which the person may not have considered
- **Example question:** "Q9 of 40, known unknown. Does the captain ever say aloud that he knows about the dog? Guess: never, because his silence is what Mirela must discover. Tradeoff: the reversal then depends on the water bowl in scene 3 reading at a glance."
- **Answers:** "yes" or "go with the guess" makes the guess the answer. A direct answer settles the fact in the person's words. "No" without a replacement rejects the guess and leaves the item open. Only an unanswered question stays an assumption.
- **Corrections:** never ask a settled item again. A late correction reopens only the decisions that depend on it. Name those decisions and ask about them one per message.
- **Stop:** stop at once on "stop", "enough" or a request for the draft. Deliver one draft that marks each unanswered item as "Assumed (Q14, unanswered): ..." and each rejected guess with no replacement as "Open (Q14, guess rejected): ...". Offer no menu of versions.
- **Limit:** at 150 questions, stop and deliver the draft. Continue past 150 only when the person explicitly says to.
- **Resume:** take the count and the settled list from this conversation or from material the person supplies. Continue numbering after the last question asked. An answer recalled from anywhere else is a question to ask again. When the count is unknown, say so and number from the point the person confirms.

Done when every question asked has an answer, an accepted guess, a labelled assumption or a labelled open item.

## 3. Premise to scene

Write these, in this order:

1. the premise in one sentence
2. the audience
3. the stakes
4. each side's tactic, including the opposing tactic
5. the dramatic question for each scene
6. the scene in playable present tense
7. the dialogue
8. the beat list
9. the coverage

Done when each scene's prose shows only what a camera or microphone can record.

## 4. Turn card per scene

A turn card has these fields: noticer, observable trigger, hold, old task and new task, frame owner during the hold, and knowledge change.

- **Noticer:** a person, an animal or a machine can notice. When nothing in the film notices but the scene still turns, as in a landscape that changes, a process or an abstract film, the viewer is the noticer. Record the before state, the visible change and the after state.

- **No turn by design:** a scene built for observation alone says so and states its purpose, as in "No turn: establishes the fog." It gets no noticer, trigger or hold. Its card records the purpose and what the scene must show by its last frame.
Done when every scene has a card or a declared exception.

## 5. Time the turn

Use zero-based half-open frame intervals at the project rate, unless the person supplies another convention. For each interval, give the last included frame and the clock time. Convert inclusive ranges explicitly: frames 48 to 77 inclusive become [48,78).

When the timing overruns, in text or in a viewed animatic, simplify the story before accelerating speech. Work in this order:

1. cut a line that explains
2. merge beats
3. drop a setup
4. split the shot at contact
5. ask for a longer duration

Speed up speech only when the person asks, and keep the hold at its full length.

Write beats so they transfer to the project file. Beats run contiguously from 0 to the shot duration, each holds at most three action sentences, and speech stays in dialogue. Timing from the text, by counting frames and reading lines aloud, is a plan. Only a rendered animatic watched at speed, at the project rate, is timed. Mark a text-timed table "planned, not timed against an animatic". To bind an animatic to its bytes, follow references/media-ledger.md for the exact command.

Done when the timing table shows, inside the duration, the turn, the hold and the cut, or for a no-turn scene its purpose and its last frame, and says whether it is text timing or viewed at speed.

## 6. Knowledge ledger

Use one row per scene, one column per character and one column for the audience. Record what each one knows at scene end. Before writing a later scene, check it against every earlier row:

- nobody acts on knowledge they do not hold yet
- nobody loses knowledge they already hold

A film with no reversal records "no reversal" and keeps the audience column.

Done when every later scene passes both checks.

## Worked example: Rope Dog, scene 1 of 3

**Seed:** a deckhand hides a stray dog on the last ferry of the season.

- **Premise:** deckhand Mirela smuggles a stray aboard the season's last ferry. Captain Aurel, who must report it, chooses to protect her without telling her.
- **Audience:** all ages, in a four-minute short.
- **Stakes:** if the dog is found, it is put ashore and Mirela loses her berth.
- **Tactics:** Mirela keeps working the rope wherever Aurel looks. Aurel inspects by ear: he whistles and he listens.
- **Dramatic question:** will Aurel find the dog?

**Scene in playable present tense:** Aurel walks the rail, knocking each cleat with a knuckle. Mirela coils rope over a lump that breathes. Aurel whistles two notes at the gulls. The coil twitches. He stops and looks at it. Mirela keeps coiling. He points her to the stern.

**Dialogue:** Aurel says "Stern lines. Now." Action: he points past her. Reaction: Mirela hesitates, then leaves the coil.

**Shots:** two, with the cut on the twitch. Scene 1 runs 6 s at 24 fps, 144 frames in [0,144), last frame 143. Shot 1 runs 2.5 s, 60 frames in [0,60). Shot 2 runs 3.5 s, 84 frames in [0,84).

| Shot | Beat | Seconds | Frames | Last frame | Action |
|---|---|---|---|---|---|
| 1 | 1 | 0.000 to 1.500 | [0,36) | 35 | Aurel walks the rail knocking cleats. Mirela coils rope over a breathing lump. |
| 1 | 2 | 1.500 to 2.500 | [36,60) | 59 | Aurel whistles two notes at the gulls. |
| 2 | 1 | 0.000 to 0.500 | [0,12) | 11 | The coil twitches in the foreground. Aurel stops behind it. |
| 2 | 2 | 0.500 to 1.500 | [12,36) | 35 | Aurel holds on the coil. Mirela keeps coiling. |
| 2 | 3 | 1.500 to 3.500 | [36,84) | 83 | Aurel turns and points Mirela to the stern. She leaves the coil. |

Each shot's beats start at 0 and run contiguously to its last frame: 59 for shot 1 and 83 for shot 2. Shot 2 starts at scene frame 60 (2.500 s). The line starts at shot 2 frame 42 (1.750 s), which is scene frame 102 (4.250 s). The table is text timing: planned, not timed against an animatic.

**Turn card:**

- **Noticer:** Aurel.
- **Trigger:** the coil twitches at his whistle.
- **Hold:** 1.000 s, shot 2 frames [12,36), last frame 35, 0.500 to 1.500 s in the shot. In scene time that is frames [72,96), 3.000 to 4.000 s.
- **Task:** from inspecting the deck to sending Mirela away from the coil.
- **Frame owner:** Aurel during the hold, standing behind the coil, which fills the foreground of shot 2.
- **Knowledge change:** Aurel learns about the dog. Mirela does not learn that he knows.

**Simplify before accelerating:** in this example, the first text timing ran 7.4 s. It included Aurel asking "What's in there?" and Mirela answering "Old rope." Cutting both lines fits the scene to 6 s at unchanged speech pace and keeps the hold. It also protects the reversal, because the question would have told Mirela that he suspects. Whether the hold reads at 1.000 s stays pending until someone watches a rendered animatic of both shots at speed.

**Coverage:** Aurel owns shot 1, the approach and the whistle. The cut lands on the twitch, so shot 2 opens on the coil in the foreground with Aurel stopping behind it, shares the coil through the hold and ends with Mirela owning the release as she leaves. Cutting at the twitch, instead of chaining one move, gives the trigger the first frame of its own shot.

**Knowledge ledger:**

| Scene | Mirela | Aurel | Harbour officer | Audience |
|---|---|---|---|---|
| 1 deck | hides the dog; believes Aurel is unaware | learns of the dog at the turn | absent | knows what both know |
| 2 gangway | at the stern, hears nothing | tells the officer "None aboard" | believes no animal is aboard | knows Aurel lied for her |
| 3 night | finds a water bowl by the coil; learns that Aurel knows | knows; does not know she found the bowl | absent | sees the reversal complete |

The ledger rejects two tempting lines. If Mirela thanks Aurel in scene 2, the line fails because she does not know yet. If Aurel searches the coil in scene 3, the scene fails because he already knows.

**Non-human variant:** in scene 3, the dog drinks before Mirela sees the bowl. Told from the dog's side, scene 1's turn belongs to the dog. It hears the whistle, holds, and chooses stillness over answering. The ledger then gains a dog column that holds only what the dog can perceive.
