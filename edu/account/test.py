"""Tests app.php on this computer with an empty register and no real mail:  python -X utf8 edu/account/test.py  (needs php)"""
import http.client, json, os, pathlib, re, shutil, sqlite3, subprocess, sys, tempfile, time, concurrent.futures
HERE = pathlib.Path(__file__).parent; D = pathlib.Path(tempfile.mkdtemp(prefix='edu-test-')); PORT = 4192; H = 'edu.localhost:%d' % PORT
srv = subprocess.Popen(['php', '-S', f'127.0.0.1:{PORT}', str(HERE / 'app.php')], env={**os.environ, 'EDU_DATA': str(D), 'PHP_CLI_SERVER_WORKERS': '1'}, stdout=subprocess.DEVNULL, stderr=open(D / 'log', 'w')); n = bad = 0
def ok(what, x):
    global n, bad; n += 1
    if not x: bad += 1; print('WRONG:', what)
class Who:
    def __init__(s, host=H): s.c = {}; s.h = host
    def __call__(s, do=None, method='POST', path='/api.php', head=None, raw=None, **a):
        c = http.client.HTTPConnection('127.0.0.1', PORT, timeout=20); b = raw if raw is not None else json.dumps({'do': do, **a})
        c.request(method, path, b if method == 'POST' else None, {'Host': s.h, 'Origin': 'http://' + s.h, 'Content-Type': 'application/json', 'Cookie': '; '.join(f'{k}={v}' for k, v in s.c.items()), **(head or {})}); r = c.getresponse(); t = r.read()
        s.set = [v for k, v in r.getheaders() if k.lower() == 'set-cookie']
        for v in s.set:
            k, x = v.split(';')[0].split('=', 1); s.c.pop(k, None)
            if x and x != 'deleted': s.c[k] = x
        return r.status, json.loads(t)
