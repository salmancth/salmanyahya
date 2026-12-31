"""Runs every exercise: the solution must pass, and the starting code must not. python edu/test.py [sv] [only:text in the address] [ship] [case or case:linux] [course ...]"""
import asyncio, json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE)); import build, harness; print = __import__('functools').partial(print, flush=True)
import os; from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
def one(job):   # runs in its own process, a few at the same time
    where, d, lang = job; cwd = os.getcwd(); say = []
    go = lambda s: asyncio.run(harness.lab_run(s, d.get('check', ''), lang))
    if 'check' in d:
        a, b = go(d['solution']), go(d['start'])
        if a['ok'] is not True: say.append(('SOLUTION FAILS', where, a))
        if 'KeyError' in (b['msg'] or '') or 'IndexError' in (b['msg'] or ''): say.append(('note: unclear message', where, b['msg']))
        if b['ok'] is True: say.append(('START ALREADY PASSES', where))
    else:
        a = go(d['start'])
        if a['error']: say.append(('EXAMPLE FAILS', where, a))
    os.chdir(cwd); return say
js = '''const {Shell}=require(process.argv[2]);let bad=0;for(const [w,d,x] of JSON.parse(require('fs').readFileSync(0,'utf8'))){const mk=()=>{const s=new Shell({files:d.files,cmds:d.cmds.map(c=>({...c,rx:RegExp(c.rx),after:c.after&&RegExp(c.after)}))});if(d.cwd)s.cwd=d.cwd;return s};let s=mk();d.goals.forEach(g=>{if(s.met(g)){bad++;console.log('GOAL MET FROM START',w,g)}});let log='';const met=d.goals.map(()=>false);for(const l of x.split('\\n').filter(l=>l.trim()&&!l.startsWith('#'))){const r=s.run(l);log+='$ '+l+'\\n'+(r.out||'')+(r.err||'');d.goals.forEach((g,i)=>{if(s.met(g))met[i]=true})}d.goals.forEach((g,i)=>{if(!met[i]){bad++;console.log('GOAL NOT MET',w,'|',g,'\\n'+log)}})}process.exit(bad?1:0)'''
rap = '''require(process.argv[2]);require(process.argv[3]);let bad=0;for(const [w,s,b,x] of JSON.parse(require('fs').readFileSync(0,'utf8'))){const go=c=>{const r=Cell.run(c,s);return [r,s.goals.filter(g=>!Cell.met(g,r,c))]};const [r,no]=go(x);if(r.error||no.length){bad++;console.log('ROBOT SOLUTION FAILS',w,r.line,r.error,no,'time',r.time.toFixed(2),JSON.stringify(r.boxes),r.said,r.frames[r.frames.length-1].p)}const [q,n2]=go(b);if(!n2.length&&!q.error){bad++;console.log('ROBOT START ALREADY PASSES',w)}}process.exit(bad?1:0)'''
net = '''const Net=require(process.argv[2]);let bad=0;for(const [w,s,x] of JSON.parse(require('fs').readFileSync(0,'utf8'))){try{const n=new Net(s);if(s.goals.every(g=>n.met(g))){bad++;console.log('NETWORK GOALS MET FROM START',w)}const log=Net.play(n,x),no=s.goals.filter(g=>!n.met(g));if(no.length||(log.includes('!!! ')&&!s.goals.some(g=>g.startsWith('tried')))){bad++;console.log('NETWORK SOLUTION FAILS',w,no,'\\n'+(process.env.LOG?log:(log.match(/^!!! .*/gm)||[]).join('\\n')))}}catch(e){bad++;console.log('NETWORK TASK BROKEN',w,e.stack.slice(0,300))}}process.exit(bad?1:0)'''
plc = '''require(process.argv[2]);let bad=0;for(const [w,s,b,x] of JSON.parse(require('fs').readFileSync(0,'utf8'))){try{const r=Plc.run(x,s);if(r.error||r.ok.includes(false)){bad++;console.log('PLC SOLUTION FAILS',w,r.line||'',r.error||'',r.ok,r.why)}const q=Plc.run(b,s);if(!q.error&&!q.ok.includes(false)){bad++;console.log('PLC START ALREADY PASSES',w)}}catch(e){bad++;console.log('PLC TASK BROKEN',w,e.message)}}process.exit(bad?1:0)'''
def main():
    args = [a for a in sys.argv[1:] if not a.startswith('only:')]; only = ''.join(a[5:] for a in sys.argv[1:] if a.startswith('only:')); lang = 'sv' if 'sv' in args else 'en'; build.set_lang(lang)
    for k in [a for a in args if a not in ('sv', 'ship') and not a.startswith('case')] or ([] if set(args) - {'sv'} else build.ORDER): build.C[k] = build.load(k)
    if 'ship' in args or not [a for a in args if a != 'sv']: import ship; ship.pages(build)
    import case
    for k in case.KEYS:
        if 'case' in args or f'case:{k}' in args or not [a for a in args if a != 'sv']: case.pages(build, k)
    if only:   # only:shift- runs the lessons whose place has this text in it
        for x in (build.Lab.py, build.Lab.sh, build.Lab.rap, build.Lab.st, build.Lab.net): x[:] = [j for j in x if only in j[0]]
    d = pathlib.Path(tempfile.mkdtemp()); st = HERE / 'static'; bad = 0
    def node(name, code, files, jobs):   # the simulators, at the same time as the Python tasks
        f = d / name; f.write_text(code, encoding='utf-8'); return subprocess.run(['node', str(f), *map(str, files)], input=json.dumps(jobs), capture_output=True, text=True, encoding='utf-8')
    with ProcessPoolExecutor(min(6, max(3, (os.cpu_count() or 4) // 2 - 1))) as pool, ThreadPoolExecutor(4) as sims:
        runs = [sims.submit(node, 't.js', js, [st / 'shell.js'], build.Lab.sh), sims.submit(node, 'r.js', rap, [HERE.parent / 'site/js/rapid.js', st / 'cell.js'], build.Lab.rap), sims.submit(node, 'p.js', plc, [st / 'plc.js'], build.Lab.st), sims.submit(node, 'n.js', net, [st / 'net.js'], build.Lab.net)]
        for say in pool.map(one, [(w, x, lang) for w, x in build.Lab.py], chunksize=3):
            for x in say: print(*x); bad += not x[0].startswith('note')
        r, r2, r3, r4 = [x.result() for x in runs]
    for x in (r, r2, r3, r4): print(x.stdout, x.stderr[-1500:])
    bad += r2.returncode + r3.returncode + r4.returncode
    print(len(build.Lab.net), 'network tasks', 'ok.' if not r4.returncode else 'PROBLEMS.', len(build.Lab.st), 'PLC tasks', 'ok.' if not r3.returncode else 'PROBLEMS.', len(build.Lab.rap), 'robot tasks', 'ok.' if not r2.returncode else 'PROBLEMS.', len(build.Lab.py), 'Python tasks,', len(build.Lab.sh), 'terminal tasks,', bad, 'Python problems, terminal', 'ok' if r.returncode == 0 else 'PROBLEMS'); sys.exit(bool(bad or r.returncode))
if __name__ == '__main__': main()
