#!/usr/bin/env python3
"""Check a saved Markdown prompt pack. Reads local files only."""
import argparse
import json
import math
import os
import re
import stat
import sys
from datetime import date
from fractions import Fraction

MAX_BYTES = 2 * 1024 * 1024
MAX_NOTES = 100
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
MISPLACED_FENCE = re.compile(
    r"[\s>]*(?:(?:[-*+]|[0-9]{1,9}[.)])\s+)*(?:`{3,}[^`]*|~{3,}.*)$")
INNER_FENCE = re.compile(r"(?m)^[ \t]*(?:`{3}|~{3})")
PLACEHOLDER = re.compile(
    r"\{\{|\$\{|\{\s*\}|\[\s*\]|<\s*>"
    r"|\{\s*[A-Za-z_][\w .-]{0,80}\}"
    r"|\[(?!(?i:image|video|audio|shot|scene|reference) ?[0-9]{1,3}\])"
    r"[A-Za-z_][^\[\]\n]{0,80}\]"
    r"|(?<!\w)_{3,}(?!\w)"
    r"|\b(?:TODO|TBD|FIXME|PLACEHOLDER|XXX+)\b"
    r"|\b(?:YOUR|INSERT)_[A-Z0-9_]+\b"
    r"|\b(?i:insert)\b[^.\n]{0,60}\b(?i:here)\b")
ANGLE_SLOT = re.compile(r"<([A-Za-z_][^<>:\n]{0,80})>")
CLOSING_TAG = re.compile(r"</([A-Za-z_][^<>\s]{0,80})>")
PARAMETER = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,39}")
VERSION = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,31}")
RATIO = re.compile(r"([1-9][0-9]{0,5}):([1-9][0-9]{0,5})")
NUMBER = re.compile(r"-?(?:[0-9]{1,15}(?:\.[0-9]{1,15})?|\.[0-9]{1,15})")
URL_BEFORE = r'''(?<![^\s(\[<"'`\u2018\u201c])'''
URL_AFTER = r'''(?=(?:::-?[0-9.]+)?[)\]>"'`\u2019\u201d.,;:!?]*(?:\s|$))'''
NAME_BEFORE = r"(?<![\w@#%&=+~/\\.-])"
NAME_AFTER = r"(?![\w@#%&=+~/\\-]|[.?:]\w)"
# Names read as taking values in saved text. This says nothing about live support.
ONE_VALUE = frozenset(
    "ar aspect v version s stylize c chaos w weird iw sw sv cw ow seed q quality "
    "stop r repeat style exp bs motion end".split())
SOME_VALUES = frozenset("no sref cref oref".split())
VERSION_NAMES = ("v", "version")
OPTIONAL = "documented_controls_not_added_automatically"
GROUPS = ("supported", OPTIONAL, "unsupported")
ENTRY_FIELDS = {"name", "aliases", "min", "max", "values"}


def note(notes, text):
    if len(notes) < MAX_NOTES:
        notes.append(text)
    elif len(notes) == MAX_NOTES:
        notes.append("further findings omitted")


def read_file(path):
    if not stat.S_ISREG(os.lstat(path).st_mode):
        raise OSError("not a regular file")
    with open(path, "rb") as handle:
        return handle.read(MAX_BYTES + 1)


def decode(data):
    if len(data) > MAX_BYTES:
        raise ValueError("file exceeds the 2 MiB limit")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError("file is not valid UTF-8") from None


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate key in a JSON object")
    return result


def number(text):
    if len(text) > 400 or not math.isfinite(float(text)):
        raise ValueError("number is nonfinite or too long")
    return float(text) if re.search(r"[.eE]", text) else int(text)


def refuse_constant(_):
    raise ValueError("nonfinite number")


def parse(text):
    try:
        value = json.loads(text, object_pairs_hook=unique, parse_int=number,
                           parse_float=number, parse_constant=refuse_constant)
    except json.JSONDecodeError as error:
        raise ValueError(f"malformed JSON at line {error.lineno} "
                         f"column {error.colno}") from None
    except RecursionError:
        raise ValueError("JSON nesting is too deep") from None
    if not isinstance(value, dict):
        raise ValueError("expected one JSON object")
    return value


