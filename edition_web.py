"""«The Edition»: editorial lookbook page of both villas (EN + ES), with Rafal's photos.
Built from build.py after the articles. SEO/AI: one clear answer block, a comparison table,
FAQ, ImageGallery + ItemList + FAQPage + BreadcrumbList JSON-LD, downloadable PDF lookbook."""
from build import (SITE_URL, HOUSES, RATINGS, TPL, head, common, write, fill, url, business, house_card,
                   content_date, num)

PAGE = "the-edition.html"
PDF = "lajares-houses-the-edition-lookbook.pdf"
HERO = "img/edition/mali01-0.jpg"
I = lambda n: f"img/edition/{n}.jpg"

T = {
 "en": {
  "title": "The Edition: Mali House & Dudi House, villas with heated pools in Lajares",
  "desc": "The lookbook of Lajares Houses: two private villas with heated pools in Lajares, north Fuerteventura. Mali House sleeps 4, Dudi House sleeps 6. Photos, facts and a side-by-side comparison.",
  "crumb": "The Edition", "big": "The Edition",
  "h1": "Mali House &amp; Dudi House, <em>two private villas with heated pools in Lajares</em>",
  "answer": "Lajares Houses are two holiday villas in Lajares, a small surf village in the north of Fuerteventura, rented directly by the family that owns them. <b>Mali House</b> sleeps 4 in two bedrooms and has a saltwater pool. <b>Dudi House</b> sleeps 6 in three bedrooms, around 180 m². Both pools are private and heated all year, and both houses are less than 5 minutes' walk from the village centre.",
  "upd": "Updated",
  "ch": [
   ("I", "Mali House", "A villa for four, with its own pool",
    "White walls behind a screen of palms, a deck of warm wood and a saltwater pool at the foot of the terrace. Inside, the living room opens straight onto the water.",
    [("Guests", "4"), ("Bedrooms", "2 · one double, one with two singles"), ("Pool", "Private, saltwater, heated all year"), ("Outside", "Deck, sunbeds, outdoor dining, outdoor shower"), ("Work", "Desk and good wifi")],
    [("mali04-0", "Mali House from the garden: white walls, glass doors and the pool in front"),
     ("mali12-0", "The pool of Mali House, framed by palms and a wooden deck"),
     ("mali15-0", "Living room of Mali House opening onto the pool terrace"),
     ("mali22-0", "Palms beside the pool deck at Mali House"), ("mali22-1", "Outdoor shower with a wooden post, Mali House"),
     ("mali18-0", "Twin bedroom with striped covers, Mali House"), ("mali18-1", "Double bedroom with a view of the pool, Mali House"),
     ("mali21-0", "Flowering agave against the sky, Mali House garden"), ("mali21-1", "Sunbeds on the deck of Mali House")],
    "mali-house.html", "See Mali House and its availability"),
   ("II", "Dudi House", "A villa for six, in the heart of Lajares",
    "White edges, black lava gravel and blue water. A long table by the pool, a covered terrace, and a walled courtyard of lava stone for slow mornings.",
    [("Guests", "6"), ("Bedrooms", "3"), ("Space", "Around 180 m²"), ("Pool", "Private, heated all year"), ("Arrival", "Parking for three cars"), ("Work", "Desk and good wifi")],
    [("dudi01-0", "Dudi House and its pool, seen across the deck"),
     ("dudi08-0", "Wide white steps into the pool of Dudi House"), ("dudi08-1", "Sunbeds on volcanic gravel under the palms, Dudi House"),
     ("dudi04-0", "Pool deck of Dudi House with surfboards, palms and cactus behind"),
     ("dudi18-0", "Outdoor dining table on the covered terrace, Dudi House"), ("dudi18-1", "The pool of Dudi House from the terrace"),
     ("dudi03-0", "Open-plan living and dining room of Dudi House"),
     ("dudi19-0", "Walled courtyard of Dudi House with red chairs"), ("dudi19-1", "Giant cactus in the garden of Dudi House")],
    "dudi-house.html", "See Dudi House and its availability"),
  ],
  "cmp_k": "Side by side", "cmp_t": "Which villa <em>is for you?</em>",
  "cmp_h": ("", "Mali House", "Dudi House"),
  "cmp": [("Guests", "4", "6"), ("Bedrooms", "2", "3"), ("Pool", "Private, saltwater, heated", "Private, heated"),
          ("Best for", "Couples, friends, a small family", "Families and groups of friends"),
          ("Guest rating", "{m} on Airbnb ({mc} reviews)", "{d} on Airbnb ({dc} reviews)"),
          ("Walk to the village centre", "Under 5 minutes", "Under 5 minutes"),
          ("Minimum stay", "5 nights", "5 nights")],
  "pdf_k": "The lookbook", "pdf_t": "Take it with you", "pdf_p": "The full Edition as a PDF: both villas, room by room, and our map of the north.",
  "pdf_btn": "Download the lookbook (PDF, 13 MB)",
  "faq_k": "Questions", "faq_t": "Before you choose",
  "faq": [("Which villa is better for a family?", "Dudi House sleeps 6 in three bedrooms and has parking for three cars, so it suits families and groups. Mali House sleeps 4 in two bedrooms (one double, one with two singles) and suits couples, friends or a small family."),
          ("Are the pools heated in winter?", "Yes. Both pools are private and heated all year. Mali House has a saltwater pool."),
          ("How far are the beaches from Lajares?", "The beaches of El Cotillo are about 10 minutes by car and Corralejo about 15. Both houses are less than 5 minutes' walk from the centre of Lajares."),
          ("Can I book directly?", "Yes. Choose your dates in the live calendar on each house page and send a request. We reply by email and nothing is charged until you confirm. Minimum stay is 5 nights.")],
  "cta_k": "Book direct", "cta_t": "Two villas, <em>one quiet village</em>",
 },
 "es": {
  "title": "The Edition: Mali House y Dudi House, villas con piscina climatizada en Lajares",
  "desc": "El lookbook de Lajares Houses: dos villas privadas con piscina climatizada en Lajares, norte de Fuerteventura. Mali House para 4, Dudi House para 6. Fotos, datos y comparativa.",
  "crumb": "The Edition", "big": "The Edition",
  "h1": "Mali House y Dudi House, <em>dos villas privadas con piscina climatizada en Lajares</em>",
  "answer": "Lajares Houses son dos villas vacacionales en Lajares, un pequeño pueblo surfero del norte de Fuerteventura, que alquila directamente la familia propietaria. <b>Mali House</b> es para 4 personas, con dos dormitorios y piscina de agua salada. <b>Dudi House</b> es para 6, con tres dormitorios y unos 180 m². Las dos piscinas son privadas y climatizadas todo el año, y las dos casas están a menos de 5 minutos andando del centro del pueblo.",
  "upd": "Actualizado",
  "ch": [
   ("I", "Mali House", "Una villa para cuatro, con su propia piscina",
    "Paredes blancas tras una pantalla de palmeras, una tarima de madera cálida y una piscina de agua salada a los pies de la terraza. Dentro, el salón se abre directamente al agua.",
    [("Huéspedes", "4"), ("Dormitorios", "2 · uno doble y otro con dos camas"), ("Piscina", "Privada, de agua salada, climatizada todo el año"), ("Fuera", "Tarima, tumbonas, comedor exterior, ducha exterior"), ("Trabajo", "Escritorio y buen wifi")],
    [("mali04-0", "Mali House desde el jardín: paredes blancas, puertas de cristal y la piscina delante"),
     ("mali12-0", "La piscina de Mali House entre palmeras y tarima de madera"),
     ("mali15-0", "Salón de Mali House abierto a la terraza de la piscina"),
     ("mali22-0", "Palmeras junto a la tarima de la piscina en Mali House"), ("mali22-1", "Ducha exterior con poste de madera, Mali House"),
     ("mali18-0", "Dormitorio con dos camas y colchas de rayas, Mali House"), ("mali18-1", "Dormitorio doble con vistas a la piscina, Mali House"),
     ("mali21-0", "Pita en flor contra el cielo, jardín de Mali House"), ("mali21-1", "Tumbonas en la tarima de Mali House")],
    "mali-house.html", "Ver Mali House y su disponibilidad"),
   ("II", "Dudi House", "Una villa para seis, en el corazón de Lajares",
    "Bordes blancos, picón negro y agua azul. Una mesa larga junto a la piscina, una terraza cubierta y un patio de piedra volcánica para mañanas lentas.",
    [("Huéspedes", "6"), ("Dormitorios", "3"), ("Superficie", "Unos 180 m²"), ("Piscina", "Privada, climatizada todo el año"), ("Llegada", "Aparcamiento para tres coches"), ("Trabajo", "Escritorio y buen wifi")],
    [("dudi01-0", "Dudi House y su piscina vistas desde la tarima"),
     ("dudi08-0", "Escalones blancos de la piscina de Dudi House"), ("dudi08-1", "Tumbonas sobre picón bajo las palmeras, Dudi House"),
     ("dudi04-0", "Tarima de la piscina de Dudi House con tablas de surf y cactus detrás"),
     ("dudi18-0", "Mesa de comedor en la terraza cubierta, Dudi House"), ("dudi18-1", "La piscina de Dudi House desde la terraza"),
     ("dudi03-0", "Salón comedor diáfano de Dudi House"),
     ("dudi19-0", "Patio de Dudi House con sillas rojas"), ("dudi19-1", "Cardón gigante en el jardín de Dudi House")],
    "dudi-house.html", "Ver Dudi House y su disponibilidad"),
  ],
  "cmp_k": "Comparativa", "cmp_t": "¿Qué villa <em>es para ti?</em>",
  "cmp_h": ("", "Mali House", "Dudi House"),
  "cmp": [("Huéspedes", "4", "6"), ("Dormitorios", "2", "3"), ("Piscina", "Privada, agua salada, climatizada", "Privada, climatizada"),
          ("Ideal para", "Parejas, amigos, familia pequeña", "Familias y grupos de amigos"),
          ("Valoración", "{m} en Airbnb ({mc} opiniones)", "{d} en Airbnb ({dc} opiniones)"),
          ("Andando al centro del pueblo", "Menos de 5 minutos", "Menos de 5 minutos"),
          ("Estancia mínima", "5 noches", "5 noches")],
  "pdf_k": "El lookbook", "pdf_t": "Llévatelo", "pdf_p": "The Edition completa en PDF: las dos villas, estancia por estancia, y nuestro mapa del norte.",
  "pdf_btn": "Descargar el lookbook (PDF, 13 MB)",
  "faq_k": "Preguntas", "faq_t": "Antes de elegir",
  "faq": [("¿Qué villa es mejor para una familia?", "Dudi House es para 6 personas, con tres dormitorios y aparcamiento para tres coches, así que va bien a familias y grupos. Mali House es para 4, con dos dormitorios (uno doble y otro con dos camas), ideal para parejas, amigos o una familia pequeña."),
          ("¿Las piscinas están climatizadas en invierno?", "Sí. Las dos piscinas son privadas y están climatizadas todo el año. La de Mali House es de agua salada."),
          ("¿A qué distancia están las playas?", "Las playas de El Cotillo están a unos 10 minutos en coche y Corralejo a unos 15. Las dos casas están a menos de 5 minutos andando del centro de Lajares."),
          ("¿Puedo reservar directamente?", "Sí. Elige fechas en el calendario de cada casa y envía la solicitud. Te respondemos por email y no se cobra nada hasta que confirmas. La estancia mínima es de 5 noches.")],
  "cta_k": "Reserva directa", "cta_t": "Dos villas, <em>un pueblo tranquilo</em>",
 },
}

