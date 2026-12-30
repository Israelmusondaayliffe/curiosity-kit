#!/usr/bin/env python3
"""Keep exact clip bytes offline, bound to one scene, shot, take and version.

  takes.py save   --store DIR --record FILE --source MEDIA
  takes.py verify --store DIR --record FILE
  takes.py pin    --store DIR --record FILE

Prints one JSON report. Exit 0 success, 1 missing, conflicting or altered
evidence, 2 invalid or blocked. Needs macOS or Linux, and hard links in DIR.
"""
import argparse
import hashlib
import io
import json
import os
import re
import secrets
import shutil
import stat
import sys
from pathlib import Path

KEYS = ("scene", "shot", "take", "version", "sha256")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
SHA = re.compile(r"[0-9a-f]{64}")
CHUNK = 1 << 20
RECORD_LIMIT = 1 << 16


class Blocked(Exception):
    """The request is invalid or unsafe to carry out."""


class Mismatch(Exception):
    """The evidence is missing, conflicting or altered."""

    def __init__(self, message, found=None):
        super().__init__(message)
        self.found = found


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Blocked(message)


def absolute(text):
    if not text:
        raise Blocked("a path argument is empty")
    return Path(os.path.abspath(text))


def guard(path):
    """Return lstat for path, None if absent. Refuse any symlink on the way."""
    info = None
    for part in [*reversed(path.parents), path]:
        try:
            info = os.lstat(part)
        except FileNotFoundError:
            return None
        if stat.S_ISLNK(info.st_mode):
            raise Blocked(f"symlink in path: {part}")
    return info


def open_plain(path):
    guard(path)
    # O_NONBLOCK keeps a named pipe from hanging the open.
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise Blocked(f"not a regular file: {path}")
    return os.fdopen(fd, "rb")


def digest(path):
    total = hashlib.sha256()
    with open_plain(path) as stream:
        for chunk in iter(lambda: stream.read(CHUNK), b""):
            total.update(chunk)
    return total.hexdigest()


def read_small(path):
    with open_plain(path) as stream:
        data = stream.read(RECORD_LIMIT + 1)
    if len(data) > RECORD_LIMIT:
        raise Blocked(f"too large to be a record: {path}")
    return data


