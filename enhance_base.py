"""Mejoras de la web (base): textos que venden, tiempo en directo, mapa dibujado, guía de 10 sitios, llamadas a reservar,
opiniones, colores, precio por persona, firma y orden. Viene de la prueba 2 (_ideas/make_prueba2.py).
No se usa sola: la llama enhance.py, que a su vez se ejecuta al final de build.py y retoca las páginas ya construidas.
"""
import html as H, json, math, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT
TEST = "/assets/extra/"          # where extra.css / extra.js live
PAGES = ["index.html", "mali-house.html", "dudi-house.html", "lajares-guide.html"]
sys.path.insert(0, str(ROOT))
from content import REVIEWS, PRICES  # noqa: E402

# ---------------------------------------------------------------- helpers
def swap(s, key, new, feat):
    """replace the inner html of the element with data-i18n=key, keeping the old text so the panel can switch it back"""
    m = re.search(r'<(\w+)([^>]*?)data-i18n="%s"([^>]*)>' % re.escape(key), s)
    if not m:
        print("  ! no encuentro", key); return s
    tag, end = m.group(1), s.index("</%s>" % m.group(1), m.end())
    old = s[m.end():end]
    opener = m.group(0)[:-1] + f' data-sw="{feat}" data-alt="{H.escape(old, quote=True)}">'
    return s[:m.start()] + opener + new + s[end:]

def before(s, marker, add, n=1):
    if marker not in s:
        print("  ! no encuentro", marker[:50]); return s
    return s.replace(marker, add + marker, n)

def after(s, marker, add, n=1):
    if marker not in s:
        print("  ! no encuentro", marker[:50]); return s
    return s.replace(marker, marker + add, n)

# ---------------------------------------------------------------- geography (coastline (c) OpenStreetMap contributors, ODbL)
GEO = json.load(open(ROOT / "data" / "fuerteventura_osm.json"))
def proj(box, lon0, lon1, lat0, lat1):
    x0, y0, w, h = box; k = min(w / ((lon1 - lon0) * .88), h / (lat1 - lat0))
    ox = x0 + (w - (lon1 - lon0) * .88 * k) / 2; oy = y0 + (h - (lat1 - lat0) * k) / 2
    return lambda lon, lat: (ox + (lon - lon0) * .88 * k, oy + (lat1 - lat) * k)
def smooth(P, pts):  # closed Catmull-Rom -> cubic bezier, softer hand-drawn coast
    q = [P(*a) for a in pts]; n = len(q); d = "M%.1f %.1f" % q[0]
    for i in range(n):
        p0, p1, p2, p3 = q[i - 1], q[i], q[(i + 1) % n], q[(i + 2) % n]
        d += " C%.1f %.1f %.1f %.1f %.1f %.1f" % (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                                               p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    return d + "Z"
def poly(P, pts): return "M" + " L".join("%.1f %.1f" % P(*q) for q in pts) + "Z"

# island glyph (the signature): whole island + Lobos in a 100x100 box
_P = proj((4, 4, 92, 92), -14.51, -13.81, 28.04, 28.76)
ISLAND_D = poly(_P, GEO["main"]) + poly(_P, GEO["lobos"])
ISLAND_SVG = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="{ISLAND_D}" fill="none" stroke="#000" '
              f'stroke-width="3.2" stroke-linejoin="round"/></svg>')
ISLAND_URI = "data:image/svg+xml," + urllib.parse.quote(ISLAND_SVG)

HOUSE_G = ('<path d="M0 120 L0 40 L150 40 L150 120"/><path d="M150 120 L150 0 L330 0 L330 120"/><path d="M-20 120 L380 120"/>'
           '<rect x="20" y="62" width="58" height="58"/><path d="M49 62 L49 120"/><rect x="175" y="30" width="125" height="90"/>'
           '<path d="M237 30 L237 120"/><rect x="40" y="140" width="210" height="34" rx="4"/><path d="M60 157 q12 -8 24 0 t24 0 t24 0"/>'
           '<path d="M355 120 L355 60 M355 85 q-18 0 -18 -18 M355 75 q16 0 16 -16"/>')
