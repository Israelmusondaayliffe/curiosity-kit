# Optional checks

These checks add evidence after you have read the text closely. They never replace that reading. The supplied source and the user's instructions decide what must survive an edit. A script result reports only what it compared.

The helper is [check_blocks.py](../scripts/check_blocks.py). It has two modes and prints one fixed line. It never shows input, paths, keys or error detail.

## Before running anything

Use a check when an edit touched text near protected material and your reading still leaves a doubt. Skip the check for a passage you can compare at a glance.

A check is available only when both of these hold:

- this session has a shell it can actually use, with `python3`
- the script exists at `scripts/check_blocks.py` in this skill's folder

If either is missing, the check is unavailable. Use the manual fallback and say which one was missing.

Run every command from the folder that holds SKILL.md. Use exactly `python3 -IB`. `-I` ignores Python environment variables and user site packages, and it keeps the current folder off the import path. `-B` stops Python from writing bytecode files. The script itself creates and changes nothing.

Keep sensitive text out of commands. Blocks mode reads its text on stdin, so passages never become command arguments. The command text may still be visible in the session, so run it only on material the user supplied in this conversation. If a passage holds a secret, a password, an account number or a personal detail about someone other than the user, compare it by hand instead. All examples below are synthetic.

## Blocks mode

```
python3 -IB scripts/check_blocks.py blocks
```

Stdin carries one UTF-8 JSON object with exactly three keys:

- `source`: the original text, as a string
- `draft`: the edited text, as a string
- `blocks`: a nonempty list of distinct, nonempty strings

The check passes only when every block occurs at least once in `source` and the same number of times in `draft`. Matching is literal, code point by code point. Overlapping matches count, so `aa` occurs twice in `aaa`. The script does not normalize Unicode, fold case or adjust whitespace. A composed `é` and an `e` followed by a combining accent are different text to it.

The script rejects, with the same output as a mismatch:

- more than 8 MiB of input (8,388,608 bytes)
- invalid UTF-8, or a byte order mark at the start
- duplicate keys, `NaN` or `Infinity`
- lone surrogates, including escaped ones such as `\ud800`
- missing keys, extra keys or wrong types
- an empty `blocks` list, an empty block, or the same block listed twice

A pass covers the listed blocks, counted in the supplied source and draft. It covers nothing else. Block positions, order, surrounding context, attribution, quote boundaries and all other text stay unchecked. If the user supplied only an excerpt, the pass covers only that excerpt.

### Choosing blocks

Copy each block from the source, never from the draft. Make each block the whole uncertain passage, not a fragment inside it. A block of `°C` would still pass after `1,240 °C` became `1240 °C`. Use one block for each quotation, number with its unit, code span, URL, citation or embedded instruction you need to compare.

Some edits are meant to change a count. An edit may cut a passage, or remove a repeated sentence, within the scope the user stated. A block that occurs in the removed text then has a lower count in the draft, so any run that includes it exits 1 even when the edit is correct. That mismatch does not show damage, and it does not give permission. Leave that block out of the run and keep the blocks whose counts should stay equal. If no block remains, the check is not run. Compare each left-out block by hand:

1. Read the exact difference between source and draft. If any change falls outside the stated scope, or nothing in the scope explains it, stop and report it. Restore nothing and remove nothing more.
2. Account for every removed occurrence. Each one sits inside the cut or the removed repeat. The source count minus the removed occurrences equals the draft count.
3. Compare every retained occurrence with the source character by character, as in the manual fallback.

Report each left-out block as compared by hand, with its two counts and its removed occurrences. Never report it as passed. Make the counts agree only by accounting for the removed occurrences. Restore no copy and normalize no text.

Build the JSON carefully. Inside a JSON string, write `\"` for a double quote, `\\` for a backslash and `\n` for a line break. A slip in escaping makes the script compare different text from the source. Reread every block against the source before you run.

