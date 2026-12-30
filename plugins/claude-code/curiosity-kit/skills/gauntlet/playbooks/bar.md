# Bar

Write the bar, a human-readable file, and freeze it before any work starts. A loop uses the bar alone. A panel later pins a separate ballot agreement to it, as [Panel agreement](#panel-agreement) describes.

## Decisions first

- The bar names three things:
  - the decision the owner will make
  - a measurable user outcome
  - the failure threshold that sinks the outcome
- Every criterion is material unless the bar freezes it as nonmaterial by name.
- Every item except desired qualities is mandatory.
  - "None", with a reason, is a known value.
  - A blank, a guess or "unclear" is unknown.
  - Any mandatory unknown keeps the bar a draft. A draft approves nothing and starts nothing.
- Approval comes from the owner in the host conversation. An approval field in a file grants nothing.
- Approving the bar on its own fixes the target and starts no work. Work starts only under an authorization from [SKILL.md](../SKILL.md). One authorization may cover both freezing this bar and running the whole loop.

## Fill the bar

Write the bar as one Markdown file: the goal first, then every item below.

| Item | What it settles |
|---|---|
| Goal | The owner's goal, in the owner's words |
| Criteria | Each criterion's id, its wording, its group (quality or integrity) and whether it is material. Word each one neutrally, so that a seat can receive it as written without learning who made what or what result is expected |
| Decision | What the owner chooses once the result is in |
| User outcome | Who does what, observed how, under what conditions |
| Failure threshold | The observation that fails the outcome |
| Hard vetoes | Failures that sink the run whatever else passes |
| Desired qualities | What the owner wants beyond the threshold (optional) |
| Source | The original artifact, pinned by commit or sha256 |
| External yardstick | The inspectable comparison the result is judged against |
| Users | Who uses the result, and whose judgment counts |
| Stakes | The cost of a wrong pass and the cost of a wrong fail |
| Proof strength | The required E-level for each criterion, set with [references/evidence.md](../references/evidence.md) |
| Panel shape | Full certification, or a scoped size stated here, also set with [references/evidence.md](../references/evidence.md). A scoped size never counts as full certification. |
| Writable and protected paths | Each product file the owner named, or each directory the owner granted, written with a trailing slash, plus every protected path. In verify-only, writable is "none". The write rules are in [SKILL.md](../SKILL.md) |
| Readable paths | Each path the owner explicitly granted for reading, collected before launch. Together they cover every input the work needs, every writable and protected root the run hashes, and each operator location whose created records are read back. Reuse a read grant the owner already gave. Protection, a mention or a write grant never grants a read. List every uncovered path with the mandatory unknowns, once, before freezing |
| Operator locations | Agreed once with the owner in this conversation: the exact bar path, the exact ledger path, the scratch folder, and the exact workbench path or "none". A panel adds the agreement, ballot, reply and export folders. Each lies outside the writable paths, the protected paths and the audited records, and no two overlap, except that the bar file may sit in the scratch folder. The ledger's folder holds only the ledger. In verify-only, the ledger is a new review ledger, never the audited one |
| Allowance | Cost, time and attempts, with a reserve held back for final verification |
| Stop | Bar met, owner stops, negligible progress over a stated window, or allowance spent |
| Acceptance owner | The person who accepts the work. A verdict, even a mechanical pass, is a recommendation to that person. Acceptance is that person's own decision. |

## Make the outcome measurable

**Test:** a stranger holding the artifact and the threshold reaches the same pass or fail you would.

| Vague | Measurable outcome | Failure threshold |
|---|---|---|
| "Faster export" | A 50,000-row export finishes in a fresh process in under 90 s on the reference machine, with output byte-identical to 3.2 | Any of 5 runs takes over 90 s, or any byte differs |
| "Clearer refund page" | 6 of 8 blind first-time readers state both the 30-day window and the receipt condition | Fewer than 6 readers, or any reader states a term the page contradicts |
| "Better trailer cut" | Full playback runs 1:58 to 2:02, keeps the three licensed tracks unaltered and shows no dropped frame at any of the six transitions | Any track is altered, any frame drops, or the runtime falls outside the interval |

Each row names who observes, what they observe and the number that decides.

Before freezing, write one plausible wrong result: one that satisfies the wording but would mislead the owner. Tighten the threshold until it fails that result.

**Example:** a reader gives "30 days" from the headline and misses the receipt condition. A threshold that checks only the window passes this reader. The refund row above names both terms so that it fails.

## Test the premise

List each premise the goal rests on, such as "the rejections come from the file format, not the data". Test each one against the material the owner supplied, and record one result:

- **Holds:** cite the anchor that supports it.
- **Contradicted:** quote the evidence with its anchor, list the premise first among the mandatory unknowns, and let the owner decide.
- **Untested:** mark it unknown. A premise that a material criterion depends on counts as mandatory.

This test runs here whether or not a grill ran. It adds no scope and starts no grill.

## Find the yardstick

When the owner gives no yardstick, find the strongest comparison the owner can open, such as:

- the last version users trusted
- the original before the edit
- the cited source
- a product the users already rely on

State why you chose it in one sentence. For example: "Yardstick: the 3.2 export, because finance reconciles against it every month."

If no comparison exists, write "none" with the reason. The bar then judges against the threshold alone.

## Size the allowance

Set one allowance for the whole job.

- Hold the verification reserve back from every other use.
- [carve.md](carve.md) divides the allowance among helpers.
- [resume.md](resume.md) tracks spent and reserved amounts.

There is no round quota. The stop condition ends the work.

## Freeze

1. Show the full bar in the reply, with mandatory unknowns listed first.
2. Once no mandatory unknown remains, state that this exact text awaits the owner's approval. When an owner authorization already covers freezing it, freeze it without asking again. After a grill stop, add no question here or anywhere else.
3. On approval, or under that authorization, and only in a mode that writes state:
   - save the bar as a new file at its exact bar path, never over an existing file
   - record the sha256 of its exact bytes. Loop and worker assignments cite this digest; see [dispatch.md](dispatch.md).
4. In plan mode, or when no bar path is authorized, the bar stays in the reply and nothing is dispatched.

To change a frozen bar, write a new generation as a new file with its own digest, and keep the earlier generation. A panel then needs a new agreement. Ballots made against an earlier agreement never count toward the new one.

## Panel agreement

Only a panel, full or scoped, needs this second file. Once its roster is complete, fill [assets/agreement.json](../assets/agreement.json) with exactly the keys [references/format.md](../references/format.md) defines:

- copy the frozen bar, byte for byte, into the agreement folder, and list it under `files` with its sha256 beside the candidate and evidence files
- take each criterion's id, group and material flag from the bar
- leave the goal, the paths, the locations and every permission in the bar file

[dispatch.md](dispatch.md) step 4 freezes the agreement and computes its digest. Each reviewer receives only its own criteria, worded as in the bar, and the agreement digest. No reviewer receives the bar file.
