# Records and comparison

A record describes sources and the work built on them as named blocks, so that two versions can be compared line by line. Records are optional. The comparison below works by hand, and the correction itself is covered in [correct](../playbooks/correct.md). The format and output described here are what `scripts/compare.py` accepts and prints.

An `input` block holds a source. A `unit` block holds a piece of work, and its `use` lines name the items it was built from. A change travels only along those links.

## Writing a record

A record is a UTF-8 text file with LF line endings and no byte order mark, NUL or carriage return. It holds at least one block. The first line opens a block and the last line is the final `end`, followed by one line feed or none. Empty lines may sit only between blocks. There is no comment syntax, so every other line must take a form below.

A block opens with a header, then any field lines, then one or more text lines, then `end`.

| Line | Allowed in | How often |
|---|---|---|
| `input NAME` or `unit NAME` | the first line of a block | once |
| `label TOKEN` | inputs and units | at most once |
| `use NAME` | units | any number, each name once |
| `lineage unknown` | units | at most once |
| `accept yes` or `accept no` | units | at most once |
| `end` | the last line of a block | once |

A text line made of a lone vertical bar stands for an empty payload line. A text line starting with a bar and a space stands for everything after those two characters, exactly as written, trailing spaces included. A bar followed by any other character is not a text line. At least one payload line in a block must contain a character that is not whitespace, so a payload of spaces, tabs or other whitespace alone counts as empty. Payload is compared as exact lines, with no trimming.

A header or field line is exactly a keyword, one space and a value, with no other spaces or tabs, and `end` stands alone on its line. A `NAME` matches `[a-z0-9][a-z0-9._-]{0,63}` and appears once in the record, whatever its kind. A `TOKEN` matches `[A-Za-z0-9._:-]{1,64}`. A `use` line may name any item declared anywhere in the same record except the unit itself. Nothing outside the record is read.

A record may be at most 1 MiB, with no line over 4096 bytes and no more than 2000 blocks. Block order, empty lines, the order of field lines and the order of `use` lines never count as a change.

```
unit summary
label v4
use survey
accept no
| Two in three replies favour the later slot.
|
| Full figures are in the appendix.
end
```

## Comparing by hand

For two valid records this route reaches the same facts the checker prints, using only the two records.

