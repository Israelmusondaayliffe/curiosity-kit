# Offline checks

These checks are optional. The hand method in each section gives the same result. The checker validates structure and arithmetic on the input you type. It does not read sources, and a clean result does not prove a claim.

## Running

- **Requirements.** Python 3.9 or later, standard library only. There is nothing to install.
- **Command.** From the skill folder, run `python3 scripts/check.py MODE`, with one UTF-8 JSON document on stdin. MODE is `totals`, `graph` or `quote`.
- **Access.** The checker reads stdin only. It opens no files, writes nothing and makes no network calls.
- **Input.** Use short invented aliases (M, P2) and counts, not names or confidential titles.
- **Exit codes.**

  | Code | Meaning |
  |---|---|
  | 0 | Checked |
  | 1 | Checked, with a finding to resolve: a quote mismatch, a cycle, or no primary reached |
  | 2 | Rejected. Nothing was checked |

- **Expected outputs.** The outputs below were worked out from the code by hand. They are not recorded runs. Every result ends with a `limit:` line.

```sh
python3 scripts/check.py totals <<'EOF'
{"reviewed": 100, "excluded": 0, "confirmed": 85, "unresolved": 1, "threshold": {"op": ">=", "count": 85}, "prior": {"lower": 83, "upper": 83}}
EOF
```

## Rejections

Every rejection prints two lines on stderr:

```
rejected: <reason>
nothing was checked; fix the input or use the hand method in references/checks.md
```

Messages name schema keys and item positions, never the values you supplied.

| Reason starts with | Fix |
|---|---|
| `not valid JSON (... at line L, column C)` | Correct the syntax at that place |
| `duplicate key in one object` | Keep one copy of the key |
| `... is missing: KEY` | Add the key |
| `... has N unknown key(s); allowed: ...` | Remove or rename the extra keys |
| `... must be a whole number, not true/false, text or a decimal` | Write `3`, not `true`, `"3"` or `3.0` |
| `... must be from 0 to 1000000000` | Use a count in that range |
| `NaN and Infinity are not allowed` | Use whole numbers |
| `input is larger than 200000 bytes`, `nested too deeply` | Check a smaller part, or use the hand method |
| `not valid UTF-8`, `byte order mark`, `no input on stdin` | Save the input as plain UTF-8 and pipe it in |
| `... (dangling citation)` | Add the missing node, or remove the pair |

A missing or unknown mode prints `usage: python3 check.py totals|graph|quote < input.json` and exits 2.

## Totals

This check finds the range, the threshold result and the change for one count. First, settle identity, overlap, eligibility and any rate-to-count conversion by hand, using [analyze.md](../playbooks/analyze.md).

| Key | Type | Meaning |
|---|---|---|
| `reviewed` | Whole number | Unique records reviewed |
| `excluded` | Whole number, optional, default 0 | Records the definition removes |
| `confirmed` | Whole number | Records confirmed to meet the condition |
| `unresolved` | Whole number | Records that might meet it |
| `threshold.op` | `">="`, `">"`, `"<="` or `"<"` | The comparison, written exactly |
| `threshold.count` | Whole number | The threshold as a count of records |
| `prior.lower`, `prior.upper` | Whole numbers, in an optional object | The previous endpoints |

Rules:

- `excluded` must not exceed `reviewed`.
- `confirmed + unresolved` must not exceed `reviewed - excluded`.
- `prior.lower` must not exceed `prior.upper`.

### Example 1: the shift note after the correction (synthetic)

The input is the one shown in Running. Expected result, exit 0:

```
checked: totals
eligible: 100 (reviewed 100 - excluded 0)
range: lower 85, upper 86, width 1
confirmed not in the count: 14
threshold: count >= 85
lower 85: met
upper 86: met
decision: met at both endpoints
prior: lower 83, upper 83, width 0
change: lower +2 (up), upper +3 (up), width +1 (up)
prior decision: not met at either endpoint
decision changed: yes
limit: arithmetic on the counts supplied. It does not check record identity, overlap, eligibility or rates.
```

