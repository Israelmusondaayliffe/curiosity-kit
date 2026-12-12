"""D15-D19: Unslop detection, voice, audit, freeze, verify; bounded run state."""
from __future__ import annotations

import json
import shutil
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from helpers import SKILL, TempCase, hectl, write

EAST, WEST = timezone(timedelta(hours=5)), timezone(timedelta(hours=-5))


def now() -> str:
    """A receipt verified now: after every recorded step and not in the future."""
    return datetime.now(timezone.utc).isoformat()

DASH = "—"
PROSE = f"""---
name: demo
description: Delve into things {DASH} carefully.
---

# Guide

Great question! In order to leverage the robust tool {DASH} we utilize it.
It's not just a script, it's a journey.
Experts say this is a pivotal, seamless change.

Run `python3 tool.py --delve` and see [the robust docs](https://example.com/leverage).

```bash
echo "utilize {DASH} leverage"
```

| robust | table |
"""


class UnslopScanTests(TempCase):
    def test_d15_detects_prose_only(self):
        path = write(self.tmp / "doc.md", PROSE)
        before = path.read_bytes()
        code, out, _ = hectl("unslop", "scan", path)
        self.assertEqual(code, 0)
        ids = {f["id"] for f in out["findings"]}
        self.assertTrue({"U01", "U03", "U04", "U05", "U06", "U07", "U09"} <= ids)
        lines = {f["line"] for f in out["findings"]}
        self.assertFalse(lines & {3, 11, 14, 17}, "frontmatter, inline code, fence and table are protected")
        self.assertEqual(path.read_bytes(), before)

    def test_d18_voice(self):
        path = write(self.tmp / "v.md", "I ship it. I don't wait. Do you? We test the thing we built. We test the thing we built again.\n")
        code, out, _ = hectl("unslop", "voice", path)
        self.assertEqual(code, 0)
        self.assertGreater(out["first_person_rate"], 0)
        self.assertGreater(out["contraction_rate"], 0)
        self.assertEqual(out["questions"], 1)
        self.assertTrue(any(p["phrase"] == "we test the" for p in out["signature_phrases"]))


