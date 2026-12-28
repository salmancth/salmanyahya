"""Builds the education portal: python edu/build.py writes one folder per address to edu/dist/.
Course texts are in content/*.md. The format is described in README.md."""
import hashlib, html, json, pathlib, re, shutil, sys
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent; DIST = HERE / 'dist'; sys.path.insert(0, str(ROOT))
OLD = {'__file__': str(ROOT / 'build.py'), '__name__': 'old'}
exec(compile((ROOT / 'build.py').read_text(encoding='utf-8').split('\nPAGES = [')[0], 'build.py', 'exec'), OLD); OLD['L'] = 1   # the existing courses, in English
MARK, MAIN, HUB = OLD['MARK'], 'https://salmanyahya.com', 'https://edu.salmanyahya.com'
ORDER = ['it', 'python', 'linux', 'automation', 'robotics', 'cloud', 'cybersecurity']
LEVELS = ['Start', 'Foundation', 'Professional', 'Advanced']
WHO = ['New to the subject, any age', 'You know the first steps', 'You want to do this at work', 'You want to lead the work']
E = lambda s: html.escape(str(s), quote=False); A = lambda s: html.escape(str(s), quote=True)
host = lambda k: f'https://{k}.edu.salmanyahya.com'
def ident(slug): return ''.join('0123456789abcdefghijklmnopqrstuvwxyz'[int(hashlib.sha1(slug.encode()).hexdigest()[i:i + 4], 16) % 36] for i in (0, 4, 8))
VER = hashlib.sha1(b''.join(p.read_bytes() for p in sorted((HERE / 'static').iterdir()) if p.is_file()) + (HERE / 'harness.py').read_bytes() + (ROOT / 'site/css/site.css').read_bytes() + (ROOT / 'site/js/learn.js').read_bytes()).hexdigest()[:8]

ICON = {  # one simple drawing per subject, 64 x 64
 'it': '<path d="M8 12h48v32H8zM24 54h16M32 44v10"/><path class="o" d="M18 34l8-10 8 6 12-10"/>',
 'python': '<path d="M22 18 8 32l14 14M42 18l14 14-14 14"/><path class="o" d="M36 12 28 52"/>',
 'linux': '<path d="M6 12h52v40H6z"/><path class="o" d="M16 24l9 8-9 8"/><path d="M32 41h14"/>',
 'automation': '<path d="M8 8v48M56 8v48M8 22h14M30 22h26M22 12v20M30 12v20M8 44h20M44 44h12"/><circle class="o" cx="36" cy="44" r="8"/>',
 'robotics': '<path d="M12 56h20M22 56V40l12-20 16 8"/><circle class="o" cx="22" cy="40" r="5"/><circle class="o" cx="34" cy="20" r="5"/><path d="M50 28v10M44 38h12"/>',
 'cloud': '<path d="M18 48a12 12 0 0 1 0-24 16 16 0 0 1 30-2 13 13 0 0 1-2 26z"/><path class="o" d="M32 56V34M25 41l7-7 7 7"/>',
 'cybersecurity': '<path d="M32 6l22 8v16c0 14-9 23-22 28C19 53 10 44 10 30V14z"/><path class="o" d="M22 31l7 8 13-15"/>'}
icon = lambda k: f'<svg class="ic" viewBox="0 0 64 64" aria-hidden="true">{ICON[k]}</svg>'

