"""Páginas de contenido para Google (EN + ES). Las genera build.py con templates/article.html.
Cada sección: (título, [párrafos], foto o None, consejo o "").  Datos prudentes: nada de cifras que no se puedan defender.
"""
ARTICLES = [
 {
  "slug": "surf-lajares-winter.html", "hero": "img/articles/surf-hero.jpg",
  "en": {
   "title": "Surfing in Lajares in winter: spots, water and tips",
   "desc": "When and where to surf around Lajares and El Cotillo in winter: the north shore swell season, water temperature, wetsuits and spots for beginners and experienced surfers.",
   "crumb": "Surf in winter", "big": "Surf in winter", "h1": "Surfing in Lajares and the north of Fuerteventura in winter",
   "intro": "Lajares is a surf village. Most of the year the waves come to the north shore, and in winter they are at their best. This is what we tell our guests before they pack the board.",
   "sections": [
    ("Why winter is surf season", [
      "From roughly October to March, Atlantic storms send long-period swell from the north and north-west. The north coast of Fuerteventura faces straight into it, so this is when the reefs and beaches around Lajares work most often.",
      "The trade winds that blow hard in summer are usually lighter in winter, which helps too. Some days are flat and some are too big: check a forecast every evening and plan around it."], "img/articles/surf-barrel.jpg", ""),
    ("Water temperature and wetsuit", [
      "In winter the sea around the island is cool rather than cold, usually around 18 to 19 °C. A 3/2 wetsuit works for most winter days; on cooler, windy days or for long sessions, a 4/3 can come in handy.",
      "On the reefs, booties are worth it: the volcanic rock is sharp."], None, "Rinse the salt off in the outdoor shower and leave the wetsuit to dry in the sun: by the next morning it is ready."),
    ("Where to surf: El Cotillo's beaches", [
      "The long beaches south of El Cotillo, under the cliffs, are the friendliest option when the swell is small or medium. Surf schools from Lajares and El Cotillo take their students there.",
      "With big swell these beaches get powerful, with strong currents. If you are learning, go with a school or stay in the white water."], "img/articles/surf-beach.jpg", ""),
    ("Where to surf: the north shore reefs", [
      "Between Majanicho and Corralejo there is a string of reef breaks reached by a dirt track. They are fast, shallow at low tide and for experienced surfers only.",
      "Watch from the rocks first, paddle out where the locals do and respect the line-up. If in doubt, don't go out."], "img/articles/surf-reef.jpg", "The track to Majanicho is bumpy: go slowly and leave nothing in the car."),
    ("Learning, renting and shops", [
      "Lajares has surf shops and schools in the village, so you can rent a board or book lessons a few minutes from the house. In winter, a lesson in the morning and a swim in the heated pool in the afternoon is a very good day."], "img/articles/surf-room.jpg", ""),
   ],
   "faq": [
    ("Is winter good for beginners?", "Yes, on the right days. The beaches south of El Cotillo are the usual place to learn when the swell is small. On big days, book a lesson with a school: they know where it is safe."),
    ("What is the water temperature in winter?", "Usually around 18 to 19 °C. A 3/2 wetsuit works; a 4/3 can come in handy on cooler days."),
    ("Do I need a car?", "Yes, we recommend it. The beaches and reefs are spread along the coast, and the track to the north shore is easier by car."),
    ("How far are the waves from the villas?", "El Cotillo's beaches are about 10 minutes by car from Lajares. The north shore track starts just outside the village."),
   ],
   "cta": ("A base for the surf season", "Mali House and Dudi House: two villas with a heated pool and outdoor shower in Lajares, from €250 a night."),
  },
  "es": {
   "title": "Surf en Lajares en invierno: spots, agua y consejos",
   "desc": "Cuándo y dónde hacer surf en Lajares y El Cotillo en invierno: la temporada de olas del norte, temperatura del agua, neopreno y spots para principiantes y expertos.",
   "crumb": "Surf en invierno", "big": "Surf en invierno", "h1": "Surf en Lajares y el norte de Fuerteventura en invierno",
   "intro": "Lajares es un pueblo surfero. Las olas llegan a la costa norte buena parte del año, y en invierno están en su mejor momento. Esto es lo que contamos a nuestros huéspedes antes de que preparen la tabla.",
   "sections": [
    ("Por qué el invierno es temporada de surf", [
      "Más o menos de octubre a marzo, las borrascas del Atlántico mandan mar de fondo del norte y del noroeste. La costa norte de Fuerteventura lo recibe de frente, así que es cuando los arrecifes y las playas de alrededor de Lajares funcionan más días.",
      "Los alisios, que en verano soplan fuerte, suelen ser más suaves en invierno, y eso también ayuda. Hay días sin olas y días demasiado grandes: mira la previsión cada tarde y organízate según ella."], "img/articles/surf-barrel.jpg", ""),
    ("Temperatura del agua y neopreno", [
      "En invierno el mar en la isla está fresco, no frío: suele rondar los 18-19 °C. Un neopreno 3/2 sirve para la mayoría de los días de invierno; en días más frescos o de viento, o para sesiones largas, un 4/3 puede venir bien.",
      "En los arrecifes merece la pena llevar escarpines: la roca volcánica corta."], None, "Quítate la sal en la ducha exterior y deja el neopreno al sol: a la mañana siguiente está seco."),
    ("Dónde surfear: las playas de El Cotillo", [
      "Las playas largas al sur de El Cotillo, bajo los acantilados, son la opción más amable cuando el mar está pequeño o mediano. Las escuelas de Lajares y El Cotillo llevan allí a sus alumnos.",
      "Con mar grande estas playas se ponen fuertes y hay corrientes. Si estás aprendiendo, ve con escuela o quédate en la espuma."], "img/articles/surf-beach.jpg", ""),
    ("Dónde surfear: los arrecifes del norte", [
      "Entre Majanicho y Corralejo hay una serie de olas de arrecife a las que se llega por una pista de tierra. Son rápidas, con poca agua en marea baja y solo para surfistas con experiencia.",
      "Míralas primero desde las rocas, entra por donde entran los locales y respeta el pico. Si dudas, no entres."], "img/articles/surf-reef.jpg", "La pista a Majanicho tiene baches: ve despacio y no dejes nada en el coche."),
    ("Aprender, alquilar y tiendas", [
      "En Lajares hay tiendas y escuelas de surf en el pueblo, así que puedes alquilar tabla o reservar clases a pocos minutos de casa. En invierno, clase por la mañana y baño en la piscina climatizada por la tarde es un día redondo."], "img/articles/surf-room.jpg", ""),
   ],
   "faq": [
    ("¿El invierno es bueno para principiantes?", "Sí, los días adecuados. Las playas al sur de El Cotillo son el sitio habitual para aprender cuando el mar está pequeño. Los días grandes, reserva una clase: las escuelas saben dónde es seguro."),
    ("¿Qué temperatura tiene el agua en invierno?", "Suele rondar los 18-19 °C. Sirve un neopreno 3/2; un 4/3 puede venir bien los días más frescos."),
    ("¿Necesito coche?", "Sí, lo recomendamos. Las playas y los arrecifes están repartidos por la costa, y la pista del norte es más cómoda en coche."),
    ("¿A qué distancia están las olas de las villas?", "Las playas de El Cotillo están a unos 10 minutos en coche de Lajares. La pista de la costa norte sale justo a las afueras del pueblo."),
   ],
   "cta": ("Tu base para la temporada de surf", "Mali House y Dudi House: dos villas con piscina climatizada y ducha exterior en Lajares, desde 250 € la noche."),
  },
 },
 {
  "slug": "things-to-do-el-cotillo.html", "hero": "img/articles/cotillo-beach.jpg",
  "en": {
   "title": "Things to do in El Cotillo: lagoons, beaches and sunsets",
   "desc": "A local guide to El Cotillo, 10 minutes from Lajares: the calm lagoons for swimming and snorkelling, the long beaches under the cliffs, the old tower, the lighthouse and fish by the harbour.",
   "crumb": "El Cotillo", "big": "El Cotillo", "h1": "Things to do in El Cotillo, Fuerteventura",
   "intro": "El Cotillo is the old fishing village on the north-west coast, ten minutes from Lajares. It has two very different faces, and most of our guests end up going back every day.",
   "sections": [
    ("The lagoons, to the north", [
      "North of the village, a reef shelters a row of shallow, turquoise lagoons with white sand. On a calm day the water is still and clear, perfect for children, a long swim or a look underwater with a mask.",
      "The lagoons change a lot with the tide: when the tide is low they are calmer and more protected."], "img/articles/cotillo-lagoon.jpg", "The lagoons are best at low tide: check the tide table before you go."),
    ("The long beaches, to the south", [
      "South of the village the coast turns wild: long beaches of golden sand under tall cliffs, with the Atlantic arriving in full force. It is the place for long walks, surfing on the right days and the best sunsets of the north.",
      "The sea here can be strong: swim only on calm days and stay where you can stand."], "img/articles/cotillo-southbeach.jpg", ""),
    ("The old tower and the harbour", [
      "Above the small harbour stands an 18th-century stone defence tower. It looks straight at the sunset: get there a little early, sit on the wall and watch the surfers on the beach below.",
      "Down by the harbour, the restaurants serve fish from the local boats. Ask for the fish of the day."], "img/articles/january-sunset.jpg", ""),
    ("The lighthouse at the end of the road", [
      "Follow the road north past the lagoons and you reach the Tostón lighthouse. The coast there is rocky, with small coves of white sand on the way and Lanzarote on the horizon on clear days.",
      "It gets windy: bring a jumper if you go at sunset."], "img/articles/cotillo-coves.jpg", ""),
   ],
   "faq": [
    ("How far is El Cotillo from Lajares?", "About 10 minutes by car."),
    ("Is El Cotillo good for children?", "Yes: the lagoons north of the village are calm and shallow, especially at low tide."),
    ("Where is the best sunset?", "From the old tower above the harbour, or from the long beaches south of the village."),
   ],
   "cta": ("Stay ten minutes away", "Mali House and Dudi House: two villas with a heated pool in Lajares, from €250 a night."),
  },
  "es": {
   "title": "Qué hacer en El Cotillo: lagos, playas y atardeceres",
   "desc": "Guía local de El Cotillo, a 10 minutos de Lajares: los lagos tranquilos para bañarse y hacer snorkel, las playas largas bajo los acantilados, la torre, el faro y el pescado del puerto.",
   "crumb": "El Cotillo", "big": "El Cotillo", "h1": "Qué hacer en El Cotillo, Fuerteventura",
   "intro": "El Cotillo es el viejo pueblo de pescadores de la costa noroeste, a diez minutos de Lajares. Tiene dos caras muy distintas, y casi todos nuestros huéspedes acaban volviendo cada día.",
   "sections": [
    ("Los lagos, al norte", [
      "Al norte del pueblo, un arrecife protege una fila de lagunas poco profundas, de agua turquesa y arena blanca. Los días de calma el agua está quieta y transparente: perfecta para niños, para nadar un buen rato o para mirar el fondo con gafas.",
      "Los lagos cambian mucho con la marea: con la marea baja están más tranquilos y protegidos."], "img/articles/cotillo-lagoon.jpg", "Los lagos están mejor con marea baja: mira la tabla de mareas antes de ir."),
    ("Las playas largas, al sur", [
      "Al sur del pueblo la costa se vuelve salvaje: playas largas de arena dorada bajo acantilados altos, con el Atlántico llegando con toda su fuerza. Es el sitio para pasear, surfear los días buenos y ver los mejores atardeceres del norte.",
      "Aquí el mar puede ser fuerte: báñate solo los días de calma y quédate donde hagas pie."], "img/articles/cotillo-southbeach.jpg", ""),
    ("La torre y el puerto", [
      "Sobre el pequeño puerto se levanta una torre de defensa de piedra del siglo XVIII. Mira de frente al atardecer: llega un poco antes, siéntate en el muro y mira a los surfistas en la playa de abajo.",
      "Junto al puerto, los restaurantes sirven pescado de las barcas del pueblo. Pregunta por el pescado del día."], "img/articles/january-sunset.jpg", ""),
    ("El faro al final de la carretera", [
      "Sigue la carretera hacia el norte, más allá de los lagos, y llegas al faro del Tostón. La costa allí es de roca, con calitas de arena blanca por el camino y Lanzarote al fondo en los días claros.",
      "Sopla: lleva algo de abrigo si vas al atardecer."], "img/articles/cotillo-coves.jpg", ""),
   ],
   "faq": [
    ("¿A qué distancia está El Cotillo de Lajares?", "A unos 10 minutos en coche."),
    ("¿El Cotillo es bueno para ir con niños?", "Sí: los lagos al norte del pueblo son tranquilos y poco profundos, sobre todo con marea baja."),
    ("¿Dónde se ve el mejor atardecer?", "Desde la torre sobre el puerto, o desde las playas largas al sur del pueblo."),
   ],
   "cta": ("Quédate a diez minutos", "Mali House y Dudi House: dos villas con piscina climatizada en Lajares, desde 250 € la noche."),
  },
 },
 {
  "slug": "fuerteventura-in-january.html", "hero": "img/articles/january-hero.jpg",
  "en": {
   "title": "Fuerteventura in January: weather, what to pack, what to do",
   "desc": "What January is really like in the north of Fuerteventura: mild days around 20 °C, cool evenings, an 18 °C sea, what to pack and how to spend a week around Lajares.",
   "crumb": "Fuerteventura in January", "big": "January", "h1": "Fuerteventura in January: weather, packing and plans",
   "intro": "January is when most of Europe is grey and cold, and when Fuerteventura is at its calmest. Here is what to expect in the north of the island, and how we would spend a week.",
   "sections": [
    ("The weather in January", [
      "Days are mild: usually around 20 to 22 °C in the afternoon, with plenty of sun and little rain. Evenings are cooler, around 14 to 16 °C, and the wind can make it feel fresher by the sea.",
      "Days are short compared with summer but still long enough for a full day out, with the sun setting over the Atlantic in the early evening."], "img/articles/january-sunset2.jpg", ""),
    ("The sea, and why a heated pool matters", [
      "The Atlantic is around 18 to 19 °C in January: fine for a quick swim or a surf in a wetsuit, a bit cool for long, lazy swims.",
      "That is why both our villas have a heated pool. Morning laps and a last swim under the stars work the same in January as in August."], "img/articles/january-pool.jpg", ""),
    ("What to pack", [
      "Summer clothes for the day, a jumper or light jacket for the evenings, a windbreaker for the beach and the lighthouse, good walking shoes for the volcano, sun cream (the winter sun is strong) and a wetsuit if you surf (a 3/2 works; a 4/3 can come in handy)."], None, "If you only pack one warm thing, make it a windproof jacket."),
    ("How to spend a week", [
      "Walk up Calderón Hondo, the volcano right next to Lajares, in the morning. Swim in El Cotillo's lagoons at low tide. Surf the north shore if there is swell, or take a lesson. Take the ferry from Corralejo to Lobos island for a day, and walk the Corralejo dunes.",
      "And keep at least one evening for nothing: dinner outside, the pool lights on and the stars. Lajares has hardly any street lights."], "img/articles/january-green.jpg", "Lobos island needs a free permit booked online in advance."),
   ],
   "faq": [
    ("Is it warm enough to swim in January?", "In the sea, for a short swim or in a wetsuit. In a heated pool, yes, all day."),
    ("Does it rain in January?", "Not much. Most days are dry and sunny, with some cloudy or windy days."),
    ("Do I need a car?", "We recommend it: the beaches, the volcano and the ferry to Lobos are spread around the north."),
   ],
   "cta": ("Swap the grey for this", "Mali House and Dudi House: two villas with a heated pool in Lajares, from €250 a night."),
  },
  "es": {
   "title": "Fuerteventura en enero: tiempo, qué llevar y qué hacer",
   "desc": "Cómo es enero de verdad en el norte de Fuerteventura: días suaves de unos 20 °C, noches frescas, el mar a 18 °C, qué meter en la maleta y cómo pasar una semana en Lajares.",
   "crumb": "Fuerteventura en enero", "big": "Enero", "h1": "Fuerteventura en enero: tiempo, maleta y planes",
   "intro": "Enero es cuando casi toda Europa está gris y fría, y cuando Fuerteventura está más tranquila. Esto es lo que te espera en el norte de la isla, y cómo pasaríamos nosotros una semana.",
   "sections": [
    ("El tiempo en enero", [
      "Los días son suaves: por la tarde suele haber entre 20 y 22 °C, con mucho sol y poca lluvia. Por la noche refresca, a unos 14-16 °C, y junto al mar el viento hace que se note más.",
      "Los días son más cortos que en verano, pero dan para un día entero fuera, con el sol poniéndose sobre el Atlántico al caer la tarde."], "img/articles/january-sunset2.jpg", ""),
    ("El mar, y por qué importa la piscina climatizada", [
      "El Atlántico está a unos 18-19 °C en enero: bien para un baño rápido o para surfear con neopreno, algo fresco para quedarse mucho rato.",
      "Por eso nuestras dos villas tienen piscina climatizada. Los largos de por la mañana y el último baño bajo las estrellas funcionan igual en enero que en agosto."], "img/articles/january-pool.jpg", ""),
    ("Qué meter en la maleta", [
      "Ropa de verano para el día, un jersey o chaqueta ligera para la noche, un cortavientos para la playa y el faro, buen calzado para subir al volcán, crema solar (el sol de invierno pega) y neopreno si surfeas (sirve un 3/2; un 4/3 puede venir bien)."], None, "Si solo llevas una prenda de abrigo, que sea un cortavientos."),
    ("Cómo pasar una semana", [
      "Sube por la mañana al Calderón Hondo, el volcán que está junto a Lajares. Báñate en los lagos de El Cotillo con marea baja. Surfea en el norte si hay olas, o da una clase. Coge el ferry de Corralejo a la isla de Lobos un día, y pasea por las dunas de Corralejo.",
      "Y guarda al menos una noche para no hacer nada: cena fuera, las luces de la piscina encendidas y las estrellas. En Lajares casi no hay farolas."], "img/articles/january-green.jpg", "La isla de Lobos necesita un permiso gratuito que se reserva por internet con antelación."),
   ],
   "faq": [
    ("¿Hace calor para bañarse en enero?", "En el mar, para un baño corto o con neopreno. En una piscina climatizada, sí, todo el día."),
    ("¿Llueve en enero?", "Poco. La mayoría de los días son secos y soleados, con algún día nublado o de viento."),
    ("¿Necesito coche?", "Lo recomendamos: las playas, el volcán y el ferry a Lobos están repartidos por el norte."),
   ],
   "cta": ("Cambia el gris por esto", "Mali House y Dudi House: dos villas con piscina climatizada en Lajares, desde 250 € la noche."),
  },
 },
]

from articles_more import MORE
ARTICLES += MORE

from articles_seo import SEO
ARTICLES += SEO

from articles_new import NEW
ARTICLES += NEW
