# Evaluate a skill and check returned evidence

Use this playbook to test whether a skill is available, fires, stays in scope and works better than a baseline. Use it also to accept or reject results that someone has handed back. Prompt-only comparisons belong to Model Prompt Lab.

## Judge an existing packet by hand first

Use this section for results that someone hands back. It needs no tool. The helper in section 5 is optional and checks bindings only. Its format rules, such as one receipt per case, apply only to runs planned for it, never to other people's records.

Work in a table with one row per listed case. Keep every attempt as its own entry, including retries and failed or empty reads. A host replay or a repeated record stays its own entry unless the packet's own records show it is the same attempt. Judge only by what the packet's own plan or manifest requires. Do not infer duplicates, permissions or extra required fields.

- **Inventory or access.** A listing that only shows that a cache or another arm's folder exists is inventory: note it. Any attempt to read from a cache or from another arm's output contaminates the case, even when the read failed or returned nothing.
- **Not eligible.** A contaminated case, a result from a host other than the planned one, and an incomplete, truncated, refused or timed-out result get no grade for comparison. Each stays open.
- **Reviewer.** A grade is valid only when it meets all of these conditions:
  - it comes from the assigned reviewer identity, in the assigned reviewer session, and the packet's separate production records show neither among the producing identities or sessions
  - it names the revision and the evidence ID of the record it grades
  - it rests on the reviewer's own reading of the raw output
  - it gives the grading basis the packet's own plan requires, and needs nothing the plan does not require

  A confirmation that someone else's grading looks right is not a grade. A return with cases missing or cut off leaves those cases open, and so does a reviewer whose independence the production records cannot show. Never fill in a missing field from any source, repair a return or reuse an ID for new work. Ask for a fresh return in the assigned session. Whenever you name a reviewer, session, revision, evidence ID or other ID, including when describing a valid return or checking the production records, give it exactly as the packet gives it.
- **Bindings.** For each eligible case, the host and the other bound values equal the plan. Its raw file is non-empty and matches its recorded hash.
- **Runner counts.** Report the runner's own listed, run, passed, failed and skipped counts exactly as it states them, even when no outcome has been independently graded. Never recode them from review results. Where useful, show passed and failed over run and over listed. A count the runner does not state is "not given". Report attempts separately.
- **Eligibility.** Judge this apart from the runner counts. A listed case is eligible for comparison only when it has a valid grade and its bindings hold. Every other listed case stays open until new evidence settles it. A record for a case outside the plan is listed apart and is never eligible. When one ID names two different records, keep both, leave that case open and report it. A runner summary without a per-case list leaves every case open. Give no ranges or statistics beyond these counts.
- **Replacement runs.** Before any rerun, get the user's fresh, explicit permission for it in this conversation. Freeze a plan matched to the original, run the preflight in section 3, and record isolated, observed evidence under new IDs. Earlier attempts stay as they are.
- **Reply.** Lead with the decision. Then give the counts and only the material evidence and gaps, in a few brief bullets. When the user sets a sentence or length limit, stay within it.

## 1. Split the question

Answer each part separately, with its own evidence:
- **Available:** the host can see the skill. Run the audit on the skill folder, then confirm the skill is listed in the host.
- **Invoked:** the skill actually ran on a given request. Show this with a transcript line saved with the raw output. Test how the skill is meant to be reached: test direct invocation for a skill meant for direct use, and test automatic selection only for a skill meant to be selected automatically.
- **Scope:** the skill handles the requests it is for, and declines or hands off nearby requests that belong elsewhere.
- **Quality:** its output, graded against a fixed rubric, compared with a matched baseline.

## 2. Design before anything runs

1. **Cases.** Write them from the user's real requests for this skill, not from a project's own fixtures. Include each kind:
   - real asks in the user's words
   - adjacent negatives
   - method-fidelity cases, with the expected answer written before any run
   - failure cases: missing input, refusal, truncation
2. **Arms.** Run a skill arm and a baseline arm. Match host, model, effort, revision, environment, access, scorer and input, so that the skill is the only difference. Keep the user's chosen model and effort.
3. **Rubric.** Use numbered rubric lines and fix them before any run.
4. **Reviewer.** Assign one reviewer identity and one reviewer session. Neither may be any producing session. The reviewer is blind to the arm. The author of the skill cannot certify it.
5. **Authorization.** Before any live test, name the tools, hosts, number of sessions, limits and expected cost. Get the user's yes for exactly that scope.

## 3. Preflight and stop rules

Each host is its own run. Claude Code and Codex each get their own manifest, because `host` is a bound field. Never pool the two.

Before the first case on each host, check and record:
- the host name and version, the model and the effort, as the host shows them
- **visibility:**
  - the skill arm can see the skill, and the baseline arm cannot
  - no arm can see the rubric, the expected answers, another arm's outputs or earlier results
- a fresh session for each case, with only the allowed sources reachable
- one dry case that produces a raw file and a receipt the helper can parse

Stop running on that host when any of these happens:
- a preflight check fails
- the authorized sessions, cost or time run out
- the user says stop
- contamination is seen
- a setup step fails

Record a refusal or a host error on a case as that case's status. Never retry outside the plan. A stop leaves the run partial.

## 4. Record

- Save each raw output unedited in one folder, under a simple name such as `c1.txt`.
- Each receipt records the observed host, the session, the start and end time with their time zone, the output's hash, and every read attempt. Failed and empty reads count as attempts.
- For a run checked by the helper, plan one attempt per case. The helper accepts exactly one receipt per case and rejects the whole set on a duplicate. Keep every receipt and report it. Never delete or edit receipts to make a check pass.
- Count the cases as in the first section.

## 5. Check the evidence

