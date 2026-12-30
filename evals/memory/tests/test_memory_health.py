"""Deterministic isolated fixtures; no engine, models, or live worker required."""
import argparse
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[3] / 'skills/continuity-vault/scripts' / 'memory_health.py'
spec = importlib.util.spec_from_file_location('memory_health', SCRIPT)
health = importlib.util.module_from_spec(spec)
spec.loader.exec_module(health)


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = self.root / 'config.toml'
        self.config.write_text('[features]\nhooks = true\n[plugins."claude-mem@claude-mem-local"]\nenabled = true\n')
        (self.root / 'settings.json').write_text('{}')
        self.args = argparse.Namespace(platform='codex', config=str(self.config),
            plugin_id=None, data_dir=str(self.root), port=None, skip_worker=False, json=True)
        self.env = patch.dict(os.environ, {}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)

    def make_db(self, missing=()):
        db = sqlite3.connect(self.root / 'claude-mem.db')
        for table in health.TABLES:
            if table not in missing:
                db.execute('CREATE TABLE ' + table + ' (id INTEGER, text TEXT)')
        db.commit()
        db.close()

    def run_check(self):
        with patch.object(health, 'probe', side_effect=[('pass', {'status': 'ok'}), ('pass', {'version': 'old'})]):
            return health.diagnose(self.args)

    def test_ready_fixture_not_capture_certification(self):
        self.make_db()
        result = self.run_check()
        self.assertEqual(result['exit_code'], 0)
        self.assertTrue(any('unverified' in text for text in result['scope_limits']))
        self.assertEqual(set(p.name for p in self.root.iterdir()), {'config.toml', 'settings.json', 'claude-mem.db'})

    def test_missing_db_never_created(self):
        self.assertEqual(self.run_check()['exit_code'], 1)
        self.assertFalse((self.root / 'claude-mem.db').exists())

    def test_unrelated_plugin_does_not_enable_target(self):
        self.make_db()
        self.config.write_text('[features]\nhooks=true\n[plugins."other"]\nenabled=true\n[plugins."claude-mem@claude-mem-local"]\nenabled=false\n')
        self.assertEqual(self.run_check()['exit_code'], 1)

    def test_commented_hooks_not_enabled(self):
        self.make_db()
        self.config.write_text('# hooks = true\n[plugins."claude-mem@claude-mem-local"]\nenabled=true\n')
        result = self.run_check()
        self.assertEqual(next(x['status'] for x in result['checks'] if x['check'] == 'host_hooks'), 'fail')

    def test_malformed_host_config_incomplete(self):
        self.make_db()
        self.config.write_text('not = valid TOML')
        self.assertEqual(self.run_check()['exit_code'], 2)

    def test_skip_worker_incomplete(self):
        self.make_db()
        self.args.skip_worker = True
        with patch.object(health, 'probe') as probe:
            self.assertEqual(health.diagnose(self.args)['exit_code'], 2)
            probe.assert_not_called()

    def test_version_never_substitutes_for_work_state_table(self):
        self.make_db(missing=('work_state_entries',))
        with patch.object(health, 'probe', return_value=('pass', {'version': '9999'})):
            result = health.diagnose(self.args)
        self.assertEqual(result['exit_code'], 1)
        self.assertEqual(next(x['missing_tables'] for x in result['checks'] if x['check'] == 'database'), ['work_state_entries'])

    def test_server_runtime_not_worker_failure(self):
        (self.root / 'settings.json').write_text('{"CLAUDE_MEM_RUNTIME":"server"}')
        with patch.object(health, 'probe') as probe:
            result = health.diagnose(self.args)
            probe.assert_not_called()
        self.assertEqual(result['exit_code'], 2)
        self.assertFalse((self.root / 'claude-mem.db').exists())

    def test_port_precedence(self):
        self.make_db()
        (self.root / 'settings.json').write_text('{"CLAUDE_MEM_WORKER_PORT":4001}')
        with patch.dict(os.environ, {'CLAUDE_MEM_WORKER_PORT': '4002'}):
            with patch.object(health, 'probe', return_value=('pass', {})) as probe:
                health.diagnose(self.args)
                self.assertEqual(probe.call_args_list[0].args[0], 4002)
                self.args.port = '4003'
                health.diagnose(self.args)
                self.assertEqual(probe.call_args.args[0], 4003)

    def test_invalid_port_incomplete_without_probe(self):
        self.make_db()
        self.args.port = 'https://outside.invalid'
        with patch.object(health, 'probe') as probe:
            self.assertEqual(health.diagnose(self.args)['exit_code'], 2)
            probe.assert_not_called()

    def test_malformed_settings_incomplete(self):
        self.make_db()
        (self.root / 'settings.json').write_text('[]')
        self.assertEqual(self.run_check()['exit_code'], 2)

    def test_explicit_invalid_runtime_never_defaults_to_worker(self):
        self.make_db()
        for value in (False, [], 0, None, {}, True):
            with self.subTest(runtime=value):
                (self.root / 'settings.json').write_text(json.dumps({'CLAUDE_MEM_RUNTIME': value}))
                with patch.object(health, 'probe') as probe:
                    self.assertEqual(health.diagnose(self.args)['exit_code'], 2)
                    probe.assert_not_called()

    def test_runtime_environment_overrides_settings(self):
        self.make_db()
        (self.root / 'settings.json').write_text('{"CLAUDE_MEM_RUNTIME":"server"}')
        with patch.dict(os.environ, {'CLAUDE_MEM_RUNTIME': 'worker'}):
            self.assertEqual(self.run_check()['exit_code'], 0)

    def test_claude_boolean_exactness(self):
        self.make_db()
        self.args.platform = 'claude'
        self.config.write_text('{"enabledPlugins":{"claude-mem@thedotmack":"true","other":true}}')
        self.assertEqual(self.run_check()['exit_code'], 1)
        self.config.write_text('{"enabledPlugins":{"claude-mem@thedotmack":true}}')
        self.assertEqual(self.run_check()['exit_code'], 0)

    def test_wal_unknown_no_sidecar_creation(self):
        self.make_db()
        db = sqlite3.connect(self.root / 'claude-mem.db')
        db.execute('PRAGMA journal_mode=WAL')
        db.close()
        before = {p.name: p.read_bytes() for p in self.root.iterdir()}
        self.assertEqual(self.run_check()['exit_code'], 2)
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.root.iterdir()})

    def test_json_cli(self):
        self.make_db()
        with patch.object(health, 'probe', return_value=('pass', {'status': 'ok'})), contextlib.redirect_stdout(io.StringIO()) as output:
            code = health.main(['--platform', 'codex', '--config', str(self.config), '--data-dir', str(self.root), '--json'])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())['readiness'], 'pass')


