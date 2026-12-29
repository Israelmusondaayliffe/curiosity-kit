#!/usr/bin/env python3
"""Offline trial checker for Model Prompt Lab.

  trials.py schema                                 print the formats and a minimal valid plan
  trials.py freeze PLAN [--now TIME] [--out FILE]  freeze a plan into a manifest
  trials.py check MANIFEST RECEIPTS [--out FILE]   verify receipts, then pick, tie or withhold

Inputs are only read. Output goes to stdout, or to --out, which must name a
file that does not exist yet. No network, no credentials, standard library
only, Python 3.9 or newer. A clean check shows that the files agree with each
other. It cannot show that a run was authorized or that a backend was real,
and hashes catch edits, not someone who recomputes them.
"""

import argparse
import hashlib
import json
import math
import re
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

PLAN_FORMAT = "model-prompt-lab/plan-1"
MANIFEST_FORMAT = "model-prompt-lab/manifest-1"
PLAN_FIELDS = ("format", "title", "prompt", "seed", "fixed", "arms", "cases", "scoring", "budget")
ARM_FIELDS = ("id", "model", "version", "effort", "seat")
CASE_FIELDS = ("id", "group", "input", "protected", "forbidden")
MANIFEST_FIELDS = ("format", "frozen_at", "plan", "plan_sha256", "prompt_sha256",
                   "assignments", "manifest_sha256")
RECEIPT_FIELDS = ("manifest_sha256", "assignment", "attempt", "origin", "backend",
                  "model_version", "effort", "started", "ended", "status", "output",
                  "output_sha256", "quality", "grader", "cost_usd")
STATUSES = ("completed", "refused", "truncated", "timeout", "unavailable", "unknown")
RETRYABLE = ("truncated", "timeout", "unavailable")
FIXABLE = ("effort", "seat", "model")
TIE_RULES = ("report", "lower-cost")
COUNT_LIMIT = 10 ** 5  # shortcut: larger unresolved products get bounds only, add a closed form if counts are needed there

# Example arms only. Use observed model and client identities for a real trial.
MINIMAL_PLAN = {
    "format": PLAN_FORMAT,
    "title": "Harbour notice summary",
    "prompt": "Summarise the harbour notice for a skipper in two lines. Copy every berth code exactly.",
    "seed": 7,
    "fixed": ["effort"],
    "arms": [
        {"id": "a", "model": "example-a-v1", "version": "example-a-v1",
         "effort": "high", "seat": "example A chat without tools"},
        {"id": "b", "model": "example-b-v1", "version": "example-b-v1",
         "effort": "high", "seat": "example B chat without tools"},
    ],
    "cases": [
        {"id": "n1", "group": "notices", "input": "Berth Q-7b closed 06:00 to 09:30 for dredging.",
         "protected": ["Q-7b"], "forbidden": []},
    ],
    "scoring": {"tie": "report"},
    "budget": {"max_attempts": 1, "max_cost_usd": 2, "retry_on": []},
}

RECEIPT_SHAPE = {
    # assignment, backend, model_version and effort are filled from the first frozen assignment
    "manifest_sha256": "copy from the manifest", "assignment": None, "attempt": 1,
    "origin": "live", "backend": None,
    "model_version": None, "effort": None,
    "started": "2026-12-26T14:02:11+00:00", "ended": "2026-12-26T14:02:40+00:00",
    "status": "completed", "output": "Berth Q-7b closed 06:00 to 09:30 (dredging).",
    "output_sha256": None, "quality": "pass", "grader": "harbour office reviewer", "cost_usd": 0.04,
}

