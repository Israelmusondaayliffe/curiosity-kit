#!/usr/bin/env python3
"""Read one session export and report only fixed words, counts and positions.

The supported forms, the report and the resume rules are documented in
references/input-forms.md. Nothing taken from the input is printed, kept after
the run or written anywhere.
"""

import decimal
import json
import os
import stat
import sys

VERSION = "1"
FORMS = ("codex", "claude", "neutral1")
MAX_BYTES = 16 * 1024 * 1024
MAX_ROWS = 50000
MAX_LISTED = 20
LABELS = (
    "user",
    "user_role_record",
    "injected",
    "assistant",
    "assistant_event",
    "delegated",
    "automation",
    "api_error",
    "user_text_beside_result",
)
USAGE = (
    "usage: python3 -I -B scripts/pc_read.py --form codex|claude|neutral1 "
    "--input FILE [--resume-from ORIGINAL]\n"
)


class Stop(Exception):
    """Ends a read at one row or at the envelope. The reason is always a fixed word."""

    def __init__(self, reason):
        super().__init__()
        self.reason = reason


class Refused(Exception):
    """Marks a file the reader will not use. The reason is always a fixed word."""

    def __init__(self, reason):
        super().__init__()
        self.reason = reason


class DuplicateKey(Exception):
    pass


# Value checks. Each returns the value or raises Stop with a fixed reason.


def obj(value):
    if type(value) is not dict:
        raise Stop("wrong_type")
    return value


def text(value):
    if type(value) is not str:
        raise Stop("wrong_type")
    return value


def flag(value):
    if type(value) is not bool:
        raise Stop("wrong_type")
    return value


def ident(value):
    if text(value) == "":
        raise Stop("empty_identifier")
    return value


def opaque(value):
    """Accepts a tool payload without opening it. Nothing else may use this."""
    return value


def nullable(check):
    return lambda value: value if value is None else check(value)


def one_of(*allowed):
    def check(value):
        if text(value) not in allowed:
            raise Stop("unsupported_value")
        return value

    return check


def text_list(value):
    if type(value) is not list:
        raise Stop("wrong_type")
    for item in value:
        text(item)
    return value


def count(value):
    if type(value) is not int:
        raise Stop("wrong_type")
    if value < 0:
        raise Stop("unsupported_value")
    return value


def number(value):
    if type(value) not in (int, decimal.Decimal):
        raise Stop("wrong_type")
    return value


def blocks(value):
    if type(value) is not list:
        raise Stop("wrong_type")
    if not value:
        raise Stop("empty_content")
    return value


def kind_of(value):
    obj(value)
    if "type" not in value:
        raise Stop("missing_field")
    return text(value["type"])


class Ctx:
    """Records where unknown fields sit so unknown_field is reported only when nothing else is wrong."""

    def __init__(self):
        self.unknown = set()


NO_OPTIONAL = {}


def keys(value, required, optional, ctx):
    obj(value)
    for name in required:
        if name not in value:
            raise Stop("missing_field")
    for name, item in value.items():
        if name in required:
            continue
        check = optional.get(name)
        if check is None:
            ctx.unknown.add((id(value), name))
        else:
            apply(check, item, ctx)


def apply(check, value, ctx):
    """Runs a value check, passing the row context to checks of nested objects."""
    if getattr(check, "nested", False):
        return check(value, ctx)
    return check(value)


def shape(required, optional, null=False):
    """A check for a nested object holding exactly the listed fields."""

    def check(value, ctx):
        if null and value is None:
            return value
        keys(value, tuple(required), optional, ctx)
        for name, field_check in required.items():
            apply(field_check, value[name], ctx)
        return value

    check.nested = True
    return check


def each(item_check, null=False):
    """A check for a list whose every item passes item_check."""

    def check(value, ctx):
        if null and value is None:
            return value
        if type(value) is not list:
            raise Stop("wrong_type")
        for item in value:
            apply(item_check, item, ctx)
        return value

    check.nested = True
    return check


def each_value(item_check):
    """A check for an object keyed by private names whose every value passes item_check."""

    def check(value, ctx):
        for item in obj(value).values():
            apply(item_check, item, ctx)
        return value

    check.nested = True
    return check


