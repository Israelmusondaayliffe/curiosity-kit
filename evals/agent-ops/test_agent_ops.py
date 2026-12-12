"""Deterministic CLI fixtures only. Synthetic receipts do not prove native workers ran."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[2] / 'skills/agent-ops/scripts/agent_ops.py'
ROLES = CLI.parents[1] / 'references/roles.md'
BASE = '3848d2aede2aa3311ead099ed1cbe9f4ff524ab6'  # public first release, before handoff checks
CONTROLS = ('outcome', 'evidence', 'authority', 'stops', 'state', 'tool_contracts', 'recovery', 'cost', 'observability', 'verification')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def brief(role):
    text = ROLES.read_text()
    return text.split({'worker': '## Worker', 'critic': '## Fresh critic'}[role] + '\n', 1)[1].split('\n## ', 1)[0].strip()


def git(root, *args):
    env = dict(os.environ, GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull)
    return subprocess.run(['git', '-c', 'core.hooksPath=' + os.devnull, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                           '-c', 'commit.gpgsign=false', '-C', str(root), *args], check=True, capture_output=True, text=True, env=env).stdout.strip()


class Run:
    def __init__(self, root, **changes):
        self.root = root
        self.count = 0
        self.state = root / '.fable-advisor/runs/demo/run-manifest.json'
        self.plan = self.put('plan.txt', 'Approved deterministic fixture plan.')
        self.input = self.put('input.txt', 'Fixture input')
        self.manifest = {'version': 1, 'owner': 'agent-ops', 'mode': 'advisor', 'run_id': 'demo',
                         'workspace': str(root), 'parent_id': 'fixture-parent', 'plan': self.plan,
                         'inputs': [self.input], 'evidence_dir': 'evidence', 'integration_outputs': ['combined.txt'],
                         'integration_criteria': ['integration test'], 'integration_checks': [['fixture-integration-test']],
                         'tasks': [{'id': 'T1', 'depends_on': [], 'reads': ['plan.txt', 'input.txt'], 'outputs': ['a.txt'], 'required': True, 'criteria': ['fixture check'], 'checks': [['fixture-test']]},
                                   {'id': 'T2', 'depends_on': [], 'reads': ['plan.txt'], 'outputs': ['b.txt'], 'required': True, 'criteria': ['fixture check'], 'checks': [['fixture-test']]}],
                         'budget': {'launches': 5, 'repairs': 2, 'concurrency': 2}, 'peer_controllers': [],
                         'activation_request': 'Use bounded delegation for this fixture.', 'peer_active': False,
                         'gauntlet_requested': False, 'peer_state_paths': []}
        self.manifest.update(changes)
        self.manifest_path = root / 'manifest.json'
        self.manifest_path.write_text(json.dumps(self.manifest))
        self.contract = None
        self.packet_extra = []
        self.packet_options = {}

    def put(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)
        return {'path': path, 'sha256': sha(target)}

    def evidence(self, label='synthetic fixture evidence'):
        self.count += 1
        return self.put('evidence/event-%d.txt' % self.count, label)

    def cmd(self, command, data=None, expected=0, extra=None, cli=CLI):
        args = [sys.executable, str(cli), command]
        if command == 'check-audit':
            args += ['--workspace', str(self.root)]
        else:
            args += ['--state', str(self.state)]
        if command == 'init':
            args += ['--manifest', str(self.manifest_path)]
        if data is not None:
            self.count += 1
            path = self.root / ('evidence/input-%d.json' % self.count)
            path.parent.mkdir(exist_ok=True)
            path.write_text(json.dumps(data))
            args += ['--input', str(path)]
        if extra:
            args += extra
        result = subprocess.run(args, capture_output=True, text=True)
        assert result.returncode == expected, (args, result.returncode, result.stdout, result.stderr)
        parsed = json.loads(result.stdout)
        if command == 'init' and expected == 0:
            self.contract = parsed['contract_sha256']
        return parsed

    def init(self):
        return self.cmd('init')

    def approve(self):
        return self.cmd('approve', {'contract_sha256': self.contract, 'evidence': self.evidence('Fixture approval of exact digest')},
                        extra=['--contract-sha', self.contract])

    def launch_data(self, task='T1', launch=None, role='worker', omit=()):
        launch = launch or task + '-1'
        return {'contract_sha256': self.contract, 'launch_id': launch, 'role': role,
                'task_id': task if role == 'worker' else None, 'read_only': role == 'critic',
                'requested_identity': {'model': None, 'reasoning_effort': None}, 'runtime_available': True,
                'handoff': self.handoff(task, launch, role, omit)}

    def handoff(self, task, launch, role, omit=()):
        """The exact assignment text a parent would deliver, built from the approved contract."""
        m = self.manifest
        lines = [brief(role), 'run_id: ' + m['run_id'], 'launch_id: ' + launch, 'contract_sha256: %s' % self.contract,
                 'designated repair owner: fixture-writer']
        handoff, reads = {}, []
        if role == 'worker':
            spec = next((t for t in m['tasks'] if t['id'] == task), None)
            if spec:
                lines += ['task_id: ' + task] + ['criterion: ' + c for c in spec['criteria']] + ['output: ' + o for o in spec['outputs']]
                reads = spec['reads']
        else:
            packet = self.packet(**self.packet_options)
            subject = self.cmd('status')['subject_sha256']
            lines += ['subject_sha256: ' + subject, 'packet: %s sha256 %s revision %s' % (packet['path'], packet['sha256'], self.revision)]
            lines += ['criterion: ' + c for c in m['integration_criteria']]
            reads = [m['plan']['path']] + [i['path'] for i in m['inputs']]
            self.count += 1
            handoff = {'packet': packet, 'return_example': self.put('evidence/example-%d.json' % self.count,
                                                                    json.dumps(self.review_example(launch, subject)))}
        lines += ['read: %s sha256 %s' % (p, sha(self.root / p)) for p in reads if (self.root / p).is_file()]
        lines = [line for line in lines if not any(o in line for o in omit)]
        self.count += 1
        handoff['assignment'] = self.put('evidence/assignment-%d.txt' % self.count, '\n'.join(lines))
        return handoff

    def packet(self, members=None, revision='HEAD', commit=True):
        """Freeze the critic's packet: commit the members, then list each with its hash and Git revision."""
        m = self.manifest
        if members is None:
            members = [m['plan']['path']] + [i['path'] for i in m['inputs']] + m['integration_outputs'] + self.packet_extra
            members = [p for p in members if (self.root / p).is_file()]
        if commit:
            if not (self.root / '.git').exists():
                git(self.root, '-c', 'init.templateDir=', 'init', '-q')
            git(self.root, 'add', '--', *members)
            git(self.root, 'commit', '-q', '--allow-empty', '-m', 'Freeze review packet')
            self.revision = git(self.root, 'rev-parse', 'HEAD') if revision == 'HEAD' else revision
        else:
            self.revision = None if revision == 'HEAD' else revision
        self.count += 1
        return self.put('evidence/packet-%d.json' % self.count, json.dumps(
            {'revision': self.revision, 'files': [{'path': p, 'sha256': sha(self.root / p)} for p in members]}))

    def review_example(self, launch, subject):
        evidence = self.evidence('Representative critic return in the receipt form the parent will submit')
        return {'contract_sha256': self.contract, 'launch_id': launch, 'worker_id': 'host-assigned-child-id',
                'subject_sha256': subject, 'verdict': 'accepted', 'read_only': True, 'reported_writes': [], 'findings': [],
                'commands': [{'argv': argv, 'exit_code': 0, 'evidence': evidence} for argv in self.manifest['integration_checks']],
                'evidence': evidence}

    def launch(self, task='T1', launch=None, role='worker'):
        data = self.launch_data(task, launch, role)
        result = self.cmd('launch', data)
        return data, result

    def observe_data(self, launch, worker=None):
        return {'contract_sha256': self.contract, 'launch_id': launch, 'worker_id': worker or 'fixture-child-' + launch,
                'host': 'native', 'observed_identity': {'model': None, 'reasoning_effort': None},
                'evidence': self.evidence('Synthetic observation. Not native execution evidence.')}

    def observe(self, launch, worker=None):
        data = self.observe_data(launch, worker)
        self.cmd('observe', data)
        return data

    def complete_data(self, task='T1', launch=None, status='success'):
        launch = launch or task + '-1'
        task_obj = next(t for t in self.manifest['tasks'] if t['id'] == task)
        evidence = self.evidence('Synthetic task return')
        return {'contract_sha256': self.contract, 'task_id': task, 'launch_id': launch,
                'worker_id': 'fixture-child-' + launch, 'status': status,
                'artifacts': [self.put(path, 'output ' + task) for path in task_obj['outputs']],
                'reported_writes': task_obj['outputs'], 'criteria': [{'name': 'fixture check', 'status': 'pass', 'evidence': evidence}],
                'commands': [{'argv': ['fixture-test'], 'exit_code': 0, 'evidence': evidence}], 'evidence': evidence}

    def finish_task(self, task='T1', launch=None):
        launch = launch or task + '-1'
        self.launch(task, launch)
        self.observe(launch)
        data = self.complete_data(task, launch)
        self.cmd('complete', data)
        return data

    def integrate_data(self):
        evidence = self.evidence('Synthetic parent integration and fixture tests')
        return {'contract_sha256': self.contract, 'parent_id': 'fixture-parent',
                'integrated_artifacts': [self.put('combined.txt', 'integrated a+b')], 'reported_writes': ['combined.txt'],
                'criteria': [{'name': 'integration test', 'status': 'pass', 'evidence': evidence}],
                'commands': [{'argv': ['fixture-integration-test'], 'exit_code': 0, 'evidence': evidence}], 'evidence': evidence}

    def integrate(self):
        return self.cmd('integrate', self.integrate_data())

    def review_data(self, launch='critic-1'):
        result = self.cmd('status')
        evidence = self.evidence('Synthetic fresh critique')
        return {'contract_sha256': self.contract, 'launch_id': launch, 'worker_id': 'fixture-child-' + launch,
                'subject_sha256': result['subject_sha256'], 'verdict': 'accepted', 'read_only': True,
                'reported_writes': [], 'findings': [],
                'commands': [{'argv': argv, 'exit_code': 0, 'evidence': evidence} for argv in self.manifest['integration_checks']],
                'evidence': evidence}

    def review(self):
        self.launch(task=None, launch='critic-1', role='critic')
        self.observe('critic-1')
        return self.cmd('review', self.review_data())

    def prepare(self):
        self.init()
        self.approve()

    def finish(self):
        self.finish_task('T1')
        self.finish_task('T2')
        self.integrate()
        review = self.review()
        return self.cmd('finalize', {'contract_sha256': self.contract, 'parent_id': 'fixture-parent',
                                    'subject_sha256': review['subject_sha256'], 'review_sha256': review['review_sha256']})


class AgentOpsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='agent-ops-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.run = Run(self.root)

    def test_public_lifecycle_and_one_terminal(self):
        r = self.run
        r.prepare()
        result = r.finish()
        self.assertEqual(result['terminal']['status'], 'complete')
        self.assertEqual(result['launches_used'], 3)
        log = r.state.with_name('run-log.jsonl')
        original = log.read_bytes()
        last = json.loads(original.splitlines()[-1])
        self.assertEqual(last, {'event': 'terminal', 'state': 'accepted-and-synthesized'})
        self.assertEqual(sum(json.loads(x)['event'] == 'terminal' for x in original.splitlines()), 1)
        r.cmd('status'); r.cmd('resume'); r.cmd('validate')
        r.cmd('stop', {'reason': 'late stop'})
        r.cmd('revoke', {'reason': 'late revoke'})
        self.assertEqual(log.read_bytes(), original)
        self.assertEqual(r.cmd('status')['terminal']['status'], 'complete')

    def test_no_dispatch_before_approval(self):
        r = self.run
        r.init()
        r.cmd('launch', r.launch_data(), expected=1)
        r.cmd('approve', {'contract_sha256': r.contract, 'evidence': r.evidence()}, expected=1, extra=['--contract-sha', '0' * 64])
        self.assertEqual(r.cmd('status')['launches_used'], 0)

    def test_activation_bad_mentions_create_no_state(self):
        bad = ['"Use bounded delegation"', 'Do not use bounded delegation.', 'If useful, use bounded delegation.',
               'Explain bounded delegation.', 'Use bounded delegation, then cancel it.', 'Use bounded delegation and Gauntlet.',
               'Use bounded delegation for this, but do not run it.']
        for text in bad:
            with self.subTest(text=text):
                r = Run(self.root, activation_request=text)
                r.cmd('init', expected=1)
                self.assertFalse(r.state.exists())
                self.assertFalse((self.root / '.agent-ops.lock').exists())

    def test_active_gauntlet_before_state(self):
        self.run.put('peer/state.json', '{"status":"running"}')
        r = Run(self.root, peer_state_paths=['peer/state.json'])
        r.cmd('init', expected=1)
        self.assertFalse(r.state.exists())

    def test_same_launch_retry_and_resume_keep_counters(self):
        r = self.run
        r.prepare()
        data, before = r.launch()
        again = r.cmd('launch', data)
        self.assertEqual(before['launches_used'], again['launches_used'])
        self.assertEqual(r.cmd('resume')['launches_used'], 1)
        changed = dict(data, task_id='T2')
        r.cmd('launch', changed, expected=1)
        r.observe('T1-1')
        returned = r.complete_data()
        r.cmd('complete', returned)
        r.cmd('complete', returned, expected=1)

    def test_dependency_blocks_worker_and_parent_integration(self):
        tasks = copy.deepcopy(self.run.manifest['tasks'])
        tasks[1]['depends_on'] = ['T1']
        tasks[1]['reads'] += ['a.txt']
        r = Run(self.root, tasks=tasks)
        r.prepare()
        r.cmd('launch', r.launch_data('T2'), expected=1)
        r.cmd('integrate', r.integrate_data(), expected=1)
        r.finish_task('T1')
        r.launch('T2')

    def test_output_overlap_traversal_and_symlink(self):
        for bad_path, code in [('a.txt', 2), ('../escape.txt', 2), ('link/escape.txt', 1)]:
            with self.subTest(path=bad_path):
                tasks = copy.deepcopy(self.run.manifest['tasks'])
                tasks[1]['outputs'] = [bad_path]
                if bad_path.startswith('link'):
                    (self.root / 'link').symlink_to('/tmp', target_is_directory=True)
                r = Run(self.root, tasks=tasks)
                r.cmd('init', expected=code)
                self.assertFalse(r.state.exists())

    def test_state_plan_and_inputs_protected(self):
        for path in ['plan.txt', 'input.txt', '.fable-advisor/runs/demo/run-manifest.json', 'evidence/output.txt']:
            tasks = copy.deepcopy(self.run.manifest['tasks'])
            tasks[0]['outputs'] = [path]
            r = Run(self.root, tasks=tasks)
            r.cmd('init', expected=2)

    def test_plan_and_manifest_drift(self):
        r = self.run
        r.prepare()
        (self.root / 'plan.txt').write_text('changed')
        r.cmd('launch', r.launch_data(), expected=1)
        r.cmd('validate', expected=1)
        r.cmd('stop', {'reason': 'drift shutdown'})

    def test_failed_command_and_criterion_cannot_claim_success(self):
        r = self.run
        r.prepare(); r.launch(); r.observe('T1-1')
        data = r.complete_data()
        bad = copy.deepcopy(data); bad['commands'][0]['exit_code'] = 1
        r.cmd('complete', bad, expected=1)
        bad = copy.deepcopy(data); bad['criteria'][0]['status'] = 'fail'
        r.cmd('complete', bad, expected=1)
        bad = copy.deepcopy(data); bad['artifacts'][0]['sha256'] = '0' * 64
        r.cmd('complete', bad, expected=1)
        bad = copy.deepcopy(data); bad['evidence']['path'] = 'evidence/missing.txt'
        r.cmd('complete', bad, expected=1)
        r.cmd('complete', data)

    def test_failed_return_blocks_critic_and_can_repair(self):
        r = self.run
        r.prepare(); r.launch(); r.observe('T1-1')
        bad = r.complete_data(status='failed')
        bad['commands'][0]['exit_code'] = 1
        bad['criteria'][0]['status'] = 'fail'
        r.cmd('complete', bad)
        r.cmd('launch', r.launch_data(None, 'critic-1', 'critic'), expected=1)
        r.launch('T1', 'T1-2'); r.observe('T1-2')
        repaired = r.complete_data('T1', 'T1-2')
        repaired['artifacts'] = [r.put('a.txt', 'Changed repaired bytes')]
        r.cmd('complete', repaired)
        self.assertNotEqual(bad['artifacts'][0]['sha256'], repaired['artifacts'][0]['sha256'])
        self.assertEqual(r.cmd('status')['repairs_used'], 1)

    def test_failed_child_continuation_reuses_id_only_for_same_task(self):
        r = self.run
        r.prepare(); r.launch(); r.observe('T1-1')
        failed = r.complete_data(status='failed')
        failed['criteria'][0]['status'] = 'fail'
        r.cmd('complete', failed)
        r.launch('T1', 'T1-2')
        same = r.observe_data('T1-2', 'fixture-child-T1-1')
        r.cmd('observe', same, expected=1)  # no inspected lineage: a fresh child is required
        lineage = r.evidence('Synthetic native resume lineage')
        r.cmd('observe', dict(same, continuation_evidence=lineage))
        done = r.complete_data('T1', 'T1-2'); done['worker_id'] = 'fixture-child-T1-1'
        r.cmd('complete', done)
        (self.root / lineage['path']).write_text('edited lineage receipt')  # a stale lineage receipt cannot stay accepted
        r.cmd('status', expected=1)
        (self.root / lineage['path']).write_text('Synthetic native resume lineage')
        self.assertEqual(r.cmd('status')['repairs_used'], 1)
        r.launch('T2', 'T2-1')  # unrelated task cannot take the continued ID
        r.cmd('observe', dict(r.observe_data('T2-1', 'fixture-child-T1-1'), continuation_evidence=r.evidence('lineage')), expected=1)
        r.observe('T2-1'); r.cmd('complete', r.complete_data('T2', 'T2-1')); r.integrate()
        r.launch(None, 'critic-1', 'critic')  # a critic is never a continued worker
        r.cmd('observe', dict(r.observe_data('critic-1', 'fixture-child-T1-1'), continuation_evidence=r.evidence('lineage')), expected=1)

    def test_return_binding_and_scope(self):
        r = self.run
        r.prepare(); r.launch(); r.observe('T1-1')
        good = r.complete_data()
        for field, value in [('task_id', 'T2'), ('worker_id', 'wrong'), ('contract_sha256', '0' * 64), ('reported_writes', ['unauthorized.txt'])]:
            bad = dict(good, **{field: value})
            r.cmd('complete', bad, expected=1)
        r.cmd('complete', good)

    def test_concurrency_exhaustion_is_terminal(self):
        r = Run(self.root, budget={'launches': 5, 'repairs': 2, 'concurrency': 1})
        r.prepare(); r.launch()
        r.cmd('launch', r.launch_data('T2'), expected=1)
        self.assertEqual(r.cmd('status')['terminal']['status'], 'budget-exhausted')
        recovered = r.cmd('observe', r.observe_data('T1-1'))
        self.assertEqual(recovered['terminal']['status'], 'budget-exhausted')
        self.assertEqual(recovered['launches_used'], 1)

    def test_launch_and_repair_exhaustion_is_terminal(self):
        r = Run(self.root, budget={'launches': 1, 'repairs': 0, 'concurrency': 2})
        r.prepare()
        r.cmd('launch', r.launch_data('T1'), expected=1)
        status = r.cmd('status')
        self.assertEqual(status['terminal']['status'], 'budget-exhausted')
        self.assertIn('1 launches remain but the approved scope still needs at least 3', status['terminal']['reason'])
        self.assertEqual(status['launches_used'], 0)

    def test_unavailable_and_model_mismatch_are_blocked(self):
        r = self.run
        r.prepare()
        data = r.launch_data(); data['requested_identity']['model'] = 'explicit-fixture-model'
        r.cmd('launch', data)
        obs = r.observe_data('T1-1'); obs['observed_identity']['model'] = 'different-fixture-model'
        r.cmd('observe', obs, expected=1)
        self.assertEqual(r.cmd('status')['terminal']['status'], 'blocked')

    def test_unavailable_runtime_never_launches(self):
        r = self.run; r.prepare()
        data = r.launch_data(); data['runtime_available'] = False
        r.cmd('launch', data, expected=1)
        result = r.cmd('status')
        self.assertEqual(result['launches_used'], 0)
        self.assertEqual(result['terminal']['status'], 'blocked')

    def test_revocation_and_terminal_idempotency(self):
        r = self.run; r.prepare()
        r.cmd('revoke', {'reason': 'User revoked delegation'})
        state = r.state.read_bytes()
        r.cmd('revoke', {'reason': 'duplicate'})
        self.assertEqual(r.state.read_bytes(), state)
        r.cmd('launch', r.launch_data(), expected=1)
        r.cmd('approve', {'contract_sha256': r.contract, 'evidence': r.evidence()}, expected=1, extra=['--contract-sha', r.contract])

    def test_critic_is_fresh_readonly_and_exact(self):
        r = self.run; r.prepare()
        r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        r.launch(None, 'critic-1', 'critic')
        r.cmd('observe', r.observe_data('critic-1', 'fixture-child-T1-1'), expected=1)
        r.observe('critic-1')
        data = r.review_data()
        for field, value in [('read_only', False), ('reported_writes', ['a.txt']), ('subject_sha256', '0' * 64)]:
            r.cmd('review', dict(data, **{field: value}), expected=1)
        (self.root / 'combined.txt').write_text('critic altered candidate')
        r.cmd('review', data, expected=1)

    def test_artifact_drift_invalidates_review(self):
        r = self.run; r.prepare()
        r.finish_task('T1'); r.finish_task('T2'); r.integrate(); result = r.review()
        (self.root / 'a.txt').write_text('drift')
        r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent', 'subject_sha256': result['subject_sha256'], 'review_sha256': result['review_sha256']}, expected=1)

    def test_empty_audit_rejected_all_ten_and_high_accepted(self):
        r = self.run
        r.cmd('check-audit', {'controls': []}, expected=2)
        evidence = r.evidence('Observed control facts')
        data = {'controls': [{'id': name, 'status': 'pass', 'evidence': [evidence], 'findings': []} for name in CONTROLS]}
        data['controls'][0].update(status='fail', findings=[{'severity': 'high', 'detail': 'Observed outcome defect'}])
        data['controls'][1].update(status='fail', findings=[{'severity': 'blocker', 'detail': 'Observed evidence defect'}])
        result = r.cmd('check-audit', data)
        self.assertFalse(result['all_pass'])
        self.assertEqual(result['findings'][0]['severity'], 'blocker')
        bad = copy.deepcopy(data); bad['controls'][0]['findings'][0]['severity'] = 'xhigh'
        r.cmd('check-audit', bad, expected=2)

    def test_scoped_audit_reports_unchecked_controls(self):
        r = self.run
        evidence = r.evidence('Observed control facts')
        full = {'controls': [{'id': name, 'status': 'pass', 'evidence': [evidence], 'findings': []} for name in CONTROLS]}
        result = r.cmd('check-audit', full)
        self.assertEqual((result['controls_checked'], result['unchecked'], result['all_pass']), (10, [], True))
        r.cmd('check-audit', {'controls': full['controls'][:3]}, expected=2)  # no scope: all ten stay required
        scoped = {'scope': ['authority', 'stops', 'recovery'],
                  'controls': [c for c in full['controls'] if c['id'] in ('authority', 'stops', 'recovery')]}
        result = r.cmd('check-audit', scoped)
        self.assertEqual(result['controls_checked'], 3)
        self.assertEqual(result['unchecked'], [c for c in CONTROLS if c not in scoped['scope']])
        self.assertFalse(result['all_pass'])
        r.cmd('check-audit', dict(scoped, scope=['authority', 'stops']), expected=2)
        r.cmd('check-audit', dict(scoped, scope=['authority', 'stops', 'retries']), expected=2)
        r.cmd('check-audit', dict(scoped, scope=[]), expected=2)

    def test_constrained_imperative_is_positive(self):
        r = Run(self.root, activation_request='Use bounded delegation for the fixture without changing unrelated files; stop after the approved checks.')
        r.init()

    def test_failed_integration_and_missing_approved_checks(self):
        r = self.run; r.prepare(); r.finish_task('T1'); r.finish_task('T2')
        good = r.integrate_data()
        bad = copy.deepcopy(good); bad['criteria'][0]['status'] = 'fail'
        r.cmd('integrate', bad, expected=1)
        bad = copy.deepcopy(good); bad['criteria'][0]['name'] = 'different criterion'
        r.cmd('integrate', bad, expected=1)
        bad = copy.deepcopy(good); bad['commands'] = []
        r.cmd('integrate', bad, expected=1)
        r.cmd('integrate', good)

    def test_missing_task_criterion_or_command(self):
        r = self.run; r.prepare(); r.launch(); r.observe('T1-1')
        good = r.complete_data()
        bad = copy.deepcopy(good); bad['criteria'][0]['name'] = 'unapproved criterion'
        r.cmd('complete', bad, expected=1)
        bad = copy.deepcopy(good); bad['commands'] = []
        r.cmd('complete', bad, expected=1)
        r.cmd('complete', good)

    def test_outstanding_children_keep_peer_open_until_settled(self):
        r = self.run; r.prepare(); r.launch(); r.observe('T1-1')
        result = r.cmd('stop', {'reason': 'Stop authorized work'})
        self.assertEqual(len(result['terminal']['outstanding']), 1)
        log = r.state.with_name('run-log.jsonl')
        self.assertNotEqual(json.loads(log.read_text().splitlines()[-1])['event'], 'terminal')
        self.assertTrue((self.root / '.agent-ops-owner.json').exists())
        data = {'contract_sha256': r.contract, 'launch_id': 'T1-1', 'worker_id': 'fixture-child-T1-1',
                'status': 'cancelled', 'evidence': r.evidence('Synthetic host cancellation result')}
        r.cmd('settle', data)
        self.assertEqual(json.loads(log.read_text().splitlines()[-1]), {'event': 'terminal', 'state': 'cancelled'})
        self.assertFalse((self.root / '.agent-ops-owner.json').exists())
        before = log.read_bytes()
        r.cmd('settle', data)
        self.assertEqual(log.read_bytes(), before)

    def test_failed_task_repair_budget_is_terminal(self):
        r = Run(self.root, budget={'launches': 5, 'repairs': 0, 'concurrency': 2})
        r.prepare(); r.launch(); r.observe('T1-1')
        r.cmd('complete', r.complete_data(status='failed'))
        r.cmd('launch', r.launch_data('T1', 'T1-2'), expected=1)
        self.assertEqual(r.cmd('status')['terminal']['status'], 'budget-exhausted')

    def test_manifest_and_input_drift(self):
        r = self.run; r.prepare()
        original = r.manifest_path.read_bytes()
        r.manifest_path.write_bytes(original + b' ')
        r.cmd('validate', expected=1)
        r.manifest_path.write_bytes(original)
        (self.root / 'input.txt').write_text('changed input')
        r.cmd('validate', expected=1)

    def test_observation_cannot_be_rebound(self):
        r = self.run; r.prepare(); r.launch()
        data = r.observe('T1-1')
        r.cmd('observe', data)
        bad = copy.deepcopy(data); bad['observed_identity']['model'] = 'new claim'
        r.cmd('observe', bad, expected=1)
        self.assertEqual(r.cmd('status')['launches'][0]['observation'], data)

    def test_log_interruption_recovery_keeps_single_terminal(self):
        r = self.run; r.prepare(); r.finish()
        log = r.state.with_name('run-log.jsonl')
        expected = log.read_bytes()
        log.write_bytes(expected.splitlines(keepends=True)[0])
        r.cmd('stop', {'reason': 'Reconcile interrupted close'})
        self.assertEqual(log.read_bytes(), expected)

    def test_commands_are_recorded_never_executed(self):
        marker = self.root / 'must-not-exist.txt'
        tasks = copy.deepcopy(self.run.manifest['tasks'])
        tasks[0]['checks'] = [['touch', str(marker)]]
        r = Run(self.root, tasks=tasks); r.prepare(); r.launch(); r.observe('T1-1')
        data = r.complete_data(); data['commands'][0]['argv'] = ['touch', str(marker)]
        r.cmd('complete', data)
        self.assertFalse(marker.exists())

    def test_rejected_integration_bounded_repair_requires_fresh_review(self):
        tasks = copy.deepcopy(self.run.manifest['tasks'])
        tasks[1]['depends_on'] = ['T1']
        tasks[1]['reads'].append('a.txt')
        r = Run(self.root, tasks=tasks, budget={'launches': 6, 'repairs': 1, 'concurrency': 2})
        r.prepare(); first = r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        rejected = r.review_data(); rejected.update(verdict='rejected', findings=['Synthetic integration defect'])
        old = r.cmd('review', rejected)
        repair = {'contract_sha256': r.contract, 'repair_id': 'repair-1', 'review_sha256': old['review_sha256'],
                  'task_ids': ['T1'], 'reason': 'Fix the rejected same-scope integration', 'owner': 'fixture-writer',
                  'evidence': r.evidence('Synthetic critic finding and bounded repair decision')}
        wrong = dict(repair, task_ids=['unapproved-task'])
        r.cmd('repair', wrong, expected=1)
        r.cmd('repair', dict(repair, owner='fixture-parent'), expected=1)  # the parent may not take over a writer's repair
        r.cmd('repair', {k: v for k, v in repair.items() if k != 'owner'}, expected=1)
        changed = r.cmd('repair', repair)
        self.assertEqual(changed['repairs_used'], 1)
        self.assertIsNone(changed['review_sha256'])
        self.assertEqual(changed['repair_cycles'][0]['affected_task_ids'], ['T1', 'T2'])
        self.assertEqual(r.cmd('repair', repair)['repairs_used'], 1)
        self.assertEqual(changed['repair_cycles'][0]['carried_launch_ids'], [])
        r.cmd('launch', r.launch_data('T2', 'T2-2'), expected=1)
        r.cmd('integrate', r.integrate_data(), expected=1)
        r.cmd('launch', r.launch_data('T1', 'T1-2', omit=('designated repair owner',)), expected=1)
        r.launch('T1', 'T1-2'); r.observe('T1-2')
        fixed = r.complete_data('T1', 'T1-2')
        fixed['artifacts'] = [r.put('a.txt', 'Repaired worker bytes after rejected integration')]
        r.cmd('complete', fixed)
        r.launch('T2', 'T2-2'); r.observe('T2-2')
        dependent = r.complete_data('T2', 'T2-2')
        dependent['artifacts'] = [r.put('b.txt', 'Reverified descendant using repaired T1')]
        r.cmd('complete', dependent)
        integration = r.integrate_data()
        integration['integrated_artifacts'] = [r.put('combined.txt', 'Repaired parent integration')]
        result = r.cmd('integrate', integration)
        self.assertEqual(result['repairs_used'], 1)
        self.assertNotEqual(result['subject_sha256'], old['subject_sha256'])
        r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent',
                          'subject_sha256': old['subject_sha256'], 'review_sha256': old['review_sha256']}, expected=1)
        r.launch(None, 'critic-2', 'critic')
        r.cmd('observe', r.observe_data('critic-2', 'fixture-child-critic-1'), expected=1)
        r.observe('critic-2')
        accepted = r.review_data('critic-2')
        r.cmd('review', dict(accepted, subject_sha256=old['subject_sha256']), expected=1)
        final_review = r.cmd('review', accepted)
        done = r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent',
                                'subject_sha256': final_review['subject_sha256'], 'review_sha256': final_review['review_sha256']})
        self.assertEqual(done['terminal']['status'], 'complete')
        self.assertEqual(done['launches_used'], 6)
        self.assertEqual(done['repairs_used'], 1)
        self.assertEqual(done['launches'][0]['result'], first)
        self.assertNotEqual(first['artifacts'][0]['sha256'], fixed['artifacts'][0]['sha256'])
        ledger = json.loads(r.state.read_text())
        self.assertEqual(len(ledger['reviews']), 2)
        self.assertEqual(ledger['reviews'][0], rejected)
        self.assertNotEqual(ledger['repair_cycles'][0]['archived_integration']['integrated_artifacts'], integration['integrated_artifacts'])
        log = r.state.with_name('run-log.jsonl').read_text().splitlines()
        self.assertEqual(sum(json.loads(line)['event'] == 'terminal' for line in log), 1)

    def test_rejected_integration_repair_exhaustion(self):
        r = Run(self.root, budget={'launches': 6, 'repairs': 0, 'concurrency': 2})
        r.prepare(); r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        rejected = r.review_data(); rejected.update(verdict='rejected', findings=['Synthetic integration defect'])
        old = r.cmd('review', rejected)
        repair = {'contract_sha256': r.contract, 'repair_id': 'repair-1', 'review_sha256': old['review_sha256'],
                  'task_ids': [], 'reason': 'Parent integration-only correction', 'evidence': r.evidence()}
        r.cmd('repair', repair, expected=1)
        result = r.cmd('status')
        self.assertEqual(result['terminal']['status'], 'budget-exhausted')
        self.assertEqual(result['repairs_used'], 0)
        self.assertEqual(result['launches_used'], 3)
        r.cmd('launch', r.launch_data(None, 'critic-2', 'critic'), expected=1)

    def test_integration_only_repair_preserves_workers_and_rejects_active_children(self):
        r = Run(self.root, budget={'launches': 6, 'repairs': 2, 'concurrency': 2})
        r.prepare(); r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        rejected = r.review_data(); rejected.update(verdict='rejected', findings=['Synthetic integration defect'])
        old = r.cmd('review', rejected)
        repair = {'contract_sha256': r.contract, 'repair_id': 'repair-1', 'review_sha256': old['review_sha256'],
                  'task_ids': [], 'reason': 'Parent integration-only correction', 'evidence': r.evidence()}
        # A second outstanding critic blocks invalidation; its old subject remains fixed.
        r.launch(None, 'critic-2', 'critic')
        r.cmd('repair', repair, expected=1)
        r.observe('critic-2')
        rejected2 = r.review_data('critic-2'); rejected2.update(verdict='rejected', findings=['Still rejected'])
        newer = r.cmd('review', rejected2)
        repair['review_sha256'] = newer['review_sha256']
        result = r.cmd('repair', repair)
        self.assertEqual(result['repairs_used'], 2)
        self.assertEqual(result['repair_cycles'][0]['invalidated_launch_ids'], [])
        self.assertEqual(result['repair_cycles'][0]['carried_launch_ids'], ['T1-1', 'T2-1'])
        integration = r.integrate_data()
        integration['integrated_artifacts'] = [r.put('combined.txt', 'Parent-only repaired bytes')]
        r.cmd('integrate', integration)
        r.launch(None, 'critic-3', 'critic'); r.observe('critic-3')
        fresh = r.cmd('review', r.review_data('critic-3'))
        done = r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent',
                                'subject_sha256': fresh['subject_sha256'], 'review_sha256': fresh['review_sha256']})
        self.assertEqual(done['terminal']['status'], 'complete')
        self.assertEqual(done['launches_used'], 5)
        self.assertEqual(done['repairs_used'], 2)

    def test_critic_failed_reproduction_preserved_and_acceptance_requires_checks(self):
        r = Run(self.root, budget={'launches': 4, 'repairs': 1, 'concurrency': 2})
        r.prepare(); r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        rejected = r.review_data()
        rejected.update(verdict='rejected', findings=['Integration check reproduced the defect'])
        rejected['commands'][0]['exit_code'] = 7
        rejected_result = r.cmd('review', rejected)
        r.cmd('validate')
        repair = {'contract_sha256': r.contract, 'repair_id': 'repro-repair',
                  'review_sha256': rejected_result['review_sha256'], 'task_ids': [],
                  'reason': 'Fix the reproduced integration defect', 'evidence': r.evidence()}
        r.cmd('repair', repair)
        integration = r.integrate_data()
        integration['integrated_artifacts'] = [r.put('combined.txt', 'Fixed reproduced integration defect')]
        r.cmd('integrate', integration)
        r.launch(None, 'critic-2', 'critic'); r.observe('critic-2')
        accepted = r.review_data('critic-2')
        missing = copy.deepcopy(accepted); missing['commands'] = []
        r.cmd('review', missing, expected=1)
        failed = copy.deepcopy(accepted); failed['commands'][0]['exit_code'] = 7
        r.cmd('review', failed, expected=1)
        reviewed = r.cmd('review', accepted)
        r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent',
                          'subject_sha256': reviewed['subject_sha256'], 'review_sha256': reviewed['review_sha256']})
        ledger = json.loads(r.state.read_text())
        self.assertEqual(ledger['reviews'][0], rejected)
        self.assertEqual(ledger['reviews'][0]['commands'][0]['exit_code'], 7)
        self.assertEqual(ledger['reviews'][1]['commands'][0]['exit_code'], 0)
        r.cmd('validate')

    def test_recover_already_dispatched_child_observation_after_stop(self):
        r = self.run; r.prepare()
        reserved = r.launch_data()
        reserved['requested_identity'] = {'model': 'fixture-model', 'reasoning_effort': 'fixture-effort'}
        r.cmd('launch', reserved)
        # Synthetic host evidence represents dispatch completed before a parent interruption.
        observed = r.observe_data('T1-1')
        observed['observed_identity'] = dict(reserved['requested_identity'])
        stopped = r.cmd('stop', {'reason': 'Parent interrupted after dispatch, before recording observation'})
        self.assertIsNone(stopped['terminal']['outstanding'][0]['worker_id'])
        r.cmd('launch', r.launch_data('T2'), expected=1)
        recovered = r.cmd('observe', observed)
        self.assertEqual(recovered['terminal']['status'], 'stopped')
        self.assertFalse(recovered['active'])
        self.assertEqual(recovered['launches_used'], 1)
        self.assertEqual(recovered['terminal']['outstanding'][0]['worker_id'], observed['worker_id'])
        self.assertTrue((self.root / '.agent-ops-owner.json').exists())
        log = r.state.with_name('run-log.jsonl')
        self.assertNotEqual(json.loads(log.read_text().splitlines()[-1])['event'], 'terminal')
        r.cmd('observe', observed)
        settled = r.cmd('settle', {'contract_sha256': r.contract, 'launch_id': 'T1-1',
                                  'worker_id': observed['worker_id'], 'status': 'cancelled',
                                  'evidence': r.evidence('Synthetic host confirmed actual recovered child cancelled')})
        self.assertEqual(settled['terminal']['outstanding'], [])
        self.assertFalse((self.root / '.agent-ops-owner.json').exists())
        self.assertEqual(json.loads(log.read_text().splitlines()[-1]), {'event': 'terminal', 'state': 'cancelled'})
        r.cmd('launch', r.launch_data('T2'), expected=1)

    def test_validation_is_readonly(self):
        r = self.run; r.prepare()
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        r.cmd('validate'); r.cmd('resume'); r.cmd('status')
        after = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before, after)


