# Keep skin real

Use this on a portrait or figure image whose skin reads as synthetic. Edit only under an edit the person has granted for this image. Otherwise return the region map and proposals.

Describe skin only by what the pixels show compared with the source. Leave complexion, age and personal traits unnamed. "Match the color of the source cheek" is precise without naming anything about the person.

## Three problems that look alike

Sort each smooth or odd patch before you repair anything.

- **Glare:** a bright core with a soft falloff, placed where the light would strike, with pore texture returning at its rim. Keep it, or lower its intensity. Never print texture into its core.
- **Smoothing:** pores and fine lines erased evenly, with no relation to the light, leaving a waxy midtone. This is the repair target.
- **Noise:** speckle that appears equally on skin, hair and background. Treat it across the whole image, never as a skin problem.

## Region by distance

Split the visible skin into regions: forehead, each cheek, nose, upper lip, chin, neck, and hands when shown. Judge each region at three viewing distances:

1. the whole image at final size
2. the face filling the screen
3. one patch per region at 100 percent

Repair texture only where smoothing shows at distance 1 or 2. Texture that only shows at distance 3 is invisible work that risks a stamped pattern.

## Keep list

Before editing, list every individual mark by location and size. Marks include freckles, moles, scars, lines, stubble, flushing and visible veins. After editing, each mark must still sit in the same place at the same scale. A missing mark rejects the edit.

## Matched comparison

For each repaired region, set three crops side by side at the same zoom:

- the source region
- the repaired region
- an untouched reference region from the same image

The repaired texture should resemble the reference region, and its average color should match the source region.

Then view the whole image. The face should still belong to the body and to the light.

Record each result as observed (seen in the crops), evidence (which crop and zoom) or proposed (not yet done).

## Prompt for a permitted edit

```
Inside the supplied mask on the forehead only, restore natural skin texture with fine irregular pores and faint lines matching the untouched left cheek in this image. Keep the existing skin color, brightness and highlights. Keep the freckle above the left brow exactly where it is. Change nothing outside the mask.
```

## Return shape

```
region: <name> | problem: glare|smoothing|noise
seen at: whole|face|100 percent
keep list: <each mark present or missing>
color vs source: matched|shifted, <direction>
decision: keep|revert|retry with <one change>
```

## Synthetic example

The image is a synthetic portrait with a waxy forehead and a glare spot on the nose.

**Draft repair, rejected:** it textured both areas and was rejected for three observable reasons.

- At face distance, the forehead pores repeat in identical rows.
- The freckle above the left brow is gone.
- The glare on the nose now has pores printed through its core.

**Recovery:**

1. Leave the nose glare as the source shows it.
2. Mask the forehead alone.
3. Run the prompt above, with the freckle named.
4. Compare the result against the source crop and the left-cheek reference.

The retry was kept.
