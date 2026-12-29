#!/usr/bin/env python3
"""Check buyer ledger parts, or render them as one standalone HTML report."""

import argparse
import json
import os
import re
import sys
import unicodedata
from datetime import date
from html import escape as esc
from urllib.parse import urlsplit

FORMAT = "buyer-ledger-1"

# A "?" allows null. A tuple lists choices. A dict describes a list of objects.
# "ref" and "refs" name the collection that a stable ID must point into.
PLACE = {"unit": "ref units", "reason": "text"}
KINDS = {
    "units": {
        "id": "id",
        "name": "text",
        "status": ("qualified", "possible", "unresolved", "rejected"),
        "reason": "text",
        "purchasing_id": "text?",
        "role": "text?",
        "location": "text?",
        "evidence": {
            "source": "ref sources",
            "where": "text",
            "fact": "text",
            "event_date": "event?",
        },
        "rival_explanation": "text?",
        "next_verification": "text?",
        "note": "text?",
    },
    "listings": {
        "id": "id",
        "source": "ref sources",
        "record": "text",
        "unit": "ref? units",
        "aliases": "texts",
        "note": "text?",
    },
    "sources": {
        "id": "id",
        "title": "text",
        "publisher": "text?",
        "state": ("read", "unread", "blocked"),
        "accessed_on": "day?",
        "url": "url?",
        "reference": "text?",
        "note": "text?",
    },
    "coverage": {
        "id": "id",
        "area": "text",
        "state": ("covered", "partial", "not_started", "blocked"),
        "searched_on": "day?",
        "sources": "refs sources",
        "result": "text?",
        "gap": "text?",
    },
    "frontier": {
        "id": "id",
        "lead": "text",
        "why": "text",
        "next_step": "text",
        "coverage": "ref? coverage",
        "units": "refs units",
    },
    "rankings": {
        "id": "id",
        "title": "text",
        "basis": "text",
        "ranked": PLACE,
        "unscored": PLACE,
    },
    "patterns": {
        "id": "id",
        "title": "text",
        "note": "text",
        "units": "refs units",
        "sources": "refs sources",
        "limits": "text",
    },
}
PART = {"format": (FORMAT,), "part": "id", "title": "text?", "scope": "text?"}
PART.update(KINDS)

HEADS = {
    "units": "name", "listings": "record", "sources": "title",
    "coverage": "area", "frontier": "lead", "rankings": "title",
    "patterns": "title",
}
LABELS = {
    "purchasing_id": "Purchasing ID", "url": "URL", "accessed_on": "Access date",
    "where": "Place in source", "unit": "Unit",
}
QUALIFIED_FIELDS = ("purchasing_id", "rival_explanation", "next_verification")
PLACEHOLDERS = {
    "unknown", "not known", "tbd", "tbc", "todo", "n/a", "na", "none", "null",
    "pending", "not stated", "not recorded", "unclear",
}
LOCAL_SUFFIXES = {
    "local", "localhost", "localdomain", "internal", "intranet", "lan", "home", "arpa",
}
# Direction overrides can make displayed text read differently from stored text.
DIRECTION_CONTROLS = set("\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")


def fold(text):
    """Return a comparison form. The original text is always what gets shown."""
    text = unicodedata.normalize("NFKC", text)
    text = "".join(char for char in text if unicodedata.category(char) != "Cf")
    return " ".join(text.casefold().split())


def placeholder(text):
    plain = fold(text)
    return plain in PLACEHOLDERS or not any(char.isalnum() for char in plain)


def safe_url(value):
    if not value.startswith("https://") or re.search(r'[^\x21-\x7e]|["<>\\]', value):
        return False
    try:
        address = urlsplit(value)
        host = address.hostname or ""
        address.port  # Reading this raises ValueError for a malformed port.
    except ValueError:
        return False
    labels = host.split(".")
    return (
        "@" not in address.netloc
        and len(labels) > 1
        and all(re.fullmatch(r"[a-z0-9_]([a-z0-9_-]*[a-z0-9_])?", item) for item in labels)
        and labels[-1][0].isalpha()
        and labels[-1] not in LOCAL_SUFFIXES
    )


