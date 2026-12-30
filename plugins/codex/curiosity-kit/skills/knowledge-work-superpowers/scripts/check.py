#!/usr/bin/env python3
"""Optional offline checks for knowledge-work-superpowers.

Usage: python3 check.py totals|graph|quote < input.json

Reads one UTF-8 JSON document on stdin. Opens no files, writes nothing,
makes no network calls. Exit 0: checked. Exit 1: checked, finding to resolve.
Exit 2: rejected, nothing checked. See references/checks.md.
"""
import json
import re
import sys
import unicodedata

MAX_BYTES = 200_000
MAX_DEPTH = 6
MAX_COUNT = 1_000_000_000
MAX_NODES = 200
MAX_PAIRS = 1_000
MAX_TEXT = 20_000
OPS = (">=", ">", "<=", "<")
ALIAS = re.compile(r"[A-Za-z0-9_.-]{1,40}")
CONTROL_NAMES = {"\n": "line feed", "\r": "carriage return", "\t": "tab"}
LIMIT_TOTALS = "limit: arithmetic on the counts supplied. It does not check record identity, overlap, eligibility or rates."
LIMIT_GRAPH = "limit: structure only. It does not read sources, judge whether primaries are independent observations, or test support for the claim."
LIMIT_QUOTE = "limit: exact comparison of the two texts supplied. It does not locate the quotation in a document or check attribution or context."


class Reject(Exception):
    """Input problem. Messages never contain supplied values."""


def no_duplicate_keys(pairs):
    seen = set()
    for key, _ in pairs:
        if key in seen:
            raise Reject("duplicate key in one object; give each key once")
        seen.add(key)
    return dict(pairs)


def no_constants(_):
    raise Reject("NaN and Infinity are not allowed; use whole numbers")


def too_deep(value):
    stack = [(value, 1)]
    while stack:
        item, depth = stack.pop()
        if depth > MAX_DEPTH:
            return True
        if isinstance(item, dict):
            stack.extend((v, depth + 1) for v in item.values())
        elif isinstance(item, list):
            stack.extend((v, depth + 1) for v in item)
    return False


def load():
    raw = sys.stdin.buffer.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise Reject(f"input is larger than {MAX_BYTES} bytes; check a smaller part or use the hand method")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise Reject("input is not valid UTF-8; save it as UTF-8 and try again") from None
    if text.startswith("\ufeff"):
        raise Reject("input starts with a byte order mark; remove it")
    if not text.strip():
        raise Reject("no input on stdin; supply one JSON document")
    try:
        data = json.loads(text, object_pairs_hook=no_duplicate_keys, parse_constant=no_constants)
    except json.JSONDecodeError as err:
        raise Reject(f"not valid JSON ({err.msg} at line {err.lineno}, column {err.colno})") from None
    except (RecursionError, ValueError):
        raise Reject("not valid JSON, nested too deeply, or a number is too long") from None
    if too_deep(data):
        raise Reject("input is nested too deeply")
    if not isinstance(data, dict):
        raise Reject("the top level must be a JSON object")
    return data


def check_keys(obj, where, required, optional=()):
    if not isinstance(obj, dict):
        raise Reject(f"{where} must be a JSON object")
    missing = [k for k in required if k not in obj]
    if missing:
        raise Reject(f"{where} is missing: {', '.join(missing)}")
    unknown = sum(1 for k in obj if k not in required and k not in optional)
    if unknown:
        raise Reject(f"{where} has {unknown} unknown key(s); allowed: {', '.join(required + optional)}")


def whole(obj, key, prefix=""):
    value = obj[key]
    if isinstance(value, bool) or not isinstance(value, int):
        raise Reject(f"{prefix}{key} must be a whole number, not true/false, text or a decimal")
    if not 0 <= value <= MAX_COUNT:
        raise Reject(f"{prefix}{key} must be from 0 to {MAX_COUNT}")
    return value


def meets(op, n, t):
    return {">=": n >= t, ">": n > t, "<=": n <= t, "<": n < t}[op]


def verdict(op, t, low, high):
    at_low, at_high = meets(op, low, t), meets(op, high, t)
    if at_low and at_high:
        return "met at both endpoints"
    if not at_low and not at_high:
        return "not met at either endpoint"
    return "undecided: the unresolved records decide it"


def change(x):
    if x == 0:
        return "0 (unchanged)"
    return f"{x:+d} ({'up' if x > 0 else 'down'})"


