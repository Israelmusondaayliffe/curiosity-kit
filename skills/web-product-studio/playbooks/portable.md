# Portable pages and private Artifacts

Use this for a page that lives in one document: an offline HTML file, a native Claude Artifact, or a library, explainer, portfolio, gallery or lesson in either form. If the look is still open, start with [direct.md](direct.md). If an approved design must be matched, start with [translate.md](translate.md).

## Pick the surface

These are three different results. Name the one requested and deliver that one.

| Surface | What the owner gets | What grants it |
|---|---|---|
| Offline file | One `.html` file that opens from disk | A request to build it |
| Native private Artifact | An interactive page inside Claude, visible to its owner | An explicit request for an Artifact or native preview |
| Shared or published page | A page other people can reach | Separate permission, handled in [release.md](release.md) |

A file opened in a browser is not a native preview, and a private Artifact is not permission to share it.

Creating an Artifact places its contents with the host. If the material includes private content the owner did not mention for that purpose, ask before sending it.

## Build the document

1. **Name the visitor's job.** Write one sentence, such as "find the soil note for clay beds and paste it into a message". Make that path work first.
2. **Settle the sources.** Read [sources.md](../references/sources.md) when the page uses someone's images, writing, portfolio or course material. Export only what the page needs. Remove private URLs, generation prompts and embedded image metadata.
3. **Put essential reading in the markup.** Script adds filtering, copying and saving. If script is blocked, the page should still say something useful.
4. **Keep it self-contained.** Inline the styles, script and approved images. Use system fonts, or embed a font whose license allows it. An outside request needs the owner's approval and a useful state when it fails.
5. **Design it for its subject.** Choose type, density and rhythm for this content. Keep real headings, native controls, a page language and a descriptive title. Use the accessibility and layout floor in [states.md](../references/states.md).

For an offline file, place this policy early in `<head>`. It blocks accidental network loads. A native host may apply its own rules, so follow those there.

```html
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'">
```

### Keep content inert

- Insert text with `textContent`. Imported writing, saved data and visitor input never go through `innerHTML`.
- When embedding JSON in a script element, write every `<` as `\u003c`, so content containing `</script>` cannot end the block.
- Parse supplied links with `new URL()` and accept only the schemes the page needs, usually `https:`.
- Keep an approved HTML source's content and interactions. Remove its trackers and unknown scripts, and report what was removed.

## Focus, controls and routes

Apply these defaults to any interactive document, alongside the floor in [states.md](../references/states.md).

- Use `<button type="button">` for an action and `<a href>` for a move to another place. A clickable `div`, or a link that only runs script, is the wrong element.
- Keep the focus outline and restyle it with `:focus-visible` on controls. Give every element that script focuses, such as a heading with `tabindex="-1"`, its own visible `:focus` style, because focus moved by script may not match `:focus-visible`.
- Author each item once, in the markup or in one data list, and give it a stable identity such as an `id`. Every filter, count and detail works from that one set. A filter shows and hides those same items and never gets its own copy of a card.
- When scripts are allowed, hold the filter, the open item, the scroll position and the opener's id in one state object. Change it with a few lines of ordinary script, update the list and the detail from it, and restore it on every return. A `:target`, `:has()` or checkbox flow tends to lose focus, scroll or browser Back. If the owner rules out script, honor that: keep the same single set and offer only the filtering that native HTML and CSS can do over it.
- Return every route from a detail to the same place: the same query, scroll position and focused opener. For a card nested inside a collapsed group, reopen its ancestors from state first. Focus the opener by a stable id when rendering replaces elements.
- Keep each exact constraint the owner set, such as order, wording, limits and breakpoints, the same in every view and after every return.
- Give each card one link or button as its target and place any secondary control beside it. Nested interactive elements confuse both keyboards and screen readers.
- Keep nested markup where it is. Wrap or hide parts of an existing entry instead of replacing it. Any control an activity needs lives in a section that stays mounted outside every list that script hides or rebuilds. Script reads each control from the mounted page, never from a node it has removed.
- Use one hide rule for the set. With script, that is the `hidden` attribute backed by `[hidden] { display: none !important; }`, so a later `display` value cannot reveal a hidden item.
- Read the CSS as written. Confirm each selector matches the real nesting and that `>`, `+` and `~` reach the intended element. Check that shorthands such as `all`, `background` and `outline` do not reset a value set earlier. Set type with longhands such as `font-family`, `font-size` and `font-weight`. A keyword such as `inherit` cannot join other values in a shorthand, so `font: 600 1rem inherit` is dropped whole and silently. One invalid selector in a list discards the whole rule.