Send the JSON through a quoted here-document. The quotes around the delimiter stop the shell from expanding anything inside. Pick a delimiter that appears nowhere in the text.

### Example with matching text

The source reads `Ticket "RX-17/b" closes at 09:30. Keep "RX-17/b" in every reply.` The edit swapped the two sentences.

```
python3 -IB scripts/check_blocks.py blocks <<'CHECK_INPUT_7Q'
{"source": "Ticket \"RX-17/b\" closes at 09:30. Keep \"RX-17/b\" in every reply.", "draft": "Keep \"RX-17/b\" in every reply. Ticket \"RX-17/b\" closes at 09:30.", "blocks": ["RX-17/b", "09:30"]}
CHECK_INPUT_7Q
```

The expected result is `blocks: every supplied block matched` on stdout, with exit 0. `RX-17/b` occurs twice in each text and `09:30` occurs once. The pass says nothing about the new sentence order. Judge that by reading.

### Example with changed text

The source reads `The kiln runs at 1,240 °C for "exactly forty minutes".` The draft reads `The kiln runs at 1240 °C for "exactly 40 minutes".`

```
python3 -IB scripts/check_blocks.py blocks <<'CHECK_INPUT_7Q'
{"source": "The kiln runs at 1,240 °C for \"exactly forty minutes\".", "draft": "The kiln runs at 1240 °C for \"exactly 40 minutes\".", "blocks": ["1,240 °C", "\"exactly forty minutes\""]}
CHECK_INPUT_7Q
```

The expected result is `blocks: rejected` on stderr, with exit 1. Both blocks occur once in the source and never in the draft. Find each difference by reading and report it in the user's words. Restoring the text belongs to editing, and only when the user has authorized changes.

## Path mode

```
python3 -IB scripts/check_blocks.py path HOME RELATIVE
```

- `HOME` is absolute and is not `/`.
- `RELATIVE` is relative.
- Neither may contain an empty, `.` or `..` component. A trailing slash or a doubled slash creates an empty component and is rejected.

The script walks from `/` one component at a time without following links. A symlink anywhere is rejected, including in an ancestor of `HOME`. On macOS, `/tmp` and `/var` are symlinks, so any path under them is rejected.

The final entry must be a regular file with exactly one link. A hard-linked file is rejected. The script checks the entry type before opening it, so a FIFO or device is rejected without blocking. It then opens the file read-only and non-blocking and confirms the open descriptor shows the same inode. Its contents are never read. Platforms without POSIX `dir_fd` support are rejected.

A pass describes that moment only. The file can change right after. A pass grants no permission to read, write, save or send. Reading a file still needs the user's approval in this conversation.

Both paths become command arguments. Run path mode only with a path the user already gave for this job. If a path itself holds a secret or a name the user has not shown, skip the check and report it as not run.

### Path example

The user approved reading `drafts/launch-note.md` in a synthetic home of `/example/writer`.

```
python3 -IB scripts/check_blocks.py path /example/writer drafts/launch-note.md
```

If every component is a real folder and the note is a plain single-link file, the result is `path: single-link regular file present` on stdout, with exit 0. You may then read the note because the user approved it, not because the check passed.

## Rejections

A rejection hides its reason. Read it as "this check did not pass", never as a finding about the text or the file.

- `python3 -IB scripts/check_blocks.py path /tmp/sample notes/brief.md` on macOS prints `path: rejected` on stderr, with exit 1, because `/tmp` is a symlink. It says nothing about whether `brief.md` exists. Report the path check as rejected, not the file as missing.
- A blocks input with `"blocks": ["v2.1", "v2.1"]` prints `blocks: rejected` because the list repeats a block. The source and draft were never compared.

## Reading results

| Exit | Line | Meaning |
|---|---|---|
| 0 | `blocks: every supplied block matched` or `path: single-link regular file present` | passed, within the coverage above |
| 1 | `blocks: rejected` or `path: rejected` | mismatch, malformed input, unsafe path or unsupported platform |
| 2 | usage text on stderr | wrong mode or argument count, nothing checked |

