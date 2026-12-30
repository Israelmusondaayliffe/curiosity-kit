# Chart

Use this when [compare.md](compare.md) chose a chart or the user asks for one. It is done when the chart is built or specified, its text alone states the result, and its rendering status is reported.

## Select

Build the chart type the user names. If it would misstate the data, say why and offer the nearest honest type. Otherwise pick from this table:

| The point is | Use |
|---|---|
| values across up to 30 categories, including zero or negatives | a dot chart on one linear scale that includes zero |
| the same values with supplied bounds | dots with interval lines, with the interval named in the caption |
| change across complete periods | a line, with any incomplete period drawn as a separate labeled point |
| a before and an after per category | paired dots joined by a line |
| two measures for each unit, such as cost and conversion per campaign | a scatter plot with one point per unit and both axes labeled with units |
| how values spread across many units | a dot strip, or a histogram with its bin width stated |
| one share or one difference | a sentence |
| two or three parts of a whole | a single labeled 100% bar, or a table |
| exact lookup | a table |

Order categories by the decision's logic: distance from target, size or time. Keep source order when the source order itself carries meaning.

## Keep it honest

- Use one linear scale for everything the reader compares, with zero on it and drawn as a reference line. Bars start at zero. Panels meant for comparison share a scale. A scatter or distribution may start its axes elsewhere when the range is labeled.
- Break a line at a missing period or a definition break, and leave the gap visible.
- Draw intervals only from supplied bounds, and name what kind they are.
- Annotate definition breaks, partial periods, the data cut, and each threshold together with its inclusive or strict reading.
- Display values at the precision set in [data.md](data.md).

## Make it readable without color

Label every series directly, and every point when the points are few enough to read; on a scatter or distribution, label the points the text discusses. Show values as text where they are labeled. Carry distinctions with position, shape or line style, so the chart reads in grayscale. Wrap or shorten long labels, and put the full label in the caption or a table. The title states the finding under the headline test in [compare.md](compare.md). The caption carries the definitions, the window and the unknown counts. The alt text states the result and its key values.

## Export with scripts/chart.py

1. Prepare a checked UTF-8 CSV of 1 MiB or less. A byte-order mark from a spreadsheet export is fine. Every header cell needs a unique, non-blank name, including columns you do not select. It needs one row per category, with 1 to 30 unique categories in display order. Write numbers as plain decimals, such as `-16` or `1.2e3`, with no separators, units, underscores or blanks. Lower and upper columns come as a pair and must contain the estimate.
2. Run:

```
python3 scripts/chart.py split.csv --label part --value change --unit "percentage points" --title "First-contact resolution on all tickets fell about 9 points from Q1 to Q2, though it rose within both chat and email" --caption "First-contact resolution, all tickets, Q1 against Q2. The split holds the mix at Q1 channel shares; a different fixed mix gives a different split. Unknown outcomes: not given. Whole points." --source "Synthetic support records, data cut 1 July" --alt "First-contact resolution fell about 9 points from Q1 to Q2. At Q1 channel shares, rates within channels account for about +7 points and the shift toward email for about -16." --out split-v1.svg
```

   Here `split.csv` is synthetic:

```
part,change
Rate change within channels,7
Shift in channel mix,-16
Total change,-9
```

   Add `--lower COL --upper COL` for supplied bounds. Text limits are 160 characters for a label or title, 600 for the caption, 300 for the source, 800 for the alt text and 80 for the unit.
3. Add `--expect-sha256 HEX` when the user supplied the checked file's digest, taken over the file's bytes as saved. A mismatch means the file changed, so stop and ask.
4. On success the script prints JSON with `status`, `output`, `source_sha256`, `rows`, `verified` and `unverified`. Report each unverified item as unverified. On failure it exits nonzero with a JSON error on stderr. Settle the fix with the user at the source and leave the cells as written.
5. The script creates new files only. When the output name exists, pick a new one, such as `split-v2.svg`.

## Inspect the render

When a viewer is available, open the SVG at the smallest size it will be shown and confirm:

- labels are legible and uncropped
- displayed values match the CSV
- the zero line is drawn
- the title and alt text state the same result
- it still reads in grayscale

With no viewer, report "rendering not inspected".

## Manual fallback

When the script, a runtime or the chart type is unavailable, deliver three things: a table of the values as the source gives them, with units, bounds, unknown counts and any gaps marked; one line describing the shape; and a build spec. The spec gives the chart type, the scale range including zero, the category order, the annotations, the title, the caption and the alt text.
