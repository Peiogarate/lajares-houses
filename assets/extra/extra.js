/* live weather (Open-Meteo) and the phone booking bar */
(() => {
  const d = document.documentElement, es = d.lang === 'es' || d.lang === 'de';

  /* ---------- 3 · live weather (Open-Meteo, no key, no personal data) ---------- */
  const boxes = [...document.querySelectorAll('.wx')];
  if (boxes.length) {
    const tz = 'timezone=Atlantic%2FCanary';
    Promise.allSettled([
      fetch(`https://api.open-meteo.com/v1/forecast?latitude=28.68&longitude=-13.94&current=temperature_2m&daily=sunset&forecast_days=1&${tz}`).then((r) => r.json()),
      fetch(`https://marine-api.open-meteo.com/v1/marine?latitude=28.76&longitude=-13.95&current=wave_height,sea_surface_temperature&${tz}`).then((r) => r.json()),
    ]).then(([a, m]) => {
      const v = {};
      const n = (x) => String(x).replace('.', es ? ',' : '.');
      if (a.status === 'fulfilled' && a.value.current) {
        v.t = `${Math.round(a.value.current.temperature_2m)}°`;
        const ss = a.value.daily && a.value.daily.sunset && a.value.daily.sunset[0];
        if (ss) v.sun = ss.slice(11, 16);
      }
      if (m.status === 'fulfilled' && m.value.current) {
        const c = m.value.current;
        if (c.wave_height != null) v.w = `${n(c.wave_height.toFixed(1))} m`;
        if (c.sea_surface_temperature != null) v.s = `${Math.round(c.sea_surface_temperature)}°`;
      }
      if (!v.t && !v.w) return; // no data: stay hidden
      boxes.forEach((b) => { Object.entries(v).forEach(([k, x]) => { const e = b.querySelector(`[data-k="${k}"]`); if (e) e.textContent = x; }); b.hidden = false; });
    });
  }

  /* ---------- 6 · phone booking bar: appears after the hero, hides when the calendar or booking form is on screen ---------- */
  const bar = document.querySelector('.mbar');
  if (bar) {
    const goals = [...document.querySelectorAll('#availability, .contact, .bookcard, .foot')];
    const hero = document.querySelector('.hero');
    const upd = () => {
      const past = !hero || hero.getBoundingClientRect().bottom < 60;
      const atGoal = goals.some((g) => { const r = g.getBoundingClientRect(); return r.top < innerHeight * 0.85 && r.bottom > 80; });
      bar.classList.toggle('is-on', past && !atGoal);
    };
    addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
  }

})();
