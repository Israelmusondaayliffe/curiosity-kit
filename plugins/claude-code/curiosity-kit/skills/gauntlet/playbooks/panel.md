# Panel

Use this for an existing Gauntlet run, after the person launched Gauntlet with `$gauntlet` or `/curiosity-kit:gauntlet`. Work only on the run directory they named.

## Read the ledger first

```
python3 -I -B scripts/gauntlet.py report --run-dir <run-dir>
```

Run `resume --run-dir <run-dir>` only when the person asks to continue the run.

## Guarded panel

```
python3 -I -B scripts/review.py check-frozen --frozen <frozen> --root <root> --expected <sha256>
python3 -I -B scripts/gauntlet.py precheck --run-dir <run-dir> --input <panel-plan>
python3 -I -B scripts/review.py blind --ours <ours> --reference <reference> --contract <contract> --packet <packet> --sealed-map <sealed-map> --seed <seed>
python3 -I -B scripts/review.py validate-critic --input <return>
python3 -I -B scripts/review.py consensus --input <ballots>
```

Pin every target by commit or sha256.

- **Critics.** Each critic is a fresh subagent that never sees author history, earlier verdicts or the expected winner. Cross-family critics need authorization.
- **Material criteria.** Any failure vetoes the result, and every dissent stays on record.
- **Votes.** Votes decide only frozen nonmaterial criteria, each one separately, by strict majority.
- **Writes.** In verify-only mode, write only to a new ledger disjoint from the audited one, a scratch folder and the panel's own folders. Without those locations, give the would-be rows and the cost in the reply.
- **Cost.** Record cost once for every outcome, failures included.

## Recovery

After an uncertain dispatch, read the destination before relaunching. Then run `python3 -I -B scripts/gauntlet.py recover --run-dir <run-dir>`. Changed bytes make earlier ballots stale.

## Refuse

- Editing the audited ledger.
- Counting an unknown, missing or tied result as a pass.
- Running `recheck` from `gauntlet_check.py` without authorization.
- Treating any verdict as acceptance.
- A second controller on the same run.

Assign [separate roles](../references/panel-roles.md) and compare returned evidence with the original files.
