#!/usr/bin/env python3
"""Bounded advisor ledger. Records host observations; never executes their commands.

Files and hashes prove byte identity, not who wrote them or whether a reported
host event happened. The parent must obtain observations from actual host tools.
No secrets should be put in receipts. State and ownership files are local control
records, not an authorization source or protection against a malicious operator.
"""
import argparse
import contextlib
import copy
import fcntl
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tempfile

VERSION = 1
OWNER = '.agent-ops-owner.json'
GUARD = '.agent-ops.lock'
HEX = re.compile(r'^[0-9a-f]{64}$')
CONTROLS = ('outcome', 'evidence', 'authority', 'stops', 'state', 'tool_contracts', 'recovery', 'cost', 'observability', 'verification')
PEER_TERMINAL = {'verified', 'verified-with-dissent', 'failed', 'unverifiable', 'stopped'}
IDENT = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$')
ROLE_FILE = Path(__file__).resolve().parents[1] / 'references' / 'roles.md'
ROLE_HEADINGS = {'worker': '## Worker', 'critic': '## Fresh critic'}
RETURN_FIELDS = 'contract_sha256 task_id launch_id worker_id status artifacts reported_writes criteria commands evidence'
REVIEW_FIELDS = 'contract_sha256 launch_id worker_id subject_sha256 verdict read_only reported_writes findings commands evidence'


class Invalid(Exception):
    pass


class Refused(Exception):
    pass


def need(test, message, kind=Refused):
    if not test:
        raise kind(message)


def keys(obj, required):
    need(isinstance(obj, dict), 'expected an object', Invalid)
    need(set(obj) == set(required.split()), 'object fields must be: ' + required, Invalid)


def fields(obj, required, optional):
    # Later additions stay optional so manifests, states and receipts written before them still validate.
    need(isinstance(obj, dict), 'expected an object', Invalid)
    req, opt = set(required.split()), set(optional.split())
    need(req <= set(obj) <= req | opt, 'object fields must be: %s (optional: %s)' % (required, optional), Invalid)


def string(value, label):
    need(isinstance(value, str) and bool(value.strip()), label + ' must be a nonempty string', Invalid)
    return value


def identifier(value, label):
    need(isinstance(value, str) and bool(IDENT.fullmatch(value)), label + ' is invalid', Invalid)
    return value


def strings(value, label):
    need(isinstance(value, list), label + ' must be an array', Invalid)
    for item in value:
        string(item, label + ' entry')
    need(len(set(value)) == len(value), label + ' contains duplicates', Invalid)
    return value


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def reject_duplicate(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, 'duplicate JSON key: ' + key, Invalid)
        result[key] = value
    return result


def read_json(path):
    try:
        return json.loads(Path(path).read_text(), object_pairs_hook=reject_duplicate,
                          parse_constant=lambda x: (_ for _ in ()).throw(Invalid('nonfinite JSON number')))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise Invalid('cannot read JSON: ' + str(exc)) from exc


def relative(value):
    string(value, 'path')
    p = PurePosixPath(value)
    need(not p.is_absolute() and str(p) == value and '\\' not in value
         and all(part not in ('.', '..', '') for part in p.parts), 'unsafe relative path: ' + value, Invalid)
    return value


def overlap(a, b):
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


def safe(root, rel, must_exist=False):
    relative(rel)
    path = root / rel
    current = root
    for part in PurePosixPath(rel).parts:
        current = current / part
        need(not current.is_symlink(), 'symlink path refused: ' + rel)
    need(path.resolve().is_relative_to(root), 'path leaves workspace: ' + rel)
    if must_exist:
        need(path.is_file(), 'missing regular file: ' + rel)
        need(stat.S_ISREG(path.stat().st_mode), 'not a regular file: ' + rel)
    if path.exists() and path.is_file():
        need(path.stat().st_nlink == 1, 'hard-linked file refused: ' + rel)
    return path