SCHEMA = """\
Model Prompt Lab trial formats. Every listed field is required and no other
field is accepted. "text" means non-empty text. null only where stated.

PLAN, one JSON file, written before any result exists
  format       "model-prompt-lab/plan-1"
  title        text
  prompt       text, the exact prompt every arm receives
  seed         whole number >= 0, fixes the run order
  fixed        list of arm fields held equal across arms: "effort", "seat", "model"
  arms         list of 2 or more {id, model, version, effort, seat}, all text;
               version and seat are what the host showed when you looked;
               seat names the host, its version and the tools offered
  cases        list of 1 or more {id, group, input, protected, forbidden}
               protected: list of text a passing output must contain exactly
               forbidden: list of text no output may contain
  scoring      {"tie": "report" or "lower-cost"}
  budget       {"max_attempts": whole number 1 to 100 per assignment,
                "max_cost_usd": money for the whole comparison, verification included,
                "retry_on": list drawn from "timeout", "unavailable", "truncated"}

MONEY is a JSON number of US dollars from 0 to 1e15 written as digits with at
most 6 decimal places and no exponent, such as 2, 0.8 or 0.040000. check reads
it exactly in millionths of a dollar and refuses finer precision, never rounding it.

MANIFEST is produced by freeze. check refuses a manifest edited afterwards.

RECEIPTS, JSON Lines, one attempt per line, appended as each attempt ends
  manifest_sha256  text, copied from the manifest the run used
  assignment       text, an assignment id from the manifest
  attempt          whole number >= 1, counted per assignment
  origin           "live" or "simulated"
  backend          text, the seat that ran it as observed, tools included;
                   must equal the arm's seat exactly
  model_version    text, equal to the arm's version
  effort           text, equal to the arm's effort
  started          ISO 8601 time with zone, after the manifest's frozen_at
  ended            ISO 8601 time with zone, or null when the end was not seen;
                   the next attempt of the assignment must start at or after it
  status           "completed", "refused", "truncated", "timeout",
                   "unavailable" or "unknown"
  output           the full returned text, or null
  output_sha256    sha256 hex of the output's UTF-8 bytes, or null
  quality          "pass", "fail" or null (ungraded); only for completed or refused
  grader           text naming who graded, null exactly when quality is null
  cost_usd         money, or null when the cost is not known

Status meanings: completed = the host confirmed the full answer arrived, and a
completed line with no output or no end time counts as unknown;
refused = the model declined; terminal, never retried and never a pass: graded,
it fails even if marked pass; ungraded, it stays unresolved; truncated = output hit a limit;
timeout = the wait ended first and may hide a completed effect; unavailable = the service did not answer;
unknown = you cannot tell what happened; it is never replayed, it holds this run's
decision and next runs, and the operator reconciles it outside this run.

Minimal valid plan. Replace every value with your own observations:
"""


class Bad(Exception):
    """Input the tool refuses, with the reason."""


MICRO = 10 ** 6  # money is held as whole millionths of a dollar, so sums and comparisons are exact
MONEY_LIMIT = 10 ** 15 * MICRO
MONEY_TEXT = re.compile(r"(\d{1,16})(?:\.(\d{1,6}))?")


def micro(value):
    """Exact millionths of a dollar for a JSON money value, or None when it is unsupported."""
    if type(value) is int:
        units = value * MICRO
    elif isinstance(value, float):
        found = MONEY_TEXT.fullmatch(getattr(value, "text", repr(value)))
        if not found:
            return None
        units = int(found[1]) * MICRO + int((found[2] or "").ljust(6, "0"))
    else:
        return None
    return units if 0 <= units <= MONEY_LIMIT else None


def usd(units):
    """Exact dollars for output; the Number keeps every digit a float would round."""
    sign, units = ("-", -units) if units < 0 else ("", units)
    return Number(f"{sign}{units // MICRO}.{units % MICRO:06d}")


KINDS = {
    "text": ("non-empty text", lambda v: isinstance(v, str) and v.strip() != ""),
    "count": ("a whole number of 1 or more", lambda v: type(v) is int and v >= 1),
    "attempts": ("a whole number from 1 to 100", lambda v: type(v) is int and 1 <= v <= 100),
    "seed": ("a whole number of 0 or more", lambda v: type(v) is int and v >= 0),
    "money": ("money: 0 to 1e15 dollars with at most 6 decimal places and no exponent",
              lambda v: micro(v) is not None),
    "list": ("a list", lambda v: isinstance(v, list)),
}


def show(value):
    text = repr(value)
    return text if len(text) <= 60 else text[:57] + "..."


def exact(obj, fields, where):
    if not isinstance(obj, dict):
        raise Bad(f"{where} must be an object")
    missing = sorted(set(fields) - set(obj))
    extra = sorted(set(obj) - set(fields))
    if missing:
        raise Bad(f"{where}: missing field(s) {', '.join(missing)}")
    if extra:
        raise Bad(f"{where}: unexpected field(s) {', '.join(extra)}")


def field(obj, key, kind, where, nullable=False):
    value = obj[key]
    if value is None and nullable:
        return None
    label, ok = KINDS[kind]
    if not ok(value):
        extra = " or null" if nullable else ""
        raise Bad(f"{where}: {key} must be {label}{extra}, got {show(value)}")
    return value


def unique(values, what):
    seen = set()
    for value in values:
        if value in seen:
            raise Bad(f"plan: repeated {what} {show(value)}")
        seen.add(value)


def stamp(value, where):
    if not isinstance(value, str):
        raise Bad(f"{where}: time must be text, got {show(value)}")
    text = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        raise Bad(f"{where}: not an ISO 8601 time: {show(value)}") from None
    if moment.tzinfo is None:
        raise Bad(f"{where}: time needs a zone: {show(value)}")
    return moment


