#!/usr/bin/env python3
"""Gauntlet ballot check. Reads only, writes no file, prints one canonical JSON report.

  verdict AGREEMENT BALLOT_DIR          exit 0 PASS, 1 FAIL, 2 BLOCKED
  recheck AGREEMENT BALLOT_DIR EXPORT   exit 0 MATCH, 1 MISMATCH
  exit 3: wrong arguments
"""
import hashlib
import json
import os
import re
import stat
import sys

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z")
ID = re.compile(r"(?:[A-Za-z0-9]|[A-Za-z0-9/][A-Za-z0-9@:/_.+-]{0,198}[A-Za-z0-9])\Z")
HEX = re.compile(r"[0-9a-f]{64}\Z")
GROUPS = ("quality", "integrity")
DUTIES = ("acceptance", "correctness", "adversarial-integration")
RESULTS = ("pass", "fail", "unknown")
EXTERNAL = [
    "authenticity of each reviewer and session",
    "approval taken from the host conversation",
    "semantic truth of each observation and anchor",
    "playback, human preference and anything an anchor cannot show",
]


class Bad(ValueError):
    pass


def read(path):
    try:
        if not stat.S_ISREG(os.lstat(path).st_mode):
            raise Bad(f"{os.path.basename(path)}: not a regular file")
        fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
        with os.fdopen(fd, "rb") as f:
            return f.read()
    except OSError as e:
        raise Bad(f"{os.path.basename(path)}: unreadable ({e.strerror})")


def plain(path, what, folder=False):
    # Walk each component with lstat: abspath or realpath would collapse '..' and follow links.
    seps = os.sep + (os.altsep or "")
    if type(path) is not str or "\0" in path or not path.strip(seps) or (not folder and path[-1] in seps):
        raise Bad(f"{what}: not a usable {'folder' if folder else 'file'} path")
    full = path if os.path.isabs(path) else os.path.join(os.getcwd(), path)
    drive, rest = os.path.splitdrive(full)
    parts = [p for p in re.split("[" + re.escape(seps) + "]", rest) if p not in ("", ".")]
    if ".." in parts:
        raise Bad(f"{what}: '..' is not allowed; give an absolute physical path")
    cur = drive + os.sep
    for i, p in enumerate(parts):
        cur = os.path.join(cur, p)
        try:
            mode = os.lstat(cur).st_mode
        except OSError as e:
            raise Bad(f"{what}: {p!r} unreadable ({e.strerror})")
        if stat.S_ISLNK(mode):
            raise Bad(f"{what}: {p!r} is a symlink; give the physical path (on macOS /private/tmp, not /tmp)")
        file = i == len(parts) - 1 and not folder
        if not (stat.S_ISREG(mode) if file else stat.S_ISDIR(mode)):
            raise Bad(f"{what}: {p!r} is not a plain {'file' if file else 'folder'}")
    return cur


def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Bad(f"duplicate key {k!r}")
        out[k] = v
    return out


def load(raw, what):
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except (ValueError, RecursionError) as e:
        raise Bad(f"{what}: invalid JSON ({e})")


def shape(v, keys, what):
    if type(v) is not dict or set(v) != set(keys):
        raise Bad(f"{what}: keys must be exactly {', '.join(sorted(keys))}")
    return v


def text(v, what, allowed=None):
    if type(v) is not str or not v.strip() or len(v) > 200 or (allowed and v not in allowed):
        raise Bad(f"{what}: " + (f"one of {', '.join(allowed)}" if allowed else "text of 1 to 200 characters"))
    return v


def name(v, what):
    if type(v) is not str or not NAME.match(v):
        raise Bad(f"{what}: {v!r} is not a flat local name")
    return v


def ident(v, what):
    if type(v) is not str or not ID.match(v) or "//" in v or {".", ".."} & set(v.split("/")):
        raise Bad(f"{what}: {v!r} is not a canonical identifier")
    return v


