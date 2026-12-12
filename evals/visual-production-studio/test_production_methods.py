#!/usr/bin/env python3
"""Dev-only public-fixture tests for visual-production-studio/production methods.

Exercises real Node CLI entrypoints (website-to-video/scripts/w2h-verify.mjs and
media-use/scripts/resolve.mjs) and checks doc/contract consistency without network,
external providers, private files, or host modifications.

Set VISUAL_PRODUCTION_SKILL to an emitted package's skills/visual-production-studio
directory to verify a built package instead of the source tree.
"""
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SKILL = Path(
    os.environ.get("VISUAL_PRODUCTION_SKILL")
    or (REPO / "skills" / "visual-production-studio")
).resolve()
PRODUCTION = SKILL / "production"
W2V = PRODUCTION / "website-to-video"
W2V_VERIFY = W2V / "scripts" / "w2h-verify.mjs"
MEDIA_USE = PRODUCTION / "media-use"
MEDIA_RESOLVE = MEDIA_USE / "scripts" / "resolve.mjs"


def make_png(rgb=(20, 40, 80)):
    """Return a valid synthetic 1x1 RGB PNG byte string."""
    def chunk(kind, data):
        return (
            struct.pack(">I", len(data))
            + kind
            + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        )

    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    idat = zlib.compress(b"\x00" + bytes(rgb))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def make_wav_silence(duration_samples=800, sample_rate=8000):
    """Return a valid tiny synthetic PCM WAV clip."""
    data_size = duration_samples * 2
    header = struct.pack(
        "<4sI4s4sIHHIIHH4sI",
        b"RIFF",
        36 + data_size,
        b"WAVE",
        b"fmt ",
        16,
        1,
        1,
        sample_rate,
        sample_rate * 2,
        2,
        16,
        b"data",
        data_size,
    )
    return header + (b"\x00\x00" * duration_samples)


