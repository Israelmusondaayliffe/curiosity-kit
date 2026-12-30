#!/usr/bin/env python3
"""Check one outcome record, or compare a prior record with a current one.

Usage: compare.py CURRENT
       compare.py PRIOR CURRENT

Reads only. Prints one fact per line and exits 0, 1, 2 or 3.
"""

import os
import re
import stat
import sys

NAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,63}")
TOKEN = re.compile(r"[A-Za-z0-9._:-]{1,64}")
MAX_BYTES = 1024 * 1024
MAX_LINE = 4096
MAX_ITEMS = 2000
KINDS = ("input", "unit")
FIELDS = {
    "label": lambda value: TOKEN.fullmatch(value) is not None,
    "lineage": lambda value: value == "unknown",
    "accept": lambda value: value in ("yes", "no"),
}
ORDER = ("added", "removed", "changed", "linked", "unlinked", "relabelled", "accept")
NEUTRAL = ("relabelled", "accept")


class Invalid(Exception):
    """A record that breaks the format. Its args form the error detail."""


def read(path):
    """Return up to one byte past the size limit, or None if unreadable."""
    # O_NONBLOCK keeps a FIFO from stalling the open, and fstat then rejects it.
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    try:
        handle = os.fdopen(os.open(path, flags), "rb")
    except (OSError, ValueError, TypeError):
        return None
    with handle:
        try:
            if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
                return None
            return handle.read(MAX_BYTES + 1)
        except OSError:
            return None


def parse(data):
    """Return (items, order) for a valid record, or raise Invalid."""
    if len(data) > MAX_BYTES:
        raise Invalid(0, "limit")
    if data.startswith(b"\xef\xbb\xbf") or b"\x00" in data or b"\r" in data:
        raise Invalid(0, "encoding")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise Invalid(0, "encoding") from None
    if text.endswith("\n"):
        text = text[:-1]

    items, uses = {}, []
    name = item = None
    start = blank = 0
    for number, line in enumerate(text.split("\n") if text else [], 1):
        if len(line.encode("utf-8")) > MAX_LINE:
            raise Invalid(number, "limit")
        if item is None:
            if not line:
                if not items:
                    raise Invalid(number, "syntax")
                blank = blank or number
                continue
            kind, sep, name = line.partition(" ")
            if not sep or kind not in KINDS:
                raise Invalid(number, "syntax")
            if not NAME.fullmatch(name):
                raise Invalid(number, "name")
            if name in items:
                raise Invalid(number, "duplicate")
            if len(items) == MAX_ITEMS:
                raise Invalid(number, "limit")
            item = {"kind": kind, "label": None, "uses": set(),
                    "lineage": None, "accept": None, "text": []}
            items[name], start, blank = item, number, 0
        elif line == "end":
            if not any(part.strip() for part in item["text"]):
                raise Invalid(number, "missing-text")
            item = None
        elif line == "|" or line.startswith("| "):
            item["text"].append(line[2:])
        else:
            key, sep, value = line.partition(" ")
            if item["text"] or not sep or (key != "use" and key not in FIELDS):
                raise Invalid(number, "syntax")
            if key != "label" and item["kind"] != "unit":
                raise Invalid(number, "field-kind")
            if key == "use":
                if not NAME.fullmatch(value):
                    raise Invalid(number, "name")
                if value == name:
                    raise Invalid(number, "self-use")
                if value in item["uses"]:
                    raise Invalid(number, "duplicate")
                item["uses"].add(value)
                uses.append((number, value))
            elif item[key] is not None:
                raise Invalid(number, "duplicate")
            elif not FIELDS[key](value):
                raise Invalid(number, "syntax")
            else:
                item[key] = value

    if item is not None:
        raise Invalid(start, "unterminated")
    if blank:
        raise Invalid(blank, "syntax")
    if not items:
        raise Invalid(0, "syntax")
    for number, parent in uses:
        if parent not in items:
            raise Invalid(number, "undeclared")
    order, cycle = walk(items)
    if cycle:
        raise Invalid("cycle", *cycle)
    return items, order


