#!/usr/bin/env python3
"""Local helper for the last30days skill.

Commands: window, coverage, import, search, watch, export. Run any command with --help.
Python 3.9+ standard library only. It reads only the files named on the command line,
writes only inside --root or to a new --out file, and opens no network connection.
Interface and examples: references/local.md.
"""
import argparse
import hashlib
import html
import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
except ImportError:
    sys.exit("last30days: Python 3.9 or newer is required")

UTC = timezone.utc
STATUSES = ("result", "empty", "partial", "denied", "failed", "timeout", "cancelled", "wrong_entity", "unexamined")
COMPLETE = ("result", "empty")
KINDS = ("search", "page", "read")
CAPS = ("calls", "pages", "reads", "retries")
VISIBILITY = ("public", "restricted", "unknown")
READS = ("full", "partial", "snippet", "referenced", "failed", "unknown")
CHANGES = ("correction", "withdrawal", "update", "removed")
CLOCKS = ("event", "published", "changed", "retrieved", "attention")
RECORD_FIELDS = {"id", "kind", "subject", "source", "title", "text", "url", "visibility", "read",
                 "dates", "origin", "event", "depends_on", "amends", "change", "provenance"}
ATTEMPT_FIELDS = {"id", "channel", "purpose", "kind", "query", "at", "status", "results", "retry_of", "note"}
SHOWN = ("id", "kind", "subject", "source", "title", "text", "url", "visibility", "read",
         "dates", "origin", "event", "depends_on", "amends", "change")
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,79}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOCAL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?$")
INSTANT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(Z|[+-]\d{2}:\d{2})$")
SPAN_RE = re.compile(r"^(\d{4})(?:-(\d{2})(?:-(\d{2})(?:T(\d{2}):(\d{2})(?::(\d{2}))?(Z|[+-]\d{2}:\d{2})?)?)?)?$")
CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")
LIB, WATCH, LOCK = "library.jsonl", "watch.json", ".last30days.lock"
NO_SCHEDULE = "none; a saved topic never runs by itself"
ID_RULE = "1-80 letters, digits, '.', '_', ':' or '-'"
MAX_ERRORS = 5
TRANSITIONS = {"pause": (("active",), "paused"), "resume": (("paused",), "active"),
               "archive": (("active", "paused"), "archived"), "restore": (("archived",), "paused")}


