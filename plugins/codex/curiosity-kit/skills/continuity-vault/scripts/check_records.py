#!/usr/bin/env python3
"""Optional structural check for a batch of continuity records.

Reads one JSON array from stdin. Takes no arguments, opens no files, writes
nothing, uses no network. Contract: references/record-format.md.
Exit 0: structure passed. Exit 1: findings. Exit 2: input rejected.
A pass never means a claim is true, authorized or current.
"""

import datetime
import json
import re
import sys

MAX_BYTES = 262144
MAX_RECORDS = 1000
MAX_SUPPORTS = 50
MAX_DEPTH = 3
KEYS = frozenset(("id", "date", "source", "supports"))
ID_RE = re.compile(r"[A-Z]{1,3}[0-9]{1,4}")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
DOC = r"[A-Za-z0-9._:/-]{1,80}"
SOURCE_RE = re.compile(DOC + r"#[A-Za-z0-9._:-]{1,40}")
DOC_ONLY_RE = re.compile(DOC)


class Reject(Exception):
    """Input that cannot be checked safely. Messages never include input values."""


def no_duplicate_keys(pairs):
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        raise Reject("a record repeats a key")
    return dict(pairs)


def no_constants(_name):
    raise Reject("input contains NaN or Infinity")


def nests_too_deep(text):
    # Checked before parsing so hostile nesting never reaches the parser.
    depth = 0
    in_string = False
    escaped = False
    for ch in text:
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
        elif ch == '"':
            in_string = True
        elif ch in "[{":
            depth += 1
            if depth > MAX_DEPTH:
                return True
        elif ch in "]}":
            depth -= 1
    return False


def load():
    if len(sys.argv) > 1:
        raise Reject("this checker takes no arguments; pipe one JSON array on stdin")
    if sys.stdin is None or sys.stdin.isatty():
        raise Reject("nothing piped on stdin; pipe one JSON array")
    raw = sys.stdin.buffer.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise Reject("input is larger than %d bytes" % MAX_BYTES)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise Reject("input is not UTF-8") from None
    if not text.strip():
        raise Reject("input is blank")
    if nests_too_deep(text):
        raise Reject("input nests deeper than %d levels" % MAX_DEPTH)
    try:
        data = json.loads(text, object_pairs_hook=no_duplicate_keys, parse_constant=no_constants)
    except ValueError:
        raise Reject("input is not valid JSON") from None
    if not isinstance(data, list) or not data:
        raise Reject("top level must be a non-empty JSON array")
    if len(data) > MAX_RECORDS:
        raise Reject("more than %d records" % MAX_RECORDS)
    for pos, rec in enumerate(data, 1):
        if not isinstance(rec, dict):
            raise Reject("record %d is not an object" % pos)
        if set(rec) != KEYS:
            raise Reject("record %d must have exactly the keys id, date, source, supports" % pos)
        if not all(isinstance(rec[key], str) for key in ("id", "date", "source")):
            raise Reject("record %d: id, date and source must be strings" % pos)
        supports = rec["supports"]
        if not isinstance(supports, list) or not all(isinstance(s, str) for s in supports):
            raise Reject("record %d: supports must be an array of strings" % pos)
        if len(supports) > MAX_SUPPORTS:
            raise Reject("record %d lists more than %d supports" % (pos, MAX_SUPPORTS))
    return data


def date_problem(value):
    if not DATE_RE.fullmatch(value):
        return "date is blank or not YYYY-MM-DD"
    year, month, day = (int(part) for part in value.split("-"))
    try:
        datetime.date(year, month, day)
    except ValueError:
        return "date is not a real calendar date"
    return None


def source_problem(value):
    if not value.strip():
        return "source is blank"
    if value.strip().lower() == "missing":
        return "source is explicitly missing"
    if SOURCE_RE.fullmatch(value):
        return None
    if DOC_ONLY_RE.fullmatch(value):
        return "source names a document but no #locator"
    return "source is malformed"


def in_or_on_cycle(records, position):
    """Positions in a support cycle, or citing one directly or through others."""
    cites = {}
    for pos, rec in enumerate(records, 1):
        cites[pos] = {position[t] for t in rec["supports"] if t in position and t != rec["id"]}
    cited_by = {pos: [] for pos in cites}
    for pos, targets in cites.items():
        for target in targets:
            cited_by[target].append(pos)
    open_count = {pos: len(targets) for pos, targets in cites.items()}
    settled = [pos for pos, count in open_count.items() if count == 0]
    while settled:
        done = settled.pop()
        for citer in cited_by[done]:
            open_count[citer] -= 1
            if open_count[citer] == 0:
                settled.append(citer)
    return sorted(pos for pos, count in open_count.items() if count > 0)


def check(records):
    findings = []
    position = {}
    ids_usable = True
    for pos, rec in enumerate(records, 1):
        rid = rec["id"]
        if not ID_RE.fullmatch(rid):
            findings.append((pos, "id is blank or not 1-3 capital letters then 1-4 digits"))
            ids_usable = False
        elif rid in position:
            findings.append((pos, "id repeats record %d" % position[rid]))
            ids_usable = False
        else:
            position[rid] = pos
        for problem in (date_problem(rec["date"]), source_problem(rec["source"])):
            if problem:
                findings.append((pos, problem))
        listed = set()
        for target in rec["supports"]:
            if not ID_RE.fullmatch(target):
                findings.append((pos, "supports holds a blank or malformed id"))
            elif target == rid:
                findings.append((pos, "supports links the record to itself"))
            elif target in listed:
                findings.append((pos, "supports lists one id twice"))
            listed.add(target)
    if not ids_usable:
        findings.append((0, "link and cycle checks skipped until every id is valid and unique"))
        return findings
    for pos, rec in enumerate(records, 1):
        if any(ID_RE.fullmatch(t) and t not in position for t in rec["supports"]):
            findings.append((pos, "supports names an id no record has"))
    for pos in in_or_on_cycle(records, position):
        findings.append((pos, "support passes through a cycle"))
    return findings


def main():
    try:
        records = load()
        findings = check(records)
    except Reject as exc:
        sys.stderr.write("REJECT: %s\n" % exc)
        return 2
    except Exception:
        sys.stderr.write("REJECT: input could not be checked\n")
        return 2
    if findings:
        for pos, message in findings:
            where = "batch" if pos == 0 else "record %d" % pos
            print("%s: %s" % (where, message))
        print("FAIL: %d finding(s) in %d record(s). Nothing in this batch passed."
              % (len(findings), len(records)))
        return 1
    print("PASS: %d record(s) are structurally consistent. This does not show that any "
          "claim is true, authorized or current." % len(records))
    return 0


if __name__ == "__main__":
    sys.exit(main())