CSS = """<style>
.ed-answer{font:300 clamp(20px,2.1vw,26px)/1.6 var(--serif);max-width:860px}
.ed-answer b{font-weight:400;color:var(--teal-d)}
.ed-upd{font:400 12px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--stone);margin-top:22px}
.ed-ch{padding:clamp(60px,9vw,130px) 0;border-top:1px solid var(--line)}
.ed-ch__head{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,60px);align-items:end;margin-bottom:clamp(30px,5vw,60px)}
.ed-ch__n{font:300 clamp(80px,12vw,170px)/.8 var(--serif);font-style:italic;color:#A89270}
.ed-ch__name{font:300 clamp(46px,7vw,104px)/.95 var(--serif);letter-spacing:-.015em}
.ed-ch__sub{font:300 clamp(18px,1.8vw,24px)/1.4 var(--serif);font-style:italic;color:var(--stone);margin-top:12px}
.ed-ch__body{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(24px,5vw,80px);margin-bottom:clamp(30px,5vw,60px)}
.ed-ch__p{font:300 clamp(19px,1.8vw,24px)/1.6 var(--serif)}
.ed-spec{display:grid;grid-template-columns:auto 1fr;border-top:1px solid var(--line)}
.ed-spec dt,.ed-spec dd{padding:14px 0;border-bottom:1px solid var(--line)}
.ed-spec dt{font:500 11px/1.6 var(--sans);letter-spacing:.26em;text-transform:uppercase;color:#A89270;padding-right:28px;padding-top:18px}
.ed-spec dd{font:300 18px/1.5 var(--serif)}
.ed-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:clamp(8px,1.2vw,18px)}
.ed-grid figure{margin:0;overflow:hidden;background:var(--sand)}
.ed-grid img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s var(--ease)}
.ed-grid figure:hover img{transform:scale(1.03)}
.ed-grid .w{grid-column:span 6;aspect-ratio:16/8}
.ed-grid .t{grid-column:span 3;aspect-ratio:3/4}
.ed-grid .h{grid-column:span 4;aspect-ratio:4/3}.ed-grid .s{grid-column:span 2;aspect-ratio:auto}
.ed-grid figcaption{position:absolute;left:-9999px}
.ed-ch__link{display:inline-flex;margin-top:clamp(26px,4vw,44px)}
.ed-cmp{width:100%;border-collapse:collapse;font:300 17px/1.5 var(--sans)}
.ed-cmp th,.ed-cmp td{padding:18px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.ed-cmp thead th{font:300 clamp(22px,2.4vw,32px)/1.1 var(--serif)}
.ed-cmp tbody th{font:500 11px/1.6 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:#A89270;width:28%}
.ed-pdf{display:grid;grid-template-columns:1fr auto;gap:30px;align-items:center;padding:clamp(30px,5vw,60px);background:var(--lava);color:#fff}
.ed-pdf .kicker{color:#CDBB98}.ed-pdf h2{font:300 clamp(34px,4vw,56px)/1.05 var(--serif)}
.ed-pdf p{opacity:.8;margin-top:10px}
@media (max-width:860px){.ed-ch__body,.ed-pdf{grid-template-columns:1fr}.ed-grid .t,.ed-grid .h,.ed-grid .s{grid-column:span 6;aspect-ratio:4/3}}
</style>"""


