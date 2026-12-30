# Trace a stalled branch

Use this when one branch has stopped moving and you want its first cause. This job only reads. Fixing the cause is a separate job for `playbooks/revise.md` or `playbooks/run.md`. A failure that keeps coming back after a remedy belongs in `playbooks/diagnosis.md`.

## Steps

1. Start at the stalled node and write down its `needs`.
2. Walk upstream one edge at a time. For an edge where B needs A, the edge is good when all of these hold:
   - A exists
   - A is `done`
   - A's deliverable matches its recorded hash
   - A's inputs are the ones B was planned against
3. The first bad edge is a failing edge whose predecessor has only good edges of its own. Everything downstream of it is a consequence. Stop walking that path at the first bad edge.
4. Keep track of the path you are walking. If you reach a node already on that path, you have found a cycle.
   - Write the cycle as a closed path that starts and ends with the same node ID. Read each arrow as "needs".
   - `snapshot` reports loops under `cycles`. Confirm each step of a reported loop against the actual `needs` lists.
   - A suspected loop that never closes is not a cycle.
5. Treat notes in the record as claims. Where a note disagrees with the record's direct evidence, the evidence decides and you report the note as unverified.

## Case

A food bank's holiday hamper run (`hampers-dec`) has stalled at `deliver`. `deliver` needs `pack-hampers` and `assign-drivers`.

- **First bad edge.** `pack-hampers` needs `receive-stock`, which is `open`. `receive-stock` needs `order-stock`, which is `done` with a matching hash. A note on `receive-stock` says it is waiting for the supplier. The evidence says its only need is met and it was never launched. The first bad edge runs from `receive-stock` to `pack-hampers`. The cause is a predecessor that was ready but never started.
- **A real cycle.** `assign-drivers` needs `driver-rota`, and `driver-rota` needs `assign-drivers`. `snapshot` holds with `node.cycle`, and the path reads `assign-drivers -> driver-rota -> assign-drivers`.
- **Negative outcome.** A coordinator suspected that `pack-hampers` and `receive-stock` formed a loop, because the packers send a recount back. Following the `needs` from `receive-stock` reaches `order-stock` and ends there. No closed path exists. The recount is feedback on a node, not a dependency.

## Finish

Report:
- the stalled node and each path walked
- for each branch, either its first bad edge with the reason as a code and field, or its closed cycle path
- the downstream node IDs that are only consequences

Then stop. The trace is done when every need of the stalled node ends at a good root, a named first bad edge or a closed path.