def unique(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError("repeated key")
    return out


def parse(data, extra):
    try:
        rec = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    except (ValueError, RecursionError) as exc:
        raise Blocked(f"record is not valid JSON: {exc}")
    if type(rec) is not dict or not set(KEYS) <= set(rec) <= {*KEYS, extra}:
        raise Blocked(f"record needs {', '.join(KEYS)}, and may add only {extra}")
    for key in KEYS[:3]:
        if type(rec[key]) is not str or not ID.fullmatch(rec[key]):
            raise Blocked(f"{key} must start with an ASCII letter or digit, then "
                          "use only letters, digits, underscores or hyphens")
    if type(rec["version"]) is not int or rec["version"] < 1:
        raise Blocked("version must be a positive integer")
    if type(rec["sha256"]) is not str or not SHA.fullmatch(rec["sha256"]):
        raise Blocked("sha256 must be 64 lowercase hex characters")
    if type(rec.get(extra, "")) is not str:
        raise Blocked(f"{extra} must be text")
    return rec


def entry_name(rec):
    # Lowercase, so spellings that differ only by case compete for one name.
    parts = (rec["scene"], rec["shot"], rec["take"], f"v{rec['version']}")
    return ".".join(parts).lower() + ".json"


def entry_bytes(kind, rec):
    body = {"kind": kind, **{key: rec[key] for key in KEYS}}
    return (json.dumps(body, indent=2) + "\n").encode("ascii")


def held(store, kind, rec):
    """True if the exact entry exists, False if absent, Mismatch otherwise."""
    path = store / kind / entry_name(rec)
    if guard(path) is None:
        return False
    if read_small(path) != entry_bytes(kind, rec):
        raise Mismatch(f"conflicting or damaged entry: {path}")
    return True


def scan(store):
    """Refuse to write beside an entry that is torn, renamed or foreign."""
    for kind in ("takes", "pins"):
        folder = store / kind
        if guard(folder) is None:
            continue
        for path in sorted(folder.iterdir()):
            if path.name == ".DS_Store":
                continue
            data = read_small(path)
            try:
                rec = parse(data, "kind")
                good = path.name == entry_name(rec) and data == entry_bytes(kind, rec)
            except Blocked:
                good = False
            if not good:
                raise Mismatch(f"unexplained file in the journal: {path}")


def check_blob(store, rec):
    path = store / "blobs" / rec["sha256"]
    if guard(path) is None:
        raise Mismatch(f"stored bytes are missing: {path}")
    found = digest(path)
    if found != rec["sha256"]:
        raise Mismatch(f"stored bytes were altered: {path}", found)


def audit(store, rec):
    """Check entry, whole blob and any pin. Return whether a pin exists."""
    if not held(store, "takes", rec):
        blob = guard(store / "blobs" / rec["sha256"])
        raise Mismatch("no take entry; a blob with this name is "
                       + ("absent" if blob is None else "present but unclaimed here"))
    check_blob(store, rec)
    return held(store, "pins", rec)


def sync_folder(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def make(folder):
    if guard(folder) is None:
        folder.mkdir(exist_ok=True)
        sync_folder(folder.parent)


def publish(store, target, stream, want):
    """Stage, reread, then link into place. A link never replaces a file."""
    temp = store / "incoming" / secrets.token_hex(16)
    try:
        with open(temp, "xb") as out:
            shutil.copyfileobj(stream, out, CHUNK)
            out.flush()
            os.fchmod(out.fileno(), os.fstat(out.fileno()).st_mode & 0o444)
            os.fsync(out.fileno())
        found = digest(temp)
        if found != want:
            raise Mismatch("the staged copy differs; nothing was published", found)
        try:
            os.link(temp, target)
        except FileExistsError:
            pass  # The caller checks whatever got there first.
    finally:
        temp.unlink(missing_ok=True)
    sync_folder(target.parent)


def record_entry(store, kind, rec):
    data = entry_bytes(kind, rec)
    publish(store, store / kind / entry_name(rec), io.BytesIO(data),
            hashlib.sha256(data).hexdigest())
    if not held(store, kind, rec):
        raise Mismatch(f"the {kind} entry vanished after it was written")


def save(store, rec, source):
    found = digest(source)
    if found != rec["sha256"]:
        raise Mismatch("the source is not the file this record describes", found)
    scan(store)
    pinned = held(store, "pins", rec)
    if held(store, "takes", rec):
        check_blob(store, rec)
        return pinned
    if pinned:
        raise Mismatch("a pin exists but its take entry is gone")
    for folder in (store, store / "blobs", store / "takes", store / "incoming"):
        make(folder)
    blob = store / "blobs" / rec["sha256"]
    if guard(blob) is None:
        with open_plain(source) as stream:
            publish(store, blob, stream, rec["sha256"])
    check_blob(store, rec)
    record_entry(store, "takes", rec)
    return False


def pin(store, rec):
    scan(store)
    if not audit(store, rec):
        make(store / "pins")
        make(store / "incoming")
        record_entry(store, "pins", rec)
    return True


def main(argv=None):
    parser = Parser(description="Store, verify and pin exact clip bytes offline.")
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("save", "verify", "pin"):
        sub = commands.add_parser(command)
        sub.add_argument("--store", required=True, type=absolute, metavar="DIR")
        sub.add_argument("--record", required=True, type=absolute, metavar="FILE")
        if command == "save":
            sub.add_argument("--source", required=True, type=absolute, metavar="MEDIA")
    report = {}
    try:
        args = parser.parse_args(argv)
        rec = parse(read_small(args.record), "label")
        report["sha256"] = rec["sha256"]
        if args.command == "save":
            result, pinned = "saved", save(args.store, rec, args.source)
        elif args.command == "verify":
            result, pinned = "verified", audit(args.store, rec)
        else:
            result, pinned = "pinned", pin(args.store, rec)
        report.update(result=result, pin="present" if pinned else "absent",
                      blob=str(args.store / "blobs" / rec["sha256"]))
        code = 0
    except Mismatch as exc:
        report.update(result="mismatch", message=str(exc))
        if exc.found:
            report["found_sha256"] = exc.found
        code = 1
    except (Blocked, OSError) as exc:
        report.update(result="error", message=str(exc))
        code = 2
    print(json.dumps(report, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
