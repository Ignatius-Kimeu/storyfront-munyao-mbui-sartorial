/* Munyao Mbui Sartorial: shared site behaviour.
   The order lives only in this browser (localStorage) until the visitor sends it on WhatsApp. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  let io;
  const KEY = 'mms-order';
  const subs = new Set();
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch { return []; } };
  const write = (v) => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch {} subs.forEach(f => f(v)); };
  const O = window.ORDER = {
    all: read,
    has: (k) => read().some(x => x.k === k),
    toggle(k, data) { const c = read(), i = c.findIndex(x => x.k === k); if (i < 0) c.push({ k, qty: 1, ...data }); else c.splice(i, 1); write(c); return i < 0; },
    set(k, field, val) { const c = read(), it = c.find(x => x.k === k); if (!it) return; it[field] = val; write(c); },
    qty(k, d) { const c = read(), it = c.find(x => x.k === k); if (!it) return; it.qty = Math.max(1, Math.min(99, it.qty + d)); write(c); },
    remove(k) { write(read().filter(x => x.k !== k)); },
    on(fn) { subs.add(fn); fn(read()); },
  };
  window.addEventListener('storage', e => { if (e.key === KEY) subs.forEach(f => f(read())); });
  window.IMG = (n, w = 800) => `assets/img/${n.startsWith('mm-') ? 'p' : 'f'}/${n}-${w}.webp`;

  /* header */
  O.on(items => { $$('.tray .ct').forEach(el => { el.textContent = items.length; el.classList.toggle('z', !items.length); }); });
  const burger = $('.burger'), nav = $('.nav');
  burger && burger.addEventListener('click', () => { const o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o); document.body.classList.toggle('nav-open', o); });
  const hdr = $('.hdr'); const onScroll = () => hdr && hdr.classList.toggle('solid', scrollY > 30); onScroll(); addEventListener('scroll', onScroll, { passive: true });

  /* toast */
  let tt;
  const toast = (msg) => {
    let t = $('.toast'); if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
    t.innerHTML = `<span>${msg}</span><a href="order.html">View order →</a>`;
    requestAnimationFrame(() => t.classList.add('show'));
    clearTimeout(tt); tt = setTimeout(() => t.classList.remove('show'), 3200);
    $$('.tray').forEach(b => { b.classList.remove('bump'); void b.offsetWidth; b.classList.add('bump'); });
  };

  /* add-to-order buttons (fabrics + services) */
  const plus = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>';
  const tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';
  const paintAdd = (b) => { const on = O.has(b.dataset.k); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.innerHTML = (on ? tick : plus) + '<span>' + (on ? (b.dataset.on || 'In your order') : (b.dataset.off || 'Add to order')) + '</span>'; };
  document.addEventListener('click', e => {
    const b = e.target.closest('.add[data-k]'); if (!b) return;
    const added = O.toggle(b.dataset.k, { type: b.dataset.type, id: b.dataset.id });
    $$(`.add[data-k="${b.dataset.k}"]`).forEach(paintAdd);
    if (added) toast(`${b.dataset.name} added to your order`);
  });

  /* fabric cards + filter */
  const fabCard = (f) => `
    <article class="fab-card rv" id="${f.id}" data-cat="${f.cat}">
      <div class="sw"><img src="${IMG(f.id, 400)}" srcset="${IMG(f.id, 400)} 400w, ${IMG(f.id, 800)} 800w" sizes="(max-width:640px) 46vw, 280px" alt="${f.name} fabric swatch" loading="lazy" width="400" height="400"></div>
      <div class="bd"><span class="wv">${f.weave}</span><h3>${f.name}</h3><p>${f.blurb}</p>
        <div class="best">${f.best.map(x => `<span>${x}</span>`).join('')}</div>
        <button type="button" class="add" data-k="fabric|${f.id}" data-type="fabric" data-id="${f.id}" data-name="${f.name}"></button></div>
    </article>`;
  $$('[data-fabrics]').forEach(el => {
    const only = el.dataset.fabrics ? el.dataset.fabrics.split(',') : null;
    el.innerHTML = FABRICS.filter(f => !only || only.includes(f.id)).map(fabCard).join('');
  });
  $$('[data-fcats]').forEach(el => {
    el.innerHTML = FCATS.map(([k, l], i) => `<button type="button" data-c="${k}" class="${i ? '' : 'on'}" aria-pressed="${!i}">${l}</button>`).join('');
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', el).forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
      $$('.fab-card').forEach(c => { c.hidden = b.dataset.c !== 'all' && c.dataset.cat !== b.dataset.c; });
    });
  });

  /* service cards */
  const svcCard = (s, i) => `
    <article class="svc rv${i % 2 ? ' flip' : ''}" id="${s.id}">
      <div class="ph"><img src="${IMG(s.p)}" srcset="${IMG(s.p, 480)} 480w, ${IMG(s.p)} 800w" sizes="(max-width:800px) 92vw, 520px" alt="${s.name} by Munyao Mbui Sartorial" loading="lazy" width="800" height="600"></div>
      <div class="bd"><span class="eyebrow">${s.tag}</span><h3>${s.name}</h3><p>${s.blurb}</p>
        <ul class="feat">${s.items.map(x => `<li>${x}</li>`).join('')}</ul>
        <div class="row"><button type="button" class="add" data-k="service|${s.id}" data-type="service" data-id="${s.id}" data-name="${s.name}"></button><span class="price">Price on request</span></div></div>
    </article>`;
  $$('[data-services]').forEach(el => {
    const only = el.dataset.services ? el.dataset.services.split(',') : null;
    el.innerHTML = SERVICES.filter(s => !only || only.includes(s.id)).map(svcCard).join('');
  });
  $$('[data-svc-tiles]').forEach(el => {
    el.innerHTML = SERVICES.filter(s => el.dataset.svcTiles.split(',').includes(s.id)).map(s => `
      <a class="tile rv" href="services.html#${s.id}"><img src="${IMG(s.p, 480)}" srcset="${IMG(s.p, 480)} 480w, ${IMG(s.p)} 800w" sizes="(max-width:640px) 92vw, 380px" alt="" loading="lazy" width="480" height="600"><span><small>${s.tag}</small><b>${s.name}</b></span></a>`).join('');
  });
  O.on(() => $$('.add[data-k]').forEach(paintAdd));

  /* gallery + lightbox */
  $$('[data-gallery]').forEach(el => {
    const lim = +el.dataset.gallery || 99;
    el.innerHTML = GALLERY.slice(0, lim).map(([p, c, a], i) => `<figure class="gi rv" data-c="${c}"><button type="button" data-i="${i}" aria-label="Open photo: ${a}"><img src="${IMG(p, 480)}" srcset="${IMG(p, 480)} 480w, ${IMG(p)} 800w" sizes="(max-width:640px) 46vw, 300px" alt="${a}" loading="lazy"></button></figure>`).join('');
  });
  $$('[data-gcats]').forEach(el => el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    $$('button', el).forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    $$('.gi').forEach(g => { g.hidden = b.dataset.c !== 'all' && g.dataset.c !== b.dataset.c; });
  }));
  let lb, li = 0;
  const shown = () => $$('.gi:not([hidden]) button').map(b => +b.dataset.i);
  const openLb = (i) => {
    if (!lb) {
      lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
      lb.innerHTML = '<button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous">‹</button><img alt=""><button class="nx" aria-label="Next">›</button><p></p>';
      document.body.appendChild(lb);
      lb.addEventListener('click', e => { if (e.target === lb || e.target.closest('.x')) closeLb(); if (e.target.closest('.pv')) step(-1); if (e.target.closest('.nx')) step(1); });
      addEventListener('keydown', e => { if (!lb.classList.contains('show')) return; if (e.key === 'Escape') closeLb(); if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });
    }
    li = i; const [p, , a] = GALLERY[i]; $('img', lb).src = IMG(p, 1280); $('img', lb).alt = a; $('p', lb).textContent = a;
    lb.classList.add('show'); document.body.style.overflow = 'hidden'; $('.x', lb).focus();
  };
  const step = (d) => { const s = shown(), k = s.indexOf(li); openLb(s[(k + d + s.length) % s.length]); };
  const closeLb = () => { lb.classList.remove('show'); document.body.style.overflow = ''; };
  document.addEventListener('click', e => { const b = e.target.closest('.gi button'); if (b) openLb(+b.dataset.i); });

  /* reveal on scroll */
  io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' }) : null;
  $$('.rv').forEach(el => io ? io.observe(el) : el.classList.add('in'));

  /* year */
  $$('[data-y]').forEach(el => { el.textContent = new Date().getFullYear(); });
})();
