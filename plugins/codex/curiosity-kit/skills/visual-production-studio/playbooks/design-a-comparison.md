# Design a comparison

Use this when someone asks which family, prompt, reference or preset works better and wants an answer they could repeat next month. The deliverable is a frozen plan sheet. Writing it spends nothing and makes no image. A run is a separate request. It needs the user's go-ahead in this conversation for this sheet, its ceiling and its seat.

Pick the shape that fits the question from the [four designs](../references/experiments.md). Then fill the sheet.

## Find the hidden second axis

Write the question as one sentence with exactly one variable in it. Every other row is a frozen value. Walk the settings row arm by arm and ask who set each value. A value the operator typed is frozen. A value that one arm carries explicitly while the other runs on a family default is a second axis in disguise. Write an equal value into both arms. If that is impossible, list the value under confounders with the reason, and narrow the question to match.

## The sheet

```text
Question: <one sentence, one variable>
Moving axis: <variable> = <arm A value> | <arm B value>
Fixed prompt: <the prompt block, identical in every arm>
Subjects: <briefs or source images, each by visible requirements only>
Matrix: <arms> x <subjects> = <cells>, attempts per cell <k>
Settings per arm: <every control, typed value or "family default">
References: <files, order and role, same in every arm>
Review: codes drawn before any output, order shuffled once, seed <recorded>
Pass line: <one brief property a reviewer can see in the image>
Exclusions: <each, decided now, with its reason>
Confounders: <each, and how it is held or why it cannot be>
Cost: <per attempt, read or hand-calculated> x <cells x k> + review = <ceiling>
Tie rule: <wording>
Stop rule: <wording>
```

Describe subjects only by what the brief requires and the image can show. Leave identity, age and protected traits off the sheet, because a reviewer who reads them in the plan starts scoring them.

Reviewers see a code and an image, nothing more. Codes drawn before generation stop anyone matching code to arm by timing. A refused or truncated attempt stays on the sheet as unresolved, since dropping it shrinks one arm's count only.

## Decide the ending now

Tie: equal passes and no unresolved cells. Report it with each arm's cost. Otherwise, when no arm wins outright, withhold the choice. Stop at the ceiling, when every cell has used its attempts, or early once one arm's passes exceed every rival's passes plus that rival's open cells. Past that point no remaining outcome can change the order.

## Synthetic example

Question: does GPT Image or Midjourney keep the exact label wording across six packshot briefs?

```text
Product packshot of a matte kraft coffee bag on a pale oak shelf, soft window light from the left. The front label reads exactly OAT & EMBER in black serif capitals. Square crop, bag centered, no other text.
```

The first draft was rejected at review. Its settings row showed a stylization value in the Midjourney arm, while the GPT Image arm, on the seat the operator observed, showed no matching control. Family and stylization were moving together. Recovery: keep family as the only axis, record "stylization: no shared control, each arm at its shipped default" under confounders, and narrow the question to "as each family ships". Every other row stays as written.

Return the completed sheet, the fixed prompt in its own block, and any open question that would change the plan. Then stop.
