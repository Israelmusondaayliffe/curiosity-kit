# Formats

Use this once the evidence is checked. Each form below says how to build it and how to inspect it. Report format checks apart from evidence checks, because a clean render says nothing about whether the numbers are right. Every form carries the headline, the data cut, the definitions, the unknowns and the source, placed where that form's reader will see them.

**Answer in chat.**
- Build: the headline sentence, the comparison with its counts, the unknowns, and one line on what would change the answer.
- Inspect: read the first sentence alone.

**Decision brief.**
- Build: fill [../assets/brief.md](../assets/brief.md), one page.
- Inspect: the decision, and the recommendation when one was asked for, appear in the first three lines, and every number traces to the definitions section.

**Full report.**
- Build: fill [../assets/report.md](../assets/report.md).
- Inspect: every figure is numbered, titled with its finding and cited in the text, and the tables agree with the text.

**Product pulse.**
- Build: keep the previous pulse's measures, definitions and windows. Open with a headline that still makes sense when copied alone: the measure and unit, the matched windows, both counts, the signed change, and "provisional" when the latest period is incomplete. Put any change to measures, definitions or windows in that same first line. Then fill these fields for each measure:
  - Measure and unit:
  - Matched comparison: this period and the prior period over the same covered days, source and population, each with its count, plus its exposure base (such as active users or sessions) when the measure is a rate
  - Coverage: the days each side covers, with the incomplete days named
  - Change: signed, in the measure's unit: count units for counts, percentage points for percentages, change per unit of exposure for rates
  - Relative change: signed, against the prior value; "not defined" when the prior is zero; when the values differ in sign or the prior is negative, lead with the signed change instead
  - Full-period reference, when the latest period is incomplete: the prior period's complete total if known, labelled complete; its current counterpart and the change between them written as "withheld: period incomplete"
  - Gaps: the count of missing values inside covered days, kept apart from incomplete days; an observed zero written as 0 and an absent value as unknown

  When a period's exposure base is missing, report its counts, and write "not computable: exposure missing" for its rate and for any change built on it, because a count alone cannot show whether the rate moved or the exposure did. Lead with the row the reader most needs. Add any threshold the material supplies and the side the value falls on, and the next decision it bears on when the material names one. Say that the pulse describes the change and does not by itself show its cause. End with the source and the data cut.
- Inspect: set it beside the previous pulse and confirm that every field holds a value or one of the marks above, and that the first line read alone gives the measure, windows, counts, signed change and provisional status.

**Board or executive pack.**
- Build: open with the decision being asked of the reader and the one comparison behind it. Put definitions and bounds in an appendix.
- Inspect: a reader who sees page one alone knows the ask, the number and its main limit.

**Data story or narrative.**
- Build: run in order from the question, to the matched comparison, to the turn (such as a mix shift), to what it means for the decision, to the limits.
- Inspect: read the chart titles alone in order. They should tell the story and agree with the caveats.

**Slides.**
- Build: one claim per slide, with the headline as the title, one chart or table, and a source line on the slide. Put caveats in the speaker notes, and also on the slide when they would flip the decision.
- Inspect: read the titles in order, and run the render checks in [chart.md](chart.md) at the smallest size each slide will be shown.

**Dashboard.**
- Build: one tile per question. Each tile carries its definition, window, data cut and unknown count. Tiles meant for comparison share scales, and incomplete periods are marked. Deliver it as a spec or a local file. In an HTML file, show each chart as its own image linked by relative path, with distinct alt text and its values beside it. Leave the live dashboard for the user to change.
- Inspect: read each tile alone, and confirm that the default filters and date range match the stated window.

**Notebook.**
- Build: cells in this order: inputs with their digest, checks, derived counts, the comparison, the chart as its own local image linked by relative path with distinct alt text and its values beside it, then the written result. Leave the raw inputs unmodified.
- Inspect: restart and run from top to bottom when a runtime is available, and confirm the outputs match. Otherwise mark it "not run".

**Site or web page.**
- Build: a standalone HTML file with headings in order, each chart as its own local image linked by relative path with distinct alt text and its values in a table beside it, and no remote scripts. Publishing is the user's step.
- Inspect: open it locally if a browser is available. Check the heading order, the links, the alt text, the tables, and the reading order with styles off.

**Live readout.**
- Build: a script with the headline, three numbers to say aloud (rounded the same way as the written version), the main caveat in one sentence, likely questions with their answers, and the claims to leave unsaid.
- Inspect: read it aloud against the time slot, and confirm that the spoken numbers match the slides.
