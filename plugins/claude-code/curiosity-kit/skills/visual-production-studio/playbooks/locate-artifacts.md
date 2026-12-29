# Locate artifacts

Use this on an image that already exists. The job ends with a ranked findings list and changes no pixels.

Keep three kinds of statement apart in every finding:

- **Observation:** what the pixels show.
- **Evidence:** where you saw it, and at what zoom.
- **Proposal:** what to do about it.

## Two sizes, one grid

1. Record the native size and the final size the person will deliver. If no final size is given, ask once. Without an answer, use the largest display the person named.
2. View the whole image at final size first. Mark anything a viewer notices within three seconds. These are carried findings.
3. Lay a 4 × 4 grid over the native image and view every cell at 100 percent. Mark anything new. These are native findings. This step is done when every cell is marked either clear or with a finding ID.
4. Check each native finding again at final size. If it disappears there, it stays on the list at a lower severity.

## Cause before cure

Read the cause from the pixels. A guess about how the image was made is not a cause.

- **Compression:** blocks or ringing that align to a fixed pixel lattice, often 8 or 16 pixels, or banding that steps across flat areas. Propose asking for an earlier export before any repair.
- **Expected physics:** blur that grows smoothly with distance from the focal plane, motion streaks in one direction, flare that sits on a line through the light source, or grain that stays even across tones. Keep it.
- **Intentional stylization:** a treatment that repeats consistently across subject and background, such as posterized shadows or painted edges. Keep it unless the person says otherwise.
- **Defect:** anything that breaks the image's own rules. Examples are an extra joint, a seam where texture changes abruptly, broken glyphs in text, or a reflection that disagrees with its object.

When two causes fit, record both and name the observation that would separate them.

## Rank

- **Severity 1:** visible at final size and breaks the subject or the message.
- **Severity 2:** visible at final size, outside the subject.
- **Severity 3:** visible at native size only.

## Return shape

```
finding: <id> | cell <row,col> | seen at: final|native
observation: <what is in the pixels>
cause: compression|physics|stylization|defect|undecided
evidence: <crop location and zoom>
severity: 1|2|3
proposal: <smallest fix, keep, or ask for earlier export>
alternative: <second cause or second fix, if any>
```

Return proposals only. A repair is a separate request from the person.

## Synthetic example

The image is a synthetic 4000 px studio photo of a ceramic mug with steam rising behind it. It will be delivered at 1200 px.

**Draft finding, rejected:** "background is mush, severity 2, regenerate."

**Why it was rejected:** at final size the softness increases evenly from the mug's rim toward the back wall. That is expected depth of field, so the finding names physics as a defect.

**Recovery:** reclassify the background as physics and keep it. Then look at cell 2,3 at native size, which holds the real problem. The steam blurs normally behind the handle, then turns sharp again in a 3 px band along the handle's edge. That band is still visible at final size, which makes it severity 1. The proposal is a local edge repair along that band. The alternative is that this is a compositing seam, and the earlier layered file would settle which.