class Row:
    """What one accepted row contributes: fixed labels and call identities, never content."""

    def __init__(self, kind, session=None, row_id=None, labels=(), calls=(), results=()):
        if kind == "content" and not (labels or calls or results):
            kind = "ignored"
        self.kind = kind
        self.session = session
        self.row_id = row_id
        self.labels = labels
        self.calls = calls
        self.results = results


# Codex JSONL

CODEX_ENVELOPE = ("timestamp", "type", "payload")
CODEX_META = {
    "timestamp": text,
    "cwd": text,
    "originator": text,
    "cli_version": text,
    "instructions": nullable(text),
    "model_provider": nullable(text),
    "git": shape(
        {},
        {"commit_hash": nullable(text), "branch": nullable(text), "repository_url": nullable(text)},
        null=True,
    ),
    "source": text,
}
CODEX_TURN = {
    "cwd": text,
    "approval_policy": text,
    "sandbox_policy": shape(
        {"mode": text},
        {
            "writable_roots": text_list,
            "network_access": flag,
            "exclude_tmpdir_env_var": flag,
            "exclude_slash_tmp": flag,
        },
    ),
    "model": text,
    "effort": nullable(text),
    "summary": text,
}
CODEX_TOKENS = shape(
    {},
    dict.fromkeys(
        ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens", "total_tokens"),
        count,
    ),
)
CODEX_WINDOW = shape(
    {},
    {
        "used_percent": number,
        "window_minutes": nullable(count),
        "resets_in_seconds": nullable(count),
        "resets_at": nullable(count),
    },
    null=True,
)
CODEX_TOKEN_COUNT = {
    "info": shape(
        {},
        {
            "total_token_usage": CODEX_TOKENS,
            "last_token_usage": CODEX_TOKENS,
            "model_context_window": nullable(count),
        },
        null=True,
    ),
    "rate_limits": shape({}, dict.fromkeys(("primary", "secondary"), CODEX_WINDOW), null=True),
}
CODEX_ROLES = {
    "user": ("input_text", "user_role_record"),
    "developer": ("input_text", "injected"),
    "system": ("input_text", "injected"),
    "assistant": ("output_text", "assistant"),
}
CODEX_REASONING = {
    "id": text,
    "summary": each(shape({"type": one_of("summary_text"), "text": text}, NO_OPTIONAL)),
    "content": each(shape({"type": one_of("reasoning_text", "text"), "text": text}, NO_OPTIONAL), null=True),
    "encrypted_content": nullable(text),
}


def codex_row(row, ctx):
    keys(row, CODEX_ENVELOPE, NO_OPTIONAL, ctx)
    text(row["timestamp"])
    kind, payload = text(row["type"]), row["payload"]
    if kind == "session_meta":
        keys(payload, ("id",), CODEX_META, ctx)
        return Row("header", session=ident(payload["id"]))
    if kind == "turn_context":
        keys(payload, (), CODEX_TURN, ctx)
        return Row("ignored")
    if kind not in ("event_msg", "response_item"):
        raise Stop("unsupported_kind")
    sub = kind_of(payload)
    if kind == "event_msg":
        if sub == "user_message":
            keys(payload, ("type", "message"), {"kind": text, "images": nullable(text_list)}, ctx)
            text(payload["message"])
            return Row("content", labels=("user",))
        if sub == "agent_message":
            keys(payload, ("type", "message"), NO_OPTIONAL, ctx)
            text(payload["message"])
            return Row("content", labels=("assistant_event",))
        if sub == "token_count":
            keys(payload, ("type",), CODEX_TOKEN_COUNT, ctx)
            return Row("ignored")
        if sub in ("agent_reasoning", "agent_reasoning_raw_content"):
            keys(payload, ("type", "text"), NO_OPTIONAL, ctx)
            text(payload["text"])
            return Row("ignored")
        raise Stop("unsupported_kind")
    if sub == "message":
        keys(payload, ("type", "role", "content"), {"id": text}, ctx)
        role = text(payload["role"])
        if role not in CODEX_ROLES:
            raise Stop("unsupported_value")
        block_kind, label = CODEX_ROLES[role]
        for block in blocks(payload["content"]):
            if kind_of(block) != block_kind:
                raise Stop("unsupported_kind")
            keys(block, ("type", "text"), NO_OPTIONAL, ctx)
            text(block["text"])
        return Row("content", labels=(label,))
    if sub == "function_call":
        keys(payload, ("type", "name", "arguments", "call_id"), {"id": text}, ctx)
        text(payload["name"])
        text(payload["arguments"])
        return Row("content", calls=(ident(payload["call_id"]),))
    if sub == "function_call_output":
        keys(payload, ("type", "call_id", "output"), NO_OPTIONAL, ctx)
        text(payload["output"])
        return Row("content", results=((ident(payload["call_id"]), "unknown"),))
    if sub == "reasoning":
        keys(payload, ("type",), CODEX_REASONING, ctx)
        return Row("ignored")
    raise Stop("unsupported_kind")