def filled(v, what):
    if type(v) not in (dict, list) or not v:
        raise Bad(f"{what}: non-empty {'object' if type(v) is dict else 'list'}")
    return v


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def agreement(raw, home, inputs, errors):
    a = shape(load(raw, "agreement"), ("schema", "scope", "excluded", "files", "criteria", "roster"), "agreement")
    if a["schema"] != "gauntlet-agreement/1":
        raise Bad("agreement.schema: gauntlet-agreement/1")
    text(a["scope"], "agreement.scope", ("full", "scoped"))
    if type(a["excluded"]) is not list or type(a["files"]) is not dict or type(a["criteria"]) is not dict:
        raise Bad("agreement: excluded is a list; files and criteria are objects")
    excluded = {ident(x, "agreement.excluded").casefold() for x in filled(a["excluded"], "agreement.excluded")}
    for f, h in filled(a["files"], "agreement.files").items():
        name(f, "agreement.files")
        if type(h) is not str or not HEX.match(h):
            raise Bad(f"files.{f}: lowercase sha256 hex")
        got = inputs["file:" + f] = sha(read(os.path.join(home, f)))
        if got != h:
            errors.append(f"files.{f}: bytes differ from the agreement")
    crit = {g: [] for g in GROUPS}
    for c, spec in filled(a["criteria"], "agreement.criteria").items():
        name(c, "agreement.criteria")
        shape(spec, ("group", "material"), f"criteria.{c}")
        g = text(spec["group"], f"criteria.{c}.group", GROUPS)
        if type(spec["material"]) is not bool or (g == "integrity" and not spec["material"]):
            raise Bad(f"criteria.{c}.material: true or false, and true for integrity")
        crit[g].append(c)
    if type(a["roster"]) is not list:
        raise Bad("agreement.roster: list")
    roster, seen = {}, set()
    for i, r in enumerate(filled(a["roster"], "agreement.roster")):
        w = f"roster[{i}]"
        shape(r, ("ballot", "group", "duty", "reviewer", "session"), w)
        b = name(r["ballot"], w + ".ballot")
        if not b.endswith(".json") or b in roster:
            raise Bad(f"{w}.ballot: unique name ending .json")
        text(r["group"], w + ".group", GROUPS)
        text(r["duty"], w + ".duty", DUTIES)
        for k in ("reviewer", "session"):
            x = ident(r[k], f"{w}.{k}")
            if (k, x.casefold()) in seen:
                errors.append(f"{w}.{k}: repeats {x!r}")
            if x.casefold() in excluded:
                errors.append(f"{w}.{k}: {x!r} is excluded from review")
            seen.add((k, x.casefold()))
        roster[b] = r
    count = {g: sum(r["group"] == g for r in roster.values()) for g in GROUPS}
    for g in GROUPS:
        if bool(crit[g]) != bool(count[g]):
            errors.append(f"{g}: criteria and rostered reviewers must both exist or both be absent")
    if a["scope"] == "full":
        if min(count.values()) < 2:
            errors.append("full scope: at least 2 reviewers in each group")
        missing = sorted(set(DUTIES) - {r["duty"] for r in roster.values()})
        if missing:
            errors.append("full scope: duties uncovered: " + ", ".join(missing))
    return a, crit, roster


def ballot(raw, b, r, a, crit, adig):
    v = shape(load(raw, b), ("schema", "agreement_sha256", "group", "duty", "reviewer", "session",
                             "verdict", "observations"), b)
    if v["schema"] != "gauntlet-ballot/1":
        raise Bad(f"{b}.schema: gauntlet-ballot/1")
    if v["agreement_sha256"] != adig:
        raise Bad(f"{b}: bound to another agreement")
    for k in ("group", "duty", "reviewer", "session"):
        if v[k] != r[k]:
            raise Bad(f"{b}.{k}: does not match its roster entry")
    obs = v["observations"]
    if type(obs) is not dict or set(obs) != set(crit[r["group"]]):
        raise Bad(f"{b}.observations: exactly the {r['group']} criteria")
    out = {}
    for c, o in obs.items():
        w = f"{b}.{c}"
        shape(o, ("result", "anchors"), w)
        res = text(o["result"], w + ".result", RESULTS)
        if type(o["anchors"]) is not list or (res != "unknown" and not o["anchors"]):
            raise Bad(f"{w}.anchors: list, non-empty for pass or fail")
        for j, an in enumerate(o["anchors"]):
            aw = f"{w}.anchors[{j}]"
            shape(an, ("file", "sha256", "at"), aw)
            if type(an["file"]) is not str or an["file"] not in a["files"]:
                raise Bad(f"{aw}: file outside the agreement")
            if an["sha256"] != a["files"][an["file"]]:
                raise Bad(f"{aw}: evidence hash differs from the agreement")
            text(an["at"], aw + ".at")
        out[c] = (res, o["anchors"])
    seen = {res for res, _ in out.values()}
    derived = "fail" if "fail" in seen else "unknown" if "unknown" in seen else "pass"
    if v["verdict"] != derived:
        raise Bad(f"{b}.verdict: contradicts its observations ({derived})")
    return out