1. Check PRIOR, then CURRENT, against [Writing a record](#writing-a-record). In each one, every name is declared once, every `use` names a block declared in that same record, and no unit leads back to itself through its links. A repeated name makes a link ambiguous and a `use` naming nothing leaves it missing, so if either record breaks any rule, stop here. There is nothing to pair, and the checker prints only errors.
2. Pair items by exact name. A name found only in the current record is added, one found only in the prior record is removed, and a name that switched kind is both.
3. For each pair, compare the payload line by line, character for character, including spaces at line ends. A different number of lines also counts. Any difference makes the item changed. For units, compare the sets of names they use and note each name gained or lost. Note label and accept differences separately, since they move nothing downstream.
4. Order the current units so each comes after everything it uses. Give each a status by the [status rules](#unit-status), writing every cause beside it.
5. Mark every unit that is not kept and still says `accept yes`.

The comparison is done when every current unit has exactly one status with all of its causes.

## Running the checker

Run it from the skill folder with Python 3.9 or later. It reads one or two files, prints to standard output and changes nothing.

```
python3 scripts/compare.py CURRENT
python3 scripts/compare.py PRIOR CURRENT
```

With one file it checks the structure of that record only and prints `structure ok` when it is valid. A single record cannot show what changed, so this form never reports status, history or acceptance. With two files it checks both, then compares them.

## What counts as a change

Items are matched by exact name. A name in CURRENT only is added, a name in PRIOR only is removed, and a name kept under a different kind is both removed and added. No rename is inferred. An item present in both under the same kind is changed when its payload lines differ in any character or in number. For a unit present in both, each name gained in its `use` set prints a `linked` line and each name lost prints an `unlinked` line.

Labels, acceptance marks and lineage marks never make an item changed. A label difference on a matched item of the same kind prints `relabelled`. An acceptance difference on a matched unit prints `accept` with the old and new value, where a missing mark reads as `none`.

## Unit status

Every unit in CURRENT gets exactly one status. Inputs and removed units get none. Work out each unit after every unit it uses.

A unit is `new` when PRIOR has no unit of that name. Its causes are not printed.

Any other unit collects its direct causes. `text` applies when its payload changed. `uses` applies when its `use` set changed. `lineage` applies when either record marks it `lineage unknown`, so dropping the mark does not clear it in that comparison. `via:PARENT` applies for each current parent that is an added or changed input, or a unit whose status is `new`, `stale` or `recheck`.

The unit is `stale` when it has `text`, `uses`, or a `via:` cause whose parent is an added or changed input or a `new` or `stale` unit. It is `recheck` when it has causes but none of those. It is `kept` when it has no cause. A `stale` or `recheck` line lists every cause that applies, in the order `text`, `uses`, `lineage`, then `via:` causes by parent name.

Once someone has compared a `recheck` unit with its current sources, the reviewed record serves as the next PRIOR.

## Acceptance

A `stale-accept` line marks every unit that is not `kept` and says `accept yes` in CURRENT, whether that mark is old or new. A `kept` unit's acceptance prints nothing. The checker never confirms an acceptance or grants permission. It only shows which acceptances no longer cover the current content.

## Output

Each line states one fact, with single spaces. No counts, payload, labels or paths are printed.

```
added input|unit NAME
removed input|unit NAME
changed input|unit NAME
linked unit NAME PARENT
unlinked unit NAME PARENT
relabelled input|unit NAME
accept unit NAME OLD NEW
new unit NAME
kept unit NAME
stale unit NAME CAUSE...
recheck unit NAME CAUSE...
stale-accept unit NAME
```

`OLD` and `NEW` are `yes`, `no` or `none`. Change lines come first, grouped by first word in the order shown, then by name, then by parent. Kind plays no part in that order. Status lines follow, sorted by unit name. `stale-accept` lines come last, sorted by name. Names sort by their bytes. A comparison with nothing to report prints nothing.

## Errors and exit codes

A wrong number of arguments prints `error usage`. A missing file, or a path that cannot be opened and read as a regular file, prints `error prior unreadable` or `error current unreadable`. Every other file is checked on its own. A failing file prints one line, `error prior LINE REASON` or `error current LINE REASON`, where LINE counts from 1 and 0 means the whole file. Error lines appear PRIOR first. When both files fail, the higher exit code applies. A file that breaks several rules still prints one error, and it need not be the one on the lowest line. For example, `undeclared` is reported only when every other line is valid and the file ends properly. Fix the reported error and run again to see the next. Once any error appears, no comparison line is printed.

| Reason | Meaning |
|---|---|
| `encoding` | invalid UTF-8, or a byte order mark, NUL or carriage return, at line 0 |
| `limit` | a file over 1 MiB at line 0, a line over 4096 bytes, or the header of block 2001 |
| `syntax` | an empty file, or one holding a single line feed, at line 0; an empty line before the first block, inside a block or after the last one; any line not in an allowed form for its place, such as an unknown word, a keyword with no space after it, `end` with anything added, a bar followed by a character other than a space, or a new header while a block is still open; a field after a text line; a `label`, `lineage` or `accept` value outside its form, including a label outside the token pattern or a value with an added space |
| `name` | a block name or `use` name outside the name pattern, including an empty name or one with an added space |
| `duplicate` | a repeated block name, field or `use` name, at the repeat |
| `field-kind` | `use`, `lineage` or `accept` among the field lines of an input |
| `missing-text` | at `end`, no text line, or payload lines that are all empty or whitespace only |
| `unterminated` | a block still open at the end of the file, at its header |
| `undeclared` | a `use` naming no block in the file |
| `self-use` | a unit naming itself in `use` |

A cycle is looked for only when the file has no other error. The line is `error prior cycle` or `error current cycle`, with no line number, followed by the names on one cycle, each once. The list starts at the smallest name on that cycle, each name uses the next, and the last uses the first. In a file with several cycles, the cycle shown need not be the one holding the smallest name. Each file is checked alone, so links pointing opposite ways in PRIOR and CURRENT never form a cycle.

| Exit | When |
|---|---|
| 0 | `structure ok`, no output, or only `relabelled`, `accept` and `kept` lines |
| 1 | any other comparison line |
| 2 | an invalid record |
| 3 | `error usage` or an unreadable file |

## Example

Save these two records as `prior.txt` and `current.txt` in a folder outside the skill, here `~/concert`.

`prior.txt`

```
input start-time
label draft-2
| Doors 18:30
| Music 19:00
end

unit programme
use start-time
accept yes
| Music begins at 19:00.
end

unit flyer
use programme
| Timings are in the programme.
end

unit parking
lineage unknown
| The car park closes at 22:00.
end

unit dress
accept yes
| Singers wear black.
end
```

`current.txt`

```
input start-time
label draft-3
| Doors 18:45
| Music 19:15
end

unit programme
use start-time
accept yes
| Music begins at 19:00.
end

unit flyer
use programme
| Timings are in the programme.
end

unit parking
| The car park closes at 22:00.
end

unit dress
accept yes
| Singers wear black.
end
```

From the skill folder, run this.

```
python3 scripts/compare.py ~/concert/prior.txt ~/concert/current.txt
```

It prints these lines and exits with 1.

```
changed input start-time
relabelled input start-time
kept unit dress
stale unit flyer via:programme
recheck unit parking lineage
stale unit programme via:start-time
stale-accept unit programme
```

Read by hand, `start-time` has different payload lines, so it is changed, and its label moving from `draft-2` to `draft-3` only relabels it. `programme` kept its text and its link, yet it uses a changed input, so it is stale through `start-time` and its `accept yes` no longer covers it. It still announces 19:00, which is exactly the wording a correction must replace. `flyer` changed nothing of its own and is stale through `programme`. `parking` lost its `lineage unknown` mark without anyone showing what it was built from, so it stays at recheck. `dress` uses nothing that moved, so it is kept and its acceptance stands without comment.

## What the checker cannot see

It sees only what the records declare. A copy of a fact pasted into a caption, a chart or an export without its own block is invisible to it. A changed reading shows only when the reading is written as an input of its own whose text changes. It cannot tell whether an acceptance really happened, whether a fix reached the exported file, or when a problem was first noticed, because two records show only their differences. The review in [correct](../playbooks/correct.md) covers what it misses.
