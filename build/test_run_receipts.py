"""Exercise the public run stop path with a real plan and verifier receipt."""
import json
from pathlib import Path
import sys
from datetime import datetime, timedelta, timezone
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/harness-engineering"
sys.path.insert(0, str(SKILL / "scripts"))
from hecore import runstate
from hecore.common import HectlError


class ReceiptTests(unittest.TestCase):
    def test_stop_requires_current_evidence_and_an_unchanged_plan(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            plan = root / "plan.json"
            fixture = json.loads((SKILL / "assets/templates/operations-plan.json").read_text())
            fixture.update(run_id="sample", allowed_roots=[str(root)])
            fixture["operations"][0]["target"] = str(root / "sample.txt")
            plan.write_text(json.dumps(fixture))
            state, receipt = root / "state.json", root / "receipt.json"
            run = runstate.init(state, "sample", "Verify sample", plan, 1, 0, 0, ["Verify sample"])
            stamp = run["created_at"]
            check = {"check": "Verify sample", "status": "pass", "evidence": "Observed sample output"}
            valid = dict(schema_version=1, run_id="sample", candidate="sample-revision", verified_at=stamp,
                         functional_result="pass", qualitative_result="not-required", unresolved_required=0,
                         checks=[check])
            for change in ({"verified_at": "unparsed"}, {"verified_at": "2999-01-01T00:00:00Z"},
                           {"verified_at": stamp[:-6] + "+01:00"}, {"candidate": " "},
                           {"checks": [dict(check, check=["Verify sample"])]},
                           {"checks": [dict(check, evidence="[fill: output]")]}):
                with self.subTest(change=change):
                    receipt.write_text(json.dumps(dict(valid, **change)))
                    with self.assertRaises(HectlError):
                        runstate.stop(state, "completed", "verified", receipt)
                    self.assertEqual(runstate.status(state)["state"], "running")

            # A failure stop may carry failing checks, but never malformed names or evidence.
            before = state.read_bytes()
            for change in ({"checks": [dict(check, status="fail", check={"name": "Verify sample"})]},
                           {"checks": [dict(check, status="unknown", evidence=" ")]},
                           {"checks": [dict(check, status="fail", check="[fill: command or inspection]")]}):
                with self.subTest(blocked=change):
                    receipt.write_text(json.dumps(dict(valid, functional_result="fail", unresolved_required=1, **change)))
                    with self.assertRaises(HectlError):
                        runstate.stop(state, "blocked", "sample failed", receipt)
                    self.assertEqual(state.read_bytes(), before)

            # Offsets compare as instants. Each string below sorts the opposite way from its instant.
            recorded = json.loads(state.read_text())
            step_time = datetime.fromisoformat(stamp)
            east, west = timezone(timedelta(hours=5)), timezone(timedelta(hours=-5))
            for verified_at, expected in (
                    ((step_time - timedelta(seconds=1)).astimezone(east).isoformat(), "older than the last recorded step"),
                    ((datetime.now(timezone.utc) + timedelta(hours=1)).astimezone(west).isoformat(), "in the future"),
                    (step_time.astimezone(west).isoformat(), None),
                    (stamp.replace("+00:00", "Z"), None)):
                with self.subTest(verified_at=verified_at):
                    problems = runstate.check_receipt(dict(valid, verified_at=verified_at), recorded)
                    if expected:
                        self.assertTrue(any(expected in p for p in problems), problems)
                    else:
                        self.assertEqual(problems, [])

            receipt.write_text(json.dumps(dict(valid, verified_at=step_time.astimezone(west).isoformat())))
            original = plan.read_bytes()
            plan.write_bytes(original + b"\n")
            with self.assertRaisesRegex(HectlError, "plan changed"):
                runstate.stop(state, "completed", "verified", receipt)
            plan.write_bytes(original)
            self.assertTrue(runstate.stop(state, "completed", "verified", receipt)["closeout"]["complete"])

    def test_status_recovers_a_malformed_check_saved_by_an_older_version(self):
        stamp = datetime.now(timezone.utc).isoformat()
        saved = [dict(check=["sample"], status="pass", evidence="e"), dict(check="sample", status="pass", evidence={"x": 1})]
        for created_at, checks, outcome in ((stamp, saved[:1], "blocked"), (stamp, saved[1:], "completed"),
                                            (stamp[:-6], [dict(check="sample", status="pass", evidence="e")], "blocked")):
            with self.subTest(created_at=created_at, checks=checks), tempfile.TemporaryDirectory() as temp:
                state = Path(temp) / "state.json"
                state.write_text(json.dumps(dict(
                    schema_version=1, state=outcome, objective="Inspect sample", unresolved=1, run_id="sample",
                    plan=str(Path(temp) / "missing-plan.json"), plan_sha256="0" * 64, steps=[], created_at=created_at,
                    launches=0, caps=dict(max_steps=1, max_task_launches=0, max_low_yield_waves=1),
                    verifier_receipt=str(Path(temp) / "receipt.json"),
                    verifier_summary=dict(candidate="sample-revision", verified_at=stamp, functional_result="fail",
                                          qualitative_result="not-required", unresolved_required=1, checks=checks))))
                result = runstate.status(state)["closeout"]
                self.assertFalse(result["complete"])
                self.assertIn("receipt is invalid", result["opening"])
