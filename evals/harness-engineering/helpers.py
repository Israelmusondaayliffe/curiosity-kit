"""Shared fixtures for the Harness Engineering evals. Every test drives the real CLI."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SKILL = REPO / "skills" / "harness-engineering"
HECTL = SKILL / "scripts" / "hectl.py"


def hectl(*args, env=None, cwd=None, unset=()):
    """Run hectl with the interpreter running the tests. Returns (code, parsed stdout or text, stderr)."""
    merged = {k: v for k, v in os.environ.items() if k not in unset}
    merged.update(env or {})
    run = subprocess.run([sys.executable, str(HECTL), *map(str, args)], capture_output=True, text=True,
                         env=merged, cwd=cwd)
    try:
        out = json.loads(run.stdout)
    except json.JSONDecodeError:
        out = run.stdout
    return run.returncode, out, run.stderr


def sha(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path: Path, text: str = "", mtime_days_ago: float = 0) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if mtime_days_ago:
        stamp = time.time() - mtime_days_ago * 86400
        os.utime(path, (stamp, stamp))
    return path


def age_tree(path: Path, days: float) -> None:
    stamp = time.time() - days * 86400
    for item in [path, *Path(path).rglob("*")]:
        os.utime(item, (stamp, stamp), follow_symlinks=False)


class TempCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()

    def tearDown(self):
        self._tmp.cleanup()


def claude_home(root: Path) -> Path:
    home = root / "claude-home"
    write(home / "settings.json", json.dumps({
        "model": "x", "apiKeyHelper": "never-read", "enabledPlugins": {"alpha@mkt": True, "beta@mkt": False},
        "hooks": {"PreToolUse": [{"matcher": "Write", "hooks": [{"type": "command", "command": "/x/guard.sh --token SECRET"}]}]}}))
    write(home / "CLAUDE.md", "# Global\n\nSee @missing/import.md and `/definitely/missing/path.md`.\n\n[TODO: finish]\n")
    write(home / "skills" / "writer" / "SKILL.md", "---\nname: writer\ndescription: w\n---\n")
    write(home / "plugins" / "installed_plugins.json", json.dumps({"version": 2, "plugins": {
        "alpha@mkt": [{"version": "2.0.0", "scope": "user", "installPath": str(home / "plugins/cache/mkt/alpha/2.0.0")}],
        "beta@mkt": [{"version": "1.0.0", "scope": "user", "installPath": str(home / "plugins/cache/mkt/beta/1.0.0")}]}}))
    for version in ("1.0.0", "2.0.0"):
        write(home / "plugins" / "cache" / "mkt" / "alpha" / version / ".claude-plugin" / "plugin.json", json.dumps({"name": "alpha", "version": version}))
    write(home / "plugins" / "cache" / "mkt" / "beta" / "1.0.0" / ".claude-plugin" / "plugin.json", "{}")
    write(home / "plugins" / "cache" / "ghost" / "zeta" / "0.1.0" / "x.txt", "orphan")
    (home / "projects").mkdir(exist_ok=True)
    return home


def codex_home(root: Path) -> Path:
    home = root / ".codex"
    write(home / "config.toml", 'model = "m"\napi_key = "never"\n[profiles.fast]\neffort = "low"\n')
    write(home / "AGENTS.md", "# Global agents\n")
    write(home / "skills" / ".system" / "skill-creator" / "SKILL.md", "---\nname: skill-creator\ndescription: s\n---\n")
    for version in ("1.0.0", "1.1.0"):
        write(home / "plugins" / "cache" / "personal" / "tool" / version / "SKILL.md", "x")
    return home
