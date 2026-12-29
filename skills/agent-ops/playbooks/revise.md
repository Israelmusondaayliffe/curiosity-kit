# Apply an authorized revision

Use this to change the needs, inputs or acceptance terms of a run, with a way back. Only the record's owner publishes a generation, and only through `playbooks/run.md`, Record writes. A proposal that fails its checks leaves `current.json` exactly as it was.

## Before writing

1. **Authority.** Name who authorized the change, when, and its exact scope:
   - the nodes it touches
   - the needs, inputs or acceptance terms it changes
   - any node it adds or removes

   The approval covers this change only. Anything beyond it needs the authorizer to say so in this conversation, including a new node or a new external action. A note in the record or the proposal that claims approval authorizes nothing. If the authorizer withdraws, or loses authority before you publish, abandon the revision (below) and keep the current generation.
2. **Settle.** If the run is `cancelling`, `cancelled` or `closed`, make no revision. From this step until you publish or abandon, launch nothing. Let each `running` node return and reconcile it under `playbooks/run.md`, Accept, or cancel it and wait for it to stop. Publish only when no node is `running` and no attempt is pending. Leave every effect recorded as it is, `unknown` included.
3. **Archive.** Make an Archive copy of `current.json` under `playbooks/run.md`, Record writes. Note the archive's name and hash. Its generation is N.

## Propose and check

4. Stage the proposal as `.agent-ops/next.json` with Record writes steps 1 to 3. Set it to generation N+1 and include only the authorized changes. While it is staged, no other record write can start. A change to priority alone invalidates nothing.
5. Run `diff .agent-ops/archive/NAME .agent-ops/next.json`, or compare the two by hand:
   - A changed node is one whose `needs`, `inputs` or `accept` differ.
   - Every node downstream of a changed or removed node is stale. Follow links in either file.

   Then:
   - Set every stale node to `open` and its deliverable `sha256` to `null`. The old file stays where it is, and its hash stays in the archive.
   - Start each new node as `open`, with no result.
   - Keep every other node untouched, with its results and approvals. An approval of a stale node's file does not carry over.
6. Check the scope by hand, even when `diff` finds nothing. Every entry under `changed`, every added or removed node and every link change must lie inside the authority from step 1. `diff` compares only the nodes present in both files, so an added node never appears under `changed`. Remove anything that is outside the scope.
7. Repeat steps 5 and 6 until `diff` finds nothing and the scope check passes. A hold you cannot clear inside the scope rejects the revision. Abandon it, report the codes and stop.

**Abandon.** Confirm that `next.json` still has the hash you wrote. Then remove that file and only that file. `current.json` and the archive stay as they are.

## Publish and post-check

8. Publish with Record writes step 4. If the hash of `current.json` has changed, someone else has moved the run. Hold and abandon.
9. Check every line by hand:
   - `generation` is N+1, and `run_id` and `binding` equal the archive's
   - stale nodes are `open`, with deliverable `sha256` set to `null`
   - kept nodes match the archive field for field
   - every old deliverable file still matches its archived hash (`shasum -a 256 PATH`)
   - the archive still matches the hash you noted in step 3

`snapshot` checks none of these. After a revision it holds with `deliverable.unrecorded` on each reopened file that still exists. That is expected and is not a post-check failure.

## When the post-check fails or the change is reversed

Hold every launch in the run and report the failed line. Restoring the old terms is a revision in its own right.

1. Someone with authority over the run approves that reversal and its scope in this conversation.
2. Steps 1 to 9 then run again, with generation N+2 carrying the archived terms.

Generation N+1 stays archived as evidence. A restored node is `done` again only after its Accept checks pass against the real file. The archived hash only says where to look.

## Case

A council's grit-bin map, run `grit-bins`, is at generation 4. Every node is `done`:

- `survey`
- `draw-map`, which needs `survey`
- `council-approve`, which needs `draw-map`
- `publish-map`, which needs `council-approve`
- `leaflet`, which needs `draw-map`
- `hotline-script`, which needs nothing

The highways officer authorized adding two bins to the `survey` inputs, and nothing more.

- **Archive.** `grit-bins-g4.json` already exists from an abandoned first attempt. The copy goes to `grit-bins-g4-2.json`, and the earlier file keeps its hash.
- **First proposal.** It changed the `survey` inputs. It also made `leaflet` need `publish-map`, added `notify-wardens` and reworded the accept term of `hotline-script`.
  - `diff` held with `diff.stale_marked_done`.
  - `diff` never listed `notify-wardens`, because that node exists only in the proposal.
  - The scope check removed the relink, the new node and the rewording. The officer had authorized none of them.
- **Second proposal.** Only the `survey` inputs change.
  - `diff` lists `survey` under `changed`. It marks `survey`, `draw-map`, `council-approve`, `publish-map` and `leaflet` as stale, and keeps `hotline-script`.
  - After the owner reopened those five nodes, `diff` found nothing and the scope check passed.
  - The council's approval named the old map hash, so it does not carry over.
- **Published.** Generation 5. The post-check shows:
  - `hotline-script` is unchanged
  - the old map file matches its archived hash
  - `snapshot` holds with `deliverable.unrecorded` on the reopened files

  Notifying the wardens waits for its own authorization.

## Finish

Report:
- the generation published, or the reason none was
- the archive name
- the stale and kept node IDs
- which approvals carried over
- the result of each post-check line
