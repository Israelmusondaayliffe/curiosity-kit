# Engine reference

Go to the named family, write its prompt, and keep settings outside the prompt unless that surface documents them as prompt text.

Start with a job record. Copy the user's wording into it.

- **Engine:** family, variant and version exactly as given
- **Surface:** app, editor, API or wrapper
- **Operation:** create, edit, convert, animate or extend
- **Output:** file count, plus panels per file if requested
- **Settings:** each requested value, marked confirmed or unconfirmed
- **References:** each file, the property it controls and what to ignore from it

Four files are not one image with four panels. If the surface has no confirmed count control, plan separate runs and state the total. Before repeating a run, check the queue, finished outputs and any charge already made.

**Evidence levels.** Each entry cites a primary source from the register dated 2026-12-28.

- **Documented:** the provider page covers the named concept.
- **Example/schema:** a sample or field shows one form and proves only that form.
- **Unknown:** there is no usable evidence for that operation.

A level covers only the stated scope and says nothing about account access. Drafting advice is craft judgment unless the evidence line says otherwise. Check live documentation and visible controls before prescribing a setting.

**Older or unfamiliar names.** Keep the user's version, style code or term, including `sd25-pe` and `Draft`. Look for documentation of that exact name. If none is found, write "named by user, current status unknown". Never upgrade it or borrow settings from a newer version. Use a supplied template as written and mark undefined terms.

**Unsupported features.** Keep the chosen engine and work through these steps:

1. Name the missing control and the surface where it is missing.
2. Express the intent in prose, split the operation, or finish that part locally with typesetting or compositing.
3. State what is lost.
4. Offer another engine only as a choice for the user.

For example, if a surface has no confirmed font control, generate the artwork with a clear text area and typeset the licensed font afterward. Report that the engine did not set the type.

All prompts below are synthetic examples. Replace their subjects and facts with the user's own.

## Images

### GPT Image

**Evidence:** Documented for prompting generation and edits in the image prompting guide, and for mask edits in the image generation guide, 2026-12-28. Complexity controls differ by surface. Chat app controls are unknown here. Sources: https://developers.openai.com/api/docs/guides/image-prompting, https://developers.openai.com/api/docs/guides/image-generation/index.html

**Author:** Choose the prompt shape that fits the job: plain prose, labelled sections or the user's own data template. Name the target artifact, subject, purpose, composition and placement, material and light, and how subjects interact and where they look. Quote literal text and give its placement and rank. For an edit, write a change order that states the change, the protected context and the exclusions separately. Number each reference and say what it controls. Where the surface offers a mask, it answers where, so the words describe the finished appearance.

**Break down:** Edit in deliberate steps, one physical region per pass, and recheck each pass against the master at matched scale. Measure geometry and edit boundaries yourself, because no prompt or mask promises identical pixels outside the change. If the surroundings must be exact, composite only the accepted region over the original.

**Watch for:** Shifted edges, redrawn lettering and small changes far from the mask.

Too loose: "Fix the window and keep everything."

Synthetic prompt:

```text
Edit the masked window area of the supplied photograph. Replace the closed blind with a half-raised linen blind. Late sun enters from the left and lands as one warm bar on the existing sill. Keep the mug, its chipped rim and its shadow as photographed. Match the lens softness at the window frame.
```

### Gemini image

**Evidence:** Documented for image prompting and editing in the Gemini API, 2026-12-28. Confirm the model and surface. Gemini app controls are unknown here. Source: https://ai.google.dev/gemini-api/docs/image-generation

**Author:** Use connected sentences that explain relationships. Give every reference one job and one exclusion. This suits requests where the reasoning matters, such as whose light falls on whose object.

**Break down:** Where the surface keeps a conversation, make one change per turn and restate the features that must hold. After a bad turn, return to the last accepted file instead of correcting the damaged one.

**Watch for:** Gradual drift over several turns, and scenery leaking from a lighting reference.

Too loose: "Combine these two images beautifully."

Synthetic prompt:

```text
Image 1 is the ceramic lamp and controls its shape, glaze and visible crack. Image 2 controls only the direction and colour of the light. Place the lamp from Image 1 on a bare plaster shelf, lit as in Image 2. Take no furniture, wall colour or objects from Image 2.
```

