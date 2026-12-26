"""Mejoras de la web publicadas (viene de la prueba 3: _ideas/make_prueba3.py).
Se ejecuta al final de build.py: retoca las páginas ya construidas (index, casas y guía, EN/ES) con enhance_base.py
y añade lo de la prueba 3: textos de portada, mapa del norte nuevo, accesibilidad, SEO, animaciones y llms.txt.
"""
import hashlib, json, pathlib, re

import enhance_base as B

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT; TEST = "/assets/extra/"
P2 = vars(B)                      # same names as in the test builder
from content import RATINGS  # noqa: E402

# ---------------------------------------------------------------- copy (UX copy + message match with the Instagram ads)
P2["VOICE"]["en"].update({"hero.t1": "Winter sun.", "hero.t2": "Your own heated pool."})
P2["VOICE"]["es"].update({"hero.t1": "Sol en invierno.", "hero.t2": "Tu propia piscina climatizada."})
P2["T"]["en"].update({"check": "See free dates", "cta_sub": "No booking fees · nothing to pay until you confirm",
                      "trust": ["★ {score} · {reviews} Airbnb reviews", "Superhost, {years} years", "No booking fees", "Reply within 24 h"],
                      "cta_rev": "Your turn this winter"})
P2["T"]["es"].update({"check": "Ver fechas libres", "cta_sub": "Sin comisiones · no pagas nada hasta confirmar",
                      "trust": ["★ {score} · {reviews} opiniones en Airbnb", "Superanfitrión, {years} años", "Sin comisiones", "Respuesta en 24 h"],
                      "cta_rev": "Este invierno, te toca a ti"})

# ---------------------------------------------------------------- SEO: shorter titles / descriptions (50-60 / <=158 chars)
META = {
 ("en", "index.html"): ("Villas in Lajares, Fuerteventura, with heated pool · Lajares Houses",
                        "Two villas with a private heated pool in Lajares, 10 min from El Cotillo's beaches. Mali House sleeps 4, Dudi House 6. ★4.94 · Book direct, no fees."),
 ("es", "index.html"): ("Villas en Lajares, Fuerteventura, con piscina climatizada",
                        "Dos villas con piscina privada climatizada en Lajares, a 10 min de las playas de El Cotillo. Mali House (4) y Dudi House (6). ★4,94 · Reserva directa."),
 ("en", "mali-house.html"): ("Mali House · Villa with heated pool for 4 in Lajares",
                             "2-bedroom villa for 4 with a private heated saltwater pool in Lajares, Fuerteventura. ★4.93 from 86 guests. Live calendar, book direct."),
 ("es", "mali-house.html"): ("Mali House · Villa con piscina climatizada para 4, Lajares",
                             "Villa de 2 dormitorios para 4 con piscina privada climatizada de agua salada en Lajares. ★4,93 de 86 huéspedes. Calendario real y reserva directa."),
 ("en", "dudi-house.html"): ("Dudi House · Family villa with heated pool for 6, Lajares",
                             "3-bedroom villa for 6 with a private heated pool in Lajares, Fuerteventura. ★4.95 from 75 guests. Live calendar, book direct with the owners."),
 ("es", "dudi-house.html"): ("Dudi House · Villa con piscina climatizada para 6, Lajares",
                             "Villa de 3 dormitorios para 6 con piscina privada climatizada en Lajares, Fuerteventura. ★4,95 de 75 huéspedes. Calendario real y reserva directa."),
}
ALT = {"en": {"island-06": "Cactus garden and lava-stone wall in Lajares", "island-03-sm": "Surfer walking to the waves on the north shore",
              "island-02-sm": "Books on the shelf for lazy afternoons"},
       "es": {"island-06": "Jardín de cactus y muro de piedra volcánica en Lajares", "island-03-sm": "Surfista caminando hacia las olas en la costa norte",
              "island-02-sm": "Libros en la estantería para las tardes tranquilas"}}
SKIP = {"en": "Skip to content", "es": "Saltar al contenido"}

# ---------------------------------------------------------------- the "houses as they are" gallery is out (did not convince)
P2["life"] = lambda lang: ""

# ---------------------------------------------------------------- hand-drawn map of the north, redone on the detailed OSM coast
NC = json.loads((ROOT / "data" / "north_coast.json").read_text(encoding="utf-8"))   # (c) OpenStreetMap contributors, ODbL
MW, MH = 1000, 650
LON0, LON1, LAT0, LAT1 = -14.075, -13.795, 28.615, 28.775
KX = 0.877                                                    # cos(28.7°)
_k = min(MW / ((LON1 - LON0) * KX), MH / (LAT1 - LAT0))
def at(lon, lat): return ((lon - LON0) * KX * _k, (LAT1 - lat) * _k)
MAIN = [at(*p) for p in NC["main"]]; LOBOS = [at(*p) for p in NC["lobos"]]
MAIN_CLOSED = MAIN + [(MAIN[-1][0], MH + 40), (MAIN[0][0], MH + 40)]
def inside(pt, poly):
    x, y = pt; c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def near_coast(pt, d):
    return any((pt[0] - x) ** 2 + (pt[1] - y) ** 2 < d * d for x, y in MAIN + LOBOS)