def house_svg(cls=""):
    """the two villas side by side, line drawing"""
    return (f'<svg class="{cls}" viewBox="-30 -10 820 200" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="5" '
            f'stroke-linejoin="round" stroke-linecap="round"><g>{HOUSE_G}</g><g transform="translate(400 0)">{HOUSE_G}</g></svg>')

# ---------------------------------------------------------------- hand-drawn map of the north
SPOTS = [  # n, lon, lat, en, es, label dx, dy, icon
    (1, -13.978, 28.709, "Calderón Hondo", "Calderón Hondo", -10, -34, "volcano"),
    (2, -14.008, 28.703, "El Cotillo lagoons", "Lagos de El Cotillo", -150, 8, "wave"),
    (3, -13.970, 28.737, "North shore surf", "Surf del norte", -40, -30, "wave"),
    (4, -13.952, 28.686, "Saturday market", "Mercadillo del sábado", -40, -24, ""),
    (5, -13.835, 28.680, "Corralejo dunes", "Dunas de Corralejo", 22, 30, "dune"),
    (6, -13.818, 28.748, "Lobos island", "Isla de Lobos", -70, 48, ""),
    (7, -13.936, 28.741, "Majanicho", "Majanicho", 22, -6, ""),
    (8, -14.010, 28.716, "Tostón lighthouse", "Faro del Tostón", -168, -12, "lighthouse"),
    (9, -14.013, 28.683, "Sunset tower", "Torre del atardecer", -160, 34, ""),
    (10, -13.918, 28.679, "Stars from the pool", "Estrellas desde la piscina", 22, 6, ""),
]
def hand_map(lang):
    W, Ht = 1000, 640
    P = proj((0, 0, W, Ht), -14.115, -13.79, 28.585, 28.775)
    land = smooth(P, GEO["main"]); lobos = smooth(P, GEO["lobos"])
    L = lambda en, es: en if lang == "en" else es
    def at(lon, lat): x, y = P(lon, lat); return x, y
    roads = [[(-13.942, 28.679), (-13.975, 28.684), (-14.005, 28.686)],          # Lajares - El Cotillo
             [(-13.942, 28.679), (-13.91, 28.69), (-13.885, 28.712), (-13.868, 28.725)],  # Lajares - Corralejo
             [(-13.942, 28.681), (-13.94, 28.71), (-13.936, 28.738)],             # track to Majanicho
             [(-14.006, 28.688), (-14.009, 28.70), (-14.011, 28.714)]]            # El Cotillo - lighthouse
    road = "".join('<path class="hm-road" d="M' + " L".join("%.1f %.1f" % at(*p) for p in r) + '"/>' for r in roads)
    # sea squiggles
    sea = ""
    for (lx, ly) in [(.08, .25), (.18, .6), (.06, .82), (.32, .1), (.55, .07), (.9, .3), (.95, .62), (.72, .2), (.3, .88)]:
        x, y = lx * W, ly * Ht
        sea += f'<path class="hm-sea" d="M{x:.0f} {y:.0f} q10 -8 20 0 t20 0 t20 0"/>'
    # lava field stipple around the volcano
    vx, vy = at(-13.978, 28.709)
    dots = "".join(f'<circle cx="{vx + math.cos(a * 2.4) * (26 + (a * 7) % 46):.1f}" cy="{vy + 22 + math.sin(a * 2.4) * (14 + (a * 5) % 26):.1f}" r="1.6"/>'
                   for a in range(60))
    icons = ""
    for n, lon, lat, en, es, dx, dy, ic in SPOTS:
        x, y = at(lon, lat)
        if ic == "volcano":
            icons += f'<path class="hm-ink" d="M{x-34:.0f} {y+12:.0f} L{x-10:.0f} {y-14:.0f} Q{x:.0f} {y-20:.0f} {x+10:.0f} {y-14:.0f} L{x+34:.0f} {y+12:.0f} M{x-10:.0f} {y-14:.0f} Q{x:.0f} {y-8:.0f} {x+10:.0f} {y-14:.0f}"/>'
        elif ic == "lighthouse":
            icons += f'<path class="hm-ink" d="M{x-6:.0f} {y+14:.0f} L{x-4:.0f} {y-14:.0f} L{x+4:.0f} {y-14:.0f} L{x+6:.0f} {y+14:.0f}Z M{x-5:.0f} {y-14:.0f} L{x:.0f} {y-21:.0f} L{x+5:.0f} {y-14:.0f} M{x+5:.0f} {y-17:.0f} L{x+24:.0f} {y-24:.0f} M{x+5:.0f} {y-15:.0f} L{x+24:.0f} {y-8:.0f}"/>'
        elif ic == "dune":
            icons += f'<path class="hm-ink" d="M{x-40:.0f} {y+8:.0f} q14 -18 28 0 q14 -24 30 0 q12 -14 24 0"/>'
        elif ic == "wave":
            icons += f'<path class="hm-ink" d="M{x-20:.0f} {y+16:.0f} q10 -14 20 -4 q-8 -2 -6 6 M{x+2:.0f} {y+16:.0f} q10 -14 20 -4"/>'
        lab = L(en, es)
        icons += (f'<a href="{{guide}}#spot-{n}" class="hm-spot"><circle cx="{x:.1f}" cy="{y:.1f}" r="13"/>'
                  f'<text class="hm-n" x="{x:.1f}" y="{y + 4.5:.1f}">{n}</text>'
                  f'<text class="hm-lab" x="{x + dx:.1f}" y="{y + dy:.1f}">{lab}</text></a>')
    hx, hy = at(-13.9405, 28.6805)
    houses = (f'<g transform="translate({hx - 48:.1f} {hy + 4:.1f}) scale(.12)" class="hm-house" fill="#FBF6EC" stroke-width="9">{HOUSE_G}</g>'
              f'<g transform="translate({hx - 2:.1f} {hy + 4:.1f}) scale(.12)" class="hm-house" fill="#FBF6EC" stroke-width="9">{HOUSE_G}</g>'
              f'<text class="hm-big" x="{hx - 46:.1f}" y="{hy + 54:.1f}">Mali &amp; Dudi</text>'
              f'<text class="hm-town" x="{hx - 34:.1f}" y="{hy + 76:.1f}">Lajares</text>')
    towns = ""
    for lon, lat, name in [(-14.0, 28.674, "El Cotillo"), (-13.875, 28.738, "Corralejo")]:
        x, y = at(lon, lat); towns += f'<text class="hm-town" x="{x:.1f}" y="{y:.1f}">{name}</text>'
    extra = (f'<text class="hm-sealab" x="60" y="{Ht * .45:.0f}">{L("Atlantic", "Atlántico")}</text>'
             f'<text class="hm-lab" x="{W - 330}" y="38">{L("Lanzarote ↑ about 30 min by ferry", "Lanzarote ↑ unos 30 min en ferry")}</text>'
             f'<g class="hm-ink" transform="translate({W - 70} {Ht - 90})"><path d="M0 -34 L8 0 L0 -6 L-8 0Z"/><path d="M0 34 L0 6"/></g>'
             f'<text class="hm-town" x="{W - 76}" y="{Ht - 132}">N</text>'
             f'<text class="hm-note" x="40" y="{Ht - 30}">{L("Not to scale · drawn by hand", "Sin escala · dibujado a mano")}</text>')
    return (f'<svg class="hm" viewBox="0 0 {W} {Ht}" role="img" aria-label="{L("Hand-drawn map of the north of Fuerteventura", "Mapa dibujado del norte de Fuerteventura")}">'
            '<defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="7"/>'
            '<feDisplacementMap in="SourceGraphic" scale="5"/></filter></defs>'
            f'<g filter="url(#rough)"><path class="hm-land2" d="{land}{lobos}" transform="translate(5 6)"/>'
            f'<path class="hm-land" d="{land}{lobos}"/>{sea}<g class="hm-dots">{dots}</g>{road}</g>'
            f'{icons}{houses}{towns}{extra}</svg>')

