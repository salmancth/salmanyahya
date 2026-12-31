"""The network exercises: ~~~net text. A drawing of routers, switches and computers, and one command line for each (static/net.js).
@router R1 x y · @switch S1 x y · @pc PC1 x y [ip=A/24 gw=A ip6= gw6= dhcp auto6 ns=A serve=80,443 as=server|phone|printer|ap|cloud]   place in squares, decimals are allowed
@link R1 g0/0/0 S1 g1/0/1 [cut]   a computer has no port name: @link PC1 S1 g1/0/2
@conf R1   then configuration lines that are there from the start · @err S1 g1/0/3   a port that has shut itself down · @count S1 g1/0/3 crc=9 late=2 half speed=100
@dns name address · @cmd R1 regular expression   then the answer · @goal text :: rule (see met() in net.js) · @solution   then [R1] and the lines that are typed there. [R1 conf] adds enable, configure terminal and end"""
import json, re
SIZE = (150, 112)
SHAPE = {
 'router': '<ellipse cx="0" cy="0" rx="30" ry="19"/><path d="M-15-6h11l-4-4M-4-6l-4 4M15 6H4l4-4M4 6l4 4"/>',
 'switch': '<rect x="-32" y="-17" width="64" height="34" rx="3"/><path d="M-20-6h17l-4-4M-3-6l-4 4M20 6H3l4-4M3 6l4 4"/>',
 'pc': '<rect x="-23" y="-18" width="46" height="29" rx="3"/><path d="M-12 18h24M0 11v7"/>',
 'server': '<rect x="-17" y="-20" width="34" height="40" rx="3"/><path d="M-10-10h20M-10 0h20M6 11h4"/>',
 'phone': '<rect x="-18" y="-18" width="36" height="36" rx="4"/><path d="M-11-11h22v9h-22zM-9 6h2M-1 6h2M7 6h2M-9 12h2M-1 12h2M7 12h2"/>',
 'printer': '<path d="M-22-6h44v18h-44zM-13-6v-13h26v13M-13 5h26v14h-26z"/>',
 'ap': '<path d="M-22 6h44v11h-44zM0 6v-8M-10-6a14 14 0 0 1 20 0M-17-13a24 24 0 0 1 34 0"/>',
 'cloud': '<path d="M-18 14a11 11 0 0 1 0-22 15 15 0 0 1 28-4 12 12 0 0 1 8 26z"/>'}
def port(p): return re.sub(r'^gi?(?=\d)', 'Gi', p, flags=re.I)
def parse(body, where):
    d = {'dev': [], 'links': [], 'conf': [], 'dns': [], 'cmds': [], 'goals': [], 'counts': [], 'err': []}; pos = {}; goals = []; ex = []; cur = None
    for ln in body.split('\n'):
        if not ln.startswith('@'):
            if cur is None: assert not ln.strip(), (where, ln)
            else: cur.append(ln)
            continue
        w, __, r = ln[1:].partition(' '); p = r.split(); cur = None
        if w in ('router', 'switch', 'pc'):
            pos[p[0]] = (float(p[1]), float(p[2])); x = {'name': p[0], 'type': w}
            for o in p[3:]: k, __, v = o.partition('='); assert k in ('ip', 'gw', 'ip6', 'gw6', 'dhcp', 'auto6', 'ns', 'serve', 'as', 'tag'), (where, o); x[k] = [int(q) for q in v.split(',')] if k == 'serve' else v or True
            d['dev'].append(x)
        elif w == 'link':
            t = {x['name']: x['type'] for x in d['dev']}; l = []; i = 0
            for __ in 'ab': l.append(p[i]); l.append('Eth0' if t[p[i]] == 'pc' else port(p[i + 1])); i += 1 if t[p[i]] == 'pc' else 2
            d['links'].append(l + p[i:])
        elif w == 'conf': cur = []; d['conf'].append((p[0], cur))
        elif w == 'dns': d['dns'].append(p)
        elif w == 'err': d['err'].append([p[0], port(p[1])])
        elif w == 'count': d['counts'].append([p[0], port(p[1]), {k: (int(v) if v.isdigit() else v) if v else 1 for k, __, v in (o.partition('=') for o in p[2:])}])
        elif w == 'cmd': n, __, rx = r.partition(' '); c = {'dev': n, 'rx': '^' + rx + '$', 'out': []}; cur = c['out']; d['cmds'].append(c)
        elif w == 'goal': t, g = r.rsplit(' :: ', 1); goals.append(t); d['goals'].append(g)
        elif w == 'solution': cur = ex
        else: raise ValueError((where, ln))
    d['conf'] = [[n, '\n'.join(l).strip('\n')] for n, l in d['conf']]
    for c in d['cmds']: c['out'] = '\n'.join(c['out']).strip('\n') + '\n'
    out = []; end = False
    for l in ex:
        m = re.match(r'\[(\S+)( conf)?\]$', l)
        if m or not l.strip():
            if end: out.append('end'); end = False
            if m: out += ([''] if out else []) + [f'[{m[1]}]'] + (['enable', 'configure terminal'] if m[2] else []); end = bool(m[2])
        else: out.append(l)
    if end: out.append('end')
    return {k: v for k, v in d.items() if v}, pos, goals, '\n'.join(out)