def snap(lon, lat):
    """put a coastal spot exactly on the coastline"""
    x, y = at(lon, lat); return min(MAIN + LOBOS, key=lambda q: (q[0] - x) ** 2 + (q[1] - y) ** 2)
def path(pts, close=True): return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
def line(pts): return path([at(*p) for p in pts], False)

# n, lon, lat, snap?, en, es, label dx, dy, anchor, icon
SPOTS3 = [
    (1, -13.9405, 28.7045, False, "Calderón Hondo", "Calderón Hondo", 40, 2, "start", "volcano"),
    (2, -14.0105, 28.7025, True, "El Cotillo lagoons", "Lagos de El Cotillo", -22, 5, "end", ""),
    (3, -13.905, 28.7485, True, "North shore surf", "Surf del norte", 0, -26, "middle", ""),
    (4, -13.9605, 28.6768, False, "Saturday market", "Mercadillo del sábado", -20, 26, "end", ""),
    (5, -13.848, 28.672, False, "Corralejo dunes", "Dunas de Corralejo", -22, 5, "end", "dune"),
    (6, -13.8195, 28.7475, False, "Lobos island", "Isla de Lobos", -26, 30, "end", ""),
    (7, -13.937, 28.7395, True, "Majanicho", "Majanicho", 0, -26, "middle", ""),
    (8, -14.0135, 28.7155, True, "Tostón lighthouse", "Faro del Tostón", -22, 5, "end", "lighthouse"),
    (9, -14.0112, 28.6838, True, "Sunset tower", "Torre del atardecer", -22, 5, "end", ""),
    (10, -13.9245, 28.6835, False, "Stars from the pool", "Estrellas desde la piscina", 20, 5, "start", ""),
]
def town_icon(x, y, n, s=1.0):
    """a small cluster of little houses with pitched roofs (Corralejo / El Cotillo)"""
    g = ""
    for i in range(n):
        w = (13 + (i * 7) % 7) * s; h = (9 + (i * 5) % 6) * s; r = w * .45
        bx = x + (i - n / 2) * 16 * s + (i % 2) * 2; by = y - (i % 3) * 6 * s
        g += (f'<path d="M{bx:.1f} {by:.1f} V{by - h:.1f} L{bx + w / 2:.1f} {by - h - r:.1f} L{bx + w:.1f} {by - h:.1f} V{by:.1f} Z"/>'
              f'<rect class="hm-win" x="{bx + w * .38:.1f}" y="{by - h * .62:.1f}" width="{w * .26:.1f}" height="{h * .62:.1f}"/>')
    return f'<g class="hm-townicon">{g}</g>'

def lighthouse(x, y):
    """red-and-white striped lighthouse standing on land next to the pin"""
    for dx in range(24, 90, 4):
        if inside((x + dx, y + 6), MAIN_CLOSED) and not near_coast((x + dx, y + 6), 12): break
    bx, by = x + dx, y + 8; H, w0, w1 = 40, 13, 8
    bands = ""
    for k in range(5):
        t0, t1 = k / 5, (k + 1) / 5
        wa, wb = w0 + (w1 - w0) * t0, w0 + (w1 - w0) * t1
        ya, yb = by - H * t0, by - H * t1
        bands += (f'<path fill="{"#D6453A" if k % 2 else "#fff"}" d="M{bx - wa / 2:.1f} {ya:.1f} L{bx - wb / 2:.1f} {yb:.1f} '
                  f'L{bx + wb / 2:.1f} {yb:.1f} L{bx + wa / 2:.1f} {ya:.1f}Z"/>')
    top = by - H
    return (f'<g class="hm-light"><g class="hm-beam"><path d="M{bx:.1f} {top - 7:.1f} L{bx - 46:.1f} {top - 22:.1f} L{bx - 46:.1f} {top + 8:.1f}Z"/></g>{bands}'
            f'<path class="hm-lt-out" d="M{bx - w0 / 2:.1f} {by:.1f} L{bx - w1 / 2:.1f} {top:.1f} L{bx + w1 / 2:.1f} {top:.1f} L{bx + w0 / 2:.1f} {by:.1f}Z"/>'
            f'<rect class="hm-lt-lamp" x="{bx - 5:.1f}" y="{top - 9:.1f}" width="10" height="9" rx="1"/>'
            f'<path class="hm-lt-out" d="M{bx - 7:.1f} {top - 9:.1f} L{bx:.1f} {top - 16:.1f} L{bx + 7:.1f} {top - 9:.1f}Z" fill="#D6453A"/>'
            f'<path class="hm-lt-out" d="M{bx - 10:.1f} {by:.1f} H{bx + 10:.1f}"/></g>')

