#!/usr/bin/env python3
"""Independent frozen shape/binding tests. Synthetic receipts are NOT UI evidence.

Run with Python 3.9+; no third-party packages, network, real accounts or browser.
Expected outcomes come from the public contract and approved failure semantics.
All final records below are deliberately fabricated *unit-test data*. A pass only
shows that the helper separates current coherent records from selected corruptions.
"""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

HERE = Path(__file__).resolve().parent
HELPER = HERE.parents[1] / 'skills/web-product-studio/scripts/check_web_evidence.py'
if os.environ.get('WEB_EVIDENCE_HELPER'):
    HELPER = Path(os.environ['WEB_EVIDENCE_HELPER']).resolve()

def png(rgb):
    def chunk(name,data):
        return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1,1,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b'\0'+bytes(rgb)))+chunk(b'IEND',b'')

class Fixture:
    def __init__(self,root):
        self.root=Path(root)
        self.note=self.put('synthetic.txt',b'SYNTHETIC STRUCTURE FIXTURE. No capture, action, provenance or judgment occurred.\n')
        self.source=self.put('source.txt',b'Synthetic source version 1\n')
        self.fixture=self.put('fixture.json',b'{"sample":"synthetic-v1"}\n')
        self.build={'id':'build-sample-1','source':self.source,'fixture':self.fixture,'origin':'http://127.0.0.1:49152'}
        self.vps=[{'id':'desktop','width':1280,'height':900},{'id':'mobile','width':390,'height':844}]
        self.planned_flow=self.flow(False)
        self.final_flow=self.flow(True)
        self.planned_flow_binding=self.record('planned-flow.json',self.planned_flow)
        self.flow_binding=self.record('flow.json',self.final_flow)
        self.contract=self.make_contract()
        self.contract_binding=self.record('contract.json',self.contract)
        self.spike=self.review(False)
        self.spike_binding=self.record('spike.json',self.spike)
        self.final_review=self.review(True)
        self.local_sites=self.sites(False,False)
        self.public_sites=self.sites(False,True)
        self.planned_sites=self.sites(True,False)
        self.route={'schema_version':1,'kind':'route','task_id':'task-sample','stage':'planned','route':'greenfield','objective':'Build isolated sample','rationale':'Synthetic contract test','design_constitution':None,'visual_stakes':'ordinary','visual_gate_required':False,'acceptance_flow':self.planned_flow_binding,'visual_contract':None,'sites_record':None}
    def put(self,name,data):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
        return {'path':name,'sha256':hashlib.sha256(data).hexdigest()}
    def record(self,name,data):return self.put(name,(json.dumps(data,sort_keys=True)+'\n').encode())
    def base(self,kind,planned=False):return {'schema_version':1,'kind':kind,'task_id':'task-sample','stage':'planned' if planned else 'final'}
    def flow(self,final):
        d=self.base('flow',not final);d.update(build=copy.deepcopy(self.build) if final else None,viewports=copy.deepcopy(self.vps),states=['default','error'],flows=[])
        for ident,critical,state in [('read',True,'default'),('recover',False,'error')]:
            d['flows'].append({'id':ident,'name':ident,'actor':'editor-sample','goal':'Observe owned response','preconditions':['Synthetic owned store'],'critical':critical,'recovery_flow_id':'recover' if critical else None,'status':'passed' if final else 'unrun','steps':[{'id':'step-1','action':'Read owned sample response' if critical else 'Retry after injected failure','expected':'Exactly sample-1','evidence_plan':'Actual response and fresh readback when run','viewport_id':'desktop','state_id':state,'status':'passed' if final else 'unrun','observation':'Synthetic expected observation, not execution' if final else None,'evidence':[self.note] if final else []}]})
        return d
    def inspection(self,artifact):return {'artifact_sha256':artifact['sha256'],'inspector_id':'synthetic-viewer','result':'viewed','receipt':self.note}
    def make_contract(self):
        ref=self.put('reference.png',png([12,45,90]));d=self.base('visual-contract')
        d.update(objective='Match synthetic composition',first_glance='One primary action',proof_slice='Primary panel',author_ids=['author-sample'],builder_ids=['builder-sample'],references=[{'id':'ref-1','source':'Synthetic pixel fixture, not approved product image','permission_status':'owned','artifact':ref,'inspection':self.inspection(ref)}],traits=['hierarchy','composition','state clarity'],forbidden=['lost identity','missing action','unreadable state'],viewports=[dict(v,framing='full panel') for v in self.vps],states=['default'],required_views=[{'id':v['id']+'-default','viewport_id':v['id'],'state_id':'default','reference_ids':['ref-1'],'proof_slice':v['id']=='desktop'} for v in self.vps],medium={'selected':'HTML','rationale':'Interactive sample','rejected':['static image'],'switch_condition':'Cannot preserve required composition'},constraint_conflicts=[],conflicts_resolved=True,secondary_features_started=False,visual_gate='unrun',incomplete_wording='Locked target, no product acceptance')
        return d
    def review(self,final):
        d=self.base('visual-review');captures=[];comparisons=[];inspections=[]
        for i,vp in enumerate(self.vps if final else self.vps[:1]):
            art=self.put(('final-' if final else 'spike-')+vp['id']+'.png',png([120+i,44,66 if final else 33]))
            receipt=self.record(('final-' if final else 'spike-')+vp['id']+'-capture.json',{'task_id':'task-sample','build_id':self.build['id'],'source_sha256':self.source['sha256'],'fixture_sha256':self.fixture['sha256'],'origin':self.build['origin'],'viewport':vp,'state_id':'default','artifact_sha256':art['sha256'],'capture_tool':'SYNTHETIC UNIT TEST, NOT A BROWSER','captured_at':'SYNTHETIC, NOT AN ACTUAL CAPTURE'})
            cap={'id':'cap-'+vp['id'],'viewport_id':vp['id'],'state_id':'default','build_id':self.build['id'],'artifact':art,'receipt':receipt}
            captures.append(cap);inspections.append(self.inspection(art));comparisons.append({'view_id':vp['id']+'-default','capture_id':cap['id'],'reference_ids':['ref-1'],'observation':'Synthetic comparison string, no judgment'})
        full=self.record('full-build.json',{'stage':'full-build','task_id':'task-sample','build_id':self.build['id'],'source_sha256':self.source['sha256'],'fixture_sha256':self.fixture['sha256'],'prior_review_sha256':self.spike_binding['sha256']}) if final else None
        d.update(state='final-reviewed' if final else 'visual-passed',contract=self.contract_binding,build=copy.deepcopy(self.build),reviewer={'id':'reviewer-sample','independent':True,'receipt':self.note},captures=captures,inspections=inspections,comparisons=comparisons,score=8,differences=[],visual_gate='passed',functional_gate='passed' if final else 'unrun',flow=self.flow_binding if final else None,decision='complete' if final else 'proceed',incomplete_wording='Synthetic fixture; not product evidence',previous_review=self.spike_binding if final else None,full_build_receipt=full,secondary_features_started_before_visual_pass=False)
        return d
    def sites(self,planned,public):
        d=self.base('sites',planned);status='unrun' if planned else 'passed';binding=None if planned else self.note;audience='public' if public else 'private'
        d.update(brief={'title':'Synthetic teaching sample','job':'Learn one method','audience':'Synthetic adult learners','use_moment':'Before drafting','outcome':'Apply source-backed method','content':{'spine':['Explain','Example','Try'],'required_provenance':['exact prompt source'],'source_ids':['source-1']},'delivery':{'mode':'public' if public else 'local','deployment_requested':public,'audience':audience,'anonymous_test_required':public}},sources={'inspection_complete':not planned,'items':[{'id':'source-1','locator':'owned-sample.md','intended_role':'Exact teaching example','source_type':'local-file','access_class':'local','ownership':'user-owned','prompt_status':'exact','public_eligibility':'allowed','inspected':not planned,'evidence':binding,'prompt':{'text':'Summarize {{notes}}.\nPreserve uncertainty.','parameters':{},'evidence':binding},'public_projection':{'name':'Synthetic owned guide','identifier':'sample-1','prompt':'Summarize {{notes}}.\nPreserve uncertainty.'}}]},curation={'decisions':[{'source_id':'source-1','decision':'selected','reason':'Fits task','intended_role':'Teaching example','useful_qualities':['clear steps']}]},authority={'selected_direction':None if planned else 'Quiet readable library','design_constitution':None,'source_refs':['source-1'],'rules':{k:['Bounded sample rule'] for k in ('layout','color','typography','imagery','material','motion','signature_tension')},'avoid':['invented claims'],'rejected_directions':['Dense decorative layout']},profile={'required':['teaching-library'],'checks':[{'profile':'teaching-library','id':x,'status':status,'evidence':binding} for x in ('first-time-reader-explanation','practical-examples','copyable-material','search','working-controls','mobile')]},release={'source':None if planned else self.source,'build':{'id':'build-sample-1','command':'synthetic unit data, not actual command','status':status,'evidence':binding},'review':{'status':status,'evidence':binding,'builder_ids':['builder-sample'],'evaluator':'reviewer-sample'},'flow':None if planned else self.flow_binding,'sites':{'deployment_status':'unrun' if planned and public else ('succeeded' if public else 'not-requested'),'version':'sample-v1' if public else None,'deployed_url':'https://example.invalid/sample' if public else None,'receipt':binding if public else None},'health':{'status':('unrun' if planned else 'passed') if public else 'not-required','evidence':binding if public else None},'access':{'audience':audience,'anonymous_test_required':public,'anonymous_test_status':('unrun' if planned else 'passed') if public else 'not-required','evidence':binding if public else None},'public_source_ids':['source-1'] if public and not planned else [],'privacy_scan':binding if public else None,'unresolved_non_blocking':[],'documentation':{'what_worked':'Synthetic structure','what_failed':'No actual execution','what_caused_the_fix':'Not an execution record','next_time':'Use actual receipts'}})
        d['brief']['job']='teaching-reference'
        if public:
            d['profile']['required'].append('public-source-privacy')
            d['profile']['checks'].extend({'profile':'public-source-privacy','id':x,'status':status,'evidence':binding} for x in ('public-source-whitelist','private-source-redaction','export-scan','anonymous-route-test','source-release-parity'))
        if public and not planned:
            identity={'task_id':'task-sample','build_id':'build-sample-1','source_sha256':self.source['sha256'],'version':'sample-v1','deployed_url':'https://example.invalid/sample'}
            d['release']['sites']['receipt']=self.record('synthetic-deploy.json',dict(identity,status='succeeded'))
            d['release']['health']['evidence']=self.record('synthetic-health.json',dict(identity,status='passed'))
            d['release']['access']['evidence']=self.record('synthetic-access.json',dict(identity,audience='public',status='passed'))
        return d