class DispatchGuardTests(unittest.TestCase):
    """Synthetic analogues of the reviewer-dispatch, ledger, citation and transfer incidents."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='agent-ops-guard-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def integrated(self, **changes):
        r = Run(self.root, **changes)
        r.prepare(); r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        return r

    def example(self, r, data, **changes):
        """Replace the handoff's representative return with an edited copy."""
        ref = data['handoff']['return_example']
        body = dict(json.loads((self.root / ref['path']).read_text()), **changes)
        for field in [k for k, v in changes.items() if v is None]:
            del body[field]
        r.count += 1
        data['handoff']['return_example'] = r.put('evidence/edited-example-%d.json' % r.count, json.dumps(body))
        return data

    def finalize(self, r, review):
        return r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent',
                                  'subject_sha256': review['subject_sha256'], 'review_sha256': review['review_sha256']})

    def test_missing_id_stops_before_paid_dispatch_and_complete_return_finalizes(self):
        r = self.integrated()
        before = r.state.read_bytes()
        for omit, message in [(('launch_id: ',), 'launch_id'), (('subject_sha256: ',), 'subject_sha256'),
                              (('read: input.txt',), 'input.txt'), (('Review the approved criteria',), 'role brief')]:
            with self.subTest(omit=omit):
                refused = r.cmd('launch', r.launch_data(None, 'critic-1', 'critic', omit=omit), expected=1)
                self.assertIn(message, refused['error'])
        # The recorded failure: a return without its session identifier. It is refused before any launch.
        r.cmd('launch', self.example(r, r.launch_data(None, 'critic-1', 'critic'), worker_id=None), expected=2)
        r.cmd('launch', self.example(r, r.launch_data(None, 'critic-1', 'critic'), launch_id='critic-9'), expected=1)
        self.assertEqual(r.state.read_bytes(), before)
        self.assertEqual(r.cmd('status')['launches_used'], 2)
        # A worker launch may rehearse its return too; a missing identifier is refused the same way.
        tasks = copy.deepcopy(r.manifest['tasks'])
        (self.root / 'worker').mkdir()
        worker = Run(self.root / 'worker', tasks=tasks)
        worker.prepare()
        data = worker.launch_data()
        evidence = worker.evidence('Representative worker return format')
        good = {'contract_sha256': worker.contract, 'task_id': 'T1', 'launch_id': 'T1-1', 'worker_id': 'host-assigned-child-id',
                'status': 'success', 'artifacts': [{'path': 'a.txt', 'sha256': '0' * 64}], 'reported_writes': ['a.txt'],
                'criteria': [{'name': 'fixture check', 'status': 'pass', 'evidence': evidence}],
                'commands': [{'argv': ['fixture-test'], 'exit_code': 0, 'evidence': evidence}], 'evidence': evidence}
        missing = {k: v for k, v in good.items() if k != 'worker_id'}
        data['handoff']['return_example'] = worker.put('evidence/worker-missing-id.json', json.dumps(missing))
        worker.cmd('launch', data, expected=2)
        data['handoff']['return_example'] = worker.put('evidence/worker-example.json', json.dumps(good))
        worker.cmd('launch', data)
        # The complete critic return passes the same validator at dispatch and at review, then finalizes.
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        review = r.review_data()
        r.cmd('review', {k: v for k, v in review.items() if k != 'worker_id'}, expected=2)
        self.assertEqual(self.finalize(r, r.cmd('review', review))['terminal']['status'], 'complete')

    def test_review_packet_needs_full_manifest_and_git_derived_revision(self):
        r = self.integrated()
        r.put('notes/context.txt', 'Reviewer context that was never committed')
        cases = [
            ({'revision': '0' * 40}, 'does not match the Git-derived revision'),
            ({'members': ['plan.txt', 'input.txt']}, 'missing required members: combined.txt'),
            ({'revision': None}, 'every member is committed unchanged at HEAD'),
            ({'members': ['plan.txt', 'input.txt', 'combined.txt', 'notes/context.txt'], 'commit': False,
              'revision': 'current HEAD'}, 'members differ from Git HEAD'),
        ]
        for options, message in cases:
            with self.subTest(message=message):
                if options.get('revision') == 'current HEAD':  # the earlier cases created the commit
                    options['revision'] = git(self.root, 'rev-parse', 'HEAD')
                r.packet_options = options
                refused = r.cmd('launch', r.launch_data(None, 'critic-1', 'critic'), expected=1)
                self.assertIn(message, refused['error'])
        self.assertEqual(r.cmd('status')['launches_used'], 2)
        r.packet_options = {}
        r.launch(None, 'critic-1', 'critic')
        self.assertEqual(r.cmd('status')['launches'][-1]['packet']['revision'], r.revision)

    def test_uncommitted_packet_is_frozen_by_hashes_with_null_revision(self):
        r = self.integrated()
        self.assertFalse((self.root / '.git').exists())
        r.packet_options = {'commit': False, 'revision': '0' * 40}
        refused = r.cmd('launch', r.launch_data(None, 'critic-1', 'critic'), expected=1)
        self.assertIn('not in a Git work tree', refused['error'])
        r.put('notes/context.txt', 'Uncommitted reviewer context')
        r.packet()  # creates the Git work tree; the next packet adds a member that is not committed
        r.packet_options = {'commit': False, 'members': ['plan.txt', 'input.txt', 'combined.txt', 'notes/context.txt']}
        r.launch(None, 'critic-1', 'critic')
        self.assertIsNone(r.cmd('status')['launches'][-1]['packet']['revision'])

    def test_ledger_counts_children_and_stops_24_remaining_for_25_required(self):
        tasks = [{'id': 'T%d' % i, 'depends_on': [], 'reads': ['plan.txt'], 'outputs': ['out-%d.txt' % i], 'required': True,
                  'criteria': ['fixture check'], 'checks': [['fixture-test']]} for i in range(1, 26)]
        r = Run(self.root, tasks=tasks, budget={'launches': 263, 'repairs': 2, 'concurrency': 30})
        r.prepare(); r.launch('T1'); r.observe('T1-1')
        done = r.complete_data('T1'); done['descendant_launches'] = 238  # the child's own sessions count too
        status = r.cmd('complete', done)
        self.assertEqual(status['launches_used'], 239)
        self.assertEqual(status['launch_balance'], {'remaining': 24, 'needed': 25, 'deliverable': False})
        r.cmd('launch', r.launch_data('T2'), expected=1)
        stopped = r.cmd('status')
        self.assertEqual(stopped['terminal']['status'], 'budget-exhausted')
        self.assertIn('24 launches remain but the approved scope still needs at least 25', stopped['terminal']['reason'])
        self.assertIn('not deliverable', stopped['terminal']['reason'])
        self.assertEqual(stopped['launches_used'], 239)

    def test_optional_work_cannot_spend_the_required_reserve(self):
        tasks = copy.deepcopy(Run(self.root).manifest['tasks'])
        tasks.append({'id': 'T3', 'depends_on': [], 'reads': ['plan.txt'], 'outputs': ['c.txt'], 'required': False,
                      'criteria': ['fixture check'], 'checks': [['fixture-test']]})
        r = Run(self.root, tasks=tasks, budget={'launches': 3, 'repairs': 0, 'concurrency': 2})
        r.prepare()
        refused = r.cmd('launch', r.launch_data('T3'), expected=1)
        self.assertIn('3 reserved for other required work; 3 remain', refused['error'])
        self.assertIn('the run stays open', refused['error'])
        status = r.cmd('status')
        self.assertEqual((status['terminal'], status['launches_used'], status['launches']), (None, 0, []))
        # The reserve the refusal protected still pays for the required work and the critic.
        result = r.finish()
        self.assertEqual((result['terminal']['status'], result['launches_used']), ('complete', 3))

    def test_optional_launch_without_runtime_concurrency_or_repair_is_refused(self):
        tasks = copy.deepcopy(Run(self.root).manifest['tasks'])
        tasks.append({'id': 'T3', 'depends_on': [], 'reads': ['plan.txt'], 'outputs': ['c.txt'], 'required': False,
                      'criteria': ['fixture check'], 'checks': [['fixture-test']]})
        r = Run(self.root, tasks=tasks, budget={'launches': 5, 'repairs': 0, 'concurrency': 1})
        r.prepare()
        unavailable = r.launch_data('T3'); unavailable['runtime_available'] = False
        self.assertIn('unavailable for optional work', r.cmd('launch', unavailable, expected=1)['error'])
        self.assertEqual((r.cmd('status')['terminal'], r.cmd('status')['launches_used']), (None, 0))
        request, _ = r.launch('T1')
        self.assertIn('concurrency budget is in use for optional work', r.cmd('launch', r.launch_data('T3'), expected=1)['error'])
        self.assertEqual(r.cmd('launch', request)['launches_used'], 1)  # an identical replay still returns the record
        r.observe('T1-1'); r.cmd('complete', r.complete_data('T1'))
        r.launch('T3'); r.observe('T3-1'); r.cmd('complete', r.complete_data('T3', status='failed'))
        self.assertIn('repair budget exhausted for optional work', r.cmd('launch', r.launch_data('T3', 'T3-2'), expected=1)['error'])
        self.assertIsNone(r.cmd('status')['terminal'])
        r.finish_task('T2'); r.integrate()
        review = r.review()
        # Another critic after the acceptance is optional work too; the accepted run still finalizes.
        self.assertIn('repair budget exhausted for optional work',
                      r.cmd('launch', r.launch_data(None, 'critic-2', 'critic'), expected=1)['error'])
        result = self.finalize(r, review)
        self.assertEqual((result['terminal']['status'], result['launches_used']), ('complete', 4))

    def test_wrong_citation_is_refused_and_the_existing_assertion_accepted(self):
        lines = ['def test_draft_round():', '    state = start_round(units=1)', '    assert state == "draft"', '',
                 'def test_cap_stops_review():', '    state = run_until_cap(limit=2)', '    assert state == "capped"']
        r = self.integrated()
        r.put('tests/test_rounds.py', '\n'.join(lines) + '\n')
        r.packet_extra = ['tests/test_rounds.py']
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        cite = {'claim': 'Review stops at the cap', 'path': 'tests/test_rounds.py', 'lines': [1, 3],
                'setup': 'a round with a review cap of two', 'action': 'run_until_cap', 'outcome': 'state == "capped"'}
        review = r.review_data()
        for wrong, message in [({}, 'do not contain the stated outcome'), ({'lines': [5, 9]}, 'past the end'),
                               ({'path': 'combined.txt', 'lines': [1, 1]}, 'do not contain'),
                               ({'path': 'tests/other.py'}, 'not a frozen packet member')]:
            with self.subTest(wrong=wrong):
                refused = r.cmd('review', dict(review, citations=[dict(cite, **wrong)]), expected=1)
                self.assertIn(message, refused['error'])
        accepted = r.cmd('review', dict(review, citations=[dict(cite, lines=[5, 7])]))
        self.assertEqual(self.finalize(r, accepted)['terminal']['status'], 'complete')

    def test_external_transfer_needs_a_matching_bundled_approval(self):
        transfers = [{'recipient': 'provider-b', 'purpose': 'reviewer instructions', 'paths': ['plan.txt', 'input.txt', 'evidence']},
                     {'recipient': 'provider-b', 'purpose': 'independent review',
                      'paths': ['plan.txt', 'input.txt', 'combined.txt', 'evidence']}]
        r = self.integrated(transfers=transfers)
        for recipient, purpose, message in [('provider-b', 'reviewer instructions', 'needs new approval for: combined.txt'),
                                            ('provider-c', 'independent review', 'no approved transfer to provider-c')]:
            data = r.launch_data(None, 'critic-1', 'critic')
            data['handoff'].update(recipient=recipient, purpose=purpose)
            self.assertIn(message, r.cmd('launch', data, expected=1)['error'])
        data = r.launch_data(None, 'critic-1', 'critic')
        data['handoff'].update(recipient='provider-b', purpose='independent review')
        r.cmd('launch', data)

    def test_reserved_child_sessions_count_before_dispatch(self):
        r = Run(self.root, budget={'launches': 3, 'repairs': 0, 'concurrency': 2})
        r.prepare()
        data = r.launch_data(); data['reserved_descendants'] = 1
        refused = r.cmd('launch', data, expected=1)
        self.assertIn('launch needs 2 slots with 2 reserved for other required work; 3 remain', refused['error'])
        status = r.cmd('status')
        self.assertEqual((status['terminal'], status['launches_used']), (None, 0))
        # The refusal left no record, so the same launch ID reserves without children and the run finishes.
        result = r.finish()
        self.assertEqual((result['terminal']['status'], result['launches_used']), ('complete', 3))

    def test_child_reservations_reconcile_and_an_overrun_stays_recorded(self):
        r = Run(self.root, budget={'launches': 4, 'repairs': 0, 'concurrency': 2})
        r.prepare()
        data = r.launch_data(); data['reserved_descendants'] = 1
        self.assertEqual(r.cmd('launch', data)['launches_used'], 2)  # an outstanding reservation holds its children
        self.assertEqual(r.launch('T2')[1]['launches_used'], 3)
        r.observe('T1-1'); r.observe('T2-1')
        self.assertEqual(r.cmd('complete', r.complete_data())['launches_used'], 2)  # the child started none
        over = r.complete_data('T2'); over['descendant_launches'] = 3
        r.cmd('complete', over, expected=1)
        stopped = r.cmd('status')
        self.assertEqual((stopped['launches_used'], stopped['terminal']['status']), (5, 'budget-exhausted'))
        self.assertIn('5 of 4', stopped['terminal']['reason'])
        self.assertEqual(stopped['launches'][1]['descendant_launches'], 3)

    def test_review_over_the_cap_cannot_finalize(self):
        r = self.integrated(budget={'launches': 3, 'repairs': 0, 'concurrency': 2})
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        review = dict(r.review_data(), descendant_launches=1)
        r.cmd('review', review, expected=1)
        result = r.cmd('status')
        self.assertEqual((result['launches_used'], result['launch_balance']['remaining']), (4, -1))
        r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent', 'subject_sha256': result['subject_sha256'],
                           'review_sha256': result['review_sha256']}, expected=1)
        self.assertEqual(r.cmd('status')['terminal']['status'], 'budget-exhausted')

    def test_optional_prerequisite_of_required_work_is_reserved(self):
        def tasks(extra):
            base = [{'id': 'T1', 'depends_on': [], 'reads': ['plan.txt'], 'outputs': ['a.txt'], 'required': False,
                     'criteria': ['fixture check'], 'checks': [['fixture-test']]},
                    {'id': 'T2', 'depends_on': ['T1'], 'reads': ['plan.txt', 'a.txt'], 'outputs': ['b.txt'], 'required': True,
                     'criteria': ['fixture check'], 'checks': [['fixture-test']]}]
            return base + extra
        unrelated = [{'id': 'T3', 'depends_on': [], 'reads': ['plan.txt'], 'outputs': ['c.txt'], 'required': False,
                      'criteria': ['fixture check'], 'checks': [['fixture-test']]}]
        r = Run(self.root, tasks=tasks(unrelated), budget={'launches': 3, 'repairs': 0, 'concurrency': 2})
        r.prepare()
        refused = r.cmd('launch', r.launch_data('T3'), expected=1)
        self.assertIn('3 reserved for other required work; 3 remain', refused['error'])
        self.assertIsNone(r.cmd('status')['terminal'])
        # The optional prerequisite T1 is on the required path, so the same run funds it, T2 and the critic.
        r.finish_task('T1'); r.finish_task('T2'); r.integrate()
        self.assertEqual(self.finalize(r, r.review())['terminal']['status'], 'complete')

    def test_assume_unchanged_cannot_hide_changed_packet_bytes(self):
        r = self.integrated()
        r.put('notes/context.txt', 'Committed reviewer context')
        r.packet_extra = ['notes/context.txt']
        r.packet()
        git(self.root, 'update-index', '--assume-unchanged', 'notes/context.txt')
        r.put('notes/context.txt', 'Changed bytes hidden from git status')
        self.assertEqual(git(self.root, 'status', '--porcelain', '--', 'notes/context.txt'), '')
        r.packet_options = {'commit': False, 'revision': git(self.root, 'rev-parse', 'HEAD')}
        refused = r.cmd('launch', r.launch_data(None, 'critic-1', 'critic'), expected=1)
        self.assertIn('members differ from Git HEAD', refused['error'])

    def test_any_packet_member_change_blocks_review_and_finalize(self):
        r = self.integrated()
        r.put('notes/context.txt', 'Frozen reviewer context')
        r.packet_extra = ['notes/context.txt']
        r.launch(None, 'critic-1', 'critic'); r.observe('critic-1')
        review = r.review_data()
        r.put('notes/context.txt', 'Changed after the critic launch')
        self.assertIn('notes/context.txt', r.cmd('review', review, expected=1)['error'])
        r.put('notes/context.txt', 'Frozen reviewer context')
        accepted = r.cmd('review', review)
        r.put('notes/context.txt', 'Changed after the review')
        r.cmd('finalize', {'contract_sha256': r.contract, 'parent_id': 'fixture-parent', 'subject_sha256': accepted['subject_sha256'],
                           'review_sha256': accepted['review_sha256']}, expected=1)
        r.put('notes/context.txt', 'Frozen reviewer context')
        self.assertEqual(self.finalize(r, accepted)['terminal']['status'], 'complete')

    def test_base_release_state_and_literal_request_continue(self):
        """State and launch request made by the base release CLI, then continued by this one."""
        base = subprocess.run(['git', '-C', str(CLI.parents[3]), 'show', BASE + ':skills/agent-ops/scripts/agent_ops.py'], capture_output=True)
        if base.returncode:
            self.skipTest('base release %s is not in this checkout' % BASE)
        holder = tempfile.TemporaryDirectory(prefix='agent-ops-base-')
        self.addCleanup(holder.cleanup)
        old = Path(holder.name) / 'agent_ops.py'
        old.write_bytes(base.stdout)
        r = Run(self.root)  # no transfers key: an ordinary job with no external transfer
        r.cmd('init', cli=old)
        r.cmd('approve', {'contract_sha256': r.contract, 'evidence': r.evidence('Fixture approval')},
              extra=['--contract-sha', r.contract], cli=old)
        legacy = {k: v for k, v in r.launch_data().items() if k != 'handoff'}
        r.cmd('launch', legacy, cli=old)
        r.cmd('observe', r.observe_data('T1-1'), cli=old)
        r.cmd('validate')
        self.assertEqual(r.cmd('launch', legacy)['launches_used'], 1)  # the literal request replays
        r.cmd('launch', r.launch_data(), expected=1)  # adding a handoff is not the recorded request
        r.cmd('launch', dict(legacy, task_id='T2', launch_id='T2-1'), expected=2)  # a new launch needs a handoff
        r.cmd('complete', r.complete_data())
        r.finish_task('T2'); r.integrate()
        self.assertEqual(self.finalize(r, r.review())['terminal']['status'], 'complete')

if __name__ == '__main__':
    unittest.main()
