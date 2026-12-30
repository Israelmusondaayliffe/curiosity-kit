#!/usr/bin/env python3
"""Check one self-contained HTML explanation for static cues.

Usage
    python3 /path/to/skill/scripts/check_html.py PATH [--json]

The script needs Python 3.9 or later and no other files, so it can be called
by its full path from any working folder. A relative PATH is resolved from the
caller's working folder.

Import
    inspect_file(Path) returns the same dictionary that --json prints and
    prints nothing itself.

Input
    One local regular file in UTF-8, with or without a byte order mark, up to
    1 MiB. The page is only read. It is never run, rendered, changed or fetched.

Result
    status      "static checks passed" or "static checks failed"
    errors      list of strings, including any problem reading the file
    warnings    list of strings for a person to review
    limitation  string stating what the result does not show

Exit codes
    0  no errors, though there may be warnings
    1  a check failed or the file could not be read
    2  the command was used incorrectly

Known limits
    Findings give line numbers and never repeat paths or URLs. A finding in a
    script or style element gives the line where that element starts.
    Each list stops after 100 located findings and says that it stopped.
    JavaScript and CSS are matched as text, not parsed. Aliased functions,
    assembled strings, escaped CSS names, workers, page navigation and resource
    addresses set by a script can be missed. So can addresses set by SVG
    animation and motion inside an image file.
    A network call name found only in a comment or string gives a warning.
    Content in a template element is checked as if it were on the page.
    An SVG icon or decorative image satisfies the visual structure check.
    Passing is a static cue. It is not evidence that anyone opened the page,
    saw a clear picture or could use it with a keyboard or screen reader.
"""

import argparse
import json
import os
import re
import stat
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

MAX_BYTES = 1024 * 1024
MAX_FINDINGS = 100
LIMITATION = (
    "These static checks are not exhaustive. They do not prove a useful diagram, "
    "accurate content, accessibility, safety or working behavior in a browser."
)

# Elements whose content is text, so tags written inside them are not elements.
TEXT_TAGS = {"script", "style", "title", "textarea"}
LOADING_ATTRIBUTES = {
    "img": ("src",),
    "source": ("src",),
    "audio": ("src",),
    "video": ("src", "poster"),
    "track": ("src",),
    "script": ("src",),
    "input": ("src",),
}
LOADING_RELS = {
    "stylesheet", "icon", "apple-touch-icon", "apple-touch-icon-precomposed",
    "mask-icon", "manifest", "preload", "modulepreload", "prefetch",
    "prerender", "preconnect", "dns-prefetch",
}
URL_ATTRIBUTES = {"href", "xlink:href", "src", "action", "formaction"}
SVG_STYLE_ATTRIBUTES = {
    "fill", "stroke", "filter", "mask", "clip-path", "cursor",
    "marker-start", "marker-mid", "marker-end",
}
SVG_MOTION_TAGS = {"animate", "animatetransform", "animatemotion", "set"}

BLOCK_COMMENT = r"/\*.*?(?:\*/|\Z)"
QUOTED = r"\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'"

CSS_QUIET = re.compile(BLOCK_COMMENT + "|" + QUOTED, re.S)
CSS_TOKEN = re.compile(
    BLOCK_COMMENT
    + r"|url\(\s*(?P<bare>[^\s\"')][^)]*)\)?"
    + r"|(?P<string>" + QUOTED + r")"
    + r"|(?P<word>[@\w-]+\(?|\()"
    + r"|(?P<mark>[);{}])",
    re.I | re.S,
)
CSS_URL_CALLS = {"url(", "image-set(", "-webkit-image-set("}
CSS_MOTION = re.compile(
    r"@(?:-\w+-)?keyframes\b"
    r"|(?<![\w.#-])(?:-\w+-)?(?:animation|transition)"
    r"(?:-name|-property|-duration)?\s*:(?!\s*none\b)"
    r"|(?<![\w-])scroll-behavior\s*:\s*smooth\b",
    re.I,
)

