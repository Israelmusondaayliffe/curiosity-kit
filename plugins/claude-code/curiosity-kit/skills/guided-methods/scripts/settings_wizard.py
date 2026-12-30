#!/usr/bin/env python3
"""Guided setup of named settings for a private local file and GitHub Actions.

Trust model: one human at a real terminal, a trusted private working
directory, a trusted gh CLI and a reviewed plan that holds no values.
Every parent directory of the plan and the target must be a physical path
with no symlink anywhere above it.

Concurrency: a single writer is assumed. A target that changes between load
and commit is refused. A process racing the final rename is not defended
against, and no lock is taken.

Plan rows: NAME required|optional secret|plain local|ci|local+ci URL_OR_DASH
URL is "-" or https with a host and no credentials, query or fragment.
Blank lines and lines whose first field starts with # are ignored.

Settings file dialect. Anything else is refused:
  a blank line, or a line whose first character is #
  NAME='literal'  no apostrophe, no control character, no trailing backslash
  NAME=simple     letters, digits and _ . / : @ % + , = - only, may be empty
NAME is uppercase ASCII, starts with a letter, has at most 64 characters and
is neither reserved nor exported in the environment. A value holds at most
4096 bytes of UTF-8. An empty saved value stays on disk but is never offered
for reuse. The whole file holds at most 1 MiB, and a write whose result would
break any of these rules is refused before the target is touched.
Unsupported: export, inline comments, double quotes, $'...', escapes, line
continuation, multiline values, CRLF line endings and non UTF-8 bytes.
Paths must be printable and may not contain a .. component.
New files get mode 0600. An existing file must be a regular file owned by the
user, with one link and mode 0600 exactly. It keeps that mode, and every line
the wizard does not change is kept byte for byte.
"""
import os
import re
import stat
import tempfile
import unicodedata
from urllib.parse import urlsplit

NAME_RE = re.compile(r"[A-Z][A-Z0-9_]{0,63}\Z")
LINE_RE = re.compile(r"([A-Z][A-Z0-9_]{0,63})=(?:'([^']*)'|([A-Za-z0-9_./:@%+,=-]*))\Z")
RESERVED = {
    "PATH", "HOME", "IFS", "ENV", "ENV_FILE", "CDPATH", "SHELL", "SHELLOPTS", "PROMPT_COMMAND",
    "PS0", "PS1", "PS2", "PS3", "PS4", "USER", "LOGNAME", "PWD", "OLDPWD", "TERM", "TMPDIR",
    "LANG", "TZ", "UID", "EUID", "PPID", "HOSTNAME", "OPTIND", "OPTARG", "OPTERR", "MAIL",
    "MAILPATH", "MAILCHECK", "FPATH", "INPUTRC", "GLOBIGNORE", "EDITOR", "VISUAL",
    "PAGER", "BROWSER", "CI", "RANDOM", "SRANDOM", "SECONDS", "LINENO", "REPLY", "TMOUT",
    "COLUMNS", "LINES", "TERMINFO", "TERMCAP", "POSIXLY_CORRECT", "FCEDIT", "FIGNORE",
    "DEBUG", "NO_COLOR",
}
RESERVED_PREFIXES = (
    "BASH", "ZSH", "ZDOTDIR", "LD_", "DYLD_", "PYTHON", "PERL", "RUBY", "NODE_",
    "GIT_", "GH_", "GITHUB_", "ACTIONS_", "RUNNER_", "SSH_", "LC_", "SUDO_",
    "XDG_", "WIZARD_", "SETTINGS_WIZARD", "WRITTEN_", "HIST", "COMP_", "READLINE_",
    "EPOCH", "MALLOC_", "GLIBC_", "OTEL_", "TRACE", "XTRACE",
)
SCOPES = ("local", "ci", "local+ci")
MAX_VALUE = 4096
MAX_FILE = 1 << 20


class Refused(Exception):
    """Input the wizard will not use. Messages carry line numbers, never names or values."""


