/* The account and certificate pages. edu.js has the progress itself; the server is account/app.php. */
(() => {
  const { $, m_, el, IDS, read, save, unpack, paint, parts, bake, call, everything, take, hello } = window.Edu, sv = document.documentElement.lang === 'sv';
  const WHY = {
    limit: m_('Too many attempts. Wait an hour and try again.', 'För många försök. Vänta en timme och prova igen.'), email: m_('Type a complete e-mail address, for example name@example.com.', 'Skriv en hel e-postadress, till exempel namn@example.com.'),
    human: m_('The robot check failed. Try again.', 'Robotkontrollen misslyckades. Prova igen.'), mail: m_('The e-mail could not be sent. Try again in a few minutes.', 'Mejlet kunde inte skickas. Prova igen om några minuter.'),
    code: m_('That code is not right. Look in the latest e-mail and try again.', 'Koden stämmer inte. Titta i det senaste mejlet och prova igen.'), old: m_('The code no longer works. Press Start again to get a new one.', 'Koden gäller inte längre. Tryck på Börja om för att få en ny.'),
    name: m_('Type your name with letters.', 'Skriv ditt namn med bokstäver.'), late: m_('The name can only be changed during the first seven days.', 'Namnet kan bara ändras under de första sju dagarna.'), unfinished: m_('Something in the course is not done yet.', 'Något i kursen är inte klart än.'), unknown: m_('There is no certificate with that number.', 'Det finns inget intyg med det numret.'),
    login: m_('You have been logged out. Log in again.', 'Du har loggats ut. Logga in igen.') }, FAIL = m_('Something went wrong. Check your connection and try again.', 'Något gick fel. Kontrollera uppkopplingen och prova igen.');
  const say = (box, ok, text) => { box.className = 'res ' + (ok ? 'ok' : 'bad'); box.textContent = text; }, why = e => WHY[e.message] || FAIL;
  const busy = async (btn, f) => { btn.disabled = true; try { return await f(); } finally { btn.disabled = false; } };

  const acc = $('.acc'); if (acc) {
    const S = ['in', 'code', 'ask', 'me'], NEED = JSON.parse($('.needs', acc).textContent), sec = n => $('.s-' + n, acc), show = n => { $('.wait', acc).hidden = n !== 'wait'; S.forEach(x => { sec(x).hidden = x !== n; }); if (n === 'me') { $('[data-title]').textContent = m_('My account', 'Mitt konto'); $('[data-lead]').hidden = true; } };
    let token = null, me = null, widget = null, course = null; try { token = JSON.parse(sessionStorage.getItem('ask')); } catch { } const keep = t => { token = t; try { t ? sessionStorage.setItem('ask', JSON.stringify(t)) : sessionStorage.removeItem('ask'); } catch { } };

    /* step 1: the address. The robot check is loaded only here */
    const local = location.hostname.endsWith('.localhost'), robot = () => { if (local || widget !== null || $('#tsapi')) return; window.onTurnstile = () => { widget = window.turnstile.render($('.ts', acc), { sitekey: acc.dataset.key, action: 'account', theme: 'light', size: 'flexible', language: m_('en', 'sv') }); }; const s = el('script'); s.id = 'tsapi'; s.async = true; s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=onTurnstile'; document.head.append(s); };
    const start = () => { keep(null); robot(); show('in'); }, sent = () => { $('.sent', acc).textContent = m_(`We have sent a code to ${token.mail}.`, `Vi har skickat en kod till ${token.mail}.`); $('.agree', acc).hidden = true; $('#agree').checked = false; $('#code').value = ''; $('.s-code .btn', acc).textContent = m_('Log in', 'Logga in'); $('.s-code .res', acc).textContent = ''; show('code'); $('#code').focus(); };
    $('.s-in form', acc).addEventListener('submit', e => { e.preventDefault(); const f = e.target, res = $('.res', f), mail = $('#mail').value.trim(), human = local ? 'dev' : widget !== null && window.turnstile.getResponse(widget); res.textContent = '';
      if (!$('#mail').checkValidity() || !mail) { say(res, false, WHY.email); $('#mail').focus(); return; } if (!human) { say(res, false, m_('Wait for the robot check to finish, then press the button again.', 'Vänta tills robotkontrollen är klar och tryck sedan på knappen igen.')); return; }
      busy($('.btn', f), async () => { try { const d = await call('ask', { email: mail, human }); keep({ token: d.token, mail }); sent(); } catch (x) { say(res, false, why(x)); } if (widget !== null) window.turnstile.reset(widget); }); });

    /* step 2: the code, and for somebody new the age */
    $('.s-code form', acc).addEventListener('submit', e => { e.preventDefault(); const f = e.target, res = $('.res', f), code = $('#code').value.replace(/\D/g, ''), fresh = !$('.agree', f).hidden; res.textContent = '';
      if (code.length !== 6) { say(res, false, m_('Type all six digits.', 'Skriv alla sex siffrorna.')); $('#code').focus(); return; } if (fresh && !$('#agree').checked) { say(res, false, m_('Tick the box to make an account.', 'Kryssa i rutan för att skapa ett konto.')); $('#agree').focus(); return; }
      busy($('.btn', f), async () => { try { const d = await call('login', { token: token.token, code, agree: fresh }); if (d.new) { $('.agree', f).hidden = false; $('.btn', f).textContent = m_('Create my account', 'Skapa mitt konto'); $('#agree').focus(); return; } keep(null); me = d; mine(); } catch (x) { say(res, false, why(x)); } }); });
    $('.again', acc).addEventListener('click', start);

    /* step 3: is what this browser holds yours? Otherwise somebody else's lessons could end up in your account */
    const extra = () => Object.keys(IDS).reduce((n, c) => { const there = unpack(c, me.progress[c] || ''); return n + [...read(c)].filter(x => !there.has(x)).length; }, 0), wipe = () => Object.keys(IDS).forEach(c => bake('q_' + c, '', 0));
    const mine = () => { const n = extra(); if (!n || document.cookie.includes('edu_in=1')) { join(); return; } $('.s-ask .q', acc).textContent = m_(`This browser holds ${n} finished ${n === 1 ? 'step' : 'steps'} that your account does not have. Did you do ${n === 1 ? 'it' : 'them'}?`, `I den här webbläsaren finns ${n} klara steg som inte finns i ditt konto. Är det du som har gjort dem?`); show('ask'); };
    const join = async () => { show('wait'); try { const d = await call('sync', { progress: everything() }); me.progress = d.progress; take(d.progress); hello(); dash(); } catch (x) { if (x.message === 'login') { start(); say($('.s-in .res', acc), false, WHY.login); } else { dash(); say($('.s-me .res', acc), false, why(x)); } } };
    $('.yes', acc).addEventListener('click', join); $('.no', acc).addEventListener('click', () => { wipe(); join(); });

    /* logged in */
    const dash = () => { show('me'); $('.mail', acc).textContent = me.email; paint();
      acc.querySelectorAll('[data-cert]').forEach(li => { const c = li.dataset.cert, N = NEED[c], p = read(c), left = N.need.filter(x => !p.has(x[0])), had = me.certs.find(x => x.course === c), act = $('.act', li), box = $('.left', li); act.replaceChildren(); box.replaceChildren(); $('.pbar', li).hidden = !!had;
        if (had) { const a = el('a', 'btn', m_('Open the certificate', 'Öppna intyget')); a.href = `${location.pathname.replace(/account$/, 'certificate')}?n=${had.no}`; act.append(a); box.textContent = had.name; if (had.issued > Date.now() / 1000 - 7 * 86400) { const b = el('button', 'zero', m_('Change the name', 'Ändra namnet')); b.type = 'button'; b.onclick = () => ask(c, had.name, b); act.append(b); } }
        else if (!left.length) { const b = el('button', 'btn', m_('Get my certificate', 'Hämta mitt intyg')); b.type = 'button'; b.onclick = () => ask(c, '', b); act.append(b); box.textContent = m_('Well done, the course is complete.', 'Bra jobbat, kursen är klar.'); }
        else { const a = el('a', '', left[0][2]); a.href = left[0][1]; box.append(m_('Next: ', 'Nästa: '), a); } }); };
    const form = $('.name', acc); let from = null; const ask = (c, name, b) => { course = c; from = b; $('h3', form).textContent = m_(`Certificate: ${NEED[c].t}`, `Kursintyg: ${NEED[c].t}`); $('#name').value = name; $('.res', form).textContent = ''; form.hidden = false; $('#name').focus(); form.scrollIntoView({ block: 'center' }); };
    $('.stop', form).addEventListener('click', () => { form.hidden = true; if (from) from.focus(); });
    form.addEventListener('submit', e => { e.preventDefault(); const res = $('.res', form); busy($('.btn', form), async () => { try { await call('sync', { progress: everything() }); const d = await call('cert', { course, name: $('#name').value }); location.href = `${location.pathname.replace(/account$/, 'certificate')}?n=${d.no}`; } catch (x) { say(res, false, why(x)); } }); });
    $('.out', acc).addEventListener('click', e => busy(e.target, async () => { try { await call('sync', { progress: everything() }); } catch (x) { if (x.message !== 'login') { say($('.s-me .res', acc), false, m_('Your latest progress could not be saved, so you are still logged in. Try again.', 'Dina senaste framsteg kunde inte sparas, så du är fortfarande inloggad. Prova igen.')); return; } } try { await call('logout'); } catch { say($('.s-me .res', acc), false, FAIL); return; } wipe(); location.reload(); }));
    $('.get', acc).addEventListener('click', e => busy(e.target, async () => { try { const d = await call('data'), a = el('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(d, null, 2)], { type: 'application/json' })); a.download = m_('my-data.json', 'mina-uppgifter.json'); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1000); } catch (x) { say($('.s-me .res', acc), false, why(x)); } }));
    $('.sure', acc).addEventListener('change', e => { $('.del', acc).disabled = !e.target.checked; });
    $('.del', acc).addEventListener('click', e => busy(e.target, async () => { try { await call('delete', { sure: true }); keep(null); location.reload(); } catch (x) { say($('.s-me .res', acc), false, why(x)); } }));

    show('wait'); call('me').then(d => { me = d; mine(); }).catch(x => { if (x.message === 'login' && token) sent(); else start(); hello(); if (x.message !== 'login') say($('.s-in .res', acc), false, FAIL); });
  }

  /* certificate: shown to anybody who has the number */
  const cp = $('.certp'); if (cp) {
    const out = $('.show', cp), top = $('.ask', cp), res = $('.ask .res', cp), look = async no => { no = no.trim().toUpperCase().replace(/[^0-9A-Z]/g, '').replace(/^EDU(.{5})(.{5})$/, 'EDU-$1-$2'); $('#no').value = no; try { const r = await fetch('/api.php?cert=' + encodeURIComponent(no)), c = await r.json(); if (!r.ok) throw Error(c.error); const f = c.facts, l = m_('en', 'sv'), t = (s, x) => { $(s, out).textContent = x; };
      t('.who', c.name); t('.crse', f.title[l]); t('.no', c.no); t('.date', new Date(c.issued * 1000).toLocaleDateString(m_('en-GB', 'sv-SE'), { day: 'numeric', month: 'long', year: 'numeric' })); t('.facts', m_(`${f.lessons} core lessons, 4 projects and 4 tests. About ${f.hours} hours of work.`, `${f.lessons} kärnlektioner, 4 projekt och 4 prov. Ungefär ${f.hours} timmars arbete.`));
      $('.skl', out).replaceChildren(...f.can[l].map(x => el('li', '', x[0].toUpperCase() + x.slice(1)))); $('.big', out).replaceChildren($(`[data-icon="${c.course}"]`, cp).content.cloneNode(true)); top.hidden = true; out.hidden = false; document.title = `${c.name}, ${f.title[l]}`; const u = `${location.pathname}?n=${c.no}`; if (location.pathname + location.search !== u) history.replaceState(null, '', u); const o = $('.lang'); if (o && !o.search) o.href += `?n=${c.no}`; } catch (x) { say(res, false, why(x)); } };
    $('form', cp).addEventListener('submit', e => { e.preventDefault(); res.textContent = ''; busy($('.ask .btn', cp), () => look($('#no').value)); }); const n = new URLSearchParams(location.search).get('n'); if (n) look(n);
    $('.prt', cp).addEventListener('click', () => print()); $('.cpy', cp).addEventListener('click', async () => { try { await navigator.clipboard.writeText(location.href); say($('.show .res', cp), true, m_('The link is copied.', 'Länken är kopierad.')); } catch { say($('.show .res', cp), false, m_('Copy the address at the top of the browser.', 'Kopiera adressen högst upp i webbläsaren.')); } });
  }
})();