def utc(value, where):
    return stamp(value, where).astimezone(timezone.utc)


def _pairs(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise Bad(f"duplicate key {key!r}")
        out[key] = value
    return out


def _constant(name):
    raise Bad(f"non-standard number {name}")


class Number(float):
    """A JSON fraction that keeps its source text so money is read and written exactly, never via binary float."""

    DIGITS = re.compile(r"(-?)([0-9]+)\.([0-9]+)")

    def __new__(cls, text):
        value = super().__new__(cls, text)
        value.text = text
        return value

    def digits(self):
        """The source digits with trailing fraction zeros dropped, so equal amounts write and hash alike."""
        found = self.DIGITS.fullmatch(self.text)
        if not found:
            return self.text
        sign, whole, part = found.groups()
        return f"{sign}{whole}.{part.rstrip('0') or '0'}"


def _float(text):
    value = Number(text)
    if not math.isfinite(value):
        raise Bad(f"number out of range {text}")
    return value


def parse_json(text, where):
    try:
        return json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant,
                          parse_float=_float)
    except Bad as exc:
        raise Bad(f"{where}: {exc}") from None
    except (ValueError, RecursionError) as exc:
        raise Bad(f"{where}: not valid JSON ({exc})") from None


def dump(obj, indent=None, sort=False, level=1):
    """json.dumps output with ASCII escapes, except a parsed Number writes its exact decimal digits."""
    if isinstance(obj, Number):
        return obj.digits()
    if not isinstance(obj, (dict, list, tuple)) or not obj:
        return json.dumps(obj, ensure_ascii=True)
    pad, end = ("", "") if indent is None else ("\n" + " " * indent * level, "\n" + " " * indent * (level - 1))
    colon = ":" if indent is None else ": "
    if isinstance(obj, dict):
        items = sorted(obj.items(), key=lambda kv: kv[0]) if sort else obj.items()
        parts = [json.dumps(k, ensure_ascii=True) + colon + dump(v, indent, sort, level + 1) for k, v in items]
        return "{" + pad + ("," + pad).join(parts) + end + "}"
    return "[" + pad + ("," + pad).join(dump(v, indent, sort, level + 1) for v in obj) + end + "]"


def canon(obj):
    try:
        return dump(obj, sort=True)
    except RecursionError:
        raise Bad("nested too deeply to hash") from None


def canon_sha(obj):
    return hashlib.sha256(canon(obj).encode("ascii")).hexdigest()


def text_sha(text):
    try:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()
    except UnicodeEncodeError:
        raise Bad("text holds characters that are not valid UTF-8") from None


def ratio(part, whole):
    return round(part / whole, 4) if whole else None


def check_plan(plan):
    exact(plan, PLAN_FIELDS, "plan")
    if plan["format"] != PLAN_FORMAT:
        raise Bad(f"plan: format must be {PLAN_FORMAT!r}")
    field(plan, "title", "text", "plan")
    field(plan, "prompt", "text", "plan")
    field(plan, "seed", "seed", "plan")
    fixed = field(plan, "fixed", "list", "plan")
    if (not fixed or not all(isinstance(x, str) and x in FIXABLE for x in fixed)
            or len(set(fixed)) != len(fixed)):
        raise Bad(f"plan: fixed must list one or more of {', '.join(FIXABLE)} without repeats")
    arms = field(plan, "arms", "list", "plan")
    if len(arms) < 2:
        raise Bad("plan: arms needs at least two entries")
    for i, arm in enumerate(arms):
        where = f"plan.arms[{i}]"
        exact(arm, ARM_FIELDS, where)
        for key in ARM_FIELDS:
            field(arm, key, "text", where)
    unique([arm["id"] for arm in arms], "arm id")
    for key in fixed:
        values = sorted({arm[key] for arm in arms})
        if len(values) > 1:
            raise Bad(f"plan: {key} is fixed but differs across arms: {', '.join(values)}")
    unique([(a["model"], a["version"], a["effort"], a["seat"]) for a in arms], "arm definition")
    cases = field(plan, "cases", "list", "plan")
    if not cases:
        raise Bad("plan: cases needs at least one entry")
    for i, case in enumerate(cases):
        where = f"plan.cases[{i}]"
        exact(case, CASE_FIELDS, where)
        for key in ("id", "group", "input"):
            field(case, key, "text", where)
        for key in ("protected", "forbidden"):
            for j, item in enumerate(field(case, key, "list", where)):
                if not KINDS["text"][1](item):
                    raise Bad(f"{where}.{key}[{j}] must be non-empty text, got {show(item)}")
        clash = [f for f in case["forbidden"] for p in case["protected"] if f in p]
        if clash:
            raise Bad(f"{where}: forbidden text {show(clash[0])} sits inside protected text, "
                      "so no output could pass")
    unique([case["id"] for case in cases], "case id")
    exact(plan["scoring"], ("tie",), "plan.scoring")
    if plan["scoring"]["tie"] not in TIE_RULES:
        raise Bad(f"plan.scoring: tie must be one of {', '.join(TIE_RULES)}")
    budget = plan["budget"]
    exact(budget, ("max_attempts", "max_cost_usd", "retry_on"), "plan.budget")
    field(budget, "max_attempts", "attempts", "plan.budget")
    field(budget, "max_cost_usd", "money", "plan.budget")
    retry = field(budget, "retry_on", "list", "plan.budget")
    if not all(isinstance(x, str) and x in RETRYABLE for x in retry) or len(set(retry)) != len(retry):
        raise Bad(f"plan.budget: retry_on may only list {', '.join(RETRYABLE)}, without repeats")


