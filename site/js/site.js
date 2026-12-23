(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* menu */
  const burger = $('.burger'), nav = $('.nav');
  const menu = open => {
    nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open);
    burger.textContent = open ? burger.dataset.close : burger.dataset.open;
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => menu(!nav.classList.contains('open')));
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { menu(false); burger.focus(); } });
  matchMedia('(min-width:900px)').addEventListener('change', () => menu(false));

  /* things that react to being seen */
  const once = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); once.unobserve(e.target); } }), { threshold: .2, rootMargin: '0px 0px -6% 0px' });
  $$('.rv,.cap').forEach(el => once.observe(el));
  const loop = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('in', e.isIntersecting)));
  $$('.art').forEach(el => loop.observe(el));

  /* ---------- robot arm: real two-link inverse kinematics ---------- */
  const stage = $('.stage');
  if (stage) {
    const svg = $('svg.robot', stage), S = { x: 650, y: 400 }, L1 = 300, L2 = 260, GRIP = 64, FLOOR = 580, H = 46, TRAVEL = 214, X = [140, 385];
    const link = (L, a, b) => { const t = Math.acos((a - b) / L), c = Math.cos(t), s = Math.sin(t);
      return `M${a * c} ${-a * s}L${L + b * c} ${-b * s}A${b} ${b} 0 0 1 ${L + b * c} ${b * s}L${a * c} ${a * s}A${a} ${a} 0 1 1 ${a * c} ${-a * s}Z`; };
    $('.l1 path', svg).setAttribute('d', link(L1, 42, 30)); $('.l2 path', svg).setAttribute('d', link(L2, 30, 19));
    const g1 = $('.l1', svg), g2 = $('.l2', svg), gw = $('.grip', svg), jaws = $$('.jaw', svg), cable = $('.cable', svg);
    const blocks = $$('.blk', svg).map((el, i) => ({ el, x: X[0], y: 0 })), N = blocks.length;
    blocks.forEach((k, i) => { k.y = FLOOR - H * (N - i); });                              // PLC on top, cloud at the bottom
    const pos = { x: 480, y: 170 };
    if (calm) blocks.forEach((k, i) => { k.x = X[1]; k.y = FLOOR - H * (i + 1); });          // still picture: the finished stack
    let held = null, grip = 1, side = calm ? 1 : 0, queue = [], step = null, t0 = 0, from = null, aim = null, raf = 0, last = 0, seen = true, user = calm;

    const draw = () => {
      let dx = pos.x - S.x, dy = pos.y - S.y, d = Math.hypot(dx, dy), m = L1 + L2 - 4;
      if (d > m) { dx *= m / d; dy *= m / d; d = m; }
      const a = Math.atan2(dy, dx) + Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d));
      const ex = S.x + L1 * Math.cos(a), ey = S.y + L1 * Math.sin(a), wx = S.x + dx, wy = S.y + dy, b = Math.atan2(wy - ey, wx - ex), D = 180 / Math.PI;
      g1.setAttribute('transform', `translate(${S.x} ${S.y}) rotate(${a * D})`);
      g2.setAttribute('transform', `translate(${ex} ${ey}) rotate(${b * D})`);
      gw.setAttribute('transform', `translate(${wx} ${wy})`);
      jaws[0].setAttribute('transform', `translate(${-10 * grip} 0)`); jaws[1].setAttribute('transform', `translate(${10 * grip} 0)`);
      cable.setAttribute('d', `M${S.x + 30} ${S.y - 20}Q${(S.x + ex) / 2 + 70} ${(S.y + ey) / 2 - 60} ${ex + 6} ${ey - 26}T${wx + 12} ${wy - 14}`);
      if (held) { held.x = wx; held.y = wy + GRIP; }
      blocks.forEach(k => k.el.setAttribute('transform', `translate(${k.x} ${k.y})`));
    };
    const plan = () => {                        // unstack one side, stack the other: the order reverses
      const order = blocks.map((k, i) => side === 0 ? i : N - 1 - i), A = X[side], B = X[1 - side];
      order.forEach((n, i) => {
        const up = FLOOR - H * (N - i) - GRIP, down = FLOOR - H * (i + 1) - GRIP;
        queue.push({ x: A, y: TRAVEL, ms: 680 }, { x: A, y: up, ms: 330 + (up - TRAVEL) * 1.6 }, { grab: n, ms: 170 }, { x: A, y: TRAVEL, ms: 330 + (up - TRAVEL) * 1.6 },
          { x: B, y: TRAVEL, ms: 680 }, { x: B, y: down, ms: 330 + (down - TRAVEL) * 1.6 }, { drop: B, ms: 170 }, { x: B, y: TRAVEL, ms: 330 + (down - TRAVEL) * 1.4 });
      });
      queue.push({ x: 455, y: 165, ms: 700 }, { ms: 2600 }); side = 1 - side;
    };
    const ease = t => t * t * t * (t * (6 * t - 15) + 10);
    const begin = now => { if (!queue.length) plan(); step = queue.shift(); from = { x: pos.x, y: pos.y, grip }; t0 = now; if (step.grab != null) held = blocks[step.grab]; };
    const tick = now => {
      const dt = Math.min(40, now - last); last = now;
      if (aim) { const k = 1 - Math.exp(-dt / 110); pos.x += (aim.x - pos.x) * k; pos.y += (aim.y - pos.y) * k; }
      else {
        if (!step) begin(now);
        const t = Math.min(1, (now - t0) / step.ms), e = ease(t);
        if (step.x != null) { pos.x = from.x + (step.x - from.x) * e; pos.y = from.y + (step.y - from.y) * e; }
        if (step.grab != null) grip = 1 - e; if (step.drop != null) grip = e;
        if (t === 1) { if (step.drop != null) held = null; step = null; }
      }
      draw(); raf = requestAnimationFrame(tick);
    };
    let stopped = 0;
    const run = () => { const on = seen && !user && !document.hidden;
      if (on && !raf) { const n = performance.now(); if (step) t0 += n - stopped; last = n; raf = requestAnimationFrame(tick); }
      if (!on && raf) { cancelAnimationFrame(raf); raf = 0; stopped = performance.now(); } };
    draw();
    new IntersectionObserver(e => { seen = e[0].isIntersecting; run(); }).observe(stage);
    document.addEventListener('visibilitychange', run);
    const btn = $('.pause', stage), label = () => { stage.classList.toggle('paused', user); btn.setAttribute('aria-label', user ? btn.dataset.play : btn.dataset.pause); };
    btn.addEventListener('click', () => { user = !user; label(); run(); }); label();

    /* the arm follows a mouse, then picks its job up where it left off */
    if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
      svg.addEventListener('pointermove', e => {
        if (user || (step && (step.grab != null || step.drop != null))) return;
        if (!aim && pos.y > TRAVEL + 4) return;             // finish the vertical move first
        const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());
        aim = { x: Math.max(150, Math.min(560, p.x)), y: Math.max(70, Math.min(TRAVEL, p.y - 30)) };
      });
      svg.addEventListener('pointerleave', () => {
        if (!aim) return; aim = null;
        if (step) { if (step.x != null) queue.unshift({ x: step.x, y: TRAVEL, ms: 700 }, step); else queue.unshift({ x: 455, y: 165, ms: 500 }, step); step = null; }
      });
    }
  }

  /* ---------- career timing diagram ---------- */
  $$('.td').forEach(td => {
    const body = $('.td-body', td), scan = $('.scan', td), tag = $('.scan b', td), rows = $$('.td-row', td), Y0 = 2016, N = 11;
    const months = td.dataset.months.split(',');
    const at = f => {
      f = Math.max(0, Math.min(.9999, f)); const y = Y0 + f * N;
      scan.style.setProperty('--x', f * 100 + '%'); tag.textContent = `${months[Math.floor(y % 1 * 12)]} ${Math.floor(y)}`;
      rows.forEach(r => r.classList.toggle('hot', y >= +r.dataset.a && y < +r.dataset.b));
    };
    const move = e => { const r = scan.getBoundingClientRect(); at((e.clientX - r.left) / r.width); };
    const REST = (2023.25 - Y0) / N;                         // a month where several signals are high
    if (calm) { at(REST); body.addEventListener('pointermove', move); return; }
    body.style.setProperty('--p', '0%'); at(0);
    const io = new IntersectionObserver(es => {
      if (!es[0].isIntersecting) return; io.disconnect(); const t0 = performance.now();
      const sweep = n => { const t = Math.min(1, (n - t0) / 2600), e = t < .5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2;
        body.style.setProperty('--p', e * 100 + '%'); at(e);
        if (t < 1) return requestAnimationFrame(sweep);
        let own = false; const take = e => { own = true; move(e); };
        body.addEventListener('pointermove', take); body.addEventListener('pointerdown', take);
        const t1 = performance.now(), back = n => { const k = Math.min(1, (n - t1) / 900), q = 1 - (1 - k) ** 3; if (own) return; at(1 + (REST - 1) * q); if (k < 1) requestAnimationFrame(back); };
        requestAnimationFrame(back); };
      requestAnimationFrame(sweep);
    }, { threshold: .3 });
    io.observe(body);
  });

  /* ---------- Linux troubleshooting: replays a repair, one command at a time ---------- */
  $$('.fix').forEach(box => {
    if (calm) return;                                        // still picture: the finished repair
    const lines = $$('.ln', box), steps = $$('.steps li', box), btn = $('.again', box), T = box.dataset, full = lines.map(l => l.textContent);
    let plan = [], i = 0, timer = 0, seen = false, paused = false;
    const type = (l, s, n) => { l.textContent = s.slice(0, n); if (n < s.length) { const u = document.createElement('u'); u.textContent = s.slice(n); l.append(u); } };
    const reset = () => {
      lines.forEach((l, k) => { l.textContent = full[k]; l.className = l.className.replace(/ (wait|now)/g, '') + ' wait'; });
      steps.forEach(s => s.classList.add('wait')); box.classList.add('down'); plan = []; i = 0;
      lines.forEach((l, k) => {
        const s = full[k], cmd = l.classList.contains('c'), last = k === lines.length - 1;
        plan.push([cmd ? 750 : 420, () => {
          lines.forEach(x => x.classList.remove('now')); l.classList.remove('wait');
          if (cmd) { l.classList.add('now'); type(l, s, 0); }
          steps[l.dataset.s].classList.remove('wait');
          if (last) box.classList.remove('down');
        }]);
        if (cmd) for (let n = 1; n <= s.length; n++) plan.push([34, () => type(l, s, n)]);
      });
    };
    const label = () => { btn.textContent = i >= plan.length ? T.again : paused ? T.play : T.pause; box.classList.toggle('still', paused); };
    const next = () => { clearTimeout(timer); if (!seen || paused || i >= plan.length) return label(); timer = setTimeout(() => { plan[i++][1](); next(); }, plan[i][0]); };
    btn.hidden = false; reset(); label();
    btn.addEventListener('click', () => { if (i >= plan.length) { reset(); paused = false; } else paused = !paused; label(); next(); });
    new IntersectionObserver(es => { seen = es[0].isIntersecting; next(); }, { threshold: .35 }).observe(box);
  });

  /* ---------- email address, shown only when a person asks for it ---------- */
  let shown = '';
  const address = () => {
    const b = $('[data-m]');
    return b ? b.dataset.m.match(/../g).reverse().map(h => String.fromCharCode(parseInt(h, 16) ^ 42)).join('') : shown;
  };
  $$('[data-m]').forEach(b => b.addEventListener('click', ev => {
    if (!ev.isTrusted) return;                               // ignore clicks made by scripts
    shown = address();
    const a = document.createElement('a');
    a.className = 'go'; a.href = 'mailto:' + shown; a.textContent = shown;
    b.replaceWith(a); a.focus();
  }));

  /* ---------- contact form ---------- */
  const form = $('#contact');
  if (form) {
    const note = $('.note', form), btn = $('button', form), T = form.dataset;
    const ok = f => { const v = f.checkValidity() && f.value.trim() !== ''; f.setAttribute('aria-invalid', !v); return v; };
    const fields = $$('input,textarea', form);
    fields.forEach(f => f.addEventListener('blur', () => { if (f.value || f.hasAttribute('aria-invalid')) ok(f); }));
    form.addEventListener('submit', async e => {
      e.preventDefault(); note.textContent = '';
      const bad = fields.filter(f => !ok(f)); if (bad.length) return bad[0].focus();
      const text = btn.textContent; btn.disabled = true; btn.textContent = T.sending;
      let good = false;
      try {
        const r = await fetch('/api/contact.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...Object.fromEntries(new FormData(form)), language: document.documentElement.lang }) });
        good = r.ok && (await r.json()).success === true;
      } catch { }
      note.className = 'note' + (good ? '' : ' bad'); note.textContent = good ? T.ok : T.fail.replace('%', address());
      if (good) { form.reset(); fields.forEach(f => f.removeAttribute('aria-invalid')); }
      btn.disabled = false; btn.textContent = text;
    });
  }
})();
