(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], B = document.body.dataset, el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
  const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} } };

  /* menu */
  const burger = $('.burger'), nav = $('.nav'), menu = o => { nav.classList.toggle('open', o); burger.setAttribute('aria-expanded', o); burger.textContent = o ? 'Close' : 'Menu'; document.body.style.overflow = o ? 'hidden' : ''; };
  burger.addEventListener('click', () => menu(!nav.classList.contains('open'))); addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { menu(false); burger.focus(); } }); matchMedia('(min-width:900px)').addEventListener('change', () => menu(false));

  /* progress: one small cookie per course, shared by all addresses under edu. */
  const dom = /(^|\.)edu\.[a-z.]+$/.test(location.hostname) ? '; domain=' + location.hostname.replace(/^.*?(edu\.[a-z.]+)$/, '$1') : '', read = c => { const m = document.cookie.match(RegExp('(?:^|; )p_' + c + '=([^;]*)')); return new Set((m ? m[1] : '').split('.').filter(Boolean)); };
  const save = (c, set) => { document.cookie = `p_${c}=${[...set].join('.')}; path=/; max-age=34560000; samesite=lax${location.protocol === 'https:' ? '; secure' : ''}${dom}`; };
  const paint = () => {
    $$('[data-done]').forEach(a => { const [c, id] = a.dataset.done.split(':'), ok = read(c).has(id); a.classList.toggle('ok', ok); const s = $('.sr', a); if (s) s.textContent = ok ? ' (done)' : ''; });
    $$('[data-bar]').forEach(b => { const ids = b.dataset.ids.split('.'), p = read(b.dataset.bar), n = ids.filter(i => p.has(i)).length; $('i', b).style.width = 100 * n / ids.length + '%'; const t = $('span', b); if (t) t.textContent = n ? `${n} of ${ids.length} done` : t.dataset.zero || `${ids.length} lessons`; });
    $$('[data-resume]').forEach(a => { const p = read(a.dataset.resume), L = JSON.parse(a.dataset.list), x = L.find(l => !p.has(l[0])); if (p.size && x) { a.href = x[1]; a.textContent = 'Continue: ' + x[2]; } });
  };
  const finish = (c, id) => { const s = read(c); if (!s.has(id)) { s.add(id); save(c, s); } paint(); };
  paint(); addEventListener('pageshow', paint);

  /* a lesson is done when every question is answered correctly and every code task passes */
  const need = new Set(), done = () => { if (B.id && !need.size) { finish(B.course, B.id); const m = $('.ended'); if (m && m.hidden) { m.hidden = false; } } }, passed = k => { if (need.delete(k)) done(); };
  $$('[data-need]').forEach((x, i) => { x._k = i; need.add(i); });
  $$('.plc,.calc,.sort,.tty:not(.shl)').forEach((x, i) => { const k = 'old' + i, all = () => x.matches('.all') || $('.res.ok', x) || (x.matches('.sort') && $$('fieldset', x).every(f => f.classList.contains('yes'))); need.add(k); const o = new MutationObserver(() => { if (all()) { o.disconnect(); passed(k); } }); o.observe(x, { subtree: true, attributes: true, attributeFilter: ['class'] }); });   /* the simulators in learn.js report through their classes */
  const skip = $('.skipit'); if (skip) skip.addEventListener('click', () => { finish(B.course, B.id); skip.textContent = 'Marked as done'; skip.disabled = true; });

  /* questions */
  $$('.qz').forEach(q => { const out = $('.res', q), bs = $$('button', q); bs.forEach(b => b.addEventListener('click', () => { const ok = 'r' in b.dataset; bs.forEach(x => { x.classList.remove('yes', 'no'); x.removeAttribute('aria-pressed'); }); b.classList.add(ok ? 'yes' : 'no'); b.setAttribute('aria-pressed', 'true'); out.textContent = ok ? 'Correct. ' + q.dataset.why : 'Not quite. Read the section again and try another answer.'; if (ok) passed(q._k); })); });

  /* editor: Tab indents, Esc then Tab leaves */
  const editor = (t, run) => { let out = false; const fit = () => { t.rows = Math.min(28, Math.max(6, t.value.split('\n').length + 1)); }; fit(); t.addEventListener('input', fit); t.addEventListener('blur', () => { out = false; }); t.addEventListener('keydown', e => {
    if (e.key === 'Escape') { out = true; return; } if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); return run(); }
    const { selectionStart: a, selectionEnd: b, value: v } = t, put = (x, y, s) => { t.setSelectionRange(x, y); document.execCommand('insertText', false, s) || t.setRangeText(s, x, y, 'end'); };
    if (e.key === 'Tab' && !out) { e.preventDefault(); const l = v.lastIndexOf('\n', a - 1) + 1; if (e.shiftKey) { const m = /^ {1,4}/.exec(v.slice(l)); if (m) { t.setRangeText('', l, l + m[0].length, 'preserve'); } } else if (a !== b && v.slice(a, b).includes('\n')) { t.setRangeText(v.slice(l, b).replace(/^/gm, '    '), l, b, 'select'); } else put(a, b, '    '); }
    if (e.key === 'Enter' && a === b && !e.shiftKey) { const l = v.slice(v.lastIndexOf('\n', a - 1) + 1, a), i = /^ */.exec(l)[0] + (/:\s*(#.*)?$/.test(l) ? '    ' : ''); if (i) { e.preventDefault(); put(a, b, '\n' + i); } } }); return fit; };

  /* Python */
  let W = null, job = null, n = 0; const kill = () => { if (W) W.terminate(); W = null; }, spawn = () => { W = new Worker('/py.js?v=' + B.v); W.onmessage = ({ data }) => { if (job && data.id === job.id) job.on(data); }; W.onerror = () => { const j = job; kill(); if (j) j.on({ state: 'broken', msg: 'Python could not start.' }); }; };
  const python = (code, check, on) => { if (job) return false; if (!W) spawn(); let t; const id = ++n, end = d => { clearTimeout(t); job = null; on(d); }; job = { id, on: d => { if (d.state === 'running') { on(d); t = setTimeout(() => { kill(); end({ state: 'slow' }); }, 10000); } else end(d); }, stop: () => { kill(); end({ state: 'stopped' }); } }; W.postMessage({ id, code, check }); return true; };
  $$('.py').forEach((x, i) => {
    const t = $('textarea', x), out = $('.outp', x), res = $('.res', x), go = $('.try', x), key = `code:${B.course || 'hub'}:${B.id || ''}:${i}`, first = t.value, check = x.dataset.check || ''; const old = store.get(key); if (old) t.value = old; let tries = 0;
    const run = () => { if (job) { if (go.dataset.on) job.stop(); return; } store.set(key, t.value === first ? null : t.value); go.dataset.on = 1; go.textContent = 'Stop'; res.className = 'res'; res.textContent = W ? 'Running …' : 'Starting Python. The first time takes a few seconds …'; out.hidden = false; out.textContent = '';
      python(t.value, check, d => { if (d.state === 'running') { res.textContent = 'Running …'; return; } delete go.dataset.on; go.textContent = 'Run'; tries++; const bad = s => { res.className = 'res bad'; res.textContent = s; }; out.textContent = d.out || (d.error ? '' : d.state === 'done' ? '(nothing was printed)' : '');
        if (d.state === 'slow') bad('Stopped after 10 seconds. Is there a loop that never ends?'); else if (d.state === 'stopped') bad('Stopped.'); else if (d.state === 'broken') bad('Python could not run here. Check your connection and try again. ' + (d.msg || '')); else if (d.error) bad((d.line ? `Line ${d.line}: ` : '') + d.error); else if (d.ok === false) bad(d.msg); else if (d.ok) { res.className = 'res ok'; res.textContent = 'Correct. All checks passed.'; passed(x._k); } else { res.textContent = ''; }
        const s = $('.sol', x); if (s && (d.ok || tries > 1)) s.hidden = false; }); };
    const fit = editor(t, run); fit(); go.addEventListener('click', run); const z = $('.zero', x); if (z) z.addEventListener('click', () => { t.value = first; store.set(key, null); fit(); res.textContent = ''; out.hidden = true; });
  });

  /* Linux */
  $$('.shl').forEach(x => {
    const set = JSON.parse(x.dataset.set), scr = $('.scr', x), inp = $('input', x), ps = $('.ps', x), goals = $$('.goals li', x), sol = $('.sol', x); let sh, h = [], at = 0, runs = 0, met; const say = (c, s) => { if (s) scr.append(el('div', c, s.replace(/\n$/, ''))); scr.scrollTop = scr.scrollHeight; };
    const fresh = () => { sh = new Shell({ files: set.files, cmds: set.cmds.map(c => ({ ...c, rx: RegExp(c.rx), after: c.after && RegExp(c.after) })) }); if (set.cwd) sh.cwd = set.cwd; met = goals.map(() => false); goals.forEach(g => { g.classList.remove('ok'); $('.sr', g).textContent = ''; }); scr.replaceChildren(); say('', 'Type help to see the commands. Arrow up brings back the last one, Tab completes names.'); prompt(); }, prompt = () => { ps.textContent = sh.cwd.replace(/^\/home\/student/, '~') + ' $'; };
    $('form', x).addEventListener('submit', e => { e.preventDefault(); const v = inp.value.trim(); inp.value = ''; if (!v) return; h.push(v); at = h.length; runs++; const p = ps.textContent; const r = sh.run(v); if (r.clear) scr.replaceChildren(); else { say('c', p + ' ' + v); say('', r.out); say('e', r.err); } prompt();
      goals.forEach((g, i) => { if (!met[i] && sh.met(set.goals[i])) { met[i] = true; g.classList.add('ok'); $('.sr', g).textContent = ' (done)'; if (met.every(Boolean)) { say('g', 'All goals reached. Well done.'); passed(x._k); if (sol) sol.hidden = false; } } }); if (runs > 5 && sol) sol.hidden = false; });
    inp.addEventListener('keydown', e => { if (e.key === 'ArrowUp' || e.key === 'ArrowDown') { e.preventDefault(); at = Math.max(0, Math.min(h.length, at + (e.key === 'ArrowUp' ? -1 : 1))); inp.value = h[at] || ''; } else if (e.key === 'Tab' && !e.shiftKey && inp.value.trim()) { const m = /(\S*)$/.exec(inp.value)[1], k = m.lastIndexOf('/'), b = k < 0 ? '' : m.slice(0, k + 1), c = sh.kids(sh.abs(b || '.')).map(p => p.split('/').pop() + (sh.F[p].dir ? '/' : '')).filter(n => n.startsWith(m.slice(k + 1))); if (!c.length) return; e.preventDefault(); let q = c[0]; for (const n of c) while (!n.startsWith(q)) q = q.slice(0, -1); inp.value = inp.value.slice(0, inp.value.length - m.length) + b + q; if (c.length > 1) say('', c.join('  ')); } });
    scr.addEventListener('click', () => { if (!String(getSelection())) inp.focus(); }); $('.zero', x).addEventListener('click', () => { fresh(); inp.focus(); }); fresh();
  });

  /* drills */
  $$('.drl').forEach(x => {
    const D = Drill.D[x.dataset.kind], q = $('.qn', x), inp = $('input', x), res = $('.res', x), dots = $$('.five i', x), next = $('.nxt', x); let d, row = 0, over = false; const ask = () => { d = D.make(); q.textContent = d.q; inp.value = ''; res.textContent = ''; res.className = 'res'; over = false; next.hidden = true; };
    $('form', x).addEventListener('submit', e => { e.preventDefault(); if (over) { ask(); return; } const r = Drill.right(d, inp.value); if (r === null) return; over = true; next.hidden = false; row = r ? row + 1 : 0; dots.forEach((y, i) => y.classList.toggle('on', i < row)); res.className = 'res ' + (r ? 'ok' : 'bad'); res.textContent = (r ? 'Correct. ' : `The answer is ${d.a}. `) + d.how; if (row === 5) { res.textContent += ' That was five in a row.'; passed(x._k); } });
    next.addEventListener('click', () => { ask(); inp.focus(); }); ask();
  });

  /* checklists */
  $$('.todo').forEach((u, i) => { const key = `todo:${B.course}:${B.id}:${i}`, on = new Set((store.get(key) || '').split(',').filter(Boolean)); $$('input', u).forEach((c, k) => { c.checked = on.has(String(k)); c.addEventListener('change', () => { c.checked ? on.add(String(k)) : on.delete(String(k)); store.set(key, [...on].join(',') || null); if ($$('input', u).every(y => y.checked)) passed(u._k); }); }); if (on.size && $$('input', u).every(y => y.checked)) passed(u._k); });
  const cpy = $$('.copy'); cpy.forEach(b => b.addEventListener('click', async () => { const p = b.parentElement.querySelector('pre'); try { await navigator.clipboard.writeText(p.innerText); b.textContent = 'Copied'; } catch { getSelection().selectAllChildren(p); b.textContent = 'Selected'; } setTimeout(() => { b.textContent = 'Copy'; }, 1600); }));

  /* level test: questions are drawn at random from the level */
  const test = $('.test'); if (test) {
    const bank = JSON.parse($('script', test).textContent), box = $('.sheet', test), res = $('.res', test), go = $('.try', test), mix = a => { for (let i = a.length - 1; i; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }; let cur = [], graded = false;
    const deal = () => { graded = false; cur = mix([...bank]).slice(0, 12); box.replaceChildren(...cur.map((q, i) => { const f = el('fieldset', 'tq'); f.append(el('legend', 'qn', `${i + 1}. ${q.q}`)); mix(q.o.map((_, k) => k)).forEach(k => { const l = el('label'), r = el('input'); r.type = 'radio'; r.name = 'q' + i; r.value = k; l.append(r, el('span', '', q.o[k])); f.append(l); }); f.append(el('p', 'why')); return f; })); go.textContent = 'Check my answers'; res.textContent = ''; res.className = 'res'; };
    go.addEventListener('click', () => { if (graded) { deal(); box.scrollIntoView(); return; } const f = $$('fieldset', box), a = f.map(x => $(':checked', x)); const miss = a.findIndex(x => !x); if (miss >= 0) { res.className = 'res bad'; res.textContent = `Question ${miss + 1} has no answer yet.`; $('input', f[miss]).focus(); return; }
      let ok = 0; f.forEach((x, i) => { const y = +a[i].value === cur[i].r; if (y) ok++; x.classList.add(y ? 'yes' : 'no'); const w = $('.why', x); w.textContent = y ? 'Correct. ' + cur[i].w : `The right answer is: ${cur[i].o[cur[i].r]}. ${cur[i].w} `; if (!y) { const l = el('a', '', 'Read the lesson again'); l.href = cur[i].u; w.append(l); } $$('input', x).forEach(r => { r.disabled = true; }); }); graded = true; const pass = ok / f.length >= .8; res.className = 'res ' + (pass ? 'ok' : 'bad'); res.textContent = `${ok} of ${f.length} correct. ` + (pass ? 'You passed this level.' : 'You need 80 percent to pass. Read the explanations and try again with new questions.'); go.textContent = 'New questions'; if (pass) finish(B.course, B.id); }); deal();
  }

  /* search on the hub */
  const find = $('.find input'); if (find) { let L = null; const out = $('.hits'), note = $('.find .res'); const show = async () => { const w = find.value.toLowerCase().split(/\s+/).filter(Boolean); if (!w.length) { out.replaceChildren(); note.textContent = ''; return; } if (!L) try { L = await (await fetch('/lessons.json?v=' + B.v)).json(); } catch { note.textContent = 'The search list could not be loaded.'; return; } const s = L.map(l => { const t = l[0].toLowerCase(), b = (l[0] + ' ' + l[1] + ' ' + l[3]).toLowerCase(); return [w.every(x => b.includes(x)) ? 1 + w.filter(x => t.includes(x)).length * 5 : 0, l]; }).filter(x => x[0]).sort((a, b) => b[0] - a[0]); note.textContent = s.length ? `${s.length} ${s.length === 1 ? 'lesson' : 'lessons'}` : 'Nothing found. Try a shorter word.'; out.replaceChildren(...s.slice(0, 12).map(([, l]) => { const i = el('li'), a = el('a', '', l[0]); a.href = l[2]; i.append(a, el('span', 'muted', l[1])); return i; })); }; find.addEventListener('input', show); $('.find').addEventListener('submit', e => { e.preventDefault(); show(); }); }
})();
