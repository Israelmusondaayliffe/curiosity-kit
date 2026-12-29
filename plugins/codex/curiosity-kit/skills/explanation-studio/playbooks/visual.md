# Visual and interactive explanations

Draw only when a relationship is easier to see than to read, such as an order of steps, parts of a whole, a comparison, change over time or a flow between parts.

1. Write the relationships as plain sentences first.
2. Pick the form that shows them: a timeline, a flow, side-by-side bars, labelled parts or a small table.
3. Check that the visual shows each relationship and adds none. Keep the same labels, order, numbers and units.
4. Write a text version that carries the same relationships in the same order, for screen readers, print and anyone who cannot see the image. Offer a table or a spoken version when the reader is offline or prefers not to use visuals.

Done when the text version and the visual say the same things. If a flow chart says A leads to B only when C, the text says "only when C" too.

## Interactive pages

Build one only when acting on the idea teaches more than reading about it: change one input, see one result.

- One self-contained file. No network, outside scripts, fonts, images or frames. Embedded data images are fine.
- Visible labels on every control, keyboard use, a visible focus outline, and results in words, not only colour.
- A reset that returns to the start state, and a clear message for an invalid input.
- Motion only when it explains something, and a reduced-motion version.

[assets/try.html](../assets/try.html) is a working local example: a kitchen timer in seconds that the reader can change, reset and push into an invalid state. Adapt its pattern to the reader's idea. For a practice page, also follow the rules in [teach.md](teach.md).

## Static check

[scripts/check_html.py](../scripts/check_html.py) reads one local HTML file without running, rendering or fetching it. It looks at page structure, the visual element, image descriptions, and anything that would load from elsewhere or send data. Find it from this skill's own folder, the one holding SKILL.md, not from the current working folder.

```
python3 "<skill folder>/scripts/check_html.py" "<page.html>" --json
```

From Python, `inspect_file(Path("<page.html>"))` returns the same dictionary without printing.

Read the result:

- `status` is "static checks passed" or "static checks failed".
- `errors` must be fixed before handing the page over.
- `warnings` need a look and a reason to keep each one.
- `limitation` says the check is not exhaustive and does not prove a useful diagram.
- The exit code is 0 with no errors, even when there are warnings, 1 for failed checks or a file it could not read, and 2 for a wrong command.

Report the result as static. Opening the page, using it by keyboard, a screen reader or a print view is delivery evidence. Claim one only if someone actually did it, and say which.

When the person already has their own HTML audit, use theirs and keep its interface and output. Add this check only if they want it.
