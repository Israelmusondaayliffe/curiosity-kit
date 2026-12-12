# Control purposes for audits and high-risk operations

Consult this table from [operate](../playbooks/operate.md) for an audit, a release of a shared or consequential app, or another high-risk operation. These 35 source controls are audit coordinates for retained engineering purposes. They are not 35 mandatory artifacts or global PASS fields. Select applicability from the real task; rows that do not apply need no entry. For an applicable purpose, name the project check or observation that can establish it. If essential evidence is unavailable, block the affected claim rather than the entire unrelated task.

| Source IDs | Purpose and adequate evidence |
| --- | --- |
| CF-A01, CF-A02 | Respect approved read/write roots and unrelated files. Inspect scoped paths and rely on actual host permissions. A safe-looking path or lack of escaping symlinks does not prove operating-system confinement. |
| CF-A03, CF-A04 | Prevent secret disclosure and use supported secret references. Check likely output, logs and configuration paths; a pattern scan has stated limits. Do not copy live credentials into fixtures or reports. |
| CF-A05 | Keep network destinations within authorization. Establish actual enforced limits if isolation is claimed; a config field or source regex is not network enforcement. |
| CF-A06 | Use the project's dependency lock and reproducible dependency procedure. A lock file's presence alone does not establish that the build used it. |
| CF-A07, CF-A08 | Separate local work, production writes and elevated provisioning. Verify the real integration, current action grant and observed result. Local templates are not provisioned services. |
| CF-B09, CF-B10, CF-B11 | Keep source understandable and generated/data material appropriately stored. Judge the project's maintenance cost rather than impose universal line, byte or minification bans. |
| CF-B12, CF-B13, CF-B14 | Keep runtime data from accidentally rewriting source; make persistence, generators and migrations deliberate, scoped and recoverable. Inspect paths and actual effects. |
| CF-B15, CF-B16 | Protect atomicity and shared invariants under interruption and contention. Exercise competing actors against isolated state at the real process/storage boundary. Keywords cannot prove these properties. |
| CF-B17 | Validate real external-input boundaries with meaningful malformed, missing, oversized or adversarial cases appropriate to the application. |
| CF-B18, CF-B19 | Establish authentication and authorization for actual users, data and actions. Exercise allowed and denied paths and inspect denied effects. Single-user status does not waive exposure risk. |
| CF-B20 | Record consequential actions where auditability is needed, with useful actor/action/outcome provenance and privacy limits. A replaceable local hash chain cannot alone prove trusted authorship. |
| CF-B21 | Inspect reachable evaluation, shell-input and deserialization hazards and actual safeguards. Static scans support, but cannot certify, absence. |
| CF-B22 | Preserve compatibility and migration/backout or forward-recovery evidence for actual schema changes. A migration file's existence proves neither execution nor correct data meaning. |
| CF-C23, CF-C24 | Run applicable tests, lint and type checks with the project's real tools. Preserve failures and setup blockers. A missing tool does not pass its check. |
| CF-C25, CF-C26, CF-C27, CF-C28 | Bind secret, dependency vulnerability, lock and license checks to the actual release and applicable project policy. Name tool coverage and unavailable sources. |
| CF-C29 | Establish a reproducible build at the scope the release needs. Record artifact/runtime/dependency identity and limits from unavailable services or differing environments. |
| CF-C30, CF-C31 | Classify the actual change and obtain current authority for consequential effects. Evidence generation and release authorization remain separate. |
| CF-C32 | Prove applicable restore or forward recovery using isolated representative state. A backup existing is not a restore test. |
| CF-C33 | Keep user help, owner, limitations and required project records current. Reuse the existing documentation/catalog instead of imposing another registry. |
| CF-D34, CF-D35 | Observe health/errors/usage and ownership/review needs for the running app. Keep release identity, observation time, missing signals and responsible owner visible. No automatic scheduling or retirement follows. |

Apply PASS, FAIL, BLOCKED, UNAVAILABLE and NOT_APPLICABLE to the specific observed check, with its target and reason. Do not pass behavioral obligations because a static search found expected terminology. Do not require Python templates, a donor CLI, fixed models, another provider or any personal sibling to satisfy these purposes.
