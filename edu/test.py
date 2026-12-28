"""Runs every exercise: the solution must pass, and the starting code must not. python edu/test.py [sv] [course ...]"""
import asyncio, json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE)); import build, harness
args = sys.argv[1:]; lang = 'sv' if 'sv' in args else 'en'; build.set_lang(lang)
for k in [a for a in args if a != 'sv'] or build.ORDER: build.C[k] = build.load(k)
bad = 0; cwd = pathlib.Path.cwd()
import os
for where, d in build.Lab.py:
    go = lambda s: asyncio.run(harness.lab_run(s, d.get('check', ''), lang))
    if 'check' in d:
        a, b = go(d['solution']), go(d['start'])
        if a['ok'] is not True: bad += 1; print('SOLUTION FAILS', where, a)
        if 'KeyError' in (b['msg'] or '') or 'IndexError' in (b['msg'] or ''): print('unclear message', where, b['msg'])
        if b['ok'] is True: bad += 1; print('START ALREADY PASSES', where)
    else:
        a = go(d['start'])
        if a['error']: bad += 1; print('EXAMPLE FAILS', where, a)
os.chdir(cwd)
js = '''const {Shell}=require(process.argv[2]);let bad=0;for(const [w,d,x] of JSON.parse(require('fs').readFileSync(0,'utf8'))){const mk=()=>{const s=new Shell({files:d.files,cmds:d.cmds.map(c=>({...c,rx:RegExp(c.rx),after:c.after&&RegExp(c.after)}))});if(d.cwd)s.cwd=d.cwd;return s};let s=mk();d.goals.forEach(g=>{if(s.met(g)){bad++;console.log('GOAL MET FROM START',w,g)}});let log='';const met=d.goals.map(()=>false);for(const l of x.split('\\n').filter(l=>l.trim()&&!l.startsWith('#'))){const r=s.run(l);log+='$ '+l+'\\n'+(r.out||'')+(r.err||'');d.goals.forEach((g,i)=>{if(s.met(g))met[i]=true})}d.goals.forEach((g,i)=>{if(!met[i]){bad++;console.log('GOAL NOT MET',w,'|',g,'\\n'+log)}})}process.exit(bad?1:0)'''
f = pathlib.Path(tempfile.mkdtemp()) / 't.js'; f.write_text(js, encoding='utf-8')
r = subprocess.run(['node', str(f), str(HERE / 'static/shell.js')], input=json.dumps(build.Lab.sh), capture_output=True, text=True, encoding='utf-8'); print(r.stdout, r.stderr[-1500:])
print(len(build.Lab.py), 'Python tasks,', len(build.Lab.sh), 'terminal tasks,', bad, 'Python problems, terminal', 'ok' if r.returncode == 0 else 'PROBLEMS'); sys.exit(bool(bad or r.returncode))
