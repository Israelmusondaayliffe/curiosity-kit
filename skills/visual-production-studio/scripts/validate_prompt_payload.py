#!/usr/bin/env python3
"""Check the structure of saved JSON prompts. Reads local input only."""
import argparse
import json
import math
import os
import re
import stat
import sys

MAX_BYTES = 8 * 1024 * 1024
MAX_FILES = 500
MAX_PROMPTS = 10000
MAX_NOTES = 100
MISSING = object()
INDEX = re.compile(r"0|[1-9][0-9]{0,6}")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
MISPLACED_FENCE = re.compile(
    r"[\s>]*(?:(?:[-*+]|[0-9]{1,9}[.)])\s+)*(?:`{3,}[^`]*|~{3,}.*)$")
SCOPE = ("Saved structure only: JSON syntax, prompt count, required paths and "
         "equal paths. Creative quality and service support are not checked.")


def note(notes, text):
    if len(notes) < MAX_NOTES:
        notes.append(text)
    elif len(notes) == MAX_NOTES:
        notes.append("further findings omitted")


def read_file(path, limit):
    if not stat.S_ISREG(os.lstat(path).st_mode):
        raise OSError("not a regular file")
    with open(path, "rb") as handle:
        return handle.read(limit + 1)


def decode(data, limit):
    if len(data) > limit:
        raise ValueError("input exceeds the 8 MiB total limit")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError("input is not valid UTF-8") from None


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
        return json.loads(text, object_pairs_hook=unique, parse_int=number,
                          parse_float=number, parse_constant=refuse_constant)
    except json.JSONDecodeError as error:
        raise ValueError(f"malformed JSON at line {error.lineno} "
                         f"column {error.colno}") from None
    except RecursionError:
        raise ValueError("JSON nesting is too deep") from None


def fenced_blocks(text):
    blocks, marker, info, body = [], "", "", []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        match = FENCE.fullmatch(line)
        if marker:
            if (match and match[1][0] == marker[0]
                    and len(match[1]) >= len(marker) and not match[2].strip()):
                blocks.append((info, "\n".join(body)))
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


def folder_sources(folder, issues):
    names = sorted(name for name in os.listdir(folder)
                   if name.lower().endswith(".json") and not name.startswith("."))
    if not names:
        raise ValueError("folder has no top-level JSON files")
    if len(names) > MAX_FILES:
        raise ValueError("folder has more than 500 JSON files")
    found, left = [], MAX_BYTES
    for position, name in enumerate(names, 1):
        try:
            data = read_file(os.path.join(folder, name), left)
            found.append((position, decode(data, left)))
            left -= len(data)
        except OSError:
            note(issues, f"source {position}: not a readable regular file")
        except ValueError as error:
            note(issues, f"source {position}: {error}")
    return found


def sources(name, issues):
    if name == "-":
        if sys.stdin is None:
            raise OSError("no standard input")
        data = sys.stdin.buffer.read(MAX_BYTES + 1)
    elif os.path.isdir(name):
        return folder_sources(name, issues)
    else:
        data = read_file(name, MAX_BYTES)
    text = decode(data, MAX_BYTES)
    suffix = os.path.splitext(name)[1].lower()
    looks_json = text.lstrip()[:1] in ("{", "[")
    if suffix == ".json" or (looks_json and suffix not in (".md", ".markdown")):
        return [(1, text)]
    blocks = [body for info, body in fenced_blocks(text)
              if info and info.split()[0].lower() == "json"]
    if not blocks:
        raise ValueError("no JSON fenced block found")
    return list(enumerate(blocks, 1))


def prompt_items(value):
    if isinstance(value, dict):
        value = value["prompts"] if "prompts" in value else [value]
    if not isinstance(value, list) or not value:
        raise ValueError("expected a prompt object, a nonempty array of objects "
                         "or an object with a nonempty prompts array")
    if len(value) > MAX_PROMPTS:
        raise ValueError("more than 10000 prompts in one source")
    return value


