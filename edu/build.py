"""Builds the education portal: python edu/build.py writes one folder per address to edu/dist/.
Course texts are in content/*.md (English) and content/sv/*.md (Swedish). Swedish pages live under /sv/ with the same names."""
import concurrent.futures
import hashlib, html, json, pathlib, re, shutil, sys
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent; DIST = HERE / 'dist'; sys.path[:0] = [str(HERE), str(ROOT)]; import mix
OLD = {'__file__': str(ROOT / 'build.py'), '__name__': 'old'}
exec(compile((ROOT / 'build.py').read_text(encoding='utf-8').split('\nPAGES = [')[0], 'build.py', 'exec'), OLD); OLD['L'] = 1   # the existing courses, in English
MARK, MAIN, HUB = OLD['MARK'], 'https://salmanyahya.com', 'https://edu.salmanyahya.com'
ORDER = ['it', 'python', 'linux', 'network', 'automation', 'robotics', 'cloud', 'cybersecurity', 'itsm']
LG = 'en'; _ = lambda en, sv: sv if LG == 'sv' else en
def set_lang(l):
    global LG, LEVELS, WHO, DRILLS, C
    LG = l; OLD['L'] = 0 if l == 'sv' else 1; C = ALL[l]; Lab.py, Lab.sh, Lab.rap, Lab.st, Lab.net = [], [], [], [], []
    LEVELS = _(['Start', 'Foundation', 'Professional', 'Advanced'], ['Start', 'Grund', 'Yrke', 'Avancerad'])
    WHO = _(['New to the subject, any age', 'You know the first steps', 'You want to do this at work', 'You want to lead the work'], ['Ny i ämnet, oavsett ålder', 'Du kan de första stegen', 'Du vill arbeta med det här', 'Du vill leda arbetet'])
    DRILLS = _({'binary': 'Binary numbers', 'subnet': 'Subnetting', 'ports': 'Port numbers', 'chmod': 'File permissions', 'analog': '4–20 mA signals', 'ohm': 'Ohm’s law and power', 'angle': 'Angles and coordinates', 'uptime': 'Uptime and error budget'},
               {'binary': 'Binära tal', 'subnet': 'Subnät', 'ports': 'Portnummer', 'chmod': 'Filrättigheter', 'analog': '4–20 mA-signaler', 'ohm': 'Ohms lag och effekt', 'angle': 'Vinklar och koordinater', 'uptime': 'Drifttid och felbudget'})
P = lambda p: ('/sv' if LG == 'sv' else '') + p   # the address of a page in the current language
SOFT = 'värme|räkningarna återställnings|övningen säkerhets|bedömning säkerhets|program funktions|säkerhet tillstånds|maskinen frekvens|omriktare produktions|linje sorterings|linjen operativ|systemet tillför|litlighet framåt|kinematik'.split()
def soft(t):
    """Title with soft hyphens, so that long Swedish compounds can break on a phone."""
    t = E(t)
    for w in SOFT if LG == 'sv' else (): t = re.sub('(' + w.replace('|', ')(') + ')', r'\1&shy;\2', t, flags=re.I)
    return t

