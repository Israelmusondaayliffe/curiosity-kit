# Find first buyers

Turn a market guess into every eligible buying unit that the public record or the founder's supplied records show, with uncertain and rejected units kept beside them.

**Required output shape:** every uncertain record is reported as a compact matrix row. The row has one named column per required criterion and one cell per test, and each cell shows `confirmed`, `failed` or `unknown`, as section 5 defines. This shape holds whatever else the request changes.

A **buying unit** is one independent purchasing budget that evidence shows can commit money. A clinic group that buys centrally is one unit, with each site as an alias. A franchise whose sites each approve and pay from their own budget is one unit per site. A shared legal name, registry number or domain alone never settles which applies. Give each resolved budget a stable `purchasing_id`: the paying body's own identifier, such as its registry number, plus a suffix for an evidenced branch or department budget, such as `552917/brandon`. Keep the common legal ID, other names and domains in the unit's note. A record is one supplied row or one original listing, never a mirror, and names a candidate. It becomes a buying unit only once its payer resolves, and records under one `purchasing_id` group into that one unit for every economic decision. While the budget is unresolved, keep the candidates as separate uncertain units with that question as the open test, counted apart from resolved units.

## Supplied only

When the founder supplies the complete source universe and rules out live research, this section is the whole route. Use sections 1, 5 and 8 only where this route points to them, and `report.md` only when the founder asks for a file. The founder's explicit scope controls. The founder may ask for a different output. Follow that request, and keep every uncertain row as its matrix.