After exit 1 in blocks mode, recheck the input before you conclude the draft changed. Confirm the three keys, a nonempty list of distinct nonempty blocks, correct escaping and that each block appears in the source as you read it. If the input was wrong, fix it and run once more. If the input was right, the draft differs in count for at least one block. Find which one by reading. If an authorized cut or removed repeat explains the difference, the difference is expected, so handle that block as described under Choosing blocks. Any other difference is an unexplained change. Stop and report it.

## Manual fallback

Use this when the check is unavailable, the material is sensitive, the input exceeds 8 MiB or the platform is unsupported.

1. Copy each block exactly from the source.
2. Count its occurrences in the source, including overlapping ones.
3. Count its occurrences in the draft.
4. Compare each occurrence character by character. Watch for zero and capital O, straight and curly quotes, hyphen, en dash and minus sign, ordinary and non-breaking spaces, and composed and decomposed accents.
5. Check positions and context separately.

Done when every block has two counts and a character comparison. Hand comparison can miss invisible differences such as non-breaking spaces, so name that limit in the report.

To stay under 8 MiB, split the text only where each source section maps to one known draft section. A split check covers each pair alone and misses a block that moved between sections.

Path mode has no safe hand equivalent. Report it as not run. Ask the user to confirm the file only when the next step depends on it.

## Reporting a check

Report availability and running as separate facts. An unrun check is never reported as passed, and a missing review is never treated as approval.

```
Check: blocks, 3 supplied passages
Available: yes
Run: ran, exit 0, "blocks: every supplied block matched"
Covers: those 3 passages, counted in the supplied source and draft
Not covered: positions, context, attribution and all other text
```

```
Check: blocks, 2 supplied passages
Available: no, this chat offers no shell
Run: not run, compared by hand instead
Covers: those 2 passages, by eye, invisible characters not verified
Not covered: all other text
```

Describe a pass in terms of what it covered. Write "these three passages occur the same number of times in source and draft". Never write "the edit preserved the quotes" unless every quote was supplied, checked and read in context.

## A case that stays ambiguous

The user supplies one paragraph cut from a longer page and asks for a light edit.

Source: `Per the vendor, "uptime was 99.95% 'excluding planned windows`
Draft: `Per the vendor, "uptime was 99.95% 'excluding planned windows`

Neither quotation mark closes, and the paragraph ends there. Nothing in the supplied text shows where the quotation ends or which words belong to the vendor. That makes the whole paragraph the uncertain passage. The draft keeps it exactly, attribution and damaged marks included, because guessing an end or repairing the marks would change what the source says. The block is that whole paragraph, copied from the source. A block of the quoted words alone would miss a change to "Per the vendor,".

The first run exits 1. Before blaming the draft, reread the JSON. The block was typed with a curly opening mark `“` while the source uses a straight `"`. That block never occurred in the source. Copy the paragraph from the source again and rerun.

```
python3 -IB scripts/check_blocks.py blocks <<'CHECK_INPUT_7Q'
{"source": "Per the vendor, \"uptime was 99.95% 'excluding planned windows", "draft": "Per the vendor, \"uptime was 99.95% 'excluding planned windows", "blocks": ["Per the vendor, \"uptime was 99.95% 'excluding planned windows"]}
CHECK_INPUT_7Q
```

The expected result is `blocks: every supplied block matched` on stdout, with exit 0. Report it like this:

- The supplied paragraph, attribution and damaged marks included, occurs once in the source and once in the draft.
- Exit 0 covers that marked paragraph alone. It does not mean the whole piece passed.
- Where the quotation ends, and whether it continues on the rest of the page, is unknown, because only this paragraph was supplied.
- The unclosed marks stay exactly as the source has them.

Stop at that report. Close no quotation mark, repair nothing and claim nothing about the full page. Ask no further question.
