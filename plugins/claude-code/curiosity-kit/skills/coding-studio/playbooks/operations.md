# Operations

Use this playbook for software that other people already use. That includes an internal tool on a shared server, a team CLI, a scheduled job and a service. A local change request never implies a deploy. Each production action needs the user's yes naming the system and the action. Production actions include a deploy, a config change, a migration, an access change, a restart, a restore and a deletion.

## Before any production action

Write down five things for the change.

- **Owner:** the person who approves it and who answers if it breaks.
- **Action:** exactly what will change, where, and the exact version or artifact that will run.
- **Check:** the observation that shows it worked.
- **Rollback:** the steps and how long they take, written separately for the code and for the stored data the change touches.
- **Trigger:** the measured condition that starts the rollback.

If any of the five is unknown, the action waits. Working credentials show capability, not authority. When the user does not own the system, hand its owner the evidence instead of acting. If an action times out or its result is unclear, read its effect on the target and follow [recovery.md](recovery.md) before repeating it.

## Platform prerequisites

Find the requirements in the repository: the Dockerfile, compose file, Helm chart, Terraform, systemd unit, Procfile or CI deploy job, plus runtime pins such as `.nvmrc`, `.python-version` or the `go.mod` toolchain. List the required environment variables by name, the ports, quotas, schedules and file permissions. Compare each requirement with what the target reports, such as the runtime version on the host or the platform's settings page. A mismatch stops the change. When you cannot read the target, name each unverified requirement and who can read it.

## Compatibility during rollout

Old and new versions run side by side during a rollout. Old clients, queued jobs and scripts that call the tool keep running too. Change schemas in two releases. First add the new form and write to both forms, backfill, and switch reads. Remove the old form in a later release. Give new config keys safe defaults. Prove compatibility by running the previous version against the new schema in staging or a local copy. For exported APIs and typed boundaries, read [../references/contracts.md](../references/contracts.md).

## Access control

Grant the smallest access that does the job. Run jobs under a service account rather than a personal token. Record each grant with its owner and expiry. Removing access is a production action as well. Check access from the receiving side by reading the effective permissions, or by trying the action as that role in staging.

## Secrets and confidentiality

Refer to a secret by its name, such as an environment variable or a secret manager path. Keep its value out of code, logs, commits, pull requests and chat. A secret that appears anywhere else is exposed. Tell the user, rotate it with the owner's permission, and then remove the copy. Rewriting history does not undo an exposure. Keep production records out of fixtures, tests and issue text, and use synthetic or approved redacted samples instead. For data quality diagnosis, use [debugging.md](debugging.md).

## Integrity under concurrency

Shared tools have people and jobs acting at the same moment. Look for read and write cycles without a lock, files written without an atomic rename, scheduled jobs that overlap when they run slowly, and retries that create duplicates. Give each resource one writer through a lock, a unique constraint or an idempotency key.

**Worked case.** `sync-users` runs hourly from cron but takes 70 minutes, so the runs overlap and duplicate rows. Wrapping it as `flock -n /var/lock/sync-users.lock sync-users` makes the second run exit at once. To check, start two runs together on a copy and confirm the result matches a single run. Then stop one run partway and confirm it leaves no half-written file.

**Negative case.** Adding a startup delay only moves the overlap.

## Dependency and data lifecycles

Track the end-of-life dates for the runtime and key libraries, and plan upgrades before support ends. Lock file changes follow the single-writer rule in [implementation.md](implementation.md). For data, record its retention period, who may delete it, where its backups live and how a departing user exports their own records.

## Backup and recovery

A backup counts only after a restore into an isolated place succeeds and matches the source. Compare row counts or checksums, and confirm the tool opens the restored data. Never restore over production to test a backup. Record how long the restore took and compare that with how long users can wait. Before a risky change, take a fresh backup and prove it can be read.

## Code and data roll back separately

A code rollback returns the running version. Every record the bad version wrote, changed or deleted stays as it is now. Treat stored data as its own rollback.

1. Find the affected records from the version's timeline and its logs. Copy them to a private location the owner approves before changing anything.
2. Repair only from a verified source, such as a backup proven by a restore or the system of record.
3. Repair only with the data owner's yes for those records, as a separate production action.
4. Check by comparing the repaired records with that source, and confirm the running code reads them.

When no verified source exists, report the damaged records with what is known about each, and leave them as they are. A code fix alone repairs no stored data.

## Cutover

1. Confirm the prerequisites, compatibility and a proven backup.
2. Tell affected users the window and the expected effect.
3. Move a small share first, such as one host or a small percentage of traffic, where the platform allows it.
4. Confirm the version and health as described in the next section.
5. Keep the old version ready until the watch window ends without a trigger.

Roll back as soon as the trigger fires, using the code and data steps planned for it. The trigger is a number, such as an error rate above twice the baseline for five minutes.

## Version health

A version is deployed when the running target reports it. Read the version endpoint, run `--version` on the installed tool, or compare the image digest the platform shows. A version is healthy when the error rate, latency, job success and queue depth stay within the pre-release baseline for a fixed window. Health counts only while the target reports that version, so a change of reported version starts the window again. Without a baseline, report the version as deployed with health unknown. A good report reads like this: "4.2.1 reported by all 3 hosts at 14:00. 5xx rate 0.2 percent against a baseline of 0.2 percent over 30 minutes." End the watch at the window's end or at the trigger, whichever comes first.

## Incident containment

1. **Contain.** Take the smallest reversible step that stops the harm and that you have permission for. That can mean turning off a flag, rolling back to the last healthy version, pausing a job or revoking a leaked key. Ask the owner when the system is not the user's. A code rollback stops new harm and repairs nothing already stored, so route damaged data to the section on code and data rollback.
2. **Preserve.** Copy the logs, timestamps, versions and affected records to a private location the owner approves, before any restart or cleanup.
3. **Inform.** Tell the owner and affected users what is known and what is not.
4. **Diagnose.** Once the harm has stopped, find the cause with [debugging.md](debugging.md).
5. **Record.** Write a timeline from the evidence, with each action and who approved it.

Contain with one change at a time. If a containment step is interrupted, use [recovery.md](recovery.md) before you repeat it.

## Retirement

1. **Inventory.** List the consumers from access logs, schedules, callers in other repositories and links in docs.
2. **Announce.** Give the date, the replacement and an owner for questions.
3. **Quiet period.** Disable the tool or make it read-only in a way you can re-enable in minutes. Watch for traffic.
4. **Archive.** Export or archive data as its retention rule requires.
5. **Remove.** Take away access, scheduled jobs, alerts and DNS entries.
6. **Finish.** Delete data and revoke credentials last, because they cannot be undone, and only with explicit permission.

Each step names its owner and its rollback. The last step's rollback is the archive from step 4, once a restore of it has been proven.

Done when every production action has an owner, a check read from the target, a rollback and a trigger, and the report separates deployed from healthy with the evidence for each.