# Bracket access such as window["name"] is matched first so it stays visible.
JS_QUIET = re.compile(
    BLOCK_COMMENT
    + r"|//[^\n]*"
    + r"|\[\s*(?P<quote>[\"'`])\w+(?P=quote)\s*\]"
    + r"|" + QUOTED
    + r"|`(?:\\.|[^`\\])*`",
    re.S,
)
JS_GLOBAL = r"(?<![\w$.])(?:window|self|globalThis)\s*\??\.\s*"
JS_CALL = r"\s*(?:\?\.\s*)?\("
JS_CLASSES = r"(?:XMLHttpRequest|WebSocket|EventSource)\b"
NETWORK = re.compile(
    r"(?<![\w$.])fetch" + JS_CALL
    + r"|" + JS_GLOBAL + r"fetch" + JS_CALL
    + r"|(?<![\w$])sendBeacon" + JS_CALL
    + r"|(?<![\w$.])import\s*\("
    + r"|(?<![\w$.])import\b\s*(?:[\w$\s{},*]{1,200}?\bfrom\s*)?[\"']"
    + r"|(?<![\w$.])new\s+" + JS_CLASSES
    + r"|" + JS_GLOBAL + JS_CLASSES
    + r"|[\w$)\]]\[\s*[\"'`](?:fetch|sendBeacon|XMLHttpRequest|WebSocket|EventSource)"
    + r"[\"'`]\s*\]"
)
JS_MOTION = re.compile(
    r"\b(?:requestAnimationFrame|setInterval|startViewTransition)\s*\("
    r"|\.animate\s*\("
)
JS_TYPE = re.compile(r"module|javascript|ecmascript|jscript|livescript")


class PageError(Exception):
    """A reading problem whose message is safe to show."""


def read_page(path):
    # Nonblocking open lets a named pipe be rejected instead of waited on.
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    try:
        descriptor = os.open(path, flags)
        try:
            details = os.fstat(descriptor)
            if not stat.S_ISREG(details.st_mode):
                raise PageError("The input is not a regular file.")
            with os.fdopen(descriptor, "rb", closefd=False) as stream:
                data = stream.read(MAX_BYTES + 1)
        finally:
            os.close(descriptor)
    except FileNotFoundError:
        raise PageError("The file was not found.") from None
    except (OSError, ValueError):
        raise PageError("The file could not be read.") from None
    if len(data) > MAX_BYTES:
        raise PageError("The file is larger than 1 MiB.")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise PageError("The file is not valid UTF-8.") from None


def clean_url(value):
    """Drop the characters a browser drops before it reads a URL."""
    return re.sub(r"[\t\r\n]", "", value).strip("".join(map(chr, range(33))))


def srcset_urls(value):
    """Yield each image address, keeping commas that belong to a data URL."""
    candidate = re.compile(r"[\s,]*([^\s,]\S*)")
    position = 0
    while True:
        match = candidate.match(value, position)
        if not match:
            return
        url = match.group(1)
        position = match.end()
        yield url.rstrip(",")
        if not url.endswith(","):
            comma = value.find(",", position)
            if comma < 0:
                return
            position = comma + 1


def css_urls(css):
    """Yield (address, is_import), skipping comments and ordinary strings."""
    rule = ""
    calls = []
    for token in CSS_TOKEN.finditer(css):
        url = token.group("bare")
        text = token.group("string")
        word = (token.group("word") or "").lower()
        mark = token.group("mark")
        if text and (rule == "@import" or (calls and calls[-1] in CSS_URL_CALLS)):
            url = text[1:-1]
        if url:
            # A namespace address is a name. Browsers do not load it.
            if rule != "@namespace":
                yield url, rule == "@import"
        elif word.endswith("("):
            calls.append(word)
        elif word.startswith("@"):
            rule = word
        elif mark == ")":
            if calls:
                calls.pop()
        elif mark:
            rule = ""
            calls = []


def code_only(source):
    """Blank comments and string text, keeping expressions inside templates."""
    def replace(match):
        text = match.group()
        if text[0] == "[":
            return text
        if text[0] == "/":
            return " "
        if text[0] == "`":
            return '"" ' + " ".join(re.findall(r"\$\{[^}]*", text))
        return '""'

    return JS_QUIET.sub(replace, source)


def add_finding(findings, line, message):
    text = f"line {line}: {message}"
    if text in findings:
        return
    if len(findings) < MAX_FINDINGS:
        findings.append(text)
    elif len(findings) == MAX_FINDINGS:
        findings.append("Further findings were omitted.")