## A library that copies honestly

This pattern filters a list, opens an entry, copies its exact text and returns to the same results. Adapt its names, content and styling.

```html
<style>
  [hidden] { display: none !important; }
  pre { white-space: pre-wrap; overflow-wrap: anywhere; }
  button:focus, #title:focus, #exact:focus { outline: 3px solid currentColor; outline-offset: 3px; }
</style>
<main>
  <h1>Clay bed notes</h1>
  <section id="browse" aria-label="Browse notes">
    <div id="tools" hidden>
      <label for="q">Filter notes</label>
      <input id="q" type="search" autocomplete="off">
    </div>
    <p id="count" role="status">2 notes</p>
    <ul id="list">
      <li><h2>Autumn mulch</h2><pre>Spread 5 cm.
Keep stems clear.</pre></li>
      <li><h2>Wet soil</h2><pre>Wait until a handful crumbles.</pre></li>
    </ul>
  </section>
  <article id="detail" aria-labelledby="title" hidden>
    <button id="back" type="button">Back to results</button>
    <h2 id="title" tabindex="-1"></h2>
    <pre id="text"></pre>
    <button id="copy" type="button">Copy text</button>
    <p id="result" role="status"></p>
    <div id="manual" hidden>
      <label for="exact">Exact text to copy yourself</label>
      <textarea id="exact" rows="8" readonly></textarea>
    </div>
  </article>
</main>
<script>
(() => {
  const $ = (id) => document.getElementById(id);
  const say = (message) => { $('result').textContent = message; };
  let current = null, opener = null, scroll = 0;
  let view = 0, busy = false, waiting = false;

  const rows = [...$('list').children].map((row) => {
    const head = row.querySelector('h2');
    const body = row.querySelector('pre');
    const item = {
      title: head.textContent,
      text: body.textContent,
    };
    const open = document.createElement('button');
    open.type = 'button';
    open.append(...head.childNodes);
    head.append(open);
    body.hidden = true;
    open.addEventListener('click', () => show(item, open));
    return { row, words: `${item.title}\n${item.text}`.toLowerCase() };
  });

  function filter() {
    const term = $('q').value.trim().toLowerCase();
    let shown = 0;
    for (const { row, words } of rows) {
      row.hidden = !words.includes(term);
      if (!row.hidden) shown += 1;
    }
    $('count').textContent = !rows.length
      ? 'No notes yet.'
      : shown
        ? `${shown} of ${rows.length} notes`
        : 'No notes match. Clear the filter to see all notes.';
  }

  function show(item, from) {
    current = item;
    opener = from;
    scroll = window.scrollY;
    view += 1;
    waiting = false;
    $('title').textContent = item.title;
    $('text').textContent = item.text;
    $('copy').textContent = 'Copy text';
    $('manual').hidden = true;
    say(busy ? 'An earlier copy is still finishing.' : '');
    $('browse').hidden = true;
    $('detail').hidden = false;
    $('title').focus();
  }

  function back() {
    current = null;
    view += 1;
    waiting = false;
    $('detail').hidden = true;
    $('browse').hidden = false;
    window.scrollTo(0, scroll);
    opener.focus({ preventScroll: true });
  }

  async function copy() {
    if (busy) {
      waiting = true;
      say('Waiting for an earlier copy to finish.');
      return;
    }
    busy = true;
    const mine = view, text = current.text;
    $('manual').hidden = true;
    say('Copying');
    let accepted = false;
    try {
      await navigator.clipboard.writeText(text);
      accepted = true;
    } catch {
      // Missing API and refused permission both use the manual path.
    }
    busy = false;
    if (mine !== view) {
      // This write began in an earlier view, so it reports nothing here.
      if (waiting) copy();
      else if (current) say('Ready to copy.');
      return;
    }
    waiting = false;
    $('copy').textContent = accepted ? 'Copy again' : 'Copy text';
    if (accepted) {
      say('Copied');
      return;
    }
    $('exact').value = text;
    $('manual').hidden = false;
    say('Not copied. The exact text is below to copy yourself.');
    if ([$('copy'), document.body].includes(document.activeElement)) {
      $('exact').focus();
      $('exact').select();
    }
  }

  $('q').addEventListener('input', filter);
  $('back').addEventListener('click', back);
  $('copy').addEventListener('click', copy);
  $('tools').hidden = !rows.length;
  filter();
})();
</script>
```

