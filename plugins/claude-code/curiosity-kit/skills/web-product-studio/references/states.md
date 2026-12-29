# State field guide

Open this guide when a change, defect, review or proof touches what a screen shows between actions. Each entry names the exact choice and the negative that separates a real implementation from one that only looks right. Record what you observe in the format [evidence.md](evidence.md) defines.

## The discriminating negative

When a screen sends an effect, such as an order or a payment, a mock and a real flow look the same until a response is lost. The cheapest disproof is to let the server receive the request and then drop the reply. Run it in a disposable setup, such as a local fixture or a test account, so the dropped reply never touches real orders.

- A real flow reaches an honest unknown state with the input intact, read-only and Submit blocked.
- A fake shows success, shows failure or clears the form.

Run this check first on any screen that sends an effect. A screen that only reads skips it.

## States

| State | Exact choice | Negative that disproves it |
|---|---|---|
| Request | Mark the region `aria-busy`. Keep the control's name. For a read, block only a second submit. For an effect, also hold the submitted values read-only until an outcome is known, as interrupted effects describe. | A double tap sends two requests, or a field edited mid-send no longer matches what was sent. |
| Validation | Check on submit, then on blur for fields already in error. Put the message beside the field through `aria-describedby`. Focus the first invalid field and keep every typed value. | The server rejects a field the client accepted, and the error appears only as a toast. |
| Identity | When the session expires, keep the draft, reauthenticate in place and return to the same field. | The sign-in redirect comes back to a blank form. |
| Permission | The server refuses the action. Hiding a control is presentation only. | The hidden action still succeeds when called directly. |
| Deep link | The server authorizes a private URL on every load. Public samples come from an explicit allowlist and need no account. | Signed out, a copied private URL shows the record, even for one frame. A listed sample that redirects to sign-in is a false failure. |
| Failure | Name what failed, what was kept and the next action. A correctable rejection reads differently from an outage. | "Something went wrong" appears over an emptied form. |
| Cancellation | For a read, or an effect not yet sent, abort the request, return to editable and ignore any reply that arrives later. Once an effect is sent, Cancel only stops the wait, and interrupted effects decide what follows. | The person cancels a search, then a late reply navigates away. |
| Race | For reads, tag each request and apply a reply only when its tag matches the latest intent. A sent effect is never superseded or dropped as stale. Its outcome comes from interrupted effects. | Slow results for "ca" replace the results for "cat", or a late order reply is discarded as stale and the order stays hidden. |
| Stale result | Refetch when the tab regains focus and after any write. Mark cached data as cached. | After an edit, Back shows the old value as current. |
| Empty | Separate four states: never had any, filtered to zero, loading and failed. | A failed fetch renders "Nothing here yet". |
| Storage denial | Wrap every storage call, because even reading `localStorage` can throw. Fall back to memory and say that the draft will not survive a reload. | `setItem` throws a quota error and takes the submit handler down with it. |
| Reload | The URL holds view state. Storage holds drafts. The server holds accepted work. | A reload during submit shows a blank form while the order already exists. |
| Back | Push a history entry for places a person would name. Replace the entry while they type a filter. Back closes a dialog that a URL opened. Redirect after a successful POST. | Back resubmits the form, or leaves the app instead of the step. |

Retry, and Cancel or a race after an effect is sent, are covered under interrupted effects.

## Interrupted effects