def local(h): return re.sub(r'href="((?:https://(?:\w+\.)?edu\.salmanyahya\.com)?)/(?!sv/|sv")([^".]*)"', r'href="\1/sv/\2"', h) if LG == 'sv' else h
E = lambda s: html.escape(str(s), quote=False); A = lambda s: html.escape(str(s), quote=True)
host = lambda k: f'https://{k}.edu.salmanyahya.com'
def ident(slug): return ''.join('0123456789abcdefghijklmnopqrstuvwxyz'[int(hashlib.sha1(slug.encode()).hexdigest()[i:i + 4], 16) % 36] for i in (0, 4, 8))
IDFILE = HERE / 'content/ids.json'; IDS = json.loads(IDFILE.read_text(encoding='utf-8'))   # course: every lesson id ever used, three characters each. The place is the bit in the learner's cookie: only add at the end, never move or remove
def register(out):
    """Gives new lessons a place in ids.json. True if there were any: the build must then be run again."""
    new = False
    for h in (h for p in out.values() for h in p.values()):
        m = re.search(r'<body[^>]*data-course="([^"]+)" data-id="(\w{3})"', h)
        if m and m[2] not in [IDS.get(m[1], '')[i:i + 3] for i in range(0, len(IDS.get(m[1], '')), 3)]: IDS[m[1]] = IDS.get(m[1], '') + m[2]; new = True
    size = sum(len(c) + 5 + -(-len(s) // 15) for c, s in IDS.items()); assert size < 4000, ('the cookies of somebody who has done everything are too long, the server refuses 8190', size)
    if new: IDFILE.write_text(json.dumps(IDS, indent=1) + '\n', encoding='utf-8', newline='\n')
    return new
VER = hashlib.sha1(b''.join(p.read_bytes() for p in sorted((HERE / 'static').iterdir()) if p.is_file()) + (HERE / 'harness.py').read_bytes() + (ROOT / 'site/css/site.css').read_bytes() + (ROOT / 'site/js/learn.js').read_bytes() + (ROOT / 'site/js/rapid.js').read_bytes() + (HERE / 'content/ids.json').read_bytes()).hexdigest()[:8]

ICON = {  # one simple drawing per subject, 64 x 64
 'it': '<path d="M8 12h48v32H8zM24 54h16M32 44v10"/><path class="o" d="M18 34l8-10 8 6 12-10"/>',
 'python': '<path d="M22 18 8 32l14 14M42 18l14 14-14 14"/><path class="o" d="M36 12 28 52"/>',
 'linux': '<path d="M6 12h52v40H6z"/><path class="o" d="M16 24l9 8-9 8"/><path d="M32 41h14"/>',
 'automation': '<path d="M8 8v48M56 8v48M8 22h14M30 22h26M22 12v20M30 12v20M8 44h20M44 44h12"/><circle class="o" cx="36" cy="44" r="8"/>',
 'robotics': '<path d="M12 56h20M22 56V40l12-20 16 8"/><circle class="o" cx="22" cy="40" r="5"/><circle class="o" cx="34" cy="20" r="5"/><path d="M50 28v10M44 38h12"/>',
 'cloud': '<path d="M18 48a12 12 0 0 1 0-24 16 16 0 0 1 30-2 13 13 0 0 1-2 26z"/><path class="o" d="M32 56V34M25 41l7-7 7 7"/>',
 'network': '<path d="M22 8h20v14H22zM6 42h20v14H6zM38 42h20v14H38z"/><path class="o" d="M32 22v10M16 42V32h32v10"/>',
 'itsm': '<path d="M14 8h36v48H14zM24 8V4h16v8H24z"/><path class="o" d="M22 26l4 4 7-8M22 42l4 4 7-8"/><path d="M39 27h5M39 43h5"/>',
 'cybersecurity': '<path d="M32 6l22 8v16c0 14-9 23-22 28C19 53 10 44 10 30V14z"/><path class="o" d="M22 31l7 8 13-15"/>'}
icon = lambda k: f'<svg class="ic" viewBox="0 0 64 64" aria-hidden="true">{ICON[k]}</svg>'

def inline(s):
    s = E(s); keep = []
    s = re.sub(r'`([^`]+)`', lambda m: keep.append(f'<code>{m[1]}</code>') or f'\0{len(keep) - 1}\0', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    return re.sub(r'\0(\d+)\0', lambda m: keep[int(m[1])], s)
def rich(h):   # `code` and **bold** in the exercises that the main site's build makes
    return re.sub(r'(<(?:legend|span|label)[^>]*>)([^<]*[`*][^<]*)(?=<)', lambda m: m[1] + re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'`([^`]+)`', r'<code>\1</code>', m[2])), h)
tint = lambda c: OLD['tint'](c)
sol = lambda s: f'<details class="sol" hidden><summary>{_("Show one way to solve it", "Visa ett sätt att lösa det")}</summary><div class="snipw"><pre class="snip" tabindex="0">{tint(s)}</pre></div></details>' if s else ''

class Lab:   # exercises, kept so that test.py can run every one of them
    py, sh, rap, st, net = [], [], [], [], []

def cut(body, *names):
    """Splits an exercise at lines like '--- check'."""
    parts = re.split(r'^--- (\w+)\n', body, flags=re.M); d = {'start': parts[0].strip('\n')}
    d.update({parts[i]: parts[i + 1].strip('\n') for i in range(1, len(parts), 2)}); assert set(d) <= {'start', *names}, (set(d), body[:80]); return d

def exercise(kind, arg, body, where, cid):
    if kind == 'py':
        d = cut(body, 'check', 'solution'); Lab.py.append((where, d))
        need = ' data-need' if d.get('check') else ''
        return f'<div class="prac py"{need} data-check="{A(d.get("check", ""))}"><h3>{_("Practice: write Python", "Öva: skriv Python") if need else _("Try it: run and change", "Prova: kör och ändra")}</h3><p>{inline(arg)}</p><div class="src"><textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="{_("Your Python code", "Din Pythonkod")}">{E(d["start"])}</textarea><pre class="outp" tabindex="0" aria-label="{_("Output", "Utskrift")}" hidden></pre></div><div class="acts"><button type="button" class="btn try">{_("Run", "Kör")}</button><button type="button" class="zero">{_("Start over", "Börja om")}</button></div><p class="res" role="status"></p>{sol(d.get("solution"))}</div>'
    if kind == 'sh':
        d = {'files': [], 'cmds': [], 'goals': [], 'cwd': None}; ex = ''; cur = None; goals = []
        for ln in body.split('\n'):
            if ln.startswith('@'):
                w, __, r = ln[1:].partition(' '); cur = None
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
        return f'<div class="prac shl tty" data-need data-set="{A(json.dumps(d))}"><h3>{_("Practice in the terminal", "Öva i terminalen")}</h3><p>{inline(arg)}</p><ul class="goals">{gs}</ul><div class="scr" role="log" tabindex="0" aria-label="{_("Terminal output", "Terminalens utskrift")}"></div><form><label for="{cid}" class="ps"></label><input id="{cid}" type="text" aria-label="{_("Command", "Kommando")}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send"><button type="submit">{_("Run", "Kör")}</button></form><button type="button" class="zero">{_("Start over", "Börja om")}</button>{sol(ex)}</div>'
    if kind == 'net': import topo; return topo.exercise(sys.modules[__name__], arg, body, where, cid)   # routers, switches and computers, see topo.py and static/net.js
    if kind == 'rap':   # RAPID in a small robot cell. @point name x y z, @box name x y [z], @goal text :: rule (see cell.js), then the code
        s = {'points': {'pHome': '1400,0,900'}, 'boxes': [], 'goals': []}; gs = []; code = []
        for ln in body.split('\n'):
            w, __, r = ln[1:].partition(' ') if ln.startswith('@') else ('', '', ''); p = r.split()
            if w == 'point': s['points'][p[0]] = ','.join(p[1:4])
            elif w == 'box': s['boxes'].append([p[0], *map(float, (p[1:] + ['0'])[:3])])
            elif w == 'goal': t, g = r.rsplit(' :: ', 1); gs.append(t); s['goals'].append(g)
            else: assert not w, ln; code.append(ln)
        d = cut('\n'.join(code), 'solution'); assert gs and 'solution' in d, where; Lab.rap.append((where, s, d['start'], d['solution']))
        pts = ', '.join(f'<code>{n}</code> [{v.replace(",", ", ")}]' for n, v in s['points'].items())
        return f'<div class="prac rap" data-need data-set="{A(json.dumps(s))}"><h3>{_("Practice: program the robot", "Öva: programmera roboten")}</h3><p>{inline(arg)}</p><ul class="goals">{"".join(f"<li>{inline(g)}<span class=sr></span></li>" for g in gs)}</ul><p class="muted">{_("Points that are ready", "Punkter som är klara")}: {pts}. {_("Tool", "Verktyg")}: <code>tVacuum</code>.</p><div class="src"><textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="{_("Your RAPID code", "Din RAPID-kod")}">{E(d["start"])}</textarea><pre class="outp" tabindex="0" aria-label="{_("Messages on the teach pendant", "Meddelanden på handenheten")}" hidden></pre></div><div class="views"></div><div class="acts"><button type="button" class="btn try">{_("Run", "Kör")}</button><button type="button" class="zero">{_("Start over", "Börja om")}</button></div><p class="res" role="status"></p>{sol(d["solution"])}</div>'
    if kind == 'st':   # structured text in a small PLC. @in name TYPE [value] | text, @out and @sim the same, @plant code of the simulated machine, @goal text :: test (see plc.js), then the code
        s = {'io': [], 'goals': [], 'plant': ''}; gs = []; code = []; rows = []
        for ln in body.split('\n'):
            w, __, r = ln[1:].partition(' ') if ln.startswith('@') else ('', '', '')
            if w in ('in', 'out', 'sim'):
                a, __, note = r.partition(' | '); m = re.match(r'(\S+) (ARRAY\[\d+\.\.\d+\] OF \w+|\w+)(?: (\S+))?$', a); assert m, (where, ln)
                s['io'].append([m[1], m[2], w == 'out', m[3], w == 'sim']); rows += [(m[1], m[2], _('in', 'in') if w == 'in' else _('out', 'ut'), note)] if w != 'sim' else []
            elif w == 'plant': s['plant'] += r + '\n'
            elif w == 'goal': t, g = r.rsplit(' :: ', 1); gs.append(t); s['goals'].append(g)
            else: assert not w, (where, ln); code.append(ln)
        d = cut('\n'.join(code), 'solution'); assert gs and 'solution' in d, where; Lab.st.append((where, s, d['start'], d['solution']))
        tb = '<div class="tbl io" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in (_('Signal', 'Signal'), _('Type', 'Typ'), _('Way', 'Riktning'), _('Meaning', 'Betydelse'))) + '</tr></thead><tbody>' + ''.join(f'<tr><td><code>{E(n)}</code></td><td>{E(t)}</td><td>{q}</td><td>{inline(x)}</td></tr>' for n, t, q, x in rows) + '</tbody></table></div>' if rows else ''
        return f'<div class="prac stc" data-need data-set="{A(json.dumps(s))}"><h3>{_("Practice: program the PLC", "Öva: programmera PLC:n")}</h3><p>{inline(arg)}</p><ul class="goals">{"".join(f"<li>{inline(g)}<span class=sr></span></li>" for g in gs)}</ul>{tb}<div class="src"><textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="{_("Your PLC code", "Din PLC-kod")}">{E(d["start"])}</textarea></div><div class="acts"><button type="button" class="btn try">{_("Run", "Kör")}</button><button type="button" class="zero">{_("Start over", "Börja om")}</button></div><p class="res" role="status"></p><div class="trace" hidden></div>{sol(d["solution"])}</div>'
    if kind == 'drill': return drill(arg)
    if kind == 'order':   # the steps are shown in another order and clicked in the right one
        it = [x for x in body.split('\n') if x.strip()]; n = len(it); assert 3 <= n <= 9, (where, n); step = next(s for s in (3, 5, 7, 2, 4) if s < 2 * n and all(s % p or n % p for p in (2, 3, 5, 7))); idx = [(i * step + n // 2) % n for i in range(n)]; idx = idx if idx != list(range(n)) else idx[::-1]; assert sorted(idx) == list(range(n))
        return f'<div class="prac order" data-need><h3>{_("Practice: the right order", "Öva: rätt ordning")}</h3><p>{inline(arg)}</p><ol class="li got"></ol><div class="stp">' + ''.join(f'<button type="button" data-n="{i}">{inline(it[i])}</button>' for i in idx) + f'</div><p class="res" role="status"></p><button type="button" class="zero">{_("Start over", "Börja om")}</button></div>'
    if kind == 'fill':   # typed answers; several right answers are separated by |
        rows = [x.rsplit(' = ', 1) for x in body.split('\n') if x.strip()]
        return f'<form class="prac fill" data-need novalidate><h3>{_("Practice: type the answer", "Öva: skriv svaret")}</h3>{f"<p>{inline(arg)}</p>" if arg else ""}' + ''.join(f'<label for="{cid}-{i}">{inline(q)}</label><input id="{cid}-{i}" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" data-a="{A(a)}">' for i, (q, a) in enumerate(rows)) + f'<button type="submit" class="btn">{_("Check", "Rätta")}</button><p class="res" role="status"></p><button type="button" class="zero see" hidden>{_("Show the answers", "Visa svaren")}</button></form>'
    if kind == 'shift':   # a day at work: situations with choices. + the good one, - the others, = what happens. The first line is the time it starts, @07:10
        rows = body.strip('\n').split('\n'); start = rows[0][1:]; assert re.fullmatch(r'\d\d:\d\d', start), where; S = []
        for l in rows[1:]:
            if not l.strip(): continue
            m, x = l[0], inline(l[2:]); assert l[1] == ' ' and m in '?+-=', (where, l)
            if m == '?': S.append({'q': x, 'o': []})
            elif m in '+-': S[-1]['o'].append([x, int(m == '+'), ''])
            else: S[-1]['o'][-1][2] = x
        assert len(S) >= 4 and all(len(s['o']) >= 3 and sum(o[1] for o in s['o']) == 1 and all(o[2] for o in s['o']) for s in S), (where, 'a situation needs one good choice, two others and what happens')
        return f'<div class="prac shift" data-need data-start="{start}" data-set="{A(json.dumps(S, ensure_ascii=False))}"><h3>{inline(arg)}</h3><p class="clk" role="status"></p><ol class="told"></ol><div class="now"></div><p class="res" role="status"></p><button type="button" class="zero" hidden>{_("Take the shift again", "Ta passet igen")}</button></div>'
    if kind == 'do':
        it = ''.join(f'<li><label><input type="checkbox"><span>{inline(x)}</span></label></li>' for x in re.findall(r'^- (.+)$', body, re.M))
        return f'<div class="prac todo" data-need><h3>{inline(arg)}</h3><ul>{it}</ul><label class="lg" for="{cid}-log">{_("Your logbook: what did you do, and what did you find?", "Din loggbok: vad gjorde du och vad kom du fram till?")}</label><textarea id="{cid}-log" rows="3" maxlength="2000"></textarea><p class="muted">{_("Write a sentence or two in your own words. It is saved in this browser only, and it is good to have when you tell somebody about your work.", "Skriv en eller två meningar med egna ord. Det sparas bara i den här webbläsaren, och är bra att ha när du berättar om ditt arbete.")}</p><p class="res" role="status"></p></div>'
    if kind == 'sort':
        cols = tuple(arg.split(' | ')); rows = [(m[0], int(m[1]) - 1 if m[1].isdigit() and m[1] not in cols else cols.index(m[1])) for m in re.findall(r'^(.+) = (.+)$', body, re.M)]
        return rich(OLD['practice'](('sort', cols, rows), cid))
    if kind == 'calc':
        rows = [(m[0], float(m[1]), float(m[2]), m[3]) for m in re.findall(r'^(.+) = (\S+) ± (\S+)(?: (.*))?$', body, re.M)]
        return rich(OLD['practice'](('calc', rows), cid))
    raise ValueError(kind)
def drill(k): return f'<div class="prac drl" data-need data-kind="{k}" id="{k}"><h3>{_("Drill", "Drill")}: {DRILLS[k]}</h3><p class="muted">{_("Five correct answers in a row and you know it. The questions never run out.", "Fem rätt i rad och du kan det. Frågorna tar aldrig slut.")}</p><span class="five" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><p class="qn" aria-live="polite"></p><form><input type="text" aria-label="{_("Your answer", "Ditt svar")}" autocomplete="off" autocapitalize="off" spellcheck="false"><button type="submit" class="btn">{_("Check", "Rätta")}</button></form><p class="res" role="status"></p><button type="button" class="zero nxt" hidden>{_("Next question", "Nästa fråga")}</button></div>'

def question(q, i):
    o = q['o']; turn = (i * 2 + len(q['q'])) % len(o); idx = [(j + turn) % len(o) for j in range(len(o))]
    return f'<div class="ask qz" role="group" aria-label="{_("Question", "Fråga")}" data-need data-why="{A(q["w"])}"><p class="qn">{inline(q["q"])}</p>' + ''.join(f'<button type="button"{" data-r" if j == q["r"] else ""}>{inline(o[j])}</button>' for j in idx) + '<p class="res" role="status"></p></div>'

def render(text, where, cid):
    """Lesson text to HTML, plus its questions."""
    out, qs, n = [], [], 0; lines = text.strip('\n').split('\n'); i = 0
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('```'):
            j = i + 1
            while lines[j] != '```': j += 1
            out.append(f'<div class="snipw"><pre class="snip" tabindex="0">{tint(chr(10).join(lines[i + 1:j]))}</pre><button type="button" class="copy">{_("Copy", "Kopiera")}</button></div>'); i = j + 1; continue
        if l.startswith('~~~'):
            j = i + 1
            while lines[j] != '~~~': j += 1
            k, __, a = l[3:].partition(' '); n += 1; out.append(exercise(k, a, '\n'.join(lines[i + 1:j]), where, f'{cid}{n}')); i = j + 1; continue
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
            out.append('<aside class="work"><h3>' + _('At work', 'På jobbet') + '</h3>' + ''.join(f'<p>{x}</p>' for x in t) + '</aside>'); continue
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
    b = ''.join(f'<p>{t(p)}</p>' for p in l['text']) + (f'<div class="snipw"><pre class="snip" tabindex="0">{tint(t(l["code"]))}</pre><button type="button" class="copy">{_("Copy", "Kopiera")}</button></div>' if l['code'] else '') + (OLD['practice'](l['do'], cid) if l['do'] else '')
    q = {'q': html.unescape(t(q['q'])), 'o': [html.unescape(t(o)) for o in q['options']], 'r': q['right'], 'w': html.unescape(re.sub(r'^(Correct|Right|Rätt|Stämmer)[.!] ', '', t(q['why'])))}
    return absolute(b), q, html.unescape(t(l['h']))

def load(k):
    both = HERE / f'content/{k}.txt'   # a course that is written once for both languages, like content/more
    head, *levels = re.split(r'^=== ', mix.expand(both.read_text(encoding='utf-8'), LG == 'sv') if both.is_file() else (HERE / f'content{P("")}/{k}.md').read_text(encoding='utf-8'), flags=re.M); c = dict(re.findall(r'^(\w+): (.+)$', head, re.M)); c.update(key=k, levels=[], lessons=[])
    for n, lv in enumerate(levels, 1):
        first, __, rest = lv.partition('\n'); L = {'n': n, 'name': LEVELS[n - 1], 'goal': first, 'lessons': []}; mod = ''; extra = mix.more(k, n, LG == 'sv')
        if extra: rest = _('+++ Core lessons\n', '+++ Kärnlektioner\n') + re.sub(r'^\+\+\+ .*\n', '', rest, flags=re.M).rstrip('\n') + '\n' + extra
        for blk in re.split(r'^(?=## |\+\+\+ |@old |#! )', rest, flags=re.M):
            if not blk.strip(): continue
            h, __, body = blk.partition('\n')
            if h.startswith('+++ '): mod = h[4:]; continue
            if h.startswith('@old '):
                __, key, i, slug = h.split(); b, q, title = old_lesson(key, int(i), f'{key}{i}'); x = dict(slug=slug, title=title, min=10, html=b + question(q, int(i)), qs=[q], kind='lesson', text=re.sub('<[^>]+>', ' ', b))
            else:
                p = [s.strip() for s in h.split(' ', 1)[1].split('|')]; b, qs = render(body, f'{k}/{p[0]}', p[0]); x = dict(slug=p[0], title=p[1], min=p[2], html=b, qs=qs, kind='project' if h[0:2] == '#!' else 'lesson', text=body)
            x.update(level=n, mod=mod, id=ident(x['slug']), url=P('/' + x['slug'])); L['lessons'].append(x); c['lessons'].append(x)
        L['core'] = [x for x in L['lessons'] if not extra or x['mod'] == L['lessons'][0]['mod']]; L['bank'] = [{**q, 'u': x['url']} for x in L['core'] for q in x['qs']]; L['test'] = f'test-{n}'; L['tid'] = ident(L['test']); assert len(L['bank']) >= 12, (k, n, len(L['bank'])); c['levels'].append(L)
    ids = [x['id'] for x in c['lessons']] + [L['tid'] for L in c['levels']]; assert len(ids) == len(set(ids)), (k, 'two lessons share an id'); slugs = [x['slug'] for x in c['lessons']]; assert len(slugs) == len(set(slugs)), (k, [s for s in slugs if slugs.count(s) > 1]); c['ids'] = ids
    return c

def page(base, path, title, desc, body, on='', data='', scripts=()):
    path = re.sub('^/sv(?=/)', '', path); other = _('/sv', '') + path; NAV = [('courses', _('Courses', 'Kurser'), HUB + '/#courses'), ('paths', _('Study paths', 'Studievägar'), HUB + '/paths'), ('practice', _('Practice', 'Öva'), HUB + '/practice'), ('teachers', _('For teachers', 'För lärare'), HUB + '/teachers'), ('me', 'salmanyahya.com', MAIN + _('/en/', '/')), ('account', _('Log in', 'Logga in'), HUB + '/account')]
    nav = local(''.join(f'<a href="{u}"{" aria-current=page" if k == on else ""}{" data-me" if k == "account" else ' class="home"' if k == "me" else ""}>{n}</a>' for k, n, u in NAV)) + f'<a class="lang" href="{other}" lang="{_("sv", "en")}" hreflang="{_("sv", "en")}">{_("Svenska", "English")}</a>'; body = local(body)
    alt = ''.join(f'<link rel="alternate" hreflang="{a}" href="{base}{p}{path}">' for a, p in (('en', ''), ('sv', '/sv'), ('x-default', '')))
    js = ''.join(f'<script src="/{s}?v={VER}" defer></script>' for s in scripts)
    return f'''<!doctype html>
<html lang="{LG}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{A(desc)}">
<link rel="canonical" href="{base}{P(path)}">{alt}<meta property="og:title" content="{A(title)}"><meta property="og:description" content="{A(desc)}"><meta property="og:url" content="{base}{P(path)}"><meta property="og:type" content="website"><meta property="og:image" content="{MAIN}/images/share.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e4e9eb"><link rel="icon" href="/mark.svg" type="image/svg+xml"><script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..700&amp;display=swap">
<link rel="stylesheet" href="/site.css?v={VER}"><link rel="stylesheet" href="/edu.css?v={VER}">{js}</head>
<body data-v="{VER}" {data}><!--email_off--><a class="skip" href="#main">{_("Skip to content", "Till innehållet")}</a>
<header class="top"><div class="wrap"><a class="brand" href="{HUB}{P("/")}">{MARK}<span>Salman Yahya <b>{_("Education", "Utbildning")}</b></span></a><button class="burger" type="button" aria-expanded="false" aria-controls="nav">{_("Menu", "Meny")}</button><nav class="nav" id="nav" aria-label="{_("Main menu", "Huvudmeny")}">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer class="foot on-orange"><div class="wrap"><p>© 2026 Salman Yahya, {_("Gothenburg", "Göteborg")}</p><a href="{HUB}{P("/")}">{_("All courses", "Alla kurser")}</a><a href="{HUB}{P("/progress")}">{_("My progress", "Mina framsteg")}</a><a href="{HUB}{P("/privacy")}">{_("Privacy", "Integritet")}</a><a href="{MAIN}{_("/en/learn", "/larportal")}">{_("Short courses", "Korta kurser")}</a><a href="{MAIN}{_("/en/contact", "/kontakt")}">{_("Ask a question", "Ställ en fråga")}</a>{nord()}</div></footer><!--/email_off--></body></html>
'''
def bar(c, zero=None): zero = zero or _('Not started', 'Inte påbörjad'); return f'<div class="pbar" data-bar="{c["key"]}" data-ids="{".".join(c["ids"])}"><b><i></i></b><span data-zero="{zero}">{zero}</span></div>'
ND = 'https://norddelta.academy/'   # offers the certificates
def nord(): return f'<p class="collab">{_("Certificates are offered by", "Kursintygen erbjuds av")} <a href="{ND}">NordDelta Academy</a></p>'
def keep(): return f'<p class="keepit"><a href="{HUB}/progress">{_("Save or move my progress", "Spara eller flytta mina framsteg")}</a><a href="{HUB}/account">{_("Log in and get a certificate", "Logga in och få kursintyg")}</a></p>'
def hours(c): m = sum(int(x['min']) for x in c['lessons']); return round(m / 60)
def scripts(h): return [s for s, t in (('learn.js', 'class="prac (plc|relay|rev|meter|sort|calc|tty")'), ('net.js', 'class="prac shl net'), ('shell.js', 'class="prac shl tty'), ('rapid.js', 'class="prac rap'), ('cell.js', 'class="prac rap'), ('plc.js', 'class="prac stc'), ('drill.js', 'class="prac drl')) if re.search(t, h)] + ['edu.js']

def course_page(c):
    k = c['key']; out = [x.strip() for x in c['outcomes'].split(';')]
    first = c['lessons'][0]; lst = json.dumps([[x['id'], x['url'], x['title']] for x in c['lessons']])
    lv = ''
    for L in c['levels']:
        row = lambda x: f'<li><a href="{x["url"]}" data-done="{k}:{x["id"]}"><span class="tick" aria-hidden="true"></span><span class="nm">{soft(x["title"])}</span>{"<em>" + _("Project", "Projekt") + "</em>" if x["kind"] == "project" else ""}<span class="mn">{x["min"]} min</span><span class="sr"></span></a></li>'
        mods = modules(L); deep = len(L['core']) < len(L['lessons']); rows = ''
        for m, xs in mods[:1] if deep else mods: rows += (f'<li class="mod"><h3>{E(m)}</h3></li>' if m else '') + ''.join(map(row, xs))
        rows += f'<li><a class="tst" href="/{L["test"]}" data-done="{k}:{L["tid"]}"><span class="tick" aria-hidden="true"></span><span class="nm">{_("Test for this level", "Prov på nivån")}</span><span class="mn">{_("12 questions", "12 frågor")}</span><span class="sr"></span></a></li>'
        lv += f'<section class="lvl" id="level-{L["n"]}"><div class="lvl-h"><span class="coil" aria-hidden="true">{"".join("<i class=on></i>" if j < L["n"] else "<i></i>" for j in range(4))}</span><h2>{L["name"]}</h2><p class="who">{WHO[L["n"] - 1]}</p><p>{inline(L["goal"])}</p></div><div><ol class="rows">{rows}</ol>{''.join(f'<details class="mods" id="m-{L["n"]}-{i}"><summary><span class="nm">{soft(m)}</span><span class="mn" data-part="{k}:{".".join(x["id"] for x in xs)}">{len(xs)} {_("lessons", "lektioner")}</span></summary><ol class="rows">{"".join(map(row, xs))}</ol></details>' for i, (m, xs) in enumerate(mods) if i) if deep else ''}</div></section>'
    others = ''.join(f'<a href="{host(o)}/">{icon(o)}{E(C[o]["title"])}</a>' for o in ORDER if o != k)
    body = f'''<header class="wrap chead"><div><h1>{E(c['title'])}</h1><p class="lead">{inline(c['intro'])}</p><div class="acts"><a class="btn" href="{first['url']}" data-resume="{k}" data-list="{A(lst)}">{_("Start with lesson one", "Börja med lektion ett")}</a><a class="go" href="#level-2">{_("I know the basics", "Jag kan grunderna")}</a></div>{bar(c)}{keep()}</div><div class="can"><h2>{_("After the course you can", "Efter kursen kan du")}</h2><ul class="li">{''.join(f'<li>{inline(o)}</li>' for o in out)}</ul><p><b>{_("You need:", "Du behöver:")}</b> {inline(c['need'])}</p></div></header>{__import__('ship').teaser(sys.modules[__name__]) if k == 'automation' else ''}{__import__('case').teaser(sys.modules[__name__], k)}
<div class="wrap lvls">{lv}</div>
<section class="sec wrap more"><h2 class="sub">{_("Other courses", "Andra kurser")}</h2><div class="olist">{others}</div></section>'''
    ld = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Course", "name": c["title"], "description": c["short"], "url": host(k) + P("/"), "inLanguage": LG, "isAccessibleForFree": True, "provider": {"@type": "Person", "name": "Salman Yahya", "url": MAIN}})}</script>'
    return page(host(k), '/', _(f'{c["title"]} course, from first steps to advanced | Salman Yahya', f'{c["title"]}: kurs, nybörjare till avancerad | Salman Yahya'), c['short'], body + ld, 'courses', f'data-course="{k}"', ['edu.js'])

def crumbs(c, L): return f'<nav class="crumb" aria-label="{_("Where you are", "Du är här")}"><a href="{HUB}/">{_("Education", "Utbildning")}</a><a href="/">{E(c["title"])}</a><a href="/#level-{L["n"]}">{L["name"]}</a></nav>'
def modules(L):
    out = []
    for x in L['lessons']:
        if not out or out[-1][0] != x['mod']: out.append((x['mod'], []))
        out[-1][1].append(x)
    return out
def side(c, L, cur):   # the lessons of the current module, and the other modules as links to their first lesson
    li = lambda x: f'<li><a href="{x["url"]}" data-done="{c["key"]}:{x["id"]}"{" aria-current=page" if x["slug"] == cur else ""}>{E(x["title"])}<span class="sr"></span></a></li>'; o = ''; deep = len(L['core']) < len(L['lessons'])
    for i, (m, xs) in enumerate(modules(L)):
        here = not deep or any(x['slug'] == cur for x in xs)
        o += (f'<li class="tmo">{E(m)}</li>' if here else f'<li><a class="tmo" href="{xs[0]["url"]}">{E(m)}</a></li>') if deep else ''
        o += ''.join(map(li, xs)) if here else ''
        if deep and not i: o += test_link(c, L, cur)
    return f'<nav class="toc" aria-label="{_("Lessons in this level", "Lektioner på nivån")}"><ol>' + o + ('' if deep else test_link(c, L, cur)) + '</ol></nav>'
def test_link(c, L, cur): return f'<li><a href="/{L["test"]}" data-done="{c["key"]}:{L["tid"]}"{" aria-current=page" if cur == L["test"] else ""}>{_("Test for this level", "Prov på nivån")}<span class="sr"></span></a></li>'
def lesson_page(c, x):
    k = c['key']; L = c['levels'][x['level'] - 1]; seq = []
    for l in c['levels']: seq += [(y['url'], y['title']) for y in l['core']] + [(P('/' + l['test']), f'{_("Test", "Prov")}: {l["name"]}')] + [(y['url'], y['title']) for y in l['lessons'][len(l['core']):]]
    i = [s[0] for s in seq].index(x['url']); nxt = seq[i + 1] if i + 1 < len(seq) else (HUB + '/paths', _('Choose your next course', 'Välj din nästa kurs')); prev = seq[i - 1] if i else None
    note = {'network': ('This course is independent and is not made or approved by Cisco. It prepares you for work with networks, not for one particular exam, and gives no Cisco certification. Product names belong to their companies.', 'Kursen är fristående och är inte gjord eller godkänd av Cisco. Den förbereder dig för arbete med nätverk, inte för ett visst prov, och ger ingen Cisco-certifiering. Produktnamnen tillhör respektive företag.'),
            'itsm': ('This course is independent and is not made or approved by PeopleCert. It describes common ways of working in its own words and gives no ITIL certification. ITIL is a registered trademark of the PeopleCert group.', 'Kursen är fristående och är inte gjord eller godkänd av PeopleCert. Den beskriver vanliga arbetssätt med egna ord och ger ingen ITIL-certifiering. ITIL är ett registrerat varumärke som tillhör PeopleCert-gruppen.')}.get(k)
    note = f'<p class="muted tm">{_(*note)}</p>' if note else f'<p class="muted tm">{_("This course is independent. Product names belong to their companies. On real plants the manufacturer’s instructions and the site safety rules always apply.", "Kursen är fristående. Produktnamnen tillhör respektive företag. På riktiga anläggningar gäller alltid tillverkarens anvisningar och platsens säkerhetsregler.")}</p>' if k in ('automation', 'robotics') else ''
    body = f'''<div class="wrap course learn">{side(c, L, x['slug'])}<article class="lessons"><header class="lhead">{crumbs(c, L)}<h1>{soft(x['title'])}</h1><p class="muted">{_('Project, about', 'Projekt, ungefär') if x['kind'] == 'project' else _('About', 'Ungefär')} {x['min']} {_('minutes', 'minuter')}.</p></header><div class="les">{x['html']}</div>
<p class="ended" role="status" hidden>{_('You have finished this ' + x['kind'], 'Du är klar med ' + ('projektet' if x['kind'] == 'project' else 'lektionen'))}.</p><p class="next">{_('Next', 'Nästa')}<a href="{nxt[0]}">{E(nxt[1])}</a></p><div class="lfoot">{f'<a class="go" href="{prev[0]}">{_("Back", "Tillbaka")}: {E(prev[1])}</a>' if prev else ''}</div>{note}</article></div>'''
    first = []
    for ln in x['text'].strip().split('\n'):   # the opening text, up to the first table, list or exercise
        if re.match(r'\||~~~|```|- |\d+\. |\? |> |### ', ln): break
        first.append(ln)
    if len(' '.join(first)) < 30: first = [l for l in re.sub(r'^(```|~~~).*?^(```|~~~)$', '', x['text'], flags=re.M | re.S).split('\n') if len(l) > 30 and not re.match(r'\||- |\+ |= |\? |### |\d+\. ', l)][:1]
    desc = re.sub(r'\s+', ' ', re.sub(r'[`*#]|<[^>]+>', '', ' '.join(first) or _(f'{x["title"]}: a lesson with practice in the course', f'{x["title"]}: lektion med övningar i kursen') + ' ' + c['title'])).strip()
    desc = html.unescape(desc)[:155].rsplit(' ', 1)[0] + ' …' if len(desc) > 158 else html.unescape(desc)
    return page(host(k), x['url'], f'{x["title"]} | {c["title"]}{_(" course", ", kurs")}', desc, body, 'courses', f'data-course="{k}" data-id="{x["id"]}"', scripts(x['html']))
def test_page(c, L):
    k = c['key']; deep = L['lessons'][len(L['core'])] if len(L['core']) < len(L['lessons']) else None; bank = json.dumps([{'q': re.sub(r'[`*]', '', q['q']), 'o': [re.sub(r'(?<!\*)[`]|\*\*', '', o) for o in q['o']], 'r': q['r'], 'w': re.sub(r'[`]|\*\*', '', q['w']), 'u': q['u']} for q in L['bank']], ensure_ascii=False).replace('<', '\\u003c')
    nl = c['levels'][L['n']] if L['n'] < 4 else None; nxt = (nl['lessons'][0]['url'], f'{nl["name"]}: {nl["lessons"][0]["title"]}') if nl else (HUB + '/paths', _('Choose your next course', 'Välj din nästa kurs'))
    body = f'''<div class="wrap course learn">{side(c, L, L['test'])}<article class="lessons"><header class="lhead">{crumbs(c, L)}<h1>{_('Test', 'Prov')}: {L['name']}</h1><p class="lead">{_(f'Twelve questions, picked at random from {"the core lessons of " if len(L["core"]) < len(L["lessons"]) else ""}this level. You pass with 80 percent and can try as many times as you like.', f'Tolv frågor som slumpas från {"kärnlektionerna på " if len(L["core"]) < len(L["lessons"]) else ""}nivån. Du klarar provet med 80 procent rätt och får försöka hur många gånger du vill.')}</p></header><div class="test"><div class="sheet"></div><button type="button" class="btn try">{_("Check my answers", "Rätta mina svar")}</button><p class="res" role="status"></p><script type="application/json">{bank}</script></div>{f'<p class="next">{_("Go deeper", "Fördjupa dig")}<a href="{deep["url"]}">{E(deep["mod"])}: {E(deep["title"])}</a></p>' if deep else ''}<p class="next">{_("Next", "Nästa") if not deep else _("Next level", "Nästa nivå")}<a href="{nxt[0]}">{E(nxt[1])}</a></p></article></div>'''
    return page(host(k), '/' + L['test'], f'{_("Test", "Prov")}: {L["name"]} | {c["title"]}{_(" course", ", kurs")}', _(f'Test your knowledge of {c["title"]}, level {L["name"]}. Twelve random questions with explanations.', f'Testa dina kunskaper: {c["title"]}, nivå {L["name"]}. Tolv slumpade frågor med förklaringar.'), body, 'courses', f'data-course="{k}" data-id="{L["tid"]}"', ['edu.js'])

HT = '''Options -Indexes
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteCond %{REQUEST_URI} !^/\\.well-known/
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
RewriteCond %{THE_REQUEST} \\s/(sv/)?index(\\.html)?[\\s?]
RewriteRule ^(sv/)?index(\\.html)?$ /$1 [R=301,L]
RewriteCond %{THE_REQUEST} \\s/(sv/)?([a-z0-9-]+)\\.html[\\s?]
RewriteRule ^((?:sv/)?[a-z0-9-]+)\\.html$ /$1 [R=301,L]
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{DOCUMENT_ROOT}/$1.html -f
RewriteRule ^((?:sv/)?[a-z0-9-]+)/?$ $1.html [L]
ErrorDocument 404 /404.html
AddType text/javascript .js
<IfModule mod_headers.c>
  <FilesMatch "\\.(html|json)$">
    Header set Cache-Control "no-cache"
  </FilesMatch>
  <FilesMatch "\\.(js|css|svg|mp4|webp)$">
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
RAPID = (ROOT / 'site/js/rapid.js').read_text(encoding='utf-8')   # the RAPID interpreter from the robot lab, with the words of the exercises
assert 'i labbet' in RAPID; RAPID = RAPID.replace(' i labbet', ' här').replace(' in the lab', ' here').replace("documentElement.lang !== 'en'", "documentElement.lang === 'sv'")
def write(key, pages):   # pages: {'/sv/loops': html}
    d = DIST / ('edu' if key == 'hub' else key); d.mkdir(parents=True, exist_ok=True); base = HUB if key == 'hub' else host(key)
    for f in ('edu.css', 'shell.js', 'drill.js', *(('cell.js',) if key == 'robotics' else ('plc.js',) if key == 'automation' else ('net.js',) if key == 'network' else ())): shutil.copy(HERE / 'static' / f, d / f)
    (d / 'api.php').write_text("<?php require dirname(__DIR__) . '/edu-account/app.php';\n", encoding='utf-8', newline='\n')   # accounts, see account/app.php
    if key == 'hub':
        for f in ('account.js', 'account.css'): shutil.copy(HERE / 'static' / f, d / f)
    js = (HERE / 'static/edu.js').read_text(encoding='utf-8'); assert js.count('{/*ids*/}') == 1; (d / 'edu.js').write_text(js.replace('{/*ids*/}', json.dumps(IDS)), encoding='utf-8', newline='\n')
    if key == 'automation': import ship; ship.write(d)
    import case
    if key in case.KEYS: case.write(key, d)
    if key == 'robotics': (d / 'rapid.js').write_text(RAPID, encoding='utf-8', newline='\n')
    shutil.copy(ROOT / 'site/css/site.css', d / 'site.css'); (d / 'learn.js').write_text(LEARN, encoding='utf-8', newline='\n'); shutil.copy(ROOT / 'site/images/mark.svg', d / 'mark.svg')
    (d / 'py.js').write_text((HERE / 'static/py.js').read_text(encoding='utf-8').replace("let ready;", f"const HARNESS = {json.dumps((HERE / 'harness.py').read_text(encoding='utf-8'))};\nlet ready;"), encoding='utf-8', newline='\n')
    set_lang('en'); pages['/404'] = re.sub(r'<link rel="alternate"[^>]*>', '', page(base, '/404', 'Page not found | Sidan finns inte', 'This page does not exist. Sidan finns inte.', f'<div class="wrap phead"><h1>This page does not exist</h1><p class="lead">The lesson may have moved. All courses are on the start page.</p><div class="acts"><a class="btn" href="{HUB}/">See all courses</a></div><div lang="sv" style="margin-top:3.5rem"><h2>Sidan finns inte</h2><p class="lead">Lektionen kan ha flyttat. Alla kurser finns på startsidan.</p><div class="acts"><a class="btn" href="{HUB}/sv/">Se alla kurser</a></div></div></div>', '', '', ['edu.js']).replace('<meta name="theme-color"', '<meta name="robots" content="noindex"><meta name="theme-color"').replace('href="/sv/404"', f'href="{HUB}/sv/"'))
    files = {d / (p[1:] + ('index' if p[-1] == '/' else '') + '.html'): h.encode('utf-8') for p, h in pages.items()}
    for p in {f.parent for f in files}: p.mkdir(exist_ok=True)
    def put(f):   # only what has changed: deleting and writing 4000 files takes minutes on Windows
        if not f.is_file() or f.read_bytes() != files[f]: f.write_bytes(files[f])
    with concurrent.futures.ThreadPoolExecutor(8) as pool: list(pool.map(put, files))
    for f in d.rglob('*.html'):
        if f not in files: f.unlink()
    for f in d.glob('_*'): f.unlink()
    (d / '.htaccess').write_text(HT, encoding='utf-8', newline='\n'); (d / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n', encoding='utf-8', newline='\n')
    (d / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{base}{p}</loc></url>' for p in pages if p != '/404') + '</urlset>', encoding='utf-8', newline='\n')

ALL = {'en': {}, 'sv': {}}; set_lang('en')
class Again(Exception): pass
def build(only=None):
    for d in DIST.glob("*/"):
        if d.name not in [*ORDER, 'edu']: shutil.rmtree(d)
    import hub, ship, case, accounts; out = {k: {} for k in [*ORDER, 'hub']}; found = {}; count = {}
    for l in ALL:
        set_lang(l)
        for k in ORDER: C[k] = load(k)
        cases = {k: case.pages(sys.modules[__name__], k) for k in case.KEYS}
        for k, c in C.items():
            for x in ({'/': course_page(c)}, {x['url']: lesson_page(c, x) for x in c['lessons']}, {'/' + L['test']: test_page(c, L) for L in c['levels']}): out[k].update({P(re.sub('^/sv(?=/)', '', p)): h for p, h in x.items()})
        for k, x in cases.items(): assert not set(x) & set(out[k]), (k, 'a case step has the address of a lesson', set(x) & set(out[k])); out[k].update(x)
        ships = ship.pages(sys.modules[__name__]); out['hub'].update({P(p): h for p, h in {**hub.pages(sys.modules[__name__]), **accounts.pages(sys.modules[__name__])}.items()}); out['automation'].update(ships); ship.gather(); count[l] = (len(Lab.py), len(Lab.sh), len(Lab.rap), len(Lab.st), len(Lab.net))
        found[l] = json.dumps([[x['title'], f'{c["title"]}, {LEVELS[x["level"] - 1]}', host(k) + x['url'], ' '.join(sorted(set(re.findall(r'[^\W\d_][\w-]{3,}', re.sub(r'~~~.*?~~~', ' ', x['text'], flags=re.S).lower()))))[:900 if len(x['mod']) == 0 or x in c['levels'][x['level'] - 1]['core'] else 260]] for k, c in C.items() for x in c['lessons']] + ship.search() + case.search(), ensure_ascii=False)
    en, sv = ALL['en'], ALL['sv']
    for k in ORDER:   # the two languages must have the same lessons, so that progress and the language link work
        a, b = ([(x['slug'], x['min'], x['kind'], [(len(q['o']), q['r']) for q in x['qs']]) for x in c[k]['lessons']] for c in (en, sv)); assert a == b, (k, [x[0] for x, y in zip(a, b) if x != y])
    if register(out): raise Again
    accounts.rules(sys.modules[__name__], en, sv)
    for k, p in out.items(): write(k, p)
    for l in found:   # the questions for Today's five: lesson id, number, question, answers, right one, why, address and title of the lesson
        for k in ORDER: (DIST / 'edu' / ('' if l == 'en' else l) / f'review-{k}.json').write_text(json.dumps([[x['id'], i, re.sub(r'[`*]', '', q['q']), [re.sub(r'`|\*\*', '', o) for o in q['o']], q['r'], re.sub(r'`|\*\*', '', q['w']), host(k) + x['url'], x['title']] for x in ALL[l][k]['lessons'] for i, q in enumerate(x['qs'])], ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    for l in found: (DIST / 'edu' / ('' if l == 'en' else l) / 'lessons.json').write_text(found[l], encoding='utf-8')
    return count
if __name__ == '__main__':
    sys.modules['build'] = sys.modules[__name__]; sys.path.insert(0, str(HERE))
    try: n = build()
    except Again: print('new lessons have got a place in content/ids.json, building again'); sys.exit(__import__('subprocess').run([sys.executable, '-X', 'utf8', __file__]).returncode)
    set_lang('en')
    for k, c in C.items(): print(f'{k:14} {len(c["lessons"])} lessons, {hours(c)} h, {sum(len(L["bank"]) for L in c["levels"])} questions')
    for l, (a, b, r, s, w) in n.items(): print(l, a, 'Python tasks,', b, 'terminal tasks,', r, 'robot tasks,', s, 'PLC tasks,', w, 'network tasks')