def assignments(plan):
    pairs = [(case["id"], arm["id"]) for case in plan["cases"] for arm in plan["arms"]]
    pairs.sort(key=lambda pair: canon_sha([plan["seed"], pair[0], pair[1]]))
    width = max(3, len(str(len(pairs))))
    return [{"id": f"a{n:0{width}d}", "case": case, "arm": arm}
            for n, (case, arm) in enumerate(pairs, 1)]


def freeze(plan, now):
    check_plan(plan)
    body = {
        "format": MANIFEST_FORMAT,
        "frozen_at": now.isoformat(timespec="seconds"),
        "plan": plan,
        "plan_sha256": canon_sha(plan),
        "prompt_sha256": text_sha(plan["prompt"]),
        "assignments": assignments(plan),
    }
    body["manifest_sha256"] = canon_sha(body)
    return body


def open_manifest(manifest):
    exact(manifest, MANIFEST_FIELDS, "manifest")
    if manifest["format"] != MANIFEST_FORMAT:
        raise Bad(f"manifest: format must be {MANIFEST_FORMAT!r}")
    body = {key: value for key, value in manifest.items() if key != "manifest_sha256"}
    if canon_sha(body) != manifest["manifest_sha256"]:
        raise Bad("manifest: content does not match manifest_sha256, so it was edited after freezing")
    plan = manifest["plan"]
    check_plan(plan)
    if canon_sha(plan) != manifest["plan_sha256"] or text_sha(plan["prompt"]) != manifest["prompt_sha256"]:
        raise Bad("manifest: plan or prompt hash does not match")
    if manifest["assignments"] != assignments(plan):
        raise Bad("manifest: assignments do not follow from the plan")
    return utc(manifest["frozen_at"], "manifest.frozen_at")


def read_receipt(obj, manifest, arms, by_id, frozen):
    where = "receipt"
    exact(obj, RECEIPT_FIELDS, where)
    if obj["manifest_sha256"] != manifest["manifest_sha256"]:
        raise Bad("stale: manifest_sha256 is not the current manifest")
    asg = field(obj, "assignment", "text", where)
    if asg not in by_id:
        raise Bad(f"unknown assignment {show(asg)}")
    field(obj, "attempt", "count", where)
    if obj["origin"] not in ("live", "simulated"):
        raise Bad(f"origin must be live or simulated, got {show(obj['origin'])}")
    arm = arms[by_id[asg]["arm"]]
    for key, frozen_key in (("backend", "seat"), ("model_version", "version"), ("effort", "effort")):
        value = field(obj, key, "text", where)
        if value != arm[frozen_key]:
            raise Bad(f"changed target: {key} {show(value)} but the plan froze {show(arm[frozen_key])}")
    started = utc(obj["started"], "started")
    if started < frozen:
        raise Bad("stale: started before the manifest was frozen")
    ended = None if obj["ended"] is None else utc(obj["ended"], "ended")
    if ended is not None and ended < started:
        raise Bad("ended before it started")
    status = obj["status"]
    if status not in STATUSES:
        raise Bad(f"status {show(status)} is not one of {', '.join(STATUSES)}")
    output = obj["output"]
    if output is not None and not isinstance(output, str):
        raise Bad(f"output must be text or null, got {show(output)}")
    sha = field(obj, "output_sha256", "text", where, nullable=True)
    if sha is not None and output is not None and text_sha(output) != sha.lower():
        raise Bad("tampered: output does not match output_sha256")
    quality = obj["quality"]
    if quality not in (None, "pass", "fail"):
        raise Bad(f"quality must be pass, fail or null, got {show(quality)}")
    if quality is not None and status not in ("completed", "refused"):
        raise Bad(f"quality given for a {status} return")
    grader = field(obj, "grader", "text", where, nullable=True)
    if (quality is None) != (grader is None):
        raise Bad("quality and grader must both be set or both be null")
    field(obj, "cost_usd", "money", where, nullable=True)
    effective = status
    if status == "completed" and (ended is None or output is None):
        effective = "unknown"
    return {**obj, "effective": effective, "canon": canon(obj), "at": (started, ended),
            "cost_micro": None if obj["cost_usd"] is None else micro(obj["cost_usd"])}


