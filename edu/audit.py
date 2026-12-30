"""Checks the built pages: links, anchors, ids, titles, descriptions, headings. python edu/audit.py"""
import pathlib, re, collections, html, functools, concurrent.futures
D = pathlib.Path(__file__).parent / 'dist'; bad = 0; T = collections.Counter(); main = set()
P = {}
files = list(D.rglob('*.html'))
with concurrent.futures.ThreadPoolExecutor(8) as pool: texts = list(pool.map(lambda f: f.read_text(encoding='utf-8'), files))
for f, t in zip(files, texts):
    q = f.relative_to(D).parts; P[(q[0], '/' + '/'.join(q[1:-1] + ('' if f.stem == 'index' else f.stem,)))] = t
SRC = {l.split(' | ')[0].strip() for l in open(pathlib.Path(__file__).parent / 'content/ship/references.txt', encoding='utf-8')} | {f'https://www.youtube.com/watch?v={i}' for i in __import__('ship').YT} | __import__('case').refs() | {'https://www.imy.se/', 'https://norddelta.academy/'}   # sources of the ship project and the case projects
def other(p): return (p[3:] if p.startswith('/sv/') else '/sv' + p)
def say(*a):
    global bad; bad += 1; print(*a)
@functools.cache
def look(h, u):
    """What is wrong with a link on address h. Remembered, since hundreds of pages have the same menu."""
    u = html.unescape(u); m = re.match(r'https://(?:(\w+)\.)?edu\.salmanyahya\.com(/[^#?]*)(?:#(.*))?$', u) or re.match(r'()(/[^#?]*)(?:\?[^#]*)?(?:#(.*))?$', u)
    if m:
        hh = m[1] or ('edu' if u.startswith('http') else h); pp = m[2]
        if re.search(r'\.\w+$', pp): return '' if (D / hh / pp[1:]).is_file() else 'missing file'
        if (hh, pp) not in P: return 'broken link'
        return 'missing anchor' if m[3] and f'id="{m[3]}"' not in P[(hh, pp)] else ''
    if u.startswith('https://salmanyahya.com'): main.add(u.split('#')[0]); return ''
    return '' if re.match(r'#|https://fonts', u) or u in SRC else 'other link'
for (h, p), t in P.items():
    body = re.sub(r'<script.*?</script>', '', t, flags=re.S); ids = re.findall(r'\sid="([^"]+)"', body); d = [i for i, n in collections.Counter(ids).items() if n > 1]
    if d: say(h, p, 'double id', d)
    if body.count('<h1') != 1: say(h, p, 'h1', body.count('<h1'))
    title = re.search('<title>(.*?)</title>', t)[1]; T[title] += p != '/404'; desc = html.unescape(re.search('name="description" content="(.*?)"', t)[1])
    if not 20 < len(desc) < 175 or '|' in desc: say(h, p, 'description', len(desc), desc)
    if len(title) > 75: say(h, p, 'long title', title)
    sv = p.startswith('/sv/')
    if p != '/404':
        if f'<html lang="{"sv" if sv else "en"}"' not in t: say(h, p, 'wrong language')
        if (h, other(p)) not in P: say(h, p, 'no page in the other language')
        base = f'https://{"" if h == "edu" else h + "."}edu.salmanyahya.com'; q = p[3:] if sv else p
        if f'rel="canonical" href="{base}{p}"' not in t: say(h, p, 'canonical')
        for l, x in (('en', q), ('sv', '/sv' + q)):
            if f'hreflang="{l}" href="{base}{x}"' not in t: say(h, p, 'hreflang', l)
        links = [u for u in re.findall(r'<a [^>]*href="([^"]+)"', body)]
        n = sum(bool(re.match(r'(https://(\w+\.)?edu\.salmanyahya\.com)?/(?!sv/)', u)) and not re.search(r'\.\w+$', u) for u in links)
        if sv and n > 1: say(h, p, 'links to English', n)
    for u in set(re.findall(r'href="([^"]+)"', body)):
        r = look(h, u)
        if r: say(h, p, r, u)
    if re.search(r'\*\*\S|~~~|\{x\[', re.sub(r'<(pre|textarea|code).*?</\1>|data-\w+="[^"]*"', '', body, flags=re.S)): say(h, p, 'leftover markup')
    if re.search(r'(?<![\w.+-])[\w.+-]+@(?!example|ns1)[\w-]+\.\w+', body) and 'evil.test' not in body: say(h, p, 'e-mail?', re.search(r'[\w.+-]+@[\w-]+\.\w+', body)[0])
for t, n in T.items():
    if n > 1: say('same title', n, t)
print(len(P), 'pages,', bad, 'remarks'); print(len(main), 'links to the main site:', *sorted(main))