def hash_file(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def file_ref(root, ref, evidence_dir=None, files=True):
    # files=False checks only the reference's shape: a rehearsal names files a child has not written yet.
    keys(ref, 'path sha256')
    relative(ref['path'])
    need(isinstance(ref['sha256'], str) and bool(HEX.fullmatch(ref['sha256'])), 'bad sha256', Invalid)
    if evidence_dir:
        need(ref['path'].startswith(evidence_dir + '/'), 'evidence must be inside evidence_dir')
    if files:
        need(hash_file(safe(root, ref['path'], True)) == ref['sha256'], 'file hash drift: ' + ref['path'])
    return ref


def refs(root, value, evidence_dir=None, files=True):
    need(isinstance(value, list), 'file references must be an array', Invalid)
    for ref in value:
        file_ref(root, ref, evidence_dir, files)
    paths = [ref['path'] for ref in value]
    need(len(paths) == len(set(paths)), 'duplicate artifact path', Invalid)
    return paths


def workspace(value):
    string(value, 'workspace')
    root = Path(value)
    need(root.is_absolute() and root.is_dir() and root.resolve() == root, 'workspace must be an existing absolute real directory', Invalid)
    return root


def activation_gate(m):
    text = string(m['activation_request'], 'activation_request')
    need(type(m['peer_active']) is bool and type(m['gauntlet_requested']) is bool,
         'peer flags must be booleans', Invalid)
    need(not m['peer_active'] and not m['gauntlet_requested'], 'Gauntlet/controller exclusion')
    need(not re.search(r'\bgauntlet\b', text, re.I), 'Gauntlet and delegation named together')
    names = r'(?:bounded[ -]delegation|agent[ -]ops(?:[ -]bounded)?[ -]delegation|(?:fable|sol|astra)[ -]advisor)'
    # The opening clause must be an imperative, never a quotation or condition.
    match = re.match(r'^\s*(?:please\s+)?(?:use|run|start)\s+' + names + r'\b', text, re.I)
    alternate = re.match(r'^\s*run this as a multi-thread session\b', text, re.I)
    need(bool(match or alternate), 'no explicit delegation imperative')
    tail = text[(match or alternate).end():]
    first_clause = re.split(r'[;\n.]', tail, maxsplit=1)[0]
    need(not re.search(r'\b(?:if|unless|provided that|only when)\b', first_clause, re.I),
         'conditional activation refused')
    revoked = r"\b(?:cancel|revoke|stop|disable|(?:do not|don['’]t|never)\s+(?:use|run|start))\s+(?:(?:using|running)\s+)?(?:it\b|this(?:\s+run)?\b|the\s+(?:advisor|delegation|run)\b|" + names + r'\b)'
    need(not re.search(revoked, tail, re.I), 'same-request revoked activation refused')


def peer_gate(m):
    root = Path(m['workspace'])
    paths = list(strings(m['peer_state_paths'], 'peer_state_paths'))
    for rel in paths:
        peer = read_json(safe(root, rel, True))
        need(isinstance(peer, dict), 'invalid peer state', Invalid)
        need(peer.get('status') in PEER_TERMINAL, 'declared Gauntlet peer is active or unknown: ' + rel)


def check_transfers(value):
    # Each entry is one approved bundle: who receives data, why, and which paths it may carry.
    need(isinstance(value, list), 'transfers must be an array', Invalid)
    seen = set()
    for entry in value:
        keys(entry, 'recipient purpose paths')
        pair = (string(entry['recipient'], 'transfer recipient'), string(entry['purpose'], 'transfer purpose'))
        strings(entry['paths'], 'transfer paths')
        need(bool(entry['paths']), 'transfer paths must not be empty', Invalid)
        for path in entry['paths']:
            relative(path)
        need(pair not in seen, 'duplicate transfer recipient and purpose', Invalid)
        seen.add(pair)


def validate_manifest(m, state_path, manifest_path=None):
    fields(m, 'version owner mode run_id workspace parent_id plan inputs evidence_dir integration_outputs integration_criteria integration_checks tasks budget peer_controllers activation_request peer_active gauntlet_requested peer_state_paths', 'transfers')
    need(type(m['version']) is int and m['version'] == VERSION, 'unsupported manifest version', Invalid)
    need(m['owner'] == 'agent-ops' and m['mode'] == 'advisor', 'unsupported owner or mode', Invalid)
    identifier(m['run_id'], 'run_id')
    string(m['parent_id'], 'parent_id')
    root = workspace(m['workspace'])
    activation_gate(m)
    peer_gate(m)
    expected_state = root / '.fable-advisor' / 'runs' / m['run_id'] / 'run-manifest.json'
    need(state_path == expected_state, 'state must use .fable-advisor/runs/<run_id>/run-manifest.json', Invalid)
    state_rel = state_path.relative_to(root).as_posix() if state_path.is_relative_to(root) else None
    need(state_rel is not None, 'state must be inside workspace', Invalid)
    safe(root, state_rel)
    file_ref(root, m['plan'])
    input_paths = refs(root, m['inputs'])
    need(m['plan']['path'] not in input_paths, 'plan duplicated as input', Invalid)
    relative(m['evidence_dir'])
    integrated = strings(m['integration_outputs'], 'integration_outputs')
    need(bool(integrated), 'integration_outputs must not be empty', Invalid)
    check_definitions(m['integration_criteria'], m['integration_checks'])
    keys(m['budget'], 'launches repairs concurrency')
    need(type(m['budget']['launches']) is int and m['budget']['launches'] > 0, 'launch budget must be positive', Invalid)
    need(type(m['budget']['concurrency']) is int and m['budget']['concurrency'] > 0, 'concurrency budget must be positive', Invalid)
    need(type(m['budget']['repairs']) is int and m['budget']['repairs'] >= 0, 'repair budget must be nonnegative', Invalid)
    check_transfers(m.get('transfers', []))
    need(m['peer_controllers'] == [], 'another controller is selected')
    need(isinstance(m['tasks'], list) and bool(m['tasks']), 'tasks must be a nonempty array', Invalid)
    tasks = {}
    for task in m['tasks']:
        keys(task, 'id depends_on reads outputs required criteria checks')
        identifier(task['id'], 'task id')
        need(task['id'] not in tasks, 'duplicate task id', Invalid)
        strings(task['depends_on'], 'depends_on')
        strings(task['reads'], 'reads')
        strings(task['outputs'], 'outputs')
        need(type(task['required']) is bool, 'required must be boolean', Invalid)
        need(bool(task['outputs']), 'worker tasks need at least one output', Invalid)
        check_definitions(task['criteria'], task['checks'])
        tasks[task['id']] = task
    need(any(t['required'] for t in tasks.values()), 'at least one task must be required', Invalid)
    for task in tasks.values():
        need(all(d in tasks and d != task['id'] for d in task['depends_on']), 'unknown/self dependency', Invalid)
    seen, visiting = set(), set()
    def visit(task_id):
        need(task_id not in visiting, 'task dependency cycle', Invalid)
        if task_id in seen:
            return
        visiting.add(task_id)
        for dep in tasks[task_id]['depends_on']:
            visit(dep)
        visiting.remove(task_id)
        seen.add(task_id)
    for task_id in tasks:
        visit(task_id)
    protected = [state_rel, state_rel + '.lock', str(PurePosixPath(state_rel).with_name('run-log.jsonl')), OWNER, GUARD, m['plan']['path']] + input_paths + m['peer_state_paths']
    if manifest_path and manifest_path.is_relative_to(root):
        protected.append(manifest_path.relative_to(root).as_posix())
    need(all(not overlap(m['evidence_dir'], p) for p in protected), 'evidence directory overlaps control/input files', Invalid)
    outputs = integrated + [p for task in tasks.values() for p in task['outputs']]
    for index, path in enumerate(outputs):
        safe(root, path)
        need(all(not overlap(path, p) for p in protected + [m['evidence_dir']]), 'output overlaps protected path: ' + path, Invalid)
        need(all(not overlap(path, p) for p in outputs[:index]), 'output scopes overlap: ' + path, Invalid)
    base_reads = set(input_paths + [m['plan']['path']])
    for task in tasks.values():
        allowed_reads = base_reads | {p for d in task['depends_on'] for p in tasks[d]['outputs']}
        need(all(relative(p) in allowed_reads for p in task['reads']), 'read scope is not an approved input/direct dependency', Invalid)
    return root


def atomic(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.' + path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(canonical(value) + b'\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        dfd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(dfd)
        finally:
            os.close(dfd)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


@contextlib.contextmanager
def locked(path):
    need(not path.is_symlink(), 'lock symlink refused')
    flags = os.O_CREAT | os.O_RDWR | getattr(os, 'O_NOFOLLOW', 0)
    fd = os.open(path, flags, 0o600)
    try:
        need(os.fstat(fd).st_nlink == 1, 'hard-linked lock refused')
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def sync_log(path, s):
    log = path.with_name('run-log.jsonl')
    safe(Path(s['manifest']['workspace']), log.relative_to(Path(s['manifest']['workspace'])).as_posix())
    records = [{'event': 'initialized', 'run_id': s['manifest']['run_id'], 'contract_sha256': s['contract_sha256']}]
    if s['terminal'] and not s['terminal'].get('outstanding'):
        terminal_map = {'complete': 'accepted-and-synthesized', 'stopped': 'cancelled', 'revoked': 'cancelled',
                        'blocked': 'blocked', 'failed': 'failed', 'budget-exhausted': 'budget-exhausted'}
        records.append({'event': 'terminal', 'state': terminal_map[s['terminal']['status']]})
    wanted = b''.join(canonical(r) + b'\n' for r in records)
    if log.exists() and log.read_bytes() == wanted:
        return
    fd, temporary = tempfile.mkstemp(prefix='.run-log.', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(wanted)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, log)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def save(path, s):
    s['state_sha256'] = digest({k: v for k, v in s.items() if k != 'state_sha256'})
    atomic(path, s)
    sync_log(path, s)


def load(path, check_drift=True):
    need(not path.is_symlink(), 'state symlink refused')
    s = read_json(path)
    keys(s, 'version manifest manifest_path manifest_sha256 contract_sha256 activation launches reviews integration repair_cycles terminal state_sha256')
    need(s['version'] == VERSION, 'unsupported state version', Invalid)
    need(s['state_sha256'] == digest({k: v for k, v in s.items() if k != 'state_sha256'}), 'state integrity mismatch')
    need(s['contract_sha256'] == digest(s['manifest']), 'contract digest mismatch')
    root = workspace(s['manifest']['workspace'])
    safe(root, path.relative_to(root).as_posix(), True)
    need(all(isinstance(s[k], list) for k in ('launches', 'reviews', 'repair_cycles')), 'invalid state arrays', Invalid)
    if check_drift:
        validate_manifest(s['manifest'], path, Path(s['manifest_path']))
        manifest_path = Path(s['manifest_path'])
        need(manifest_path == manifest_path.resolve() and manifest_path.is_file(), 'manifest path changed or is a symlink')
        need(hash_file(manifest_path) == s['manifest_sha256'], 'manifest bytes changed')
        for launch in s['launches']:
            # Launches recorded before handoff checks existed carry no handoff and stay valid.
            for field in ('assignment', 'return_example', 'packet'):
                if (launch.get('handoff') or {}).get(field):
                    file_ref(root, launch['handoff'][field], s['manifest']['evidence_dir'])
            if launch['observation']:
                file_ref(root, launch['observation']['evidence'], s['manifest']['evidence_dir'])
                if 'continuation_evidence' in launch['observation']:
                    file_ref(root, launch['observation']['continuation_evidence'], s['manifest']['evidence_dir'])
            if launch['result']:
                verify_result_files(s, launch['result'], current_artifacts=(
                    launch['result'].get('status') == 'success' and launch['launch_id'] not in invalidated(s)))
        for cycle in s['repair_cycles']:
            file_ref(root, cycle['request']['evidence'], s['manifest']['evidence_dir'])
            verify_result_files(s, cycle['archived_integration'], current_artifacts=False)
        if s['activation']:
            file_ref(root, s['activation']['evidence'], s['manifest']['evidence_dir'])
        for review in s['reviews']:
            verify_result_files(s, review)
        if s['integration']:
            verify_result_files(s, s['integration'])
    return s


def commands(s, value, successful=True, files=True):
    need(isinstance(value, list), 'commands must be an array', Invalid)
    for command in value:
        keys(command, 'argv exit_code evidence')
        need(isinstance(command['argv'], list) and bool(command['argv']), 'argv must be nonempty array', Invalid)
        for arg in command['argv']:
            string(arg, 'argv entry')
        need(type(command['exit_code']) is int, 'exit_code must be integer', Invalid)
        need(not successful or command['exit_code'] == 0, 'successful receipt contains a failed command')
        file_ref(Path(s['manifest']['workspace']), command['evidence'], s['manifest']['evidence_dir'], files)


def verify_result_files(s, result, current_artifacts=True, files=True):
    root = Path(s['manifest']['workspace'])
    file_ref(root, result['evidence'], s['manifest']['evidence_dir'], files)
    successful_result = result.get('status', 'success') == 'success' and result.get('verdict') != 'rejected'
    commands(s, result.get('commands', []), successful_result, files)
    if 'criteria' in result:
        criteria(s, result['criteria'], successful_result, files)
    if not files:
        return
    if current_artifacts and 'artifacts' in result:
        refs(root, result['artifacts'])
    if current_artifacts and 'integrated_artifacts' in result:
        refs(root, result['integrated_artifacts'])


def check_definitions(names, checks):
    strings(names, 'criteria')
    need(bool(names), 'approved criteria must not be empty', Invalid)
    need(isinstance(checks, list), 'checks must be an array', Invalid)
    for argv in checks:
        need(isinstance(argv, list) and bool(argv), 'check argv must be a nonempty array', Invalid)
        for arg in argv:
            string(arg, 'check argv entry')
    need(len({canonical(a) for a in checks}) == len(checks), 'duplicate approved check', Invalid)


def coverage(data, names, checks):
    need({c['name'] for c in data['criteria']} == set(names), 'return criteria do not match approved criteria')
    need(sorted(canonical(c['argv']) for c in data['commands']) == sorted(canonical(a) for a in checks),
         'return commands do not exactly cover approved checks')


def criteria(s, value, successful_status=True, files=True):
    need(isinstance(value, list) and bool(value), 'criteria must be a nonempty array', Invalid)
    names = []
    for criterion in value:
        keys(criterion, 'name status evidence')
        names.append(string(criterion['name'], 'criterion name'))
        need(criterion['status'] in ('pass', 'fail'), 'invalid criterion status', Invalid)
        need(not successful_status or criterion['status'] == 'pass', 'successful return contains a failed criterion')
        file_ref(Path(s['manifest']['workspace']), criterion['evidence'], s['manifest']['evidence_dir'], files)
    need(len(names) == len(set(names)), 'duplicate criterion', Invalid)


def task_map(s):
    return {t['id']: t for t in s['manifest']['tasks']}


def invalidated(s):
    return {launch_id for cycle in s['repair_cycles'] for launch_id in cycle['invalidated_launch_ids']}


def current_reviews(s):
    start = s['repair_cycles'][-1]['reviews_before'] if s['repair_cycles'] else 0
    return s['reviews'][start:]


def repairs_used(s):
    # One authorized repair cycle includes first replacement launches and its fresh critic.
    # Repeating a failed task or an unchanged critic outside that grant costs another unit.
    return len(s['repair_cycles']) + sum(l['repair'] for l in s['launches'])


def latest(s, task_id):
    stale = invalidated(s)
    return next((l for l in reversed(s['launches']) if l['task_id'] == task_id and l['launch_id'] not in stale), None)


def successful(launch):
    return bool(launch and launch['result'] and launch['result']['status'] == 'success')


def ready(s, task):
    return all(successful(latest(s, d)) for d in task['depends_on'])


def all_done(s):
    return all(not task['required'] or successful(latest(s, task['id'])) for task in s['manifest']['tasks'])


def subject(s):
    return digest({'workers': [{'launch_id': l['launch_id'], 'observation': l['observation'], 'result': l['result']}
                   for l in s['launches'] if l['role'] == 'worker' and successful(l) and l['launch_id'] not in invalidated(s)],
                   'integration': s['integration'], 'repair_cycle': len(s['repair_cycles'])})


def active(s):
    need(s['activation'] is not None, 'run is not explicitly activated')
    need(s['terminal'] is None, 'run is terminal: ' + str(s['terminal'] and s['terminal']['status']))


def bound(s, data):
    need(data['contract_sha256'] == s['contract_sha256'], 'receipt is bound to another contract')


def find_launch(s, launch_id):
    found = next((l for l in s['launches'] if l['launch_id'] == launch_id), None)
    need(found is not None, 'unknown launch_id')
    return found


def owner_value(s, path):
    return {'state': str(path), 'run_id': s['manifest']['run_id'], 'contract_sha256': s['contract_sha256']}


def check_owner(s, path):
    owner = safe(Path(s['manifest']['workspace']), OWNER)
    need(owner.is_file() and read_json(owner) == owner_value(s, path), 'workspace has no matching active owner')


def launch_cost(launch):
    # A launch costs itself plus its children: the reserved count until a return reports the actual
    # count, then the actual count, so an overrun stays counted. Legacy records reserve none.
    actual = launch.get('descendant_launches')
    children = actual if launch['result'] is not None and actual is not None else launch.get('reserved_descendants', 0)
    return 1 + children


def launches_used(s):
    return sum(launch_cost(l) for l in s['launches'])


def needed_tasks(s):
    # Required tasks and every task they transitively depend on, optional or not.
    tasks = task_map(s)
    closure, stack = set(), [t for t in tasks if tasks[t]['required']]
    while stack:
        task_id = stack.pop()
        if task_id not in closure:
            closure.add(task_id)
            stack.extend(tasks[task_id]['depends_on'])
    return closure


def optional_launch(s, data):
    """A launch the approved scope does not need: a task outside the required closure, or another
    critic after a current acceptance, since finalize needs no further review."""
    if data['role'] == 'worker':
        return isinstance(data['task_id'], str) and data['task_id'] in task_map(s) and data['task_id'] not in needed_tasks(s)
    if data['role'] == 'critic':
        reviews = current_reviews(s)
        return bool(reviews) and reviews[-1]['verdict'] == 'accepted'
    return False


def launch_balance(s):
    """Launches left against the minimum the approved scope still needs: one per required task or
    prerequisite without an accepted or running result, plus one fresh critic until a review accepts."""
    needed = 0
    for task_id in needed_tasks(s):
        last = latest(s, task_id)
        if last is None or (last['result'] and last['result']['status'] != 'success'):
            needed += 1
    reviews = current_reviews(s)
    critic_running = any(l['role'] == 'critic' and l['result'] is None for l in s['launches'])
    if not (reviews and reviews[-1]['verdict'] == 'accepted') and not critic_running:
        needed += 1
    remaining = s['manifest']['budget']['launches'] - launches_used(s)
    return {'remaining': remaining, 'needed': needed, 'deliverable': remaining >= needed}


def descendants(data, field='descendant_launches'):
    if field in data:
        count = data[field]
        need(type(count) is int and count >= 0, field + ' must be a nonnegative integer', Invalid)
    return data.get(field, 0)


def within_cap(s, path):
    # Recorded after a return reports its children: the overrun stays on record and nothing more is accepted.
    used, cap = launches_used(s), s['manifest']['budget']['launches']
    if used > cap:
        terminate(s, path, 'budget-exhausted', 'reported child sessions raise launch usage to %d of %d; '
                  'no result is accepted over the cap' % (used, cap))


def packet_unchanged(s, launch):
    # Every member of the critic's frozen packet, cited or not, must still have its frozen bytes.
    packet = launch.get('packet')
    if not packet:
        return
    root = Path(s['manifest']['workspace'])
    changed = []
    for rel, value in sorted(packet['files'].items()):
        target = safe(root, rel)
        if not target.is_file() or hash_file(target) != value:
            changed.append(rel)
    need(not changed, 'review packet members changed since the critic launch: ' + ', '.join(changed))


def role_brief(role):
    try:
        text = ROLE_FILE.read_text(encoding='utf-8')
    except OSError as exc:
        raise Refused('role briefs unavailable: ' + str(exc))
    need(ROLE_HEADINGS[role] + '\n' in text, 'role brief missing from references/roles.md: ' + role)
    return ' '.join(text.split(ROLE_HEADINGS[role] + '\n', 1)[1].split('\n## ', 1)[0].split())


def git(root, *args, stdin=b''):
    # Read-only Git queries returning bytes; optional locks and fsmonitor stay off so the index is not rewritten.
    # None means Git is not installed, which the packet check treats like a folder outside Git.
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_LITERAL_PATHSPECS='1')
    try:
        return subprocess.run(['git', '-c', 'core.fsmonitor=false', '-C', str(root), *args],
                              input=stdin, capture_output=True, env=env, timeout=300)
    except FileNotFoundError:
        return None
    except (OSError, subprocess.SubprocessError) as exc:
        raise Refused('cannot run git: ' + str(exc))


def packet_check(s, ref):
    """The critic's frozen packet: a manifest of every member with its hash. Its revision is derived
    from Git: HEAD when every member is committed unchanged there, otherwise null. The stated
    revision must match, so the reviewer is never told a revision the bytes do not match."""
    m = s['manifest']
    root = Path(m['workspace'])
    file_ref(root, ref, m['evidence_dir'])
    packet = read_json(safe(root, ref['path'], True))
    keys(packet, 'revision files')
    need(packet['revision'] is None or isinstance(packet['revision'], str), 'packet revision must be text or null', Invalid)
    paths = refs(root, packet['files'])
    required = [m['plan']['path']] + [i['path'] for i in m['inputs']] + m['integration_outputs']
    missing = [p for p in required if p not in paths]
    need(not missing, 'packet manifest is missing required members: ' + ', '.join(missing))
    derived, why = None, 'the workspace is not in a Git work tree'
    probe = git(root, 'rev-parse', '--is-inside-work-tree', '--show-prefix')
    if probe is not None and probe.returncode == 0 and probe.stdout.split(b'\n')[0] == b'true':
        prefix = probe.stdout.split(b'\n')[1].decode()
        head = git(root, 'rev-parse', '--verify', '-q', 'HEAD')
        why = 'Git has no HEAD commit'
        if head.returncode == 0 and head.stdout.strip():
            revision = head.stdout.strip().decode()
            # Compare the bytes on disk with the blobs at HEAD directly; index flags such as
            # assume-unchanged cannot hide a difference.
            digests = {f['path']: f['sha256'] for f in packet['files']}
            query = [p for p in paths if '\n' not in p]
            batch = git(root, 'cat-file', '--batch', stdin=''.join('%s:%s%s\n' % (revision, prefix, p) for p in query).encode())
            need(batch.returncode == 0, 'cannot read Git blobs for packet members')
            out, pos, differ = batch.stdout, 0, [p for p in paths if '\n' in p]
            for rel in query:
                end = out.index(b'\n', pos)
                header, pos = out[pos:end].split(), end + 1
                if len(header) == 3 and header[1] == b'blob':
                    blob = out[pos:pos + int(header[2])]
                    pos += int(header[2]) + 1
                    if hashlib.sha256(blob).hexdigest() == digests[rel]:
                        continue
                differ.append(rel)
            derived = None if differ else revision
            why = 'members differ from Git HEAD %s: %s' % (revision, ', '.join(sorted(differ))) if differ else 'every member is committed unchanged at HEAD'
    need(packet['revision'] == derived, 'packet revision %s does not match the Git-derived revision %s (%s)' % (packet['revision'], derived, why))
    return {'revision': derived, 'files': {f['path']: f['sha256'] for f in packet['files']}}


def transfer_check(s, recipient, purpose, delivered):
    entry = next((t for t in s['manifest'].get('transfers', []) if t['recipient'] == recipient and t['purpose'] == purpose), None)
    need(entry is not None, 'no approved transfer to %s for %s; ask for recipient, purpose and data together' % (recipient, purpose))
    uncovered = sorted({p for p in delivered if not any(p == a or p.startswith(a + '/') for a in entry['paths'])})
    need(not uncovered, 'transfer to %s for %s needs new approval for: %s' % (recipient, purpose, ', '.join(uncovered)))


def handoff_check(s, data):
    """Check the exact assignment the parent will deliver, the data it carries and a representative
    return before a launch is reserved. Delivery itself happens in the host and is not observed here."""
    m = s['manifest']
    root = Path(m['workspace'])
    h = data['handoff']
    fields(h, 'assignment', 'return_example recipient purpose packet')
    file_ref(root, h['assignment'], m['evidence_dir'])
    text = ' '.join(safe(root, h['assignment']['path'], True).read_text(encoding='utf-8', errors='replace').split())
    terms = {'run_id': m['run_id'], 'launch_id': data['launch_id'], 'contract_sha256': s['contract_sha256']}
    reads = {m['plan']['path']: m['plan']['sha256'], **{i['path']: i['sha256'] for i in m['inputs']}}
    packet = None
    if data['role'] == 'worker':
        need(h.get('packet') is None, 'a worker handoff takes no review packet', Invalid)
        task = task_map(s)[data['task_id']]
        for dep in task['depends_on']:
            reads.update({a['path']: a['sha256'] for a in latest(s, dep)['result']['artifacts']})
        reads = {p: reads[p] for p in task['reads']}
        terms['task_id'] = task['id']
        names, scope = task['criteria'], task['outputs']
        cycle = s['repair_cycles'][-1] if s['repair_cycles'] else None
        if cycle and task['id'] in cycle['affected_task_ids'] and cycle['request'].get('owner'):
            terms['designated repair owner'] = cycle['request']['owner']
        delivered = [h['assignment']['path']] + list(reads)
    else:
        # The review return feeds finalize, so its format is rehearsed before the critic is paid for.
        need(h.get('packet') is not None and h.get('return_example') is not None,
             'a critic handoff needs a frozen review packet and a representative return', Invalid)
        packet = packet_check(s, h['packet'])
        terms['subject_sha256'] = subject(s)
        if packet['revision']:
            terms['packet revision'] = packet['revision']
        reads[h['packet']['path']] = h['packet']['sha256']
        names, scope = m['integration_criteria'], []
        delivered = [h['assignment']['path'], h['packet']['path']] + list(packet['files'])
    terms.update({'criterion ' + n: n for n in names})
    terms.update({'output ' + p: p for p in scope})
    for path, value in reads.items():
        terms['read ' + path] = path
        terms['sha256 of ' + path] = value
    need(role_brief(data['role']) in text, 'assignment omits the %s role brief from references/roles.md' % data['role'])
    missing = sorted(label for label, value in terms.items() if ' '.join(value.split()) not in text)
    need(not missing, 'assignment omits required items: ' + '; '.join(missing))
    # A child on the parent's own host needs no transfer entry; another recipient needs an approved bundle.
    need(('recipient' in h) == ('purpose' in h), 'recipient and purpose are declared together', Invalid)
    if 'recipient' in h:
        transfer_check(s, string(h['recipient'], 'recipient'), string(h['purpose'], 'purpose'), delivered)
    if h.get('return_example') is not None:
        file_ref(root, h['return_example'], m['evidence_dir'])
        rehearsal = {'launch_id': data['launch_id'], 'role': data['role'], 'task_id': data['task_id'],
                     'read_only': data['read_only'], 'packet': packet}
        example = read_json(safe(root, h['return_example']['path'], True))
        (worker_return if data['role'] == 'worker' else review_return)(s, example, rehearsal, rehearsal=True)
    return packet


def worker_return(s, data, launch, rehearsal=False):
    """The complete receipt validator. A rehearsal runs it on a representative return before dispatch,
    when artifacts and evidence do not exist yet; it still enforces every field and binding."""
    fields(data, RETURN_FIELDS, 'descendant_launches')
    bound(s, data)
    need(launch['role'] == 'worker' and launch['task_id'] == data['task_id'] and launch['launch_id'] == data['launch_id'],
         'return task/launch mismatch')
    string(data['worker_id'], 'worker_id')
    descendants(data)
    if not rehearsal:
        need(launch['observation'] and launch['observation']['worker_id'] == data['worker_id'], 'return does not match observed child')
        need(launch['result'] is None, 'duplicate return refused')
    need(data['status'] in ('success', 'failed'), 'unknown return status', Invalid)
    task = task_map(s)[data['task_id']]
    strings(data['reported_writes'], 'reported_writes')
    paths = refs(Path(s['manifest']['workspace']), data['artifacts'], files=not rehearsal)
    need(set(data['reported_writes']) <= set(task['outputs']), 'reported writes outside task scope')
    need(set(paths) <= set(task['outputs']), 'artifact outside task scope')
    if data['status'] == 'success':
        need(set(paths) == set(task['outputs']), 'successful return must bind every task output')
        need(set(data['reported_writes']) == set(task['outputs']), 'successful return must report exact task writes')
    verify_result_files(s, data, files=not rehearsal)
    coverage(data, task['criteria'], task['checks'])


def review_return(s, data, launch, rehearsal=False):
    """The review receipt validator, also run on a representative return before a critic launch."""
    fields(data, REVIEW_FIELDS, 'citations descendant_launches')
    bound(s, data)
    need(launch['role'] == 'critic' and launch['read_only'] and launch['launch_id'] == data['launch_id'], 'review must use critic reservation')
    string(data['worker_id'], 'worker_id')
    descendants(data)
    if not rehearsal:
        need(launch['observation'] and launch['observation']['worker_id'] == data['worker_id'], 'review child mismatch')
        need(launch['result'] is None, 'duplicate review refused')
        need(data['subject_sha256'] == launch['subject_sha256'], 'stale review subject')
        packet_unchanged(s, launch)
    need(all_done(s), 'review cannot accept incomplete/failed work')
    need(data['subject_sha256'] == subject(s), 'stale review subject')
    need(data['read_only'] is True and data['reported_writes'] == [], 'critic must report read-only work')
    need(data['verdict'] in ('accepted', 'rejected'), 'unknown review verdict', Invalid)
    strings(data['findings'], 'findings')
    need(data['verdict'] != 'accepted' or data['findings'] == [], 'accepted review has unresolved findings')
    citations(s, data.get('citations', []), launch.get('packet'))
    verify_result_files(s, data, files=not rehearsal)
    if data['verdict'] == 'accepted':
        need(sorted(canonical(c['argv']) for c in data['commands']) == sorted(canonical(a) for a in s['manifest']['integration_checks']),
             'accepted review must exactly cover approved integration checks')


def citations(s, value, packet):
    """A test citation names the assertion in the frozen packet and what it shows. The CLI confirms the
    cited lines exist in the frozen bytes and contain the stated outcome. Whether the setup creates the
    conditions and the action exercises the claim stays the reviewer's judgement."""
    need(isinstance(value, list), 'citations must be an array', Invalid)
    root = Path(s['manifest']['workspace'])
    for cite in value:
        keys(cite, 'claim path lines setup action outcome')
        for field in ('claim', 'setup', 'action', 'outcome'):
            string(cite[field], 'citation ' + field)
        relative(cite['path'])
        lines = cite['lines']
        need(isinstance(lines, list) and len(lines) == 2 and all(type(n) is int for n in lines)
             and 1 <= lines[0] <= lines[1], 'citation lines must be [first, last]', Invalid)
        need(bool(packet) and cite['path'] in packet['files'], 'citation is not a frozen packet member: ' + cite['path'])
        target = safe(root, cite['path'], True)
        need(hash_file(target) == packet['files'][cite['path']], 'cited file changed since the packet froze: ' + cite['path'])
        text = target.read_text(encoding='utf-8', errors='replace').splitlines()
        where = '%s:%d-%d' % (cite['path'], lines[0], lines[1])
        need(lines[1] <= len(text), 'citation %s is past the end of the file' % where)
        need(cite['outcome'] in '\n'.join(text[lines[0] - 1:lines[1]]),
             'cited lines %s do not contain the stated outcome %r; cite the assertion that checks it' % (where, cite['outcome']))


def response(s):
    tasks = task_map(s)
    return {'run_id': s['manifest']['run_id'], 'contract_sha256': s['contract_sha256'],
            'active': s['activation'] is not None and s['terminal'] is None,
            'launches_used': launches_used(s), 'launch_balance': launch_balance(s),
            'repairs_used': repairs_used(s), 'repair_cycles': s['repair_cycles'],
            'ready_tasks': [t['id'] for t in tasks.values() if ready(s, t) and latest(s, t['id']) is None],
            'subject_sha256': subject(s), 'review_sha256': digest(current_reviews(s)[-1]) if current_reviews(s) else None,
            'terminal': s['terminal'], 'launches': s['launches']}


def outstanding(s):
    return [{'launch_id': l['launch_id'],
             'worker_id': l['observation']['worker_id'] if l['observation'] else None,
             'status': 'host_completion_unconfirmed'} for l in s['launches'] if l['result'] is None]


def release_if_closed(s, path):
    if s['terminal'] and not s['terminal'].get('outstanding'):
        owner = safe(Path(s['manifest']['workspace']), OWNER)
        if owner.exists() and read_json(owner) == owner_value(s, path):
            owner.unlink()


def terminate(s, path, status, reason):
    s['terminal'] = {'status': status, 'reason': reason, 'outstanding': outstanding(s)}
    save(path, s)
    release_if_closed(s, path)
    raise Refused(reason + '; terminal=' + status)


def mutate(command, path, data, contract_sha=None):
    # One workspace writer also serializes different state files competing for ownership.
    initial = load(path, check_drift=False)
    root = Path(initial['manifest']['workspace'])
    safe(root, GUARD)
    with locked(root / GUARD):
        closing_observation = command == 'observe' and initial['terminal'] is not None
        s = load(path, check_drift=command not in ('stop', 'revoke', 'settle') and not closing_observation)
        if command in ('stop', 'revoke'):
            keys(data, 'reason')
            string(data['reason'], 'reason')
            if s['terminal'] is None:
                s['terminal'] = {'status': 'revoked' if command == 'revoke' else 'stopped', 'reason': data['reason'], 'outstanding': outstanding(s)}
                save(path, s)
            sync_log(path, s)
            release_if_closed(s, path)
            return response(s)
        if command == 'settle':
            fields(data, 'contract_sha256 launch_id worker_id status evidence', 'descendant_launches')
            bound(s, data)
            descendants(data)
            need(s['terminal'] is not None and s['terminal']['status'] != 'complete', 'settle is only for stopped dispatch')
            launch = find_launch(s, data['launch_id'])
            file_ref(root, data['evidence'], s['manifest']['evidence_dir'])
            if launch['observation']:
                need(data['worker_id'] == launch['observation']['worker_id'], 'settlement child mismatch')
                need(data['status'] in ('cancelled', 'failed', 'completed'), 'invalid host terminal status', Invalid)
            else:
                need(data['worker_id'] is None and data['status'] == 'not_started', 'unobserved reservation needs not_started evidence')
            if launch['result'] is not None:
                need(launch['result'] == data, 'launch already has another terminal receipt')
                return response(s)
            launch['result'] = data
            launch['descendant_launches'] = descendants(data)
            s['terminal']['outstanding'] = outstanding(s)
            save(path, s)
            release_if_closed(s, path)
            return response(s)
        if command == 'approve':
            keys(data, 'contract_sha256 evidence')
            bound(s, data)
            need(contract_sha == s['contract_sha256'], 'approval digest does not match contract')
            need(s['terminal'] is None, 'terminal run cannot be activated')
            file_ref(root, data['evidence'], s['manifest']['evidence_dir'])
            owner = safe(root, OWNER)
            if owner.exists():
                need(read_json(owner) == owner_value(s, path), 'workspace already has another controller')
            else:
                atomic(owner, owner_value(s, path))
            if s['activation'] is None:
                s['activation'] = data
                save(path, s)
            else:
                need(s['activation'] == data, 'activation already recorded with different evidence')
            return response(s)
        recovering_observation = command == 'observe' and s['terminal'] is not None
        if recovering_observation:
            need(s['terminal']['status'] != 'complete' and bool(s['terminal'].get('outstanding')), 'closed run cannot receive a new observation')
            need(any(item['launch_id'] == data.get('launch_id') for item in s['terminal']['outstanding']), 'observation is not for an outstanding reservation')
        else:
            active(s)
        check_owner(s, path)
        if command == 'launch':
            fields(data, 'contract_sha256 launch_id role task_id read_only requested_identity runtime_available',
                   'handoff reserved_descendants')
            bound(s, data)
            reserve = descendants(data, 'reserved_descendants')
            identifier(data['launch_id'], 'launch_id')
            keys(data['requested_identity'], 'model reasoning_effort')
            for v in data['requested_identity'].values():
                need(v is None or isinstance(v, str) and bool(v.strip()), 'requested identity must be text or null', Invalid)
            need(type(data['runtime_available']) is bool, 'runtime_available must be boolean', Invalid)
            # Work the approved scope does not need is refused; it never ends the funded run.
            optional = optional_launch(s, data)
            if not data['runtime_available']:
                if optional:
                    raise Refused('requested runtime, model, effort, or role tool is unavailable for optional work. '
                                  'This launch was refused; the run stays open')
                terminate(s, path, 'blocked', 'requested runtime, model, effort, or role tool is unavailable')
            need(data['role'] in ('worker', 'critic'), 'unsupported launch role', Invalid)
            need(type(data['read_only']) is bool, 'read_only must be boolean', Invalid)
            existing = next((l for l in s['launches'] if l['launch_id'] == data['launch_id']), None)
            if existing:
                # A replay must repeat the recorded request exactly. A reservation recorded before
                # handoffs existed replays only the literal request that made it, without a handoff.
                asked = {k: v for k, v in data.items() if k != 'contract_sha256'}
                if 'handoff' in asked:
                    asked.setdefault('reserved_descendants', 0)
                recorded = {k: existing[k] for k in list(asked) + ['handoff', 'reserved_descendants'] if k in existing}
                need(asked == recorded, 'launch_id reused with different scope')
                return response(s)
            need('handoff' in data, 'a new launch needs a handoff', Invalid)
            if sum(l['result'] is None for l in s['launches']) >= s['manifest']['budget']['concurrency']:
                if optional:
                    raise Refused('concurrency budget is in use for optional work. This launch was refused; the run stays open')
                terminate(s, path, 'budget-exhausted', 'concurrency budget exhausted')
            repair = False
            if data['role'] == 'worker':
                need(data['task_id'] in task_map(s), 'unknown task_id', Invalid)
                need(data['read_only'] is False, 'worker launch must have its approved write scope')
                task = task_map(s)[data['task_id']]
                previous = latest(s, task['id'])
                need(previous is None or (previous['result'] and previous['result']['status'] == 'failed'), 'task already running or successful')
                need(ready(s, task), 'dependencies are not complete')
                repair = previous is not None
            else:
                need(data['task_id'] is None and data['read_only'] is True, 'critic must be read-only with null task_id')
                need(all_done(s) and s['integration'] is not None, 'critic requires successful returns and parent integration')
                need(all(l['result'] is not None for l in s['launches']), 'a launch is still outstanding')
                repair = bool(current_reviews(s))
            on_path = not optional
            # Spend only while the approved scope stays fundable; optional work may not eat the reserve.
            # Children this launch may start are reserved now, before dispatch.
            balance = launch_balance(s)
            remaining, needed = balance['remaining'], balance['needed']
            if not balance['deliverable']:
                terminate(s, path, 'budget-exhausted',
                          '%d launches remain but the approved scope still needs at least %d; '
                          'the original scope is not deliverable within this contract' % (remaining, needed))
            if repair and repairs_used(s) >= s['manifest']['budget']['repairs']:
                # Only a retry the approved scope needs makes exhausted repairs final.
                if on_path:
                    terminate(s, path, 'budget-exhausted', 'repair budget exhausted')
                raise Refused('repair budget exhausted for optional work. This launch was refused; the run stays open')
            cost = 1 + reserve
            protected = max(0, needed - int(on_path))
            need(cost + protected <= remaining,
                 'launch needs %d slots with %d reserved for other required work; %d remain. '
                 'This launch was refused; the run stays open' % (cost, protected, remaining))
            packet = handoff_check(s, data)
            s['launches'].append({k: data[k] for k in ('launch_id', 'role', 'task_id', 'read_only', 'requested_identity', 'runtime_available', 'handoff')} |
                                {'reserved_descendants': reserve, 'repair': repair,
                                 'subject_sha256': subject(s) if data['role'] == 'critic' else None,
                                 'packet': packet, 'observation': None, 'result': None})
        elif command == 'observe':
            # continuation_evidence is optional: present only when a failed child is continued under its own ID.
            keys({k: v for k, v in data.items() if k != 'continuation_evidence'}, 'contract_sha256 launch_id worker_id host observed_identity evidence')
            bound(s, data)
            launch = find_launch(s, data['launch_id'])
            string(data['worker_id'], 'worker_id')
            need(data['host'] == 'native', 'only native host observations are supported', Invalid)
            keys(data['observed_identity'], 'model reasoning_effort')
            for field in data['observed_identity'].values():
                need(field is None or isinstance(field, str) and bool(field.strip()), 'identity must be observed text or null', Invalid)
            file_ref(root, data['evidence'], s['manifest']['evidence_dir'])
            if launch['observation']:
                need(launch['observation'] == data, 'launch observation already fixed')
                return response(s)
            need(launch['result'] is None, 'returned launch cannot be rebound')
            need(data['worker_id'] != s['manifest']['parent_id'], 'parent cannot act as a worker or critic')
            prior = [l for l in s['launches'] if l is not launch and l['observation'] and l['observation']['worker_id'] == data['worker_id']]
            if prior:
                # Only a worker continuing the same current task after its own terminal failed return may keep its ID,
                # and only with inspected native continuation evidence. Critics and every other reuse need a fresh child.
                stale = invalidated(s)
                need('continuation_evidence' in data and launch['role'] == 'worker' and all(
                    l['role'] == 'worker' and l['task_id'] == launch['task_id'] and l['launch_id'] not in stale
                    and l['result'] and l['result']['status'] == 'failed' for l in prior),
                    'child identity reused; a fresh child is required')
                file_ref(root, data['continuation_evidence'], s['manifest']['evidence_dir'])
            else:
                need('continuation_evidence' not in data, 'continuation evidence requires a failed same-task child', Invalid)
            for field, requested in launch['requested_identity'].items():
                observed = data['observed_identity'][field]
                if requested is not None and observed is not None and requested != observed:
                    launch['observation'] = data
                    if recovering_observation:
                        s['terminal']['outstanding'] = outstanding(s)
                        s['terminal'].setdefault('recovery_errors', []).append('observed ' + field + ' contradicts explicit request')
                        save(path, s)
                        raise Refused('recovered ' + field + ' contradicts explicit request; dispatch remains stopped')
                    terminate(s, path, 'blocked', 'observed ' + field + ' contradicts explicit request')
            launch['observation'] = data
            if recovering_observation:
                s['terminal']['outstanding'] = outstanding(s)
        elif command == 'complete':
            fields(data, RETURN_FIELDS, 'descendant_launches')
            bound(s, data)
            launch = find_launch(s, data['launch_id'])
            worker_return(s, data, launch)
            launch['result'] = data
            launch['descendant_launches'] = descendants(data)
            within_cap(s, path)
        elif command == 'repair':
            fields(data, 'contract_sha256 repair_id review_sha256 task_ids reason evidence', 'owner')
            bound(s, data)
            identifier(data['repair_id'], 'repair_id')
            strings(data['task_ids'], 'task_ids')
            string(data['reason'], 'reason')
            file_ref(root, data['evidence'], s['manifest']['evidence_dir'])
            existing = next((c for c in s['repair_cycles'] if c['request']['repair_id'] == data['repair_id']), None)
            if existing:
                need(existing['request'] == data, 'repair_id reused with different scope')
                return response(s)
            # Task output repairs go to the designated writer; an integration-only repair is parent work.
            if data['task_ids']:
                need(data.get('owner') not in (None, s['manifest']['parent_id']) and bool(string(data['owner'], 'owner')),
                     'a task repair names its designated writer as owner, not the parent')
            else:
                need(data.get('owner', s['manifest']['parent_id']) == s['manifest']['parent_id'], 'an integration-only repair is owned by the parent')
            need(all(l['result'] is not None for l in s['launches']), 'repair cannot start with outstanding children')
            reviews = current_reviews(s)
            need(bool(reviews) and reviews[-1]['verdict'] == 'rejected', 'repair requires the current fresh critic rejection')
            need(data['review_sha256'] == digest(reviews[-1]), 'repair references another review')
            need(s['integration'] is not None, 'repair requires the reviewed parent integration')
            affected = set(data['task_ids'])
            need(affected <= set(task_map(s)), 'repair names an unapproved task')
            need(all(successful(latest(s, task_id)) for task_id in affected), 'repair task has no accepted current result')
            if repairs_used(s) >= s['manifest']['budget']['repairs']:
                terminate(s, path, 'budget-exhausted', 'repair budget exhausted')
            # A changed dependency makes every descendant's prior acceptance stale.
            while True:
                expanded = affected | {t['id'] for t in s['manifest']['tasks'] if affected.intersection(t['depends_on'])}
                if expanded == affected:
                    break
                affected = expanded
            stale = [l['launch_id'] for l in s['launches'] if l['task_id'] in affected and l['launch_id'] not in invalidated(s)]
            # Unaffected accepted results carry forward; only changed cases are relaunched.
            carried = [l['launch_id'] for l in s['launches'] if l['role'] == 'worker' and successful(l)
                       and l['launch_id'] not in invalidated(s) and l['launch_id'] not in stale]
            cycle = {'request': data, 'affected_task_ids': sorted(affected), 'invalidated_launch_ids': stale,
                     'carried_launch_ids': carried, 'archived_integration': s['integration'], 'reviews_before': len(s['reviews'])}
            trial = copy.deepcopy(s)
            trial['repair_cycles'].append(cycle)
            trial['integration'] = None
            balance = launch_balance(trial)
            if not balance['deliverable']:
                terminate(s, path, 'budget-exhausted', '%d launches remain but this repair still needs at least %d; '
                          'the original scope is not deliverable within this contract' % (balance['remaining'], balance['needed']))
            s['repair_cycles'].append(cycle)
            s['integration'] = None
        elif command == 'integrate':
            keys(data, 'contract_sha256 parent_id integrated_artifacts reported_writes criteria commands evidence')
            bound(s, data)
            need(data['parent_id'] == s['manifest']['parent_id'], 'integration is not attributed to parent')
            need(all_done(s) and all(l['result'] is not None for l in s['launches']), 'integration dependencies are unfinished')
            need(not current_reviews(s), 'reviewed integration cannot be replaced before an authorized repair transition')
            paths = refs(root, data['integrated_artifacts'])
            strings(data['reported_writes'], 'reported_writes')
            need(set(paths) == set(data['reported_writes']) == set(s['manifest']['integration_outputs']), 'integration must bind exact approved parent output scope')
            criteria(s, data['criteria'])
            verify_result_files(s, data)
            coverage(data, s['manifest']['integration_criteria'], s['manifest']['integration_checks'])
            if s['integration'] is not None:
                need(s['integration'] == data, 'integration already recorded with different evidence')
                return response(s)
            s['integration'] = data
        elif command == 'review':
            fields(data, REVIEW_FIELDS, 'citations descendant_launches')
            bound(s, data)
            launch = find_launch(s, data['launch_id'])
            review_return(s, data, launch)
            launch['result'] = {'status': 'success', 'verdict': data['verdict'], 'evidence': data['evidence'], 'commands': data['commands']}
            launch['descendant_launches'] = descendants(data)
            s['reviews'].append(data)
            within_cap(s, path)
        elif command == 'finalize':
            keys(data, 'contract_sha256 parent_id subject_sha256 review_sha256')
            bound(s, data)
            need(data['parent_id'] == s['manifest']['parent_id'], 'integration is not attributed to parent')
            need(all_done(s) and all(l['result'] is not None for l in s['launches']), 'unfinished launch or required work')
            reviews = current_reviews(s)
            need(bool(reviews) and reviews[-1]['verdict'] == 'accepted', 'fresh accepted review required')
            review = reviews[-1]
            need(data['subject_sha256'] == review['subject_sha256'] == subject(s), 'stale integration/review subject')
            need(data['review_sha256'] == digest(review), 'integration references another review')
            need(s['integration'] is not None, 'parent integration missing')
            verify_result_files(s, s['integration'])
            packet_unchanged(s, find_launch(s, review['launch_id']))
            need(launches_used(s) <= s['manifest']['budget']['launches'], 'launch usage %d exceeds the cap %d; the run cannot finalize' % (
                launches_used(s), s['manifest']['budget']['launches']))
            s['terminal'] = {'status': 'complete', 'integration': s['integration']}
        else:
            raise Invalid('unknown command')
        save(path, s)
        release_if_closed(s, path)
        return response(s)


def check_audit(data, root):
    # The ten controls are the default. A declared scope narrows the audit to the requested controls, and the
    # result names every control left unchecked, so a scoped audit is never reported as all passing.
    fields(data, 'controls', 'scope')
    scope = data.get('scope', list(CONTROLS))
    need(isinstance(scope, list) and scope and len(set(scope)) == len(scope) and set(scope) <= set(CONTROLS),
         'scope must be a nonempty list of distinct audit control ids', Invalid)
    need(isinstance(data['controls'], list) and len(data['controls']) == len(scope),
         'audit must cover all ten controls' if 'scope' not in data else 'audit must cover every scoped control', Invalid)
    ids, findings = [], []
    for control in data['controls']:
        keys(control, 'id status evidence findings')
        need(control['id'] in CONTROLS, 'unknown audit control', Invalid)
        ids.append(control['id'])
        need(control['status'] in ('pass', 'fail', 'unknown'), 'invalid control status', Invalid)
        need(isinstance(control['evidence'], list) and bool(control['evidence']), 'each control needs inspectable evidence', Invalid)
        refs(root, control['evidence'])
        need(isinstance(control['findings'], list), 'findings must be an array', Invalid)
        need(control['status'] != 'fail' or bool(control['findings']), 'failed control needs a finding', Invalid)
        need(control['status'] != 'pass' or control['findings'] == [], 'passing control has findings', Invalid)
        for finding in control['findings']:
            keys(finding, 'severity detail')
            need(finding['severity'] in ('blocker', 'high', 'medium', 'low'), 'invalid severity', Invalid)
            string(finding['detail'], 'finding detail')
            findings.append({'control': control['id'], **finding})
    need(set(ids) == set(scope) and len(set(ids)) == len(ids), 'missing or duplicate control', Invalid)
    order = {'blocker': 0, 'high': 1, 'medium': 2, 'low': 3}
    unchecked = [c for c in CONTROLS if c not in ids]
    return {'controls_checked': len(ids), 'unchecked': unchecked,
            'findings': sorted(findings, key=lambda f: order[f['severity']]),
            'all_pass': not unchecked and all(c['status'] == 'pass' for c in data['controls'])}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    for name in ('init', 'approve', 'launch', 'observe', 'complete', 'repair', 'integrate', 'review', 'finalize', 'stop', 'revoke', 'settle', 'status', 'resume', 'validate'):
        p = subs.add_parser(name)
        p.add_argument('--state', required=True)
        if name == 'init':
            p.add_argument('--manifest', required=True)
        elif name not in ('status', 'resume', 'validate'):
            p.add_argument('--input', required=True)
        if name == 'approve':
            p.add_argument('--contract-sha', required=True)
    audit_parser = subs.add_parser('check-audit')
    audit_parser.add_argument('--input', required=True)
    audit_parser.add_argument('--workspace', required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'check-audit':
            result = check_audit(read_json(args.input), workspace(args.workspace))
            print(json.dumps({'ok': True, **result}, sort_keys=True))
            return 0
        path = Path(args.state).absolute()
        need(path == path.resolve(), 'state path must not contain symlinks or traversal', Invalid)
        if args.command == 'init':
            manifest_path = Path(args.manifest).absolute()
            need(manifest_path == manifest_path.resolve() and manifest_path.is_file(), 'manifest must be a real file', Invalid)
            m = read_json(manifest_path)
            root = validate_manifest(m, path, manifest_path)
            need(manifest_path != path, 'state cannot overwrite manifest', Invalid)
            path.parent.mkdir(parents=True, exist_ok=True)
            with locked(root / GUARD):
                need(not path.exists(), 'state already exists; use status/resume')
                s = {'version': VERSION, 'manifest': m, 'manifest_path': str(manifest_path),
                     'manifest_sha256': hash_file(manifest_path), 'contract_sha256': digest(m),
                     'activation': None, 'launches': [], 'reviews': [], 'integration': None, 'repair_cycles': [], 'terminal': None}
                save(path, s)
                result = response(s)
        elif args.command in ('status', 'resume', 'validate'):
            s = load(path)
            if s['activation'] and not s['terminal']:
                check_owner(s, path)
            result = response(s)
        else:
            result = mutate(args.command, path, read_json(args.input), getattr(args, 'contract_sha', None))
        print(json.dumps({'ok': True, **result}, sort_keys=True))
        return 0
    except Invalid as exc:
        print(json.dumps({'ok': False, 'error': str(exc), 'kind': 'invalid_input'}))
        return 2
    except (TypeError, KeyError, AttributeError) as exc:
        print(json.dumps({'ok': False, 'error': str(exc), 'kind': 'invalid_input'}))
        return 2
    except (Refused, OSError, ValueError) as exc:
        print(json.dumps({'ok': False, 'error': str(exc), 'kind': 'refused'}))
        return 1


if __name__ == '__main__':
    sys.exit(main())
