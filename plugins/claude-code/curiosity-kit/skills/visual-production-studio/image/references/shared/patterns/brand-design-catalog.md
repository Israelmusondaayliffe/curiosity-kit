# Brand Design Catalog


35+ brand design use cases with prompt templates. Use-case ideas credit Amir Mušić's Nano Banana design prompt catalog (Feb 2026); the source prompt wording is not redistributed here. Templates marked [ORIGINAL] are written for this kit to cover the same use case. Templates marked [RECONSTRUCTED] are inferred from visual output descriptions and shared patterns.

---

## Category 1: Branded Products

### UC 1.1: Creative Product Concepts [ORIGINAL]

**What it does**: AI invents a novel utility product using a brand's design DNA, materials, and philosophy. The brand doesn't actually make this product.

**Input type**: Smart prompt (AI decides the object)

**Template**:
```
[BRAND NAME]: invent one useful object the brand has never sold (not clothing, shoes or bags), designed the way the brand would design it.
Object: [AI picks a home, tech, tool or sport item] made in the brand's own materials and colours, with close-up detail on seams, grain and engraving.
Photo: magazine product shot, macro lens, shallow focus on the key detail, soft studio light with a thin rim light.
Background: plain pale [pastel tone] backdrop with no visible shadow.
Text: small grey brand logo bottom right; bottom left, one short grey caption in a tight sans-serif naming the object and its main material.
```

**Placeholders**: [BRAND NAME]
**Visual output**: Single hero product on pastel studio background with UI overlays.
**Brand adaptation**: Works for any brand. AI autonomously selects object type and materials based on brand DNA.

---

### UC 1.2: Premium Beverage [ORIGINAL]

**What it does**: Non-beverage brands reimagined as wellness elixir bottles. AI auto-generates product name, flavor, form.

**Input type**: Auto prompt

**Template**:
```
[BRAND NAME] is releasing a functional drink. Name it, decide what it does, and show the launch hero shot.
Bottle: sculptural, layered and engineered, mixing frosted glass with metal and grippy textured parts, floating in the centre.
Liquid: a natural colour that fits the drink's purpose, with a little realistic sediment.
Glass print: a few small matte white technical markings (batch, volume, short spec lines), kept sparse.
Background: one flat pale colour chosen to complement the liquid. Soft diffused light, clean highlights on metal, light glowing through the liquid.
Text: two short lines in small dark grey sans-serif bottom left giving the name and purpose; small dark grey logomark bottom right.
```

**Placeholders**: [BRAND NAME]
**Visual output**: Sculptural beverage bottle on complementary pastel background.

---

### UC 1.3: Capsule Collection (Knolling) [ORIGINAL]

**What it does**: Brand reimagined as a cohesive premium capsule collection. Multiple branded objects in knolling or isometric layout.

**Input type**: Auto prompt

**Template**:
```
[BRAND NAME] merchandise capsule: a set of [number] practical items that fit the brand's audience (for example accessories, gear, stationery), each in the brand's colours with a clear logo. Arrange them as a neat knolling flat lay or isometric group on a seamless white backdrop, soft even light with gentle shadows, wide framing with plenty of empty space around the group.
```

**Placeholders**: [BRAND NAME]
**Visual output**: Multiple branded items in organized flat-lay on white.

---

### UC 1.4: Creative Concepts (Everyday Objects) [ORIGINAL]

**What it does**: Takes mundane everyday objects and elevates them into luxury artifacts using brand DNA. AI selects from diverse object categories.

**Input type**: Smart prompt

**Template**:
```
[BRAND NAME]: choose one ordinary object from a category the viewer would not expect (desk, sport, kitchen, tools, grooming or travel) and remake it as a luxury piece.
Keep the object instantly recognisable. Build it from the brand's materials and colours, with the brand worked into the material itself (embossed or engraved, never a sticker).
Show it unboxed and standing alone; if it has several parts, lay them out neatly.
Photo: design-magazine product shot, soft high-key studio light, seamless light grey backdrop.
Text: a two-line caption bottom left and a small logomark bottom right, both in dark grey. Do not render font names or colour codes as visible text.
```

**Placeholders**: [BRAND NAME]
**Visual output**: Single elevated everyday object on clean background with UI overlays.

---

### UC 1.5: System Prompt Method (Viral Product Architect) [ORIGINAL]

