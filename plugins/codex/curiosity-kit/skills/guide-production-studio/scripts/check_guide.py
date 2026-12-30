#!/usr/bin/env python3
"""Check guide records, reviews, text patterns and local links. Reads only."""

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path, PureWindowsPath
from urllib.parse import unquote

_AUDIENCES = ("author", "presenter", "participant", "public")
_MODES = ("direct", "transform")
_KINDS = ("claim", "example", "visual")
_STATES = ("observed", "documented", "derived", "illustrative", "unresolved")

_NEWLINE = re.compile(r"\r\n?")
# Inline destination after "](", allowing one level of balanced parentheses.
_LINK = re.compile(r"\]\(([^()\n]*(?:\([^()\n]*\)[^()\n]*)*)\)")
_TITLE = re.compile(r"\s(?:\"[^\"]*\"|'[^']*')$")
_SKIPPED_TARGETS = ("http://", "https://", "mailto:", "tel:", "#")

_PRIVATE_PATH = re.compile(
    r"(?<![\w.~-])[\\/](?:Users|home|workspaces?)[\\/]"
    r"|\b(?i:[a-z]:[\\/]+users[\\/])"
    r"|(?<!\w)\.(?:codex|claude)[\\/]"
    r"|(?:CODEX|CLAUDE)-OUTPUTS[\\/]"
)
_PLACEHOLDER = re.compile(r"\b(?:TODO|TBD)\b|\[INSERT|(?i:\[insert\s)")
_PRODUCTION_NOTE = re.compile(
    r"\b(?:internal[\s-]+reviewer|author[\s-]+only|private[\s-]+presenter)",
    re.IGNORECASE,
)

_LIMITS = {
    "record": "Checks declared fields, references and file presence. "
    "It does not verify that any declaration is true.",
    "review": "Checks declared fields and file digests. "
    "It does not verify who reviewed, observed or approved anything.",
    "scan": "Matches a short list of text patterns and supplied literals. "
    "No match does not mean the text is private-safe or finished.",
    "links": "Checks simple inline Markdown links to local files. "
    "It does not check web addresses, headings or other link forms.",
}


def _has_text(value):
    return isinstance(value, str) and bool(value.strip())


def _is_text_list(value):
    return isinstance(value, list) and all(_has_text(entry) for entry in value)


_BOOLEAN = (lambda v: isinstance(v, bool), "must be true or false")
_TEXT = (_has_text, "must be a nonblank string")
_OPTIONAL_TEXT = (
    lambda v: v is None or isinstance(v, str),
    "must be a string when present",
)
_TEXT_LIST = (_is_text_list, "must be an array of nonblank strings")
_AUDIENCE_LIST = (
    lambda v: isinstance(v, list) and all(entry in _AUDIENCES for entry in v),
    "must be an array of allowed audiences",
)

# Each field maps to its test and the reason reported when the test fails.
_FIELDS = {
    "sources": {
        "may_inform": _BOOLEAN,
        "attribution_required": _BOOLEAN,
        "direct_audiences": _AUDIENCE_LIST,
        "transform_audiences": _AUDIENCE_LIST,
    },
    "artifacts": {
        "audience": (lambda v: v in _AUDIENCES, "must be an allowed audience"),
        "path": _TEXT,
    },
    "items": {
        "kind": (lambda v: v in _KINDS, "must be claim, example or visual"),
        "state": (lambda v: v in _STATES, "must be an allowed state"),
        "mode": (lambda v: v in _MODES, "must be direct or transform"),
        "source_ids": _TEXT_LIST,
        "evidence_ids": _TEXT_LIST,
        "artifact_ids": (
            lambda v: _is_text_list(v) and bool(v),
            "must be a nonempty array of nonblank strings",
        ),
        "observation": _OPTIONAL_TEXT,
        "attribution": _OPTIONAL_TEXT,
    },
    "review": {
        "kind": (
            lambda v: v in ("author", "independent", "human"),
            "must be author, independent or human",
        ),
        "verdict": (
            lambda v: v in ("draft", "ready", "blocked"),
            "must be draft, ready or blocked",
        ),
        "evidence": _TEXT_LIST,
        "unresolved_criticals": _TEXT_LIST,
        "learner_observed": _BOOLEAN,
        "human_approved": _BOOLEAN,
        "artifacts": (
            lambda v: isinstance(v, list) and bool(v),
            "must be a nonempty array",
        ),
    },
    "review_artifacts": {
        "path": _TEXT,
        "sha256": (
            lambda v: isinstance(v, str) and bool(re.fullmatch(r"[0-9a-f]{64}", v)),
            "must be 64 lowercase hexadecimal characters",
        ),
    },
}