The notes live once, in the markup, so they read in full without script. Script moves each heading's title into a button inside that same heading and hides only the note text in the list. It copies the text it read from that entry, never from the button or a visible label. Success appears only after the browser accepts the write.

One write runs at a time. Extra presses in the view that started a write join that write. The status says it is waiting, and when the write lands, its result answers every press with no second write. A press in a different view, after Back or on another entry, waits instead. However many presses it gets, once the earlier write lands it makes one fresh attempt for the entry now open. Leaving that view before then cancels the waiting press, so nothing runs for it. A write that began in an earlier view reports nothing in the current one. The manual text appears only when no write is pending, so a late write cannot replace what the visitor copied by hand.

Know its limits:

- Each entry needs one `h2` and one `pre`. Start the text on the same line as `<pre>`, keep continuation lines unindented and escape `<` and `&`.
- The heading holds only its title, because its contents move into the button. Everything else in an entry stays in place. Put a control the visitor uses on an entry, such as a form, in a section that stays mounted outside the list, like the detail view, because filtering and opening hide list rows.
- Write the count to match the entries, or "No notes yet." when there are none, so it is right without script.
- A waiting attempt runs without a fresh click. Browsers that require one refuse it, and the page then offers the manual text.
- Text selected by hand from the open note during a pending write can still be replaced when that write lands. The status says "Ready to copy." once it has.
- An accepted write is the browser's report. Only a paste shows what the clipboard holds.
- A textarea turns CRLF line endings into LF. If exact bytes matter, provide a file as well.
- Its Back control is inside the page. If browser Back or direct links matter, add and test them on the chosen surface.

## Saving, privacy and return

Storage can be missing, full, blocked or cleared. Even reading the `localStorage` property can throw, so keep the whole operation inside `try`.

- Hold the working copy in memory. If saving fails, keep the visitor's input, say "Kept for this visit only" and offer a selectable export.
- Show "Saved" only for the value now on screen, once it is proven stored. Either its write succeeded and reading the key back returned the same value, or it was loaded from storage and passed validation. An edit withdraws the claim until the new value is proven. When the key is empty on first load, claim nothing. If saved data has the wrong shape, fall back to a clean state.
- Use a specific storage key. Browsers differ in how they separate files opened from disk, so never store secrets or assume isolation.
- Treat a standalone file and a page served from the owner's own site as separate cases, and prove saving in each. On a served page, save only what the owner's request covers. In a file opened from disk, the job must still work for one visit when saving fails.
- Tell visitors what is saved and where. Provide a clear action that removes only this page's data.
- In a native Artifact or any other embedded frame, use persistence only if the current host documents it and a write and read succeed there. Otherwise design for one visit.

Distinguish an empty library, no matches and content that could not load. Each needs its own message and next action.

## Teaching without giving the answer away

Anything in the learner's file is available to the learner. Hiding, encoding or hashing a short answer does not protect it.