def contract(case, rec):
    out = rec["output"]
    problems = [] if rec["effective"] == "completed" else ["refused, which is terminal and never passes"]
    if out is None:
        return problems
    if rec["effective"] == "completed":
        problems += [f"protected text missing or altered: {show(p)}"
                     for p in case["protected"] if p not in out]
    problems += [f"forbidden text present: {show(f)}" for f in case["forbidden"] if f in out]
    return problems


def disorder(chain):
    """Name the first successive attempts, in attempt order, whose real UTC times contradict."""
    for prev, rec in zip(chain, chain[1:]):
        began, ended = prev["at"]
        start = rec["at"][0]
        if start < began or (ended is not None and start < ended):
            edge = "began" if start < began else "ended"
            return f"attempt {rec['attempt']} started before attempt {prev['attempt']} {edge}"
    return None


def completions(first, second):
    (p1, _, u1), (p2, _, u2) = first, second
    if (u1 + 1) * (u2 + 1) > COUNT_LIMIT:
        return None
    ahead = tied = behind = 0
    for i in range(u1 + 1):
        for j in range(u2 + 1):
            ways = math.comb(u1, i) * math.comb(u2, j)
            diff = (p1 + i) - (p2 + j)
            if diff > 0:
                ahead += ways
            elif diff == 0:
                tied += ways
            else:
                behind += ways
    return ahead, tied, behind


def decide(stats, blockers):
    """stats maps arm to (passes, fails, unresolved) over the same cases."""
    names = list(stats)
    worst = {a: s[0] for a, s in stats.items()}
    best = {a: s[0] + s[2] for a, s in stats.items()}
    pairs = []
    for i, x in enumerate(names):
        for y in names[i + 1:]:
            counted = completions(stats[x], stats[y])
            if counted is None:
                pairs.append({"first": x, "second": y, "completions": None, "first_ahead": None,
                              "tied": None, "second_ahead": None,
                              "note": "too many unresolved cases to count; read the bounds"})
                continue
            ahead, tied, behind = counted
            pairs.append({"first": x, "second": y, "completions": ahead + tied + behind,
                          "first_ahead": ahead, "tied": tied, "second_ahead": behind})
    base = {
        "pairs": pairs,
        "ruled_out": sorted(y for y in names if any(worst[x] > best[y] for x in names if x != y)),
        "gap_to_certain_win": {x: {y: max(0, best[y] - worst[x] + 1) for y in names if y != x} for x in names},
    }
    if blockers:
        return {"result": "withhold", "arms": [], "why": "blocked: " + "; ".join(blockers), **base}
    winners = [x for x in names if all(worst[x] > best[y] for y in names if y != x)]
    if winners:
        x = winners[0]
        rival = max(best[y] for y in names if y != x)
        return {"result": "select", "arms": [x],
                "why": f"{x} has at least {worst[x]} passes in every completion and no other arm "
                       f"can reach more than {rival}", **base}
    top = max(best.values())
    tied = [x for x in names if stats[x][2] == 0 and worst[x] == top]
    if len(tied) >= 2 and all(best[y] < top for y in names if y not in tied):
        return {"result": "tie", "arms": tied,
                "why": f"{', '.join(tied)} each have exactly {top} passes and nothing unresolved", **base}
    return {"result": "withhold", "arms": [],
            "why": "the possible results overlap, so no pick survives every completion", **base}


def leader(tally):
    rates = {a: (Fraction(p, p + f) if p + f else None) for a, (p, f, _) in tally.items()}
    if not rates or any(r is None for r in rates.values()):
        return None
    top = max(rates.values())
    leaders = [a for a, r in rates.items() if r == top]
    return leaders[0] if len(leaders) == 1 else None


def held(rec, reason):
    return {"line": rec["line"], "raw": rec["raw"], "reason": reason + "; kept and excluded from the tally"}