def text_problem(value):
    if not isinstance(value, str) or not fold(value):
        return "must be text that is not blank"
    for char in value:
        control = unicodedata.category(char) in ("Cc", "Cs") and char not in "\n\r\t"
        if control or char in DIRECTION_CONTROLS:
            return "contains unsafe character U+%04X" % ord(char)
    return None


def scalar_problem(value, kind):
    problem = text_problem(value)
    if problem:
        return problem
    if kind == "id" and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", value):
        return "must start with a letter or digit and use only A-Z a-z 0-9 . _ -"
    if kind in ("day", "event"):
        pattern = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
        if kind == "event":
            pattern = r"[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?"
        try:
            if not re.fullmatch(pattern, value):
                raise ValueError
            date.fromisoformat((value + "-01-01")[:10])
        except ValueError:
            shape = "YYYY-MM-DD" if kind == "day" else "YYYY, YYYY-MM or YYYY-MM-DD"
            return "must be a real date written as " + shape
    if kind == "url" and not safe_url(value):
        return "must be a public https address. Put any other address in reference as text"
    return None


def check_value(value, rule, where, errors):
    if isinstance(rule, tuple):
        if value not in rule:
            errors.append("%s: must be one of %s" % (where, ", ".join(rule)))
        return
    if isinstance(rule, dict) or rule.startswith(("texts", "refs")):
        if not isinstance(value, list):
            errors.append(where + ": must be a list")
            return
        before = len(errors)
        for number, item in enumerate(value):
            place = "%s[%d]" % (where, number)
            if isinstance(rule, dict):
                check_fields(item, rule, place, errors)
            else:
                problem = text_problem(item)
                if problem:
                    errors.append("%s: %s" % (place, problem))
        if not isinstance(rule, dict) and len(errors) == before:
            if len({fold(item) for item in value}) < len(value):
                errors.append(where + ": repeats an entry")
        return
    if value is None:
        if "?" not in rule:
            errors.append(where + ": must not be null")
        return
    problem = scalar_problem(value, rule.split()[0].rstrip("?"))
    if problem:
        errors.append("%s: %s" % (where, problem))


def check_fields(record, spec, where, errors):
    if not isinstance(record, dict):
        errors.append(where + ": must be an object")
        return
    for key in record:
        if key not in spec:
            errors.append("%s: unknown field %s" % (where, ascii(key)))
    for key, rule in spec.items():
        if key in record:
            check_value(record[key], rule, "%s.%s" % (where, key), errors)
        else:
            errors.append("%s: missing field %s" % (where, key))


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key " + ascii(key))
        result[key] = value
    return result


def reject_constant(name):
    raise ValueError(name + " is not valid JSON")


def read_parts(paths):
    parts, errors = [], []
    for path in paths:
        place = ascii(path)
        try:
            if not os.path.isfile(path):
                raise ValueError("not a readable regular file")
            with open(path, "rb") as handle:
                data = json.loads(
                    handle.read().decode("utf-8"),
                    object_pairs_hook=strict_object,
                    parse_constant=reject_constant,
                )
        except RecursionError:
            errors.append(place + ": JSON is nested too deeply")
            continue
        except (OSError, ValueError) as error:
            errors.append("%s: %s" % (place, error))
            continue
        check_fields(data, PART, place, errors)
        parts.append((place, data))
    return parts, errors


def pointers(record, spec):
    for key, rule in spec.items():
        value = record[key]
        if isinstance(rule, dict):
            for item in value:
                for _, kind, target in pointers(item, rule):
                    yield key, kind, target
        elif isinstance(rule, str) and rule.startswith("ref") and value is not None:
            for target in value if isinstance(value, list) else [value]:
                yield key, rule.split()[1], target


