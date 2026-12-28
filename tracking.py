"""Estadísticas de la web: Cloudflare Web Analytics (sin cookies, siempre) + Google Tag Manager/GA4 (solo si el visitante acepta).
Rellena los dos identificadores cuando tengas las cuentas. Mientras estén vacíos no se inserta nada.
Eventos que se envían a GTM (dataLayer), sin datos personales:
  search_dates        buscador de la portada usado (noches, personas)
  select_dates        fechas elegidas en el calendario (casa, noches)
  booking_request     solicitud de reserva enviada por email (casa, noches, personas)   <- conversión principal
  notify_request      email dejado en «avísame si se liberan» (página de fechas completas)
  instagram_request   solicitud enviada por Instagram (casa, noches)
  whatsapp_request    solicitud enviada por WhatsApp (casa, noches)
  cta_click           clic en un botón de reservar / ver fechas (texto del botón)
  contact_click       clic en email, teléfono o Instagram (tipo)
  ai_referral         la visita llega desde un asistente de IA (ChatGPT, Perplexity, Gemini, Claude, Copilot...) -> ai_source
Además (sin cookies, solo sessionStorage): se guarda de dónde llegó la visita y se añade a los emails de Formspree
(campo «arrived_from»), y el formulario de reserva lleva la pregunta opcional «How did you find us?» (campo «found_us»).
"""
CF_TOKEN = "47bc05bffabb4cd8b58aab8c354cc7fa"          # Cloudflare Web Analytics -> el token del snippet (32 caracteres)
GTM_ID = "GTM-PVRW95CD"
META_PIXEL_ID = ""   # Meta (Facebook/Instagram) píxel: pega aquí el número de Administrador de eventos. Vacío = no se carga.  # etiqueta de Google creada en Analytics (envía a GA4 G-J19QYPJWVN)

TXT = {
 "en": {"t": "Cookies", "p": "We use analytics cookies to see which pages help guests choose a house. Only if you agree.",
        "ok": "Accept", "no": "Reject", "set": "Cookie settings"},
 "es": {"t": "Cookies", "p": "Usamos cookies de análisis para saber qué páginas ayudan a elegir casa. Solo si aceptas.",
        "ok": "Aceptar", "no": "Rechazar", "set": "Configurar cookies"},
}

# Interruptor para que los dispositivos del equipo no cuenten en las estadísticas (se guarda en ese navegador):
#   https://lajareshouses.com/?lh-equipo-2026      -> este dispositivo deja de contar
#   https://lajareshouses.com/?lh-equipo-2026-off  -> vuelve a contar
OPTOUT = "lh-equipo-2026"
NOTE = {"en": ("This device no longer counts in the stats.", "This device counts in the stats again."),
        "es": ("Este dispositivo ya no cuenta en las estadísticas.", "Este dispositivo vuelve a contar en las estadísticas.")}

def head(lang, js_url):
    out = ""
    off_msg, on_msg = NOTE[lang]
    # runs first: reads/sets the team switch, then loads Cloudflare only for real visitors
    out += ("<script>(function(){var K='lh_notrack',q=location.search,m=null;"
            f"try{{if(/[?&]{OPTOUT}-off(&|$)/.test(q)){{localStorage.removeItem(K);m='{on_msg}'}}"
            f"else if(/[?&]{OPTOUT}(&|$)/.test(q)){{localStorage.setItem(K,'1');m='{off_msg}'}}"
            "window.LH_NOTRACK=localStorage.getItem(K)==='1'}catch(e){window.LH_NOTRACK=false}"
            "if(m){history.replaceState(null,'',location.pathname+location.hash);addEventListener('DOMContentLoaded',function(){"
            "var d=document.createElement('div');d.textContent=m;d.setAttribute('role','status');"
            "d.style.cssText='position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:9999;background:#1E1C1A;color:#F4C542;"
            "font:500 14px/1.4 system-ui,sans-serif;padding:12px 18px;border-radius:30px;box-shadow:0 10px 30px rgba(0,0,0,.35)';"
            "document.body.appendChild(d);setTimeout(function(){d.remove()},5000)})}"
            + (f"if(!window.LH_NOTRACK){{var s=document.createElement('script');s.defer=true;s.src='https://static.cloudflareinsights.com/beacon.min.js';"
               f"s.setAttribute('data-cf-beacon','{{\"token\": \"{CF_TOKEN}\"}}');document.head.appendChild(s)}}" if CF_TOKEN else "")
            + "})();</script>")
    if GTM_ID:
        t = TXT[lang]
        out += (f'<script>window.LH_GTM="{GTM_ID}";window.LH_PIXEL="{META_PIXEL_ID}";window.LH_TXT={{t:"{t["t"]}",p:"{t["p"]}",ok:"{t["ok"]}",no:"{t["no"]}",set:"{t["set"]}"}};</script>'
                f'<script defer src="{js_url}"></script>')
    return out

CSS = """.lh-ck{position:fixed;left:16px;right:16px;bottom:16px;z-index:9998;max-width:440px;background:#1E1C1A;color:#F4ECDF;border-radius:14px;
 padding:18px 18px 16px;box-shadow:0 20px 50px -20px rgba(0,0,0,.6);font:400 14px/1.5 'Work Sans',system-ui,sans-serif}
.lh-ck b{display:block;font:500 12px/1 'DM Mono',monospace;letter-spacing:.2em;text-transform:uppercase;margin-bottom:8px;color:#F4C542}
.lh-ck p{margin:0 0 14px}.lh-ck div{display:flex;gap:10px}
.lh-ck button{flex:1;min-height:44px;border-radius:40px;border:1px solid rgba(244,236,223,.4);background:none;color:inherit;font:600 14px/1 'Work Sans',sans-serif;cursor:pointer}
.lh-ck button[data-ok]{background:#F4C542;border-color:#F4C542;color:#1E1C1A}
.lh-ck button:focus-visible{outline:3px solid #F4C542;outline-offset:2px}
.lh-ckset{background:none;border:0;padding:0;color:inherit;opacity:.7;text-decoration:underline;cursor:pointer;font:inherit}
"""

JS = r"""(() => {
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
  const st = document.createElement('style'); st.textContent = __CSS__; document.head.appendChild(st);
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
"""

def js_file():
    import json
    return JS.replace("__CSS__", json.dumps(CSS))
