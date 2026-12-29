# READMEs and command references

Use this for exact, copyable command documentation on one or more hosts. Make the shortest artifact that gets the reader to the result, such as a compact command reference or a short README.

## Before writing a command

- **Source support:** include only commands and options that the tool's documentation or help output shows for the stated version. Mark each one as read or ran.
- **Check first:** before any change, the reader checks on each host the version, whether each affected path should already exist or not, and the access the change actually needs at each of those paths. These checks use only read-only commands, and each one shows its expected output for success and for failure. On POSIX, for example, a new file needs write and search access to its destination folder. Once the printed current folder is that folder, `test -w . && test -x . && echo writable` printing `writable` is one way to check this. A file edited in place needs the check on the file itself, such as `test -w "notes.txt" && echo writable`, not only on its folder. Replacing or removing a file depends on its folder and on any other restriction that applies there. A passing check does not guarantee the change, which can still be refused, and the change's own result decides. When a check shows missing access, the reader stops, notes what they saw and leaves permissions as they are for the user to decide.
- **Working folder:** when a command depends on where it runs, the reader first prints the current folder and lists or tests the exact input the command needs, then runs it. Use a full, quoted path only when the user or the source gives one. A command that works from any folder, such as a version lookup, needs no folder change.
- **One complete block per platform.** Each block works copied on its own, with no "same as above".
- **Syntax and quoting:** show each command literally, in its current documented form. Quote concrete path arguments and variable expansions.
- **Name taken:** when the target name may already exist, use the tool's own no-overwrite safeguard. Show the listing before and after, keep the original, and give the safe new name and the verified path the reader finishes with.
- **Unexpected result:** when a version, folder or output differs from what the guide expects, the reader stops and notes what they saw.
- **Uncertain writes:** when it is unclear whether an earlier write took effect, the reader stops and reads the destination itself. A search that finds nothing is not proof on its own. Offer a retry only when the tool guards against duplicates, such as exclusive creation. Otherwise the decision goes to the user.
- **Practice:** a first try of a command that changes files uses a new throwaway file.

Touch only the named destination. Leave out `sudo`, global installs, profile and PATH edits, downloads piped into a shell and recursive deletes unless the source requires them and the user approves.

## Four signals

After each action that changes something, the guide shows these four apart. A read-only command shows its normal output and, for each known failure, the message, the stream it appears on, the status and the fix. It needs no post-state.

1. **Normal output:** what the command printed to standard output.
2. **Diagnostics:** warnings and errors on the error stream.
3. **Immediate status:** captured on the very next line. In PowerShell, `$?` reports cmdlet success and `$LASTEXITCODE` covers only external programs.
4. **Post-state:** the names and contents the destination holds afterwards.

These can disagree. The post-state decides what exists. Read back names and contents together, because matching hashes alone can miss two files with switched names. One run shows all four, with no log file or repeat run.

[Practice with a text file](../references/terminal-practice.md) is an optional walkthrough for a newcomer.

## Completion test

Each host's blocks run in order from a fresh start, beginning with that host's prerequisite check. Every command meets Before writing a command, and each command meets the part of Four signals for its kind, read-only or changing.
