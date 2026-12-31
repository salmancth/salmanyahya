"""Lessons written once for both languages. content/more/<course>-<level>-<nn>.txt holds modules that build.py adds after the core lessons of a level.
English and Swedish stand on the same line with ¦ between them, or inside a line as {{English¦Svenska}}. A line without ¦ is the same in both languages.
Everything else is the format of content/*.md. Minutes may be left out (10). In sort exercises the group may be given by its number: thing = 2"""
import pathlib, re
HERE = pathlib.Path(__file__).parent
PRE = re.compile(r'(\? |=== |(?:title|short|intro|need|outcomes): |[-+=] |> |### |\d+\. |\+\+\+ |~~~\w+ |@goal |)')
def line(l, sv, kind):
    l = re.sub(r'\{\{([^¦{}]*)¦([^{}]*?)\}\}', lambda m: m[2 if sv else 1], l)
    if ' ¦ ' not in l: return l
    tail = ''; pre = ''
    if m := re.match(r'((?:##|#!) \S+ \| )(.*?)( \| \d+)?$', l): pre, l, tail = m[1], m[2], m[3] or ''
    elif kind in ('sort', 'calc', 'fill') and not l.startswith('~~~') and (m := re.match(r'(.*)( = .*)$', l)): l, tail = m[1], m[2]
    elif l.startswith('@goal ') and (m := re.match(r'(.*)( :: .*)$', l)): l, tail = m[1], m[2]
    elif kind == 'st' and l.startswith('@') and (m := re.match(r'(@\S+ .*? \| )(.*)$', l)): pre, l = m[1], m[2]
    elif kind == 'st' and (m := re.match(r'(.*?// )(.*)$', l)): pre, l = m[1], m[2]
    elif kind == 'rap' and (m := re.match(r'(.*?! )(.*)$', l)): pre, l = m[1], m[2]
    elif kind in ('py', 'code') and (m := re.match(r'(.*?# )(.*)$', l)): pre, l = m[1], m[2]
    elif kind == 'net' and l.startswith('@goal '): pass
    if not pre: pre = PRE.match(l)[1] if kind != 'code' else ''; l = l[len(pre):]
    a = l.split(' ¦ '); assert len(a) == 2, ('one ¦ per line', l); b = a[sv]
    if sv and pre and b.startswith(pre): b = b[len(pre):]
    return pre + b + tail
def expand(text, sv):
    out, kind = [], ''
    for l in text.split('\n'):
        if l.startswith('```'): kind = '' if kind else 'code'; out.append(l); continue
        if l == '~~~': kind = ''; out.append(l); continue
        x = line(l, sv, kind)
        if l.startswith('~~~'): kind = l[3:].split(' ')[0]
        if x.startswith('## ') and x.count('|') == 1: x += ' | 10'
        out.append(x)
    r = '\n'.join(out); assert '¦' not in r, re.findall('.*¦.*', r)[:3]; return r
def more(course, level, sv): return '\n'.join(expand(f.read_text(encoding='utf-8').strip('\n'), sv) for f in sorted((HERE / 'content/more').glob(f'{course}-{level}-*.txt')))