class UnslopGateTests(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "harness"
        self.doc = write(self.root / "CLAUDE.md", f"# Rules\n\nWe leverage the tool {DASH} always.\n\nRun `make check` first.\n")
        self.other = write(self.root / "notes.md", "Untouched notes.\n")
        self.cfg = write(self.root / "settings.json", '{"a": 1}\n')
        self.out = self.tmp / "out"
        self.out.mkdir()

    def audit_freeze(self):
        self.assertEqual(hectl("unslop", "audit", "--run-id", "r1", "--root", self.root, "--output", self.out / "audit.json")[0], 0)
        return hectl("unslop", "freeze", "--audit", self.out / "audit.json", "--output", self.out / "freeze.json")

    def ledger(self, digest="", **overrides):
        ledger = json.loads((SKILL / "assets/templates/unslop-ledger.json").read_text())
        ledger["run_id"] = "r1"
        ledger["approval"].update(evidence="chat approval", approved_paths=[str(self.doc)])
        ledger["findings"] = [{"id": "F-1", "state": "repaired", "evidence": "line 3"}]
        ledger["residuals"] = []
        for name in ledger["quality"]["category_scores"]:
            ledger["quality"]["category_scores"][name]["evidence"] = "checked"
        ledger["integrated_review"].update(reviewer="fresh-1", inventory_sha256=digest)
        for key, value in overrides.items():
            ledger[key] = value
        path = self.out / "ledger.json"
        path.write_text(json.dumps(ledger))
        return path

    def verify(self, ledger):
        return hectl("unslop", "verify", "--freeze", self.out / "freeze.json", "--ledger", ledger, "--output", self.out / "q.json")

    def good_edit(self):
        self.doc.write_text("# Rules\n\nWe use the tool, always.\n\nRun `make check` first.\n")

    def current_digest(self):
        code, out, _ = self.verify(self.ledger())
        return out["current_inventory_sha256"]

    def test_d16_audit_freeze_and_drift(self):
        code, out, _ = self.audit_freeze()
        self.assertEqual(code, 0)
        self.assertEqual(hectl("unslop", "audit", "--run-id", "r1", "--root", self.root, "--output", self.root / "a.json")[0], 1)
        self.other.write_text("edited between audit and freeze\n")
        code, _, err = hectl("unslop", "freeze", "--audit", self.out / "audit.json", "--output", self.out / "f2.json")
        self.assertEqual(code, 1)
        self.assertIn("changed after audit", err)

    def test_d17_complete_ledger_passes(self):
        self.audit_freeze()
        self.good_edit()
        code, out, _ = self.verify(self.ledger(self.current_digest()))
        self.assertEqual(code, 0, out["failures"])
        self.assertEqual(out["functional_result"], "pass")

    def test_d17_failures(self):
        self.audit_freeze()
        self.good_edit()
        digest = self.current_digest()
        cases = {
            "out of scope": lambda: self.other.write_text("sneaky\n"),
            "protected drift": lambda: self.doc.write_text("# Rules\n\nWe use the tool.\n\nRun `make test` first.\n"),
            "em dash": lambda: self.doc.write_text(f"# Rules\n\nWe use it {DASH} now.\n\nRun `make check` first.\n"),
            "structured file": lambda: self.cfg.write_text('{"a": 2}\n'),
        }
        for name, mutate in cases.items():
            snapshot = {p: p.read_text() for p in (self.doc, self.other, self.cfg)}
            mutate()
            code, out, _ = self.verify(self.ledger(digest))
            self.assertEqual(code, 1, name)
            for p, text in snapshot.items():
                p.write_text(text)
        bad_ledgers = {
            "non-terminal": dict(findings=[{"id": "F-1", "state": "needs-review", "evidence": "x"}]),
            "protected without owner": dict(findings=[{"id": "F-1", "state": "protected", "evidence": "x"}]),
            "overlapping workers": dict(workers=[{"worker_id": "w1", "owned_paths": [str(self.doc)]},
                                                {"worker_id": "w2", "owned_paths": [str(self.doc)]}]),
            "recursive worker": dict(workers=[{"worker_id": "w1", "owned_paths": [str(self.doc)], "recursive_launches": 1}]),
            "stalled wave": dict(repair_waves=[{"wave": 1, "unresolved_before": 2, "unresolved_after": 2}]),
            "bad residual": dict(residuals=[{"match": "x", "class": "looks-fine"}]),
        }
        for name, override in bad_ledgers.items():
            code, out, _ = self.verify(self.ledger(digest, **override))
            self.assertEqual(code, 1, name)
        low = self.ledger(digest)
        data = json.loads(low.read_text())
        data["quality"]["category_scores"]["language_quality"]["score"] = 0.0
        data["quality"]["category_scores"]["meaning_fidelity"]["score"] = 0.5
        low.write_text(json.dumps(data))
        self.assertEqual(self.verify(low)[0], 1)
        gate = self.ledger(digest)
        data = json.loads(gate.read_text())
        data["quality"]["hard_gates"]["fabrication_free"] = False
        gate.write_text(json.dumps(data))
        self.assertEqual(self.verify(gate)[0], 1)
        self.assertEqual(self.verify(self.ledger("stale-digest"))[0], 1)


def valid_plan(root, launches=2, unresolved=3):
    target = write(root / "ws" / "CLAUDE.md", "x\n")
    return {"schema_version": 1, "run_id": "plan-1", "platform": "claude-code", "allowed_roots": [str(root / "ws")],
            "approval_groups": ["g"],
            "outcome": {"primary_metric": "m", "before_state": "b", "target_state": "t", "unresolved_before": unresolved,
                        "unresolved_target": 0, "expected_primary_outputs": 1},
            "resource_budget": {"max_task_launches": launches, "max_support_artifacts": 1, "max_verification_passes": 1,
                                "max_low_yield_waves": 1, "high_cost_approved": False, "cost_warning": None},
            "support_artifacts": [],
            "operations": [{"id": "op", "action": "create", "target": str(target.parent / "NEW.md"), "approval_group": "g",
                            "content": "y\n", "reason": "r"}]}


class RunStateTests(TempCase):
    def setUp(self):
        super().setUp()
        self.plan = write(self.tmp / "plan.json", json.dumps(valid_plan(self.tmp)))
        self.state = self.tmp / "run.json"
        code, out, err = hectl("run", "init", "--state", self.state, "--run-id", "r", "--objective", "o", "--plan", self.plan,
                               "--max-steps", 5, "--max-launches", 1)
        self.assertEqual(code, 0, err)

    def step(self, delta, unresolved, launches=0):
        return hectl("run", "step", "--state", self.state, "--action", "a", "--delta", delta, "--unresolved", unresolved,
                     "--launches", launches, "--check", "make test: ok")

    def receipt(self, **over):
        data = {"schema_version": 1, "run_id": "r", "candidate": "c", "verified_at": now(),
                "functional_result": "pass", "qualitative_result": "not-required", "unresolved_required": 0,
                "checks": [{"check": "make test", "status": "pass", "evidence": "12 passed"}]}
        data.update(over)
        return write(self.tmp / f"receipt-{len(over)}-{abs(hash(json.dumps(over, sort_keys=True)))}.json", json.dumps(data))

    def stop_completed(self, receipt):
        return hectl("run", "stop", "--state", self.state, "--as", "completed", "--reason", "done", "--verifier-receipt", receipt)

    def test_d19_init_validates_plan_and_caps(self):
        empty = write(self.tmp / "empty.json", "{}")
        code, _, err = hectl("run", "init", "--state", self.tmp / "s2.json", "--run-id", "r", "--objective", "o", "--plan", empty, "--max-steps", 5)
        self.assertEqual(code, 1)
        self.assertIn("valid approved plan", err)
        code, _, err = hectl("run", "init", "--state", self.tmp / "s3.json", "--run-id", "r", "--objective", "o", "--plan", self.plan,
                             "--max-steps", 5, "--max-launches", 3)
        self.assertEqual(code, 1)
        self.assertIn("exceeds", err)
        self.assertEqual(json.loads(self.state.read_text())["unresolved"], 3)

    def test_d19_progress_resume_and_complete(self):
        self.assertEqual(self.step("wrote CLAUDE.md", 2)[0], 0)
        code, out, _ = hectl("run", "status", "--state", self.state)
        self.assertEqual((out["state"], out["steps"], out["unresolved"]), ("running", 1, 2))
        self.assertIn("resume", out["next"])
        self.assertIsInstance(out["elapsed_seconds"], int)
        self.assertGreaterEqual(out["elapsed_seconds"], 0)
        self.step("added hook", 0)
        code, _, err = hectl("run", "stop", "--state", self.state, "--as", "completed", "--reason", "done")
        self.assertEqual(code, 1)
        self.assertIn("verifier receipt", err)
        # A changed or missing plan refuses completion; the restored plan completes.
        original = self.plan.read_bytes()
        self.plan.write_bytes(original + b"\n")
        self.assertIn("plan changed or is missing", self.stop_completed(self.receipt())[2])
        self.plan.unlink()
        self.assertIn("plan changed or is missing", self.stop_completed(self.receipt())[2])
        self.plan.write_bytes(original)
        self.assertEqual(self.stop_completed(self.receipt())[0], 0)
        self.assertEqual(hectl("run", "stop", "--state", self.state, "--as", "failed", "--reason", "rename")[0], 1)

    def test_d19_status_reports_elapsed_time(self):
        """A-9: status gives a resumed run a time signal measured from created_at."""
        data = json.loads(self.state.read_text())
        data["created_at"] = "2020-01-01T00:00:00+00:00"
        self.state.write_text(json.dumps(data))
        self.assertGreater(hectl("run", "status", "--state", self.state)[1]["elapsed_seconds"], 3600)
        data["created_at"] = "not a time"
        self.state.write_text(json.dumps(data))
        self.assertIsNone(hectl("run", "status", "--state", self.state)[1]["elapsed_seconds"])

    def test_d19_receipt_gate(self):
        self.step("did it", 0)
        last = datetime.fromisoformat(json.loads(self.state.read_text())["steps"][-1]["at"])
        check = {"check": "make test", "status": "pass", "evidence": "12 passed"}
        bad = {
            # Offsets compare as instants; each string sorts the opposite way from its instant.
            "older in another offset": dict(verified_at=(last - timedelta(seconds=1)).astimezone(EAST).isoformat()),
            "future in another offset": dict(verified_at=(datetime.now(timezone.utc) + timedelta(hours=1)).astimezone(WEST).isoformat()),
            "far future": dict(verified_at="2999-01-01T00:00:00+00:00"),
            "no offset": dict(verified_at=datetime.now(timezone.utc).replace(tzinfo=None).isoformat()),
            "unparsed time": dict(verified_at="yesterday"),
            "blank candidate": dict(candidate=" "),
            "list check name": dict(checks=[dict(check, check=["make test"])]),
            "placeholder evidence": dict(checks=[dict(check, evidence="[fill: output line or path]")]),
            "functional fail": dict(functional_result="fail"),
            "qualitative fail": dict(qualitative_result="fail"),
            "both fail": dict(functional_result="fail", qualitative_result="fail"),
            "unresolved": dict(unresolved_required=1),
            "failing check": dict(checks=[{"check": "make test", "status": "fail", "evidence": "1 failed"}]),
            "no checks": dict(checks=[]),
            "stale": dict(verified_at="2000-01-01T00:00:00+00:00"),
            "other run": dict(run_id="someone-else"),
        }
        for name, over in bad.items():
            code, _, err = self.stop_completed(self.receipt(**over))
            self.assertEqual(code, 1, name)
            self.assertIn("does not support completion", err)
        self.assertEqual(json.loads(self.state.read_text())["state"], "running")
        # The same instant as the last step, written five hours behind UTC, is current.
        self.assertEqual(self.stop_completed(self.receipt(verified_at=last.astimezone(WEST).isoformat()))[0], 0)

    def test_d19_bad_step_inputs(self):
        code, _, err = self.step("x", 2, launches=-3)
        self.assertEqual(code, 1)
        self.assertIn("launches", err)
        code, _, err = self.step("x", -1)
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(self.state.read_text())["launches"], 0)

    def test_d19_low_yield_and_caps(self):
        code, out, _ = self.step("", 3)
        self.assertEqual(code, 2)
        self.assertEqual(out["state"], "exhausted")
        self.assertEqual(self.step("more", 2)[0], 1)

    def test_d19_launch_cap_plan_change_and_incomplete(self):
        code, out, _ = self.step("x", 2, launches=2)
        self.assertEqual(out["state"], "exhausted")
        state2 = self.tmp / "run2.json"
        hectl("run", "init", "--state", state2, "--run-id", "r2", "--objective", "o", "--plan", self.plan, "--max-steps", 5, "--unresolved", 1)
        self.plan.write_text(json.dumps(valid_plan(self.tmp, launches=1)))
        code, out, _ = hectl("run", "step", "--state", state2, "--action", "a", "--delta", "d", "--unresolved", 0)
        self.assertEqual(out["state"], "blocked")
        state3 = self.tmp / "run3.json"
        hectl("run", "init", "--state", state3, "--run-id", "r", "--objective", "o", "--plan", self.plan, "--max-steps", 5, "--unresolved", 2)
        code, _, err = hectl("run", "stop", "--state", state3, "--as", "completed", "--reason", "x", "--verifier-receipt", self.receipt())
        self.assertEqual(code, 1)
        self.assertIn("unresolved", err)


