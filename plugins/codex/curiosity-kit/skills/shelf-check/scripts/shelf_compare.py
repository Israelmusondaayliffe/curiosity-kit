#!/usr/bin/env python3
"""Offline comparator for two minimized Shelf Check records (standard library only).

Output echoes only validated aliases, dates and enum words; errors name a field, never a value.
"""
import json
import os
import re
import stat
import sys
from datetime import datetime

SCHEMA = "shelf-check/1"
HOSTS = ("claude-code", "codex")
STATUSES = ("observed", "denied", "skipped", "stale", "unavailable", "conflict")
KINDS = ("plugin", "skill", "hook", "server", "connector", "loose", "grant", "leftover")
EVIDENCE = ("registered", "loaded", "executed")
FIELDS = ("kind", "version", "enabled", "evidence")
# Refuses long hex runs and long unbroken runs so token-like strings are never echoed.
ALIAS = re.compile(r"(?!.*(?:[0-9a-f]{12}|[0-9a-z]{25}))[a-z0-9][a-z0-9-]{0,39}")
VERSION = re.compile(r"[0-9A-Za-z][0-9A-Za-z.+_-]{0,39}")
FP_VALUE = re.compile(r"[0-9a-f]{8,128}")
SHA256_METHOD = re.compile(r"sha-?256")
SHA256_VALUE = re.compile(r"[0-9a-f]{64}")
LINK_OR_PARENT = "path has a link or '..'; name a plain file"
STAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}(:[0-9]{2})?Z)?")
STAMP_FORMATS = ("%Y-%m-%d", "%Y-%m-%dT%H:%MZ", "%Y-%m-%dT%H:%M:%SZ")
MAX_BYTES = 1_000_000
MAX_SOURCES = 64
MAX_ITEMS = 5000
RECORD = {"schema", "host", "scope", "date", "sources", "items"}
SOURCE = {"surface", "status"}
ITEM = {"surface", "key", "kind", "version", "enabled", "evidence", "fingerprint"}
FINGERPRINT = {"method", "value"}
UNSAFE = "unsafe or malformed alias"
USAGE = "usage: python3 -I /absolute/path/to/shelf_compare.py BEFORE.json AFTER.json (or --help)"
NOTE = ("note: results describe what each record says was seen. They do not measure runtime "
        "behavior, prove ownership, or cover surfaces outside the records.")