def mail(): return json.loads((D / 'dev-mail.json').read_text())
def enter(w, e, **a): t = w('ask', email=e, human='dev')[1]['token']; return w('login', token=t, code=mail()[1], **a)
def sql(q, *a): d = sqlite3.connect(D / 'data.db', timeout=9); r = d.execute(q, a).fetchall(); d.commit(); d.close(); return r
def free(): sql('DELETE FROM hits')
try:
    time.sleep(1); R = json.loads((HERE / 'rules.json').read_text(encoding='utf-8')); A = Who(); NEED = R['courses']['python']['need']
    ok('not logged in', A('me') == (401, {'error': 'login'}))
    for e in ('', 'x', 'a@b', 'a b@c.se', 'a@b.se\r\nBcc: x@y.se', ['a@b.se'], 'a' * 250 + '@b.se'): ok(f'bad address {str(e)[:20]}', A('ask', email=e, human='dev')[0] == 400)
    ok('robot', A('ask', email='anna@example.com', human='no') == (403, {'error': 'human'}))
    s, d = A('ask', email=' Anna@Example.com ', human='dev', lang='sv'); t = d['token']; to, code, lang = mail(); ok('code sent', s == 200 and to == 'anna@example.com' and re.fullmatch(r'\d{6}', code) and lang == 'sv')
    ok('answer does not hold the code', code not in json.dumps(d)); wrong = f'{(int(code) + 1) % 1000000:06}'
    ok('wrong code', A('login', token=t, code=wrong) == (403, {'error': 'code'})); ok('other browser', Who()('login', token='0' * 32, code=code) == (403, {'error': 'old'}))
    ok('new person is asked', A('login', token=t, code=code) == (200, {'new': True}) and 'edu_s' not in A.c and not sql('SELECT * FROM users'))
    s, d = A('login', token=t, code=code[:3] + ' ' + code[3:], agree=True, lang='sv'); ok('account made', s == 200 and d['email'] == 'anna@example.com' and d['certs'] == [] and d['progress'] == {})
    ok('cookie is protected', any(x.startswith('edu_s=') and 'HttpOnly' in x and 'SameSite=Lax' in x and 'domain=edu.localhost' in x for x in A.set)); ok('code works once', Who()('login', token=t, code=code)[0] == 403)
    B = Who(); t = B('ask', email='anna@example.com', human='dev')[1]['token']; code = mail()[1]; w = f'{(int(code) + 1) % 1000000:06}'; r = [B('login', token=t, code=w)[1]['error'] for i in range(5)]; ok('five tries', r == ['code'] * 4 + ['old'] and B('login', token=t, code=code)[0] == 403)
    t = B('ask', email='anna@example.com', human='dev')[1]['token']; sql('UPDATE codes SET expires = ?', int(time.time()) - 1); ok('too late', B('login', token=t, code=mail()[1]) == (403, {'error': 'old'}))
    # progress
    ok('saved', A('sync', progress={'python': '5'}) == (200, {'progress': {'python': '5'}}) and 'edu_in' in A.c); ok('added', A('sync', progress={'python': 'a2', 'it': '01'})[1]['progress'] == {'python': 'f2', 'it': '01'}); ok('never taken away', A('sync', progress={})[1]['progress'] == {'python': 'f2', 'it': '01'})
    ok('nonsense is ignored', A('sync', progress={'python': 'XYZ', 'evil': '1', 'it': ['1'], 'ship': 'v' * 500, "x' OR 1=1": '1', 'cloud': '1\n'})[1]['progress'] == {'python': 'f2', 'it': '01'}); ok('wrong kind', A('sync', progress='x')[0] == 400)
    ok('second device', enter(B, 'ANNA@example.com')[1]['progress'] == {'python': 'f2', 'it': '01'}); free()
    # certificates
    ok('unfinished', A('cert', course='python', name='Anna Öberg') == (403, {'error': 'unfinished'})); last = NEED[:-1] + ('0' if NEED[-1] in '1248g' else format(int(NEED[-1], 32) & (int(NEED[-1], 32) - 1), 'x'))
    A('sync', progress={'python': last}); ok('one lesson missing', A('cert', course='python', name='Anna Öberg')[0] == 403); A('sync', progress={'python': NEED})
    for x in ('', 'A', '<b>Anna</b>', 'http://x.se', '123', 'A' * 90, None, 'Anna\u202egnp'): ok(f'name {x!r}', A('cert', course='python', name=x) == (400, {'error': 'name'}))
    ok('no such course', A('cert', course='ship', name='Anna')[0] == 400); s, d = A('cert', course='python', name="  Anna-Lisa   O’Brien Öberg "); no = d.get('no', ''); ok('certificate', s == 200 and re.fullmatch(r'EDU-[2-9A-Z]{5}-[2-9A-Z]{5}', no))
    s, c = Who()(method='GET', path='/api.php?cert=' + no); ok('anybody can check', s == 200 and c['name'] == 'Anna-Lisa O’Brien Öberg' and c['facts']['title']['sv'] == 'Python' and 'need' not in c['facts'] and 'example.com' not in json.dumps(c) and 'user' not in c)
    ok('same number again', A('cert', course='python', name='Anna Öberg')[1] == {'no': no} and Who()(method='GET', path='/api.php?cert=' + no)[1]['name'] == 'Anna Öberg'); sql('UPDATE certs SET issued = issued - 8 * 86400'); ok('name is fixed after a week', A('cert', course='python', name='Eva Ek') == (409, {'error': 'late'}))
    for x in ('EDU-AAAAA-AAAAA', "'%20OR%201=1--", '', '../key'): ok('unknown ' + x, Who()(method='GET', path='/api.php?cert=' + x) == (404, {'error': 'unknown'}))
    r = [Who()(method='GET', path='/api.php?cert=EDU-AAAAA-AAAAA')[0] for i in range(60)]; ok('guessing numbers stops', r[-1] == 429 and Who()(method='GET', path='/api.php?cert=' + no)[0] == 429); free()
    # other people and other websites
    E = Who(); ok('second person', enter(E, 'eva@example.com', agree=True)[1]['progress'] == {}); ok('sees nothing of the first', E('data')[1]['certificates'] == [] and 'anna' not in json.dumps(E('data')[1]))
    ok('other website', A('delete', sure=True, head={'Origin': 'https://evil.example'}) == (403, {'error': 'origin'})); ok('no origin', A('me', head={'Origin': ''})[0] == 403); ok('form post', A('logout', head={'Content-Type': 'text/plain'})[0] == 403); ok('GET changes nothing', A(method='GET', path='/api.php?do=delete')[0] == 405)
    ok('other host', Who('edu.localhost.evil.example')('me')[0] == 400 and Who('evil.localhost')('me')[0] == 400); ok('stolen half cookie', (lambda w: (w.c.update(edu_s='x'), w('me'))[1])(Who())[0] == 401); ok('broken data', A(raw='{')[0] == 400 and A(raw='[]')[0] == 400 and A(raw='{"do":"x"}')[0] == 400)
    ok('course address', (lambda w: (w.c.update(A.c), w('sync', progress={}))[1])(Who('python.' + H))[0] == 200)
    free(); r = [Who()('ask', email='kim@example.com', human='dev')[0] for i in range(6)]; ok('five mails an hour', r == [200] * 5 + [429]); free()
    with concurrent.futures.ThreadPoolExecutor(8) as p: r = list(p.map(lambda i: (lambda w: (w.c.update(E.c), w('sync', progress={'linux': '0' * i + '1'}))[1])(Who())[0], range(16)))
    ok('many at once', r == [200] * 16 and E('me')[1]['progress']['linux'] == '1' * 16)
    # what is on the disk
    raw = b''.join(f.read_bytes() for f in D.glob('data.db*')); ok('no login in the file', A.c['edu_s'].encode() not in raw and b'127.0.0.1' not in raw); ok('copy is made', len(list(D.glob('copy-*.db'))) == 1)
    d = A('data')[1]; ok('own data', d['email'] == 'anna@example.com' and d['certificates'][0]['no'] == no and set(d) == {'email', 'language', 'created', 'last_seen', 'logins', 'progress', 'certificates'})
    old = dict(A.c); A('logout'); ok('logged out', 'edu_s' not in A.c and 'edu_in' not in A.c); A.c.update(old); ok('old cookie is dead', A('me')[0] == 401)
    os.utime(D / 'daily', (1, 1)); E('me'); ok('copy holds both', len(sqlite3.connect(next(D.glob('copy-*.db'))).execute('SELECT * FROM users').fetchall()) == 2)
    ok('delete needs a yes', B('delete')[0] == 400); ok('deleted', B('delete', sure=True)[0] == 200 and B('me')[0] == 401); ok('certificate gone', Who()(method='GET', path='/api.php?cert=' + no)[0] == 404)
    ok('gone from every table', [x[0] for x in sql("SELECT email FROM users")] == ['eva@example.com'] and not sql('SELECT * FROM certs') and not sql("SELECT * FROM codes WHERE email LIKE 'anna%'")); k = sqlite3.connect(next(D.glob('copy-*.db'))); ok('gone from the copy', not k.execute("SELECT * FROM users WHERE email LIKE 'anna%'").fetchall() and not k.execute('SELECT * FROM certs').fetchall()); k.close()
    # three years later
    E('sync', progress={'python': NEED}); no = E('cert', course='python', name='Eva Ek')[1]['no']; sql('UPDATE users SET seen = 1'); sql('UPDATE sessions SET seen = 1'); os.utime(D / 'daily', (1, 1)); Who()(method='GET', path='/api.php?cert=' + no); time.sleep(.3); ok('forgotten, certificate stays', not sql('SELECT * FROM users') and not sql('SELECT * FROM progress') and Who()(method='GET', path='/api.php?cert=' + no)[1].get('name') == 'Eva Ek')
finally:
    srv.terminate(); srv.wait(); log = (D / 'log').read_text(errors='replace'); print('\n'.join(l for l in log.split('\n') if re.search('edu-account|PHP (Warning|Fatal|Notice|Deprecated)', l))[:2000]); shutil.rmtree(D, ignore_errors=True)
print(n, 'checks,', bad, 'wrong'); sys.exit(bool(bad))
