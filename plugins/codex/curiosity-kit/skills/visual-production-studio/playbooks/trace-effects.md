# Trace effects

Use this when an edit adds, removes or moves something physical. A real object changes what surrounds it. The technique is the consequence trace. Walk a fixed list of channels outward from the edit. For each channel, record what the source shows, what the edit should change as a result, and whether that change lands in a locked area.

## Anchor before proposing

Find evidence already in the image. An existing cast shadow gives the light direction. A window frame gives the shape of the light. A wet patch shows how water behaves on that surface. Every proposed consequence points to an anchor. A consequence without an anchor is marked as a guess.

## Walk the channels

- **Light:** direction and softness, read from an existing shadow.
- **Shadows:** a cast shadow along that direction, plus a dark contact line where the object meets a surface.
- **Glass and clear materials:** whatever shows through, bent and tinted, and any bright caustic where light gathers.
- **Occlusion:** what an added object hides, or what a removed object must now reveal.
- **Weight:** a cushion that dips, a cloth that creases, a shelf that holds the load.
- **Water:** ripples, darkening where wet, refraction of whatever lies below the surface.
- **Reflections:** mirrors, polished floors, windows and metal. Each one shows the edit from its own angle.
- **Direction:** wind, motion and flow, such as steam leaning the same way as a curtain.
- **Nearby surfaces:** color bouncing onto a pale wall or table.

Skip a channel only after writing why it does not apply.

## Locks outrank consequences

When a consequence falls inside a locked area, stop on that row and put the choice to the person. Until they answer, the lock holds. The consequence is left out and listed as missing.

Coordinates are pixels in the source image, counted from its top-left corner. x increases to the right and y increases downward. Each range includes both ends.

```text
The new vase would cast a shadow across the locked handwritten card at x 980 to 1240, y 760 to 900. Choose one: let the shadow darken the card while every word stays readable, move the vase so the shadow misses the card, or keep the card untouched and accept a missing shadow there.
```

Describe each consequence as plausible and consistent with its anchor. The trace does not compute optics or claim a result is physically correct.

## Worked example (synthetic)

The edit adds a glass vase of water to a sunlit table. The anchor is the chair leg's shadow, which falls down and to the right, so the light comes from the upper left. The person allowed the shadow on the card.

The candidate is rejected because the vase shadow falls left, against the chair shadow, and there is no caustic on the wood.

For recovery, return to the approved source. Resend the request with only the failing rows rewritten against the anchor.

```text
Add a clear glass vase half full of water at x 1020 to 1160, y 480 to 740, with its base on the wood just above the card. Its shadow falls down and to the right, parallel to the chair leg shadow, and softens with distance. Place a small bright caustic inside that shadow on the wood. Darken the card only where the shadow crosses it, and keep every word readable.
```

## Return shape

```text
channel | anchor seen | proposed consequence | locked area? | status
shadows | chair leg shadow, down-right | vase shadow down-right | card, permitted | pending check
```
