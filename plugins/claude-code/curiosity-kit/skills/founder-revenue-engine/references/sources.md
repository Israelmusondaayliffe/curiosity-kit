# Source recipes

Open the section for the channel being walked. Replace angle-bracket slots with frame values. Run each recipe with every frame term and in each regional language.

## Quality check for every item

Before an item counts as evidence, write:

- the publisher, and whether it issued the fact (primary) or repeats it (secondary)
- the item's own date, not the date it was found
- its independence group, which is the origin publisher
- its freshness window, from the frame or the class default below

An item with no findable date supports a record and never makes one eligible.

## Access

- **Open:** public pages, public documents, public registry search, archive copies of public pages.
- **Supplied:** records the founder hands over for this work. Cite each by file and row with the date the record shows. A supplied record is read evidence for the facts it holds.
- **Blocked:** anything behind a login, payment, membership or challenge page, or under terms that forbid automated reading. Record what would open it. Asking the founder whether they hold access is fine. Using that access needs their yes.
- **Personal data:** a person's business role and public business contact route only.

## 1. Public buying documents

Tenders, requests for proposals and quotes, award notices, framework lists, council and board minutes approving spend, grant awards.

- Recipes:
  - `"<region> public procurement portal"` to find the issuing portals, then search each portal for `<term>`, sorted by date, walking back to the window start
  - `"invitation to tender" OR "request for proposals" "<term>" <region>`
  - `"<term>" "contract award" <region> filetype:pdf`
  - `"<term>" minutes "approved" <council or board type> <region>`
- Shows: stated need, approved budget, timing, and the contact the document names. A contact for questions shows a route to the buyer, not authority to commit.
- Listing ID: the issuing body's reference number, plus the buyer line or lot for a joint award. Aggregator copies are mirrors.
- Default window: open now, or awarded in the last 3 years with renewal due inside 18 months.
- Disproof: cancelled with no reissue, a scope that excludes the founder's offer, or an award to another supplier with no renewal due inside the window. An award that ends inside the window is a renewal trigger. Keep the unit with that end date.

## 2. Filings and registers

Company registries, annual reports, charity and nonprofit returns, regulatory filings, licence registers.

- Recipes:
  - registry search by industry code or activity text for `<segment>` in `<region>`
  - `"annual report" "<term>" <segment> filetype:pdf`
  - `"<workflow>" "risk" OR "investment" "annual report" <segment> <year>`
- Shows: the unit exists, its size, its officers, and sometimes spend on the workflow. An officer or signatory listing shows a role, not authority for this purchase.
- Listing ID: registry or filing number.
- Default window: latest filing within 24 months.
- Disproof: dissolved, in administration, or outside the size band. When evidence shows a parent buys centrally, the parent's budget is the unit and this entity becomes its alias. Shared ownership alone settles nothing.

## 3. Workflow evidence

Public templates, forum questions, support threads, review pages for competing tools, practitioner how-to posts, regulator guidance and FAQs.

- Recipes:
  - `"how do you" "<workflow>" <segment>`
  - `"<competitor>" review "<pain word>"`, with pain words taken from the frame terms, such as slow, errors or export
  - `"<workflow>" template <segment> spreadsheet`
  - `"<regulation or standard>" "<workflow>" guidance <region>`
- Shows: the workflow and its current workaround. A workaround shows effort, never pain, budget or authority on its own. It names a unit only when the author's employer is stated.
- Listing ID: thread or review URL in canonical form.
- Default window: 12 months.
- Disproof: the author is outside the ICP, the thread records a fix, or the review predates a product change.

## 4. Hiring

Job boards, careers pages, staffing notices.

- Recipes:
  - `"<workflow term>" "<tool or competitor>" job <region>`
  - `intitle:"<role>" "<term>" <region>`
  - the employer's own careers page for each lead found on a board
- Shows: intent to hire, the tools in use, and the weight of the workflow.
- Listing ID: the employer's requisition number when shown, otherwise the board's post ID. The employer's post is the origin and board copies are mirrors.
- Default window: 6 months.
- Competing causes: growth, turnover, a new site, a compliance deadline.
- Disproof: filled and closed outside the window, an agency post with no named employer, or the role moved to an outside provider.

## 5. Events

Exhibitor lists, sponsor pages, speaker lists, agendas, award shortlists.

- Recipes:
  - `"exhibitor list" <sector> <year> filetype:pdf`
  - `"<event name>" speakers "<term>"`
  - `"<sector>" awards shortlist <region> <year>`
- Shows: spend on visibility, named people and roles, and peers to search next.
- Listing ID: event and edition plus the exhibitor or speaker entry.
- Default window: current or last edition.
- Disproof: the person speaks for a vendor, or the unit appears only in an older edition.

## 6. Directories

Trade association member lists, licence holders, certified provider lists, government supplier lists.

- Recipes:
  - `"<segment> association" members <region>`
  - `"licensed <segment>" register <region>`
- Shows: the population of units in a cell. Use it to count how many units exist, which sizes the frontier.
- Listing ID: the directory's member or licence number.
- Default window: current listing.
- Disproof: a lapsed membership or licence, or a unit outside the region.

## 7. Sector media

Trade press, people moves, funding and expansion news, local business news.

- Recipes:
  - `"<segment>" "opens" OR "expands" OR "acquires" <region> <year>`
  - `"appointed" "<role>" <segment> <region>`
- Shows: trigger events.
- Independence: a press release and all its reprints form one group.
- Default window: 12 months.
- Disproof: the event was announced and then withdrawn.

## 8. Referrals

Names the founder, an adviser or a customer supplies.

- Each name is `told` material until a public source or a supplied record confirms the unit.
- Asking anyone for a referral is an external action.
- Disproof: the name matches an exclusion. A match on the opt-out list marks it `suppressed`.

## 9. Communities

Public forums, public groups, newsletter archives, open meeting notes.

- Recipes:
  - `"<term>" forum <segment>`
  - `"<segment>" newsletter archive "<term>"`
- Read what a non-member may read. Use only posts the author published openly. Leave member lists alone.
- Joining, posting, replying and messaging are external actions.
- Default window: 6 months.
- Disproof: the poster is a vendor, a student or outside the region.

## 10. Social

Profiles and posts. They support a record and never make one eligible alone. Use the same window and disproof tests as the class the post resembles.