# Claude JSONL

CLAUDE_REQUIRED = ("type", "sessionId", "uuid", "timestamp", "message")
CLAUDE_COMMON = {
    "parentUuid": nullable(text),
    "isSidechain": flag,
    "userType": one_of("external"),
    "cwd": text,
    "version": text,
    "gitBranch": text,
    "agentId": text,
}
CLAUDE_OPTIONAL = {
    "user": dict(CLAUDE_COMMON, isMeta=flag, isCompactSummary=flag, toolUseResult=opaque),
    "assistant": dict(CLAUDE_COMMON, requestId=text, isApiErrorMessage=flag),
}
CLAUDE_MESSAGE_OPTIONAL = {
    "user": NO_OPTIONAL,
    "assistant": {
        "id": text,
        "type": one_of("message"),
        "model": text,
        "stop_reason": nullable(text),
        "stop_sequence": nullable(text),
        "usage": shape(
            {},
            {
                "input_tokens": count,
                "output_tokens": count,
                "cache_creation_input_tokens": nullable(count),
                "cache_read_input_tokens": nullable(count),
                "cache_creation": shape(
                    {}, dict.fromkeys(("ephemeral_5m_input_tokens", "ephemeral_1h_input_tokens"), count)
                ),
                "service_tier": nullable(text),
            },
        ),
    },
}
CLAUDE_SNAPSHOT = shape(
    {},
    {
        "messageId": text,
        "timestamp": text,
        "trackedFileBackups": each_value(
            shape({}, {"backupFileName": nullable(text), "version": count, "backupTime": text})
        ),
    },
)


def tool_result_body(value, ctx):
    if type(value) is str:
        return
    if type(value) is not list:
        raise Stop("wrong_type")
    for block in value:
        if kind_of(block) != "text":
            raise Stop("unsupported_kind")
        keys(block, ("type", "text"), NO_OPTIONAL, ctx)
        text(block["text"])


def claude_content(value, user, ctx):
    if user and type(value) is str:
        return True, [], []
    has_text, calls, results = False, [], []
    for block in blocks(value):
        kind = kind_of(block)
        if kind == "text":
            keys(block, ("type", "text"), NO_OPTIONAL, ctx)
            text(block["text"])
            has_text = True
        elif user and kind == "tool_result":
            keys(block, ("type", "tool_use_id", "content"), {"is_error": flag}, ctx)
            tool_result_body(block["content"], ctx)
            outcome = "failure" if block.get("is_error") is True else "unknown"
            results.append((ident(block["tool_use_id"]), outcome))
        elif not user and kind == "tool_use":
            keys(block, ("type", "id", "name", "input"), NO_OPTIONAL, ctx)
            text(block["name"])
            obj(block["input"])
            calls.append(ident(block["id"]))
        elif not user and kind == "thinking":
            keys(block, ("type", "thinking", "signature"), NO_OPTIONAL, ctx)
            text(block["thinking"])
            text(block["signature"])
        elif not user and kind == "redacted_thinking":
            keys(block, ("type", "data"), NO_OPTIONAL, ctx)
            text(block["data"])
        else:
            raise Stop("unsupported_kind")
    return has_text, calls, results


def claude_label(row, kind, results):
    if row.get("isApiErrorMessage") is True:
        return "api_error"
    if row.get("isMeta") is True or row.get("isCompactSummary") is True:
        return "injected"
    if row.get("isSidechain") is True:
        return "delegated"
    if kind == "assistant":
        return "assistant"
    return "user_text_beside_result" if results else "user"