class Fail(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code = code


def fail(msg, code=2):
    raise Fail(code, msg)


def reject(errs, code=2):
    lines = errs[:MAX_ERRORS] + ([f"... and {len(errs) - MAX_ERRORS} more"] if len(errs) > MAX_ERRORS else [])
    fail("rejected, nothing changed:\n  " + "\n  ".join(lines), code)


def emit(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def ok_text(v, limit):
    return isinstance(v, str) and bool(v.strip()) and len(v) <= limit and not CTRL.search(v)


def number(v):
    return type(v) in (int, float) and math.isfinite(v)


def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def digest(obj):
    return hashlib.sha256(canon(obj).encode("utf-8")).hexdigest()


def load_json(path, what):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        fail(f"{what} file not found")
    except json.JSONDecodeError as e:
        fail(f"{what} file is not valid JSON (line {e.lineno}, column {e.colno})")
    except (OSError, UnicodeDecodeError):
        fail(f"{what} file cannot be read as UTF-8 text")


def load_terms(path):
    if not path:
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return [t.strip() for t in f if t.strip()]
    except (OSError, UnicodeDecodeError):
        fail("private terms file cannot be read as UTF-8 text")


# ---- clocks ----

def z(dt):
    return dt.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def loc(dt):
    return dt.isoformat(timespec="seconds")


def now_utc():
    return z(datetime.now(UTC))


def hours(td):
    h = td.total_seconds() / 3600
    return int(h) if h == int(h) else round(h, 2)


def aware(s, what):
    if not isinstance(s, str) or not INSTANT_RE.match(s):
        fail(f"{what} must be an instant with an offset, such as 2026-11-14T15:00:00Z")
    if s[-6] in "+-" and (int(s[-5:-3]) > 23 or int(s[-2:]) > 59):
        fail(f"{what} has an offset hour above 23 or offset minutes above 59")
    try:
        return datetime.fromisoformat(s[:-1] + "+00:00" if s.endswith("Z") else s)
    except ValueError:
        fail(f"{what} is not a real calendar date and time")


def instant(s, what):
    return aware(s, what).astimezone(UTC)


def get_zone(name):
    try:
        return ZoneInfo(name)
    except Exception:
        fail("unknown time zone; use an IANA name such as America/New_York")


def resolve(naive, tz):
    """Return (aware, problem); problem is None, 'gap', or the two readings of a repeated time."""
    a, b = naive.replace(tzinfo=tz), naive.replace(tzinfo=tz, fold=1)
    if a.utcoffset() == b.utcoffset():
        return a, None
    if a.astimezone(UTC).astimezone(tz).replace(tzinfo=None) != naive:
        return None, "gap"
    return None, (a, b)


def midnight(d, tz):
    dt, problem = resolve(datetime(d.year, d.month, d.day), tz)
    if problem:
        fail(f"local midnight on {d} is skipped or repeated in this zone; give the window as instants")
    return dt


def parse_date(s):
    try:
        if DATE_RE.match(s):
            return date.fromisoformat(s)
    except ValueError:
        pass
    fail("dates must be real calendar dates written YYYY-MM-DD")


def span(s):
    """UTC [low, high) covering every reading of s. A value without a zone widens by UTC-12 to UTC+14."""
    m = SPAN_RE.match(s) if isinstance(s, str) else None
    if not m:
        return None
    y, mo, d, hh, mi, ss, off = m.groups()
    step = timedelta(seconds=1 if ss else 60)
    try:
        if off:
            t = aware(s, "date").astimezone(UTC)
            return t, t + step
        if mo is None:
            lo, hi = datetime(int(y), 1, 1), datetime(int(y) + 1, 1, 1)
        elif d is None:
            lo = datetime(int(y), int(mo), 1)
            hi = datetime(int(y) + (mo == "12"), int(mo) % 12 + 1, 1)
        elif hh is None:
            lo = datetime(int(y), int(mo), int(d))
            hi = lo + timedelta(days=1)
        else:
            lo = datetime(int(y), int(mo), int(d), int(hh), int(mi), int(ss or 0))
            hi = lo + step
        return (lo - timedelta(hours=14)).replace(tzinfo=UTC), (hi + timedelta(hours=12)).replace(tzinfo=UTC)
    except (ValueError, OverflowError, Fail):
        return None


def placement(sp, start, end):
    lo, hi = sp
    if hi <= start or lo >= end:
        return "out"
    return "in" if lo >= start and hi <= end else "edge"


def cmd_window(a):
    tz = get_zone(a.zone) if a.zone else None
    if a.dates:
        if a.as_of or a.days is not None:
            fail("use either --dates or --as-of with --days, not both")
        if tz is None:
            fail("--dates needs --zone because whole dates end at local midnight")
        first, last = parse_date(a.dates[0]), parse_date(a.dates[1])
        if last < first:
            fail("the last date is before the first date")
        after = last + timedelta(days=1)
        start, end = midnight(first, tz), midnight(after, tz)
        length = hours(end.astimezone(UTC) - start.astimezone(UTC))
        n = (last - first).days + 1
        emit({"mode": "calendar", "zone": a.zone, "first_date": first.isoformat(), "last_date": last.isoformat(),
              "start_local": loc(start), "start_utc": z(start), "end_local": loc(end), "end_utc": z(end),
              "bounds": "start inclusive, end exclusive at the next local midnight",
              "calendar_dates": n, "elapsed_hours": length,
              "offset_change": start.utcoffset() != end.utcoffset(),
              "arithmetic": f"{first} 00:00 local to {after} 00:00 local = {length} h over {n} dates"})
        return
    if not a.as_of:
        fail("give --as-of (with optional --days) or --dates")
    days = 30 if a.days is None else a.days
    if not 1 <= days <= 3660:
        fail("--days must be between 1 and 3660")
    if LOCAL_RE.match(a.as_of):
        if tz is None:
            fail("--as-of has no offset; add --zone or an offset. No zone is assumed")
        try:
            naive = datetime.fromisoformat(a.as_of)
        except ValueError:
            fail("--as-of is not a real calendar date and time")
        end, problem = resolve(naive, tz)
        if problem == "gap":
            fail("nonexistent local time: clocks skip it in this zone; choose a time that exists")
        if problem:
            fail(f"ambiguous local time: it occurs at {z(problem[0])} and at {z(problem[1])}; "
                 f"give --as-of {loc(problem[0])} or {loc(problem[1])}")
    else:
        end = aware(a.as_of, "--as-of")
        if tz is not None:
            if end.astimezone(tz).utcoffset() != end.utcoffset():
                fail("the --as-of offset does not match --zone at that instant")
            end = end.astimezone(tz)
    end_u = end.astimezone(UTC)
    start_u = end_u - timedelta(days=days)
    start = start_u.astimezone(tz or end.tzinfo)
    out = {"mode": "elapsed", "zone": a.zone, "start_local": loc(start), "start_utc": z(start_u),
           "end_local": loc(end), "end_utc": z(end_u),
           "bounds": "start inclusive, end exclusive at the as-of instant",
           "elapsed_hours": days * 24, "offset_change": start.utcoffset() != end.utcoffset(),
           "arithmetic": f"{z(end_u)} minus {days} x 24 h = {z(start_u)}"}
    if tz is None:
        out["note"] = "no zone given; local times use the supplied offset only and are not local calendar dates"
    emit(out)


# ---- attempts and coverage ----

def check_scope(v, errs, name):
    if not (isinstance(v, list) and v and all(ok_text(c, 200) for c in v) and len(set(v)) == len(v)):
        errs.append(f"'{name}' must be a non-empty list of distinct channel names")
        return []
    return v


def check_attempts(raw, errs, hi=None, lo=None):
    if not isinstance(raw, list):
        errs.append("'attempts' must be a list")
        return [], 0
    seen, out, dups, times = {}, [], 0, {}
    for i, x in enumerate(raw, 1):
        p = f"attempt {i}"
        if not isinstance(x, dict):
            errs.append(f"{p}: must be an object")
            continue
        if set(x) - ATTEMPT_FIELDS:
            errs.append(f"{p}: {len(set(x) - ATTEMPT_FIELDS)} unknown field name(s)")
        if not (isinstance(x.get("id"), str) and ID_RE.match(x["id"])):
            errs.append(f"{p}: 'id' must be {ID_RULE}")
            continue
        for k in ("channel", "purpose"):
            if not ok_text(x.get(k), 200):
                errs.append(f"{p}: '{k}' is required text of up to 200 characters")
        status, n, t = x.get("status"), x.get("results"), None
        if status not in STATUSES:
            errs.append(f"{p}: 'status' must be one of {', '.join(STATUSES)}")
        if x.get("kind", "search") not in KINDS:
            errs.append(f"{p}: 'kind' must be one of {', '.join(KINDS)}")
        for k in ("query", "note"):
            if k in x and not ok_text(x[k], 1000):
                errs.append(f"{p}: '{k}' must be text of up to 1000 characters")
        if "at" in x:
            try:
                t = aware(x["at"], "at")
            except Fail:
                errs.append(f"{p}: 'at' must be an instant with an offset")
            else:
                if hi is not None and t > hi:
                    errs.append(f"{p}: 'at' is later than the snapshot as_of")
                if lo is not None and t <= lo:
                    errs.append(f"{p}: 'at' is not later than the stored snapshot")
        if n is not None and not (type(n) is int and n >= 0):
            errs.append(f"{p}: 'results' must be a whole number or null")
        elif status == "empty" and n:
            errs.append(f"{p}: an empty search can only have 'results' 0 or null")
        elif n is not None and status in ("denied", "failed", "timeout", "cancelled", "unexamined"):
            errs.append(f"{p}: this status cannot carry a numeric 'results'")
        if "retry_of" in x:
            o = seen.get(x["retry_of"]) if isinstance(x["retry_of"], str) else None
            if o is None:
                errs.append(f"{p}: 'retry_of' must name an earlier attempt id")
            elif ((o.get("channel"), o.get("purpose")) != (x.get("channel"), x.get("purpose"))
                    or o.get("status") in ("cancelled", "unexamined")):
                errs.append(f"{p}: 'retry_of' must name a launched attempt with the same channel and purpose")
            elif t is not None and o["id"] in times and t < times[o["id"]]:
                errs.append(f"{p}: a retry cannot be timed before the attempt it retries")
        if x["id"] in seen:
            if seen[x["id"]] == x:
                dups += 1
            else:
                errs.append(f"{p}: this id is already used by a different attempt")
            continue
        seen[x["id"]] = x
        if t is not None:
            times[x["id"]] = t
        out.append(x)
    return out, dups


def dispositions(attempts, scope):
    root, last = {}, {}
    for x in attempts:  # an unlinked attempt is its own operation; a linked retry replaces its chain's outcome
        root[x["id"]] = root.get(x.get("retry_of"), x["id"])
        last[root[x["id"]]] = x
    channels = {}
    for ch in scope:
        ends = [x["status"] for x in attempts if x["channel"] == ch and last[root[x["id"]]] is x]
        pending = [s for s in ends if s not in COMPLETE]
        channels[ch] = (pending[-1] if pending else "result" if "result" in ends else "empty") if ends else "unexamined"
    return channels, sorted({x["channel"] for x in attempts} - set(scope))


def cmd_coverage(a):
    plan = load_json(a.plan, "plan")
    if not isinstance(plan, dict):
        fail("the plan must be a JSON object with scope, caps and attempts")
    errs = []
    if set(plan) - {"scope", "caps", "attempts"}:
        errs.append("the plan has unknown field names; allowed are scope, caps and attempts")
    scope = check_scope(plan.get("scope"), errs, "scope")
    caps = plan.get("caps", {})
    if not isinstance(caps, dict) or set(caps) - set(CAPS) or any(type(v) is not int or v < 0 for v in caps.values()):
        errs.append("'caps' sets calls, pages, reads and retries as whole numbers")
        caps = {}
    attempts, dups = check_attempts(plan.get("attempts"), errs)
    terms = load_terms(a.private_terms)
    if errs:
        reject(errs)
    channels, outside = dispositions(attempts, scope)
    launched = [x for x in attempts if x["status"] not in ("cancelled", "unexamined")]  # task-wide; non-calls use no cap
    used = {"calls": len(launched),
            "pages": sum(x.get("kind") == "page" for x in launched),
            "reads": sum(x.get("kind") == "read" for x in launched),
            "retries": sum("retry_of" in x for x in launched)}
    problems, caps_out = [], {}
    for k, n in used.items():
        if k not in caps:
            caps_out[k] = f"{n} used, no cap set"
            problems.append(f"no cap set for {k}")
        else:
            caps_out[k] = f"{n} of {caps[k]} used" + (", exhausted" if n >= caps[k] else "")
            if n > caps[k]:
                problems.append(f"{k}: {n} used, over the cap of {caps[k]}")
    for i, x in enumerate(plan["attempts"], 1):
        q = x.get("query", "").casefold()
        hit = next((n for n, t in enumerate(terms, 1) if t.casefold() in q), None)
        if hit:
            problems.append(f"attempt {i}: query contains private term {hit} from the terms file")
    if outside:
        problems.append(f"{len(outside)} channel(s) attempted outside the declared scope")
    not_complete = sum(s not in COMPLETE for s in channels.values())
    emit({"scope_channels": len(scope), "complete": len(scope) - not_complete, "not_complete": not_complete,
          "channels": channels, "out_of_scope_channels": outside, "attempts": len(attempts),
          "duplicate_records_ignored": dups,
          "by_status": {s: n for s in STATUSES for n in [sum(x["status"] == s for x in attempts)] if n},
          "unknown_result_counts": sum(x["status"] == "result" and x.get("results") is None for x in launched),
          "caps": caps_out, "problems": problems})
    if problems:
        raise Fail(3, f"{len(problems)} problem(s); see 'problems' in the output")


# ---- store ----

def need_root(root):
    if not root or not os.path.isdir(root):
        fail("--root must name an existing folder; the helper never picks one for you")
    return root


class Lock:
    def __init__(self, root):
        self.path = os.path.join(root, LOCK)

    def __enter__(self):
        try:
            self.fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            fail(f"store is busy ({LOCK} exists); if no other run is active, delete that file and retry", 3)
        return self

    def __exit__(self, *exc):
        os.close(self.fd)
        os.unlink(self.path)


def atomic_write(path, text):
    tmp = f"{path}.{os.urandom(8).hex()}.tmp"
    try:
        f = open(tmp, "x", encoding="utf-8")  # exclusive create, so a file already using the name is never truncated
    except FileExistsError:
        fail("a temporary name in the store was already taken; nothing changed, so retry", 3)
    try:
        with f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def load_library(root):
    path = os.path.join(root, LIB)
    if not os.path.exists(path):
        return [], ""
    try:
        with open(path, encoding="utf-8") as f:
            raw = f.read()
    except UnicodeDecodeError:
        fail(f"{LIB} is damaged; restore it from a copy", 3)
    entries = []
    rows = raw.split("\n")
    if rows[-1] == "":
        rows.pop()  # one normal trailing newline; an empty file holds no records
    for n, line in enumerate(rows, 1):
        try:
            e = json.loads(line)
            good = (isinstance(e, dict) and isinstance(e.get("record"), dict) and isinstance(e.get("imported"), dict)
                    and e.get("hash") == digest(e["record"]))
        except ValueError:
            good = False
        if not good:
            fail(f"{LIB} line {n} is damaged or was edited by hand; restore that file from a copy", 3)
        entries.append(e)
    return entries, raw


def check_record(r, p, errs):
    if not isinstance(r, dict):
        errs.append(f"{p}: must be an object")
        return
    if set(r) - RECORD_FIELDS:
        errs.append(f"{p}: {len(set(r) - RECORD_FIELDS)} unknown field name(s)")
    if not (isinstance(r.get("id"), str) and ID_RE.match(r["id"])):
        errs.append(f"{p}: 'id' must be {ID_RULE}")
    kind = r.get("kind", "observation")
    if kind not in ("observation", "claim"):
        errs.append(f"{p}: 'kind' must be observation or claim")
    for k, needed, limit in (("subject", True, 200), ("text", True, 20000), ("source", kind == "observation", 200),
                             ("title", False, 300), ("url", False, 2000), ("provenance", False, 500),
                             ("origin", False, 200), ("event", False, 200)):
        if k not in r:
            if needed:
                errs.append(f"{p}: '{k}' is required")
        elif not ok_text(r[k], limit):
            errs.append(f"{p}: '{k}' must be text of 1-{limit} characters without control characters")
    if r.get("visibility", "unknown") not in VISIBILITY:
        errs.append(f"{p}: 'visibility' must be one of {', '.join(VISIBILITY)}")
    if r.get("read", "unknown") not in READS:
        errs.append(f"{p}: 'read' must be one of {', '.join(READS)}")
    dates = r.get("dates", {})
    if not isinstance(dates, dict) or set(dates) - set(CLOCKS) or any(span(v) is None for v in dates.values()):
        errs.append(f"{p}: 'dates' keys are {', '.join(CLOCKS)}; values look like 2026, 2026-10, "
                    "2026-10-20, 2026-10-20T09:00 or 2026-10-20T09:00-04:00")
    deps = r.get("depends_on", [])
    if not isinstance(deps, list) or not all(isinstance(x, str) and ID_RE.match(x) for x in deps):
        errs.append(f"{p}: 'depends_on' must be a list of record ids")
    elif kind == "claim" and not deps:
        errs.append(f"{p}: a claim needs 'depends_on'")
    if "amends" in r or "change" in r:
        if not (isinstance(r.get("amends"), str) and ID_RE.match(r["amends"])) or r.get("change") not in CHANGES:
            errs.append(f"{p}: 'amends' names an earlier record id and needs 'change' set to one of {', '.join(CHANGES)}")
        elif r["amends"] == r.get("id"):
            errs.append(f"{p}: a record cannot amend itself")


def cmd_import(a):
    root = need_root(a.root)
    if not ID_RE.match(a.batch):
        fail(f"--batch must be {ID_RULE}")
    at = z(instant(a.at, "--at")) if a.at else now_utc()
    data = load_json(a.file, "import")
    if not isinstance(data, list) or not data:
        fail("the import file must be a non-empty JSON array of records")
    errs = []
    for i, r in enumerate(data, 1):
        check_record(r, f"record {i}", errs)
    if errs:
        reject(errs)
    with Lock(root):
        entries, raw = load_library(root)
        saved = {e["record"]["id"]: e for e in entries}
        fresh, dups, conflict = {}, 0, False
        for i, r in enumerate(data, 1):
            h, rid = digest(r), r["id"]
            old = saved[rid]["hash"] if rid in saved else (digest(fresh[rid]) if rid in fresh else None)
            if old == h:
                dups += 1
            elif old is not None:
                conflict = True
                errs.append(f"record {i}: this id is already used with different content; "
                            "save the change as a new record that amends it")
            else:
                fresh[rid] = r
        known = {**{k: e["record"] for k, e in saved.items()}, **fresh}
        for i, r in enumerate(data, 1):
            refs = r.get("depends_on", []) + ([r["amends"]] if "amends" in r else [])
            if any(x not in known for x in refs):
                errs.append(f"record {i}: refers to an id that is neither saved nor in this file")
            seen, cur = set(), r
            while "amends" in cur and cur["amends"] in known:
                seen.add(cur["id"])
                cur = known[cur["amends"]]
                if cur["id"] in seen:
                    errs.append(f"record {i}: its amendment chain loops")
                    break
        if errs:
            reject(errs, 3 if conflict else 2)
        lines = "".join(canon({"record": r, "hash": digest(r), "imported": {"at": at, "batch": a.batch}}) + "\n"
                        for r in fresh.values())
        if lines:
            atomic_write(os.path.join(root, LIB), raw + lines)
    emit({"added": len(fresh), "duplicates": dups, "records_total": len(entries) + len(fresh), "batch": a.batch})


def cmd_search(a):
    entries, _ = load_library(need_root(a.root))
    start = end = None
    if a.clock or a.start or a.end:
        if not (a.clock and a.start and a.end):
            fail("a time search needs --clock, --start and --end together")
        start, end = instant(a.start, "--start"), instant(a.end, "--end")
        if end <= start:
            fail("--end must be later than --start")
    later = {}
    for e in entries:
        if "amends" in e["record"]:
            later.setdefault(e["record"]["amends"], []).append(e["record"]["id"])
    found, undated = [], 0
    for e in entries:
        r = e["record"]
        hay = (r.get("title", "") + "\n" + r["text"]).casefold()
        if ((a.subject and a.subject.casefold() not in r["subject"].casefold())
                or (a.source and a.source.casefold() != r.get("source", "").casefold())
                or (a.text and a.text.casefold() not in hay)
                or (a.visibility and r.get("visibility", "unknown") != a.visibility)):
            continue
        place = None
        if a.clock:
            value = r.get("dates", {}).get(a.clock)
            if value is None:
                undated += 1
                continue
            place = placement(span(value), start, end)
            if place == "out":
                continue
        found.append((r, place))
    obs = [r for r, _ in found if r.get("kind", "observation") == "observation"]
    emit({"matched": len(found), "undated_excluded": undated,
          "distinct_origins": len({r["origin"] for r in obs if "origin" in r}),
          "no_origin": sum("origin" not in r for r in obs),
          "distinct_events": len({r["event"] for r in obs if "event" in r}),
          "no_event": sum("event" not in r for r in obs),
          "records": [{"id": r["id"], "kind": r.get("kind", "observation"), "time": place,
                       "subject": r["subject"], "source": r.get("source"), "title": r.get("title"),
                       "visibility": r.get("visibility", "unknown"), "read": r.get("read", "unknown"),
                       "dates": r.get("dates", {}), "amends": r.get("amends"), "change": r.get("change"),
                       "superseded_by": later.get(r["id"], [])} for r, place in found]})


# ---- watch state ----

def load_watch(root):
    path = os.path.join(root, WATCH)
    if not os.path.exists(path):
        return {"version": 1, "topics": {}}
    st = load_json(path, "watch state")
    if not (isinstance(st, dict) and st.get("version") == 1 and isinstance(st.get("topics"), dict)):
        fail(f"{WATCH} is not a state file written by this helper; restore it from a copy", 3)
    return st


def check_spec(spec):
    if not isinstance(spec, dict):
        fail("the topic spec must be a JSON object")
    errs = []
    if set(spec) - {"subject", "channels", "window", "notes"}:
        errs.append("the spec has unknown field names; allowed are subject, channels, window and notes")
    if not ok_text(spec.get("subject"), 200):
        errs.append("'subject' is required text")
    check_scope(spec.get("channels"), errs, "channels")
    w = spec.get("window")
    if not isinstance(w, dict) or w.get("mode") not in ("rolling", "fixed"):
        errs.append("'window' needs mode rolling or fixed")
    elif w["mode"] == "rolling":
        if set(w) != {"mode", "days"} or type(w.get("days")) is not int or not 1 <= w["days"] <= 3660:
            errs.append("a rolling window is {\"mode\": \"rolling\", \"days\": N} with N from 1 to 3660")
    elif set(w) != {"mode", "start", "end"}:
        errs.append("a fixed window is {\"mode\": \"fixed\", \"start\": INSTANT, \"end\": INSTANT}")
    else:
        try:
            if instant(w["end"], "window end") <= instant(w["start"], "window start"):
                errs.append("the fixed window end must be later than its start")
        except Fail as e:
            errs.append(str(e))
    if "notes" in spec and not ok_text(spec["notes"], 1000):
        errs.append("'notes' must be text of up to 1000 characters")
    if errs:
        reject(errs)
    return spec


def build_snapshot(raw, spec, spec_hash, after=None):
    if not isinstance(raw, dict):
        fail("the snapshot must be a JSON object")
    errs = []
    if set(raw) - {"as_of", "window", "attempts", "metrics"}:
        errs.append("the snapshot has unknown field names; allowed are as_of, window, attempts and metrics")
    as_of = instant(raw.get("as_of"), "snapshot as_of")
    w = raw.get("window")
    if not isinstance(w, dict):
        fail("snapshot window must be an object with start and end")
    start, end = instant(w.get("start"), "window start"), instant(w.get("end"), "window end")
    sw = spec["window"]
    if sw["mode"] == "rolling":
        if end != as_of or end - start != timedelta(days=sw["days"]):
            fail(f"this rolling topic needs a window of {sw['days']} elapsed days ending at as_of")
    elif (start, end) != (instant(sw["start"], "start"), instant(sw["end"], "end")):
        fail("this fixed topic needs exactly its saved window")
    if after and z(as_of) <= after:
        fail(f"stale snapshot: as_of must be later than the stored {after}; nothing changed", 3)
    attempts, _ = check_attempts(raw.get("attempts"), errs, as_of, after and instant(after, "stored as_of"))
    metrics, m_raw = {}, raw.get("metrics", {})
    if not isinstance(m_raw, dict):
        errs.append("'metrics' must be an object")
    else:
        for n, (name, m) in enumerate(m_raw.items(), 1):
            if (ID_RE.match(name) and isinstance(m, dict) and set(m) <= {"value", "unit", "denominator", "channel"}
                    and number(m.get("value")) and ok_text(m.get("unit"), 100)
                    and (m.get("denominator") is None or number(m["denominator"]))
                    and m.get("channel") in spec["channels"]):
                metrics[name] = {"value": m["value"], "unit": m["unit"],
                                 "denominator": m.get("denominator"), "channel": m["channel"]}
            else:
                errs.append(f"metric {n}: needs a name ({ID_RULE}), a numeric value, a unit, "
                            "a topic channel and an optional numeric denominator")
    if errs:
        reject(errs)
    channels, outside = dispositions(attempts, spec["channels"])
    return {"as_of": z(as_of), "window": {"start": z(start), "end": z(end)}, "spec_hash": spec_hash,
            "complete": not outside and all(s in COMPLETE for s in channels.values()),
            "channels": channels, "out_of_scope": outside, "metrics": metrics, "attempts": len(attempts),
            "purposes": {c: sorted({x["purpose"] for x in attempts if x["channel"] == c}) for c in spec["channels"]}}


def compare(base, snap, spec):
    if base is None:
        return {"overall": "no baseline", "reasons": ["no earlier complete snapshot to compare with"]}
    if base["spec_hash"] != snap["spec_hash"]:
        return {"overall": "not comparable", "reasons": ["topic scope changed since the baseline"]}
    reasons = []
    if not snap["complete"]:
        missing = sum(s not in COMPLETE for s in snap["channels"].values())
        reasons.append(f"new snapshot incomplete: {missing} of {len(snap['channels'])} channels not complete")
    if snap["out_of_scope"]:
        reasons.append(f"{len(snap['out_of_scope'])} channel(s) attempted outside the topic scope")
    if base.get("purposes") != snap["purposes"]:
        reasons.append("channel purposes changed since the baseline")
    if spec["window"]["mode"] == "rolling":
        moved = hours(instant(snap["window"]["end"], "end") - instant(base["window"]["end"], "end"))
        window = f"rolling window moved {moved} h"
    else:
        window = "same fixed window"
    changes, sampled = {}, {}  # empty<->result on a channel complete both times with the same purposes is what the sample returned, not coverage
    for c, s in snap["channels"].items():
        b = base["channels"].get(c)
        if b == s:
            continue
        if b in COMPLETE and s in COMPLETE and base.get("purposes", {}).get(c) == snap.get("purposes", {}).get(c):
            sampled[c] = [b, s]
        else:
            changes[c] = [b, s]
    slices = {}
    for name in sorted(set(base["metrics"]) | set(snap["metrics"])):
        b, s = base["metrics"].get(name), snap["metrics"].get(name)
        if b is None or s is None:
            why = "present in only one snapshot"
        elif (b["channel"], b["unit"]) != (s["channel"], s["unit"]):
            why = "channel or unit differs"
        elif b["denominator"] != s["denominator"]:
            why = "denominator differs"
        elif base.get("purposes", {}).get(s["channel"]) != snap["purposes"].get(s["channel"]):
            why = "channel purposes differ"
        elif base["channels"].get(s["channel"]) not in COMPLETE or snap["channels"].get(s["channel"]) not in COMPLETE:
            why = "channel not complete in both snapshots"
        else:
            d = s["value"] - b["value"]
            slices[name] = {"comparable": True, "before": b["value"], "after": s["value"],
                            "change": d if isinstance(d, int) else round(d, 6),
                            "unit": s["unit"], "denominator": s["denominator"]}
            continue
        slices[name] = {"comparable": False, "reason": why}
    if any(not v["comparable"] for v in slices.values()):
        reasons.append("some measures are not comparable")
    return {"overall": "not comparable" if reasons else "comparable", "reasons": reasons,
            "window": window, "coverage_changes": changes, "sampled_result_changes": sampled, "slices": slices}


def refresh(t, raw):
    if t["state"] != "active":
        fail(f"the topic is {t['state']}; resume it before refreshing", 3)
    stored = [s["as_of"] for s in (t["baseline"], t["last_attempt"]) if s]
    snap = build_snapshot(raw, t["spec"], t["spec_hash"], max(stored) if stored else None)
    delta = compare(t["baseline"], snap, t["spec"])
    # an incomparable complete run never replaces a same-spec baseline; a first or post-edit baseline may be set
    if snap["complete"] and (delta["overall"] != "not comparable" or t["baseline"]["spec_hash"] != snap["spec_hash"]):
        outcome = "replaced" if t["baseline"] else "set"
        t["previous"], t["baseline"] = t["baseline"], snap
    else:
        outcome = "kept" if t["baseline"] else "none"
    t["last_attempt"] = snap
    return {"state": t["state"], "complete": snap["complete"], "baseline": outcome,
            "channels": snap["channels"], "out_of_scope": snap["out_of_scope"], "delta": delta}


def cmd_watch(a):
    root = need_root(a.root)
    if a.action == "list":
        topics = load_watch(root)["topics"]
        emit({"topics": [{"topic": k, "state": t["state"], "rev": t["rev"]} for k, t in sorted(topics.items())],
              "schedule": NO_SCHEDULE})
        return
    if not (a.topic and ID_RE.match(a.topic)):
        fail(f"--topic must be {ID_RULE}")
    if a.action == "show":
        t = load_watch(root)["topics"].get(a.topic)
        if t is None:
            fail("no saved topic with that name")
        emit({"topic": a.topic, "schedule": NO_SCHEDULE, **t})
        return
    if a.expect_rev is None:
        fail("--expect-rev is required for changes; read the current rev with watch show")
    at = z(instant(a.at, "--at")) if a.at else now_utc()
    spec = raw = None
    if a.action == "set":
        if not a.spec:
            fail("watch set needs --spec")
        spec = check_spec(load_json(a.spec, "spec"))
    if a.action == "refresh":
        if not a.snapshot:
            fail("watch refresh needs --snapshot")
        raw = load_json(a.snapshot, "snapshot")
    with Lock(root):
        st = load_watch(root)
        t = st["topics"].get(a.topic)
        if t is None and a.action != "set":
            fail("no saved topic with that name")
        rev = t["rev"] if t else 0
        if a.expect_rev != rev:
            fail(f"stale revision: the topic is at rev {rev}, not {a.expect_rev}; nothing changed", 3)
        out = {"topic": a.topic, "rev": rev + 1}
        if a.action == "set":
            h = digest(spec)[:16]
            if t is None:
                t = st["topics"][a.topic] = {"rev": 0, "state": "active", "spec": spec, "spec_hash": h,
                                             "baseline": None, "previous": None, "last_attempt": None,
                                             "history": []}
            elif t["state"] == "archived":
                fail("the topic is archived; restore it before editing", 3)
            elif t["spec_hash"] == h:
                emit({"topic": a.topic, "rev": rev, "state": t["state"], "unchanged": True})
                return
            else:
                t["spec"], t["spec_hash"] = spec, h
            out.update(state=t["state"], schedule=NO_SCHEDULE)
            note = {"spec_hash": h}
        elif a.action == "refresh":
            out.update(refresh(t, raw))
            note = {"as_of": t["last_attempt"]["as_of"], "baseline": out["baseline"]}
        else:
            allowed, target = TRANSITIONS[a.action]
            if t["state"] not in allowed:
                fail(f"cannot {a.action} a topic that is {t['state']}", 3)
            t["state"] = out["state"] = target
            note = {}
        t["rev"] = rev + 1
        t["history"].append({"rev": rev + 1, "action": a.action, "at": at, **note})
        atomic_write(os.path.join(root, WATCH), json.dumps(st, indent=2, ensure_ascii=False) + "\n")
    emit(out)


# ---- exports ----

def publishable(recs):
    """Ids whose whole amendment family is public and whose dependencies are publishable. Missing or cyclic fails closed."""
    def family(i):
        seen = set()
        while i in recs and "amends" in recs[i] and i not in seen:
            seen.add(i)
            i = recs[i]["amends"]
        return i
    members, memo = {}, {}
    for i in recs:
        members.setdefault(family(i), []).append(i)

    def fit(f, path):
        if f in memo:
            return memo[f]
        if f in path or f not in recs:
            return False
        group = members.get(f, [f])
        memo[f] = all(recs[m].get("visibility") == "public" for m in group) and all(
            fit(family(d), path | {f}) for m in group for d in recs[m].get("depends_on", []))
        return memo[f]
    return {i for i in recs if fit(family(i), frozenset())}


def md_text(s):
    s = html.escape(" ".join(str(s).split()), quote=False)
    return s.replace("[", "&#91;").replace("]", "&#93;")


def forms(s):
    out = set()
    for x in (s, " ".join(s.split())):
        out.update({x, html.escape(x, quote=False), html.escape(x), json.dumps(x, ensure_ascii=False)[1:-1], md_text(x)})
    return {x for x in out if x}


def facts(v):
    f = [f"id {v['id']}", v.get("kind", "observation"), f"visibility {v.get('visibility', 'unknown')}",
         f"read {v.get('read', 'unknown')}"]
    if "source" in v:
        f.append(f"source {v['source']}")
    f += [f"{k} {d}" for k, d in v.get("dates", {}).items()]
    for k in ("origin", "event"):
        if k in v:
            f.append(f"{k} {v[k]}")
    if "amends" in v:
        f.append(f"{v['change']} of {v['amends']}")
    if v["superseded_by"]:
        f.append("amended by " + " ".join(v["superseded_by"]))
    if v.get("depends_on"):
        f.append("depends on " + " ".join(v["depends_on"]))
    if "provenance" in v:
        f.append(f"provenance {v['provenance']}")
    return f


def render_md(pairs, meta):
    out = ["# last30days export", "",
           f"Projection: {meta['projection']}. Generated {meta['generated']}. Records: {len(pairs)}.", ""]
    for _, v in pairs:
        out += [f"## {md_text(v.get('title') or v['id'])}", "", "- " + md_text("; ".join(facts(v))), "",
                "> " + md_text(v["text"]), ""]
    return "\n".join(out)


def render_json(pairs, meta):
    return json.dumps({**meta, "records": [v for _, v in pairs]}, indent=2, ensure_ascii=False) + "\n"


HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>last30days export</title>
<style>body{{font-family:sans-serif;margin:1.5rem}}table{{border-collapse:collapse}}td,th{{border:1px solid #999;padding:.3rem;vertical-align:top;text-align:left}}</style>
</head>
<body>
<h1>last30days export</h1>
<p>Projection: {projection}. Generated {generated}. Records: {count}.</p>
<p><input id="q" type="search" placeholder="Filter" aria-label="Filter records"></p>
<table id="t">
<thead><tr><th>Title</th><th>Facts</th><th>Text</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
<script>
document.getElementById("q").addEventListener("input", function (e) {{
  var q = e.target.value.toLowerCase();
  document.querySelectorAll("#t tbody tr").forEach(function (r) {{
    r.hidden = r.textContent.toLowerCase().indexOf(q) < 0;
  }});
}});
</script>
</body>
</html>
"""


def web_url(v):
    u = v.get("url", "")
    return u if u.startswith(("https://", "http://")) else None


def render_html(pairs, meta):
    rows = []
    for _, v in pairs:
        title = html.escape(v.get("title") or v["id"])
        if web_url(v):
            title = f'<a href="{html.escape(web_url(v))}" rel="noreferrer">{title}</a>'
        rows.append(f"<tr><td>{title}</td><td>{html.escape('; '.join(facts(v)))}</td>"
                    f"<td>{html.escape(v['text'])}</td></tr>")
    return HTML_PAGE.format(projection=meta["projection"], generated=meta["generated"],
                            count=len(pairs), rows="\n".join(rows))


def render_atom(pairs, meta):
    feed = ET.Element("feed", {"xmlns": "http://www.w3.org/2005/Atom"})
    ET.SubElement(feed, "title").text = "last30days export"
    ET.SubElement(feed, "id").text = "urn:last30days:feed:" + digest([v["id"] for _, v in pairs])[:32]
    ET.SubElement(feed, "updated").text = meta["generated"]
    ET.SubElement(ET.SubElement(feed, "author"), "name").text = "last30days"
    for e, v in pairs:
        entry = ET.SubElement(feed, "entry")
        ET.SubElement(entry, "title").text = v.get("title") or v["id"]
        ET.SubElement(entry, "id").text = "urn:last30days:entry:" + e["hash"][:32]
        ET.SubElement(entry, "updated").text = e["imported"]["at"]
        if web_url(v):
            ET.SubElement(entry, "link", {"rel": "alternate", "href": web_url(v)})
        ET.SubElement(entry, "summary").text = "; ".join(facts(v))
        ET.SubElement(entry, "content", {"type": "text"}).text = v["text"]
    return '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(feed, encoding="unicode") + "\n"


RENDER = {"md": render_md, "json": render_json, "html": render_html, "atom": render_atom}


def write_new(out, text, canaries, terms):
    folder = os.path.dirname(os.path.abspath(out))
    if not os.path.isdir(folder):
        fail("the --out folder does not exist")
    if os.path.lexists(out):
        fail("the --out file already exists; choose a new name", 3)
    tmp = os.path.join(folder, f".last30days-{os.urandom(8).hex()}.tmp")
    try:
        f = open(tmp, "x", encoding="utf-8")  # exclusive create; a file already using the name is left untouched
    except FileExistsError:
        fail("a temporary name in the --out folder was already taken; nothing was written or removed, so retry", 3)
    try:
        with f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        with open(tmp, encoding="utf-8") as f:
            saved = f.read()
        low = saved.casefold()
        found = sum(any(x in saved for x in forms(c)) for c in canaries)
        found += sum(any(x.casefold() in low for x in forms(t)) for t in terms)
        if found:
            fail(f"export refused: the output would contain {found} value(s) from excluded records "
                 "or private terms; nothing was written", 3)
        try:
            os.link(tmp, out)
        except FileExistsError:
            fail("the --out file already exists; choose a new name", 3)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def cmd_export(a):
    root = need_root(a.root)
    generated = z(instant(a.at, "--at")) if a.at else now_utc()
    terms = [] if a.include_private else load_terms(a.private_terms)
    entries, _ = load_library(root)
    recs = {e["record"]["id"]: e["record"] for e in entries}
    ok = set(recs) if a.include_private else publishable(recs)
    kids = {}
    for r in recs.values():
        if "amends" in r:
            kids.setdefault(r["amends"], []).append(r["id"])
    if a.ids is not None:
        chosen = [x.strip() for x in a.ids.split(",")]
        if not all(chosen):
            fail("--ids must be comma-separated record ids with no empty entries; nothing was written")
        missing = sum(x not in recs for x in chosen)
        if missing:
            fail(f"{missing} selected id(s) are not in the library")
        blocked = sum(x not in ok for x in chosen)
        if blocked:
            fail(f"{blocked} selected record(s) cannot appear in a public export because they or something they "
                 "depend on is restricted, unknown, missing or corrected privately; nothing was written", 3)
        selected, todo = set(), list(chosen)
        while todo:
            x = todo.pop()
            if x not in selected:
                selected.add(x)
                todo += kids.get(x, [])
        unshown = 0
        for x in selected:
            seen, todo = set(), list(recs[x].get("depends_on", []))
            while todo:
                d = todo.pop()
                if d not in seen:
                    seen.add(d)
                    todo += recs[d].get("depends_on", []) if d in recs else []
            # amended or missing support must travel with the claim, or the claim would read as current
            if seen - selected and any(d not in recs or d in kids for d in seen):
                unshown += 1
        if unshown:
            fail(f"{unshown} selected record(s) rest on support that was later corrected, withdrawn, updated or "
                 "removed, or is missing; add every record they depend on to --ids or export without --ids; "
                 "nothing was written", 3)
    else:
        selected = set(ok)
    if not selected:
        fail("nothing to export: no saved record fits this projection", 3)
    later = {k: [x for x in v if x in selected] for k, v in kids.items()}
    pairs = []
    for e in entries:
        r = e["record"]
        if r["id"] in selected:
            v = {k: r[k] for k in SHOWN if k in r}
            v["superseded_by"] = later.get(r["id"], [])
            if a.include_private:
                if "provenance" in r:
                    v["provenance"] = r["provenance"]
                v["imported"] = e["imported"]
            pairs.append((e, v))
    canaries = []
    if not a.include_private:
        for i, r in recs.items():
            if i not in ok:
                values = [r[k] for k in ("id", "title", "text", "url", "provenance") if k in r]
                canaries += values + [m for s in values for m in EMAIL_RE.findall(s) + URL_RE.findall(s)]
        canaries = [c for c in set(canaries) if len(c) >= 4]
    meta = {"projection": "private" if a.include_private else "public", "generated": generated}
    write_new(a.out, RENDER[a.format](pairs, meta), canaries, terms)
    emit({"written": os.path.basename(a.out), "format": a.format, "projection": meta["projection"],
          "records": len(pairs), "not_included": len(recs) - len(pairs),
          "check": "saved file reread; private projection, nothing withheld" if a.include_private
          else "saved file reread; no text from excluded records or private terms found"})


# ---- command line ----

def build_parser():
    p = argparse.ArgumentParser(prog="last30days.py", description=(
        "Offline helper for last30days: time windows, attempt coverage, a local library, "
        "saved topics and exports. Interface: references/local.md."))
    sub = p.add_subparsers(dest="command", required=True, metavar="command")

    w = sub.add_parser("window", help="exact local and UTC bounds for an elapsed or calendar window")
    w.add_argument("--as-of", help="end instant: 2026-11-14T10:00 with --zone, or with an offset")
    w.add_argument("--zone", help="IANA zone such as America/New_York")
    w.add_argument("--days", type=int, help="elapsed days ending at --as-of (default 30)")
    w.add_argument("--dates", nargs=2, metavar=("FIRST", "LAST"), help="whole local dates, both included")
    w.set_defaults(func=cmd_window)

    c = sub.add_parser("coverage", help="dispositions, unknowns, caps and private-term checks for attempts")
    c.add_argument("--plan", required=True, help="JSON file with scope, caps and attempts")
    c.add_argument("--private-terms", help="text file, one private term per line")
    c.set_defaults(func=cmd_coverage)

    i = sub.add_parser("import", help="save records into an append-only library")
    i.add_argument("--root", required=True, help="existing folder that holds the store")
    i.add_argument("--file", required=True, help="JSON array of records")
    i.add_argument("--batch", default="manual", help="label kept as import provenance")
    i.add_argument("--at", help="import instant (default: now, UTC)")
    i.set_defaults(func=cmd_import)

    s = sub.add_parser("search", help="search saved records by subject, source, text, visibility and time")
    s.add_argument("--root", required=True)
    s.add_argument("--subject", help="case-insensitive part of the subject")
    s.add_argument("--source", help="exact source, case-insensitive")
    s.add_argument("--text", help="case-insensitive part of title or text")
    s.add_argument("--visibility", choices=VISIBILITY)
    s.add_argument("--clock", choices=CLOCKS, help="which date to test against --start and --end")
    s.add_argument("--start", help="inclusive UTC or offset instant")
    s.add_argument("--end", help="exclusive UTC or offset instant")
    s.set_defaults(func=cmd_search)

    t = sub.add_parser("watch", help="saved topics: set, show, list, pause, resume, archive, restore, refresh")
    t.add_argument("action", choices=("set", "show", "list", "pause", "resume", "archive", "restore", "refresh"))
    t.add_argument("--root", required=True)
    t.add_argument("--topic", help="topic name")
    t.add_argument("--spec", help="topic spec JSON (set)")
    t.add_argument("--snapshot", help="snapshot JSON (refresh)")
    t.add_argument("--expect-rev", type=int, help="current rev from watch show; 0 for a new topic")
    t.add_argument("--at", help="instant recorded in history (default: now, UTC)")
    t.set_defaults(func=cmd_watch)

    e = sub.add_parser("export", help="write a new Markdown, JSON, HTML or Atom file from the library")
    e.add_argument("--root", required=True)
    e.add_argument("--format", required=True, choices=tuple(RENDER))
    e.add_argument("--out", required=True, help="new file; an existing file is never replaced")
    e.add_argument("--ids", help="comma-separated record ids; their amendments come along")
    e.add_argument("--include-private", action="store_true", help="local private projection of every selected record")
    e.add_argument("--private-terms", help="text file of terms that must not appear in a public export")
    e.add_argument("--at", help="generated instant (default: now, UTC)")
    e.set_defaults(func=cmd_export)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except Fail as e:
        print(f"last30days: {e}", file=sys.stderr)
        return e.code
    except KeyboardInterrupt:
        return 130
    except Exception as e:  # bounded message instead of a traceback
        print(f"last30days: unexpected {type(e).__name__}; nothing further is shown", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
