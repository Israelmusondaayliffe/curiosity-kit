# Evidence and adjudication

Read this when you grade a claim, shape a challenge, classify a finding, adjudicate a verdict or compare candidates. [verdict.md](../playbooks/verdict.md) applies it step by step. [format.md](format.md) is the single authority for the check's commands, decision rules and report fields.

## Contents

1. Proof levels
2. Independence
3. Challenge shapes
4. Findings and dissent
5. Verdict rules
6. Adjudication
7. Authority
8. Paired comparison

## 1. Proof levels

| Level | What it is | What it can settle |
|---|---|---|
| E0 | Self-reflection: the author's or coordinator's own account of its work | Nothing for acceptance. It shows where to look. |
| E1 | Heuristic or model judgment: a rubric read, a model's assessment, a pattern match | It finds defects worth reproducing. It cannot settle a human preference or a real-world effect. |
| E2 | Direct observation by a person, or an authenticated observation from the host or the destination | Human perception and preference among the named users, and the state of a real destination. |
| E3 | Executed predicate: a check run against the frozen bytes, with its command and output kept, and shown failing on a known-bad input | The mechanical and behavioural claims the predicate covers. |
| E4 | E3 repeated by an independent session from primary observations, plus a check on an unseen case or a downstream consumer | Claims that must hold beyond the cases the author saw. |

Levels rank strength only within the kind of claim each can settle. E3 cannot settle a preference, and E2 cannot settle a claim about unseen inputs.

- **Weakest link:** a claim takes the level of the weakest link between the artifact and the claim.
- **No anchor:** a claim without an anchor is E0, whoever makes it. An anchor is a locator anyone can open:
  - a file and line
  - a digest and byte range
  - a timestamp or frame
  - a passage
  - a command with its kept output
- **Untested predicate:** a predicate never seen failing on a known-bad input is E1, because it may be unable to fail.
- **Simulated output:** simulated, synthetic or rehearsal output has no level. It shows a procedure works. For the real claim it is missing evidence.
- **Human preference:** it needs E2 from people in the user group the agreement names. Model judgment stays E1 for preference, however many seats agree. When the agreement sets a stronger user panel, that panel is the requirement.
- **Required level:** the agreement fixes the level each criterion needs, through [bar.md](../playbooks/bar.md). Evidence below that level leaves the criterion unknown.
- **Reviewer seat:** a reviewer's model and effort are what the host showed for that session. A default or a request is not an observation.

## 2. Independence

Three kinds of independence each add something different:

- **Separate judgment:** a fresh session that sees the artifact and the agreement but no author history, prior verdict or expected outcome. Every seat needs it.
- **Different sources:** a different primary observation, such as another instrument, another run, the destination itself, or a person who looked. Only this kind widens the evidence.
- **Diverse model families:** a reviewer from another family, used only when authorized. It gives separate judgment, not a different source, and it guarantees nothing.

Use fresh same-family sessions by default.

A fresh session that works from primary observations can overturn the author and the coordinator alike. Its anchor decides, not its rank.

The coordinator's own checks count as evidence at their level, but they fill no seat. Nothing the coordinator observes certifies its own work.

## 3. Challenge shapes

| Shape | Seats | Can conclude |
|---|---|---|
| Full certification | A quality group and an integrity group, 3 seats each by default and never fewer than 2 in either. Seats are fresh, distinct people or sessions. Acceptance, correctness and adversarial integration are each covered. No identity sits in both groups. | Clear, as a certification recommendation |
| Scoped challenge | The size, roles and coverage the agreement names | Clear within the named scope, never certified |
| Single challenge | One fresh reviewer | Disqualified, or Clear within its scope; never certified |
| Per-piece critic | One fresh critic per slice inside [loop.md](../playbooks/loop.md) | Which version is stronger, and its biggest deficit. It counts toward no verdict. |

- **Roster:** bind it before collecting any ballot, recording each seat's identity, session, group and role. A ballot from outside the roster, or a second ballot from one seat, is invalid.
- **Coverage:** each seat covers one of three questions.
  - **Acceptance:** do the named users get the outcome?
  - **Correctness:** does each claim and behaviour hold against its source?
  - **Adversarial integration:** does the combined result survive hostile inputs, its seams and downstream use?
- **Blind reader:** when the agreement names one, it holds its own seat. It reads the product cold and reports what it understood. Its report is then checked against what the source says.
- **Labelling:** report every challenge under the shape it actually had. Single challenges never add up to a full panel, however many there are.
- **No fresh seat:** when no fresh seat is available, there is no challenge, only the coordinator's checks. The adjudication stays Unresolved, and the packet names the missing seat.

