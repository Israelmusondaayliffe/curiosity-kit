# Wizard dialect

This is the exact text the settings wizard accepts. Read it before drafting a plan, and read it again when the wizard refuses a plan or settings file. The wizard repairs nothing, so a file that strays from these rules is refused whole.

## Names

Plan rows and settings lines follow the same name rule. A name uses uppercase ASCII letters, digits and underscores. It starts with a letter and has at most 64 characters. Each name appears only once per file.

The wizard also refuses three kinds of name:

- a name the human already exported in their environment
- a name that shells, tools or CI runners use, such as PATH, HOME, CI and DEBUG
- a name that starts with GITHUB_, GH_, GIT_, LD_, SSH_, XDG_ or WIZARD_

The complete reserved lists live in the helper script, `scripts/settings_wizard.py`. When choosing a new name, put the product in it, as in MAPTILE_TOKEN, and those lists rarely matter. A name an app already requires stays as it is, and that setting is handled by hand.

## Plan

A plan holds names and public pages. It never holds values. Each row has exactly five fields, separated by spaces or tabs:

```
NAME required|optional secret|plain local|ci|local+ci URL
```

The URL is `-` or an ASCII https address with a host. It has no user, password, query or fragment.

The wizard skips blank lines and lines whose first field begins with #. A plan needs at least one row. It stays under 64 KiB of UTF-8 and has no control characters other than tabs.

## Settings file

Every line is one of these:

- a blank line
- a comment, with # as the very first character of the line
- `NAME='literal'`
- `NAME=simple`, where simple uses only letters, digits and `_ . / : @ % + , = -` and may be empty

A literal holds no apostrophe and no control character, and it does not end in a backslash. Inside a literal, double quotes and backslashes are plain data, so `NAME='say "hi" C:\maps'` stores both exactly as written. There is no space on either side of the equals sign.

The wizard refuses these forms:

- export
- double quotes or `$'...'` used as quoting around a value
- escapes, such as `\n` written to mean a newline
- inline comments
- continuation lines and multiline values
- CRLF line endings

The file is UTF-8 and at most 1 MiB.

## Files and paths

The plan and an existing settings file must each be a regular file the human owns, with one link. A settings file also needs mode exactly 0600. A missing settings file is created with mode 0600.

Paths must be printable and contain no `..` component. No directory above either file may be a symlink.

## Values

A value typed at the terminal is not empty. It has at most 4096 bytes of UTF-8 and follows the literal rule.

The wizard always writes values as `NAME='value'`. It replaces an existing line in place and adds new names at the end. Every other line stays byte for byte.

An empty saved value stays on disk, but the wizard never offers it for reuse. A value with spaces at either end is saved locally but never sent to GitHub.

Before it touches the target, the wizard reads back its own result. It refuses the write if the result would break a rule here, or if the file changed after the wizard loaded it.

## When it refuses

A refusal at startup prints one general line that does not say which rule failed. Use this file to find the cause.

The plan holds no values, so review it with the human line by line.

The settings file holds secrets, so leave its contents with the human. Describe the rules and let them check their own lines. Offer a fix, such as quoting a value, removing export or setting mode 600, and change nothing without their yes. A name the app requires is never renamed to pass.

## Example

A valid plan:

```
# plan
MAPTILE_TOKEN required secret local+ci https://tiles.example.org/account/tokens
MAPTILE_STYLE optional plain local -
```

The row `MAPTILE_TOKEN required secret both https://user:pw@tiles.example.org` fails twice. Its scope is unknown and its address carries credentials.

A valid settings file:

```
# settings
MAPTILE_STYLE=outdoors-v2
MAPTILE_TOKEN='tk 81 sample'
MAPTILE_REGION=
```

An invalid settings file. Line 1 uses export. Line 2 uses double quotes. Line 3 is lowercase. Line 4 holds an apostrophe. Line 5 starts with a reserved prefix.

```
export MAPTILE_STYLE=outdoors-v2
MAPTILE_TOKEN="tk81"
maptile_region=eu
MAPTILE_NOTE='it's fine'
GITHUB_MAPTILE=1
```