**What it does**: Two-step pipeline. Step 1: paste system prompt into any LLM. Step 2: provide brand name, LLM generates the image prompt.

**Input type**: System prompt (paste into LLM first)

**Template (System Prompt)**:
```
You turn a brand name into one image prompt for a speculative product.
Input: a brand name only.
Steps:
1. List the brand's signature materials, colours and textures.
2. Pick an everyday or tech object the brand does not make.
3. Build that object from the brand's materials, so the pairing feels surprising but plausible.
4. If the result feels predictable, push it one step stranger.
Fixed look: premium product design, plain white or light grey studio, soft high-key light, 50 to 85mm lens, shallow focus on texture.
Output: one image prompt in English and nothing else, ordered as subject and materials, context, logo placement, light and setting, render notes.
```

**Placeholders**: [BRAND NAME] (provided by user in step 2)

---

### UC 1.6: Dieline-to-3D Visualization [ORIGINAL]

**What it does**: Upload a flat 2D dieline as reference image, prompt folds it into photorealistic 3D box render.

**Input type**: Image-to-image (requires uploaded dieline)

**Template**:
```
Fold the attached dieline into a finished box. Put every panel in its correct place, keep edges clean and keep all printed artwork and text exactly as supplied, without warping. Show the box standing at a three-quarter angle on a plain neutral studio surface with soft diffused light and light shadows, no props. Realistic matte board, true colour, sharp folds.
```

**Placeholders**: None (image input provides context)

---

### UC 1.7: Boxing Gloves Reinterpretation [ORIGINAL]

**What it does**: Any brand reimagined as premium leather boxing gloves with brand's signature patterns and colors.

**Input type**: Direct prompt

**Template**:
```
A pair of [BRAND NAME] leather boxing gloves, redesigned in the brand's colours and patterns. Large logo on the back of each glove, smaller logo on the cuffs, stitching in a contrasting brand colour. The gloves hang against a seamless white studio backdrop. Soft light with a slight glow around the edges, 50mm look, shallow focus that softens the cuffs, fine film grain. 3D product render.
```

**Placeholders**: [BRAND NAME]

---

## Category 2: Brand Identity Systems

### UC 2.1: Brand Kit Bento Grid [ORIGINAL]

**What it does**: Complete brand identity system in one bento-grid image. Hero image, social mockup, color palette with HEX codes, typography specimen, logo, brand DNA manifesto.

**Input type**: Auto prompt (AI makes autonomous creative decisions)

**Template**:
```
[BRAND NAME] ([INDUSTRY]) brand identity board as a six-panel bento grid with even gaps.
First decide the brand's character, a four-colour palette and one Google Font that suits the industry.
Panels:
1. Hero photo of the product or service in use, brand logo in white.
2. Social post mockup with a short headline set in the brand font.
3. Four vertical colour swatches, each with a HEX code beneath it.
4. The font's name set large in that font, with the small label "Primary Typeface". No alphabet sample.
5. The finished logo, flat vector, on a solid colour, no guide lines.
6. A short text card with three headings: Archetype, Voice, Visuals.
Finish: crisp vector panels next to polished photography, soft even light across the board.
```

**Placeholders**: [BRAND NAME], {INDUSTRY}

---

### UC 2.2: Swiss Design Logos [RECONSTRUCTED]

**What it does**: Reimagines any brand logo in clean geometric Swiss/International Typographic Style.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo reimagined in the Swiss International Typographic Style. The logo is reduced to pure geometric forms, clean lines, and mathematical proportions. Primary shapes only: circles, squares, triangles, and precise curves. Rendered in a strict two-color palette of the brand's primary color against an off-white or warm cream background. Below the geometric logo mark, the brand name is set in Helvetica Neue or Akzidenz-Grotesk, all caps, with generous letter-spacing. The overall composition follows a rigid grid system with ample negative space. Printed on heavyweight uncoated stock with a subtle paper texture visible. Flat lighting, no shadows, no gradients, no 3D effects. 1:1
```

**Placeholders**: [BRAND NAME]

---

### UC 2.3: Glass Logos [RECONSTRUCTED]

**What it does**: Brand logos rendered in transparent, glossy 3D glass material.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo rendered as a three-dimensional transparent glass sculpture. The glass material is pristine, with accurate caustics, internal refractions, and subtle chromatic dispersion at the edges. The glass is tinted in the brand's primary color with high transparency, allowing light to pass through and create colored shadow patterns on the surface below. The logo sits on a clean, matte white surface. Soft studio lighting from above and slightly behind creates elegant specular highlights along the glass contours. Shallow depth of field with sharp focus on the logo's front face, rear edges softly diffused. No other objects in frame. Premium product photography aesthetic. 1:1
```