1. Keep the input on every path except confirmed acceptance.
2. Create one attempt key when the person commits. A retry of the identical operation reuses it. An edit or a definitive rejection retires it, so the next send gets a new key.
3. Freeze what was sent. From the send until an outcome is known, the submitted values and their key stay fixed, the fields are read-only and Submit is blocked. This holds while sending, checking and unknown. Editing reopens only at rejected, or at an absence proven as item 5 defines it.
4. Treat a timeout, a dropped connection, a gateway error or a Cancel after sending as unknown, never as failed and never as editable. Cancel only stops the wait. It cannot recall a request the server may already hold.
5. Whenever a wait ends without a reply, and before any retry, ask the destination about the key:
   - **Accepted:** show the server's live record. Offer no retry and no resend. Where the server offers a reversal, offer that instead.
   - **Rejected:** handle it as a rejection, with the reasons beside their fields.
   - **Absent:** this is proven absence, the only absence the screen acts on. The destination confirms that it accepted nothing under the key. It also confirms that no request already sent under that key can still commit. That covers the first send, every retry and any delivery still delayed or in flight. The proof is read after the most recent send and covers every send through it. Each new send voids it, so an earlier absence never ends a later wait. Keep the same input. Offer a deliberate retry of the identical operation under the same key, only while the destination still accepts that key. When the key has expired or is unsupported, offer no retry.
   - **Cannot tell:** anything short of proven absence. This includes a plain not found, a write still pending, replication lag, a stale answer, a finality report that is unclear or unavailable, an absence read before the latest send and a lookup that fails. Stay unknown. Keep the input held, the key stored and Submit blocked. Offer no retry and no edit. Offer Check again, which asks the destination once more.
6. Use these terminal states:
   - accepted, showing the live record
   - rejected, with its reasons, the key cleared, the input kept and focus on the first field to correct
   - unknown, with a reference the person can check later
   - draft held in memory only, after a storage failure, announced once and never described as saved
7. Undo for a reversible effect is either a delayed commit or a server reversal that reports its own result. A label change alone is not undo.

## Worked transition

An order is submitted and the reply is lost.

```
state: editing | sending | checking | accepted | rejected | absent | unknown
// fields are read-only in sending, checking and unknown

submit(form):                                          // only on a deliberate tap
  if state not in (editing, rejected, absent): return  // never resend accepted, unknown or in flight
  if not attempt or form != sent: attempt = newKey()   // new or edited operation
  sent = copy(form)                                    // frozen snapshot, same form after absence keeps its key
  if not trySaveDraft(sent, attempt, sending): sayMemoryOnly()
  state = sending                                      // every send voids an earlier absence
  reply = send(sent, attempt, abortSignal)             // Cancel aborts the wait, not the order
  if reply.accepted:  accept(reply.record)
  if reply.rejected:  reject(reply.fields)
  if reply.transport or reply.aborted: reconcile()     // sent, so the outcome is unknown

accept(record):
  state = accepted, attempt = none, show(record)       // the server's live record, no retry
  tryClearDraft()                                      // if this fails, restore finds the key accepted again

reject(fields):
  attempt = none, state = rejected, trySaveDraft(sent, none, editing), focusFirstInvalid(fields)

reconcile():
  state = checking
  found = lookup(attempt)                              // a miss, lag or failed lookup is unclear
  if found.accepted:  accept(found.record)
  if found.rejected:  reject(found.fields)
  if found.absentFinal: state = absent                 // proven absence, item 5. Retry calls submit(sent) only while the key stays valid
  if found.unclear:   state = unknown, trySaveDraft(sent, attempt, unknown), showReference(attempt)  // no retry, no edit, Check again calls reconcile()

restore():                                             // reload, or pageshow with persisted true
  pending = memoryDraft or tryReadDraft()              // memory is newer when storage failed
  if not pending: return                               // nothing pending, keep what is shown
  attempt, sent = pending.attempt, pending.form        // identity first
  if attempt: reconcile()                              // checks the old draft, never replays it
  else: state = editing with pending.form
```

**Unexpected return path.** The phone loses signal while the order is sending. The person taps Back, then Forward.

- The browser restores the page from its back-forward cache with the spinner frozen, and no request is running.
- A naive page re-enables Submit, and a second tap creates a second order.
- A `pageshow` listener that checks `persisted` calls `restore()`. It takes the attempt key from the draft, then reconciles. Submit stays blocked until the destination answers, and the old draft is never sent again.

**Cancel after commit.** The server commits the order, and the person presses Cancel before the reply arrives.

