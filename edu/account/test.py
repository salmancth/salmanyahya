"""Tests app.php on this computer with an empty register and no real mail:  python -X utf8 edu/account/test.py  (needs php)"""
import http.client, json, os, pathlib, re, shutil, sqlite3, subprocess, sys, tempfile, time, concurrent.futures
HERE = pathlib.Path(__file__).parent; D = pathlib.Path(tempfile.mkdtemp(prefix='edu-test-')); EXAM = {c: {f'{c}{l}{i}': {'l': l, 'u': f'lesson-{l}-{i}', 'q': [f'Q {l} {i}', f'F {l} {i}'], 'o': [f'right {l} {i}', ['a', 'b'], 'c', 'd']} for l in (1, 2, 3, 4) for i in range(10)} for c in ('python', 'automation')}; (D / 'exam.json').write_text(json.dumps(EXAM)); PORT = 4192; H = 'edu.localhost:%d' % PORT
srv = subprocess.Popen(['php', '-S', f'127.0.0.1:{PORT}', str(HERE / 'app.php')], env={**os.environ, 'EDU_DATA': str(D), 'EDU_EXAM': str(D / 'exam.json'), 'PHP_CLI_SERVER_WORKERS': '1'}, stdout=subprocess.DEVNULL, stderr=open(D / 'log', 'w')); n = bad = 0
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
        return r.status, json.loads(t) if r.getheader('Content-Type', '').startswith('application/json') else t
