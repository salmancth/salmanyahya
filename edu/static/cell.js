/* A small robot cell for the RAPID exercises. rapid.js (from the main site) reads the program, this file moves the arm, the boxes and the clock.
   Cell.run(code, set) plays the whole program at once and returns frames, output, time and errors, so that test.py can use it too.
   Millimetres: x forward, y left, z up. A box is 400 x 300 x 200, and its position is the middle of its underside. */
(root => {
  const rad = Math.PI / 180, L1 = 1300, L2 = 1225, SH = 575, HAND = 330, ACC = 3200, HALF = [200, 150, 200], HEAD = [150, 100], HOME = [1400, 0, 900];
  const sv = typeof document !== 'undefined' && document.documentElement.lang === 'sv', m = (a, b) => sv ? b : a;
  const axes = ([x, y, z]) => { const r = Math.hypot(x, y), h = z + HAND - SH, d = Math.hypot(r, h), yaw = Math.atan2(y, x) / rad; if (r < 600 || d > 2500 || d < 900 || Math.abs(yaw) > 170) return null; const a = Math.atan2(h, r) + Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)), b = Math.atan2(h - L1 * Math.sin(a), r - L1 * Math.cos(a)); return [yaw, 90 - a / rad, -b / rad]; };
  const from = ([j, k, l]) => { const a = (90 - k) * rad, b = -l * rad, r = L1 * Math.cos(a) + L2 * Math.cos(b); return [r * Math.cos(j * rad), r * Math.sin(j * rad), SH + L1 * Math.sin(a) + L2 * Math.sin(b) - HAND]; };
  const elbow = p => { const a = axes(p); if (!a) return [0, 0, SH]; const q = (90 - a[1]) * rad; return [L1 * Math.cos(q) * Math.cos(a[0] * rad), L1 * Math.cos(q) * Math.sin(a[0] * rad), SH + L1 * Math.sin(q)]; };
  const lerp = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k), dist = (a, b) => Math.hypot(...a.map((v, i) => v - b[i])), bare = c => c.replace(/"[^"\n]*"/g, '""').replace(/!.*/g, '');
  const wrap = (code, set) => 'MODULE M ' + Object.entries(set.points).map(([n, p]) => `CONST robtarget ${n}:=[[${p}],[0,0,1,0],[0,0,0,0],[9E+09,9E+09,9E+09,9E+09,9E+09,9E+09]]; `).join('') + (/\bPROC\b/i.test(bare(code)) ? code : 'PROC main() ' + code + '\nENDPROC') + '\nENDMODULE';
  function run(code, set) {
    const R = root.Rapid, B = set.boxes.map(b => ({ n: b[0], p: b.slice(1, 4) })), res = { frames: [], said: [], error: null, line: 0, time: 0 }, last = code.split('\n').length;
    let tcp = HOME.slice(), vac = 0, held = null, off = null, t = 0, cur = null, tails = [], plan = HOME.slice(), wait = 0, hold = false, until = null, line = 0, gen, idle = 0;
    const over = (a, h, b, s = 5) => Math.abs(a[0] - b.p[0]) < h[0] + HALF[0] - s && Math.abs(a[1] - b.p[1]) < h[1] + HALF[1] - s, stop = (l, x) => { throw new R.RapidError(l, x); }, still = () => !cur && !tails.length;
    const snap = () => res.frames.push({ t, p: tcp.slice(), v: vac, h: held ? held.n : '', b: B.map(b => b.p.slice()) });
    const hit = p => { const c = held && [p[0] + off[0], p[1] + off[1]]; if (p[2] - (held ? HALF[2] : 0) < -5) return m('the floor', 'golvet'); for (const b of B) if (b !== held) { const top = b.p[2] + HALF[2]; if ((over(p, HEAD, b) && p[2] < top - 5 && p[2] + HAND > b.p[2] + 5) || (held && over(c, HALF, b) && p[2] - HALF[2] < top - 5 && p[2] > b.p[2] + 5)) return m('box ', 'låda ') + b.n; } return null; };
    const suck = () => { if (!vac || held) return; const b = B.find(b => Math.abs(b.p[0] - tcp[0]) <= 110 && Math.abs(b.p[1] - tcp[1]) <= 80 && Math.abs(tcp[2] - b.p[2] - HALF[2]) <= 8); if (b) { held = b; off = [b.p[0] - tcp[0], b.p[1] - tcp[1]]; } };
    const drop = () => { const b = held; held = null; b.p[2] = Math.max(0, ...B.filter(o => o !== b && over(b.p, HALF, o) && o.p[2] + HALF[2] <= b.p[2] + 25).map(o => o.p[2] + HALF[2])); };
    const begin = (e, start) => { let to = e.to, f; const out = p => stop(e.line, m(`The position [${p.map(Math.round).join(', ')}] is outside the robot's reach.`, `Positionen [${p.map(Math.round).join(', ')}] är utanför robotens räckvidd.`)); if (e.move === 'absj') to = from(e.axes); const a = axes(start), b = axes(to); if (!b) out(to);
      if (e.move === 'j' || e.move === 'absj') f = k => from(lerp(a, b, k)); else if (e.move === 'l') f = k => lerp(start, to, k);
      else { const u = e.via.map((v, i) => v - start[i]), w = to.map((v, i) => v - start[i]), X = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], S = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), x = X(u, w), q = S(x, x); if (q < 1) stop(e.line, m('MoveC needs three points that are not on a straight line.', 'MoveC behöver tre punkter som inte ligger på en rak linje.'));
        const t1 = X(x, u), t2 = X(w, x), c = start.map((v, i) => v + (t1[i] * S(w, w) + t2[i] * S(u, u)) / (2 * q)), r = start.map((v, i) => v - c[i]), s = X(x.map(v => v / Math.sqrt(q)), r), d = to.map((v, i) => v - c[i]); let g = Math.atan2(S(d, s), S(d, r)); if (g <= 0) g += 2 * Math.PI; f = k => c.map((v, i) => v + r[i] * Math.cos(g * k) + s[i] * Math.sin(g * k)); }
      let len = 0, p = start; for (let i = 1; i <= 24; i++) { const n = f(i / 24); if (!axes(n)) out(n); len += dist(p, n); p = n; } const v = Math.min(e.speed, Math.sqrt(len * ACC)) || 1, ta = v / ACC, T = len ? len / v + ta : 0, went = t => t >= T ? len : t < ta ? ACC * t * t / 2 : t > T - ta ? len - ACC * (T - t) ** 2 / 2 : v * (t - ta / 2); return { t: 0, T, to, zone: Math.min(e.zone, len / 2), left: t => len - went(t), at: t => len ? f(went(t) / len) : to, line: e.line }; };
    const dt = .02, io = { position: () => tcp.slice(), axes: () => [...(axes(tcp) || [0, 0, 0]), 0, 0, 0], output: () => vac, input: () => held ? 1 : 0 };
    try {
      gen = R.run(R.parse(wrap(code, set)), io); snap(); let over_ = false;
      while (t < 240) {
        for (let n = 0; n < 400; n++) {
          if (cur) { if (cur.t >= cur.T || (cur.zone > 0 && cur.left(cur.t) <= cur.zone)) { if (cur.t < cur.T) tails.push(cur); plan = cur.to; cur = null; } else break; }
          if (wait > 0 || (hold && !still())) break; hold = false; if (over_) break;
          if (until) { if (!until()) { if (still()) stop(line, m('The program waits here for something that never happens.', 'Programmet väntar här på något som aldrig händer.')); break; } until = null; }
          const r = gen.next(), e = r.value; if (r.done) { over_ = true; hold = true; continue; } if (e.line) line = e.line;
          if (e.move) cur = begin(e, plan); else if (e.out) { vac = e.v; if (e.v) suck(); else if (held) drop(); if (e.v && !held && still()) res.miss = e.line; } else if (e.wait !== undefined) { wait = e.wait; hold = e.still; } else if (e.until) until = e.until; else if (e.say !== undefined) res.said.push(e.say); else if (e.erase) res.said = []; else if (e.halt) { over_ = true; hold = true; }
          else if (e.idle && still() && ++idle > 5000) stop(line, m('This loop never ends. In the exercise the program must finish.', 'Slingan tar aldrig slut. I övningen måste programmet bli klart.'));
        }
        if (over_ && still() && wait <= 0) break;
        t += dt; if (wait > 0) wait -= dt; if (cur) cur.t += dt; tails.forEach(c => { c.t += dt; }); tails = tails.filter(c => c.t < c.T); const p = cur ? cur.at(cur.t) : plan.slice(); tails.forEach(c => { const q = c.at(c.t); for (let i = 0; i < 3; i++) p[i] += q[i] - c.to[i]; });
        if (dist(p, tcp) > .01) { const x = hit(p); if (x) stop(cur ? cur.line : line, m(`The robot stopped. ${held ? 'The box it carries' : 'The gripper'} would have hit ${x}.`, `Roboten stannade. ${held ? 'Lådan den bär' : 'Gripdonet'} skulle ha kört in i ${x}.`)); if (axes(p)) tcp = p; } if (held) held.p = [tcp[0] + off[0], tcp[1] + off[1], tcp[2] - HALF[2]]; suck(); snap();
      }
      if (t >= 240) stop(line, m('Stopped after 240 seconds. Does the program ever end?', 'Stoppad efter 240 sekunder. Tar programmet någonsin slut?'));
    } catch (e) { if (!(e instanceof R.RapidError)) throw e; res.error = e.message; res.line = Math.min(e.line, last); }
    snap(); res.time = t; res.held = held && held.n; res.vac = vac; res.boxes = Object.fromEntries(B.map(b => [b.n, b.p])); return res;
  }
  /* what a goal means: at A 1200 0 0 | held A 1200 0 400 | tcp 1400 0 900 | via 1800 0 700 | say text | code pattern | nocode pattern | time 9.5 | vac 0 */
  const met = (g, r, code) => { const [k, ...a] = g.split(' '), s = a.join(' '), n = a.map(Number), near = (p, q, d) => p.every((v, i) => Math.abs(v - q[i]) <= d);
    if (k === 'code') return RegExp(s, 'is').test(bare(code)); if (k === 'nocode') return !RegExp(s, 'is').test(bare(code)); if (r.error) return false;
    if (k === 'at') return (a[0] === '*' ? Object.entries(r.boxes) : [[a[0], r.boxes[a[0]]]]).some(([b, p]) => b !== r.held && near(p, n.slice(1), 15)); if (k === 'held') return r.held === a[0] && near(r.boxes[a[0]], n.slice(1), 15); if (k === 'tcp') return near(r.frames[r.frames.length - 1].p, n, 3); if (k === 'via') return r.frames.some(f => dist(f.p, n) < (n[3] || 12)); if (k === 'say') return r.said.some(x => x.includes(s)); if (k === 'time') return r.time <= n[0]; if (k === 'vac') return r.vac === n[0]; throw Error('unknown goal ' + g); };
  root.Cell = { run, met, elbow, HOME };
})(typeof window === 'undefined' ? globalThis : window);