def check_unit(unit, where, sources, payers, errors):
    payer = unit["purchasing_id"]
    if payer is not None and placeholder(payer):
        errors.append(where + ": purchasing_id is a placeholder. Use null")
    elif payer is not None:
        key = fold(payer).replace(" ", "")
        if key in payers:
            errors.append(
                "%s: purchasing_id is already used by %s. Keep one unit if one budget "
                "pays for both. If evidence shows separate budgets, add the budget to "
                "each ID" % (where, payers[key])
            )
        payers.setdefault(key, unit["id"])
    for item in unit["evidence"]:
        if sources.get(item["source"], {}).get("state", "read") != "read":
            errors.append(
                "%s: evidence cites source %s, which was not read. Move the claim to "
                "a coverage gap or a frontier lead" % (where, item["source"])
            )
    if unit["status"] == "qualified":
        for field in QUALIFIED_FIELDS:
            if unit[field] is None or placeholder(unit[field]):
                errors.append("%s: a qualified unit needs a known %s" % (where, field))
        if not any(
            item["event_date"]
            and sources.get(item["source"], {}).get("state") == "read"
            and not placeholder(item["where"])
            and not placeholder(item["fact"])
            for item in unit["evidence"]
        ):
            errors.append(
                where + ": a qualified unit needs evidence with an event_date, "
                "a place, a fact and a source that was read"
            )
    elif unit["status"] != "rejected" and (
        unit["next_verification"] is None or placeholder(unit["next_verification"])
    ):
        errors.append(
            "%s: a %s unit needs next_verification that names a real check"
            % (where, unit["status"])
        )


def source_address(source):
    """Return a comparison key for a source. Path and query keep their case."""
    if source["url"] is None:
        return source["id"]
    address = urlsplit(source["url"])
    port = "" if address.port in (None, 443) else ":%d" % address.port
    return address._replace(netloc=address.hostname + port, fragment="").geturl()


def check_listing(listing, where, sources, claims, errors):
    if not listing["aliases"]:
        errors.append(where + ": needs at least one alias")
    source = sources.get(listing["source"])
    if source is None:
        return
    address = source_address(source)
    earlier = claims.setdefault((address, fold(listing["record"])), [])
    for other in earlier:
        if other["source"] == listing["source"]:
            errors.append(
                "%s: points to the same source record as %s. Put all aliases in "
                "one listing" % (where, other["id"])
            )
        elif other["unit"] and listing["unit"] and other["unit"] != listing["unit"]:
            errors.append(
                "%s: the same record at the same URL is tied to unit %s by %s"
                % (where, other["unit"], other["id"])
            )
    earlier.append(listing)