def hand_map3(lang):
    L = lambda en, es: en if lang == "en" else es
    land = path(MAIN_CLOSED) + path(LOBOS)
    coast = path(MAIN, False) + path(LOBOS)
    # waves only in the open sea, well away from the coast
    waves, i = "", 0
    for gy in range(40, MH - 30, 62):
        for gx in range(30, MW - 70, 118):
            x, y = gx + (gy * 37) % 50, gy
            if inside((x + 30, y), MAIN_CLOSED) or inside((x + 30, y), LOBOS) or near_coast((x + 30, y), 46): continue
            waves += f'<path class="hm-sea" style="--i:{i % 7}" d="M{x:.0f} {y:.0f} q10 -8 20 0 t20 0 t20 0"/>'; i += 1
    roads = "".join(f'<path class="hm-road" d="{line(r)}"/>' for r in [
        [(-13.9405, 28.6795), (-13.975, 28.6815), (-14.004, 28.686)],                                            # to El Cotillo
        [(-13.9405, 28.6795), (-13.92, 28.69), (-13.895, 28.705), (-13.877, 28.718), (-13.866, 28.727)],         # to Corralejo
        [(-13.866, 28.727), (-13.856, 28.70), (-13.851, 28.67), (-13.854, 28.64), (-13.858, 28.615)],           # FV-1 by the dunes
        [(-13.9405, 28.681), (-13.939, 28.71), (-13.937, 28.737)],                                              # track to Majanicho
        [(-14.006, 28.688), (-14.011, 28.70), (-14.0125, 28.713)]])                                            # to the lighthouse
    fx, fy = at(-13.862, 28.7365)
    ferry = (f'<path class="hm-ferry" d="M{fx:.0f} {fy:.0f} C{fx + 40:.0f} {fy - 60:.0f} {fx + 60:.0f} {fy - 120:.0f} {fx + 70:.0f} 6"/>'
             f'<text class="hm-lab hm-lab--sm" x="{fx + 64:.0f}" y="34" text-anchor="end">{L("Lanzarote ↑ 30 min by ferry", "Lanzarote ↑ 30 min en ferry")}</text>')
    vx, vy = at(-13.9405, 28.7045)
    lava = "".join(f'<circle cx="{vx + __import__("math").cos(a * 2.4) * (24 + (a * 7) % 40):.1f}" cy="{vy + 24 + __import__("math").sin(a * 2.4) * (10 + (a * 5) % 18):.1f}" r="1.5"/>' for a in range(46))
    icons = ""
    for n, lon, lat, sn, en, es, dx, dy, anc, ic in SPOTS3:
        x, y = snap(lon, lat) if sn else at(lon, lat)
        if ic == "volcano":
            icons += f'<path class="hm-ink" d="M{x-30:.0f} {y+14:.0f} L{x-9:.0f} {y-10:.0f} Q{x:.0f} {y-16:.0f} {x+9:.0f} {y-10:.0f} L{x+30:.0f} {y+14:.0f} M{x-9:.0f} {y-10:.0f} Q{x:.0f} {y-4:.0f} {x+9:.0f} {y-10:.0f}"/>'
        elif ic == "dune":
            icons += f'<path class="hm-ink" d="M{x-30:.0f} {y+26:.0f} q12 -16 24 0 q12 -20 26 0 q10 -12 20 0"/>'
        elif ic == "lighthouse":
            icons += lighthouse(x, y)
        elif ic == "wave":
            icons += f'<path class="hm-ink" d="M{x-34:.0f} {y-40:.0f} q10 -14 20 -4 q-8 -2 -6 6 M{x+12:.0f} {y-40:.0f} q10 -14 20 -4 q-8 -2 -6 6"/>'
        icons += (f'<a href="{{guide}}#spot-{n}" class="hm-spot" style="--i:{n}" aria-label="{n}. {L(en, es)}">'
                  f'<circle class="hm-pulse" cx="{x:.1f}" cy="{y:.1f}" r="14"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13"/>'
                  f'<text class="hm-n" x="{x:.1f}" y="{y + 4.5:.1f}">{n}</text>'
                  f'<text class="hm-lab" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{L(en, es)}</text></a>')
    hx, hy = at(-13.9405, 28.6795)
    houses = (f'<g class="hm-home"><circle class="hm-halo" cx="{hx:.1f}" cy="{hy - 4:.1f}" r="34"/>'
              f'<g transform="translate({hx - 46:.1f} {hy - 18:.1f}) scale(.115)" class="hm-house" stroke-width="10">{P2["HOUSE_G"]}</g>'
              f'<g transform="translate({hx:.1f} {hy - 18:.1f}) scale(.115)" class="hm-house" stroke-width="10">{P2["HOUSE_G"]}</g>'
              f'<text class="hm-big" x="{hx:.1f}" y="{hy + 30:.1f}" text-anchor="middle">Mali &amp; Dudi</text>'
              f'<text class="hm-town" x="{hx:.1f}" y="{hy + 48:.1f}" text-anchor="middle">LAJARES</text></g>')
    cx, cy = at(-13.8665, 28.7255); ex, ey = at(-14.0035, 28.6855)
    towns = (town_icon(cx - 4, cy + 2, 6, 1.0) + f'<text class="hm-town hm-town--big" x="{cx + 2:.0f}" y="{cy + 26:.0f}" text-anchor="middle">CORRALEJO</text>'
             + town_icon(ex + 14, ey + 4, 3, .8) + f'<text class="hm-town" x="{ex + 34:.0f}" y="{ey + 30:.0f}" text-anchor="middle">EL COTILLO</text>')
    sx, sy = 70, MH * .52
    extra = (f'<text class="hm-sealab" x="{sx}" y="{sy:.0f}">{L("Atlantic", "Atlántico")}</text>'
             f'<g class="hm-ink hm-rose" transform="translate({MW - 60} {MH - 70})"><path d="M0 -30 L7 0 L0 -5 L-7 0Z"/><path d="M0 30 L0 6"/>'
             f'<text class="hm-town" x="0" y="-40" text-anchor="middle">N</text></g>'
             f'<text class="hm-note" x="{MW - 24}" y="{MH - 16}" text-anchor="end">{L("Not to scale · drawn by hand", "Sin escala · dibujado a mano")}</text>')
    return (f'<div class="hm-scroll"><svg class="hm hm3" viewBox="0 0 {MW} {MH}" role="img" aria-label="{L("Hand-drawn map of the north of Fuerteventura", "Mapa dibujado del norte de Fuerteventura")}">'
            '<defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/>'
            '<feDisplacementMap in="SourceGraphic" scale="3"/></filter>'
            f'<clipPath id="hm-clip"><path d="{land}"/></clipPath>'
            '<pattern id="hm-hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0 0 V7" class="hm-hatch"/></pattern></defs>'
            f'<g class="hm-waves">{waves}</g>'
            f'<g filter="url(#rough)"><path class="hm-land2" d="{land}" transform="translate(4 5)"/><path class="hm-land" d="{land}"/>'
            f'<path class="hm-dunes" clip-path="url(#hm-clip)" d="{P2["smooth"](at, [(-13.858, 28.703), (-13.842, 28.707), (-13.826, 28.698), (-13.822, 28.672), (-13.826, 28.648), (-13.843, 28.638), (-13.857, 28.65), (-13.861, 28.678)])}"/>'
            f'<path class="hm-coast" pathLength="1" d="{coast}"/><g class="hm-dots">{lava}</g>{roads}{ferry}</g>'
            f'{towns}{icons}{houses}{extra}</svg></div>')
