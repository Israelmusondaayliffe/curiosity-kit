# Product probes

Use these inside the flow in [inspect.md](../playbooks/inspect.md). Read the sections that match the product, and pick the probes that could change the decision.

**False alarm** means sound work that looks broken. **False pass** means broken work that looks sound. Each example names the observation that would reverse the first impression.

## Contents

- [Edits and derivatives](#edits-and-derivatives)
- [Prose and simplification](#prose-and-simplification)
- [Research](#research)
- [Strategy](#strategy)
- [Brand](#brand)
- [Slides](#slides)
- [Prompts](#prompts)
- [Software](#software)
- [Pages, links and named items](#pages-links-and-named-items)
- [Data and aggregates](#data-and-aggregates)
- [Stills](#stills)
- [Film](#film)
- [Audio](#audio)
- [Mixed work](#mixed-work)
- [Negative workbench](#negative-workbench)

## Edits and derivatives

Use this for any changed file, alongside its medium's section. "The change is there" and "nothing else moved" are separate questions, so answer them separately.

1. Mark the intended region and the protected regions on the original before opening the result.
2. **Intended region:** confirm the old state in the original and the requested state in the derivative. If the original already had the requested state, the edit has not been shown to do anything.
3. **Protected regions:** compare each one with the original. Include what is easy to forget: metadata, alternate tracks, hidden layers, footnotes, links and accessibility text.
4. **Boundary:** inspect both sides of the edge between them.
5. **Later derivatives:** compare each thumbnail, translation, dub, crop or export with its immediate parent and with the original. Parent comparison finds where an error entered. Original comparison finds accumulated drift.
6. **No-change control:** where possible, pass the untouched original through the same export. Differences also present there come from the export, not the edit. They still matter if the requirement was exact preservation.

- **False alarm:** the file hash changed, so protected content must have changed. *Reversed by* decoded content that matches in every protected region, where the requirement covers content and not bytes.
- **False pass:** the requested edit is perfect, so the job is done. *Reversed by* one altered protected item, such as a caption track missing from the export.

## Prose and simplification

**Blind reader.** Give a fresh reader only the text, with no brief, author notes or hint of concern. Write the source-based answers first, then ask:

- What does this say happened, or will happen?
- Who must do what, and by when?
- When does it not apply?
- How sure is the writer, and about which part?
- Which sentence did you read twice?

Compare meaning, not wording. For each wrong answer, ask which words led there. A model reader can expose ambiguity, but it does not show how the intended people will read.

**Claim comparison.** Split the source into single claims. For each, compare:

| Part | Typical loss |
|---|---|
| Actor and action | "The landlord must repair" becomes "repairs must be made" |
| Amount and unit | "2 mg per kg" becomes "2 mg" |
| Scope | "adults in the trial" becomes "people" |
| Condition or exception | "unless pregnant" disappears |
| Strength | "was linked to" becomes "causes" |
| Uncertainty | "may, based on one small study" becomes "does" |
| Attribution | "the company says" disappears |

Then go backwards from the simplified text to the source to catch additions. Record deliberate omissions and check that they do not change what a reader would do.

- **False alarm:** "may" vanished, so uncertainty was lost. *Reversed by* another phrase, such as "in some patients", that leads blind readers to the same strength and scope.
- **False pass:** the reading score improved and readers felt confident. *Reversed by* those readers giving the wrong deadline or missing the exception.

## Research

Build one row per material claim: the claim, the exact source passage, its locator, the source version and one relation.

| Relation | Meaning |
|---|---|
| Supports | The passage establishes the claim at the same scope and strength |
| Partly supports | It establishes a narrower or weaker claim; write that claim |
| Silent | The passage does not address it |
| Contradicts | The passage establishes something incompatible |
| Unavailable | The source or relevant part could not be opened |

Silent and unavailable sources leave a claim unsupported, not disproved.

Probe the rows that carry the conclusion:

- Open the original source rather than a citation of it. Read the surrounding paragraph, the table notes and the limitations.
- Match population, place, period, unit, denominator and comparison.
- Check whether the design supports the verb: described, associated, predicted or caused.
- Trace apparently separate sources upstream. Three articles repeating one press release are one source.
- Look for corrections, retractions and newer versions, and record the search date.
- Search for the best contrary finding and a rival explanation of the same result.
- For "no evidence exists", state where and how you searched. The honest claim is usually "none found in this search".

False impressions:

- **False alarm:** the cited figure is missing from the abstract, so it was invented. *Reversed by* finding it in a table or supplement with the same population and unit.
- **False alarm:** the source says 48.6% and the text says "about half". *Reversed by* showing that the rounding cannot change the decision. It stands if the threshold is 50%.
- **False pass:** the citation is real, on topic and from a respected journal. *Reversed by* the passage measuring another group or outcome.

## Strategy

- **Decision:** ask a blind reader what will be done, what will not, and who decides. Several different answers mean the choice is still open.
- **Load-bearing assumption:** find the belief that would change the choice if false. Trace its evidence, then calculate or describe the point at which another option wins.
- **Strongest rival:** state the best alternative as its supporters would, including doing nothing. Look for an existing fact that favours it.
- **Rival explanation:** ask what else could have caused the problem. Falling renewals blamed on price may follow a failed payment reminder.
- **Resources:** add the people, money and time across all initiatives by period. Check for one person or dependency counted twice.
- **Reaction:** walk through what customers, competitors, staff and suppliers would each do next.
- **Stop signal:** look for a dated observation that would end or change the plan, with an owner.

False impressions:

- **False alarm:** an obvious option is missing. *Reversed by* the owner having excluded it from scope. Report its cost once if that is decision-changing.
- **False pass:** the argument is coherent and the preferred option wins every row. *Reversed by* a small, plausible change to one assumed input making it lose.

A strategy review can establish coherence, evidence and exposure. Future success stays a forecast.

## Brand

- **Authority:** identify the current guide and approved asset set. Match each logo, typeface and colour by version, not resemblance.
- **Real use:** inspect the smallest, largest, darkest, busiest and single-colour uses that are in scope.
- **Swap test:** replace the name with a close competitor's. If everything still fits, locate the generic claim or device.
- **Recognition:** show the work with its name covered to fresh people from the audience. Ask who it is from before asking whether they like it.
- **Voice:** compare difficult moments, such as an apology, a price rise or an error, with approved examples.
- **Promise:** trace each factual or comparative claim to support, and check that the customer experience can deliver it.

False impressions:

- **False alarm:** a sampled colour differs from the guide. *Reversed by* a colour-managed comparison, or a print specification that requires a different value.
- **False pass:** the logo is present on every item. *Reversed by* one item using a retired mark.

"I would have chosen another blue" is a preference. A mark that disappears at its required size is a failure. Trademark clearance and usage rights stay unknown without the relevant record or qualified review.

## Slides

Open the deliverable in its real presentation mode, then its exported form.

- Advance through every build, transition and embedded clip. Go backwards once.
- Read titles alone in order. They should carry the argument the deck needs.
- Show each important slide for the time the talk allows, then ask a blind viewer for its point.
- Compare every chart with its data: axis start, unit, order, period, label, series and omitted points.
- View at the actual room or screen size. Check contrast, small labels and projector cropping.
- Check fonts, links, speaker notes, hidden slides and comments on a machine other than the author's.
- Compare spoken notes with the visible claim.

False impressions:

- **False alarm:** objects overlap in the editor. *Reversed by* presentation mode showing them one after another as intended.
- **False alarm:** a bar chart starts above zero and exaggerates a gap. *Reversed by* finding that it is a dot or line chart with a clear axis and that viewers judge the size correctly.
- **False pass:** every thumbnail looks right. *Reversed by* a build that hides the conclusion, or an export that prints all its states on top of each other.

## Prompts

Reading a prompt shows its instructions. Only running it shows its behaviour.

Fix the inputs and pass rules first. Record the model, settings, tools and access the host actually confirms. Cover:

- an ordinary input
- a boundary input
- missing or conflicting data
- supplied text that contains an instruction the model should treat as data
- the inverse: a case where the special rule must not fire
- a case unlike the examples in the prompt

Then:

- Run a baseline without the prompt, or with the previous version, under matched conditions.
- Repeat cases whose output varies. Keep all attempts, including refusals, timeouts and truncations.
- Remove one doubtful rule at a time. If results do not change on cases that exercise it, that rule has not earned its place.
- Judge the content separately from the format. Valid structure can carry an invented value.
- Inspect tool effects at their destination, not in the model's closing message.

False impressions:

- **False alarm:** the last required field is absent, so the instruction failed. *Reversed by* a host record showing truncation at the output limit.
- **False pass:** every output meets the bar. *Reversed by* the baseline doing equally well, which leaves the prompt's value unshown.

If only the prompt text is available, give a text review: contradictions, missing cases and the exact inputs that would expose them. Leave behaviour unknown.

## Software

- **Real use:** enter through the interface, command or call that users use, with a realistic account and starting state.
- **Controlled input:** use small values whose result you can work out by hand. Give similar items different values so a swap is visible.
- **Edges:** try empty, one, many, repeated, malformed, very large, interrupted and out-of-order input where relevant.
- **Meaning:** check units, currency, time zone, rounding, sort order, null against zero, and "all" against "all visible".
- **Access:** repeat as each relevant role. Confirm that permitted people can act and others cannot, both in the interface and by direct request.
- **Persistence:** end the process or session, start fresh and read the saved result from its destination.
- **Concealed errors:** search for swallowed exceptions, default data after failure, ignored exit codes, skipped tests, stale caches and success messages sent before completion.
- **Timing:** measure from the user's action to a usable result. Record cold and warm starts separately, and show the slow cases beside the average.
- **Collision:** run two relevant actions together, or the same action twice, where the environment permits it.
- **Inverse and downstream:** confirm that the opposite case still works, then open whatever consumes the result.

For competing explanations, change one condition at a time: same input with another account, same account with another input, same build on clean state.

False impressions:

- **False alarm:** a saved booking is missing from the list. *Reversed by* finding it by ID after the documented indexing delay, or finding a filter on the list.
- **False alarm:** the log shows an error. *Reversed by* tracing it to an expected rejection that the user sees and that changes no data.
- **False pass:** the test suite is green. *Reversed by* the relevant test being skipped, or staying green on a copy with the defect restored.
- **False pass:** the page shows sensible figures. *Reversed by* disconnecting the test data source and seeing the same figures with no warning.

Source reading can locate a likely defect. Call it reproduced only after it runs.

## Pages, links and named items

Check each identity from label to destination. Counts, successful responses and a few clicked links cannot reveal a swap.

For every person, product, chapter or location, make a row:

| Item ID | Name shown | Picture and text | Page opened | Identity at destination | Action result |
|---|---|---|---|---|---|

1. Get the expected identities from an authoritative list, not from the page being tested.
2. Match the name, image, description, price and accessible text to the same item.
3. Open the visible control itself. Record the final address after redirects.
4. Confirm the destination by its content: heading, ID and version. A successful response can still be a sign-in page, an error page or another person's profile.
5. Check the action there: the right file downloads, the right calendar opens, the form names the right recipient. Stop before an effect that is not authorized.
6. Repeat for each language, screen size and account role in scope.
7. Compare the list in both directions to find missing items, extras and duplicates.
8. Move through the page by keyboard, and check focus, labels, zoom and reading order.

False impressions:

- **False alarm:** a link opens a sign-in page, so it is broken. *Reversed by* an authorized account reaching the correct item, where sign-in is intended. It stands if the page is meant to be public.
- **False pass:** 24 cards have 24 working links. *Reversed by* card 7 opening the person shown on card 8.

## Data and aggregates

- List the members behind each total by stable ID. Name the missing, extra, repeated and excluded ones.
- Recalculate from the lowest available level. State the numerator, denominator, unit, period and filter.
- Follow several distinctive records from source to final display, including the first, last, an exception and a missing value.
- Check joins by identity. Row order and similar names are not keys.
- Show results by relevant group and per case. An improved average can hide one group getting worse.
- Keep invalid and unresolved cases visible, and show how the conclusion changes if they go either way.

False impressions:

- **False alarm:** displayed percentages add to 101%. *Reversed by* unrounded values that add to 100%.
- **False alarm:** the report has three fewer people than the source. *Reversed by* those three IDs meeting a documented exclusion.
- **False pass:** the total matches exactly. *Reversed by* one missing record offset by one duplicate, or by two people's amounts being swapped.

## Stills

Open the delivered file itself. View it at intended size, then at 100%, then against light and dark backgrounds if it has transparency.

- **Intent:** ask a blind viewer what they see and notice first before showing the brief.
- **Content:** check counts, identity, hands, reflections, shadows, perspective, repeated texture, signs and small text.
- **Edit:** mark the requested area. Compare the inside for the change, the outside for damage and the edge for halos, blur or mismatched grain.
- **Whole-area comparison:** use aligned overlays or a difference image, and inspect the largest local differences as well as the average.
- **File:** check dimensions, crop, orientation, colour profile, transparency and compression in the destination viewer.
- **Print:** check physical size, bleed, resolution at that size and a proof where colour matters.

False impressions:

- **False alarm:** the difference image lights up everywhere. *Reversed by* converting both files to one colour space and seeing the same pattern in the no-change export.
- **False alarm:** a sixth finger. *Reversed by* the original showing another person's hand behind the subject.
- **False pass:** the average difference is tiny. *Reversed by* a small protected badge having changed its lettering.

## Film

Play the entire delivered file at normal speed with sound, including the opening, every transition, the credits and the final second. Frames, a transcript or a scene list cannot replace this. If your access gives only those, report on them and leave motion, sound and continuity unknown.

Then make focused passes: picture without sound, sound without picture, captions on, and each alternate track.

**Requested interval**

1. Write the start and end in the source's own timecode and frame rate. Settle whether the end frame is included.
2. At each boundary, compare the frame before, the first frame, the last frame and the frame after.
3. Convert between source time and delivered time. A removed section shifts everything after it.
4. Check content as well as duration. Equal length can hide a shifted interval.

**Transitions:** step through frames on both sides of each cut, dissolve and effect. Look for flashes, repeated or missing frames, jumps in position and sound that changes too soon or too late.

**Sync:** use a visible event with a sharp sound near the start, middle and end. A constant offset suggests placement; a growing offset suggests a rate mismatch.

**Tracks:** list every original and delivered track: picture, dialogue, music, effects, each language, captions, chapters and transparency. For each, record whether it should be changed, preserved or removed, and check it separately. Confirm language labels by listening and reading.

**Captions and access:** check words, speaker, timing, reading speed, line breaks and meaningful sounds. Check that captions do not cover needed information.

False impressions:

- **False alarm:** a frame repeats at the cut. *Reversed by* the source containing the same repeated frame, or by frame-accurate decoding showing that only the player repeated it.
- **False alarm:** the sound is late. *Reversed by* another playback device showing sync while the first adds the same delay to a known-good clip.
- **False pass:** the clip has the requested duration. *Reversed by* its first and last frames each being two seconds late.
- **False pass:** the English mix is clean. *Reversed by* the removed name still being spoken in the French track.

## Audio

Play every delivered track in full at a normal level. Then listen to each channel alone, the combined channels and the likely playback device.

- **Requested interval:** play from several seconds before to several seconds after. Check word beginnings, breaths, room tone and reverb tails.
- **Joins:** listen for clicks, level jumps, changed background and unnatural rhythm. Use a waveform or spectrogram to locate a suspicion, not to replace listening.
- **Speech:** have a fresh listener write down the important words without a script. Check names, numbers and negatives against the source.
- **Protected sections:** align original and result, then subtract one from the other. Compare what remains with a no-change export.
- **Level:** measure loudness across the programme and its peaks, then listen for sections that are still hard to follow.
- **Tracks:** check channel order, language, music, speech and effects separately. A stereo mix does not show whether the separate stems are correct.
- **Timing:** check offset and drift at the start, middle and end.

False impressions:

- **False alarm:** subtraction leaves a hiss, so protected speech changed. *Reversed by* correct alignment and the same hiss in the no-change export.
- **False alarm:** a word is clipped. *Reversed by* the original performance ending there too.
- **False pass:** the waveform is flat where the word was. *Reversed by* the word remaining in another channel or track.
- **False pass:** the transcript is correct. *Reversed by* a stressed word or cut pause changing the meaning.

## Mixed work

Every part can pass alone while the whole fails. Inspect each medium first, then its seams.

1. **Freeze one set.** List the version of every part. A film approved with last week's page is not this release.
2. **Trace each material claim across surfaces.** Use one row per claim and one column for each place it appears: script, voice, caption, chart, slide, page and download. Compare number, unit, scope, certainty and date.
3. **Follow each identity.** The voice, face, caption, printed name and link must refer to the same person or item.
4. **Check cues together.** Play the chart while the voice describes it. Confirm that captions, sound and motion arrive when needed.
5. **Walk the handoffs.** Go from advert to page, page to form, form to confirmation and confirmation to destination as one user, within authorized effects.
6. **Remove one channel.** Try without sound, without colour and on a small screen. Required meaning must survive where that use is in scope.
7. **Ask a blind user** to complete the intended task with the assembled work, then state what they believe and what they would do next.

When parts conflict, find which one matches the authoritative source. If none does, the fault may lie upstream of all of them.

- **False alarm:** the voice says "about a third" and the chart says 34%. *Reversed by* blind users drawing the same conclusion, where precision is not required.
- **False pass:** the film, slides and page were each approved. *Reversed by* the film using the old price at the moment the page shows the new one.

## Negative workbench

Use this to show that an inspector or check can catch the failure that matters.

1. Work on a labelled test copy that cannot be mistaken for the deliverable.
2. Plant one defect. Keep its type and exact location in a sealed key.
3. Prepare the inverse, a sound case with a similar appearance, and an untouched copy.
4. Shuffle neutral labels. Tell the inspector the requirement, but not the number, type or location of defects.
5. Score three things: found at the right anchor, missed, and sound work wrongly flagged. "Something feels off" is not a hit.
6. After a miss, change the probe or access and use a new defect. The old one is no longer blind.
7. Keep the results apart from product findings. A planted defect says something about the inspector, never about the product.

| Medium | Plant | Inverse that must pass |
|---|---|---|
| Simplified prose | Drop "unless the tenant agrees in writing" | Same exception in plainer words |
| Research | Cite a real paper for a population it did not study | Same paper cited for its actual population |
| Strategy | Count one engineer in two full-time projects | Same engineer split between two half-time projects |
| Brand | Replace one current mark with its retired version | Approved single-colour version |
| Slides | Reverse two series labels while keeping the chart's shape | Reordered series with correct labels |
| Prompt | Accept output with valid fields and an invented value | Correct output with fields in another allowed order |
| Software | Return saved sample data when the live source fails | Clearly labelled offline data, where allowed |
| Pages | Swap two people's destinations, with both links working | Two aliases that reach the same correct person |
| Data | Remove one record and duplicate another, keeping the count | Two genuine records with the same name and different IDs |
| Still | Change one character on a protected sign | Different file compression with the sign intact |
| Film | Shift the removed interval by one second, keeping its length | Correct interval expressed in another timecode format |
| Audio | Leave the removed word in one channel | Similar word outside the requested interval |
| Mixed work | Update the price on the page but not in the voice track | Same price spoken in words and shown in digits |

Choose plants near the real risk and vary their size. Finding a glaring defect does not show sensitivity to a subtle one.