**Placeholders**: [BRAND NAME]

---

### UC 2.4: Crowd Logos [ORIGINAL]

**What it does**: Aerial perspective of crowds/people forming brand logos. Drone-style overhead photography.

**Input type**: Direct prompt

**Template**:
```
Overhead night drone photo of a city square where thousands of people form the [BRAND NAME] logo ([describe logo shape]). Each person holds a light that suits the brand, so the whole shape glows against the dark ground. Keep the logo's distinctive features clearly lit. Straight-down view, strong contrast, cinematic light.
```

**Placeholders**: [BRAND NAME and logo shape description]
**Adaptation note**: Match the light source to the brand: phone torches for a tech brand, reflective running gear for a sportswear brand, car headlights for a car maker.

---

### UC 2.5: 3D Embossed Glossy Contour [ORIGINAL]

**What it does**: Monochromatic 3D embossed logo with blind emboss effect. Raised, smooth, liquid-like glass bezel.

**Input type**: Direct prompt

**Template**:
```
[BRAND] logo, centred, as a raised glossy outline on a flat surface in a single [COLOR] tone. Only the edge is raised, like a smooth glass or chrome rim, while the inside stays the same as the background. Matte surface with fine grain, soft light with bright highlights on the rounded edge, top-down view, wide empty margin around the logo.
```

**Placeholders**: [BRAND], [COLOR]

---

### UC 2.6: Dark Metallic Logos [RECONSTRUCTED]

**What it does**: 3D metallic logo renders with dramatic dark studio lighting. Heavy contrast, chrome/dark metal materials.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo rendered as a three-dimensional dark metallic sculpture. The material is brushed dark chrome with subtle anisotropic reflections catching controlled studio light. Deep shadows surround the logo, creating dramatic contrast. The lighting is a single, precise key light from upper right with a subtle rim light from behind, emphasizing the metallic edges while keeping the background in near-darkness. The surface shows micro-scratches and machining marks consistent with CNC-milled metal. Background: deep charcoal to black gradient. The logo floats slightly above the surface, casting a soft, diffused shadow. Shot with a 85mm lens, shallow depth of field. 1:1
```

**Placeholders**: [BRAND NAME]

---

### UC 2.7: Wax Seal Logos [RECONSTRUCTED]

**What it does**: Brand logos rendered as realistic wax seals with dripping wax. Rich texture and color.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo pressed into a thick, luxurious wax seal. The wax color matches the brand's primary color with rich saturation and depth. The seal shows precise embossed detail of the logo with crisp edges and readable text. Drips and overflow of warm, still-cooling wax extend naturally below the circular seal, with visible texture of cooling and solidification. The wax sits on heavyweight cream-colored laid paper with visible fiber texture. Soft, warm directional lighting from upper left creates deep shadows in the embossed details and highlights on the raised edges. Macro photography, 100mm lens, extremely shallow depth of field focused on the center of the seal. 1:1
```

**Placeholders**: [BRAND NAME]

---

### UC 2.8: Logo Retexturing Workflow [ORIGINAL]

**What it does**: Two-tool pipeline. Nano Banana generates retextured logo, MidJourney refines.

**Input type**: Workflow (Nano Banana + MidJourney pipeline)

**Workflow**:
1. In Nano Banana: Generate brand logo with desired texture applied (candy, metal, fabric, nature, etc.)
2. In MidJourney: Refine and enhance the output

**Template**:
```
The [BRAND NAME] logo made entirely of [MATERIAL, for example candy, moss and small flowers, crumpled foil, woven thread or circuit boards]. Fill the exact logo outline densely with the material so the shape stays readable, with real depth, shadow and fine detail. Solid black background, even overhead studio light. 1:1
```

**Placeholders**: [BRAND NAME], [TEXTURE MATERIAL]

---

### UC 2.9: Branded Grillz [RECONSTRUCTED]