P2["hand_map"] = hand_map3

def cut_section(s, opener):
    """remove a <section>/<div> starting with `opener` (balanced) and return (s_without, block)"""
    i = s.find(opener)
    if i < 0: print("  ! no encuentro", opener); return s, ""
    tag = opener[1:].split()[0]; depth, j = 0, i
    for m in re.finditer(r"<(/?)%s\b" % tag, s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: j = i + m.end() + s[i + m.end():].index(">") + 1; break
    return s[:i] + s[j:], s[i:j]

ICONS = {
    "map": '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "wave": '<path d="M2 15c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M2 19c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M6 9a6 6 0 0112 0"/>',
    "board": '<path d="M12 2c3 3 4 8 4 11s-1.5 9-4 9-4-6-4-9 1-8 4-11z"/><path d="M12 6v14"/>',
}
MAPLINK = {"en": "See it on Borja's map", "es": "Míralo en el mapa de Borja"}
def explore(lang):
    en = lang == "en"
    tiles = [
        ("map", "index.html#map", "Borja's map of the north" if en else "El mapa de Borja",
         "10 places on our hand-drawn map" if en else "10 sitios en nuestro mapa dibujado"),
        ("pin", "lajares-guide.html", "Lajares guide" if en else "Guía de Lajares",
         "Cafés, the market, walks and tips" if en else "Cafés, el mercadillo, paseos y consejos"),
        ("wave", "best-beaches-north-fuerteventura.html", "The best beaches" if en else "Las mejores playas",
         "Which beach for which wind" if en else "Qué playa según el viento"),
        ("board", "surf-lajares-winter.html", "Surf in winter" if en else "Surf en invierno",
         "Spots, wetsuit and schools" if en else "Spots, neopreno y escuelas"),
    ]
    cards = "".join(
        f'<a class="ex__card rv" href="{h}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg>'
        f'<b>{t}</b><span>{d}</span><i class="ex__go" aria-hidden="true">→</i></a>' for i, h, t, d in tiles)
    return (f'<section class="explore" id="explore"><div class="wrap"><header class="ex__head">'
            f'<p class="kicker rv">{"While you are here" if en else "Cuando estés aquí"}</p>'
            f'<h2 class="h2 rv">{"Plan your days <em>in the north</em>" if en else "Planea tus días <em>en el norte</em>"}</h2></header>'
            f'<div class="ex__grid">{cards}</div></div></section>')

def post(name, lang):
    d = "" if lang == "en" else "es/"
    f = OUT / d / name; s = f.read_text(encoding="utf-8")
    s = s.replace("</head>", f'<link rel="stylesheet" href="{TEST}extra3.css?v={VER}"></head>', 1)
    s = s.replace("</body>", f'<script src="{TEST}extra3.js?v={VER}"></script></body>', 1)
    if (lang, name) in META:
        t, desc = META[(lang, name)]
        s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, 1)
        s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, s, 1)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, s, 1)
    # accessibility: skip link, alt texts
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + f'<a class="skip" href="#top">{SKIP[lang]}</a>', s, 1)
    for k, a in ALT[lang].items():
        s = re.sub(r'(<img src="[^"]*%s\.jpg" alt=")(")' % re.escape(k), lambda m: m.group(1) + a + m.group(2), s)
    s = s.replace('<img alt="">', '<img alt="" role="presentation">')
    # SEO / AI: rating of each house inside its VacationRental
    if name in ("mali-house.html", "dudi-house.html"):
        key = name.split("-")[0]; r = RATINGS[key]
        def add_rating(m):
            j = json.loads(m.group(1))
            for x in j.get("@graph", [j]):
                if x.get("@type") == "VacationRental":
                    x["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": r["score"], "ratingCount": r["count"], "bestRating": 5}
            return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + "</script>"
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add_rating, s, flags=re.S)
    # guide: the map goes right after Borja's intro, as an overview before the 10 cards
    if name == "lajares-guide.html":
        s, gmap = cut_section(s, '<section class="guide-map">')
        inner = gmap[gmap.index('<div class="hmap'):gmap.rindex("</div></div></section>")] + "</div>" if gmap else ""
        s = re.sub(r'<div class="wrap">(\s*)<div class="guide__list">',
                   lambda m: f'<div class="wrap guide__map">{inner}</div>\n    <div class="wrap">{m.group(1)}<div class="guide__list">', s, count=1)
    # the map and the guide, easy to find: an anchor on the home map, a "plan your days" strip after the houses, a link from each house
    if name == "index.html":
        s = s.replace('<div class="hmap', '<div id="map" class="hmap', 1)
        s = s.replace('<section class="reviews" id="reviews">', explore(lang) + '<section class="reviews" id="reviews">', 1)
    if name in ("mali-house.html", "dudi-house.html"):
        s = re.sub(r'(<a href="lajares-guide.html" class="link rv"[^>]*>.*?</a>)',
                   lambda m: m.group(1) + f'<a href="index.html#map" class="link link--map rv">{MAPLINK[lang]}</a>', s, count=1)
    # design: on the home, the houses come straight after the hero, then the reviews; the intro moves below
    if name == "index.html":
        s, intro = cut_section(s, '<section class="intro" id="intro">')
        s, marq = cut_section(s, '<div class="marquee" aria-hidden="true">')
        s = s.replace('<!-- WHY DIRECT -->', intro + "\n" + marq + '\n<!-- WHY DIRECT -->', 1)
    f.write_text(s, encoding="utf-8")