def check(apath, bdir):
    errors, inputs = [], {}
    rep = {"tool": "gauntlet-check/1", "external_checks": EXTERNAL, "errors": errors, "inputs": inputs}
    try:
        apath = plain(apath, "AGREEMENT")
        bdir = plain(bdir, "BALLOT_DIR", folder=True)
        home = os.path.dirname(apath)
        if os.path.samestat(os.lstat(home), os.lstat(bdir)):
            raise Bad("BALLOT_DIR: must be a folder distinct from the agreement folder")
        raw = read(apath)
        adig = inputs["agreement"] = sha(raw)
        a, crit, roster = agreement(raw, home, inputs, errors)
        present = sorted(os.listdir(bdir))
    except (Bad, OSError) as e:
        errors.append(str(e))
        rep["outcome"] = "BLOCKED"
        return rep
    rep.update(scope=a["scope"], limited=a["scope"] != "full", agreement_sha256=adig)
    votes = {c: {} for g in GROUPS for c in crit[g]}
    errors.extend(f"{b}: extra return, not on the roster" for b in present if b not in roster)
    for b, r in sorted(roster.items()):
        if b not in present:
            errors.append(f"{b}: rostered ballot missing")
            continue
        try:
            raw = read(os.path.join(bdir, b))
            inputs["ballot:" + b] = sha(raw)
            for c, ob in ballot(raw, b, r, a, crit, adig).items():
                votes[c][b] = ob
        except Bad as e:
            errors.append(str(e))
    tally, unknowns, overturned, dissent, ties, failed = {}, [], [], [], [], False
    for c, vs in sorted(votes.items()):
        spec = a["criteria"][c]
        n = tally[c] = {k: sum(res == k for res, _ in vs.values()) for k in RESULTS}
        for b, (res, anchors) in sorted(vs.items()):
            if res == "unknown":
                unknowns.append(f"{c} by {b}")
            if res == "fail":
                overturned.append({"criterion": c, "ballot": b, "group": spec["group"],
                                   "material": spec["material"], "anchors": anchors})
        if n["fail"]:
            if spec["material"] or n["pass"] < n["fail"]:
                failed = True
            elif n["pass"] == n["fail"]:
                ties.append(c)
            else:
                dissent.append(c)
    outcome = "BLOCKED" if errors or unknowns else "FAIL" if failed else "BLOCKED" if ties else "PASS"
    rep.update(outcome=outcome, tally=tally, unknowns=unknowns, overturned_by=overturned,
               carried_dissent=dissent, ties=ties)
    return rep


def render(rep):
    return (json.dumps(rep, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")


def main(argv):
    if len(argv) == 3 and argv[0] == "verdict":
        rep = check(argv[1], argv[2])
        sys.stdout.buffer.write(render(rep))
        return {"PASS": 0, "FAIL": 1}.get(rep["outcome"], 2)
    if len(argv) == 4 and argv[0] == "recheck":
        try:
            epath = plain(argv[3], "EXPORT")
            near = os.lstat(os.path.dirname(epath))
            for p, folder in ((argv[1], False), (argv[2], True)):
                try:
                    q = plain(p, "input", folder)
                except Bad:
                    continue
                if os.path.samestat(near, os.lstat(q if folder else os.path.dirname(q))):
                    raise Bad("EXPORT: save it outside the agreement and ballot folders")
        except (Bad, OSError) as e:
            print(f"MISMATCH export ({e})")
            return 1
        want = render(check(argv[1], argv[2]))
        try:
            got = read(epath)
        except Bad as e:
            print(f"MISMATCH export ({e})")
            return 1
        if got == want:
            print("MATCH")
            return 0
        key = "bytes"
        try:
            old, new = load(got, "export"), json.loads(want)
            if type(old) is dict:
                key = next((k for k in sorted(set(old) | set(new))
                            if k not in old or k not in new
                            or json.dumps(old[k], sort_keys=True) != json.dumps(new[k], sort_keys=True)), "bytes")
        except Bad:
            pass
        print(f"MISMATCH {key}")
        return 1
    print(__doc__.strip(), file=sys.stderr)
    return 3


sys.exit(main(sys.argv[1:]))
