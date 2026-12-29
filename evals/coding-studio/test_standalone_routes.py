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
        self.assertIn('recording analysis, product metrics, capture consent or release narrative',router)
        self.assertIn('playbooks/exploration.md#recorded-product-feedback',router)
        self.assertIn('[playbooks/learning.md](playbooks/learning.md)',router)

    def test_fallback_methods_stay_complete(self):
        explore, learn = SKILL / 'playbooks/exploration.md', SKILL / 'playbooks/learning.md'
        required = {
            (explore, '## Release copy'): ('never say users have it now','Verify links', 'stand alone', '[delivery.md](delivery.md)'),
            (explore, '## Recorded product feedback'): ('authorized existing transcript or return a recording script','never run its bundled scripts', 'stable ID', 'timestamp', 'acceptance examples'),
            (explore, '## Capture and sharing'): ('Recording needs consent','A request for a write-up permits no upload','#recorded-product-feedback'),
            (learn, '## Record'): ('only with consent','Read the written file back','never a solved record'),
            (learn, '## Tune a recurring instruction'): ('only on explicit request','run A/A','never permits deleting security guards','does not qualify an installed host'),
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