def _name_ok(name):
    return bool(NAME_RE.match(name)) and name not in RESERVED and not name.startswith(RESERVED_PREFIXES)


def _clean(text):
    return not any(unicodedata.category(c).startswith("C") or c in "\u2028\u2029" for c in text)


def valid_value(value):
    """True for a non-empty literal of at most MAX_VALUE UTF-8 bytes that can be written as NAME='value'."""
    return (isinstance(value, str) and bool(value) and _clean(value) and "'" not in value
            and not value.endswith("\\") and len(value.encode("utf-8")) <= MAX_VALUE)


def _physical(path):
    text = os.fspath(path)
    if (not isinstance(text, str) or not text or not text.isprintable()
            or ".." in text.split("/") or os.path.basename(text) in ("", ".")):
        raise Refused("path is empty, unprintable or uses ..")
    full = os.path.abspath(text)
    parent = os.path.dirname(full)
    if os.path.realpath(parent) != parent or not os.path.isdir(parent):
        raise Refused("a parent directory is a symlink or missing")
    return full


def _read_regular(full, limit):
    st = os.lstat(full)
    if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_uid != os.geteuid():
        raise Refused("file is not a single-link regular file owned by you")
    with os.fdopen(os.open(full, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_NOCTTY), "rb") as fh:
        fst = os.fstat(fh.fileno())
        if (fst.st_dev, fst.st_ino) != (st.st_dev, st.st_ino):
            raise Refused("file changed while opening")
        data = fh.read(limit + 1)
    if len(data) > limit:
        raise Refused("file is too large")
    return fst, data


def _text(data, what):
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise Refused(f"{what} is not UTF-8") from None


def _public_https(url):
    try:
        parts = urlsplit(url)
    except ValueError:
        return False
    return (url.isascii() and parts.scheme == "https" and bool(parts.hostname)
            and parts.username is None and parts.password is None
            and "?" not in url and "#" not in url)


def read_plan(path):
    """Parse the reviewed plan into (name, required, secret, scope, url) rows."""
    _, data = _read_regular(_physical(path), 1 << 16)
    rows, seen = [], set()
    for number, line in enumerate(_text(data, "plan").split("\n"), 1):
        if not _clean(line.replace("\t", " ")):
            raise Refused(f"plan line {number} has a control character")
        fields = line.split()
        if not fields or fields[0].startswith("#"):
            continue
        if len(fields) != 5:
            raise Refused(f"plan line {number} needs exactly five fields")
        name, need, kind, scope, url = fields
        if not _name_ok(name) or name in os.environ or name in seen:
            raise Refused(f"plan line {number} has an unusable or repeated name")
        if need not in ("required", "optional") or kind not in ("secret", "plain") or scope not in SCOPES:
            raise Refused(f"plan line {number} has an unknown field value")
        if url != "-" and not _public_https(url):
            raise Refused(f"plan line {number} has an unsupported address")
        seen.add(name)
        rows.append((name, need == "required", kind == "secret", scope, url))
    if not rows:
        raise Refused("plan has no rows")
    return rows


def _parse(text):
    """Return ({name: non-empty value}, {name: line index}) for text in the settings dialect."""
    values, where = {}, {}
    for index, line in enumerate(text.split("\n")):
        if not _clean(line):
            raise Refused(f"settings line {index + 1} has a control character")
        if not line.strip() or line.startswith("#"):
            continue
        match = LINE_RE.match(line)
        if not match:
            raise Refused(f"settings line {index + 1} is not in the supported dialect")
        name = match.group(1)
        value = match.group(2) if match.group(2) is not None else match.group(3)
        if value and not valid_value(value):
            raise Refused(f"settings line {index + 1} has an unsupported value")
        if not _name_ok(name) or name in os.environ or name in where:
            raise Refused(f"settings line {index + 1} has a reserved, exported or repeated name")
        where[name] = index
        if value:
            values[name] = value
    return values, where