def lookup(value, parts):
    for part in parts:
        if isinstance(value, dict) and part in value:
            value = value[part]
        elif (isinstance(value, list) and INDEX.fullmatch(part)
              and int(part) < len(value)):
            value = value[int(part)]
        else:
            return MISSING
    return value


def populated(value):
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, dict):
        return any(populated(item) for item in value.values())
    if isinstance(value, list):
        return any(populated(item) for item in value)
    return value is not None


def same(left, right):
    if isinstance(left, bool) or isinstance(right, bool):
        return left is right
    if isinstance(left, dict) and isinstance(right, dict):
        return (left.keys() == right.keys()
                and all(same(left[key], right[key]) for key in left))
    if isinstance(left, list) and isinstance(right, list):
        return (len(left) == len(right)
                and all(same(a, b) for a, b in zip(left, right)))
    return left == right


def check_paths(prompts, required, equal, issues):
    for option, parts in enumerate(required, 1):
        for label, prompt in prompts:
            value = lookup(prompt, parts)
            if value is MISSING:
                note(issues, f"{label}: required path {option} is missing")
            elif not populated(value):
                note(issues, f"{label}: required path {option} is empty")
    for option, parts in enumerate(equal, 1):
        first = None
        for label, prompt in prompts:
            value = lookup(prompt, parts)
            if value is MISSING:
                note(issues, f"{label}: equality path {option} is missing")
            elif first is None:
                first = (label, value)
            elif not same(first[1], value):
                note(issues, f"{label}: equality path {option} "
                             f"differs from {first[0]}")


def check(args):
    issues, prompts, texts = [], [], []
    try:
        texts = sources(args.input, issues)
    except ValueError as error:
        note(issues, f"input: {error}")
    for source, text in texts:
        try:
            items = prompt_items(parse(text))
        except ValueError as error:
            note(issues, f"source {source}: {error}")
            continue
        for position, item in enumerate(items, 1):
            label = f"source {source} prompt {position}"
            if isinstance(item, dict) and item:
                prompts.append((label, item))
            else:
                note(issues, f"{label}: expected a nonempty object")
    if args.expect_count is not None and len(prompts) != args.expect_count:
        note(issues, "prompt count does not match the expected count")
    try:
        check_paths(prompts, args.require_path, args.equal_path, issues)
    except RecursionError:
        note(issues, "input: JSON nesting is too deep to compare")
    return len(prompts), issues


def report(code, count, issues):
    print(json.dumps({"valid": code == 0, "prompt_count": count,
                      "issues": issues, "scope": SCOPE}, indent=2))
    return code


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # The standard message can repeat argument values.
        sys.exit(report(2, 0, ["usage: invalid arguments, run with --help"]))


def positive_count(text):
    if not re.fullmatch(r"[1-9][0-9]{0,4}", text):
        raise argparse.ArgumentTypeError("invalid count")
    return int(text)


def dotted_path(text):
    parts = text.split(".")
    if not all(part.strip() for part in parts):
        raise argparse.ArgumentTypeError("invalid path")
    return parts


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("input", metavar="INPUT",
                        help="JSON file, Markdown file, folder of JSON files, or -")
    parser.add_argument("--expect-count", type=positive_count, metavar="N",
                        help="exact number of prompts, from 1 to 99999")
    parser.add_argument("--require-path", type=dotted_path, action="append",
                        default=[], metavar="PATH",
                        help="dotted path that every prompt must fill, repeatable")
    parser.add_argument("--equal-path", type=dotted_path, action="append",
                        default=[], metavar="PATH",
                        help="dotted path that must match across prompts, repeatable")
    args = parser.parse_args()
    try:
        count, issues = check(args)
    except OSError:
        return report(2, 0, ["usage: input is not a readable regular file or folder"])
    return report(1 if issues else 0, count, issues)


if __name__ == "__main__":
    sys.exit(main())