class EndpointTests(unittest.TestCase):
    def test_health_redacts_payload(self):
        with patch.object(health.http.client, 'HTTPConnection') as factory:
            connection = factory.return_value
            response = connection.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"status":"ok","version":"1","api_key":"secret","memories":["private"]}'
            status, details = health.probe(37700, '/api/health')
        self.assertEqual(status, 'pass')
        self.assertEqual(details, {'status': 'ok', 'version': '1'})
        factory.assert_called_once_with('127.0.0.1', 37700, timeout=2)
        connection.request.assert_called_once_with('GET', '/api/health')

    def test_non_diagnostic_route_never_requested(self):
        with patch.object(health.http.client, 'HTTPConnection') as factory:
            status, _ = health.probe(37700, 'https://outside.invalid')
            factory.assert_not_called()
        self.assertEqual(status, 'unknown')

    def test_redirect_never_followed(self):
        with patch.object(health.http.client, 'HTTPConnection') as factory:
            connection = factory.return_value
            connection.getresponse.return_value.status = 302
            status, details = health.probe(37700, '/api/health')
        self.assertEqual(status, 'fail')
        self.assertEqual(details, {'http_status': 302})
        self.assertEqual(connection.request.call_count, 1)


class InterpreterRelaunchTests(unittest.TestCase):
    """The documented command uses plain python3, which can predate tomllib (Python 3.11)."""

    class Replaced(Exception):
        """Stands in for os.execve replacing the process."""

    def relaunch(self, version=(3, 9, 6), environ=None, found=None, usable=True, flags=(0, 0),
                 path=('/opt/py',), names=None):
        # Every name listed in the found interpreter's folder is an executable file there.
        folder = os.path.dirname(found) if found else None
        listing = names if names is not None else [os.path.basename(found)] if found else []
        in_folder = lambda candidate: folder is not None and os.path.dirname(candidate) == folder
        fake_sys = types.SimpleNamespace(
            version_info=version, argv=['memory_health.py', '--platform', 'codex', '--json'],
            flags=types.SimpleNamespace(isolated=flags[0], dont_write_bytecode=flags[1]),
            stderr=io.StringIO(), exit=sys.exit)
        with patch.object(health, 'sys', fake_sys), patch.dict(os.environ, environ or {}, clear=True), \
                patch('os.get_exec_path', return_value=list(path)) as search, \
                patch('os.listdir', side_effect=lambda where: listing if where == folder else []), \
                patch('os.path.isfile', side_effect=in_folder), \
                patch.object(health.os, 'access', side_effect=lambda candidate, mode: in_folder(candidate)), \
                patch('subprocess.call', return_value=0 if usable else 1) as call, \
                patch.object(health.os, 'execve', side_effect=self.Replaced) as execve:
            try:
                health._use_supported_python()
                outcome = 'returned'
            except self.Replaced:
                outcome = 'relaunched'
            except SystemExit as stop:
                outcome = stop.code
        self.probed = [c.args[0][0] for c in call.call_args_list]
        return outcome, execve, search, fake_sys.stderr.getvalue()

    def test_plain_and_newer_numbered_python3_are_found_on_path_and_in_install_folders(self):
        for found, path in (('/opt/py/python3', ['/opt/py']),
                            ('/opt/py/python3.14', ['/opt/py']),
                            ('/opt/homebrew/bin/python3.15', ['/usr/bin', '/bin']),
                            ('/Library/Frameworks/Python.framework/Versions/Current/bin/python3', ['/usr/bin'])):
            with self.subTest(found=found):
                outcome, execve, _, _ = self.relaunch(found=found, path=path)
                self.assertEqual(outcome, 'relaunched')
                self.assertEqual(execve.call_args.args[0], found)

    def test_only_interpreter_names_are_probed(self):
        names = ['python3-config', 'python3.14-config', 'python3x', 'python', 'python3.14']
        outcome, execve, _, _ = self.relaunch(found='/opt/py/python3.14', names=names)
        self.assertEqual(outcome, 'relaunched')
        self.assertEqual(self.probed, ['/opt/py/python3.14'])

    def test_supported_python_never_relaunches(self):
        outcome, execve, search, _ = self.relaunch(version=(3, 11, 0), found='/opt/py/python3.12')
        self.assertEqual(outcome, 'returned')
        execve.assert_not_called()
        search.assert_not_called()

    def test_older_python_relaunches_with_same_arguments(self):
        outcome, execve, _, _ = self.relaunch(found='/opt/py/python3.12', flags=(1, 1))
        self.assertEqual(outcome, 'relaunched')
        program, argv, env = execve.call_args.args
        self.assertEqual(program, '/opt/py/python3.12')
        self.assertEqual(argv, ['/opt/py/python3.12', '-I', '-B', str(SCRIPT), '--platform', 'codex', '--json'])
        self.assertEqual(env['CURIOSITY_KIT_MEMORY_HEALTH_RELAUNCHED'], '1')

    def test_no_supported_interpreter_stops_with_exit_2(self):
        for found, usable in ((None, True), ('/opt/py/python3.12', False)):
            with self.subTest(found=found):
                outcome, execve, _, message = self.relaunch(found=found, usable=usable)
                self.assertEqual(outcome, 2)
                self.assertIn('needs Python 3.11+', message)
                execve.assert_not_called()

    def test_guard_stops_a_second_relaunch(self):
        outcome, execve, search, message = self.relaunch(
            environ={'CURIOSITY_KIT_MEMORY_HEALTH_RELAUNCHED': '1'}, found='/opt/py/python3.12')
        self.assertEqual(outcome, 2)
        self.assertIn('relaunch still reached', message)
        execve.assert_not_called()
        search.assert_not_called()

    def test_documented_command_runs_from_an_older_python3(self):
        # Never call the bare macOS /usr/bin/python3 stub: without developer tools it opens a dialog.
        names = ['/Library/Developer/CommandLineTools/usr/bin/python3', 'python3.10', 'python3.9', 'python3.8']
        if sys.platform != 'darwin':
            names.append('/usr/bin/python3')
        older = next((path for path in map(shutil.which, names) if path and subprocess.run(
            [path, '-c', 'import sys; sys.exit(sys.version_info >= (3, 11))']).returncode == 0), None)
        if older is None:
            self.skipTest('No python3 older than 3.11 on this host')
        # An incompatible python3.10 sorts first, so the probe must skip it to reach the newer one.
        for name in ('python3', 'python3.15'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                for wrapper, target in (('python3.10', older), (name, sys.executable)):
                    (Path(temp) / wrapper).write_text('#!/bin/sh\nexec "' + target + '" "$@"\n')
                    (Path(temp) / wrapper).chmod(0o755)
                env = {'PATH': temp, 'HOME': temp, 'PYTHONDONTWRITEBYTECODE': '1'}
                relaunched = subprocess.run([older, str(SCRIPT), '--help'], env=env, capture_output=True, text=True)
                direct = subprocess.run([sys.executable, str(SCRIPT), '--help'], env=env, capture_output=True, text=True)
                self.assertEqual((relaunched.returncode, relaunched.stdout), (0, direct.stdout), relaunched.stderr)
                self.assertIn('--platform', relaunched.stdout)


if __name__ == '__main__':
    unittest.main()
