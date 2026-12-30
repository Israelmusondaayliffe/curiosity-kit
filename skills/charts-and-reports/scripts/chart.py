#!/usr/bin/env python3
"""Draw a checked CSV as a standalone SVG dot chart.

Every row shares one linear scale that includes zero. Labels and numbers are
shown exactly as they appear in the CSV, in source order. Anything that cannot
be drawn faithfully is refused with a JSON error on stderr.

Synthetic example, depots.csv:
    depot,change,low,high
    North yard,-2.40,-3.10,-1.70
    Harbour,0.85,-0.20,1.90

    python3 scripts/chart.py depots.csv --label depot --value change \
        --lower low --upper high --unit "minutes per stop" \
        --title "Harbour stops may have slowed" --caption "Synthetic data." \
        --source "Illustrative depot log" \
        --alt "North yard fell. The Harbour range crosses zero." --out depots.svg
"""

import argparse
import csv
import hashlib
import io
import json
import math
import os
import re
import stat
import sys
import unicodedata
import xml.etree.ElementTree as ET
from decimal import Decimal
from fractions import Fraction
from html import escape

MAX_BYTES = 1024 * 1024
MAX_ROWS = 30
TEXT_LIMITS = {"title": 160, "caption": 600, "source": 300, "alt": 800, "unit": 80}
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")

WIDTH = 900
MARGIN = 24
GAP = 24
LABEL_MAX = 240
JOINED_BOUNDS_MAX = 200
TITLE_SIZE, LABEL_SIZE, NUMBER_SIZE, TICK_SIZE = 22, 14, 13, 12
LABEL_LEADING, NUMBER_LEADING = 20, 18
INK, MUTED, ACCENT = "#1f2933", "#4a5560", "#0b5cad"
GRID, RULE = "#cfd6dd", "#e6eaee"