def _field_errors(row, shape, prefix=""):
    return [
        f"{prefix}{field}: {reason}"
        for field, (test, reason) in _FIELDS[shape].items()
        if not test(row.get(field))
    ]


def _find_file(root, base, value):
    """Return (file, None) or (None, reason). The reason never names the path."""
    try:
        # The Windows anchor also catches a leading slash, on every platform.
        if PureWindowsPath(value).anchor:
            return None, "path is absolute and leaves root"
        boundary = Path(root).resolve()
        target = (Path(base) / value).resolve()
        if target != boundary and boundary not in target.parents:
            return None, "path leaves root"
        # resolve() drops missing parents, trailing slashes and final dots.
        if os.path.isfile(os.path.join(base, value)):
            return target, None
    except (OSError, RuntimeError, TypeError, ValueError):
        pass  # Symlink loops, unreadable folders and impossible names land here.
    return None, "path is not an existing regular file"


def _read_text(path):
    path = Path(path)
    if not path.is_file():
        raise OSError("not a regular file")
    return path.read_bytes().decode("utf-8-sig")


def check_record(data, root):
    """Return findings for a source, artifact and item record."""
    if not isinstance(data, dict):
        return ["record: must be an object"]
    errors = []
    index = {"sources": {}, "artifacts": {}, "items": {}}
    for name, positions in index.items():
        rows = data.get(name)
        if not isinstance(rows, list):
            errors.append(f"{name}: must be an array")
            continue
        for position, row in enumerate(rows):
            where = f"{name}[{position}]"
            if not isinstance(row, dict):
                errors.append(f"{where}: must be an object")
                continue
            key = row.get("id")
            if not _has_text(key):
                errors.append(f"{where}.id: must be a nonblank string")
            elif key in positions:
                errors.append(f"{where}.id: duplicate id within {name}")
            else:
                positions[key] = position
            errors.extend(_field_errors(row, name, f"{where}."))
    if errors:
        return errors  # References and permissions need a sound shape first.

    sources, artifacts, items = data["sources"], data["artifacts"], data["items"]
    for position, artifact in enumerate(artifacts):
        _, reason = _find_file(root, root, artifact["path"])
        if reason:
            errors.append(f"artifacts[{position}].path: {reason}")

    # Source sets are integers with one bit per source position, so shared
    # evidence merges once per edge instead of being walked again per item.
    blocked = credited = 0
    allowed = {(mode, audience): 0 for mode in _MODES for audience in _AUDIENCES}
    for position, source in enumerate(sources):
        bit = 1 << position
        if not source["may_inform"]:
            blocked |= bit
        if source["attribution_required"]:
            credited |= bit
        for mode in _MODES:
            for audience in source[f"{mode}_audiences"]:
                allowed[mode, audience] |= bit

    reached = [0] * len(items)
    waiting = [0] * len(items)
    users = [[] for _ in items]
    for position, item in enumerate(items):
        for field, name in (
            ("source_ids", "sources"),
            ("evidence_ids", "items"),
            ("artifact_ids", "artifacts"),
        ):
            for slot, key in enumerate(item[field]):
                if key not in index[name]:
                    errors.append(
                        f"items[{position}].{field}[{slot}]: unresolved reference"
                    )
        for key in item["source_ids"]:
            if key in index["sources"]:
                reached[position] |= 1 << index["sources"][key]
        needs = {
            index["items"][key]
            for key in item["evidence_ids"]
            if key in index["items"]
        }
        waiting[position] = len(needs)
        for need in needs:
            users[need].append(position)

    settled = [position for position, count in enumerate(waiting) if count == 0]
    for position in settled:  # The list grows as evidence settles.
        for user in users[position]:
            reached[user] |= reached[position]
            waiting[user] -= 1
            if waiting[user] == 0:
                settled.append(user)

    for position, item in enumerate(items):
        where = f"items[{position}]"
        if item["state"] == "observed" and not _has_text(item.get("observation")):
            errors.append(f"{where}.observation: observed state needs nonblank text")
        if waiting[position]:
            errors.append(
                f"{where}.evidence_ids: cyclic evidence, or evidence behind a cycle"
            )
            continue
        mask = reached[position]
        if not mask and item["state"] != "illustrative":
            errors.append(f"{where}.source_ids: this state needs a supporting source")

        mode = item["mode"]
        problems = [(mask & blocked, "is not permitted to inform any item")]
        if not _has_text(item.get("attribution")):
            problems.append((mask & credited, "requires nonblank attribution"))
        audiences = {
            artifacts[index["artifacts"][key]]["audience"]
            for key in item["artifact_ids"]
            if key in index["artifacts"]
        }
        for audience in sorted(audiences):
            problems.append(
                (
                    mask & ~allowed[mode, audience],
                    f"disallows {mode} use for {audience}",
                )
            )
        # Only fixed kind words are printed. Any other id could be private.
        label = item["id"] if item["id"] in _KINDS else item["kind"]
        for bad, reason in problems:
            if bad:
                first = (bad & -bad).bit_length() - 1
                more = bin(bad).count("1") - 1
                suffix = f" (and {more} more reached sources)" if more else ""
                errors.append(
                    f"{label}: {where} reaches sources[{first}], "
                    f"which {reason}{suffix}"
                )
    return errors