# ---------------------------------------------------------------- content per language
FACTS = {"score": "4.94", "reviews": 161, "years": 8}
VOICE = {   # clear, warm, and every line gives a reason to book
 "en": {
  "hero.t1": "The pool is warm.",
  "hero.t2": "The north is yours.",
  "hero.lead": "Mali House (4 guests) and Dudi House (6 guests): two villas with a private heated pool, 10 minutes from El Cotillo's beaches. Book direct with Borja and pay no platform fees.",
  "intro.statement": "Built for slow days: <em>coffee on the deck, a swim in any month</em> and dinner under the stars, minutes from the best beaches of the north.",
  "houses.title": "Two villas, <em>pick yours</em>",
  "mali.desc": "For two couples or a small family. The living room, kitchen and both bedrooms open onto the deck and the pool, so the day goes from breakfast to sunset outdoors. The pool is heated, in winter too.",
  "dudi.desc": "For families and groups of up to six: three bedrooms (one with a double bed, two with twin beds), a large open-plan living space and a terrace around the pool. The lava-stone courtyard gives you shade and quiet when the afternoon wind picks up.",
  "why.title": "Book direct, <em>talk to Borja</em>",
  "why.p2": "Late flight, a cot, somewhere for the surfboards: just ask. You get an answer from Borja, who knows every corner of the house.",
  "contact.title": "Tell us your dates. <em>Borja replies within 24 h.</em>",
 },
 "es": {
  "hero.t1": "La piscina está caliente.",
  "hero.t2": "El norte es tuyo.",
  "hero.lead": "Mali House (4 personas) y Dudi House (6 personas): dos villas con piscina privada climatizada, a 10 minutos de las playas de El Cotillo. Reserva directo con Borja, sin comisiones de plataforma.",
  "intro.statement": "Pensadas para días tranquilos: <em>café en la terraza, un baño en cualquier mes</em> y cenas bajo las estrellas, a minutos de las mejores playas del norte.",
  "houses.title": "Dos villas, <em>elige la tuya</em>",
  "mali.desc": "Para dos parejas o una familia pequeña. Salón, cocina y los dos dormitorios se abren a la terraza y a la piscina, así que el día va del desayuno al atardecer al aire libre. La piscina está climatizada, también en invierno.",
  "dudi.desc": "Para familias y grupos de hasta seis: tres dormitorios (uno de matrimonio y dos con dos camas individuales), un gran salón-comedor abierto y una terraza alrededor de la piscina. El patio de piedra volcánica da sombra y calma cuando sube el viento de la tarde.",
  "why.title": "Reserva directo, <em>habla con Borja</em>",
  "why.p2": "Vuelo tarde, una cuna, dónde dejar las tablas: pregunta sin problema. Te contesta Borja, que conoce cada rincón de la casa.",
  "contact.title": "Dinos tus fechas. <em>Borja responde en menos de 24 h.</em>",
 },
}
T = {  # small UI texts
 "en": {"from": "From", "night": "night", "pp": "about {pp} € per person", "check": "Check dates", "rev": "reviews",
        "trust": ["★ {score} on Airbnb · {reviews} reviews", "Superhost for {years} years", "No platform fees", "Reply within 24 h"],
        "cta_rev": "Join them this season", "cta_map": "Stay in the middle of all this",
        "cta_sub": "No platform fees · reply within 24 h", "see": "See the houses",
        "rev_t": "{reviews} reviews, <em>{score} out of 5</em>",
        "life": ("Real photos, no filter", "The houses, <em>as they are</em>"),
        "guide_cta": ("Base yourself in Lajares", "Mali House and Dudi House, two villas with a heated pool, from 250 € a night.")},
 "es": {"from": "Desde", "night": "noche", "pp": "unos {pp} € por persona", "check": "Ver fechas", "rev": "opiniones",
        "trust": ["★ {score} en Airbnb · {reviews} opiniones", "Superanfitrión desde hace {years} años", "Sin comisiones", "Respuesta en 24 h"],
        "cta_rev": "Sé el próximo en contarlo", "cta_map": "Quédate en el centro de todo esto",
        "cta_sub": "Sin comisiones de plataforma · respuesta en 24 h", "see": "Ver las casas",
        "rev_t": "{reviews} opiniones, <em>{score} de 5</em>",
        "life": ("Fotos reales, sin filtros", "Las casas, <em>tal cual son</em>"),
        "guide_cta": ("Tu base en Lajares", "Mali House y Dudi House, dos villas con piscina climatizada, desde 250 € la noche.")},
}
def tx(lang, k): return T[lang][k]
def fmt(s, lang): return s.format(score=FACTS["score"] if lang == "en" else FACTS["score"].replace(".", ","), reviews=FACTS["reviews"], years=FACTS["years"])
LIFE = [  # photo, en caption, es caption (first one is the big tile)
    ("vida/cg073.jpg", "Private heated pool, every month of the year", "Piscina privada climatizada, todos los meses del año"),
    ("vida/cg030.jpg", "Porch with loungers and dining table", "Porche con tumbonas y mesa para comer fuera"),
    ("vida/cg000.jpg", "Morning sun on the deck", "Sol de mañana en la terraza"),
    ("/img/island/island-02-sm.jpg", "Books for lazy afternoons", "Libros para las tardes tranquilas"),
    ("vida/cg065.jpg", "Volcanic garden with cardón cactus", "Jardín volcánico con cardones"),
]
EXTRA_SPOTS = {
 "en": [("Majanicho", "A handful of white fishermen's huts at the end of a dirt track, with rock pools and the sea all around. It feels like the island fifty years ago.", "The track is bumpy: go slowly and leave nothing in the car."),
        ("Tostón lighthouse", "The lighthouse at the end of the road north of El Cotillo. Rocky shore, little white-sand coves on the way and Lanzarote on clear days.", "Go for sunset and bring a jumper: it gets windy."),
        ("The sunset tower", "The old stone tower above El Cotillo looks straight at the sunset. Get there early, sit on the wall and watch the surfers on the beach below.", "Then dinner at the harbour: ask for the fish of the day."),
        ("Stars from the pool", "Fuerteventura is a Starlight Reserve and Lajares has hardly any street lights. Switch off the garden lights, get in the warm pool and look up.", "No moon means Milky Way.")],
 "es": [("Majanicho", "Un puñado de casitas blancas de pescadores al final de una pista de tierra, con charcos entre las rocas y el mar alrededor. Es la isla de hace cincuenta años.", "La pista tiene baches: ve despacio y no dejes nada en el coche."),
        ("Faro del Tostón", "El faro al final de la carretera, al norte de El Cotillo. Costa de roca, calitas de arena blanca por el camino y Lanzarote al fondo en los días claros.", "Ve al atardecer y lleva algo de abrigo: sopla."),
        ("La torre del atardecer", "La vieja torre de piedra sobre El Cotillo mira de frente al atardecer. Llega pronto, siéntate en el muro y mira a los surfistas en la playa de abajo.", "Luego cena en el puerto: pregunta por el pescado del día."),
        ("Estrellas desde la piscina", "Fuerteventura es Reserva Starlight y en Lajares casi no hay farolas. Apaga las luces del jardín, métete en la piscina caliente y mira arriba.", "Sin luna, se ve la Vía Láctea.")],
}
SPOT_ICONS = [
    '<path d="M9 21h6M10 21l1-13h2l1 13M9.5 8h5l-2.5-4zM14 6l5-2M14 7l5 2"/>',          # lighthouse
    '<path d="M3 20h18M7 20v-8h10v8M6 12h12M8 12V8h2v2h4V8h2v4"/>',                     # tower
    '<path d="M12 3l2.2 5 5.3.4-4 3.5 1.2 5.2L12 14.4 7.3 17.1l1.2-5.2-4-3.5 5.3-.4z"/>',  # star
    '<path d="M3 20h18M5 20v-7l4-3 4 3v7M13 20v-5l3-2 3 2v5"/>',                       # huts
]
def ico(p): return f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

