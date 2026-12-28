(() => {
  if (window.LH_NOTRACK) return;            // team device: no banner, no Google, no events
  const KEY = 'lh_consent', ID = window.LH_GTM, T = window.LH_TXT || {};
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  let loaded = false;
  const loadGTM = () => {
    if (loaded || !ID) return; loaded = true;
    window.gtag('js', new Date());
    const s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + ID;
    document.head.appendChild(s);
    if (window.LH_PIXEL) {   // Meta pixel, same consent as Google
      !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
      if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;
      s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
      window.fbq('init', window.LH_PIXEL); window.fbq('track', 'PageView');
    }
  };
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const set = (v) => { try { localStorage.setItem(KEY, v); } catch (e) { /* private mode */ } };
  const st = document.createElement('style'); st.textContent = ".lh-ck{position:fixed;left:16px;right:16px;bottom:16px;z-index:9998;max-width:440px;background:#1E1C1A;color:#F4ECDF;border-radius:14px;\n padding:18px 18px 16px;box-shadow:0 20px 50px -20px rgba(0,0,0,.6);font:400 14px/1.5 'Work Sans',system-ui,sans-serif}\n.lh-ck b{display:block;font:500 12px/1 'DM Mono',monospace;letter-spacing:.2em;text-transform:uppercase;margin-bottom:8px;color:#F4C542}\n.lh-ck p{margin:0 0 14px}.lh-ck div{display:flex;gap:10px}\n.lh-ck button{flex:1;min-height:44px;border-radius:40px;border:1px solid rgba(244,236,223,.4);background:none;color:inherit;font:600 14px/1 'Work Sans',sans-serif;cursor:pointer}\n.lh-ck button[data-ok]{background:#F4C542;border-color:#F4C542;color:#1E1C1A}\n.lh-ck button:focus-visible{outline:3px solid #F4C542;outline-offset:2px}\n.lh-ckset{background:none;border:0;padding:0;color:inherit;opacity:.7;text-decoration:underline;cursor:pointer;font:inherit}\n"; document.head.appendChild(st);
  const banner = () => {
    if (document.querySelector('.lh-ck')) return;
    const b = document.createElement('div'); b.className = 'lh-ck'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', T.t || 'Cookies');
    b.innerHTML = `<b>${T.t}</b><p>${T.p}</p><div><button type="button" data-no>${T.no}</button><button type="button" data-ok>${T.ok}</button></div>`;
    b.querySelector('[data-ok]').onclick = () => { set('yes'); b.remove(); loadGTM(); };
    b.querySelector('[data-no]').onclick = () => { set('no'); b.remove(); };
    document.body.appendChild(b);
  };
  const FB = { booking_request: 'Lead', instagram_request: 'Contact', whatsapp_request: 'Contact', contact_click: 'Contact', select_dates: 'ViewContent', notify_request: 'Subscribe' };
  const push = (event, data) => {
    if (get() !== 'yes') return;
    window.gtag('event', event, data || {});
    if (window.fbq && FB[event]) window.fbq('track', FB[event], { content_name: (data && data.house) || undefined });
  };

  // ---------- where the visit came from (AI assistants included) ----------
  const AI = [[/chatgpt|openai/i, 'ChatGPT'], [/perplexity/i, 'Perplexity'], [/gemini\.google|bard\.google/i, 'Gemini'],
    [/claude\.ai|anthropic/i, 'Claude'], [/copilot|bing\.com\/chat/i, 'Copilot'], [/meta\.ai/i, 'Meta AI'],
    [/deepseek/i, 'DeepSeek'], [/grok|x\.ai/i, 'Grok'], [/mistral/i, 'Mistral'], [/you\.com/i, 'You.com']];
  let from = null;
  try { from = JSON.parse(sessionStorage.getItem('lh_from') || 'null'); } catch (e) { /* ignore */ }
  if (!from) {
    const q = new URLSearchParams(location.search), utm = q.get('utm_source') || '';
    let ref = ''; try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) { /* ignore */ }
    if (ref === location.hostname) ref = '';
    const key = utm || ref, hit = AI.find(([re]) => re.test(key));
    from = { ai: hit ? hit[1] : '', src: key || 'direct', land: location.pathname, sent: 0 };
    try { sessionStorage.setItem('lh_from', JSON.stringify(from)); } catch (e) { /* ignore */ }
  }
  const sendAi = () => {
    if (!from.ai || from.sent || get() !== 'yes') return;
    push('ai_referral', { ai_source: from.ai, landing_page: from.land });
    from.sent = 1; try { sessionStorage.setItem('lh_from', JSON.stringify(from)); } catch (e) { /* ignore */ }
  };
  sendAi(); document.addEventListener('click', (e) => { if (e.target.closest('[data-ok]')) setTimeout(sendAi, 300); });
  const arrived = () => (from.ai ? from.ai + ' (' + from.src + ')' : from.src) + ' · landed on ' + from.land;

  // optional "How did you find us?" in the booking form
  const L = (document.documentElement.lang || 'en').slice(0, 2);
  const Q = {
    en: ['How did you find us? (optional)', ['', 'Google search', 'ChatGPT or another AI assistant', 'Instagram', 'TikTok or YouTube', 'Friends or family', "We've stayed before", 'Other']],
    es: ['¿Cómo nos encontraste? (opcional)', ['', 'Búsqueda en Google', 'ChatGPT u otro asistente de IA', 'Instagram', 'TikTok o YouTube', 'Amigos o familia', 'Ya hemos estado', 'Otro']],
    de: ['Wie hast du uns gefunden? (optional)', ['', 'Google-Suche', 'ChatGPT oder ein anderer KI-Assistent', 'Instagram', 'TikTok oder YouTube', 'Freunde oder Familie', 'Wir waren schon hier', 'Anders']],
  }[L] || null;
  const req = document.querySelector('#req');
  if (req && Q && !req.querySelector('[name="found"]')) {
    const lab = document.createElement('label');
    lab.innerHTML = '<span></span><select name="found"></select>';
    lab.querySelector('span').textContent = Q[0];
    const sel = lab.querySelector('select');
    Q[1].forEach((o, i) => { const op = document.createElement('option'); op.value = i ? Q[1][i] : ''; op.textContent = i ? o : '—'; sel.appendChild(op); });
    const msg = req.querySelector('[name="msg"]'); (msg ? msg.closest('label') : req.querySelector('button[type="submit"]')).before(lab);
  }
  const found = () => ((req && req.querySelector('[name="found"]')) || {}).value || '';

  // add both answers to every Formspree email (booking, notify, mailing list)
  const _fetch = window.fetch;
  if (_fetch) window.fetch = function (url, opt) {
    try {
      if (String(url).includes('formspree.io') && opt && typeof opt.body === 'string') {
        const b = JSON.parse(opt.body);
        b.arrived_from = arrived();
        if (found()) b.found_us = found();
        opt = Object.assign({}, opt, { body: JSON.stringify(b) });
      }
    } catch (e) { /* leave the request as it was */ }
    return _fetch.call(this, url, opt);
  };
  const c = get();
  if (c === 'yes') loadGTM(); else if (c !== 'no') banner();
  // "cookie settings" link in the footer
  const foot = document.querySelector('.foot__bottom, .foot');
  if (foot) { const a = document.createElement('button'); a.type = 'button'; a.className = 'lh-ckset'; a.textContent = T.set; a.onclick = banner; foot.appendChild(a); }

  // ---------- events (no personal data) ----------
  const nights = (a, b) => { const d = (new Date(b) - new Date(a)) / 864e5; return isFinite(d) ? Math.round(d) : undefined; };
  const house = () => (document.querySelector('#reqHouse') || {}).textContent || document.querySelector('#availability')?.dataset.house || '';
  const n = () => +((document.querySelector('#reqNights') || {}).textContent) || undefined;
  document.addEventListener('submit', (e) => {
    const f = e.target;
    if (f.matches('.quick')) setTimeout(() => push('search_dates', { guests: +(f.querySelector('select') || {}).value || undefined }), 0);
  });
  // the request form fires 'lh:request' only once the request has really been sent
  document.addEventListener('lh:request', (e) => push('booking_request', Object.assign({}, e.detail || {}, { ai_source: from.ai || undefined, found_us: found() || undefined })));
  document.addEventListener('lh:notify', () => push('notify_request', {}));
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a,button'); if (!a) return;
    if (a.id === 'reqWa') return setTimeout(() => push('whatsapp_request', { house: house(), nights: n() }), 0);
    if (a.id === 'reqIg') return setTimeout(() => push('instagram_request', { house: house(), nights: n() }), 0);
    const href = a.getAttribute('href') || '';
    if (href.startsWith('mailto:')) return push('contact_click', { type: 'email' });
    if (href.startsWith('tel:')) return push('contact_click', { type: 'phone' });
    if (href.includes('instagram.com')) return push('contact_click', { type: 'instagram' });
    if (a.matches('.btn') && /#availability|#houses|house\.html/.test(href)) push('cta_click', { label: a.textContent.trim().slice(0, 40) });
  });
  let lastSel = '';
  setInterval(() => { const s = house() + '|' + n(); if (n() && s !== lastSel) { lastSel = s; push('select_dates', { house: house(), nights: n() }); } }, 1500);
})();
