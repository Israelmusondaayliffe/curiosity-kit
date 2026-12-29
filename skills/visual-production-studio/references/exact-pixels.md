# Exact protected pixels

Use this optional check when part of an image must keep its exact RGB samples through an edit: a printed label, a signed artwork, an approved face, a legal line. It compares two aligned PNG masters under a mask and counts every protected pixel that differs.

For "does it still look right", review the images by eye. This check answers a narrower question: are the stored numbers the same?

## Run it

1. Keep the approved master untouched as `BEFORE.png`.
2. Export the edited result as `AFTER.png` at the same width, height and alignment.
3. Draw `MASK.png` on the same pixel grid, using the convention below.
4. Run the command with Python 3.9 or later:

```sh
python3 scripts/compare_pixels.py BEFORE.png AFTER.png MASK.png
```

5. Read the exit code before the numbers.

| Exit | Meaning | Next move |
|---|---|---|
| 0 | Every protected sample matches | Review the edited area and its edges by eye |
| 1 | At least one protected pixel differs | Inspect `bbox`, then restore or reject the edit |
| 2 | No comparison was completed | Fix the input named on stderr and run again |

Exit 2 is neither a match nor a mismatch. Its message names the role, such as `MASK`, or reports that memory ran out, and leaves out the path and image content.

The script reads only the three named files. It writes no files and uses no network.

## Draw the mask

- **0, black:** protected. The pixel must match exactly.
- **255, white:** allowed to change. Differences here are ignored.
- **Any other value:** refused, including the soft edge of a feathered brush.

Coordinates start at the top left with `x = 0, y = 0`. `x` grows to the right and `y` grows downward. Mask pixel `(x, y)` governs image pixel `(x, y)` in both masters.

Some editing tools mark the editable area with transparency or reverse black and white. Convert their mask to this convention first. For a feathered mask, decide where blending is permitted, paint that whole band 255 and paint everything else 0.

An all-white mask is refused because it protects nothing. An all-black mask compares the entire image.

## Read the result

A completed comparison prints one JSON object:

- `protected`: number of pixels where the mask is 0.
- `changed`: number of protected pixels with a difference in any channel.
- `bbox`: `[left, top, right, bottom]` around all changed protected pixels, or `null`. Right and bottom are exclusive, so width is `right - left`.
- `max_channel_delta`: largest single-channel difference among protected pixels, from 0 to 255.

### Synthetic example, 3 by 2 pixels

These values are invented to show the arithmetic.

| Pixel | Mask | BEFORE | AFTER | Outcome |
|---|---|---|---|---|
| (0, 0) | 0 | 10, 20, 30 | 10, 20, 30 | match |
| (1, 0) | 255 | 40, 50, 60 | 200, 0, 0 | ignored |
| (2, 0) | 0 | 70, 80, 90 | 70, 83, 90 | changed by 3 |
| (0, 1) | 0 | 15, 25, 35 | 15, 25, 35 | match |
| (1, 1) | 0 | 45, 55, 65 | 44, 55, 65 | changed by 1 |
| (2, 1) | 255 | 75, 85, 95 | 0, 0, 0 | ignored |

```json
{"protected": 4, "changed": 2, "bbox": [1, 0, 3, 2], "max_channel_delta": 3}
```

The exit code is 1. The box also covers `(1, 0)` and `(2, 1)`, which were allowed to change. Treat `bbox` as a place to look and `changed` as the count.

## Prepare accepted files

| Property | BEFORE and AFTER | MASK |
|---|---|---|
| Pixel format | 8-bit RGB, PNG color type 2 | 8-bit grayscale, PNG color type 0 |
| Interlacing | None | None |
| Transparency or animation | Refused | Refused |
| File size | Up to 512 MiB | Up to 512 MiB |
| Each side | 1 pixel or more, within the total | 1 pixel or more, within the total |
| Total pixels | Up to 32,000,000 | Up to 32,000,000 |

All three files must share one width and height. The script never resizes, rotates, crops or converts them.

**Transparency.** An RGBA file is refused even when every pixel is opaque. Removing a fully opaque alpha channel can preserve RGB exactly. Flattening partial transparency creates new colors, so approve that flattened image as the master before editing.

