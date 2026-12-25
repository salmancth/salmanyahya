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
    /* Cloudflare Turnstile: the server only accepts a message with a fresh token */
    const ts = $('.ts', form); let widget = null;
    window.onTurnstile = () => { widget = window.turnstile.render(ts, { sitekey: ts.dataset.key, action: 'contact', theme: 'light', size: 'flexible', language: document.documentElement.lang }); };
    const api = document.createElement('script');
    api.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=onTurnstile'; api.async = true;
    document.head.append(api);
    form.addEventListener('submit', async e => {
      e.preventDefault(); note.textContent = '';
      const bad = fields.filter(f => !ok(f)); if (bad.length) return bad[0].focus();
      if (widget === null || !window.turnstile.getResponse(widget)) {
        note.className = 'note bad'; note.textContent = widget === null ? T.fail.replace('%', address()) : T.human; return;
      }
      const text = btn.textContent; btn.disabled = true; btn.textContent = T.sending;
      let good = false;
      try {
        const r = await fetch('/api/contact.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...Object.fromEntries(new FormData(form)), language: document.documentElement.lang }) });
        good = r.ok && (await r.json()).success === true;
      } catch { }
      note.className = 'note' + (good ? '' : ' bad'); note.textContent = good ? T.ok : T.fail.replace('%', address());
      if (good) { form.reset(); fields.forEach(f => f.removeAttribute('aria-invalid')); }
      window.turnstile.reset(widget);                        // a token works only once
      btn.disabled = false; btn.textContent = text;
    });
  }
})();