1. Frame from the founder's words. Copy exclusions, opt-outs and criteria verbatim.
2. Read each supplied page in its own order. Key each listing by its exact identifier within the scope that page documents for it. A name, placeholder or blank matches nothing. On resume, skip a listing only on an exact identifier match. Join a unit only on an exact payer code match across pages and regions.
3. Decide each record by section 5 on supplied evidence alone. A fact the material lacks is `unknown`. A supplied confirmed code counts as confirmed, even on an inactive or unresolved record. A locked or unsupplied page shows nothing.
4. Return only these:
   - **Eligible ledger:** one table, with no separate list, of every eligible unit, grouped by source page in source order, each group followed directly by its subtotal of its own rows. Each row gives the `purchasing_id`, the dated lookup key or keys with the signal, the competing explanation, a plausible decision role, and authorization `unknown` unless supplied evidence shows it. For a paged source, add a page column. Each row starts with the page and original ID, copied together from that original's own source row, and then the `purchasing_id`. Take page and ID only from that source row, never from ID sequence, row order or mirror position. Finish one page before starting the next: check its first and last original against the source, account for every listing on it as eligible, uncertain, rejected, suppressed or mirror, and only then write its subtotal.
   - **Uncertainty matrix:** one row per uncertain or founder-match unit, with one named cell per founder criterion, plus the `verify rank` and `rank basis` cells on ranked rows as section 8 defines them. Each `confirmed` or `failed` cell cites the supplied item whose own content settles it, and every other cell is `unknown`. Each open cell carries one check: what to look for, and where. Each row also gives the dated lookup key or keys with the signal, the competing explanation, and a plausible decision role kept apart from authorization, which stays `unknown` unless supplied evidence shows it. One positive result alone leaves the row uncertain; eligibility needs every criterion settled under section 5.
   - **Rejected and suppressed:** each with its reason.
   - **Reconciliation line:** as section 5 Reconcile defines it. Pair each exact mirror with its original, and add nothing more about mirrors.
   - **Frontier:** always state every missing area with its reason, the exact restart point (source and page, or cursor), and both checks still open across pages and regions: the scoped listing check (exact identifier within its page's scope) and the purchasing-unit check (exact payer code). Write `none` where nothing is missing. Then list outside checks not run and open items. Keep the founder's scope, opt-outs and per-channel permission as given. Authorization seen in one channel covers no other channel.
   - **Ranks:** only as cells on the ranked rows themselves, as section 8 defines them: `verify rank` and `rank basis` on uncertain matrix rows for verification work, and `rank` and `rank basis` on eligible rows for ready prospects, with no separate list or narrative.

## 1. Frame

Write these fields from the founder's words. Mark a missing field `unknown` and search with the widest reading that still fits the rest. Ask one question only when a gap would change eligibility for every record.

- **Market:** the problem and the regions.
- **ICP:** unit type, size band, trigger event, and who pays.
- **Exclusions:** segments, regions, named units and current customers, copied verbatim. They are final.
- **Opt-outs:** people and units that asked not to be contacted, copied verbatim. They suppress contact and leave research evidence in place.
- **Criteria:** the founder's own qualification rules, copied verbatim. They replace the default tests in section 5 where they differ.
- **Material and access:** records the founder supplies, any limit the founder sets to that material, and access the founder holds. Supplied records are sources.
- **Terms:** the words buyers use for the problem and the workaround, the regulator's vocabulary, competitor names, and local spellings and languages. Add every new term met while reading.
- **Adjacent segments:** two or three neighbours that share the workflow. Walk them after the core cells and tag their records `adjacent`.
- **Price and stage:** the price band and what the founder can deliver now (idea, prototype, live, paying customers). A unit that evidence shows cannot pay the band, or that requires something the stage cannot meet such as a certification, is rejected with that reason. Setting or changing the price is work for `playbooks/offer.md`.

Done when every field holds a value or `unknown`.

## 2. Emphasis

Deep is the default. Pick another only when the founder's words point to it. Every emphasis reads every reachable relevant page of each cell-channel it walks.

| Emphasis | Use when | Matrix | Channels first |
|---|---|---|---|
| deep | default | every region by every core segment | three or more independent channels per cell, or all that exist |
| standard | the founder asks for standard | as deep | as deep, with any ranks spread across cells, segments and channels over the full search |
| quick | the founder asks for a bounded first read | the cells the founder names, or one or two | the two strongest for the segment |
| b2b | buyers are organizations with procurement | as deep | buying documents, filings, hiring and directories, with authorization on every record as shown or `unknown` |
| community | buyers gather in public groups or at events | as deep | communities, events, sector media and referrals, read as a non-member |
| design-partner | the founder needs a few close co-builders | as deep | workflow evidence and hiring. Eligibility adds three tests, each its own matrix column: a named data owner, the workflow happening weekly, and a public sign of openness to new tools. A unit with any of them unknown stays uncertain |
| supplied | the founder supplies records and limits the work to them | the supplied records, sorted into the frame's cells | the supplied material only |

A social profile or post supports a record and never makes one eligible alone. Quick and supplied narrow which cells or channels are walked, never the pages read or the records kept. Everything they leave unwalked goes on the frontier as not run.

Done when the emphasis and its reason are written in one line.

## 3. Matrix

Rows are region by segment cells. Columns are channels drawn from the source classes in `references/sources.md`, or the supplied material. Two channels are independent when they come from different publishers and neither copies the other. Give each cell-channel a status: `not_started`, `partial`, `covered` or `blocked`. A cell-channel left `not_started` carries its reason.

Done when every cell-channel has a status.

## 4. Walk

For each cell-channel not yet covered:

1. Run the recipe from `references/sources.md` with the frame's terms. Record the exact query text. Under the supplied emphasis, read the supplied records in their own order instead.
2. Read every results page in order. Follow next links, offsets, date archives and load-more parameters until the source or query ends. On a listing sorted strictly by date, stop once it passes the window start.
3. Record each listing by the source's own identifier, scoped by publisher and region because a local ID can repeat across regions: tender reference, filing number, job post ID, registry number, supplied file and row, or canonical URL with tracking parameters removed. The display name is a label.
4. Follow every credible lead. A lead is credible when it names a specific unit and traces to a primary or dated source. Credible means worth recording and reading further. It shows neither a verified problem nor spending authority. An award notice leads to the buyer and the winning supplier. An exhibitor list leads to each exhibitor's registry entry. A job post on a board leads to the employer's own careers page.
5. After each page, write the **cursor**: `cell | channel | query | page or offset | last listing ID | date and time with zone`.
6. Queue each new term as a fresh query in the same cell.

**Yield.** Requested yield is the eligible ledger itself, with no separate table, list or upfront subtotal. Group the eligible rows by the cell-channel and page, or pass through supplied material, where each unit first qualified on an original listing. Put the groups in source order, with one row per new `purchasing_id`. A subtotal line follows directly after each group. Write it by counting that group's rows. A walked page in scope with no new eligible unit shows a subtotal of 0. A listing whose payer resolves to a recorded `purchasing_id`, through an alias, a shared payer or later evidence, adds no row and no buyer. If it comes from an independent source, it joins that unit's row as new evidence. A mirror, reprint or copy of an item already recorded adds no new proof.

**Coverage.** A cell-channel is `covered` when its source or query has ended or a date-sorted listing has passed the window start, and `partial` while a walk is under way. A cell is covered only when every one of its channels is covered. A blocked, partial or not started channel keeps its cell open on the frontier. A walk ends only at the end of its source or query, whatever the count of leads or the run of pages without a new unit.

**Access.** Read what anyone can open without logging in, paying or getting around a control, plus what the founder supplies. Respect each site's terms and robots rules. A login wall, paywall, rate limit or challenge page marks the channel `blocked` with what would open it, such as a member login the founder may hold. Using that access needs the founder's yes. A blocked channel shows nothing about whether buyers exist. Keep only a person's business role and public business contact route.

**Interruption.** On restart, rerun the cursor's exact query at its page, keep its order, and continue. For each listing in the returned cursor, make two exact checks, one ID at a time against the IDs recorded in the ledger, and show both results. Listing check: skip a listing only when its identifier matches a recorded one within the scope the source documents for that identifier. Otherwise the listing is new, including one with a missing or placeholder identifier or a name-only match. Unit check: when a new listing's payer resolves to a recorded `purchasing_id` within that ID's documented scope, the listing joins that unit as new evidence, and buyer, unit and yield counts stay as they were. A name match settles neither check. A match whose documented scope leaves identity open is a verification hold, for example the same local ID under an unseen region or publisher. Report a held listing and leave it unskipped, uncounted and ungrouped. Newness alone makes no listing or unit eligible. When the source has reordered its results, walk from page one and let the same checks skip what is known.

Done when every cell-channel in scope is covered, or is blocked or not started with its reason on the frontier.

## 5. Decide each record

The founder's criteria replace the default tests below where they differ. Under the supplied emphasis, the supplied records are the evidence set. Judge each against the founder's rules and the frame, and mark any fact they lack `unknown` instead of seeking it.

- **Eligible:** fits the ICP, matches no exclusion, passes the price and stage floor, and has dated evidence inside the freshness window, by default from two independent sources or from one primary source that shows the need alone, such as an open tender for the workflow. Authorization may be `unknown`.
- **Uncertain:** `incomplete` when any required test is still unknown, or `conflict` when the evidence disagrees on one, such as on which budget pays. Its row is the compact matrix below.
- **Rejected:** an exclusion, a disproof that holds, stale evidence or a failed floor.

**Compact matrix.** Every uncertain row takes this shape. When the founder gives qualification criteria, the columns are those criteria, one named column per required criterion, in the founder's wording. Otherwise the columns are the tests above. Each cell holds one test result. A cell is `confirmed` or `failed` only when it cites the dated item whose own content settles that test. Every other cell is `unknown`. Unknown cells include every criterion no source mentions, and every condition left unaddressed by a flag, a source naming one issue, a matching task, a normal workflow or a listing. An explicit unresolved detail, such as an open payer, is one unknown cell among the rest and never the whole list of unknowns. List every unknown cell as the matrix shows it. Eligible and founder-match rows show the same columns.

Every eligible record also holds a `purchasing_id`, a dated specific fact with the place it was read, a rival explanation and its verification. A unit that meets the founder's criteria and lacks any of these is listed as a **founder match**, naming each one it lacks. Role and location stay null when the criteria do not need them or they are unknown.

An opt-out marks the person or unit `suppressed` beside its set. A suppressed unit stays off every contact list and draft and keeps its research evidence where the scope covers it.

For every record write one row, the only place its tests are stated. The row holds its set, its reason, its matrix cells where section 5 shows them, and:

- **Evidence:** each item with its date, publisher, where it was read, primary or secondary, and independence group. A reprint shares the group of its origin.
- **Counterevidence:** the strongest dated reason this unit will not buy, from the disproof test for its source class. A disproof that holds makes the record rejected. A rival award that ends inside the renewal window is a dated trigger, not a disproof. Keep the unit, with a verification check on the renewal date.
- **Competing causes:** other explanations for the same signal. A post for a billing clerk may mean growth, turnover or a new site rather than billing pain. Record the strongest as the rival explanation and keep the cause open until an item points to one. Under the default tests, a signal whose cause is open shows no need on its own. A source's type or a routine event, such as a scheduled filing or a standing contract notice, shows no need, buying stage, permission or budget. Only its dated content can.
- **Authorization:** who can commit money for these terms and this amount, only on affirmative evidence such as a written delegation covering the amount, a signed contract or the buyer's own statement. A commercial signal such as a tender, award, budget line, payment or hiring post shows need or spend, not authority. A domain, an owner or officer listing, an ownership share, a registry or legal ID, a contact for questions or a filing signatory shows a role at most. A role comes from the text that names the person, never from the kind of document they appear on. Budget and authority are never inferred. Until authority is shown, write `authorization: unknown, role seen: <role or none>, spending role hypothesis: <role> (guess: <reason>)`.
- **Verification:** one check for each unknown or conflict cell on the row and for unknown authorization. An eligible row with nothing open carries one check on the fact its eligibility rests on. Each check names its cell or field, the source or record to read and what to look for there. It assumes no person, price, pain or access beyond what a cited item shows, and never states what the source will show, which cells it will fill or which set the row would reach. Supplied-only work stays offline. In an authorized live search, reading a public page needs no new approval. The founder's yes is needed only for actions that need permission, such as contact or access to restricted material. A locked page stays `unknown` until that access is authorized and the page is actually read. Every cell still needs its own item whose content directly settles it. A check permits nothing on its own, and the row's set follows only the evidence its checks return. Rejected rows carry none.

**Reconcile.** Each listing identifier appears once, on its record or as a mirror of another listing. A mirror is the same listing republished elsewhere. Record the origin's identifier as primary and the others as mirrors, each tied as its origin is. A joint award or tender naming several buyers that each hold a budget gives one listing per distinct buyer line or lot in that source, keyed by the reference plus the line or lot, such as `HC-2027-0112 lot 2`, each tied to its unit. When the source gives no separate line or lot, it stays one unallocated listing, tied to no single unit, with each unit's `purchasing_id` in its note. Units follow `purchasing_id`. Names or registry numbers under one evidenced budget are one unit, with the rest as aliases. One registry number with two evidenced branch budgets is two units. A missing or placeholder identifier, such as a blank registry field, matches nothing: records are never merged on it, and it is never a unit. The reconciliation line reads: listings seen = listings on records, unallocated included, + mirrors, with the same counts inline and in any file. Beside it, count from the ledger rows only: records, unique resolved purchasing units, eligible units, founder matches outside the eligible count, and uncertain units whose payer is open. Check each yield subtotal against that page's own records. Start from its original listings that first qualified a unit there. Take away those whose units are uncertain or rejected, and those that join a unit already counted through an alias or a shared payer. The subtotals sum to the eligible unit count. Repair any group that disagrees with its page records before delivery.

Field layout and status names for file output are in `references/report.md`.

Done when every listing seen is reconciled and every record has a set and a reason.

## 6. Verify

For each eligible record, reopen the primary evidence, confirm the unit still exists on a registry or its own site, and match it again against exclusions and opt-outs. Under the supplied emphasis, or when the founder's criteria define verification, check the record against the supplied material and those criteria only, and list each outside check not run on the frontier.

When verification fails:

- **Unreachable now:** set the record to uncertain, incomplete, with `verification pending` and retry once at the end of the run. If it is still unreachable, keep it uncertain with `verification failed: unreachable` and the date.
- **Changed:** a cancelled tender or a closed post. Decide again on current evidence and keep the earlier item with its date.
- **Contradicted:** the unit is dissolved, or bound to a competitor with no renewal inside the window. Move it to rejected and cite the contradiction. A merged unit becomes an alias of the unit whose budget now pays.
- **Repeating across one source:** treat the source as unreliable, decide again every record that rests only on it, and report the count.

Every record keeps its history. A record moves up only on verified evidence, or on supplied evidence that meets the founder's criteria.

Done when each eligible record shows `verified` with a date and what was checked, or has moved set with its reason.

## 7. Spot check

Choose at least three eligible and three rejected records, all of them if fewer, spread across cells and including the closest calls. Judge each again on the requested criteria, source independence, authorization and support, as four separate checks, using only evidence you can read now. Report a record whose original you cannot read now as unchecked, never as passed. When one is wrong, name the rule that misfired, apply it again across every record it touched, and report how many changed.

Done when the spot check lists each record checked and its result.

## 8. Report

Return the items the founder asked for, and follow the founder wherever their instructions differ from this section. The one exception is that every uncertain row keeps the compact matrix of section 5. Cite only evidence in scope. Leave out method prefaces, file paths, internal names, process and tooling unless one is itself source evidence. Every verdict, set and rank agrees with every matrix cell on the rows it rests on. When the request names none, open with a one-line verdict in words, leaving every count to the ledger and the reconciliation line. Then report inline in this order:

1. Frame and emphasis.
2. Matrix with status per cell-channel.
3. Eligible: the ledger of every unique unit in first-qualification order, grouped and subtotalled as section 4 Yield defines when yield is requested. Each row shows its authorization field, its rival explanation and its verification as section 5 writes them. Founder matches follow, each naming what it lacks.
4. **Uncertain verification queue:** every uncertain unit as its compact matrix row, marked incomplete or conflict, with its authorization field, its rival explanation and its verification. Ranked rows lead in rank order, and the rest follow in first-qualification order.
5. Rejected: every unit, each with its reason.
6. Suppressed: every person and unit, each with its set.
7. Reconciliation line with its unit counts and spot check results.
8. **Frontier:** cells and channels not started or partial, blocked channels with what would open them, terms not yet run, adjacent segments, outside checks not run, and the IDs of uncertain records, each pointing to its row.
9. **Cursor:** the restart point, when the walk is unfinished.

**Ranks.** A rank lives only in cells on the matrix row itself, with no separate list, preface or recap, and the number of ranked rows follows the evidence, never a fixed count. When the founder asks who to verify first, or no unit is eligible, rank every applicable uncertain row by relevance to the founder's criteria, then by source quality, with equal rows kept in first-qualification order. Mark each ranked row `verify rank: <n>` and `rank basis: <dated observed signal, where it was read> | <relevance to the founder's criteria>`. The basis states observed facts only: each date stands alone, with no comparison between dates, no superlative and no prediction. The row's open-cell checks stay as section 5 writes them. When the founder asks for ready prospects, mark `rank: <n>` on eligible rows by relevance, evidence strength, counterevidence and price fit, with the same basis form. Leave the ledger's order and groups as they are. The founder's own order or test replaces these where given. A rank orders work and grants no contact or access.

Write a file only when the founder asks for one. Copy `assets/leads.json`, fill it as `references/report.md` specifies, and check and render it with `scripts/report.py`. Save eligible as qualified, founder matches as possible with the founder's rule met and the evidence it lacks in the reason and a `founder match` flag in the note, incomplete records as possible, conflicts as unresolved, and rejected as rejected, keeping every alias and suppression. Save listings as Reconcile defines them: one per buyer line or lot, or one unallocated listing with `unit` null and each `purchasing_id` in `note`. Save each mirror as its own listing tied as its origin is, naming the origin in its note. Save every rank as the rankings `references/report.md` specifies, in the same order and with its rank basis, each ranked unit keeping its saved status. The check confirms structure only. The founder judges criteria, independence, authority and support. Inline and file hold the same records, ranks and counts. Fix every error the check names before reporting the file as done.

Done when all of these hold:

- Every unit and every rank appears inline and in any file under matching sets, orders and rank bases.
- Every uncertain row shows its full compact matrix.
- Every eligible, founder-match and uncertain row carries a separate verification check for each of its unknown and conflict cells and any unknown authorization, beside its authorization field and rival explanation, and every ranked row carries its rank basis.
- Every verdict, set and rank agrees with every matrix cell on its row.
- The reconciliation counts and each yield subtotal match the ledger rows they count, inline and in any file, with every mismatch repaired before delivery.
- Requested yield appears only as ledger groups, each followed directly by its subtotal.

## Hard calls (synthetic)

- **Mirror.** Tender `MB-2026-0917` for pharmacy cold-chain monitoring appears on the provincial portal and on two aggregators titled "Temperature logger supply" and "Fridge monitoring services". One record, with the portal reference as primary and two mirrors. Listings seen 3, on records 1, mirrors 2.
- **Name collision.** "Riverside Veterinary" appears with registry number 448120 in Brandon and 731905 in Winnipeg. Two units, each judged on its own evidence. A shared name settles nothing.
- **Shared registry number.** Northgate Dental's Brandon and Winnipeg branches share registry number 552917 and one domain, and each branch's own minutes approve and pay its spend. Two units, `552917/brandon` and `552917/winnipeg`, each with the shared number and domain in its note.
- **Joint tender.** Tender `HC-2027-0112` names three health trusts that each award and pay from their own budget, one lot each. Three listings, `HC-2027-0112 lot 1` to `lot 3`, each tied to its trust's unit. Listings seen 3, on records 3, inline and saved. Had the tender given no lots, it would stay one unallocated listing with the three `purchasing_id`s in its note: listings seen 1, on records 1.
- **No access.** The state dental association directory needs a member login. The channel is `blocked: member login`, the cell stays open, and the frontier says so. The report says the cell is unwalked, not that the segment has no buyers.
- **Failed verification.** An eligible clinic's job post now returns not found. An archive copy dated 2026-11-02 still shows it. Keep the item with the archive date. With no second independent item, the record moves to uncertain, incomplete, with its current need cell `unknown` beside its other cells.
- **Role without authority.** A tender names a procurement coordinator as the contact for questions, and the buyer's filing lists two directors. Neither shows who can commit money for this pilot. Record `authorization: unknown, role seen: procurement coordinator, spending role hypothesis: operations director (guess: the tender sits in that directorate)`, note the directors as officers, and keep the unit eligible. Its verification reads the buyer's published delegation schedule for spend of this size. Asking the buyer is a contact that needs the founder's yes.
- **Renewal.** A three year award to another supplier ends in December 2027 and the pilot would run January to March 2027. The pilot cannot start now, and the end date falls inside the renewal window. The unit stays eligible with December 2027 as its trigger and as a verification check.
- **Opt-out.** A clinic owner asked not to be contacted. The unit keeps its set and evidence, carries `suppressed`, and appears on no contact list or draft.
