"""Behavioral fixtures for the isolated, read-only Outcome Engine helper."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / 'skills/outcome-engine'
SCRIPT = SKILL / 'scripts/check_outcome.py'
spec = importlib.util.spec_from_file_location('check_outcome', SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

class CheckerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.plan = json.loads((SKILL / 'assets/plan-example.json').read_text())
        self.test = json.loads((SKILL / 'assets/test-example.json').read_text())

    def run_cli(self, mode, value, prior=None, raw=False):
        path = self.directory / 'input.txt'
        path.write_bytes(value if raw else (value if isinstance(value, str) else json.dumps(value)).encode('utf-8'))
        args = [sys.executable, str(SCRIPT), mode, str(path)]
        if prior is not None:
            previous = self.directory / 'prior.json'
            previous.write_bytes(prior)
            args += ['--prior', str(previous)]
        return subprocess.run(args, capture_output=True, text=True, timeout=10)

    def verify_first(self):
        self.plan['slices'][0]['state'] = 'verified'
        self.plan['slices'][0]['evidence'] = [{'check':'C1','output_version':1,'source':'Synthetic fixture observation: inspected output 1','result':'pass'}]

    def controls(self):
        self.plan['controls'] = {'assets':[{'id':'A1','title':'Private guide','owner':'Author','version':1,'state':'planned','location':None,'decision_ids':[],'risk_ids':[],'production_slices':['S1'],'verification_slices':['S1'],'approval_ids':[],'delivery_authority':None,'delivery_evidence':None}], 'decisions':[], 'risks':[], 'approvals':[]}
        self.plan['slices'][0]['asset_ids'] = ['A1']
        return self.plan['controls']

    def successor(self, prior=None):
        prior = self.test if prior is None else prior
        raw = (json.dumps(prior, indent=2)+'\n').encode()
        new = copy.deepcopy(prior)
        new.update(record_id=prior['record_id']+'-next',record_version=prior['record_version']+1,predecessor={'record_id':prior['record_id'],'sha256':hashlib.sha256(raw).hexdigest()},execution_state='completed',classification='inconclusive',interpretation='Synthetic fixture: three successes do not meet the frozen support rule.',observations=[{'id':'O1','description':'Synthetic supplied fixture: three of five unaided eligible attempts succeeded.','source':'Synthetic test input, not a real run'}])
        return new, raw

    def test_runnable_examples_and_frontier_transition(self):
        p = self.run_cli('plan', self.plan)
        self.assertEqual(p.returncode, 0, p.stderr+p.stdout)
        self.assertIn('declared state: S1', p.stdout)
        self.assertIn('Blocked S2', p.stdout)
        self.verify_first()
        p = self.run_cli('plan', self.plan)
        self.assertEqual(p.returncode, 0)
        self.assertIn('declared state: S2', p.stdout)
        self.assertEqual(self.run_cli('experiment', self.test).returncode, 0)

    def test_plan_findings_are_not_ready(self):
        variants = []
        p = copy.deepcopy(self.plan); p['slices'][0]['state']='verified'; variants.append(p)
        p = copy.deepcopy(self.plan); p['slices'][1]['state']='active'; variants.append(p)
        p = copy.deepcopy(self.plan); p['slices'][0]['blockers']=[{'description':'Missing source','cleared':True,'evidence':None}]; variants.append(p)
        p = copy.deepcopy(self.plan); p['requirements'].append({'id':'R3','text':'Uncovered'}); variants.append(p)
        p = copy.deepcopy(self.plan); p['slices'][0]['dependencies']=[{'slice':'missing','output_version':1}]; variants.append(p)
        p = copy.deepcopy(self.plan); p['slices'][0]['dependencies']=[{'slice':'S2','output_version':1}]; variants.append(p)
        p = copy.deepcopy(self.plan); p['slices'][0]['evidence']=[{'check':'C1','output_version':2,'source':'fixture','result':'pass'}]; variants.append(p)
        for p in variants:
            with self.subTest(plan=p):
                result=self.run_cli('plan',p)
                self.assertEqual(result.returncode,1,result.stderr+result.stdout)
                self.assertIn('declared state: (none)',result.stdout)
        self.plan['brief']['status']='proposed'
        findings,ready,blocked=checker.validate_plan(self.plan)
        self.assertFalse(findings); self.assertFalse(ready); self.assertIn('S1',blocked)

    def test_real_schema_and_input_failures(self):
        inputs = [b'{', b'{"version":1,"version":1}', b'\xff', b'x'*(checker.MAX_BYTES+1), b'NaN']
        for value in inputs:
            with self.subTest(value=value[:30]):
                self.assertEqual(self.run_cli('plan',value,raw=True).returncode,2)
        for mutate in (lambda p:p.update(version=True), lambda p:p['slices'][0].update(output_version='1'), lambda p:p['slices'][0].update(executed=True), lambda p:p['slices'].append(copy.deepcopy(p['slices'][0])), lambda p:p['slices'][0].update(blockers=[{'description':'x','cleared':1,'evidence':None}])):
            p=copy.deepcopy(self.plan); mutate(p)
            self.assertEqual(self.run_cli('plan',p).returncode,2)
        for path in (self.directory/'absent', self.directory):
            result=subprocess.run([sys.executable,str(SCRIPT),'plan',str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,2)
        target=self.directory/'target'; target.write_text(json.dumps(self.plan))
        link=self.directory/'link'; link.symlink_to(target)
        result=subprocess.run([sys.executable,str(SCRIPT),'plan',str(link)],capture_output=True,text=True)
        self.assertEqual(result.returncode,0)
        result=subprocess.run([sys.executable,str(SCRIPT),'plan',str(target),'--prior',str(target)],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)

    def test_scoped_version_gates_and_delivery_authority(self):
        c=self.controls()
        c['approvals']=[{'id':'AP1','asset':'A1','version':1,'scope':'publish','owner':'Sponsor','status':'approved','evidence':'Synthetic scope approval'}]
        # Historical approval is retained while v2 private drafting remains possible.
        c['assets'][0]['version']=2
        self.plan['slices'][0]['output_version']=2
        findings,ready,_=checker.validate_plan(self.plan)
        self.assertFalse(findings); self.assertEqual(ready,['S1'])
        self.plan['slices'][0]['approval_ids']=['AP1']
        self.plan['slices'][0]['action_scope']='publish'
        findings,ready,blocked=checker.validate_plan(self.plan)
        self.assertFalse(findings); self.assertFalse(ready); self.assertIn('stale',str(blocked))
        c['assets'][0]['version']=1; self.plan['slices'][0]['output_version']=1
        self.plan['slices'][0]['action_scope']='send'
        self.assertIn('scope mismatch',str(checker.validate_plan(self.plan)[2]))
        self.plan['slices'][0]['action_scope']='publish'; self.verify_first()
        asset=c['assets'][0]; asset.update(state='delivered',location='fixture:guide',approval_ids=['AP1'])
        self.assertEqual(self.run_cli('plan',self.plan).returncode,1)
        asset.update(delivery_authority='Synthetic user authorization for specified recipient/action',delivery_evidence='Synthetic fixture delivery receipt')
        self.assertEqual(self.run_cli('plan',self.plan).returncode,0)

    def test_multiasset_pending_approval_does_not_block_private_drafts(self):
        c=self.controls()
        second=copy.deepcopy(c['assets'][0])
        second.update(id='A2',title='Private review note',production_slices=['S2'],verification_slices=['S2'])
        c['assets'].append(second)
        self.plan['slices'][1]['asset_ids']=['A2']
        self.plan['slices'][1]['dependencies']=[]
        c['approvals']=[{'id':'AP2','asset':'A2','version':1,'scope':'publish','owner':'Sponsor','status':'pending','evidence':None}]
        findings,ready,blocked=checker.validate_plan(self.plan)
        self.assertFalse(findings); self.assertEqual(ready,['S1','S2']); self.assertFalse(blocked)
        self.plan['slices'][1].update(action_scope='publish',approval_ids=['AP2'])
        findings,ready,blocked=checker.validate_plan(self.plan)
        self.assertFalse(findings); self.assertEqual(ready,['S1']); self.assertIn('S2',blocked)

    def test_review_only_asset_association_preserves_verified_draft(self):
        controls = self.controls()
        self.verify_first()
        asset = controls['assets'][0]
        asset.update(state='verified', location='fixture:verified-private-guide')
        review = self.plan['slices'][1]
        review.update(title='Await sponsor content review', action_scope='content review',
                      asset_ids=['A1'], state='blocked',
                      blockers=[{'description':'Await sponsor review decision',
                                 'cleared':False, 'evidence':None}])
        # Association is traceability, not a producer/verifier edge or self-approval gate.
        self.assertEqual(review['approval_ids'], [])
        self.assertEqual(asset['production_slices'], ['S1'])
        self.assertEqual(asset['verification_slices'], ['S1'])
        findings, ready, blocked = checker.validate_plan(self.plan)
        self.assertFalse(findings, findings)
        self.assertFalse(ready)
        self.assertIn('Await sponsor review decision', str(blocked['S2']))
        result = self.run_cli('plan', self.plan)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertEqual(asset['state'], 'verified')
        # Explicit production/verification mappings still require reverse association.
        self.plan['slices'][0]['asset_ids'] = []
        findings, _, _ = checker.validate_plan(self.plan)
        self.assertTrue(any('slice does not reference asset S1' in f for f in findings))

    def test_markdown_nested_links_duplicates_and_slots(self):
        text='\n'.join('## '+name+'\nSpecific content.' for name in checker.BRIEF)
        text=text.replace('## Outcome\nSpecific content.','## Outcome\n### Detail\n[Evidence](https://example.com) and [ordinary prose].')
        text+='\n```md\n## Outcome\n```\n'
        self.assertEqual(self.run_cli('brief',text).returncode,0)
        for bad in (text+'\n## Outcome\nDuplicate.', text.replace('## Constraints\nSpecific content.','## Constraints\n### Detail\n'),text.replace('## Decisions\nSpecific content.','## Decisions\n[INSERT decision]')):
            self.assertEqual(self.run_cli('brief',bad).returncode,1)
        text=text.replace('[ordinary prose]','[TODO](https://example.com)')
        self.assertEqual(self.run_cli('brief',text).returncode,0)

    def test_review_pilot_labels_and_missing_field(self):
        text='\n'.join('## '+name+'\nSpecific content.' for name in checker.REVIEW)
        labels='\n'.join(name+': Defined in this synthetic fixture.' for name in checker.PILOT)
        text=text.replace('## Right-sized pilot\nSpecific content.','## Right-sized pilot\n'+labels)
        self.assertEqual(self.run_cli('review',text).returncode,0)
        nested=text.replace('Rollback: Defined in this synthetic fixture.','### Rollback\nRestore the prior private draft.\n')
        self.assertEqual(self.run_cli('review',nested).returncode,0)
        self.assertEqual(self.run_cli('review',text.replace('Rollback: Defined in this synthetic fixture.','')).returncode,1)
        self.assertEqual(self.run_cli('review',text.replace('Rollback: Defined in this synthetic fixture.','Rollback:')).returncode,1)

    def test_experiment_pairwise_precommit_and_raw_retention(self):
        new,raw=self.successor()
        self.assertEqual(self.run_cli('experiment',new,raw).returncode,0)
        malformed_prior=copy.deepcopy(self.test)
        malformed_prior.update(execution_state='completed',classification='inconclusive',interpretation='Synthetic invalid initial state',observations=new['observations'])
        bad_successor,bad_raw=self.successor(malformed_prior)
        self.assertEqual(self.run_cli('experiment',bad_successor,bad_raw).returncode,1)
        variants=[]
        x=copy.deepcopy(new); x['precommit']['support_rule']='Three succeeds'; variants.append(x)
        x=copy.deepcopy(new); x['predecessor']['sha256']='0'*64; variants.append(x)
        x=copy.deepcopy(new); x['test_id']='OTHER'; variants.append(x)
        x=copy.deepcopy(new); x['record_version']=5; variants.append(x)
        for x in variants:
            self.assertEqual(self.run_cli('experiment',x,raw).returncode,1)
        self.assertEqual(self.run_cli('experiment',new).returncode,1)
        corrected,raw2=self.successor(new)
        self.assertEqual(self.run_cli('experiment',corrected,raw2).returncode,0)
        corrected['observations'][0]['description']='Replaced raw data'
        self.assertEqual(self.run_cli('experiment',corrected,raw2).returncode,1)

    def test_experiment_state_and_invalid_result(self):
        p=copy.deepcopy(self.test); p['observations']=[{'id':'O1','description':'An actual claim','source':'fixture'}]
        self.assertEqual(self.run_cli('experiment',p).returncode,1)
        new,raw=self.successor(); new['classification']='invalid'
        self.assertEqual(self.run_cli('experiment',new,raw).returncode,1)
        new['invalidation_reason']='One participant was coached, violating the frozen rule.'
        self.assertEqual(self.run_cli('experiment',new,raw).returncode,0)
        corrected,raw2=self.successor(new); corrected['invalidation_reason']=None
        self.assertEqual(self.run_cli('experiment',corrected,raw2).returncode,1)
        bad_date=copy.deepcopy(self.test); bad_date['recorded_at']='2026-02-31T99:00:00Z'
        self.assertEqual(self.run_cli('experiment',bad_date).returncode,2)
        new['observations']=[]
        self.assertEqual(self.run_cli('experiment',new,raw).returncode,1)

    def test_review_regressions_empty_bold_label_and_bracketed_prose(self):
        text='\n'.join('## '+name+'\nSpecific content.' for name in checker.REVIEW)
        labels='\n'.join('- **'+name+':** Defined in this synthetic fixture.' for name in checker.PILOT)
        text=text.replace('## Right-sized pilot\nSpecific content.','## Right-sized pilot\n'+labels)
        self.assertEqual(self.run_cli('review',text).returncode,0)
        empty=self.run_cli('review',text.replace('- **Rollback:** Defined in this synthetic fixture.','- **Rollback:**'))
        self.assertEqual(empty.returncode,1)
        self.assertIn('Rollback',empty.stdout)
        self.assertEqual(self.run_cli('review',text.replace('System and user\nSpecific content.','System and user\nVolunteers [Enter via the side door] at 09:00.')).returncode,0)
        self.assertEqual(self.run_cli('review',text.replace('System and user\nSpecific content.','System and user\n[ENTER the owner]')).returncode,1)

    def test_fractional_timestamp_is_host_independent(self):
        for stamp in ('2026-10-08T12:00:00.5Z','2026-10-08T12:00:00.123+02:00','2026-10-08T12:00:00.123456Z'):
            record=copy.deepcopy(self.test); record['recorded_at']=stamp
            self.assertEqual(self.run_cli('experiment',record).returncode,0,stamp)
        record=copy.deepcopy(self.test); record['recorded_at']='2026-10-08T12:00:00.1234567Z'
        self.assertEqual(self.run_cli('experiment',record).returncode,2)

if __name__=='__main__':
    unittest.main()
