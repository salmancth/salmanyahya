/* A small RAPID interpreter for the robot lab. It covers the everyday part of the language, not all of it.
   Rapid.parse(text) gives a program; Rapid.run(program, io) is a generator that yields what the robot should do next. */
(root => {
  const sv = typeof document === 'undefined' || document.documentElement.lang !== 'en', m = (a, b) => sv ? a : b;
  class RapidError extends Error { constructor(line, text) { super(text); this.line = line; } }
  const fail = (line, a, b) => { throw new RapidError(line, m(a, b)); };

  /* ---------- text to tokens ---------- */
  const lex = src => {
    const out = [];
    src.split('\n').forEach((s, i) => {
      const line = i + 1, re = /\s+|!.*|"((?:[^"]|"")*)"|(\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)|([A-Za-z_À-ÿ][\wÀ-ÿ]*)|(:=|<>|<=|>=|[-+*\/=<>()[\]{},;:\\.])/y; let at = 0;
      while (at < s.length) {
        re.lastIndex = at; const x = re.exec(s);
        if (!x) fail(line, s[at] === '"' ? 'Texten saknar ett avslutande citattecken.' : `Tecknet ${s[at]} går inte att läsa här.`, s[at] === '"' ? 'The text is missing its closing quotation mark.' : `The character ${s[at]} cannot be read here.`);
        at = re.lastIndex;
        if (x[1] !== undefined) out.push({ t: 'str', v: x[1].replace(/""/g, '"'), line }); else if (x[2]) out.push({ t: 'num', v: +x[2], line });
        else if (x[3]) out.push({ t: 'id', v: x[3], k: x[3].toLowerCase(), line }); else if (x[4]) out.push({ t: 'op', v: x[4], k: x[4], line });
      }
    });
    return out;
  };

  /* ---------- tokens to program ---------- */
  const TYPES = ['num', 'dnum', 'bool', 'string', 'robtarget', 'jointtarget', 'pos', 'speeddata', 'zonedata', 'tooldata', 'wobjdata'];
  const INS = { movej: 4, movel: 4, movec: 5, moveabsj: 4, set: 1, reset: 1, setdo: 2, waittime: 1, waitdi: 2, waitdo: 2, waituntil: 1, waitrob: 0, tpwrite: 1, tperase: 0, incr: 1, decr: 1, add: 2, exit: 0, stop: 0, confl: 0, confj: 0, singarea: 0, accset: 2 };
  const ENDS = ['endproc', 'endfor', 'endwhile', 'endif', 'else', 'elseif', 'endmodule', 'proc', 'case', 'default', 'endtest'];
  const parse = src => {
    const k = lex(src); let i = 0; const end = { t: 'end', k: '', v: m('slutet av programmet', 'the end of the program'), line: k.length ? k[k.length - 1].line : 1 };
    const cur = () => k[i] || end, prev = () => k[i - 1] || cur(), is = (...v) => cur().t !== 'str' && v.includes(cur().k), take = (...v) => is(...v) ? k[i++] : null;
    const need = v => { if (is(v)) return k[i++]; if (v === ';') fail(prev().line, 'Semikolon saknas i slutet av raden.', 'A semicolon is missing at the end of the line.'); fail(cur().line, `Här skulle det stå ${v.toUpperCase()}, men det står ${cur().v}.`, `Expected ${v.toUpperCase()} here, but found ${cur().v}.`); };
    const name = () => { if (cur().t !== 'id') fail(cur().line, `Ett namn saknas före ${cur().v}.`, `A name is missing before ${cur().v}.`); return k[i++]; };
    const list = close => { const a = []; if (!is(close)) do a.push(expr()); while (take(',')); need(close); return a; };
    const atom = () => {
      const x = cur(), line = x.line;
      if (x.t === 'num' || x.t === 'str') { i++; return { o: 'val', v: x.v, line }; }
      if (take('-')) return { o: 'neg', a: atom(), line }; if (take('+')) return atom(); if (take('not')) return { o: 'not', a: cmp(), line };
      let n; if (take('(')) { n = expr(); need(')'); } else if (take('[')) n = { o: 'agg', a: list(']'), line };
      else if (x.t === 'id' && !ENDS.includes(x.k)) { i++; if (x.k === 'true' || x.k === 'false') n = { o: 'val', v: x.k === 'true', line }; else if (take('(')) { const a = []; if (!is(')')) do { if (take('\\')) { name(); if (take(':=')) expr(); } else a.push(expr()); } while (take(',') || is('\\')); need(')'); n = { o: 'call', n: x.v, k: x.k, a, line }; } else n = { o: 'id', n: x.v, k: x.k, line }; }
      else fail(line, `Ett värde saknas före ${x.v}.`, `A value is missing before ${x.v}.`);
      for (;;) { if (take('{')) { n = { o: 'at', a: n, i: expr(), line }; need('}'); } else if (take('.')) n = { o: 'field', a: n, f: name().k, line }; else return n; }
    };
    const level = (next, ...ops) => () => { let a = next(), x; while ((x = take(...ops))) a = { o: x.k, a, b: next(), line: x.line }; return a; };
    const term = level(atom, '*', '/', 'div', 'mod'), sum = level(term, '+', '-'), cmp = level(sum, '=', '<>', '<', '>', '<=', '>='), and = level(cmp, 'and'), expr = level(and, 'or', 'xor');
    const data = () => {
      const line = cur().line; take('local', 'task'); const kind = take('const', 'pers', 'var').k, ty = name();
      if (!TYPES.includes(ty.k)) fail(line, `Datatypen ${ty.v} finns inte i labbet.`, `The data type ${ty.v} is not available in the lab.`);
      const n = name(); let size = null, v = null; if (take('{')) { size = expr(); need('}'); } if (take(':=')) v = expr(); else if (kind !== 'var') fail(line, `${n.v} behöver ett värde, till exempel := 5.`, `${n.v} needs a value, for example := 5.`);
      need(';'); return { kind, ty: ty.k, n: n.v, k: n.k, size, v, line };
    };
    const body = (...stop) => { const a = []; while (!is(...stop)) { if (cur().t === 'end' || is(...ENDS)) need(stop[stop.length - 1]); const s = stmt(); s.end = prev().line; a.push(s); } return a; };
    const stmt = () => {
      const line = cur().line;
      if (take('for')) { const v = name(); need('from'); const a = expr(); need('to'); const b = expr(), c = take('step') ? expr() : null; need('do'); const d = body('endfor'); need('endfor'); return { s: 'for', v: v.k, a, b, c, d, line }; }
      if (take('while')) { const a = expr(); need('do'); const d = body('endwhile'); need('endwhile'); return { s: 'while', a, d, line }; }
      if (take('if')) {
        const c = expr(), arms = []; let other = null; if (!is('then')) { const s = stmt(); s.end = prev().line; return { s: 'if', arms: [[c, [s]]], other, line }; }
        need('then'); arms.push([c, body('elseif', 'else', 'endif')]); while (take('elseif')) { const q = expr(); need('then'); arms.push([q, body('elseif', 'else', 'endif')]); } if (take('else')) other = body('endif'); need('endif'); return { s: 'if', arms, other, line };
      }
      if (take('test')) {   /* TEST x CASE 1, 2: … DEFAULT: … ENDTEST is read as a row of IF */
        const x = expr(), arms = []; let other = null;
        while (take('case')) { const l = prev().line, one = () => ({ o: '=', a: x, b: expr(), line: l }); let c = one(); while (take(',')) c = { o: 'or', a: c, b: one(), line: l }; need(':'); arms.push([c, body('case', 'default', 'endtest')]); }
        if (!arms.length) need('case'); if (take('default')) { need(':'); other = body('endtest'); } need('endtest'); return { s: 'if', arms, other, line };
      }
      if (take('return')) { need(';'); return { s: 'return', line }; }
      const n = name();
      if (is(':=', '{', '.')) { i--; const to = atom(); need(':='); const v = expr(); need(';'); return { s: 'let', to, v, line }; }
      const a = [], opt = {}; while (!is(';')) { if (take('\\')) { const o = name(); opt[o.k] = take(':=') ? expr() : true; take(','); } else { a.push(expr()); if (!take(',') && !is('\\')) break; } } need(';');
      if (n.k in INS && a.length !== INS[n.k]) fail(line, `${n.v} ska ha ${INS[n.k]} värden, men har ${a.length}.`, `${n.v} takes ${INS[n.k]} values but has ${a.length}.`);
      return { s: 'do', n: n.v, k: n.k, a, opt, line };
    };
    const prog = { data: [], procs: {} }, mod = take('module'); if (mod) { name(); if (take('(')) { while (!take(')')) i++; } }
    while (is('local', 'task', 'const', 'pers', 'var', 'proc')) {
      if (is('local') && k[i + 1]?.k === 'proc') i++;
      if (!is('proc')) { prog.data.push(data()); continue; }
      const line = cur().line; i++; const n = name(), par = []; need('('); if (!is(')')) do { take('var', 'inout', 'pers'); const ty = name(); if (!TYPES.includes(ty.k)) fail(ty.line, `Datatypen ${ty.v} finns inte i labbet.`, `The data type ${ty.v} is not available in the lab.`); par.push(name().k); } while (take(',')); need(')');
      const vars = []; while (is('var', 'const', 'pers')) vars.push(data()); const d = body('endproc'), close = need('endproc').line;
      if (prog.procs[n.k]) fail(line, `Proceduren ${n.v} finns redan.`, `The procedure ${n.v} already exists.`); prog.procs[n.k] = { n: n.v, par, vars, d, line, close };
    }
    if (mod) need('endmodule'); if (i < k.length) fail(cur().line, `${cur().v} kan inte stå här.`, `${cur().v} cannot be placed here.`);
    if (!prog.procs.main) fail(1, 'Programmet behöver en PROC main() att starta i.', 'The program needs a PROC main() to start in.');
    const walk = l => l.forEach(s => { if (s.s === 'do' && !(s.k in INS) && !prog.procs[s.k]) fail(s.line, `Instruktionen ${s.n} finns inte i labbet.`, `The instruction ${s.n} is not available in the lab.`); (s.d ? [s.d] : s.arms ? [...s.arms.map(x => x[1]), s.other || []] : []).forEach(walk); });
    Object.values(prog.procs).forEach(p => walk(p.d)); return prog;
  };

  /* ---------- the running program ---------- */
  const FIELD = { trans: 0, rot: 1, robconf: 2, extax: 3, robax: 0, x: 0, y: 1, z: 2, rax_1: 0, rax_2: 1, rax_3: 2, rax_4: 3, rax_5: 4, rax_6: 5, v_tcp: 0, finep: 0, pzone_tcp: 1, tframe: 1 }, X9 = [9e9, 9e9, 9e9, 9e9, 9e9, 9e9];
  const KNOWN = { pi: Math.PI, high: 1, low: 0, tool0: [true, [[0, 0, 0], [1, 0, 0, 0]], [0]], tvacuum: [true, [[0, 0, 330], [1, 0, 0, 0]], [12]], wobj0: [false, true, '', [[0, 0, 0], [1, 0, 0, 0]], [[0, 0, 0], [1, 0, 0, 0]]], vmax: [5000, 500, 5000, 1000], fine: [true, 0], z0: [false, .3] };
  [5, 10, 20, 30, 40, 50, 60, 80, 100, 150, 200, 300, 400, 500, 600, 800, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 7000].forEach(v => { KNOWN['v' + v] = [v, 500, 5000, 1000]; }); [1, 5, 10, 15, 20, 30, 40, 50, 60, 80, 100, 150, 200].forEach(z => { KNOWN['z' + z] = [false, z]; });
  const copy = v => Array.isArray(v) ? v.map(copy) : v, rad = Math.PI / 180, trim = (v, d) => String(+(+v).toFixed(d));
  const nums = (v, n) => Array.isArray(v) && v.length >= n && v.slice(0, n).every(x => typeof x === 'number');
  const show = v => typeof v === 'string' ? v : typeof v === 'boolean' ? (v ? 'TRUE' : 'FALSE') : Array.isArray(v) ? '[' + v.map(show).join(',') + ']' : Math.abs(v) >= 1e7 ? v.toExponential().toUpperCase() : trim(v, 3);

  function* run(prog, io) {
    /* io: position() in mm, axes() in degrees, output(name), input(name), setOutput(name, value, line) */
    const all = new Map(); let depth = 0;
    const find = (n, env) => env.get(n.k) || all.get(n.k);
    const signal = n => n.o === 'id' && ['dovacuum', 'divacuumok'].includes(n.k) ? n.k : fail(n.line, 'Signalerna här heter doVacuum och diVacuumOK.', 'The signals here are doVacuum and diVacuumOK.');
    const out = n => signal(n) === 'dovacuum' ? n.k : fail(n.line, 'diVacuumOK är en ingång. Den går att läsa men inte att sätta.', 'diVacuumOK is an input. It can be read but not set.');
    const number = (n, env) => { const v = val(n, env); return typeof v === 'number' ? v : fail(n.line, 'Här behövs ett tal.', 'A number is needed here.'); };
    const truth = (n, env) => { const v = val(n, env); return typeof v === 'boolean' ? v : fail(n.line, 'Villkoret måste bli TRUE eller FALSE.', 'The condition must be TRUE or FALSE.'); };
    const target = (n, env) => { const v = val(n, env); if (!Array.isArray(v) || !nums(v[0], 3) || !nums(v[1], 4)) fail(n.line, 'Här behövs en position (robtarget).', 'A position (robtarget) is needed here.'); const [a, , , d] = v[1]; if (Math.abs(a) > .02 || Math.abs(d) > .02) fail(n.line, 'Verktyget pekar alltid rakt ner i labbet. Använd [0,0,1,0] som riktning.', 'The tool always points straight down in the lab. Use [0,0,1,0] as orientation.'); return v; };
    const FN = {
      offs: (a, n, env) => { const p = copy(target(a[0], env)); [1, 2, 3].forEach(i => { p[0][i - 1] += number(a[i], env); }); return p; },
      reltool: (a, n, env) => { const p = copy(target(a[0], env)); p[0][0] -= number(a[1], env); p[0][1] += number(a[2], env); p[0][2] -= number(a[3], env); return p; },
      crobt: () => [io.position().map(v => +v.toFixed(1)), [0, 0, 1, 0], [0, 0, 0, 0], X9], cjointt: () => [io.axes(), X9],
      abs: (a, n, env) => Math.abs(number(a[0], env)), sqrt: (a, n, env) => Math.sqrt(number(a[0], env)), sin: (a, n, env) => Math.sin(number(a[0], env) * rad), cos: (a, n, env) => Math.cos(number(a[0], env) * rad),
      round: (a, n, env) => Math.round(number(a[0], env)), trunc: (a, n, env) => Math.trunc(number(a[0], env)), valtostr: (a, n, env) => show(val(a[0], env)), numtostr: (a, n, env) => number(a[0], env).toFixed(number(a[1], env)), doutput: a => io.output(signal(a[0])),
      distance: (a, n, env) => { const p = a.map(x => val(x, env)); if (!p.every(x => nums(x, 3))) fail(n.line, 'Distance jämför två pos, till exempel p10.trans.', 'Distance compares two pos values, for example p10.trans.'); return Math.hypot(...p[0].map((v, i) => v - p[1][i])); }
    }, ARGS = { offs: 4, reltool: 4, crobt: 0, cjointt: 0, numtostr: 2, distance: 2 };
    const val = (n, env) => {
      if (n.o === 'val') return n.v; if (n.o === 'agg') return n.a.map(x => val(x, env));
      if (n.o === 'id') { const c = find(n, env); if (c) { if (c.v === undefined) fail(n.line, `${n.n} har inget värde ännu.`, `${n.n} has no value yet.`); return c.v; } if (n.k in KNOWN) return KNOWN[n.k]; if (n.k === 'divacuumok') return io.input(n.k); if (n.k === 'dovacuum') return io.output(n.k); fail(n.line, `${n.n} är inte deklarerad.`, `${n.n} is not declared.`); }
      if (n.o === 'at') { const a = val(n.a, env), i = number(n.i, env); if (!Array.isArray(a) || !(i in [0, ...a]) || i < 1) fail(n.line, `Plats ${i} finns inte. Listan har plats 1 till ${Array.isArray(a) ? a.length : 0}.`, `Index ${i} does not exist. The array has 1 to ${Array.isArray(a) ? a.length : 0}.`); return a[i - 1]; }
      if (n.o === 'field') { const a = val(n.a, env), v = Array.isArray(a) && n.f in FIELD ? a[FIELD[n.f]] : undefined; if (v === undefined) fail(n.line, `Fältet .${n.f} finns inte här.`, `The field .${n.f} does not exist here.`); return v; }
      if (n.o === 'call') { const f = Object.hasOwn(FN, n.k) && FN[n.k], q = n.k in ARGS ? ARGS[n.k] : 1; if (!f) fail(n.line, `Funktionen ${n.n} finns inte i labbet.`, `The function ${n.n} is not available in the lab.`); if (n.a.length !== q) fail(n.line, `${n.n} ska ha ${q} värden, men har ${n.a.length}.`, `${n.n} takes ${q} values but has ${n.a.length}.`); return f(n.a, n, env); }
      if (n.o === 'neg') return -number(n.a, env); if (n.o === 'not') return !truth(n.a, env); if (n.o === 'and') return truth(n.a, env) && truth(n.b, env); if (n.o === 'or') return truth(n.a, env) || truth(n.b, env); if (n.o === 'xor') return truth(n.a, env) !== truth(n.b, env);
      const a = val(n.a, env), b = val(n.b, env);
      if (n.o === '=') return show(a) === show(b); if (n.o === '<>') return show(a) !== show(b);
      if (n.o === '+' && typeof a === 'string' && typeof b === 'string') return a + b;
      if ((n.o === '+' || n.o === '-') && nums(a, 3) && nums(b, 3) && a.length === 3 && b.length === 3) return a.map((v, i) => n.o === '+' ? v + b[i] : v - b[i]);
      if (typeof a !== 'number' || typeof b !== 'number') fail(n.line, `${n.o} behöver två tal. Använd ValToStr() för att göra text av ett tal.`, `${n.o} needs two numbers. Use ValToStr() to turn a number into text.`);
      if (b === 0 && ['/', 'div', 'mod'].includes(n.o)) fail(n.line, 'Det går inte att dela med noll.', 'Division by zero.');
      return { '+': a + b, '-': a - b, '*': a * b, '/': a / b, div: Math.trunc(a / b), mod: a % b, '<': a < b, '>': a > b, '<=': a <= b, '>=': a >= b }[n.o];
    };
    const ZERO = { num: 0, dnum: 0, bool: false, string: '', pos: [0, 0, 0] };
    const declare = (d, into, env) => { const n = d.size ? number(d.size, env) : 0; let v = d.v ? copy(val(d.v, env)) : d.size ? Array.from({ length: n }, () => copy(ZERO[d.ty])) : copy(ZERO[d.ty]); if (d.size && (!Array.isArray(v) || v.length !== n)) fail(d.line, `Listan ${d.n} ska ha ${n} värden.`, `The array ${d.n} should have ${n} values.`);
      const want = { num: 'number', dnum: 'number', bool: 'boolean', string: 'string' }[d.ty]; if (want && !d.size && typeof v !== want) fail(d.line, `Värdet passar inte datatypen ${d.ty}.`, `The value does not fit the data type ${d.ty}.`); into.set(d.k, { v, c: d.kind === 'const', n: d.n }); };
    const store = (n, v, env) => {
      if (n.o === 'id') { const c = find(n, env); if (!c) fail(n.line, `${n.n} är inte deklarerad.`, `${n.n} is not declared.`); if (c.c) fail(n.line, `${n.n} är CONST och kan inte ändras. Använd VAR eller PERS.`, `${n.n} is CONST and cannot change. Use VAR or PERS.`); if (c.v !== undefined && typeof c.v !== typeof v) fail(n.line, `Värdet passar inte datatypen för ${n.n}.`, `The value does not fit the data type of ${n.n}.`); c.v = copy(v); return; }
      if (n.o !== 'at' && n.o !== 'field') fail(n.line, 'Det går inte att ge detta ett värde.', 'This cannot be given a value.');
      let r = n; while (r.a) r = r.a; const c = r.o === 'id' && find(r, env); if (!c || c.c) fail(n.line, `${r.n || ''} kan inte ändras.`, `${r.n || ''} cannot change.`); val(n, env); val(n.a, env)[n.o === 'at' ? number(n.i, env) - 1 : FIELD[n.f]] = copy(v);
    };
    const move = (s, env) => {
      const how = s.k.slice(4), a = s.a.slice(), sp = val(a[a.length - 3], env), zo = val(a[a.length - 2], env), tl = val(a[a.length - 1], env);
      if (!nums(sp, 1) || sp[0] <= 0) fail(s.line, 'Hastigheten ska vara till exempel v500.', 'The speed should be for example v500.'); if (!Array.isArray(zo) || typeof zo[0] !== 'boolean') fail(s.line, 'Zonen ska vara fine eller till exempel z50.', 'The zone should be fine or for example z50.'); if (!Array.isArray(tl) || !Array.isArray(tl[1])) fail(s.line, 'Verktyget ska vara tVacuum.', 'The tool should be tVacuum.');
      const w = s.opt.wobj ? val(s.opt.wobj, env) : KNOWN.wobj0; if (!Array.isArray(w) || !nums(w[3]?.[0], 3) || !nums(w[4]?.[0], 3)) fail(s.line, 'Arbetsobjektet ska vara wobj0 eller egen wobjdata.', 'The work object should be wobj0 or your own wobjdata.'); if ([w[3], w[4]].some(f => Math.abs(f[1][0]) < .9999)) fail(s.line, 'Vridna arbetsobjekt finns inte i labbet.', 'Rotated work objects are not available in the lab.');
      const o = tl[1][0], cup = p => [p[0][0] + w[3][0][0] + w[4][0][0] + o[0], p[0][1] + w[3][0][1] + w[4][0][1] - o[1], p[0][2] + w[3][0][2] + w[4][0][2] + o[2] - 330], e = { move: how, speed: sp[0], zone: zo[0] ? -1 : zo[1], line: s.line };
      if (how === 'absj') { const j = val(a[0], env); if (!Array.isArray(j) || !nums(j[0], 3)) fail(s.line, 'MoveAbsJ behöver en jointtarget.', 'MoveAbsJ needs a jointtarget.'); e.axes = j[0].slice(0, 3); } else { if (how === 'c') e.via = cup(target(a[0], env)); e.to = cup(target(a[how === 'c' ? 1 : 0], env)); } return e;
    };
    function* block(l, env, top) {
      for (const s of l) {
        yield { line: s.line, top: top ? s.end : 0 };
        if (s.s === 'let') store(s.to, val(s.v, env), env);
        else if (s.s === 'return') return 'return';
        else if (s.s === 'if') { const a = s.arms.find(x => truth(x[0], env)), d = a ? a[1] : s.other; if (d) { const r = yield* block(d, env); if (r) return r; } }
        else if (s.s === 'while') { while (truth(s.a, env)) { const r = yield* block(s.d, env); if (r) return r; yield { idle: 1 }; } }
        else if (s.s === 'for') { const a = number(s.a, env), b = number(s.b, env), c = s.c ? number(s.c, env) : a <= b ? 1 : -1; if (!c) fail(s.line, 'STEP kan inte vara 0.', 'STEP cannot be 0.'); const e2 = new Map(env); for (let i = a; c > 0 ? i <= b + 1e-9 : i >= b - 1e-9; i += c) { e2.set(s.v, { v: i, c: true, n: s.v }); const r = yield* block(s.d, e2); if (r) return r; yield { idle: 1 }; } }
        else if (s.k in INS) {
          if (s.k.startsWith('move')) yield move(s, env);
          else if (s.k === 'set' || s.k === 'reset') yield { out: out(s.a[0]), v: s.k === 'set' ? 1 : 0, line: s.line };
          else if (s.k === 'setdo') { const v = number(s.a[1], env); if (v !== 0 && v !== 1) fail(s.line, 'En digital signal är 0 eller 1.', 'A digital signal is 0 or 1.'); yield { out: out(s.a[0]), v, line: s.line }; }
          else if (s.k === 'waittime') yield { wait: Math.max(0, number(s.a[0], env)), still: !!s.opt.inpos };
          else if (s.k === 'waitdi' || s.k === 'waitdo') { const n = signal(s.a[0]), v = number(s.a[1], env); yield { until: () => (n === 'dovacuum' ? io.output(n) : io.input(n)) === v, line: s.line }; }
          else if (s.k === 'waituntil') yield { until: () => truth(s.a[0], env), line: s.line }; else if (s.k === 'waitrob') yield { wait: 0, still: true };
          else if (s.k === 'tpwrite') { let v = show(val(s.a[0], env)); if (s.opt.num) v += show(number(s.opt.num, env)); if (s.opt.bool) v += show(truth(s.opt.bool, env)); yield { say: v }; } else if (s.k === 'tperase') yield { erase: 1 };
          else if (['incr', 'decr', 'add'].includes(s.k)) store(s.a[0], number(s.a[0], env) + (s.k === 'add' ? number(s.a[1], env) : s.k === 'incr' ? 1 : -1), env);
          else if (s.k === 'exit') return 'exit'; else if (s.k === 'stop') yield { halt: 1, line: s.line };
        } else { const r = yield* call(prog.procs[s.k], s.a.map(x => copy(val(x, env))), s.line); if (r) return r; }
      }
    }
    function* call(p, args, line) {
      if (args.length !== p.par.length) fail(line, `${p.n} ska ha ${p.par.length} värden, men har ${args.length}.`, `${p.n} takes ${p.par.length} values but has ${args.length}.`); if (++depth > 60) fail(line, `${p.n} anropar sig själv för många gånger.`, `${p.n} calls itself too many times.`);
      const env = new Map(); p.par.forEach((n, i) => env.set(n, { v: args[i], n })); p.vars.forEach(d => declare(d, env, env)); const r = yield* block(p.d, env, p === prog.procs.main && depth === 1); depth--; return r === 'exit' ? r : undefined;
    }
    prog.data.forEach(d => declare(d, all, new Map())); yield* call(prog.procs.main, [], prog.procs.main.line);
  }
  root.Rapid = { parse, run, RapidError, X9 };
})(typeof window === 'undefined' ? globalThis : window);