def excerpt(t):
    if len(t) <= 170: return t
    out = ""
    for sent in re.split(r"(?<=[.!?])\s+", t):
        out += (" " if out else "") + sent
        if len(out) >= 70: break
    return out

def cta_row(lang, title, href, cls="", btn=None):
    """one clear booking call to action"""
    return (f'<div class="cta-row x-c6 {cls}"><div><p class="cta-row__t">{title}</p><p class="cta-row__s">{tx(lang, "cta_sub")}</p></div>'
            f'<a class="btn btn--teal" href="{href}">{btn or tx(lang, "check")} <i class="arrow"></i></a></div>')

def guestbook(lang, avail):
    names = {"mali": "Mali House", "dudi": "Dudi House"}
    pick = [r for r in REVIEWS if r.get("home")][:6]
    ent = [f'<figure class="gb__e"><blockquote>“{H.escape(excerpt(r[lang]))}”</blockquote><figcaption><b>{r["name"]}</b>'
           f'<span>{names[r["house"]]} · {r["src"]}</span></figcaption></figure>' for r in pick]
    return f'<div class="gb x-c7">{"".join(ent)}</div>' + cta_row(lang, tx(lang, "cta_rev"), avail, "cta-row--dark")

def life(lang):
    k, t = tx(lang, "life")
    cards = "".join(f'<figure class="ph{" ph--big" if i == 0 else ""}"><img src="{src if src.startswith("/") else TEST + "x/" + src}" alt="{en if lang == "en" else es}" loading="lazy">'
                    f'<figcaption>{en if lang == "en" else es}</figcaption></figure>' for i, (src, en, es) in enumerate(LIFE))
    return (f'<section class="life x-c2"><div class="wrap"><header class="sec-head"><p class="kicker">{k}</p><h2 class="h2">{t}</h2></header>'
            f'<div class="life__grid">{cards}</div></div></section>\n\n  ')

