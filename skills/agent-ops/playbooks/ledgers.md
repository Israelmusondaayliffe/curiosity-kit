# Records

Agent Ops holds two record families. Use one per run, never both.

| Record | Tool | Writes |
|---|---|---|
| Legacy ledger | `scripts/agent_ops.py` with `--state` | only through its commands |
| V2 run record | `scripts/agentops.py` | none, read-only checker |

## Select

For an older ledger, confirm the state path, project and run ID. Use the [role briefs](../references/roles.md) verbatim for the selected assignment. Name the state file and do not scan for one. If a legacy ledger and a V2 record claim the same work, there are competing controllers: stop and ask which one owns it. Never convert one format into the other.

## Legacy ledger

```
python3 -I -B scripts/agent_ops.py validate --state <state>
python3 -I -B scripts/agent_ops.py status --state <state>
python3 -I -B scripts/agent_ops.py check-audit --input <audit> --workspace <workspace>
```

Run `resume --state <state>` only when the person asks to continue. Change the ledger only through its commands. For example: `approve --state <state> --input <approval> --contract-sha <sha256>`, or `observe`, `settle` and `stop`, each with `--state` and `--input`. An input file records an approval the person gave in this conversation. It grants none by itself.

## V2 record

Follow `references/record.md`. The check is:

```
python3 -I -B scripts/agentops.py snapshot .agent-ops/current.json --host <claude-or-codex>
```

`no_mechanical_finding` never shows that work is done, proven or authorized.

## Recovery

After an uncertain launch or effect, read the destination. Record what you saw with `observe --state <state> --input <observation>`, then `settle`. Never relaunch to find out.

## Refuse

- Hand-editing the ledger.
- Automatic migration between formats.
- Pointing `agentops.py` at a legacy ledger.
- Treating a ledger field as permission.