### Example 2: the same input with `"op": ">"`

Exit 0. These lines differ from Example 1:

```
threshold: count > 85
lower 85: not met
upper 86: met
decision: undecided: the unresolved records decide it
```

### Example 3: an upper limit with exclusions (synthetic)

40 tickets were reviewed and 2 fell outside the period. 4 are confirmed escalations and 3 are unresolved. The limit is at most 5 escalations.

```json
{"reviewed": 40, "excluded": 2, "confirmed": 4, "unresolved": 3, "threshold": {"op": "<=", "count": 5}}
```

Expected result, exit 0:

```
checked: totals
eligible: 38 (reviewed 40 - excluded 2)
range: lower 4, upper 7, width 3
confirmed not in the count: 31
threshold: count <= 5
lower 4: met
upper 7: not met
decision: undecided: the unresolved records decide it
limit: arithmetic on the counts supplied. It does not check record identity, overlap, eligibility or rates.
```

### Inputs that are rejected

| Input | Message |
|---|---|
| Example 1 with `"threshold": {"count": 85}` | `rejected: threshold is missing: op` |
| Example 1 with `"op": "=>"` | `rejected: threshold.op must be one of >=, >, <=, <` |
| Example 1 with `"unresolved": true` | `rejected: unresolved must be a whole number, not true/false, text or a decimal` |
| Example 1 with `"confirmed": 99, "unresolved": 2` | `rejected: confirmed + unresolved is larger than reviewed - excluded; recount the buckets` |
| `{"reviewed": 100, "reviewed": 90, ...}` | `rejected: duplicate key in one object; give each key once` |

### By hand

1. Eligible = reviewed - excluded.
2. Lower = confirmed. Upper = confirmed + unresolved.
3. Compare each endpoint with the threshold, using the exact operator.
4. If both endpoints give the same result, that is the decision. If they differ, the unresolved records decide it.
5. For changes, subtract the prior endpoints from the new ones.

If the threshold count is larger than the eligible total, the checker adds a note. Check that the rate was converted on the right base.

## Graph

This check finds one directed cycle, the reachable primaries, and the support from each immediate citation. Do the judgement by hand first, using [trace.md](../playbooks/trace.md).

| Key | Type | Meaning |
|---|---|---|
| `claim` | Alias | The node whose support you are tracing |
| `nodes` | List of aliases | Every source, each listed once, up to 200 |
| `primary` | List of aliases | The sources you judged to be primary. Required. Use `[]` if none is known |
| `cites` | List of `["from", "to"]` pairs | "from" cites "to" for this point. Up to 1000 pairs, each listed once |

Rules:

- An alias is 1 to 40 letters, digits, `.`, `_` or `-`.
- Every alias used in `claim`, `primary` and `cites` must appear in `nodes`.
- The claim cannot also be a primary.
- The checker never infers a primary from a node having no outgoing citations.

### Output lines

| Line | Meaning |
|---|---|
| `cycle:` | One closed path in arrow direction. Other cycles may exist |
| `tail from`, `enters the cycle`, `leaves the cycle` | How the rest of the graph connects to that path |
| `not on this cycle` | Nodes that do not participate in it |
| `primary origins reachable` | Distinct declared primaries. These are not paths and not proven independent |
| `via X` | The primaries reachable through each immediate citation |
| `ends without a declared primary` | Rootless ends |

### Example 1: first reading, shared root (synthetic)

```json
{"claim": "M", "nodes": ["M", "B", "R", "P1"], "primary": ["P1"], "cites": [["M", "B"], ["M", "R"], ["B", "R"], ["R", "P1"]]}
```

Expected result, exit 0:

```
checked: graph from claim M
cycle: none found
primary origins reachable from M: P1 (1 distinct)
via B: P1
via R: P1
shared by every immediate citation: P1
ends without a declared primary: none
not reached from M: none
limit: structure only. It does not read sources, judge whether primaries are independent observations, or test support for the claim.
```

