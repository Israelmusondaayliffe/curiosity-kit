"""Check that one local evidence record agrees with itself and its files.

Python 3.9+, standard library only, offline, read-only.
Usage: python3 -I scripts/evidence.py RECORD.json --root BUILD_DIR
Record fields are described in references/evidence.md.

Exit: 0 consistent, 1 failed, 2 unresolved (incomplete, malformed, legacy or
unsupported), 3 plan only, 4 usage error (arguments, root or record path).

Limits:
- Use a trusted directory that nothing is changing. Files are checked, then
  opened, so a hostile concurrent writer is out of scope.
- Only listed files are checked. An unlisted file goes unnoticed.
- Paths use ASCII letters, digits, dot, underscore and hyphen, with "/" between
  parts. No part starts with a dot or hyphen. Links and special files are refused.
- URLs are a canonical ASCII http or https subset: lowercase host, no user info,
  escapes, punycode, IPv6 or written default port. Others are unresolved.
- Names, receipts and verdicts are self-reported. A consistent result does not
  prove that anyone viewed the page, who they were, or that a user approved it.
"""
import hashlib
import json
import os
import re
import stat
import sys

CONSISTENT, FAILED, UNRESOLVED, PLAN, USAGE = range(5)
JSON_LIMIT, FILE_LIMIT = 1_000_000, 64_000_000
IDENT = r"[a-z0-9][a-z0-9-]{0,63}"
HASH = r"[0-9a-f]{64}"
PATH = r"[A-Za-z0-9_][A-Za-z0-9._-]*(?:/[A-Za-z0-9_][A-Za-z0-9._-]*)*"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
ORIGIN = rf"(https?)://({LABEL}(?:\.{LABEL})*)(?::([1-9][0-9]{{0,4}}))?"
URL = (r"(https?://[^/?#]+)(/[A-Za-z0-9._~/-]*)"
       r"(\?[A-Za-z0-9._~=&-]+)?(#[A-Za-z0-9._~/=&-]+)?")


class Unresolved(Exception):
    """The evidence cannot be judged as supplied."""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_plain(root, name, limit):
    path, parts = root, name.split("/")
    try:
        for index, part in enumerate(parts):
            path = os.path.join(path, part)
            mode = os.lstat(path).st_mode
            last = index == len(parts) - 1
            if not (stat.S_ISREG(mode) if last else stat.S_ISDIR(mode)):
                raise Unresolved(f"{name}: not a plain file in plain directories")
        with open(path, "rb") as handle:
            data = handle.read(limit + 1)
    except OSError as error:
        raise Unresolved(f"{name}: cannot read ({error.strerror})")
    if len(data) > limit:
        raise Unresolved(f"{name}: larger than {limit} bytes")
    return data


def no_repeats(pairs):
    if len({key for key, _ in pairs}) != len(pairs):
        raise ValueError("repeated key")
    return dict(pairs)


def small_int(text):
    if len(text) > 9:
        raise ValueError("oversized integer")
    return int(text)


def refuse_number(_):
    raise ValueError("only plain integers are supported")


def parse(data, label):
    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=no_repeats,
                           parse_int=small_int, parse_float=refuse_number,
                           parse_constant=refuse_number)
    except (ValueError, RecursionError) as error:
        raise Unresolved(f"{label}: invalid JSON ({type(error).__name__}), "
                         "repeated key or unsupported number")
    if type(value) is not dict or type(value.get("version")) is not int:
        raise Unresolved(f"{label}: needs one object with integer version 2")
    if value["version"] != 2:
        raise Unresolved(f"{label}: legacy or unsupported version, observe again")
    return value


def shape(value, fields, label):
    if type(value) is not dict or set(value) != set(fields.split()):
        raise Unresolved(f"{label}: needs exactly these fields: {fields}")


def match(value, pattern, label):
    if type(value) is not str or len(value) > 2048 or not re.fullmatch(pattern, value):
        raise Unresolved(f"{label}: malformed or unsupported value")
    return value


def text(value, label):
    if (type(value) is not str or not value or len(value) > 500
            or value != value.strip() or not value.isprintable()):
        raise Unresolved(f"{label}: needs 1 to 500 printable characters, trimmed")


def clipboard(value, label):
    if value is not None and type(value) is not str:
        raise Unresolved(f"{label}: clipboard must be text or null")