def fenced_blocks(text):
    blocks, marker, info, body = [], "", "", []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        match = FENCE.fullmatch(line)
        if marker:
            if (match and match[1][0] == marker[0]
                    and len(match[1]) >= len(marker) and not match[2].strip()):
                blocks.append((marker, info, "\n".join(body)))
                marker = ""
            else:
                body.append(line)
        elif match and not (match[1][0] == "`" and "`" in match[2]):
            marker, info, body = match[1], match[2].strip(), []
        elif MISPLACED_FENCE.match(line):
            raise ValueError("a code fence is indented or nested, "
                             "move it to the left margin")
    if marker:
        raise ValueError("a code fence is not closed")
    return blocks


def text_prompts(text, errors, warnings):
    prompts, other = [], 0
    for marker, info, body in fenced_blocks(text):
        label = info.split()[0].lower() if info else ""
        if label == "text":
            prompts.append(body)
            where = f"prompt {len(prompts)}"
            if marker != "```":
                note(errors, f"{where}: fence must be exactly three backticks")
            if INNER_FENCE.search(body):
                note(errors, f"{where}: contains another fence, "
                             "close the earlier block first")
        elif label:
            other += 1
        else:
            note(errors, "a code block has no label, mark prompt blocks as text")
    if other:
        note(warnings, f"{other} code blocks with other labels were not checked")
    if not prompts:
        note(errors, "no text prompt block found")
    return prompts


def quantity(value):
    text = str(value)
    ratio = RATIO.fullmatch(text)
    if ratio:
        return "ratio", Fraction(int(ratio[1]), int(ratio[2]))
    return ("number", Fraction(text)) if NUMBER.fullmatch(text) else None


def entry_rule(entry, where, errors):
    rule = {}
    for key in ("min", "max"):
        if key in entry:
            amount = quantity(entry[key])
            if amount is None:
                note(errors, f"{where}: {key} must be a number or a W:H string")
            else:
                rule[key] = amount
    if len(rule) == 2 and (rule["min"][0] != rule["max"][0]
                           or rule["min"][1] > rule["max"][1]):
        note(errors, f"{where}: min and max do not form a range")
    if "values" in entry:
        values = entry["values"]
        if (isinstance(values, list) and values
                and all(isinstance(item, str) and item for item in values)):
            rule["values"] = values
        else:
            note(errors, f"{where}: values must be a nonempty array of strings")
    return rule


def within(value, rule):
    if "values" in rule and value not in rule["values"]:
        return False
    amount = quantity(value)
    for key in ("min", "max"):
        if key in rule:
            kind, limit = rule[key]
            if amount is None or amount[0] != kind:
                return False
            if (amount[1] < limit) if key == "min" else (amount[1] > limit):
                return False
    return True


def read_parameters(listed, errors, warnings):
    rules, extra = {}, False
    for group in GROUPS:
        entries = listed.get(group, [])
        if not isinstance(entries, list):
            note(errors, f"profile parameters.{group} must be an array")
            continue
        for position, entry in enumerate(entries, 1):
            where = f"profile {group} entry {position}"
            if isinstance(entry, str):
                entry = {"name": entry}
            aliases = entry.get("aliases", []) if isinstance(entry, dict) else None
            names = [entry.get("name")] + aliases if isinstance(aliases, list) else [None]
            if not all(isinstance(name, str) for name in names):
                note(errors, f"{where}: needs a name string and an array of alias strings")
                continue
            extra = extra or bool(set(entry) - ENTRY_FIELDS)
            rule = entry_rule(entry, where, errors)
            names = [name[2:] if name.startswith("--") else name for name in names]
            names = [name for name in names if PARAMETER.fullmatch(name)]
            if not names:
                note(warnings, f"{where}: has no enforceable parameter name")
            for name in names:
                if rules.get(name, (group,))[0] != group:
                    note(errors, f"{where}: name also appears in another group")
                rules[name] = (group, rule)
    if extra:
        note(warnings, "extra fields on profile parameters were not enforced")
    return rules