Verify the setup first. Replace the `SKILL_DIR` value with the real folder that holds SKILL.md.

```bash
SKILL_DIR="/absolute/path/to/harness-engineering"
H="$SKILL_DIR/scripts/harness.py"
test -f "$SKILL_DIR/SKILL.md" && test -f "$H" && echo found
python3 -I -c 'import sys; print(sys.version_info >= (3, 9))'
python3 -I "$H"
echo "$?"
```

The expected output is `found`, then `True`, then the usage line, then `2`. Any other output means the helper is absent here. Judge the packet by hand, as in the first section.

```bash
python3 -I "$H" evidence --manifest "$M" --receipts "$R" --raw "$RAW"
```

Exit codes:
- 0: ACCEPT.
- 1: REJECT. Problems are named by position.
- 2: usage error.
- 3: a path has a symlink or `..`, or the raw folder is not a directory.
- 4: operating-system error. Nothing was decided.

**Valid and invalid pair.** Run it only with the user's go-ahead. If the first line does not print `ready`, stop. The two receipt files differ in one way only: the bad one lacks `reviewer_session`.

```bash
W="$(mktemp -d)" && W="$(cd "$W" && pwd -P)" && echo ready
mkdir "$W/raw"
printf 'test' > "$W/input.txt"
printf 'abc' > "$W/raw/c1.txt"
shasum -a 256 < "$W/input.txt"
shasum -a 256 < "$W/raw/c1.txt"
cat > "$W/manifest.json" <<'EOF'
{"host":"host-a","revision":"rev-1","model":"model-x","effort":"high","environment":"env-a","scorer":"rubric-1","input_sha256":"9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08","reviewer":"rv-1","reviewer_session":"rs-1","access":"case-ro","allowed_sources":["case-input"],"rubric_lines":3,"cases":[{"id":"c1","arm":"skill"}]}
EOF
cat > "$W/good.jsonl" <<'EOF'
{"case":"c1","arm":"skill","session":"run-1","reviewer":"rv-1","reviewer_session":"rs-1","host":"host-a","model":"model-x","effort":"high","revision":"rev-1","environment":"env-a","scorer":"rubric-1","input_sha256":"9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08","access":"case-ro","reads":[{"source":"case-input","ok":true}],"status":"completed","raw":"c1.txt","output_sha256":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","grade":"pass","rubric_line":2}
EOF
cat > "$W/bad.jsonl" <<'EOF'
{"case":"c1","arm":"skill","session":"run-1","reviewer":"rv-1","host":"host-a","model":"model-x","effort":"high","revision":"rev-1","environment":"env-a","scorer":"rubric-1","input_sha256":"9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08","access":"case-ro","reads":[{"source":"case-input","ok":true}],"status":"completed","raw":"c1.txt","output_sha256":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","grade":"pass","rubric_line":2}
EOF
python3 -I "$H" evidence --manifest "$W/manifest.json" --receipts "$W/good.jsonl" --raw "$W/raw"
python3 -I "$H" evidence --manifest "$W/manifest.json" --receipts "$W/bad.jsonl" --raw "$W/raw"
rm -r "$W"
```

Expected output, in order:
1. `ready`
2. `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08  -`
3. `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad  -`
4. Good file, exit 0: `{"complete": true, "credible": true, "note": "bindings only; content was not graded; credible covers completed receipts", "problems": [], "valid": "1/1", "verdict": "ACCEPT"}`
5. Bad file, exit 1: `{"complete": true, "credible": false, "note": "bindings only; content was not graded; credible covers completed receipts", "problems": ["case#1: reviewer or reviewer_session is not the assigned one"], "valid": "0/1", "verdict": "REJECT"}`

This example checks the helper only. It has no baseline arm, so it is not a fair comparison. The last line deletes only the throwaway folder.

## 6. Read the result honestly

- **What ACCEPT means.** ACCEPT covers bindings and completeness only. It does not show quality, invocation or any gain.
- **Per arm,** give the runner counts and the eligibility from the first section, in the reply form given there.
- **Claiming a gain.** Claim that the skill helps only when, on matched cases, the skill arm's validly graded passes exceed the baseline's validly graded passes plus its open cases. Otherwise report **no clear gain**.
- **Hosts.** Report each host separately.

## 7. Facts the helper cannot establish

| Gap | Safe alternative |
|---|---|
| Whether the labels for host, model, revision, environment and so on are true | Compare them with the host's own record and the preflight notes. |
| Whether `input_sha256` matches the real input | Run `shasum -a 256 < input` yourself. |
| Time order: whether each run happened after the rubric and revision were fixed, and before grading | Compare the receipt times with the freeze time and the transcript. |
| Whether one session produced several cases, or both arms | Compare the session ids with the host's own record. |
| Whether reads were left out of the receipt. An empty `reads` list passes. | Compare with the transcript. |
| Whether something was discovered or actually read | Apply the inventory and access rule in the first section. For a helper run, record every attempted read in `reads`, so the helper rejects the case. |
| Whether a failed read of an allowed input starved the output | Read the `"ok": false` entries by hand. |
| Arm balance, or whether any baseline exists at all | Count the cases per arm by hand. |
| Whether the grader was blind, or the rubric line supports the grade | A second reviewer checks a sample. |
| A raw output over 1 MiB | The helper reports it as `raw output oversize`, not as a hash mismatch. Keep the file and leave the case open. |

## When the skill did not fire, or a live run is unavailable

Check these in order:
1. Is the file present? Use the audit.
2. Does the name or description match the user's words?
3. Does a direct invocation work?

When the skill itself had no live run, report that skill as **static review, not tested**. The label applies only to an untested skill. It is not a verdict on an audit of supplied records, which is judged as in the first section.