def rows(value, fields, label):
    if type(value) is not list:
        raise Unresolved(f"{label}: must be a list")
    for row in value:
        shape(row, fields, label)
    return value


def unique(values, label):
    if len(set(values)) != len(values):
        raise Unresolved(f"{label}: repeated entry is ambiguous")


def check_origin(value, label):
    match(value, ORIGIN, label)
    scheme, host, port = re.fullmatch(ORIGIN, value).groups()
    parts = host.split(".")
    # Browsers read a host with a numeric last label as IPv4, so allow one spelling.
    numeric = re.fullmatch(r"[0-9]+|0x[0-9a-f]*", parts[-1])
    quad = len(parts) == 4 and all(
        re.fullmatch(r"0|[1-9][0-9]{0,2}", part) and int(part) < 256 for part in parts)
    if (len(host) > 253 or (numeric and not quad)
            or any(part.startswith("xn--") for part in parts)
            or (port and int(port) > 65535)
            or (scheme, port) in (("http", "80"), ("https", "443"))):
        raise Unresolved(f"{label}: origin is outside the canonical subset")


def check_url(value, label):
    match(value, URL, label)
    origin, path = re.fullmatch(URL, value).group(1, 2)
    check_origin(origin, label)
    if "//" in path or {".", ".."} & set(path.split("/")):
        raise Unresolved(f"{label}: path is not canonical")
    return origin


def check_record(record):
    shape(record, "version kind origin builder build fixtures states "
                  "observations judgments", "record")
    if record["kind"] not in ("plan", "proof"):
        raise Unresolved("record: kind must be plan or proof")
    check_origin(record["origin"], "origin")
    match(record["builder"], IDENT, "builder")
    for group in ("build", "fixtures"):
        for row in rows(record[group], "file sha256", group):
            match(row["file"], PATH, f"{group} file")
            match(row["sha256"], HASH, f"{group} sha256")
    unique([row["file"].casefold() for row in record["build"] + record["fixtures"]],
           "build and fixtures")
    fixtures = {row["file"] for row in record["fixtures"]}
    for state in rows(record["states"], "id start expect fixture clipboard claim", "states"):
        label = "state " + match(state["id"], IDENT, "state id")
        if check_url(state["start"], label + " start") != record["origin"]:
            raise Unresolved(f"{label}: start is not on the record origin")
        check_url(state["expect"], label + " expect")
        if state["fixture"] is not None:
            if match(state["fixture"], PATH, label + " fixture") not in fixtures:
                raise Unresolved(f"{label}: fixture is not listed")
        clipboard(state["clipboard"], label)
        if state["claim"] is not None:
            text(state["claim"], label + " claim")
    ids = [state["id"] for state in record["states"]]
    unique(ids, "states")
    for row in rows(record["observations"], "state receipt sha256", "observations"):
        match(row["receipt"], PATH, "observation receipt")
        match(row["sha256"], HASH, "observation sha256")
    for row in rows(record["judgments"], "state binding claim method observer verdict",
                    "judgments"):
        match(row["binding"], HASH, "judgment binding")
        match(row["observer"], IDENT, "judgment observer")
        match(row["verdict"], "pass|fail|unsure", "judgment verdict")
        text(row["claim"], "judgment claim")
        text(row["method"], "judgment method")
    claimed = [state["id"] for state in record["states"] if state["claim"] is not None]
    for group, known in (("observations", ids), ("judgments", claimed)):
        named = [match(row["state"], IDENT, group + " state") for row in record[group]]
        unique(named, group)
        if set(named) - set(known):
            raise Unresolved(f"{group}: names a state that does not call for one")
    if not ids or (record["kind"] == "proof" and not record["build"]):
        raise Unresolved("record: needs a state, and a proof needs a build file")
    if record["kind"] == "plan" and (record["observations"] or record["judgments"]):
        raise Unresolved("record: a plan cannot carry observations or judgments")


def binding(record, state):
    bound = {group: sorted(record[group], key=lambda row: row["file"])
             for group in ("build", "fixtures")}
    bound.update(version=2, origin=record["origin"], state=state)
    return digest(json.dumps(bound, sort_keys=True, separators=(",", ":")).encode("ascii"))