def map_block(lang, guide, cta=""):
    t = ("The north, drawn by hand", "Borja's map <em>of the north</em>", "Tap a number to read Borja's tip for each place.") if lang == "en" else \
        ("El norte, dibujado a mano", "El mapa de Borja <em>del norte</em>", "Toca un número para leer el consejo de Borja de cada sitio.")
    return (f'<div class="hmap x-c4"><header class="sec-head"><p class="kicker">{t[0]}</p><h2 class="h2">{t[1]}</h2><p class="hmap__hint">{t[2]}</p></header>'
            + hand_map(lang).replace("{guide}", guide) + cta + '</div>')

def trust(lang):
    return '<ul class="trust x-c6">' + "".join(f"<li>{fmt(t, lang)}</li>" for t in tx(lang, "trust")) + "</ul>"

def mbar(lang, href):
    return (f'<div class="mbar x-c6" hidden><div><b>{tx(lang, "from")} 250 €</b><span>/ {tx(lang, "night")} · ★ {fmt("{score}", lang)}</span></div>'
            f'<a class="btn btn--teal" href="{href}">{tx(lang, "check")}</a></div>')

def weather(lang, cls=""):
    L = (("Now in Lajares", "Air", "Sea", "Waves", "Sunset") if lang == "en" else ("Ahora en Lajares", "Aire", "Agua", "Olas", "Atardecer"))
    cells = "".join(f'<div><dt>{lab}</dt><dd data-k="{k}"></dd></div>' for lab, k in zip(L[1:], ("t", "s", "w", "sun")))
    return f'<aside class="wx {cls} x-c3" hidden><p class="wx__h"><i></i>{L[0]}</p><dl>{cells}</dl></aside>'

