#!/usr/bin/env python3
"""Read-only structural check of an optional Strategy Room question index.

Usage   check_ledger.py PATH    or    check_ledger.py -    to read standard input.
Exit 0 when the index passes, 1 when it breaks a rule, 2 when it cannot be read.
It checks shape, identity, dependencies and counts. It cannot judge content,
permission, or whether a user really gave an extension.
"""
import argparse
import json
import re
import sys

DEFAULT_CEILING = 150
ORDINARY_MINIMUM = 15
SHOWN = 20
PLAIN_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,39}")
STATES = ("active", "paused", "stopped", "finished", "cancelled")
TERMINAL = ("stopped", "finished", "cancelled")
QUESTION_STATES = ("pending", "valid", "review", "retired")
DECISION_STATES = ("held", "provisional", "review", "superseded")
CURRENT = ("valid", "held", "provisional")
FIELDS = {
    "top": {"state", "limits", "questions", "decisions"},
    "questions": {"id", "state", "answered", "needs"},
    "decisions": {"id", "state", "needs"},
    "limits": {"max", "at", "note"},
}


class Unreadable(Exception):
    pass


def no_duplicate_keys(pairs):
    if len({key for key, _ in pairs}) != len(pairs):
        raise Unreadable("an object repeats a key")
    return dict(pairs)


def no_constants(_name):
    raise Unreadable("NaN and Infinity are not allowed")


def load(raw):
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as err:
        raise Unreadable("not valid UTF-8 at byte %d" % err.start) from None
    try:
        return json.loads(text, object_pairs_hook=no_duplicate_keys, parse_constant=no_constants)
    except json.JSONDecodeError as err:
        raise Unreadable("not valid JSON at line %d column %d" % (err.lineno, err.colno)) from None
    except RecursionError:
        raise Unreadable("nesting is too deep to read safely") from None
    except ValueError:
        # Python 3.11 and later refuse integers longer than 4300 digits.
        raise Unreadable("a number is too long to read") from None


def is_plain(value):
    return isinstance(value, str) and PLAIN_ID.fullmatch(value) is not None


def is_count(value, low):
    return type(value) is int and value >= low


def one_of(value, allowed):
    return isinstance(value, str) and value in allowed


def shape(doc, errors):
    """Check fields and types. Return rows grouped by list, or None if anything is malformed."""
    if not isinstance(doc, dict):
        errors.append("the index must be a JSON object")
        return None
    if set(doc) - FIELDS["top"]:
        errors.append("the top level has a field this format does not define")
    if not one_of(doc.get("state"), STATES):
        errors.append("state must be one of " + ", ".join(STATES))
    if "questions" not in doc:
        errors.append("questions is missing")
    table = {}
    for key in ("questions", "decisions", "limits"):
        items = doc.get(key, [])
        if not isinstance(items, list):
            errors.append(key + " must be a list")
            items = []
        table[key] = []
        for i, item in enumerate(items):
            where = "%s[%d]" % (key, i)
            if not isinstance(item, dict):
                errors.append(where + " must be an object")
                continue
            if set(item) - FIELDS[key]:
                errors.append(where + " has a field this format does not define")
            table[key].append((where, item))
    for key, allowed in (("questions", QUESTION_STATES), ("decisions", DECISION_STATES)):
        for where, row in table[key]:
            if not is_plain(row.get("id")):
                errors.append(where + ".id is missing or not a plain ID")
            if not one_of(row.get("state"), allowed):
                errors.append(where + ".state must be one of " + ", ".join(allowed))
            needs = row.get("needs", [])
            if not (isinstance(needs, list) and all(is_plain(n) for n in needs)):
                errors.append(where + ".needs must be a list of plain IDs")
            elif len(set(needs)) != len(needs):
                errors.append(where + ".needs repeats an ID")
            if key == "questions" and type(row.get("answered")) is not bool:
                errors.append(where + ".answered must be true or false")
    for where, row in table["limits"]:
        top = row.get("max", "missing")
        if not (top is None or is_count(top, 1)):
            errors.append(where + ".max must be a whole number of at least 1, or null")
        if not is_count(row.get("at"), 0):
            errors.append(where + ".at must be a whole number of at least 0")
        if not is_plain(row.get("note")):
            errors.append(where + ".note must label the note holding the user's words")
    return None if errors else table


def find_cycle(nodes):
    """Return one ID on a dependency cycle, or None. Iterative so long chains cannot exhaust the stack."""
    done, active = set(), set()
    for start in nodes:
        if start in done:
            continue
        active.add(start)
        stack = [(start, iter(nodes[start].get("needs", [])))]
        while stack:
            node, needs = stack[-1]
            nxt = next(needs, None)
            if nxt is None:
                stack.pop()
                active.discard(node)
                done.add(node)
            elif nxt in active:
                return nxt
            elif nxt in nodes and nxt not in done:
                active.add(nxt)
                stack.append((nxt, iter(nodes[nxt].get("needs", []))))
    return None