HELP = """\
usage: python3 -I /absolute/path/to/shelf_compare.py BEFORE.json AFTER.json
       python3 -I /absolute/path/to/shelf_compare.py --help

Compares two minimized Shelf Check records offline. It reads only the two
files named, contacts nothing and changes nothing. It refuses a path with a
link or ".." in it before reading.
Exit 0: compared. Exit 2: rejected (the message names a field and an index,
never a value).

RECORD (UTF-8 JSON object, at most 1 MB, no members outside this list)
  schema   "shelf-check/1"
  host     "claude-code" | "codex"                     same in both records
  scope    alias                                        same in both records
  date     "YYYY-MM-DD" or "YYYY-MM-DDTHH:MM[:SS]Z"     AFTER not earlier
  sources  1-64 of {"surface": alias, "status": STATUS}, same surface list
           in both records. STATUS: observed | denied | skipped | stale |
           unavailable | conflict
  items    up to 5000 of {surface, key, kind, version, enabled, evidence,
           fingerprint}
    surface      a surface whose status is "observed" in this record
    key          registration alias, unique on its surface
    kind         plugin | skill | hook | server | connector | loose |
                 grant | leftover
    version      1-40 of A-Z a-z 0-9 . + _ - (starting with a letter or
                 digit), or null
    enabled      true | false | null
    evidence     registered | loaded | executed | null
    fingerprint  {"method": alias, "value": lowercase hex} or null; exactly
                 64 hex characters when the method starts with sha256 or
                 sha-256, otherwise 8-128
  alias: 1-40 of a-z 0-9 and "-", starting with a letter or digit, with no
  run of 12+ hex characters or 25+ letters and digits (token-like).
  Put no names, paths, accounts, URLs or settings in a record.

OUTPUT
  For each surface: the status on each side and the item count for each
  observed side ("not observed" otherwise).
  A surface not observed in both records gets "effect: unresolved".
  For each key on a surface observed in both records, one of:
    absent-in-observed-after | new-in-observed-after | present-both
  A present-both key also gets the names of its changed fields (values are
  not printed) and a content result, one of:
    equal under M | different under M |
    not comparable (different methods) | unknown (fingerprint missing)
  Gaps are listed last. "absent" means absent from that observed view only.

PASSING EXAMPLE
  BEFORE.json
  {"schema": "shelf-check/1", "host": "claude-code", "scope": "proj-a",
   "date": "2026-12-20",
   "sources": [{"surface": "plugins", "status": "observed"},
               {"surface": "hooks", "status": "observed"}],
   "items": [
    {"surface": "plugins", "key": "cal-import-a", "kind": "plugin",
     "version": "1.2.0", "enabled": true, "evidence": "registered",
     "fingerprint": {"method": "sha256-plugin-folder", "value": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"}},
    {"surface": "plugins", "key": "cal-import-b", "kind": "plugin",
     "version": "1.2.0", "enabled": true, "evidence": "registered",
     "fingerprint": null},
    {"surface": "hooks", "key": "hook-1", "kind": "hook", "version": null,
     "enabled": true, "evidence": "registered", "fingerprint": null}]}

  AFTER.json
  {"schema": "shelf-check/1", "host": "claude-code", "scope": "proj-a",
   "date": "2026-12-21",
   "sources": [{"surface": "plugins", "status": "observed"},
               {"surface": "hooks", "status": "skipped"}],
   "items": [
    {"surface": "plugins", "key": "cal-import-b", "kind": "plugin",
     "version": "1.3.0", "enabled": false, "evidence": "registered",
     "fingerprint": null}]}

  Output (exit 0)
  compared host=claude-code scope=proj-a before=2026-12-20 after=2026-12-21
  [hooks] before=observed after=skipped count 1 -> not observed
    effect: unresolved (surface not observed in both records)
  [plugins] before=observed after=observed count 2 -> 1
    cal-import-a: absent-in-observed-after
    cal-import-b: present-both; fields changed: version, enabled; content: unknown (fingerprint missing)
  gaps:
    hooks after: skipped
  note: results describe what each record says was seen. ...

CONTRASTING EXAMPLE
  AFTER.json also lists the hook, although hooks were skipped:
   "items": [
    {"surface": "plugins", "key": "cal-import-b", ...},
    {"surface": "hooks", "key": "hook-1", "kind": "hook", "version": null,
     "enabled": true, "evidence": "registered", "fingerprint": null}]

  Output (exit 2, on stderr)
  rejected: AFTER.items[1].surface: not an observed source in this record
"""


class Rejected(Exception):
    """Message names a field and an index only, never a value."""


def unique_members(pairs):
    obj = {}
    for name, value in pairs:
        if name in obj:
            raise Rejected("duplicate member name in a JSON object")
        obj[name] = value
    return obj


def no_constants(_name):
    raise Rejected("NaN or Infinity is not allowed")


def need_object(obj, allowed, where):
    if not isinstance(obj, dict):
        raise Rejected(f"{where}: must be an object")
    if set(obj) - allowed:
        raise Rejected(f"{where}: has a member outside the schema")
    missing = sorted(allowed - set(obj))
    if missing:
        raise Rejected(f"{where}.{missing[0]}: missing")


def need_match(value, pattern, where, problem):
    if not isinstance(value, str) or not pattern.fullmatch(value):
        raise Rejected(f"{where}: {problem}")
    return value


