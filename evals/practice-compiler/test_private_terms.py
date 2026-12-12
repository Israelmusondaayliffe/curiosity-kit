"""Selected-export CLI controls for private terms and canonical record identities."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[2] / 'skills/practice-compiler/scripts/practice_compiler.py'


class PrivateTerms(unittest.TestCase):
    def test_structural_terms_are_refused_in_all_casings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'source.json').write_text(json.dumps({'schema_version': 1, 'events': []}), encoding='utf-8')
            manifest = {
                'schema_version': 1, 'corpus_id': 'private-terms-control',
                'access': {'basis': 'user-selected-export', 'reference': 'synthetic test'},
                'window': {'start': '2026-01-01', 'end': '2026-01-01', 'timezone': 'UTC'},
                'included_classes': ['neutral-export'],
                'budgets': {'max_files': 2, 'max_file_bytes': 4096, 'max_total_bytes': 4096,
                            'max_line_bytes': 4096, 'max_events': 10},
                'sources': [{'alias': 'fixture', 'path': 'source.json', 'adapter': 'neutral',
                             'source_class': 'neutral-export', 'lineage_id': 'sample', 'session_id': 'sample'}],
            }
            path = root / 'manifest.json'

            def scan(term):
                path.write_text(json.dumps(dict(manifest, private_terms=[term])), encoding='utf-8')
                run = subprocess.run([sys.executable, str(SCRIPT), 'scan', '--manifest', str(path)],
                                     cwd=root, capture_output=True, text=True, timeout=10)
                return run.returncode, json.loads(run.stdout)

            code, valid = scan('ordinary-canary')
            self.assertEqual(code, 0, valid)
            self.assertRegex(valid['scope_id'], re.compile(r'^scope-[0-9a-f]{24}$'))
            self.assertRegex(valid['contract']['privacy_policy_digest'], re.compile(r'^[a-f0-9]{64}$'))
            for value in ['Ab' * 32] + [prefix + '-' + 'aB' * 12 for prefix in ('E', 'P', 'N', 'S', 'L', 'C', 'ScOpE')]:
                for term in (value, value.lower()):
                    with self.subTest(term=term):
                        code, result = scan(term)
                        self.assertEqual(code, 2, result)
                        self.assertEqual(result['code'], 'private_term_too_short_or_structural')


if __name__ == '__main__':
    unittest.main()