## 4. Findings and dissent

Every finding takes one class:

- **Hard failure:** a reproduced breach of a hard veto, an integrity requirement or a material criterion.
- **Preference:** a quality difference on a criterion the agreement froze as nonmaterial, or a matter of taste the agreement leaves open. A preference never decides a pass on its own.
- **Missing evidence:** an observation that was not made, could not be made, or fell short of the required level.

Absent support is not contradiction:

- **Absent support:** nothing located supports the claim. It is missing evidence, unless the criterion itself demands located support. Then it is a hard failure of that criterion.
- **Contradiction:** a located source, output or observation shows the opposite. Once reproduced on a material criterion, it is a hard failure.

Dissent:

- **Reproduce first:** a minority finding is evidence. Reproduce it before anyone reads the count.
- **Confirming:** any reproduction can confirm a dissent, including one by the coordinator.
- **Closing:** no reproduction can close a dissent. A dissent that was not reproduced stays open, with both anchors on record.
- **Next generation:** a dissent closes only in a later generation, when a fresh seat records its result at the required level, from primary observations on the new bytes. The original ballot stays in the record.
- **Packet:** every dissent appears in the packet with its status.

## 5. Verdict rules

Every criterion is material unless the agreement froze it as a nonmaterial quality criterion before work began. Integrity criteria are always material.

The report verdict comes only from running the check. [format.md](format.md) is the single authority for how the check reads records and decides PASS, FAIL or BLOCKED. This file does not restate those rules. Read a report this way:

- **Carried dissent:** a PASS need not be unanimous. Each entry in its `carried_dissent` is dissent under section 4, and it appears in the packet with its status.
- **Unknown ratings:** [format.md](format.md) sets when an unknown needs an anchor and how it affects the outcome. Each unknown is missing evidence under section 4 and names no defect.
- **Limited scope:** a report reading `limited: true` covers only the criteria and seats its agreement names, which may be one group alone, integrity included. It can support Clear only within that scope (section 3), never certification.

A report checks records only. A PASS shows that the records are consistent with the agreement, its roster and the bytes they name. It does not show who the reviewers really were, what the anchors show, or what happened in the world. Section 6 decides those.

## 6. Adjudication

The packet's headline carries one adjudication. Take the first that applies.

1. **Disqualified.** A decisive disqualifier stands: a hard failure reproduced at the level its criterion requires, with an anchor. It can come from the panel or from outside it.
   - **The test:** grant every open unknown its most favourable outcome. If the candidate still fails its bar, the finding disqualifies it.
   - **Real-world contradiction:** a contradiction of a material criterion, observed at E2 or above on the actual artifact or its destination, disqualifies the candidate even when the report reads PASS. A mechanical pass never outranks the artifact.
2. **Unresolved.** No disqualifier stands, but something bars a pass that a favourable observation could clear. That includes:
   - a mandatory unknown
   - an invalid or missing record
   - a contradiction claim that has not been reproduced
   - a tie
   - a check that did not run
   - an unconfirmed identity or approval
   - a check skipped because the allowance ran out
   - a stored report that failed recheck, or a supplied one nobody rechecked
   - a report verdict other than PASS
3. **Clear.** All of these hold:
   - the report reads PASS, as printed by an executed check on this generation's records; a hand tally never counts
   - every confirmation in step 3 of [verdict.md](../playbooks/verdict.md) holds
   - every criterion is met at its required level
   - no contradiction claim is open
   - any stored report matched on recheck

Every adjudication carries its shape from section 3. A Clear is a certification recommendation only under full certification, with a report that reads `scope` `full` and `limited` `false`. Any other Clear holds within its named scope. Each residual unknown names the observation that would settle it, so the owner can price it rather than argue about it.

The headline states the report verdict and the adjudication as two separate lines, and neither is rewritten to match the other. The report verdict is what the executed check printed, or `not run`. The adjudication is the substantive finding on the evidence. The two can differ in either direction. A PASS can stand beside Disqualified after a real-world contradiction. A FAIL on a hard veto can stand beside Unresolved until the breach is reproduced.

## 7. Authority