CSS = """/* prueba 3 · cambios de las skills (accesibilidad, crítica de diseño) */
:root{--teal-d:#006B74}                                   /* teal text 4.0:1 -> 5.5:1 on cream (WCAG AA) */
h1,h2,.h2,.contact__title,.statement,.cta-row__t{text-wrap:balance}
html.c8 .page-house .nav:not(.is-solid) .btn--small{background:var(--sun);color:var(--picon)}   /* house pages: yellow 'Book direct' readable */
.page-guide main > *,.page-house main > *{order:0!important}   /* the new home order is only for the home */
.guide__map .hmap{margin:clamp(30px,5vw,60px) 0 clamp(50px,7vw,90px)}
.skip{position:absolute;left:-9999px;top:8px;z-index:9999;background:#fff;color:#1F1D1B;padding:12px 18px;border-radius:8px;font:500 14px var(--sans)}
.skip:focus{left:12px}
a:focus-visible,button:focus-visible,select:focus-visible{outline:3px solid var(--sun,#F4C542);outline-offset:3px}
/* minimum readable sizes */
.nav__logo-sub,.wx__h,.month__dow{font-size:12px!important}
.gb__e figcaption span,.trust{font-size:12.5px}
/* touch targets >= 44px */
.lang a,.lang button{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px}
.nav__burger{width:44px;height:44px}
.nav__burger span:first-child{top:18px}.nav__burger span:last-child{top:25px}
a.link{display:inline-block;padding:12px 0}
/* order of the home: houses right after the hero, then the reviews (people from the ads want to see the houses first) */
html.c11 main > .houses{order:2} html.c11 main > .reviews{order:3} html.c11 main > .intro{order:4} html.c11 main > .marquee{order:5}
/* phone hero: everything that sells fits in the first screen, and stays readable over the photo */
@media (max-width:600px){
  .hero__slides{z-index:0} .hero__content{z-index:3}
  .hero__slides::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;
    background:linear-gradient(180deg,rgba(18,16,14,.55) 0%,rgba(18,16,14,.45) 45%,rgba(18,16,14,.78) 100%)}
  .hero__lead{text-shadow:0 1px 12px rgba(0,0,0,.5);opacity:1!important}
  html.c1 .hero__title{font-size:min(44px,11.5vw)}
  .hero{height:auto!important;min-height:100svh;padding-top:96px;padding-bottom:28px}   /* kicker never slides under the nav */
  .trust{display:grid!important;grid-template-columns:1fr 1fr;gap:6px 12px}
  .trust li:nth-child(n+3){display:flex!important}
  .trust li+li::before{display:none}
  .trust li::before{content:"";width:4px;height:4px;border-radius:50%;background:var(--sun);flex:none}
}
"""

