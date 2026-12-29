"""Regression: the JSON switch follows the parsed arguments. Synthetic temp data only."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[2] / 'skills' / 'continuity-vault' / 'scripts' / 'memory_health.py'
spec = importlib.util.spec_from_file_location('memory_health', SCRIPT)
health = importlib.util.module_from_spec(spec)
spec.loader.exec_module(health)


class JsonSwitch(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.config = self.root / 'config.toml'
        self.config.write_text('[features]\nhooks = true\n[plugins."claude-mem@claude-mem-local"]\nenabled = true\n')
        (self.root / 'settings.json').write_text('{}')
        db = sqlite3.connect(self.root / 'claude-mem.db')
        for table in health.TABLES:
            db.execute('CREATE TABLE ' + table + ' (id INTEGER, text TEXT)')
        db.commit()
        db.close()
        env = patch.dict(os.environ, {}, clear=True)
        env.start()
        self.addCleanup(env.stop)

    def run_main(self, *extra):
        argv = ['--platform', 'codex', '--config', str(self.config), '--data-dir', str(self.root), *extra]
        with patch.object(health, 'probe', return_value=('pass', {'status': 'ok'})), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            code = health.main(argv)
        return code, output.getvalue()

    def test_abbreviated_json_flag_prints_json(self):
        code, text = self.run_main('--js')
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(text)['readiness'], 'pass')

    def test_without_flag_prints_text(self):
        code, text = self.run_main()
        self.assertEqual(code, 0)
        self.assertTrue(text.startswith('Readiness: pass'), text[:80])


if __name__ == '__main__':
    unittest.main()