**What it does**: Brand logos rendered as luxury dental grillz (gold/silver teeth jewelry).

**Input type**: Direct prompt

**Template**:
```
A pair of luxury dental grillz designed for [BRAND NAME]. The grillz are crafted from polished [gold/silver/platinum] with the brand's logo prominently featured across the front teeth. Intricate detailing includes micro-pave diamond accents, engraved brand patterns, and custom tooth-shaped metalwork. The grillz are displayed on a black velvet jewelry display form shaped like a dental arch. Dramatic studio lighting creates sharp specular highlights on the metal surfaces while deep shadows emphasize the three-dimensional detailing. Macro photography, extremely sharp focus on the metalwork and gemstone details. Premium jewelry editorial aesthetic. 1:1
```

**Placeholders**: [BRAND NAME], [gold/silver/platinum]

---

### UC 2.10: Sticker-Bombed 3D Logos [ORIGINAL]

**What it does**: 3D physical object shaped like brand logo, covered in chaotic collage of colorful vibrant stickers. Y2K aesthetic.

**Input type**: Direct prompt

**Template**:
```
A realistic 3D object in the shape of the [BRAND NAME] logo, covered edge to edge in overlapping stickers in a Y2K mix: cartoons, retro tech icons, kawaii motifs, skate and band styles. Some stickers peel and show wear, and the brand's main colour shows through the gaps. Clean white studio backdrop, soft light, a soft shadow under the object. 1:1
```

**Placeholders**: [BRAND NAME]

---

## Category 3: 3D Objects / Logo Treatments

### UC 3.1: Metallic Logo Sculpture [RECONSTRUCTED]

**What it does**: Brand logo as free-standing 3D metallic art sculpture in gallery/museum context.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo as a monumental, free-standing polished metal sculpture displayed in a minimalist white gallery space. The sculpture is fabricated from mirror-finish stainless steel, standing approximately 2 meters tall. The metal surface reflects the gallery environment with subtle distortions. Museum-quality track lighting from above creates defined highlights and shadow patterns on the floor beneath. The gallery floor is polished concrete. A single viewer stands at distance for scale reference. Shot with a wide-angle architectural lens, deep depth of field, the logo sculpture commanding the center of frame. 16:9
```

**Placeholders**: [BRAND NAME]

---

### UC 3.2: Neon Logo Sign [RECONSTRUCTED]

**What it does**: Brand logo as glowing neon sign installation.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo as a hand-bent neon sign glowing in the brand's primary color. The neon tubes follow the exact contours of the logo with visible glass tube connections and transformer wires. The sign is mounted on a dark exposed brick wall. The neon casts a soft, colored ambient glow on the surrounding wall and creates a subtle reflection on a wet concrete floor below. The atmosphere is moody and intimate. Some tubes glow brighter than others, creating natural luminance variation. Shot at night with the neon as the primary light source. 35mm lens, slight wide-angle distortion. 16:9
```

**Placeholders**: [BRAND NAME]

---

### UC 3.3: Inflatable Logo [RECONSTRUCTED]

**What it does**: Brand logo as oversized inflatable sculpture, parade float or art installation style.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo as an enormous inflatable sculpture, approximately 10 meters tall, displayed outdoors in an urban plaza. The inflatable material is glossy PVC vinyl in the brand's primary color with visible seam lines and air valve details. The surface catches daylight with broad, smooth highlights characteristic of inflated plastic. Slight wrinkles and tension points where the form curves add realism. People walk around the base, providing scale. Blue sky with scattered clouds. The inflatable sways very slightly as if in gentle wind. Wide-angle photography from a low vantage point looking up at the installation. 4:5
```

**Placeholders**: [BRAND NAME]

---

### UC 3.4: Ice/Frozen Logo [RECONSTRUCTED]

**What it does**: Brand logo carved or frozen in solid ice block.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo carved from a single block of crystal-clear ice, displayed on a reflective black surface. The ice has realistic internal fracture patterns, micro-bubbles, and varying transparency. The logo's edges are sharp and precisely cut where freshly carved, with subtle melting beginning at the base where water pools on the surface. Cool blue-white backlighting passes through the ice, creating a luminous glow. The surrounding environment is dark, making the ice sculpture the sole focal point. Condensation droplets form on the outer surface. Macro-level detail on the ice texture. 1:1
```