def claude_row(row, ctx):
    kind = kind_of(row)
    if kind == "summary":
        keys(row, ("type", "summary", "leafUuid"), NO_OPTIONAL, ctx)
        text(row["summary"])
        text(row["leafUuid"])
        return Row("ignored")
    if kind == "file-history-snapshot":
        keys(row, ("type", "messageId", "snapshot"), {"isSnapshotUpdate": flag}, ctx)
        text(row["messageId"])
        CLAUDE_SNAPSHOT(row["snapshot"], ctx)
        return Row("ignored")
    if kind not in CLAUDE_OPTIONAL:
        raise Stop("unsupported_kind")
    keys(row, CLAUDE_REQUIRED, CLAUDE_OPTIONAL[kind], ctx)
    session, row_id = ident(row["sessionId"]), ident(row["uuid"])
    text(row["timestamp"])
    message = row["message"]
    keys(message, ("role", "content"), CLAUDE_MESSAGE_OPTIONAL[kind], ctx)
    if text(message["role"]) != kind:
        raise Stop("unsupported_value")
    has_text, calls, results = claude_content(message["content"], kind == "user", ctx)
    if "toolUseResult" in row and not results:
        raise Stop("misplaced_field")
    labels = (claude_label(row, kind, results),) if has_text else ()
    return Row("content", session, row_id, labels, tuple(calls), tuple(results))


# neutral1

NEUTRAL_REQUIRED = ("id", "session_id", "timestamp", "actor", "kind")
NEUTRAL_OUTCOMES = {
    "success": "success",
    "failure": "failure",
    "unknown": "unknown",
    "ok": "success",
    "error": "failure",
}
NEUTRAL_OPTIONAL = {
    "text": text,
    "command": text,
    "outcome": one_of(*NEUTRAL_OUTCOMES),
    "tool": text,
    "call_id": ident,
}
NEUTRAL_SPEAKERS = ("user", "assistant", "automation", "delegated", "injected")
# Each kind: the actors that may write it, its required fields, its optional fields.
NEUTRAL_KINDS = {
    "message": (NEUTRAL_SPEAKERS, (), ("text",)),
    "tool_call": (("assistant",), ("call_id",), ("tool", "command")),
    "tool_result": (("tool",), ("call_id",), ("outcome", "tool", "text")),
}


def neutral_event(event, ctx):
    keys(event, NEUTRAL_REQUIRED, NEUTRAL_OPTIONAL, ctx)
    row_id, session = ident(event["id"]), ident(event["session_id"])
    text(event["timestamp"])
    actor, kind = text(event["actor"]), text(event["kind"])
    if kind not in NEUTRAL_KINDS or actor not in NEUTRAL_KINDS[kind][0]:
        raise Stop("unsupported_value")
    _, need, allow = NEUTRAL_KINDS[kind]
    for name in NEUTRAL_OPTIONAL:
        if name in event and name not in need and name not in allow:
            raise Stop("misplaced_field")
        if name in need and name not in event:
            raise Stop("missing_field")
    if kind == "message":
        return Row("content", session, row_id, labels=(actor,))
    if kind == "tool_call":
        return Row("content", session, row_id, calls=(event["call_id"],))
    outcome = NEUTRAL_OUTCOMES[event.get("outcome", "unknown")]
    return Row("content", session, row_id, results=((event["call_id"], outcome),))


PARSERS = {"codex": codex_row, "claude": claude_row, "neutral1": neutral_event}


def checked(parser, value):
    ctx = Ctx()
    row = parser(value, ctx)
    if ctx.unknown:
        raise Stop("unknown_field")
    return row


def reject_duplicates(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise DuplicateKey()
        result[name] = value
    return result


def reject_constant(_name):
    raise ValueError()


def exact_decimal(literal):
    """Keeps a JSON decimal exactly as written, so a changed digit can never round away."""
    try:
        value = decimal.Decimal(literal)
        if value.is_finite() and decimal.MIN_EMIN <= value.adjusted() <= decimal.MAX_EMAX:
            return value
    except (decimal.DecimalException, ValueError, OverflowError):
        pass
    raise ValueError()


def load(raw):
    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=reject_duplicates,
            parse_constant=reject_constant,
            parse_float=exact_decimal,
        )
    except DuplicateKey:
        raise Stop("duplicate_key") from None
    except (ValueError, RecursionError):
        raise Stop("malformed_json") from None