### Imagen

**Evidence:** Documented for prompt composition on Vertex AI, 2026-12-28. Check the lifecycle of the named version and surface. Editing controls are unknown here. Source: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide

**Author:** Write a self-contained caption covering subject, setting, viewpoint, light and medium. Unlike a Gemini editing turn, it should not depend on an earlier exchange.

**Break down:** For a series, write one full caption per file. Repeat shared descriptions word for word and vary only the planned field.

**Watch for:** Phrases such as "same as before", and Gemini settings applied because both families come from Google.

Too dependent: "Same as the last one but at dusk."

Synthetic prompt:

```text
A studio photograph of a folded indigo raincoat on a wet slate step at dusk. Low three-quarter view, soft overcast light, one amber doorway reflection in the slate, shallow focus on the brass fastener.
```

### Seedream

**Evidence:** Documented as an aim for edit continuity in Seedream 5.5, 2026-12-28. It is not a guarantee. Other versions and wrapper settings are unknown here. Source: https://seed.bytedance.com/en/seedream5_5

**Author:** Pair one transformation with a short list of countable or locatable features to hold. "Second shutter from the left" is easier to check than "same kiosk".

**Break down:** Approve a master frame, then make every variation from that master. Chaining variations passes each error to the next.

**Watch for:** A series that matches at thumbnail size while patterns, fastenings or object counts change. Do not cite 5.5 evidence for an older Seedream request.

Too loose: "Make a winter version, keep it consistent."

Synthetic prompt:

```text
Edit the supplied master frame. Change summer to first frost with pale grass, thin mist and bare upper branches. Hold the red kiosk, its four shutters, the open second shutter from the left, the camera height and the position of the bicycle.
```

### Recraft

**Evidence:** Documented for converting an image to SVG with the vectorizer, 2026-12-28. Generation models and their controls are unknown here. Source: https://www.recraft.ai/ai-image-vectorizer

**Author:** Describe construction before mood. Specify closed shapes, flat colours, gaps, line weight and the smallest intended use.

**Break down:** Decide whether the job is raster creation, vector creation or conversion. For conversion, simplify the source first. Open the resulting SVG and inspect its paths, stray points, embedded bitmaps and lettering.

**Watch for:** An SVG that looks clean but contains hundreds of traced fragments. The file extension does not prove useful geometry.

Works against the format: "A detailed realistic heron logo, vector."

Synthetic prompt:

```text
A flat emblem of a heron standing in reeds. Use three solid colours: deep green, chalk and rust. Build the bird from five large closed shapes with clear gaps between them. Keep every reed the same thickness. Plain background, no gradients, texture or lettering.
```

### Ideogram

**Evidence:** Documented for plain text and structured authoring as alternatives, 2026-12-28. Take exact field names from the live page for the chosen version. Source: https://docs.ideogram.ai/prompting/prompting

**Author:** Begin with the copy. Quote each line exactly, then give its rank and position. Add the artwork after the reading order is clear. Choose plain or structured authoring, not a mixture.

**Break down:** Separate exact copy, page layout and illustration. If prompt expansion is active, compare the expanded text with the approved copy. Turn expansion off only through a confirmed control.

**Watch for:** Invented slogans, altered punctuation and duplicate small text. Check every character, and typeset final copy locally when it must be exact.

Too open: "Poster for a music night with cool text."

Synthetic prompt:

```text
A letterpress poster on warm grey stock. The largest line reads "NIGHT FERRY" across the upper third. One smaller line directly beneath reads "Songs for the last crossing". These are the only words. Below them is a single ferry made from two ink blocks, its lamp left as unprinted paper.
```

### Adobe Firefly

**Evidence:** Documented for using selections in Photoshop generative editing, 2026-12-28. Confirm the installed app version and the model it shows. Firefly web and API controls are unknown here. Source: https://helpx.adobe.com/photoshop/desktop/make-selections/refine-modify-selections/use-selections-for-generative-editing.html