def check(manifest, data):
    frozen = open_manifest(manifest)
    plan = manifest["plan"]
    budget = plan["budget"]
    arms = {arm["id"]: arm for arm in plan["arms"]}
    cases = {case["id"]: case for case in plan["cases"]}
    by_id = {a["id"]: a for a in manifest["assignments"]}
    invalid, quarantine, duplicates, warnings = [], [], [], []
    next_runs, reconcile, rows = [], [], []
    live, lines = {}, 0
    simulated = {a: 0 for a in arms}
    attempts = {a: 0 for a in arms}
    unrecorded = {a: 0 for a in arms}
    unknown_cost = {a: 0 for a in arms}
    cost = {a: 0 for a in arms}  # millionths of a dollar
    tally = {a: [0, 0, 0] for a in arms}
    graders = {a: set() for a in arms}
    groups = {}

    for number, chunk in enumerate(data.split(b"\n"), 1):
        chunk = chunk.rstrip(b"\r")
        if not chunk.strip():
            continue
        lines += 1
        try:
            raw = chunk.decode("utf-8")
        except UnicodeDecodeError:
            invalid.append({"line": number, "raw": chunk.decode("utf-8", "backslashreplace"),
                            "reason": "line is not UTF-8"})
            continue
        try:
            rec = read_receipt(parse_json(raw, "receipt"), manifest, arms, by_id, frozen)
        except Bad as exc:
            invalid.append({"line": number, "raw": raw, "reason": str(exc)})
            continue
        rec["line"], rec["raw"] = number, raw
        if rec["origin"] == "simulated":
            simulated[by_id[rec["assignment"]]["arm"]] += 1
        else:
            live.setdefault(rec["assignment"], []).append(rec)

    for asg in manifest["assignments"]:
        arm, case = asg["arm"], cases[asg["case"]]
        by_attempt = {}
        for rec in sorted(live.get(asg["id"], []), key=lambda r: (r["attempt"], r["line"])):
            by_attempt.setdefault(rec["attempt"], []).append(rec)
        conflict = any(len({r["canon"] for r in recs}) > 1 for recs in by_attempt.values())
        clash = None if conflict else disorder([by_attempt[n][0] for n in sorted(by_attempt)])
        history = []
        for number in sorted(by_attempt):
            recs = by_attempt[number]
            attempts[arm] += 1
            if len({r["canon"] for r in recs}) == 1 and recs[0]["cost_micro"] is not None:
                cost[arm] += recs[0]["cost_micro"]
            else:
                unknown_cost[arm] += 1
            if conflict or clash:
                why = clash or "contradictory history"
                quarantine.extend(held(r, f"{asg['id']} attempt {number}: {why}") for r in recs)
            else:
                duplicates.extend({"line": r["line"], "same_as": recs[0]["line"]} for r in recs[1:])
                history.append(recs[0])
        limit = min(max(by_attempt, default=0), budget["max_attempts"])
        gaps = sorted(set(range(1, limit + 1)) - set(by_attempt))
        unrecorded[arm] += len(gaps)
        doubt = ([f"no receipt for attempt {', '.join(map(str, gaps))}, so its effect and cost are unknown"]
                 if gaps else [])

        state, note, last, terminal, damaged = "missing", "", None, False, False
        for rec in history:
            if terminal or rec["attempt"] > budget["max_attempts"]:
                why = "arrived after a terminal outcome" if terminal else "beyond max_attempts"
                quarantine.append(held(rec, f"{asg['id']} attempt {rec['attempt']}: {why}"))
                damaged = True
                continue
            if last is not None and last["effective"] == "unknown":
                doubt.append(f"attempt {rec['attempt']} followed an unknown effect, so it is unverified")
            elif last is not None and last["at"][1] is None:
                doubt.append(f"attempt {last['attempt']} has no end time, so attempt {rec['attempt']} "
                             "may have overlapped it")
            last = rec
            eff = rec["effective"]
            terminal = eff in ("completed", "refused") or (eff in RETRYABLE and eff not in budget["retry_on"])

        if conflict or clash:
            state, note = "contradictory", clash or "two different receipts claim the same attempt"
        elif damaged:
            state, note = "quarantined", "a record arrived after a terminal outcome or beyond max_attempts"
        elif doubt:
            state, note = "reconcile", "; ".join(doubt) + "; counted as neither pass nor fail"
            reconcile.append({"assignment": asg["id"], "case": asg["case"], "arm": arm})
        elif last is None:
            next_runs.append({"assignment": asg["id"], "case": asg["case"], "arm": arm, "attempt": 1})
        else:
            eff = last["effective"]
            if eff in ("completed", "refused"):
                if last["quality"] is None:
                    state, note = "ungraded", "returned but not graded; grade it with the frozen rule"
                else:
                    graders[arm].add(last["grader"])
                    problems = contract(case, last)
                    state = "pass" if last["quality"] == "pass" and not problems else "fail"
                    note = "; ".join(problems)
                    if problems and last["quality"] == "pass":
                        note = "grader said pass, but " + note
            elif eff == "unknown":
                state = "reconcile"
                note = ("completed without an end time or output, so completion is not confirmed"
                        if last["status"] == "completed" else "effect unknown")
                note += "; the receipt stands as observed, no replay is offered, and the operator reconciles it outside this run"
                reconcile.append({"assignment": asg["id"], "case": asg["case"], "arm": arm})
            elif terminal:
                state, note = "stopped", f"{eff}; the plan allows no retry for it"
            elif last["attempt"] < budget["max_attempts"] and last["at"][1] is None:
                state, note = "reconcile", (f"{eff} with no end time, so a retry could overlap it; no retry "
                                            "is offered and the operator reconciles it outside this run")
                reconcile.append({"assignment": asg["id"], "case": asg["case"], "arm": arm})
            elif last["attempt"] < budget["max_attempts"]:
                state, note = "open", f"{eff}; the plan allows a retry"
                if eff == "timeout":
                    note += "; a timeout can hide a completed external effect, so confirm none happened first"
                next_runs.append({"assignment": asg["id"], "case": asg["case"], "arm": arm,
                                  "attempt": last["attempt"] + 1})
            else:
                state, note = "exhausted", f"{eff} on every allowed attempt"

        bucket = {"pass": 0, "fail": 1}.get(state, 2)
        tally[arm][bucket] += 1
        groups.setdefault(case["group"], {a: [0, 0, 0] for a in arms})[arm][bucket] += 1
        rows.append({"assignment": asg["id"], "case": asg["case"], "arm": arm, "group": case["group"],
                     "state": state, "attempts_recorded": len(by_attempt), "note": note})

    unsure = sum(unknown_cost.values()) + sum(unrecorded.values())
    holds = []
    if invalid:
        holds.append(f"{len(invalid)} invalid line(s) set aside, so the attempts and cost they record are unaccounted for")
    if quarantine:
        holds.append(f"{len(quarantine)} quarantined record(s) in the history")
    if unsure:
        holds.append(f"{unsure} attempt(s) with unknown or unrecorded cost")
    if reconcile:
        holds.append(f"{len(reconcile)} assignment(s) with an unknown effect, an attempt gap or an unverified "
                     "follow-up; the operator reconciles them outside this run")
    blockers = list(holds)
    if len({frozenset(g) for g in graders.values() if g}) > 1:
        blockers.append("graders differ between arms, so grading is confounded with the arm")
    if not any(t[0] + t[1] for t in tally.values()):
        blockers.append("no graded live returns yet")
    if len({t[2] for t in tally.values()}) > 1:
        warnings.append("unresolved cases are uneven across arms, so observed rates can mislead; read the bounds")
    if "seat" not in plan["fixed"] and len({arm["seat"] for arm in arms.values()}) > 1:
        warnings.append("seats differ between arms, so each result describes a model and its seat together")

    overall, reversals, group_report = leader(tally), [], {}
    for name, t in groups.items():
        group_report[name] = {a: {"pass": p, "fail": f, "unresolved": u, "observed_rate": ratio(p, p + f),
                                  "bounds": [ratio(p, p + f + u), ratio(p + u, p + f + u)]}
                              for a, (p, f, u) in t.items()}
        local = leader(t)
        if overall and local and local != overall:
            reversals.append({"group": name, "overall_leader": overall, "group_leader": local})

    decision = decide({a: tuple(t) for a, t in tally.items()}, blockers)
    if decision["result"] == "tie" and plan["scoring"]["tie"] == "lower-cost":
        tied, preference = decision["arms"], None
        if not any(unknown_cost[a] or unrecorded[a] for a in tied):
            low = min(cost[a] for a in tied)
            cheapest = [a for a in tied if cost[a] == low]
            preference = cheapest[0] if len(cheapest) == 1 else None
        decision["cost_preference"] = preference
        decision["cost_note"] = ("still a tie on quality; the frozen tie rule only adds a cost "
                                 "preference, and only when every attempt's cost is known")

    spent = sum(cost.values())
    left = micro(budget["max_cost_usd"]) - spent
    if left < 0:
        warnings.append(f"known cost exceeds max_cost_usd by {usd(-left).digits()} USD")
    if holds or left <= 0:
        if next_runs:
            warnings.append("no further runs are listed: " + (
                "evidence, history or spend is unresolved" if holds else "known cost has reached max_cost_usd"))
        next_runs = []

    counts = {a: sum(1 for x in manifest["assignments"] if x["arm"] == a) for a in arms}
    arm_report = {}
    for a, (p, f, u) in tally.items():
        n = counts[a]
        arm_report[a] = {
            "assignments": n, "returned_graded": p + f, "pass": p, "fail": f, "unresolved": u,
            "observed_rate": ratio(p, p + f), "bounds": [ratio(p, n), ratio(p + u, n)],
            "attempts": attempts[a], "unrecorded_attempts": unrecorded[a],
            "cost_usd_known": usd(cost[a]), "attempts_with_unknown_cost": unknown_cost[a],
            "cost_per_pass_usd": usd(round(Fraction(cost[a], p))) if p and not (unknown_cost[a] or unrecorded[a]) else None,
            "simulated_receipts": simulated[a],
        }

    return {
        "tool": "trials.py check",
        "evidence": ("offline consistency check of recorded receipts; it cannot confirm that a run was "
                     "authorized or that a backend was real, and origin 'live' is the receipt writer's claim"),
        "manifest_sha256": manifest["manifest_sha256"],
        "frozen_at": manifest["frozen_at"],
        "decision": decision,
        "blockers": blockers,
        "arms": arm_report,
        "groups": group_report,
        "reversals": reversals,
        "next": next_runs,
        "reconcile": reconcile,
        "budget": {"max_cost_usd": budget["max_cost_usd"], "spent_known_usd": usd(spent),
                   "attempts_with_unknown_cost": unsure,
                   "unaccounted": holds,
                   "remaining_usd": None if holds else usd(left),
                   "max_attempts_per_assignment": budget["max_attempts"]},
        "counts": {"lines": lines, "invalid": len(invalid), "duplicate": len(duplicates),
                   "quarantined": len(quarantine), "simulated": sum(simulated.values())},
        "warnings": warnings,
        "assignments": rows,
        "invalid": invalid,
        "quarantine": quarantine,
        "duplicates": duplicates,
    }