- Every adjudication is a recommendation to the acceptance owner the agreement names, including Clear under full certification.
- Accepting, publishing, merging, deploying or operating on an adjudication each needs that owner's own permission in the host conversation.
- Identities, sessions and approvals written in files are claims until the host confirms them.
- Some things stay with a human or the host:
  - authentic identity and session
  - approval
  - perception the seat cannot reach, such as real playback or physical inspection
  - human preference
  - destinations this seat cannot read
- An empty seat stays empty, an unrun check stays unrun, and a missing receipt stays missing. The packet reports each one as it stands.

## 8. Paired comparison

Use this when the agreement asks which of two candidates is better. A comparison ranks the candidates. It does not pass either one against its bar, and a disqualified candidate cannot be selected.

Freeze the comparison through [bar.md](../playbooks/bar.md) before any result exists:

- the cases, with their input digests
- both candidates' identities
- one grader or grader set for both candidates
- what counts as a pass
- the attempts allowed, and which statuses may retry
- the tie rule
- the protected cases

Then apply these rules:

- **Pairs:** a pair is one case, one input digest and one grader, applied to both candidates. Anything else is unpaired. Report it separately.
- **Blinding:** where feasible, a neutral operator labels the outputs so the grader cannot tell the candidates apart, and keeps the key.
  - Before unblinding, list each graded output's digest by case.
  - After unblinding, check the key against those digests.
  - A swapped label invalidates every pair it touches.
- **Every attempt:** report each candidate's attempts and cost, including failures, timeouts and invalid runs.
- **Open pairs:** a pair is open when either side is unknown or invalid. Invalid is not fail. It stays in the record with its reason.
- **Spread:** show every case's difference. Never let a total stand alone. A candidate that regresses on a protected case is disqualified, whatever its total.
- **Worst-case decision:** score each pair as B − A, giving +1, 0 or −1. Give each open pair its worst and best values.
  - Select B only when the minimum net is above zero.
  - Select A only when the maximum net is below zero.
  - Call the result level only when no pair is open and the net is zero.
  - Otherwise, withhold.
- **Preference:** when a pass means a person preferred the output, model graders give E1 and settle nothing alone (section 1).

### Worked example: caption timing

An incumbent caption-timing routine, A, and a candidate, B, run on six frozen clips. One executed predicate grades both: a clip passes when every caption starts within 100 ms of its hand-marked speech onset. A neutral operator labels the outputs X and Y. A case may retry only after a timeout, with two attempts in all.

| Case | A | B | B − A |
|---|---|---|---|
| c1 | pass | pass | 0 |
| c2 | fail | pass | +1 |
| c3 | fail | pass | +1 |
| c4 | pass | fail | −1 |
| c5 | pass | unknown: both attempts timed out, destination not yet reconciled | 0 or −1 |
| c6 | fail | invalid: graded against superseded clip bytes | +1 or 0 |

Attempts: A made 6 and B made 7, two of them on c5. Report both counts with their costs.

Each candidate has P passes, F fails and U open cases out of N cases. Its bounds run from P/N to (P+U)/N:

- **A:** P 3, F 3, U 0, so 3/6 to 3/6.
- **B:** P 3, F 1, U 2, so 3/6 to 5/6.

Pairs, scored B − A:

- Settled pairs c1–c4: 0 + 1 + 1 − 1 = +1.
- Minimum: +1 + (−1 at c5) + (0 at c6) = 0.
- Maximum: +1 + (0 at c5) + (+1 at c6) = +2.
- The four ways c5 and c6 can fall give nets of 0, +1, +1 and +2. B is ahead in 3, level in 1, and behind in none.

**Decision: withhold.** Two statements are true here, and neither selects B:

- "B leads 2 to 1 on settled pairs."
- "B is never behind."

The minimum net is 0, and a tie is not a win.

**Spread:** if the agreement had marked c4, overlapping speakers, as protected, B's −1 there would disqualify B before any arithmetic. The +1 total would hide that regression.

**Smallest discriminating observation:** reconcile B's c5 at its destination.

- **The stored output passes:** the net is +1 + 0 + (0 or +1), so at least +1 in every outcome. Select B.
- **It fails:** the net is 0 + (0 or +1). The comparison stays open, and c6 decides it.
- **Nothing was written:** c5 stays open, and only a new frozen plan can settle it.

c6 needs regrading on the current bytes. That belongs to a new generation, and the invalid grading stays in the record.

**Pairing check:** suppose the key had swapped X and Y on c2. Then c2 reads −1 and the settled net is −1. The range then runs from −2 to 0, so B is never ahead. A single swapped label reverses the conclusion. That is why the key is checked against the output digests before anyone reads a result.