- Following the read rule, a page returns to editable and drops the late reply. The person changes the quantity and submits under a new key. Two orders exist while the first looks cancelled.
- This page aborts only the wait and calls `reconcile()`. The fields stay read-only through checking, the lookup finds the key accepted, and the live first order appears with Submit still blocked.

**Delayed commit.** The server holds the order transaction open, and the person presses Cancel before it commits.

- The lookup finds no key yet. A page that reads that miss as absent reopens editing. The person changes the quantity and submits under a new key, then the first transaction commits. Two orders exist while the first was reported absent.
- This page reads the miss as unclear and stays unknown, read-only, with Submit blocked. Check again later finds the key accepted and shows the live first order.

**Held retry.** The first send ends in proven absence. The person retries the identical order under the same key, the server holds that write open, and the person presses Cancel.

- A page that judges finality by the first send alone reads the fresh miss as absent and reopens editing. The person changes the quantity and submits under a new key, then the held retry commits. Two orders exist.
- This page needs absence that covers the retry too. The miss stays unclear, the page stays unknown and read-only, and Check again later shows the retry accepted as the one order.

**Limits.** The pseudocode assumes the server accepts an attempt key idempotently, can look it up and can report proven absence as item 5 defines it. Without that report, a miss never becomes absent. Without the first two, unknown is a terminal state and the screen must say so. Under storage denial, a reload cannot find the attempt, and the page never claims the draft was saved. Tell the person before they leave that this tab holds the only record.

## Keyboard and focus

- When a dialog opens, focus moves inside it. It goes to the first control, or to the heading when the action is destructive.
- Tab stays inside the dialog through `showModal()` or `inert` on the page behind.
- Escape closes the dialog unless closing would discard input.
- Closing returns focus to the opener. When the opener is gone, such as a deleted row, focus goes to the next row or to the list heading.
- A route change moves focus to the new heading.
- One polite live region announces each async result once. Assertive announcements are for blocking errors only.
- Focus stays visible in every state. Sticky bars and the virtual keyboard never cover it.

**Negative:** Tab from the last dialog control reaches the page behind, or deleting from a dialog drops focus to the document body.

## Mobile

- Targets are at least 24 by 24 CSS pixels with spacing, and 44 where space allows.
- At 320 CSS pixels wide, nothing scrolls sideways. Data tables and maps are the only exceptions.
- The virtual keyboard never covers the field in error or the submit control. Scroll them into view against `visualViewport`.
- Long and translated labels wrap. Truncation never removes the word that tells two items apart.
- Match `type`, `inputmode` and `autocomplete` to each field so the right keyboard and autofill appear.

**Negative:** at 320 CSS pixels wide, a long product name pushes the price off screen.

## Motion and midpoints

The state model owns the truth, and animation only shows it. Change state without waiting for `transitionend`. That event never fires when the duration is zero, the element is removed or the tab is hidden.

Every transition can be interrupted. At its midpoint an element is either interactive or `inert`. It is never visible but dead, and never hidden but clickable.

Under `prefers-reduced-motion: reduce`, replace movement with an instant change or a short fade. Keep the state change, the focus move and the announcement.

**Negative:** reopen a dialog during its closing fade. It comes back half transparent with focus on the body, or it stays stuck closing because the end event never came.

## Gestures

Every swipe, drag, pinch and long press needs both a visible single-pointer control and a keyboard path.

- Swipe to delete pairs with a delete button and undo.
- Drag to reorder pairs with move up and move down.

Keep horizontal swipes away from the screen edge, where the system Back gesture lives.

**Negative:** a carousel that only swipes, tested with a keyboard and then with a mouse.

## Graphics

Check each graphic's values on their own, against that graphic's own query, for at least one known point. Two charts that share a source can still differ by filter, period or unit. Every chart has a table or text with the same numbers, and colour never carries meaning alone.

**Negative:** two charts drawn from one cached array, where one is labelled the third quarter but shows the second.
