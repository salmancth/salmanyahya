"""Case projects: big assignments at made-up companies. Text: content/case/<course>.txt, and <course>-2.txt for the second one (see README). build.py calls pages(b, course) and write(course, folder)."""
import json, pathlib, re, shutil
import mix, ship
HERE = pathlib.Path(__file__).parent; SRC = HERE / 'content/case'; b = None; ALL = {}; FILES = {}
OF = {k: sorted(p.stem for p in SRC.glob('*.txt') if p.stem.split('-')[0] == k) for k in ('it', 'python', 'linux', 'automation', 'robotics', 'cloud', 'cybersecurity', 'network', 'itsm')}   # course: its projects
KEYS = [k for k in OF if OF[k]]; IDS = [i for k in KEYS for i in OF[k]]; course = lambda i: i.split('-')[0]
sv = lambda: b.LG == 'sv'; _ = lambda e, s: s if sv() else e
def refs(): return {m for k in IDS for m in re.findall(r'^ref: (\S+)', (SRC / f'{k}.txt').read_text(encoding='utf-8'), re.M)}

# ---- things a line with @@ puts in
def fits(text, px, room, where): assert len(text) * px <= room, (where, 'text too wide for its box', text, round(len(text) * px), room)
def draw(head, body, where):
    """@@draw width height | what it shows | caption, then: b x y w h [dk] | title | sub, r x y w h | title (an area), t x y [s h] [middle end] | text, l [or ds] | path"""
    size, label, cap = head.split(' | '); w, h = map(int, size.split()); s = ''
    for l in body.strip('\n').split('\n'):
        a, *p = l.split(' | '); op, *a = a.split(); n = [int(x) for x in a if x.lstrip('-').isdigit()]; c = [x for x in a if not x.lstrip('-').isdigit()]
        if op == 'b': t, u = (p + ['', ''])[:2]; fits(t, 9, n[2], where); fits(u, 7.7, n[2] - 6, where); s += ship.B(*n, t, u, c=c[0] if c else 'bx')
        elif op == 'r': s += f'<rect x="{n[0]}" y="{n[1]}" width="{n[2]}" height="{n[3]}" rx="6" class="bx" style="fill:none"/>' + ship.T(n[0] + 16, n[1] + 28, p[0], 'h')
        elif op == 't': s += ship.T(*n, p[0], ' '.join(x for x in c if x in 'sh'), next((x for x in c if x in ('middle', 'end')), ''))
        elif op == 'l': s += ship.W(p[0], ' '.join(c))
        else: raise ValueError((where, l))
    return ship.svg(w, h, s, label, cap)
def docx(title, body):
    parts, t = [], None
    for l in body.strip('\n').split('\n') + ['']:
        if l.startswith('| '): t = (t or []) + [[('' if c.strip() == '.' else c.strip()) for c in l.strip().removeprefix('| ').removesuffix(' |').split(' | ')]]; continue
        if t: assert len({len(r) for r in t}) == 1, t; parts.append(('t', t)); t = None
        if l.startswith('### '): parts.append(('h', l[4:]))
        elif l: parts.append(('p', l))
    return ship.docx(title, parts)
def card(c, f): return f'<a href="/casefiles/{f[0]}" download>{b.E(f[1])}<small>{f[0].rsplit(".", 1)[1].upper()}</small></a>'
def block(c, k, r, body, where):
    if k == 'draw': return draw(r, body, where)
    if k in ('file', 'form'):   # @@file name.csv [show] | what it is: a file to download, with its contents. @@form name | what it is: a Word form
        name, label = r.split(' | '); name, *show = name.split(); stem, ext = (name.rsplit('.', 1) if k == 'file' else (name, 'docx')); full = f'{c["slug"]}-{stem}-{b.LG}.{ext}'; f = (full, label); assert full not in [x[0] for x in c['files']], full
        text = body.strip('\n') + '\n'; FILES.setdefault(course(c['key']), {})[full] = docx(label, body) if k == 'form' else (('\ufeff' if ext == 'csv' else '') + text).encode('utf-8'); c['files'].append(f)
        return (f'<div class="snipw wprog"><pre class="snip" tabindex="0">{b.tint(text.strip())}</pre></div>' if show else '') + f'<div class="dl">{card(c, f)}</div>'
    raise ValueError((where, k))