**Author:** Let the selection carry most of the instruction. Include the object, its contact shadow and a little surrounding texture. Then name only what should fill that area. This is shorter than a GPT Image change order because the selection is made by hand in the editor.

**Break down:** Treat object, shadow and reflection as separate selections when they fall on different surfaces. Work on a copy or separate layer so the source stays recoverable.

**Watch for:** Orphaned shadows from a tight selection, or a miniature scene inside it from an overlong prompt.

Too much scene: "A charming cafe with a wooden table and no cup."

Synthetic prompt:

```text
bare oak tabletop, grain running left to right, soft window light
```

### FLUX

**Evidence:** Documented for FLUX.2 image editing with multiple input references, 2026-12-28. Verify the exact variant and its reference support. Earlier FLUX versions are unknown here. Source: https://docs.bfl.ai/flux_2/flux2_image_editing

**Author:** Describe transfers as physical work. Name the base image, the source material, how it follows the form and what remains. Direction of grain, folds and contact gives more control than a style label.

**Break down:** Settle placement and geometry first, material second and grade last. Remove references that repeat the same information.

**Watch for:** Colour or shape bleeding between inputs. In a wrapper, confirm upload order before using image numbers.

Too loose: "Image 1 in the style of image 2."

Synthetic prompt:

```text
Use image 1 as the base photograph. Reupholster only its armchair in the moss corduroy from image 2. Run the ribs front to back across the seat and bend them over the rounded front edge. Keep the chair's silhouette, worn feet and floor shadow from image 1. Ignore the colour cast in image 2.
```

### Midjourney images

**Evidence:** Documented for creation prompting, the Edit Model, Editor actions, style references, Omni-Reference and parameter syntax, 2026-12-28. HD and batch controls are unknown here. Sources: https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics, https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version, https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model, https://docs.midjourney.com/hc/en-us/articles/32764383466893-Editor, https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference, https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List, https://docs.midjourney.com/hc/en-us/articles/36285124473997-Omni-Reference

**Author:** For creation, use compact visual phrases led by subject, medium and light. Add length only when it carries detail. For an edit, say what changes. Treat the selected image as the edit input and any other reference as inspiration. A style reference carries look, not subject. Correction language belongs in the job record, not in a creation prompt.

**Break down:** Explore, let the user select, then edit the selected image. Count submitted prompts, returned images, selections and finished files separately. Keep the resolved style code a random job returned, with its source job and version, because its look may change elsewhere. Check parameter syntax against the list for the selected surface, then confirm the loaded prompt and command. Before an edit, confirm the features, references and compositing the surface accepts, and where the result will be visible. For batches, use [engine translation](../playbooks/engine-translation.md).

**Compatibility, when a version or interface is named:** V9 accepts longer wording than V8.2, but a V9 source is currently edited by the V8.2 Edit Model, so write the edit for that model. Earlier V8.x may condense a long submission. V8.x and V9 surfaces allow references with the Edit Model. Tile works in creation, not with Edit. Omni-Reference serves explicit subjects in earlier V7 work and does not stand in for modern Edit or older character modes. Editor creation actions include Select, Reframe and Change style where available. Retexture and Smart Select belong only to a compatible legacy interface.

**Watch for:** Instructions rendered as imagery, parameters copied from another version, and menu labels taken from a legacy Editor.

Wrong operation for creation: "Please make the coat blue but change nothing else."

Synthetic prompt:

```text
lighthouse keeper in an oilskin coat, seen from behind on an iron stair, gouache on rough paper, sea-green shadow, one lamp-yellow edge, quiet after a storm
```

## Motion

Inspect the source frame before writing. Describe only movement that can begin from its visible pose, then name the end state. Keep duration, ratio, resolution and audio switches in the job record until the surface confirms them. For multi-shot planning, use [motion shots](../playbooks/motion-shots.md).

**Sora video:** Inactive by project policy. Supply no Sora video prompt or setting. Say so plainly and offer an engine-neutral shot description. The typeface named Sora is unrelated and remains usable under its own rights.

### Midjourney Video

**Evidence:** Documented for starting from a selected or uploaded still, 2026-12-28. Confirm duration, extension and end-frame controls on the live page. Source: https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video

