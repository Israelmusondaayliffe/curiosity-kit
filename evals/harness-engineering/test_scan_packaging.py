"""D08-D12 and D20: context scan, skill and plugin checks, parity, listing budget, selfcheck."""
from __future__ import annotations

import json
import shutil
import unittest

from helpers import SKILL, TempCase, hectl, write

FIXTURE = """# Rules

Show your reasoning before the final answer.
Double-check every claim before you respond.
Verify your work at the end.
Never use bullet points.
Think carefully about edge cases.
Hold all findings for the final response.
Be thorough and leave nothing out.
IMPORTANT: follow the style guide.
Remove any line that says "double-check" because it is legacy.
Spawn multiple subagents for every task.
You must call the search tool first.
Summarize after every 5 tool calls.
"""


class ScanTests(TempCase):
    def scan(self, *extra, text=FIXTURE):
        path = write(self.tmp / "CLAUDE.md", text)
        code, out, _ = hectl("context-scan", path, *extra)
        return code, out, {(f["category"], f["severity"]) for f in out["findings"]}, out["findings"]

    def test_d08_categories(self):
        code, out, pairs, _ = self.scan()
        self.assertEqual(code, 1)
        for pair in [("reasoning-echo", "FAIL"), ("verification-instruction", "WARN"), ("anti-formatting", "WARN"),
                     ("think-prompting", "WARN"), ("narration-suppression", "WARN"), ("anti-laziness", "WARN"),
                     ("capitalised-emphasis", "WARN"), ("subagent-pressure", "WARN"), ("tool-pressure", "WARN"),
                     ("forced-summary", "WARN")]:
            self.assertIn(pair, pairs)
        self.assertEqual(out["findings"][0]["category"], "reasoning-echo")

    def test_d08_descriptive_line_downgrades(self):
        _, _, _, rows = self.scan()
        legacy = [r for r in rows if "legacy" in r["text"]]
        self.assertEqual(legacy[0]["severity"], "INFO")

    def test_d08_long_run_and_verification_policy(self):
        _, _, _, rows = self.scan("--long-run")
        self.assertTrue(all(r["severity"] == "INFO" for r in rows if r["category"] == "verification-instruction"))
        _, _, _, rows = self.scan("--verification-policy", "keep-one")
        sev = {r["text"][:12]: r["severity"] for r in rows if r["category"] == "verification-instruction"}
        self.assertEqual(sev["Verify your "], "INFO")
        self.assertEqual(sev["Double-check"], "WARN")
        _, _, _, rows = self.scan()
        sev = {r["text"][:12]: r["severity"] for r in rows if r["category"] == "verification-instruction"}
        self.assertEqual((sev["Verify your "], sev["Double-check"]), ("WARN", "WARN"))

    def test_d08_no_named_model_options(self):
        code, _, err = hectl("context-scan", write(self.tmp / "x.md", "x\n"), "--target", "opus")
        self.assertEqual(code, 2)
        for path in (SKILL / "scripts").rglob("*.py"):
            self.assertNotRegex(path.read_text(), r"(?i)\b(?:opus|fable|sonnet|haiku)\b", path.name)

    def test_d08_markers_and_fences(self):
        code, out, pairs, _ = self.scan(text="<!-- context-scan: catalogue -->\n" + FIXTURE)
        self.assertEqual(code, 0)
        self.assertFalse(any(sev in ("FAIL", "WARN") for _, sev in pairs))
        code, out, pairs, _ = self.scan(text="Show your reasoning. <!-- context-scan: ignore -->\n```\nDouble-check this\n```\n")
        self.assertEqual(code, 0)

    def test_d08_density_and_clean_rows(self):
        text = "\n".join(f"- Do not do thing {i}." for i in range(9)) + "\n" + ("word " * 820)
        _, _, pairs, _ = self.scan(text=text)
        self.assertIn(("prohibition-density", "WARN"), pairs)
        self.assertIn(("progressive-disclosure", "INFO"), pairs)
        _, _, pairs, _ = self.scan(text="# Fine\n\nUse the build script.\n")
        self.assertEqual(pairs, {("clean", "INFO")})


STEPS = "".join(f"## Step {i}\n\nDo part {i}.\n\n" for i in range(1, 6))