def draw(b, d, pos):
    W, H = SIZE; xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]; x0, y0 = min(xs), min(ys); at = {n: ((x - x0) * W + 75, (y - y0) * H + 34) for n, (x, y) in pos.items()}; w = (max(xs) - x0) * W + 150; h = (max(ys) - y0) * H + 94; s = ''; t = ''; pairs = {}; say = []
    for l in d.get('links', []): pairs.setdefault(tuple(sorted((l[0], l[2]))), []).append(l)
    for (n, __), ls in pairs.items():
        for i, l in enumerate(ls):
            (ax, ay), (bx, by) = at[l[0]], at[l[2]]; L = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5; ux, uy = (bx - ax) / L, (by - ay) / L; o = (i - (len(ls) - 1) / 2) * 20 * (1 if l[0] == n else -1); ox, oy = -uy * o, ux * o; s += f'<path class="cab" d="M{ax + ox:.0f} {ay + oy:.0f}L{bx + ox:.0f} {by + oy:.0f}"/>'; say.append(f'{l[0]}–{l[2]}')
            for (x, y), p, k, m in (((ax, ay), l[1], 1, l[0]), ((bx, by), l[3], -1, l[2])):
                if p == 'Eth0': continue
                e = min(1 / max(abs(ux) / 37, 1e-6), 1 / max(abs(uy) / (20 if uy * k < 0 else 38), 1e-6)); r = e + (17 if abs(ux) > .8 else 11); r = min(r, L * .42); lx = x + ox + ux * k * r; ly = y + oy + uy * k * r + 4; t += f'<text class="pt" x="{lx:.0f}" y="{ly:.0f}">{p.removeprefix("Gi")}</text>'
    for x in d['dev']:
        cx, cy = at[x['name']]; sub = x.get('ip') or x.get('ip6') or ('DHCP' if x.get('dhcp') else b._('address by itself', 'adress av sig själv') if x.get('auto6') else ''); s += f'<g class="dev" data-dev="{x["name"]}" transform="translate({cx:.0f} {cy:.0f})">{SHAPE[x.get("as") or x["type"]]}<text y="35">{x["name"]}</text>' + (f'<text class="ad" y="50">{sub}</text>' if sub else '') + '</g>'
    label = b._('Network drawing', 'Nätritning') + ': ' + ', '.join(say)
    return f'<div class="topo" tabindex="0"><svg viewBox="0 0 {w:.0f} {h:.0f}" style="max-width:{w * 1.15:.0f}px;min-width:{w * .72:.0f}px" role="img" aria-label="{b.A(label)}">{s}{t}</svg></div>'
def exercise(b, arg, body, where, cid):
    d, pos, goals, ex = parse(body, where); assert goals and ex, where; b.Lab.net.append((where, d, ex)); _ = b._
    devs = ''.join(f'<button type="button" data-dev="{x["name"]}" aria-pressed="{"false" if i else "true"}">{x["name"]}</button>' for i, x in enumerate(d['dev'])); gs = ''.join(f'<li>{b.inline(g)}<span class="sr"></span></li>' for g in goals)
    return f'<div class="prac shl net tty" data-need data-set="{b.A(json.dumps(d))}"><h3>{_("Practice in the network lab", "Öva i nätlabbet")}</h3><p>{b.inline(arg)}</p>{draw(b, d, pos)}<ul class="goals">{gs}</ul><div class="devs" role="group" aria-label="{_("Choose a device", "Välj en enhet")}">{devs}</div><div class="scr" role="log" tabindex="0" aria-label="{_("Terminal output", "Terminalens utskrift")}"></div><form><label for="{cid}" class="ps"></label><input id="{cid}" type="text" aria-label="{_("Command", "Kommando")}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send"><button type="submit">{_("Run", "Kör")}</button></form><button type="button" class="zero">{_("Start over", "Börja om")}</button>{b.sol(ex)}</div>'