### Example 2: corrected reading, loop with tail (synthetic)

```json
{"claim": "M", "nodes": ["M", "B", "R", "N", "P1", "P2"], "primary": ["P1", "P2"], "cites": [["M", "B"], ["M", "R"], ["M", "P2"], ["B", "R"], ["R", "N"], ["N", "B"]]}
```

Expected result, exit 1:

```
checked: graph from claim M
cycle: B -> R -> N -> B
tail from M: M -> B
enters the cycle: M -> B, M -> R
leaves the cycle: none
not on this cycle: M, P1, P2
primary origins reachable from M: P2 (1 distinct)
via B: none
via R: none
via P2: P2
shared by every immediate citation: none
ends without a declared primary: none
not reached from M: P1
note: one cycle is shown. Others may exist; resolve or confirm this one and check again.
limit: structure only. It does not read sources, judge whether primaries are independent observations, or test support for the claim.
```

### Example 3: rootless chain

```json
{"claim": "M", "nodes": ["M", "B"], "primary": [], "cites": [["M", "B"]]}
```

Expected result, exit 1:

```
checked: graph from claim M
cycle: none found
primary origins reachable from M: none
via B: none
ends without a declared primary: B
not reached from M: none
limit: structure only. It does not read sources, judge whether primaries are independent observations, or test support for the claim.
```

### Inputs that are rejected

| Input | Message |
|---|---|
| Example 3 without `primary` | `rejected: input is missing: primary` |
| Example 3 with an extra pair `["B", "P9"]` | `rejected: cites item 2 uses an alias not in nodes (dangling citation); add the node or remove the pair` |

### By hand

1. Draw the arrows.
2. From each node, follow the arrows while keeping a list of the current path. A node that reappears on its own path closes a loop.
3. Write that loop in arrow direction.
4. List what points into the loop and what leaves it.
5. Separately, list the primaries reachable from the claim and from each of its citations.

## Quote

This check compares one protected text with one candidate passage for exact identity. Every Unicode character counts, including punctuation and whitespace. The checker does not search a document or guess at edits.

| Key | Type | Meaning |
|---|---|---|
| `protected` | Text, not empty, up to 20000 characters | The exact protected words |
| `candidate` | Text, up to 20000 characters | The passage that should match exactly |

On a mismatch, the checker reports:

- both lengths
- the first differing position, with its line and column
- the characters at that position. Punctuation, spaces and other symbols are named by their Unicode code point. Letters and digits are not shown.
- whether the texts differ only in Unicode composition, line endings or surrounding whitespace

### Example 1: an exact match (synthetic)

```json
{"protected": "“Reclassify as ‘on time’, effective from 14:00.”", "candidate": "“Reclassify as ‘on time’, effective from 14:00.”"}
```

Expected result, exit 0:

```
match: identical, 48 characters
limit: exact comparison of the two texts supplied. It does not locate the quotation in a document or check attribution or context.
```

### Example 2: a straight apostrophe replaces a closing inner quote

```json
{"protected": "“Reclassify as ‘on time’, effective from 14:00.”", "candidate": "“Reclassify as ‘on time', effective from 14:00.”"}
```

Expected result, exit 1:

```
mismatch: candidate is not identical to protected
lengths: protected 48, candidate 48 characters
first difference: character 24 (line 1, column 24 of protected)
protected has U+2019 right single quotation mark; candidate has U+0027 apostrophe
limit: exact comparison of the two texts supplied. It does not locate the quotation in a document or check attribution or context.
```

### Inputs that are rejected

| Input | Message |
|---|---|
| `{"protected": "", "candidate": "x"}` | `rejected: protected is empty; supply the exact protected text` |

### By hand

Compare the two texts character by character. The usual slips are:

- curly versus straight quotation marks
- apostrophes
- non-breaking spaces
- an ellipsis character versus three dots
- dashes versus hyphens
- trailing spaces and line breaks