- Make the learner version from content that never contained the key. Put a requested teacher guide in a separate file.
- Check visible text, comments, data, accessible names, alt text, styles, filenames and print output for answers. Also look for clues such as the correct option always being longest.
- Ask learners to apply the idea to a new case and commit to a choice with a reason. Set the number of tasks the owner asked for, one application each, and end each task at that committed choice. Repeating a sentence from the lesson is not application.
- After the commitment, show the criteria for a sound reason so the learner can check their own, or show the visible consequences of the choice. The page marks nothing and asks nothing further, so the feedback closes the task. A simulation may calculate what a choice causes, but it should not store a "correct" choice.
- If private automatic marking is essential, the key needs a server. That is a job for [build.md](build.md).
- Print the full learner response, since a textarea can clip it. Copy the response into a print-only element with `textContent`.

**Works:** a lesson on drainage gives a new garden plan. The learner places a bed and explains why from the slope and soil shown. After the choice is committed, the page shows the criteria for a sound reason, such as tracing where runoff goes, so the learner can check their own. It never names the best spot and asks nothing further.

**Fails:** a quiz looks clean, but one choice has `aria-label="Bed B, correct"`. A screen reader announces the answer and anyone can find it in the source.

## Create a native private Artifact

1. **Confirm the capability.** Use the Artifact feature actually offered in this session and follow its current instructions for format, libraries and size. If it is absent, as it may be in Codex, say the native preview is unavailable and that it needs a Claude session that offers it. Do not swap in a file, host or public link unless the owner chooses one.
2. **Check visibility before creating.** If the only available action would also share or publish, stop and ask.
3. **Create the page the host expects.** Adapt the document wrapper, policy, storage and clipboard behavior. Working from disk does not prove that they work in the native frame.
4. **Use the rendered Artifact.** Complete the visitor's job there. If you cannot see or operate it, report that it was created but its behavior was not observed.
5. **Revise the same Artifact** when the host supports it, so the owner does not collect near-duplicates.

Report the location and visibility exactly as the host shows them.

## Check the delivered copy

Use the final file or Artifact, not an earlier draft. For wider proof, follow [prove.md](prove.md).

- Turn script off. Every note must read in full with the right count, and an empty library must say "No notes yet." With script on, a filter that matches nothing must say so in its own words.
- Write down which items should be visible, then compare that list with what is actually rendered: on first load with no filter, with each filter applied, after clearing it, and after returning from a detail. Each set must match exactly, with no item missing, extra or shown twice.
- Filter, open an entry, return, and confirm the query, position and focus remain, with focus visible on the heading and on the returned control. Repeat through every other route into a detail.
- Give one entry extra markup, such as a small form, and load the page. Every control the script reads must be found at start and still be in the page. Open that entry, return and open it again. The second open must show the same title and text, and every control must still respond.
- Copy an entry. After the label changes, paste into a scratch field and compare every character. Copy again, then try a different entry.
- Keep a copy pending, for example at an unanswered permission prompt. Go Back, reopen the same entry and press Copy. The status must wait, then report this attempt, and no manual text may appear while the earlier write is pending. Repeat with a different entry.
- Refuse clipboard access, then try where the clipboard API is missing. The page must not claim success, the manual text must match the current entry, and Copy must retry.
- Block storage, enter something and confirm it remains usable for the visit and that nothing says "Saved".
- If the page saves, start with its key empty and confirm it claims nothing. Save something, reload and confirm the same value returns. Use the clear action, reload, and confirm only this page's data is gone.
- Complete the job by keyboard, at narrow width, at desktop width and with enlarged text.
- For an offline file, disconnect the network and reopen it.
- For a lesson, search the source for every answer, then inspect the accessibility tree and print preview.

**Sharp failure:** the button says "Copied", but pasting produces the previous entry. The label changed and the job failed.

Done when the requested surface exists, its main job was completed there, and any check that could not run is named as unknown. Deliver the file or Artifact with its limits. Leave sharing and publishing untouched.