def check_receipt(root, record, state, row, failures, gaps):
    label = "state " + state["id"]
    data = read_plain(root, row["receipt"], JSON_LIMIT)
    if digest(data) != row["sha256"]:
        failures.append(f"{label}: receipt content does not match its hash")
        return
    receipt = parse(data, label + " receipt")
    shape(receipt, "version state binding payload actual clipboard", label + " receipt")
    match(receipt["state"], IDENT, label + " receipt state")
    match(receipt["binding"], HASH, label + " receipt binding")
    if receipt["payload"] is not None:
        match(receipt["payload"], HASH, label + " receipt payload")
    check_url(receipt["actual"], label + " actual")
    clipboard(receipt["clipboard"], label + " receipt")
    if receipt["state"] != state["id"] or receipt["binding"] != binding(record, state):
        failures.append(f"{label}: receipt belongs to another state, plan or build")
        return
    if receipt["actual"] != state["expect"]:
        failures.append(f"{label}: actual destination differs from expected")
    payloads = {item["file"]: item["sha256"] for item in record["fixtures"]}
    for field, want in (("payload", payloads.get(state["fixture"])),
                        ("clipboard", state["clipboard"])):
        got = receipt[field]
        if (want is None) != (got is None):
            gaps.append(f"{label}: {field} is present on only one side")
        elif want != got:
            failures.append(f"{label}: actual {field} differs from expected")


def check_judgment(record, state, row, failures, gaps):
    label = f"state {state['id']} judgment"
    if row["observer"] == record["builder"]:
        failures.append(f"{label}: observer is the builder")
    if row["claim"] != state["claim"] or row["binding"] != binding(record, state):
        failures.append(f"{label}: covers another claim, state, plan or build")
    elif row["verdict"] == "fail":
        failures.append(f"{label}: observer reports the claim failed")
    elif row["verdict"] == "unsure":
        gaps.append(f"{label}: observer is unsure")


def audit(root, record):
    failures, gaps = [], []
    for row in record["build"] + record["fixtures"]:
        try:
            if digest(read_plain(root, row["file"], FILE_LIMIT)) != row["sha256"]:
                failures.append(f"{row['file']}: content does not match its hash")
        except Unresolved as problem:
            gaps.append(str(problem))
    observed = {row["state"]: row for row in record["observations"]}
    judged = {row["state"]: row for row in record["judgments"]}
    for state in record["states"]:
        name = state["id"]
        if name not in observed:
            gaps.append(f"state {name}: no observation")
        else:
            try:
                check_receipt(root, record, state, observed[name], failures, gaps)
            except Unresolved as problem:
                gaps.append(str(problem))
        if name in judged:
            check_judgment(record, state, judged[name], failures, gaps)
        elif state["claim"] is not None:
            gaps.append(f"state {name}: no independent judgment")
    return failures, gaps


def main(args):
    if len(args) == 3 and args[1] == "--root":
        name, _, root = args
    elif len(args) == 3 and args[0] == "--root":
        _, root, name = args
    else:
        name = root = ""
    folder = os.path.abspath(root)
    if (not root or not re.fullmatch(PATH, name)
            or os.path.islink(folder) or not os.path.isdir(folder)):
        print("usage: python3 -I scripts/evidence.py RECORD.json --root BUILD_DIR\n"
              "RECORD.json is a plain relative path inside BUILD_DIR, a real directory.")
        return USAGE
    try:
        record = parse(read_plain(folder, name, JSON_LIMIT), "record")
        check_record(record)
        if record["kind"] == "plan":
            print("PLAN ONLY: nothing was observed and no listed file was read.")
            for state in record["states"] if record["build"] else []:
                print(f"binding {state['id']} {binding(record, state)}")
            return PLAN
        failures, gaps = audit(folder, record)
    except Unresolved as problem:
        failures, gaps = [], [str(problem)]
    for word, problems in (("FAILED", failures), ("UNRESOLVED", gaps)):
        for problem in problems:
            print(f"{word}: {problem}")
    if failures or gaps:
        return FAILED if failures else UNRESOLVED
    print("CONSISTENT: the record, receipts and listed files agree.\n"
          "This does not prove that anyone viewed the page or approved it.")
    return CONSISTENT


if __name__ == "__main__":
    try:
        code = main(sys.argv[1:])
    except Exception as error:  # Python would exit 1, which here means failed.
        print(f"UNRESOLVED: unexpected {type(error).__name__}")
        code = UNRESOLVED
    sys.exit(code)
