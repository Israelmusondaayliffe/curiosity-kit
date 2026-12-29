# Model field notes A-M

These earlier observations are version-specific. Confirm the current host and provider before using a setting or sending an asset.

## amazon-canvas

### Amazon Nova Canvas

Evidence checked 9 October 2026. Guide-backed generation and mask editing. Canvas is separate from Titan and Nova 2 Omni; exact API model ID and account availability must still be resolved.

### Generation
Use a caption-like description of the image. Describe visible objects, arrangement, light and material. Put unwanted objects in the dedicated negativeText field when the selected Canvas API supports it; do not turn the positive prompt into a list of “no” commands. A fixed seed can support controlled comparisons, not a universal determinism guarantee.

Authored generation prompt: “A matte ivory desk lamp on a walnut table beside a closed sage-green notebook, eye-level product photograph, soft light from the left, beige wall.” If explicitly required, negativeText may list “letters, logos”; these exclusions are a separate control, not an automatically added stylistic preference.

### Mask semantics change by operation
- Inpainting: maskPrompt identifies the area to change. Removal omits the positive text. For addition/replacement, describe the whole desired image; mask geometry affects the replacement silhouette.
- Outpainting: maskPrompt identifies the object/area to preserve. Describe the whole desired extended scene, including that unchanged object. Never invert the mask based on habits from another provider.

Authored outpainting intent: extend the selected lamp photograph into a wide composition, retaining the lamp and table while revealing more beige wall to the right. The preservation mask and output canvas are separate inputs; prose alone does not establish a native boundary.

