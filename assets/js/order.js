/* Order page: pick fabrics and services, add details, send it all to Munyao on WhatsApp in one message. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const O = window.ORDER, list = $('#list'), pick = $('#pick');
  const fab = (id) => FABRICS.find(f => f.id === id), svc = (id) => SERVICES.find(s => s.id === id);
  const nm = (x) => x.type === 'fabric' ? (fab(x.id) || {}).name : (svc(x.id) || {}).name;
  let tab = 'fabric';

  /* left panel: quick picker */
  const renderPick = () => {
    const sel = new Set(O.all().map(x => x.k));
    pick.innerHTML = tab === 'fabric'
      ? `<div class="pgrid">${FABRICS.map(f => `<button type="button" class="pk${sel.has('fabric|' + f.id) ? ' on' : ''}" data-k="fabric|${f.id}" data-type="fabric" data-id="${f.id}" aria-pressed="${sel.has('fabric|' + f.id)}"><img src="${IMG(f.id, 400)}" alt="" loading="lazy" width="400" height="400"><span>${f.name}</span></button>`).join('')}</div>
         <p class="hint">Want to see more? <a href="fabrics.html">Browse the full fabric page</a>, or ask for the current fabric book on WhatsApp.</p>`
      : `<div class="slist">${SERVICES.map(s => `<button type="button" class="sk${sel.has('service|' + s.id) ? ' on' : ''}" data-k="service|${s.id}" data-type="service" data-id="${s.id}" aria-pressed="${sel.has('service|' + s.id)}"><img src="${IMG(s.p, 480)}" alt="" loading="lazy"><span><b>${s.name}</b><small>${s.tag}</small></span><i aria-hidden="true"></i></button>`).join('')}</div>`;
  };
  $$('.tabs button').forEach(b => b.addEventListener('click', () => {
    tab = b.dataset.t; $$('.tabs button').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-selected', x === b); }); renderPick();
  }));
  pick.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) O.toggle(b.dataset.k, { type: b.dataset.type, id: b.dataset.id }); });

  /* right panel: the order */
  const gopts = (cur) => `<option value="">Make it into…</option>` + GARMENTS.map(g => `<option${g === cur ? ' selected' : ''}>${g}</option>`).join('');
  const line = (x) => `
    <div class="ln" data-k="${x.k}">
      <img src="${x.type === 'fabric' ? IMG(x.id, 400) : IMG(svc(x.id).p, 480)}" alt="" width="56" height="56">
      <div class="mid"><b>${nm(x)}</b>${x.type === 'fabric' ? `<select aria-label="What should ${nm(x)} be made into?" data-g>${gopts(x.g)}</select>` : `<small>${svc(x.id).tag}</small>`}</div>
      <div class="qty" aria-label="Quantity"><button type="button" data-d="-1" aria-label="One less">−</button><span>${x.qty}</span><button type="button" data-d="1" aria-label="One more">+</button></div>
      <button type="button" class="rm" aria-label="Remove ${nm(x)}">×</button>
    </div>`;
  const render = (items) => {
    items = items.filter(x => (x.type === 'fabric' ? fab(x.id) : svc(x.id)));
    const fs = items.filter(x => x.type === 'fabric'), ss = items.filter(x => x.type === 'service');
    $('#n').textContent = items.length;
    list.innerHTML = items.length
      ? (fs.length ? `<div class="grp"><h4>Fabrics</h4>${fs.map(line).join('')}</div>` : '') + (ss.length ? `<div class="grp"><h4>Services</h4>${ss.map(line).join('')}</div>` : '')
      : '<div class="empty">Your order is empty. Tap any fabric or service on the left to add it, or just fill in the details below and tell us what you need.</div>';
    renderPick();
  };
  list.addEventListener('click', e => {
    const ln = e.target.closest('.ln'); if (!ln) return;
    if (e.target.closest('.rm')) O.remove(ln.dataset.k);
    const d = e.target.closest('[data-d]'); if (d) O.qty(ln.dataset.k, +d.dataset.d);
  });
  list.addEventListener('change', e => { const s = e.target.closest('[data-g]'); if (s) O.set(s.closest('.ln').dataset.k, 'g', s.value); });
  O.on(render);

  /* measurement place: show the area field for on-location visits */
  const syncWhere = () => { const on = $('input[name="where"]:checked')?.value === 'loc'; $('#areaWrap').hidden = !on; };
  $$('input[name="where"]').forEach(r => r.addEventListener('change', syncWhere)); syncWhere();

  /* dates: no past days */
  const n = new Date(), today = `${n.getFullYear()}-${String(n.getMonth() + 1).padStart(2, '0')}-${String(n.getDate()).padStart(2, '0')}`;
  $$('input[type="date"]').forEach(d => { d.min = today; });
  const fit = $('#fit');
  fit.addEventListener('input', () => { fit.setCustomValidity(fit.value && new Date(fit.value + 'T12:00').getDay() === 0 ? 'We are closed on Sundays. Please pick Monday to Saturday.' : ''); fit.reportValidity(); });
  const fmt = (v) => new Date(v + 'T12:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });

  /* send */
  $('#oform').addEventListener('submit', e => {
    e.preventDefault();
    const v = (id) => ($('#' + id)?.value || '').trim();
    if (!v('nm')) { $('#nm').focus(); $('#nm').setCustomValidity('Please add your name'); $('#nm').reportValidity(); return; }
    if (!fit.checkValidity()) { fit.focus(); fit.reportValidity(); return; }
    const items = O.all(), fs = items.filter(x => x.type === 'fabric' && fab(x.id)), ss = items.filter(x => x.type === 'service' && svc(x.id));
    const L = [`Hello Munyao Mbui Sartorial, I'd like to book a fitting.`, '', `Name: ${v('nm')}`];
    if (v('occ')) L.push(`Occasion: ${v('occ')}`);
    if (v('ppl') && +v('ppl') > 1) L.push(`People to dress: ${v('ppl')}`);
    if (v('need')) L.push(`Needed by: ${fmt(v('need'))}`);
    L.push('');
    if (fs.length) { L.push('*FABRICS I LIKE*'); fs.forEach(x => L.push(`• ${fab(x.id).name}${x.g ? ` → ${x.g}` : ''}${x.qty > 1 ? ` (× ${x.qty})` : ''}`)); L.push(''); }
    if (ss.length) { L.push('*SERVICES*'); ss.forEach(x => L.push(`• ${svc(x.id).name}${x.qty > 1 ? ` (× ${x.qty})` : ''}`)); L.push(''); }
    const loc = $('input[name="where"]:checked')?.value === 'loc';
    L.push('*MEASUREMENTS*', loc ? `At my location${v('area') ? `: ${v('area')}` : ''}` : 'At the workshop, Beaver House');
    if (v('fit')) L.push(`Preferred day: ${fmt(v('fit'))}${v('time') ? `, ${v('time')}` : ''}`);
    else if (v('time')) L.push(`Preferred time: ${v('time')}`);
    if (v('notes')) L.push('', `Notes: ${v('notes')}`);
    window.open(`https://wa.me/${BIZ.wa}?text=${encodeURIComponent(L.join('\n').trim())}`, '_blank', 'noopener');
  });
  $('#nm').addEventListener('input', e => e.target.setCustomValidity(''));
})();
