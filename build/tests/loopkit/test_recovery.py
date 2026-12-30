"""LoopKit recovery through the public CLI. Disposable fixtures; every action writes only inside a temporary workspace.

Run: python3 -B -m unittest discover -s build/tests/loopkit
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

CLI = Path(os.environ.get("LOOPKIT_TEST_CLI", str(Path(__file__).resolve().parents[3] / "skills/agent-ops/scripts/loopkit.py")))


def spec(ident, argv, inputs=(), timeout=10):
    return {"id": ident, "argv": argv, "cwd": ".", "timeout": timeout, "authority": "Disposable fixture " + ident,
            "inputs": list(inputs)}


class Recovery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.work = self.base / "work"
        (self.work / "tools").mkdir(parents=True)
        self.run_dir = self.base / "run"

    def tool(self, name, body):
        p = self.work / "tools" / name
        p.write_text("#!/bin/sh\n" + body + "\n")
        p.chmod(0o755)

    def lines(self, name):
        p = self.work / name
        return p.read_text().splitlines() if p.exists() else []

    def cli(self, *args, code=0):
        p = subprocess.run([sys.executable, "-B", str(CLI)] + [str(a) for a in args],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
        self.assertEqual(p.returncode, code, (args, p.stdout.decode(), p.stderr.decode()))
        return json.loads(p.stdout) if p.stdout.strip() else None

    def init(self, actions, checks, artifacts, seconds=120):
        contract = {"schema": 1, "host": "claude-code", "title": "Fixture", "outcome": "Ledger has one entry",
                    "authority": "Disposable local fixture", "allowed_paths": ["."], "forbidden_paths": [],
                    "external_actions": [], "artifacts": artifacts,
                    "limits": {"max_iterations": 3, "no_progress_limit": 2, "max_seconds": seconds, "max_output_bytes": 65536},
                    "stops": {"success": "s", "failure": "f", "blocked": "b", "exhausted": "e"},
                    "actions": actions, "checks": checks, "judgments": [],
                    "units": [{"id": "u1", "outcome": "Ledger entry verified", "actions": [a["id"] for a in actions],
                               "checks": [c["id"] for c in checks], "judgments": []}]}
        path = self.base / "contract.json"
        path.write_text(json.dumps(contract))
        return self.cli("init", path, "--run", self.run_dir, "--workspace", self.work)

    def snapshot(self):
        return json.loads((self.run_dir / "snapshot.json").read_text())["state"]

    def run_unit(self, generation, code=0):
        return self.cli("run-unit", self.run_dir, "--expected-generation", generation, "--execute", code=code)

    def test_first_tool_missing_rolls_back_then_retry_runs_action_once(self):
        self.tool("check.sh", 'test "$(cat ledger.txt)" = invite-sent')
        s = self.init([spec("send", ["tools/send.sh"])], [spec("ledger", ["tools/check.sh"])], ["ledger.txt"])
        err = self.run_unit(s["generation"], code=2)
        self.assertEqual(err["error"], "tool-missing")
        state = self.snapshot()
        self.assertIsNone(state["pending"])
        self.assertEqual((state["iterations"], state["status"], state["results"]), (0, "ready", []))
        self.assertEqual(self.lines("ledger.txt"), [])
        codes = [f["code"] for f in self.cli("doctor", self.run_dir, code=1)["findings"]]
        self.assertEqual(codes, ["missing-check"])  # an unstarted unit, with no uncertain-action finding
        self.tool("send.sh", "echo invite-sent >> ledger.txt")
        s = self.run_unit(state["generation"])
        self.assertEqual(s["iterations"], 1)
        s = self.cli("finish", self.run_dir, "--expected-generation", s["generation"])
        self.assertEqual(s["status"], "completed")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])

    def test_later_tool_missing_after_action_continues_without_replay(self):
        self.tool("send.sh", "echo invite-sent >> ledger.txt")
        self.tool("check.sh", 'test "$(cat ledger.txt)" = invite-sent && test "$(cat notified.txt)" = notified')
        s = self.init([spec("send", ["tools/send.sh"]), spec("notify", ["tools/notify.sh"])],
                      [spec("ledger", ["tools/check.sh"])], ["ledger.txt", "notified.txt"])
        err = self.run_unit(s["generation"], code=2)
        self.assertEqual(err["error"], "tool-missing")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])
        state = self.snapshot()
        self.assertEqual(state["iterations"], 1)
        self.assertEqual([r["name"] for r in state["results"]], ["send"])
        self.assertEqual(state["pending"]["interrupted"]["command"], "notify")
        self.assertIsNone(state["pending"]["attempt"])
        # Other operations still refuse until the batch is continued or reconciled.
        self.cli("finish", self.run_dir, "--expected-generation", state["generation"], code=2)
        self.assertIn("interrupted-batch", [f["code"] for f in self.cli("doctor", self.run_dir, code=1)["findings"]])
        self.tool("notify.sh", "echo notified >> notified.txt")
        s = self.run_unit(state["generation"])
        self.assertIsNone(s["pending"])
        self.assertEqual(s["iterations"], 1)
        s = self.cli("finish", self.run_dir, "--expected-generation", s["generation"])
        self.assertEqual(s["status"], "completed")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])
        self.assertEqual(self.lines("notified.txt"), ["notified"])
        self.assertEqual([r["name"] for r in self.snapshot()["results"]], ["send", "notify", "ledger"])

    def interrupt_after_send(self, seconds=120):
        """send writes the ledger once; notify is missing, so the batch stops before notify starts."""
        t = min(seconds, 10)
        self.tool("send.sh", "echo invite-sent >> ledger.txt")
        self.tool("check.sh", 'test "$(cat ledger.txt)" = invite-sent && test "$(cat notified.txt)" = notified')
        s = self.init([spec("send", ["tools/send.sh"], timeout=t), spec("notify", ["tools/notify.sh"], timeout=t)],
                      [spec("ledger", ["tools/check.sh"], timeout=t)], ["ledger.txt", "notified.txt"], seconds=seconds)
        self.assertEqual(self.run_unit(s["generation"], code=2)["error"], "tool-missing")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])
        return self.snapshot()

    def checkpoint_text(self):
        return Path(self.cli("checkpoint", self.run_dir)["path"]).read_text()

    def test_own_recorded_write_is_not_drift_but_a_later_edit_is(self):
        self.interrupt_after_send()
        codes = [f["code"] for f in self.cli("doctor", self.run_dir, code=1)["findings"]]
        self.assertIn("interrupted-batch", codes)
        self.assertNotIn("workspace-drift", codes)
        (self.work / "ledger.txt").write_text("edited by hand\n")
        codes = [f["code"] for f in self.cli("doctor", self.run_dir, code=1)["findings"]]
        self.assertIn("workspace-drift", codes)

    def test_unknown_reconciliation_advises_reconcile_not_rerun(self):
        state = self.interrupt_after_send()
        (self.work / "inspection.txt").write_text("cannot tell whether notify was attempted elsewhere\n")
        note = self.base / "note.json"
        note.write_text(json.dumps({"batch": state["pending"]["batch"], "resolution": "unknown", "process_stopped": True,
                                    "reason": "outcome not established", "evidence_path": "inspection.txt"}))
        s = self.cli("reconcile", self.run_dir, "--expected-generation", state["generation"], "--note", note)
        self.assertEqual(s["status"], "blocked")
        self.assertIsNotNone(s["pending"])
        findings = self.cli("doctor", self.run_dir, code=1)["findings"]
        codes = [f["code"] for f in findings]
        self.assertNotIn("interrupted-batch", codes)
        self.assertIn("uncertain-action", codes)
        advice = " ".join(f["recovery"] for f in findings if f["code"] == "uncertain-action")
        self.assertIn("reconcile it again", advice)
        text = self.checkpoint_text()
        self.assertNotIn("rerun the same command", text)
        self.assertIn("reconcil", text.split("Next: ", 1)[1])
        # The CLI agrees: rerunning and resuming are both refused until an observed reconciliation.
        self.assertEqual(self.run_unit(s["generation"], code=2)["error"], "resume-required")
        self.assertEqual(self.cli("resume", self.run_dir, "--expected-generation", s["generation"],
                                  "--reason", "try", code=2)["error"], "uncertain-action")
        note.write_text(json.dumps({"batch": state["pending"]["batch"], "resolution": "observed-not-applied",
                                    "process_stopped": True, "reason": "notify never ran",
                                    "evidence_path": "inspection.txt"}))
        s = self.cli("reconcile", self.run_dir, "--expected-generation", s["generation"], "--note", note)
        self.assertEqual((s["status"], s["pending"]), ("blocked", None))
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])

    def test_budget_expiry_in_interrupted_batch_stops_without_replay(self):
        self.interrupt_after_send(seconds=1)
        time.sleep(1.3)
        self.tool("notify.sh", "echo notified >> notified.txt")  # repaired only after the deadline
        state = self.snapshot()
        self.assertEqual(self.run_unit(state["generation"], code=2)["error"], "budget-exhausted")
        state = self.snapshot()
        self.assertEqual((state["status"], state["pending"]), ("exhausted", None))
        self.assertEqual([r["name"] for r in state["results"]], ["send"])
        self.assertIn("batch-exhausted", [e["event"] for e in state["events"]])
        codes = [f["code"] for f in self.cli("doctor", self.run_dir, code=1)["findings"]]
        self.assertIn("budget-stop", codes)
        self.assertNotIn("interrupted-batch", codes)
        text = self.checkpoint_text()
        self.assertIn("Status: exhausted", text)
        self.assertNotIn("rerun the same command", text)
        self.assertEqual(self.run_unit(state["generation"], code=2)["error"], "terminal")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])
        self.assertEqual(self.lines("notified.txt"), [])

    def test_check_input_created_by_action_is_not_resolved_up_front(self):
        self.tool("send.sh", "echo invite-sent >> ledger.txt; printf 'test -s ledger.txt\\n' > made-check.sh")
        s = self.init([spec("send", ["tools/send.sh"])],
                      [spec("ledger", ["/bin/sh", "made-check.sh"], inputs=["made-check.sh"])], ["ledger.txt"])
        s = self.run_unit(s["generation"])
        s = self.cli("finish", self.run_dir, "--expected-generation", s["generation"])
        self.assertEqual(s["status"], "completed")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])

    def test_interrupted_command_still_needs_reconciliation(self):
        # The action records its effect, then stops the LoopKit process mid-command: the intent stays uncertain.
        self.tool("send.sh", "echo invite-sent >> ledger.txt; kill -9 $PPID")
        self.tool("check.sh", "test -s ledger.txt")
        s = self.init([spec("send", ["tools/send.sh"])], [spec("ledger", ["tools/check.sh"])], ["ledger.txt"])
        p = subprocess.run([sys.executable, "-B", str(CLI), "run-unit", str(self.run_dir), "--expected-generation",
                            str(s["generation"]), "--execute"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
        self.assertNotEqual(p.returncode, 0)
        state = self.snapshot()
        self.assertIsNotNone(state["pending"]["attempt"])
        self.assertNotIn("interrupted", state["pending"])
        err = self.run_unit(state["generation"], code=2)
        self.assertEqual(err["error"], "uncertain-action")
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])
        (self.work / "inspection.txt").write_text("ledger has one invite-sent line\n")
        note = self.base / "note.json"
        note.write_text(json.dumps({"batch": state["pending"]["batch"], "resolution": "observed-complete",
                                    "process_stopped": True, "reason": "inspected ledger",
                                    "evidence_path": "inspection.txt"}))
        s = self.cli("reconcile", self.run_dir, "--expected-generation", state["generation"], "--note", note)
        self.assertEqual((s["status"], s["pending"]), ("blocked", None))
        self.assertEqual(self.lines("ledger.txt"), ["invite-sent"])


if __name__ == "__main__":
    unittest.main()
