"""Public CLI tests. Fixtures are newly authored, isolated and intentionally fictional."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

CLI = Path(os.environ.get('PROOFLOOP_TEST_CLI', str(Path(__file__).resolve().parents[2] / 'skills/proofloop/scripts/proofloop.py')))

def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

def filehash(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

class PublicCLI(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'source.txt').write_text('A1=12 B2=7 C3=9\n')
        (self.root / 'candidate.csv').write_text('id,units\nA1,12\nB2,7\n')
        (self.root / 'check.py').write_text("import csv,sys\nrows=list(csv.DictReader(open('candidate.csv')))\nexpected=[{'id':'A1','units':'12'},{'id':'B2','units':'7'},{'id':'C3','units':'9'}]\nok=rows==expected and sum(int(r['units']) for r in rows)==28\nprint('PASS' if ok else 'FAIL')\nsys.exit(0 if ok else 1)\n")
        self.c = {'version': 2, 'run_id': 'fictional-run', 'project': 'fictional-project', 'task_id': 'fictional-task', 'goal': 'Produce all three rows and obtain release approval', 'family': 'structured', 'privacy_class': 'internal', 'workspace': str(self.root), 'deliverables': ['candidate.csv'], 'sources': [{'path': 'source.txt', 'sha256': filehash(self.root / 'source.txt')}], 'dependencies': [], 'prohibited_actions': ['network', 'promotion'], 'allowed_actions': ['draft', 'execute', 'verify', 'record_observation', 'create_lesson', 'curate', 'retrieve', 'transfer'], 'learning': 'workspace_ledger', 'learning_eligibility': {'eligible': True, 'excluded_domains': [], 'classification_ref': 'fictional-host-classification'}, 'storage': 'task_local', 'criteria': [{'id': 'rows', 'description': 'Exact three rows and total28', 'required': True, 'method': 'E3', 'verifier': 'csv', 'predicate': {'exit_code': 0}}, {'id': 'output', 'description': 'Known complete checker output', 'required': True, 'method': 'E3', 'verifier': 'csv', 'predicate': {'exit_code': 0, 'stdout_sha256': hashlib.sha256(b'PASS\n').hexdigest()}}, {'id': 'release', 'description': 'Current direct human legibility approval', 'required': True, 'method': 'E2', 'verifier': None, 'predicate': None}], 'verifiers': [{'id': 'csv', 'argv': [sys.executable, '-I', str(self.root / 'check.py')], 'executable_sha256': filehash(sys.executable), 'cwd': '.', 'env': {}, 'pins': [{'path': 'check.py', 'sha256': filehash(self.root / 'check.py')}], 'configuration': digest({}), 'test_data': digest(['A1', 12, 'B2', 7, 'C3', 9]), 'timeout_ms': 1500, 'output_cap_bytes': 4096, 'containment': 'process_group', 'concurrent_mutation': 'host_exclusive'}], 'budgets': {'drafts': 3, 'executions': 2, 'verifiers': 2, 'tool_calls': 20, 'minutes': 30, 'learning_records': 2, 'candidates': 1, 'policy_promotions': 0}, 'deadline_ms': int(time.time() * 1000) + 1800000, 'budget_scope': 'adapter_only', 'verification_plan': {'initial_invocations': 1, 'repair_invocations': 1, 'final_invocations': 0}, 'best_effort': False}
        self.state = None
    def call(self, cmd, data, ok=True):
        p = subprocess.run([sys.executable, str(CLI)] + cmd.split(), input=json.dumps(data).encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15)
        if os.environ.get('PROOFLOOP_TEST_LOG'):
            with open(os.environ['PROOFLOOP_TEST_LOG'], 'a') as log:
                log.write(json.dumps({'test': self.id(), 'command': [sys.executable, str(CLI)] + cmd.split(), 'input': data, 'exit': p.returncode, 'stdout': p.stdout.decode(), 'stderr': p.stderr.decode()}) + '\n')
        self.assertEqual(p.returncode, 0 if ok else 2, (cmd, p.stdout.decode(), p.stderr.decode()))
        return json.loads(p.stdout if ok else p.stderr)
    def envelope(self, payload=None):
        d = {'workspace': str(self.root), 'store': 'state.json', 'expected_generation': self.state['generation'] if self.state else 0, 'expected_digest': self.state['digest'] if self.state else None}
        if payload is not None:
            d['payload'] = payload
        return d
    def init(self):
        self.state = self.call('contract init', self.envelope(self.c)); return self.state
    def write(self, command, payload):
        self.state = self.call(command, self.envelope(payload)); return self.state
    def draft(self, n=1):
        self.write('step reserve', {'operation_id': 'draft' + str(n), 'run_id': self.c['run_id'], 'revision': n, 'kind': 'draft'})
        self.write('step record', {'operation_id': 'draft' + str(n), 'run_id': self.c['run_id'], 'revision': n, 'outcome': 'completed', 'observations': []})
    def verify(self, name='v1'):
        return self.write('verify', {'operation_id': name, 'run_id': self.c['run_id'], 'revision': self.state['revision'], 'verifier': 'csv'})
    def correct(self):
        (self.root / 'candidate.csv').write_text('id,units\nA1,12\nB2,7\nC3,9\n')
    def lesson(self):
        return {'version': 2, 'id': 'lesson-a', 'revision': 1, 'type': 'candidate_lesson', 'status': 'candidate', 'project': self.c['project'], 'task_id': self.c['task_id'], 'family': 'structured', 'privacy_class': 'internal', 'scope': ['csv'], 'created_ms': int(time.time() * 1000), 'expires_ms': None, 'provenance': 'local', 'content': {'trigger': 'Finite rows copied to CSV', 'method': 'Check exact rows plus total', 'applicability': 'This project CSV exports', 'exceptions': 'Sources with intentional filtering', 'disconfirming_evidence': 'One worked case only', 'benefit_hypothesis': 'Might catch omissions', 'reuse_check': 'Compare next authorized export against independent literal rows', 'key': 'csv_check', 'value': 'exact_rows'}, 'dependencies': [self.c['sources'][0]['sha256']], 'privacy_review': 'host_reviewed'}
    def decision(self, r, action):
        return {'action': action, 'record_id': r['id'], 'revision': r['revision'], 'safe_digest': digest(r), 'project': self.c['project'], 'task_id': self.c['task_id'], 'decision_ref': 'fictional-current-user-decision'}
    def add_lesson(self):
        r = self.lesson(); self.write('lesson transition', {'action': 'add', 'record': r, 'decision': self.decision(r, 'add')}); return r
    def test_help_and_all_original_operations(self):
        p = subprocess.run([sys.executable, str(CLI), '--help'], capture_output=True); self.assertEqual(p.returncode, 0)
        self.assertTrue(self.call('contract validate', self.c)['valid'])
        r = self.lesson(); self.assertTrue(self.call('lesson validate', r)['valid'])
        self.assertEqual(self.call('lesson identity', r)['sha256'], digest(r))
        self.assertEqual(self.call('lesson redact-preview', r)['transformations'], 0)
        self.assertEqual(self.call('lesson conflicts', {'records': [r]})['structured_conflicts'], [])
        self.assertTrue(self.call('contract check-action', {'contract': self.c, 'action': 'draft'})['eligible'])
        self.assertTrue(self.call('audit compare-cases', {'cases': [{'id': 'x', 'actual': 2, 'expected': 2}]})['all_matched'])
        self.assertEqual(self.call('transfer preview', {'records': [r], 'destination_project': 'elsewhere'})['bundle']['records'][0]['provenance'], 'imported_quarantined')
    def test_complete_omission_repair_and_human_gate(self):
        self.init(); self.draft(); self.verify()
        self.assertFalse(self.call('report', self.envelope())['criteria'][0]['passed'])
        self.correct(); self.draft(2)
        self.assertFalse(self.call('report', self.envelope())['criteria'][0]['fresh'])
        self.verify('v2'); report = self.call('report', self.envelope())
        self.assertEqual([x['passed'] for x in report['criteria']], [True, True, False])
        self.assertEqual(report['task_outcome'], 'completed_unverified')
        self.write('step reserve', {'operation_id': 'human', 'run_id': self.c['run_id'], 'revision': 2, 'kind': 'observe'})
        self.write('step record', {'operation_id': 'human', 'run_id': self.c['run_id'], 'revision': 2, 'outcome': 'completed', 'observations': [{'criterion': 'release', 'passed': True, 'method': 'E2', 'decision_ref': 'host-checked-current-user-message', 'limits': ['CLI cannot authenticate this human statement']}]})
        report = self.call('report', self.envelope()); self.assertEqual(report['task_outcome'], 'completed_verified'); self.assertEqual(report['spent']['verifiers'], 2)
        self.assertEqual(len(self.state['observations']), 5)
        self.assertFalse(self.state['observations'][0]['passed'])
    def test_mutation_and_imported_e3_cannot_prove(self):
        self.correct(); self.init(); self.draft(); self.verify()
        (self.root / 'source.txt').write_text('changed')
        self.assertFalse(self.call('report', self.envelope())['criteria'][0]['passed'])
        (self.root / 'source.txt').write_text('A1=12 B2=7 C3=9\n')
        self.write('step reserve', {'operation_id': 'fake', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'observe'})
        self.write('step record', {'operation_id': 'fake', 'run_id': self.c['run_id'], 'revision': 1, 'outcome': 'completed', 'observations': [{'criterion': 'rows', 'passed': True, 'method': 'E3', 'decision_ref': 'untrusted-text', 'limits': []}]})
        self.assertFalse(self.call('report', self.envelope())['criteria'][0]['passed'])
    def test_budget_reuse_wrong_run_and_stale_cas(self):
        self.init(); self.draft(); self.verify(); self.verify('v2')
        before = (self.root / 'state.json').read_bytes()
        self.call('verify', self.envelope({'operation_id': 'v3', 'run_id': self.c['run_id'], 'revision': 1, 'verifier': 'csv'}), False)
        self.assertEqual(before, (self.root / 'state.json').read_bytes())
        self.call('step reserve', self.envelope({'operation_id': 'draft1', 'run_id': self.c['run_id'], 'revision': 2, 'kind': 'draft'}), False)
        self.call('step reserve', self.envelope({'operation_id': 'x', 'run_id': 'wrong', 'revision': 1, 'kind': 'execute'}), False)
        e = self.envelope({'operation_id': 'x', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'execute'}); e['expected_generation'] -= 1
        self.call('step reserve', e, False); self.assertFalse((self.root / 'state.json.lock').exists())
    def test_timeout_and_output_caps(self):
        for script, key in [("import time\ntime.sleep(10)\n", 'timed_out'), ("import sys\nsys.stdout.write('x'*20000)\n", 'truncated')]:
            with self.subTest(key=key):
                if (self.root / 'state.json').exists():
                    (self.root / 'state.json').unlink(); self.state = None
                (self.root / 'check.py').write_text(script)
                self.c['verifiers'][0]['pins'][0]['sha256'] = filehash(self.root / 'check.py'); self.c['verifiers'][0]['timeout_ms'] = 100
                self.init(); self.draft(); self.verify()
                result = self.state['operations'][-1]['capture']; self.assertTrue(result[key]); self.assertFalse(self.state['observations'][-1]['passed']); self.assertLessEqual(result['captured_bytes'], 4096)
    def test_negative_control_expected_exit(self):
        self.c['criteria'][0]['predicate'] = {'exit_code': 1}; self.init(); self.draft(); self.verify()
        report = self.call('report', self.envelope()); self.assertTrue(report['criteria'][0]['passed']); self.assertFalse(report['criteria'][1]['passed'])
    def test_ledger_lifecycle_exact_retrieval_and_exclusion(self):
        self.init(); r = self.add_lesson(); self.assertEqual(self.call('lesson preview', r)['safe_digest'], digest(r))
        bad = self.decision(r, 'approve'); bad['safe_digest'] = '0' * 64
        self.call('lesson transition', self.envelope({'record': r, 'decision': bad, 'action': 'approve'}), False)
        self.write('lesson transition', {'record': r, 'decision': self.decision(r, 'approve'), 'action': 'approve'})
        r = self.state['lessons'][0]; self.assertEqual((r['type'], r['status'], r['revision']), ('approved_advisory', 'approved_advisory', 2))
        request = {'record_id': r['id'], 'decision': self.decision(r, 'retrieve'), 'scope': ['csv'], 'dependencies': r['dependencies']}
        self.assertTrue(self.call('lesson retrieve-check', self.envelope(request))['consistency_only'])
        self.write('lesson transition', {'record': r, 'decision': self.decision(r, 'exclude'), 'action': 'exclude'})
        self.call('lesson retrieve-check', self.envelope(request), False)
        self.assertEqual(len(self.state['history']), 6)
    def test_redaction_and_revise_binding(self):
        self.init(); r = self.add_lesson(); r['content']['method'] = 'Send to fictional@example.test'
        red = self.call('lesson redact-preview', r); self.assertGreater(red['transformations'], 0)
        self.call('lesson preview', r, False)
        revised = red['record']; revised['privacy_review'] = 'host_reviewed'
        self.write('lesson transition', {'record': revised, 'decision': self.decision(revised, 'revise'), 'action': 'revise', 'predecessor_digest': digest(self.state['lessons'][0])})
        self.assertEqual(self.state['lessons'][0]['revision'], 2)
    def test_conflict_expiry_and_cross_project(self):
        a = self.lesson(); b = copy.deepcopy(a); b['id'] = 'b'; b['content']['value'] = 'count_only'
        self.assertEqual(self.call('lesson conflicts', {'records': [a, b]})['structured_conflicts'], [['lesson-a', 'b']])
        b['expires_ms'] = b['created_ms'] + 1; time.sleep(.02)
        self.assertEqual(self.call('lesson conflicts', {'records': [a, b]})['structured_conflicts'], [])
        self.init(); a['project'] = 'other'
        self.call('lesson transition', self.envelope({'action': 'add', 'record': a, 'decision': self.decision(a, 'add')}), False)
    def test_lock_path_and_transient(self):
        self.init(); (self.root / 'state.json.lock').write_text('orphan')
        self.call('step reserve', self.envelope({'operation_id': 'x', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'draft'}), False)
        self.assertEqual((self.root / 'state.json.lock').read_text(), 'orphan')
        (self.root / 'alias.json').symlink_to(self.root / 'state.json'); e = self.envelope(); e['store'] = 'alias.json'; self.call('report', e, False)
        self.c['storage'] = 'transient'; self.c['learning'] = 'ephemeral'; self.state = None
        e = self.envelope(self.c); e.pop('store'); self.state = self.call('contract init', e)
        e = self.envelope({'operation_id': 'd', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'draft'}); e.pop('store'); e['state'] = self.state
        state = self.call('step reserve', e); self.assertEqual(state['spent']['drafts'], 1)
        self.call('verify', e, False)
    def test_none_high_stakes_and_unknown_actions(self):
        c = copy.deepcopy(self.c); c['family'] = 'medical'; self.call('contract validate', c, False)
        c['learning'] = 'none'; self.assertTrue(self.call('contract validate', c)['valid'])
        self.call('contract check-action', {'contract': c, 'action': 'create_lesson'}, False)
        self.call('contract check-action', {'contract': self.c, 'action': 'promote'}, False)
        self.c['learning'] = 'none'; self.init(); self.call('lesson transition', self.envelope({'record': self.lesson(), 'action': 'add', 'decision': self.decision(self.lesson(), 'add')}), False)
    def test_transfer_quarantine_and_tampering(self):
        self.init(); r = self.lesson(); r['content']['method'] = 'Check /home/person/private.csv'
        preview = self.call('transfer preview', {'records': [r], 'destination_project': self.c['project']}); b = preview['bundle']
        self.assertNotIn('/home/person', json.dumps(b)); self.assertEqual(b['records'][0]['privacy_review'], 'pending')
        p = {'bundle': b, 'bundle_digest': preview['bundle_digest'], 'decision_ref': 'current-host-destination-decision', 'destination_project': self.c['project']}
        self.write('transfer apply', p); self.assertEqual(self.state['lessons'][0]['provenance'], 'imported_quarantined')
        p['bundle_digest'] = '0' * 64; self.call('transfer apply', self.envelope(p), False)
    def test_typed_parsing_and_invalid_contracts(self):
        for change in [('budgets', 'drafts', True), ('criteria', None, []), ('learning', None, 'external')]:
            c = copy.deepcopy(self.c)
            if change[1]:
                c[change[0]][change[1]] = change[2]
            else:
                c[change[0]] = change[2]
            self.call('contract validate', c, False)
        p = subprocess.run([sys.executable, str(CLI), 'lesson', 'identity'], input=b'{"version":2,"version":2}', capture_output=True); self.assertEqual(p.returncode, 2); self.assertIn(b'duplicate', p.stderr)
        self.call('audit compare-cases', {'cases': []}, False)
        self.assertFalse(self.call('audit compare-cases', {'cases': [{'id': 'bool', 'actual': True, 'expected': 1}]})['all_matched'])
        self.call('lesson validate', {'version': 2, 'type': 'policy'}, False)
        legacy = {'schema_version': '1.0', 'record_id': 'lesson-a', 'record_type': 'candidate_lesson', 'status': 'candidate', 'created_at': '2026-10-08T00:00:00Z', 'task_id': self.c['task_id'], 'privacy_class': 'internal', 'scope': {'project': self.c['project']}, 'content': {}, 'provenance': []}
        self.assertTrue(self.call('lesson validate', legacy)['conversion_preview_required'])
        proposed = self.lesson(); proposed['provenance'] = 'imported_quarantined'; proposed['privacy_review'] = 'pending'
        self.assertTrue(self.call('lesson validate', {'legacy': legacy, 'proposed': proposed})['valid'])
    def test_clock_global_and_tampered_verifier(self):
        self.c['budget_scope'] = 'global'; self.init()
        self.call('step reserve', self.envelope({'operation_id': 'd', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'draft'}), False)
        (self.root / 'state.json').unlink(); self.state = None; self.c['budget_scope'] = 'adapter_only'; self.init(); self.draft()
        (self.root / 'check.py').write_text('raise SystemExit(0)')
        self.call('verify', self.envelope({'operation_id': 'v', 'run_id': self.c['run_id'], 'revision': 1, 'verifier': 'csv'}), False)
        self.assertEqual(json.loads((self.root / 'state.json').read_text())['spent']['verifiers'], 0)
    def test_e4_composition_and_eligibility(self):
        ep = {'components': ['rows', 'release'], 'held_out': ['release'], 'provenance_groups': {'rows': 'local-deterministic-fixture', 'release': 'direct-human-postcondition'}, 'independence_ref': 'host-checked-independent-postcondition'}
        self.c['criteria'].append({'id': 'robust', 'description': 'Independent repeated and held-out evidence', 'required': True, 'method': 'E4', 'verifier': None, 'predicate': ep})
        self.assertTrue(self.call('contract validate', self.c)['valid'])
        bad = copy.deepcopy(self.c); bad['criteria'][-1]['predicate']['provenance_groups']['release'] = 'local-deterministic-fixture'
        self.call('contract validate', bad, False)
        self.correct(); self.init(); self.draft(); self.verify()
        self.assertFalse(self.call('report', self.envelope())['criteria'][-1]['passed'])
        bad = copy.deepcopy(self.c); bad['family'] = 'Healthcare'; self.call('contract validate', bad, False)
        bad = copy.deepcopy(self.c); bad['learning_eligibility']['eligible'] = False; self.call('contract validate', bad, False)
        bad['learning'] = 'none'; self.assertTrue(self.call('contract validate', bad)['valid'])

    def test_secret_canary_never_published(self):
        canary = 'sk-fictionalCANARY0000000000'
        self.c['verifiers'][0]['env']['API_TOKEN'] = canary
        p = subprocess.run([sys.executable, str(CLI), 'contract', 'init'], input=json.dumps(self.envelope(self.c)).encode(), capture_output=True)
        self.assertEqual(p.returncode, 2); self.assertNotIn(canary.encode(), p.stdout + p.stderr); self.assertFalse((self.root / 'state.json').exists())
        r = self.lesson(); r['content']['method'] = 'Authorization: Bearer fictionalCANARY0000'
        result = self.call('lesson redact-preview', r); self.assertNotIn('fictionalCANARY0000', json.dumps(result))

    def test_every_leaf_rejects_empty_input_and_module_help(self):
        commands = ['contract validate', 'contract init', 'contract check-action', 'step reserve', 'step record', 'verify', 'report', 'lesson validate', 'lesson identity', 'lesson redact-preview', 'lesson conflicts', 'lesson preview', 'lesson transition', 'lesson retrieve-check', 'transfer preview', 'transfer apply', 'audit summary', 'audit compare-cases']
        for command in commands:
            with self.subTest(command=command):
                self.call(command, {}, False)
        p = subprocess.run([sys.executable, '-m', 'skills.proofloop.scripts.proofloop', '--help'], cwd=CLI.parents[3], capture_output=True)
        self.assertEqual(p.returncode, 0)

    def test_creative_preference_direct_scoped_observation(self):
        (self.root / 'poster.txt').write_text('TITLE COLOUR: BLUE')
        self.c['family'] = 'creative_preference'; self.c['deliverables'] = ['poster.txt']; self.c['verifiers'] = []
        self.c['criteria'] = [{'id': 'colour', 'description': 'Direct scoped preference: Use the blue title on this poster.', 'required': True, 'method': 'E2', 'verifier': None, 'predicate': None}]
        self.c['verification_plan'] = {'initial_invocations': 0, 'repair_invocations': 0, 'final_invocations': 0}
        self.init(); self.draft()
        self.write('step reserve', {'operation_id': 'execute', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'execute'})
        self.write('step record', {'operation_id': 'execute', 'run_id': self.c['run_id'], 'revision': 1, 'outcome': 'completed', 'observations': [{'criterion': 'colour', 'passed': True, 'method': 'E2', 'decision_ref': 'fictional-direct-quote-blue-title-only', 'limits': ['Isolated host-declared fixture, not authenticated live user judgment']}]})
        self.assertEqual(self.call('report', self.envelope())['task_outcome'], 'completed_verified')
        r = self.lesson(); r.update(type='user_preference', status='recorded', family='creative_preference', scope=['poster'], content={'quote': 'Use the blue title on this poster.', 'selection_ref': 'fictional-direct-quote-blue-title-only', 'key': 'poster-title-colour', 'value': 'blue'})
        self.write('lesson transition', {'record': r, 'decision': self.decision(r, 'add'), 'action': 'add'})
        self.assertEqual(self.state['lessons'][0]['content']['quote'], 'Use the blue title on this poster.')

    def test_errors_only_audit_preserves_unknown_latency(self):
        examples = json.loads((CLI.parents[1] / 'assets/examples.json').read_text())
        data = examples['paired_audit']
        self.assertEqual(data['selection']['metric'], 'errors')
        self.assertTrue(all(pair[side]['latency_ms'] is None for pair in data['pairs'] for side in ['without', 'with']))
        result = self.call('audit summary', data)
        self.assertEqual(result['counts'], {'helpful': 1, 'neutral': 1, 'harmful': 1, 'indeterminate': 1, 'incomparable': 1})
        self.assertEqual(result['denominators'], {'selected': 5, 'comparable': 4, 'determinate': 3})
        self.assertEqual((result['missing_latency'], result['missing_cost']), (10, 10))
        data['selection']['metric'] = 'errors_then_latency'
        result = self.call('audit summary', data)
        self.assertEqual((result['counts']['neutral'], result['counts']['indeterminate']), (0, 2))
        self.assertEqual(result['denominators']['determinate'], 2)

    def e2_only(self):
        self.c['criteria'] = [self.c['criteria'][-1]]
        self.c['verifiers'] = []
        self.c['verification_plan'] = {'initial_invocations': 0, 'repair_invocations': 0, 'final_invocations': 0}
        self.init(); self.draft()
    def reserve_e2(self):
        self.write('step reserve', {'operation_id': 'human', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'observe'})
    def settle_e2(self):
        self.write('step record', {'operation_id': 'human', 'run_id': self.c['run_id'], 'revision': 1, 'outcome': 'completed', 'observations': [{'criterion': 'release', 'passed': True, 'method': 'E2', 'decision_ref': 'fictional-scoped-human-observation', 'limits': ['Synthetic fixture; no live authentication']}]})
    def test_review_source_drift_blocks_new_dispatch(self):
        self.e2_only(); (self.root / 'source.txt').write_text('changed frozen source')
        before = (self.root / 'state.json').read_bytes()
        self.call('step reserve', self.envelope({'operation_id': 'human', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'observe'}), False)
        self.assertEqual(before, (self.root / 'state.json').read_bytes())
        self.assertEqual(self.call('report', self.envelope())['task_outcome'], 'completed_unverified')
    def test_review_source_drift_preserves_settlement(self):
        self.e2_only(); self.reserve_e2(); spent = copy.deepcopy(self.state['spent'])
        (self.root / 'source.txt').write_text('changed during authorized dispatch')
        self.settle_e2(); result = self.call('report', self.envelope())
        self.assertEqual(result['task_outcome'], 'completed_unverified')
        self.assertFalse(result['criteria'][0]['fresh']); self.assertFalse(result['criteria'][0]['passed'])
        self.assertEqual(self.state['spent'], spent); self.assertEqual(self.state['operations'][-1]['status'], 'completed')
        self.assertFalse(self.state['observations'][-1]['contract_pins_match'])
        self.assertIn('Frozen input identities changed or unavailable; observation cannot certify this contract.', self.state['observations'][-1]['limits'])
    def test_review_unchanged_e2_still_passes(self):
        self.e2_only(); self.reserve_e2(); self.settle_e2()
        self.assertEqual(self.call('report', self.envelope())['task_outcome'], 'completed_verified')
    def test_review_undeclared_legacy_preview_rejected(self):
        record = self.lesson(); canary = 'ghp_FICTIONAL_CANARY_12345678'; record['legacy_preview'] = {canary: 'harmless'}
        for cmd in ['lesson redact-preview', 'lesson preview']:
            error = self.call(cmd, record, False)
            self.assertNotIn(canary, json.dumps(error))

    def test_audit_five_pairs_read_only(self):
        ident = {k: 'a' * 64 for k in ['contract', 'artifact_spec', 'verifier', 'configuration', 'test_data', 'environment', 'budget', 'criteria', 'source', 'work']}
        pairs = []
        for i, (a, b) in enumerate([(1, 0), (0, 0), (0, 1), (None, 0), (2, 0)]):
            def side(errors):
                return {'identities': copy.deepcopy(ident), 'required_pass': True, 'errors': errors, 'latency_ms': 100, 'cost_decimal': None}
            pair = {'id': str(i), 'at_ms': 100, 'family': 'structured', 'without': side(a), 'with': side(b), 'independence': 'synthetic supplied fixture, no causal claim', 'provenance': 'supplied'}
            if i == 4:
                pair['with']['identities']['contract'] = 'b' * 64
            pairs.append(pair)
        data = {'selection': {'ids': [str(i) for i in range(5)], 'start_ms': 0, 'end_ms': 200, 'family': 'structured', 'metric': 'errors_then_latency', 'missingness': 'indeterminate'}, 'pairs': pairs, 'controls': [], 'incidents': [], 'reviewer_disagreement': []}
        self.init(); before = (self.root / 'state.json').read_bytes(); result = self.call('audit summary', data)
        self.assertEqual(result['counts'], {k: 1 for k in ['helpful', 'neutral', 'harmful', 'indeterminate', 'incomparable']}); self.assertEqual(result['denominators'], {'selected': 5, 'comparable': 4, 'determinate': 3}); self.assertEqual(result['missing_cost'], 10)
        self.assertEqual(before, (self.root / 'state.json').read_bytes()); data['pairs'][0]['with']['required_pass'] = False
        self.assertEqual(self.call('audit summary', data)['pairs'][0]['category'], 'harmful')
        data['selection']['ids'] = []; self.call('audit summary', data, False)
    def test_leaf_parent_alias_cannot_leave_workspace(self):
        self.c['verifiers'][0]['cwd'] = '..'; self.init(); self.draft()
        before = (self.root / 'state.json').read_bytes()
        self.call('verify', self.envelope({'operation_id': 'v1', 'run_id': self.c['run_id'], 'revision': 1, 'verifier': 'csv'}), False)
        self.assertEqual(before, (self.root / 'state.json').read_bytes())
    def test_pending_operation_settles_after_later_draft(self):
        self.correct(); self.init(); self.draft()
        self.write('step reserve', {'operation_id': 'ex1', 'run_id': self.c['run_id'], 'revision': 1, 'kind': 'execute'}); self.draft(2)
        receipt = {'operation_id': 'ex1', 'run_id': self.c['run_id'], 'revision': 2, 'outcome': 'completed', 'observations': [{'criterion': 'release', 'passed': True, 'method': 'E2', 'decision_ref': 'fictional-decision-on-revision-1', 'limits': []}]}
        self.call('step record', self.envelope(receipt), False); receipt['revision'] = 1; self.write('step record', receipt)
        self.assertEqual(self.state['observations'][-1]['revision'], 1)
        report = self.call('report', self.envelope()); self.assertEqual(report['pending_operations'], []); self.assertFalse(report['criteria'][2]['fresh'])
    def test_imported_lesson_reuse_needs_reviewed_local_revision(self):
        self.init(); r = self.add_lesson(); self.write('lesson transition', {'record': r, 'decision': self.decision(r, 'approve'), 'action': 'approve'})
        preview = self.call('transfer preview', {'records': [self.state['lessons'][0]], 'destination_project': self.c['project']})
        (self.root / 'state.json').rename(self.root / 'run-a.json'); self.state = None
        self.c['run_id'] = 'fictional-run-b'; self.c['task_id'] = 'fictional-task-b'; self.init()
        self.write('transfer apply', {'bundle': preview['bundle'], 'bundle_digest': preview['bundle_digest'], 'decision_ref': 'fictional-import-decision', 'destination_project': self.c['project']})
        imported = self.state['lessons'][0]
        self.call('lesson transition', self.envelope({'record': imported, 'decision': self.decision(imported, 'approve'), 'action': 'approve'}), False)
        request = lambda x: {'record_id': x['id'], 'decision': self.decision(x, 'retrieve'), 'scope': ['csv'], 'dependencies': x['dependencies']}
        self.call('lesson retrieve-check', self.envelope(request(imported)), False)
        local = copy.deepcopy(imported); local.update(revision=2, provenance='local', privacy_review='host_reviewed')
        self.write('lesson transition', {'record': local, 'decision': self.decision(local, 'revise'), 'action': 'revise', 'predecessor_digest': digest(imported)})
        self.write('lesson transition', {'record': local, 'decision': self.decision(local, 'approve'), 'action': 'approve'})
        advisory = self.state['lessons'][0]; self.assertEqual((advisory['type'], advisory['revision']), ('approved_advisory', 3))
        self.assertTrue(self.call('lesson retrieve-check', self.envelope(request(advisory)))['consistency_only'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
