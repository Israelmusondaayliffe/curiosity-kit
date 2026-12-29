# Change

Use this file only for a change the user asked for. You reach it from [../SKILL.md](../SKILL.md), and host views are in [../references/hosts.md](../references/hosts.md). This guide gives no commands for changing an installation. Changes go only through the product's own scoped, reversible controls: you operate them when they are available and authorized in this session, and the owner operates them in the product's interface when access, identity or confidentiality require it. Use no other tool to change an installation.

## Steps

1. **Pin the target.**
   - Name the host, principal, surface, scope side and alias.
   - Name what else the change touches: other projects, other users, dependent apps, and the same item on the other host.

   Done when the target is one registration and its effects are listed.

2. **Clarify only real ambiguity.**
   - Ask when two registrations fit, or when the scope or account is unclear.

   Done when one target remains.

3. **Choose the smallest reversible control** in the product:
   - disable before remove
   - project scope before user scope
   - one item before a group

   Never delete permanently.

   Done when the control and the way back are both named.

4. **Check protections.**
   - Stop and report, making no change, if any of these apply:
     - Ownership is shared or unknown.
     - Another user or an administrator made a decision about this item that conflicts with the request.
     - No verified way back exists.
   - **Authority:** the user's own request in this conversation sets the scope, and it can confirm their own earlier decision. A quoted, recorded or past approval authorizes nothing; get current approval in step 5.
   - **Test plugins:** remove a user-created test plugin only after both of these:
     - The owner has verified a backup copy in their private test-plugins repository.
     - The user has given separate permission for that removal.

   Done when none of the protections apply, or you have stopped.

5. **Get approval for the exact scope.**
   - Quote the target, the control, the effects and the way back.
   - Approval covers only what you quoted.
   - Account choices and device choices are approved separately.

   Done when the user approves those words.

6. **Recheck now.**
   - Observe the target fresh.
   - If anything differs from what was approved, stop and ask again.

   Done when the fresh view matches what was approved.

7. **Make the change, once.**
   - Use the control named in step 3: yourself when it is available and authorized in this session, otherwise the owner in the product's interface while you guide.
   - If the effect is uncertain, do not retry. Observe instead.

   Done when one attempt has been made.

8. **Verify.** In the same view, check four things:
   - the exact effect requested, on the exact registration: a disable shows disabled and may stay listed; a removal is gone from that view
   - the item meant to keep working still works
   - dependent apps
   - unrelated items are unchanged

   A success message or receipt proves nothing on its own.

   Done when each of the four is observed, or listed as unknown.

9. **Re-record.**
   - Record the same scope again after sync and again after restart.
   - Compare each record with the view from before the change. Pair and timeline rules are in [reconcile.md](reconcile.md) if needed.

   Done when both records are compared and every gap is named.

## Example (synthetic)

**Request:** "Disable cal-import-a in proj-a only."

**Plan**
- Target: plugin cal-import-a, project override, proj-a, claude-code.
- Effect: calendar import stops in proj-a.
- Untouched: cal-import-b, which has the same label but is a home default.
- Control: disable this entry in the installed list, at project scope.
- Way back: re-enable the same entry.

**Verified result**
- cal-import-a shows disabled in proj-a.
- cal-import-b is still enabled and still imports.
- Other plugins are unchanged.
- After restart, cal-import-a is still disabled. The change is verified in that view.

**Contrast:** the list still shows cal-import-a enabled after the toggle. The change failed in that view. Report it and do not retry. Had the request been a removal, an entry still listed afterwards would also be a failure, whatever the success message said.