def check_records(parts, rows):
    """Check rules that span records. Every record already has the right shape."""
    errors, labels, first = [], {}, {}
    index = {kind: {} for kind in KINDS}
    for place, data in parts:
        label = data["part"].lower()
        if label in labels:
            errors.append(
                "%s: part label %s is already used in %s"
                % (place, data["part"], labels[label])
            )
        labels.setdefault(label, place)
    for place, _, kind, record in rows:
        key = record["id"].lower()
        where = "%s %s %s" % (place, kind, record["id"])
        if key in first:
            errors.append("%s: duplicate stable ID, first used at %s" % (where, first[key]))
        first.setdefault(key, where)
        index[kind].setdefault(record["id"], record)

    sources, payers, claims = index["sources"], {}, {}
    for place, _, kind, record in rows:
        where = "%s %s %s" % (place, kind, record["id"])
        for field, target_kind, target in pointers(record, KINDS[kind]):
            if target not in index[target_kind]:
                errors.append(
                    "%s: %s points to missing %s ID %s"
                    % (where, field, target_kind, ascii(target))
                )
        if kind == "units":
            check_unit(record, where, sources, payers, errors)
        elif kind == "listings":
            check_listing(record, where, sources, claims, errors)
        elif kind == "sources":
            if (record["state"] == "read") != (record["accessed_on"] is not None):
                errors.append(where + ": set accessed_on when state is read, otherwise null")
            if record["url"] is None and record["reference"] is None:
                errors.append(where + ": needs a url or a reference")
        elif kind == "coverage":
            if record["state"] in ("covered", "partial"):
                if not (record["searched_on"] and record["result"] and record["sources"]):
                    errors.append(where + ": needs searched_on, result and a source")
            if record["state"] == "covered":
                for target in record["sources"]:
                    if sources.get(target, {}).get("state") != "read":
                        errors.append("%s: covered, but source %s was not read" % (where, ascii(target)))
            elif record["gap"] is None:
                errors.append(where + ": needs a gap unless the area is covered")
        elif kind == "patterns":
            for target in record["sources"]:
                if sources.get(target, {}).get("state", "read") != "read":
                    errors.append("%s: pattern cites source %s, which was not read" % (where, target))
        elif kind == "rankings":
            seen = set()
            for item in record["ranked"] + record["unscored"]:
                if item["unit"] in seen:
                    errors.append("%s: places unit %s twice" % (where, ascii(item["unit"])))
                seen.add(item["unit"])
            for item in record["ranked"]:
                if index["units"].get(item["unit"], {}).get("status") == "rejected":
                    errors.append("%s: ranks rejected unit %s" % (where, item["unit"]))
    return errors


def summary(rows):
    result = []
    for kind, spec in KINDS.items():
        records = [record for _, _, found, record in rows if found == kind]
        detail = []
        for field in ("status", "state"):
            for choice in spec.get(field, ()):
                count = sum(record[field] == choice for record in records)
                detail.append("%s %d" % (choice.replace("_", " "), count))
        if kind == "listings":
            tied = sum(record["unit"] is not None for record in records)
            detail = ["tied %d" % tied, "untied %d" % (len(records) - tied)]
        elif kind == "rankings":
            for field in ("ranked", "unscored"):
                count = sum(len(record[field]) for record in records)
                detail.append("%s places %d" % (field, count))
        result.append((kind, len(records), ", ".join(detail)))
    return result


def shared_names(rows):
    owners = {}
    for _, _, kind, record in rows:
        pairs = []
        if kind == "units":
            pairs = [(record["name"], record["id"])]
        elif kind == "listings":
            owner = record["unit"] or record["id"]
            pairs = [(alias, owner) for alias in record["aliases"]]
        for name, owner in pairs:
            entry = owners.setdefault(fold(name), (name, []))
            if owner not in entry[1]:
                entry[1].append(owner)
    return [entry for entry in owners.values() if len(entry[1]) > 1]