def check_review(data, root):
    """Return findings for a review of exact file bytes."""
    if not isinstance(data, dict):
        return ["review: must be an object"]
    errors = _field_errors(data, "review")
    if errors:
        return errors

    ready = data["verdict"] == "ready"
    if (ready or data["kind"] != "author") and not data["evidence"]:
        errors.append("evidence: required for this kind or verdict")
    if ready and data["unresolved_criticals"]:
        errors.append("verdict: ready conflicts with unresolved_criticals")
    if data["learner_observed"] and not _has_text(data.get("learner_evidence")):
        errors.append("learner_evidence: Learner observation needs nonblank evidence")
    if data["human_approved"]:
        decision = data.get("human_decision")
        if (
            not isinstance(decision, dict)
            or decision.get("decision") != "approved"
            or not all(_has_text(decision.get(f)) for f in ("by", "date", "evidence"))
        ):
            errors.append(
                "human_decision: Human approval needs decision approved "
                "and nonblank by, date and evidence"
            )

    for position, artifact in enumerate(data["artifacts"]):
        where = f"artifacts[{position}]"
        if not isinstance(artifact, dict):
            errors.append(f"{where}: must be an object")
            continue
        shape_errors = _field_errors(artifact, "review_artifacts", f"{where}.")
        if shape_errors:
            errors.extend(shape_errors)
            continue
        target, reason = _find_file(root, root, artifact["path"])
        if reason:
            errors.append(f"{where}.path: {reason}")
            continue
        try:
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
        except OSError:
            errors.append(f"{where}.path: file cannot be read")
            continue
        if digest != artifact["sha256"]:
            errors.append(
                f"{where}.sha256: file changed since this digest was recorded, "
                "or the digest is wrong"
            )
    return errors