def load_local(path):
    """Return (snapshot, {name: non-empty value}) for a private settings file or an absent one."""
    full = _physical(path)
    try:
        st, data = _read_regular(full, MAX_FILE)
    except FileNotFoundError:
        return (full, None, b"", {}, 0o600), {}
    if stat.S_IMODE(st.st_mode) != 0o600:
        raise Refused("settings file mode is not exactly 0600")
    values, where = _parse(_text(data, "settings file"))
    ident = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_mode)
    return (full, ident, data, where, 0o600), values


def _unchanged(full, ident, data):
    if ident is None:
        if os.path.lexists(full):
            raise Refused("target appeared after it was read")
        return
    st, now = _read_regular(full, MAX_FILE)
    if (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_mode) != ident or now != data:
        raise Refused("target changed after it was read")


def commit(path, snapshot, changes):
    """Write changes to a scratch file beside the target, then replace an unchanged target."""
    full, ident, data, where, _mode = snapshot
    if full != _physical(path):
        raise Refused("snapshot belongs to another target")
    lines, extra = data.split(b"\n"), []
    for name, value in changes.items():
        if not _name_ok(name) or name in os.environ or not valid_value(value):
            raise Refused("a change is not a supported setting")
        row = f"{name}='{value}'".encode("utf-8")
        if name in where:
            lines[where[name]] = row
        else:
            extra.append(row)
    out = b"\n".join(lines)
    if extra:
        if out and not out.endswith(b"\n"):
            out += b"\n"
        out += b"\n".join(extra) + b"\n"
    expected = dict(_parse(_text(data, "settings file"))[0])
    expected.update(changes)
    if len(out) > MAX_FILE or _parse(_text(out, "result"))[0] != expected:
        raise Refused("the result could not be read back")
    fd, tmp = tempfile.mkstemp(prefix=".settings-", suffix=".tmp", dir=os.path.dirname(full))
    try:
        with os.fdopen(fd, "wb") as fh:
            os.fchmod(fh.fileno(), 0o600)
            fh.write(out)
            fh.flush()
            os.fsync(fh.fileno())
        st, back = _read_regular(tmp, MAX_FILE)
        if back != out or stat.S_IMODE(st.st_mode) != 0o600:
            raise Refused("scratch file did not read back")
        # shortcut: check then rename is not atomic, add a lock only if several writers become real
        _unchanged(full, ident, data)
        os.replace(tmp, full)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    dirfd = os.open(os.path.dirname(full), os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(dirfd)
    finally:
        os.close(dirfd)

# Part B: terminal dialogue and entry point.
#   python3 -IB settings_wizard.py PLAN TARGET [--github OWNER/REPO]
# Trust: the plan, working directory, PATH and the gh login belong to one private operator.
# Limits: one writer at a time, and one hidden answer per line of at most 4096 bytes with
# no line editing. Backspace, escape sequences and other control keys make an answer
# unreadable and end the dialogue. Ctrl-D, end of input, Ctrl-C and TERM end it too.
# A value with leading or trailing spaces stays out of GitHub, which would trim it.
# A GitHub success means the submission was accepted, not that its contents were checked.
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import termios

USAGE = "usage: python3 -IB settings_wizard.py PLAN TARGET [--github OWNER/REPO]"
REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}")
NOT_DONE = {"not reached", "pending", "invalid", "declined", "failed", "unconfirmed", "unavailable"}


def _interrupt(signum, frame):
    raise KeyboardInterrupt


