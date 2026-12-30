#!/usr/bin/env python3
"""harness.py: offline helper for the harness-engineering skill. Python 3.9+, stdlib only.

Run as: python3 -I scripts/harness.py COMMAND ...
Exit codes: 0 pass/accept, 1 refuse/reject, 2 usage, 3 unsupported, 4 reconcile.
Output is one JSON object per line. Output never contains file names, paths, edit text
or inspected content. Files are numbered f1, f2, ... in walk order: names sorted within a
folder, a folder's files before its subfolders, links and special files skipped. Bad usage
prints only the fixed usage line and never echoes an argument. Any path with a symlink
component or a ".." segment exits 3. On macOS, give /private/tmp rather than /tmp.

audit --root DIR [--max-files N]        N defaults to 200, maximum 5000
  Read-only. For each regular file it prints class (instructions|settings|other), lines,
  keys and secret_like. Unreadable, binary or oversize files print "not_observed". Links
  are counted and never followed. A final coverage line follows. Effect is not existence:
  this reports files present, not what a host actually loads.

inspect --root DIR [--max-files N]
  Static only. It never runs, imports or installs the subject. It prints findings as
  {"evidence":"f2:L14","kind":K}, where K is one of startup, network, write, exec, mount,
  credential or update. A final line gives limits, basis "static", ceiling and verdict:
  avoid | withhold | consider-narrowly. Any unread, linked, special, binary, oversize or
  capped content, an empty root, or findings beyond the 500 shown caps the verdict and
  ceiling at withhold. Exit is 0 only for consider-narrowly. A verdict is a static
  reading, never a safety promise.

change plan|apply|restore|status --state DIR --plan ID --target FILE --find TEXT --replace TEXT
  Makes one exact edit inside one local UTF-8 text file. The file must be regular, owned by
  you, have one hardlink, no setuid or setgid bit, be 1 MiB or less before and after the
  edit, and contain no NUL. Every command needs the same five values again; a mismatch is
  a refusal (exit 1).
  FIND and REPLACE: one line each, 1 KiB or less, not secret-like (otherwise exit 3).
  FIND must not be empty. ID: 1 to 40 characters from [A-Za-z0-9_-].
  STATE: an owner-only (0700) directory you own, created by plan when absent. It must not be
  the target's folder, sit inside it or contain it, compared by folder identity (exit 3).
  These checks run before plan creates anything.
  plan    FIND must occur exactly once, overlapping matches included (otherwise exit 1).
          Refuses an existing STATE/ID.json or STATE/ID.bak. Writes STATE/ID.json once by
          exclusive create and never rewrites it. It holds hashes, lengths, the match
          offset and the target's device, inode, mode and size. Prints the original hash.
  apply   Needs state planned. Refuses (exit 1) on any change to device, inode, mode, size
          or hash, or FIND not at the recorded offset. Backs up to STATE/ID.bak by exclusive
          create and verifies it, writes ".NAME.ID.harness-tmp" beside the target with the
          unchanged mode, fsyncs it, rechecks the target, renames and verifies the new hash.
          One apply per plan; to edit again, make a new plan.
  restore Needs state applied: current hash, mode and device match the plan, and the backup
          hashes to the original and rebuilds the applied hash with the planned edit. Any
          drift: exit 1, file untouched. Swaps the backup back the same way, prints its hash.
  status  Read-only. Judged from the target, backup and temp file, never from the record
          alone. Prints planned | original | applied (exit 0), drifted (exit 1), or
          temp-leftover | backup-bad | unknown (exit 4), plus one next step. original means
          the target holds the original and a verified backup exists, as after restore or
          an interrupted apply; it does not say whether apply ran. A backup alone
          authorizes nothing. apply and restore exit 4 on temp-leftover, backup-bad or
          unknown. Nothing retries. After an interruption, run status first.
  A malformed, altered or duplicate-key plan file exits 4.
  Limits: single writer, no lock. Close editors first. A write between the last check and
  the rename cannot be detected. Plain local POSIX files only. Only content and permission
  bits are kept; ACLs, extended attributes and timestamps are not, and the target gets a
  new inode, so confirm by hand that none of these matter. Plan files stay until the owner
  deletes them on purpose.

evidence --manifest FILE --receipts FILE --raw DIR
  Accepts or rejects returned skill-evaluation evidence by its bindings. It never grades,
  compares arms or grants permission. Duplicate JSON keys, blank or padded fields and
  malformed ids are rejected. Ids (case, session, reviewer, reviewer_session): 1 to 128
  characters from [A-Za-z0-9._:-], starting with a letter or digit.
  Manifest, one JSON object. Literal example:
    {"host":"cli-2.1","revision":"rev-12","model":"model-x","effort":"high",
     "environment":"e3b0c4","scorer":"rubric-3","input_sha256":"9f86d0",
     "reviewer":"rv-7","reviewer_session":"rs-31","access":"case-files-ro",
     "allowed_sources":["case-input"],"rubric_lines":5,
     "cases":[{"id":"t1","arm":"skill"},{"id":"t2","arm":"baseline"}]}
  Receipts: JSON Lines, one line per attempt. Example line:
    {"case":"t1","arm":"skill","session":"run-2","reviewer":"rv-7","reviewer_session":"rs-31",
     "host":"cli-2.1","model":"model-x","effort":"high","revision":"rev-12",
     "environment":"e3b0c4","scorer":"rubric-3","input_sha256":"9f86d0","access":"case-files-ro",
     "reads":[{"source":"case-input","ok":true}],"status":"completed",
     "raw":"t1.txt","output_sha256":"<sha256 of DIR/t1.txt>","grade":"pass","rubric_line":2}
  Complete: every case has exactly one receipt, and its status is "completed". No receipt
  is missing, duplicated, extra, malformed (truncated) or in another status.
  Credible, checked for each completed receipt:
    - its bindings equal the manifest: host, model, effort, revision, environment, scorer,
      input_sha256, access and the case's arm. One shared access string means equal
      access across arms;
    - the raw file is non-empty, 1 MiB or less, and its hash equals output_sha256;
    - reviewer and reviewer_session equal the assigned ones, and neither is the producing
      session of any receipt;
    - every read attempt, failed ones included, names an allowed source;
    - the grade is pass or fail and rubric_line falls in 1..rubric_lines.
  ACCEPT (exit 0) only when the evidence is complete and credible for every case.
  Otherwise REJECT (exit 1), naming failed properties by position (case#N, receipt#N)
  together with the valid denominator. It cannot establish time order, the real host, or
  that one session produced only one case.
"""
import hashlib
import json
import os
import re
import stat
import sys

