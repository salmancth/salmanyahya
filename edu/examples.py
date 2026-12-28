"""Runs the code examples in the Python lessons and compares what print shows with the comment on the same line. python edu/examples.py [file part]"""
import ast, asyncio, contextlib, io, os, pathlib, re, sys, tempfile
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE)); import mix
want = sys.argv[1] if len(sys.argv) > 1 else 'python'; n = bad = 0; home = os.getcwd()
for f in sorted((HERE / 'content/more').glob('python-*.txt')):
    if want not in f.name: continue
    slug = ''; text = mix.expand(f.read_text(encoding='utf-8'), False)
    for m in re.finditer(r'^## (\S+)|^```\n(.*?)^```$', text, re.M | re.S):
        if m[1]: slug = m[1]; continue
        code = m[2]; lines = code.split('\n')
        try: tree = ast.parse(code)
        except SyntaxError: continue   # terminal commands, file contents, output
        if re.search(r'^import (requests|pytest|flask|numpy|pandas|fastapi)|^from (requests|pytest|flask|numpy|pandas|fastapi|pydantic)|# no-run', code, re.M): continue
        os.chdir(tempfile.mkdtemp()); ns = {'__name__': '__main__'}; n += 1
        for st in tree.body:
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf): exec(compile(ast.Module([st], []), 'example', 'exec'), ns)
            except BaseException as e:
                c = lines[st.end_lineno - 1].split('# ', 1)
                if len(c) > 1 and type(e).__name__ in c[1]: continue
                bad += 1; print(f'{f.name} {slug}: line {st.lineno} stops with {type(e).__name__}: {e}'); break
            c = re.search(r'\s# (.*)$', lines[st.end_lineno - 1]); got = buf.getvalue().strip()
            if isinstance(st, ast.Expr) and got and c:
                a, b = (re.sub(r'\s+', ' ', x.strip()) for x in (got, c[1]))
                if not (a == b or b.startswith(a) and not b[len(a):len(a) + 1].isalnum()): bad += 1; print(f'{f.name} {slug}: "{b}" but it prints "{a}"')
os.chdir(home); print(n, 'examples run,', bad, 'to look at')