class Tty:
    """The controlling terminal. Every answer is read here with echo and line editing off."""

    def __init__(self):
        self.fd = os.open("/dev/tty", os.O_RDWR | os.O_NOCTTY)
        if not os.isatty(self.fd):
            os.close(self.fd)
            raise Refused("not a terminal")
        self.saved = termios.tcgetattr(self.fd)

    def say(self, text):
        os.write(self.fd, (text + "\n").encode("utf-8"))

    def restore(self):
        try:
            termios.tcsetattr(self.fd, termios.TCSANOW, self.saved)
        except (termios.error, OSError):
            pass

    def ask(self, prompt):
        quiet = termios.tcgetattr(self.fd)
        quiet[0] = (quiet[0] | termios.ICRNL) & ~(termios.INLCR | termios.IGNCR)
        quiet[3] &= ~(termios.ECHO | termios.ECHONL | termios.ICANON | termios.IEXTEN)
        quiet[6][termios.VMIN], quiet[6][termios.VTIME] = 1, 0
        line, bad = bytearray(), False
        try:
            termios.tcsetattr(self.fd, termios.TCSAFLUSH, quiet)
            if termios.tcgetattr(self.fd)[3] & (termios.ECHO | termios.ICANON):
                raise Refused("the terminal kept echo or line mode on")
            os.write(self.fd, prompt.encode("utf-8"))
            while True:
                byte = os.read(self.fd, 1)
                if byte in (b"", b"\x04"):
                    raise EOFError  # end of input, on an empty or a partial line
                if byte == b"\n":
                    break
                if byte < b" " or byte == b"\x7f" or len(line) >= MAX_VALUE:
                    bad = True
                else:
                    line += byte
        finally:
            termios.tcsetattr(self.fd, termios.TCSANOW, self.saved)
            os.write(self.fd, b"\n")
        if bad:
            raise Refused("answer has a control byte or is too long")
        try:
            return line.decode("utf-8")
        except UnicodeDecodeError:
            raise Refused("answer is not UTF-8") from None

    def confirm(self, question):
        return self.ask(question + " [y/N] ").lower() in ("y", "yes")


