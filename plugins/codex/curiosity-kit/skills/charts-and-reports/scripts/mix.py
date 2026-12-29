#!/usr/bin/env python3
"""Split the change in a pooled share into within-group and mix parts.

Use counts of units where every unit falls in exactly one group, the groups
cover everyone, and group definitions match in both periods. A hit is a unit
that met the condition, so hits never exceed the total. Events per hour, per
mile or per other exposure do not fit this calculation.

The first period's mix is held fixed:
    counterfactual = sum of first share * second rate
    within         = counterfactual - first pooled rate
    mix            = second pooled rate - counterfactual

Synthetic example, requests closed the same day:
    python3 scripts/mix.py Phone 160 200 41 50 Web 20 50 90 200

Both groups rise, by 2 and 5 points, while the pooled rate falls from 72.0 to
52.4 percent. The split is +2.6 points within and -22.2 points from mix.
"""

import json
import re
import sys
from fractions import Fraction

USAGE = (
    "python3 scripts/mix.py GROUP OLD_HITS OLD_TOTAL NEW_HITS NEW_TOTAL "
    "[GROUP OLD_HITS OLD_TOTAL NEW_HITS NEW_TOTAL ...]"
)
SCOPE = (
    "Arithmetic split of a pooled share for exclusive, exhaustive groups with "
    "the same definitions in both periods. Not for exposure rates. It does not "
    "show cause. Fractions add exactly, while rounded figures may differ in the "
    "last place."
)


class MixError(Exception):
    """A refusal that is safe to show, with no argument contents."""


def parse_groups(argv):
    if not argv or len(argv) % 5:
        raise MixError(f"Give five arguments for each group. Usage: {USAGE}")
    groups, seen = [], set()
    for start in range(0, len(argv), 5):
        name, *counts = argv[start : start + 5]
        place = f"Group {start // 5 + 1}"
        if not name.strip():
            raise MixError(f"{place} has a blank name.")
        if name in seen:
            raise MixError(f"{place} repeats an earlier name.")
        seen.add(name)
        if not all(re.fullmatch("[0-9]{1,15}", count) for count in counts):
            raise MixError(f"{place} needs whole, nonnegative counts of at most 15 digits.")
        old_hits, old_total, new_hits, new_total = map(int, counts)
        if not old_total or not new_total:
            raise MixError(
                f"{place} has a zero total, so a rate is undefined and this split cannot "
                "be calculated. Check that the zero is a real count, then report the "
                "group's counts beside the pooled rates. Leaving the group out can "
                "change those rates."
            )
        if old_hits > old_total or new_hits > new_total:
            raise MixError(f"{place} has more hits than units. Exposure rates do not fit here.")
        groups.append((name, (old_hits, old_total), (new_hits, new_total)))
    return groups


def show(value, unit):
    """Keep the exact fraction beside a rounded figure for reading."""
    return {"fraction": str(value), unit: float(round(value * 100, 4))}


def split(groups):
    old_hits, old_total = (sum(old[i] for _, old, _ in groups) for i in (0, 1))
    new_hits, new_total = (sum(new[i] for _, _, new in groups) for i in (0, 1))
    old_rate, new_rate = Fraction(old_hits, old_total), Fraction(new_hits, new_total)
    counterfactual = sum(
        Fraction(old[1], old_total) * Fraction(*new) for _, old, new in groups
    )

    def period(hits, total, everyone):
        return {
            "hits": hits,
            "total": total,
            "rate": show(Fraction(hits, total), "percent"),
            "share": show(Fraction(total, everyone), "percent"),
        }

    return {
        "status": "ok",
        "totals": {
            "old": {"hits": old_hits, "total": old_total, "rate": show(old_rate, "percent")},
            "new": {"hits": new_hits, "total": new_total, "rate": show(new_rate, "percent")},
        },
        "groups": [
            {"group": name, "old": period(*old, old_total), "new": period(*new, new_total)}
            for name, old, new in groups
        ],
        "first_mix_counterfactual": show(counterfactual, "percent"),
        "point_change": {
            "total": show(new_rate - old_rate, "points"),
            "within": show(counterfactual - old_rate, "points"),
            "mix": show(new_rate - counterfactual, "points"),
        },
        "scope": SCOPE,
    }


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv in (["-h"], ["--help"]):
        print(json.dumps({"status": "usage", "usage": USAGE, "scope": SCOPE}))
        return 0
    try:
        result = split(parse_groups(argv))
    except MixError as error:
        print(json.dumps({"status": "error", "error": str(error)}), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
