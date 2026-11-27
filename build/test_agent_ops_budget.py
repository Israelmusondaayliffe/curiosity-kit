"""Drive the public Agent Ops CLI through refused launches and a funded run that still finishes."""
import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/agent-ops/scripts/agent_ops.py"
spec = importlib.util.spec_from_file_location("agent_ops", SCRIPT)
agent_ops = importlib.util.module_from_spec(spec)
spec.loader.exec_module(agent_ops)

IDENTITY = {"model": None, "reasoning_effort": None}


class Run:
    """One synthetic run: a required task, an optional task, parent integration and a critic."""

    def __init__(self, test, launches, repairs=0, concurrency=2):
        self.test = test
        temp = tempfile.TemporaryDirectory()
        test.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        inputs = tempfile.TemporaryDirectory()
        test.addCleanup(inputs.cleanup)
        self.inputs = Path(inputs.name)
        self.count = 0
        plan, source = self.write("plan.md", "Synthetic plan\n"), self.write("input.txt", "Synthetic input\n")
        manifest = {
            "version": 1, "owner": "agent-ops", "mode": "advisor", "run_id": "budget", "workspace": str(self.root),
            "parent_id": "parent", "plan": plan, "inputs": [source], "evidence_dir": "evidence",
            "integration_outputs": ["final.txt"], "integration_criteria": ["final-ok"], "integration_checks": [],
            "tasks": [dict(id="core", depends_on=[], reads=["plan.md"], outputs=["out/core.txt"], required=True,
                           criteria=["core-ok"], checks=[]),
                      dict(id="extra", depends_on=[], reads=["plan.md"], outputs=["out/extra.txt"], required=False,
                           criteria=["extra-ok"], checks=[])],
            "budget": {"launches": launches, "concurrency": concurrency, "repairs": repairs}, "peer_controllers": [],
            "activation_request": "Use bounded delegation for this.", "peer_active": False,
            "gauntlet_requested": False, "peer_state_paths": []}
        (self.root / "manifest.json").write_text(json.dumps(manifest))
        self.state = self.root / ".fable-advisor/runs/budget/run-manifest.json"
        code, out = self.cli("init", manifest=str(self.root / "manifest.json"))
        test.assertEqual(code, 0, out)
        self.contract = out["contract_sha256"]
        code, out = self.cli("approve", {"contract_sha256": self.contract, "evidence": self.evidence("approval")},
                             contract_sha=self.contract)
        test.assertEqual(code, 0, out)

    def write(self, rel, text):
        target = self.root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
        return {"path": rel, "sha256": hashlib.sha256(text.encode()).hexdigest()}

    def evidence(self, label):
        self.count += 1
        return self.write("evidence/%s-%d.txt" % (label, self.count), "Synthetic %s evidence %d\n" % (label, self.count))

    def cli(self, command, data=None, **options):
        argv = [command, "--state", str(self.state)]
        if data is not None:
            self.count += 1
            source = self.inputs / ("%s-%d.json" % (command, self.count))
            source.write_text(json.dumps(data))
            argv += ["--input", str(source)]
        for key, value in options.items():
            argv += ["--" + key.replace("_", "-"), value]
        with contextlib.redirect_stdout(io.StringIO()) as output:
            code = agent_ops.main(argv)
        return code, json.loads(output.getvalue())

    def status(self):
        code, out = self.cli("status")
        self.test.assertEqual(code, 0, out)
        return out

    def assignment(self, role, launch_id, items):
        text = " ".join([agent_ops.role_brief(role), "budget", launch_id, self.contract] + items)
        return self.write("evidence/assignment-%s.txt" % launch_id, text + "\n")

    def launch_worker(self, launch_id, task, reserve=None, runtime=True):
        reads = ["plan.md", hashlib.sha256(b"Synthetic plan\n").hexdigest()]
        handoff = {"assignment": self.assignment("worker", launch_id, [task, task + "-ok", "out/%s.txt" % task] + reads)}
        data = {"contract_sha256": self.contract, "launch_id": launch_id, "role": "worker", "task_id": task,
                "read_only": False, "requested_identity": IDENTITY, "runtime_available": runtime, "handoff": handoff}
        if reserve is not None:
            data["reserved_descendants"] = reserve
        return self.cli("launch", data)

    def observe(self, launch_id, worker_id):
        return self.cli("observe", {"contract_sha256": self.contract, "launch_id": launch_id, "worker_id": worker_id,
                                    "host": "native", "observed_identity": IDENTITY, "evidence": self.evidence("observed")})

    def complete(self, launch_id, task, worker_id, success=True, children=None):
        artifacts = [self.write("out/%s.txt" % task, "Synthetic %s output\n" % task)] if success else []
        data = {"contract_sha256": self.contract, "task_id": task, "launch_id": launch_id, "worker_id": worker_id,
                "status": "success" if success else "failed", "artifacts": artifacts,
                "reported_writes": [a["path"] for a in artifacts],
                "criteria": [{"name": task + "-ok", "status": "pass" if success else "fail",
                              "evidence": self.evidence("criterion")}],
                "commands": [], "evidence": self.evidence("return")}
        if children is not None:
            data["descendant_launches"] = children
        return self.cli("complete", data)

    def finish_core(self, launch_id="core-1", children=None):
        for code, out in (self.launch_worker(launch_id, "core"), self.observe(launch_id, "child-" + launch_id),
                          self.complete(launch_id, "core", "child-" + launch_id, children=children)):
            self.test.assertEqual(code, 0, out)
        self.integrate()

    def integrate(self):
        code, out = self.cli("integrate", {
            "contract_sha256": self.contract, "parent_id": "parent",
            "integrated_artifacts": [self.write("final.txt", "Synthetic integration\n")], "reported_writes": ["final.txt"],
            "criteria": [{"name": "final-ok", "status": "pass", "evidence": self.evidence("criterion")}],
            "commands": [], "evidence": self.evidence("integration")})
        self.test.assertEqual(code, 0, out)

    def review_data(self, launch_id, worker_id, subject):
        return {"contract_sha256": self.contract, "launch_id": launch_id, "worker_id": worker_id,
                "subject_sha256": subject, "verdict": "accepted", "read_only": True, "reported_writes": [],
                "findings": [], "commands": [], "evidence": self.evidence("review")}

    def launch_critic(self, launch_id):
        manifest = json.loads((self.root / "manifest.json").read_text())
        members = [manifest["plan"], *manifest["inputs"],
                   {"path": "final.txt", "sha256": hashlib.sha256((self.root / "final.txt").read_bytes()).hexdigest()}]
        packet = self.write("evidence/packet-%s.json" % launch_id, json.dumps({"revision": None, "files": members}))
        subject = self.status()["subject_sha256"]
        items = [subject, "final-ok", packet["path"], packet["sha256"]] + [v for m in members[:2] for v in m.values()]
        example = self.write("evidence/example-%s.json" % launch_id,
                             json.dumps(self.review_data(launch_id, "placeholder", subject)))
        return self.cli("launch", {
            "contract_sha256": self.contract, "launch_id": launch_id, "role": "critic", "task_id": None,
            "read_only": True, "requested_identity": IDENTITY, "runtime_available": True,
            "handoff": {"assignment": self.assignment("critic", launch_id, items), "packet": packet,
                        "return_example": example}})

    def accept(self, launch_id):
        code, out = self.launch_critic(launch_id)
        self.test.assertEqual(code, 0, out)
        code, out = self.observe(launch_id, "critic-" + launch_id)
        self.test.assertEqual(code, 0, out)
        return self.cli("review", self.review_data(launch_id, "critic-" + launch_id, self.status()["subject_sha256"]))

    def finalize(self):
        status = self.status()
        return self.cli("finalize", {"contract_sha256": self.contract, "parent_id": "parent",
                                     "subject_sha256": status["subject_sha256"], "review_sha256": status["review_sha256"]})