def gh_env():
    drop = ("GH_DEBUG", "DEBUG", "GH_REPO", "GH_PAGER")
    env = {k: v for k, v in os.environ.items() if k not in drop}
    env.update(GH_HOST="github.com", GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1", NO_COLOR="1")
    return env


def stages(tty, rows, current, gh, status, changes, reused, queue):
    for i, (name, required, secret, scope, url) in enumerate(rows, 1):
        places = [p for p in scope.split("+") if p == "local" or gh]
        kind = f"{'required' if required else 'optional'}, {'secret' if secret else 'plain'}, {scope}"
        tty.say(f"Step {i} of {len(rows)}: {name} ({kind})")
        if not places:
            tty.say("  No usable GitHub destination. Do this step by hand.")
            continue
        if url != "-":
            tty.say(f"  Open this page yourself: {url}")
        if ("local" in places and valid_value(current.get(name, ""))
                and tty.confirm("  Reuse the value already saved in the target?")):
            value = current[name]
            reused.append(name)
        else:
            value = tty.ask("  Type the value (hidden), or press Enter to skip: ")
            if not value:
                for p in places:
                    status[(name, p)] = "skipped"
                continue
            if not valid_value(value):
                tty.say("  Unsupported characters or quoting. Step not done.")
                for p in places:
                    status[(name, p)] = "invalid"
                continue
            if "local" in places:
                changes[name] = value
        if "local" in places:
            status[(name, "local")] = "pending"
        if "ci" not in places:
            continue
        if value != value.strip():
            tty.say("  GitHub would trim the surrounding spaces, so this value is not sent there.")
            status[(name, "ci")] = "declined"
        else:
            queue.append((name, secret, value))
            status[(name, "ci")] = "pending"


def effects(tty, target, snapshot, repo, gh, status, changes, reused, queue, required):
    outcome = None
    if changes:
        if tty.confirm(f"Write {len(changes)} setting(s) ({', '.join(changes)}) to {target}?"):
            for n in changes:
                status[(n, "local")] = "unconfirmed"
            try:
                commit(target, snapshot, changes)
                outcome = "saved"
            except Refused:
                outcome = "failed"
            except OSError:
                outcome = "unconfirmed"
        else:
            outcome = "declined"
        for n in changes:
            status[(n, "local")] = outcome
    if reused:
        # A saved commit compared the target with the snapshot just before replacing it.
        kept = outcome == "saved"
        if not kept:
            try:
                _unchanged(*snapshot[:3])
                kept = True
            except (Refused, OSError):
                pass
        for n in reused:
            status[(n, "local")] = "kept" if kept else "failed"
    if not queue:
        return
    if any((p == "local" and s in ("failed", "unconfirmed")) or (n in required and s in ("invalid", "skipped"))
           for (n, p), s in status.items()):
        tty.say("GitHub steps not attempted: a local write failed or a required value is missing or invalid.")
        for name, _secret, _value in queue:
            status[(name, "ci")] = "not reached"
        return
    dest = f"github.com/{repo}"
    for name, secret, value in queue:
        if status.get((name, "local"), "kept") not in ("saved", "kept"):
            tty.say(f"  {name} is not sent because its local step did not complete.")
            status[(name, "ci")] = "not reached"
            continue
        kind = "secret" if secret else "variable"
        if not tty.confirm(f"Send {name} as an Actions {kind} to {dest}?"):
            status[(name, "ci")] = "declined"
            continue
        status[(name, "ci")] = "unconfirmed"
        try:
            code = subprocess.run(
                [gh, kind, "set", name, "--repo", dest], input=value.encode("utf-8"),
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=gh_env(), check=False,
            ).returncode
        except OSError:
            status[(name, "ci")] = "failed"
            continue
        status[(name, "ci")] = "accepted" if code == 0 else "unconfirmed"


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    repo = ""
    if len(args) == 2:
        repo = None
    elif len(args) == 4 and args[2] == "--github" and REPO.fullmatch(args[3]):
        repo = args[3] if args[3].split("/")[1] not in (".", "..") else ""
    if repo == "":
        print(USAGE, file=sys.stderr)
        return 2
    target = pathlib.Path(args[1])
    try:
        rows = read_plan(pathlib.Path(args[0]))
        snapshot, current = load_local(target)
        tty = Tty()
    except (Refused, OSError, termios.error):
        print("settings_wizard: the plan, target or terminal is unusable. Nothing was asked or written.",
              file=sys.stderr)
        return 2
    gh = shutil.which("gh") if repo else None
    signal.signal(signal.SIGTERM, _interrupt)
    status, changes, reused, queue = {}, {}, [], []
    for name, _required, _secret, scope, _url in rows:
        for p in scope.split("+"):
            status[(name, p)] = "not reached" if p == "local" or gh else "unavailable"
    required = {row[0] for row in rows if row[1]}
    rc = 0
    try:
        if not gh and any("ci" in row[3] for row in rows):
            tty.say("GitHub steps are unavailable without --github OWNER/REPO and an installed gh.")
        stages(tty, rows, current, gh, status, changes, reused, queue)
        effects(tty, target, snapshot, repo, gh, status, changes, reused, queue, required)
    except KeyboardInterrupt:
        rc = 130
        tty.restore()
        tty.say("Interrupted.")
    except EOFError:
        rc = 1
        tty.say("Input ended before a complete answer.")
    except Refused:
        rc = 1
        tty.say("An answer was unreadable or could not be hidden.")
    except (OSError, termios.error):
        rc = 1
        tty.restore()
        tty.say("The terminal stopped working.")
    counts = {}
    tty.say("Summary:")
    for (name, where), outcome in status.items():
        tty.say(f"  {name} {where}: {outcome}")
        counts[outcome] = counts.get(outcome, 0) + 1
        if outcome in NOT_DONE or (outcome == "skipped" and name in required):
            rc = rc or 1
    tty.say(f"Totals for {len(status)} step(s): "
            + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".")
    tty.say("accepted means GitHub took the submission, not that its contents were checked.")
    tty.say("Check any unconfirmed destination by hand before running again.")
    return rc


if __name__ == "__main__":
    sys.exit(main())