def neutral_events(data):
    root = load(data)
    ctx = Ctx()
    keys(root, ("schema_version", "events"), NO_OPTIONAL, ctx)
    if ctx.unknown:
        raise Stop("unknown_field")
    version = root["schema_version"]
    if type(version) is not int or version != 1:
        raise Stop("unsupported_version")
    events = root["events"]
    if type(events) is not list:
        raise Stop("wrong_type")
    if len(events) > MAX_ROWS:
        raise Refused("over_limit")
    return events


def split_rows(data):
    rows = data.split(b"\n")
    closed = rows[-1] == b""
    if closed:
        rows.pop()
    return rows, closed


class Stream:
    """One read. Identities are held in memory only to link calls and results."""

    def __init__(self, form, boundary=None):
        self.form = form
        self.boundary = boundary
        self.session = None
        self.row_ids = set()
        self.pending = {}
        self.answered = set()
        self.labels = dict.fromkeys(LABELS, 0)
        self.rows = self.ignored = self.content = 0
        self.calls = self.paired = self.flagged = self.across = 0
        self.stop = None

    def result(self):
        if self.stop:
            return "stopped"
        if self.rows == 0:
            return "empty"
        if self.content == 0:
            return "no_content"
        if self.pending:
            return "pending"
        return "complete"

    def admit(self, row, pos):
        session = self.session
        if self.form == "codex":
            if row.kind == "header":
                if session is not None:
                    raise Stop("repeated_header")
                session = row.session
            elif session is None:
                raise Stop("missing_header")
        elif row.session is not None:
            if session is None:
                session = row.session
            elif row.session != session:
                raise Stop("session_mismatch")
        if row.row_id is not None and row.row_id in self.row_ids:
            raise Stop("duplicate_row_id")
        new_calls = []
        for call_id in row.calls:
            key = (session, call_id)
            if key in self.pending or key in self.answered or key in new_calls:
                raise Stop("duplicate_call_id")
            new_calls.append(key)
        answered = []
        for call_id, _ in row.results:
            key = (session, call_id)
            if key in self.answered or key in answered:
                raise Stop("duplicate_result")
            if key not in self.pending:
                raise Stop("orphan_result")
            answered.append(key)
        # Every check passed, so the whole row is committed at once.
        self.session = session
        if row.row_id is not None:
            self.row_ids.add(row.row_id)
        for key in new_calls:
            self.pending[key] = pos
        for key, (_, outcome) in zip(answered, row.results):
            called_at = self.pending.pop(key)
            self.answered.add(key)
            self.paired += 1
            self.flagged += outcome == "failure"
            if self.boundary is not None and called_at <= self.boundary < pos:
                self.across += 1
        self.calls += len(new_calls)
        for label in row.labels:
            self.labels[label] += 1
        self.rows += 1
        self.ignored += row.kind == "ignored"
        self.content += row.kind == "content"


def scan(form, data, boundary=None):
    stream = Stream(form, boundary)
    if not data:
        return stream
    if form == "neutral1":
        try:
            units = neutral_events(data)
        except Stop as stop:
            stream.stop = (0, stop.reason)
            return stream
        open_end = False
    else:
        units, closed = split_rows(data)
        if len(units) > MAX_ROWS:
            raise Refused("over_limit")
        open_end = not closed
    parser = PARSERS[form]
    for pos, unit in enumerate(units, 1):
        try:
            if form != "neutral1":
                if open_end and pos == len(units):
                    raise Stop("unterminated_row")
                if not unit.strip(b" \t\r"):
                    raise Stop("blank_row")
                unit = load(unit)
            stream.admit(checked(parser, unit), pos)
        except Stop as stop:
            stream.stop = (pos, stop.reason)
            break
    return stream


# Resume checks


def removed_keys(before, after, allowed=frozenset()):
    """Count keys removed from before to give after, or None if anything else differs.

    Only keys listed in allowed, as (object identity, name), may be removed.
    """
    if type(before) is not type(after):
        return None
    if type(before) is dict:
        if not after.keys() <= before.keys():
            return None
        if any((id(before), name) not in allowed for name in before.keys() - after.keys()):
            return None
        total = len(before) - len(after)
        for name in after:
            inner = removed_keys(before[name], after[name], allowed)
            if inner is None:
                return None
            total += inner
        return total
    if type(before) is list:
        if len(before) != len(after):
            return None
        total = 0
        for old_item, new_item in zip(before, after):
            inner = removed_keys(old_item, new_item, allowed)
            if inner is None:
                return None
            total += inner
        return total
    return 0 if before == after else None