def totals(d):
    check_keys(d, "input", ("reviewed", "confirmed", "unresolved", "threshold"), ("excluded", "prior"))
    reviewed = whole(d, "reviewed")
    excluded = whole(d, "excluded") if "excluded" in d else 0
    confirmed = whole(d, "confirmed")
    unresolved = whole(d, "unresolved")
    if excluded > reviewed:
        raise Reject("excluded is larger than reviewed")
    eligible = reviewed - excluded
    if confirmed + unresolved > eligible:
        raise Reject("confirmed + unresolved is larger than reviewed - excluded; recount the buckets")
    threshold = d["threshold"]
    check_keys(threshold, "threshold", ("op", "count"))
    op = threshold["op"]
    if not isinstance(op, str) or op not in OPS:
        raise Reject("threshold.op must be one of >=, >, <=, <")
    t = whole(threshold, "count", "threshold.")
    low, high = confirmed, confirmed + unresolved
    now = verdict(op, t, low, high)
    out = [
        "checked: totals",
        f"eligible: {eligible} (reviewed {reviewed} - excluded {excluded})",
        f"range: lower {low}, upper {high}, width {unresolved}",
        f"confirmed not in the count: {eligible - high}",
        f"threshold: count {op} {t}",
        f"lower {low}: {'met' if meets(op, low, t) else 'not met'}",
        f"upper {high}: {'met' if meets(op, high, t) else 'not met'}",
        f"decision: {now}",
    ]
    if "prior" in d:
        prior = d["prior"]
        check_keys(prior, "prior", ("lower", "upper"))
        p_low = whole(prior, "lower", "prior.")
        p_high = whole(prior, "upper", "prior.")
        if p_low > p_high:
            raise Reject("prior.lower is larger than prior.upper")
        before = verdict(op, t, p_low, p_high)
        out += [
            f"prior: lower {p_low}, upper {p_high}, width {p_high - p_low}",
            f"change: lower {change(low - p_low)}, upper {change(high - p_high)}, "
            f"width {change(unresolved - (p_high - p_low))}",
            f"prior decision: {before}",
            f"decision changed: {'yes' if before != now else 'no'}",
        ]
    if t > eligible:
        out.append("note: the threshold count is larger than eligible; check the rate was converted on the right base")
    out.append(LIMIT_TOTALS)
    return 0, out


def listing(items):
    return ", ".join(items) if items else "none"


def reachable(start, edges):
    order, seen, i = [start], {start}, 0
    while i < len(order):
        for nxt in edges[order[i]]:
            if nxt not in seen:
                seen.add(nxt)
                order.append(nxt)
        i += 1
    return order


def find_cycle(nodes, edges, first):
    state = dict.fromkeys(nodes, 0)  # 0 unseen, 1 on current path, 2 finished
    for root in [first] + [n for n in nodes if n != first]:
        if state[root]:
            continue
        path, todo = [root], [iter(edges[root])]
        state[root] = 1
        while path:
            nxt = next(todo[-1], None)
            if nxt is None:
                state[path.pop()] = 2
                todo.pop()
            elif state[nxt] == 1:
                return path[path.index(nxt):] + [nxt]
            elif state[nxt] == 0:
                state[nxt] = 1
                path.append(nxt)
                todo.append(iter(edges[nxt]))
    return None


def tail_to(cycle_set, start, edges):
    parent, order, i = {start: None}, [start], 0
    while i < len(order):
        node = order[i]
        if node in cycle_set:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for nxt in edges[node]:
            if nxt not in parent:
                parent[nxt] = node
                order.append(nxt)
        i += 1
    return None


