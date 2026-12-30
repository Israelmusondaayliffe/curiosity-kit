# Design prerequisites and work interfaces

Use this to lay out nodes before a run starts, or to add nodes to a run. The result is a set of nodes ready to enter the record, plus a decision to work solo or in parallel. Field formats are in `references/record.md`.

## Steps

1. **Outputs first.** List every output the run promises. For each one, name:
   - the node that makes it
   - the one path it writes
   - an accept term a person could check against the file
2. **Real needs only.** Add a need from B to A only when B consumes A's output, or when B cannot be checked until A is accepted. Ask one question: could B be done correctly if A's output did not exist yet? If yes, there is no need. Priority, convenience and who is free are not needs.
3. **Shared writes.** List each path with every node that writes it. Two writers on one path never run together. Either give the path to one node and have the other hand its content over, or add a need so they run in turn.
4. **Interfaces.** For each need, state what A hands to B:
   - the path
   - the content ID that B records in its `inputs`
   - what B checks before using it
5. **Feedback with a ceiling.** A review that sends work back is not a need pointing upstream. Record it as attempts on the reviewed node, with a limit. Rework and the outcome at the limit follow `playbooks/run.md`, Retry, including its rule at the ceiling.
6. **Solo or parallel.** Branches may run in parallel when they have no needs between them, share no path and a second worker is really available. A mostly linear chain, or branches that all touch one file, go faster with one owner working in order. Record the choice and the reason.
7. **Check.** Run `snapshot` on the draft record. Without Python, follow every `needs` list by hand. Look for names that match no node and for paths that return to their start.

## Case

A museum relabels gallery 3 (`gallery-3-labels`). The nodes are `research`, `write-en`, `translate-cy`, `photo-select`, `print-proof` and `install`.

- **A preference, not a need.** The curator wanted `photo-select` before `write-en`. The labels can be written without the photos, so `write-en` gets no need on `photo-select`.
- **A shared write.** A separate caption fix also edited `labels/en.txt`. It was folded into `write-en`, which is now the only writer of that file.
- **An interface.** `translate-cy` needs `write-en` and records `en-text:v2` in its `inputs`.
- **A ceiling.** `write-en` gets two review attempts.
- **Parallel work.** `translate-cy` and `photo-select` write different paths and share no need, so they can run in parallel.
- **Negative outcome.** An early draft made `print-proof` need `translate-cy`, and also made `translate-cy` need `print-proof` so the translator could see the layout. The check showed the loop `print-proof -> translate-cy -> print-proof`. The translator actually needed the label size, not the proof. The label template went into the `translate-cy` inputs as `label-template:g3`, the need on `print-proof` was removed, and the loop disappeared.

## Finish

Hand over:
- a node table with ID, needs, inputs, accept term, output path and writer
- the solo or parallel decision, with its reason
- the check result

A solo owner would work this run in this order: `research`, `write-en`, `photo-select`, `translate-cy`, `print-proof`, `install`.
