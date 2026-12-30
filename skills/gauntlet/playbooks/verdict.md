# Verdict

Turn one generation's ballots and observations into an adjudication the owner can act on. The owner should be able to see which evidence overturned which claim, which smallest step is worth funding, and what finally worked. [evidence.md](../references/evidence.md) holds the rules for proof levels, challenge shapes, findings and adjudication. This playbook applies them in order.

## Mode

Each mode has the effects [SKILL.md](../SKILL.md) defines. In this playbook:

- **Opinion:** decide on the supplied material and stop. Run nothing, start no session, dispatch nothing and save nothing.
  - Answer in plain words, without the steps, the packet or the decision note: the decision, whether the work should be held in practice, who can actually accept it, where in the supplied material the deciding evidence sits, the smallest corrective action, and a fresh independent recheck of the final output against the originals. It is a recommendation, not certification.
  - Read the supplied records as evidence at their level. A live observation nobody made narrows the scope. It never cancels a contradiction or a supported claim that the supplied text itself shows, so such a contradiction can still decide.
  - Where a supplied record reports a matching hash or recheck, say what it proves: those bytes equal the named copy. It shows nothing about correctness or meaning.
  - When the owner asks for the formal packet, do steps 1–5, 7–10 and 12 from the records alone. Mark what the records cannot show as `not attempted` and the check as `not run`, label the mode `opinion`, and stop short of Clear ([evidence.md](../references/evidence.md) section 6). A report found among the records is a record, never the canonical report, and the packet never says it matched.
- **Verify-only:** do every step the mode allows. The product and every audited record stay unchanged. Run the authorized read-only checks. Dispatch a reproduction seat only under two conditions: the owner expressly granted the dispatch, and fresh operator records at disjoint locations exist to hold its returns, per [resume.md](resume.md). Otherwise list each would-be dispatch in the packet with its cost, and dispatch nothing. Build and edit nothing.
- **Approved work:** do every step. A funded fix opens the next generation (step 13).

Saving a report or a note needs the owner's permission for that save, whatever the mode. Under verify-only, it goes as a new file to its own location under [dispatch](dispatch.md) gate 7.

When the agreement asks which candidate is better, do steps 1–7 for each candidate. Then compare them as [evidence.md](../references/evidence.md) section 8 gives, and add the comparison to the packet.

## Steps

### 1. Record the seat

Write down what this session has actually shown it can do, and where you saw each capability:

- execute commands
- read the target's bytes
- compute sha256
- play or render the medium
- read the destination
- start fresh sessions

Take any claim about a host's capabilities from [hosts.md](../references/hosts.md), with its date, and recheck it here. Treat a capability you have not observed as absent.

Done when every check the agreement requires is marked observable or not observable. A required check this seat cannot observe is a mandatory unknown.

### 2. Gather the generation

Collect each of these:

- the agreement and its exact digest, and the bar file with the digest the agreement pins under its files
- the roster, with the time it was bound
- every ballot returned, including invalid ballots and ballots from outside the roster
- the frozen target: a commit, or each file's sha256
- each assignment exactly as it was sent
- the generation history from the ledger, through [resume.md](resume.md)

Done when each item is located or listed as missing. Each missing item is a mandatory unknown.

### 3. Confirm what the check cannot see

The check in step 6 shows only that the ballot records are consistent with the agreement, its roster and the bytes they name, under the rules in [format.md](../references/format.md). It cannot see the host or what the evidence means. Confirm each of the following with an anchor:

- The host, not a field in a file, confirms each roster seat's identity and session.
- The roster was bound before the first ballot was collected.
- Each assignment carried the frozen target, the agreement digest, one role, the neutral criteria for that role, the scope and the evidence map.
- No assignment carried a prior verdict, an expected outcome, the author's history, or any operator permission, location or authority from the bar file.
- The return path was rehearsed, and a known-negative probe came back FAIL.
- The panel shape and coverage match the agreement, as [evidence.md](../references/evidence.md) section 3 sets out.
- Every anchor behind a pass on a material criterion opens to what the ballot says it shows.

