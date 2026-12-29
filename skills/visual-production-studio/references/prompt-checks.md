# Prompt checks

Check saved prompts for broken structure before anyone pastes or submits them. Choose the checker by what was saved:

| Saved work | Checker |
|---|---|
| JSON prompts, or JSON blocks inside Markdown | `scripts/validate_prompt_payload.py` |
| Markdown pack with one copyable text prompt per block | `scripts/validate_prompt_pack.py` |

Both need Python 3.9 or later and nothing else. They read local files, write nothing and never contact a service.

## Run a check

Run from the folder that holds `scripts/`, or give the full path to the script. Quote paths and references that contain spaces or shell characters.

macOS and Linux:

```bash
python3 -I scripts/validate_prompt_payload.py "shots.json" --expect-count 2
python3 -I scripts/validate_prompt_pack.py "pack.md" --count 2
```

Windows:

```powershell
py -3 -I scripts\validate_prompt_payload.py "shots.json" --expect-count 2
py -3 -I scripts\validate_prompt_pack.py "pack.md" --count 2
```

Read the JSON on standard output together with the exit code:

| Exit | Meaning | Next move |
|---|---|---|
| 0 | Every requested check passed | Read any warnings, then review the prompts as creative work |
| 1 | The content failed a check | Fix the numbered prompt and run the same command again |
| 2 | The arguments are wrong, or a named file cannot be opened | Fix the command |

Messages give positions such as `prompt 2 parameter 1` and leave out prompt text, file names and argument values. Option numbers follow the order on the command line, so `required path 2` is the second `--require-path`. At most 100 findings appear, followed by a line saying that more were omitted.

## JSON prompts

`INPUT` can be any of these:

- A UTF-8 JSON file.
- A Markdown file, where every block labelled `json` is one source.
- A folder, where every visible top-level `.json` file is one source in name order. Subfolders are not opened.
- `-` for standard input, holding JSON or Markdown.

Each source holds one prompt object, a nonempty array of prompt objects, or an object with a nonempty `prompts` array. Paths start inside each prompt, so fields beside `prompts` are not searched.

| Option | Requirement |
|---|---|
| `--expect-count N` | Exactly N prompts across all sources |
| `--require-path PATH` | The path exists and is filled in every prompt |
| `--equal-path PATH` | The path exists in every prompt with the same value |

Repeat either path option as needed. Separate keys with dots and use a number from zero for an array position, as in `references.0.url`. A key that contains a dot cannot be addressed.

### How values are read

| Value at the path | `--require-path` | `--equal-path` |
|---|---|---|
| `0` | Filled | Matches `0` and `0.0`, never `false` |
| `false` | Filled | Matches only `false` |
| `null` | Empty | Matches only `null`, never a missing key |
| `""` or spaces | Empty | Matches only the identical string |
| `[]`, `{}` or `[null]` | Empty | Matches the same structure |
| Key absent | Missing, fails | Missing, fails even when absent from every prompt |

Equality applies these rules at every depth. Key order is ignored and array order counts. With a single prompt, equality only shows that the path exists.

Repeated keys, `NaN`, `Infinity` and numbers that overflow, such as `1e999`, are rejected before any path is checked.

### Passing example

Synthetic example, saved as `lantern-shots.json`:

```json
{
  "prompts": [
    {
      "scene": "A lamplighter wades across a flooded square at blue hour",
      "camera": {"lens_mm": 35, "flash": false},
      "seed": 0
    },
    {
      "scene": "The same lamplighter trims a wick beneath a dripping arch",
      "camera": {"lens_mm": 35, "flash": false},
      "seed": 0
    }
  ]
}
```

```bash
python3 -I scripts/validate_prompt_payload.py lantern-shots.json --expect-count 2 --require-path scene --require-path seed --require-path camera.flash --equal-path camera
```

Expected exit: 0. `prompt_count` is 2 and `issues` is empty. The zero seed and the false flash both count as filled.

### Near miss

Change `flash` in the second prompt from `false` to `0` and run the same command. Expected exit: 1, with this issue:

```json
["source 1 prompt 2: equality path 1 differs from source 1 prompt 1"]
```

The required path still passes because zero is a value. Only the type changed, which is easy to miss by eye.

## Markdown prompt packs

Put each prompt in its own block at the left margin, opened with exactly three backticks and the label `text`. An unlabelled block fails. A block with another label is skipped with a warning.

| Option | Requirement |
|---|---|
| `--count N` | Exactly N text prompts |
| `--expect-reference STRING` | The exact reference appears in every prompt, repeatable |
| `--profile PATH` | Parameters agree with a saved profile |
| `--require-profile-version` | Every prompt states the profile's version, needs `--profile` |
| `--require-current-version` | The same check under another name |

Every run also looks for:

- empty prompts, and parameters with no description before them
- unfilled slots such as `[SUBJECT]`, `{subject}`, `<subject>`, `TODO` or a blank line of underscores
- a bare `--`, a parameter missing its value, or text left after a parameter that takes one value
- an `--ar` or `--aspect` value that is not a whole-number ratio
- more than one version parameter in a prompt

Reference matching is case-sensitive and covers the whole reference. `Image 1` does not match `Image 10`, and a URL does not match a longer URL that starts the same way. Sentence punctuation and a weight such as `::2` may follow. Use `--expect-reference=VALUE` when the value begins with a hyphen.

### Passing example

Synthetic example, saved as `ferry-pack.md`. The version `demo-1` is invented.

````markdown
## Arrival

```text
https://example.com/ferry.png A cobalt ferry noses through spring ice, gulls wheeling over the wake, low amber sun raking the scarred hull --ar 3:2 --v demo-1
```

## Unloading

```text
https://example.com/ferry.png The cobalt ferry at rest, deckhands passing crates of oranges down a frosted ramp, breath hanging in the floodlights --ar 3:2 --v demo-1
```
````

```bash
python3 -I scripts/validate_prompt_pack.py ferry-pack.md --count 2 --expect-reference "https://example.com/ferry.png"
```

Expected exit: 0. `prompt_count` is 2, `errors` is empty and `parameter_validation` is `structural_only`.

### Near misses

Make one change at a time to the synthetic pack:

| Change | Expected exit | Error |
|---|---|---|
| Second URL becomes `https://example.com/ferry.png?size=2` | 1 | `prompt 2: expected reference 1 has no exact match` |
| First prompt ends `--ar --v demo-1` | 1 | `prompt 1 parameter 1: needs exactly one value` |
| `cobalt ferry` in the first prompt becomes `[VESSEL]` | 1 | `prompt 1: contains an unfilled placeholder` |
| Add `--require-profile-version` with no profile | 2 | `usage: a version requirement needs --profile` |

## Check against a saved profile

A profile records what someone read about a model family on one date. Synthetic example, saved as `example-profile.json`:

```json
{
  "status": "historical_snapshot",
  "authoritative_for_current_runtime": false,
  "checked_on": "2026-12-01",
  "freshness_days": 30,
  "default_model": {"name": "Example Image Family", "version_value": "demo-1"},
  "capabilities": {"multi_prompting": false},
  "parameters": {
    "supported": [
      {"name": "--ar", "aliases": ["--aspect"], "min": "1:3", "max": "3:1"},
      {"name": "--version", "aliases": ["--v"], "values": ["demo-1"]}
    ],
    "documented_controls_not_added_automatically": [
      {"name": "--seed", "aliases": [], "min": 0, "max": 9999}
    ],
    "unsupported": [
      {"name": "--tile", "aliases": []}
    ]
  }
}
```

```bash
python3 -I scripts/validate_prompt_pack.py ferry-pack.md --count 2 --profile example-profile.json --require-profile-version
```

Expected exit: 0, with at least one snapshot warning. A second warning appears once the profile passes its freshness window. `parameter_validation` is `profile_snapshot`.

Profile rules:

- `version_value` is a required string. A version written in a prompt must match it exactly, even without a version switch.
- Parameter names match exactly, with or without the leading hyphens in the profile.
- When `supported` has entries, a parameter found in no group fails. The version parameter is exempt unless it is listed as unsupported.
- A control from `documented_controls_not_added_automatically` passes with a warning. Confirm that the user asked for it.
- `min` and `max` are inclusive. Write both as numbers, or both as ratio strings such as `"3:1"`. `values` lists the only accepted strings.
- Other fields on a parameter entry are reported as not enforced.
- `multi_prompting: false` rejects `::` in the description. Weights after a parameter are left alone.

With this synthetic profile, changing the first ratio to `4:1` gives exit 1 and `prompt 1 parameter 1: outside the profile limits`. Adding `--tile` to the end of the first prompt gives exit 1 and `prompt 1 parameter 3: unsupported in the profile`.

## What a pass means

A pass covers the saved text and the options you supplied. `live_model_verified` and `current_compatibility_established` are always `false`, including when the profile is fresh or claims authority. `--require-current-version` compares against the profile and cannot discover the version a service runs today.

Before relying on a parameter, check the family's current documentation or the controls visible in the user's own account. Then update the profile and its date only when the user asks for that change.

Review these by eye:

- whether the image idea, reference roles and wording are right
- whether a reference opens and shows the intended subject
- bracketed words meant as literal lettering, which are reported as placeholders. Describe the brackets in words instead
- comma lists in braces, which are read as deliberate choices in a description and fail as the value of a one-value parameter

Payload input is limited to 8 MiB in total, 500 files per folder and 10,000 prompts per source. A pack or profile is limited to 2 MiB. Symbolic links to files are refused. Fences that are indented by four or more spaces, quoted or placed inside a list are refused so that no prompt is skipped silently.