### Sources
[Generation](https://docs.aws.amazon.com/nova/latest/userguide/prompting-image-generation.html), [masks](https://docs.aws.amazon.com/nova/latest/userguide/prompting-image-masks.html), [inpainting](https://docs.aws.amazon.com/nova/latest/userguide/prompting-image-inpainting.html), [outpainting](https://docs.aws.amazon.com/nova/latest/userguide/prompting-image-outpainting.html): substantive guides reviewed in full on 2026-10-09; publication dates not exposed. No generation test.

## amazon-omni

### Amazon Nova 2 Omni

Evidence checked 9 October 2026. Catalog/schema-backed discovery, not a specialized image prompting adapter. This is a distinct multimodal conversational image-output surface; do not substitute Nova Canvas or inherit its negativeText/mask controls.

### Useful authoring without invented controls
Maintain the conversation's visual task and references: say whether to create a new image or modify a supplied one, then give the visible change and preservation priorities. Keep the user's exact text and refer to the actual attached image. Before execution, resolve the model and request/response content types from its own schema.

Authored generic instruction: “Using the attached kitchen image, make the cabinet doors sage green. Preserve the room layout, worktop, appliances and daylight.” The wording is an ordinary edit brief. This survey does not establish that every Omni endpoint supports that edit, or a native mask, seed, batch count or reference limit.

### Evidence and gap
[Nova documentation](https://docs.aws.amazon.com/nova/) and [Nova 2 request/response schema](https://docs.aws.amazon.com/nova/latest/nova2-userguide/request-response-schema.html): catalog and schema reviewed 2026-10-09; dates not established. The generic Nova 2 guide lacks detailed image-specific craft. Confirm operation support before treating the example as executable.

## amazon-reel

### Amazon Nova Reel

Evidence checked 9 October 2026. Official prompting guide reviewed; exact model/version/endpoint selection remains required. Guide-backed prompt construction does not certify account access or an executed storyboard.

### Scene and camera construction
Use positive scene, action and camera descriptions. Put an important camera movement early or late rather than burying it in unrelated detail. Give the shot one observable action with a feasible ending. For storyboard mode, author one prompt per six-second interval and re-establish subject/location at each interval. A long single-prompt generation is a different mode; a numbered storyboard in prose does not automatically select it.

Authored six-second interval: “Slow dolly toward a weathered wooden cabin beside a still lake at dawn. Mist drifts across the water as a warm light turns on in the cabin window.”
Next interval, if requested: “From the same lakeside position, the camera holds on the lit cabin. A person opens the door and steps onto the porch.” Pass each through the actual storyboard input for the selected version. Do not promise exact camera paths, native audio or identity continuity without supported controls and output review.

### Source
[Official video prompting guide](https://docs.aws.amazon.com/nova/latest/userguide/prompting-video-generation.html): full body reviewed 2026-10-09; publication date not established. Native schemas, per-version durations and editing capabilities were not exhaustively audited.

## amazon-titan

### Amazon Titan Image Generator

Evidence checked 9 October 2026. G1 and v2 are retained separately. HTML model guidance reviewed; dedicated prompt-engineering PDF unavailable. Current lifecycle and every mask-schema detail remain unverified.

### Prompt construction and operation choice
Use a caption-like scene description and the selected endpoint's separate exclusions. For an edit, specify the desired full composition and target change; bind mask/conditioning inputs according to that version. v2-specific conditioning, palette and background-removal capabilities must not be applied to G1 by family name.

Authored caption: “A yellow ceramic vase with three white tulips on a round oak table, centered composition, pale blue wall, soft diffused daylight and natural petal texture.” A v2 palette request can be represented as creative intent, but the actual palette control must come from the v2 API schema. A generic caption does not imply a new native grammar.

### Evidence and unresolved conflict
[Model guide](https://docs.aws.amazon.com/bedrock/latest/userguide/titan-image-models.html): subsequently opened and complete body reviewed. [Service card](https://docs.aws.amazon.com/ai/responsible-ai/titan-image-generator/overview.html): indexed primary body reviewed, not independently opened in this audit. Their mask-format descriptions conflict; use the exact API before submission. [Linked prompting PDF](https://d2eo22ngex1n9g.cloudfront.net/Documentation/User%2BGuides/Titan/Amazon%2BTitan%2BImage%2BGenerator%2BPrompt%2BEngineering%2BGuidelines.pdf) returned 404. Dates not established. No lifecycle or execution assurance follows from a surviving documentation page.

## bria-image

### Bria FIBO and FIBO Lite

Evidence checked 9 October 2026. Guide-backed structured-brief workflow. Input-to-structured-prompt bridge and image renderer are separate stages; a blueprint is not the same thing as its transport request.

### Construct and refine the shot specification
Start with an explicit creative brief: subject, camera/framing, action, environment, light, material, text and composition. Inspect the generated structured prompt before rendering when fidelity matters. Refine the relevant structured property instead of adding contradictory free text. Preserve the accepted blueprint plus seed when comparing renderer iterations; bridge rewriting can introduce variation before the renderer sees that seed.

Authored creative brief: “Tabletop photograph of a folded cream scarf beside a dark-green ceramic cup. Three-quarter overhead view; the scarf forms a diagonal from lower left to upper right. Broad soft window light, visible woven fibers, no requested lettering.” This is the bridge input, not a guessed FIBO schema. A later request to change the cup color should modify that accepted property while retaining camera and layout.

### Processing-surface distinction
The standard bridge uses Gemini 2.5 Flash; Lite uses FIBO-VLM. A FIBO renderer/model name does not prove the whole workflow is local. Verify the actual processing route and permission before transmitting assets or installing a local component. No deterministic result or privacy guarantee was tested.

### Sources
[Generation overview](https://docs.bria.ai/image-generation-overview), [generation architecture](https://docs.bria.ai/image-generation), [best practices](https://docs.bria.ai/image-generation-best-practices): actual catalog, architecture and creative-brief guidance reviewed 2026-10-09; publication dates not established.

## bria-video

### Bria video editing

Evidence checked 9 October 2026. Editing-service overview reviewed; exact per-endpoint creative and parameter guidance remains incomplete. This is a video-editing family, not evidence of general text-to-video synthesis.

### Route the requested change
Separate object/background removal or replacement, segmentation masks, green-screen output and upscaling. A mask identifies the edited region; an appearance prompt describes a replacement. Neither substitutes for the other. Streaming and finite-file transports have different contracts and must not share guessed payloads.

Authored editing intent: “Replace the wall behind the speaker with a plain warm-grey studio background. Preserve the speaker, clothing, gestures, timing and foreground desk.” This is an operation brief only. Resolve the actual background-replacement endpoint, mask/reference requirements and audio handling before composing executable fields. Upscaling and segmentation do not need an invented generative scene prompt.

### Source and limits
[Official editing overview](https://docs.bria.ai/video-editing-overview): full overview read on 2026-10-09; publication date not established. Detailed prompt schemas, all source limits and preservation quality were not qualified or executed.

## cogvideo

### CogVideo / CogVideoX — documented version and operation guidance

Checked 9 October 2026. Read only this selected family. No generation or native qualification is established by these documents. Exact versions and surfaces stay separate.


### Current verified open family
The official repository still identifies **CogVideoX1.5-5B** and **CogVideoX1.5-5B-I2V** as latest. Current official namespace is **zai-org**; older examples retain **THUDM** aliases. Preserve the prior 2B, 5B, I2V, continuation, and original CogVideo identities where already supported. Version 1.5 lists 5/10-second output at 16 fps, English prompting, and 224-token prompt limits. Its higher-resolution requirements should not be confused with the older 480p models. [Repository](https://github.com/zai-org/CogVideo) (C1), [1.5 model card](https://huggingface.co/zai-org/CogVideoX1.5-5B) (C2)

### Official prompting coverage and gaps
The repository's official prompt-conversion implementation is readable. It expands short requests into a coherent descriptive video caption. Its I2V prompt explicitly starts motion from the source frame, uses English complete sentences, and avoids camera transitions, scene switching, and perspective shifts. This is official implementation guidance, not a newly dated prose guide for a new generation. [Prompt conversion source](https://github.com/zai-org/CogVideo/blob/main/inference/convert_demo.py) (C3)

The broader Feishu user guide is officially linked but retrieval failed. [Linked guide](https://zhipu-ai.feishu.cn/wiki/DHCjw1TrJiTyeukfc9RceoSRnCh) (C4)

### License
The repository code's Apache badge is not the weight license for every checkpoint. The CogVideoX model license calls for commercial registration and additional licensing beyond its usage threshold; 2B is separately documented as Apache-2.0. [Model license](https://github.com/zai-org/CogVideo/blob/main/MODEL_LICENSE) (C5)


### Caption expansion grounded in the starting frame

Authored CogVideoX1.5 I2V caption: “The woman in the source frame gently raises the umbrella and takes two slow steps forward. Rain continues to fall onto the pavement. Her coat and the surrounding street remain consistent as the motion unfolds from the starting image.” This follows the owner's conversion implementation: coherent English complete sentences and continuous motion without scene switching, new camera perspective or transitions.

For T2V, include the missing visible subject, setting and action in one coherent caption within the selected token budget. Preserve a requested older 2B/5B/I2V or continuation route rather than treating 1.5 examples as its contract. The linked general guide remains unreadable; runtime continuation controls and weight licensing need exact-checkpoint verification.

## firefly-image

### Adobe Firefly Image

Evidence checked 9 October 2026. Guide-backed image craft; product controls are not partner-model or native API contracts. Firefly Image 5, Image 4 and Image 4 Ultra remain distinct selections. No generation or account availability was tested.

### Construct the prompt
Describe the visible subject and action first, then composition, lighting and material/style. Put the intended use into concrete visual requirements: a packaging hero may need a clear label and empty copy area, not the vague word “commercial.” For a supplied style reference, state which treatment to borrow; for composition reference, state the framing or spatial arrangement. Neither automatically authorizes borrowing a person's identity.

For an edit, name the local change and the important retained content. Avoid writing a new scene description that contradicts the selected source. Keep product UI choices, reference strength and model selection outside the prose unless the exact selected surface requires otherwise.

### Authored example, not an output test
Image 5 creation: “An amber glass soap bottle stands on pale limestone, photographed straight-on at label height. The bottle occupies the left third; the right half is a clean warm-grey wall for headline placement. Broad window light from the left, soft contact shadow, legible front label reading ‘FIELD’.”

Edit: “Replace the limestone base with dark walnut. Keep the bottle, label lettering, camera position and wall unchanged.” Use the actual previous result as edit source.

### Evidence and limits
[Official image guide](https://community.adobe.com/p/firefly-image-guide): complete guide text reviewed in the 2026-10-09 source audit; publication date not exposed. It supports visual-detail prompting, natural-language edits, and separate style/composition reference roles. Exact API parameters and version-specific reference capacities were not qualified. Partner models offered by Firefly keep their own contracts.

## firefly-video

### Adobe Firefly Video — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Firefly Video, Firefly Video2 Preview

Surface: Adobe Firefly app; third-party model selector separate

### Status
Native model/app documented; Video2 Preview editing listed

### Source preservation
Current expansion

### Modes
T2V; I2V; composition reference; camera-motion reference; editing in selected model

### Prompt
Describe shot, subject, action, location and aesthetic. Be concrete, iterate simply and avoid overloading subjects. Select intended model explicitly; app default may be Veo3.1 on first use.

### Controls
- Prompt: 1800-word cap in prompting guide
- Camera: Motion-reference upload disables manual shot-size/angle/motion choices
- Fps: App default 24; not universal upstream model limit
- Seed: Exact version-specific field not fully verified
- Duration: Version-specific cap not verified
- Api usage notes: 540/720/1080 resolutions in 16:9,9:16,1:1; notes do not name Video2.

### Cautions
Partner model availability does not establish native Firefly capability. Dedicated native API and Video2 limits require further primary schema review. Separate sound-effect/music tools do not prove native audio.

### Primary evidence
- [Adobe video prompting](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/writing-effective-text-prompts-for-video-generation.html). primary page body opened Publication/update: 2026-06-09. Access: 2026-10-09.
- [Adobe Generate Video](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/generate-videos-using-text-prompts.html). primary workflow body opened Publication/update: not established. Access: 2026-10-09.
- [Adobe edit videos](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/edit-generated-video-using-text-prompts.html). primary workflow body opened Publication/update: 2026-08-20. Access: 2026-10-09.
- [Adobe Firefly API technical usage notes](https://developer.adobe.com/firefly-services/docs/firefly-api/getting-started/usage-notes/). Primary body opened; video technical notes inspected Publication/update: not established. Access: 2026-10-09.


### Native Firefly video versus hosted partner models

Authored native Firefly video prompt: “Wide shot of a red kite above a grassy hill. The kite dips gently in the breeze while the camera pans right to follow it. Clear afternoon light.” Describe subject, motion, framing and camera explicitly. For I2V, let the actual image establish appearance and focus on movement.

Choose native Firefly or the exact named partner before setting controls. Shared web UI widgets, a first-use default and Firefly Video2 Preview marketing do not establish identical upstream schemas. Sound generation, partner audio and image-to-video boundaries remain operation-specific. Current Video2 native API craft/schema qualification is incomplete.

## flux-image

### FLUX — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### FLUX 3 Image, flux-3-image

Surface: BFL API / Playground

### Status
new_current_discovery

### Prompting
Text brief or edit instruction; assign reference roles by position. Optional caption with <id> mentions plus JSON box rows appended inside prompt, not separate box API field.

### Controls
15 fixed ratios or auto; resolution 768sq/1k/1.5k/2k/4k; version currently latest only. No n/seed/output_format established in schema.

### Primary evidence
- [FLUX 3 Image overview](https://docs.bfl.ai/flux_3/flux3_image_overview). Full substantive body lines 82–199 of 224. Publication/update: not established. Access: 2026-10-09.
- [FLUX 3 technical prompting](https://docs.bfl.ai/guides/prompting_unified_technical). Full substantive body lines 21–135 of 156. Publication/update: not established. Access: 2026-10-09.
- [FLUX 3 multi-reference prompting](https://docs.bfl.ai/guides/prompting_editing_multi_reference). Full substantive body lines 21–204 of 226. Publication/update: not established. Access: 2026-10-09.
- [FLUX 3 bounding boxes](https://docs.bfl.ai/flux_3/flux3_image_bounding_boxes). Rendered lines 96–372 of 415, layout/edit rows, coordinate order, anchoring and limitations; code read as examples only. Publication/update: not established. Access: 2026-10-09.
- [FLUX 3 Image API](https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3). Request/response body lines 417–580 of 601; selected examples/navigation 29–148. Publication/update: not established. Access: 2026-10-09.

### FLUX.2 max, flux-2-max, FLUX.2 pro, flux-2-pro, flux-2-pro-preview, FLUX.2 flex, flux-2-flex, FLUX.2 dev

Surface: BFL API, Playground and owner open weights differ

### Status
new_current_discovery

### Prompting
Narrative subject/action/style/context; salient constraints early, quoted text, hex codes attached to objects. JSON structure is prompt content, not native top-level schema.

### Controls
Up to 4 MP; multiples of 16; minimum 64². Max has grounding; flex steps/guidance; pro-preview mutable versus fixed pro. Prompt upsampling support differs by variant.

### Guide gap
Shared guide qualified; every variant-specific API output field was not exhaustively reviewed. Do not import FLUX 3 box schema.

### Primary evidence
- [FLUX.2 prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2). Substantive guide lines 43–603 of 670; prose, color, structured prompting and references. Publication/update: not established. Access: 2026-10-09.
- [BFL available models catalog](https://help.bfl.ai/articles/7655484417-what-flux-models-are-available). Full substantive body lines 8–101 of 118. Publication/update: relative: 1 month ago. Access: 2026-10-09.
- [FLUX.2 overview](https://docs.bfl.ai/flux_2/flux2_overview). Full substantive body lines 21–265 of 290. Publication/update: not established. Access: 2026-10-09.

### FLUX.2 klein4B, flux-2-klein-4b, FLUX.2 klein9B, flux-2-klein-9b, flux-2-klein-9b-preview, FLUX.2 klein Base4B, FLUX.2 klein Base9B

Surface: API versus open-weight base variants

### Status
new_current_discovery

### Prompting
Detailed narrative prompts; no automatic prompt upsampling. Include scene/light/context explicitly.

### Controls
64²–4 MP; multiples of 16. Preview 9B may change; non-preview snapshot fixed. Base variants are undistilled/open-weight-only, not public API. Licensing differs between 4B/9B; no deployment authorized.

### Guide gap
Official usage guide exists for klein; base-specific craft differences beyond detailed narrative not established.

### Primary evidence
- [FLUX.2 klein guide](https://help.bfl.ai/articles/7592221790-how-do-i-generate-quickly-with-flux-2-klein). Full substantive body lines 7–135 of 152. Publication/update: relative: 3 months ago. Access: 2026-10-09.
- [FLUX.2 overview](https://docs.bfl.ai/flux_2/flux2_overview). Full substantive body lines 21–265 of 290. Publication/update: not established. Access: 2026-10-09.

### FLUX.1 Kontext pro, FLUX.1 Kontext max, FLUX.1 Kontext dev

Surface: BFL legacy API / owner open weights

### Status
current_catalog_legacy

### Prompting
Simple precise edit instructions; quoted old/new text for replacement; bright annotation boxes can locate edits. Explicitly preserve identity through sequential changes.

### Guide gap
Pro editing guide read; max/dev-specific full parameter guides not independently read. Catalog identifies dev as editing-only.

### Primary evidence
- [BFL available models catalog](https://help.bfl.ai/articles/7655484417-what-flux-models-are-available). Full substantive body lines 8–101 of 118. Publication/update: relative: 1 month ago. Access: 2026-10-09.
- [FLUX.1 Kontext editing](https://docs.bfl.ai/kontext/kontext_image_editing). Rendered lines 81–178 and 291–293 of 335; editing guidance, text replacement, annotations and single-source endpoint. SDK examples not executed. Publication/update: not established. Access: 2026-10-09.


### Native FLUX 3 boxes versus FLUX.2 prose

Authored FLUX 3 layout prompt: `A yellow mug <mug_1> on a navy background <background_1>. [{"id":"background_1","bbox":[0,0,1000,1000],"desc":"Flat navy backdrop"},{"id":"mug_1","bbox":[300,200,800,700],"desc":"A yellow ceramic mug"}]`

The caption plus array is one prompt string. Boxes use top/left/bottom/right, 0–1000. Editing rows instead use id/from/src_bbox/tgt_bbox/desc: matching source/target boxes anchor; a changed target moves; null source creates; null target removes. `ref_image_0` binds the first actual image. Boxes guide placement, not clipping masks or guaranteed unchanged pixels. [Official box guide](https://docs.bfl.ai/flux_3/flux3_image_bounding_boxes), sections 96–139, 196–323 and 340–372 checked directly again 2026-10-09.

For FLUX.2 max/pro/flex/dev/klein, use narrative or descriptive structured prose without importing FLUX 3 rows: “A yellow ceramic mug occupies the lower-left half of a navy tabletop; high side light reveals its glaze.” Klein needs explicit scene/light/context because it lacks automatic upsampling. Kontext editing instead favors a focused delta such as “Replace ‘COFFEE’ with ‘TEA’; retain the lettering style and cup.” The actual selected variant controls remain separate.

### Supplemental catalog discovery only

These retained names are not fully qualified native adapters. Do not inherit the newer branch's controls or silently upgrade a selected alias. Evidence observed 2026-10-09.

- `FLUX1.1 pro`, `FLUX1.1 pro Ultra`, `FLUX.1 Fill pro`. [Catalog](https://help.bfl.ai/articles/7655484417-what-flux-models-are-available). Dedicated guide missing or not read. Official catalog/index names retained; dedicated generation/fill/expand guide not read, so no inherited FLUX3 or FLUX2 controls. Status: catalog_only_not_execution_qualified.
- `FLUX.1 dev`, `FLUX.1 Expand pro`. [Catalog](https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3). Dedicated guide missing or not read. Official catalog/index names retained; dedicated generation/fill/expand guide not read, so no inherited FLUX3 or FLUX2 controls. Status: catalog_only_not_execution_qualified.
- `FLUX Outpainting`, `FLUX Erase`, `FLUX Deblur`, `FLUX Virtual Try-On`, `FLUX Virtual Try-On v2`. [Catalog](https://docs.bfl.ai/llms.txt). Dedicated guide missing or not read. Official index discovery only; tool-specific API/guide body not read. Status: catalog_only_not_execution_qualified.

FLUX 3 prompting guidance uses positive descriptions and does not provide a generic negative-prompt convention. Do not append another family's negative_prompt field. Exclude an unwanted visual element through a precise desired-state edit when appropriate, while preserving the user's actual intent.

## flux-video

### FLUX 3 Video

Evidence checked 9 October 2026. Official mode and prompting guides reviewed. Keep FLUX 3 Video separate from FLUX 3 Image. Availability, dimensions and quality remain endpoint/account-dependent, not measured here.

### Select the operation before writing
- Text-to-video: establish the shot's visible world, then action, camera, progression and intended sound.
- Image-to-video: the image establishes appearance; describe its motion and camera progression without contradicting it.
- Keyframes: bind the actual ordered/time-indexed image inputs. Describe a continuous transition between them; prose labels do not supply hard frame inputs.
- Continuation: supply the actual start_video input, then describe the new segment and boundary motion. Do not re-create the whole source as a fresh shot.
- Video edit: use the separate editing tool endpoint, not generation mode. Its schema rejects generation-mode fields. Name the target change; preserve timing and performance unless a supported requested edit changes them.

### Authored examples, not output tests
I2V: “The paper sailboat drifts slowly toward camera; small ripples spread from its bow. The camera gently retreats at the same pace, keeping the boat centered.”
Continuation: “Continue the boat's forward drift from the source ending. It passes beneath the low branch and emerges into the sunlight; maintain the same water-level camera and movement direction.”
Edit: “Replace the ceramic mug on the table with a clear glass, maintaining the actor's grip and contact with the tabletop.” Contact surfaces help constrain a relocation/replacement. For dialogue changes, preserve exact approved words and fit them to the existing speaking window; flag impossible timing rather than silently rewriting.

### Controls and limits
Draft-to-enhance lineage is a distinct workflow. High-resolution classes use upsampling, and delivered dimensions can differ from conventional broadcast sizes. Older overview omissions do not override newer mode documentation. Omni Reference is marked coming soon, not an active route. Native audio and keyframe availability must be selected through actual supported inputs. For sequential edits, use the selected previous result as the next source and inspect accumulated drift.

### Sources
[Overview](https://docs.bfl.ai/flux_3/flux3_overview), [earlier help overview](https://help.bfl.ai/articles/7342522296-what-is-flux-3): official overview bodies reviewed. [Video modes](https://docs.bfl.ai/flux_3/flux3_video): mode/control/use-case sections reviewed. [Video prompting](https://docs.bfl.ai/guides/prompting_video_overview), [editing guide](https://docs.bfl.ai/guides/prompting_video_editing): full substantive text reviewed. [Edit endpoint](https://docs.bfl.ai/flux_tools/flux_video_edit): operation restrictions reviewed. Publication dates not established; accessed 2026-10-09. Voice/text fidelity statements are vendor claims requiring review.

## gemini-omni

### Gemini Omni — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### 1.1 Flash, Flash Preview

Surface: Gemini API

### Status
Stable 1.1 and preview separately documented

### Source preservation
Current expansion; not automatic Veo substitute

### Model ids
gemini-omni-1.1-flash; gemini-omni-flash-preview

### Modes
T2V; I2V; reference-to-video; video editing; extension; first+last interpolation

### Prompt
State single continuous shot if cuts are unwanted. Use targeted edit plus preserved properties. Reference tags are zero-indexed IMAGE_REF_N/VIDEO_REF_N; boundary tags FIRST_FRAME/LAST_FRAME differ. Audio may be generated unless suppressed.

### Controls
- Duration: 3–10s
- Input video: Up to 10s for edit/extend
- Extension: +10s, total up to 40s, last 10s context; timing relative to new segment
- Resolution: 360p/720p/1080p/4K listed; native/upscale distinction must be checked
- Task: video_config.task can disambiguate but imposes constraints
- Seed: Not verified

### Cautions
Do not silently use Google’s successor recommendation when user named Veo. Exact asset count and all resolution/mode combinations need schema recheck before execution.

### Primary evidence
- [Gemini Omni API guide](https://ai.google.dev/gemini-api/docs/omni). primary guide body opened; modes and controls inspected Publication/update: not established. Access: 2026-10-09.
- [Gemini Omni Flash model](https://ai.google.dev/gemini-api/docs/models/gemini-omni-flash). primary page body opened Publication/update: not established. Access: 2026-10-09.
- [DeepMind Omni prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/). primary page body opened Publication/update: not established. Access: 2026-10-09.


### Multimodal authoring without Veo substitution

Authored audiovisual brief: “A ceramic artist lifts a blue bowl from the wheel and sets it on a wooden shelf. The camera follows her hands. Soft studio ambience and a single ceramic tap when the bowl meets the shelf.” Bind image/video/audio inputs through the actual Omni content roles when present.

Preserve the chosen Omni model and surface. A Google migration recommendation does not authorize substituting Omni for a user's Veo 3 or 3.1 request. Conversational multimodal creation and editing require the corresponding route; verify its limits rather than borrowing Veo reference quotas, duration combinations or negative-field advice.

## google-image

### Google Gemini — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Nano Banana 2, gemini-3.1-flash-image, Nano Banana 2 Lite, gemini-3.1-flash-lite-image, Nano Banana Pro, gemini-3-pro-image

Surface: Gemini API, with current main guide using Interactions API

### Status
original_targets_confirmed

### Prompting
Describe a coherent scene with purpose and camera language. Assign each reference a role; use small iterative edits and positive alternatives to vague negations. No universal 120-word cap or required ratio tail.

### Multioutput
Guide explicitly warns requested output counts may not be followed. Count returned images, not prose intentions.

### Guide gap
No arbitrary cross-surface parameter translation; resolve conflicting quotas before execution.

### Primary evidence
- [Gemini image generation](https://ai.google.dev/gemini-api/docs/image-generation). Selected model selection 121–129; editing 458–460; reference table 784–803; grounding 1248–1252; video 1385–1389; identity 5112–5114; best practices 5155–5179; limitations/output 5288 onward; page date. Examples not all read. Publication/update: 2026-10-09. Access: 2026-10-09.
- [gemini-3.1-flash-image model card](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-image). Rendered model card lines 88–123; full model specification section. Publication/update: 2026-10-09. Access: 2026-10-09.
- [gemini-3.1-flash-lite-image model card](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-image). Rendered model card lines 88–123; full model specification section. Publication/update: 2026-09-03. Access: 2026-10-09.
- [gemini-3-pro-image model card](https://ai.google.dev/gemini-api/docs/models/gemini-3-pro-image). Rendered model card lines 88–112; full model specification section. Publication/update: 2026-09-03. Access: 2026-10-09.

### Nano Banana 2.1, gemini-nano-banana-2.1

Surface: Gemini API / AI Studio

### Status
new_current_discovery

### Prompting
Use the current shared image guide; detailed scene and reference-role instructions, conversational edits.

### Controls
1K default,2K,4K; thinking minimal/medium(default)/high; web+image search. Stable model, October2026 update.

### Primary evidence
- [gemini-nano-banana-2.1 model card](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1). Rendered model card lines 88–119; full model specification section. Publication/update: 2026-10-06. Access: 2026-10-09.
- [Gemini image generation](https://ai.google.dev/gemini-api/docs/image-generation). Selected model selection 121–129; editing 458–460; reference table 784–803; grounding 1248–1252; video 1385–1389; identity 5112–5114; best practices 5155–5179; limitations/output 5288 onward; page date. Examples not all read. Publication/update: 2026-10-09. Access: 2026-10-09.


### Retained studio craft

Use the same detailed creative briefs and JSON/system formats when useful. Identify each reference's contribution and distinguish scene changes from identity. Keep coherent material, contact and light response. Do not impose a 120-word cap, ten outputs, mandatory pose change or aspect-ratio tail. State the intended ratio where relevant and verify the rendered result. Structured prompt fields do not automatically become Gemini API parameters. Exact output counts and flawless lettering are not guarantees.

### Reference construction and version-faithful example

For selected Nano Banana Pro, bind Image 1 to subject identity and Image 2 to the room: “Place the ceramic rabbit from Image 1 on the window ledge in Image 2. Preserve its ear shape, green glaze and small crack on the left side. Match the room's daylight and perspective.” This authored example follows the shared reference-role guide, not a guarantee that every supplied detail survives. A later edit should name one change and reuse the actual returned image.

Nano Banana 2 and 2 Lite keep their own model identities and capability tables. Do not choose Lite for a reference-heavy task merely because it accepts an image. The guide's Pro reference count conflicts between sections, and Lite's listed ratio count conflicts with its enumerated ratios; resolve selected-route limits before execution.

For camera studies, distinguish “same moment, camera moves to the right” from “a later moment, subject turns right.” Retain source NL, descriptive JSON and system-style recipes. The optional Nano Banana → Midjourney logo-retexture pipeline remains a deliberate two-stage choice; export an actual accepted image between stages and preserve both model selections.

## grok-image

### xAI Grok Imagine image

Evidence checked 9 October 2026. Generation/edit schema and examples were reviewed; no separate comprehensive creative handbook verified. Keep grok-imagine-image-2.0, image-quality, image-pro and image 1.0 identities distinct.

### Generation and iterative editing
Write the desired scene, layout and exact copy in natural language. On an edit, identify the supplied image and a specific change with a short preservation list. Reuse the selected actual result for the next edit rather than describing an imagined intermediate. xAI's edit JSON transport is not OpenAI SDK multipart merely because a client library is compatible.

Authored 2.0 edit example: “Replace the blue paper background with pale peach. Preserve the silver watch, dial markings, hand positions, camera angle and contact shadow.” This is an illustrative editing instruction, not a fidelity guarantee. Native output controls belong to the exact endpoint schema.

### Lifecycle must not change the requested model silently
As of the 9 October 2026 check, the quality alias was scheduled to retire on 2 November 2026 and redirect to image-2.0 low, and image-pro follows that redirect. That date has passed and the outcome is unverified here; confirm the current alias before relying on it. Image 1.0 was unaffected by that notice. Record requested alias and resolved target separately if execution occurs after the transition; seek a choice when the change alters the requested target.

### Sources
[Overview](https://docs.x.ai/developers/model-capabilities/imagine), [generation](https://docs.x.ai/developers/model-capabilities/images/generation), [editing](https://docs.x.ai/developers/model-capabilities/images/editing): overview/edit bodies and generation configuration reviewed; editing page updated 13 August 2026. [Retirement notice](https://docs.x.ai/developers/migration/imagine-image-quality-nov-2): notice body reviewed. No account access, generation or output quality was tested.

## grok-video

### Grok Imagine Video — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### 1.5, 1.5 Lite, classic

Surface: xAI native API

### Status
Current catalog with strict mode/version splits

### Source preservation
Current expansion

### Model ids
grok-imagine-video-1.5; grok-imagine-video-1.5-lite; grok-imagine-video

### Modes
All:T2V/I2V; 1.5:references,keyframes; classic:edit/extend

### Prompt
Describe shot/camera/lighting and desired sound. Target one edit and preserved properties. Pin first/last separately; intermediate timestamps must be meaningful within duration.

### Controls
- Duration: 1–15s generation
- Resolution: 1.5 native 1080; Lite 1080 upscaled from 720; classic ≤720; 1.5 reference 720
- References: 1.5 up to 14 images, 3 preset voice references
- Keyframes: 1.5 first/last plus 4 interior anchors on a 1/3s grid
- Audio: Native default;generate_audio=false for silence
- Aspect: Nine listed ratios; I2V follows image
- Editing: Classic source ≤8.7s; extension adds 2–10s
- Seed: Not verified
- Negative: Not verified

### Cautions
Lite has no references/keyframe/edit/extend. Custom voice input is restricted; never infer ordinary preset access grants it.

### Primary evidence
- [xAI video overview](https://docs.x.ai/developers/model-capabilities/video/overview). primary catalog body opened Publication/update: 2026-10-08. Access: 2026-10-09.
- [xAI generation guide](https://docs.x.ai/developers/model-capabilities/video/generation). primary guide body opened Publication/update: not established. Access: 2026-10-09.
- [xAI reference-to-video](https://docs.x.ai/developers/model-capabilities/video/reference-to-video). primary guide body opened Publication/update: not established. Access: 2026-10-09.
- [xAI video editing](https://docs.x.ai/developers/model-capabilities/video/editing). primary guide body opened Publication/update: not established. Access: 2026-10-09.


### Keep the mode matrix in the prompt handoff

Authored 1.5 reference-generation intent: “Use the cyclist reference for the rider's outfit and bicycle. Follow the rider down the quiet street as the camera tracks beside her; maintain the reference colors.” Actual reference/keyframe inputs provide conditioning; prose alone does not create them.

For a classic-model edit, name the source video and local transformation: “Replace the overcast sky with warm sunset light while retaining the cyclist's motion and shot timing.” A 1.5 editing request must surface the classic-only edit/extend restriction and ask for an explicit version choice, not silently route to classic. Lite keeps its own capabilities and limits. Do not merge app and API controls by family name.

## happyhorse

### HappyHorse (Alibaba hosted) — documented version and operation guidance

Checked 9 October 2026. Read only this selected family. No generation or native qualification is established by these documents. Exact versions and surfaces stay separate.


### Current verified versions and access
Alibaba's catalog lists **happyhorse-1.1-t2v**, **happyhorse-1.1-i2v**, **happyhorse-1.1-r2v** with native audio, 480p/720p/1080p and 3–15-second output. **happyhorse-1.0-video-edit** remains the named editing model; older 1.0 generation entries are also still listed. [Catalog](https://www.alibabacloud.com/help/en/model-studio/video-generate-edit-model/) (W1)

The T2V API accepts any language with a 5,000-non-Chinese-character or 2,500-Chinese-character ceiling and truncates excess. Model, endpoint, and key must be in the same region. Generation is asynchronous; task IDs expire after 24 hours. The English duration line still explicitly names 1.0 while the example uses 1.1, so the catalog and matching regional API must be checked together. [T2V reference](https://www.alibabacloud.com/help/en/model-studio/happyhorse-text-to-video-api-reference) (P1)

### Official prompt guidance available
The R2V reference documents **[Image 1]**, **[Image 2]** bindings matching media order, with explicit descriptions of the referenced object. It permits 1–9 reference images and specifies size/quality constraints. This is verified endpoint-specific guidance, not an inferred universal prompt style. [R2V reference](https://www.alibabacloud.com/help/en/model-studio/happyhorse-reference-to-video-api-reference) (P2)

The I2V API makes the text prompt optional and derives framing from the first frame. The editing API accepts source video plus optional reference images for directed changes, with original-audio preservation available. [I2V](https://help.aliyun.com/en/model-studio/happyhorse-image-to-video-api-reference) (P3), [Editing](https://help.aliyun.com/zh/model-studio/happyhorse-video-edit-api-reference) (P4)

### Remaining guide/authenticity gap
A standalone official HappyHorse 1.1 creative prompting guide was not successfully retrieved. An Alibaba marketing search result mentions a “Happy Horse Prompt Guide,” but the page redirects to a console and does not expose its target in this tool. Mark this unresolved rather than claiming none exists. Many similarly named third-party sites appeared; their alleged prompt-length rules and open-source claims were excluded. No official downloadable HappyHorse weights were verified. Alibaba's official social account links **happyhorse.com**, whose public page lists generation and editing, but provides little crawlable documentation. [Verified product site](https://www.happyhorse.com/) (P5)


### Verified reference syntax, bounded creative guidance

Authored HappyHorse 1.1 R2V: “The red toy car in [Image 1] rolls slowly across the wooden table shown in [Image 2]. Preserve the car's rounded shape and white roof; use the second image only for the setting.” These bindings are literal documented media-order labels, not arbitrary asset IDs. Check that actual uploads match them.

For I2V, the source sets framing and the prompt may be omitted; add text when a particular movement is required. For editing, use the named happyhorse-1.0-video-edit route and explicitly decide audio preservation rather than assuming the 1.1 generation model edits. Standalone creative-guide retrieval remains unresolved; do not import third-party prompt-length lore or claims of downloadable weights.

## hidream

### HiDream-O1-Image

Evidence checked 9 October 2026. Owner README and research description, with usage examples; no independently reviewed dedicated creative handbook or native run. Full, Dev 8B and Dev-2604 remain separate variants.

### Task-aware prompting
Choose creation, one-reference editing or multiple-reference work before setting up the runtime. Multiple references can supply subject, layout or skeleton roles; explicitly label what is borrowed from each. Use edit instructions for local change instead of recreating the full source. The optional prompt agent/refiner is a separate local/API component, not mandatory user syntax or permission to send assets externally.

Authored multi-reference brief: “Use the person from the subject reference and the seated arrangement from the layout reference. Keep the person's clothing and face; borrow only the layout's camera angle and placement.” This specifies intent. Actual reference inputs and settings must come from the chosen variant's usage example; do not reuse one guidance scale across Full and Dev variants.

### Sources and boundaries
[Official repository](https://github.com/HiDream-ai/HiDream-O1-Image): model, release/update, prompt-agent and usage sections read; public Full/Dev distributions verified. [Research paper](https://arxiv.org/abs/2605.11061): description and prompt-agent section inspected. May/June release history is dated evidence, not comparative-quality proof. No installation, model download or execution was performed.

## hunyuan-image

### Hunyuan Image — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### HunyuanImage-3.0, HunyuanImage-3.0-Instruct, HunyuanImage-3.0-Instruct-Distil

Surface: Tencent official open-weight repository

### Status
new_current_discovery

### Prompting
Base is text-to-image; Instruct/Distil add text+image editing and prompt self-rewrite. README bot_task separates direct image, auto, recaption and think_recaption; do not make enhancer instructions mandatory user syntax.

### Controls
image_size auto/widthxheight/ratio; seed; system-prompt selection. Recommended example steps50 or Distil8. No native negative/count/output-format contract established; PNG shown as example.

### Guide gap
Official README usage and prompting controls qualified; no standalone comprehensive creative prompting guide found. Hosted Tencent API not audited.

### Primary evidence
- [HunyuanImage 3.0 owner repository](https://github.com/Tencent-Hunyuan/HunyuanImage-3.0). README model release/usage, lines 330–410, 418–502, 536–580 of 663; not every visual example or source file. Publication/update: not established. Access: 2026-10-09.


### Base generation versus instruction editing

Authored base T2I brief: “A small red lacquered box centered on pale stone, lid open to reveal a cream silk interior, soft top light, three-quarter product view.” For Instruct editing with a supplied result: “Close the lid; preserve the box's size, red finish, position and lighting.” These follow the repository's documented operation split, not an independently verified special prose formula.

Choose bot_task deliberately: direct image generation, automatic handling, recaptioning and think_recaption are different processing choices. Do not silently rewrite a user's literal copy or expand a concise edit into unrelated scene changes. Distil's example step count belongs to Distil; base settings and hosted Tencent controls are not interchangeable.

## hunyuan-video

### HunyuanVideo — documented version and operation guidance

Checked 9 October 2026. Read only this selected family. No generation or native qualification is established by these documents. Exact versions and surfaces stay separate.


### Current verified core
**HunyuanVideo-1.5**, official weights **tencent/HunyuanVideo-1.5**. Its repository lists 480p and 720p T2V/I2V, CFG-distilled and sparse variants, a 480p I2V step-distilled model, and separate super-resolution stages to 720p/1080p. The reference implementation requires NVIDIA CUDA and lists 14 GB minimum GPU memory with offloading. Its examples are visual-generation workflows; do not promise synchronized native audio from the core model. [Repository](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) (H1)

### Official prompting coverage
A dedicated versioned English handbook is available and was read. T2V guidance combines an identifiable subject, motion, and setting, then adds framing, camera movement, lighting, style, and atmosphere. I2V focuses on subject motion, environmental motion, and optional camera direction. It also documents stylistic, lighting, and camera vocabulary with examples. The material is more specific than a generic cinematic prompt checklist. [HunyuanVideo 1.5 Prompt Handbook](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/assets/HunyuanVideo_1_5_Prompt_Handbook_EN.md) (H2)

### Access and lifecycle
The official community license excludes the EU, UK, and South Korea from its defined territory, and has additional large-service commercial conditions. Preserve this as an eligibility gate rather than describing unrestricted open source. [License](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/LICENSE) (H3)

Retain the older HunyuanVideo and HunyuanVideo-I2V identities where already present. Separate family adjuncts include **HunyuanVideo-Avatar** for audio-driven human animation and **HunyuanVideo-Foley / Foley-XL** for generated sound accompanying video. The latter repository dates XL's release to 2025-09-29. These are separate capabilities, not evidence that 1.5 itself produces audio. [Avatar](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar) (H4), [Foley](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) (H5)

**HunyuanCustom** is another distinct released route for identity-preserving image/text, audio-driven, and video-driven customization. Its repository documents subject replacement and multiple conditioning paths; do not collapse these into basic first-frame I2V. [Official repository](https://github.com/Tencent-Hunyuan/HunyuanCustom) (H6)


### Guide-backed T2V/I2V example

Authored HunyuanVideo-1.5 T2V: “A red paper lantern hangs above a narrow stone lane at dusk. The lantern swings slowly in the breeze as warm light reveals its paper ribs. Medium close shot, gentle forward camera movement, cool blue shadows.” For I2V, reduce repeated appearance description: “The lantern swings slowly and settles; a light breeze moves the leaves in the background. Gentle forward camera movement.”

The handbook supports these distinct visual/motion constructions. Avatar, Foley/Foley-XL and HunyuanCustom require their own audio, video or identity conditioning; they are not flags that turn core 1.5 into a universal audiovisual model. Keep license eligibility separate from the quality of an authored prompt.

## ideogram

### Ideogram — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Ideogram 4, Ideogram 4.0

Surface: Owner JSON prompting / v2 generate / v2 remix

### Status
original_target_confirmed

### Prompting
Native structured JSON differs from arbitrary JSON prose. Guide schema separates high-level intent, style and compositional background/elements. Bboxes use [ymin,xmin,ymax,xmax], 0–1000. Exact text, hierarchy and uppercase hex colors belong in intended elements.

### Controls
v2 generate prompt 1–10000 chars, n 1–8, seed 0–2147483647, rendering_speed turbo/default/quality. Magic Prompt auto/on rewrites; off keeps wording while structuring; valid JSON bypasses except on.

### Primary evidence
- [Ideogram 4 JSON prompting introduction](https://ideogram.ai/blog/ideogram-4-json-prompting/). Substantive schema, ordering and controls sections approximately lines 142–312 of 366; introduction read. Publication/update: 2026-06-18. Access: 2026-10-09.
- [Ideogram owner prompting guide](https://github.com/ideogram-oss/ideogram4/blob/main/docs/prompting.md). Rendered lines 192–310 of 438; schema and prompt-processing distinction. Remaining detailed fields not fully reviewed. Publication/update: not established. Access: 2026-10-09.
- [Ideogram 4 generate v2](https://developer.ideogram.ai/api-reference/images/generate/ideogram-4). Rendered body lines 11–159 of 342; request and response fields. Publication/update: not established. Access: 2026-10-09.
- [Ideogram 4 remix v2](https://developer.ideogram.ai/api-reference/images/remix/ideogram-4). Rendered body lines 11–142 of 334; request and response fields. Publication/update: not established. Access: 2026-10-09.
- [The Ideogram 4.0 prompt guide](https://ideogram.ai/blog/claude-mcp/). Rendered lines68–191 of323; verbose/JSON modes, key ordering, palettes, reference-style extraction. Installation directions read as source content only; no installation performed. Publication/update: 2026-06-12. Access: 2026-10-09.

### Ideogram 4.5

Surface: v2 generate and separate precise-edit endpoint

### Status
new_current_discovery

### Prompting
Accepts natural language or Ideogram4 structured JSON. Generate route may rewrite according to Magic Prompt; precise-edit converts NL but uses valid JSON directly.

### Controls
n 1–8; quality very_low/low/medium/high with operation-dependent defaults. Black mask edits, white preserves. Precise-edit returns source dimensions subject to size downscaling; unmeaningfully changed pixels are copied according to API claim.

### Guide gap
Current endpoint explicitly reuses 4.0 JSON schema; standalone 4.5 craft guide not found.

### Primary evidence
- [Ideogram 4.5 generate v2](https://developer.ideogram.ai/api-reference/images/generate/ideogram-4-5). Rendered body lines 11–155 of 338; request/response and source-image rules. Publication/update: not established. Access: 2026-10-09.
- [Ideogram 4.5 precise edit v2](https://developer.ideogram.ai/api-reference/images/precise-edit/ideogram-4-5). Official canonical page and endpoint verified; substantive body 76–145 of 328. Publication/update: not established. Access: 2026-10-09.
- [Ideogram 4 JSON prompting introduction](https://ideogram.ai/blog/ideogram-4-json-prompting/). Substantive schema, ordering and controls sections approximately lines 142–312 of 366; introduction read. Publication/update: 2026-06-18. Access: 2026-10-09.


### Retained studio craft

For typography and layout, state exact quoted copy, reading order, hierarchy, composition, medium and background. Check whether Magic Prompt or another rewrite feature is active when exact prompt fidelity matters; preserve the user's choice and do not silently change settings. Inspect rendered lettering and file type rather than assuming the brand promise establishes accuracy.

### Native caption example and runtime boundary

Authored Ideogram 4 caption example, not model-tested:

```json
{"high_level_description":"A cream exhibition poster with a blue circle below its title.","compositional_deconstruction":{"background":"Solid cream paper","elements":[{"type":"text","bbox":[100,100,250,900],"text":"OPEN STUDIO","desc":"Large black sans-serif title"},{"type":"obj","bbox":[400,300,800,700],"desc":"Flat cobalt-blue circle"}]}}
```

The owner runtime expects serialized caption JSON; hosted generation endpoints can convert natural language. Keep those surfaces distinct. Preserve ordered keys: background before elements; object rows type/bbox/desc; text rows type/bbox/text/desc. Boxes are optional y/x/y/x values on 0–1000. A style_description, if used, requires its documented photographic or art branch and key order; do not mix both. Uppercase full hex colors are supported palette values. [Owner schema](https://github.com/ideogram-oss/ideogram4/blob/main/docs/prompting.md), sections 192–341 checked directly again 2026-10-09; later examples were not needed for this construction.

Ideogram 4.5 precise-edit is a separate operation with its own mask and source rules. Do not turn its pixel-preservation claims into a guarantee for ordinary generate/remix.

### Supplemental catalog discovery only

These retained names are not fully qualified native adapters. Do not inherit the newer branch's controls or silently upgrade a selected alias. Evidence observed 2026-10-09.

- `Ideogram3.0`, `Ideogram2a`, `Ideogram2.0`. [Catalog](https://developer.ideogram.ai/api-reference/images/generate/ideogram-4). Dedicated guide missing or not read. Official navigation/catalog presence only; older exact model guide not read. Status: catalog_only_not_execution_qualified.

## imagen

### Google Imagen — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Google Imagen, Imagen4, imagen-4.0-generate-001, imagen-4.0-fast-generate-001, imagen-4.0-ultra-generate-001

Surface: Retained unversioned recipe; Gemini API and Vertex API lifecycle separately checked

### Status
retained_recipe_and_discontinued_API_targets

### Prompting
Historical owner guide: subject/context/style, iterative detail; some advice is explicitly Imagen 3. Retain recipe intended for Imagen, not Gemini.

### Controls
Gemini API shutdown is noted with 17 August 2026 deprecation; the current guide says shut down. Vertex Imagen 4 standard/fast/ultra list 30 June 2026 discontinuation. Historical Imagen 4 specifications: text-only, up to 4 outputs, PNG/JPEG; no customization, editing or negative prompt.

### Guide gap
Original recipe does not identify version/host. No currently runnable Imagen surface established. Proposed migration to Gemini requires an explicit choice; never alias Imagen to Gemini.

### Primary evidence
- [Imagen Gemini API model catalog](https://ai.google.dev/gemini-api/docs/models/imagen). Model body lines 88–111 of 137 and lifecycle notice. Publication/update: 2026-06-15. Access: 2026-10-09.
- [Imagen Gemini API shutdown notice](https://ai.google.dev/gemini-api/docs/imagen). Full substantive body lines 35–53 of 79. Publication/update: 2026-09-17. Access: 2026-10-09.
- [Imagen 4 Vertex model catalog](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/4-0-generate). Full model/lifecycle specification body lines 282–487 of 538. Publication/update: 2026-10-07. Access: 2026-10-09.
- [Imagen prompt and image attribute guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide). Lines 285–326, 441–523 and update stamp 536 of 587; broad guidance and Imagen 3-specific examples. Publication/update: 2026-10-07. Access: 2026-10-09.


### Retained Imagen authoring, blocked endpoint assumptions

The original Viral Product Architect recipe returns one optimized English visual prompt for its selected Google Imagen or Midjourney target. Keep the Imagen choice and its source identity. A suitable authored Imagen brief is: “Studio photograph of a compact cobalt-blue desk fan on a warm-grey plinth, three-quarter front view, hard rim light outlining the circular grille, generous negative space to the left, crisp product texture.” This is target-faithful general image craft, not a newly verified native endpoint.

Before execution, identify exact Imagen version, Google surface and current availability. A surviving general prompting guide cannot reactivate a discontinued model. Do not transfer old negative-prompt advice into Imagen 4, whose inspected capability list excludes it. If the endpoint is retired, return the faithful prompt and explain the execution gap; Gemini/Nano Banana requires a new selection.

## kling

### Kling — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### 3.0, 3.0 Omni

Surface: Kling app guides; API schema only shell

### Status
App documented; exact native API IDs provisional

### Source preservation
Dedicated builder plus Stage-2 target

### Modes
T2V; I2V; first/last; multi-shot; Elements identity/voice; Omni reference/edit workflows

### Prompt
Use one coherent shot or explicit per-shot content and duration. Custom Multi-Shot requires Multi-Shot enabled. Bind named subjects and speaker dialogue; describe reference roles rather than re-explaining bound voices.

### Controls
- Duration: 3–15 seconds
- Audio: 3.0 native audio; early guide covers Chinese/English/Japanese/Korean/Spanish
- References: 3.0 Omni February guide: 7 images without video; with video 4 image/element refs and one 3–10s video
- Resolution: February 720p/1080p list superseded by later 4K announcement
- Seed: Unknown native API contract
- Negative: Unknown native API field

### Cautions
September comparison increases video-reference allowance; do not combine old/new limits without surface/version check. Early Omni video-input/native-audio limitation needs current recheck. App Elements, Motion Control and native API are not interchangeable.

### Primary evidence
- [Kling Video 3.0 guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide). primary guide body opened Publication/update: 2026-02-06. Access: 2026-10-09.
- [Kling Video 3.0 Omni guide](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide). primary guide body opened Publication/update: not established. Access: 2026-10-09.
- [Kling native 4K announcement](https://kling.ai/blog/kling-ai-introduces-native-4k-video-model). primary article body opened Publication/update: 2026-05-20. Access: 2026-10-09.
- [Kling 4.0 versus 3.0](https://kling.ai/blog/kling-4-vs-3). primary comparison body opened Publication/update: 2026-09-30. Access: 2026-10-09.
- [Kling API capability map](https://kling.ai/document-api/guides/capability-map/video). JS shell only; indexed snippet not a verified schema Publication/update: not established. Access: 2026-10-09.

### 4.0, 4.0 Flash

Surface: Kling app early-access announcement

### Status
As of 9 October 2026: September 28 staged early access; full model planned for October 2026; general availability unconfirmed. Recheck before use.

### Source preservation
Current catalog expansion, separate from requested 3.0

### Modes
generation; multimodal reference; keyframe sequencing; targeted video editing

### Prompt
Use a short concept or explicit camera/action/dialogue/timing instructions. Give each reference its specific identity, motion, camera, pacing or style role; name primary edit footage and changes.

### Controls
- Duration: 3–30 seconds announced
- References: Combined 15 assets; up to10 images,5 videos totaling30s,7 subjects with3 video-based
- Keyframes: Up to10
- Resolution: 720p/1080p/4K;21:9;10-bit HDR described as coming soon
- Audio: Stereo announced
- Seed: Unverified
- Negative: Unverified

### Cautions
Do not advertise HDR or full rollout as available without a current source; the 9 October 2026 check found the rollout only planned. No verified exact native API alias.

### Primary evidence
- [Kling 4.0 versus 3.0](https://kling.ai/blog/kling-4-vs-3). primary comparison body opened Publication/update: 2026-09-30. Access: 2026-10-09.
- [Inside Kling 4.0 complete guide](https://kling.ai/blog/kling-4-ai-video-model). primary guide body opened Publication/update: 2026-09-30. Access: 2026-10-09.


### Versioned shot and reference construction

Authored 3.0 I2V: “The cyclist coasts to a stop beside the wall, plants one foot, and looks toward the street. The camera tracks gently left to keep the cyclist centered.” The source supplies appearance; use one feasible motion chain rather than an unrelated new scene.

For 3.0 Custom Multi-Shot, enable the actual UI operation and provide explicit per-shot content/duration. Keep subject and speaker names stable; bind Elements and voice references through their selected controls. For 3.0 Omni editing, identify master footage and requested borrowed dimensions. A reference video's camera path does not automatically transfer its actor or costume.

For selected 4.0/Flash authoring, a reference brief may distinguish image identity, motion footage, pacing and audio. Keep staged-access and announced features visible. Do not invent native API @ tags, seed, negative fields or JSON from readable app instructions. Retain original Stage-2 board/reference and Chinese/English forms through previs.

Retain the original BUILD, ANIMATE, DECONSTRUCT and REMIX pathways, including role-aware multi-sheet/storyboard translation and the adjacent Smart Storyboard pattern. Descriptive roles remain the fallback when native tags are unverified; an adjacent pattern does not prove a dedicated API operation.

## kolors

### Kolors

Evidence checked 9 October 2026. Official repository/example guidance; no dedicated current creator handbook verified. English and Chinese text-to-image, image-to-image, IP-Adapter and ControlNet are different operations.

### Use the selected conditioning route
Write a coherent scene in the user's intended supported language. Text-to-image establishes appearance and composition in prose. Image-to-image starts from the supplied image and requested change; IP-Adapter binds an image-conditioning role, while ControlNet supplies structural conditioning. Do not pretend prose describing a pose supplies the actual control input, or assume one operation's settings apply to the others.

Authored text-only example: “A porcelain teapot on a bamboo tray beside an open window, gentle morning light, a small branch of plum blossoms in the background, calm ink-wash-inspired colors.” This is an illustrative general brief, not a native optimization claim. Preserve Chinese text when the user requests Chinese rather than automatically translating it.

### Source and limits
[Owner repository](https://github.com/Kwai-Kolors/Kolors): model description, usage and control sections reviewed 2026-10-09. April 2024 benchmarks are historical, not a current ranking. Per-runtime settings, account availability and quality were not tested.

## krea

### Krea 2

Evidence checked 9 October 2026. Guide-backed Krea product controls; API or third-party host parity was not established.

### Explore, then constrain deliberately
For an open-ended exploration, start broad enough to expose different looks. Once a direction is chosen, give a concrete subject and lock its important shape, lettering or arrangement. Style references and independently usable moodboards are distinct control paths with different interpretation and capacity; keep the selected one explicit. Increasing reference strength can overpower subject detail, so inspect the hard invariants after each change.

Authored refinement prompt: “A compact red portable radio on a pale yellow shelf, straight-on framing, rounded rectangular housing, two cream dials and a black speaker grille. Warm late-afternoon light.” Borrow only the approved palette/texture from the style reference; if its strength erases the radio's dial layout, reduce or revise that influence on the chosen UI rather than padding the prompt with contradictory style words.

### Source
[Official Krea 2 walkthrough](https://www.krea.ai/blog/krea-2-deep-dive-walkthrough): complete guide body reviewed; published 21 May 2026. Exact current native endpoint fields, reference capacities and generated fidelity were not independently tested.

## leonardo

### Leonardo image families

Evidence checked 9 October 2026. Guide-backed Lucid product craft and Phoenix API/reference guidance. Lucid Origin, Lucid Realism, Phoenix 1.0 and Phoenix 0.9 remain separate targets.

### Lucid Origin and Realism
Start with a short subject-first description, then use selective lighting, lens and typography cues to control the result. Add useful constraints rather than a long undifferentiated style list. Origin and Realism are not interchangeable labels. A guide suggesting trying another model is not authorization to override the selected one.

Authored Origin prompt: “A sculptural cobalt-blue perfume bottle, centered on pale sand, hard side light, crisp shadow, clean editorial product photograph. Small white label reading ‘TIDE’.” Keep the visible label and shape consistent during one-variable iteration; inspect lettering rather than promise it.

### Phoenix 1.0 / 0.9
Bind character, content, image-to-image and style references to their separate intended roles. Record whether prompt enhancement is enabled when exact authored language matters. Do not copy Phoenix native fields or reference weights into Lucid. Generic negative-prompt advice requires exact endpoint verification. Public-feed or visibility settings need explicit attention; they are not a harmless creative default.

### Sources
[Lucid Origin](https://intercom.help/leonardo-ai/en/articles/11890238-lucid-origin): model/tips body reviewed; [prompting tips](https://intercom.help/leonardo-ai/en/articles/8067671-prompting-tips-tricks): full guide reviewed; both dated 25 August 2026. [Phoenix](https://docs.leonardo.ai/docs/phoenix): model/API/guidance sections reviewed, date not established. No native run, field parity or identity guarantee claimed.

## ltx

### LTX — documented version and operation guidance

Checked 9 October 2026. Read only this selected family. No generation or native qualification is established by these documents. Exact versions and surfaces stay separate.


### Current verified models
Hosted IDs: **ltx-2-5-fast**, **ltx-2-5-pro**. Both list T2V, I2V, A2V, portrait/landscape, and output tiers through 4K. Fast allows up to 20 seconds at the lower-resolution/lower-frame-rate combinations; Pro lists 6/8/10 seconds. Both support camera-motion controls, silent output, and automatic duration. Last-frame conditioning and automatic duration have compatibility restrictions. Neither 2.5 variant currently lists retake or extend. [LTX-2.5 API matrix](https://docs.ltx.io/models/ltx-2-5) (L1)

**ltx-2-3-pro** still supports audio-to-video, retake, and extend; **ltx-2-3-fast** supports T2V/I2V. Keep this explicit compatibility route rather than treating “latest” as a full functional replacement. [LTX-2.3 matrix](https://docs.ltx.io/models/ltx-2-3) (L2)

Open-weight identity: **Lightricks/LTX-2.5**, with official Diffusers and pre-trained collections. The model card identifies a 22B distilled transformer package and the LTX-2.x Community License. Its commercial summary distinguishes entities below/above $10M annual revenue and notes special conditions for transferring fine-tunes; the binding license must be checked. [Model card](https://huggingface.co/Lightricks/LTX-2.5) (L3)

### Official prompting coverage
The current open-source guide explicitly covers 2.5. Use chronological prose, concrete actions, visible performance cues, camera directions relative to the subject, and explicit audio/dialogue. For multi-shot output, name cuts in prose, re-identify recurring subjects, and state audio continuity at cuts. First-frame I2V generally favors one continuous take unless a cut is intentional. Optional local enhancement uses a separate rewrite pass; it is not an API CLI flag. The guide includes Dub-It-specific instructions and cautions that text accuracy and complex physics still need review. [Current 2.5-aware guide](https://docs.ltx.io/open-source-model/usage-guides/prompting-guide) (L4), [API guide](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) (L5)

### Preserve more than basic generation
Official open-source documentation also exposes LoRA/IC-LoRA, video input, EXR/HDR, foley, dubbing, motion/structural controls, relighting, in/outpainting, and restoration workflows. Availability must be checked per asset/runtime, rather than inferred for every hosted endpoint. [Open-source overview](https://docs.ltx.io/open-source-model/getting-started/overview) (L6)


### Chronological performance and retained retake

Authored LTX-2.5 shot: “A woman at a café table turns toward the arriving server. She smiles, lifts one hand and says, ‘Just a coffee, please.’ The camera gently moves closer to her face; cups clink softly in the background.” Observable gestures, ordered action and exact dialogue make the performance concrete. When cutting, re-identify the subject and state whether ambience continues.

For a requested LTX-2.3 Pro retake, identify the source clip, exact target interval, revised action/audio and unchanged context. Do not call the 2.5 generation endpoint merely because it is newer. Retake, extend, audio-to-video, dubbing, foley, relighting and structural-control workflows each require their documented model/runtime. An open-weight IC-LoRA or HDR workflow does not establish an equivalent hosted API operation.

## luma-image

### Luma — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Luma Uni 1.1, Uni-1.1, Uni-1.1 Max, uni-1, uni-1-max

Surface: Product release labels separate from Agents API model labels

### Status
original_target_confirmed

### Prompting
Direct creative brief; serialized JSON is explicitly supported as structured prose in prompt. Separate new-image creation from modifications. Reference roles can carry subject/style/composition/material. Guide length ranges are recommendations, not hard limits.

### Multioutput
Multi-panel composition is not multiple files. No n field established; inspect returned output array.

### Guide gap
Exact historical Uni-1 weights/version cannot be inferred from current uni-1 wire alias.

### Primary evidence
- [Introducing Uni-1.1 API](https://lumalabs.ai/news/uni-1-1-api). Full article body read after direct read-only HTML fetch and HTMLParser text extraction; web.open failed unsupported text/markdown. Cached readable body. Publication/update: 2026-05-05. Access: 2026-10-09.
- [Luma model guide](https://docs.agents.lumalabs.ai/guides/model/). Rendered lines 81–187 of 236, models and constraints. Publication/update: not established. Access: 2026-10-09.
- [Luma image prompt guide](https://docs.agents.lumalabs.ai/guides/images/prompt-guide/). Rendered lines 102–144, 373–430, 500–589 of 633, direct briefs, structured prose, reference roles, negatives and length recommendations. Publication/update: not established. Access: 2026-10-09.
- [Luma image generation guide](https://docs.agents.lumalabs.ai/guides/images/generation/). Substantive rendered body 83–764 of 778, including validation; code examples read for fields, not executed. Publication/update: not established. Access: 2026-10-09.
- [Luma image editing guide](https://docs.agents.lumalabs.ai/guides/images/editing/). Rendered sections on source/aspect ratio (358–363), edit advice and validation/response 621–688 of 702. Publication/update: not established. Access: 2026-10-09.

### Luma Uni-1, Uni-1

Surface: Original recipe label

### Status
retained_historical_target

### Prompting
Retain source NL/JSON templates, spatial and camera-change distinctions. Current API uni-1 is a wire label, not proof the historical product target was upgraded or remains pinned.

### Guide gap
No historical pinned Uni-1 API snapshot established by inspected docs.

### Primary evidence
- [Introducing Uni-1.1 API](https://lumalabs.ai/news/uni-1-1-api). Full article body read after direct read-only HTML fetch and HTMLParser text extraction; web.open failed unsupported text/markdown. Cached readable body. Publication/update: 2026-05-05. Access: 2026-10-09.
- [Luma model guide](https://docs.agents.lumalabs.ai/guides/model/). Rendered lines 81–187 of 236, models and constraints. Publication/update: not established. Access: 2026-10-09.
- [Luma image prompt guide](https://docs.agents.lumalabs.ai/guides/images/prompt-guide/). Rendered lines 102–144, 373–430, 500–589 of 633, direct briefs, structured prose, reference roles, negatives and length recommendations. Publication/update: not established. Access: 2026-10-09.


### Retained studio craft

Retain the absorbed Uni NL/JSON templates and use-case vocabulary. JSON may serve as structured prose; do not invent a native schema, negative-prompt parameter or seed control. Check the chosen surface before executing multi-reference edits or multiple outputs.

### Spatial reasoning without imagined extra outputs

Authored Uni 1.1 reference-fusion prompt: “Use the chair from the first reference, the wall material from the second, and the camera angle from the third. Place the chair close to the wall so its feet contact the floor. Preserve the chair's tubular frame and upholstery; borrow no other furniture.” Keep each reference role separate from the API input list.

For a camera study: “Keep the room, chair position and lighting fixed; show the same moment from a low camera beside the front-right leg.” For a new moment: “The chair has been pulled away from the wall; retain its design and the same room.” These are different transformations, not interchangeable angles.

Retain historical Uni-1 source recipes, including the NL/JSON eight-template library, as explicitly historical authoring targets. Structured JSON can express the same brief inside prompt; it does not become a native seed or negative schema. A four-panel storyboard requests one composition unless actual multiple-file delivery is separately supported and requested.

## luma-video

### Luma — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Ray3, Ray3 Modify

Surface: Dream Machine app

### Status
Original version documentation retained alongside later releases

### Source preservation
Explicit Stage-2 Ray3 plus generic I2V template

### Modes
T2V; I2V; keyframes; extend; loop; visual annotation; Modify

### Prompt
Preserve visual-reference and keyframe conditioning; articulate desired motion and continuity. Modify specifies transformation versus retained performance. Draft/Reasoning/HDR are workflow controls, not decorative prompt terms.

### Controls
- Quality: HDR and EXR workflows; Hi-Fi 4K mastering separate
- Exact alias: App label Ray3 is not ray-3.2 API

### Cautions
Do not migrate the original Ray3 branch to Ray3.2 silently. Native audio not established by these sources.

### Primary evidence
- [Luma Ray3 guide](https://lumalabs.ai/learning-hub/ray3-user-guide). primary guide body opened. Publication/update: 2025-09-06. Access: 2026-10-09.
- [Luma Ray3 FAQ](https://lumalabs.ai/learning-hub/ray3-faqs). primary page body opened. Publication/update: not established. Access: 2026-10-09.
- [Luma Ray3 Modify guide](https://lumalabs.ai/learning-hub/ray3-modify-user-guide). primary guide body opened. Publication/update: not established. Access: 2026-10-09.
- [Luma keyframes guide](https://lumalabs.ai/learning-hub/how-to-use-keyframes). primary guide body opened. Publication/update: not established. Access: 2026-10-09.

### Ray3.2

Surface: Luma Agents API

### Status
Public API documented; access-dependent HDR/reframe features

### Source preservation
Current expansion

### Model ids
ray-3.2

### Modes
T2V; I2V; video_edit; video_reframe; extension chaining

### Prompt
Describe desired result while using actual frame anchors and preservation controls; source-video editing is distinct from image interpolation.

### Controls
- Duration: Generation5/10s; edit source ≤18s, duration inherited
- Keyframes: 1–64 output-frame anchors; edit anchors use separate video.edit fields; mutually exclusive with legacy start/end/loop
- Resolution: 360p draft, 540p,720p,1080p; reframe1080p rolling out
- Edit: depth, face, normals, pose, trajectory controls and adhere/flex/reimagine strengths
- Hdr: Access required; EXR requires HDR
- Loop: No 10s or HDR

### Cautions
Indexed launch20s/16-keyframe claims differ from current API; use selected surface. Seed/negative/audio fields not established.

### Primary evidence
- [Luma create generation API](https://docs.agents.lumalabs.ai/api/resources/generations/methods/create/). primary API body opened. Publication/update: not established. Access: 2026-10-09.
- [Luma Ray3.2 announcement](https://lumalabs.ai/news/introducing-ray-3-2). search-index body only; direct open failed Publication/update: 2026-06-09. Access: 2026-10-09.


### Preserve Ray3 operations while adding Ray3.2

Authored Ray3 I2V: “The hanging lantern sways gently as fog passes behind it. Keep the camera close and let the lantern settle near center.” For Ray3 Modify: “Make the lantern look carved from translucent amber; preserve its motion, framing and the source performance.” Use actual image, keyframe or video inputs for the intended mode.

Ray3 keyframes, extension, loop, visual annotations, Draft/Reasoning and HDR/EXR workflows remain distinct selected operations. Their historical app recipes do not become Ray3.2 API requests. For Ray3.2 video_edit, specify change/preserve intent and use its explicit edit controls; for reframe, preserve the action while changing the canvas through the supported operation.

A 64-anchor API limit does not prove 64 independent cuts or exact temporal fidelity. Frame anchors, start/end, loop and edit-anchor namespaces must be validated against the selected API; do not mix mutually exclusive fields. HDR/EXR and Hi-Fi mastering are output/workflow decisions, not descriptive adjectives.

For the retained storyboard-sequence adaptation, use the actual approved hero/start image. Do not claim to have cropped or uploaded a clean opening frame until that artifact exists.

## mai-image

### Microsoft MAI image

Evidence checked 9 October 2026. Schema/examples-backed; no dedicated image-craft guide verified. Azure Foundry preview variants: MAI Image 2.6 / 2.6-Flash (31 July 2026), 2.5-Pro (19 June 2026), and 2.5 / 2.5-Flash (2 June 2026). A deployment name is not a model identity.

### Build within the evidence
Use a complete visual brief for generation and an explicit change instruction with the selected source for editing. Resolve the actual model version and deployment separately. Preserve user-authored exact copy and reference roles, but do not promise text or identity fidelity from examples. No model-specific negative syntax, reference cap or specialized prompt grammar was verified.

### Authored fallback example, not a claimed native optimization
For selected MAI Image 2.6 creation: “Top-down photograph of three ceramic cups arranged in a triangle on a cream linen tablecloth. The rear cup is cobalt blue; the two foreground cups are white. Soft morning light, visible glaze texture, generous clear space around the arrangement.”

For a documented edit route: “Change only the rear cup to terracotta. Preserve the triangle arrangement, cup shapes, linen texture and lighting.” Put model/deployment and output settings in the transport configuration after checking the selected endpoint; they are not invented prose-JSON keys.

### Source and gap
[Foundry MAI image documentation](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image): catalog and generation/edit sections reviewed; dates above are model-preview dates reported by that page, not access dates. API examples do not establish identical chat-product controls, current regional entitlement or a dedicated creator guide.

## midjourney

### Midjourney — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Midjourney V8.2, Midjourney V8.1

Surface: Web Create / Discord

### Status
original_V82_confirmed

### Prompting
Create prose describes the visible result; native parameters at end. Image-prompt URLs go first on Discord. --sref conveys style, not subject identity; --p identifies personalization. Keep copied historical codes/version.

### Controls
Version table lists HD 2048; aspect ratio 14:1 SD / 4:1 HD; no quality/multi-prompt weights/Omni/Turbo. Global V7 personalization can work on 8.1/8.2; newer V8 profiles do not work on V7. Profile ID may evolve; historical code preserves that iteration.

### Guide gap
No first-party public API interface verified; Discord/web controls are not API fields.

### Primary evidence
- [Midjourney Version](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version). Full substantive body of 99 lines, releases and compatibility table. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Personalization](https://docs.midjourney.com/hc/en-us/articles/32433330574221-Personalization). Lines 0–80 of 99. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Creating on Web](https://docs.midjourney.com/hc/en-us/articles/33390732264589-Creating-on-Web). Full substantive body of 93 lines. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Prompt Basics](https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics). Full substantive body of 60 lines. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Image Prompts](https://docs.midjourney.com/hc/en-us/articles/32040250122381-Image-Prompts). Full substantive body of 58 lines. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Style Reference](https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference). Full substantive body of 110 lines. Publication/update: not established. Access: 2026-10-09.
- [Midjourney No parameter](https://docs.midjourney.com/hc/en-us/articles/32173351982093-No). Full substantive body of 36 lines. Publication/update: not established. Access: 2026-10-09.

### Midjourney Edit model, V8.2 Edit, V8.1 Edit, Retexture source recipe

Surface: Web Quick Edit/Editor and Discord --edit

### Status
original_operation_confirmed_updated

### Prompting
Edit uses transformation instructions and named reference contributions. Current Edit subsumes Omni/Character/Retexture operations; retain historical recipe text and target identity.

### Controls
Supports style refs,moodboards,personalization,--hd. No --tile; Edit results cannot Remix per guide. Web Editor masking/layers and whole-image retexture are separate UI operations.

### Primary evidence
- [Midjourney Edit Model](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model). Full substantive body of 94 lines. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Editor](https://docs.midjourney.com/hc/en-us/articles/32764383466893-Editor). Selected tool/layer/output sections of 148 lines; not every section fully read. Publication/update: not established. Access: 2026-10-09.

### V8.2 web Draft, V8.1 web Draft, Void Style Hunter observed25

Surface: Web batch selection/HD variations

### Status
conflicting_official_docs_and_dated_observation

### Controls
Do not resolve by deleting Draft or hard-coding 25. Actual selected controls win; preserve the requested speed mode and record acceptance separately from completion, folder/profile/style/source-prompt/selected-image identities.

### Multioutput
Dedicated Draft guide says 24 images at 512² for V8.1/V8.2, web-only, with Vary/Remix to SD/HD. Intro sentence omits 8.2; Version table says Draft unsupported. Original workflow observed 25, not a universal count.

### Guide gap
Official contradiction unresolved without current account-specific controls. No browser/model execution undertaken.

### Primary evidence
- [Midjourney Draft and Conversational Modes](https://docs.midjourney.com/hc/en-us/articles/35577175650957-Draft-Conversational-Modes). Full substantive body of 54 lines, including V8.1/V8.2 24-image section. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Version](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version). Full substantive body of 99 lines, releases and compatibility table. Publication/update: not established. Access: 2026-10-09.
- [Midjourney Creating on Web](https://docs.midjourney.com/hc/en-us/articles/33390732264589-Creating-on-Web). Full substantive body of 93 lines. Publication/update: not established. Access: 2026-10-09.


### Retained studio craft

The user's Void Style Hunter workflow has observed draft batches of 25 and selected HD variations. That observation does not establish a universal batch size or queue limit. Use the speed mode the user requests and verify the active control. Track submission acceptance separately from rendered output. Preserve style code, full source prompt, profile, folder and selected image identity during curation. See the selected batching method linked below for the complete process.

### Preserve V7 and choose the operation's grammar

V7 is a retained image-model selection, not Video Model V1. Its creation/reference/personalization compatibility must be taken from the V7 row and relevant current guide; V8.1/V8.2 or Edit compatibility cannot be copied backward. Global V7 personalization and newer V8 profiles have different compatibility. Existing V7 style codes and requested historical snapshots remain intact even when a later version is available.

Authored V7 creation example: `a tiny brass observatory on a snow-covered hill, blue dusk sky, warm light in the dome, miniature architectural photograph --ar 3:2 --v 7`. The visible scene comes first; native selected-version controls trail it. For V8.2, keep the user's selected version and only use controls supported by that row. Do not append quality, multiprompt weights or Omni merely out of habit.

For Edit, write the transformation: “Replace the linen upholstery with deep-green velvet; preserve the chair's outline, wooden legs, view and room.” Web references occupy the actual attachment roles; Discord edit uses its documented --edit URL form. Image Prompt weighting (--iw), Style Reference weighting (--sw) and Edit references are separate semantics; do not invent Edit weights. Preserve source URLs/codes/profile IDs exactly.

Retain the image method's eleven edit recipes, staged edit chains, thirteen failure-repair classes, layer/inpaint/outpaint operations, Explore/Create prompt reuse and selected HD lineage. Their procedural instructions live in Midjourney edit, creation and batching; load only the requested operation. Queue acceptance, rendering, curation and HD completion remain separate evidence.

## midjourney-video

### Midjourney Video — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Video family; source label V1, V7 is image version

Surface: Midjourney web/Discord

### Status
Documented I2V workflow

### Source preservation
Mention-only video-duration example, retain distinction

### Modes
I2V; extension; loop; end-frame

### Prompt
Start image anchors appearance; optional text guides motion. Only video-supported parameters survive animation; image style/reference parameters do not transfer.

### Controls
- Duration: Initial 5s; extend by 4s up to 4 times, total 21s
- Resolution: 480p SD / 720p HD
- Aspect: Approximately source image
- Parameters: --motion low/high; --raw; --loop; --end; --bs 1/2/4
- Audio: Not documented
- Seed: Not documented

### Cautions
--v 7 selects image generation, not a video model. No native public API established by this guide.

### Primary evidence
- [Midjourney Video](https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video). primary guide body opened Publication/update: not established. Access: 2026-10-09.


### Animate the actual image with the video grammar

Authored manual-motion prompt: “The paper fox slowly unfolds its ears and looks toward camera; leaves drift across the foreground. A gentle camera push brings the fox closer.” Start with the actual selected image and choose the documented manual/automatic motion path. Image V7/V8 selection is not a video model version.

Retain source Video Model V1 as a historical label, with loop, end-frame and extension behavior governed by the selected current video controls. Do not carry image-only --sref, --p, --v or Edit flags into an assumed video API. Inspect generated motion and source identity instead of promising continuity from the prompt alone.

## minimax-video

### Hailuo / MiniMax — selected model guidance

Documentation checked 9 October 2026. Use only the requested version, operation and surface below. Documentation is not account access, a native run or an output-quality guarantee. Historical versions remain valid requested targets; unavailable features require an explicit limitation, never silent substitution.

### Hailuo unversioned original, H3, H3 Max

Surface: Hailuo app guide / MiniMax native API

### Status
H3 documented; do not auto-resolve bare Hailuo

### Source preservation
Hailuo original mention-only duration example; H3 current expansion

### Model ids
MiniMax-H3; MiniMax-H3-Max

### Modes
T2V; I2V first/last; H3 and H3 Max multimodal reference

### Prompt
Hailuo guide structures subject/action/setting/camera/lighting/style and bracketed camera moves. I2V should focus on action and camera. H3 requires text plus explicit typed reference roles.

### Controls
- Duration: H3 4–15s;H3 Max5–15s
- Resolution: H3 768P/2K;Max480P/768P
- References: Both variants: ≤9 reference images, 3 videos totaling ≤15s, 3 audio clips totaling ≤15s; mixed total 12 files
- Aspect: Adaptive plus 21:9, 16:9, 4:3, 1:1, 3:4, 9:16; T2V explicit ratio; I2V follows input
- Seed: Not found in inspected schema
- Negative: Not verified
- Prompt: ≤7000 characters; H3 Max extra.prompt_expansion_mode defaults balanced

### Cautions
Hard first/last I2V roles cannot mix with reference_image/video/audio roles. H3 Max is fal.ai-post-trained; distinguish provider-specific behavior. Hailuo2.3 launch is verified, but current version-specific API status and prompt controls not fully audited.

### Primary evidence
- [Hailuo prompt anatomy](https://hailuoai.video/pages/blog/ai-video-prompt-anatomy). primary article body opened Publication/update: 2026-07-21. Access: 2026-10-09.
- [MiniMax H3 video generation](https://platform.minimax.io/docs/api-reference/video-generation-v2-create). primary API body opened Publication/update: not established. Access: 2026-10-09.
- [MiniMax video generation guide](https://platform.minimax.io/docs/guides/video-generation). primary page body opened; relevant model/mode sections inspected Publication/update: not established. Access: 2026-10-09.
- [MiniMax Hailuo2.3 launch](https://www.minimax.io/news/minimax-hailuo-23). primary page body opened; relevant model/mode sections inspected Publication/update: 2025-10-28. Access: 2026-10-09.


### Reference role and motion examples

Authored H3 I2V: “The cat turns its head toward the opening door and steps down from the chair. The camera follows at floor height.” The initial frame establishes appearance. For H3 multimodal-reference creation, identify borrowed subject identity, motion and sound separately using actual typed inputs; do not mix first/last-frame roles with reference roles in one incompatible request.

The Hailuo camera vocabulary belongs to the guide and selected UI. Bracketed camera commands should use a verified supported term, not an invented phrase in brackets. A plain-language camera instruction is safer when the exact command vocabulary is unqualified.

For H3 Max, make prompt expansion visible when preserving exact dialogue or shot structure. The original unversioned Hailuo duration example stays historical and unresolved; it is not evidence that bare “Hailuo” means H3 or that Hailuo 2.3 has identical controls.

## mochi

### Mochi — documented version and operation guidance

Checked 9 October 2026. Read only this selected family. No generation or native qualification is established by these documents. Exact versions and surfaces stay separate.


### Verified identity and lifecycle
The official current downloadable model remains **genmo/mochi-1-preview**, marketed as **Mochi 1**. It is an Apache-2.0 text-to-video research preview. The official repository and current Genmo home page did not establish a newer Mochi release, an official HD checkpoint, or retirement. Retain it as a supported legacy/research route rather than silently upgrading or deleting it. [Repository](https://github.com/genmoai/mochi) (M1), [Current Genmo site](https://www.genmo.ai/) (M2)

### Prompting and capability limits
An official model card provides examples and implementation controls, but a dedicated creator prompting handbook was not located. The model card says the preview targets 480p, can distort under extreme motion, and favors photorealistic output over animation. The reference implementation needs about 60 GB VRAM on one GPU; optimized external runtimes have different requirements. Do not promise native audio or first-frame I2V merely because a host offers adjacent tools. Maximum duration should be validated per runtime; example frame counts do not establish a universal limit. [Model card](https://huggingface.co/genmo/mochi-1-preview) (M3)


### Honest preview-oriented authoring

Authored Mochi 1 preview T2V brief: “A close view of a brown horse standing in a sunlit field. Its mane moves gently in the breeze and it slowly turns its head toward the camera. Warm natural light, detailed coat texture, steady framing.” This uses the card's photorealistic emphasis and avoids overloading the preview with extreme motion; it is a general studio example, not a dedicated handbook or measured improvement.

Keep the selected preview identity. A host's I2V or audio tool is not evidence that the owner checkpoint accepts those inputs. Resolve runtime frame count and output limits before execution, and inspect motion distortion in any later authorized run.