class PageChecker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.errors = []
        self.warnings = []
        self.counts = Counter()
        self.content_started = False
        self.has_doctype = False
        self.has_lang = False
        self.has_viewport = False
        self.has_visual_marker = False
        self.page_title = None
        self.svg_depth = 0
        self.text_tag = None
        self.text_parts = []
        self.text_line = 0
        self.text_type = ""

    def fail(self, line, message):
        add_finding(self.errors, line, message)

    def warn(self, line, message):
        add_finding(self.warnings, line, message)

    def warn_motion(self, line):
        self.warn(line, "motion cue found. Check pause and reduced motion behavior "
                        "in a browser, even if a reduced motion rule exists.")

    # Parser events

    def handle_decl(self, decl):
        if not self.content_started and decl.lower().split() == ["doctype", "html"]:
            self.has_doctype = True

    def handle_data(self, data):
        if data.strip():
            self.content_started = True
        if self.text_tag:
            self.text_parts.append(data)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        # Outside SVG, browsers ignore the slash on these and keep reading text.
        if self.svg_depth or tag not in TEXT_TAGS:
            self.handle_endtag(tag)

    def handle_starttag(self, tag, attrs):
        self.content_started = True
        if self.text_tag:
            return
        line = self.getpos()[0]
        # Browsers use the first value when an attribute is repeated.
        attributes = {}
        for name, value in attrs:
            attributes.setdefault(name, value or "")
        if tag == "svg":
            self.svg_depth += 1
        in_svg = self.svg_depth > 0
        if tag == "image" and not in_svg:
            tag = "img"
        self.counts[tag] += 1

        self.check_page_cues(tag, attributes, line)
        self.check_dependencies(tag, attributes, in_svg, line)
        self.check_actions(tag, attributes, line)
        self.check_active_attributes(attributes, in_svg, line)
        if (in_svg and tag in SVG_MOTION_TAGS) or tag == "marquee" or (
            tag == "video" and "autoplay" in attributes
        ):
            self.warn_motion(line)

        if tag in TEXT_TAGS and not (in_svg and tag in ("title", "textarea")):
            self.text_tag = tag
            self.text_parts = []
            self.text_line = line
            self.text_type = attributes.get("type", "").strip().lower()

    def handle_endtag(self, tag):
        if self.text_tag:
            if tag == self.text_tag:
                self.finish_text()
        elif tag == "svg" and self.svg_depth:
            self.svg_depth -= 1

    def finish_text(self):
        tag = self.text_tag
        text = "".join(self.text_parts)
        self.text_tag = None
        self.text_parts = []
        if tag == "title":
            if self.page_title is None:
                self.page_title = text.strip()
        elif tag == "style":
            self.check_css(text, self.text_line)
        elif tag == "script" and text.strip():
            self.warn(self.text_line, "inline script found. Read it before opening "
                                      "the page.")
            if not self.text_type or JS_TYPE.search(self.text_type):
                self.check_code(text, self.text_line)

    # Checks on one element

    def check_page_cues(self, tag, attributes, line):
        if tag == "html" and attributes.get("lang", "").strip():
            self.has_lang = True
        if tag == "meta":
            if attributes.get("name", "").strip().lower() == "viewport":
                if attributes.get("content", "").strip():
                    self.has_viewport = True
            if attributes.get("http-equiv", "").strip().lower() == "refresh":
                self.fail(line, "meta refresh can reload or leave the page. Remove it.")
        if "data-visual" in attributes:
            self.has_visual_marker = True
        is_image = tag == "img" or (
            tag == "input" and attributes.get("type", "").strip().lower() == "image"
        )
        if is_image and "alt" not in attributes:
            self.fail(line, "image has no alt attribute. Describe the image, or use "
                            "an empty alt if it is decorative.")

    def check_dependencies(self, tag, attributes, in_svg, line):
        if tag in ("iframe", "frame", "object", "embed"):
            self.fail(line, f"{tag} embeds another document or object. Put the "
                            "content in the page.")
        if tag == "base" and "href" in attributes:
            self.fail(line, "base URL changes how links resolve. Remove it.")

        names = LOADING_ATTRIBUTES.get(tag, ())
        if tag == "input" and attributes.get("type", "").strip().lower() != "image":
            names = ()
        for name in names:
            self.check_load(attributes.get(name, ""), f"{tag} {name}", line,
                            is_code=tag == "script")
        if tag in ("img", "source"):
            for url in srcset_urls(attributes.get("srcset", "")):
                self.check_load(url, f"{tag} srcset", line)
        if not in_svg:
            self.check_load(attributes.get("background", ""), "background attribute",
                            line)

        if tag == "link":
            rels = set(attributes.get("rel", "").lower().split())
            if rels & LOADING_RELS:
                self.check_load(attributes.get("href", ""), "link href", line,
                                is_code=bool(rels & {"stylesheet", "modulepreload"}))
                for url in srcset_urls(attributes.get("imagesrcset", "")):
                    self.check_load(url, "link imagesrcset", line)
        elif in_svg and tag != "a":
            for name in ("href", "xlink:href"):
                self.check_load(attributes.get(name, ""), "SVG href", line,
                                is_code=tag == "script")

    def check_load(self, value, place, line, is_code=False):
        url = clean_url(value)
        if not url or url.startswith("#"):
            return
        if url[:5].lower() == "data:":
            if is_code:
                self.fail(line, f"{place} hides code or styles in a data URL. Put "
                                "them in the page so they can be read.")
            return
        self.fail(line, f"{place} needs a separate local or remote resource. "
                        "Embed it in the page.")

    def check_actions(self, tag, attributes, line):
        if tag == "form":
            if attributes.get("action", "").strip():
                self.fail(line, "form has a submission action. Remove it.")
            else:
                self.warn(line, "form without an explicit action can still submit to "
                                "the page address. Confirm that it stays local.")
        if attributes.get("formaction", "").strip():
            self.fail(line, "formaction sets a submission action. Remove it.")
        if tag in ("a", "area") and "ping" in attributes:
            self.fail(line, "link has a tracking ping. Remove it.")

    def check_active_attributes(self, attributes, in_svg, line):
        for name, value in attributes.items():
            if re.fullmatch(r"on[a-z]+", name) and value.strip():
                self.warn(line, "inline event handler found. Read it before opening "
                                "the page.")
                self.check_code(value, line)
            if name in URL_ATTRIBUTES:
                url = clean_url(value)
                if url[:11].lower() == "javascript:":
                    self.warn(line, "javascript: URL found. Use a button and a "
                                    "readable script instead.")
                    self.check_code(unquote(url[11:]), line)
            if name == "style" or (in_svg and name in SVG_STYLE_ATTRIBUTES):
                self.check_css(value, line)

    def check_css(self, css, line):
        for url, is_import in css_urls(css):
            self.check_load(url, "CSS import" if is_import else "CSS URL", line,
                            is_code=is_import)
        if CSS_MOTION.search(CSS_QUIET.sub(" ", css)):
            self.warn_motion(line)

    def check_code(self, source, line):
        code = code_only(source)
        if NETWORK.search(code):
            self.fail(line, "code uses a network API or imports a module. Remove the "
                            "call and embed what the page needs.")
        elif NETWORK.search(source):
            self.warn(line, "a network API name appears in what looks like a comment "
                            "or string. Confirm that no request is made.")
        if JS_MOTION.search(code):
            self.warn_motion(line)

    # Checks on the whole page

    def page_errors(self):
        mains = self.counts["main"]
        headings = self.counts["h1"]
        has_visual = self.has_visual_marker or any(
            self.counts[tag] for tag in ("figure", "svg", "canvas", "img")
        )
        checks = (
            (self.has_doctype, "Missing <!doctype html> before the page content."),
            (self.has_lang, "Missing a lang value on the html element."),
            (self.page_title, "Missing a nonempty document title. An SVG title does "
                              "not count."),
            (self.has_viewport, "Missing a viewport meta element with content."),
            (mains == 1, f"Expected exactly one main element, found {mains}."),
            (headings == 1, f"Expected exactly one h1 element, found {headings}."),
            (has_visual, "Missing visual structure. Use a figure, svg, canvas, image "
                         "or data-visual element."),
            (not self.text_tag, "A title, textarea, script or style element is not "
                                "closed, so the rest of the page was not checked."),
        )
        return [message for passed, message in checks if not passed]


