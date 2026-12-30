"""LoopKit entry scripts run from a fresh copy under python3 -I, as an installed plugin would, with no -B flag."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(os.environ.get("LOOPKIT_TEST_CLI", str(Path(__file__).resolve().parents[3] / "skills/agent-ops/scripts/loopkit.py"))).parent


class Entry(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.scripts = self.base / "scripts"
        shutil.copytree(SCRIPTS, self.scripts, ignore=shutil.ignore_patterns("__pycache__"))

    def run_script(self, name, *args, stdin=b""):
        return subprocess.run([sys.executable, "-I", str(self.scripts / name)] + [str(a) for a in args], input=stdin,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(self.base), timeout=60)

    def test_cli_reports_malformed_limits_as_json_error(self):
        contract = self.base / "contract.json"
        contract.write_text(json.dumps({"schema": 1, "title": "t", "outcome": "o", "authority": "a", "host": "codex",
                                        "allowed_paths": ["."], "forbidden_paths": [], "external_actions": [],
                                        "artifacts": ["r.txt"], "limits": [1]}))
        p = self.run_script("loopkit.py", "validate", contract)
        self.assertEqual(p.returncode, 2, p.stderr.decode())
        self.assertEqual(json.loads(p.stdout)["error"], "invalid-state-or-input")
        self.assertNotIn(b"Traceback", p.stderr)

    def test_hook_without_selected_run_is_silent_and_writes_no_bytecode(self):
        p = self.run_script("loopkit_hook.py", "session-start", "--host", "claude-code", "--state-root", self.base / "state",
                            stdin=json.dumps({"cwd": str(self.base), "source": "startup"}).encode())
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, b"", b""))
        self.assertEqual(list(self.scripts.rglob("__pycache__")), [])


if __name__ == "__main__":
    unittest.main()