def price_line(lang, key, short=False):
    guests = {"mali": 4, "dudi": 6}[key]; p = PRICES[key]; pp = round(p / guests)
    per = tx(lang, "pp").format(pp=pp)
    if short:
        return (f'<p class="ppp ppp--card x-c9">{"Split between" if lang == "en" else "Entre"} {guests}: <b>{per}</b> '
                f'{"a night" if lang == "en" else "y noche"}</p>')
    return (f'<p class="ppp x-c9"><span class="ppp__main">{tx(lang, "from")} <b>{p} €</b> / {tx(lang, "night")}</span>'
            f'<span class="ppp__per">{"Up to" if lang == "en" else "Hasta"} {guests} {"guests" if lang == "en" else "personas"}: {per}</span></p>')

HEAD = (f'<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap" rel="stylesheet">'
        f'<link rel="stylesheet" href="{TEST}extra.css?v={{ver}}"><style>:root{{--island:url("{ISLAND_URI}")}}</style>')
ALL_ON = " ".join(f"c{i}" for i in range(1, 12))

# ---------------------------------------------------------------- build pages
def build(name, lang):
    d = "" if lang == "en" else "es/"
    src = ROOT / d / name
    s = src.read_text(encoding="utf-8")
    if 'class="c1 ' in s[:400]:   # already enhanced (enhance runs once per build)
        return False
    guide = f"/{d}lajares-guide.html"
    s = s.replace("<html ", f'<html class="{ALL_ON}" ', 1)
    s = s.replace("</head>", HEAD.replace("{ver}", VER) + "</head>", 1)

    # 10 · signature: island in the loader + two houses in the footer
    s = after(s, '<span class="loader__line"></span>', f'<svg class="sig-loader x-c10" viewBox="0 0 100 100" aria-hidden="true"><path d="{ISLAND_D}"/></svg>')
    s = before(s, '<div class="foot__cols"', f'<div class="sig-foot x-c10">{house_svg("sig-foot__h")}<svg class="sig-foot__i" viewBox="0 0 100 100" aria-hidden="true"><path d="{ISLAND_D}"/></svg></div>')

    home = f"/{d}"
    avail = f"/{d}{name if name not in ('lajares-guide.html', 'index.html') else ''}#availability"
    if name == "index.html":
        for k, v in VOICE[lang].items():           # 1 · texts that sell
            s = swap(s, k, v, "c1")
        s = before(s, '<div class="hero__dots"', weather(lang, "wx--card"))   # 3 · live weather (desktop card)
        s = re.sub(r'(<section class="intro" id="intro">\s*<div class="wrap">)', lambda m: m.group(1) + weather(lang, "wx--strip"), s, count=1)  # phones
        s = re.sub(r'(<form class="quick search".*?</form>)', lambda m: m.group(1) + trust(lang), s, count=1, flags=re.S)  # 6 · trust
        s = before(s, "<!-- WHY DIRECT -->", life(lang))                      # 2 · real photos
        s = before(s, '<div class="map map--lazy', map_block(lang, guide, cta_row(lang, tx(lang, "cta_map"), avail)))   # 4 · drawn map
        s = swap(s, "rev.title", fmt(tx(lang, "rev_t"), lang), "c7")
        s = re.sub(r'(<div class="revs">.*?</figure></div>)', lambda m: m.group(1) + guestbook(lang, avail), s, count=1, flags=re.S)  # 7
        for key in ("mali", "dudi"):                                         # 9 · price per person
            s = re.sub(r'(<article class="house[^"]*" id="house-%s".*?</ul>)' % key, lambda m: m.group(1) + price_line(lang, key), s, count=1, flags=re.S)
        s = re.sub(r'(<section class="houses" id="houses">\s*<div class="wrap">\s*<header class="sec-head">)',
                   lambda m: m.group(1) + house_svg("sig-houses x-c10"), s, count=1)
        s = swap(s, "place.guide", "Borja's 10 spots" if lang == "en" else "Los 10 sitios de Borja", "c5")
    elif name in ("mali-house.html", "dudi-house.html"):
        key = name.split("-")[0]
        s = re.sub(r'(<p class="bookcard__price">.*?</p>)', lambda m: m.group(1) + price_line(lang, key, True), s, count=1, flags=re.S)
    if name not in ("lajares-guide.html",) and 'class="is-loading page-guide' not in s:   # content pages: bar points to the houses
        s = s.replace("</main>", mbar(lang, avail) + "</main>", 1)
    else:
        s = s.replace("</main>", mbar(lang, f"{home}#houses").replace(tx(lang, "check"), tx(lang, "see")) + "</main>", 1)
    if name == "lajares-guide.html":
        big = "Borja's 10 spots" if lang == "en" else "Los 10 sitios de Borja"
        s = re.sub(r'(<p class="hero__title"><span class="line"><span)(>)(.*?)(</span>)',
                   lambda m: f'{m.group(1)} data-sw="c5" data-alt="{H.escape(m.group(3))}">{big}{m.group(4)}', s, 1)
        intro = ("These are the ten places I send every guest to. A couple are famous; most are just down the track. — Borja"
                 if lang == "en" else
                 "Estos son los diez sitios a los que mando a todos mis huéspedes. Un par son famosos; casi todos están a la vuelta de la pista. — Borja")
        s = re.sub(r'(<p class="statement statement--sm rv")(>)(.*?)(</p>)',
                   lambda m: f'{m.group(1)} data-sw="c5" data-alt="{H.escape(m.group(3))}">{intro}{m.group(4)}', s, 1)
        tip = "Tip:" if lang == "en" else "Consejo:"
        extra = "".join(f'<article class="gitem rv x-c5"><span class="gitem__n">{7 + i:02d}</span>{ico(SPOT_ICONS[(3, 0, 1, 2)[i]])}<h2>{t}</h2><p>{p}</p>'
                        f'<p class="gitem__tip"><b>{tip}</b> {tp}</p></article>' for i, (t, p, tp) in enumerate(EXTRA_SPOTS[lang]))
        s = re.sub(r'(<div class="guide__list">.*?)(\s*</div>\s*</div>\s*</section>)', lambda m: m.group(1) + extra + m.group(2), s, count=1, flags=re.S)
        n = iter(range(1, 20))
        s = re.sub(r'<article class="gitem rv', lambda m: f'<article id="spot-{next(n)}" class="gitem rv', s)
        gt, gs = tx(lang, "guide_cta")
        band = (f'<div class="cta-row x-c6"><div><p class="cta-row__t">{gt}</p><p class="cta-row__s">{gs}</p></div>'
                f'<a class="btn btn--teal" href="{home}#houses">{tx(lang, "see")} <i class="arrow"></i></a></div>')
        s = before(s, '<section class="getting">', f'<section class="guide-map"><div class="wrap">{map_block(lang, guide, band)}</div></section>\n  ')

    s = s.replace("</body>", f'<script src="{TEST}extra.js?v={VER}"></script></body>', 1)
    out = OUT / d / name; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding="utf-8")

VER = "1"   # bump to refresh cached css/js