def rules(doc, table):
    errors = []
    state = doc["state"]
    questions = [row for _, row in table["questions"]]
    decisions = [row for _, row in table["decisions"]]
    limits = [row for _, row in table["limits"]]
    issued = len(questions)

    nodes = {}
    for row in questions + decisions:
        if row["id"] in nodes:
            errors.append("ID %s is used more than once" % row["id"])
        nodes[row["id"]] = row
    for row in questions + decisions:
        for need in row.get("needs", []):
            if need not in nodes:
                errors.append("%s needs %s, which is not in the index" % (row["id"], need))
            elif row["state"] in CURRENT and nodes[need]["state"] not in CURRENT:
                # Checked on every edge, so staleness must reach every transitive dependent.
                errors.append("%s is %s but needs %s, which is %s"
                              % (row["id"], row["state"], need, nodes[need]["state"]))
    loop = find_cycle(nodes)
    if loop:
        errors.append("a dependency cycle runs through " + loop)

    pending = [i for i, row in enumerate(questions) if row["state"] == "pending"]
    if len(pending) > 1:
        ids = [questions[i]["id"] for i in pending]
        errors.append("more than one question is pending (%s%s)"
                      % (", ".join(ids[:5]), " and more" if len(ids) > 5 else ""))
    if state in TERMINAL and pending:
        errors.append("state is %s but %s is still pending" % (state, questions[pending[0]]["id"]))
    for i in pending:
        if not questions[i]["answered"] and i != issued - 1:
            errors.append("%s is pending and unanswered, yet later questions were issued" % questions[i]["id"])
    for row in questions:
        if row["state"] in ("valid", "review") and not row["answered"]:
            errors.append("%s is %s but not marked answered" % (row["id"], row["state"]))

    allowance, before = DEFAULT_CEILING, 0
    for i, lim in enumerate(limits):
        at = lim["at"]
        if at < before:
            errors.append("limits[%d].at is earlier than the instruction before it" % i)
        if at > issued:
            errors.append("limits[%d].at is beyond the %d issued questions" % (i, issued))
        if allowance is not None and at > allowance:
            errors.append("%d questions were issued before limits[%d], over the ceiling of %d" % (at, i, allowance))
        before = at
        allowance = None if lim["max"] is None else max(lim["max"], at)
    if allowance is not None and issued > allowance:
        errors.append("%d questions issued, over the ceiling of %d" % (issued, allowance))

    if state == "finished":
        latest = limits[-1]["max"] if limits else DEFAULT_CEILING
        need = ORDINARY_MINIMUM if latest is None else min(ORDINARY_MINIMUM, latest)
        if issued < need:
            errors.append("finished after %d questions, below the ordinary minimum of %d. "
                          "Use stopped when the user ended early" % (issued, need))

    tally = {name: sum(1 for row in questions if row["state"] == name) for name in QUESTION_STATES}
    summary = "%d issued, %d answered, %d valid, %d review, %d retired, %d pending, %d %s, %s, state %s" % (
        issued,
        sum(1 for row in questions if row["answered"]),
        tally["valid"], tally["review"], tally["retired"], tally["pending"],
        len(decisions), "decision" if len(decisions) == 1 else "decisions",
        "no ceiling" if allowance is None else "ceiling %d" % allowance,
        state,
    )
    return errors, summary


def main():
    parser = argparse.ArgumentParser(description="Read-only structural check of a Strategy Room question index.")
    parser.add_argument("index", help="path to the index JSON, or - to read standard input")
    args = parser.parse_args()
    try:
        if args.index == "-":
            raw = sys.stdin.buffer.read()
        else:
            with open(args.index, "rb") as handle:
                raw = handle.read()
    except OSError:
        print("UNREADABLE cannot open the index file", file=sys.stderr)
        return 2
    try:
        doc = load(raw)
    except Unreadable as err:
        print("UNREADABLE " + str(err), file=sys.stderr)
        return 2
    errors = []
    table = shape(doc, errors)
    summary = ""
    if table is not None:
        errors, summary = rules(doc, table)
    if errors:
        for line in errors[:SHOWN]:
            print("FAIL " + line)
        if len(errors) > SHOWN:
            print("... %d more problems not shown" % (len(errors) - SHOWN))
        print("%d problem%s found" % (len(errors), "" if len(errors) == 1 else "s"))
        return 1
    print("OK " + summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