class LaunchBudgetTests(unittest.TestCase):
    def assertRefusedOpen(self, run, result, text):
        code, out = result
        self.assertEqual((code, out.get("kind")), (1, "refused"), out)
        self.assertIn(text, out["error"])
        status = run.status()
        self.assertIsNone(status["terminal"])
        self.assertTrue(status["active"])
        return status

    def test_refused_optional_and_oversized_launches_leave_the_funded_run_finishable(self):
        run = Run(self, launches=2)
        self.assertEqual(run.status()["launch_balance"], {"remaining": 2, "needed": 2, "deliverable": True})
        # An optional launch would take the critic's slot; an oversized reservation would too.
        self.assertRefusedOpen(run, run.launch_worker("extra-1", "extra"), "the run stays open")
        status = self.assertRefusedOpen(run, run.launch_worker("core-1", "core", reserve=1), "the run stays open")
        self.assertEqual((status["launches"], status["launches_used"]), ([], 0))
        # Refusal left no record, so the same launch ID now reserves without children.
        code, first = run.launch_worker("core-1", "core")
        self.assertEqual(code, 0, first)
        code, replay = run.launch_worker("core-1", "core")
        self.assertEqual((code, replay["launches_used"], len(replay["launches"])), (0, 1, 1), replay)
        self.assertRefusedOpen(run, run.launch_worker("core-1", "core", reserve=1), "different scope")
        self.assertEqual(run.observe("core-1", "child-core-1")[0], 0)
        self.assertEqual(run.complete("core-1", "core", "child-core-1")[0], 0)
        run.integrate()
        # The slot held back from the refused launches still pays for the fresh critic.
        code, out = run.accept("critic-1")
        self.assertEqual(code, 0, out)
        code, out = run.finalize()
        self.assertEqual((code, out["terminal"]["status"]), (0, "complete"), out)
        self.assertEqual(out["launches_used"], 2)

    def test_optional_retry_without_repair_unit_is_refused_but_a_required_one_stops(self):
        run = Run(self, launches=5, repairs=0)
        for code, out in (run.launch_worker("extra-1", "extra"), run.observe("extra-1", "child-extra-1"),
                          run.complete("extra-1", "extra", "child-extra-1", success=False)):
            self.assertEqual(code, 0, out)
        self.assertRefusedOpen(run, run.launch_worker("extra-2", "extra"), "repair budget exhausted for optional work")
        run.finish_core()
        code, out = run.accept("critic-1")
        self.assertEqual(code, 0, out)
        # Another critic after the acceptance is optional too; the accepted run still finalizes.
        self.assertRefusedOpen(run, run.launch_critic("critic-2"), "repair budget exhausted for optional work")
        code, out = run.finalize()
        self.assertEqual((code, out["terminal"]["status"]), (0, "complete"), out)

        required = Run(self, launches=5, repairs=0)
        for code, out in (required.launch_worker("core-1", "core"), required.observe("core-1", "child-core-1"),
                          required.complete("core-1", "core", "child-core-1", success=False)):
            self.assertEqual(code, 0, out)
        code, out = required.launch_worker("core-2", "core")
        self.assertEqual(code, 1, out)
        self.assertIn("terminal=budget-exhausted", out["error"])
        self.assertEqual(required.status()["terminal"]["status"], "budget-exhausted")

    def test_optional_launch_without_runtime_or_concurrency_is_refused_but_required_ones_stop(self):
        # Three launches fund the optional task, so only runtime or concurrency can refuse it here.
        run = Run(self, launches=3, concurrency=1)
        status = self.assertRefusedOpen(run, run.launch_worker("extra-1", "extra", runtime=False),
                                        "unavailable for optional work")
        self.assertEqual((status["launches"], status["launches_used"]), ([], 0))
        code, out = run.launch_worker("core-1", "core")
        self.assertEqual(code, 0, out)
        status = self.assertRefusedOpen(run, run.launch_worker("extra-1", "extra"), "concurrency budget is in use")
        self.assertEqual((len(status["launches"]), status["launches_used"]), (1, 1))
        # An identical replay of the running required launch still returns its record.
        code, replay = run.launch_worker("core-1", "core")
        self.assertEqual((code, replay["launches_used"], len(replay["launches"])), (0, 1, 1), replay)
        self.assertEqual(run.observe("core-1", "child-core-1")[0], 0)
        self.assertEqual(run.complete("core-1", "core", "child-core-1")[0], 0)
        run.integrate()
        code, out = run.accept("critic-1")
        self.assertEqual(code, 0, out)
        code, out = run.finalize()
        self.assertEqual((code, out["terminal"]["status"]), (0, "complete"), out)

        # Required work keeps the recorded terminal policy.
        blocked = Run(self, launches=3, concurrency=1)
        code, out = blocked.launch_worker("core-1", "core", runtime=False)
        self.assertEqual(code, 1, out)
        self.assertIn("terminal=blocked", out["error"])
        self.assertEqual(blocked.status()["terminal"]["status"], "blocked")
        busy = Run(self, launches=4, concurrency=1)
        code, out = busy.launch_worker("extra-1", "extra")
        self.assertEqual(code, 0, out)
        code, out = busy.launch_worker("core-1", "core")
        self.assertEqual(code, 1, out)
        self.assertIn("concurrency budget exhausted; terminal=budget-exhausted", out["error"])
        self.assertEqual(busy.status()["terminal"]["status"], "budget-exhausted")

    def test_reported_overrun_that_leaves_no_critic_slot_stops_the_run(self):
        run = Run(self, launches=2)
        run.finish_core(children=1)
        self.assertEqual(run.status()["launch_balance"], {"remaining": 0, "needed": 1, "deliverable": False})
        code, out = run.launch_critic("critic-1")
        self.assertEqual(code, 1, out)
        self.assertIn("not deliverable", out["error"])
        self.assertEqual(run.status()["terminal"]["status"], "budget-exhausted")


if __name__ == "__main__":
    unittest.main()
