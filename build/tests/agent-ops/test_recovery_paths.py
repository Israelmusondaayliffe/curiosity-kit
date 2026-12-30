"""Exercise real local adapters with synthetic records. No live host participates."""
import copy
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SKILL = ROOT / 'skills/agent-ops'
SCRIPTS = SKILL / 'scripts'
ASSETS = SKILL / 'assets'


class RecoveryPaths(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.work = self.base / 'two desks'
        self.work.mkdir()
        self.env = dict(PATH=os.environ['PATH'], HOME=str(self.base), LOOPKIT_STATE_ROOT=str(self.base / 'state'))
        self.run_dir = self.base / 'selection'

    def command(self, name, *args, code=0, env=None):
        r = subprocess.run([sys.executable, '-IB', SCRIPTS / name, *args], cwd=self.work,
                           env=env or self.env, capture_output=True, timeout=15)
        if code is None:
            self.assertNotEqual(r.returncode, 0, r.stdout[:300])
        else:
            self.assertEqual(r.returncode, code, (r.stdout[:300], r.stderr[:300]))
        return json.loads(r.stdout) if r.stdout else None

    def sample(self, host):
        entry = json.loads((SKILL / 'references/record.md').read_text().split('```json\n')[1].split('```')[0])
        entry['binding'].update(workspace=str(self.work), host=host)
        return entry

    def callback(self, host, event, **fields):
        cfg = json.loads((ROOT / 'adapters' / host / 'hooks.json').read_text())
        self.assertEqual(list(cfg), ['agent-ops'])
        item, = cfg['agent-ops'][event]
        h, = item['hooks']
        cmd = shlex.split(h['command'])
        cmd[0] = sys.executable
        var = 'PLUGIN_ROOT' if host == 'codex' else 'CLAUDE_PLUGIN_ROOT'
        cmd = [x.replace('$'+'{'+var+'}', str(ROOT)) for x in cmd]
        data = dict(cwd=str(self.work), hook_event_name=event, **fields)
        return subprocess.run(cmd, input=json.dumps(data), text=True, capture_output=True,
                              check=True, env=self.env, cwd=self.work, timeout=10)

    def bind(self, host):
        sample = json.loads((ASSETS/'contract-example.json').read_bytes())
        sample['host'] = host
        (self.work/'contract.json').write_text(json.dumps(sample))
        self.command('loopkit.py','init','contract.json','--run',self.run_dir,'--workspace',self.work)
        self.command('loopkit.py','bind',self.run_dir,'--host',host,'--workspace',self.work)

    def exercise(self, host):
        wrong = 'codex' if host == 'claude-code' else 'claude-code'
        self.assertEqual(self.callback(host,'SessionStart').stdout, '')
        self.bind(host)
        state = self.run_dir / 'snapshot.json'
        original = state.read_bytes()
        check = self.run_dir / 'checkpoint.txt'
        check.write_text('old')
        self.assertEqual(self.callback(wrong,'PreCompact').stdout,'')
        self.assertEqual(check.read_text(),'old')
        self.callback(host,'SessionStart',source='unknown')
        self.assertEqual(check.read_text(),'old')
        self.callback(host,'PreCompact',trigger='manual')
        self.assertIn('Generation: 0',check.read_text())
        stamp = check.stat().st_mtime_ns
        self.callback(host,'PreCompact',trigger='auto')
        self.assertEqual(stamp,check.stat().st_mtime_ns)
        result = self.callback(host,'SessionStart',source='resume')
        self.assertIn(check.read_text(),json.loads(result.stdout)['hookSpecificOutput']['additionalContext'])
        self.assertEqual(bool(self.callback(host,'SessionStart',source='fork').stdout),host=='claude-code')
        self.assertEqual(state.read_bytes(),original)
        state.write_bytes(original.replace(b'"generation":0',b'"generation":7'))
        self.assertIn('unavailable',self.callback(host,'SessionStart').stderr)
        self.assertEqual(stamp,check.stat().st_mtime_ns)
        state.write_bytes(original)
        self.command('loopkit.py','status',self.run_dir)
        self.assertFalse((self.work/'result.txt').exists())

    def test_codex(self):
        self.exercise('codex')

    def test_claude(self):
        self.exercise('claude-code')

    def test_reminders_and_conflict(self):
        f=self.work/'.agent-ops/current.json'
        f.parent.mkdir()
        d=self.sample('codex')
        d['binding']['session_id']='fresh'
        f.write_text(json.dumps(d))
        before=f.read_bytes()
        self.assertEqual(self.callback('codex','SessionStart',session_id='stale').stdout,'')
        self.assertEqual(self.callback('claude-code','SessionStart',session_id='fresh').stdout,'')
        for event in ('SessionStart','PreCompact'):
            self.assertIn('agent-ops:',self.callback('codex',event,session_id='fresh').stdout)
        self.bind('codex')
        self.assertIn('competing-runs',self.callback('codex','PreCompact',session_id='fresh').stderr)
        self.assertEqual(f.read_bytes(),before)

    def test_shared_source_then_cycle(self):
        old=self.sample('codex')
        ids=['source','left','right','dependent','independent']
        old['nodes']=[dict(id=n,state='done',needs=deps,inputs=['v1'],accept='Check a signed result') for n,deps in zip(ids,[[],['source'],['source'],['left'],[]])]
        new=copy.deepcopy(old)
        new['generation']+=1
        new['nodes'][1]['inputs']=['v2']
        def diff(code):
            for path,val in [('old',old),('new',new)]:
                (self.work/path).write_text(json.dumps(val))
            return self.command('agentops.py','diff','old','new',code=code)
        result=diff(None)
        self.assertEqual(result['stale'],['dependent','left'])
        self.assertEqual(result['kept'],['independent','right','source'])
        for n in new['nodes']:
            if n['id'] in result['stale']:
                n['state']='open'
        self.assertFalse(diff(0)['cycles'])
        new['nodes'][0]['needs']=['dependent']
        self.assertTrue(diff(None)['cycles'])

    def test_graph_faults_and_recovery(self):
        for phase in ['before-commit','after-commit','during-projections']:
            with self.subTest(phase=phase):
                base=self.base/phase
                args=['init',ASSETS/'diamond-graph.json','--contract',ASSETS/'diamond-run-contract.json','--run-root',base,'--operation-id','open']
                self.command('graphctl.py',*args,code=91,env=dict(self.env, OG_FAULT_PHASE=phase))
                run=base/'run-adaptive-diamond'
                if phase=='before-commit':
                    self.assertFalse(list((run/'commits').glob('*.json')))
                    continue
                authority=run/'commits/00000001.json'
                raw=authority.read_bytes()
                self.command('graphctl.py','recover',run)
                saved=(run/'state.json').read_bytes()
                self.command('graphctl.py','resume-check',run)
                (run/'state.json').write_text('{}')
                self.command('graphctl.py','status',run,code=None)
                self.command('graphctl.py','recover',run)
                self.assertEqual((run/'state.json').read_bytes(),saved)
                self.assertEqual(authority.read_bytes(),raw)
                self.assertEqual(len(list((run/'commits').glob('*.json'))),1)

    @unittest.skipUnless(os.name == 'posix' and os.geteuid() != 0, 'needs a non-root POSIX account')
    def test_busy_denied_and_partial_record_never_replace_a_checkpoint(self):
        import fcntl
        self.bind('codex')
        snap = self.run_dir / 'snapshot.json'
        original = snap.read_bytes()
        check = self.run_dir / 'checkpoint.txt'
        check.write_bytes(b'last verified')
        with (self.run_dir / '.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.assertIn('writer-active', self.callback('codex', 'PreCompact').stderr)
            self.assertEqual(check.read_bytes(), b'last verified')
        mode = snap.stat().st_mode
        snap.chmod(0)
        try:
            self.assertIn('unavailable', self.callback('codex', 'SessionStart').stderr)
            self.assertEqual(check.read_bytes(), b'last verified')
        finally:
            snap.chmod(mode)
        self.assertEqual(snap.read_bytes(), original)
        snap.write_bytes(original[:35])
        self.assertIn('unavailable', self.callback('codex', 'PreCompact').stderr)
        self.assertEqual(check.read_bytes(), b'last verified')
        snap.write_bytes(original)
        self.assertEqual(self.command('loopkit.py', 'status', self.run_dir)['generation'], 0)
        self.assertFalse((self.work / 'result.txt').exists())
