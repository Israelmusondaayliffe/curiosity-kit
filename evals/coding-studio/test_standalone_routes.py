#!/usr/bin/env python3
"""C-11: the trimmed sections keep complete local methods and no sibling dependency.

Set CODING_STUDIO_SKILL to an emitted package's skills/coding-studio directory to
check a built standalone package instead of the source tree.
"""
import os
import re
import unittest
from pathlib import Path

SKILL = Path(os.environ.get('CODING_STUDIO_SKILL') or Path(__file__).resolve().parents[2] / 'skills/coding-studio').resolve()
LINK = re.compile(r'\]\(([^)\s]+)\)')
SIBLINGS = ('writing-like-me', 'continuity-vault', 'harness-engineering', 'data-storytelling-studio')


def slug(heading):
    return re.sub(r'\s+', '-', re.sub(r'[^\w\s-]', '', heading.strip().lower()))


def anchors(path):
    return {slug(line.lstrip('#')) for line in path.read_text().splitlines() if line.startswith('#')}


def section(path, heading):
    text = path.read_text()
    start = text.index(heading)
    level = heading.split(' ')[0]
    nxt = re.search(r'^#{1,%d} ' % len(level), text[start + len(heading):], re.M)
    return text[start:start + len(heading) + (nxt.start() if nxt else len(text))]


class StandaloneRoutes(unittest.TestCase):
    def test_every_link_and_anchor_resolves_inside_the_skill(self):
        for md in SKILL.rglob('*.md'):
            for target in LINK.findall(md.read_text()):
                if target.startswith(('http://', 'https://', 'mailto:')):
                    continue
                file_part, _, anchor = target.partition('#')
                dest = (md.parent / file_part).resolve() if file_part else md
                with self.subTest(file=str(md.relative_to(SKILL)), link=target):
                    self.assertTrue(dest.is_file() and SKILL in dest.parents, 'link leaves the skill or is missing')
                    if anchor:
                        self.assertIn(anchor, anchors(dest))

    def test_router_reaches_each_local_fallback(self):
        router = (SKILL / 'SKILL.md').read_text()
        self.assertRegex(router, r'recording analysis, product metrics or release narrative \| \[Explore\]\(playbooks/explore\.md\)')
        self.assertRegex(router, r'Capture a lesson, .*retune a corpus \| \[Learn\]\(playbooks/learn\.md\)')

    def test_fallback_methods_stay_complete(self):
        explore, learn = SKILL / 'playbooks/explore.md', SKILL / 'playbooks/learn.md'
        required = {
            (explore, '## Draft release and promotion copy'): ('do not announce that users can use it now', '5. Check links', 'This method is complete on its own', '[deliver](deliver.md)'),
            (explore, '## Analyze recorded product feedback'): ('use an existing authorized transcript or deliver a recording script', 'Do not execute bundled scripts', '### Multi-issue evidence and requirements'),
            (explore, '### Optional recording, transcript, analytics or sharing'): ('Recording needs permission', 'A request for a write-up alone does not permit uploading it', '#analyze-recorded-product-feedback'),
            (learn, '## Capture one durable lesson'): ('completes a project-local lesson on its own', '6. Confirm the write succeeded', 'Never turn a plausible explanation into a solved-problem record'),
            (learn, '## Retune an instruction corpus through controlled experiments'): ('Use only for an explicitly requested', 'This method is complete on its own', 'Run A/A', 'does not authorize deleting security guards', 'a candidate result is not an installed-host qualification'),
        }
        for (path, heading), phrases in required.items():
            body = section(path, heading)
            for phrase in phrases:
                with self.subTest(section=heading, phrase=phrase):
                    self.assertIn(phrase, body)

    def test_specialists_are_optional_mentions_only(self):
        for md in SKILL.rglob('*.md'):
            text = md.read_text()
            for name in SIBLINGS:
                for line in (l for l in text.splitlines() if name in l):
                    with self.subTest(file=str(md.relative_to(SKILL)), skill=name):
                        self.assertNotRegex(line, r'\]\([^)]*' + name)
                        self.assertIn('If the ' + name + ' skill is installed', line)


if __name__ == '__main__':
    unittest.main(verbosity=2)