def same(before, after):
    try:
        return removed_keys(before, after) == 0
    except RecursionError:
        return False


def unchanged(form, before, after):
    return same(before, after) if form == "neutral1" else before == after


def field_removal(form, before, after):
    """True when after is before with exactly its unknown fields removed."""
    parser = PARSERS[form]
    try:
        if form != "neutral1":
            before, after = load(before), load(after)
        old_ctx, new_ctx = Ctx(), Ctx()
        parser(before, old_ctx)
        parser(after, new_ctx)
        return (
            bool(old_ctx.unknown)
            and not new_ctx.unknown
            and removed_keys(before, after, old_ctx.unknown) == len(old_ctx.unknown)
        )
    except (Stop, RecursionError):
        return False


def first_difference(before, after):
    size = min(len(before), len(after))
    step = 65536
    start = 0
    while start < size and before[start:start + step] == after[start:start + step]:
        start += step
    for index in range(start, min(start + step, size)):
        if before[index] != after[index]:
            return index
    return size


def continued(form, old, new):
    if form != "neutral1":
        if new.startswith(old):
            return None
        return "prefix_changed", new.count(b"\n", 0, first_difference(old, new)) + 1
    old_events = neutral_events(old)
    try:
        new_events = neutral_events(new)
    except Stop:
        return "replacement_envelope", 0
    for pos, event in enumerate(old_events, 1):
        if pos > len(new_events) or not same(event, new_events[pos - 1]):
            return "prefix_changed", pos
    return None


def corrected(form, old, new):
    if form == "neutral1":
        old_units = neutral_events(old)
        try:
            new_units = neutral_events(new)
        except Stop:
            return "replacement_envelope", 0
        same_end = True
    else:
        old_units, old_closed = split_rows(old)
        new_units, new_closed = split_rows(new)
        if len(new_units) > MAX_ROWS:
            raise Refused("over_limit")
        same_end = old_closed == new_closed
    pairs = list(enumerate(zip(old_units, new_units), 1))
    if len(old_units) != len(new_units):
        for pos, (before, after) in pairs:
            if not unchanged(form, before, after):
                return "row_count_changed", pos
        return "row_count_changed", len(pairs) + 1
    for pos, (before, after) in pairs:
        if not unchanged(form, before, after) and not field_removal(form, before, after):
            return "not_a_field_removal", pos
    if not same_end:
        return "not_a_field_removal", len(old_units)
    return None


def lineage(form, old, new, original):
    """Choose the resume mode from how ORIGINAL ended and check FILE against it."""
    if original.result() == "empty":
        return "none", ("empty_original", None)
    reason = original.stop[1] if original.stop else None
    if reason is None or reason == "unterminated_row":
        return "continue", continued(form, old, new)
    if reason == "unknown_field" and original.stop[0] > 0:
        return "correct", corrected(form, old, new)
    return "none", ("not_resumable", original.stop[0])


# Files and the report


def read_file(path):
    """Return the bytes and identity of a regular local file, or raise Refused."""
    try:
        before = os.lstat(path)
    except (OSError, ValueError):
        raise Refused("unreadable") from None
    if stat.S_ISLNK(before.st_mode):
        raise Refused("link")
    if not stat.S_ISREG(before.st_mode):
        raise Refused("not_regular_file")
    if before.st_nlink != 1:
        raise Refused("link")
    if before.st_size > MAX_BYTES:
        raise Refused("over_limit")
    flags = os.O_RDONLY
    for name in ("O_NOFOLLOW", "O_NONBLOCK", "O_CLOEXEC"):
        flags |= getattr(os, name, 0)
    try:
        handle = os.open(path, flags)
    except (OSError, ValueError):
        raise Refused("unreadable") from None
    try:
        opened = os.fstat(handle)
        if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
            raise Refused("changed_during_read")
        chunks, total = [], 0
        while True:
            chunk = os.read(handle, 1 << 20)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_BYTES:
                raise Refused("over_limit")
            chunks.append(chunk)
        after = os.fstat(handle)
    except OSError:
        raise Refused("unreadable") from None
    finally:
        os.close(handle)
    if after.st_size != total or after.st_mtime_ns != opened.st_mtime_ns:
        raise Refused("changed_during_read")
    return b"".join(chunks), (opened.st_dev, opened.st_ino)


