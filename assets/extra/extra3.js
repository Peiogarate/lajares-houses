(() => {
  const io = (els, cb, th = 0.25) => { if (!('IntersectionObserver' in window)) { els.forEach(cb); return; }
    const o = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { cb(e.target); o.unobserve(e.target); } }), { threshold: th });
    els.forEach((e) => o.observe(e)); };
  io([...document.querySelectorAll('.hm3')], (m) => m.classList.add('is-in'), 0.3);
  // cards come in one after another
  ['.gb', '.why__grid, .why .grid', '.guide__list', '.trust', '.faq__list'].forEach((sel) => {
    document.querySelectorAll(sel).forEach((box) => { [...box.children].forEach((c, i) => { c.classList.add('st'); c.style.setProperty('--d', i % 6); }); });
  });
  io([...document.querySelectorAll('.st')], (c) => c.classList.add('in'), 0.15);
  // phones: whole map by default, a button to zoom in (then it scrolls sideways, centred on Lajares)
  const es = document.documentElement.lang === 'es', de = document.documentElement.lang === 'de';
  document.querySelectorAll('.hm-scroll').forEach((w) => {
    const z = document.createElement('button'); z.type = 'button'; z.className = 'hm-zoom';
    const lab = () => { const on = w.classList.contains('is-zoom'); z.innerHTML = on ? `<b>−</b>${es ? 'Ver el mapa entero' : de ? 'Ganze Karte zeigen' : 'Show the whole map'}` : `<b>+</b>${es ? 'Ampliar el mapa' : de ? 'Karte vergrößern' : 'Zoom in'}`; z.setAttribute('aria-pressed', on); };
    z.addEventListener('click', () => { w.classList.toggle('is-zoom'); lab(); w.scrollLeft = w.classList.contains('is-zoom') ? (w.scrollWidth - w.clientWidth) * 0.42 : 0; });
    lab(); w.parentNode.insertBefore(z, w);
  });
  // thin reading-progress bar
  const bar = document.createElement('div'); bar.className = 'scrollbar'; document.body.appendChild(bar);
  const upd = () => { const h = document.documentElement.scrollHeight - innerHeight; bar.style.transform = `scaleX(${h > 0 ? scrollY / h : 0})`; };
  addEventListener('scroll', upd, { passive: true }); upd();
})();