class ChartError(Exception):
    """A refusal that is safe to show, with no paths or cell contents."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # The standard message can repeat argument values.
        raise ChartError("Arguments are missing or invalid. Run with --help for the options.")


def parse_args(argv):
    parser = Parser(
        description="Draw a checked UTF-8 CSV as an accessible SVG dot chart.",
        epilog="Use --option=text when the text starts with a hyphen.",
        allow_abbrev=False,
    )
    parser.add_argument("input", help="regular CSV file, at most 1 MiB and 30 data rows")
    parser.add_argument("--label", required=True, help="column holding unique category names")
    parser.add_argument("--value", required=True, help="column holding the plotted numbers")
    parser.add_argument("--lower", help="column holding lower bounds, needs --upper")
    parser.add_argument("--upper", help="column holding upper bounds, needs --lower")
    for name, limit in TEXT_LIMITS.items():
        parser.add_argument(f"--{name}", required=True, help=f"text, at most {limit} characters")
    parser.add_argument("--out", required=True, help="new SVG path, never overwritten")
    parser.add_argument("--expect-sha256", help="refuse input whose bytes have another digest")
    return parser.parse_args(argv)


# Input checks


def check_text(text, name, limit):
    if not text.strip():
        raise ChartError(f"{name} is blank.")
    if len(text) > limit:
        raise ChartError(f"{name} is longer than {limit} characters.")
    marks = 0
    for char in text:
        category = unicodedata.category(char)
        if (
            category in ("Cc", "Cs", "Cn", "Co", "Zl", "Zp")
            or (category == "Cf" and char not in "\u200c\u200d")
            or char in "\u2e3a\u2e3b\ufdfd"
            or "\U00012000" <= char <= "\U0001254f"
        ):
            raise ChartError(
                f"{name} has a line break, control, unassigned or extra-wide "
                "character that cannot be drawn reliably."
            )
        marks = marks + 1 if category in ("Mn", "Me") else 0
        if marks > 4:
            raise ChartError(f"{name} stacks too many combining marks on one character.")


def parse_number(text, place):
    if len(text) > 40 or not NUMBER.fullmatch(text):
        raise ChartError(f"{place} must be a plain decimal number of at most 40 characters.")
    if not re.split("[eE]", text)[0].strip("+-0."):
        return Fraction(0)
    # The range check comes first so a huge exponent is never expanded.
    approximate = float(text)
    if math.isinf(approximate):
        raise ChartError(f"{place} is too large for a binary64 number.")
    if approximate == 0:
        raise ChartError(f"{place} is nonzero but too small for a binary64 number.")
    return Fraction(Decimal(text))


def read_input(path):
    refusal = "Input must be a regular file, not a link, folder, pipe or device."
    flags = os.O_RDONLY
    for name in ("O_NOFOLLOW", "O_NONBLOCK", "O_BINARY"):
        flags |= getattr(os, name, 0)
    try:
        if not stat.S_ISREG(os.lstat(path).st_mode):
            raise ChartError(refusal)
        with open(path, "rb", opener=lambda name, _: os.open(name, flags)) as handle:
            if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
                raise ChartError(refusal)
            data = handle.read(MAX_BYTES + 1)
    except (OSError, ValueError):
        raise ChartError("Input could not be opened or read.") from None
    if len(data) > MAX_BYTES:
        raise ChartError("Input is larger than 1 MiB.")
    return data


def parse_rows(data, label_column, number_columns):
    try:
        # A leading byte order mark is dropped here, but the digest still covers it.
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ChartError("Input is not valid UTF-8.") from None

    records = []
    try:
        for record in csv.reader(io.StringIO(text, newline=""), strict=True):
            records.append(record)
            if len(records) > MAX_ROWS + 1:
                raise ChartError(f"Input has more than {MAX_ROWS} data rows.")
    except csv.Error:
        raise ChartError("Input is not well-formed CSV.") from None
    if len(records) < 2:
        raise ChartError("Input needs a header and at least one data row.")

    header = records[0]
    if not all(name.strip() for name in header):
        raise ChartError("Header names must not be blank.")
    if len(set(header)) != len(header):
        raise ChartError("Header names must be unique.")
    if not {label_column, *number_columns} <= set(header):
        raise ChartError("A selected column is not in the header.")

    rows, seen = [], set()
    for index, record in enumerate(records[1:], 1):
        place = f"Data row {index}"
        if len(record) != len(header):
            raise ChartError(f"{place} does not have the same number of cells as the header.")
        cells = dict(zip(header, record))
        label = cells[label_column]
        check_text(label, f"{place} label", 160)
        if label in seen:
            raise ChartError(f"{place} repeats an earlier label.")
        seen.add(label)
        numbers = [cells[column] for column in number_columns]
        roles = ("value", "lower bound", "upper bound")
        points = [parse_number(n, f"{place} {role}") for n, role in zip(numbers, roles)]
        if len(points) == 3 and not points[1] <= points[0] <= points[2]:
            raise ChartError(f"{place} has bounds that do not contain the value.")
        rows.append({"label": label, "numbers": numbers, "points": points})
    return rows


# Text measurement


def char_ems(char):
    """Return a ceiling for one character's width in ems.

    shortcut: the ceilings cover Arial, Helvetica, Liberation, DejaVu and
    Verdana Sans, embed real font metrics if a renderer uses a wider face.
    """
    if char < "\x80":
        if char in " !'(),-./:;I[]\\|fijlrt":
            return 0.46
        if char in "MW@%mw":
            return 1.08
        return 0.65 if char.isdigit() or char.islower() else 0.85
    category = unicodedata.category(char)
    if category in ("Mn", "Me", "Cf"):
        return 0
    ceiling = 1.4 if category == "So" or char > "\uffff" else 1.1
    if unicodedata.east_asian_width(char) in "WF":
        return ceiling
    parts = unicodedata.normalize("NFKD", char)
    expanded = sum(map(char_ems, parts)) if parts != char else 0
    if unicodedata.normalize("NFD", char)[0] < "\x80":
        return expanded  # An accented ASCII letter is as wide as its base.
    return max(ceiling, expanded)


def measure(text, size):
    return sum(map(char_ems, text)) * size


def clusters(text):
    """Split text where a line may break without separating joined characters."""
    parts = []
    for char in text:
        attached = (
            unicodedata.category(char).startswith("M")
            or char in "\u200c\u200d"
            or "\U0001f3fb" <= char <= "\U0001f3ff"
        )
        if parts and (attached or parts[-1].endswith("\u200d")):
            parts[-1] += char
        else:
            parts.append(char)
    return parts


def wrap(text, limit, size):
    """Break text into lines that join back to exactly the original text."""
    lines = [""]
    for word in re.findall(r" +|[^ ]+", text):
        # One ordinary space may hang past the limit because it has no ink.
        if word == " " or measure(lines[-1] + word, size) <= limit:
            lines[-1] += word
        elif measure(word, size) <= limit:
            lines.append(word)
        else:
            for piece in clusters(word):
                if measure(piece, size) > limit:
                    raise ChartError("Text has a joined character sequence too wide to draw.")
                if lines[-1] and measure(lines[-1] + piece, size) > limit:
                    lines.append("")
                lines[-1] += piece
    return lines


# Scale


def tick_text(coefficient, power, plain):
    if coefficient == 0:
        return "0"
    value = Decimal(coefficient).scaleb(power)
    return format(value, "f") if plain else format(value.normalize(), "e")


def make_scale(points, width):
    """Return the domain ends and ticks as exact fractions with fitted labels."""
    low, high = min(0, *points), max(0, *points)
    if low == high:
        high = 1
    for count in range(7, 0, -1):
        target = Fraction(high - low) / count
        power = len(str(target.numerator)) - len(str(target.denominator))
        if Fraction(10) ** power > target:
            power -= 1
        for multiple, exponent in ((1, power), (2, power), (5, power), (1, power + 1)):
            step = multiple * Fraction(10) ** exponent
            if step >= target:
                break
        first, last = math.floor(low / step), math.ceil(high / step)
        plain = exponent >= -4 and max(-first, last) * step < 10**7
        ticks = [
            (n * step, tick_text(n * multiple, exponent, plain))
            for n in range(first, last + 1)
        ]
        halves = [measure(label, TICK_SIZE) / 2 for _, label in ticks]
        spacing = width / (last - first)
        if all(a + b + 12 <= spacing for a, b in zip(halves, halves[1:])):
            return first * step, last * step, ticks
    raise ChartError("Axis labels do not fit the plot without colliding.")


# Drawing


def draw_text(x, baseline, lines, size, fill, leading=0, extra=""):
    spans = "".join(
        f'<tspan x="{x:.2f}" y="{baseline + index * leading:.2f}">'
        f"{escape(line, quote=False)}</tspan>"
        for index, line in enumerate(lines)
    )
    return f'<text font-size="{size}" fill="{fill}"{extra}>{spans}</text>'


def draw_line(x1, y1, x2, y2, stroke, width=1):
    return (
        f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
        f'stroke="{stroke}" stroke-width="{width}"/>'
    )


def add_paragraph(parts, y, text, size, fill, bold=False):
    """Add full-width wrapped text and return the y position below it."""
    leading = round(size * 1.45)
    lines = wrap(text, WIDTH - 2 * MARGIN, size * (1.2 if bold else 1))
    extra = ' font-weight="700"' if bold else ""
    parts.append(draw_text(MARGIN, y + size, lines, size, fill, leading, extra))
    return y + len(lines) * leading


def number_lines(numbers):
    if len(numbers) == 1:
        return numbers
    value, lower, upper = numbers
    joined = f"{lower} to {upper}"
    if measure(joined, NUMBER_SIZE) <= JOINED_BOUNDS_MAX:
        return [value, joined]
    return [value, f"{lower} to", upper]


def describe(rows, args):
    """Return the text equivalent, including every plotted number."""
    lines = [args.alt, f"Unit: {args.unit}", "Data in source order:"]
    for row in rows:
        entry = f"{row['label']}: {row['numbers'][0]}"
        if len(row["numbers"]) == 3:
            entry += f", supplied bounds {row['numbers'][1]} to {row['numbers'][2]}"
        lines.append(entry)
    return "\n".join(lines + [f"Caption: {args.caption}", f"Source: {args.source}"])


def render(rows, args, digest):
    bounded = args.lower is not None
    header = ["Value", "Lower to upper"] if bounded else ["Value"]
    label_blocks = [wrap(row["label"], LABEL_MAX, LABEL_SIZE) for row in rows]
    number_blocks = [number_lines(row["numbers"]) for row in rows]

    label_width = min(LABEL_MAX, max(measure(row["label"], LABEL_SIZE) for row in rows))
    number_width = max(
        measure(line, NUMBER_SIZE) for block in [header, *number_blocks] for line in block
    )
    plot_x = MARGIN + label_width + GAP
    number_x = WIDTH - MARGIN - number_width
    plot_width = number_x - GAP - plot_x
    low, high, ticks = make_scale([p for row in rows for p in row["points"]], plot_width)

    def position(value):
        return plot_x + float((value - low) / (high - low)) * plot_width

    parts = []
    y = add_paragraph(parts, MARGIN, args.title, TITLE_SIZE, INK, bold=True)
    y = add_paragraph(parts, y + 4, f"Unit: {args.unit}", 14, MUTED) + 12
    parts.append(draw_text(number_x, y + 13, header, NUMBER_SIZE, MUTED, NUMBER_LEADING))
    y += len(header) * NUMBER_LEADING + 8

    top, marks = y, []
    for row, labels, numbers in zip(rows, label_blocks, number_blocks):
        label_height = len(labels) * LABEL_LEADING
        number_height = len(numbers) * NUMBER_LEADING
        height = max(label_height, number_height) + 18
        middle = y + height / 2
        parts.append(draw_line(MARGIN, y, WIDTH - MARGIN, y, RULE))
        marks.append(
            draw_text(MARGIN, middle - label_height / 2 + 15, labels, LABEL_SIZE, INK, LABEL_LEADING)
        )
        baseline = middle - number_height / 2 + 13.5
        marks.append(draw_text(number_x, baseline, numbers[:1], NUMBER_SIZE, INK))
        if bounded:
            marks.append(
                draw_text(
                    number_x, baseline + NUMBER_LEADING, numbers[1:],
                    NUMBER_SIZE, MUTED, NUMBER_LEADING,
                )
            )
            start, end = (position(point) for point in row["points"][1:])
            marks.append(draw_line(start, middle, end, middle, ACCENT, 2))
            # Caps stand taller than the dot, so a narrow interval stays visible.
            for x in (start, end):
                marks.append(draw_line(x, middle - 9, x, middle + 9, ACCENT, 2))
        marks.append(
            f'<circle cx="{position(row["points"][0]):.2f}" cy="{middle:.2f}" r="5" '
            f'fill="{ACCENT}" stroke="#ffffff"/>'
        )
        y += height

    parts.append(draw_line(MARGIN, y, WIDTH - MARGIN, y, RULE))
    for value, label in ticks:
        x, zero = position(value), value == 0
        parts.append(draw_line(x, top, x, y + 5, INK if zero else GRID, 1.5 if zero else 1))
        parts.append(
            draw_text(x, y + 20, [label], TICK_SIZE, INK if zero else MUTED,
                      extra=' text-anchor="middle"')
        )
    parts.extend(marks)

    key = "Dots show values. The dark vertical line marks zero."
    if bounded:
        key += " Capped lines show the supplied lower and upper bounds."
    y = add_paragraph(parts, y + 34, key, 12, MUTED)
    y = add_paragraph(parts, y + 10, args.caption, 14, INK)
    y = add_paragraph(parts, y + 8, f"Source: {args.source}", 12, MUTED)
    height = y + MARGIN

    # The ID covers every rendering choice, so different charts on one page stay distinct.
    choices = [digest, args.label, args.value, args.lower, args.upper]
    choices += [getattr(args, name) for name in TEXT_LIMITS]
    chart_id = hashlib.sha256(json.dumps(choices).encode("utf-8")).hexdigest()[:12]
    title_id, desc_id = f"title-{chart_id}", f"desc-{chart_id}"
    metadata = json.dumps({"source_sha256": digest, "rows": len(rows)})
    return "\n".join(
        [
            '<?xml version="1.0" encoding="UTF-8"?>',
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="{title_id}" '
            f'aria-describedby="{desc_id}" xml:space="preserve" style="white-space:pre" '
            "font-family=\"Arial, Helvetica, 'Liberation Sans', 'DejaVu Sans', sans-serif\">",
            f'<title id="{title_id}">{escape(args.title, quote=False)}</title>',
            f'<desc id="{desc_id}">{escape(describe(rows, args), quote=False)}</desc>',
            f"<metadata>{escape(metadata, quote=False)}</metadata>",
            f'<rect width="{WIDTH}" height="{height}" fill="#ffffff"/>',
            *parts,
            "</svg>\n",
        ]
    ).encode("utf-8")


def write_new(path, data):
    try:
        # Exclusive creation also refuses an existing or dangling symlink.
        handle = open(path, "xb")
    except FileExistsError:
        raise ChartError("Output already exists. Choose a new path.") from None
    except (OSError, ValueError):
        raise ChartError("Output could not be created.") from None
    try:
        with handle:
            handle.write(data)
    except OSError:
        os.unlink(path)
        raise ChartError("Output could not be written. The partial file was removed.") from None


def build(args):
    if (args.lower is None) != (args.upper is None):
        raise ChartError("Supply both --lower and --upper, or neither.")
    number_columns = [args.value]
    if args.lower is not None:
        number_columns += [args.lower, args.upper]
    if len({args.label, *number_columns}) != len(number_columns) + 1:
        raise ChartError("Each selected column must be different.")
    for name, limit in TEXT_LIMITS.items():
        check_text(getattr(args, name), f"--{name}", limit)
    expected = args.expect_sha256
    if expected is not None and not re.fullmatch("[0-9a-fA-F]{64}", expected):
        raise ChartError("--expect-sha256 must be 64 hexadecimal characters.")

    data = read_input(args.input)
    digest = hashlib.sha256(data).hexdigest()
    if expected is not None and digest != expected.lower():
        raise ChartError("Input bytes do not match --expect-sha256.")
    rows = parse_rows(data, args.label, number_columns)
    svg = render(rows, args, digest)
    try:
        ET.fromstring(svg)
    except ET.ParseError:
        raise ChartError("The chart could not be written as well-formed XML.") from None
    write_new(args.out, svg)

    verified = ["CSV structure and selected cells", "SVG is well-formed XML", "output path was new"]
    unverified = [
        "accuracy of the source data",
        "statistical meaning of values and bounds",
        "appearance in the final viewer",
        "approval to publish",
    ]
    if args.lower is not None:
        verified.append("supplied bounds contain each value")
    if expected is not None:
        verified.append("input bytes match the expected digest")
    else:
        unverified.append("input identity, because no expected digest was supplied")
    return {
        "status": "rendered",
        "output": args.out,
        "source_sha256": digest,
        "rows": len(rows),
        "verified": verified,
        "unverified": unverified,
    }


def main(argv=None):
    try:
        result = build(parse_args(argv))
    except ChartError as error:
        message = str(error)
    except OSError:
        message = "A file operation failed. Check the output folder before trying again."
    else:
        print(json.dumps(result))
        return 0
    print(json.dumps({"status": "error", "error": message}), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