def walk(items):
    """Return (order, None) with parents before children, or (None, cycle)."""
    state, order = {}, []
    for root in sorted(items):
        if root in state:
            continue
        state[root] = "open"
        path, stack = [root], [iter(sorted(items[root]["uses"]))]
        while stack:
            for parent in stack[-1]:
                if state.get(parent) == "open":
                    cycle = path[path.index(parent):]
                    low = cycle.index(min(cycle))
                    return None, cycle[low:] + cycle[:low]
                if parent not in state:
                    state[parent] = "open"
                    path.append(parent)
                    stack.append(iter(sorted(items[parent]["uses"])))
                    break
            else:
                done = path.pop()
                state[done] = "done"
                order.append(done)
                stack.pop()
    return order, None


def compare(prior, current, order):
    """Return the comparison lines and exit code for two valid records."""
    changes = []
    for name, item in current.items():
        kind, old = item["kind"], prior.get(name)
        if old is None or old["kind"] != kind:
            changes.append(("added", name, "", f"added {kind} {name}"))
            continue
        if old["text"] != item["text"]:
            changes.append(("changed", name, "", f"changed {kind} {name}"))
        for parent in item["uses"] - old["uses"]:
            changes.append(("linked", name, parent, f"linked unit {name} {parent}"))
        for parent in old["uses"] - item["uses"]:
            changes.append(("unlinked", name, parent, f"unlinked unit {name} {parent}"))
        if old["label"] != item["label"]:
            changes.append(("relabelled", name, "", f"relabelled {kind} {name}"))
        if old["accept"] != item["accept"]:
            was, now = old["accept"] or "none", item["accept"] or "none"
            changes.append(("accept", name, "", f"accept unit {name} {was} {now}"))
    for name, old in prior.items():
        if name not in current or current[name]["kind"] != old["kind"]:
            changes.append(("removed", name, "", f"removed {old['kind']} {name}"))
    changes.sort(key=lambda change: (ORDER.index(change[0]), change[1], change[2]))

    status, causes = {}, {}
    for name in order:
        item, old = current[name], prior.get(name)
        if old is None or old["kind"] != item["kind"]:
            status[name] = "new"
            continue
        if item["kind"] == "input":
            status[name] = "kept" if old["text"] == item["text"] else "stale"
            continue
        text = old["text"] != item["text"]
        uses = old["uses"] != item["uses"]
        # Unknown lineage on either side holds the unit until a later baseline clears it.
        lineage = bool(old["lineage"] or item["lineage"])
        upstream = [parent for parent in sorted(item["uses"]) if status[parent] != "kept"]
        why = [word for word, hit in (("text", text), ("uses", uses), ("lineage", lineage)) if hit]
        why += ["via:" + parent for parent in upstream]
        if text or uses or any(status[parent] != "recheck" for parent in upstream):
            status[name] = "stale"
        elif why:
            status[name] = "recheck"
        else:
            status[name] = "kept"
        causes[name] = why

    units = sorted(name for name, item in current.items() if item["kind"] == "unit")
    lines = [change[3] for change in changes]
    lines += [" ".join([status[name], "unit", name] + causes.get(name, [])) for name in units]
    lines += [f"stale-accept unit {name}" for name in units
              if status[name] != "kept" and current[name]["accept"] == "yes"]
    moved = any(change[0] not in NEUTRAL for change in changes)
    moved = moved or any(status[name] != "kept" for name in units)
    return lines, 1 if moved else 0


def load(role, path):
    """Return (parsed, error line, exit code) for one record."""
    data = read(path)
    if data is None:
        return None, f"error {role} unreadable", 3
    try:
        return parse(data), None, 0
    except Invalid as problem:
        return None, " ".join(["error", role] + [str(part) for part in problem.args]), 2


def main(args):
    if len(args) not in (1, 2):
        return ["error usage"], 3
    roles = ("current",) if len(args) == 1 else ("prior", "current")
    loaded = [load(role, path) for role, path in zip(roles, args)]
    errors = [error for _, error, _ in loaded if error]
    if errors:
        return errors, max(code for _, _, code in loaded)
    if len(loaded) == 1:
        return ["structure ok"], 0
    (prior, _), (current, order) = loaded[0][0], loaded[1][0]
    return compare(prior, current, order)


if __name__ == "__main__":
    output, status_code = main(sys.argv[1:])
    try:
        sys.stdout.write("".join(line + "\n" for line in output))
        sys.stdout.flush()
    except BrokenPipeError:
        os._exit(status_code)
    sys.exit(status_code)
