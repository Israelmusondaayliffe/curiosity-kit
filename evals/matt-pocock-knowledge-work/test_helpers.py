#!/usr/bin/env python3
"""Affected retained helper checks. All writes/actions use synthetic temporary roots.
Config checks execute Node regexes, NOT dependency-cruiser: native enforcement UNRUN.
Run: python3 test_helpers.py [unittest selectors]
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import stat
import subprocess
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / 'skills/matt-pocock-knowledge-work/resources'
HELPERS = {
    'wizard': RES / 'wizard/template.sh',
    'hitl': RES / 'diagnosing-bugs/scripts/hitl-loop.template.sh',
    'guard': RES / 'git-guardrails-claude-code/scripts/block-dangerous-git.sh',
    'config': RES / 'setup-ts-deep-modules/dependency-cruiser.config.cjs',
}
BASH = shutil.which('bash')
NODE = shutil.which('node')

class Isolated(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='matt-helpers-')
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        self.bin = self.work / 'bin'; self.bin.mkdir()
        self.env = {'PATH': str(self.bin)+':/usr/bin:/bin', 'HOME': str(self.work),
                    'TMPDIR': str(self.work), 'LC_ALL': 'C', 'ENV_FILE': str(self.work / '.env')}
        # Every optional external tool is stubbed, including every browser branch.
        self.stub('gh', 'exit 127')
        for name in ('wslview', 'explorer.exe', 'xdg-open', 'open'):
            self.stub(name, 'printf "%s\\n" "$*" >> "$HOME/browser-calls"')

    def stub(self, name, body):
        p = self.bin / name
        p.write_text('#!/bin/bash\n'+body+'\n'); p.chmod(0o700)

    def run_bash(self, code, data='', check=None):
        p = subprocess.run([BASH, '-c', code], input=data, text=True, cwd=self.work,
                           env=self.env, capture_output=True, timeout=5)
        if check is not None:
            self.assertEqual(p.returncode, check, p.stdout+p.stderr)
        return p

    def wizard(self, code, data='', check=None):
        body = HELPERS['wizard'].read_text()
        # Exercise unchanged library/function bodies, suppress only sample invocation.
        lines = body.splitlines(keepends=True)
        self.assertTrue(lines[-1].startswith('run_wizard '), 'Unexpected invocation adapter')
        return self.run_bash(''.join(lines[:-1])+'\n'+code, data, check)

class Wizard(Isolated):
    def test_exact_yes_gate(self):
        for answer, expected in [('y', True), ('Y', True), ('yes', True), ('YES', True),
                                 ('yellow', False), ('yesterday', False), ('yes please', False),
                                 ('n', False), ('', False)]:
            with self.subTest(answer=answer):
                p = self.wizard('if confirm "Proceed"; then echo APPROVED; else echo DECLINED; fi', answer+'\n', 0)
                self.assertEqual('APPROVED' in p.stdout, expected)

    def test_eof_stops_pause_ask_and_secret(self):
        for call in ('pause "Wait"', 'ask TEST_VALUE "Value"', 'ask_secret TEST_VALUE "Secret"'):
            with self.subTest(call=call):
                p = self.wizard(call+'\necho UNSAFE_CONTINUATION')
                self.assertNotEqual(p.returncode, 0, p.stdout+p.stderr)
                self.assertNotIn('UNSAFE_CONTINUATION', p.stdout)

    def test_supported_dotenv_roundtrip_and_idempotence(self):
        values = ['', 'plain', 'spaces # comment = value', 'literal $HOME `touch nope` $(touch nope)',
                  'double"quote', 'back\\slash', 'unicode café', ' leading and trailing ']
        envfile = self.work / '.env'
        for value in values:
            with self.subTest(value=value):
                self.env['FAKE_VALUE'] = value
                self.wizard('write_env TEST_VALUE "$FAKE_VALUE"', check=0)
                first = envfile.read_bytes()
                self.wizard('write_env TEST_VALUE "$FAKE_VALUE"', check=0)
                self.assertEqual(envfile.read_bytes(), first)
                p = subprocess.run([NODE, '-e', 'const fs=require("node:fs"); const {parseEnv}=require("node:util"); process.stdout.write(JSON.stringify(parseEnv(fs.readFileSync(process.argv[1],"utf8"))));', str(envfile)], capture_output=True, text=True, check=True, cwd=self.work, env=self.env)
                self.assertEqual(json.loads(p.stdout)['TEST_VALUE'], value)
                self.assertFalse((self.work/'nope').exists())
        self.assertEqual(stat.S_IMODE(envfile.stat().st_mode), 0o600)

    def test_reject_unsupported_before_any_write(self):
        target = self.work/'.env'
        for value in ["apostrophe's", 'line\nbreak', 'carriage\rreturn']:
            for existing in [False, True]:
                with self.subTest(value=value, existing=existing):
                    target.unlink(missing_ok=True)
                    before = b"KEEP='untouched'\n"
                    if existing: target.write_bytes(before)
                    self.env['FAKE_VALUE'] = value
                    p = self.wizard('write_env TEST_VALUE "$FAKE_VALUE"')
                    self.assertNotEqual(p.returncode, 0)
                    self.assertEqual(target.read_bytes() if target.exists() else None, before if existing else None)
                    self.assertNotIn(value, p.stdout+p.stderr)
                    self.assertRegex((p.stdout+p.stderr).lower(), r'manual|unsupported|cannot|not supported|target-parser-aware')

    def test_preserve_unrelated_bytes_mode_and_no_temp(self):
        target = self.work/'.env'
        before = b'# retained comment\nOTHER="space # ="\nTEST_VALUE=old\nTEST_VALUE=older\nTAIL=keep\n'
        target.write_bytes(before); target.chmod(0o640)
        files = set(self.work.iterdir())
        self.wizard('write_env TEST_VALUE "updated"', check=0)
        after = target.read_bytes()
        self.assertEqual(after.count(b'TEST_VALUE='), 1)
        self.assertEqual(b''.join(line for line in after.splitlines(keepends=True) if not line.startswith(b'TEST_VALUE=')),
                         b''.join(line for line in before.splitlines(keepends=True) if not line.startswith(b'TEST_VALUE=')))
        self.assertEqual(stat.S_IMODE(target.stat().st_mode), 0o640)
        self.assertEqual(set(self.work.iterdir()), files)

    def test_invalid_key_and_symlink_rejected(self):
        target=self.work/'.env'; actual=self.work/'actual'; actual.write_bytes(b'original\n')
        target.symlink_to(actual)
        p=self.wizard('write_env TEST_VALUE "fake"')
        self.assertNotEqual(p.returncode, 0); self.assertTrue(target.is_symlink())
        self.assertEqual(actual.read_bytes(), b'original\n')
        target.unlink()
        p=self.wizard('write_env "BAD-KEY" "fake"')
        self.assertNotEqual(p.returncode, 0); self.assertFalse(target.exists())

    def test_skipped_optional_secret_reports_partial(self):
        self.env['WIZARD_GITHUB_REPO']='synthetic-owner/test-only'
        p=self.wizard('set_secret TEST_SECRET "fake-secret-canary-731"\nfinish')
        text=p.stdout+p.stderr
        self.assertIn('incomplete', text.lower()); self.assertEqual(p.returncode, 2)
        self.assertNotIn('Setup complete', text)
        self.assertNotIn('fake-secret-canary-731', text)

    def test_secret_hidden_and_stubbed_transmission(self):
        self.stub('gh', 'if [[ "$1 $2" == "auth status" ]]; then exit 0; fi\nif [[ "$1 $2" == "secret set" ]]; then cat > "$HOME/stub-secret"; printf "%s" "$3" > "$HOME/stub-secret-name"; exit 0; fi\nexit 1')
        self.env['WIZARD_GITHUB_REPO']='synthetic-owner/test-only'
        p=self.wizard('ask_secret TEST_SECRET "Fake secret"\nset_secret TEST_SECRET "$TEST_SECRET"\nfinish', 'fake-secret-canary-731\nyes\n', 0)
        self.assertNotIn('fake-secret-canary-731',p.stdout+p.stderr)
        self.assertEqual((self.work/'stub-secret').read_text(),'fake-secret-canary-731')
        self.assertEqual((self.work/'stub-secret-name').read_text(),'TEST_SECRET')

    def test_eof_unterminated_value_and_confirmation(self):
        for call in ('ask TEST_VALUE "Value"', 'ask_secret TEST_VALUE "Secret"', 'confirm "Continue"'):
            with self.subTest(call=call):
                p=self.wizard(call+'\necho UNSAFE_CONTINUATION', 'partial-without-newline')
                self.assertEqual(p.returncode,1);self.assertNotIn('UNSAFE_CONTINUATION',p.stdout)

    def test_ambiguous_existing_dotenv_rejected(self):
        target=self.work/'.env'
        for before in [b"OTHER='multiline\nTEST_VALUE=part-of-value\nend'\n", b'OTHER="unterminated\n', b"OTHER=`command`\n"]:
            with self.subTest(before=before):
                target.write_bytes(before)
                p=self.wizard('write_env TEST_VALUE "fake"')
                self.assertNotEqual(p.returncode,0);self.assertEqual(target.read_bytes(),before)
                self.assertEqual(list(self.work.glob('.env.wizard.*')),[])

    def test_write_failure_removes_temp_and_preserves_original(self):
        target=self.work/'.env';target.write_bytes(b"KEEP='original'\n")
        self.stub('mv','exit 1')
        p=self.wizard('write_env TEST_VALUE "fake"')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(target.read_bytes(),b"KEEP='original'\n")
        self.assertEqual(list(self.work.glob('.env.wizard.*')),[])

    def test_concurrent_change_detected_without_overwrite(self):
        target=self.work/'.env';target.write_bytes(b"KEEP='original'\n")
        awk=shutil.which('awk')
        self.stub('awk', f'{awk} "$@"; printf "EXTERNAL=preserved\\n" >> "$ENV_FILE"')
        p=self.wizard('write_env TEST_VALUE "fake"')
        self.assertNotEqual(p.returncode,0)
        self.assertEqual(target.read_bytes(),b"KEEP='original'\nEXTERNAL=preserved\n")
        self.assertEqual(list(self.work.glob('.env.wizard.*')),[])

    def test_stage_count_incomplete_and_declined_submission(self):
        p=self.wizard('TOTAL_STAGES=2; stage "First"; finish')
        self.assertEqual(p.returncode,2);self.assertIn('incomplete',p.stdout)
        self.env['WIZARD_GITHUB_REPO']='synthetic-owner/test-only'
        self.stub('gh','if [[ "$1 $2" == "auth status" ]]; then exit 0; fi; touch "$HOME/unexpected-submission"')
        p=self.wizard('set_secret TEST_SECRET "fake-canary"; finish','yesterday\n')
        self.assertEqual(p.returncode,2);self.assertFalse((self.work/'unexpected-submission').exists())

    def test_public_var_explicit_gate_and_pinned_destination(self):
        self.env['WIZARD_GITHUB_REPO']='synthetic-owner/test-only'
        self.stub('gh', 'if [[ "$1 $2" == "auth status" ]]; then exit 0; fi; printf "%s\\n" "$@" > "$HOME/stub-var-args"')
        p=self.wizard('set_var TEST_PUBLIC "public fake value"; finish','yes\n',0)
        self.assertEqual((self.work/'stub-var-args').read_text().splitlines(),['variable','set','TEST_PUBLIC','--repo','synthetic-owner/test-only','--body','public fake value'])

    def test_term_stops_without_later_stages(self):
        body=''.join(HELPERS['wizard'].read_text().splitlines(keepends=True)[:-1])
        code=body+'\nprintf ready > "$HOME/ready"\npause "Wait"\nprintf unsafe > "$HOME/unsafe"\n'
        p=subprocess.Popen([BASH,'-c',code],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,cwd=self.work,env=self.env)
        try:
            until=time.monotonic()+3
            while not (self.work/'ready').exists() and time.monotonic()<until:time.sleep(0.01)
            self.assertTrue((self.work/'ready').exists())
            p.send_signal(signal.SIGTERM)
            stdout,stderr=p.communicate(timeout=3)
            self.assertEqual(p.returncode,143,stdout+stderr)
            self.assertFalse((self.work/'unsafe').exists())
            self.assertEqual(list(self.work.glob('.env.wizard.*')),[])
        finally:
            if p.poll() is None:p.kill();p.wait()

    def test_rejected_value_is_recorded_and_later_stages_run(self):
        self.stub('mv', 'if [[ ! -e "$HOME/mv-failed" ]]; then touch "$HOME/mv-failed"; exit 1; fi; exec /bin/mv "$@"')
        self.env['FAKE_VALUE'] = "it's"
        code = ('TOTAL_STAGES=1; stage "Values"\n'
                'write_env FAILED_WRITE "fake-canary-1" || SKIPPED+=("FAILED_WRITE (not written)")\n'
                'write_env BAD_VALUE "$FAKE_VALUE" || SKIPPED+=("BAD_VALUE (not written)")\n'
                'write_env LATER_VALUE "later" || SKIPPED+=("LATER_VALUE (not written)")\n'
                'finish')
        p = self.wizard(code)
        text = p.stdout + p.stderr
        self.assertEqual(p.returncode, 2, text)
        self.assertIn('incomplete', text.lower())
        self.assertIn('FAILED_WRITE (not written)', text); self.assertIn('BAD_VALUE (not written)', text)
        self.assertEqual((self.work/'.env').read_bytes(), b"LATER_VALUE='later'\n")
        self.assertNotIn("it's", text); self.assertNotIn('fake-canary-1', text)
        self.assertEqual(list(self.work.glob('.env.wizard.*')), [])

    def test_full_template_rejected_value_reports_incomplete(self):
        p=subprocess.run([BASH,str(HELPERS['wizard'])],input="\npk_test_it's\nfake-secret-canary-731\n",text=True,cwd=self.work,env=self.env,capture_output=True,timeout=5)
        text=p.stdout+p.stderr
        self.assertEqual(p.returncode,2,text)
        self.assertIn('STRIPE_PUBLISHABLE_KEY',text); self.assertIn('incomplete',text.lower())
        self.assertEqual((self.work/'.env').read_bytes(),b"STRIPE_SECRET_KEY='fake-secret-canary-731'\n")
        self.assertNotIn('fake-secret-canary-731',text)

    def test_full_template_rerun_uses_stubs_and_saved_values(self):
        p=subprocess.run([BASH,str(HELPERS['wizard'])],input='\npk_test_fake\nfake-secret-canary-731\n',text=True,cwd=self.work,env=self.env,capture_output=True,timeout=5)
        self.assertNotIn('fake-secret-canary-731', p.stdout+p.stderr)
        self.assertTrue((self.work/'.env').exists(),p.stdout+p.stderr)
        before=(self.work/'.env').read_bytes()
        q=subprocess.run([BASH,str(HELPERS['wizard'])],input='\n\n\n',text=True,cwd=self.work,env=self.env,capture_output=True,timeout=5)
        self.assertEqual((self.work/'.env').read_bytes(),before,q.stdout+q.stderr)
        self.assertTrue((self.work/'browser-calls').exists())
        self.assertIn('incomplete',(q.stdout+q.stderr).lower()); self.assertEqual(q.returncode, 2)

class HITL(Isolated):
    def hitl(self,data):
        return subprocess.run([BASH,str(HELPERS['hitl'])],input=data,text=True,cwd=self.work,env=self.env,capture_output=True,timeout=5)
    def test_eof_at_each_prompt_stops(self):
        for data in ['', '\n', '\ny\n']:
            with self.subTest(data=data):
                p=self.hitl(data); self.assertEqual(p.returncode,2,p.stdout+p.stderr)
                self.assertIn('STATUS=incomplete',p.stderr); self.assertNotIn('STATUS=complete',p.stdout)
    def test_fake_actions_exact_answer_and_inert_capture(self):
        p=self.hitl('\nyesterday\ny\n$(touch should-not-exist) fake; & message\n')
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
        self.assertIn('Please enter y or n',p.stdout)
        self.assertIn('ERRORED=y',p.stdout); self.assertIn('ERROR_MSG=',p.stdout)
        self.assertIn('STATUS=complete',p.stdout); self.assertFalse((self.work/'should-not-exist').exists())
        self.assertNotIn('ERRORED=yesterday',p.stdout)

class Guard(Isolated):
    def guard(self,payload):
        return subprocess.run([BASH,str(HELPERS['guard'])],input=payload,text=True,cwd=self.work,env=self.env,capture_output=True,timeout=5)
    def test_basic_safe_and_dangerous_patterns(self):
        for command,code in [('git status',0),('git diff --stat',0),('git push origin main',2),
                             ('git reset --hard HEAD',2),('git clean -fd',2),('git branch -D topic',2),
                             ('git checkout .',2),('git restore .',2),('git -C /tmp push origin main',2),('git clean -df',2),
                             ('git -c x=y push origin main',2),('git -c "a.b=c d" reset --hard',2),('git -c user.name=x status',0)]:
            with self.subTest(command=command):
                p=self.guard(json.dumps({'tool_input':{'command':command}})); self.assertEqual(p.returncode,code,p.stdout+p.stderr)
    def test_malformed_missing_and_nonstring_fail_closed(self):
        for payload in ['{broken','', '{}', '{"tool_input":{}}','{"tool_input":{"command":null}}', '{"tool_input":{"command":[]}}']:
            with self.subTest(payload=payload):
                p=self.guard(payload); self.assertNotEqual(p.returncode,0,p.stdout+p.stderr)
    def test_missing_jq_fail_closed(self):
        minimal=self.work/'minimal'; minimal.mkdir()
        for cmd in ['cat','grep']:
            (minimal/cmd).symlink_to(shutil.which(cmd))
        self.env['PATH']=str(minimal)
        p=self.guard('{"tool_input":{"command":"git status"}}')
        self.assertNotEqual(p.returncode,0,p.stdout+p.stderr)

class Config(Isolated):
    def test_static_rules_and_literal_root_regex(self):
        source=HELPERS['config'].read_text()
        modified=source.replace('"src/packages"','"src/pkg.+[x]"')
        self.assertNotEqual(source,modified,'Root customization fixture did not change literal')
        for filename,body,root in [('normal.cjs',source,'src/packages'),('metachar.cjs',modified,'src/pkg.+[x]')]:
            path=self.work/filename;path.write_text(body)
            js=r'''
const assert=require('node:assert/strict'); const c=require(process.argv[1]); const R=process.argv[2];
const names=c.forbidden.map(r=>r.name);
assert.deepEqual(names,['entrypoint-boundary-from-app','entrypoint-boundary-across-packages','tests-through-entrypoints','tests-folder-is-private','no-circular']);
assert(c.forbidden.every(r=>r.severity==='error')); assert.equal(c.forbidden[4].to.circular,true);
// Explicit lightweight regex inspection. This is NOT native dependency-cruiser execution.
function blocked(name,from,to){const r=c.forbidden.find(x=>x.name===name);const match=r.from.path?new RegExp(r.from.path).exec(from):[''];if(!match)return false;if(r.from.pathNot&&new RegExp(r.from.pathNot).test(from))return false;const expand=s=>s.replace(/\$1/g,(match[1]||'').replace(/[.*+?^${}()|[\]\\]/g,'\\$&'));return (!r.to.path||new RegExp(expand(r.to.path)).test(to))&&(!r.to.pathNot||!new RegExp(expand(r.to.pathNot)).test(to));}
assert(!blocked(names[0],'src/app.ts',R+'/a/index.ts')); assert(blocked(names[0],'src/app.ts',R+'/a/any/deep.ts'));
assert(!blocked(names[1],R+'/a/index.ts',R+'/a/lib/x.ts'));assert(blocked(names[1],R+'/a/index.ts',R+'/b/lib/x.ts'));
assert(blocked(names[2],R+'/a/tests/x.ts',R+'/a/lib/x.ts'));assert(!blocked(names[2],R+'/a/tests/x.ts',R+'/a/tests/fixture.ts'));assert(blocked(names[2],R+'/a/tests/x.ts',R+'/b/tests/fixture.ts'));
assert(blocked(names[3],R+'/a/index.ts',R+'/a/tests/fixture.ts'));
if(R.includes('['))assert(!blocked(names[0],'src/app.ts','src/pkgZZx/a/lib/x.ts'));
console.log('Static rule shape and synthetic path regex checks passed; dependency-cruiser native execution UNRUN.');
'''
            p=subprocess.run([NODE,'-e',js,str(path),root],text=True,capture_output=True,cwd=self.work,env=self.env)
            self.assertEqual(p.returncode,0,p.stdout+p.stderr)

if __name__=='__main__':
    print(json.dumps({'helper_sha256':{k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in HELPERS.items()},
                      'runtime_versions':{'python':subprocess.check_output(['python3','--version'],text=True).strip(),
                      'bash':subprocess.check_output([BASH,'--version'],text=True).splitlines()[0],
                      'node':subprocess.check_output([NODE,'--version'],text=True).strip(),
                      'jq':subprocess.check_output(['jq','--version'],text=True).strip()},
                      'scope':'Synthetic temporary data; stubbed gh/browser; no network, installation, real credentials or account writes.',
                      'dependency_cruiser_native':'UNRUN; Node regex checks only',
                      'guard_limit':'Pattern filter only; not a shell parser or OS sandbox. Unknown encodings, aliases and obfuscation are not guaranteed blocked.'},indent=2),flush=True)
    unittest.main(verbosity=2)