CSS = """
:root { --ink: #1d2a33; --soft: #52626d; --line: #d5dde1; --accent: #17566b; }
* { box-sizing: border-box; }
body { margin: 0; background: #f3f6f7; color: var(--ink);
  font: 16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }
header { background: #123c4b; color: #fff; padding: 2.5rem 1.25rem; }
header > div, main { max-width: 68rem; margin: 0 auto; }
main { padding: 1rem 1.25rem 4rem; }
h1 { margin: 0 0 .5rem; font-size: 2.1rem; line-height: 1.2; }
h2 { margin: 2.75rem 0 .35rem; font-size: 1.5rem; color: var(--accent); }
h3, h4 { margin: 0; font-size: 1.1rem; line-height: 1.35; }
h3.group { margin: 1.5rem 0 .5rem; text-transform: capitalize; }
p { max-width: 46rem; }
a { color: #0b5c7a; }
code { font: .85em ui-monospace, Menlo, Consolas, monospace; background: #e8eef0;
  color: var(--ink); padding: .1em .35em; border-radius: 4px; }
.intro, .none { color: var(--soft); }
.intro { margin: 0 0 1rem; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(9rem, 1fr));
  gap: .75rem; list-style: none; padding: 0; margin: 1.5rem 0; }
.tiles li, .card { background: #fff; border: 1px solid var(--line); border-radius: 10px; }
.tiles li { padding: .9rem 1rem; text-transform: capitalize; }
.tiles b { display: block; font-size: 1.8rem; line-height: 1.2; }
.card { padding: 1.1rem 1.25rem; margin: 0 0 1rem; }
.badge { display: inline-block; font-size: .78rem; font-weight: 600; margin: .35rem 0 0;
  padding: .15rem .6rem; border-radius: 1rem; background: #e6eaec; }
.qualified, .read, .covered { background: #d8eee0; color: #14492b; }
.possible, .partial { background: #fbeccb; color: #5e4200; }
.rejected, .blocked { background: #f7dcd8; color: #72231a; }
dl { margin: .75rem 0 0; }
dl > div { display: grid; grid-template-columns: 11rem minmax(0, 1fr); gap: .25rem 1rem;
  padding: .45rem 0; border-top: 1px solid #ebeff1; }
dt { color: var(--soft); font-weight: 600; font-size: .9rem; }
dd { margin: 0; }
dd ul, dd ol { margin: 0; padding-left: 1.25rem; }
dd dl { margin: 0 0 .75rem; }
.text, dd, h1, h3, h4, td { overflow-wrap: anywhere; }
.text { white-space: pre-wrap; }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; background: #fff; font-size: .9rem; }
th, td { border: 1px solid var(--line); padding: .5rem .6rem; text-align: left;
  vertical-align: top; min-width: 4.5rem; }
@media (max-width: 40rem) { dl > div { grid-template-columns: 1fr; } }
@media print { body, header { background: #fff; color: #000; }
  .card { break-inside: avoid; } }
"""

SECTIONS = (
    ("units", "Units", "One unit is one possible purchasing budget. Qualified means the "
     "ledger holds the required fields. A person still checks the requested criteria, "
     "source independence, authority and support. It does not mean the unit has agreed to buy."),
    ("rankings", "Rankings", "Positions show a person's stated order of preference. They are "
     "not scores. Units without enough evidence for a position stay unscored."),
    ("listings", "Listings and aliases", "Each heading is a record's place in its source. "
     "An untied listing has no confirmed unit."),
    ("patterns", "Pattern notes", "These are working observations with their limits."),
    ("coverage", "Coverage", "What was searched, what came back and what was missed."),
    ("frontier", "Frontier", "Leads that have not been followed yet."),
    ("sources", "Sources", "The access date is when the source was read. Event dates "
     "sit with each fact."),
)


def show_text(value):
    return '<span class="text" dir="auto">%s</span>' % esc(value)


def show_pointer(target, names):
    return "<code>%s</code> %s" % (esc(target), show_text(names[target]))


def bullets(items, tag="ul"):
    if not items:
        return '<span class="none">None listed</span>'
    return "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % item for item in items), tag)


def show_value(key, value, rule, names):
    if value is None:
        return '<span class="none">Not recorded</span>'
    if isinstance(rule, dict):
        tag = "ol" if key == "ranked" else "ul"
        return bullets([show_fields(item, rule, names) for item in value], tag)
    is_pointer = isinstance(rule, str) and rule.startswith("ref")
    values = value if isinstance(value, list) else [value]
    shown = [show_pointer(item, names) if is_pointer else show_text(item) for item in values]
    if isinstance(value, list):
        return bullets(shown)
    if rule == "url?":
        return '<a href="%s" rel="noopener noreferrer">%s</a>' % (esc(value), esc(value))
    return shown[0]


def show_fields(record, spec, names, skip=(), extra=()):
    pairs = [
        (LABELS.get(key, key.replace("_", " ").capitalize()),
         show_value(key, record[key], rule, names))
        for key, rule in spec.items() if key not in skip
    ]
    pairs.extend(extra)
    return "<dl>%s</dl>" % "".join(
        "<div><dt>%s</dt><dd>%s</dd></div>" % (esc(label), value) for label, value in pairs
    )