class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec=importlib.util.spec_from_file_location('web_evidence_candidate',HELPER)
        cls.module=importlib.util.module_from_spec(spec);spec.loader.exec_module(cls.module)
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='web-contract-test-');self.addCleanup(self.temp.cleanup);self.f=Fixture(self.temp.name)
    def check(self,kind,d,valid):
        errors=self.module.validate(kind,d,self.f.root)
        self.assertIsInstance(errors,list)
        self.assertTrue(all(isinstance(x,str) and x for x in errors))
        if valid:self.assertEqual(errors,[],errors)
        else:self.assertTrue(errors,'Malformed/stale record silently accepted')
    def test_positive_shape_controls(self):
        for kind,d in [('route',self.f.route),('flow',self.f.planned_flow),('flow',self.f.final_flow),('visual-contract',self.f.contract),('visual-review',self.f.spike),('visual-review',self.f.final_review),('sites',self.f.planned_sites),('sites',self.f.local_sites),('sites',self.f.public_sites)]:
            with self.subTest(kind=kind,stage=d['stage'],state=d.get('state')):self.check(kind,d,True)
    def test_bad_root_types(self):
        for kind in ('route','flow','visual-contract','visual-review','sites'):
            for bad in (None,[],True,7,'record'):
                with self.subTest(kind=kind,bad=bad):self.check(kind,bad,False)
    def test_bad_nested_types(self):
        selections=[('flow',self.f.final_flow,'flows'),('flow',self.f.final_flow,'viewports'),('visual-contract',self.f.contract,'references'),('visual-contract',self.f.contract,'required_views'),('visual-review',self.f.final_review,'captures'),('visual-review',self.f.final_review,'inspections'),('visual-review',self.f.final_review,'comparisons'),('visual-review',self.f.final_review,'differences'),('sites',self.f.local_sites,'profile'),('sites',self.f.local_sites,'sources')]
        for kind,source,key in selections:
            for bad in (None,3,'bad',True,[None],[["bad"]]):
                with self.subTest(kind=kind,key=key,bad=bad):
                    d=copy.deepcopy(source);d[key]=bad;self.check(kind,d,False)
    def test_flow_join_and_status_corruptions(self):
        for change in ('duplicate-flow','duplicate-step','unknown-viewport','unknown-state','missing-recovery','self-recovery','unrun-step-in-pass','missing-observation','missing-evidence','boolean-width'):
            d=copy.deepcopy(self.f.final_flow);f=d['flows'][0];s=f['steps'][0]
            if change=='duplicate-flow':d['flows'].append(copy.deepcopy(f))
            elif change=='duplicate-step':f['steps'].append(copy.deepcopy(s))
            elif change=='unknown-viewport':s['viewport_id']='missing'
            elif change=='unknown-state':s['state_id']='missing'
            elif change=='missing-recovery':f['recovery_flow_id']='missing'
            elif change=='self-recovery':f['recovery_flow_id']=f['id']
            elif change=='unrun-step-in-pass':s['status']='unrun'
            elif change=='missing-observation':s['observation']=None
            elif change=='missing-evidence':s['evidence']=[]
            elif change=='boolean-width':d['viewports'][0]['width']=True
            with self.subTest(change=change):self.check('flow',d,False)
    def test_planned_records_cannot_claim_execution(self):
        d=copy.deepcopy(self.f.planned_flow);d['flows'][0]['status']='passed';self.check('flow',d,False)
        d=copy.deepcopy(self.f.planned_sites);d['release']['sites']['deployment_status']='succeeded';self.check('sites',d,False)
        d=copy.deepcopy(self.f.planned_sites);d['profile']['checks'][0]['status']='passed';self.check('sites',d,False)
    def test_final_record_rejects_planned_placeholders(self):
        for kind,source in [('flow',self.f.planned_flow),('sites',self.f.planned_sites)]:
            d=copy.deepcopy(source);d['stage']='final';self.check(kind,d,False)
    def test_route_requires_matching_join_and_gate(self):
        for change in ('high-without-gate','gate-without-contract','sites-without-record','mismatched-task','wrong-kind','final-planned-flow'):
            d=copy.deepcopy(self.f.route)
            if change=='high-without-gate':d['visual_stakes']='high'
            elif change=='gate-without-contract':d['visual_gate_required']=True
            elif change=='sites-without-record':d['route']='sites-artifact'
            elif change=='mismatched-task':d['task_id']='another-task'
            elif change=='wrong-kind':d['acceptance_flow']=self.f.contract_binding
            else:d['stage']='final'
            with self.subTest(change=change):self.check('route',d,False)
    def test_unsafe_and_unavailable_bindings(self):
        outside=Path(self.temp.name).parent/(Path(self.temp.name).name+'-outside.txt');outside.write_text('outside synthetic file');self.addCleanup(lambda:outside.unlink(missing_ok=True))
        (self.f.root/'escape.txt').symlink_to(outside)
        (self.f.root/'directory').mkdir()
        for path in ('../escape.txt',str(outside),'escape.txt','missing.txt','directory','nested\\escape.txt','bad\x00path'):
            d=copy.deepcopy(self.f.final_flow);d['build']['source']={'path':path,'sha256':'0'*64}
            with self.subTest(path=repr(path)):self.check('flow',d,False)
    def test_nonregular_binding_does_not_block(self):
        if not hasattr(os,'mkfifo'):self.skipTest('FIFO unavailable')
        os.mkfifo(self.f.root/'pipe')
        d=copy.deepcopy(self.f.final_flow);d['build']['source']={'path':'pipe','sha256':'0'*64};self.check('flow',d,False)
    def test_invalid_hash_types(self):
        for bad in (None,[],{},1,True,'A'*64,'0'*63):
            d=copy.deepcopy(self.f.final_flow);d['build']['source']['sha256']=bad
            with self.subTest(bad=bad):self.check('flow',d,False)
    def test_deep_malformed_visual_bindings_do_not_crash(self):
        mutations=[('capture-hash',lambda d:d['captures'][0]['artifact'].__setitem__('sha256',[])),('capture-artifact',lambda d:d['captures'][0].__setitem__('artifact',[])),('inspection-hash',lambda d:d['inspections'][0].__setitem__('artifact_sha256',{})),('comparison-reference',lambda d:d['comparisons'][0].__setitem__('reference_ids',[{}])),('reviewer-id',lambda d:d['reviewer'].__setitem__('id',[])),('difference-item',lambda d:d.__setitem__('differences',[{'view_id':[], 'severity':{}, 'description':False, 'contract_trait':{}}]))]
        for name,mutate in mutations:
            d=copy.deepcopy(self.f.final_review);mutate(d)
            with self.subTest(name=name):self.check('visual-review',d,False)
    def test_stale_current_bytes(self):
        for target in ('source.txt','fixture.json','reference.png','final-desktop.png'):
            p=self.f.root/target;old=p.read_bytes();p.write_bytes(old+b'changed')
            with self.subTest(target=target):self.check('visual-review',self.f.final_review,False)
            p.write_bytes(old)
    def test_capture_receipt_semantic_joins(self):
        for key,bad in [('task_id','other-task'),('build_id','stale-build'),('source_sha256','0'*64),('fixture_sha256','0'*64),('origin','http://127.0.0.1:9'),('viewport',{'id':'desktop','width':390,'height':844}),('state_id','another-state'),('artifact_sha256','0'*64)]:
            d=copy.deepcopy(self.f.final_review);cap=d['captures'][0];receipt=json.loads((self.f.root/cap['receipt']['path']).read_text());receipt[key]=bad;cap['receipt']=self.f.record('mutated-capture.json',receipt)
            with self.subTest(key=key):self.check('visual-review',d,False)
    def test_wrong_capture_and_missing_stage(self):
        for change in ('wrong-state','wrong-viewport','missing-inspection','unviewable','wrong-reference','missing-comparison','duplicate-comparison','missing-prior','missing-full','wrong-prior-hash','spike-complete'):
            d=copy.deepcopy(self.f.spike if change=='spike-complete' else self.f.final_review)
            if change=='wrong-state':d['captures'][0]['state_id']='extreme'
            elif change=='wrong-viewport':d['captures'][0]['viewport_id']='mobile'
            elif change=='missing-inspection':d['inspections']=[]
            elif change=='unviewable':d['inspections'][0]['result']='unviewable'
            elif change=='wrong-reference':d['comparisons'][0]['reference_ids']=['new-ref']
            elif change=='missing-comparison':d['comparisons'].pop()
            elif change=='duplicate-comparison':d['comparisons'].append(copy.deepcopy(d['comparisons'][0]))
            elif change=='missing-prior':d['previous_review']=None
            elif change=='missing-full':d['full_build_receipt']=None
            elif change=='wrong-prior-hash':
                full=json.loads((self.f.root/d['full_build_receipt']['path']).read_text());full['prior_review_sha256']='0'*64;d['full_build_receipt']=self.f.record('wrong-full.json',full)
            else:d['decision']='complete';d['functional_gate']='passed';d['flow']=self.f.flow_binding
            with self.subTest(change=change):self.check('visual-review',d,False)
    def test_missing_contract_and_false_independence(self):
        for change in ('missing-contract','author','builder','false','missing-receipt'):
            d=copy.deepcopy(self.f.final_review)
            if change=='missing-contract':d['contract']=None
            elif change=='author':d['reviewer']['id']='author-sample'
            elif change=='builder':d['reviewer']['id']='builder-sample'
            elif change=='false':d['reviewer']['independent']=False
            else:d['reviewer']['receipt']=None
            with self.subTest(change=change):self.check('visual-review',d,False)
    def test_material_secondary_state_blocks_high_score(self):
        d=copy.deepcopy(self.f.final_review);d['score']=10;d['differences']=[{'view_id':'mobile-default','severity':'P2','description':'Required action missing on accepted secondary viewport','contract_trait':'state clarity'}];self.check('visual-review',d,False)
        d['differences']=[{'view_id':'mobile-default','severity':'P3','description':'Non-contract optical preference','contract_trait':None}];self.check('visual-review',d,True)
    def test_invalid_numeric_scores(self):
        for score in (True,[],{},-1,11,float('inf'),float('-inf'),float('nan'),10**1000):
            d=copy.deepcopy(self.f.final_review);d['score']=score
            with self.subTest(score_type=type(score).__name__):self.check('visual-review',d,False)
    def test_task_appropriate_visual_requirement_counts(self):
        # Source-derived exact-three and maximum-three rules are not task scope.
        for count in (1,4):
            d=copy.deepcopy(self.f.contract);d['traits']=['Required material trait '+str(i) for i in range(count)];d['forbidden']=['Material failure '+str(i) for i in range(count)]
            d['references']=[dict(copy.deepcopy(d['references'][0]),id='ref-'+str(i)) for i in range(count)]
            for view in d['required_views']:view['reference_ids']=[r['id'] for r in d['references']]
            with self.subTest(count=count):self.check('visual-contract',d,True)
    def test_visual_pass_cannot_mask_functional_failure(self):
        d=copy.deepcopy(self.f.final_review);d['functional_gate']='failed';self.check('visual-review',d,False)
        d=copy.deepcopy(self.f.final_review);flow=copy.deepcopy(self.f.final_flow);flow['flows'][0]['status']='failed';flow['flows'][0]['steps'][0]['status']='failed';d['flow']=self.f.record('failed-flow.json',flow);self.check('visual-review',d,False)
    def test_sites_source_and_public_join_failures(self):
        for change in ('duplicate-source','unknown-source','unknown-curation','missing-curation','private-allowlisted','missing-projection','private-field','missing-allowlist','missing-anonymous','missing-privacy-scan','health-failed','missing-deploy-receipt','wrong-build','self-review','missing-retrospective'):
            d=copy.deepcopy(self.f.public_sites)
            if change=='duplicate-source':d['sources']['items'].append(copy.deepcopy(d['sources']['items'][0]))
            elif change=='unknown-source':d['brief']['content']['source_ids']=['missing']
            elif change=='unknown-curation':d['curation']['decisions'][0]['source_id']='missing'
            elif change=='missing-curation':d['curation']['decisions']=[]
            elif change=='private-allowlisted':d['sources']['items'][0]['public_eligibility']='private-only'
            elif change=='missing-projection':d['sources']['items'][0]['public_projection']=None
            elif change=='private-field':d['sources']['items'][0]['public_projection']['private_locator']='secret.md'
            elif change=='missing-allowlist':d['release']['public_source_ids']=[]
            elif change=='missing-anonymous':d['release']['access']['anonymous_test_status']='unrun'
            elif change=='missing-privacy-scan':d['release']['privacy_scan']=None
            elif change=='health-failed':d['release']['health']['status']='failed'
            elif change=='missing-deploy-receipt':d['release']['sites']['receipt']=None
            elif change=='wrong-build':d['release']['build']['id']='not-the-flow-build'
            elif change=='self-review':d['release']['review']['evaluator']='builder-sample'
            else:d['release']['documentation']={}
            with self.subTest(change=change):self.check('sites',d,False)
    def test_sites_profiles_are_conditional(self):
        d=copy.deepcopy(self.f.local_sites);d['brief']['job']='gallery';d['profile']={'required':[],'checks':[]};self.check('sites',d,True)
        d['brief']['job']='teaching-reference';self.check('sites',d,False)
        d=copy.deepcopy(self.f.public_sites);d['profile']['required']=['teaching-library'];d['profile']['checks']=[c for c in d['profile']['checks'] if c['profile']=='teaching-library'];self.check('sites',d,False)
    def test_sites_receipts_join_exact_build_destination_and_status(self):
        for section,field,keys in [('sites','receipt',('task_id','build_id','source_sha256','version','deployed_url','status')),('health','evidence',('task_id','build_id','source_sha256','version','deployed_url','status')),('access','evidence',('task_id','build_id','source_sha256','version','deployed_url','audience','status'))]:
            for key in keys:
                d=copy.deepcopy(self.f.public_sites);b=d['release'][section][field];r=json.loads((self.f.root/b['path']).read_text());r[key]='wrong-current-binding';d['release'][section][field]=self.f.record('wrong-sites-receipt.json',r)
                with self.subTest(section=section,key=key):self.check('sites',d,False)
        d=copy.deepcopy(self.f.public_sites);d['release']['sites']['receipt']=self.f.note;self.check('sites',d,False)
        d=copy.deepcopy(self.f.local_sites);d['release']['health']['status']='passed';self.check('sites',d,False)
        d=copy.deepcopy(self.f.public_sites);d['release']['sites']['deployed_url']='https://user:pass@example.invalid/path';self.check('sites',d,False)
    def test_spike_review_may_be_builder_check_final_stays_independent(self):
        # C-4: one independent final review; the spike check may be the builder's own if labeled.
        d=copy.deepcopy(self.f.spike);d['reviewer']['id']='builder-sample';d['reviewer']['independent']=False;self.check('visual-review',d,True)
        d['reviewer']['independent']=True;self.check('visual-review',d,False)
        d['reviewer']['independent']=None;self.check('visual-review',d,False)
        self_spike=self.f.record('self-spike.json',dict(copy.deepcopy(self.f.spike),reviewer={'id':'builder-sample','independent':False,'receipt':self.f.note}))
        d=copy.deepcopy(self.f.final_review);d['previous_review']=self_spike
        d['full_build_receipt']=self.f.record('self-full-build.json',dict(json.loads((self.f.root/'full-build.json').read_text()),prior_review_sha256=self_spike['sha256']));self.check('visual-review',d,True)
        d['reviewer']={'id':'builder-sample','independent':False,'receipt':self.f.note};self.check('visual-review',d,False)
    def test_sites_review_waiver_is_limited_to_low_stakes_delivery(self):
        # Legacy records without a flag still use the public/low-stakes distinction.
        def skip(d):d['release']['review'].update(status='not-required',evidence=None);d['release']['review'].pop('evaluator')
        d=copy.deepcopy(self.f.local_sites);skip(d);self.check('sites',d,True)
        d=copy.deepcopy(self.f.planned_sites);skip(d);self.check('sites',d,True)
        d=copy.deepcopy(self.f.public_sites);skip(d);self.check('sites',d,False)
        d=copy.deepcopy(self.f.local_sites);skip(d);d['release']['review']['evidence']=self.f.note;self.check('sites',d,False)
        d=copy.deepcopy(self.f.local_sites);skip(d);d['release']['review']['evaluator']=None;self.check('sites',d,True)
        d['release']['review']['evaluator']='reviewer-sample';self.check('sites',d,False)
        for status in ('unrun','failed','blocked'):
            d=copy.deepcopy(self.f.local_sites);d['release']['review']['status']=status
            with self.subTest(status=status):self.check('sites',d,False)
        d=copy.deepcopy(self.f.local_sites);d['release']['review']['evaluator']='builder-sample';self.check('sites',d,False)
    def test_sites_consequential_private_requires_bound_independent_final_review(self):
        field = 'independent_review_required'
        d = copy.deepcopy(self.f.local_sites)
        d['brief']['delivery'].update(mode='private', **{field: True})
        self.check('sites', d, True)
        planned = copy.deepcopy(self.f.planned_sites)
        planned['brief']['delivery'].update(mode='private', **{field: True})
        self.check('sites', planned, True)
        for mutation in (
            {'status': 'not-required', 'evidence': None, 'evaluator': None},
            {'status': 'unrun', 'evidence': None, 'evaluator': None},
            {'evidence': {'path': self.f.note['path'], 'sha256': '0' * 64}},
            {'evaluator': 'builder-sample'},
        ):
            invalid = copy.deepcopy(d)
            invalid['release']['review'].update(mutation)
            with self.subTest(mutation=mutation):
                self.check('sites', invalid, False)
        for bad in (None, 'false', 1):
            invalid = copy.deepcopy(d)
            invalid['brief']['delivery'][field] = bad
            with self.subTest(bad=bad):
                self.check('sites', invalid, False)
        public = copy.deepcopy(self.f.public_sites)
        public['brief']['delivery'][field] = False
        public['release']['review'].update(status='not-required', evidence=None, evaluator=None)
        self.check('sites', public, False)

    def library_source(self,source_type,inspected):
        return {'id':'lib-1','locator':'Selected library board, synthetic','intended_role':'Selected UI style source','source_type':source_type,'access_class':'signed-in','ownership':'user-owned','prompt_status':'unavailable','public_eligibility':'private-only','inspected':inspected,'evidence':self.f.note if inspected else None}
    def test_sites_no_library_selected_is_ordinary(self):
        # C-1, public edition: no default library. The fixture's final records select none and carry no waiver.
        for d in (self.f.local_sites,self.f.public_sites,self.f.planned_sites):
            self.assertNotIn('primary_library',d['sources']);self.assertNotIn('primary_library_waiver_reason',d['sources'])
            with self.subTest(stage=d['stage'],audience=d['brief']['delivery']['audience']):self.check('sites',d,True)
        d=copy.deepcopy(self.f.local_sites);d['sources']['primary_library']=None;self.check('sites',d,True)
    def test_sites_selected_library_waiver(self):
        # C-1, public edition: a declared library needs an inspected source of its type or a stated reason.
        field='record.sources.primary_library_waiver_reason'
        for case,(inspected,waiver,valid) in {'inspected-no-waiver':(True,None,True),'superseded-with-reason':(None,'Supplied task reference controls the direction',True),'superseded-missing':(None,None,False),'unavailable-with-reason':(False,'Signed-in browser unavailable',True),'unavailable-missing':(False,None,False),'blank-reason':(None,'   ',False),'non-string-reason':(None,['x'],False)}.items():
            d=copy.deepcopy(self.f.local_sites);d['sources']['primary_library']='visual-library'
            if waiver is not None:d['sources']['primary_library_waiver_reason']=waiver
            if inspected is not None:d['sources']['items'].append(self.library_source('visual-library',inspected))
            with self.subTest(case=case):
                errors=self.module.validate('sites',d,self.f.root)
                if valid:self.assertEqual(errors,[],errors)
                else:self.assertTrue(any(e.startswith(field+': required when no inspected visual-library source') for e in errors),errors)
        d=copy.deepcopy(self.f.local_sites);d['sources']['primary_library']='visual-library';d['sources']['items'].append(self.library_source('midjourney',True))
        self.assertTrue(any(e.startswith(field) for e in self.module.validate('sites',d,self.f.root)),'a source of another type must not satisfy the declared library')
        for bad in ('unknown-library','',7,['visual-library']):
            d=copy.deepcopy(self.f.local_sites);d['sources']['primary_library']=bad
            with self.subTest(bad=bad):self.assertIn('record.sources.primary_library: must be one of',' '.join(self.module.validate('sites',d,self.f.root)))
        d=copy.deepcopy(self.f.planned_sites);d['sources']['primary_library']='visual-library';self.check('sites',d,True)
    def test_sites_legacy_midjourney_waiver_still_validates(self):
        # C-1 compatibility: older records carry midjourney_waiver_reason; it stays accepted.
        d=copy.deepcopy(self.f.local_sites);d['sources']['midjourney_waiver_reason']='Only supplied owned synthetic text is relevant';self.check('sites',d,True)
        d['sources']['primary_library']='midjourney';self.check('sites',d,True)
        d['sources']['midjourney_waiver_reason']='  ';self.check('sites',d,False)
        d=copy.deepcopy(self.f.local_sites);d['sources']['primary_library']='midjourney';d['sources']['items'].append(self.library_source('midjourney',True));self.check('sites',d,True)
    def test_shipped_assets_validate(self):
        assets=HELPER.parents[1]/'assets'
        for kind,name in (('flow','acceptance-flow.json'),('visual-contract','visual-contract.json'),('visual-review','visual-review.json'),('sites','sites-records.json')):
            with self.subTest(asset=name):self.assertEqual(self.module.validate(kind,json.loads((assets/name).read_text()),assets),[])
    def test_fake_image_header_is_outside_schema_truth(self):
        """The helper must not be advertised as an image decoder or truth oracle."""
        d=copy.deepcopy(self.f.spike);cap=d['captures'][0];fake=self.f.put('fake.png',b'\x89PNG\r\n\x1a\nnot-an-image');cap['artifact']=fake
        receipt=json.loads((self.f.root/cap['receipt']['path']).read_text());receipt['artifact_sha256']=fake['sha256'];cap['receipt']=self.f.record('fake-receipt.json',receipt);d['inspections']=[self.f.inspection(fake)]
        self.check('visual-review',d,True)
        self.assertFalse((self.f.root/'fake.png').read_bytes()[12:16]==b'IHDR','This fixture must remain a known-fake image. A real decoder/viewer is separately required.')
    def test_cli_protocol_invalid_json_and_duplicates(self):
        for payload in ('{','{"schema_version":1,"schema_version":2}', '{"score":NaN}', '[null]'):
            p=self.f.root/'bad.json';p.write_text(payload)
            run=subprocess.run([sys.executable,str(HELPER),'flow',str(p),'--root',str(self.f.root)],text=True,capture_output=True,timeout=10)
            with self.subTest(payload=payload):
                self.assertIn(run.returncode,(1,2));self.assertNotIn('Traceback',run.stderr);reply=json.loads(run.stdout);self.assertFalse(reply['valid']);self.assertEqual(reply['scope'],'shape-and-binding-only');self.assertTrue(reply['errors']);self.assertEqual(reply['record_sha256'],hashlib.sha256(payload.encode()).hexdigest())
    def test_cli_valid_shape_claim_is_narrow(self):
        p=self.f.root/'planned-flow.json';run=subprocess.run([sys.executable,str(HELPER),'flow',str(p),'--root',str(self.f.root)],text=True,capture_output=True,timeout=10)
        self.assertEqual(run.returncode,0,run.stderr);reply=json.loads(run.stdout);self.assertTrue(reply['valid']);self.assertEqual(reply['scope'],'shape-and-binding-only');self.assertNotIn('behavior_passed',reply)

if __name__=='__main__':unittest.main(verbosity=2)