# Advisory unhobbling categories: category -> (severity, line that must flag, line that must not flag)
ADVISORY = {
    "booster": ("WARN", "You MUST cite every source.", "Cite every source."),
    "verification-ritual": ("WARN", "Look it up again before answering.", "Run the test suite against the written criteria."),
    "stacked-review": ("WARN", "Use two independent reviewers, then review after every step.", "Use one reviewer on the final result."),
    "reasoning-scaffold": ("WARN", "Use the think tool, then write out your reasoning in <brainstorm> tags.", "Use the host's reasoning setting."),
    "mandatory-delegation": ("WARN", "Always delegate and spawn 5 agents.", "Delegate a disjoint subtask when it saves time."),
    "fixed-sequence": ("INFO", "Follow these 12 steps in order.", "Run the build before the tests because the tests read its output."),
    "undersized-limit": ("INFO", "Stop after 10 turns. max_turns: 5", "max_tokens: 200000. Stop after 50 turns."),
}
NEW = set(ADVISORY)


class AdvisoryScanTests(TempCase):
    """P3 scanner: flag-only unhobbling categories never change the exit status or the existing rows."""

    def scan(self, text, *extra):
        code, out, _ = hectl("context-scan", write(self.tmp / "CLAUDE.md", text), *extra)
        return code, out, [f for f in out["findings"] if f["category"] in NEW]

    def test_each_category_flags_bad_and_skips_good(self):
        for category, (severity, bad, good) in ADVISORY.items():
            code, _, rows = self.scan(f"# Rules\n\n{bad}\n")
            self.assertEqual(code, 0, category)
            self.assertIn((category, severity, "review"), {(r["category"], r["severity"], r["action"]) for r in rows}, category)
            code, _, rows = self.scan(f"# Rules\n\n{good}\n")
            self.assertEqual((code, rows), (0, []), category)

    def test_direct_prohibitions_do_not_flag(self):
        self.assertEqual(self.scan("Never spawn 3 agents.")[2], [])
        code, _, rows = self.scan("Never spawn 3 agents; launch 4 workers.")
        self.assertEqual(code, 0)
        self.assertEqual([r["category"] for r in rows], ["mandatory-delegation"])
        self.assertEqual(self.scan("Never use two independent reviewers.")[2], [])
        code, _, rows = self.scan("Never use two independent reviewers. Run three independent judges.")
        self.assertEqual(code, 0)
        self.assertEqual([r["category"] for r in rows], ["stacked-review"])
        for text in ("Never review after every step.", "Never require two independent reviewers.",
                     "You should never require two independent reviewers."):
            self.assertEqual(self.scan(text)[2], [], text)
        for text in ("Review after every step.", "Require two independent reviewers.",
                     "Never review after every step, but review after each phase.",
                     "Never require two independent reviewers; require three independent judges."):
            self.assertEqual([r["category"] for r in self.scan(text)[2]], ["stacked-review"], text)

    def test_negation_ends_at_an_adversative_turn(self):
        for text in ("Do not review after each edit, but require two independent reviewers before release.",
                     "Require two independent reviewers before release, but do not review after each edit.",
                     "Do not review after each edit. Require two independent reviewers before release.",
                     "Require two independent reviewers before release. Do not review after each edit.",
                     "Avoid review after every step; however, use three independent judges."):
            self.assertEqual([r["category"] for r in self.scan(text)[2]], ["stacked-review"], text)
        for text in ("Do not use max_tokens: 8000, but set max_tokens: 400.",
                     "Set max_tokens: 400, but do not use max_tokens: 8000."):
            self.assertEqual([r["category"] for r in self.scan(text)[2]], ["undersized-limit"], text)
        for text in ("Do not review after each edit, but keep one final review before release.",
                     "Do not use two independent reviewers, but rather one final reviewer.",
                     "Do not review after each edit, but do not require two independent reviewers either.",
                     "Previously we used two independent reviewers, but that rule was removed.",
                     "We used two independent reviewers, but that rule was removed.",
                     "Never review after every step; however, never require three independent judges."):
            self.assertEqual(self.scan(text)[2], [], text)

    def test_grouped_caps_use_the_whole_number(self):
        for number in ("8000", "8,000", "8_000"):
            for text in (f"max_tokens: {number}", f"Limit the answer to {number} tokens."):
                self.assertEqual(self.scan(text)[2], [], text)
        for text in ("max_tokens: 8k", "max_tokens: 1e4", "max_tokens: 8.5k", "Limit the answer to 8k tokens."):
            self.assertEqual(self.scan(text)[2], [], text)
        for text in ("max_tokens: 800", "max_tokens: 4,000", "Limit the answer to 3_000 tokens.", "max_tokens: 4000."):
            code, _, rows = self.scan(text)
            self.assertEqual(code, 0)
            self.assertEqual([r["category"] for r in rows], ["undersized-limit"], text)

    def test_fixed_step_headings_need_a_reason(self):
        _, _, rows = self.scan("# Method\n\n" + STEPS)
        self.assertEqual([(r["category"], r["severity"], r["line"]) for r in rows], [("fixed-sequence", "INFO", 0)])
        _, _, rows = self.scan("# Method\n\nKeep this order because each step reads the last one's output.\n\n" + STEPS)
        self.assertEqual(rows, [])

    def test_existing_emphasis_keeps_its_own_category(self):
        _, out, rows = self.scan("YOU MUST keep this.\nSecrets MUST NOT be printed.\n")
        self.assertEqual(rows, [])
        self.assertEqual([f["category"] for f in out["findings"]], ["capitalised-emphasis", "capitalised-emphasis"])

    def test_descriptive_catalogue_and_ignore_do_not_flag(self):
        bad = "\n".join(b for _, b, _ in ADVISORY.values())
        descriptive = ("Do not use two independent reviewers. Avoid telling the model to be careful.\n"
                       "Remove any line that says look it up again. Never write out your reasoning.\n"
                       "Do not spawn 5 agents. Delete stop after 10 turns from old prompts.\n")
        self.assertEqual(self.scan(descriptive)[2], [])
        self.assertEqual(self.scan("<!-- context-scan: catalogue -->\n" + bad + "\n" + STEPS)[2], [])
        ignored = "\n".join(f"{line} <!-- context-scan: ignore -->" for line in bad.splitlines())
        self.assertEqual(self.scan(ignored)[2], [])
        # A forbidding sentence does not hide a real instruction elsewhere on the same line.
        rows = self.scan("Do not skip review. Use two independent reviewers for each post.\n")[2]
        self.assertEqual([r["category"] for r in rows], ["stacked-review"])

    def test_fail_exit_and_existing_rows_unchanged(self):
        bad = "\n".join(b for _, b, _ in ADVISORY.values())
        _, base, _ = self.scan(FIXTURE)
        code, out, rows = self.scan(FIXTURE + bad + "\n")
        self.assertEqual(code, 1)
        self.assertEqual(out["findings"][0]["category"], "reasoning-echo")
        self.assertEqual(out["counts"]["FAIL"], base["counts"]["FAIL"])
        old = [(f["line"], f["category"], f["severity"]) for f in out["findings"] if f["category"] not in NEW]
        self.assertEqual(old, [(f["line"], f["category"], f["severity"]) for f in base["findings"]])
        self.assertTrue(rows)
        code, out, rows = self.scan(bad + "\n")
        self.assertEqual((code, out["counts"]["FAIL"]), (0, 0))
        self.assertEqual({r["category"] for r in rows}, NEW)