def body(c, text, where):
    out = ''; n = 0
    for i, part in enumerate(re.split(r'^(@@\w+ .*\n(?:.*\n)*?@@end)$', text, flags=re.M)):
        if i % 2: head, __, rest = part.partition('\n'); k, __, r = head[2:].partition(' '); out += block(c, k, r, rest.rsplit('@@end', 1)[0], where); continue
        if part.strip(): h, __ = b.render(part, f'case/{c["key"]}/{where}', f'{where}-{n}-'); n += 1; out += h
    return out

def load(k):
    raw = (SRC / f'{k}.txt').read_text(encoding='utf-8'); head, rest = raw.split('\n+++ ', 1); c = dict(key=k, id=f'case-{k}', files=[], steps=[], mods=[], ref=[], fact=[]); hero = re.search(r'^@@hero\n(.*?)^@@end$', head, re.M | re.S); assert hero, k
    c['hero'] = f'<svg viewBox="0 0 520 320">{re.sub(r"{{([^¦}]*)¦([^}]*)}}", lambda m: b.E(m[2 if sv() else 1]), hero[1])}</svg>'
    for n, v in re.findall(r'^(\w+): (.+)$', head.replace(hero[0], ''), re.M):
        v = mix.expand(v, sv()); c[n] = c[n] + [v.split(' | ')] if n in ('ref', 'fact') else v
    for blk in re.split(r'^(?=## |\+\+\+ )', mix.expand('+++ ' + rest.strip('\n'), sv()), flags=re.M):
        if not blk.strip(): continue
        h, __, t = blk.partition('\n')
        if h.startswith('+++ '): c['mods'].append((h[4:], t.strip().removeprefix(': '))); continue
        slug, title, m = [s.strip() for s in h[3:].split('|')]; c['steps'].append(dict(slug=slug, title=title, min=m, mod=c['mods'][-1][0], text=t, id=b.ident(slug), url=b.P('/' + slug)))
    for x in c['steps']: x['html'] = body(c, x['text'], x['slug'])
    ids = [x['id'] for x in c['steps']]; assert len(ids) == len(set(ids)), (k, 'two steps share an id'); return c

# ---- pages
def bar(c): n = len(c['steps']); return f'<div class="pbar" data-bar="{c["id"]}" data-ids="{".".join(x["id"] for x in c["steps"])}"><b><i></i></b><span data-zero="{n} {_("steps", "steg")}">{n} {_("steps", "steg")}</span></div>'
def tiles(ids, names=False): return f'<ul class="cases{"" if names else " few"}">' + ''.join(f'<li><a href="{b.host(course(i))}{b.P("/" + c["slug"])}"><span class="hero" aria-hidden="true">{c["hero"]}</span>{f"<small>{b.E(b.C[course(i)]['title'])}</small>" if names else ""}<h3>{b.soft(c["name"])}</h3><p>{b.inline(c["tile"])}</p>{bar(c)}</a></li>' for i in ids for c in [ALL[(b.LG, i)]]) + '</ul>'
def teaser(build, k):   # for the course page
    global b; b = build
    if k not in KEYS: return ''
    if len(OF[k]) > 1: return f'<section class="sec wrap"><h2 class="sub">{_("Big projects from real life", "Stora projekt som på riktigt")}</h2><p class="lead">{_("A company calls and you take the job, from the first meeting to the handover.", "Ett företag ringer och du tar jobbet, från första mötet till överlämningen.")}</p>{tiles(OF[k])}</section>'
    c = ALL[(b.LG, OF[k][0])]; u = b.host(k) + b.P('/' + c['slug'])
    return f'<section class="wrap shipad"><div><h2 class="sub">{_("Big project", "Stort projekt")}: {b.soft(c["name"])}</h2><p class="lead">{b.inline(c["short"])}</p><div class="acts"><a class="btn" href="{u}">{_("Go to the project", "Till projektet")}</a></div></div><div class="hero" aria-hidden="true">{c["hero"]}</div></section>'
