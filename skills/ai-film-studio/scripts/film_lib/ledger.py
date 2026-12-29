"""Compare compiled film files with a folder, and commit them without clobbering.

assess() only reads. commit() refuses everything doubtful before its first
write, then swaps files in from .film-pending and replaces the manifest last.

Scene "pier--dusk" shot "2" and scene "pier" shot "dusk--2" both compile to
"pier--dusk--2.txt". Such a path stays with the pair recorded in prompt_owners,
even after that shot is retired and its file deleted.
"""
import contextlib
import hashlib
import json
import os
import re
import shutil
import stat
import sys
from pathlib import Path

MANIFEST = ".film-manifest.json"
PENDING = ".film-pending"
_ID = r"[A-Za-z0-9][A-Za-z0-9_-]*"
_OUTPUT = re.compile(
    rf"(?:scenes|shotlists)/{_ID}\.md"
    rf"|prompts/[A-Za-z0-9][A-Za-z0-9._-]*/{_ID}--{_ID}\.txt")
_BINDING = ("id", "tag", "identity", "state", "parent", "version")


class Blocked(Exception):
    """A refusal. `written` lists new files that are still in place."""

    def __init__(self, message, written=()):
        super().__init__(message)
        self.written = list(written)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _dump(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("ascii")


def _is_digest(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value)


def _ambiguous(rel):
    """True when a prompt name splits into more than one scene/shot pair."""
    if not rel.startswith("prompts/"):
        return False
    name = rel.rsplit("/", 1)[1][:-len(".txt")]
    cuts = [i for i in range(len(name)) if name.startswith("--", i)
            and re.fullmatch(_ID, name[:i]) and re.fullmatch(_ID, name[i + 2:])]
    return len(cuts) > 1


def _owner_fits(rel, owner):
    return (isinstance(owner, (list, tuple)) and len(owner) == 2
            and all(isinstance(p, str) and re.fullmatch(_ID, p) for p in owner)
            and rel.startswith("prompts/")
            and rel.rsplit("/", 1)[1] == "--".join(owner) + ".txt")


# Reading

def _unique(pairs):
    found = dict(pairs)
    if len(found) != len(pairs):
        raise ValueError("repeated key")
    return found


def _no_constant(name):
    raise ValueError(f"{name} is not allowed")


def _parse(raw):
    data = json.loads(raw, object_pairs_hook=_unique, parse_constant=_no_constant)
    if not isinstance(data, dict) or data.get("tool") != "film.py":
        raise ValueError("not a film.py manifest")
    if type(data.get("version")) is not int or data["version"] != 1:
        raise ValueError("unsupported manifest version")
    if not _is_digest(data.get("source_sha256")):
        raise ValueError("source_sha256 is missing or malformed")
    for key in ("targets", "target_profiles", "asset_bindings"):
        if not isinstance(data.get(key), list):
            raise ValueError(f"{key} is missing or malformed")
    files, owners = data.get("files"), data.get("prompt_owners", {})
    if not isinstance(files, dict) or not isinstance(owners, dict):
        raise ValueError("files or prompt_owners is malformed")
    for rel, entry in files.items():
        if not (_OUTPUT.fullmatch(rel) and isinstance(entry, dict)
                and _is_digest(entry.get("sha256"))
                and _is_digest(entry.get("dependency_sha256"))):
            raise ValueError(f"incomplete or unsafe record for {rel!r}")
    for rel, owner in owners.items():
        if not (rel in files and _OUTPUT.fullmatch(rel) and _owner_fits(rel, owner)):
            raise ValueError(f"prompt_owners entry {rel!r} has no matching file record")
    names = {*files, *owners}
    if len({rel.casefold() for rel in names}) != len(names):
        raise ValueError("two records differ only by case")
    return data


_MAC_ALIASES = {"/tmp": "/private/tmp", "/var": "/private/var"}


def _system_alias(path):
    """True only for macOS's own /tmp or /var link onto a real /private folder."""
    real = _MAC_ALIASES.get(str(path))
    if real is None or sys.platform != "darwin":
        return False
    aim = os.path.normpath(os.path.join(str(path.parent), os.readlink(path)))
    return (aim == real and os.path.isdir(real)
            and not os.path.islink("/private") and not os.path.islink(real))


def _check_out(out):
    for path in (out, *out.parents):
        if path.is_symlink() and (path == out or not _system_alias(path)):
            raise Blocked(f"{path} is a symlink; give --out a real folder")
        if os.path.lexists(path) and not path.is_dir():
            raise Blocked(f"{path} is not a folder")


def _lookup(out, rel):
    """Return (exists, problem), matching exact spelling at every level."""
    here, parts = out, rel.split("/")
    for depth, name in enumerate(parts, 1):
        try:
            names = os.listdir(here)
        except FileNotFoundError:
            return False, None
        if name not in names:
            twin = next((n for n in names if n.casefold() == name.casefold()), None)
            return False, twin and f"{twin!r} already uses this name in another case"
        here = here / name
        mode = os.lstat(here).st_mode
        if depth < len(parts) and not stat.S_ISDIR(mode):
            return True, f"{name!r} is not a real folder"
        if depth == len(parts) and not stat.S_ISREG(mode):
            return True, f"{name!r} is not a regular file"
    return True, None


def _is_input(path, inputs):
    return any(os.path.samefile(path, source) for source in inputs)


def _read_manifest(out, inputs):
    """Return (raw bytes, parsed manifest, problem)."""
    present, problem = _lookup(out, MANIFEST)
    if problem or not present:
        return None, None, problem and f"{MANIFEST}: {problem}"
    raw = (out / MANIFEST).read_bytes()
    try:
        if _is_input(out / MANIFEST, inputs):
            raise ValueError("this is one of the input files")
        return raw, _parse(raw), None
    except (ValueError, RecursionError) as error:
        return raw, None, (f"{MANIFEST}: {error}. It proves no ownership; "
                           "use a fresh --out folder")


def _judge(out, rel, item, record, holder, twin, inputs):
    """Return (state, digest on disk or None, note)."""
    conflict = "unowned-conflict"
    if twin != rel:
        return conflict, None, f"differs only by case from {twin}"
    if _ambiguous(rel) and (record or holder) and holder != list(item.owner):
        who = f"scene {holder[0]}, shot {holder[1]}" if holder else "an unrecorded pair"
        return conflict, None, f"this name belongs to {who}; use a fresh --out folder"
    present, problem = _lookup(out, rel)
    if problem:
        return conflict, None, problem
    if not present:
        return "missing", None, None
    if _is_input(out / rel, inputs):
        return conflict, None, "this is one of the input files"
    seen = digest((out / rel).read_bytes())
    if record is None:
        return conflict, seen, "the manifest has no record of this file"
    same_source = record["dependency_sha256"] == item.dependency_sha256
    same_bytes = seen == digest(item.data)
    # Equal dependencies must regenerate equal bytes, whatever hash is recorded.
    if seen != record["sha256"] or (same_source and not same_bytes):
        return "modified-output", seen, None
    return ("current" if same_source else "stale-source"), seen, None


def assess(out, project, profiles, expected, source_sha, inputs=()):
    """Describe the folder against freshly compiled bytes. Never writes."""
    _check_out(out)
    raw, old, problem = _read_manifest(out, inputs)
    files = dict(old["files"]) if old else {}
    owners = dict(old.get("prompt_owners", {})) if old else {}
    names = {rel.casefold(): rel for rel in (*files, *owners)}
    states, seen, notes = {}, {}, {}
    for rel, item in expected.items():
        if not _OUTPUT.fullmatch(rel) or (
                rel.startswith("prompts/") and not _owner_fits(rel, item.owner)):
            raise Blocked(f"unsafe or mislabelled output path {rel!r}")
        twin = names.setdefault(rel.casefold(), rel)
        states[rel], seen[rel], notes[rel] = _judge(
            out, rel, item, files.get(rel), owners.get(rel), twin, inputs)
    # Retired records stay, so a retired name is never free for another owner.
    # Only names something still occupies are listed: a file, link, folder or case
    # twin. _lookup uses lstat, so it never follows a link, and nothing is deleted.
    obsolete = []
    for rel in sorted(set(files) - set(expected)):
        present, problem = _lookup(out, rel)
        if present or problem:
            obsolete.append(rel)
    for rel, item in expected.items():
        files[rel] = {"sha256": digest(item.data),
                      "dependency_sha256": item.dependency_sha256}
        if _ambiguous(rel):
            owners[rel] = list(item.owner)
    bindings = []
    for asset in project["assets"]:
        binding = {key: asset.get(key) for key in _BINDING}
        if "reference_sha256" in asset:
            binding["reference_sha256"] = asset["reference_sha256"]
        bindings.append(binding)
    wanted = _dump({
        "tool": "film.py", "version": 1, "source_sha256": source_sha,
        "targets": [profile["id"] for profile in profiles],
        "target_profiles": profiles, "asset_bindings": bindings,
        "files": files, "prompt_owners": owners})
    if raw is None and not problem:
        manifest = "missing"
    else:
        manifest = "current" if old and _dump(old) == wanted else "mismatch"
    return {"files": states, "seen": seen, "notes": notes, "obsolete": obsolete,
            "source_changed": bool(old) and old["source_sha256"] != source_sha,
            "manifest": manifest, "problem": problem, "raw": raw, "wanted": wanted,
            "pending": os.path.lexists(out / PENDING)}


def blockers(found, repair):
    """List every reason a compile must refuse this folder."""
    reasons = [found["problem"]] if found["problem"] else []
    if found["pending"]:
        reasons.append(
            f"{PENDING} is present: another compile is running or one stopped partway. "
            "If none is running, use a fresh --out folder, or restore the files kept in "
            f"{PENDING}/old, move aside files that compile added, then move {PENDING} away")
    for rel, state in found["files"].items():
        if state == "unowned-conflict":
            reasons.append(f"{rel}: {found['notes'][rel]}")
        elif state == "modified-output" and not repair:
            reasons.append(f"{rel}: edited since it was compiled; keep a copy of the "
                           "edit, then compile with --repair to replace it")
    return reasons


# Writing

def _write(path, data, like=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if like is not None:
        os.chmod(path, stat.S_IMODE(os.lstat(like).st_mode))


def _place(source, target):
    """Give target the source file, failing if target already exists."""
    try:
        os.link(source, target)
    except FileExistsError:
        raise
    except OSError:
        # shortcut: a check then a rename can race on disks without hard links,
        # upgrade if such a folder ever has several writers.
        if os.path.lexists(target):
            raise FileExistsError(f"{target} appeared during the compile")
        os.rename(source, target)


def _sync(folder):
    if os.name == "posix":
        handle = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(handle)
        finally:
            os.close(handle)


def _undo(out, hold, expected, writes, placed):
    """Put replaced files back, same inode and mtime. Return paths that resist."""
    stuck = []
    for rel in reversed(writes):
        target, backup = out / rel, hold / "old" / rel
        try:
            if rel in placed:
                if target.read_bytes() != expected[rel].data:
                    raise OSError(f"{rel} changed during the compile")
                target.unlink()
            if os.path.lexists(backup):
                _place(backup, target)
        except OSError:
            stuck.append(rel)
    return stuck


def commit(job, repair=False):
    """Write what differs, manifest last. Return the data outputs written.

    job is the argument tuple for assess(). Any failure before the manifest
    lands restores the earlier files, or keeps them in .film-pending/old.
    """
    out, expected = job[0], job[3]
    found = assess(*job)
    reasons = blockers(found, repair)
    if reasons:
        raise Blocked("; ".join(reasons))
    seen = found["seen"]
    writes = [rel for rel in expected if seen[rel] != digest(expected[rel].data)]
    if not writes and found["manifest"] == "current":
        return []
    out.mkdir(parents=True, exist_ok=True)
    hold = out / PENDING
    try:
        hold.mkdir()  # exclusive, so it also keeps a second compile out
    except FileExistsError:
        raise Blocked(f"{PENDING} appeared; another compile may be running") from None
    placed, ledger = [], out / MANIFEST
    try:
        if {**assess(*job), "pending": False} != found:
            raise Blocked("the folder changed while the compile was starting")
        for rel in writes:
            _write(hold / "new" / rel, expected[rel].data,
                   out / rel if seen[rel] else None)
        had_manifest = found["raw"] is not None
        _write(hold / "new" / MANIFEST, found["wanted"], ledger if had_manifest else None)
        if had_manifest:
            _write(hold / "old" / MANIFEST, found["raw"], ledger)
        for rel in writes:
            target, backup = out / rel, hold / "old" / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if seen[rel]:
                backup.parent.mkdir(parents=True, exist_ok=True)
                os.rename(target, backup)
                if digest(backup.read_bytes()) != seen[rel]:
                    raise Blocked(f"{rel} changed during the compile")
            _place(hold / "new" / rel, target)
            placed.append(rel)
            _sync(target.parent)
        if had_manifest:
            if ledger.read_bytes() != found["raw"]:
                raise Blocked(f"{MANIFEST} changed during the compile")
            os.replace(hold / "new" / MANIFEST, ledger)
        else:
            _place(hold / "new" / MANIFEST, ledger)
    except BaseException as error:
        stuck = _undo(out, hold, expected, writes, placed)
        if not stuck:
            shutil.rmtree(hold, ignore_errors=True)
        if not isinstance(error, (OSError, Blocked)):
            raise
        outcome = (f"could not undo {', '.join(stuck)}; replaced files are in "
                   f"{PENDING}/old" if stuck else "the earlier files are in place")
        raise Blocked(f"compile stopped: {error}; {outcome}",
                      [rel for rel in placed
                       if rel in stuck and os.path.lexists(out / rel)]) from error
    with contextlib.suppress(OSError):
        _sync(out)
    shutil.rmtree(hold, ignore_errors=True)
    return writes