def render(parts, rows):
    names, tied, shown = {}, {}, []
    for _, _, kind, record in rows:
        state = record.get("status", record.get("state"))
        if kind == "sources" and record["accessed_on"]:
            state = "access date " + record["accessed_on"]
        name = record[HEADS[kind]]
        names[record["id"]] = "%s (%s)" % (name, state.replace("_", " ")) if state else name
        if kind == "listings" and record["unit"]:
            tied.setdefault(record["unit"], []).append(record)
    units = [record["id"] for _, _, kind, record in rows if kind == "units"]

    def card(part, kind, record):
        extra = []
        if kind == "units":
            extra.append(("Aliases by listing", bullets([
                "<code>%s</code> %s" % (esc(item["id"]), bullets([show_text(a) for a in item["aliases"]]))
                for item in tied.get(record["id"], [])
            ])))
        elif kind == "rankings":
            placed = {item["unit"] for item in record["ranked"] + record["unscored"]}
            extra.append(("Units not placed here", bullets([
                show_pointer(unit, names) for unit in units if unit not in placed
            ])))
        extra.append(("Ledger part", "<code>%s</code>" % esc(part)))
        state = record.get("status", record.get("state"))
        badge = ""
        if state:
            badge = '<span class="badge %s">%s</span>' % (state, state.replace("_", " "))
        level = "h4" if kind == "units" else "h3"
        shown.append((kind, record["id"]))
        return '<article class="card"><%s>%s <code>%s</code></%s>%s%s</article>' % (
            level, show_text(record[HEADS[kind]]), esc(record["id"]), level, badge,
            show_fields(record, KINDS[kind], names,
                        ("id", "status", "state", HEADS[kind]), extra),
        )

    counts = summary(rows)
    titles = [data["title"] for _, data in parts if data["title"]]
    access = [r["accessed_on"] for _, _, k, r in rows if k == "sources" and r["accessed_on"]]
    page = [
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
        "style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">"
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="referrer" content="no-referrer"><title>Buyer ledger</title><style>',
        CSS,
        "</style></head><body><header><div><h1>Buyer ledger</h1>",
        "".join("<p>%s</p>" % show_text(title) for title in titles),
        "<p>%d records from %d ledger parts. Latest access date: %s.</p></div></header><main>"
        % (len(rows), len(parts), max(access) if access else "none"),
        '<ul class="tiles">',
    ]
    for status in KINDS["units"]["status"]:
        count = sum(k == "units" and r["status"] == status for _, _, k, r in rows)
        page.append("<li><b>%d</b> %s</li>" % (count, status))
    page.append("</ul><h2>Status counts</h2>")
    page.append(bullets([
        "<strong>%s %d</strong>%s" % (kind.capitalize(), count, ": " + detail if detail else "")
        for kind, count, detail in counts
    ]))

    for kind, title, intro in SECTIONS:
        page.append('<section><h2>%s</h2><p class="intro">%s</p>' % (title, esc(intro)))
        records = [(part, record) for _, part, found, record in rows if found == kind]
        if not records:
            page.append('<p class="none">No records.</p>')
        elif kind == "units":
            for status in KINDS["units"]["status"]:
                group = [item for item in records if item[1]["status"] == status]
                page.append('<h3 class="group">%s (%d)</h3>' % (status, len(group)))
                page.extend(card(part, kind, record) for part, record in group)
        else:
            page.extend(card(part, kind, record) for part, record in records)
        page.append("</section>")
        if kind == "listings":
            page.append(
                '<section><h2>Shared names kept apart</h2><p class="intro">A shared name '
                "does not show that two records are the same buyer.</p>"
            )
            page.append(bullets([
                show_text(name) + bullets([show_pointer(owner, names) for owner in owners])
                for name, owners in shared_names(rows)
            ]))
            page.append("</section>")

    expected = [(kind, record["id"]) for _, _, kind, record in rows]
    if sorted(shown) != sorted(expected):
        raise RuntimeError("the report does not contain every input record")

    page.append(
        '<section><h2>Input reconciliation</h2><p class="intro">Every input record is '
        'shown once in its own section.</p><div class="scroll" tabindex="0" role="region" '
        'aria-label="Input reconciliation"><table><thead><tr><th scope="col">Part</th>'
        '<th scope="col">Format</th><th scope="col">Title</th><th scope="col">Scope</th>'
    )
    page.extend('<th scope="col">%s</th>' % kind.capitalize() for kind in KINDS)
    page.append('<th scope="col">Total</th></tr></thead><tbody>')
    for _, data in parts:
        sizes = [len(data[kind]) for kind in KINDS]
        cells = [
            "<code>%s</code>" % esc(data["part"]), esc(data["format"]),
            show_value("title", data["title"], "text?", names),
            show_value("scope", data["scope"], "text?", names),
        ]
        cells.extend(str(size) for size in sizes + [sum(sizes)])
        page.append("<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells))
    for label, items in (("All input", expected), ("Shown in report", shown)):
        sizes = [sum(found == kind for found, _ in items) for kind in KINDS]
        page.append('<tr><th scope="row" colspan="4">%s</th>%s</tr>' % (
            label, "".join("<td>%d</td>" % size for size in sizes + [len(items)])
        ))
    page.append(
        "</tbody></table></div></section><section><h2>Still needs a person</h2><ul>"
        "<li>Open each cited source and confirm that it states the recorded fact.</li>"
        "<li>Confirm that the purchasing ID names a budget that approves and pays on its own.</li>"
        "<li>Check the requested criteria, source independence and buying authority separately.</li>"
        "<li>Test the rival explanation and complete the next verification.</li>"
        "<li>Decide whether shared names or similar IDs describe one budget.</li>"
        "</ul><p>The checks cover structure, dates and record links. They do not "
        "establish that a claim is true or that contact is allowed.</p></section>"
        "</main></body></html>\n"
    )
    return "".join(page)


def write_new(path, content):
    # Mode "x" refuses any existing path, including a symlink with no target.
    handle = open(path, "xb")
    try:
        with handle:
            handle.write(content)
    except BaseException:
        os.unlink(path)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="validate parts and print counts")
    check.add_argument("inputs", nargs="+", metavar="INPUT")
    draw = commands.add_parser("render", help="validate parts and create a new HTML file")
    draw.add_argument("output", metavar="OUTPUT")
    draw.add_argument("inputs", nargs="+", metavar="INPUT")
    args = parser.parse_args(argv)

    parts, errors = read_parts(args.inputs)
    rows = []
    if not errors:
        rows = [
            (place, data["part"], kind, record)
            for place, data in parts for kind in KINDS for record in data[kind]
        ]
        errors = check_records(parts, rows)
    if errors:
        for error in errors:
            print("error: " + error, file=sys.stderr)
        print("problems: %d. Nothing was written." % len(errors), file=sys.stderr)
        return 1

    if args.command == "render":
        content = render(parts, rows).encode("utf-8")
        try:
            write_new(args.output, content)
        except FileExistsError:
            print("error: %s already exists. Choose a new path." % ascii(args.output),
                  file=sys.stderr)
            return 1
        except OSError as error:
            print("error: cannot create %s: %s" % (ascii(args.output), error.strerror),
                  file=sys.stderr)
            return 1

    print("valid: parts %d, records %d" % (len(parts), len(rows)))
    for kind, count, detail in summary(rows):
        print("%s: %d%s" % (kind, count, " (%s)" % detail if detail else ""))
    print("shared names kept apart: %d" % len(shared_names(rows)))
    if args.command == "render":
        print("created: " + ascii(args.output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