def gallery(photos, house):
    # wide, then two tall, then wide/small pairs: magazine rhythm
    cls = ["w", "t", "t", "w", "t", "t", "t", "t", "w"]
    out = []
    for i, (n, alt) in enumerate(photos):
        c = cls[i % len(cls)]
        out.append(f'<figure class="{c} rv" style="position:relative"><img src="{{{{root}}}}{I(n)}" '
                   f'srcset="{{{{root}}}}{I(n + "-sm")} 900w, {{{{root}}}}{I(n)} 1800w" sizes="(max-width: 860px) 100vw, {"100vw" if c == "w" else "50vw"}" '
                   f'alt="{alt}" loading="lazy"><figcaption>{alt}</figcaption></figure>')
    return '<div class="ed-grid">' + "".join(out) + "</div>"


def build_edition(lang):
    t = T[lang]; es = lang == "es"
    m, d = RATINGS["mali"], RATINGS["dudi"]
    fmt = lambda s: s.format(m=num(m["score"], lang), mc=m["count"], d=num(d["score"], lang), dc=d["count"])
    chapters = []
    for no, name, sub, para, spec, photos, link, link_t in t["ch"]:
        dl = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in spec)
        chapters.append(
            f'<section class="ed-ch" id="{name.split()[0].lower()}"><div class="wrap">'
            f'<header class="ed-ch__head"><span class="ed-ch__n rv" aria-hidden="true">{no}</span>'
            f'<div><h2 class="ed-ch__name rv">{name}</h2><p class="ed-ch__sub rv">{sub}</p></div></header>'
            f'<div class="ed-ch__body"><p class="ed-ch__p rv">{para}</p><dl class="ed-spec rv">{dl}</dl></div>'
            f'{gallery(photos, name)}'
            f'<a class="btn btn--dark ed-ch__link rv" href="{link}">{link_t} →</a></div></section>')
    rows = "".join(f"<tr><th scope=\"row\">{a}</th><td>{fmt(b)}</td><td>{fmt(c)}</td></tr>" for a, b, c in t["cmp"])
    h0, h1, h2 = t["cmp_h"]
    cmp = (f'<section class="ed-ch" id="compare"><div class="wrap wrap--narrow"><header class="sec-head"><p class="kicker rv">{t["cmp_k"]}</p>'
           f'<h2 class="h2 rv">{t["cmp_t"]}</h2></header><table class="ed-cmp rv"><thead><tr><th>{h0}</th><th scope="col">{h1}</th><th scope="col">{h2}</th></tr></thead>'
           f'<tbody>{rows}</tbody></table></div></section>')
    pdf = (f'<section class="ed-ch"><div class="wrap"><div class="ed-pdf rv"><div><p class="kicker">{t["pdf_k"]}</p><h2>{t["pdf_t"]}</h2><p>{t["pdf_p"]}</p></div>'
           f'<a class="btn btn--teal" href="/{PDF}" download>{t["pdf_btn"]}</a></div></div></section>')
    faq = "\n".join(f'<details class="art-faq__q rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in t["faq"])
    houses = "\n".join(house_card(o, lang) for o in HOUSES.values())
    u = url(lang, PAGE)
    upd = content_date(f"{lang}:{PAGE}", t, first="2026-12-22")
    imgs = [(n, alt) for ch in t["ch"] for n, alt in ch[5]]
    ld = {"@context": "https://schema.org", "@graph": [
        business(),
        {"@type": "CollectionPage", "@id": u + "#page", "url": u, "name": t["title"], "description": t["desc"], "inLanguage": lang,
         "isPartOf": {"@id": SITE_URL + "/#site"}, "about": {"@id": SITE_URL + "/#business"}, "dateModified": upd, "datePublished": "2026-12-22",
         "primaryImageOfPage": SITE_URL + "/" + HERO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "item": {"@id": url(lang, "mali-house.html") + "#rental", "name": "Mali House", "url": url(lang, "mali-house.html")}},
             {"@type": "ListItem", "position": 2, "item": {"@id": url(lang, "dudi-house.html") + "#rental", "name": "Dudi House", "url": url(lang, "dudi-house.html")}}]}},
        {"@type": "ImageGallery", "url": u + "#gallery", "name": t["crumb"] + " · Lajares Houses", "image": [
            {"@type": "ImageObject", "contentUrl": SITE_URL + "/" + I(n), "caption": alt, "copyrightHolder": {"@id": SITE_URL + "/#business"}} for n, alt in imgs]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Lajares Houses", "item": url(lang, "index.html")},
            {"@type": "ListItem", "position": 2, "name": t["crumb"], "item": u}]},
    ]}
    vals = common(lang, PAGE)
    h = head(lang, PAGE, t["title"], t["desc"], HERO, ld) + CSS
    body = (TPL / "article.html").read_text(encoding="utf-8")
    # reuse the article shell: hero + intro, then our own sections in place of the article ones
    body = body.replace('<a href="lajares-guide.html">{{a_guide}}</a><span>/</span>', "")
    vals.update(head=h, avail_attr="", a_hero=HERO, a_crumb=t["crumb"], a_big=t["big"], a_h1=t["h1"],
                a_intro=f'{t["answer"]}</p><p class="ed-upd rv">{t["upd"]} <time datetime="{upd}">{upd}</time>',
                a_sections="\n".join(chapters) + cmp + pdf, a_faq=faq, a_faq_k=t["faq_k"], a_faq_t=t["faq_t"],
                a_cta_k=t["cta_k"], a_cta_t=t["cta_t"], a_cta_s="", a_houses=houses, a_more_k="", a_more="")
    body = body.replace('<p class="statement statement--sm rv">{{a_intro}}</p>', '<p class="ed-answer rv">{{a_intro}}</p>')
    body = body.replace('<section class="art-more">', '<section class="art-more" hidden>')
    write(lang, PAGE, fill(body, vals, lang))
