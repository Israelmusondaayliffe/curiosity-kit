# Restore a photo

Use this when the person supplies a damaged or degraded photograph for repair. Edit only when the person has granted edits to this image in this conversation. Otherwise return the ranked plan and stop.

## The ladder

Work from large structure to small, one rung at a time. A fine-detail pass on a crooked or faded base sharpens the wrong thing.

1. **Geometry:** crop, rotation, perspective and lens bow.
2. **Tone and color:** fade, cast and contrast.
3. **Damage:** creases, tears, stains, dust and scratches.
4. **Fine detail:** sharpening, grain and local texture.

Rank the rungs the image needs by the harm you can see. Skip any rung the image does not need.

## One rung, one save, one zoom

Before you start, choose an anchor patch. This is an undamaged area with real fine structure, such as fabric weave, a hair edge or paper fiber.

Before each rung, save a copy named after that rung. After each rung, view the anchor patch beside the previous copy at 100 and 300 percent. Then decide:

- **Keep** the rung when the damage is reduced and the anchor still reads as the same material.
- **Revert** to the saved copy when the anchor gains a pattern it did not have, repeats identical cells, or turns smoother than its undamaged neighbors.
- **Stop** the whole restoration when two attempts at the same rung both revert. Report what remains.

## Plausible, never recovered

A region lost under damage has no recoverable truth. Fill it only from the evidence around it, and log it as reconstructed. Never call it recovered.

Keep the source's character:

- its grain, paper tone and lens softness, so that a restored print still reads as a print
- each person's asymmetry and marks, exactly as the source shows them
- the surface of each material, so that wool stays wool and enamel stays enamel

In the log, label each line as observed (seen in the pixels), proposed (not yet done) or evidence (a crop and zoom that shows the result).

## Prompt for a permitted edit

```
Edit only the area inside the supplied mask on this photograph. Remove the white crease line. Continue the surrounding texture, grain and tone into the masked area. Leave every pixel outside the mask unchanged. Add no detail, pattern or sharpness that the pixels next to the mask do not already show.
```

## Return shape

```
rung: geometry|tone|damage|detail
action: <what changed>
anchor at 300 percent: kept|reverted, <what was seen>
reconstructed: <regions filled without source pixels>
remaining: <damage left, and why it was left>
```

## Synthetic example

The image is a synthetic scan of a creased print. It shows a person in a cable-knit sweater, faded toward magenta, with a crease across the chest. The anchor patch is the knit at the left shoulder.

1. **Tone rung:** kept.
2. **Damage rung, first attempt, rejected:** a whole-image request returned crisp cables and sharpened eyelashes. At 300 percent the new cables repeat every 40 px, while the source anchor stays soft.
3. **Revert:** back to the tone copy.
4. **Recovery:** mask the crease alone, use the prompt above, and leave the knit soft. The 2 cm of cable under the crease is logged as reconstructed.