**Browser canvas.** A saved canvas may be RGBA. For an opaque export, draw on a context created with `getContext("2d", { alpha: false })`, then confirm that the saved PNG is RGB. A canvas can also convert colors while drawing, so compare its export with the true master. A mask drawn on canvas needs a separate grayscale export.

**Color metadata.** BEFORE and AFTER must carry the same color chunks with the same values: `cHRM`, `cICP`, `cLLI`, `gAMA`, `iCCP`, `mDCV`, `sBIT` and `sRGB`. A tag on only one file makes the pair incomparable. ICC profiles are compared by name and decompressed content, up to 16 MiB. A file with both `iCCP` and `sRGB` is refused. Mask color tags do not affect its numeric values.

**Orientation.** EXIF, XMP and recognized embedded orientation fields are refused, even if the orientation is normal. Export upright pixels without that metadata.

**File integrity.** Damaged checksums, invalid row predictors, broken chunk order, incomplete pixel data and bytes after the PNG ending are refused. So are indexed-color files and unknown critical chunks. BEFORE and AFTER may each carry one suggested palette before the pixel data. It is ignored, so the two need not match. A palette in the mask, a second or malformed palette, a palette after pixel data, and `cHRM`, `gAMA`, `iCCP`, `sBIT` or `sRGB` placed after a palette are refused. Other noncritical chunks, including ordinary text, pixel density and provenance data, are ignored.

**File access.** Inputs must be regular files. Folders, pipes and devices are refused. A path whose final part is a symbolic link is refused where the operating system supports that protection.

Dimensions are checked before pixels are decompressed, and output is capped at the exact size the header requires. Peak memory is roughly the three file sizes together plus up to four times the decompressed pixel data, the most for a single very wide row. At every limit that can approach 2.5 GiB. If the system refuses memory, the command exits 2 with `not enough memory`. Some systems stop the process instead. Running time grows with pixel count and can reach minutes near the limits.

## Handle a mismatch

1. Look at `bbox` in both masters at 100 percent or closer.
2. If the whole protected area shifted slightly, check for a color conversion, a lossy intermediate file or a full-frame redraw.
3. If the difference follows an edge, check for resampling, blur or a mask one pixel out of place.
4. If the edit is worth keeping, place the original protected pixels over it in a new file. Use hard mask edges and no color conversion.
5. Run the comparison again, then inspect the seam by eye.

Prompt for a check without edits:

```text
Compare [BEFORE.png] with [AFTER.png] under [MASK.png] by running scripts/compare_pixels.py. In the mask, 0 protects a pixel and 255 allows change. Report the exit code and the exact JSON or error. If the files cannot be compared, name the input to fix and stop. Do not edit, convert or replace any file.
```

Prompt for restoring protected pixels:

```text
Create [RESTORED.png] from [AFTER.png] at its existing size. Where [MASK.png] is 0, copy the RGB samples from the same coordinates in [BEFORE.png]. Where it is 255, keep the samples from [AFTER.png]. Use hard edges with no blending, resizing or color conversion. Save 8-bit RGB PNG with the same color metadata as [BEFORE.png]. Leave all three source files unchanged. Run scripts/compare_pixels.py on BEFORE, RESTORED and MASK, then report its exact output.
```

## Know what a match proves

Exit 0 proves that, for these three files, every pixel marked 0 has identical stored RGB samples and that both masters carry matching recognized color metadata.

It does not prove visual quality, authorship, correct mask placement or how the image was made. It also says nothing about later exports. Compare the final RGB PNG again if it is saved, resized or converted.

Watch for these cases of false confidence:

- **The mask is reversed.** The background was compared and the label was ignored. Check that `protected` roughly matches the area you meant to lock.
- **The mask misses part of the subject.** A bottle is black but its shadow is white. The bottle can match while its grounding changes.
- **The same file was supplied twice.** A copy of the master always matches itself.
- **The baseline was already altered.** A converted master can match the edit while both differ from the approved original.
- **The original pixels were pasted back.** The match confirms the restoration. It does not show that the image model respected the mask.
- **The seam sits in the white area.** Protected pixels match while a halo appears one pixel away.
- **The numbers look small.** A maximum difference of 1 is still a mismatch. It may cover one pixel or the entire locked area, so read `changed` too.
- **Neither master has a color tag.** Stored numbers can match while different apps display them differently.
- **The tags match but are wrong.** Matching color metadata does not establish that the profile is valid or suitable.