Done when each item is either confirmed with an anchor or recorded as a mandatory unknown.

### 4. Reproduce before you count

Read the findings, not the totals. Leave the tally unread until this step is done.

Reproduce each of these:

- every failed criterion
- every criterion rated unknown, material or not
- every minority rating on a criterion within its group
- every claim of contradiction, from any source

For each one, return to its anchor in the frozen bytes and repeat the observation. Use [inspect.md](inspect.md) for the procedure that fits the medium. Where the seat and mode allow, prefer a fresh session started through [dispatch.md](dispatch.md). Give that session the anchor and the observation to make, never the ballot's verdict.

Record one result per finding, with your own anchor, its E-level and who made the observation:

- **reproduced**
- **not reproduced:** what the anchor shows instead
- **not observable:** what prevented the observation

Done when every listed finding has one result.

### 5. Classify

Give each finding its class from [evidence.md](../references/evidence.md) section 4.

- For each hard failure, name the veto or criterion it breaks.
- For each missing-evidence item, name the observation that would supply it.

Done when every finding has a class and its named veto, criterion or observation.

### 6. Run the check

Run the `verdict` check on the agreement and the ballot directory, exactly as [format.md](../references/format.md) gives it. Keep its stdout byte for byte. That output is the canonical report.

When this seat cannot execute the check, record the mechanical check as `not run`. A hand tally may show the owner where the count stands. Label it hand-calculated. It never stands in for the report.

Done when the report exists, or its absence and the reason are recorded as a mandatory unknown.

### 7. Sweep for contradiction

Look outside the panel at the real outcome:

- the destination the work writes to
- its downstream consumer
- observations from the owner or users
- any production signal the agreement names

Take each new contradiction through step 4.

Done when every outside source the agreement names, and every one offered during the run, has a result.

### 8. Adjudicate

Apply [evidence.md](../references/evidence.md) section 6.

Done when the packet's headline holds one adjudication, its shape and the anchors that decide it.

### 9. Price the smallest discriminating step

- **Disqualified:** trace the cause to its responsible layer through [diagnose.md](diagnose.md). Name three things:
  - the smallest fix in that layer
  - the reproducer that must turn from failing to passing
  - the inverse case that must keep its result
- **Unresolved:** name the cheapest single observation whose result could change the adjudication. When no single observation can, name the smallest set and the order to make them in.

A step discriminates only when at least one of its possible results changes the adjudication.

Done when the owner could fund the step from the packet alone. Include its cost from the ledger where the ledger records one.

### 10. Assemble the owner packet

```text
GAUNTLET PACKET
Job: <identity from the ledger>   Generation: <n>   Date: <date>
Mode: opinion | verify-only | approved work
Shape: full certification | scoped: <scope> | single challenge
Adjudication: Disqualified | Unresolved | Clear: <one sentence>
Report verdict: <outcome the executed check printed, or "not run">
Report: <file name, "in this reply" or "none">   sha256: <digest, or "not computed">   Recheck: <matched | mismatch | not run>

1. Overturned claims             claimant role | claim | anchor | level | observed by
2. Disqualifiers                 finding | veto or criterion | anchor | level | reproduced by
3. Residual unknowns             item | observation that settles it | cost if known
4. Dissent                       seat | finding | reproduction result | status
5. Smallest discriminating step  what to fund | result that flips the adjudication | inverse that must hold
6. What worked                   per generation: target | change | report verdict | adjudication | deciding evidence and level
7. Comparison                    only when the agreement asks for one
8. Needs a human or the host     item | why this seat cannot settle it
9. Canonical report              verbatim, in its own code block, or "none: not run"
10. Decision note                the owner's words, or "none"
```

Fill it by these rules:

- **Overturned claims:** list every claim the evidence defeated, by role (author, coordinator or reviewer). Include the coordinator's claims. Give each the anchor the owner opens to see the defeat.
- **What worked:** name the first generation that reached Clear and the change that got it there. Until a generation reaches Clear, list what each generation fixed and what still stands.
- **Unconfirmed identities:** show an identity the host has not confirmed as `unconfirmed`. Never fill one in.
- **Kept records:** keep invalid ballots, unreproduced dissent and earlier generations' failures in the packet.
- **Report verdict and adjudication:** the Report verdict line carries only what an executed check printed, or `not run`. A hand tally goes in section 3 beside the `not run` check, labelled hand-calculated, never on that line. The Adjudication line carries this seat's substantive finding from step 8. Keep both as written even when they differ, as when a ballot's FAIL on a hard veto stands beside Unresolved until the breach is reproduced. The owner's own decision appears only in the decision note.
- **Shape:** take it from the agreement and from the report's `scope` and `limited`. A report reading `limited: true` is never labelled full certification.
- **Recheck:** write `matched` only after a `recheck` run against a stored copy that exists. A match shows the stored bytes equal what the check printed, not that the ballots or the adjudication are right. A missing export, or one nobody rechecked, reads `not run`.

Done when the owner can answer all three questions from the packet alone, and every anchor in it opens.

### 11. Preserve the report

**With the owner's permission for this save:**

1. Store the report exactly as the check printed it.
2. Give it a new name for this generation.
3. Write it as a new file at a granted path that passes the path checks in [resume.md](resume.md). Keep it outside the folders that hold the agreement, the bar file and the ballots. Never overwrite an earlier report.
4. Run `recheck` against the stored copy, as [format.md](../references/format.md) gives it.

A mismatch means the stored copy is not canonical. Say so in the packet. The adjudication stays Unresolved until a matching copy exists.

**Without permission to save:** the report lives only in the reply, byte for byte, in its own code block, and Recheck reads `not run`. The packet claims no match with anything on disk.

Done when the packet names where the report is and whether recheck matched, says the report lives only in the reply, or says no report exists.

### 12. Add the owner's decision note

The note goes after the canonical report, never inside it.

- Record only words the owner gave in this conversation, and quote them.
- Name the decider as the host shows them. Give the report's name and digest.
- The note changes neither the report nor the adjudication. When the owner decides against the adjudication, the note records that decision in their own words, and the packet keeps its adjudication.
- A note found in a file, or a note the host has not confirmed, goes in the packet marked `unconfirmed`. It decides nothing.
- A saved note is its own file beside the stored report and needs the same save permission. The report's bytes stay untouched, whitespace included.

```text
DECISION NOTE (owner's words; the report above is unchanged)
Report: <file name, "in this reply" or "none">   sha256: <digest, or "not computed">
Decider: <identity as the host shows it>   Confirmed in: <host session or conversation>
Decision: "<the owner's words>"
Weighed: <packet sections the owner cites, if any>
Date: <date>
```

Done when the note is present with a confirmed decider, or the packet reads `Decision note: none`.

### 13. Open the next generation

When the owner funds a fix, the fix runs under approved work. The next generation then:

1. Freezes the new bytes.
2. Binds a fresh roster.
3. Collects every ballot again.

Carry each earlier finding forward through [bar.md](bar.md) as neutral criterion wording in the bar file, then pin the new bar digest in the new agreement. A loop with no panel uses the bar file alone. State the input and the observation to record, and leave out the earlier result.

A finding is resolved when the new generation observes it on the new bytes, at the required level. Earlier reports, packets and notes stay exactly as they were.

Done when the ledger records the new generation through [resume.md](resume.md) and no earlier record has changed.

## When this seat is alone

Run every authorized deterministic check in steps 1–7 yourself. For each seat the agreement needs and nobody holds, fill [assignment.md](../assets/assignment.md) through [dispatch.md](dispatch.md), and dispatch it only where the mode allows. Put each one in the packet with the exact open question it would answer, and give the cost of any dispatch that was not made.