**Placeholders**: [BRAND NAME]

---

### UC 3.5: Moss/Nature Logo [RECONSTRUCTED]

**What it does**: Brand logo grown from living moss, plants, and natural materials.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo formed from living moss, small ferns, and delicate wildflowers growing on a weathered stone wall. The moss is dense, vibrant green, perfectly filling the logo's silhouette with natural texture variation. Tiny mushrooms and lichen grow at the edges. Small water droplets cling to the moss surface. The surrounding stone wall is aged gray with natural patina. Soft, overcast natural daylight creates even, shadowless illumination that makes the green tones rich and saturated. A few fallen leaves rest at the base of the wall. Shot with a 50mm lens at comfortable distance, moderate depth of field. 4:5
```

**Placeholders**: [BRAND NAME]

---

### UC 3.6: Liquid Metal Logo [RECONSTRUCTED]

**What it does**: Brand logo in mercury/liquid chrome, captured mid-pour or mid-formation.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] logo forming from liquid mercury or liquid chrome, captured at the exact moment the metallic fluid coalesces into the recognizable logo shape. Some portions are already solidified and sharp while other areas are still flowing, with tendrils of liquid metal reaching toward their final position. The liquid metal surface is mirror-reflective with visible environment reflections distorted by the fluid motion. Droplets and splashes surround the forming logo. Black background with dramatic single-source lighting from above creating intense specular highlights on the liquid surface. High-speed photography freeze-frame aesthetic. 1:1
```

**Placeholders**: [BRAND NAME]

---

## Category 4: Posters and Illustrations

### UC 4.1: Photo-Grid Tribute Poster [RECONSTRUCTED]

**What it does**: Celebrity/athlete tribute poster where a large silhouette portrait is composed of smaller photo tiles, creating a mosaic effect.

**Input type**: Smart prompt

**Template**:
```
A tribute poster for [PERSON/ATHLETE NAME]. A large silhouette portrait composed entirely of a grid of small, square photograph tiles. Each tile contains a different photograph related to the person's career: game moments, celebrations, candid shots, iconic poses. The tiles are arranged so their combined tones form the recognizable silhouette of the subject's face and shoulders in profile or 3/4 view. The overall color palette leans toward [TEAM/BRAND COLORS]. The background outside the silhouette is solid black or the team's secondary color. The name is set in large, bold sans-serif typography along the bottom edge. 9:16
```

**Placeholders**: [PERSON/ATHLETE NAME], [TEAM/BRAND COLORS]

---

### UC 4.2: Modern Sport Poster [RECONSTRUCTED]

**What it does**: Clean, modern sports poster with large name typography, portrait photo, brand/team logo.

**Input type**: Direct prompt

**Template**:
```
A modern, minimalist sport poster design for [ATHLETE NAME]. The layout is dominated by an oversized, cropped portrait photograph of the athlete in dramatic side lighting, occupying roughly 60% of the frame. The athlete's last name is set in massive, ultra-bold condensed sans-serif typography (think Druk Wide or Impact) running vertically along the right edge or horizontally across the top. A small, clean team or brand logo mark sits in one corner. The color palette is restricted to two colors: the team's primary color and either black or white. Clean geometric shapes or lines create subtle structure. No texture, no noise, pure graphic design. 9:16
```

**Placeholders**: [ATHLETE NAME]

---

### UC 4.3: Mixed Media Collage [RECONSTRUCTED]

**What it does**: Mixed media collage composition combining photography, illustration, torn paper, and typography.

**Input type**: Auto prompt

**Template**:
```
A mixed media collage composition for [BRAND NAME / SUBJECT]. The image combines multiple visual layers: torn magazine photographs, hand-drawn ink illustrations, paint splatters, vintage typography cutouts, and textured paper fragments. The composition is deliberately imperfect, with visible tape, staple marks, and adhesive residue where elements overlap. The overall color story uses the brand's palette but filtered through a raw, editorial aesthetic. Some photographic elements are in color while others are black and white. Handwritten annotations and doodles appear in margins. The collage sits on a cork board or studio wall background with pin holes visible. 4:5
```

**Placeholders**: [BRAND NAME / SUBJECT]

---

### UC 4.4: Fragmented Portrait Poster [ORIGINAL]

