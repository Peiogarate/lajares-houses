"""
Genera la web completa a partir de templates/:
  index.html, mali-house.html, dudi-house.html  (ingles)
  es/...                                                          (espanol)
  sitemap.xml, robots.txt

Uso:  python build.py
Despues de cambiar un texto en templates/ o aqui, vuelve a ejecutarlo.
"""
import json
import re
from datetime import date
from pathlib import Path

# >>> Cambia esto por el dominio definitivo cuando la web este publicada <<<
SITE_URL = "https://lajareshouses.com"

PHONE = "+34644871336"
EMAIL = "lajaresvillarental@gmail.com"
INSTAGRAM = "https://www.instagram.com/lajareshouses/"
PINTEREST = "https://www.pinterest.com/lajareshouses/"
YOUTUBE = "https://www.youtube.com/channel/UC7d46k396AfC1a7_agyV9Cw"
TIKTOK = "https://www.tiktok.com/@lajaresvillasrent"
ADDRESS = {"@type": "PostalAddress", "streetAddress": "Calle la Costilla", "addressLocality": "Lajares",
           "addressRegion": "Las Palmas", "postalCode": "35650", "addressCountry": "ES"}

ROOT = Path(__file__).parent
TPL = ROOT / "templates"
PHOTOS = json.loads((ROOT / "assets" / "photos.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))

# ---------------------------------------------------------------- textos ES
ES = {
    'nav.houses': 'Las casas', 'nav.gallery': 'Galería', 'nav.availability': 'Disponibilidad', 'nav.lajares': 'Lajares', 'nav.map': 'Mapa', 'nav.contact': 'Contacto', 'nav.book': 'Reserva directa',
    'hero.h1': 'Casas y villas con piscina climatizada en Lajares, Fuerteventura', 'hero.t1': 'Calma volcánica,', 'hero.t2': 'tu piscina climatizada.',
    'hero.lead': 'Dos villas de diseño con piscina climatizada en el pueblo más auténtico de Fuerteventura, a pocos minutos de las playas de El Cotillo y del mejor surf de la isla.',
    'quick.house': 'Casa', 'quick.guests': 'Huéspedes', 'quick.cta': 'Ver disponibilidad',
    'intro.kicker': 'Reserva directa con los propietarios',
    'intro.statement': 'Paredes encaladas, piedra de lava negra y palmeras que se mecen con los alisios. <em>Nuestras casas están hechas para días lentos</em>, pelo salado y cenas largas bajo las estrellas.',
    'intro.seo': 'Lajares Houses son dos villas de alquiler vacacional en Lajares, al norte de Fuerteventura: <a href="mali-house.html">Mali House</a>, para 4 personas, y <a href="dudi-house.html">Dudi House</a>, para 6 personas, ambas con piscina privada climatizada. Reserva directamente con los propietarios al mejor precio.',
    'stat.homes': 'villas en Lajares', 'stat.pools': 'piscinas privadas climatizadas', 'stat.beach': 'minutos a las playas de El Cotillo', 'stat.sun': 'días de clima primaveral',
    'houses.kicker': 'Las casas', 'houses.title': 'Dos villas, <em>una forma de vivir</em>',
    'mali.tag': 'Villa minimalista · piscina climatizada · barbacoa',
    'mali.desc': 'Una villa luminosa de una planta que rodea su piscina y un jardín volcánico de palmeras y cactus. Salón, cocina y dormitorios se abren a la tarima, para que el día fluya del desayuno a la puesta de sol sin paredes de por medio.',
    'mali.a1': 'Porche, barbacoa y solárium privado', 'mali.a2': 'Cocina totalmente equipada y lavandería', 'mali.a3': 'Ducha exterior para la vuelta de la playa', 'mali.a4': 'A pie de los cafés y restaurantes de Lajares',
    'dudi.tag': 'Villa familiar · piscina climatizada · patio interior',
    'dudi.desc': 'Espacio para todos: tres dormitorios (uno de matrimonio y dos con dos camas individuales), un amplio salón-comedor abierto y una gran terraza alrededor de la piscina. Un patio de piedra volcánica da sombra y calma cuando aprieta el sol de la tarde.',
    'dudi.a1': 'Gran terraza con solárium', 'dudi.a2': 'Patio interior privado', 'dudi.a3': 'Cocina, salón y comedor abiertos', 'dudi.a4': 'Ducha exterior y sitio para las tablas',
    'spec.guests': 'huéspedes', 'spec.bedrooms': 'dormitorios', 'spec.bathrooms': 'baños', 'spec.bedroom': 'dormitorio', 'spec.bathroom': 'baño', 'spec.heated': 'piscina climat.', 'spec.terrace': 'terraza',
    'cta.dates': 'Ver fechas', 'cta.ask': 'Consultar fechas', 'cta.gallery': 'Fotos',
    'cta.disc_mali': 'Descubre Mali House', 'cta.disc_dudi': 'Descubre Dudi House',
    'gallery.kicker': 'Galería', 'gallery.title': 'Echa un <em>vistazo dentro</em>',
    'avail.kicker': 'Disponibilidad en tiempo real', 'avail.title': 'Elige tus <em>fechas</em>',
    'legend.free': 'Disponible', 'legend.busy': 'Reservado', 'legend.sel': 'Tu estancia',
    'req.in': 'Entrada', 'req.out': 'Salida', 'req.nights': 'Noches', 'req.hint': 'Toca tu día de llegada y después el de salida.',
    'req.name': 'Nombre', 'req.email': 'Email', 'req.guests': 'Huéspedes', 'req.msg': 'Mensaje (opcional)',
    'req.send': 'Enviar solicitud de reserva', 'req.ig': 'O escríbenos por Instagram', 'req.wa': 'O envíala por WhatsApp',
    'req.small': 'Sin pago ahora. Te respondemos en 24 horas con el precio y cómo confirmar.',
    'req.trust': '★ 4,94 de 161 huéspedes en Airbnb · Superanfitrión desde hace 8 años',
    'place.kicker': 'El pueblo', 'place.title': 'Lajares, el <em>alma del norte</em>',
    'place.p1': 'Entre el volcán Calderón Hondo y el Atlántico, Lajares es donde surfistas, artistas y familias vienen a bajar el ritmo. Mercadillo artesanal los sábados, pequeños cafés, escuelas de surf y pistas de tierra hacia los campos de lava, todo a pie o en bici.',
    'dist.cotillo': 'Playas y lagunas de El Cotillo', 'dist.corralejo': 'Corralejo y sus dunas', 'dist.ferry': 'Ferry a Lobos y Lanzarote', 'dist.airport': 'Aeropuerto de Fuerteventura',
    'pc.1': 'Jardines volcánicos', 'pc.2': 'Conchas de El Cotillo', 'pc.3': 'Libros para tardes lentas',
    'faq.kicker': 'Bueno saberlo', 'faq.title': 'Preguntas, <em>respondidas</em>',
    'faq.q1': '¿Por qué reservar directo y no en una plataforma?', 'faq.a1': 'Hablas directamente con los propietarios, recibes una bienvenida personal y te ahorras las comisiones de la plataforma. El calendario de esta página está sincronizado con nuestras reservas, así que las fechas que ves son reales.',
    'faq.q2': '¿La piscina está climatizada todo el año?', 'faq.a2': 'Sí. Mali House y Dudi House tienen cada una su piscina privada climatizada, así que puedes bañarte a gusto también en invierno.',
    'faq.q3': '¿Necesito coche?', 'faq.a3': 'En Lajares puedes ir andando a restaurantes, cafés y tiendas. Para explorar las playas de El Cotillo, Corralejo y el resto de la isla, un coche o una bici lo hacen fácil.',
    'faq.q4': '¿Cómo funciona la solicitud de reserva?', 'faq.a4': 'Elige tus fechas en el calendario y envía la solicitud. Te respondemos en 24 horas con el precio total y los pasos para confirmar. No se cobra nada hasta que estés de acuerdo.',
    'contact.kicker': 'Contacto', 'contact.title': 'Tu <em>casa en la isla</em> te espera.', 'contact.phone': 'Teléfono', 'contact.address': 'Dirección',
    'foot.top': 'Volver arriba ↑',
    'house.amen': 'Lo que encontrarás', 'others.kicker': 'También en Lajares', 'others.title': 'Nuestras otras <em>casas</em>',
}

# ---------------------------------------------------------------- casas
HOUSES = {
  "mali": {
    "page": "mali-house.html", "name": "Mali House", "guests": 4, "bedrooms": 2, "bathrooms": 2, "pool": True,
    "hero": "img/mali/mali-03.jpg", "card": "img/mali/mali-01-sm.jpg",
    "en": {
      "title": "Mali House · Villa with heated pool in Lajares, Fuerteventura",
      "desc": "Mali House is a 2-bedroom villa for 4 guests with a private heated pool, barbecue and volcanic garden in Lajares, Fuerteventura. Check live availability and book direct.",
      "h1": "Villa with private heated pool in Lajares, Fuerteventura · 4 guests",
      "kicker": "Villa for 4 · Lajares", "htitle": "A minimalist villa <em>around its pool</em>",
      "paras": [
        "Mali House is a bright, single-storey villa in a quiet residential street of Lajares, in the north of Fuerteventura. White walls, timber decking and big sliding windows wrap around a private heated saltwater pool, open all year and sheltered from the wind, in a fenced garden of palms, cacti and black volcanic stone.",
        "Inside there are two bedrooms and two bathrooms, an open living and dining room and a fully equipped kitchen with laundry area. Everything opens to the porch, so breakfast, siestas by the pool and barbecue dinners all happen outdoors.",
        "Lajares is a laid-back surf village where you can walk everywhere: cafés, restaurants and the supermarket are a short stroll away. The beaches and lagoons of El Cotillo are about 10 minutes by car and Corralejo about 15. Guests rate Mali House 4.93 out of 5 on Airbnb, where it is a Guest Favourite.",
      ],
      "amen": ["Private heated pool, usable all year", "Porch with outdoor dining table", "Barbecue and private solarium", "Sun loungers and volcanic garden", "Fully equipped kitchen", "Laundry area with washing machine", "Outdoor shower", "Smart TV in the living room", "Walking distance to the village"],
      "gtitle": "Mali House <em>in pictures</em>",
    },
    "es": {
      "title": "Mali House · Villa con piscina climatizada en Lajares, Fuerteventura",
      "desc": "Mali House: villa de 2 dormitorios para 4 personas con piscina privada climatizada, barbacoa y jardín volcánico en Lajares, Fuerteventura. Consulta disponibilidad y reserva directa.",
      "h1": "Villa con piscina privada climatizada en Lajares, Fuerteventura · 4 personas",
      "kicker": "Villa para 4 · Lajares", "htitle": "Una villa minimalista <em>alrededor de su piscina</em>",
      "paras": [
        "Mali House es una villa luminosa de una sola planta en una calle tranquila de Lajares, al norte de Fuerteventura. Paredes blancas, tarima de madera y grandes ventanales rodean una piscina privada climatizada de agua salada, abierta todo el año y protegida del viento, en un jardín vallado de palmeras, cactus y piedra volcánica negra.",
        "Dentro tiene dos dormitorios y dos baños, un salón-comedor abierto y una cocina totalmente equipada con zona de lavandería. Todo se abre al porche, así que desayunos, siestas junto a la piscina y cenas de barbacoa se hacen al aire libre.",
        "Lajares es un pueblo surfero y tranquilo donde se va andando a todas partes: cafés, restaurantes y supermercado están a un paseo. Las playas y lagunas de El Cotillo están a unos 10 minutos en coche y Corralejo a unos 15. Los huéspedes valoran Mali House con un 4,93 sobre 5 en Airbnb, donde es Favorito de los viajeros.",
      ],
      "amen": ["Piscina privada climatizada todo el año", "Porche con mesa de comedor exterior", "Barbacoa y solárium privado", "Tumbonas y jardín volcánico", "Cocina totalmente equipada", "Lavandería con lavadora", "Ducha exterior", "Smart TV en el salón", "A pie del centro del pueblo"],
      "gtitle": "Mali House <em>en fotos</em>",
    },
  },
  "dudi": {
    "page": "dudi-house.html", "name": "Dudi House", "guests": 6, "bedrooms": 3, "bathrooms": 2, "pool": True,
    "hero": "img/dudi/dudi-01.jpg", "card": "img/dudi/dudi-01-sm.jpg",
    "en": {
      "title": "Dudi House · Family villa with heated pool in Lajares, Fuerteventura",
      "desc": "Dudi House is a 3-bedroom villa for 6 guests with a private heated pool, large terrace and inner courtyard in Lajares, Fuerteventura. Check live availability and book direct.",
      "h1": "Family villa with private heated pool in Lajares, Fuerteventura · 6 guests",
      "kicker": "Villa for 6 · Lajares", "htitle": "Room for everyone, <em>sun all day</em>",
      "paras": [
        "Dudi House is a spacious family villa in Lajares, in the north of Fuerteventura, built around a private heated pool and a big terrace with solarium. Lava-stone walls and palms give it privacy, and an inner courtyard offers shade when the afternoon sun is strong.",
        "It has three bedrooms (one with a double bed, two with twin beds) and two full bathrooms, a generous open-plan living and dining area and a modern, fully equipped kitchen. It's ideal for families or groups of friends travelling together.",
        "Outside there is a covered terrace with sun loungers, a charcoal barbecue and an outdoor dining table. Lajares village, with its cafés, bakeries, supermarket and Saturday craft market, is a short walk away; El Cotillo's beaches are about 10 minutes by car and Corralejo about 15. Guests rate Dudi House 4.95 out of 5 on Airbnb, where it is a Guest Favourite.",
      ],
      "amen": ["Private heated pool, usable all year", "Large terrace with solarium and sun loungers", "Covered outdoor dining area", "Private inner courtyard", "Open-plan living and dining room", "Modern fully equipped kitchen", "Outdoor shower", "Space to store surfboards", "Smart TV"],
      "gtitle": "Dudi House <em>in pictures</em>",
    },
    "es": {
      "title": "Dudi House · Villa familiar con piscina climatizada en Lajares, Fuerteventura",
      "desc": "Dudi House: villa de 3 dormitorios para 6 personas con piscina privada climatizada, gran terraza y patio interior en Lajares, Fuerteventura. Consulta disponibilidad y reserva directa.",
      "h1": "Villa familiar con piscina privada climatizada en Lajares, Fuerteventura · 6 personas",
      "kicker": "Villa para 6 · Lajares", "htitle": "Espacio para todos, <em>sol todo el día</em>",
      "paras": [
        "Dudi House es una amplia villa familiar en Lajares, al norte de Fuerteventura, construida alrededor de una piscina privada climatizada y una gran terraza con solárium. Los muros de piedra volcánica y las palmeras le dan intimidad, y un patio interior ofrece sombra cuando el sol de la tarde aprieta.",
        "Tiene tres dormitorios (uno de matrimonio y dos con dos camas individuales) y dos baños completos, un salón-comedor abierto muy amplio y una cocina moderna totalmente equipada. Es ideal para familias o grupos de amigos que viajan juntos.",
        "Fuera hay una terraza cubierta con tumbonas, barbacoa de carbón y comedor al aire libre. El pueblo de Lajares, con sus cafés, panaderías, supermercado y el mercadillo artesanal de los sábados, está a un paseo; las playas de El Cotillo están a unos 10 minutos en coche y Corralejo a unos 15. Los huéspedes valoran Dudi House con un 4,95 sobre 5 en Airbnb, donde es Favorito de los viajeros.",
      ],
      "amen": ["Piscina privada climatizada todo el año", "Gran terraza con solárium y tumbonas", "Comedor exterior cubierto", "Patio interior privado", "Salón-comedor abierto", "Cocina moderna totalmente equipada", "Ducha exterior", "Sitio para guardar las tablas de surf", "Smart TV"],
      "gtitle": "Dudi House <em>en fotos</em>",
    },
  }
}

ALT_ES = {
 'mali': ['Piscina y porche de Mali House','Jardín y piscina de Mali House','Mali House desde el jardín','Mali House de noche desde el aire','Comedor exterior junto a la piscina','Salón abierto a la piscina','Salón','Comedor y cocina','Salón-comedor con vistas a la piscina','Dormitorio principal','Dormitorio principal','Dormitorio doble con vistas a la piscina','Dormitorio con dos camas','Baño con ventana al jardín','Escalera de la piscina','Ducha exterior','Piscina privada climatizada','Jardín volcánico','Barbacoa y solárium','Entrada de Mali House'],
 'dudi': ['Piscina y terraza de Dudi House','Dudi House de noche desde el aire','Comedor en la terraza cubierta','Piscina y tumbonas','Salón-comedor abierto','Comedor y cocina','Salón','Zona de estar','Dormitorio principal','Dormitorio principal','Dormitorio con tabla de surf','Dormitorio con dos camas','Rincón de la piscina','Ducha exterior','Escalera de la piscina','Patio interior','Comedor exterior','Cartel de Dudi House','Baño','Dudi House de noche'],
}

INDEX = {
  "en": {"title": "Lajares Houses · Holiday villas with heated pool in Lajares, Fuerteventura",
         "desc": "Holiday villas in Lajares, Fuerteventura: Mali House (4 guests) and Dudi House (6 guests) with private heated pools. Live availability, book direct with the owners."},
  "es": {"title": "Lajares Houses · Casas y villas con piscina climatizada en Lajares, Fuerteventura",
         "desc": "Alquiler vacacional en Lajares, Fuerteventura: Mali House (4 personas) y Dudi House (6 personas) con piscina privada climatizada. Disponibilidad en tiempo real y reserva directa."},
}
SPEC = {"en": ("guests", "bedrooms", "bedroom", "bathrooms", "bathroom", "heated pool", "terrace"),
        "es": ("huéspedes", "dormitorios", "dormitorio", "baños", "baño", "piscina climatizada", "terraza")}

# ---------------------------------------------------------------- helpers
from content import (RATINGS, HOST, COLLAGE, PRICES, LICENSES, CHECKIN, CHECKOUT, COORDS, MAPS_LINK, MAP_EMBED, LOGO, icon,
                     AMENITIES, REVIEWS, ES_EXTRA, INFO, LOC, GUIDE)
ES.update(ES_EXTRA)
ES.update({
    'nav.shop': 'Tienda', 'foot.shop': 'Tee Club',
    'shop.kicker': 'Lajares Houses · Drop 01', 'shop.t1': 'El Lajares',
    'shop.lead': 'Estamos imprimiendo nuestra primera colección. Ocho diseños del norte de Fuerteventura: surf, volcanes y atardeceres. Todavía no hay precios. Dinos cuál te gusta y te guardamos una en tu talla.',
    'shop.soon': 'Muy pronto', 'shop.coll_k': 'La colección', 'shop.coll_t': 'Ocho camisetas, <em>una isla.</em>',
    'shop.how_k': 'Cómo funciona', 'shop.how_t': 'Sin carrito. <em>Solo pregunta.</em>',
    'shop.s1t': 'Elige tu favorita', 'shop.s1': 'Pasa el ratón por una camiseta para ver la parte de delante, y tócala para ver más.',
    'shop.s2t': 'Escríbenos', 'shop.s2': 'Dinos el diseño y tu talla por email o por mensaje en Instagram.',
    'shop.s3t': 'Te guardamos una', 'shop.s3': 'Cuando la colección esté lista te mandamos el precio y cómo conseguirla: por correo o esperándote en la casa.',
    'shop.f1': 'Corte unisex · de la S a la XXL', 'shop.f2': 'Impresas en Europa', 'shop.f3': '¿Te alojas en Mali o Dudi? Pregunta por la tuya al llegar',
    'shop.cta_t': '¿Quieres <em>una?</em>', 'shop.cta': 'Los precios llegarán pronto. Escríbenos con el número del diseño y tu talla y te avisamos.',
    'shop.mail': 'Escríbenos', 'shop.ask': 'Preguntar por esta camiseta', 'shop.dm': 'Mensaje por Instagram',
    'shop.see': 'Ver la colección', 'shop.look_k': 'Lookbook', 'shop.look_t': 'Desliza la <em>colección</em>', 'shop.drag': 'Psst… arrastra las pegatinas',
})
# tienda de camisetas: retirada el 13-12-2026 (el codigo esta en el historial de git, commit anterior a 'Remove shop leftovers')

# paginas que tambien existen en aleman (las genera build_de.py a partir de las inglesas)
# beds for Google's vacation-rental data
BEDS = {"mali": [{"@type": "BedDetails", "numberOfBeds": 1, "typeOfBed": "Double"},
                 {"@type": "BedDetails", "numberOfBeds": 2, "typeOfBed": "Single"}],
        "dudi": [{"@type": "BedDetails", "numberOfBeds": 1, "typeOfBed": "Double"},
                 {"@type": "BedDetails", "numberOfBeds": 4, "typeOfBed": "Single"}]}
DE_PAGES = ["index.html", "mali-house.html", "dudi-house.html", "fully-booked.html", "lajares-guide.html",
            "surf-lajares-winter.html", "best-beaches-north-fuerteventura.html", "fuerteventura-in-january.html",
            "remote-work-fuerteventura-winter.html", "fuerteventura-in-february.html"]

def url(lang, page):
    page = "" if page == "index.html" else page
    return f"{SITE_URL}/{lang + '/' if lang in ('es', 'de') else ''}{page}"

def apply_es(html):
    pat = re.compile(r'(<(\w+)\b[^>]*?\bdata-i18n="([^"]+)"[^>]*>)(.*?)(</\2>)', re.S)
    return pat.sub(lambda m: m.group(1) + ES.get(m.group(3), m.group(4)) + m.group(5), html)

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def business():
    return {"@type": "LodgingBusiness", "@id": SITE_URL + "/#business", "name": "Lajares Houses",
            "alternateName": ["Mali & Dudi Houses", "Lajares Villa Rental"], "url": SITE_URL + "/",
            "telephone": PHONE, "email": EMAIL, "address": ADDRESS, "sameAs": [INSTAGRAM, PINTEREST, YOUTUBE, TIKTOK],
            "geo": {"@type": "GeoCoordinates", "latitude": COORDS["mali"][0], "longitude": COORDS["mali"][1]},
            "image": [SITE_URL + "/img/hero/hero-02.jpg", SITE_URL + "/img/hero/hero-01.jpg"],
            "priceRange": "€€", "areaServed": "Lajares, Fuerteventura"}

def head(lang, page, title, desc, image, ld):
    # Google corta los titulos a ~60 caracteres: si es largo, quitamos la coletilla de marca
    if len(title) > 60 and title.endswith(" · Lajares Houses"):
        title = title[:-len(" · Lajares Houses")]
    alt_de = f'<link rel="alternate" hreflang="de" href="{url("de", page)}">\n' if page in DE_PAGES else ""
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="p:domain_verify" content="f09a33498564dcaab8ea6ee4402384d2">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url(lang, page)}">
<link rel="alternate" hreflang="en" href="{url('en', page)}">
<link rel="alternate" hreflang="es" href="{url('es', page)}">
{alt_de}<link rel="alternate" hreflang="x-default" href="{url('en', page)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lajares Houses">
<meta property="og:locale" content="{'es_ES' if lang == 'es' else 'en_GB'}">
<meta property="og:locale:alternate" content="{'en_GB' if lang == 'es' else 'es_ES'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{SITE_URL}/{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1F1D1B">
{jsonld(ld)}{tracking.head(lang, '/assets/track.js?v=' + TRACK_VER)}'''

def partial(name):
    return (TPL / f"_{name}.html").read_text(encoding="utf-8")

def map_block(key, lang):
    t = (lambda k: ES[k]) if lang == "es" else (lambda k: {"map.load": "Show map", "map.open": "Open in Google Maps",
                                                          "map.note": "The map loads from Google when you click."}[k])
    # the home page map shows the exact pin of each house, switchable with tabs
    if key == "lajares":
        tabs = json.dumps([{"name": "Mali House", "src": MAP_EMBED["mali"]}, {"name": "Dudi House", "src": MAP_EMBED["dudi"]}])
        src, link, attr = MAP_EMBED["mali"], MAPS_LINK["mali"], f" data-tabs='{tabs}'"
        label = "Mali House &amp; Dudi House · C. la Costilla · Lajares"
    else:
        src, link, attr = MAP_EMBED[key], MAPS_LINK[key], ""
        label = (HOUSES[key]["name"] + " · " if COORDS.get(key) else "") + "C. la Costilla · 35650 Lajares"
    return (f'<div class="map map--lazy rv" data-src="{src}"{attr}>'
            f'<div class="map__ph">{icon("map")}<p>{label}</p>'
            f'<button type="button" class="btn btn--dark btn--sm map__btn">{t("map.load")}</button>'
            f'<a class="link" href="{link}" target="_blank" rel="noopener">{t("map.open")}</a>'
            f'<small>{t("map.note")}</small></div></div>')

def num(x, lang):
    return f"{x:.2f}".rstrip("0").rstrip(".") .replace(".", ",") if lang == "es" else f"{x:.2f}".rstrip("0").rstrip(".")

def rating_block(key, lang):
    r = RATINGS.get(key)
    if not r:
        return ""
    fav = ("Guest favourite on Airbnb" if lang == "en" else "Favorito de los viajeros en Airbnb") if r["fav"] else "Airbnb"
    cats = "".join(f'<div class="rating__cat"><span>{en if lang == "en" else es}</span><b>{num(v, lang) if v % 1 else f"{v:.1f}".replace(".", "," if lang == "es" else ".")}</b>'
                   f'<i style="--v:{v / 5:.3f}"></i></div>' for en, es, v in r["cats"])
    return (f'<div class="rating rv"><div class="rating__main"><svg class="rating__laurel" viewBox="0 0 32 64" aria-hidden="true"><path d="M24 60C10 52 6 36 10 18" fill="none" stroke="currentColor" stroke-width="2"/><g fill="currentColor"><ellipse cx="7" cy="20" rx="3" ry="7" transform="rotate(-20 7 20)"/><ellipse cx="5" cy="33" rx="3" ry="7" transform="rotate(-40 5 33)"/><ellipse cx="8" cy="45" rx="3" ry="7" transform="rotate(-60 8 45)"/><ellipse cx="15" cy="54" rx="3" ry="6.5" transform="rotate(-75 15 54)"/><ellipse cx="15" cy="26" rx="2.6" ry="6" transform="rotate(25 15 26)"/><ellipse cx="15" cy="39" rx="2.6" ry="6" transform="rotate(10 15 39)"/></g></svg>'
            f'<b>{num(r["score"], lang)}</b><svg class="rating__laurel rating__laurel--r" viewBox="0 0 32 64" aria-hidden="true"><path d="M24 60C10 52 6 36 10 18" fill="none" stroke="currentColor" stroke-width="2"/><g fill="currentColor"><ellipse cx="7" cy="20" rx="3" ry="7" transform="rotate(-20 7 20)"/><ellipse cx="5" cy="33" rx="3" ry="7" transform="rotate(-40 5 33)"/><ellipse cx="8" cy="45" rx="3" ry="7" transform="rotate(-60 8 45)"/><ellipse cx="15" cy="54" rx="3" ry="6.5" transform="rotate(-75 15 54)"/><ellipse cx="15" cy="26" rx="2.6" ry="6" transform="rotate(25 15 26)"/><ellipse cx="15" cy="39" rx="2.6" ry="6" transform="rotate(10 15 39)"/></g></svg></div>'
            f'<div class="rating__txt"><p class="rating__fav">{fav}</p><p>{r["count"]} {"reviews" if lang == "en" else "evaluaciones"} · {"one of the best-rated homes on Airbnb" if lang == "en" else "una de las casas mejor valoradas de Airbnb"}</p></div>'
            f'<div class="rating__cats">{cats}</div></div>')

def reviews_block(lang, house=None):
    items = [r for r in REVIEWS if (r.get("home") if house is None else r["house"] == house)]
    if not items:
        return ""
    stars = icon("star") * 5
    cards = "".join(
        f'<figure class="rev rv"><div class="rev__stars" aria-hidden="true">{stars}</div>'
        f'<blockquote>“{r[lang]}”</blockquote><figcaption><b>{r["name"]}</b>'
        f'<span>{HOUSES[r["house"]]["name"]} · {("Review on " if lang == "en" else "Opinión en ") + r["src"]}</span></figcaption></figure>' for r in items)
    summary = ""
    if house is None:
        rated = [(HOUSES[k]["name"], r) for k, r in RATINGS.items() if r]
        if rated:
            total = sum(r["count"] for _, r in rated)
            parts = " · ".join(f'{n} <b>{num(r["score"], lang)}</b>' for n, r in rated)
            tail = (f'{total} reviews on Airbnb · Guest favourites' if lang == "en"
                    else f'{total} evaluaciones en Airbnb · Favoritos de los viajeros')
            summary = f'<p class="revs__sum rv">{icon("star")}{parts} · {tail}</p>'
    return f'{summary}<div class="revs">{cards}</div>'

def host_block(lang):
    return (f'<div class="host rv"><span class="host__avatar" aria-hidden="true">{HOST["name"][0]}</span><div>'
            f'<p class="host__name">{"Your host" if lang == "en" else "Tu anfitrión"}: <b>{HOST["name"]}</b> · '
            f'{"Superhost" if lang == "en" else "Superanfitrión"}</p><p>{HOST[lang]}</p></div></div>')

def fill(html, vals, lang="en"):
    for _ in range(3):  # partials contain placeholders too
        for k, v in vals.items():
            html = html.replace("{{" + k + "}}", v)
    html = re.sub(r"\{\{icon:(\w+)\}\}", lambda m: icon(m.group(1)), html)
    html = re.sub(r"\{\{map:(\w+)\}\}", lambda m: map_block(m.group(1), lang), html)
    return html

def common(lang, page, license=""):
    other = f"../{page}" if lang == "es" else f"es/{page}"
    lic = ""
    if license:
        lic = f'<span>{"Registro" if lang == "es" else "Tourist licence"}: {license}</span>'
    return {
        "header": partial("header"), "footer": partial("footer"), "contact": partial("contact"),
        "availability": partial("availability"), "logo": LOGO, "regline": lic,
        "root": "../" if lang == "es" else "", "home": "" if page == "index.html" else "index.html",
        "url_en": other if lang == "es" else "#", "url_es": other if lang == "en" else "#",
        "act_en": "is-active" if lang == "en" else "", "act_es": "is-active" if lang == "es" else "", "act_de": "",
        "url_de": ("../" if lang == "es" else "") + "de/" + (page if page in DE_PAGES else "index.html"),
    }

def asset_ver(name):
    """short content hash so browsers pick up a changed css/js file straight away"""
    import hashlib
    return hashlib.md5((ROOT / "assets" / name).read_bytes()).hexdigest()[:8]

_IMG_SIZE = {}
def img_sizes(html, lang):
    """Pone width/height a cada <img> local para que la pagina no 'salte' al cargar."""
    from PIL import Image
    def fix(m):
        tag = m.group(0)
        if " width=" in tag: return tag
        src = re.search(r'src="([^"]+)"', tag)
        if not src or src.group(1).startswith(("http", "data:")): return tag
        rel = src.group(1).split("?")[0]
        if lang == "es" and rel.startswith("../"): rel = rel[3:]
        f = ROOT / rel
        if f not in _IMG_SIZE:
            try: _IMG_SIZE[f] = Image.open(f).size
            except Exception: _IMG_SIZE[f] = None
        if not _IMG_SIZE[f]: return tag
        w, h = _IMG_SIZE[f]
        return tag[:4] + f' width="{w}" height="{h}"' + tag[4:]
    return re.sub(r'<img\b[^>]*>', fix, html)

def write(lang, page, html):
    if lang == "es":
        html = apply_es(html)
    for a in ("style.css", "app.js"):
        html = html.replace(f'assets/{a}"', f'assets/{a}?v={asset_ver(a)}"')
    html = html.replace('data/offers.js"', f'data/offers.js?v={asset_ver("../data/offers.js")}"')
    html = img_sizes(html, lang)
    out = ROOT / ("es" if lang == "es" else "") / page
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("  ", out.relative_to(ROOT))

def house_card(o, lang, extra_cls=""):
    return (f'        <a class="other rv{extra_cls}" href="{o["page"]}"><span class="other__img"><img src="{{{{root}}}}{o["card"]}" alt="{o["name"]}, Lajares" loading="lazy"></span>'
            f'<span class="other__name">{o["name"]}</span><span class="other__meta">{o[lang]["kicker"]}</span></a>')

# ---------------------------------------------------------------- pages
def build_index(lang):
    faq = [("faq.q1", "faq.a1"), ("faq.q2", "faq.a2"), ("faq.q3", "faq.a3"), ("faq.q4", "faq.a4")]
    tpl = (TPL / "index.html").read_text(encoding="utf-8")
    texts = {}
    for q, a in faq:
        texts[q] = re.search(rf'data-i18n="{q}">(.*?)<', tpl).group(1)
        texts[a] = re.search(rf'data-i18n="{a}">(.*?)<', tpl).group(1)
    tr = (lambda k: ES[k]) if lang == "es" else (lambda k: texts[k])
    ld = {"@context": "https://schema.org", "@graph": [
        business(),
        {"@type": "WebSite", "@id": SITE_URL + "/#site", "name": "Lajares Houses", "url": SITE_URL + "/", "inLanguage": lang},
        {"@type": "ItemList", "name": "Lajares Houses", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": h["name"], "url": url(lang, h["page"])} for i, h in enumerate(HOUSES.values())]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": tr(q), "acceptedAnswer": {"@type": "Answer", "text": tr(a)}} for q, a in faq]},
    ]}
    vals = common(lang, "index.html")
    vals.update(head=head(lang, "index.html", INDEX[lang]["title"], INDEX[lang]["desc"], "img/hero/hero-02.jpg", ld),
                avail_attr="", reviews=reviews_block(lang))
    write(lang, "index.html", fill(tpl, vals, lang))

def build_house(key, lang):
    h = HOUSES[key]; t = h[lang]; s = SPEC[lang]
    specs = [(h["guests"], s[0]), (h["bedrooms"], s[1] if h["bedrooms"] > 1 else s[2]),
             (h["bathrooms"], s[3] if h["bathrooms"] > 1 else s[4]), ("☀" if h["pool"] else "✦", s[5] if h["pool"] else s[6])]
    alts = ALT_ES[key] if lang == "es" else [p["alt"] for p in PHOTOS[key]]
    photos = PHOTOS[key]
    # photo tour: one wide photo, then two side by side, repeating (Airbnb style)
    gallery = "\n".join(
        f'    <figure class="{"is-wide" if i % 3 == 0 else "is-half"}" data-full="{{{{root}}}}{p["src"]}">'
        f'<img src="{{{{root}}}}{p["src"] if i % 3 == 0 else p["sm"]}" alt="{alts[i]} · {h["name"]}, Lajares" loading="lazy" '
        f'width="{1800 if i % 3 == 0 else 720}" height="{(950 if p["o"] == "p" else 480) * (2.5 if i % 3 == 0 else 1):.0f}">'
        f'<figcaption>{alts[i]}</figcaption></figure>'
        for i, p in enumerate(photos))
    # collage: the first photo big, then the next four landscape ones
    pick = COLLAGE.get(key) or [0] + [i for i, p in enumerate(photos) if i and p["o"] == "l"][:4]
    collage = "\n".join(
        f'        <button type="button" class="collage__item{" collage__item--big" if n == 0 else ""}" data-tour="{i}">'
        f'<img src="{{{{root}}}}{photos[i]["src"] if n == 0 else photos[i]["sm"]}" alt="{alts[i]} · {h["name"]}" '
        f'{"fetchpriority=\"high\"" if n == 0 else "loading=\"lazy\""}></button>'
        for n, i in enumerate(pick))
    count = f'{len(photos)} {"photos" if lang == "en" else "fotos"}'
    allphotos = f'{"Show all" if lang == "en" else "Ver las"} {len(photos)} {"photos" if lang == "en" else "fotos"}'
    others = "\n".join(house_card(o, lang) for k, o in HOUSES.items() if k != key)
    amen = "".join(f'<li class="rv">{icon(ic)}<span>{en if lang == "en" else es}</span></li>' for ic, en, es in AMENITIES[key])
    info = list(INFO[lang])
    if LICENSES[key]:
        info.append(("doc", "Tourist licence" if lang == "en" else "Registro turístico", LICENSES[key]))
    info_html = "".join(f'<div class="info__row">{icon(ic)}<dt>{a}</dt><dd>{b}</dd></div>' for ic, a, b in info)
    price = ""
    if PRICES[key]:
        price = (f'<p class="bookcard__name">{h["name"]}</p><p class="bookcard__price"><span>{"from" if lang == "en" else "desde"}</span> '
                 f'<b>€{PRICES[key]}</b> <span>{"/ night" if lang == "en" else "/ noche"}</span></p>')
    else:
        price = f'<p class="bookcard__name">{h["name"]}</p>'
    if RATINGS.get(key):
        rt = RATINGS[key]
        price += (f'<p class="bookcard__rating">{icon("star")}<b>{num(rt["score"], lang)}</b> · '
                  f'<a href="#reviews">{rt["count"]} {"reviews" if lang == "en" else "evaluaciones"}</a></p>')
    price += (f'<p class="bookcard__times">{"Check-in" if lang == "en" else "Entrada"} {CHECKIN} · '
              f'{"check-out" if lang == "en" else "salida"} {CHECKOUT} · {"flexible" if lang == "en" else "flexibles"}</p>')
    revs = reviews_block(lang, key)
    rev_section = ""
    if revs:
        rev_section = (f'<section class="reviews reviews--house" id="reviews"><div class="wrap">'
                       f'<header class="sec-head"><p class="kicker rv" data-i18n="rev.kicker">Guest stories</p>'
                       f'<h2 class="h2 rv" data-i18n="rev.title">What our guests <em>say</em></h2></header>{rating_block(key, lang)}{revs}</div></section>')
    first_rev = next((r for r in REVIEWS if r["house"] == key), None)
    quote = f'<blockquote class="pull rv">“{first_rev[lang]}”<cite>— {first_rev["name"]}</cite></blockquote>' if first_rev else ""
    page_url = url(lang, h["page"])
    rental = {"@type": "VacationRental", "additionalType": "Villa", "@id": page_url + "#rental", "name": h["name"], "description": t["desc"], "url": page_url,
              "identifier": key, "brand": {"@id": SITE_URL + "/#business"}, "telephone": PHONE, "address": ADDRESS,
              "image": [f"{SITE_URL}/{p['src']}" for p in PHOTOS[key][:8]],
              "containsPlace": {"@type": "Accommodation", "additionalType": "EntirePlace",
                                "occupancy": {"@type": "QuantitativeValue", "value": h["guests"], "maxValue": h["guests"]},
                                **({"bed": BEDS[key]} if BEDS.get(key) else {}),
                                "numberOfBedrooms": h["bedrooms"], "numberOfBathroomsTotal": h["bathrooms"],
                                "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": en, "value": True} for _, en, _ in AMENITIES[key]]}}
    rental["checkinTime"], rental["checkoutTime"] = CHECKIN, CHECKOUT
    if COORDS[key]:
        rental["geo"] = {"@type": "GeoCoordinates", "latitude": COORDS[key][0], "longitude": COORDS[key][1]}
    if PRICES[key]:
        rental["priceRange"] = f"from €{PRICES[key]} per night"
    ld = {"@context": "https://schema.org", "@graph": [
        business(), rental,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Lajares Houses", "item": url(lang, "index.html")},
            {"@type": "ListItem", "position": 2, "name": h["name"], "item": page_url}]},
    ]}
    vals = common(lang, h["page"], LICENSES[key])
    vals.update(
        head=head(lang, h["page"], t["title"], t["desc"], h["hero"], ld),
        avail_attr=f' data-house="{key}"', h_key=key,
        h_hero=h["hero"], h_name=h["name"], h_h1=t["h1"], h_kicker=t["kicker"], h_title=t["htitle"],
        h_paras="\n        ".join(f'<p class="rv">{p}</p>' for p in t["paras"]),
        h_specs="".join(f"<li><b>{n}</b><span>{l}</span></li>" for n, l in specs),
        h_amen=amen, h_info=info_html, h_price=price, h_quote=quote + host_block(lang),
        h_subrev='<a href="#reviews" data-i18n="sub.reviews">Reviews</a>' if revs else "",
        h_reviews=rev_section, h_loc=LOC[key][lang], h_map=map_block(key, lang),
        h_gtitle=t["gtitle"], h_gallery=gallery, h_others=others,
        h_collage=collage, h_count=count, h_allphotos=allphotos,
    )
    write(lang, h["page"], fill((TPL / "house.html").read_text(encoding="utf-8"), vals, lang))

def build_guide(lang):
    g = GUIDE[lang]
    items = "\n".join(
        f'        <article class="gitem rv"><span class="gitem__n">{i + 1:02d}</span>{icon(ic)}<h2>{title}</h2><p>{text}</p>'
        f'<p class="gitem__tip"><b>{"Tip" if lang == "en" else "Consejo"}:</b> {tip}</p></article>'
        for i, (ic, title, text, tip) in enumerate(g["items"]))
    get = "".join(f'<div class="info__row">{icon(ic)}<dt>{a}</dt><dd>{b}</dd></div>' for ic, a, b in g["get"])
    houses = "\n".join(house_card(o, lang) for o in HOUSES.values())
    page = "lajares-guide.html"
    ld = {"@context": "https://schema.org", "@graph": [
        business(),
        {"@type": "Article", "headline": g["h1"], "description": g["desc"], "inLanguage": lang, "url": url(lang, page),
         "image": SITE_URL + "/img/island/island-01.jpg", "author": {"@id": SITE_URL + "/#business"},
         "about": {"@type": "Place", "name": "Lajares, Fuerteventura"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Lajares Houses", "item": url(lang, "index.html")},
            {"@type": "ListItem", "position": 2, "name": g["crumb"], "item": url(lang, page)}]},
    ]}
    vals = common(lang, page)
    vals.update(head=head(lang, page, g["title"], g["desc"], "img/island/island-01.jpg", ld), avail_attr="",
                g_crumb=g["crumb"], g_big=g["big"], g_h1=g["h1"], g_intro=g["intro"], g_items=items,
                g_get_k=g["get_k"], g_get_t=g["get_t"], g_get=get, g_stay_k=g["stay_k"], g_stay_t=g["stay_t"], g_houses=houses)
    html = fill((TPL / "guide.html").read_text(encoding="utf-8"), vals, lang)
    more = (f'<section class="art-more art-more--guide"><div class="wrap"><p class="kicker rv">{"Más del norte" if lang == "es" else "More from the north"}</p>'
            f'<div class="art-more__grid">{fill(article_cards(lang), vals, lang)}</div></div></section>\n  ')
    html = html.replace('<section class="getting">', more + '<section class="getting">', 1)
    write(lang, page, html)

FULL = {
 "en": {"title": "No villa free on those dates · Lajares Houses", "desc": "Both villas are booked on the dates you chose. See when Mali House and Dudi House are free.",
        "kicker": "Full house", "title_h": "Even the goats <em>booked before you.</em>",
        "lead": "Mali House and Dudi House are both taken on those dates. The good news: the pool stays heated all year, so another week works just as well. Pick new dates below.",
        "want_k": "You asked for", "art": "Two villas with FULL signs and a goat in sunglasses on a sunbed", "sign": "FULL",
        "cals_k": "Live availability", "cals_t": "When each house <em>is free</em>",
        "mali": "Up to 4 guests · heated saltwater pool", "dudi": "Up to 6 guests · heated pool",
        "booked": "Booked", "free": "Free", "prev": "Previous month", "next": "Next month",
        "jan_k": "Book direct · January 2027", "jan_h": "Mali House has free nights in January.", "jan_p": "Every January night is 15% off when you book on this website.", "jan_btn": "See January dates →",
        "n_k": "Or wait for these dates", "n_h": "Leave your email and we'll write to you if a villa frees up on the dates you wanted.", "n_ph": "Your email", "n_btn": "Notify me", "n_note": "One email about these dates, nothing else.", "n_ok": "Done. We'll let you know if they free up.", "n_err": "That didn't go through. Try again, or write to lajaresvillarental@gmail.com."},
 "es": {"title": "No hay villas libres en esas fechas · Lajares Houses", "desc": "Las dos villas están ocupadas en las fechas que elegiste. Mira cuándo están libres Mali House y Dudi House.",
        "kicker": "Completo", "title_h": "Hasta las cabras <em>reservaron antes que tú.</em>",
        "lead": "Mali House y Dudi House están ocupadas esas fechas. Lo bueno: la piscina está climatizada todo el año, así que otra semana vale igual. Elige nuevas fechas aquí abajo.",
        "want_k": "Pediste", "art": "Dos villas con carteles de COMPLETO y una cabra con gafas de sol en una tumbona", "sign": "COMPLETO",
        "cals_k": "Disponibilidad real", "cals_t": "Cuándo está libre <em>cada casa</em>",
        "mali": "Hasta 4 personas · piscina climatizada de agua salada", "dudi": "Hasta 6 personas · piscina climatizada",
        "booked": "Ocupada", "free": "Libre", "prev": "Mes anterior", "next": "Mes siguiente",
        "jan_k": "Reserva directa · enero 2027", "jan_h": "Mali House tiene noches libres en enero.", "jan_p": "Todas las noches de enero con un 15% de descuento reservando en esta web.", "jan_btn": "Ver fechas de enero →",
        "n_k": "O espera a esas fechas", "n_h": "Déjanos tu email y te escribimos si se libera una villa en las fechas que buscabas.", "n_ph": "Tu email", "n_btn": "Avísame", "n_note": "Un solo email sobre esas fechas, nada más.", "n_ok": "Hecho. Te avisamos si se liberan.", "n_err": "No se ha podido enviar. Prueba otra vez o escribe a lajaresvillarental@gmail.com."},
}

def build_full(lang):
    """page shown when someone searches dates on which no villa is free (not indexed)"""
    page = "fully-booked.html"; t = FULL[lang]
    vals = common(lang, page)
    h = head(lang, page, t["title"], t["desc"], "img/hero/hero-02.jpg", {"@context": "https://schema.org", "@graph": [business()]})
    h = h.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"')
    vals.update(head=h, avail_attr="", f_kicker=t["kicker"], f_title=t["title_h"], f_lead=t["lead"], f_want_k=t["want_k"],
                f_art=t["art"], f_sign=t["sign"], f_cals_k=t["cals_k"], f_cals_t=t["cals_t"], f_mali=t["mali"], f_dudi=t["dudi"],
                f_booked=t["booked"], f_free=t["free"], f_prev=t["prev"], f_next=t["next"],
                f_jan_k=t["jan_k"], f_jan_h=t["jan_h"], f_jan_p=t["jan_p"], f_jan_btn=t["jan_btn"], **{f"f_n_{k}": t[f"n_{k}"] for k in ("k", "h", "ph", "btn", "note", "ok", "err")})
    write(lang, page, fill((TPL / "full.html").read_text(encoding="utf-8"), vals, lang))

from articles import ARTICLES

def article_cards(lang, current=None):
    """small cards linking to the other content pages (and the guide)"""
    out = []
    for a in ARTICLES:
        if a["slug"] == current: continue
        t = a[lang]; img = a["hero"].replace(".jpg", "-sm.jpg")
        out.append(f'        <a class="art-card rv" href="{a["slug"]}"><span class="art-card__img"><img src="{{{{root}}}}{img}" alt="{t["crumb"]}" loading="lazy"></span>'
                   f'<span class="art-card__t">{t["title"].split(":")[0]}</span><span class="art-card__s">{t["desc"][:96].rsplit(" ", 1)[0]}…</span></a>')
    return "\n".join(out)

# ---- honest "last updated" dates: a page's date only moves when its content really changes ----
import hashlib as _hl, json as _js
_CD_FILE = ROOT / "data" / "content_dates.json"
try: _CD = _js.loads(_CD_FILE.read_text(encoding="utf-8"))
except Exception: _CD = {}
def content_date(key, payload, first="2026-12-03"):
    h = _hl.sha1(_js.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]
    e = _CD.get(key)
    if not e: _CD[key] = e = {"hash": h, "date": first}
    elif e["hash"] != h: e.update(hash=h, date=date.today().isoformat())
    _CD_FILE.write_text(_js.dumps(_CD, indent=1, sort_keys=True), encoding="utf-8")
    return e["date"]

def build_article(a, lang):
    page = a["slug"]; t = a[lang]; es = lang == "es"
    secs = []
    for i, sec in enumerate(t["sections"]):
        h2, paras, img, tip = sec[:4]; alt = sec[4] if len(sec) > 4 else h2
        body = "".join(f"<p>{p}</p>" for p in paras) + (f'<p class="art__tip"><b>{"Consejo" if es else "Tip"}:</b> {tip}</p>' if tip else "")
        fig = (f'<figure class="art__fig rv"><img src="{{{{root}}}}{img}" srcset="{{{{root}}}}{img.replace(".jpg", "-sm.jpg")} 900w, {{{{root}}}}{img} 1800w" '
               f'sizes="(max-width: 900px) 100vw, 50vw" alt="{alt}" loading="lazy"></figure>') if img else ""
        secs.append(f'    <section class="art__sec{" art__sec--rev" if i % 2 else ""}{"" if img else " art__sec--text"}"><div class="wrap">'
                    f'<div class="art__txt rv"><span class="art__n">{i + 1:02d}</span><h2 class="art__h">{h2}</h2>{body}</div>{fig}</div></section>')
    faq = "\n".join(f'        <details class="art-faq__q rv"><summary>{q}</summary><p>{ans}</p></details>' for q, ans in t["faq"])
    houses = "\n".join(house_card(o, lang) for o in HOUSES.values())
    url_ = url(lang, page)
    ld = {"@context": "https://schema.org", "@graph": [
        business(),
        {"@type": "Article", "headline": t["title"], "description": t["desc"], "inLanguage": lang, "url": url_,
         "image": SITE_URL + "/" + a["hero"], "author": {"@id": SITE_URL + "/#business"}, "publisher": {"@id": SITE_URL + "/#business"},
         "datePublished": "2026-12-03", "dateModified": content_date(f"{lang}:{page}", t), "about": {"@type": "Place", "name": "Lajares, Fuerteventura"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in t["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Lajares Houses", "item": url(lang, "index.html")},
            {"@type": "ListItem", "position": 2, "name": GUIDE[lang]["crumb"], "item": url(lang, "lajares-guide.html")},
            {"@type": "ListItem", "position": 3, "name": t["crumb"], "item": url_}]},
    ]}
    vals = common(lang, page)
    vals.update(head=head(lang, page, t["title"] + " · Lajares Houses", t["desc"], a["hero"], ld), avail_attr="",
                a_hero=a["hero"], a_guide=GUIDE[lang]["crumb"], a_crumb=t["crumb"], a_big=t["big"], a_h1=t["h1"], a_intro=t["intro"],
                a_sections="\n".join(secs), a_faq=faq, a_faq_k="Preguntas" if es else "Questions", a_faq_t="Lo que más nos preguntan" if es else "What guests ask us",
                a_cta_k="Dónde alojarte" if es else "Where to stay", a_cta_t=t["cta"][0], a_cta_s=t["cta"][1], a_houses=houses,
                a_more_k="Sigue leyendo" if es else "Keep reading", a_more=article_cards(lang, page))
    write(lang, page, fill((TPL / "article.html").read_text(encoding="utf-8"), vals, lang))

def build_seo_files():
    today = date.today().isoformat()
    pages = ["index.html"] + [h["page"] for h in HOUSES.values()] + ["lajares-guide.html", "the-edition.html"] + [a["slug"] for a in ARTICLES]
    rows = []
    for p in pages:
        for lang in ("en", "es"):
            langs = ("en", "es", "de") if p in DE_PAGES else ("en", "es")
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l, p)}"/>' for l in langs)
            lm = _CD.get(f"{lang}:{p}"); lm = f"<lastmod>{lm['date']}</lastmod>" if lm else ""
            rows.append(f"  <url><loc>{url(lang, p)}</loc>{lm}{alts}</url>")
        if p in DE_PAGES:
            lm = _CD.get(f"de:{p}"); lm = f"<lastmod>{lm['date']}</lastmod>" if lm else ""
            rows.append(f"  <url><loc>{url('de', p)}</loc>{lm}{alts}</url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /templates/\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print("   sitemap.xml, robots.txt")

def write_photos_js():
    data = {k: [dict(p, alt_es=ALT_ES[k][i]) if k in ALT_ES else p for i, p in enumerate(v)] for k, v in PHOTOS.items()}
    (ROOT / "assets" / "photos.js").write_text("window.PHOTOS = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

import tracking  # estadísticas: Cloudflare + Google Analytics con aviso de cookies
TRACK_VER = "4"

if __name__ == "__main__":
    (ROOT / "assets" / "track.js").write_text(tracking.js_file(), encoding="utf-8")
    print("Generando web...")
    write_photos_js()
    for lang in ("en", "es"):
        build_index(lang)
        for key in HOUSES:
            build_house(key, lang)
        build_guide(lang)
        build_full(lang)
        for a in ARTICLES: build_article(a, lang)
        import edition_web; edition_web.build_edition(lang)   # The Edition (lookbook page)
    base = "/" + SITE_URL.split("://", 1)[1].partition("/")[2].strip("/")
    base = base.rstrip("/") + "/"
    (ROOT / "404.html").write_text((TPL / "404.html").read_text(encoding="utf-8").replace("{{logo}}", LOGO).replace("{{base}}", base), encoding="utf-8")
    print("   404.html")
    build_seo_files()
    import enhance; enhance.run()          # mejoras publicadas (antes prueba 3): textos, mapa, reservas, accesibilidad, SEO
    import build_de; build_de.run()        # version en aleman (de/) a partir de las paginas inglesas ya terminadas
    import webp; webp.run()                # fotos en WebP (los JPG se quedan para redes y Google)
    import theme; theme.run()              # capa de diseño (assets/theme): solo fuentes y CSS, mismo HTML
    print("Listo.")