def inspect_file(path):
    """Return the report dictionary for one local HTML file."""
    try:
        text = read_page(path)
    except PageError as problem:
        errors, warnings = [str(problem)], []
    else:
        checker = PageChecker()
        try:
            checker.feed(text)
            checker.close()
        except (AssertionError, NotImplementedError):
            # Python versions differ in how they reject a malformed declaration.
            checker.errors.append("The markup could not be read to the end. Look for a "
                                  "malformed declaration that starts with <!.")
        errors = checker.page_errors() + checker.errors
        warnings = checker.warnings
    return {
        "status": "static checks failed" if errors else "static checks passed",
        "errors": errors,
        "warnings": warnings,
        "limitation": LIMITATION,
    }


class UsageParser(argparse.ArgumentParser):
    def error(self, message):
        # The standard message can repeat a private path, so it is replaced.
        self.print_usage(sys.stderr)
        self.exit(2, "error: give one PATH and, if wanted, --json\n")


def main():
    parser = UsageParser(
        prog="check_html.py",
        description="Check one self-contained HTML file for static cues.",
        epilog=LIMITATION,
        allow_abbrev=False,
    )
    parser.add_argument("path", metavar="PATH", type=Path,
                        help="UTF-8 HTML file, up to 1 MiB")
    parser.add_argument("--json", action="store_true",
                        help="print the report as JSON")
    options = parser.parse_args()
    report = inspect_file(options.path)
    if options.json:
        print(json.dumps(report, indent=2))
    else:
        print(report["status"])
        for message in report["errors"]:
            print(f"error: {message}")
        for message in report["warnings"]:
            print(f"warning: {message}")
        print(f"limitation: {report['limitation']}")
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