def need_choice(value, choices, where, nullable=False):
    if value is None and nullable:
        return None
    if not isinstance(value, str) or value not in choices:
        raise Rejected(f"{where}: not an allowed value")
    return value


def parse_stamp(value, where):
    if isinstance(value, str) and STAMP.fullmatch(value):
        for fmt in STAMP_FORMATS:
            try:
                return datetime.strptime(value, fmt), len(value) > 10
            except ValueError:
                continue
    raise Rejected(f"{where}: must be YYYY-MM-DD or YYYY-MM-DDTHH:MM[:SS]Z")


def read_record(path, label):
    if "\x00" in path or ".." in re.split(r"[\\/]", path):
        raise Rejected(f"{label}: {LINK_OR_PARENT}")
    full = os.path.abspath(path)
    current = os.sep
    drive, tail = os.path.splitdrive(full)
    if drive.startswith(("\\\\", "//")):
        raise Rejected(f"{label}: {LINK_OR_PARENT}")
    current = drive + os.sep
    for part in filter(None, tail.split(os.sep)):
        current = os.path.join(current, part)
        if os.path.islink(current):
            raise Rejected(f"{label}: {LINK_OR_PARENT}")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    try:
        with os.fdopen(os.open(full, flags), "rb") as handle:
            if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
                raise Rejected(f"{label}: not a readable regular file")
            raw = handle.read(MAX_BYTES + 1)
    except (OSError, ValueError):
        raise Rejected(f"{label}: not a readable regular file") from None
    if len(raw) > MAX_BYTES:
        raise Rejected(f"{label}: larger than {MAX_BYTES} bytes")
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_members,
                          parse_constant=no_constants)
    except Rejected as err:
        raise Rejected(f"{label}: {err}") from None
    except (ValueError, RecursionError):
        raise Rejected(f"{label}: not valid UTF-8 JSON") from None
    return check_record(data, label)


def check_record(data, label):
    need_object(data, RECORD, label)
    if data["schema"] != SCHEMA:
        raise Rejected(f"{label}.schema: unsupported")
    record = {
        "host": need_choice(data["host"], HOSTS, f"{label}.host"),
        "scope": need_match(data["scope"], ALIAS, f"{label}.scope", UNSAFE),
        "when": parse_stamp(data["date"], f"{label}.date"),
        "date": data["date"],
        "roster": {},
        "items": {},
    }
    sources = data["sources"]
    if not isinstance(sources, list) or not 1 <= len(sources) <= MAX_SOURCES:
        raise Rejected(f"{label}.sources: must list 1 to {MAX_SOURCES} sources")
    for i, source in enumerate(sources):
        where = f"{label}.sources[{i}]"
        need_object(source, SOURCE, where)
        surface = need_match(source["surface"], ALIAS, f"{where}.surface", UNSAFE)
        if surface in record["roster"]:
            raise Rejected(f"{where}.surface: duplicate surface")
        record["roster"][surface] = need_choice(source["status"], STATUSES, f"{where}.status")
    items = data["items"]
    if not isinstance(items, list) or len(items) > MAX_ITEMS:
        raise Rejected(f"{label}.items: must be a list of at most {MAX_ITEMS} items")
    for i, item in enumerate(items):
        where = f"{label}.items[{i}]"
        need_object(item, ITEM, where)
        surface = need_match(item["surface"], ALIAS, f"{where}.surface", UNSAFE)
        if record["roster"].get(surface) != "observed":
            raise Rejected(f"{where}.surface: not an observed source in this record")
        key = need_match(item["key"], ALIAS, f"{where}.key", UNSAFE)
        if (surface, key) in record["items"]:
            raise Rejected(f"{where}.key: duplicate key on this surface")
        kind = need_choice(item["kind"], KINDS, f"{where}.kind")
        version = item["version"]
        if version is not None:
            need_match(version, VERSION, f"{where}.version", "malformed version")
        if item["enabled"] is not None and not isinstance(item["enabled"], bool):
            raise Rejected(f"{where}.enabled: must be true, false or null")
        evidence = need_choice(item["evidence"], EVIDENCE, f"{where}.evidence", nullable=True)
        fingerprint = item["fingerprint"]
        if fingerprint is not None:
            need_object(fingerprint, FINGERPRINT, f"{where}.fingerprint")
            method = need_match(fingerprint["method"], ALIAS, f"{where}.fingerprint.method", UNSAFE)
            if SHA256_METHOD.match(method):
                pattern, problem = SHA256_VALUE, "a sha256 method needs exactly 64 lowercase hex characters"
            else:
                pattern, problem = FP_VALUE, "must be 8-128 lowercase hex characters"
            fingerprint = (method, need_match(fingerprint["value"], pattern,
                                              f"{where}.fingerprint.value", problem))
        record["items"][(surface, key)] = {
            "kind": kind,
            "version": version,
            "enabled": item["enabled"],
            "evidence": evidence,
            "fingerprint": fingerprint,
        }
    return record