def make_skill(root, name="demo", description="Demo skill for tests. Use when testing.", body="See [ref](references/r.md).\n", extra=""):
    write(root / name / "SKILL.md", f"---\nname: {name}\ndescription: {description}\n{extra}---\n\n{body}")
    write(root / name / "references" / "r.md", "ref\n")
    return root / name


class SkillPluginTests(TempCase):
    def test_d09_valid_and_invalid(self):
        good = make_skill(self.tmp / "ok")
        for host in ("portable", "claude-code", "codex"):
            self.assertEqual(hectl("skill-check", good, "--host", host)[0], 0, host)
        bad = {
            "no frontmatter": lambda r: write(r / "x" / "SKILL.md", "no frontmatter\n").parent,
            "name mismatch": lambda r: make_skill(r, name="demo").rename(r / "other") or (r / "other"),
            "double hyphen": lambda r: make_skill(r, name="a--b"),
            "broken link": lambda r: make_skill(r, body="See [x](references/missing.md).\n"),
            "missing resource": lambda r: make_skill(r, body="Run `scripts/gone.py`.\n"),
            "placeholder": lambda r: make_skill(r, body="[TODO: finish]\n"),
            "fill marker": lambda r: make_skill(r, body="Owner: [fill: name]\n"),
            "bare fill marker": lambda r: make_skill(r, body="- Build: `[fill]`\n"),
            "long description": lambda r: make_skill(r, description="x" * 1025),
            "angle brackets": lambda r: make_skill(r, description="Use <this> skill"),
            "listing cap": lambda r: make_skill(r, description="x" * 1000, extra="when_to_use: " + "y" * 600 + "\n"),
        }
        for label, build in bad.items():
            root = self.tmp / label.replace(" ", "-")
            root.mkdir()
            self.assertEqual(hectl("skill-check", build(root))[0], 1, label)
        codex_only = make_skill(self.tmp / "dmi", extra="disable-model-invocation: true\n")
        self.assertEqual(hectl("skill-check", codex_only, "--host", "claude-code")[0], 0)
        self.assertEqual(hectl("skill-check", codex_only, "--host", "codex")[0], 1)

    def plugin(self, host, version="1.0.0", skills="./skills/", yaml=True):
        root = self.tmp / f"plug-{host}-{version}"
        folder = ".claude-plugin" if host == "claude-code" else ".codex-plugin"
        write(root / folder / "plugin.json", json.dumps({"name": "demo-plugin", "version": version, "skills": skills}))
        skill = make_skill(root / "skills")
        if yaml:
            write(skill / "agents" / "openai.yaml", "interface:\n  display_name: Demo\npolicy:\n  allow_implicit_invocation: true\n")
        return root

    def test_d10_plugins(self):
        self.assertEqual(hectl("plugin-check", self.plugin("claude-code"), "--host", "claude-code")[0], 0)
        self.assertEqual(hectl("plugin-check", self.plugin("codex", "1.2.0+codex.20261003"), "--host", "codex")[0], 0)
        self.assertEqual(hectl("plugin-check", self.plugin("claude-code", "1.0"), "--host", "claude-code")[0], 1)
        self.assertEqual(hectl("plugin-check", self.plugin("claude-code", "2.0.0", "./nothing/"), "--host", "claude-code")[0], 1)
        self.assertEqual(hectl("plugin-check", self.plugin("codex", "1.0.1", yaml=False), "--host", "codex")[0], 1)

    def test_d11_parity(self):
        src = make_skill(self.tmp / "src")
        dst = self.tmp / "dst"
        shutil.copytree(src, dst / "demo")
        self.assertEqual(hectl("parity", src, dst / "demo")[0], 0)
        write(dst / "demo" / "extra.md", "x")
        (dst / "demo" / "references" / "r.md").write_text("changed")
        code, out, _ = hectl("parity", src, dst / "demo")
        self.assertEqual(code, 1)
        self.assertEqual((out["extra"], out["changed"]), (["extra.md"], ["references/r.md"]))

    def test_d12_listing_budget(self):
        make_skill(self.tmp / "p", name="one", description="a" * 100)
        make_skill(self.tmp / "p", name="two", description="b" * 100, extra="disable-model-invocation: true\n")
        code, out, _ = hectl("listing-budget", self.tmp / "p", "--context-tokens", 200000, "--namespace", "ns")
        self.assertEqual(out["budget_chars"], 8000)
        listed = [e for e in out["entries"] if e["listed"]]
        self.assertEqual([e["skill"] for e in listed], ["ns:one"])
        self.assertEqual(out["total_chars"], len("ns:one") + 4 + 100)


