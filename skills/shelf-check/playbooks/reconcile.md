# Reconcile

You reach this file from [../SKILL.md](../SKILL.md). Host views, redaction rules and the record format are in [../references/hosts.md](../references/hosts.md). The comparator is optional, and every step below also works by hand.

## Frames

A frame is one record: one host, one scope, one fixed list of surfaces and one time. A typical timeline has four frames:

F0 before → F1 after the change → F2 after sync → F3 after restart

Every frame in a timeline uses the same host, scope and surface list. A surface may change status between frames, but it may not drop off the list.

## Steps

1. **Collect the frames.**
   - Take each frame fresh. Read every listed surface with the host steps, then write a record.

   Done when each frame has a status for every listed surface.

2. **Compare each pair.**
   - Compare F0→F1, F1→F2, F2→F3 and F0→F3.
   - **By hand, for each surface:**
     - Check that it was observed in both frames. If it was not, the effect is unresolved, but still give the count from any side that was observed, and give no count for a side that was not.
     - Give each alias one presence result: present in both, absent in the later observed view, or new in it.
     - For an alias present in both, list the changed fields (kind, version, enabled, evidence). Do this even when content is unknown.
     - Judge content:
       - equal or different under one method
       - not comparable when the methods differ
       - unknown when either fingerprint is missing
   - **With the comparator:** run `python3 -I /absolute/path/to/shelf_compare.py F0.json F1.json`.
     - It rejects a pair with a mismatched host, scope or surface list.
     - It also rejects items on unobserved surfaces, duplicate keys, unsafe aliases, sha256 values shorter or longer than the full 64-character digest, and paths with a link or `..`.
     - It prints structure only.
     - It describes the records, not runtime behavior.

   Done when every pair has a result for every surface.

3. **Read the timeline.**
   - **Reappeared:**
     - The item was present, then absent in an observed frame, then present again in a later observed frame.
     - Say "same content" only if the fingerprints are equal under one method.
     - Otherwise say "same alias returned, identity unknown".
   - **Substituted:** the same alias and method show different content. This holds for that view only.
   - **Unresolved span:** if a surface was not observed in some frame, the chain breaks there and that span is unresolved.
   - **Failed effect:** judge each exact registration against the outcome requested. Disable, removal, stopped delivery and a dropped cache are separate outcomes.
     - Disable: failed in that view when the item still shows enabled after the reported disable. A disabled entry can stay listed; that is the expected result.
     - Removal: failed in that view when the item is still listed after the reported removal, whatever the success message said.
     - Stopped delivery: failed when a new, separate run appears afterwards. Dropped cache: failed when that cache is still observed.
     - Duplicates: a same-label entry under another alias proves nothing about this one.
   - **Failed stays failed:** a failed check stays failed even if a later frame shows the source unavailable or not observed. Report the failure and the later unknown together.
   - **Deliveries:** count separate runs, not repeated log lines from one run. A run after sync and a run after restart are two runs.

   Done when every alias has one line.

4. **Report.** Include:
   - the scope
   - observed counts for each frame, with no count for a surface not observed
   - differences: each alias's line from step 3, including any failed effect
   - unresolved spans
   - unknowns
   - the next decisive check

   Done when every unknown has a check that would settle it.

## Example (synthetic)

| | F0 | F1 |
|---|---|---|
| plugins | observed: cal-import-a, enabled, fingerprint sha256-plugin-folder | observed: cal-import-a gone |
| hooks | observed: 1 hook | skipped |

**Result**
- In F1, cal-import-a is absent from the observed plugins view. That does not mean it was removed everywhere.
- Hooks are unresolved: the count is 1 before and not observed after. No hook is reported as removed.

**Contrast**
- Suppose cal-import-a is still shown enabled in F1 after the user reported disabling it. Then the disable did not take effect in that view. Had F1 shown it disabled, the disable took effect even though the entry stays listed.
- If F2 then shows plugins unavailable, the F1 failure stands and the F2 state is unknown. Neither replaces the other.
- cal-import-b, also labelled "Import calendar", keeps its own alias and owner. It is not part of this result.

**Next check:** record hooks after restart (F3).