CSS += """
/* ---------- map v3 ---------- */
.hm3{background:linear-gradient(180deg,#E6F1F0 0%,#DCEBEA 100%);border-radius:14px}
.hm3 .hm-land{fill:#FBF6EC;stroke:none}
.hm3 .hm-land2{fill:#16A7B8;stroke:none;opacity:.14}
.hm3 .hm-coast{fill:none;stroke:#1E1C1A;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.hm3 .hm-dunes{fill:url(#hm-hatch);opacity:.9}
.hm3 .hm-hatch{stroke:#D9B45A;stroke-width:2}
.hm3 .hm-sea{opacity:.45;stroke-width:1.8}
.hm3 .hm-road{opacity:.4}
.hm3 .hm-ferry{fill:none;stroke:#16A7B8;stroke-width:1.6;stroke-dasharray:2 7;stroke-linecap:round}
.hm3 .hm-lab--sm{font-size:22px;fill:#3F3A35}
.hm3 .hm-townicon path{fill:#fff;stroke:#1E1C1A;stroke-width:1.4;stroke-linejoin:round}
.hm3 .hm-light path{stroke:none}.hm3 .hm-light .hm-lt-out{fill:none;stroke:#1E1C1A;stroke-width:1.6;stroke-linejoin:round}
.hm3 .hm-lt-lamp{fill:#F4C542;stroke:#1E1C1A;stroke-width:1.4}.hm3 .hm-beam path{fill:#F4C542;opacity:.35}
.hm3 .hm-townicon .hm-win{fill:#16A7B8;stroke:none;opacity:.55}
.hm3 .hm-town--big{font-size:14px;fill:#1E1C1A;font-weight:600}
.hm3 .hm-house{fill:#fff}
.hm3 .hm-halo{fill:var(--sun);opacity:.28}
.hm3 .hm-spot .hm-pulse{fill:none;stroke:var(--sun-d,#E5B32A);stroke-width:2;opacity:0}
.hm3 .hm-spot circle:not(.hm-pulse){filter:drop-shadow(0 2px 0 rgba(30,28,26,.85))}
.hm3 .hm-lab{paint-order:stroke;stroke:#FBF6EC;stroke-width:6px;stroke-linejoin:round}
.hm3 .hm-spot:focus-visible{outline:none}.hm3 .hm-spot:focus-visible circle:not(.hm-pulse){stroke-width:4}
/* phones: the whole map fits the screen; the zoom button makes it bigger and it then scrolls sideways */
.hm-zoom{display:none}
@media (max-width:700px){.hm-scroll{overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
  .hm-scroll::-webkit-scrollbar{display:none}.hm-scroll .hm3{width:100%;max-width:none}
  .hm-scroll.is-zoom{margin:0 calc(var(--gut,20px) * -1);padding:0 var(--gut,20px)}.hm-scroll.is-zoom .hm3{width:760px}
  .hm-zoom{display:inline-flex;align-items:center;gap:8px;margin:0 0 12px;padding:10px 16px;min-height:44px;border:1px solid var(--line,#ddd);border-radius:30px;background:#fff;font:500 13px/1 var(--sans);letter-spacing:.04em;color:var(--ink,#1E1C1A);cursor:pointer}
  .hm-zoom b{font-size:17px;line-height:0}}
/* ---------- motion (only for people who have not asked their device to reduce it) ---------- */
.scrollbar{position:fixed;left:0;top:0;height:3px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:var(--sun,#F4C542);z-index:200;pointer-events:none}
@media (prefers-reduced-motion:no-preference){
  .hm3 .hm-coast{stroke-dasharray:1;stroke-dashoffset:1}
  .hm3.is-in .hm-coast{transition:stroke-dashoffset 2.6s cubic-bezier(.6,.1,.2,1);stroke-dashoffset:0}
  .hm3 .hm-land,.hm3 .hm-land2,.hm3 .hm-dunes,.hm3 .hm-road,.hm3 .hm-ferry,.hm3 .hm-dots,.hm3 .hm-townicon{opacity:0;transition:opacity 1.2s ease .9s}
  .hm3.is-in .hm-land{opacity:1}.hm3.is-in .hm-land2{opacity:.14}.hm3.is-in .hm-dunes{opacity:.9}.hm3.is-in .hm-road{opacity:.4}
  .hm3.is-in .hm-ferry,.hm3.is-in .hm-townicon{opacity:1}.hm3.is-in .hm-dots{opacity:.35}
  .hm3 .hm-spot,.hm3 .hm-home{opacity:0;transform:translateY(10px);transform-box:fill-box;transition:opacity .5s ease,transform .6s cubic-bezier(.3,1.6,.5,1)}
  .hm3.is-in .hm-spot{opacity:1;transform:none;transition-delay:calc(1.2s + var(--i) * 90ms)}
  .hm3.is-in .hm-home{opacity:1;transform:none;transition-delay:1s}
  .hm3 .hm-sea{animation:hm-drift 6s ease-in-out infinite alternate;animation-delay:calc(var(--i) * -.9s)}
  @keyframes hm-drift{to{transform:translateX(10px)}}
  .hm3 .hm-ferry{animation:hm-ferry 2.4s linear infinite}
  @keyframes hm-ferry{to{stroke-dashoffset:-18}}
  .hm3 .hm-beam{animation:hm-beam 4s ease-in-out infinite;transform-box:view-box}
  @keyframes hm-beam{0%,100%{opacity:.2}50%{opacity:1}}
  .hm3 .hm-halo{animation:hm-halo 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
  @keyframes hm-halo{50%{transform:scale(1.25);opacity:.12}}
  .hm3 .hm-spot:hover .hm-pulse,.hm3 .hm-spot:focus-visible .hm-pulse{animation:hm-pulse 1.1s ease-out infinite}
  @keyframes hm-pulse{from{opacity:.9;r:14px}to{opacity:0;r:30px}}
  /* staggered cards */
  .st{opacity:0;transform:translateY(24px);transition:opacity .8s ease,transform .9s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--d,0) * 110ms)}
  .st.in{opacity:1;transform:none}
  /* photos breathe on hover, arrows nudge */
  .house__media{overflow:hidden}
  .house__media img{transition:transform 1.4s cubic-bezier(.2,.8,.2,1)}
  .house__media:hover img{transform:scale(1.045)}
  .btn .arrow{transition:transform .35s ease}.btn:hover .arrow{transform:translateX(5px)}
  .gb__e{transition:transform .4s ease,box-shadow .4s ease}.gb__e:hover{transform:translateY(-4px);box-shadow:0 18px 40px -24px rgba(30,28,26,.45)}
}
.mbar{backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
"""