def run_node(script, args, cwd=None, env=None):
    return subprocess.run(
        ["node", str(script), *args],
        cwd=str(cwd) if cwd else None,
        env=env,
        capture_output=True,
        text=True,
    )


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_bytes(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def build_nested_w2v_fixture(root, *, include_mp4=False, sfx_drift=0.0, headline_px=96,
                             timeline_last_t=4.2, use_brand_visual=True,
                             storyboard_dur=5.0, shader_name=None,
                             include_runtime_caps=False, supported_shaders=None):
    """Build a synthetic website-to-video nested project fixture."""
    write_bytes(root / "capture" / "assets" / "hero-product.png", make_png((10, 60, 120)))
    write_text(root / "capture" / "assets" / "logo.svg", "<svg viewBox='0 0 10 10'></svg>\n")
    write_bytes(root / "sfx" / "chime.wav", make_wav_silence())

    write_text(root / "DESIGN.md", "# Brand Sheet\n- Primary: #0B1020\n- Accent: #4F46E5\n")
    write_text(root / "SCRIPT.md", "Build faster with real product proof.\n")

    sb_lines = [
        "# Storyboard",
        f"| B1 — Hero | 0.00 – {storyboard_dur:.2f}s | Hook |",
        "- SFX: `sfx/chime.wav` at 1.0s, volume 0.35",
    ]
    if shader_name:
        sb_lines.append(f"- Transition: `{shader_name}`")
    write_text(root / "STORYBOARD.md", "\n".join(sb_lines) + "\n")

    manifest = {
        "schema": 1,
        "architecture": "nested",
        "beats": [{"id": "beat-1-hero", "file": "compositions/beat-1-hero.html", "start": 0, "duration": 5.0}],
        "sfx": [{"file": "sfx/chime.wav", "start": 1.0, "duration": 0.1, "volume": 0.35}],
        "transitions": [{"time": 4.5, "shader": shader_name, "duration": 0.5}] if shader_name else [],
    }
    write_text(root / "video-manifest.json", json.dumps(manifest, indent=2) + "\n")

    if include_runtime_caps:
        write_text(
            root / "runtime-capabilities.json",
            json.dumps({"version": "1.0.0-synthetic", "supportedShaders": supported_shaders or []}, indent=2) + "\n",
        )

    asset_img = (
        '<img src="capture/assets/hero-product.png" alt="Synthetic hero">'
        if use_brand_visual
        else '<img src="capture/assets/logo.svg" alt="Logo only">'
    )
    beat_html = f"""<template>
  <style>
    .headline {{ font-size: {headline_px}px; color: #FFFFFF; }}
  </style>
  <div id="beat-1-hero" data-composition-id="beat-1-hero" data-width="1920" data-height="1080">
    {asset_img}
    <h1 class="headline">Synthetic Brand Proof</h1>
  </div>
  <script>
    (function () {{
      var tl = gsap.timeline({{ paused: true }});
      tl.fromTo(".headline", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.6 }}, 0.2);
      tl.to(".headline", {{ y: -12, duration: 0.5 }}, {timeline_last_t});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["beat-1-hero"] = tl;
    }})();
  </script>
</template>
"""
    write_text(root / "compositions" / "beat-1-hero.html", beat_html)

    shader_script = ""
    if shader_name:
        shader_script = f'<script>HyperShader.init({{ transitions: [{{ time: 4.5, shader: "{shader_name}" }}] }});</script>'

    index_html = f"""<!doctype html>
<div id="root" data-composition-id="main" data-start="0" data-duration="5" data-width="1920" data-height="1080">
  <div id="beat-1-hero" class="scene" data-composition-id="beat-1-hero" data-composition-src="compositions/beat-1-hero.html" data-start="0" data-duration="5" data-track-index="1"></div>
  <audio id="sfx-chime" data-start="{1.0 + sfx_drift:.2f}" data-duration="0.1" data-volume="0.35" src="sfx/chime.wav"></audio>
</div>
{shader_script}
"""
    write_text(root / "index.html", index_html)

    if include_mp4:
        write_bytes(root / "renders" / "synthetic-preview.mp4", b"synthetic-mp4-placeholder")


def build_stacked_w2v_fixture(root):
    """Build a synthetic website-to-video stacked-architecture project fixture."""
    write_bytes(root / "capture" / "assets" / "hero-scene.png", make_png((40, 80, 120)))
    write_text(root / "DESIGN.md", "# Brand Sheet\n")
    write_text(root / "SCRIPT.md", "Fast stacked cut.\n")
    write_text(root / "STORYBOARD.md", "| B1 — Hook | 0.00 – 2.00s | Fast billboard |\n")
    manifest = {
        "schema": 1,
        "architecture": "stacked",
        "beats": [{"id": "beat-1-hook", "file": "index.html", "start": 0, "duration": 2.0}],
        "sfx": [],
        "transitions": [],
    }
    write_text(root / "video-manifest.json", json.dumps(manifest, indent=2) + "\n")
    index_html = """<!doctype html>
<div id="root" data-composition-id="main" data-start="0" data-duration="2" data-width="1920" data-height="1080">
  <div id="beat-1-hook" class="beat" data-start="0" data-duration="2">
    <style>.h { font-size: 96px; }</style>
    <img src="capture/assets/hero-scene.png" alt="Hero">
    <h1 class="h">Fast Cut</h1>
  </div>
</div>
"""
    write_text(root / "index.html", index_html)


class WebsiteToVideoVerifyTests(unittest.TestCase):
    def test_node_syntax_of_updated_scripts(self):
        for script in (
            W2V_VERIFY,
            MEDIA_RESOLVE,
            MEDIA_USE / "scripts" / "lib" / "manifest.mjs",
            MEDIA_USE / "scripts" / "lib" / "adopt.mjs",
            MEDIA_USE / "scripts" / "lib" / "cache.mjs",
        ):
            with self.subTest(script=str(script.relative_to(PRODUCTION))):
                proc = subprocess.run(["node", "--check", str(script)], capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_usage_exit_2_and_help_exit_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            help_proc = run_node(W2V_VERIFY, ["--help"], cwd=tmp)
            self.assertEqual(help_proc.returncode, 0)
            self.assertIn("3 = incomplete", help_proc.stdout)

            missing_arg = run_node(W2V_VERIFY, [], cwd=tmp)
            self.assertEqual(missing_arg.returncode, 2)

            bad_flag = run_node(W2V_VERIFY, ["--bogus", tmp], cwd=tmp)
            self.assertEqual(bad_flag.returncode, 2)

            extra_arg = run_node(W2V_VERIFY, [tmp, "extra"], cwd=tmp)
            self.assertEqual(extra_arg.returncode, 2)

            missing_dir = run_node(W2V_VERIFY, [str(Path(tmp) / "does-not-exist")], cwd=tmp)
            self.assertEqual(missing_dir.returncode, 2)

            file_path = Path(tmp) / "not-a-dir.txt"
            write_text(file_path, "hi\n")
            not_dir = run_node(W2V_VERIFY, [str(file_path)], cwd=tmp)
            self.assertEqual(not_dir.returncode, 2)

    def test_deep_installation_without_home_access(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            deep_method = (
                tmp_path
                / "a/b/c/d/e/f/g/h/i/j/k/l/m"
                / "skills/visual-production-studio/production/website-to-video"
            )
            shutil.copytree(W2V, deep_method)
            project = tmp_path / "project"
            build_nested_w2v_fixture(project, include_mp4=True)
            other_cwd = tmp_path / "unrelated-cwd"
            other_cwd.mkdir()

            env = dict(os.environ, HOME=str(tmp_path / "nonexistent-home"))
            proc = run_node(
                deep_method / "scripts" / "w2h-verify.mjs",
                ["--json", str(project)],
                cwd=other_cwd,
                env=env,
            )
            self.assertEqual(proc.returncode, 3, proc.stdout + proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["exitCode"], 3)
            self.assertEqual(payload["summary"]["fail"], 0)
            self.assertEqual(payload["summary"]["unrun"], 1)
            by_name = {r["name"]: r for r in payload["results"]}
            self.assertEqual(by_name["Motion/audio review"]["status"], "UNRUN")
            self.assertEqual(by_name["Rendered MP4"]["status"], "INFO")
            self.assertIn("Unprobed artifact only", by_name["Rendered MP4"]["detail"])

    def test_clean_static_run_exits_3_and_text_summary_agrees(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "nested-ok"
            build_nested_w2v_fixture(project, include_mp4=True)
            proc = run_node(W2V_VERIFY, [str(project)], cwd=tmp)
            self.assertEqual(proc.returncode, 3, proc.stdout + proc.stderr)
            self.assertIn("0 FAIL", proc.stdout)
            self.assertIn("1 UNRUN", proc.stdout)
            self.assertIn("exit 3", proc.stdout)
            self.assertIn("Static report only (exit 3)", proc.stdout)

    def test_dotted_asset_names_count_and_logo_names_do_not(self):
        cases = [("hero.v2.product.png", "PASS"), ("brand.logo.v2.svg", "FAIL"), ("favicon.32x32.png", "FAIL")]
        for name, expected in cases:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                project = Path(tmp) / "dotted"
                build_nested_w2v_fixture(project)
                (project / "capture" / "assets" / "hero-product.png").rename(project / "capture" / "assets" / name)
                beat = project / "compositions" / "beat-1-hero.html"
                beat.write_text(beat.read_text().replace("hero-product.png", name))
                proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
                by_name = {r["name"]: r for r in json.loads(proc.stdout)["results"]}
                self.assertEqual(by_name["Brand visuals used"]["status"], expected, name)
                self.assertEqual(proc.returncode, 3 if expected == "PASS" else 1, proc.stdout + proc.stderr)

    def test_headline_floor_scales_with_the_root_canvas(self):
        sample = '<div data-composition-id="archived" data-width="3840" data-height="2160"></div>'
        cases = [
            ("1080p", "", None, 60, "FAIL", "1920×1080"),
            ("720p", "", (1280, 720), 60, "PASS", "1280×720"),
            ("preceding-preview", '<div class="preview" data-width="3840" data-height="2160"></div>', (1280, 720), 60, "PASS", "1280×720"),
            ("commented-sample", f"<!-- archived: {sample} -->", (1280, 720), 60, "PASS", "1280×720"),
            ("metadata-sample", f'<script type="application/json">{sample}</script>', (1280, 720), 60, "PASS", "1280×720"),
            ("legacy-fallback", "", "unsized", 60, "FAIL", "assumed"),
        ]
        for label, before, size, px, expected, detail in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                project = Path(tmp) / label
                build_nested_w2v_fixture(project, headline_px=px)
                index = project / "index.html"
                html = index.read_text()
                root = ' data-width="1920" data-height="1080"'
                if size == "unsized":
                    html = html.replace(root, "", 1)
                elif size:
                    html = html.replace(root, f' data-width="{size[0]}" data-height="{size[1]}"', 1)
                index.write_text(html.replace("<!doctype html>\n", "<!doctype html>\n" + before, 1))
                proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
                row = {r["name"]: r for r in json.loads(proc.stdout)["results"]}["Headline font-size"]
                self.assertEqual(row["status"], expected, row)
                self.assertIn(detail, row["detail"])
                self.assertEqual(proc.returncode, 3 if expected == "PASS" else 1, proc.stdout + proc.stderr)

    def test_stacked_architecture_returns_unknown_timeline_and_exit_3(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "stacked-ok"
            build_stacked_w2v_fixture(project)
            proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
            self.assertEqual(proc.returncode, 3, proc.stdout + proc.stderr)
            payload = json.loads(proc.stdout)
            by_name = {r["name"]: r for r in payload["results"]}
            self.assertEqual(by_name["Timeline coverage"]["status"], "UNKNOWN")
            self.assertEqual(by_name["Motion/audio review"]["status"], "UNRUN")
            self.assertEqual(payload["summary"]["fail"], 0)

    def test_negative_failure_cases_exit_1(self):
        cases = [
            ("logo_only", {"use_brand_visual": False}, "Brand visuals used"),
            ("small_headline", {"headline_px": 56}, "Headline font-size"),
            ("low_coverage", {"timeline_last_t": 1.0}, "Timeline coverage"),
            ("sfx_drift", {"sfx_drift": 0.45}, "SFX timestamps"),
            ("duration_drift", {"storyboard_dur": 7.5}, "Beat durations"),
            (
                "unsupported_shader",
                {"shader_name": "cross-warp", "include_runtime_caps": True, "supported_shaders": ["ripple"]},
                "Shader transitions",
            ),
        ]
        for label, kwargs, expected_check in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                project = Path(tmp) / label
                build_nested_w2v_fixture(project, **kwargs)
                proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
                self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
                payload = json.loads(proc.stdout)
                self.assertEqual(payload["exitCode"], 1)
                by_name = {r["name"]: r for r in payload["results"]}
                self.assertEqual(by_name[expected_check]["status"], "FAIL")

    def test_blocked_shader_without_runtime_capabilities_exits_3(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "blocked-shader"
            build_nested_w2v_fixture(project, shader_name="cross-warp", include_runtime_caps=False)
            proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
            self.assertEqual(proc.returncode, 3, proc.stdout + proc.stderr)
            payload = json.loads(proc.stdout)
            by_name = {r["name"]: r for r in payload["results"]}
            self.assertEqual(by_name["Shader transitions"]["status"], "BLOCKED")
            self.assertGreaterEqual(payload["summary"]["blocked"], 1)

    def test_invalid_manifest_exits_1_with_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "bad-manifest"
            build_nested_w2v_fixture(project)
            write_text(
                project / "video-manifest.json",
                json.dumps({"architecture": "nested", "beats": [{"id": "beat-1", "file": "../escape.html", "start": 0, "duration": 2}]}),
            )
            proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["exitCode"], 1)
            by_name = {r["name"]: r for r in payload["results"]}
            self.assertEqual(by_name["Manifest / beats"]["status"], "FAIL")

    def test_silent_samples_and_mp4_never_pass_audiovisual_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "silent-samples"
            build_nested_w2v_fixture(project, include_mp4=True)
            # Even with local snapshots, local descriptions.md, and silent 5fps PNG extracts present,
            # w2h-verify.mjs must keep Motion/audio review UNRUN and exit 3 (never exit 0).
            write_bytes(project / "snapshots" / "frame-00-at-0.0s.png", make_png((15, 25, 35)))
            write_text(
                project / "snapshots" / "descriptions.md",
                "Author: local direct image inspection (no cloud vision provider used).\n"
                "- frame-00-at-0.0s.png: Hero headline visible over dark navy canvas.\n",
            )
            for idx in range(1, 6):
                write_bytes(project / "frames" / f"frame-{idx:04d}.png", make_png((idx * 10, 20, 30)))

            proc = run_node(W2V_VERIFY, [str(project), "--json"], cwd=tmp)
            self.assertEqual(proc.returncode, 3, proc.stdout + proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["exitCode"], 3)
            by_name = {r["name"]: r for r in payload["results"]}
            self.assertEqual(by_name["Motion/audio review"]["status"], "UNRUN")
            self.assertIn("silent frame samples", by_name["Motion/audio review"]["detail"].lower())
            self.assertIn("1.0x visual+audio playback", by_name["Motion/audio review"]["detail"].lower())

            # Without MP4, Rendered MP4 INFO must not endorse Path 2 silent sampling as audiovisual pass
            project_no_mp4 = Path(tmp) / "no-mp4"
            build_nested_w2v_fixture(project_no_mp4, include_mp4=False)
            proc_no_mp4 = run_node(W2V_VERIFY, [str(project_no_mp4), "--json"], cwd=tmp)
            self.assertEqual(proc_no_mp4.returncode, 3, proc_no_mp4.stdout + proc_no_mp4.stderr)
            by_name_no_mp4 = {r["name"]: r for r in json.loads(proc_no_mp4.stdout)["results"]}
            self.assertEqual(by_name_no_mp4["Rendered MP4"]["status"], "INFO")
            self.assertNotIn("Path 2", by_name_no_mp4["Rendered MP4"]["detail"])
            self.assertIn("1.0x visual+audio playback", by_name_no_mp4["Rendered MP4"]["detail"].lower())

    def test_website_to_video_docs_and_exclusions_agree(self):
        for rel in (
            "METHOD.md",
            "DEPENDENCIES.md",
            "references/step-0-capture.md",
            "references/step-1-design.md",
            "references/step-2-brief.md",
            "references/step-3-storyboard.md",
            "references/step-4-vo.md",
            "references/step-5-build.md",
            "references/step-6-validate.md",
            "scripts/w2h-verify.mjs",
        ):
            text = (W2V / rel).read_text(encoding="utf-8")
            with self.subTest(file=rel):
                self.assertNotIn('find "$HOME"', text)
                self.assertNotIn("skills/website-to-video/scripts/w2h-verify.mjs", text)
                self.assertNotIn("/<repo-root>/packages/cli/dist/cli.js", text)
                self.assertNotIn("node <repo-root>/skills/hyperframes/scripts/animation-map.mjs", text)

        step6 = (W2V / "references" / "step-6-validate.md").read_text(encoding="utf-8")
        method = (W2V / "METHOD.md").read_text(encoding="utf-8")
        deps = (W2V / "DEPENDENCIES.md").read_text(encoding="utf-8")
        step0 = (W2V / "references" / "step-0-capture.md").read_text(encoding="utf-8")

        self.assertNotIn("There is no time limit", step6)
        self.assertNotIn("Do NOT render automatically.** Preview is the delivery", step6)
        self.assertNotIn("The script's exit code is 0 (all pass) or 1 (one or more fail)", step6)
        self.assertIn("not a global round count", step6)
        self.assertIn("rather than a global round count", method)
        self.assertIn("run the export when supported", step6)
        self.assertIn("run the export when supported", method)
        self.assertIn("exit `3`", step6)

        # Silent 5fps samples must never count as an audiovisual pass; 1.0x visual+audio playback preserved
        self.assertNotIn("You MUST do ONE of these three paths", step6)
        self.assertNotIn("Path 2: Render a low-res MP4 and read it frame-by-frame", step6)
        self.assertIn("NEVER an audiovisual pass", step6)
        self.assertIn("1.0× visual+audio playback", step6)
        self.assertIn("manual watch-and-listen", step6)
        self.assertIn("NEVER count as an audiovisual pass", method)
        self.assertIn("1.0× visual-plus-audio playback", method)
        self.assertIn("never an audiovisual pass", deps)

        # Approved local image inspection is primary; never require Gemini when local review is available
        self.assertNotIn("quote the WORST frame Gemini described", step6)
        self.assertNotIn("Gemini writes `snapshots/descriptions.md` automatically", step6)
        self.assertNotIn("Fallback if Gemini is genuinely unavailable", step6)
        self.assertNotIn("Gemini's objective written analysis", step6)
        self.assertNotIn("- Gemini description matches", step6)
        self.assertIn("never require Gemini when local inspection is available", step6)
        self.assertIn("explicitly chosen and authorized", step6)
        self.assertIn("never require Gemini", method)
        self.assertIn("never require Gemini", deps)
        self.assertIn("never requires Gemini", step0)

        sfx_dir = W2V / "assets" / "sfx"
        self.assertEqual(list(sfx_dir.glob("*.mp3")), [])
        self.assertTrue((sfx_dir / "CREDITS.md").is_file())
        self.assertTrue((sfx_dir / "RIGHTS-STATUS.json").is_file())
        sfx_manifest = json.loads((sfx_dir / "manifest.json").read_text(encoding="utf-8"))
        self.assertTrue(all(entry["duration"] is None for entry in sfx_manifest.values()))


class MediaUseDeduplicationTests(unittest.TestCase):
    def read_manifest(self, project):
        mf = project / ".media" / "manifest.jsonl"
        if not mf.exists():
            return []
        return [json.loads(line) for line in mf.read_text(encoding="utf-8").splitlines() if line.strip()]

    def test_adopt_and_resolve_retries_do_not_duplicate_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "proj"
            write_bytes(project / "assets" / "hero-banner.png", make_png((11, 22, 33)))

            # 1. First --adopt registers image_001
            p1 = run_node(MEDIA_RESOLVE, ["--adopt", "--project", str(project), "--json"])
            self.assertEqual(p1.returncode, 0, p1.stdout + p1.stderr)
            d1 = json.loads(p1.stdout)
            self.assertEqual(d1["adopted"], 1)
            self.assertEqual(len(self.read_manifest(project)), 1)

            # 2. Second --adopt adds nothing
            p2 = run_node(MEDIA_RESOLVE, ["--adopt", "--project", str(project), "--json"])
            self.assertEqual(p2.returncode, 0, p2.stdout + p2.stderr)
            self.assertEqual(json.loads(p2.stdout)["adopted"], 0)
            self.assertEqual(len(self.read_manifest(project)), 1)

            # 3. resolve with intent matching adopted asset reuses image_001 (no duplicate!)
            p3 = run_node(
                MEDIA_RESOLVE,
                ["--type", "image", "--intent", "hero banner", "--project", str(project), "--json"],
            )
            self.assertEqual(p3.returncode, 0, p3.stdout + p3.stderr)
            d3 = json.loads(p3.stdout)
            self.assertEqual(d3["id"], "image_001")
            self.assertEqual(d3["_source"], "cached")
            self.assertEqual(len(self.read_manifest(project)), 1)

            # 4. Retry resolve with a different matching intent phrase still reuses image_001
            p4 = run_node(
                MEDIA_RESOLVE,
                ["--type", "image", "--intent", "hero", "--project", str(project), "--json"],
            )
            self.assertEqual(p4.returncode, 0, p4.stdout + p4.stderr)
            self.assertEqual(json.loads(p4.stdout)["id"], "image_001")
            self.assertEqual(len(self.read_manifest(project)), 1)

    def test_earlier_records_without_sha_match_by_normalized_path_or_live_sha(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "proj"
            hero_bytes = make_png((77, 88, 99))
            write_bytes(project / "assets" / "hero-banner.png", hero_bytes)
            write_bytes(project / "assets" / "hero-duplicate-bytes.png", hero_bytes)
            write_bytes(project / ".media" / "images" / "image_002.png", make_png((5, 5, 5)))
            write_bytes(project / "assets" / "other-copy.png", make_png((5, 5, 5)))

            # Earlier records:
            # - image_001 uses non-normalized backslash/dot-dot path and NO sha256
            # - image_002 lives in .media/images/ with NO sha256 and identical bytes to assets/other-copy.png
            # - image_999 has an escaping path (must be ignored safely)
            earlier = [
                {"id": "image_001", "type": "image", "path": "./assets\\sub\\..\\hero-banner.png", "source": "existing"},
                {"id": "image_002", "type": "image", "path": ".media/images/image_002.png", "source": "search"},
                {"id": "image_999", "type": "image", "path": "../outside.png", "source": "existing"},
            ]
            write_text(
                project / ".media" / "manifest.jsonl",
                "\n".join(json.dumps(r) for r in earlier) + "\n",
            )

            # --adopt recognizes all three files in assets/ via normalized path or live SHA
            p_adopt = run_node(MEDIA_RESOLVE, ["--adopt", "--project", str(project), "--json"])
            self.assertEqual(p_adopt.returncode, 0, p_adopt.stdout + p_adopt.stderr)
            self.assertEqual(json.loads(p_adopt.stdout)["adopted"], 0)
            self.assertEqual(len(self.read_manifest(project)), 3)

            # resolve on hero-banner reuses image_001 (normalized path match)
            p_norm = run_node(
                MEDIA_RESOLVE,
                ["--type", "image", "--intent", "hero banner", "--project", str(project), "--json"],
            )
            self.assertEqual(p_norm.returncode, 0, p_norm.stdout + p_norm.stderr)
            self.assertEqual(json.loads(p_norm.stdout)["id"], "image_001")

            # resolve on other-copy reuses image_002 (live SHA match against earlier record without sha256)
            p_sha = run_node(
                MEDIA_RESOLVE,
                ["--type", "image", "--intent", "other copy", "--project", str(project), "--json"],
            )
            self.assertEqual(p_sha.returncode, 0, p_sha.stdout + p_sha.stderr)
            self.assertEqual(json.loads(p_sha.stdout)["id"], "image_002")
            self.assertEqual(len(self.read_manifest(project)), 3)

    def test_negative_cases_distinct_file_modified_file_deleted_record_and_wrong_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "proj"
            v1_bytes = make_png((1, 2, 3))
            v2_bytes = make_png((99, 88, 77))
            distinct_bytes = make_png((200, 100, 50))
            write_bytes(project / "assets" / "hero-banner.png", v1_bytes)

            # Register v1
            p1 = run_node(MEDIA_RESOLVE, ["--adopt", "--project", str(project), "--json"])
            self.assertEqual(p1.returncode, 0)
            self.assertEqual(len(self.read_manifest(project)), 1)

            # Negative 1: distinct new file IS adopted as a new record
            write_bytes(project / "assets" / "second-card.png", distinct_bytes)
            p2 = run_node(MEDIA_RESOLVE, ["--adopt", "--project", str(project), "--json"])
            self.assertEqual(p2.returncode, 0)
            self.assertEqual(json.loads(p2.stdout)["adopted"], 1)
            self.assertEqual(len(self.read_manifest(project)), 2)

            # Negative 2: modified-in-place file (stale sha256) registers updated bytes instead of reusing stale record
            write_bytes(project / "assets" / "hero-banner.png", v2_bytes)
            p3 = run_node(
                MEDIA_RESOLVE,
                ["--type", "image", "--intent", "hero banner", "--project", str(project), "--json"],
            )
            self.assertEqual(p3.returncode, 0, p3.stdout + p3.stderr)
            d3 = json.loads(p3.stdout)
            self.assertEqual(d3["id"], "image_003")
            self.assertEqual(d3["sha256"], hashlib.sha256(v2_bytes).hexdigest())
            self.assertEqual(len(self.read_manifest(project)), 3)

            # Subsequent retry reuses the fresh image_003 without adding image_004
            p4 = run_node(
                MEDIA_RESOLVE,
                ["--type", "image", "--intent", "hero", "--project", str(project), "--json"],
            )
            self.assertEqual(p4.returncode, 0)
            self.assertEqual(json.loads(p4.stdout)["id"], "image_003")
            self.assertEqual(len(self.read_manifest(project)), 3)

            # Negative 3: deleted earlier record does not block registering a live asset with matching SHA
            proj_del = Path(tmp) / "proj-del"
            write_bytes(proj_del / "assets" / "live-clip.png", v1_bytes)
            write_text(
                proj_del / ".media" / "manifest.jsonl",
                json.dumps({
                    "id": "image_001",
                    "type": "image",
                    "path": "assets/deleted-clip.png",
                    "sha256": hashlib.sha256(v1_bytes).hexdigest(),
                    "source": "existing",
                }) + "\n",
            )
            p5 = run_node(MEDIA_RESOLVE, ["--adopt", "--project", str(proj_del), "--json"])
            self.assertEqual(p5.returncode, 0)
            self.assertEqual(json.loads(p5.stdout)["adopted"], 1)

            # Negative 4: wrong media type fails with local miss (exit 1) and does not alter manifest
            before = len(self.read_manifest(project))
            p6 = run_node(
                MEDIA_RESOLVE,
                ["--type", "bgm", "--intent", "hero banner", "--project", str(project), "--json"],
            )
            self.assertEqual(p6.returncode, 1)
            self.assertEqual(len(self.read_manifest(project)), before)


class DeliveryInspectionTests(unittest.TestCase):
    def test_reports_frame_rate_from_a_local_probe(self):
        script = PRODUCTION / "video-delivery-qc" / "scripts" / "inspect_delivery.py"
        probe = {"streams": [{"codec_type": "video", "width": 1920, "height": 1080,
                              "avg_frame_rate": "30000/1001"}], "format": {"duration": "4.0"}}
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "ffprobe"
            fake.write_text(f"#!{sys.executable}\nprint({json.dumps(json.dumps(probe))})\n")
            fake.chmod(0o755)
            video = Path(tmp) / "clip.mp4"
            video.write_bytes(b"fixture")
            env = dict(os.environ, PATH=tmp + os.pathsep + os.environ.get("PATH", ""))
            proc = subprocess.run([sys.executable, str(script), str(video)],
                                  capture_output=True, text=True, env=env)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["fps"], 29.97)


def resolve_shot_plan_directive(plan):
    """Resolve canonical top-level block/customize or unambiguous legacy content.block/customize."""
    content = plan.get("content") if isinstance(plan.get("content"), dict) else {}
    top_block, leg_block = plan.get("block"), content.get("block")
    top_cust, leg_cust = plan.get("customize"), content.get("customize")
    if top_block is not None and leg_block is not None and top_block != leg_block:
        raise ValueError("conflicting top-level block and legacy content.block")
    if top_cust is not None and leg_cust is not None and top_cust != leg_cust:
        raise ValueError("conflicting top-level customize and legacy content.customize")
    return {
        "block": top_block if top_block is not None else leg_block,
        "customize": top_cust if top_cust is not None else leg_cust,
    }


class Phase9ProductionPortTests(unittest.TestCase):
    OWNED_MODULES = (
        "faceless-explainer",
        "product-launch-video",
        "pr-to-video",
        "motion-graphics",
    )

    def iter_owned_files(self, suffix=None):
        for mod in self.OWNED_MODULES:
            for path in sorted((PRODUCTION / mod).rglob("*")):
                if not path.is_file() or path.name == "catalog-map.md":
                    continue
                if suffix and path.suffix != suffix:
                    continue
                yield path

    def test_p10_contextual_guidance_replaces_rigid_quotas(self):
        forbidden_quotas = (
            "Use ≥3 different templates",
            "≥ 3 depth layers",
            "≥ 3 visual layers",
            "≥3 cited effects",
            "≥3 when no `blueprint`",
            "Allocate it to only 2-3 frames",
            "Stillness is only the 2-3 frames",
            "Layer **2-3 depth techniques**",
            "Pick 2-3 transition types",
            "Pick 2–3 for the whole video",
            "Use 3 or more consecutive",
        )
        for md in self.iter_owned_files(".md"):
            text = md.read_text(encoding="utf-8")
            for phrase in forbidden_quotas:
                with self.subTest(file=str(md.relative_to(PRODUCTION)), phrase=phrase):
                    self.assertNotIn(phrase, text)

    def test_p11_links_anchors_asset_paths_approvals_and_formats(self):
        link_re = re.compile(r"\]\(([^)\s]+)\)")

        def slug(heading):
            return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))

        def anchors(path):
            return {
                slug(line.lstrip("#"))
                for line in path.read_text(encoding="utf-8").splitlines()
                if line.startswith("#")
            }

        step_re = re.compile(r"\bStep\s*[0-9]+|\bSteps?\s*[0-9]+-[0-9]+")
        for path in self.iter_owned_files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            rel = str(path.relative_to(PRODUCTION))
            with self.subTest(file=rel):
                self.assertNotRegex(text, step_re)
                self.assertNotIn("public/<", text)
                self.assertNotIn("../hyperframes-", text)
            if path.suffix == ".md":
                for target in link_re.findall(text):
                    if target.startswith(("http://", "https://", "mailto:")):
                        continue
                    file_part, _, anchor = target.partition("#")
                    dest = (path.parent / file_part).resolve() if file_part else path.resolve()
                    with self.subTest(file=rel, link=target):
                        self.assertTrue(dest.is_file() and SKILL in dest.parents)
                        if anchor:
                            self.assertIn(anchor, anchors(dest))

        # Approvals preserved but conditional when plan already approved or end-to-end authorized
        for mod in ("faceless-explainer", "product-launch-video", "pr-to-video"):
            sd = (PRODUCTION / mod / "references" / "story-design.md").read_text(encoding="utf-8")
            with self.subTest(module=mod):
                self.assertIn("when storyboard/script approval is still needed", sd)
                self.assertIn("skip forcing a review pause", sd)

        # Absent external formats (MOV / ProRes) are never promised as assumed
        for rel in (
            "motion-graphics/agents/builder.md",
            "motion-graphics/references/shot-plan-ir.md",
            "motion-graphics/categories/lower-thirds/module.md",
            "motion-graphics/categories/asset-fusion/module.md",
        ):
            text = (PRODUCTION / rel).read_text(encoding="utf-8")
            with self.subTest(file=rel):
                self.assertNotIn("render --format webm/mov", text)
                self.assertNotIn("Lossless delivery: `--format mov` (ProRes)", text)
                self.assertNotIn("(transparent webm/mov)", text)

        # Stage-assets entrypoint works with canonical assets/<basename> and exits 1 on missing asset
        stage_script = PRODUCTION / "product-launch-video" / "scripts" / "stage-assets.mjs"
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "proj"
            write_bytes(proj / "capture" / "assets" / "hero.png", make_png((12, 34, 56)))
            write_text(
                proj / "STORYBOARD.md",
                "---\nformat: 1920x1080\nfps: 30\n---\n"
                "## Frame 1: Hero\n"
                "- duration: 3s\n"
                "- src: compositions/frames/01-hero.html\n"
                "- asset_candidates: assets/hero.png — synthetic product hero\n",
            )
            ok = run_node(stage_script, ["--storyboard", str(proj / "STORYBOARD.md"), "--hyperframes", str(proj)])
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
            self.assertTrue((proj / "assets" / "hero.png").is_file())

            write_text(
                proj / "STORYBOARD.md",
                "---\nformat: 1920x1080\nfps: 30\n---\n"
                "## Frame 1: Missing\n"
                "- duration: 3s\n"
                "- src: compositions/frames/01-missing.html\n"
                "- asset_candidates: assets/missing.png — absent file\n",
            )
            bad = run_node(stage_script, ["--storyboard", str(proj / "STORYBOARD.md"), "--hyperframes", str(proj)])
            self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_p12_top_level_block_customize_schema_and_equivalence(self):
        director = (PRODUCTION / "motion-graphics" / "agents" / "director.md").read_text(encoding="utf-8")
        builder = (PRODUCTION / "motion-graphics" / "agents" / "builder.md").read_text(encoding="utf-8")
        self.assertIn("top-level `block` + `customize`", director)
        self.assertNotIn("Finalize `shot-plan.json`: `content.block`", director)
        self.assertIn("Top-level `block` →", builder)
        self.assertNotIn("- `content.block` →", builder)

        # Public valid shot-plan examples: top-level canonical vs legacy nested equivalence + conflict rejection
        canonical = {
            "category": "charts",
            "duration_s": 6,
            "fps": 30,
            "canvas": {"w": 1920, "h": 1080, "aspect": "16:9"},
            "asset_needs": [],
            "block": "data-chart",
            "customize": {"palette": ["#0B1020", "#4F46E5"], "headline": "Latency Drop"},
            "content": {"type": "bar", "data": [120, 45], "labels": ["Before", "After"], "axes": False},
        }
        legacy = {
            "category": "charts",
            "duration_s": 6,
            "fps": 30,
            "canvas": {"w": 1920, "h": 1080, "aspect": "16:9"},
            "asset_needs": [],
            "content": {
                "block": "data-chart",
                "customize": {"palette": ["#0B1020", "#4F46E5"], "headline": "Latency Drop"},
                "type": "bar",
                "data": [120, 45],
                "labels": ["Before", "After"],
                "axes": False,
            },
        }
        self.assertEqual(resolve_shot_plan_directive(canonical), resolve_shot_plan_directive(legacy))

        conflicting = dict(canonical, content=dict(canonical["content"], block="apple-money-count"))
        with self.assertRaisesRegex(ValueError, "conflicting"):
            resolve_shot_plan_directive(conflicting)

    def test_p13_agent_files_use_resolved_cli_and_registry_authorization(self):
        for rel in (
            "motion-graphics/agents/builder.md",
            "motion-graphics/agents/finalize.md",
            "motion-graphics/categories/charts/module.md",
            "motion-graphics/categories/kinetic-type/module.md",
            "motion-graphics/categories/maps/module.md",
            "motion-graphics/categories/tweet/module.md",
            "pr-to-video/references/code-vocabulary.md",
        ):
            text = (PRODUCTION / rel).read_text(encoding="utf-8")
            with self.subTest(file=rel):
                self.assertNotIn("npx hyperframes", text)
                self.assertIn("resolved locally installed", text)
                if "<hyperframes-cli> add" in text:
                    self.assertIn("user authorization", text)

    def test_p14_absent_integrations_fixtures_and_unused_code(self):
        obsolete = (
            "smooth-frde2",
            "smooth-flag",
            "smooth-jp",
            "fusion-demo",
            "charts-demo",
            "v0-text-motion-demo",
            "pipeline-demo",
            "v0-stat-motion-demo",
            "samples/news/_ref-",
            "samples/_assets/",
            "2026-06-09",
            "frameCapture.ts",
            "search_tweets",
            "packages/cli/src/commands/add.ts",
        )
        for path in self.iter_owned_files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            rel = str(path.relative_to(PRODUCTION))
            for bad in obsolete:
                with self.subTest(file=rel, token=bad):
                    self.assertNotIn(bad, text)

        # Retained real sample exists
        self.assertTrue((PRODUCTION / "motion-graphics" / "samples" / "asset-fusion" / "_ref-circle-highlight.html").is_file())

        # Verified unused code removed and JS syntax intact
        locate_src = (PRODUCTION / "motion-graphics" / "grounding" / "locate.mjs").read_text(encoding="utf-8")
        self.assertNotIn("copyFileSync", locate_src)
        bake_src = (PRODUCTION / "motion-graphics" / "categories" / "maps" / "bake-basemap.mjs").read_text(encoding="utf-8")
        self.assertNotIn("__dirname", bake_src)
        self.assertNotIn("--no-sandbox is intentional", bake_src)
        self.assertNotIn("process.exitCode = 1", bake_src)

        for script in self.iter_owned_files(".mjs"):
            with self.subTest(script=str(script.relative_to(PRODUCTION))):
                proc = subprocess.run(["node", "--check", str(script)], capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_p18_python3_and_actual_attribution_preserved(self):
        qc_method = (PRODUCTION / "video-delivery-qc" / "METHOD.md").read_text(encoding="utf-8")
        self.assertIn("python3 <METHOD_DIR>/scripts/inspect_delivery.py", qc_method)
        self.assertNotRegex(qc_method, r"\bpython\s+<METHOD_DIR>")

        maps_mod = (PRODUCTION / "motion-graphics" / "categories" / "maps" / "module.md").read_text(encoding="utf-8")
        self.assertIn("Esri, Maxar, Earthstar Geographics", maps_mod)
        self.assertIn("© CARTO, © OpenStreetMap", maps_mod)
        protocol = (PRODUCTION / "motion-graphics" / "grounding" / "PROTOCOL.md").read_text(encoding="utf-8")
        self.assertIn("RSVP, ACL 2025", protocol)


if __name__ == "__main__":
    unittest.main(verbosity=2)
