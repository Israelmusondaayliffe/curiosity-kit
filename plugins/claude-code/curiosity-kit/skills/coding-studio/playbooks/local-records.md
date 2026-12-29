## Before and after evidence snapshots
Use evidence.py when a change needs a record of specific files. Before editing, run evidence.py snapshot with --root, each --file, --context and an --out path outside the files under review. After the change, run evidence.py check with that snapshot, the same --root and the same --context to see which recorded files differ. Stop and report any difference you did not expect before you edit further. Check independently by diffing the named files with the project's own version control. A snapshot records state only. It does not stage, commit or approve anything.

For a requested debugging loop, inspect the [manual reproduction template](../scripts/hitl-loop.template.sh) before use. Require permission before running commands.