def mail(): return json.loads((D / 'dev-mail.json').read_text())
def enter(w, e, **a): t = w('ask', email=e, human='dev')[1]['token']; return w('login', token=t, code=mail()[1], **a)
def sql(q, *a): d = sqlite3.connect(D / 'data.db', timeout=9); r = d.execute(q, a).fetchall(); d.commit(); d.close(); return r
def answers(d, right=20): return [next(i for i, o in enumerate(q['o']) if o.startswith('right') == (n < right)) for n, q in enumerate(d['questions'])]
def free(): sql('DELETE FROM hits')
try:
    time.sleep(1); R = json.loads((HERE / 'rules.json').read_text(encoding='utf-8')); A = Who(); NEED = R['courses']['python']['need']; BIG = R['courses']['python']['cases'][1]
    ok('not logged in', A('me') == (401, {'error': 'login'}))
    for e in ('', 'x', 'a@b', 'a b@c.se', 'a@b.se\r\nBcc: x@y.se', ['a@b.se'], 'a' * 250 + '@b.se'): ok(f'bad address {str(e)[:20]}', A('ask', email=e, human='dev')[0] == 400)
    ok('robot', A('ask', email='anna@example.com', human='no') == (403, {'error': 'human'}))
    s, d = A('ask', email=' Anna@Example.com ', human='dev', lang='sv'); t = d['token']; to, code, lang = mail(); ok('code sent', s == 200 and to == 'anna@example.com' and re.fullmatch(r'\d{6}', code) and lang == 'sv')
    ok('answer does not hold the code', code not in json.dumps(d)); wrong = f'{(int(code) + 1) % 1000000:06}'
    ok('wrong code', A('login', token=t, code=wrong) == (403, {'error': 'code'})); ok('other browser', Who()('login', token='0' * 32, code=code) == (403, {'error': 'old'}))
    ok('new person is asked', A('login', token=t, code=code) == (200, {'new': True}) and 'edu_s' not in A.c and not sql('SELECT * FROM users'))
    s, d = A('login', token=t, code=code[:3] + ' ' + code[3:], agree=True, lang='sv'); ok('account made', s == 200 and d['email'] == 'anna@example.com' and d['certs'] == [] and d['progress'] == {} and d['profile'] == {} and d['photo'] == 0 and d['exams'] == {})
    ok('cookie is protected', any(x.startswith('edu_s=') and 'HttpOnly' in x and 'SameSite=Lax' in x and 'domain=edu.localhost' in x for x in A.set)); ok('code works once', Who()('login', token=t, code=code)[0] == 403)
    B = Who(); t = B('ask', email='anna@example.com', human='dev')[1]['token']; code = mail()[1]; w = f'{(int(code) + 1) % 1000000:06}'; r = [B('login', token=t, code=w)[1]['error'] for i in range(5)]; ok('five tries', r == ['code'] * 4 + ['old'] and B('login', token=t, code=code)[0] == 403)
    t = B('ask', email='anna@example.com', human='dev')[1]['token']; sql('UPDATE codes SET expires = ?', int(time.time()) - 1); ok('too late', B('login', token=t, code=mail()[1]) == (403, {'error': 'old'}))
    # progress
    ok('saved', A('sync', progress={'python': '5'}) == (200, {'progress': {'python': '5'}, 'days': []}) and 'edu_in' in A.c); ok('added', A('sync', progress={'python': 'a2', 'it': '01'})[1]['progress'] == {'python': 'f2', 'it': '01'}); ok('never taken away', A('sync', progress={})[1]['progress'] == {'python': 'f2', 'it': '01'})
    ok('nonsense is ignored', A('sync', progress={'python': 'XYZ', 'evil': '1', 'it': ['1'], 'ship': 'v' * 500, "x' OR 1=1": '1', 'cloud': '1\n'})[1]['progress'] == {'python': 'f2', 'it': '01'}); ok('wrong kind', A('sync', progress='x')[0] == 400)
    ok('second device', enter(B, 'ANNA@example.com')[1]['progress'] == {'python': 'f2', 'it': '01'}); free()
    # certificates
    ok('unfinished', A('cert', course='python', name='Anna Öberg') == (403, {'error': 'unfinished'})); last = NEED[:-1] + ('0' if NEED[-1] in '1248g' else format(int(NEED[-1], 32) & (int(NEED[-1], 32) - 1), 'x'))
    A('sync', progress={'python': last}); ok('one lesson missing', A('cert', course='python', name='Anna Öberg')[0] == 403); A('sync', progress={'python': NEED})
    # the big project and the final exam
    ok('project is missing', A('cert', course='python', name='Anna Öberg') == (403, {'error': 'project'}) and A('exam', course='python') == (403, {'error': 'project'})); A('sync', progress={BIG['key']: BIG['need']}); ok('exam is missing', A('cert', course='python', name='Anna Öberg') == (403, {'error': 'exam'}))
    ok('no such exam', A('exam', course='ship')[0] == 400 and A('exam', course=['python'])[0] == 400 and A('exam', course='automation') == (403, {'error': 'unfinished'}) and Who()('exam', course='python')[0] == 401)
    s, x = A('exam', course='python', lang='sv'); Q = [q['q'] for q in x['questions']]; ok('20 questions, five a level', s == 200 and len(set(Q)) == 20 and all(sum(q.startswith(f'F {l} ') for q in Q) == 5 for l in (1, 2, 3, 4)) and 2390 < x['left'] <= 2400 and all('b' in q['o'] for q in x['questions'])); ok('answers are not sent', set(x) == {'id', 'left', 'questions'} and all(set(q) == {'q', 'o'} for q in x['questions']))
    ok('same exam when the page is opened again', A('exam', course='python', lang='sv')[1]['questions'] == x['questions'] and [q['q'][1:] for q in A('exam', course='python')[1]['questions']] == [q[1:] for q in Q]); ok('right answer moves', len({next(i for i, o in enumerate(q['o']) if o.startswith('right')) for q in x['questions']}) > 1)
    X = Who(); enter(X, 'xerxes@example.com', agree=True); ok("nobody else's exam", X('answers', id=x['id'], answers=answers(x)) == (404, {'error': 'data'})); X('delete', sure=True)
    s, r = A('answers', id=x['id'], answers=answers(x, 15)); ok('15 is not enough', s == 200 and not r['passed'] and r['score'] == 15 and r['levels'] == [5, 5, 5, 0] and len(r['read']) == 5 and r['next'] > time.time() + 86000); ok('not marked twice', A('answers', id=x['id'], answers=answers(x))[0] == 404)
    s, r = A('exam', course='python'); ok('a day between', s == 409 and r['error'] == 'rest' and r['next'] > time.time()); ok('still no certificate', A('cert', course='python', name='Anna Öberg')[0] == 403)
    sql('UPDATE exams SET started = started - 90000'); s, y = A('exam', course='python', lang='sv'); ok('new questions the second time', not set(Q) & {q['q'] for q in y['questions']}); sql('UPDATE exams SET started = started - 2500 WHERE done IS NULL'); ok('too late', A('answers', id=y['id'], answers=answers(y)) == (409, {'error': 'time'}) and A('exam', course='python')[1]['error'] == 'rest')
    sql('UPDATE exams SET started = started - 90000'); s, z = A('exam', course='python'); ok('nonsense answers give nothing', A('answers', id=z['id'], answers={'0': 'x', 'a': [1], '1': 99, '2': -1, '3': True})[1]['score'] == 0); sql('UPDATE exams SET started = started - 90000'); s, z = A('exam', course='python'); s, r = A('answers', id=z['id'], answers=answers(z, 16)); ok('16 is enough', r['passed'] and r['score'] == 16 and r['next'] == 0); ok('passed once is passed', A('exam', course='python') == (409, {'error': 'passed'}) and A('me')[1]['exams']['python']['passed'])
    for x in ('', 'A', '<b>Anna</b>', 'http://x.se', '123', 'A' * 90, None, 'Anna\u202egnp'): ok(f'name {x!r}', A('cert', course='python', name=x) == (400, {'error': 'name'}))
    ok('no such course', A('cert', course='ship', name='Anna')[0] == 400); s, d = A('cert', course='python', name="  Anna-Lisa   O’Brien Öberg "); no = d.get('no', ''); ok('certificate', s == 200 and re.fullmatch(r'EDU-[2-9A-Z]{5}-[2-9A-Z]{5}', no))
    s, c = Who()(method='GET', path='/api.php?cert=' + no); ok('anybody can check', s == 200 and c['name'] == 'Anna-Lisa O’Brien Öberg' and c['facts']['title']['sv'] == 'Python' and 'need' not in c['facts'] and 'cases' not in c['facts'] and c['facts']['exam']['score'] == 16 and c['facts']['project'] == BIG['title'] and 'example.com' not in json.dumps(c) and 'user' not in c)
    ok('same number again', A('cert', course='python', name='Anna Öberg')[1] == {'no': no} and Who()(method='GET', path='/api.php?cert=' + no)[1]['name'] == 'Anna Öberg'); sql('UPDATE certs SET issued = issued - 8 * 86400'); ok('name is fixed after a week', A('cert', course='python', name='Eva Ek') == (409, {'error': 'late'}))
    for x in ('EDU-AAAAA-AAAAA', "'%20OR%201=1--", '', '../key'): ok('unknown ' + x, Who()(method='GET', path='/api.php?cert=' + x) == (404, {'error': 'unknown'}))
    r = [Who()(method='GET', path='/api.php?cert=EDU-AAAAA-AAAAA')[0] for i in range(60)]; ok('guessing numbers stops', r[-1] == 429 and Who()(method='GET', path='/api.php?cert=' + no)[0] == 429); free()
    # profile, picture, days and new address
    good = dict(name=' Anna  Öberg ', phone='+46 (0)70-123 45 67', city='Göteborg', country='SE', born='1990-02-28', work='job', place='Kök & Bad AB', aim='Lära mig mer', goal=4); s, p = A('profile', profile=good); ok('profile', s == 200 and p['profile']['name'] == 'Anna Öberg' and A('me')[1]['profile'] == p['profile'] and p['profile']['goal'] == 4)
    for f, v in dict(name='<b>x</b>', phone='ring mig', city='<script>', country='Sverige', born='1990-02-30', work='boss', place='<x>', aim='a' * 201, goal=9).items(): ok('bad ' + f, A('profile', profile={**good, f: v}) == (400, {'error': 'field', 'field': f}))
    ok('more nonsense', A('profile', profile='x')[0] == 400 and A('profile', profile={'name': ['x']})[0] == 400 and A('profile', profile={'born': '2999-01-01'})[0] == 400); ok('too young', A('profile', profile={'born': time.strftime('%Y') + '-01-01'}) == (400, {'error': 'young', 'field': 'born'}) or time.strftime('%m-%d') == '01-01'); ok('nothing was changed', A('me')[1]['profile'] == p['profile']); ok('can be emptied', A('profile', profile={}) == (200, {'profile': {'goal': 3}})); A('profile', profile=good)
    png = subprocess.run(['php', '-r', "$i=imagecreatetruecolor(600,400);imagefill($i,0,0,0xff5b14);imagepng($i);"], capture_output=True).stdout; import base64; b64 = lambda x: base64.b64encode(x).decode(); s, d = A('photo', photo=b64(png + b'SECRET-PLACE')); ok('picture', s == 200 and d['photo'] > 0)
    s, j = A(method='GET', path='/api.php?photo=1'); ok('picture is made again', s == 200 and j[:3] == b'\xff\xd8\xff' and b'SECRET' not in j); ok('picture is private', Who()(method='GET', path='/api.php?photo=1')[0] == 401)
    for what, x in (('text', b64(b'<?php echo 1;')), ('svg', b64(b'<svg xmlns="http://www.w3.org/2000/svg"/>')), ('broken', b64(png[:60])), ('not base64', '%%%'), ('number', 5), ('empty', '')): ok('picture: ' + what, A('photo', photo=x) == (400, {'error': 'photo'}))
    ok('too much data', A('profile', profile={'aim': 'x' * 30000})[0] == 413 and A('photo', photo='A' * 900000)[0] == 400); ok('picture is still there', A('me')[1]['photo'] > 0)
    day = int(time.time() // 86400); ok('days', A('sync', progress={}, days=[day, day - 1, day - 1, day - 99, day + 50, 'x', None])[1]['days'] == [day - 1, day]); ok('days nonsense', A('sync', progress={}, days='x')[1]['days'] == [day - 1, day])
    free(); t = A('ask', email='anna.ny@example.com', human='dev')[1]['token']; code = mail()[1]; ok('new address needs the code', A('move', token=t, code=f'{(int(code) + 1) % 1000000:06}') == (403, {'error': 'code'}) and Who()('move', token=t, code=code)[0] == 401); s, d = A('move', token=t, code=code); ok('new address', s == 200 and d['email'] == 'anna.ny@example.com' and d['certs'][0]['no'] == no and A('me')[1]['email'] == 'anna.ny@example.com' and B('me')[0] == 401)
    X = Who(); enter(X, 'xerxes@example.com', agree=True); t = A('ask', email='xerxes@example.com', human='dev')[1]['token']; ok('address of another account', A('move', token=t, code=mail()[1]) == (409, {'error': 'taken'}) and A('me')[1]['email'] == 'anna.ny@example.com'); X('delete', sure=True); t = A('ask', email='anna@example.com', human='dev')[1]['token']; A('move', token=t, code=mail()[1]); enter(B, 'anna@example.com'); free()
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
    d = A('data')[1]; ok('own data', d['email'] == 'anna@example.com' and d['certificates'][0]['no'] == no and set(d) == {'email', 'language', 'created', 'last_seen', 'logins', 'progress', 'certificates', 'profile', 'picture_jpeg_base64', 'reminder_weekday', 'study_days', 'exams'} and len(d['picture_jpeg_base64']) > 500 and len(d['exams']) == 4)
    old = dict(A.c); A('logout'); ok('logged out', 'edu_s' not in A.c and 'edu_in' not in A.c); A.c.update(old); ok('old cookie is dead', A('me')[0] == 401)
    os.utime(D / 'daily', (1, 1)); E('me'); ok('copy holds both', len(sqlite3.connect(next(D.glob('copy-*.db'))).execute('SELECT * FROM users').fetchall()) == 2)
    ok('delete needs a yes', B('delete')[0] == 400); ok('deleted', B('delete', sure=True)[0] == 200 and B('me')[0] == 401); ok('certificate gone', Who()(method='GET', path='/api.php?cert=' + no)[0] == 404)
    ok('gone from every table', [x[0] for x in sql("SELECT email FROM users")] == ['eva@example.com'] and not any(sql(f'SELECT * FROM {x} WHERE user NOT IN (SELECT id FROM users)') for x in ('profiles', 'photos', 'days', 'exams', 'progress', 'sessions')) and not sql('SELECT * FROM profiles') and not sql('SELECT * FROM photos') and not sql('SELECT * FROM exams') and not sql('SELECT * FROM certs') and not sql("SELECT * FROM codes WHERE email LIKE 'anna%'")); k = sqlite3.connect(next(D.glob('copy-*.db'))); ok('gone from the copy', not k.execute("SELECT * FROM users WHERE email LIKE 'anna%'").fetchall() and not k.execute('SELECT * FROM certs').fetchall()); k.close()
    # the weekly reminder
    def go(): return json.loads(subprocess.run(['php', str(HERE / 'app.php'), 'remind'], env={**os.environ, 'EDU_DATA': str(D)}, capture_output=True, text=True).stdout)
    def got(i): f = D / f'remind-{i}.json'; x = json.loads(f.read_text(encoding='utf-8')) if f.exists() else None; f.unlink(missing_ok=True); return x
    def day(): return int(subprocess.run(['php', '-r', "echo (new DateTime('now', new DateTimeZone('Europe/Stockholm')))->format('N');"], capture_output=True, text=True).stdout)
    I = sql("SELECT id FROM users WHERE email='eva@example.com'")[0][0]; T = day(); ok('off from the start', E('me')[1]['remind'] == 0 and go()['sent'] == 0 and got(I) is None)
    ok('needs a login', Who()('remind', day=1)[0] == 401); ok('bad days', all(E('remind', day=d)[0] == 400 for d in (8, -1, '1', None, 1.5)))
    ok('turned on', E('remind', day=T)[1] == {'remind': T} and E('me')[1]['remind'] == T and E('data')[1]['reminder_weekday'] == T); sql('DELETE FROM days'); sql('DELETE FROM progress')
    E('remind', day=T % 7 + 1); ok('wrong day', go()['sent'] == 0); E('remind', day=T)
    (D / 'mail-fails').touch(); ok('a failed mail', go()['failed'] == 1 and sql('SELECT sent FROM reminders')[0][0] == 0); (D / 'mail-fails').unlink()
    ok('sent', go() == {'sent': 1, 'goal': 0, 'failed': 0}); m = got(I); ok('to the right one', m['to'] == 'eva@example.com' and 'Time for a lesson?' in m['html'] and 'Choose a course' in m['html'] and any(h.startswith('List-Unsubscribe: <https://edu.salmanyahya.com/api.php?stop=') for h in m['head']) and all('\n' not in h for h in m['head']))
    ok('only once', go()['sent'] == 0); E('remind', day=0); E('remind', day=T); ok('not again by off and on', go()['sent'] == 0)
    def again(): sql('UPDATE reminders SET sent = 1')
    PY = R['courses']['python']; E('sync', progress={'python': '1'}); again(); ok('second week', go()['sent'] == 1); h = got(I)['html']; ok('next lesson', PY['steps'][1][3] in __import__('html').unescape(h) and PY['steps'][1][1] in h and f'1 of {len(PY["steps"])} steps' in h)
    E('remind', day=T, lang='sv'); again(); go(); h = got(I)['html']; ok('Swedish', 'Dags för en lektion?' in h and PY['steps'][1][2] in h and 'https://edu.salmanyahya.com/sv/reminder#' in h)
    E('sync', progress={'python': NEED}); again(); go(); h = got(I)['html']; ok('only the project left', 'slutprovet är kvar' in h and '/sv/account' in h)
    t0 = int(time.time()) // 86400; E('sync', days=[t0, t0 - 1, t0 - 2]); again(); ok('goal reached, no mail', go() == {'sent': 0, 'goal': 1, 'failed': 0}); sql('DELETE FROM days WHERE day < ?', t0); again(); go(); ok('one of three', '1 av 3 dagar' in got(I)['html'])
    again(); s0 = sql('SELECT seen FROM users WHERE id = ?', I)[0][0]; sql('UPDATE users SET seen = ? WHERE id = ?', int(time.time()) - 61 * 86400, I); ok('rests after 60 days', go()['sent'] == 0); sql('UPDATE users SET seen = ? WHERE id = ?', s0, I)
    S = m['stop']; W = Who(); r = W(method='GET', path='/api.php?stop=' + S); ok('opening the link changes nothing', r[0] == 303 and E('me')[1]['remind'] == T); ok('another mark', W(path='/api.php?stop=' + S[:-1] + ('0' if S[-1] != '0' else '1'))[0] == 404 and W(path='/api.php?stop=99-' + S.split('-')[1])[0] == 404 and W(path='/api.php?stop[]=1')[0] == 404)
    ok('one click from the mail program', W(path='/api.php?stop=' + S, raw='List-Unsubscribe=One-Click', head={'Origin': 'https://mail.example', 'Content-Type': 'application/x-www-form-urlencoded'}) == (200, {'ok': True}) and E('me')[1]['remind'] == 0); again(); ok('no more', go()['sent'] == 0)
    # three years later
    E('sync', progress={'python': NEED, BIG['key']: BIG['need']}); x = E('exam', course='python')[1]; E('answers', id=x['id'], answers=answers(x)); no = E('cert', course='python', name='Eva Ek')[1]['no']; sql('UPDATE users SET seen = 1'); sql('UPDATE sessions SET seen = 1'); os.utime(D / 'daily', (1, 1)); Who()(method='GET', path='/api.php?cert=' + no); time.sleep(.3); ok('forgotten, certificate stays', not sql('SELECT * FROM users') and not sql('SELECT * FROM reminders') and not sql('SELECT * FROM progress') and Who()(method='GET', path='/api.php?cert=' + no)[1].get('name') == 'Eva Ek')
finally:
    srv.terminate(); srv.wait(); log = (D / 'log').read_text(errors='replace'); print('\n'.join(l for l in log.split('\n') if re.search('edu-account|PHP (Warning|Fatal|Notice|Deprecated)', l))[:2000]); shutil.rmtree(D, ignore_errors=True)
print(n, 'checks,', bad, 'wrong'); sys.exit(bool(bad))
