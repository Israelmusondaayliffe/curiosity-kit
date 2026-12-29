# Code, incidents, systems and decisions

## Code and diffs

Start with what changes for the person who uses the code, then how.

For a diff, say what behaviour changes and for whom, and what stays the same. Keep three things apart: what the description claims, what the diff shows, and what was actually run.

Synthetic diff: `if retries > 3:` becomes `if retries >= 3:`.

> For whole-number values, the only change is at exactly 3: the condition used to be false there and is now true. Every other whole number gets the same result as before. The diff does not show what happens inside the branch, so it does not show what that change does.

## Incidents

Give the impact first: who was affected, what broke and for how long. Then the timeline with absolute times and zone. Then the cause, marked as stated or confirmed. Then the fix, then what is still open.

Synthetic summary:

> From 14:05 to 14:52 UTC on 3 December, about 1 in 8 checkouts failed. The team says an expired certificate caused it. Checkouts recovered right after the renewal at 14:50, which supports that, but the report shows no other check. Still open: why the expiry alert did not fire.

## Systems

Name the parts and what passes between them, in the order a request travels. Draw it only if that helps, using [../playbooks/visual.md](../playbooks/visual.md).

## Decisions and numbers

Explaining a decision does not make it. Lay out the options, what drives each, and where the evidence is thin. The person decides. A recommendation inside the material is someone's view, not a decision the person has made. Recommend only when asked, and only as far as the evidence goes.

- **Median:** the middle value once the values are sorted. With an even number of values there are two middle values, and the median is usually taken as their average. At least half the values sit at or below it and at least half at or above, so it describes the set, not any single next case. Say whether the source gave the median or the average.
- **Fixed constraints:** state what cannot change first, such as a deadline, a budget cap or a legal limit, with what it covers and how many misses it allows if the source says. Check each option against that limit before comparing anything else, using the evidence the limit is about: past records for a rule on past results, a quote or plan for a rule on what comes next. An option shown to break it is out, whatever its other numbers. If the source does not say how many misses are allowed, or what the limit covers, say so.
- **Group sizes:** keep the count beside every rate. A result from 6 cases is far less firm than one from 400.
- **Counterexample:** name the case where the favoured option does worse.
- **Changed assumptions:** say which assumption would flip the choice if it moved.

Synthetic example. One rule is fixed: on past deliveries, no more than 5 in 100 parcels may take over 3 days.

| Courier | Deliveries | Median | Over 3 days |
|---|---|---|---|
| A | 400 (300 city, 100 rural) | 2 days | 12 (3 city, 9 rural) |
| B | 6 | 1 day | 0 |

> Apply the fixed rule first. It sets no minimum number of deliveries. A was late 12 times in 400: 12 ÷ 400 = 3 in 100, within 5. B was late 0 times in 6: 0 in 100, also within 5. Both past records meet the rule.
>
> Only then compare speed. B's median of 1 day is lower than A's 2 days, but it rests on 6 deliveries.
>
> The counterexample is rural parcels. A was late 9 times in 100 there, above the limit. If the rule applies to rural parcels on their own, A's record fails it.
>
> Changed assumption: if no late parcel were allowed, A's 12 late parcels would rule it out. B's 0 would still pass.
>
> Meeting the rule describes past deliveries only. For future parcels, 6 deliveries say little: one late parcel in 6 would be about 17 in 100, over the limit. More records from B would help, ideally matching your address mix.