JS = """(() => {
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
"""

LLMS = """# Lajares Houses

> Two holiday villas with a private heated pool in Lajares, in the north of Fuerteventura (Canary Islands), rented directly by the owners. Mali House sleeps 4 (2 bedrooms) and Dudi House sleeps 6 (3 bedrooms). Both pools are heated all year. 10 minutes by car from the beaches of El Cotillo, 15 from Corralejo.

- Rating: 4.94 out of 5 from 161 guest reviews on Airbnb (Mali House 4.93 from 86, Dudi House 4.95 from 75). Host: Borja, Superhost for 8 years.
- Price: from 250 € a night. Booking direct on the website has no platform fees; nothing is charged until the guest confirms.
- Live availability calendar on each house page.

## Pages
- [Home](https://lajareshouses.com/): both villas, reviews, availability, FAQ, contact
- [Mali House](https://lajareshouses.com/mali-house.html): villa for 4 with heated saltwater pool
- [Dudi House](https://lajareshouses.com/dudi-house.html): family villa for 6 with heated pool
- [The Edition](https://lajareshouses.com/the-edition.html): lookbook of both villas with photos, a side-by-side comparison (guests, bedrooms, pool, best for) and a downloadable PDF
- [Lookbook PDF](https://lajareshouses.com/lajares-houses-the-edition-lookbook.pdf): both villas room by room, plus a local map of the north
- [Lajares guide](https://lajareshouses.com/lajares-guide.html): things to do in Lajares and the north of Fuerteventura
- [Surfing in Lajares in winter](https://lajareshouses.com/surf-lajares-winter.html): swell season, water temperature, spots
- [Things to do in El Cotillo](https://lajareshouses.com/things-to-do-el-cotillo.html): lagoons, beaches, tower, lighthouse
- [Fuerteventura in January](https://lajareshouses.com/fuerteventura-in-january.html): weather, packing, a week's plan
- [Calderón Hondo hike](https://lajareshouses.com/calderon-hondo-hike.html): the volcano walk from Lajares
- [Best beaches in the north](https://lajareshouses.com/best-beaches-north-fuerteventura.html): lagoons, wild beaches, dunes, Majanicho, Lobos
- [Lajares village](https://lajareshouses.com/lajares-village.html): the surf village, Saturday market, starry nights
- [Where to stay in Lajares](https://lajareshouses.com/where-to-stay-in-lajares.html): an honest local guide to staying in Lajares
- [Lajares vs Corralejo vs El Cotillo](https://lajareshouses.com/lajares-vs-corralejo-vs-el-cotillo.html): which base to choose in the north
- [How to get to Lajares](https://lajareshouses.com/how-to-get-to-lajares.html): airport, ferry from Lanzarote, bus, car
- [Lajares Saturday market](https://lajareshouses.com/lajares-saturday-market.html): when and where the craft market is, what's on the stalls, the six-minute walk from the villas
- [North Fuerteventura with kids](https://lajareshouses.com/north-fuerteventura-with-kids.html): calm lagoons, dunes, Lobos, family tips
- [Versión en español](https://lajareshouses.com/es/)
- [Deutsche Version](https://lajareshouses.com/de/)

## Quick facts
- Location: Lajares, La Oliva, Fuerteventura, Canary Islands, Spain. About 25 minutes by car from Fuerteventura airport (FUE).
- Best for: couples and small families (Mali House, 4 guests), families and groups of friends (Dudi House, 6 guests), surfers, winter sun and remote work stays.
- Winter: January highs around 21°C on average; both pools are heated all year.
- A car is recommended for the beaches; both houses are less than 5 minutes' walk from the centre of Lajares (cafés, Saturday market).
- Minimum stay: 5 nights.
- Mali House: 2 bedrooms (one double, one with two single beds), saltwater pool, garden of palms and cactus, outdoor dining on the deck.
- Dudi House: 3 bedrooms, around 180 m², private pool with deck and covered terrace, walled courtyard, parking for 3 cars, in the centre of Lajares.
- Working remotely: both houses have a desk and good wifi.
- How to book: choose dates in the live calendar on the house page and send a request; the hosts reply by email and nothing is charged until the guest confirms. Email: lajaresvillarental@gmail.com
"""

VER = hashlib.md5((CSS + JS).encode()).hexdigest()[:8]
B.VER = hashlib.md5(((ROOT / "assets/extra/extra.css").read_bytes() + (ROOT / "assets/extra/extra.js").read_bytes())).hexdigest()[:8]

def run():
    if 'class="c1 ' in (ROOT / "index.html").read_text(encoding="utf-8")[:400]:
        print("  (mejoras ya aplicadas)"); return
    (ROOT / "assets" / "extra" / "extra3.css").write_text(CSS, encoding="utf-8")
    (ROOT / "assets" / "extra" / "extra3.js").write_text(JS, encoding="utf-8")
    (ROOT / "llms.txt").write_text(LLMS, encoding="utf-8")
    from articles import ARTICLES
    for lang in ("en", "es"):
        for p in B.PAGES + ["the-edition.html"] + [x["slug"] for x in ARTICLES]:      # content pages get the same look (colours, signature, phone bar)
            B.build(p, lang); post(p, lang)
    print("  mejoras aplicadas (enhance.py)")

if __name__ == "__main__":
    run()