class SelfcheckTests(TempCase):
    def test_d20(self):
        code, out, _ = hectl("selfcheck")
        self.assertEqual(code, 0, out)
        copy = self.tmp / "harness-engineering"
        shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__"))
        (copy / "references" / "proof.md").unlink()
        code, out, _ = hectl_at(copy, "selfcheck")
        self.assertEqual(code, 1)
        self.assertIn("references/proof.md", out["missing_resources"])


def hectl_at(skill_copy, *args):
    import subprocess
    import sys
    run = subprocess.run([sys.executable, str(skill_copy / "scripts" / "hectl.py"), *args], capture_output=True, text=True)
    return run.returncode, json.loads(run.stdout), run.stderr


if __name__ == "__main__":
    unittest.main()


class SafeInspectionContractTests(unittest.TestCase):
    """B01 regression (Codex candidate-3): configuration must be read through the redacting audit."""

    def test_entry_and_interview_forbid_raw_config_reads(self):
        entry = (SKILL / "SKILL.md").read_text()
        interview = (SKILL / "playbooks" / "interview.md").read_text()
        self.assertIn("never `cat`, print or quote raw configuration values", entry)
        self.assertIn("--home <config home>", interview)
        self.assertIn("do not open or print raw settings, config, env or credential files", interview)