def scan_text(text, audience="participant", excluded=()):
    """Return one line and category entry per matching line and category."""
    excluded = [excluded] if isinstance(excluded, str) else list(excluded)
    if (
        not isinstance(text, str)
        or audience not in _AUDIENCES
        or not all(isinstance(literal, str) for literal in excluded)
    ):
        raise ValueError("text, audience or excluded has an unsupported value")

    patterns = [
        ("private-path", _PRIVATE_PATH),
        ("unfinished-placeholder", _PLACEHOLDER),
    ]
    if audience in ("participant", "public"):
        patterns.append(("possible-production-note", _PRODUCTION_NOTE))

    text = _NEWLINE.sub("\n", text)
    found = {
        (number, category)
        for number, line in enumerate(text.split("\n"), 1)
        for category, pattern in patterns
        if pattern.search(line)
    }
    for literal in excluded:
        literal = _NEWLINE.sub("\n", literal).strip()
        if not literal:
            continue
        number, counted = 1, 0
        start = text.find(literal)
        while start >= 0:
            number += text.count("\n", counted, start)
            found.add((number, "excluded-text"))
            counted = start
            start = text.find(literal, start + 1)
    return [{"line": line, "category": category} for line, category in sorted(found)]


def check_links(path, root):
    """Return findings for simple inline links from one Markdown file."""
    try:
        text = _read_text(path)
    except (OSError, TypeError, ValueError):
        return ["guide: must be a readable UTF-8 regular file"]
    errors = []
    for number, line in enumerate(_NEWLINE.sub("\n", text).split("\n"), 1):
        for ordinal, match in enumerate(_LINK.finditer(line), 1):
            target = match.group(1).strip()
            if target.startswith("<") and ">" in target:
                target = target[1:target.index(">")]
            else:
                target = _TITLE.sub("", target).strip()
            if target.lower().startswith(_SKIPPED_TARGETS):
                continue
            # Split before decoding so an encoded # or ? stays in the file name.
            local = unquote(re.split(r"[?#]", target, maxsplit=1)[0])
            _, reason = _find_file(root, Path(path).parent, local)
            if reason:
                errors.append(f"line {number}, link {ordinal}: {reason}")
    return errors


class _UsageError(Exception):
    pass


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        # The standard message repeats the rejected argument, so drop it.
        raise _UsageError


def _unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("repeated key")
    return result


def _reject_constant(_):
    raise ValueError("not a JSON number")


def main(argv=None):
    parser = _Parser(prog="check_guide.py", description=__doc__, allow_abbrev=False)
    parser.add_argument("command", choices=tuple(_LIMITS))
    parser.add_argument("file", metavar="FILE")
    parser.add_argument("--root", default=".", metavar="DIR")
    parser.add_argument("--audience", choices=_AUDIENCES, default="participant")
    parser.add_argument("--exclude-file", metavar="FILE")
    error_type = None
    try:
        args = parser.parse_args(argv)
        if not Path(args.root).is_dir():
            raise _UsageError
        text = _read_text(args.file)
        if args.command == "scan":
            excluded = ()
            if args.exclude_file is not None:
                excluded = _read_text(args.exclude_file).splitlines()
            findings = scan_text(text, args.audience, excluded)
        elif args.command == "links":
            findings = check_links(args.file, args.root)
        else:
            data = json.loads(
                text,
                object_pairs_hook=_unique_object,
                parse_constant=_reject_constant,
            )
            check = check_record if args.command == "record" else check_review
            findings = check(data, args.root)
    except _UsageError:
        error_type = "usage"
    except UnicodeError:
        error_type = "encoding"
    except (ValueError, RecursionError):
        error_type = "invalid-json"
    except OSError:
        error_type = "unreadable"
    except Exception:  # A traceback could expose input, so report a fixed word.
        error_type = "unexpected"
    if error_type:
        report = {"status": "input-error", "error_type": error_type}
        print(json.dumps(report), file=sys.stderr)
        return 2

    if args.command == "scan":
        status = "warnings" if findings else "no-pattern-warnings"
        report = {"status": status, "findings": findings}
    else:
        status = "invalid" if findings else "consistent"
        report = {"status": status, "errors": findings}
    report["limit"] = _LIMITS[args.command]
    print(json.dumps(report, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
