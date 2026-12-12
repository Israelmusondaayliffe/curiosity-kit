# Design It Twice

When the user wants to explore alternative interfaces for a chosen deepening candidate, use this pattern. Based on "Design It Twice" (Ousterhout): your first idea is unlikely to be the best.

Uses the vocabulary in [the codebase-design playbook](../../playbooks/codebase-design.md): **module**, **interface**, **seam**, **adapter**, **leverage**.

## Process

### 1. Frame the problem space

Before producing designs, write a user-facing explanation of the problem space for the chosen candidate:

- The constraints any new interface would need to satisfy
- The dependencies it would rely on, and which category they fall into (see [DEEPENING.md](DEEPENING.md))
- A rough illustrative code sketch to ground the constraints, not a proposal, just a way to make the constraints concrete

Show this to the user, then immediately proceed to Step 2. The user reads and thinks while the designs are produced.

### 2. Produce the designs

Produce at least two meaningfully different designs; use parallel leaf designers when the design space is wide enough to benefit. Designers produce designs directly, without further delegation. Follow [host worker/evidence rules](../../references/host-contract.md). Serially produced alternatives are not independent agents; say so. Each must produce a **radically different** interface for the deepened module.

Give each design a separate technical brief (file paths, coupling details, dependency category from [DEEPENING.md](DEEPENING.md), what sits behind the seam). The brief is independent of the user-facing problem-space explanation in Step 1. Give each design a different constraint, for example:

- "Minimize the interface: aim for 1–3 entry points max. Maximise leverage per entry point."
- "Maximise flexibility: support many use cases and extension."
- "Optimise for the most common caller: make the default case trivial."
- Where cross-seam dependencies matter: "Design around ports & adapters for cross-seam dependencies."

Include both [codebase-design](../../playbooks/codebase-design.md) vocabulary and GLOSSARY.md vocabulary in the brief so each design names things consistently with the architecture language and the project's domain language.

Each design gives:

1. Interface (types, methods, params, plus invariants, ordering, error modes)
2. Usage example showing how callers use it
3. What the implementation hides behind the seam
4. Dependency strategy and adapters (see [DEEPENING.md](DEEPENING.md))
5. Trade-offs: where leverage is high, where it's thin

### 3. Present and compare

Present designs sequentially so the user can absorb each one, then compare them in prose. Contrast by **depth** (leverage at the interface), **locality** (where change concentrates), and **seam placement**.

After comparing, give your own recommendation: which design you think is strongest and why. If elements from different designs would combine well, propose a hybrid. Be opinionated: the user wants a strong read, not a menu.
