/* The robot lab: runs RAPID from the editor on the 3D arm, and writes RAPID when the arm is moved by hand.
   All positions are in mm in the robot's frame: x forward, y left, z up. The TCP is the underside of the suction cups. */
(() => {
  const lab = document.querySelector('.lab'); if (!lab) return;
  const $ = s => lab.querySelector(s), sv = document.documentElement.lang !== 'en', m = (a, b) => sv ? a : b;
  const view = $('.stage'), S = view.scene || { blocks: [[0, 0, 0], [0, 0, 0], [0, 0, 0]], points: [], trace: [] }, text = $('textarea'), code = $('.code code'), nums = $('.nums'), log = $('.say'), pads = $('.pts');
  const EX = JSON.parse($('.examples').textContent), rad = Math.PI / 180;
  if (!view.scene) lab.classList.add('flat');
  const GOAL = { 4: [[1200, 0]], 6: [[1200, -160], [1200, 160], [1620, -160]] }; let task = 0;   // where the blocks should stand in the course programs

  /* ---------- the arm ---------- */
  const L1 = 1300, L2 = 1225, SH = 575, HAND = 330, ACC = 3200, HALF = [200, 150, 200], HEAD = [150, 100], SPOT = [1200, 0], HOME = [1400, 0, 900], START = [[2000, -400, 0], [2000, 0, 0], [2000, 400, 0]];
  const axes = ([x, y, z]) => { const r = Math.hypot(x, y), h = z + HAND - SH, d = Math.hypot(r, h), yaw = Math.atan2(y, x) / rad; if (r < 600 || d > 2500 || d < 900 || Math.abs(yaw) > 170) return null;
    const a = Math.atan2(h, r) + Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)), b = Math.atan2(h - L1 * Math.sin(a), r - L1 * Math.cos(a)); return [yaw, 90 - a / rad, -b / rad]; };
  const from = ([j, k, l]) => { const a = (90 - k) * rad, b = -l * rad, r = L1 * Math.cos(a) + L2 * Math.cos(b); return [r * Math.cos(j * rad), r * Math.sin(j * rad), SH + L1 * Math.sin(a) + L2 * Math.sin(b) - HAND]; };
  const lerp = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k), dist = (a, b) => Math.hypot(...a.map((v, i) => v - b[i])), pos = p => p.map(v => Math.round(v)).join(', ');

  /* ---------- the cell: blocks, suction and collisions ---------- */
  const B = [0, 1, 2].map(i => ({ n: 'ABC'[i], p: START[i].slice(), v: 0 })); let tcp = HOME.slice(), vac = 0, held = null, off = null, done = false, moved = true;
  const reset = () => { B.forEach((b, i) => { b.p = START[i].slice(); b.v = 0; }); tcp = HOME.slice(); vac = 0; held = null; done = false; moved = true; S.trace = []; };
  const over = (a, h, b, slack = 5) => Math.abs(a[0] - b.p[0]) < h[0] + HALF[0] - slack && Math.abs(a[1] - b.p[1]) < h[1] + HALF[1] - slack;
  const hit = p => {                                        // what the hand, or the block it carries, would run into at p
    const c = held && [p[0] + off[0], p[1] + off[1]]; if (p[2] - (held ? HALF[2] : 0) < -5) return m('bordet', 'the table');
    for (const b of B) if (b !== held) { const top = b.p[2] + HALF[2]; if ((over(p, HEAD, b) && p[2] < top - 5 && p[2] + HAND > b.p[2] + 5) || (held && over(c, HALF, b) && p[2] - HALF[2] < top - 5 && p[2] > b.p[2] + 5)) return m('block ', 'block ') + b.n; } return null;
  };
  const suck = () => { if (!vac || held) return; const b = B.find(b => Math.abs(b.p[0] - tcp[0]) <= 110 && Math.abs(b.p[1] - tcp[1]) <= 80 && Math.abs(tcp[2] - b.p[2] - HALF[2]) <= 8 && !b.v); if (b) { held = b; off = [b.p[0] - tcp[0], b.p[1] - tcp[1]]; moved = true; } };
  const setVac = v => { vac = v; moved = true; if (v) suck(); else if (held) { held.v = 0; held = null; } };
  const physics = dt => {
    if (held) held.p = [tcp[0] + off[0], tcp[1] + off[1], tcp[2] - HALF[2]];
    for (const b of B) { if (b === held) continue; const under = B.filter(o => o !== b && o !== held && over(b.p, HALF, o) && o.p[2] + HALF[2] <= b.p[2] + 25), z = Math.max(0, ...under.map(o => o.p[2] + HALF[2]));
      if (b.p[2] > z + .01) { b.v += 9800 * dt; b.p[2] = Math.max(z, b.p[2] - b.v * dt); if (b.p[2] === z) b.v = 0; moved = true; }
      else { b.p[2] = z; b.v = 0; const on = under.filter(o => o.p[2] + HALF[2] === z); if (z && !on.some(o => Math.abs(b.p[0] - o.p[0]) < HALF[0] && Math.abs(b.p[1] - o.p[1]) < HALF[1])) { const o = on[0], i = Math.abs(b.p[0] - o.p[0]) / HALF[0] > Math.abs(b.p[1] - o.p[1]) / HALF[1] ? 0 : 1; b.p[i] += Math.sign(b.p[i] - o.p[i]) * 700 * dt; moved = true; } } }
    suck();
    if (!done && GOAL[task] && !held && GOAL[task].every(([x, y]) => B.some(b => !b.v && b.p[2] < 1 && Math.abs(b.p[0] - x) < 15 && Math.abs(b.p[1] - y) < 15))) { done = true; say(m('Klart! Uppgiften är löst.', 'Done! The task is solved.'), 'ok'); }
    if (!done && !held && B.every(b => !b.v && Math.abs(b.p[0] - SPOT[0]) < 120 && Math.abs(b.p[1] - SPOT[1]) < 100) && [0, 200, 400].every(z => B.some(b => Math.abs(b.p[2] - z) < 1))) { done = true; say(m('Klart! Tornet står på den orange markeringen.', 'Done! The tower stands on the orange mark.'), 'ok'); }
  };

  /* ---------- running a program ---------- */
  let run = null, mode = 'idle', pp = null, rate = 1;       // mode: idle, run, step, pause. pp: last finished line in main, where hand moves are written
  const io = { position: () => tcp.map((v, i) => i === 2 ? v + HAND - 330 : v), axes: () => [...axes(tcp) || [0, 0, 0], 0, 0, 0], output: () => vac, input: () => held ? 1 : 0 };
  const begin = (e, start) => {
    let to = e.to, f; const out = p => { throw new Rapid.RapidError(e.line, m(`Positionen [${pos(p)}] är utanför robotens räckvidd.`, `The position [${pos(p)}] is outside the robot's reach.`)); };
    if (e.move === 'absj') to = from(e.axes); const a = axes(start), b = axes(to); if (!b) out(to);
    if (e.move === 'j' || e.move === 'absj') f = k => from(lerp(a, b, k));
    else if (e.move === 'l') f = k => lerp(start, to, k);
    else {                                                  // circle through start, via and to
      const u = e.via.map((v, i) => v - start[i]), w = to.map((v, i) => v - start[i]), x = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], q = x[0] ** 2 + x[1] ** 2 + x[2] ** 2, uu = u.reduce((s, v) => s + v * v, 0), ww = w.reduce((s, v) => s + v * v, 0);
      if (q < 1) throw new Rapid.RapidError(e.line, m('MoveC behöver tre punkter som inte ligger på en rak linje.', 'MoveC needs three points that are not on a straight line.'));
      const X = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], t1 = X(x, u), t2 = X(w, x), c = start.map((v, i) => v + (t1[i] * ww + t2[i] * uu) / (2 * q)), r = start.map((v, i) => v - c[i]), n = x.map(v => v / Math.sqrt(q)), s = X(n, r), R2 = r.reduce((z, v) => z + v * v, 0), d = to.map((v, i) => v - c[i]);
      let t = Math.atan2(d.reduce((z, v, i) => z + v * s[i], 0) / R2, d.reduce((z, v, i) => z + v * r[i], 0) / R2); if (t <= 0) t += 2 * Math.PI; f = k => c.map((v, i) => v + r[i] * Math.cos(t * k) + s[i] * Math.sin(t * k));
    }
    let len = 0, p = start; for (let i = 1; i <= 24; i++) { const n = f(i / 24); if (!axes(n)) out(n); len += dist(p, n); p = n; }
    const v = Math.min(e.speed, Math.sqrt(len * ACC)) || 1, ta = v / ACC, T = len ? len / v + ta : 0, went = t => t >= T ? len : t < ta ? ACC * t * t / 2 : t > T - ta ? len - ACC * (T - t) ** 2 / 2 : v * (t - ta / 2);
    return { t: 0, T, to, zone: Math.min(e.zone, len / 2), left: t => len - went(t), at: t => len ? f(went(t) / len) : to, line: e.line };
  };
  const launch = how => {
    if (run && mode === 'pause') { mode = how; run.free = how === 'step'; paint(); return; }
    let p; try { p = Rapid.parse(text.value); } catch (e) { return wrong(e); }
    hand = null; log.textContent = ''; reset(); pp = null; run = { gen: Rapid.run(p, io), cur: null, tails: [], plan: HOME.slice(), wait: 0, until: null, next: null, line: 0, free: how === 'step' }; mode = how; paint();
  };
  const halt = (why, cls) => { run = null; mode = 'idle'; if (why) say(why, cls); paint(); };
  const wrong = e => { if (!(e instanceof Rapid.RapidError)) throw e; run = null; mode = 'idle'; say(m(`Rad ${e.line}: `, `Line ${e.line}: `) + e.message, 'bad'); paint(e.line); show(e.line); };
  const still = () => !run.cur && !run.tails.length;
  const advance = dt => {                                   // one short slice of time
    for (let n = 0; n < 300; n++) {
      if (run.cur) { const c = run.cur; if (c.t >= c.T || (c.zone > 0 && c.left(c.t) <= c.zone)) { if (c.t < c.T) run.tails.push(c); run.plan = c.to; run.cur = null; } else break; }
      if (run.wait > 0 || (run.hold && !still())) break; run.hold = false; if (run.until) { if (!run.until()) break; run.until = null; }
      if (run.next) { if (mode === 'step') { if (!run.free) { if (!still()) break; mode = 'pause'; paint(); return; } run.free = false; } if (run.next.top) pp = run.next.top; run.line = run.next.line; run.next = null; paint(); }
      const r = run.gen.next(), e = r.value; if (r.done) { if (still()) return halt(m('Programmet är klart.', 'The program has finished.')); run.gen = { next: () => still() ? { done: true } : { value: { hold: 1 } } }; run.hold = true; break; }
      if (e.line && !e.move && !e.out && !e.until && !e.halt) run.next = e; else if (e.move) run.cur = begin(e, run.plan); else if (e.out) { const was = held; setVac(e.v); if (e.v && !held && !was) { run.miss = e.line; run.missT = .6; } }
      else if (e.wait !== undefined) { run.wait = e.wait; run.hold = e.still; } else if (e.until) run.until = e.until; else if (e.say !== undefined) say(e.say); else if (e.erase) log.textContent = ''; else if (e.halt) { run.hold = true; run.free = false; mode = 'pause'; paint(); return; } else if (e.idle) break;
    }
    if (!run) return; if (run.miss && (run.missT -= dt) < 0) { if (vac && !held) say(m(`Rad ${run.miss}: vakuumet är på, men sugkopparna rör inget block.`, `Line ${run.miss}: the vacuum is on, but the cups are not touching a block.`), 'warn'); run.miss = 0; }
    if (run.wait > 0) run.wait -= dt; if (run.cur) run.cur.t += dt; run.tails.forEach(c => { c.t += dt; }); run.tails = run.tails.filter(c => c.t < c.T);
    const p = run.cur ? run.cur.at(run.cur.t) : run.plan.slice(); run.tails.forEach(c => { const q = c.at(c.t); for (let i = 0; i < 3; i++) p[i] += q[i] - c.to[i]; });
    if (dist(p, tcp) > .01) { const x = hit(p); if (x) { const line = run.cur ? run.cur.line : run.line; return wrong(new Rapid.RapidError(line, m(`Roboten stannade. ${held ? 'Blocket den bär' : 'Gripdonet'} skulle ha kört in i ${x}.`, `The robot stopped. ${held ? 'The block it carries' : 'The gripper'} would have hit ${x}.`))); } if (axes(p)) { tcp = p; moved = true; const t = S.trace, l = t[t.length - 1]; if (!l || dist(l, tcp) > 45) { t.push(tcp.slice()); if (t.length > 110) t.shift(); } } }
  };

  /* ---------- moving by hand, and writing it down ---------- */
  let hand = null, goal = null, jog = null, ramp = 0; const undo = [];
  const spare = () => { const n = [...text.value.matchAll(/\bp(\d+)\b/gi)].map(x => +x[1]); return 'p' + (Math.floor(Math.max(0, ...n) / 10) * 10 + 10); };
  const decl = (n, p) => `  CONST robtarget ${n}:=[[${p.map(v => Math.round(v)).join(',')}],[0,0,1,0],[0,0,0,0],[9E+09,9E+09,9E+09,9E+09,9E+09,9E+09]];`;
  const keep = () => { undo.push({ v: text.value, pp, tcp: tcp.slice(), vac, held, off, b: B.map(b => b.p.slice()) }); if (undo.length > 60) undo.shift(); $('.back').disabled = false; };
  const write = lines => {                                  // put instructions after pp in main, or first in main
    let p; try { p = Rapid.parse(text.value); } catch (e) { wrong(e); return 0; }
    const t = text.value.split('\n'), M = p.procs.main, at = pp || (M.d.length ? M.d[0].line : M.close) - 1; t.splice(at, 0, ...lines.map(l => '    ' + l)); text.value = t.join('\n'); pp = at + lines.length; return pp;
  };
  const manual = () => { if (run) halt(); };
  const record = kind => {                                  // called while the hand is moving: one move per direction of travel, updated live
    if (hand && hand.kind === kind) { const t = text.value.split('\n'), i = t.findIndex(l => new RegExp(`robtarget\\s+${hand.n}\\s*:=`, 'i').test(l)); if (i >= 0) { t[i] = decl(hand.n, tcp); text.value = t.join('\n'); paint(); return; } }
    hand = { kind, n: spare() }; if (!write([`MoveL ${hand.n}, v500, fine, tVacuum;`])) { hand = { kind: 'off', n: '' }; return; }
    const t = text.value.split('\n'), first = t.findIndex(l => /^\s*(LOCAL\s+)?PROC\b/i.test(l)); let i = -1; t.slice(0, first).forEach((l, j) => { if (/^\s*(CONST|PERS|VAR)\s+robtarget\b/i.test(l)) i = j; }); if (i < 0) i = Math.max(0, t.findIndex(l => /^\s*MODULE\b/i.test(l)));
    t.splice(i + 1, 0, decl(hand.n, tcp)); pp++; text.value = t.join('\n'); paint(pp, 'now'); show(pp);
  };
  const toward = (p, reach) => {                            // move the hand up to `reach` mm, stop at the first thing in the way
    const d = dist(p, tcp); if (d < .4) return false; let q = lerp(tcp, p, Math.min(1, reach / d)); const ok = x => axes(x) && !hit(x);
    if (Math.abs(p[2] - tcp[2]) > .1) { const c = held ? [tcp[0] + off[0], tcp[1] + off[1]] : 0, tops = B.filter(b => b !== held && (over(tcp, HEAD, b) || (held && over(c, HALF, b)))).filter(b => b.p[2] < tcp[2]).map(b => b.p[2] + HALF[2] + (held && over(c, HALF, b) ? HALF[2] : 0)); q[2] = Math.max(q[2], Math.min(tcp[2], Math.max(held ? HALF[2] : 0, ...tops))); }
    if (!ok(q)) { q = [q[0], tcp[1], tcp[2]]; if (dist(q, tcp) < .2 || !ok(q)) q = [tcp[0], lerp(tcp, p, Math.min(1, reach / d))[1], tcp[2]]; if (!ok(q)) return false; } if (dist(q, tcp) < .05) return false;
    tcp = q; moved = true; return true;
  };
  const byHand = dt => {
    if (jog) { ramp = Math.min(700, ramp + 900 * dt); const p = tcp.slice(); p[jog.i] += jog.s * 400; const k = jog.i === 2 ? 'z' : 'xy'; start(k); if (toward(p, Math.max(1, ramp * dt))) record(k); }
    else if (goal) { const k = goal.k; start(k); if (toward(goal.p, 1800 * dt)) record(k); if (goal.end && dist(goal.p, tcp) < 1) goal = null; else if (goal.end && (goal.end -= dt) <= 0) goal = null; }
  };
  const start = k => { manual(); if (!hand || hand.kind !== k) keep(); };
  const toggle = () => { manual(); keep(); hand = null; const v = vac ? 0 : 1; setVac(v); if (write([v ? 'Set doVacuum;' : 'Reset doVacuum;', 'WaitTime 0.3;'])) { paint(pp - 1, 'now'); show(pp); } if (v && !held) say(m('Vakuumet är på. Kör ner tills sugkopparna rör ett block.', 'The vacuum is on. Move down until the cups touch a block.')); };
  const back = () => { const u = undo.pop(); if (!u) return; manual(); goal = jog = hand = null; text.value = u.v; pp = u.pp; tcp = u.tcp; vac = u.vac; held = u.held; off = u.off; B.forEach((b, i) => { b.p = u.b[i]; b.v = 0; }); done = false; moved = true; log.textContent = ''; $('.back').disabled = !undo.length; paint(); };

  /* ---------- editor ---------- */
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
  const KEY = /^(module|endmodule|proc|endproc|const|pers|var|local|task|if|then|else|elseif|endif|for|from|to|step|do|endfor|while|endwhile|test|case|default|endtest|return|not|and|or|xor|div|mod|true|false)$/i, DO = /^(move[jlc]|moveabsj|set|reset|setdo|wait\w+|tpwrite|tperase|incr|decr|add|exit|stop|confl|confj|singarea|accset)$/i;
  const tint = l => l.replace(/!.*|"[^"]*"?|[A-Za-z_]\w*|\d+\.?\d*(?:[eE][+-]?\d+)?|[^A-Za-z_\d!"]+/g, x => x[0] === '!' ? `<i>${esc(x)}</i>` : x[0] === '"' ? `<q>${esc(x)}</q>` : KEY.test(x) ? `<b>${x}</b>` : DO.test(x) ? `<em>${x}</em>` : /^\d/.test(x) ? `<s>${x}</s>` : esc(x));
  let shown = '', cache = new Map(), mark = 0, kindOf = '';
  const paint = (line, kind) => {
    mark = line || (run ? (run.next && mode === 'pause' ? run.next.line : run.line) : 0); kindOf = line ? kind || 'err' : 'now'; const l = text.value.split('\n'), c = new Map();
    code.innerHTML = l.map((x, i) => { const h = cache.get(x) || tint(x); c.set(x, h); return `<span class="l${i + 1 === mark ? ' ' + kindOf : ''}">${h || ' '}</span>`; }).join(''); cache = c;
    if (nums.childElementCount !== l.length) nums.innerHTML = l.map((_, i) => `<span>${i + 1}</span>`).join('');
    if (shown !== text.value) { shown = text.value; S.points = []; names.length = 0; for (const x of shown.matchAll(/^\s*(?:CONST|PERS|VAR)\s+robtarget\s+(\w+)\s*:=\s*\[\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\]/gim)) if (S.points.length < 24) { S.points.push([+x[2], +x[3], +x[4]]); names.push(x[1]); } pads.innerHTML = names.map(n => `<span>${n}</span>`).join(''); }
    const go = $('.run'); go.textContent = mode === 'run' ? go.dataset.stop : mode === 'pause' ? go.dataset.on : go.dataset.go; $('.vac').setAttribute('aria-pressed', !!vac); size(); S.dirty = true;
  };
  const names = [], size = () => { const w = $('.ed'); text.style.width = '100%'; text.style.height = 'auto'; text.style.width = Math.max(w.clientWidth - text.offsetLeft, code.offsetWidth + 24) + 'px'; text.style.height = Math.max(code.offsetHeight, w.clientHeight - 32) + 'px'; };
  const show = n => { const w = $('.ed'), l = code.children[n - 1]; if (l && (l.offsetTop < w.scrollTop + 30 || l.offsetTop > w.scrollTop + w.clientHeight - 70)) w.scrollTop = l.offsetTop - w.clientHeight / 2; };
  const say = (t, cls = '') => { const p = document.createElement('p'); p.textContent = t; p.className = cls; log.append(p); while (log.childElementCount > 40) log.firstChild.remove(); log.scrollTop = log.scrollHeight; };
  let wait = 0, had = 0;
  text.addEventListener('beforeinput', () => { had = text.value.split('\n').length; });
  text.addEventListener('input', () => { if (run) halt(); hand = null; undo.length = 0; $('.back').disabled = true; const now = text.value.split('\n').length, at = text.value.slice(0, text.selectionStart).split('\n').length; if (pp && at - Math.max(0, now - had) <= pp) pp = Math.max(1, pp + now - had); paint(); clearTimeout(wait);
    wait = setTimeout(() => { try { Rapid.parse(text.value); if (log.lastChild?.className === 'bad') log.textContent = ''; } catch (e) { if (e instanceof Rapid.RapidError) paint(e.line); } }, 900); });
  text.addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); launch('run'); } else if (e.key === 'Enter' && !e.isComposing) { const pad = text.value.slice(0, text.selectionStart).split('\n').pop().match(/^\s*/)[0]; if (pad) { e.preventDefault(); had = text.value.split('\n').length; if (!document.execCommand('insertText', false, '\n' + pad)) text.setRangeText('\n' + pad, text.selectionStart, text.selectionEnd, 'end'); } } });
  text.addEventListener('scroll', () => { text.scrollTop = text.scrollLeft = 0; });

  /* ---------- buttons, dragging and looking around ---------- */
  const todo = $('.todo'), usual = todo.textContent, load = i => { task = i; todo.textContent = $('.pick').options[i].dataset.task || usual; run = null; mode = 'idle'; goal = jog = hand = null; undo.length = 0; $('.back').disabled = true; text.value = EX[i]; reset(); pp = null; log.textContent = ''; paint(); $('.ed').scrollTo(0, 0); };
  $('.pick').addEventListener('change', e => load(+e.target.value));
  $('.run').addEventListener('click', () => { if (mode === 'run') { mode = 'pause'; paint(); } else launch('run'); }); $('.step').addEventListener('click', () => { if (mode !== 'step') launch('step'); });
  $('.zero').addEventListener('click', () => { goal = jog = hand = null; halt(); reset(); pp = null; log.textContent = ''; undo.length = 0; $('.back').disabled = true; paint(); });
  $('.vac').addEventListener('click', toggle); $('.back').addEventListener('click', back);
  $('.speed').addEventListener('input', e => { rate = e.target.value / 100; $('output').textContent = e.target.value + ' %'; });
  lab.querySelectorAll('[data-j]').forEach(b => { const j = { i: 'xyz'.indexOf(b.dataset.j[0]), s: b.dataset.j[1] === '+' ? 1 : -1 }, stop = () => { if (jog === j) { jog = null; settle(); } };
    b.addEventListener('pointerdown', e => { if (e.button) return; b.setPointerCapture(e.pointerId); goal = null; jog = j; ramp = 110; }); ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(n => b.addEventListener(n, stop)); b.addEventListener('contextmenu', e => e.preventDefault());
    b.addEventListener('click', e => { if (e.detail) return; const p = tcp.slice(); p[j.i] += j.s * 50; goal = { p, k: j.i === 2 ? 'z' : 'xy', end: .5 }; }); });
  const settle = () => { const p = tcp.map(Math.round); if (axes(p) && !hit(p)) { tcp = p; moved = true; if (hand && hand.kind !== 'off') record(hand.kind); } };
  let drag = null; const lift = $('.lift'), spot = e => { const r = view.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height, r]; };
  const near = e => { const [u, v, r] = spot(e), p = S.project([tcp[0], tcp[1], tcp[2] + 70]); return Math.hypot((u - p[0] / 100) * r.width, (v - p[1] / 100) * r.height) < Math.max(44, r.width * .085); };
  const plane = e => { const [u, v] = spot(e), { from: f, dir: d } = S.ray(u, v), k = (tcp[2] - f[2]) / d[2]; return [f[0] + d[0] * k, f[1] + d[1] * k]; };
  if (view.scene) {
    view.addEventListener('touchstart', e => { if (e.target === lift || near(e.touches[0])) e.preventDefault(); }, { passive: false });
    view.addEventListener('pointerdown', e => { if (e.button) return; view.setPointerCapture(e.pointerId); if (e.target === lift) drag = { z: tcp[2], y: e.clientY }; else if (near(e)) { const q = plane(e); drag = { o: [tcp[0] - q[0], tcp[1] - q[1]] }; } else drag = { x: e.clientX, y: e.clientY, az: S.az, el: S.el }; view.classList.add('hold'); });
    view.addEventListener('pointermove', e => { if (!drag) { if (e.pointerType === 'mouse') view.classList.toggle('grab', e.target === lift || near(e)); return; }
      if (drag.o) { const q = plane(e); goal = { p: [q[0] + drag.o[0], q[1] + drag.o[1], tcp[2]], k: 'xy' }; } else if (drag.z !== undefined) { const [, , r] = spot(e); goal = { p: [tcp[0], tcp[1], Math.max(0, drag.z - (e.clientY - drag.y) / r.height * 2700)], k: 'z' }; } else { S.az = Math.max(-.7, Math.min(1.25, drag.az - (e.clientX - drag.x) * .006)); S.el = Math.max(.12, Math.min(1.2, drag.el + (e.clientY - drag.y) * .005)); S.dirty = true; } });
    const drop = () => { if (!drag) return; if (goal) { goal = null; settle(); } drag = null; view.classList.remove('hold'); }; view.addEventListener('pointerup', drop); view.addEventListener('pointercancel', drop);
    S.after = () => { const h = S.project([tcp[0], tcp[1], tcp[2] + 60]); lift.style.left = h[0] + '%'; lift.style.top = h[1] + '%'; [...pads.children].forEach((x, i) => { const p = S.points[i] && S.project(S.points[i]); if (p) { x.style.left = p[0] + '%'; x.style.top = p[1] + '%'; } }); };
  }
  const read = $('.pos'); let was = '';
  const frame = dt => { const n = Math.ceil(dt * rate / .006) || 1, h = dt * rate / n; for (let i = 0; i < n; i++) { if (run && mode !== 'pause') { try { advance(h); } catch (e) { wrong(e); } } physics(run ? h : dt / n); } byHand(dt); if (held) physics(0);
    const r = `X ${Math.round(tcp[0])}  Y ${Math.round(tcp[1])}  Z ${Math.round(tcp[2])}`; if (r !== was) read.textContent = was = r; if ($('.vac').getAttribute('aria-pressed') !== String(!!vac)) $('.vac').setAttribute('aria-pressed', !!vac);
    B.forEach((b, i) => { S.blocks[i] = b.p; }); S.tcp = tcp; S.on = !!vac; const x = moved; moved = false; return x; };
  S.spot = [...SPOT, 0]; S.frame = frame; const pick = EX[+location.hash.slice(1)] ? +location.hash.slice(1) : 0; $('.pick').value = pick; load(pick); document.fonts?.ready.then(() => size()); addEventListener('resize', size); lab.classList.add('ready');
  lab.test = { frame, get: () => ({ tcp: tcp.map(v => +v.toFixed(1)), vac, held: held && held.n, mode, done, pp, b: B.map(b => b.p.map(Math.round)), log: [...log.children].map(p => p.textContent), mark, kindOf }), load, launch, jog: j => { jog = j; ramp = 400; if (!j) settle(); }, back };   // used by the automated test
})();
