# Run a schedule from design to retirement

Use this when work should repeat on a clock. Designing a schedule, creating it, suspending it and removing it are separate acts. Each act on the scheduler needs the owner's current authority for that exact entry. A run never changes its own schedule. Any change is a new proposal the owner approves.

## Case

A café posts next week's staff rota as a PDF to the shared folder `Rota` every Sunday at 18:00. Tomás owns the run and approved one entry for this job.

## Design

Write these into the run record before anything is created.

- **Zone:** `Europe/London` by name, never a fixed offset. UK clocks change on 28 March and 31 October 2027.
- **Late:** a fire up to 2 hours late still runs and is marked late. Anything later counts as missed.
- **Missed:** no automatic catch-up. Tomás posts that week's rota by hand on Monday morning.
- **Overlap:** if the previous fire is still running or its upload is `unknown`, the new fire only reports.
- **Proof per fire:** a file named `rota-` plus the date, present in `Rota`, opened and matching the accepted hash.

## Lifecycle

1. **Activate.** Create the entry in the scheduler you already have. Without one, a calendar reminder and a person running the same steps is the fallback.
2. **Read back.** Open the scheduler's own listing and compare zone, time, command and next fire with the design. An entry that differs is disabled and reported. An entry not yet read back is not active.
3. **Observe each trigger.** Confirm the fire time in the scheduler's history, then the output file, then the destination proof. A "succeeded" status without the file in `Rota` is not a delivery. When a fire shows no delivery, first run one bounded read-only diagnostic of that fire. Read the scheduler's run record for it: the command, its exit status or error text, and its output. Then read `Rota` and the drive for partial files, other effects and charges. Report where the chain broke, then stop. Any retry or hand posting waits for that report and step 4.
4. **Suspend** on an `unknown` effect, two late fires in a row, or Tomás's word. Disable the entry, read back that it is disabled and set the record to `paused`. Nothing dispatches while paused. Resuming needs every effect reconciled and Tomás's go-ahead.
5. **Retire.** Remove the entry, read back that it is gone, and confirm no fire after removal. Earlier fire records stay as they were. Then end the record under `playbooks/run.md`, Close. Set it to `closed` with the reason only when every mandatory output is accepted and no effect is `unknown`. An effect still `unknown`, such as an upload behind a step 4 suspension, is first labelled with `playbooks/resume.md`, section 3. If it stays `unknown`, the run goes through `cancelling` and ends `cancelled`, and Tomás gets the list of `unknown` effects.

## Worked path

After the 28 March change, readback shows the next fire at 18:00 local, 17:00 UTC, which is correct. On 4 April the fire comes at 18:02 and the file is present with a matching hash. On 11 April the scheduler reports success, but `Rota` is empty. The fire's run record shows that the PDF was built and that the upload step logged a permission refusal, because the drive permission had expired. The drive shows no partial file. Proven absence still allows no automatic replay. Tomás suspends the entry, confirms nothing else went out and posts by hand. In June the café moves rotas into a staff app, and he retires the entry. The 11 April gap is proven absent, so it does not block closing. He closes the record only once every mandatory output is accepted and no effect is `unknown`.

## Finish

The record shows the design, each readback, every fire with its destination proof or its gap, the suspension and its reason, the confirmed removal, and the end state. That end state is `closed`, or `cancelled` with its list of `unknown` effects.