**What it does**: Minimalist cinematic poster with portrait reconstructed from large square-cut paper fragments in a grid. Sticky notes with quotes around perimeter.

**Input type**: Direct prompt

**Template**:
```
Minimal cinematic colour poster of [CHARACTER NAME], head and shoulders, rebuilt from about [4x5] large square paper pieces in a loose grid. Each piece holds part of the face; some corners curl up and cast small shadows. Four pieces carry short handwritten notes in black: [note 1], [note 2], [note 3], [note 4]. Around the grid, a few [sticky note colour] sticky notes are stuck at random spots on a [wall colour] concrete wall, each with handwritten [quote or line]. Small gaps between pieces show the wall. Real paper texture, studio light that catches the lifted edges.
```

**Placeholders**: [Character Name], [text1-4], [Sticky Note Color], [Color], [External Text Content]

---

### UC 4.5: Asymmetric Grid Campaign Poster [ORIGINAL]

**What it does**: Campaign visual identity grid with strict 2-column layout. Three block types: logo, slogan, campaign photography. Distressed screen-print and halftone effects.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] campaign grid, edge to edge, with no margins and no gaps between cells.
Layout, top to bottom: one wide cell; two squares; one wide cell; two squares; one wide cell.
Use one typeface throughout, and never repeat a photo.
Three kinds of cell:
- Logo cell: brand's main colour with only the logo, printed in rough screen-print texture.
- Slogan cell: a contrasting brand colour with only the slogan, in heavy worn ink.
- Photo cell: high-contrast black and white action photo with strong halftone dots and grain, tinted in brand colours like a duotone.
```

**Placeholders**: [BRAND NAME]

---

## Category 5: Icons

### UC 5.1: Notion-Styled Icons (Clean Line) [RECONSTRUCTED]

**What it does**: Minimalist Notion-styled line-art portraits. Clean black outlines on white background.

**Input type**: Smart prompt

**Template**:
```
A Notion-styled minimalist line illustration portrait of [PERSON NAME]. Clean, confident black outlines on a pure white background. The style is simplified but recognizable: key facial features (distinctive hair, glasses, facial hair, expression) are captured with minimal strokes. No shading, no gradients, no fill colors. The line weight is consistent throughout, approximately 2-3pt equivalent. The portrait shows head and upper shoulders only. The expression is neutral to slightly friendly. Below the portrait, the person's name in clean sans-serif type. The overall feel is professional, approachable, and immediately recognizable as a Notion/tech-aesthetic icon. 1:1
```

**Placeholders**: [PERSON NAME]

---

### UC 5.2: Notion-Styled Icons (Halftoned) [RECONSTRUCTED]

**What it does**: Same as 5.1 but with halftone dot texture overlay for comic-book shading effect.

**Input type**: Smart prompt

**Template**:
```
A Notion-styled portrait of [PERSON NAME] with halftone dot shading. Clean black outlines define the face and features on a white background. Shadows and tonal variation are rendered exclusively through halftone dots of varying density, no smooth gradients. Darker areas (under chin, side of nose, hair) use dense, tightly packed dots. Lighter areas use sparse, widely spaced dots. The halftone pattern is visible and deliberate, referencing 1960s pop art printing technique. Portrait shows head and upper shoulders. Below: name in clean sans-serif type. 1:1
```

**Placeholders**: [PERSON NAME]

---

### UC 5.3: Custom Branded Sticker Pack [RECONSTRUCTED]

**What it does**: Set of brand-themed stickers in various shapes and styles.

**Input type**: Direct prompt

**Template**:
```
A set of 9 custom sticker designs arranged in a 3x3 grid for [BRAND NAME]. Each sticker has a different shape (circle, rectangle with rounded corners, shield, star, banner, diamond, oval, hexagon, speech bubble). All stickers use the brand's color palette and incorporate the logo, taglines, or brand-associated imagery. The sticker style mixes: typographic stickers (bold text only), icon stickers (simple illustrations), and badge stickers (logo-centric with decorative borders). Each sticker has a white cut-line border and subtle drop shadow suggesting they could be peeled off. Background: light gray with subtle grid pattern. 1:1
```

**Placeholders**: [BRAND NAME]

---

### UC 5.4: Minimalist Character Icons (Duotone) [ORIGINAL]

**What it does**: Strict duotone flat vector icon of any character's face. Bold color background.

**Input type**: Smart prompt

**Template**:
```
Flat two-colour vector icon of [CHARACTER NAME]'s face. One bold background colour, one contrasting colour for the features. No gradients, shadows or outlines. Reduce hair, eyes, nose and mouth to simple shapes, keeping the one or two features people recognise them by. Centred on a square with generous padding, name in small clean sans-serif underneath. Must read clearly at 64px and at 512px. 1:1
```

**Placeholders**: [CHARACTER NAME]

---

## Category 6: Mockups

### UC 6.1: Duffle Mockup [RECONSTRUCTED]

**What it does**: Any brand reimagined as a premium duffle bag design.

**Input type**: Direct prompt

**Template**:
```
A premium leather and nylon duffle bag designed by [BRAND NAME]. The bag features the brand's signature color palette as the dominant colorway with contrasting accent trim. The brand's logo is prominently displayed on the side panel, embossed into leather or woven into a patch. Materials include full-grain leather handles and base, ripstop nylon body, and brushed metal hardware (zippers, clasps, D-rings) in gunmetal finish. The bag sits on a clean white surface in a studio environment. Soft, even lighting creates gentle highlights on the metal hardware and leather. The bag is partially unzipped to show the interior lining in a brand-accent color. 3/4 view. 16:9
```

**Placeholders**: [BRAND NAME]

---

### UC 6.2: Fast Food Leather Bag [RECONSTRUCTED]

**What it does**: Luxury leather lunch/takeaway bags branded with any brand. Absurd luxury meets casual utility.

**Input type**: Auto prompt

**Template**:
```
A luxury, structured leather lunch bag designed by [BRAND NAME]. The bag is crafted from supple, premium full-grain leather in the brand's signature color. It resembles an elevated version of a classic paper lunch bag but in permanent, luxurious materials. The brand's logo is hot-stamped or embossed into the leather on the front. Details include a magnetic snap closure, leather-wrapped carry handle, and stitching in a contrasting brand-accent color. The interior is lined with suede. The bag sits on a marble surface with soft directional lighting from upper left. The leather shows natural grain and a slight sheen. 4:5
```

**Placeholders**: [BRAND NAME]

---

### UC 6.3: Branded Crumpled Stickers [RECONSTRUCTED]

**What it does**: Realistic crumpled and peeling sticker textures with brand logos applied.

**Input type**: Direct prompt

**Template**:
```
A collection of branded stickers for [BRAND NAME] in various states of wear and application. Some are freshly applied and smooth, others are crumpled with visible wrinkles and air bubbles, and several are partially peeled with curling edges revealing the white backing paper. The stickers feature the brand's logo, wordmark, and tagline in various sizes and color variants. They are applied to a weathered urban surface (metal mailbox, street pole, or laptop lid). The stickers overlap each other and show realistic adhesive residue, scratches, and sun-fading on older ones. Natural daylight. Close-up photography with shallow depth of field. 1:1
```

**Placeholders**: [BRAND NAME]

---

## Category 7: Apparel and Fashion

### UC 7.1: Fashion Model Editorial [ORIGINAL]

**What it does**: Full outfit visualization on a model. Requires image input for face accuracy.

**Input type**: Image-to-image (requires uploaded face reference)

**Template**:
```
Model: use the attached face reference and keep the face exact.
Outfit: [garments, colours, fabrics, layers].
Shoes and accessories: [footwear, bag, hat, jewellery, socks].
Backdrop: studio wall in [colour, tone or texture].
Light: soft cinematic studio light.
Style: [editorial, streetwear, minimal, preppy, sporty and so on].
Pose: [standing, seated or leaning] on [bench, chair, wall, if any], with [hands, posture and visible accessories].
```

**Placeholders**: [clothing description], [footwear], [setting color/tone], [style], [pose/composition]

---

## Category 8: Custom Typography

### UC 8.1: American Retro-Lettering [RECONSTRUCTED]

**What it does**: Brand names rendered in American retro baseball/varsity lettering style. Swooping script, drop shadows.

**Input type**: Smart prompt

**Template**:
```
[BRAND NAME] rendered in classic American retro script lettering, reminiscent of 1950s baseball team logos and varsity sports typography. The letters are hand-drawn with confident, swooping curves, thick-to-thin stroke variation, and decorative swashes on capital letters and descenders. A subtle drop shadow in a darker tone adds depth. The color palette is a warm retro combination: cream, red, and navy blue, or the brand's own colors applied to this vintage framework. The lettering sits centered on a slightly off-white, textured canvas background with subtle aging and foxing marks. Below the script, a small banner or ribbon element contains a secondary tagline in block caps. 16:9
```

**Placeholders**: [BRAND NAME]

---

### UC 8.2: Frame by Frame Text Animation [RECONSTRUCTED]

**What it does**: Brand name shown as sequential animation frames, each frame showing the text in a different state of formation or movement.

**Input type**: Direct prompt

**Template**:
```
A horizontal strip showing 6 sequential animation frames of the text "[BRAND NAME]" in a bold sans-serif font. Frame 1: Letters are scattered randomly across the canvas in the brand's primary color. Frame 2: Letters begin drifting toward their correct positions. Frame 3: Letters are nearly assembled but slightly offset and overlapping. Frame 4: Letters lock into place with a subtle motion blur. Frame 5: The text is assembled, with a burst of small particles radiating outward from the letters. Frame 6: Clean, final state, letters perfectly spaced with a subtle glow. Each frame is separated by thin vertical lines. White background. The strip reads left to right like a film timeline. 16:9
```

**Placeholders**: [BRAND NAME]

---

### UC 8.3: Swiss Design Typographic Poster [RECONSTRUCTED]

**What it does**: Grid-based typographic poster in International Typographic Style. Minimal color, strong type hierarchy.

**Input type**: Direct prompt

**Template**:
```
A Swiss International Typographic Style poster for [BRAND NAME]. The design follows a strict grid system with asymmetric balance. The brand name is set in Helvetica Bold or Akzidenz-Grotesk Medium at a large scale, positioned in the upper third. Below, supporting text elements (tagline, date, location, or brand descriptors) are set in lighter weights with generous line spacing. The color palette is limited to two tones: black text on white, or the brand's primary color as a single accent element (a bold geometric shape, bar, or circle intersecting the grid). No images, no illustrations, purely typographic. Visible baseline grid and column structure inform the layout. The poster has a matte, uncoated paper texture. 9:16
```

**Placeholders**: [BRAND NAME]

---

## Category 9: Experimental

### UC 9.1: 3D Character Avatar Edition [ORIGINAL]

**What it does**: Converts uploaded photo into stylized 3D character. Pixar-like but more minimal, toy figure render.

**Input type**: JSON structured prompt / Image-to-image

**Template**:
```json
{
  "task": "photo_to_stylized_3d_character",
  "source_image": "USER_UPLOADED_IMAGE",
  "keep": ["identity", "pose", "framing"],
  "style": "simple toy-like 3D character, rounded forms, matte finish",
  "face": {"expression": "[calm, bored, cheerful]", "features": "simplified and rounded"},
  "clothing": "plain casual wear, no logos or patterns",
  "lighting": "soft studio light, low contrast",
  "background": "[single pastel colour], no gradient",
  "camera": "front view, medium close-up, no lens distortion",
  "finish": "clean edges, no noise, stylized rather than realistic"
}
```

**Placeholders**: USER_UPLOADED_IMAGE
**Note**: This JSON format is unusual for image gen. It's designed for structured API input and works well with Gemini's reasoning.

---

### UC 9.2: Luxury Ceramic Beverage Bottle [ORIGINAL]

**What it does**: Ultra-high-end editorial of a luxury ceramic beverage bottle. Matte white ceramic body, brand-colored cap, brand-colored studio background.

**Input type**: Direct prompt

**Template**:
```
[BRAND NAME] luxury drink bottle, full product shot from base to cap, centred on a seamless surface.
Bottle: matte white ceramic with a fine chalky texture; cap in the brand's main colour.
Background: seamless studio backdrop in the same brand colour, lit with large soft white lights that trace the ceramic edges.
Branding: [BRAND NAME] in [typeface style] centred on the body as a very shallow, crisp emboss in the brand colour, never a raised blob.
Small print in dark grey: two short lines near the top (edition and batch), flavour name under the main word, volume, and a dense ingredients line at the bottom.
Corners: brand name small at top right, original logo small at bottom right.
```

**Placeholders**: [BRAND NAME]