USAGE = ("usage: harness.py audit|inspect --root DIR [--max-files N] | change "
         "plan|apply|restore|status --state DIR --plan ID --target FILE --find TEXT "
         "--replace TEXT | evidence --manifest FILE --receipts FILE --raw DIR")
MIB = 1 << 20
SECRET = re.compile(r"(?i)(secret|token|passw|pwd|api.?key|_key\b|\bkey\b|private|credential"
                    r"|bearer|auth|cookie)|[A-Za-z0-9+/=_-]{32,}|\bsk-[A-Za-z0-9]")
KEYLINE = re.compile(r"^\s*[\"']?[A-Za-z0-9_.-]+[\"']?\s*[:=]")
RAWNAME = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]{0,63}")
IDRE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}")
EDIT_SECRET = re.compile(r"(?i:passw(?:or)?d|secret|token|api.?key|bearer|private.?key)\s*[:=]"
                         r"|[A-Za-z0-9+/=_-]{32,}|\bsk-[A-Za-z0-9]")
EDIT_RULE = "find and replace must each be one non-secret UTF-8 line of 1 KiB or less"
KINDS = [
    ("startup", r"(?i)\b(postinstall|preinstall|prepare|on_?start|sessionstart|startup|hooks?"
                r"|entry_?points?|autostart|launchd|cron)\b"),
    ("network", r"(?i)(https?://|wss?://|\b(curl|wget|fetch|requests|urllib|httpx|socket|axios)\b)"),
    ("write", r"(?i)(open\([^)]*['\"][wax]|write_?(text|bytes|file)|\b(rm|mv|chmod|chown|unlink"
              r"|rmtree|truncate)\b)"),
    ("exec", r"(?i)\b(subprocess|exec|eval|os\.system|popen|spawn|child_process|bash|zsh|sh -c"
             r"|npx|uvx|pipx|powershell)\b"),
    ("mount", r"(?i)(\b(mount|volumes?|bind)\b|--volume|\s-v\s+\S+:\S+)"),
    ("credential", SECRET.pattern + r"|\.ssh\b|keychain|getenv|environ|process\.env"),
    ("update", r"(?i)\b(auto.?update|self.?update|latest|pip install|npm (i|install)|git (pull|clone)"
               r"|download|upgrade)\b"),
]
KINDS = [(k, re.compile(p)) for k, p in KINDS]
NEXT = {
    "planned": "apply after the owner approves this exact edit",
    "original": "target holds the original; to edit again make a new plan after owner approval",
    "applied": "keep it, or restore after the owner approves",
    "drifted": "stop; the target changed outside this plan; review by hand",
    "temp-leftover": "compare the leftover temp file by hand, delete it, then run status",
    "backup-bad": "stop; the backup does not verify; leave the target and reconcile by hand",
    "unknown": "stop; reconcile by hand before any apply or restore",
}
STATUS_EXIT = {"planned": 0, "original": 0, "applied": 0, "drifted": 1}


