"""D01-D07: audit, profile and plan validation, dry-run, apply, rollback."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

from helpers import TempCase, claude_home, codex_home, hectl, sha, write


def tree_hashes(root):
    return {str(p): sha(p) for p in sorted(root.rglob("*")) if p.is_file()}


class AuditTests(TempCase):
    def test_d01_claude_chain_and_d02_redaction_read_only(self):
        home = claude_home(self.tmp)
        ws = self.tmp / "ws"
        write(ws / "CLAUDE.md", "# Project\n")
        write(ws / "CLAUDE.local.md", "# Local\n")
        write(ws / ".mcp.json", json.dumps({"mcpServers": {"notes": {"command": "x", "env": {"TOKEN": "s"}}}}))
        before = tree_hashes(self.tmp)
        code, out, _ = hectl("audit", "--platform", "claude-code", "--home", home, "--workspace", ws)
        self.assertEqual(code, 0)
        self.assertEqual([e["scope"] for e in out["instruction_chain"] if e["scope"] != "managed"], ["user", "project", "local"])
        text = json.dumps(out)
        self.assertNotIn("SECRET", text)
        self.assertNotIn("never-read", text)
        self.assertIn("redacted-sensitive-key", out["config"]["user"]["keys"])
        self.assertEqual(out["hooks"]["found"][0]["program"], "guard.sh")
        self.assertEqual(out["mcp_servers"]["found"][0]["name"], "notes")
        self.assertIn("not_inspected", out["mcp_servers"])
        self.assertEqual({p["name"]: p["enabled"] for p in out["plugins"]}, {"alpha": True, "beta": False})
        kinds = {f["type"] for f in out["verified_findings"]}
        self.assertTrue({"dead-import", "dead-path-reference", "placeholder"} <= kinds)
        self.assertEqual(before, tree_hashes(self.tmp))

    def test_d01_bare_fill_placeholder_is_found(self):
        """A-4: the shipped instruction templates use bare `[fill]`; a half-filled copy must be flagged."""
        home = claude_home(self.tmp)
        ws = self.tmp / "ws"
        write(ws / "CLAUDE.md", "# Project\n\n- Build: `[fill]`\n- Test: `make test`\n- Owner: [filler words are fine]\n")
        code, out, _ = hectl("audit", "--platform", "claude-code", "--home", home, "--workspace", ws)
        self.assertEqual(code, 0)
        lines = [f["line"] for f in out["verified_findings"]
                 if f["type"] == "placeholder" and f.get("file", "").endswith("ws/CLAUDE.md")]
        self.assertEqual(lines, [3])

    def test_d01_command_and_template_references_are_not_missing_files(self):
        home = claude_home(self.tmp)
        write(home / "commands" / "contract-check.md", "check\n")
        ws = self.tmp / "ws"
        write(ws / "CLAUDE.md", "# Project\n\nRun `/contract-check` first. `/unknown-command` too.\n"
              "Back up under `~/.example/backups/YYYY-MM-DD/` and `/srv/{name}/notes.md`.\n"
              "Control: `/nonexistent-audit-control/missing.md`.\n")
        code, out, _ = hectl("audit", "--platform", "claude-code", "--home", home, "--workspace", ws)
        self.assertEqual(code, 0)
        found = {(f["type"], f.get("ref")) for f in out["verified_findings"] if f.get("file", "").endswith("ws/CLAUDE.md")}
        self.assertEqual(found, {("unverified-command-reference", "/unknown-command"),
                                 ("dead-path-reference", "/nonexistent-audit-control/missing.md")})

    def fake_codex(self, hooks=None, result=None):
        """A stand-in for `codex app-server`: answers initialize and hooks/list over JSON lines and
        records the CODEX_HOME it was given."""
        if result is None:
            result = {"data": [{"hooks": hooks, "errors": []}]}
        script = self.tmp / "fake-codex"
        write(script, "#!" + sys.executable + "\nimport json, os, sys\n"
              f"RESULT = {json.dumps(result)!r}\n"
              f"open({str(self.tmp / 'seen-home')!r}, 'w').write(os.environ.get('CODEX_HOME', ''))\n"
              "for line in sys.stdin:\n"
              "    msg = json.loads(line)\n"
              "    if msg.get('method') == 'initialize':\n"
              "        print(json.dumps({'id': msg['id'], 'result': {}}), flush=True)\n"
              "    elif msg.get('method') == 'hooks/list':\n"
              "        print(json.dumps({'id': msg['id'], 'result': json.loads(RESULT)}), flush=True)\n")
        script.chmod(0o755)
        return script

    def readiness(self, platform, home, ws, *extra):
        code, out, _ = hectl("audit", "--platform", platform, "--home", home, "--workspace", ws, "--readiness", *extra)
        self.assertEqual(code, 0, out)
        return {c["check"]: c for c in out["readiness"]["checks"]}, out["readiness"]

    def test_d01_readiness_codex_native_hooks(self):
        home, ws = codex_home(self.tmp), self.tmp / "proj"
        write(ws / "AGENTS.md", "# W\n")
        hook = {"key": "a", "eventName": "SessionStart", "enabled": True, "currentHash": "h1", "trustStatus": "trusted",
                "pluginId": "synthetic@local", "command": "never-reported", "env": {"TOKEN": "secret-value"}}
        other = dict(hook, key="b", eventName="PreCompact", currentHash="h2", pluginId="loopkit@local")
        cases = {
            "clean": ([hook, other], {"hooks-trusted": "pass", "hooks-duplicate-owners": "pass"}),
            "empty list is a valid answer": ([], {"hooks-native-listing": "pass", "hooks-duplicate-owners": "pass"}),
            "untrusted": ([dict(hook, trustStatus="untrusted")], {"hooks-trusted": "fail"}),
            "managed follows host trust": ([dict(hook, trustStatus="untrusted", isManaged=True)], {"hooks-trusted": "pass"}),
            "byte-identical": ([hook, dict(hook, key="b", pluginId="x@y")], {"hooks-duplicate-owners": "fail"}),
            "same plugin, two sources": ([hook, dict(hook, key="b", currentHash="h9", pluginId="synthetic@other")],
                                         {"hooks-duplicate-owners": "fail"}),
            "different owners, one event": ([hook, dict(hook, key="b", currentHash="h9", pluginId="memory@m")],
                                            {"hooks-duplicate-owners": "unknown"}),
            "disabled copy": ([hook, dict(hook, key="b", enabled=False)], {"hooks-duplicate-owners": "pass"}),
            "two handlers, one source": ([hook, dict(hook, key="b", currentHash="h9")], {"hooks-duplicate-owners": "pass"}),
        }
        for name, (hooks, expected) in cases.items():
            checks, report = self.readiness("codex", home, ws, "--native-hooks", "--codex-bin", self.fake_codex(hooks))
            for check, status in expected.items():
                self.assertEqual(checks[check]["status"], status, name)
            self.assertNotIn("secret-value", json.dumps(report), "only allowlisted hook fields are reported")
            self.assertNotIn("never-reported", json.dumps(report))
            self.assertEqual((self.tmp / "seen-home").read_text(), str(home), "the native reader uses the selected home")
        for result in ({}, {"data": [{"errors": []}]}, {"data": [{"hooks": [{"key": "no-enabled-flag"}]}]}):
            checks, _ = self.readiness("codex", home, ws, "--native-hooks", "--codex-bin", self.fake_codex(result=result))
            self.assertEqual(checks["hooks-native-status"]["status"], "unknown", f"malformed listing {result} is not a pass")
        checks, _ = self.readiness("codex", home, ws)
        self.assertEqual(checks["hooks-native-status"]["status"], "unknown", "native listing is opt-in")
        checks, _ = self.readiness("codex", home, ws, "--native-hooks", "--codex-bin", self.tmp / "missing-codex")
        self.assertEqual(checks["hooks-native-status"]["status"], "unknown", "an unavailable reader is unknown, not pass")
        registry = write(self.tmp / "registry.md", "## Routines\n- none\n")
        checks, _ = self.readiness("codex", home, ws, "--registry", registry)
        self.assertEqual(checks["registry-task-parity"]["status"], "unknown", "Codex task parity is reported, as unknown")

    def test_d01_readiness_claude_registry_and_routine_receipt(self):
        home, ws = claude_home(self.tmp), self.tmp / "ws"
        write(ws / "CLAUDE.md", "# P\n")
        write(home / "scheduled-tasks" / "weekly" / "SKILL.md", "x")
        write(home / "scheduled-tasks" / "orphan" / "SKILL.md", "x")
        registry = write(self.tmp / "registry.md", "## Routines\n- weekly: active\n## Open items\n- none\n## Open items\n- dup\n")
        state = self.tmp / "state.json"
        checks, report = self.readiness("claude-code", home, ws, "--registry", registry, "--routine-state", state)
        self.assertEqual(checks["hooks-native-status"]["status"], "unknown")
        self.assertEqual(checks["registry-structure"]["status"], "fail")
        self.assertEqual((checks["registry-task-parity"]["status"], checks["registry-task-parity"]["unregistered"]),
                         ("unknown", ["orphan"]), "an unnamed folder may be paused history; inventory, not failure")
        self.assertEqual(checks["scheduled-task-native-state"]["status"], "unknown")
        self.assertEqual(checks["routine-receipt"]["status"], "unknown")
        self.assertEqual(report["overall"], "fail")
        write(state, json.dumps({"consecutive_failures": 0, "last_result": "complete", "last_receipt": str(self.tmp / "gone.json")}))
        checks, _ = self.readiness("claude-code", home, ws, "--routine-state", state)
        self.assertEqual(checks["routine-receipt"]["status"], "fail", "success without its artifact fails")
        good = {"host": "claude-code", "home": str(home), "mode": "dry-run", "status": "complete",
                "stop_reason": None, "unverified": [], "deleted": []}
        receipt = write(self.tmp / "r.json", json.dumps(good))
        write(state, json.dumps({"consecutive_failures": 0, "last_result": "complete", "last_receipt": str(receipt)}))
        checks, _ = self.readiness("claude-code", home, ws, "--routine-state", state)
        self.assertEqual(checks["routine-receipt"]["status"], "pass")
        bad = {"deleted a file": dict(good, deleted=["x"]), "deletion list missing": {k: v for k, v in good.items() if k != "deleted"},
               "another home": dict(good, home=str(self.tmp / "other-home")), "another host": dict(good, host="codex"),
               "stopped": dict(good, stop_reason="safety"), "unverified checks": dict(good, unverified=[{"path": "p"}])}
        for name, content in bad.items():
            write(receipt, json.dumps(content))
            checks, _ = self.readiness("claude-code", home, ws, "--routine-state", state)
            self.assertEqual(checks["routine-receipt"]["status"], "fail", name)
        write(receipt, json.dumps(good))
        write(state, json.dumps({"consecutive_failures": 2, "last_result": "complete", "last_receipt": str(receipt)}))
        checks, _ = self.readiness("claude-code", home, ws, "--routine-state", state)
        self.assertEqual(checks["routine-receipt"]["status"], "fail", "a complete state must carry zero failures")

    def test_d01_codex_chain_and_toml_keys(self):
        home = codex_home(self.tmp)
        write(home / "config.toml", 'model = "m"\napi_key = "never"\n[profiles.fast]\neffort = "low"\n'
              '[mcp_servers.docs]\ncommand = "x"\n[mcp_servers.docs.env]\nTOKEN = "secret-value"\n[hooks]\nsession_start = "y"\n')
        ws = self.tmp / "proj"
        write(ws / "AGENTS.md", "# Workspace\n")
        code, out, _ = hectl("audit", "--platform", "codex", "--home", home, "--workspace", ws)
        self.assertEqual(code, 0)
        self.assertEqual([(e["scope"], e["effective"]) for e in out["instruction_chain"]], [("global", True), ("project", True)])
        self.assertIn("profiles.fast", out["config"]["sections"])
        self.assertIn("redacted-sensitive-key", out["config"]["keys"])
        self.assertIn(".system/skill-creator", out["skills"]["home"])
        self.assertEqual(len(out["plugins"]), 2)
        self.assertEqual(out["mcp_servers"]["found"], ["docs"])
        self.assertIn("hooks", out["hooks"]["found"])
        self.assertNotIn("secret-value", json.dumps(out))

    def test_d01_codex_override_and_project_root(self):
        home = codex_home(self.tmp)
        write(home / "AGENTS.override.md", "# Override wins\n")
        repo = self.tmp / "repo"
        (repo / ".git").mkdir(parents=True)
        write(repo / "AGENTS.md", "# Repo root\n")
        sub = repo / "pkg" / "app"
        write(repo / "pkg" / "AGENTS.override.md", "# Pkg override\n")
        write(repo / "pkg" / "AGENTS.md", "# Pkg default, shadowed\n")
        write(sub / "AGENTS.md", "# App\n")
        code, out, _ = hectl("audit", "--platform", "codex", "--home", home, "--workspace", sub)
        chain = [(Path(e["path"]).relative_to(self.tmp).as_posix(), e["effective"]) for e in out["instruction_chain"]]
        self.assertEqual(chain, [(".codex/AGENTS.override.md", True), (".codex/AGENTS.md", False),
                                 ("repo/AGENTS.md", True), ("repo/pkg/AGENTS.override.md", True),
                                 ("repo/pkg/AGENTS.md", False), ("repo/pkg/app/AGENTS.md", True)])
        self.assertEqual(out["instruction_chain_scope"]["project_root"], str(repo))
        write(home / "AGENTS.override.md", "   \n")
        code, out, _ = hectl("audit", "--platform", "codex", "--home", home, "--workspace", sub)
        self.assertEqual([e["effective"] for e in out["instruction_chain"][:2]], [False, True])
        # Isolate the no-marker branch from a real ancestor .git (some cloud /tmp roots have one).
        config = (home / "config.toml").read_text()
        (home / "config.toml").write_text(
            'project_root_markers = [".he-fixture-absent-root"]\n' + config)
        lone = self.tmp / "nogit" / "w"
        write(lone / "AGENTS.md", "# only cwd\n")
        write(self.tmp / "nogit" / "AGENTS.md", "# parent, not read without a root marker\n")
        code, out, _ = hectl("audit", "--platform", "codex", "--home", home, "--workspace", lone)
        self.assertEqual([Path(e["path"]).parent.name for e in out["instruction_chain"] if e["scope"] == "project"], ["w"])

    def test_detection_does_not_guess_between_installed_hosts(self):
        bindir = self.tmp / "bin"
        for name in ("claude", "codex"):
            write(bindir / name, "#!/bin/sh\n")
            (bindir / name).chmod(0o755)
        env = {"PATH": f"{bindir}:/usr/bin:/bin", "HOME": str(self.tmp / "fakehome")}
        code, out, _ = hectl("detect", env=env, unset=("CLAUDECODE",))
        self.assertEqual(out["platform"], "ambiguous")
        code, _, err = hectl("audit", "--platform", "auto", "--home", self.tmp, env=env, unset=("CLAUDECODE",))
        self.assertEqual(code, 1)
        self.assertIn("pass --platform", err)
        code, out, _ = hectl("detect", env={**env, "CLAUDECODE": "1"})
        self.assertEqual(out["platform"], "claude-code")
        code, out, _ = hectl("audit", "--platform", "codex", "--home", codex_home(self.tmp), env=env, unset=("CLAUDECODE",))
        self.assertEqual((code, out["platform"]), (0, "codex"))

    def test_d01_cowork_contract(self):
        folder = self.tmp / "folder"
        write(folder / "CLAUDE.md", "Read about-me.md first.\n")
        write(folder / "about-me.md", "me\n")
        write(folder / "unrelated.md", "x\n")
        code, out, _ = hectl("audit", "--platform", "cowork", "--home", self.tmp / "sandbox", "--workspace", folder)
        self.assertEqual(code, 0)
        self.assertEqual([e["scope"] for e in out["instruction_chain"]], ["folder-contract", "folder-companion"])
        code, out, _ = hectl("audit", "--platform", "cowork", "--home", self.tmp / "sandbox", "--workspace", self.tmp / "empty")
        self.assertIn("missing-folder-contract", {f["type"] for f in out["verified_findings"]})


def profile():
    return {"schema_version": 1, "status": "confirmed", "confirmed_by": "user in chat",
            "platform": {"primary": "codex", "others": ["claude-code"]}, "user": {}, "scope": {},
            "decisions": [{"type": "decision", "text": "one workspace"}],
            "deferred": [{"item": "schedules", "owner": "user"}]}


class ProfileTests(TempCase):
    def check(self, data):
        path = write(self.tmp / "p.json", json.dumps(data))
        return hectl("profile", path)

    def test_d03_draft_validates_but_never_confers_approval(self):
        draft = profile()
        draft["status"] = "draft"
        draft["confirmed_by"] = ""
        path = write(self.tmp / "draft.json", json.dumps(draft))
        self.assertEqual(hectl("profile", path)[0], 0)
        code, out, _ = hectl("profile", path, "--require-confirmed")
        self.assertEqual(code, 1)
        self.assertTrue(any("draft" in e for e in out["errors"]))
        confirmed = write(self.tmp / "confirmed.json", json.dumps(profile()))
        self.assertEqual(hectl("profile", confirmed, "--require-confirmed")[0], 0)

    def test_d03(self):
        self.assertEqual(self.check(profile())[0], 0)
        for mutate in (lambda d: d.pop("platform"), lambda d: d.pop("decisions"),
                       lambda d: d.update(confirmed_by=""), lambda d: d["platform"].update(primary="vim"),
                       lambda d: d["decisions"].append({"type": "vibe", "text": "x"}),
                       lambda d: d["deferred"].append({"item": "x"})):
            data = profile()
            mutate(data)
            code, out, _ = self.check(data)
            self.assertEqual(code, 1, data)
            self.assertFalse(out["valid"])


class PlanTests(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "root"
        self.existing = write(self.root / "CLAUDE.md", "old\n")
        self.other = write(self.root / "other.md", "keep\n")
        self.plan = {
            "schema_version": 1, "run_id": "r1", "platform": "claude-code", "allowed_roots": [str(self.root)],
            "approval_groups": ["global", "skills"],
            "outcome": {"primary_metric": "m", "before_state": "b", "target_state": "t", "unresolved_before": 2,
                        "unresolved_target": 0, "expected_primary_outputs": 2},
            "resource_budget": {"max_task_launches": 2, "max_support_artifacts": 2, "max_verification_passes": 1,
                                "max_low_yield_waves": 1, "high_cost_approved": False, "cost_warning": None},
            "support_artifacts": [],
            "operations": [
                {"id": "a", "action": "update", "target": str(self.existing), "approval_group": "global",
                 "expected_sha256": sha(self.existing), "content": "new\n", "reason": "trim"},
                {"id": "b", "action": "create", "target": str(self.root / "skills" / "n" / "SKILL.md"),
                 "approval_group": "global", "content": "skill\n", "reason": "add"},
                {"id": "c", "action": "create", "target": str(self.root / "later.md"),
                 "approval_group": "skills", "content": "later\n", "reason": "later"}]}

    def save(self, plan=None):
        return write(self.tmp / "plan.json", json.dumps(plan or self.plan))

    def test_d04_valid_and_invalid(self):
        self.assertEqual(hectl("plan", self.save())[0], 0)
        cases = {
            "outside root": lambda p: p["operations"][1].update(target=str(self.tmp / "escape.md")),
            "missing hash": lambda p: p["operations"][0].pop("expected_sha256"),
            "unknown group": lambda p: p["operations"][0].update(approval_group="nope"),
            "duplicate id": lambda p: p["operations"][1].update(id="a"),
            "no outcome": lambda p: p.pop("outcome"),
            "no budget": lambda p: p.pop("resource_budget"),
            "target above before": lambda p: p["outcome"].update(unresolved_target=3),
            "launches without approval": lambda p: p["resource_budget"].update(max_task_launches=7),
            "two low-yield waves": lambda p: p["resource_budget"].update(max_low_yield_waves=2),
            "no reason": lambda p: p["operations"][0].pop("reason"),
            "content and source": lambda p: p["operations"][0].update(source="/etc/hosts"),
        }
        for name, mutate in cases.items():
            plan = copy.deepcopy(self.plan)
            mutate(plan)
            code, out, _ = hectl("plan", self.save(plan))
            self.assertEqual(code, 1, name)

    def test_d05_dry_run_changes_nothing(self):
        before = tree_hashes(self.root)
        code, out, _ = hectl("apply", self.save(), "--approved", "global", "--receipt", self.tmp / "dry.json")
        self.assertEqual(code, 0)
        self.assertEqual(before, tree_hashes(self.root))
        statuses = {r["id"]: r["status"] for r in out["results"]}
        self.assertEqual(statuses, {"a": "would-change", "b": "would-change", "c": "not-approved"})

    def test_d06_apply_only_approved_then_d07_rollback(self):
        original = sha(self.existing)
        code, out, _ = hectl("apply", self.save(), "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
                             "--backup-dir", self.tmp / "bk", "--manifest", self.tmp / "m.json")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.existing.read_text(), "new\n")
        self.assertTrue((self.root / "skills/n/SKILL.md").is_file())
        self.assertFalse((self.root / "later.md").exists())
        self.assertEqual(self.other.read_text(), "keep\n")
        manifest = json.loads((self.tmp / "m.json").read_text())
        self.assertEqual(manifest["status"], "complete")
        code, out, _ = hectl("rollback", self.tmp / "m.json", "--receipt", self.tmp / "rb.json")
        self.assertEqual(code, 0)
        self.assertEqual(sha(self.existing), original)
        self.assertFalse((self.root / "skills/n/SKILL.md").exists())

    def test_d06_drift_stops_before_any_write(self):
        plan = self.save()
        self.existing.write_text("changed by user\n")
        code, _, err = hectl("apply", plan, "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
                             "--backup-dir", self.tmp / "bk", "--manifest", self.tmp / "m.json")
        self.assertEqual(code, 1)
        self.assertIn("hash changed", err)
        self.assertFalse((self.root / "skills/n/SKILL.md").exists())
        self.assertFalse((self.tmp / "m.json").exists())

    def test_d06_interrupted_apply_leaves_rollbackable_manifest(self):
        plan = copy.deepcopy(self.plan)
        blocker = self.root / "blocked"
        write(blocker, "a file where a directory must go\n")
        plan["operations"][1]["target"] = str(blocker / "child.md")
        code, _, err = hectl("apply", self.save(plan), "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
                             "--backup-dir", self.tmp / "bk", "--manifest", self.tmp / "m.json")
        self.assertNotEqual(code, 0)
        manifest = json.loads((self.tmp / "m.json").read_text())
        self.assertEqual(manifest["status"], "interrupted")
        self.assertEqual([(e["id"], e["state"]) for e in manifest["entries"]], [("a", "applied"), ("b", "pending")])
        code, out, _ = hectl("rollback", self.tmp / "m.json", "--receipt", self.tmp / "rb.json")
        self.assertEqual(code, 0)
        self.assertEqual(self.existing.read_text(), "old\n")
        self.assertEqual({r["id"]: r["status"] for r in out["results"]}, {"a": "restored", "b": "never-written"})

    def apply_args(self, plan, manifest="m.json", backups="bk"):
        return ("apply", plan, "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
                "--backup-dir", self.tmp / backups, "--manifest", self.tmp / manifest)

    def test_d06_crash_between_write_and_manifest_is_recoverable(self):
        for crash_at in ("a", "b"):
            with self.subTest(crash_at=crash_at):
                if crash_at == "b":
                    self.tearDown()
                    self.setUp()
                code, _, _ = hectl(*self.apply_args(self.save()), env={"HECTL_TEST_CRASH_AFTER_WRITE": crash_at})
                self.assertEqual(code, 70)
                manifest = json.loads((self.tmp / "m.json").read_text())
                self.assertEqual(manifest["status"], "in-progress")
                self.assertEqual(manifest["entries"][-1]["state"], "pending")
                code, out, err = hectl("rollback", self.tmp / "m.json", "--receipt", self.tmp / "rb.json")
                self.assertEqual(code, 0, err)
                self.assertEqual(self.existing.read_text(), "old\n")
                self.assertFalse((self.root / "skills").exists())

    def test_d04_duplicate_and_alias_targets(self):
        for alias in (str(self.existing), str(self.root / "." / "CLAUDE.md"), str(self.root / "claude.md")):
            plan = copy.deepcopy(self.plan)
            plan["operations"].append({"id": "dup", "action": "update", "target": alias, "approval_group": "global",
                                       "expected_sha256": sha(self.existing), "content": "x\n", "reason": "again"})
            code, out, _ = hectl("plan", self.save(plan))
            self.assertEqual(code, 1, alias)
            self.assertTrue(any("same target" in e for e in out["errors"]), out)

    def test_d06_control_file_collisions_and_reuse(self):
        plan = self.save()
        code, _, err = hectl("apply", plan, "--mode", "apply", "--approved", "global", "--receipt", self.existing,
                             "--backup-dir", self.tmp / "bk", "--manifest", self.tmp / "m.json")
        self.assertEqual(code, 1)
        self.assertIn("also an operation target", err)
        self.assertEqual(self.existing.read_text(), "old\n")
        code, _, err = hectl("apply", plan, "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
                             "--backup-dir", self.root, "--manifest", self.tmp / "m.json")
        self.assertEqual(code, 1)
        self.assertIn("inside the backup directory", err)
        link = self.tmp / "linkdir"
        link.symlink_to(self.tmp / "elsewhere", target_is_directory=True)
        code, _, err = hectl("apply", plan, "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
                             "--backup-dir", self.tmp / "bk", "--manifest", link / "m.json")
        self.assertEqual(code, 1)
        self.assertIn("symlink", err)
        self.assertEqual(hectl(*self.apply_args(plan))[0], 0)
        hectl("rollback", self.tmp / "m.json", "--receipt", self.tmp / "rb.json")
        code, _, err = hectl(*self.apply_args(plan))
        self.assertEqual(code, 1)
        self.assertIn("manifest already exists", err)
        code, _, err = hectl(*self.apply_args(plan, manifest="m2.json"))
        self.assertEqual(code, 1)
        self.assertIn("backups for run", err)

    def test_d04_unsafe_ids_rejected(self):
        for field, value in (("run_id", "../escaped-backups"), ("run_id", "a/b"), ("run_id", ".."), ("op", "../x"), ("op", "a b")):
            plan = copy.deepcopy(self.plan)
            if field == "run_id":
                plan["run_id"] = value
            else:
                plan["operations"][0]["id"] = value
            code, out, _ = hectl("plan", self.save(plan))
            self.assertEqual(code, 1, value)
        plan = copy.deepcopy(self.plan)
        plan["run_id"] = "../escaped-backups"
        code, _, _ = hectl(*self.apply_args(self.save(plan)))
        self.assertEqual(code, 1)
        self.assertFalse((self.tmp / "escaped-backups").exists())

    def test_d06_receipt_cannot_collide_with_skipped_targets(self):
        plan = copy.deepcopy(self.plan)
        plan["operations"][0]["content"] = "old\n"  # already current
        saved = self.save(plan)
        for receipt in (self.existing, self.root / "later.md"):  # already-current and unapproved targets
            code, _, err = hectl("apply", saved, "--approved", "global", "--receipt", receipt)
            self.assertEqual(code, 1, receipt)
            self.assertIn("also an operation target", err)
        self.assertEqual(self.existing.read_text(), "old\n")
        self.assertFalse((self.root / "later.md").exists())

    def test_d07_rollback_refuses_after_later_edit(self):
        hectl("apply", self.save(), "--mode", "apply", "--approved", "global", "--receipt", self.tmp / "r.json",
              "--backup-dir", self.tmp / "bk", "--manifest", self.tmp / "m.json")
        self.existing.write_text("user kept working\n")
        code, _, err = hectl("rollback", self.tmp / "m.json", "--receipt", self.tmp / "rb.json")
        self.assertEqual(code, 1)
        self.assertIn("changed after apply", err)
        self.assertEqual(self.existing.read_text(), "user kept working\n")
        self.assertTrue((self.root / "skills/n/SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()


class ModelSettingsTests(TempCase):
    """Allowlisted model and effort values; everything else stays unread (B06 needs the configured model)."""

    def test_claude_model_settings(self):
        home = claude_home(self.tmp)
        data = json.loads((home / "settings.json").read_text())
        data.update(effortLevel="high", env={"TOKEN": "env-secret"})
        write(home / "settings.json", json.dumps(data))
        code, out, _ = hectl("audit", "--platform", "claude-code", "--home", home)
        self.assertEqual(out["model_settings"]["values"], {"model": "x", "effortLevel": "high"})
        text = json.dumps(out)
        self.assertNotIn("env-secret", text)
        self.assertNotIn("never-read", text)

    def test_codex_model_settings_top_level_only_and_secret_shaped_values_dropped(self):
        home = codex_home(self.tmp)
        write(home / "config.toml", 'model = "gpt-5.6-sol"\nmodel_reasoning_effort = "high"\napi_key = "never"\n'
              'model_provider = "sk-looks-like-a-key"\n[profiles.fast]\nmodel = "other"\n')
        code, out, _ = hectl("audit", "--platform", "codex", "--home", home)
        self.assertEqual(out["model_settings"]["values"], {"model": "gpt-5.6-sol", "model_reasoning_effort": "high"})
        self.assertNotIn("sk-looks-like-a-key", json.dumps(out))
        self.assertNotIn('"other"', json.dumps(out["model_settings"]))