**Author:** Let the still hold the style. Write a brief movement phrase with one action, one secondary response and a camera state.

**Break down:** Repair the still before animating it. Treat an extension as a new operation whose starting pose must be inspected.

**Watch for:** Repeated style description that encourages the picture to redesign itself.

Describes only the still: "Gouache lighthouse keeper on an iron stair, sea-green shadow."

Synthetic prompt:

```text
the keeper climbs two steps and stops, coat hem swinging once, lamp glow steady, camera holds still
```

### Seedance

**Evidence:** Documented for Seedance 2.0 references carrying motion, camera and audio roles, 2026-12-28. Do not assume that later versions match. Source: https://seed.bytedance.com/en/blog/seedance-2-0-official-launch

**Author:** Assign roles before writing action. A clip may control the camera path without controlling its performer or location. Replace the plain names below with the reference labels shown on the actual surface.

**Break down:** Resolve role conflicts first, then place actions against beats or requested times. Confirm rights to every clip and recording.

**Watch for:** A motion reference importing its cast, room or edit rhythm. For a named later version, keep the name and mark inherited features unknown.

Too loose: "Use all references for a cinematic dance."

Synthetic prompt:

```text
The still controls the dancer, costume and empty pool. The video controls only the camera path, a slow arc from left to right. The audio controls only the beat. She waits through the first two beats, drops her shoulder on the third and turns away from camera on the fourth. Do not bring the people or room from the video into this shot.
```

### Kling

**Evidence:** Documented only as a public app listing of media inputs, 2026-12-28. Exact documentation for some operations was inaccessible, so version-specific controls and syntax are unknown. Source: https://app.klingai.com/llms.txt

**Author:** Use a portable prompt built as cause and effect: force, contact, response and rest. List requested settings beside it as "confirm on screen".

**Break down:** Give each major contact event its own shot. Plan end frames, multi-shot work or element references only after seeing the control.

**Watch for:** Wrapper fields presented as Kling features, and energetic adjectives replacing physical action.

Too vague: "Epic spill, dynamic motion."

Synthetic prompt:

```text
One continuous shot from a fixed side view. A hand sets a full kettle on a folding table and withdraws. The near leg buckles, the tabletop tilts and the kettle slides until its base catches the raised edge. Water slops once over the lip. The table and kettle come to rest.
```

### Veo

**Evidence:** Documented for prompting and controls that differ by version on Google Cloud, 2026-12-28. Other Google surfaces are unknown here. Source: https://docs.cloud.google.com/gemini/platform/models/video/best-practice

**Author:** Write a small scene with separate sentences for picture, action, camera and sound. Include generated sound only when the named version supports it. Otherwise move the sound line to an edit note.

**Break down:** Limit a dialogue shot to one speaker, one line and one reaction. Keep the spoken line in the requested language.

**Watch for:** Controls borrowed from another Veo version, crowded dialogue and unwanted music.

Too loose: "A baker talks, with atmospheric sound."

Synthetic prompt:

```text
Medium shot in a narrow bakery before dawn. A baker slides one tray into the oven, listens, then looks toward the shuttered window. The camera eases forward and stops before she speaks. Sound: an oven fan, a tray scraping on brick, then two soft knocks outside. She says in Portuguese, "Ainda não abrimos." No music.
```

### Runway

**Evidence:** Documented for Gen-4 motion prompting, 2026-12-28. Confirm the selected model, duration and source still requirements. Other Runway models are unknown here. Source: https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide

**Author:** Use full, positive sentences that separate subject motion, camera motion and scene response. This gives each layer a clear repair point, unlike the single movement phrase used above for Midjourney Video.

**Break down:** Establish the subject action first. Add camera movement in a later run only if needed, and count that run's cost.

**Watch for:** A list of prohibitions with no visible action, or a camera path that reveals space absent from the still.

Only prohibitions: "No shaking, do not move the background, she does not smile."

Synthetic prompt:

```text
The cyclist lifts the front wheel onto the kerb and rolls forward. The handheld camera follows at shoulder height. Loose leaves lift behind the rear tyre and settle on the road.
```