class Stop(Exception):
    def __init__(self, code, reason=None):
        super().__init__(reason)
        self.code, self.reason = code, reason


def out(**kw):
    print(json.dumps(kw, sort_keys=True))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def args_of(argv, required, optional=()):
    vals, i = {}, 0
    while i < len(argv):
        name = argv[i][2:] if argv[i].startswith("--") else None
        if name not in required + optional or name in vals or i + 1 >= len(argv):
            raise Stop(2)
        vals[name], i = argv[i + 1], i + 2
    if any(r not in vals for r in required):
        raise Stop(2)
    return vals


def no_links(path):
    if ".." in path.split(os.sep):
        raise Stop(3, "a path has a parent segment")
    full, cur = os.path.abspath(path), os.sep
    for part in full.split(os.sep)[1:]:
        cur = os.path.join(cur, part)
        if os.path.islink(cur):
            raise Stop(3, "a path component is a symlink")
    return full


def read_plain(path):
    """Bytes of a regular file of 1 MiB or less without following a final link, else (None, why)."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except OSError:
        return None, "unreadable"
    with os.fdopen(fd, "rb") as fh:
        if not stat.S_ISREG(os.fstat(fh.fileno()).st_mode):
            return None, "not-regular"
        try:
            data = fh.read(MIB + 1)
        except OSError:
            return None, "unreadable"
    return (None, "oversize") if len(data) > MIB else (data, "")


def text_of(path):
    data, why = read_plain(path)
    if data is None:
        return None, why
    if b"\0" in data:
        return None, "binary"
    try:
        return data.decode("utf-8"), ""
    except UnicodeDecodeError:
        return None, "not-utf8"


def walk(root, cap_text):
    try:
        cap = int(cap_text) if cap_text is not None else 200
    except ValueError:
        raise Stop(2)
    if not 1 <= cap <= 5000:
        raise Stop(2)
    root = no_links(root)
    try:
        if not stat.S_ISDIR(os.lstat(root).st_mode):
            raise Stop(3, "root is not a plain directory")
    except OSError:
        raise Stop(3, "root is not readable")
    files, cov = [], {"links": 0, "special": 0, "unlisted_dirs": 0, "capped": False}

    def lost(_err):
        cov["unlisted_dirs"] += 1

    for here, dirs, names in os.walk(root, onerror=lost):
        keep = sorted(n for n in dirs if not os.path.islink(os.path.join(here, n)))
        cov["links"] += len(dirs) - len(keep)
        dirs[:] = keep
        for name in sorted(names):
            if len(files) >= cap:
                cov["capped"] = True
                return files, cov
            path = os.path.join(here, name)
            try:
                mode = os.lstat(path).st_mode
            except OSError:
                cov["special"] += 1
                continue
            if stat.S_ISLNK(mode):
                cov["links"] += 1
            elif stat.S_ISREG(mode):
                files.append(path)
            else:
                cov["special"] += 1
    return files, cov


def classify(path):
    base = os.path.basename(path).lower()
    if base in ("claude.md", "agents.md", "skill.md", "gemini.md") or base.endswith((".md", ".mdc")):
        return "instructions"
    if base.startswith(".env") or base.endswith((".json", ".jsonc", ".toml", ".yaml", ".yml",
                                                 ".ini", ".cfg", ".conf", ".env")):
        return "settings"
    return "other"


def cmd_audit(a):
    files, cov = walk(a["root"], a.get("max-files"))
    read = unseen = 0
    for i, path in enumerate(files, 1):
        text, why = text_of(path)
        row = {"id": "f%d" % i, "class": classify(path)}
        if text is None:
            row["not_observed"], unseen = why, unseen + 1
        else:
            lines = text.splitlines()
            row.update(lines=len(lines), keys=sum(bool(KEYLINE.match(x)) for x in lines),
                       secret_like=sum(bool(SECRET.search(x)) for x in lines))
            read += 1
        out(**row)
    out(coverage=dict(cov, files=len(files), read=read, not_observed=unseen))
    return 0


def cmd_inspect(a):
    files, cov = walk(a["root"], a.get("max-files"))
    seen, unread, shown, hidden = set(), 0, 0, 0
    for i, path in enumerate(files, 1):
        text, _ = text_of(path)
        if text is None:
            unread += 1
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for kind, rx in KINDS:
                if rx.search(line):
                    seen.add(kind)
                    if shown < 500:  # display cap; any hidden finding lowers the ceiling
                        out(evidence="f%d:L%d" % (i, n), kind=kind)
                        shown += 1
                    else:
                        hidden += 1
    limited = bool(unread or cov["links"] or cov["special"] or cov["unlisted_dirs"]
                   or cov["capped"] or hidden or not files)
    if (("network" in seen and ({"exec", "credential", "update"} & seen))
            or ("update" in seen and "exec" in seen)):
        verdict = "avoid"
    elif seen or limited:
        verdict = "withhold"
    else:
        verdict = "consider-narrowly"
    out(basis="static", kinds=sorted(seen), findings_shown=shown, verdict=verdict,
        ceiling="withhold" if limited else "consider-narrowly",
        limits=dict(cov, files=len(files), unread=unread, findings_hidden=hidden,
                    note="no execution, network or install; unseen content is not cleared"))
    return 0 if verdict == "consider-narrowly" else 1


def edit_bytes(value, allow_empty):
    data = os.fsencode(value)
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        raise Stop(3, EDIT_RULE)
    if ((not data and not allow_empty) or len(data) > 1024 or EDIT_SECRET.search(value)
            or any(c in data for c in (b"\n", b"\r", b"\0"))):
        raise Stop(3, EDIT_RULE)
    return data


def state_dir(path, create):
    path = no_links(path)
    if not os.path.lexists(path):
        if not create:
            raise Stop(1, "no such plan")
        try:
            os.mkdir(path, 0o700)
        except FileNotFoundError:
            raise Stop(3, "the state folder's parent is missing")
    st = os.lstat(path)
    if not stat.S_ISDIR(st.st_mode) or st.st_uid != os.getuid() or st.st_mode & 0o077:
        raise Stop(3, "state must be an owner-only (0700) directory you own")
    return path


def target_info(path):
    t = no_links(path)
    try:
        fd = os.open(t, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        raise Stop(1, "target is missing")
    except OSError:
        raise Stop(3, "target is not a readable plain file")
    with os.fdopen(fd, "rb") as fh:
        st = os.fstat(fh.fileno())
        if (not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_uid != os.getuid()
                or st.st_mode & (stat.S_ISUID | stat.S_ISGID) or st.st_size > MIB):
            raise Stop(3, "unsupported target: needs a single-link regular file you own, 1 MiB max")
        data = fh.read(MIB + 1)
    if len(data) > MIB or b"\0" in data:
        raise Stop(3, "unsupported target content")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        raise Stop(3, "unsupported target content")
    return t, st, data


def write_new(path, data, mode):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
    with os.fdopen(fd, "wb") as fh:
        os.fchmod(fh.fileno(), mode)
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())


def strict_json(raw):
    def unique(items):
        if len({k for k, _ in items}) != len(items):
            raise ValueError("duplicate key")
        return dict(items)
    return json.loads(raw, object_pairs_hook=unique)


REC = dict(v=int, target=str, dev=int, ino=int, mode=int, size=int, orig=str, find=str,
           find_len=int, replace=str, replace_len=int, offset=int, new=str)


def load_record(raw):
    try:
        rec = strict_json(raw)
        if (not isinstance(rec, dict) or set(rec) != set(REC)
                or any(type(rec[k]) is not tp for k, tp in REC.items()) or rec["v"] != 2
                or any(rec[k] < 0 for k, tp in REC.items() if tp is int)
                or any(not re.fullmatch(r"[0-9a-f]{64}", rec[k]) for k, tp in REC.items() if tp is str)):
            raise ValueError
    except (ValueError, TypeError, RecursionError):
        raise Stop(4, "plan record malformed or altered; reconcile by hand")
    return rec


def once(data, find):
    """Offset of the only occurrence of find, overlapping ones included, else -1."""
    off = data.find(find)
    return off if off >= 0 and data.find(find, off + 1) < 0 else -1


def backup_ok(rec, data, repl):
    """The backup hashes to the original and the planned edit of it rebuilds the result."""
    if data is None or sha(data) != rec["orig"]:
        return False
    off, end = rec["offset"], rec["offset"] + rec["find_len"]
    return sha(data[off:end]) == rec["find"] and sha(data[:off] + repl + data[end:]) == rec["new"]


def same_dir(a, b):
    try:
        x, y = os.stat(a), os.stat(b)
    except OSError:
        return False
    return (x.st_dev, x.st_ino) == (y.st_dev, y.st_ino)


def overlaps(sdir, tdir):
    """True when the state folder is, sits inside or contains the target folder, by identity."""
    for top, low in ((tdir, sdir), (sdir, tdir)):
        while True:
            if same_dir(low, top):
                return True
            if os.path.dirname(low) == low:
                break
            low = os.path.dirname(low)
    return False


def temp_beside(t, pid):
    return os.path.join(os.path.dirname(t), ".%s.%s.harness-tmp" % (os.path.basename(t), pid))


def swap(t, pid, data, mode, expect):
    tmp = temp_beside(t, pid)
    write_new(tmp, data, stat.S_IMODE(mode))
    if sha(target_info(t)[2]) != expect:
        os.unlink(tmp)
        raise Stop(1, "target changed during the operation; left untouched")
    os.replace(tmp, t)
    dfd = os.open(os.path.dirname(t), os.O_RDONLY)
    os.fsync(dfd)
    os.close(dfd)
    return sha(target_info(t)[2])


def derive(rec, bak, t, pid, repl):
    if os.path.lexists(temp_beside(t, pid)):
        return "temp-leftover"
    try:
        _, st, data = target_info(t)
    except Stop:
        return "unknown"
    cur = sha(data)
    if st.st_dev != rec["dev"] or st.st_mode != rec["mode"]:
        return "drifted"
    if not os.path.lexists(bak):
        if cur == rec["orig"] and (st.st_ino, st.st_size) == (rec["ino"], rec["size"]):
            return "planned"
        return "unknown" if cur == rec["new"] else "drifted"
    if not backup_ok(rec, read_plain(bak)[0], repl):
        return "backup-bad"
    if cur == rec["orig"]:
        return "original"
    return "applied" if cur == rec["new"] else "drifted"


def cmd_change(argv):
    if not argv or argv[0] not in ("plan", "apply", "restore", "status"):
        raise Stop(2)
    op, a = argv[0], args_of(argv[1:], ("state", "plan", "target", "find", "replace"))
    pid = a["plan"]
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", pid):
        raise Stop(2)
    find, repl = edit_bytes(a["find"], False), edit_bytes(a["replace"], True)
    if find == repl:
        raise Stop(2)
    sdir, t = no_links(a["state"]), no_links(a["target"])
    if overlaps(sdir, os.path.dirname(t)):
        raise Stop(3, "state directory overlaps the target folder")
    recp, bak = os.path.join(sdir, pid + ".json"), os.path.join(sdir, pid + ".bak")
    tkey = sha(os.fsencode(t))
    if op == "plan":
        t, st, data = target_info(t)
        off = once(data, find)
        if off < 0:
            raise Stop(1, "find text must occur exactly once")
        new = data[:off] + repl + data[off + len(find):]
        if len(new) > MIB:
            raise Stop(3, "edited file would exceed 1 MiB")
        state_dir(sdir, True)
        if os.path.lexists(recp) or os.path.lexists(bak):
            raise Stop(1, "plan id already used")
        rec = dict(v=2, target=tkey, dev=st.st_dev, ino=st.st_ino, mode=st.st_mode,
                   size=st.st_size, orig=sha(data), find=sha(find), find_len=len(find),
                   replace=sha(repl), replace_len=len(repl), offset=off, new=sha(new))
        try:
            write_new(recp, json.dumps(rec, sort_keys=True).encode(), 0o600)
        except FileExistsError:
            raise Stop(1, "plan id already used")
        out(result="planned", state="planned", sha256=rec["orig"], next=NEXT["planned"])
        return 0
    state_dir(sdir, False)
    raw, _ = read_plain(recp)
    if raw is None:
        raise Stop(1, "no such plan")
    rec = load_record(raw)
    if (rec["target"], rec["find"], rec["replace"], rec["find_len"], rec["replace_len"]) != (
            tkey, sha(find), sha(repl), len(find), len(repl)):
        raise Stop(1, "resupplied target or edit does not match the plan")
    state = derive(rec, bak, t, pid, repl)
    if op == "status":
        out(state=state, next=NEXT[state])
        return STATUS_EXIT.get(state, 4)
    if state in ("unknown", "backup-bad", "temp-leftover"):
        out(result="reconcile", state=state, next=NEXT[state])
        return 4
    if op == "apply":
        if state != "planned":
            raise Stop(1, "apply needs state planned; now " + state)
        t, st, data = target_info(t)
        ident = (st.st_dev, st.st_ino, st.st_mode, st.st_size, sha(data))
        if ident != (rec["dev"], rec["ino"], rec["mode"], rec["size"], rec["orig"]):
            raise Stop(1, "target drifted since planning")
        off = rec["offset"]
        if once(data, find) != off:
            raise Stop(1, "find text is not at the planned offset")
        write_new(bak, data, 0o600)
        new = data[:off] + repl + data[off + len(find):]
        if not backup_ok(rec, read_plain(bak)[0], repl) or sha(new) != rec["new"]:
            raise Stop(4, "backup or result does not verify; reconcile by hand")
        if swap(t, pid, new, st.st_mode, rec["orig"]) != rec["new"]:
            raise Stop(4, "result does not verify; reconcile by hand")
        out(result="applied", state="applied", sha256=rec["new"], next=NEXT["applied"])
        return 0
    if state != "applied":
        raise Stop(1, "restore needs state applied; now " + state + "; file untouched")
    t, st, data = target_info(t)
    if (st.st_dev, st.st_mode, sha(data)) != (rec["dev"], rec["mode"], rec["new"]):
        raise Stop(1, "target drifted; file untouched")
    backup = read_plain(bak)[0]
    if not backup_ok(rec, backup, repl):
        raise Stop(4, "backup does not verify; reconcile by hand")
    got = swap(t, pid, backup, st.st_mode, rec["new"])
    if got != rec["orig"]:
        raise Stop(4, "restore does not verify; reconcile by hand")
    out(result="restored", state="original", sha256=got, next=NEXT["original"])
    return 0


BIND = ("host", "model", "effort", "revision", "environment", "scorer", "input_sha256", "access")
ASSIGNED = ("reviewer", "reviewer_session")


def field(v):
    return isinstance(v, str) and 0 < len(v) <= 200 and v.strip() == v and v.isprintable()


def id_ok(v):
    return isinstance(v, str) and IDRE.fullmatch(v) is not None


def manifest_ok(m):
    return (isinstance(m, dict) and all(field(m.get(k)) for k in BIND)
            and all(id_ok(m.get(k)) for k in ASSIGNED)
            and isinstance(m.get("allowed_sources"), list)
            and all(field(s) for s in m["allowed_sources"])
            and type(m.get("rubric_lines")) is int and m["rubric_lines"] >= 1
            and isinstance(m.get("cases"), list) and m["cases"]
            and all(isinstance(c, dict) and id_ok(c.get("id")) and field(c.get("arm"))
                    for c in m["cases"])
            and len({c["id"] for c in m["cases"]}) == len(m["cases"]))


def credibility(m, case, r, rawdir):
    bad = ["binding " + k for k in BIND if r.get(k) != m[k]]
    if r.get("arm") != case["arm"]:
        bad.append("binding arm")
    if not id_ok(r.get("session")):
        bad.append("no valid producing session")
    if any(r.get(k) != m[k] for k in ASSIGNED):
        bad.append("reviewer or reviewer_session is not the assigned one")
    reads = r.get("reads")
    if not isinstance(reads, list) or any(not isinstance(x, dict) or x.get("source")
                                          not in m["allowed_sources"] for x in reads):
        bad.append("contamination: read attempt outside allowed sources")
    line = r.get("rubric_line")
    if r.get("grade") not in ("pass", "fail") or type(line) is not int or not 1 <= line <= m["rubric_lines"]:
        bad.append("grade without a fixed rubric line")
    name, data, why = r.get("raw"), None, "name invalid"
    if isinstance(name, str) and RAWNAME.fullmatch(name):
        data, why = read_plain(os.path.join(rawdir, name))
    if data is None:
        bad.append("raw output " + why)
    elif not data:
        bad.append("raw output empty")
    elif sha(data) != r.get("output_sha256"):
        bad.append("output hash does not match preserved raw output")
    return bad


def cmd_evidence(a):
    rawdir = no_links(a["raw"])
    if not os.path.isdir(rawdir):
        raise Stop(3, "raw output folder is not a plain directory")
    mraw, rraw = read_plain(no_links(a["manifest"]))[0], read_plain(no_links(a["receipts"]))[0]
    try:
        m = strict_json(mraw) if mraw is not None else None
    except (ValueError, RecursionError):
        m = None
    if not manifest_ok(m) or rraw is None:
        out(verdict="REJECT", complete=False, credible=False, valid="0/unknown",
            problems=["manifest malformed or receipts unreadable"])
        return 1
    index = {c["id"]: i for i, c in enumerate(m["cases"], 1)}
    found, problems, complete, credible, sessions = {}, [], True, True, set()
    for n, line in enumerate(rraw.split(b"\n"), 1):
        if not line.strip():
            continue
        try:
            r = strict_json(line)
            if not isinstance(r, dict):
                raise ValueError
        except (ValueError, RecursionError):
            problems.append("receipt#%d: malformed or truncated" % n)
            complete = False
            continue
        if isinstance(r.get("session"), str):
            sessions.add(r["session"])
        if not isinstance(r.get("case"), str) or r["case"] not in index:
            problems.append("receipt#%d: extra" % n)
            complete = False
            continue
        found.setdefault(r["case"], []).append(r)
    conflict = m["reviewer"] in sessions or m["reviewer_session"] in sessions
    if conflict:
        problems.append("reviewer or reviewer_session also produced output")
        credible = False
    valid = 0
    for cid, i in index.items():
        rs = found.get(cid, [])
        if len(rs) != 1 or rs[0].get("status") != "completed":
            why = "missing" if not rs else "duplicate" if len(rs) > 1 else "not completed"
            problems.append("case#%d: %s" % (i, why))
            complete = False
            continue
        bad = credibility(m, m["cases"][i - 1], rs[0], rawdir)
        if bad:
            credible = False
            problems += ["case#%d: %s" % (i, b) for b in bad]
        elif not conflict:
            valid += 1
    ok = complete and credible and valid == len(index)
    out(verdict="ACCEPT" if ok else "REJECT", complete=complete, credible=credible,
        valid="%d/%d" % (valid, len(index)), problems=problems[:200],
        note="bindings only; content was not graded; credible covers completed receipts")
    return 0 if ok else 1


def main(argv):
    try:
        cmd, rest = (argv[0], argv[1:]) if argv else (None, [])
        if cmd == "audit":
            return cmd_audit(args_of(rest, ("root",), ("max-files",)))
        if cmd == "inspect":
            return cmd_inspect(args_of(rest, ("root",), ("max-files",)))
        if cmd == "change":
            return cmd_change(rest)
        if cmd == "evidence":
            return cmd_evidence(args_of(rest, ("manifest", "receipts", "raw")))
        raise Stop(2)
    except Stop as stop:
        if stop.code == 2:
            print(USAGE, file=sys.stderr)
        else:
            out(result={1: "refused", 3: "unsupported", 4: "reconcile"}[stop.code], reason=stop.reason)
        return stop.code
    except OSError:  # never echo the exception text: it can carry paths
        out(result="reconcile", reason="operating system error; nothing further attempted; "
            "after a change command, run status")
        return 4
    except Exception:  # never echo unexpected text or a traceback
        out(result="reconcile", reason="unexpected input or internal error; nothing further attempted")
        return 4


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
