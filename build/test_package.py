"""Focused provenance and existing package-validator regression checks."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile
from unittest.mock import patch

import package


class ProvenanceTests(unittest.TestCase):
    def test_failed_status_is_unknown(self):
        replies = [subprocess.CompletedProcess([], 0, "abc123\n", ""),
                   subprocess.CompletedProcess([], 128, "", "status failed")]
        with patch.object(package.subprocess, "run", side_effect=replies):
            self.assertEqual(package.source_provenance(Path("unused")), ("abc123", None))

    def test_clean_and_dirty_status(self):
        for output, expected in [("", False), (" M example\n", True)]:
            replies = [subprocess.CompletedProcess([], 0, "abc123\n", ""),
                       subprocess.CompletedProcess([], 0, output, "")]
            with self.subTest(output=output), patch.object(package.subprocess, "run", side_effect=replies):
                self.assertEqual(package.source_provenance(Path("unused")), ("abc123", expected))

    def test_missing_git_is_unknown(self):
        with patch.object(package.subprocess, "run", side_effect=FileNotFoundError):
            self.assertEqual(package.source_provenance(Path("unused")), (None, None))

    def test_first_read_preserves_index_and_local_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)
            env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)

            def git(*args):
                return subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull,
                                       "-c", "user.name=Package Test", "-c", "user.email=test@example.invalid",
                                       "-C", str(repo), *args], check=True, capture_output=True, env=env)

            git("-c", "init.templateDir=", "init")
            tracked = repo / "tracked.txt"
            tracked.write_text("base\n")
            git("add", "tracked.txt")
            git("commit", "-m", "fixture")
            tracked.write_text("staged\n")
            git("add", "tracked.txt")
            tracked.write_text("unstaged\n")
            (repo / "untracked.txt").write_text("untracked\n")
            monitor = repo / "monitor.sh"
            monitor.write_text('#!/bin/sh\ntouch "' + str(repo / "monitor-ran") + '"\n')
            monitor.chmod(0o755)
            git("config", "core.fsmonitor", str(monitor))
            git("config", "core.untrackedCache", "true")
            before = {str(p.relative_to(repo)): p.read_bytes()
                      for p in repo.rglob("*") if p.is_file()}
            expected_revision = git("rev-parse", "HEAD").stdout.decode().strip()
            with patch.dict(os.environ, env):
                revision, dirty = package.source_provenance(repo)
            after = {str(p.relative_to(repo)): p.read_bytes()
                     for p in repo.rglob("*") if p.is_file()}
            self.assertEqual((revision, dirty), (expected_revision, True))
            self.assertEqual(before, after, "Git provenance changed fixture files, index or HEAD")
            self.assertFalse((repo / "monitor-ran").exists())


class PackageGateTests(unittest.TestCase):
    def test_downloads_match_committed_host_packages(self):
        for host, label in (("codex", "chatgpt"), ("claude-code", "claude")):
            root = package.REPO / "plugins" / host / "curiosity-kit"
            expected = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
                        if p.is_file() and not package.IGNORE(p.parent, [p.name])
                        and "__pycache__" not in p.parts}
            with self.subTest(host=host), zipfile.ZipFile(
                package.REPO / "downloads" / f"curiosity-kit-{label}.zip"
            ) as archive:
                self.assertCountEqual(archive.namelist(), expected.keys())
                for name, path in expected.items():
                    self.assertEqual(archive.read(name), path.read_bytes(), name)

    def test_downloads_are_reproducible_from_committed_host_packages(self):
        with tempfile.TemporaryDirectory() as temp:
            for host, name in package.ARCHIVES.items():
                rebuilt = Path(temp) / name
                package.write_archive(package.REPO / "plugins" / host / "curiosity-kit", rebuilt)
                with self.subTest(host=host):
                    self.assertEqual(rebuilt.read_bytes(), (package.REPO / "downloads" / name).read_bytes(),
                                     f"rebuild downloads/{name} with build/package.py --zips downloads")

    def test_public_only_exclusions_stay_out_of_source(self):
        # Excluded for unverified redistribution rights (READINESS "Asset and host limits"); a sync must not restore them.
        skills = package.REPO / "skills"
        visual = skills / "visual-production-studio"
        for path in (visual / "video" / "seedance-optimizer",
                     visual / "image" / "references" / "shared" / "verbatim-prompt-library.md",
                     visual / "video" / "builder" / "assets" / "seedance-25-templates.md"):
            with self.subTest(path=str(path.relative_to(package.REPO))):
                self.assertFalse(path.exists())
        catalog = visual / "image" / "references" / "shared" / "patterns" / "brand-design-catalog.md"
        self.assertNotIn("[VERBATIM]", catalog.read_text(encoding="utf-8"))
        # The excluded nine-template collection must not return under another name.
        excluded = {"34dc9401ca83c14664a0f2744330261344e3c70b6a1217302e5b8914635eedf9"}
        for path in skills.rglob("*.md"):
            with self.subTest(path=str(path.relative_to(package.REPO))):
                self.assertNotIn(hashlib.sha256(path.read_bytes()).hexdigest(), excluded)
        for pattern in ("*.mp3", "Virgil*", "LXGW*"):
            with self.subTest(pattern=pattern):
                self.assertEqual([str(p.relative_to(skills)) for p in skills.rglob(pattern)], [])

    def test_existing_validator_controls_build_exit_status(self):
        with tempfile.TemporaryDirectory() as temp:
            repo, entry, valid = fixture_source(Path(temp))
            for body, expected in [(valid, 0), (valid + "[Required](references/missing.md)\n", 1)]:
                entry.write_text(body)
                out = Path(temp) / ("valid" if expected == 0 else "invalid")
                self.assertEqual(build_fixture(repo, out), expected)
                report = json.loads((out / "build-manifest.json").read_text())
                self.assertEqual(len(report["packages"]), 4)
                self.assertEqual({p["host"] for p in report["packages"]}, set(package.HOSTS))
                self.assertTrue(all(p["ok"] == (expected == 0) for p in report["packages"]))

    def test_source_codex_metadata_must_match_generated(self):
        with tempfile.TemporaryDirectory() as temp:
            repo, _, _ = fixture_source(Path(temp))
            source = repo / "skills" / "sample" / "agents" / "openai.yaml"
            source.parent.mkdir()
            source.write_text("interface:\n  display_name: \"Stale\"\n")
            with self.assertRaisesRegex(SystemExit, "differs from adapters/codex/skill-metadata.json"):
                build_fixture(repo, Path(temp) / "stale")
            source.write_text(package.openai_yaml(SAMPLE_METADATA))
            self.assertEqual(build_fixture(repo, Path(temp) / "matching"), 0)

    def test_declared_hook_script_must_exist_in_its_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            repo, _, _ = fixture_source(Path(temp))
            command = 'python3 "${CLAUDE_PLUGIN_ROOT}/skills/sample/scripts/remind.py" start'
            (repo / "adapters" / "claude-code" / "hooks.json").write_text(json.dumps({"sample": {
                "SessionStart": [{"hooks": [{"type": "command", "command": command}]}]}}))
            with self.assertRaisesRegex(SystemExit, "skills/sample/scripts/remind.py is missing"):
                build_fixture(repo, Path(temp) / "missing")
            script = repo / "skills" / "sample" / "scripts" / "remind.py"
            script.parent.mkdir()
            script.write_text("print('ok')\n")
            out = Path(temp) / "present"
            self.assertEqual(build_fixture(repo, out), 0)
            hooks = json.loads((out / "claude-code" / "curiosity-kit" / "hooks" / "hooks.json").read_text())
            self.assertEqual(hooks["hooks"]["SessionStart"][0]["hooks"][0]["command"], command)

    def test_declared_hook_script_must_resolve_inside_its_skill(self):
        # An existing file outside the declaring skill; the builder must reject it without running anything.
        with tempfile.TemporaryDirectory() as temp:
            repo, _, _ = fixture_source(Path(temp))
            command = 'python3 "${CLAUDE_PLUGIN_ROOT}/skills/sample/../../LICENSE" start'
            (repo / "adapters" / "claude-code" / "hooks.json").write_text(json.dumps({"sample": {
                "SessionStart": [{"hooks": [{"type": "command", "command": command}]}]}}))
            (repo / "skills" / "sample" / "scripts").mkdir()
            out = Path(temp) / "outside"
            with patch.object(package.subprocess, "run") as run, \
                 self.assertRaisesRegex(SystemExit, "resolves outside skills/sample/"):
                build_fixture(repo, out)
            run.assert_not_called()
            self.assertFalse((out / "claude-code" / "curiosity-kit" / "hooks" / "hooks.json").exists())


SAMPLE_METADATA = {"display_name": "Sample", "short_description": "A fixture",
                   "default_prompt": "Use sample", "allow_implicit_invocation": True}


def fixture_source(root):
    """Write a one-skill source tree; return (repo, SKILL.md path, valid SKILL.md text)."""
    repo = root / "source"
    for host in package.HOSTS:
        adapter = repo / "adapters" / host
        adapter.mkdir(parents=True)
        (adapter / "plugin.json").write_text(json.dumps({
            "name": "curiosity-kit", "version": "0.1.0", "skills": "./skills/"}))
    (repo / "adapters" / "codex" / "skill-metadata.json").write_text(json.dumps({"sample": SAMPLE_METADATA}))
    (repo / "LICENSE").write_text("Fixture license\n")
    skill = repo / "skills" / "sample"
    skill.mkdir(parents=True)
    entry = skill / "SKILL.md"
    valid = "---\nname: sample\ndescription: A fixture for package validation.\n---\n\nRead this method.\n"
    entry.write_text(valid)
    return repo, entry, valid


def build_fixture(repo, out):
    with patch.object(package, "REPO", repo), patch.object(package, "source_provenance", return_value=(None, None)), \
         patch("sys.argv", ["package.py", "--out", str(out)]), patch("builtins.print"):
        return package.main()


if __name__ == "__main__":
    unittest.main()