class CloseoutTests(TempCase):
    """Synthetic analogues: a failed run with its receipt present, an unverified meter and an omitted concern."""

    def setUp(self):
        super().setUp()
        self.plan = write(self.tmp / "plan.json", json.dumps(valid_plan(self.tmp, unresolved=1)))

    def start(self, objective, *requirements):
        state = self.tmp / f"run-{len(list(self.tmp.glob('run-*.json')))}.json"
        args = ["run", "init", "--state", state, "--run-id", "r", "--objective", objective, "--plan", self.plan, "--max-steps", 5]
        for item in requirements:
            args += ["--requirement", item]
        self.assertEqual(hectl(*args)[0], 0)
        return state

    def receipt(self, checks, **over):
        data = {"schema_version": 1, "run_id": "r", "candidate": "c", "verified_at": now(),
                "functional_result": "pass", "qualitative_result": "not-required", "unresolved_required": 0, "checks": checks}
        data.update(over)
        return write(self.tmp / f"receipt-{abs(hash(json.dumps(data, sort_keys=True)))}.json", json.dumps(data))

    def test_failed_run_with_present_receipt_opens_with_target_and_receipt_cause(self):
        state = self.start("Qualify candidate abc on the required behavior case")
        receipt = self.receipt([{"check": "required behavior criterion", "status": "fail", "evidence": "reply opened with a completion claim"},
                                {"check": "inspection receipt matches evidence bytes", "status": "pass", "evidence": "receipt present; hash matches"}],
                               functional_result="fail", unresolved_required=1)
        other = self.receipt([], run_id="another-run")
        self.assertIn("receipt run_id does not match this run", hectl("run", "stop", "--state", state, "--as", "failed", "--reason", "x", "--verifier-receipt", other)[2])
        code, out, err = hectl("run", "stop", "--state", state, "--as", "failed", "--reason", "inspection receipt missing",
                               "--verifier-receipt", receipt)
        self.assertEqual(code, 0, err)
        opening = out["closeout"]["opening"]
        self.assertEqual(out["closeout"]["first_sentence"], 'Requested target "Qualify candidate abc on the required behavior case" is not complete.')
        self.assertFalse(out["closeout"]["complete"])
        self.assertIn("stopped as failed", opening)
        self.assertIn("did not pass: required behavior criterion", opening)
        self.assertNotIn("missing", opening)
        self.assertNotIn("finished", opening.lower())
        self.assertEqual(hectl("run", "status", "--state", state)[1]["closeout"], out["closeout"])

    def test_unverified_meter_leads_before_other_figures(self):
        target = "Delete old chat files and show the drop in the Settings chat storage meter"
        items = ("old chat files deleted", "Settings chat storage meter shows the drop")
        state = self.start(target, *items)
        hectl("run", "step", "--state", state, "--action", "delete chat files", "--delta", "3.6 MB of chat files removed",
              "--unresolved", 1, "--check", "du: 3.6 MB less")
        receipt = self.receipt([{"check": items[0], "status": "pass", "evidence": "3.6 MB of chat files removed"},
                                {"check": items[1], "status": "unknown", "evidence": "meter not readable from this host"}],
                               functional_result="fail", unresolved_required=1, notes="6.92 GB of Mac storage reclaimed in total")
        code, _, err = hectl("run", "stop", "--state", state, "--as", "completed", "--reason", "done", "--verifier-receipt", receipt)
        self.assertEqual(code, 1)
        code, out, err = hectl("run", "stop", "--state", state, "--as", "waiting-input", "--reason", "meter needs the user",
                               "--verifier-receipt", receipt)
        self.assertEqual(code, 0, err)
        opening = out["closeout"]["opening"]
        self.assertTrue(opening.startswith(f'Requested target "{target}" is not complete.'))
        self.assertLess(opening.index("3.6 MB"), opening.index("unknown"))
        self.assertIn("without a passing check: Settings chat storage meter shows the drop", opening)
        self.assertNotIn("6.92", opening)

    def test_draft_missing_one_requested_concern_cannot_complete(self):
        concerns = [f"draft covers failure {n}" for n in range(1, 8)] + [
            "draft keeps the project private", "draft keeps the request for better models", "user previews the draft before sending"]
        state = self.start("Draft the support complaint covering all seven failures", *concerns)
        hectl("run", "step", "--state", state, "--action", "draft", "--delta", "draft written", "--unresolved", 0)
        partial = self.receipt([{"check": c, "status": "pass", "evidence": "draft paragraph"} for c in concerns if c != "draft covers failure 4"])
        code, _, err = hectl("run", "stop", "--state", state, "--as", "completed", "--reason", "done", "--verifier-receipt", partial)
        self.assertEqual(code, 1)
        self.assertIn("no passing check covers required item: draft covers failure 4", err)
        status = hectl("run", "status", "--state", state)[1]
        self.assertEqual(status["state"], "running")
        complete = self.receipt([{"check": c, "status": "pass", "evidence": "draft paragraph"} for c in concerns])
        code, out, err = hectl("run", "stop", "--state", state, "--as", "completed", "--reason", "done", "--verifier-receipt", complete)
        self.assertEqual(code, 0, err)
        self.assertEqual(out["closeout"]["first_sentence"], 'Requested target "Draft the support complaint covering all seven failures" is complete.')
        code, _, err = hectl("run", "init", "--state", self.tmp / "dup.json", "--run-id", "r", "--objective", "o", "--plan", self.plan,
                             "--max-steps", 5, "--requirement", "same", "--requirement", "same")
        self.assertEqual(code, 1)


    def test_failed_closeout_reports_the_verifier_count_when_the_run_record_differs(self):
        state = self.start("Repair the closeout")
        hectl("run", "step", "--state", state, "--action", "repair", "--delta", "code changed", "--unresolved", 0)
        receipt = self.receipt([{"check": "closeout opens with the outcome", "status": "fail", "evidence": "opened with a total"}],
                               functional_result="fail", unresolved_required=1)
        code, out, err = hectl("run", "stop", "--state", state, "--as", "failed", "--reason", "verifier failed", "--verifier-receipt", receipt)
        self.assertEqual(code, 0, err)
        self.assertEqual((out["closeout"]["unresolved"], out["closeout"]["run_unresolved"]), (1, 0))
        self.assertIn("The verifier receipt records 1 required item unresolved, while the run record says 0.", out["closeout"]["opening"])

    def test_stale_or_malformed_receipt_cannot_explain_any_stop(self):
        state = self.start("Repair the closeout")
        hectl("run", "step", "--state", state, "--action", "repair", "--delta", "code changed", "--unresolved", 1)
        failing = [{"check": "closeout opens with the outcome", "status": "fail", "evidence": "opened with a total"}]
        stale = self.receipt(failing, functional_result="fail", unresolved_required=1, verified_at="2000-01-01T00:00:00+00:00")
        code, _, err = hectl("run", "stop", "--state", state, "--as", "failed", "--reason", "x", "--verifier-receipt", stale)
        self.assertEqual(code, 1)
        self.assertIn("older than the last recorded step", err)
        before = state.read_bytes()
        for checks in ([{"check": "closeout", "status": "skipped", "evidence": "n/a"}],
                       [{"check": ["closeout"], "status": "fail", "evidence": "opened with a total"}],
                       [{"check": "closeout", "status": "unknown", "evidence": "[fill: output line or path]"}]):
            malformed = self.receipt(checks, functional_result="fail")
            self.assertIn("status of pass, fail or unknown", hectl("run", "stop", "--state", state, "--as", "failed", "--reason", "x",
                                                                 "--verifier-receipt", malformed)[2])
            self.assertEqual(state.read_bytes(), before)  # refused before anything is written
        self.assertEqual(hectl("run", "status", "--state", state)[1]["state"], "running")
        current = self.receipt(failing, functional_result="fail", unresolved_required=1)
        code, out, err = hectl("run", "stop", "--state", state, "--as", "failed", "--reason", "x", "--verifier-receipt", current)
        self.assertEqual(code, 0, err)
        self.assertIn("did not pass: closeout opens with the outcome", out["closeout"]["opening"])
        # A recorded receipt that predates the last step never supplies a current cause.
        edited = json.loads(state.read_text())
        edited["verifier_summary"]["verified_at"] = "2000-01-01T00:00:00+00:00"
        state.write_text(json.dumps(edited))
        opening = hectl("run", "status", "--state", state)[1]["closeout"]["opening"]
        self.assertIn("predates the last step", opening)
        self.assertNotIn("did not pass", opening)

    def test_state_written_before_closeout_still_reports(self):
        state = self.start("Older run")
        hectl("run", "step", "--state", state, "--action", "a", "--delta", "d", "--unresolved", 0)
        receipt = self.receipt([{"check": "make test", "status": "pass", "evidence": "12 passed"}])
        self.assertEqual(hectl("run", "stop", "--state", state, "--as", "completed", "--reason", "done", "--verifier-receipt", receipt)[0], 0)
        old = json.loads(state.read_text())
        old.pop("verifier_summary")
        state.write_text(json.dumps(old))
        code, out, err = hectl("run", "status", "--state", state)
        self.assertEqual(code, 0, err)
        self.assertEqual(out["closeout"]["first_sentence"], 'Requested target "Older run" is complete.')
        # Older releases saved malformed check names and step times without an offset; status stays readable.
        good = [{"check": "make test", "status": "pass", "evidence": "12 passed"}]
        summary = dict(candidate="c", verified_at=now(), functional_result="pass", qualitative_result="not-required",
                       unresolved_required=0, checks=[dict(good[0], check=["make test"])])
        naive = dict(old["steps"][-1], at=old["steps"][-1]["at"][:-6])
        for saved, message in ((dict(old, verifier_summary=summary), "receipt is invalid"),
                               (dict(old, verifier_summary=dict(summary, checks=good), steps=[naive]),
                                "no timezone-aware time for its last step")):
            with self.subTest(message=message):
                state.write_text(json.dumps(saved))
                code, out, err = hectl("run", "status", "--state", state)
                self.assertEqual(code, 0, err)
                self.assertFalse(out["closeout"]["complete"])
                self.assertIn(message, out["closeout"]["opening"])


if __name__ == "__main__":
    unittest.main()