def place(pos):
    if pos is None:
        return "none"
    return "envelope" if pos == 0 else str(pos)


def stop_lines(prefix, stop):
    if stop is None:
        return [prefix + "stop_at: none", prefix + "stop_reason: none"]
    return [prefix + "stop_at: " + place(stop[0]), prefix + "stop_reason: " + stop[1]]


def summary(stream):
    pending = sorted(stream.pending.values())
    lines = [
        "result: " + stream.result(),
        "position_unit: " + ("event" if stream.form == "neutral1" else "line"),
        "rows_read: %d" % stream.rows,
        "rows_used: %d" % (stream.rows - stream.ignored),
        "rows_ignored: %d" % stream.ignored,
    ]
    lines += ["messages.%s: %d" % (label, stream.labels[label]) for label in LABELS]
    lines += [
        "calls: %d" % stream.calls,
        "results_paired: %d" % stream.paired,
        "results_flagged_error: %d" % stream.flagged,
        "pending_calls: %d" % len(pending),
        "pending_at: " + (" ".join(str(pos) for pos in pending[:MAX_LISTED]) or "none"),
    ]
    return lines + stop_lines("", stream.stop)


def exit_code(stream):
    return 0 if stream.result() == "complete" else 1


def refusal(which, refused):
    return ["result: refused", "refused_input: " + which, "refused_reason: " + refused.reason]


def run(opts):
    form = opts["form"]
    head = ["pc_read: " + VERSION, "form: " + form]
    try:
        data, data_id = read_file(opts["input"])
        if "original" not in opts:
            stream = scan(form, data)
            return head + ["mode: single"] + summary(stream), exit_code(stream)
    except Refused as refused:
        return head + refusal("input", refused), 2
    try:
        old, old_id = read_file(opts["original"])
        original = scan(form, old)
    except Refused as refused:
        return head + refusal("original", refused), 2
    stream = None
    if old_id == data_id:
        mode, problem = "none", ("same_file", None)
    else:
        try:
            mode, problem = lineage(form, old, data, original)
            if problem is None:
                stream = scan(form, data, boundary=original.rows)
        except Refused as refused:
            return head + refusal("input", refused), 2
    lines = head + ["mode: " + mode] + stop_lines("original_", original.stop)
    if problem:
        reason, pos = problem
        return lines + [
            "result: lineage_failed",
            "lineage_reason: " + reason,
            "lineage_at: " + place(pos),
        ], 1
    settled = original.rows
    return lines + summary(stream) + [
        "settled_rows: %d" % settled,
        "rows_after_settled: %d" % max(0, stream.rows - settled),
        "pairs_across_settled: %d" % stream.across,
    ], exit_code(stream)


def parse_args(argv):
    names = {"--form": "form", "--input": "input", "--resume-from": "original"}
    opts = {}
    pos = 0
    while pos < len(argv):
        name = names.get(argv[pos])
        if name is None or name in opts or pos + 1 >= len(argv):
            return None
        opts[name] = argv[pos + 1]
        pos += 2
    if opts.get("form") not in FORMS or "input" not in opts:
        return None
    return opts


def main(argv):
    opts = parse_args(argv)
    if opts is None:
        sys.stderr.write(USAGE)
        return ["pc_read: " + VERSION, "result: usage_error"], 2
    return run(opts)


def emit(lines):
    try:
        sys.stdout.write("\n".join(lines) + "\n")
        sys.stdout.flush()
    except (OSError, ValueError):
        # A closed pipe must not become an interpreter message on stderr.
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except (OSError, ValueError):
            pass


if __name__ == "__main__":
    try:
        report, code = main(sys.argv[1:])
    except BaseException:  # a traceback could carry input values
        report, code = ["pc_read: " + VERSION, "result: internal_error"], 2
    emit(report)
    sys.exit(code)
