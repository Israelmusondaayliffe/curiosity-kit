"""Check the structure of one optional saved route record.

Usage: python3 scripts/check_route.py FILE
"""
import json
import math
import os
import stat
import sys

MAX_BYTES = 262144
PREVIS_ROUTES = ("previs", "previs-to-sequence")
PREVIS_RUNTIMES = ("prompt-only", "external")
RUNTIMES = ("hyperframes", "remotion") + PREVIS_RUNTIMES
ROUTES = (
    "faceless-explainer",
    "product-launch",
    "pr-story",
    "website-capture",
    "music-visualization",
    "slideshow",
    "motion-graphics",
    "general-video",
) + PREVIS_ROUTES


class InputRefused(Exception):
    """Carry a fixed message that is safe to print."""


def _is_text(value):
    return isinstance(value, str) and bool(value.strip())


def _has_nonfinite(data):
    # An explicit stack handles deep or self-referencing data without recursion.
    stack, seen = [data], set()
    while stack:
        value = stack.pop()
        if isinstance(value, float):
            if not math.isfinite(value):
                return True
        elif isinstance(value, (dict, list, tuple)) and id(value) not in seen:
            seen.add(id(value))
            stack.extend(value.values() if isinstance(value, dict) else value)
    return False


def validate(data):
    """Return structural problems in parsed data, or an empty list."""
    if not isinstance(data, dict):
        return ["record: must be a JSON object"]

    errors = []
    for name in ("route", "objective", "rationale", "runtime"):
        if not _is_text(data.get(name)):
            errors.append(name + ": required nonblank text")
    for name in ("duration_seconds", "width", "height"):
        value = data.get(name)
        # bool is a subclass of int, so compare the exact type.
        if type(value) is not int or value < 1:
            errors.append(name + ": required positive integer")

    route = data.get("route")
    runtime = data.get("runtime")
    if _is_text(route) and route not in ROUTES:
        errors.append("route: not a supported choice")
    if _is_text(runtime):
        if runtime not in RUNTIMES:
            errors.append("runtime: not a supported choice")
        elif route in PREVIS_ROUTES and runtime not in PREVIS_RUNTIMES:
            errors.append("runtime: previs routes accept only prompt-only or external")

    owners = data.get("skills")
    if not isinstance(owners, list) or not owners or not all(map(_is_text, owners)):
        errors.append("skills: required nonempty array of nonblank owner strings")
    if _has_nonfinite(data):
        errors.append("record: numbers must be finite")
    return errors


def _unique_object(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise InputRefused("json: repeated object key")
    return record


def _refuse_constant(_name):
    raise InputRefused("json: nonfinite number")


def _finite_float(text):
    # A literal such as 1e999 overflows to infinity without a NaN or Infinity token.
    value = float(text)
    if not math.isfinite(value):
        raise InputRefused("json: nonfinite number")
    return value


def _read(path):
    flags = os.O_RDONLY
    for name in ("O_NONBLOCK", "O_NOCTTY", "O_CLOEXEC", "O_BINARY"):
        flags |= getattr(os, name, 0)
    descriptor = os.open(path, flags)
    try:
        # Inspect the opened object so a path swap cannot bypass the check.
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            raise InputRefused("file: must be a regular file")
        content = bytearray()
        while len(content) <= MAX_BYTES:
            chunk = os.read(descriptor, MAX_BYTES + 1 - len(content))
            if not chunk:
                return bytes(content)
            content += chunk
        raise InputRefused("file: larger than 262144 bytes")
    finally:
        os.close(descriptor)


MAX_DEPTH = 128


def _check_depth(text):
    # Count open arrays and objects outside strings; the root counts as one.
    # A linear scan gives the same limit on every Python, unlike RecursionError.
    depth, in_string, escaped = 0, False, False
    for char in text:
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char in "[{":
            depth += 1
            if depth > MAX_DEPTH:
                raise InputRefused("json: nested too deeply")
        elif char in "]}":
            depth -= 1


def _load(path):
    try:
        text = _read(path).decode("utf-8")
        _check_depth(text)
        return json.loads(
            text,
            object_pairs_hook=_unique_object,
            parse_constant=_refuse_constant,
            parse_float=_finite_float,
        )
    except OSError:
        raise InputRefused("file: could not be opened or read") from None
    except UnicodeDecodeError:
        raise InputRefused("file: must be UTF-8 text") from None
    except ValueError:
        raise InputRefused("json: malformed input") from None
    except RecursionError:
        raise InputRefused("json: nested too deeply") from None


def main(args):
    try:
        if len(args) != 1:
            raise InputRefused("arguments: provide exactly one FILE")
        errors = validate(_load(args[0]))
        status = 1 if errors else 0
    except InputRefused as refusal:
        errors = [str(refusal)]
        status = 2
    print(json.dumps({"valid": not errors, "errors": errors}))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