def check_pair(before, after):
    for field in ("host", "scope"):
        if before[field] != after[field]:
            raise Rejected(f"AFTER.{field}: does not match BEFORE.{field}")
    if set(before["roster"]) != set(after["roster"]):
        raise Rejected("AFTER.sources: surface list differs from BEFORE.sources")
    (b_when, b_timed), (a_when, a_timed) = before["when"], after["when"]
    earlier = a_when < b_when if (b_timed and a_timed) else a_when.date() < b_when.date()
    if earlier:
        raise Rejected("AFTER.date: earlier than BEFORE.date")


def content(fb, fa):
    if fb is None or fa is None:
        return "unknown (fingerprint missing)"
    if fb[0] != fa[0]:
        return "not comparable (different methods)"
    verdict = "equal" if fb[1] == fa[1] else "different"
    return f"{verdict} under {fb[0]}"


def compare(before, after):
    lines = [f"compared host={before['host']} scope={before['scope']} "
             f"before={before['date']} after={after['date']}"]
    gaps = []
    for surface in sorted(before["roster"]):
        states = (before["roster"][surface], after["roster"][surface])
        sides = []
        for record, state in zip((before, after), states):
            keys = {k for s, k in record["items"] if s == surface}
            sides.append(keys if state == "observed" else None)
        counts = [str(len(keys)) if keys is not None else "not observed" for keys in sides]
        lines.append(f"[{surface}] before={states[0]} after={states[1]} "
                     f"count {counts[0]} -> {counts[1]}")
        for side, state in zip(("before", "after"), states):
            if state != "observed":
                gaps.append(f"{surface} {side}: {state}")
        if sides[0] is None or sides[1] is None:
            lines.append("  effect: unresolved (surface not observed in both records)")
            continue
        for key in sorted(sides[0] | sides[1]):
            old = before["items"].get((surface, key))
            new = after["items"].get((surface, key))
            if new is None:
                lines.append(f"  {key}: absent-in-observed-after")
            elif old is None:
                lines.append(f"  {key}: new-in-observed-after")
            else:
                changed = [f for f in FIELDS if old[f] != new[f]] or ["none"]
                lines.append(f"  {key}: present-both; fields changed: {', '.join(changed)}; "
                             f"content: {content(old['fingerprint'], new['fingerprint'])}")
    lines.append("gaps:" if gaps else "gaps: none")
    lines.extend(f"  {gap}" for gap in gaps)
    lines.append(NOTE)
    return "\n".join(lines)


def main(argv):
    if argv in (["--help"], ["-h"]):
        print(HELP)
        return 0
    if len(argv) != 2:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        before = read_record(argv[0], "BEFORE")
        after = read_record(argv[1], "AFTER")
        check_pair(before, after)
    except Rejected as err:
        print(f"rejected: {err}", file=sys.stderr)
        return 2
    print(compare(before, after))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
