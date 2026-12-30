#!/usr/bin/env python3
"""Check supplied passages against an edit, or check one local file's type.

python3 -IB scripts/check_blocks.py blocks
    Reads one UTF-8 JSON object on stdin with exactly three keys:
    "source" and "draft" are strings, and "blocks" is a nonempty list of
    distinct nonempty strings.
    Passes only when each block occurs at least once in source and occurs
    the same number of times in draft. Occurrences are literal code-point
    matches, and overlapping matches count ("aa" occurs twice in "aaa").
    No Unicode normalization, case folding or whitespace handling is applied.
    A pass covers the supplied blocks only. It says nothing about other text,
    block positions, context or quote boundaries. The caller supplies each
    whole uncertain passage and checks context separately.
    The following input is rejected:
      - more than 8 MiB of input
      - invalid UTF-8 or a byte order mark
      - duplicate keys, NaN or Infinity
      - lone surrogates, including escaped ones
      - missing keys, extra keys or wrong types

python3 -IB scripts/check_blocks.py path HOME RELATIVE
    HOME is absolute and is not "/". RELATIVE is relative. Neither path may
    have empty, "." or ".." components.
    The check walks from "/" one component at a time using dir_fd and
    O_NOFOLLOW, so a symlink anywhere, including in an ancestor of HOME,
    is rejected.
    Passes only when the final entry is a regular file with exactly one link.
    The opened descriptor must show the same inode. The file is opened
    read-only and non-blocking. Its contents are never read, and nothing is
    created or changed.
    Directories, devices, FIFOs, sockets, symlinks, missing entries and
    platforms without POSIX dir_fd support are rejected.
    A pass describes that moment only. It grants no authority or access and
    says nothing about later safety.

Output is one fixed line. Input, paths, keys and error detail are never shown.
Exit 0 means pass. Exit 1 means rejected, mismatched, malformed or
unsupported. Exit 2 means a usage error.
"""
import json
import os
import stat
import sys

LIMIT = 8 * 1024 * 1024  # shortcut: whole input held in memory, stream it if passages outgrow this
MESSAGES = {"blocks": ("blocks: every supplied block matched", "blocks: rejected"),
            "path": ("path: single-link regular file present", "path: rejected")}


def _pairs(pairs):
    keys = [k for k, _ in pairs]
    if len(set(keys)) != len(keys):
        raise ValueError
    return dict(pairs)


def _no_constant(_name):
    raise ValueError


def _count(text, block):
    n, i = 0, text.find(block)
    while i >= 0:
        n, i = n + 1, text.find(block, i + 1)
    return n


def check_blocks():
    raw = sys.stdin.buffer.read(LIMIT + 1)
    if len(raw) > LIMIT:
        return False
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs, parse_constant=_no_constant)
    if not isinstance(data, dict) or set(data) != {"source", "draft", "blocks"}:
        return False
    source, draft, blocks = data["source"], data["draft"], data["blocks"]
    if not (isinstance(source, str) and isinstance(draft, str) and isinstance(blocks, list) and blocks):
        return False
    if not all(isinstance(b, str) and b for b in blocks) or len(set(blocks)) != len(blocks):
        return False
    for text in [source, draft] + blocks:
        text.encode("utf-8")  # raises on lone surrogates that arrived as \u escapes
    return all(_count(source, b) >= 1 and _count(source, b) == _count(draft, b) for b in blocks)


def _parts(path):
    parts = path.split("/")
    return parts if all(p not in ("", ".", "..") for p in parts) else None


def check_path(home, rel):
    if not (os.name == "posix" and hasattr(os, "O_NOFOLLOW") and hasattr(os, "O_DIRECTORY")
            and {os.open, os.stat} <= os.supports_dir_fd and os.stat in os.supports_follow_symlinks):
        return False
    if not home.startswith("/") or rel.startswith("/"):
        return False
    home_parts, rel_parts = _parts(home[1:]), _parts(rel)
    if home_parts is None or rel_parts is None:
        return False
    cloexec = getattr(os, "O_CLOEXEC", 0)
    dir_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | cloexec
    fd = os.open("/", dir_flags)
    try:
        for name in home_parts + rel_parts[:-1]:
            nxt = os.open(name, dir_flags, dir_fd=fd)
            os.close(fd)
            fd = nxt
        before = os.stat(rel_parts[-1], dir_fd=fd, follow_symlinks=False)
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
            return False  # rejects FIFOs and devices before any open could block
        file_flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_NOCTTY | cloexec
        ffd = os.open(rel_parts[-1], file_flags, dir_fd=fd)
        try:
            after = os.fstat(ffd)
        finally:
            os.close(ffd)
        return (stat.S_ISREG(after.st_mode) and after.st_nlink == 1
                and (after.st_dev, after.st_ino) == (before.st_dev, before.st_ino))
    finally:
        os.close(fd)


def main(argv):
    if argv == ["blocks"]:
        command, run = "blocks", check_blocks
    elif len(argv) == 3 and argv[0] == "path":
        command, run = "path", lambda: check_path(argv[1], argv[2])
    else:
        print("usage: check_blocks.py blocks | check_blocks.py path HOME RELATIVE", file=sys.stderr)
        return 2
    try:
        ok = run() is True
    except Exception:  # every parse or OS failure is a rejection, and its detail stays private
        ok = False
    print(MESSAGES[command][0] if ok else MESSAGES[command][1], file=sys.stdout if ok else sys.stderr)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