def inline(s):
    s = E(s); keep = []
    s = re.sub(r'`([^`]+)`', lambda m: keep.append(f'<code>{m[1]}</code>') or f'\0{len(keep) - 1}\0', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    return re.sub(r'\0(\d+)\0', lambda m: keep[int(m[1])], s)
tint = lambda c: OLD['tint'](c)
sol = lambda s: f'<details class="sol" hidden><summary>Show one way to solve it</summary><div class="snipw"><pre class="snip" tabindex="0">{tint(s)}</pre></div></details>' if s else ''

class Lab:   # exercises, kept so that test.py can run every one of them
    py, sh = [], []

def cut(body, *names):
    """Splits an exercise at lines like '--- check'."""
    parts = re.split(r'^--- (\w+)\n', body, flags=re.M); d = {'start': parts[0].strip('\n')}
    d.update({parts[i]: parts[i + 1].strip('\n') for i in range(1, len(parts), 2)}); assert set(d) <= {'start', *names}, (set(d), body[:80]); return d

def exercise(kind, arg, body, where, cid):
    if kind == 'py':
        d = cut(body, 'check', 'solution'); Lab.py.append((where, d))
        need = ' data-need' if d.get('check') else ''
        return f'<div class="prac py"{need} data-check="{A(d.get("check", ""))}"><h3>{"Practice: write Python" if need else "Try it: run and change"}</h3><p>{inline(arg)}</p><div class="src"><textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="Your Python code">{E(d["start"])}</textarea><pre class="outp" tabindex="0" aria-label="Output" hidden></pre></div><div class="acts"><button type="button" class="btn try">Run</button><button type="button" class="zero">Start over</button></div><p class="res" role="status"></p>{sol(d.get("solution"))}</div>'
    if kind == 'sh':
        d = {'files': [], 'cmds': [], 'goals': [], 'cwd': None}; ex = ''; cur = None; goals = []
        for ln in body.split('\n'):
            if ln.startswith('@'):
                w, _, r = ln[1:].partition(' '); cur = None
                if w in ('file', 'dir'):
                    p = r.split(); f = {'path': p[0]}; f.update({'dir': True} if w == 'dir' else {'text': ''})
                    for x in p[1:]: f.update({'mode': int(x, 8)} if x.isdigit() else {'owner': x})
                    d['files'].append(f); cur = f
                elif w in ('cmd', 'fail', 'rootcmd'):
                    m = re.match(r'(.*?)(?: \| after (.*))?$', r); rx = '^' + re.sub(r'\\?\s+', r'\\s+', m[1]) + '$'
                    c = {'rx': rx, 'out': '', 'name': m[1].split()[0].strip('(?:')}; c.update({'after': m[2]} if m[2] else {}); c.update({'fail': True} if w == 'fail' else {}); c.update({'root': True} if w == 'rootcmd' else {}); d['cmds'].append(c); cur = c
                elif w == 'goal': t, g = r.rsplit(' :: ', 1); goals.append(t); d['goals'].append(g)
                elif w == 'cwd': d['cwd'] = r
                elif w == 'solution': cur = 'S'
                else: raise ValueError(ln)
            elif cur == 'S': ex += ln + '\n'
            elif cur is not None: k = 'text' if 'path' in cur else 'out'; cur[k] = cur.get(k, '') + ln + '\n'
        for c in d['cmds']: c['out'] = c['out'].rstrip('\n') + ('\n' if c['out'].strip() else '')
        ex = ex.strip('\n'); Lab.sh.append((where, d, ex)); gs = ''.join(f'<li>{inline(g)}<span class="sr"></span></li>' for g in goals)
        return f'<div class="prac shl tty" data-need data-set="{A(json.dumps(d))}"><h3>Practice in the terminal</h3><p>{inline(arg)}</p><ul class="goals">{gs}</ul><div class="scr" role="log" tabindex="0" aria-label="Terminal output"></div><form><label for="{cid}" class="ps"></label><input id="{cid}" type="text" aria-label="Command" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send"><button type="submit">Run</button></form><button type="button" class="zero">Start over</button>{sol(ex)}</div>'
    if kind == 'drill': return drill(arg)
    if kind == 'do':
        it = ''.join(f'<li><label><input type="checkbox"><span>{inline(x)}</span></label></li>' for x in re.findall(r'^- (.+)$', body, re.M))
        return f'<div class="prac todo" data-need><h3>{inline(arg)}</h3><ul>{it}</ul></div>'
    if kind == 'sort':
        cols = tuple(arg.split(' | ')); rows = [(m[0], cols.index(m[1])) for m in re.findall(r'^(.+) = (.+)$', body, re.M)]
        return OLD['practice'](('sort', cols, rows), cid)
    if kind == 'calc':
        rows = [(m[0], float(m[1]), float(m[2]), m[3]) for m in re.findall(r'^(.+) = (\S+) ± (\S+)(?: (.*))?$', body, re.M)]
        return OLD['practice'](('calc', rows), cid)
    raise ValueError(kind)
DRILLS = {'binary': 'Binary numbers', 'subnet': 'Subnetting', 'ports': 'Port numbers', 'chmod': 'File permissions', 'analog': '4–20 mA signals', 'ohm': 'Ohm’s law and power', 'angle': 'Angles and coordinates', 'uptime': 'Uptime and error budget'}
def drill(k): return f'<div class="prac drl" data-need data-kind="{k}" id="{k}"><h3>Drill: {DRILLS[k]}</h3><p class="muted">Five correct answers in a row and you know it. The questions never run out.</p><span class="five" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><p class="qn" aria-live="polite"></p><form><input type="text" aria-label="Your answer" autocomplete="off" autocapitalize="off" spellcheck="false"><button type="submit" class="btn">Check</button></form><p class="res" role="status"></p><button type="button" class="zero nxt" hidden>Next question</button></div>'

def question(q, i):
    o = q['o']; turn = (i * 2 + len(q['q'])) % len(o); idx = [(j + turn) % len(o) for j in range(len(o))]
    return f'<div class="ask qz" role="group" aria-label="Question" data-need data-why="{A(q["w"])}"><p class="qn">{inline(q["q"])}</p>' + ''.join(f'<button type="button"{" data-r" if j == q["r"] else ""}>{inline(o[j])}</button>' for j in idx) + '<p class="res" role="status"></p></div>'

def render(text, where, cid):
    """Lesson text to HTML, plus its questions."""
    out, qs, n = [], [], 0; lines = text.strip('\n').split('\n'); i = 0
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('```'):
            j = i + 1
            while lines[j] != '```': j += 1
            out.append(f'<div class="snipw"><pre class="snip" tabindex="0">{tint(chr(10).join(lines[i + 1:j]))}</pre><button type="button" class="copy">Copy</button></div>'); i = j + 1; continue
        if l.startswith('~~~'):
            j = i + 1
            while lines[j] != '~~~': j += 1
            k, _, a = l[3:].partition(' '); n += 1; out.append(exercise(k, a, '\n'.join(lines[i + 1:j]), where, f'{cid}{n}')); i = j + 1; continue
        if l.startswith('? '):
            q = {'q': l[2:], 'o': [], 'r': None, 'w': ''}; i += 1
            while i < len(lines) and lines[i][:2] in ('- ', '+ ', '= '):
                if lines[i][0] == '=': q['w'] = lines[i][2:]
                else:
                    if lines[i][0] == '+': q['r'] = len(q['o'])
                    q['o'].append(lines[i][2:])
                i += 1
            assert q['r'] is not None and len(q['o']) > 1 and q['w'], (where, q); out.append(question(q, len(qs) + len(where))); qs.append(q); continue
        if l.startswith('### '): out.append(f'<h3>{inline(l[4:])}</h3>'); i += 1; continue
        if l.startswith('> '):
            t = [];
            while i < len(lines) and lines[i].startswith('> '): t.append(inline(lines[i][2:])); i += 1
            out.append('<aside class="work"><h3>At work</h3>' + ''.join(f'<p>{x}</p>' for x in t) + '</aside>'); continue
        if l.startswith('| '):
            t = []
            while i < len(lines) and lines[i].startswith('| '): t.append([inline(c.strip()) for c in lines[i].strip('| ').split(' | ')]); i += 1
            out.append('<div class="tbl" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in t[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in t[1:]) + '</tbody></table></div>'); assert len({len(r) for r in t}) == 1, (where, t); continue
        m = re.match(r'(- |\d+\. )', l)
        if m:
            tag = 'ul' if m[1] == '- ' else 'ol'; t = []
            while i < len(lines) and re.match(r'- |\d+\. ', lines[i]): t.append(re.sub(r'^(- |\d+\. )', '', lines[i])); i += 1
            out.append(f'<{tag} class="li">' + ''.join(f'<li>{inline(x)}</li>' for x in t) + f'</{tag}>'); continue
        out.append(f'<p>{inline(l)}</p>'); i += 1
    return ''.join(out), qs

def absolute(h): return re.sub(r'href="/(?!/)', f'href="{MAIN}/', h)
def old_lesson(key, i, cid):
    c = OLD['C'][key]; l = c['lessons'][i]; t = OLD['t']; q = l['ask']
    b = ''.join(f'<p>{t(p)}</p>' for p in l['text']) + (f'<div class="snipw"><pre class="snip" tabindex="0">{tint(t(l["code"]))}</pre><button type="button" class="copy">Copy</button></div>' if l['code'] else '') + (OLD['practice'](l['do'], cid) if l['do'] else '')
    q = {'q': html.unescape(t(q['q'])), 'o': [html.unescape(t(o)) for o in q['options']], 'r': q['right'], 'w': html.unescape(re.sub(r'^(Correct|Right)[.!] ', '', t(q['why'])))}
    return absolute(b), q, html.unescape(t(l['h'])), f'{MAIN}/{c["slug"][0]}#{i + 1}'

def load(k):
    head, *levels = re.split(r'^=== ', (HERE / f'content/{k}.md').read_text(encoding='utf-8'), flags=re.M); c = dict(re.findall(r'^(\w+): (.+)$', head, re.M)); c.update(key=k, levels=[], lessons=[])
    for n, lv in enumerate(levels, 1):
        first, _, rest = lv.partition('\n'); L = {'n': n, 'name': LEVELS[n - 1], 'goal': first, 'lessons': []}; mod = ''
        for blk in re.split(r'^(?=## |\+\+\+ |@old |#! )', rest, flags=re.M):
            if not blk.strip(): continue
            h, _, body = blk.partition('\n')
            if h.startswith('+++ '): mod = h[4:]; continue
            if h.startswith('@old '):
                _, key, i, slug = h.split(); b, q, title, sv = old_lesson(key, int(i), f'{key}{i}'); x = dict(slug=slug, title=title, min=10, html=b + question(q, int(i)), qs=[q], sv=sv, kind='lesson', text=re.sub('<[^>]+>', ' ', b))
            else:
                p = [s.strip() for s in h.split(' ', 1)[1].split('|')]; b, qs = render(body, f'{k}/{p[0]}', p[0]); x = dict(slug=p[0], title=p[1], min=p[2], html=b, qs=qs, sv=None, kind='project' if h[0:2] == '#!' else 'lesson', text=body)
            x.update(level=n, mod=mod, id=ident(x['slug']), url='/' + x['slug']); L['lessons'].append(x); c['lessons'].append(x)
        L['bank'] = [{**q, 'u': x['url']} for x in L['lessons'] for q in x['qs']]; L['test'] = f'test-{n}'; L['tid'] = ident(L['test']); assert len(L['bank']) >= 12, (k, n, len(L['bank'])); c['levels'].append(L)
    ids = [x['id'] for x in c['lessons']] + [L['tid'] for L in c['levels']]; assert len(ids) == len(set(ids)), (k, 'two lessons share an id'); slugs = [x['slug'] for x in c['lessons']]; assert len(slugs) == len(set(slugs)), (k, [s for s in slugs if slugs.count(s) > 1]); c['ids'] = ids
    return c

NAV = [('courses', 'Courses', HUB + '/#courses'), ('paths', 'Study paths', HUB + '/paths'), ('practice', 'Practice', HUB + '/practice'), ('teachers', 'For teachers', HUB + '/teachers'), ('me', 'salmanyahya.com', MAIN + '/en/')]
def page(base, path, title, desc, body, on='', data='', scripts=()):
    nav = ''.join(f'<a href="{u}"{" aria-current=page" if k == on else ""}>{n}</a>' for k, n, u in NAV)
    js = ''.join(f'<script src="/{s}?v={VER}" defer></script>' for s in scripts)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{A(desc)}">
<link rel="canonical" href="{base}{path}"><meta property="og:title" content="{A(title)}"><meta property="og:description" content="{A(desc)}"><meta property="og:url" content="{base}{path}"><meta property="og:type" content="website"><meta property="og:image" content="{MAIN}/images/share.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e4e9eb"><link rel="icon" href="/mark.svg" type="image/svg+xml"><script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..700&amp;display=swap">
<link rel="stylesheet" href="/site.css?v={VER}"><link rel="stylesheet" href="/edu.css?v={VER}">{js}</head>
<body data-v="{VER}" {data}><!--email_off--><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="{HUB}/">{MARK}<span>Salman Yahya <b>Education</b></span></a><button class="burger" type="button" aria-expanded="false" aria-controls="nav">Menu</button><nav class="nav" id="nav" aria-label="Main menu">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer class="foot on-orange"><div class="wrap"><p>© 2026 Salman Yahya, Gothenburg</p><a href="{HUB}/">All courses</a><a href="{MAIN}/larportal" lang="sv">Kurser på svenska</a><a href="{MAIN}/en/contact">Ask a question</a></div></footer><!--/email_off--></body></html>
'''
def bar(c, zero='Not started'): return f'<div class="pbar" data-bar="{c["key"]}" data-ids="{".".join(c["ids"])}"><b><i></i></b><span data-zero="{zero}">{zero}</span></div>'
def hours(c): m = sum(int(x['min']) for x in c['lessons']); return round(m / 60)
def scripts(h): return [s for s, t in (('learn.js', 'class="prac (plc|relay|rev|meter|sort|calc|tty")'), ('shell.js', 'class="prac shl'), ('drill.js', 'class="prac drl')) if re.search(t, h)] + ['edu.js']

def course_page(c):
    k = c['key']; out = [x.strip() for x in c['outcomes'].split(';')]
    first = c['lessons'][0]; lst = json.dumps([[x['id'], x['url'], x['title']] for x in c['lessons']])
    lv = ''
    for L in c['levels']:
        rows = ''; mod = ''
        for x in L['lessons']:
            if x['mod'] != mod: mod = x['mod']; rows += f'<li class="mod"><h3>{E(mod)}</h3></li>'
            rows += f'<li><a href="{x["url"]}" data-done="{k}:{x["id"]}"><span class="tick" aria-hidden="true"></span><span class="nm">{E(x["title"])}</span>{"<em>Project</em>" if x["kind"] == "project" else ""}<span class="mn">{x["min"]} min</span><span class="sr"></span></a></li>'
        rows += f'<li><a class="tst" href="/{L["test"]}" data-done="{k}:{L["tid"]}"><span class="tick" aria-hidden="true"></span><span class="nm">Test for this level</span><span class="mn">12 questions</span><span class="sr"></span></a></li>'
        lv += f'<section class="lvl" id="level-{L["n"]}"><div class="lvl-h"><span class="coil" aria-hidden="true">{"".join("<i class=on></i>" if j < L["n"] else "<i></i>" for j in range(4))}</span><h2>{L["name"]}</h2><p class="who">{WHO[L["n"] - 1]}</p><p>{inline(L["goal"])}</p></div><ol class="rows">{rows}</ol></section>'
    others = ''.join(f'<a href="{host(o)}/">{icon(o)}{E(C[o]["title"])}</a>' for o in ORDER if o != k)
    body = f'''<header class="wrap chead"><div><h1>{E(c['title'])}</h1><p class="lead">{inline(c['intro'])}</p><div class="acts"><a class="btn" href="{first['url']}" data-resume="{k}" data-list="{A(lst)}">Start with lesson one</a><a class="go" href="#level-2">I know the basics</a></div>{bar(c)}</div><div class="can"><h2>After the course you can</h2><ul class="li">{''.join(f'<li>{inline(o)}</li>' for o in out)}</ul><p><b>You need:</b> {inline(c['need'])}</p></div></header>
<div class="wrap lvls">{lv}</div>
<section class="sec wrap more"><h2 class="sub">Other courses</h2><div class="olist">{others}</div></section>'''
    ld = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Course", "name": c["title"], "description": c["short"], "url": host(k) + "/", "inLanguage": "en", "isAccessibleForFree": True, "provider": {"@type": "Person", "name": "Salman Yahya", "url": MAIN}})}</script>'
    return page(host(k), '/', f'{c["title"]} course, from first steps to advanced | Salman Yahya', c['short'], body + ld, 'courses', f'data-course="{k}"', ['edu.js'])

def crumbs(c, L): return f'<nav class="crumb" aria-label="Where you are"><a href="{HUB}/">Education</a><a href="/">{E(c["title"])}</a><a href="/#level-{L["n"]}">{L["name"]}</a></nav>'
def side(c, L, cur):
    return f'<nav class="toc" aria-label="Lessons in this level"><ol>' + ''.join(f'<li><a href="{x["url"]}" data-done="{c["key"]}:{x["id"]}"{" aria-current=page" if x["slug"] == cur else ""}>{E(x["title"])}<span class="sr"></span></a></li>' for x in L['lessons']) + f'<li><a href="/{L["test"]}" data-done="{c["key"]}:{L["tid"]}"{" aria-current=page" if cur == L["test"] else ""}>Test for this level<span class="sr"></span></a></li></ol></nav>'
def lesson_page(c, x):
    k = c['key']; L = c['levels'][x['level'] - 1]; seq = []
    for l in c['levels']: seq += [(y['url'], y['title']) for y in l['lessons']] + [('/' + l['test'], f'Test: {l["name"]}')]
    i = [s[0] for s in seq].index(x['url']); nxt = seq[i + 1]; prev = seq[i - 1] if i else None
    sv = f' <a href="{x["sv"]}" lang="sv" hreflang="sv">Läs på svenska</a>' if x['sv'] else ''
    note = '<p class="muted tm">This course is independent. Product names belong to their companies. On real plants the manufacturer’s instructions and the site safety rules always apply.</p>' if k in ('automation', 'robotics') else ''
    body = f'''<div class="wrap course learn">{side(c, L, x['slug'])}<article class="lessons"><header class="lhead">{crumbs(c, L)}<h1>{E(x['title'])}</h1><p class="muted">{'Project, about' if x['kind'] == 'project' else 'About'} {x['min']} minutes.{sv}</p></header><div class="les">{x['html']}</div>
<p class="ended" role="status" hidden>You have finished this {x['kind']}.</p><p class="next">Next<a href="{nxt[0]}">{E(nxt[1])}</a></p><div class="lfoot">{f'<a class="go" href="{prev[0]}">Back: {E(prev[1])}</a>' if prev else ''}<button type="button" class="skipit">I already know this</button></div>{note}</article></div>'''
    first = []
    for ln in x['text'].strip().split('\n'):   # the opening text, up to the first table, list or exercise
        if re.match(r'\||~~~|```|- |\d+\. |\? |> |### ', ln): break
        first.append(ln)
    desc = re.sub(r'\s+', ' ', re.sub(r'[`*#]|<[^>]+>', '', ' '.join(first) or x['title'])).strip()
    desc = html.unescape(desc)[:155].rsplit(' ', 1)[0] + ' …' if len(desc) > 158 else html.unescape(desc)
    return page(host(k), x['url'], f'{x["title"]} | {c["title"]} course', desc, body, 'courses', f'data-course="{k}" data-id="{x["id"]}"', scripts(x['html']))
def test_page(c, L):
    k = c['key']; bank = json.dumps([{'q': re.sub(r'[`*]', '', q['q']), 'o': [re.sub(r'(?<!\*)[`]|\*\*', '', o) for o in q['o']], 'r': q['r'], 'w': re.sub(r'[`]|\*\*', '', q['w']), 'u': q['u']} for q in L['bank']], ensure_ascii=False).replace('<', '\\u003c')
    nl = c['levels'][L['n']] if L['n'] < 4 else None; nxt = (nl['lessons'][0]['url'], f'{nl["name"]}: {nl["lessons"][0]["title"]}') if nl else (HUB + '/paths', 'Choose your next course')
    body = f'''<div class="wrap course learn">{side(c, L, L['test'])}<article class="lessons"><header class="lhead">{crumbs(c, L)}<h1>Test: {L['name']}</h1><p class="lead">Twelve questions, picked at random from this level. You pass with 80 percent and can try as many times as you like.</p></header><div class="test"><div class="sheet"></div><button type="button" class="btn try">Check my answers</button><p class="res" role="status"></p><script type="application/json">{bank}</script></div><p class="next">Next<a href="{nxt[0]}">{E(nxt[1])}</a></p></article></div>'''
    return page(host(k), '/' + L['test'], f'Test: {L["name"]} | {c["title"]} course', f'Test your knowledge of {c["title"]}, level {L["name"]}. Twelve random questions with explanations.', body, 'courses', f'data-course="{k}" data-id="{L["tid"]}"', ['edu.js'])

HT = '''Options -Indexes
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteCond %{REQUEST_URI} !^/\\.well-known/
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
RewriteCond %{THE_REQUEST} \\s/index(\\.html)?[\\s?]
RewriteRule ^index(\\.html)?$ / [R=301,L]
RewriteCond %{THE_REQUEST} \\s/([a-z0-9-]+)\\.html[\\s?]
RewriteRule ^([a-z0-9-]+)\\.html$ /$1 [R=301,L]
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{DOCUMENT_ROOT}/$1.html -f
RewriteRule ^([a-z0-9-]+)/?$ $1.html [L]
ErrorDocument 404 /404.html
AddType text/javascript .js
<IfModule mod_headers.c>
  <FilesMatch "\\.(html|json)$">
    Header set Cache-Control "no-cache"
  </FilesMatch>
  <FilesMatch "\\.(js|css|svg)$">
    Header set Cache-Control "public, max-age=2592000"
  </FilesMatch>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css text/javascript application/javascript application/json image/svg+xml
</IfModule>
'''
LEARN = (ROOT / 'site/js/learn.js').read_text(encoding='utf-8')   # the simulators; questions and progress are handled by edu.js here
for a, b in (("$$('.ask')", "$$('.ask:not(.qz)')"), ("$$('.toc a')", "$$('.toc a[data-c]')"), ("$$('[data-course]')", "$$('[data-course][data-n]')"), ("$$('.tty')", "$$('.tty:not(.shl)')")): assert LEARN.count(a) == 1, a; LEARN = LEARN.replace(a, b)
def write(key, pages):
    d = DIST / ('edu' if key == 'hub' else key); d.mkdir(parents=True, exist_ok=True); base = HUB if key == 'hub' else host(key)
    for f in ('edu.css', 'edu.js', 'shell.js', 'drill.js'): shutil.copy(HERE / 'static' / f, d / f)
    shutil.copy(ROOT / 'site/css/site.css', d / 'site.css'); (d / 'learn.js').write_text(LEARN, encoding='utf-8', newline='\n'); shutil.copy(ROOT / 'site/images/mark.svg', d / 'mark.svg')
    (d / 'py.js').write_text((HERE / 'static/py.js').read_text(encoding='utf-8').replace("let ready;", f"const HARNESS = {json.dumps((HERE / 'harness.py').read_text(encoding='utf-8'))};\nlet ready;"), encoding='utf-8', newline='\n')
    pages['/404'] = page(base, '/404', 'Page not found', 'This page does not exist.', f'<div class="wrap phead"><h1>This page does not exist</h1><p class="lead">The lesson may have moved. All courses are on the start page.</p><div class="acts"><a class="btn" href="{HUB}/">See all courses</a></div></div>', '', '', ['edu.js']).replace('<meta name="theme-color"', '<meta name="robots" content="noindex"><meta name="theme-color"')
    for p, h in pages.items(): (d / ((p.strip('/') or 'index') + '.html')).write_text(h, encoding='utf-8', newline='\n')
    (d / '.htaccess').write_text(HT, encoding='utf-8', newline='\n'); (d / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n', encoding='utf-8', newline='\n')
    (d / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{base}{p}</loc></url>' for p in pages if p != '/404') + '</urlset>', encoding='utf-8', newline='\n')

C = {}
def build(only=None):
    for d in DIST.glob("*/"): shutil.rmtree(d)
    for k in ORDER:
        if (HERE / f'content/{k}.md').exists() and (not only or k in only): C[k] = load(k)
    for k, c in C.items():
        if set(ORDER) <= set(C) or only: write(k, {'/': course_page(c) if set(ORDER) <= set(C) else '', **{x['url']: lesson_page(c, x) for x in c['lessons']}, **{'/' + L['test']: test_page(c, L) for L in c['levels']}})
    if set(ORDER) <= set(C):
        import hub; write('hub', hub.pages(sys.modules[__name__]))
        (DIST / 'edu/lessons.json').write_text(json.dumps([[x['title'], f'{c["title"]}, {LEVELS[x["level"] - 1]}', host(k) + x['url'], ' '.join(sorted(set(re.findall(r'[a-z][a-z0-9-]{3,}', re.sub(r'~~~.*?~~~', ' ', x['text'], flags=re.S).lower()))))[:900]] for k, c in C.items() for x in c['lessons']], ensure_ascii=False), encoding='utf-8')
if __name__ == '__main__':
    sys.modules['build'] = sys.modules[__name__]; sys.path.insert(0, str(HERE)); build(sys.argv[1:] or None)
    for k, c in C.items(): print(f'{k:14} {len(c["lessons"])} lessons, {hours(c)} h, {sum(len(L["bank"]) for L in c["levels"])} questions')
    print(len(Lab.py), 'Python tasks,', len(Lab.sh), 'terminal tasks')