def grid(build):   # for the home page
    global b; b = build
    return f'<section class="sec wrap"><h2 class="sub">{_("Big projects from real life", "Stora projekt som på riktigt")}</h2><p class="lead">{_("A company calls and you take the job, from the first meeting to the handover. The companies are made up, the work is what you meet in real life.", "Ett företag ringer och du tar jobbet, från första mötet till överlämningen. Företagen är påhittade, arbetet är sådant du möter på riktigt.")}</p>' + tiles(IDS, True) + '</section>'
def search():
    return [[x['title'], c['name'], b.host(course(k)) + x['url'], ' '.join(sorted(set(re.findall(r'[^\W\d_][\w-]{3,}', re.sub(r'~~~.*?~~~|^@@.*?^@@end$', ' ', x['text'], flags=re.S | re.M).lower()))))[:900]] for k in IDS for c in [ALL[(b.LG, k)]] for x in c['steps']]
def pages(build, k):   # every project of a course
    out = {}
    for i in OF[k]: new = one(build, k, i); assert not set(new) & set(out), (i, set(new) & set(out)); out.update(new)
    return out
def one(build, k, i):
    global b; b = ship.b = build; c = ALL[(b.LG, i)] = load(i); X = c['steps']; host = b.host(k); css = f'<link rel="stylesheet" href="/case.css?v={b.VER}">'; home = b.P('/' + c['slug']); E = b.E; title = b.C[k]['title'] if k in b.C else k; key = c['id']
    note = f'<p class="casenote">{b.inline(c["note"])}</p>'; lst = json.dumps([[x['id'], x['url'], x['title']] for x in X])
    li = lambda x: f'<li><a href="{x["url"]}" data-done="{key}:{x["id"]}"><span class="tick" aria-hidden="true"></span><span class="nm">{b.soft(x["title"])}</span><span class="mn">{x["min"]} min</span><span class="sr"></span></a></li>'
    lv = ''.join(f'<section class="lvl" id="phase-{i + 1}"><div class="lvl-h"><h2>{E(m)}</h2><p>{b.inline(g)}</p></div><div><ol class="rows">{"".join(li(x) for x in X if x["mod"] == m)}</ol></div></section>' for i, (m, g) in enumerate(c['mods']))
    facts = ''.join(f'<div><dt>{E(t)}</dt><dd>{E(n)}</dd></div>' for n, t in c['fact'])
    main = f'''{css}<header class="wrap chead"><div><nav class="crumb" aria-label="{_("Where you are", "Du är här")}"><a href="{b.HUB}/">{_("Education", "Utbildning")}</a><a href="/">{E(title)}</a></nav><h1>{b.soft(c["name"])}</h1><p class="lead">{b.inline(c["lead"])}</p><div class="acts"><a class="btn" href="{X[0]["url"]}" data-resume="{key}" data-list="{b.A(lst)}">{_("Take the job", "Ta jobbet")}</a></div>{bar(c)}<p class="keepit"><button type="button" class="logb" data-log="{key}" data-steps="{b.A(json.dumps([[x["id"], x["title"]] for x in X]))}" data-name="{b.A(c["name"])}" hidden>{_("Download my logbook", "Ladda ner min loggbok")}</button></p></div><div class="can"><h2>{_("After the project you can", "Efter projektet kan du")}</h2><ul class="li">{"".join(f"<li>{b.inline(x.strip())}</li>" for x in c["can"].split(";"))}</ul><p><b>{_("You need:", "Du behöver:")}</b> {b.inline(c["need"])}</p></div></header>
<section class="wrap ctop"><div class="hero" role="img" aria-label="{b.A(c["art"])}">{c["hero"]}</div><div><dl class="facts">{facts}</dl>{note}</div></section>
<div class="wrap lvls">{lv}</div>
<section class="sec wrap"><h2 class="sub">{_("Files to work with", "Filer att arbeta med")}</h2><div class="dl">{"".join(card(c, f) for f in c["files"])}</div></section>
<section class="sec wrap"><h2 class="sub">{_("Read more", "Läs mer")}</h2><p>{_("Read the original before you use a rule in a real project. Rules and versions change.", "Läs originalet innan du använder en regel i ett riktigt projekt. Regler och versioner ändras.")}</p><ul class="refs">{"".join(f'<li><a href="{u}" rel="noopener" lang="{"sv" if ".se/" in u and "/en/" not in u else "en"}">{E(t)}</a><span>{E(w)}</span></li>' for u, t, w in c["ref"])}</ul></section>'''
    P_ = lambda path, t, d, h, sc, data=f'data-course="{key}"': b.page(host, path, t, d, h, 'courses', data, sc)
    out = {home: P_(home, c['title'], c['desc'], main, ['edu.js'])}; name = c['tag']
    for i, x in enumerate(X):
        side = f'<nav class="toc" aria-label="{_("Steps in the project", "Stegen i projektet")}"><ol>' + ''.join(f'<li class="tmo">{E(m)}</li>' + ''.join(f'<li><a href="{y["url"]}" data-done="{key}:{y["id"]}"{" aria-current=page" if y is x else ""}>{E(y["title"])}<span class="sr"></span></a></li>' for y in X if y['mod'] == m) for m, g in c['mods']) + '</ol></nav>'
        prev = X[i - 1] if i else None; nxt = (X[i + 1]['url'], X[i + 1]['title']) if i + 1 < len(X) else (home, _('The whole project and all files', 'Hela projektet och alla filer'))
        h = f'''{css}<div class="wrap course learn">{side}<article class="lessons"><header class="lhead"><nav class="crumb" aria-label="{_("Where you are", "Du är här")}"><a href="{b.HUB}/">{_("Education", "Utbildning")}</a><a href="/">{E(title)}</a><a href="{home}">{E(name)}</a></nav><h1>{b.soft(x["title"])}</h1><p class="muted">{_("Step", "Steg")} {i + 1} {_("of", "av")} {len(X)}. {_("About", "Ungefär")} {x["min"]} {_("minutes", "minuter")}.</p></header><div class="les">{x["html"]}</div>
<p class="ended" role="status" hidden>{_("You have finished this step", "Du är klar med steget")}.</p><p class="next">{_("Next", "Nästa")}<a href="{nxt[0]}">{E(nxt[1])}</a></p><div class="lfoot">{f'<a class="go" href="{prev["url"]}">{_("Back", "Tillbaka")}: {E(prev["title"])}</a>' if prev else ''}</div><p class="muted tm">{b.inline(c["note"])}</p></article></div>'''
        first = next(l for l in x['text'].split('\n') if l and l[0] not in '@|#>-~?'); d = re.sub(r'[`*]|\[|\]\([^)]*\)', '', first); d = d[:155].rsplit(' ', 1)[0] + ' …' if len(d) > 158 else d
        assert x['url'] not in out, x['url']; out[x['url']] = P_(x['url'], f'{x["title"]} | {name}', d, h, b.scripts(x['html']), f'data-course="{key}" data-id="{x["id"]}"')
    return out
def write(k, d):
    f = d / 'casefiles'; f.mkdir(exist_ok=True)
    for n, x in FILES[k].items():
        if not (f / n).is_file() or (f / n).read_bytes() != x: (f / n).write_bytes(x)
    for n in f.iterdir():
        if n.name not in FILES[k]: n.unlink()
    shutil.copy(HERE / 'static/case.css', d / 'case.css')