def read_bytes(path):
    try:
        return Path(path).read_bytes()
    except OSError as exc:
        raise Bad(f"cannot read {path}: {exc.strerror}") from None


def read_text(path):
    try:
        return read_bytes(path).decode("utf-8")
    except UnicodeDecodeError:
        raise Bad(f"{path} is not UTF-8") from None


def emit(result, out):
    text = dump(result, indent=2) + "\n"
    if out is None:
        sys.stdout.write(text)
        return
    try:
        with open(out, "x", encoding="utf-8") as handle:
            handle.write(text)
    except FileExistsError:
        raise Bad(f"{out} already exists; choose a new file name") from None
    except OSError as exc:
        raise Bad(f"cannot write {out}: {exc.strerror}") from None


def schema_text():
    first = assignments(MINIMAL_PLAN)[0]
    arm = next(a for a in MINIMAL_PLAN["arms"] if a["id"] == first["arm"])
    receipt = {**RECEIPT_SHAPE, "assignment": first["id"], "backend": arm["seat"],
               "model_version": arm["version"], "effort": arm["effort"]}
    return (SCHEMA + json.dumps(MINIMAL_PLAN, indent=2)
            + "\n\nOne receipt line for the first frozen assignment of that plan, written when "
              "its attempt ends (copy manifest_sha256 from your manifest):\n"
            + json.dumps(receipt) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="trials.py", description="Offline trial checker for Model Prompt Lab.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("schema", help="print the input formats and a minimal valid plan")
    p_freeze = sub.add_parser("freeze", help="validate a plan and print its frozen manifest")
    p_freeze.add_argument("plan")
    p_freeze.add_argument("--now", help="freeze time, ISO 8601 with zone; fix it to reproduce a manifest")
    p_freeze.add_argument("--out", help="new file for the manifest instead of stdout")
    p_check = sub.add_parser("check", help="verify receipts against a manifest and decide")
    p_check.add_argument("manifest")
    p_check.add_argument("receipts")
    p_check.add_argument("--out", help="new file for the report instead of stdout")
    args = parser.parse_args(argv)
    if args.command == "schema":
        sys.stdout.write(schema_text())
        return 0
    try:
        if args.command == "freeze":
            now = stamp(args.now, "--now") if args.now else datetime.now(timezone.utc).replace(microsecond=0)
            result = freeze(parse_json(read_text(args.plan), args.plan), now)
        else:
            result = check(parse_json(read_text(args.manifest), args.manifest), read_bytes(args.receipts))
        emit(result, args.out)
    except Bad as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