def graph(d):
    check_keys(d, "input", ("claim", "nodes", "primary", "cites"))
    nodes = d["nodes"]
    if not isinstance(nodes, list) or not nodes:
        raise Reject("nodes must be a non-empty list of aliases")
    if len(nodes) > MAX_NODES:
        raise Reject(f"nodes has more than {MAX_NODES} items; check a smaller part or trace by hand")
    for i, node in enumerate(nodes, 1):
        if not isinstance(node, str) or not ALIAS.fullmatch(node):
            raise Reject(f"nodes item {i} must be an alias of 1 to 40 letters, digits, '.', '_' or '-'")
    if len(set(nodes)) != len(nodes):
        raise Reject("nodes lists an alias more than once; list each source once")
    known = set(nodes)
    claim = d["claim"]
    if not isinstance(claim, str) or claim not in known:
        raise Reject("claim must be one of the aliases in nodes")
    primary = d["primary"]
    if not isinstance(primary, list):
        raise Reject("primary must be a list of aliases; use [] if none is known")
    for i, p in enumerate(primary, 1):
        if not isinstance(p, str) or p not in known:
            raise Reject(f"primary item {i} is not an alias in nodes")
    if len(set(primary)) != len(primary):
        raise Reject("primary lists an alias more than once")
    if claim in primary:
        raise Reject("claim is also listed as primary; trace a claim, not an observation")
    cites = d["cites"]
    if not isinstance(cites, list):
        raise Reject("cites must be a list of [from, to] pairs")
    if len(cites) > MAX_PAIRS:
        raise Reject(f"cites has more than {MAX_PAIRS} pairs; check a smaller part or trace by hand")
    edges = {n: [] for n in nodes}
    seen = set()
    for i, pair in enumerate(cites, 1):
        if not (isinstance(pair, list) and len(pair) == 2 and all(isinstance(x, str) for x in pair)):
            raise Reject(f'cites item {i} must be a pair of aliases like ["A", "B"]')
        a, b = pair
        if a not in known or b not in known:
            raise Reject(f"cites item {i} uses an alias not in nodes (dangling citation); add the node or remove the pair")
        if (a, b) in seen:
            raise Reject(f"cites item {i} repeats an earlier pair; list each reference once")
        seen.add((a, b))
        edges[a].append(b)

    prim = set(primary)
    out = [f"checked: graph from claim {claim}"]
    cycle = find_cycle(nodes, edges, claim)
    if cycle:
        on = set(cycle)
        out.append("cycle: " + " -> ".join(cycle))
        tail = tail_to(on, claim, edges)
        if tail is None:
            out.append(f"tail from {claim}: none, the cycle is not reached from {claim}")
        elif len(tail) == 1:
            out.append(f"tail from {claim}: none, {claim} is on the cycle")
        else:
            out.append(f"tail from {claim}: " + " -> ".join(tail))
        out.append("enters the cycle: " + listing([f"{a} -> {b}" for a in nodes if a not in on for b in edges[a] if b in on]))
        out.append("leaves the cycle: " + listing([f"{a} -> {b}" for a in cycle[:-1] for b in edges[a] if b not in on]))
        out.append("not on this cycle: " + listing([n for n in nodes if n not in on]))
    else:
        out.append("cycle: none found")
    reach = reachable(claim, edges)
    found = [n for n in reach if n in prim]
    out.append(f"primary origins reachable from {claim}: " + (f"{', '.join(found)} ({len(found)} distinct)" if found else "none"))
    if not edges[claim]:
        out.append(f"{claim} cites nothing")
    branches = []
    for cited in edges[claim]:
        support = [n for n in reachable(cited, edges) if n in prim]
        branches.append(set(support))
        out.append(f"via {cited}: {listing(support)}")
    if len(branches) > 1:
        out.append("shared by every immediate citation: " + listing([n for n in found if all(n in s for s in branches)]))
    out.append("ends without a declared primary: " + listing([n for n in reach if n not in prim and not edges[n]]))
    reached = set(reach)
    out.append(f"not reached from {claim}: " + listing([n for n in nodes if n not in reached]))
    if cycle:
        out.append("note: one cycle is shown. Others may exist; resolve or confirm this one and check again.")
    out.append(LIMIT_GRAPH)
    return (1 if cycle or not found else 0), out


def describe(ch):
    if ch is None:
        return "end of text"
    if unicodedata.category(ch)[0] in "LN":
        return "a letter or digit (not shown)"
    name = CONTROL_NAMES.get(ch) or unicodedata.name(ch, "unnamed character").lower()
    return f"U+{ord(ch):04X} {name}"


def quote(d):
    check_keys(d, "input", ("protected", "candidate"))
    p, c = d["protected"], d["candidate"]
    if not isinstance(p, str) or not isinstance(c, str):
        raise Reject("protected and candidate must both be text")
    if not p:
        raise Reject("protected is empty; supply the exact protected text")
    if len(p) > MAX_TEXT or len(c) > MAX_TEXT:
        raise Reject(f"protected and candidate must each be at most {MAX_TEXT} characters")
    if p == c:
        return 0, [f"match: identical, {len(p)} characters", LIMIT_QUOTE]
    i = next((k for k, (x, y) in enumerate(zip(p, c)) if x != y), min(len(p), len(c)))
    line = p.count("\n", 0, i) + 1
    column = i - p.rfind("\n", 0, i)
    out = [
        "mismatch: candidate is not identical to protected",
        f"lengths: protected {len(p)}, candidate {len(c)} characters",
        f"first difference: character {i + 1} (line {line}, column {column} of protected)",
        f"protected has {describe(p[i] if i < len(p) else None)}; "
        f"candidate has {describe(c[i] if i < len(c) else None)}",
    ]
    if unicodedata.normalize("NFC", p) == unicodedata.normalize("NFC", c):
        out.append("same letters in a different Unicode composition; copy the protected text exactly")
    elif p.replace("\r\n", "\n") == c.replace("\r\n", "\n"):
        out.append("they differ only in line endings")
    elif p.strip() == c.strip():
        out.append("they differ only in leading or trailing whitespace")
    out.append(LIMIT_QUOTE)
    return 1, out


def main():
    modes = {"totals": totals, "graph": graph, "quote": quote}
    if len(sys.argv) != 2 or sys.argv[1] not in modes:
        print("usage: python3 check.py totals|graph|quote < input.json", file=sys.stderr)
        return 2
    fallback = "nothing was checked; fix the input or use the hand method in references/checks.md"
    try:
        code, lines = modes[sys.argv[1]](load())
    except Reject as err:
        print(f"rejected: {err}", file=sys.stderr)
        print(fallback, file=sys.stderr)
        return 2
    except Exception:  # never show a traceback or any supplied value
        print("rejected: the input could not be checked", file=sys.stderr)
        print(fallback, file=sys.stderr)
        return 2
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main())