def read_dates(data, errors, warnings):
    checked, limit, day = data.get("checked_on"), data.get("freshness_days"), None
    if checked is None:
        note(warnings, "profile has no checked_on date, so its age is unknown")
    else:
        try:
            if not (isinstance(checked, str)
                    and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", checked)):
                raise ValueError
            day = date.fromisoformat(checked)
        except ValueError:
            note(errors, "profile checked_on must be a real YYYY-MM-DD date")
            checked = None
    if limit is None:
        note(warnings, "profile has no freshness_days window")
    elif type(limit) is not int or not 0 <= limit <= 36500:
        note(errors, "profile freshness_days must be a whole number from 0 to 36500")
        limit = None
    if day:
        age = (date.today() - day).days
        if age < 0:
            note(warnings, "profile checked_on is later than this computer's date")
        elif limit is not None and age > limit:
            note(warnings, "profile is older than its freshness window")
    return checked


def read_profile(data, errors, warnings):
    note(warnings, "profile is a saved snapshot, so live support stays unverified")
    if data.get("status") != "historical_snapshot":
        note(warnings, "profile status is not historical_snapshot, "
                       "it is still treated as a snapshot")
    if data.get("authoritative_for_current_runtime") is not False:
        note(warnings, "profile does not disclaim current runtime authority, "
                       "none is granted")
    model = data.get("default_model")
    model = model if isinstance(model, dict) else {}
    version, name = model.get("version_value"), model.get("name")
    if not (isinstance(version, str) and VERSION.fullmatch(version)):
        note(errors, "profile default_model.version_value must be a short version string")
        version = None
    if name is None:
        name = version
    elif not (isinstance(name, str) and name.strip() and len(name) <= 80
              and name.isprintable()):
        note(errors, "profile default_model.name must be a short printable string")
        name = None
    capabilities = data.get("capabilities", {})
    multi = None
    if isinstance(capabilities, dict):
        multi = capabilities.get("multi_prompting")
    else:
        note(errors, "profile capabilities must be an object")
    if multi is not None and not isinstance(multi, bool):
        note(errors, "profile capabilities.multi_prompting must be true or false")
    listed = data.get("parameters", {})
    if not isinstance(listed, dict):
        note(errors, "profile parameters must be an object")
        listed = {}
    return {"name": name, "version": version, "multi": multi,
            "checked_on": read_dates(data, errors, warnings),
            "rules": read_parameters(listed, errors, warnings),
            "closed": bool(listed.get("supported"))}


def split_parameters(prompt):
    words, found = [], []
    for token in prompt.split():
        if token.startswith("--"):
            found.append((token[2:], []))
        else:
            (found[-1][1] if found else words).append(token)
    return words, found


def has_placeholder(text):
    closed = set(CLOSING_TAG.findall(text))
    return bool(PLACEHOLDER.search(text)) or any(
        match[1].split()[0] not in closed for match in ANGLE_SLOT.finditer(text))


def check_parameter(where, name, values, profile, errors, warnings):
    if not PARAMETER.fullmatch(name):
        note(errors, f"{where}: malformed or dangling")
        return
    if name in ONE_VALUE and len(values) != 1:
        note(errors, f"{where}: needs exactly one value")
        return
    if name in SOME_VALUES and not values:
        note(errors, f"{where}: needs a value")
        return
    if name in ("ar", "aspect") and not RATIO.fullmatch(values[0]):
        note(errors, f"{where}: needs a whole-number ratio such as 3:2")
        return
    if profile is None:
        return
    group, rule = profile["rules"].get(name, (None, {}))
    if group == "unsupported":
        note(errors, f"{where}: unsupported in the profile")
    elif group is None:
        if profile["closed"] and name not in VERSION_NAMES:
            note(errors, f"{where}: not listed in the profile")
    else:
        if rule and not (values and all(within(item, rule) for item in values)):
            note(errors, f"{where}: outside the profile limits")
        if group == OPTIONAL:
            note(warnings, f"{where}: optional control, confirm it was requested")


def check_prompt(where, prompt, args, profile, errors, warnings):
    if not any(char.isalnum() for char in prompt):
        note(errors, f"{where}: prompt is empty")
        return
    scan = prompt
    for position, pattern in enumerate(args.expect_reference, 1):
        if not pattern.search(prompt):
            note(errors, f"{where}: expected reference {position} has no exact match")
        scan = pattern.sub(" ", scan)
    if has_placeholder(scan):
        note(errors, f"{where}: contains an unfilled placeholder")
    words, found = split_parameters(prompt)
    if words.count("/imagine") > 1:
        note(errors, f"{where}: holds more than one prompt")
    description = " ".join(words).replace("/imagine", " ").replace("prompt:", " ")
    if not any(char.isalnum() for char in description):
        note(errors, f"{where}: has no description before its parameters")
    for position, (name, values) in enumerate(found, 1):
        check_parameter(f"{where} parameter {position}", name, values,
                        profile, errors, warnings)
    versions = [values for name, values in found if name in VERSION_NAMES]
    if len(versions) > 1:
        note(errors, f"{where}: has more than one version parameter")
    if profile is None:
        return
    if not versions and args.require_version:
        note(errors, f"{where}: version parameter is missing")
    if profile["version"] is not None and any(
            len(values) == 1 and values[0] != profile["version"]
            for values in versions):
        note(errors, f"{where}: version differs from the profile")
    if profile["multi"] is False and any("::" in word for word in words):
        note(errors, f"{where}: multi-prompt separator is disallowed by the profile")


def report(code, errors, warnings=(), count=0, expected=None, profile=None):
    profile = profile or {}
    print(json.dumps({
        "valid": code == 0,
        "prompt_count": count,
        "expected_count": expected,
        "warnings": list(warnings),
        "errors": errors,
        "live_model_verified": False,
        "current_compatibility_established": False,
        "profile_model": profile.get("name"),
        "profile_checked_on": profile.get("checked_on"),
        "parameter_validation": ("profile_snapshot" if profile.get("rules")
                                 else "structural_only"),
    }, indent=2))
    return code


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # The standard message can repeat argument values.
        sys.exit(report(2, ["usage: invalid arguments, run with --help"]))


def positive_count(text):
    if not re.fullmatch(r"[1-9][0-9]{0,4}", text):
        raise argparse.ArgumentTypeError("invalid count")
    return int(text)


def exact_reference(text):
    if not text or text != text.strip():
        raise argparse.ArgumentTypeError("invalid reference")
    if "://" in text:
        return re.compile(URL_BEFORE + re.escape(text) + URL_AFTER)
    return re.compile(NAME_BEFORE + re.escape(text) + NAME_AFTER)


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("pack", metavar="PACK", help="saved Markdown prompt pack")
    parser.add_argument("--count", type=positive_count, metavar="N",
                        help="exact number of prompts, from 1 to 99999")
    parser.add_argument("--expect-reference", type=exact_reference, action="append",
                        default=[], metavar="STRING",
                        help="exact reference that every prompt must hold, repeatable")
    parser.add_argument("--profile", metavar="PATH",
                        help="JSON snapshot of a model family's documented controls")
    parser.add_argument("--require-current-version", "--require-profile-version",
                        dest="require_version", action="store_true",
                        help="require the version recorded in the profile")
    args = parser.parse_args()
    if args.require_version and args.profile is None:
        return report(2, ["usage: a version requirement needs --profile"])
    try:
        pack_data = read_file(args.pack)
        profile_data = None if args.profile is None else read_file(args.profile)
    except OSError:
        return report(2, ["usage: pack or profile is not a readable regular file"])

    errors, warnings, prompts, profile = [], [], [], None
    if profile_data is not None:
        try:
            profile = read_profile(parse(decode(profile_data)), errors, warnings)
        except ValueError as error:
            note(errors, f"profile: {error}")
    try:
        prompts = text_prompts(decode(pack_data), errors, warnings)
    except ValueError as error:
        note(errors, f"pack: {error}")
    if args.count is not None and len(prompts) != args.count:
        note(errors, "prompt count does not match the expected count")
    for position, prompt in enumerate(prompts, 1):
        check_prompt(f"prompt {position}", prompt, args, profile, errors, warnings)
    return report(1 if errors else 0, errors, warnings, len(prompts),
                  args.count, profile)


if __name__ == "__main__":
    sys.exit(main())
