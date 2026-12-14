#!/usr/bin/env python3
"""Preguntas frecuentes al final de una nota: sección visible + FAQPage (JSON-LD) + índice lateral + fecha.
Uso: python3 scripts/faq.py  (las preguntas viven en FAQS; cada respuesta sale de lo que ya dice la nota)"""
import json, re, sys, os, datetime
HOY = datetime.date.today()
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
FECHA_TXT = f"Actualizado el {HOY.day} de {MESES[HOY.month-1]} de {HOY.year}"
FAQS = {
 "vale-la-pena-lightning-lane": ('<p><strong>Empezar mi plan →</strong></p>', [
  ("¿Cuándo se reserva Lightning Lane?", "Con hotel de Disney, desde 7 días antes del check-in y para toda la estadía (hasta 14 días). Sin hotel de Disney, desde 3 días antes del primer día de la entrada. Siempre a partir de las 7:00 hora del Este."),
  ("¿Qué diferencia hay entre Multi Pass y Single Pass?", "Con el Multi Pass eligen 3 atracciones por adelantado en un parque. El Single Pass es para las atracciones más pedidas, que no entran en el Multi Pass, y se paga una por una."),
  ("¿Cuánto cuesta Lightning Lane?", "El precio cambia según el día y el parque, y lo ven en la app de Disney antes de pagar. Por eso conviene guardarlo para los días más llenos."),
  ("¿Hace falta comprarlo para todos los días?", "No. Elijan los 1 o 2 días más llenos del viaje. En días tranquilos, y si llegan a la apertura, se arreglan muy bien sin él."),
 ]),
 "alturas-minimas-disney": ('<hr />', [
  ("¿Cuál es la primera montaña rusa para los más chicos?", "The Barnstormer, en Magic Kingdom, desde 89 cm (35\")."),
  ("¿Qué altura piden Seven Dwarfs Mine Train y Big Thunder Mountain?", "Las dos piden 97 cm (38\"). Desde esa altura se abre medio Disney: también Slinky Dog Dash y Kali River Rapids."),
  ("¿Con qué altura puede subir a todo en Disney World?", "Con 122 cm (48\") pueden subir a todo lo de los 4 parques. La única excepción es manejar solos en Tomorrowland Speedway, que pide 137 cm."),
  ("¿Qué hacemos si un hermano llega y el otro no?", "Usen el Rider Switch (cambio de padres): un adulto espera con el que no llega, el resto sube y después cambian, sin hacer toda la fila de nuevo. Se pide al personal de la entrada de la atracción."),
 ]),
 "cuanto-cuesta-disney-2027": ('<figure class="foto"><img src="/fotos/commons/disney-skyliner-october-2019.jpg"', [
  ("¿Cuánto sale una entrada a Disney en 2027?", "Un día en un parque va de USD 119 a USD 219, más impuestos, según el día y el parque. En las fiestas de fin de 2027 llega a USD 229 en Magic Kingdom y EPCOT."),
  ("¿Cuáles son los meses más baratos para ir a Disney?", "Agosto y septiembre tienen las entradas más baratas del año. Los días más caros caen en las fiestas."),
  ("¿Cuánto cuesta un día en Epic Universe?", "Arranca en USD 139 más impuestos y cambia según la fecha. Con entradas de 3 días o más pueden volver a Epic varios días."),
  ("¿Cómo bajamos el presupuesto sin perder la magia?", "Muevan las fechas uno o dos días, usen Lightning Lane solo en los días más llenos, tomen un día libre cada tres de parque y lleven desayuno y snacks propios."),
 ]),
 "cuantos-dias-disney-universal": ('<figure class="foto"><img src="/fotos/commons/disney-skyliner-and-epcot-international-gateway.jpg"', [
  ("¿Cuántos días hacen falta para Disney World?", "Para una primera visita, al menos 5 o 6 días completos. Así conocen los cuatro parques sin correr."),
  ("¿Y para Disney y Universal en el mismo viaje?", "Unos 10 días: los 4 parques de Disney, los 3 de Universal (Epic Universe merece su día propio), un día libre en el medio, la llegada y la vuelta."),
  ("¿Alcanza con 3 o 4 días?", "Alcanza si eligen. Con chicos chicos, Magic Kingdom es indispensable; con adolescentes fanáticos de la acción, Universal. Lo que no funciona es querer hacer 7 parques en 4 días."),
  ("¿Cada cuánto conviene tomarse un día libre?", "Uno cada 3 días de parque. Desde el cuarto día seguido el cansancio se nota, sobre todo en los más chicos y en los abuelos."),
 ]),
 "disney-world-primera-vez-guia-familias": ('<h2 id="armen-su-plan-en-2-minutos">', [
  ("¿Cuántos parques tiene Disney World?", "Cuatro parques temáticos (Magic Kingdom, EPCOT, Hollywood Studios y Animal Kingdom) y dos parques de agua. Universal Orlando suma otros tres: Universal Studios Florida, Islands of Adventure y Epic Universe."),
  ("¿Qué ventaja tiene dormir en un hotel de Disney?", "Dos concretas: entran 30 minutos antes a cualquier parque, todos los días, y reservan Lightning Lane desde 7 días antes del check-in (sin hotel de Disney, desde 3 días antes)."),
  ("¿Con cuánta anticipación se reservan los restaurantes de Disney?", "60 días antes. Los de Universal se pueden reservar con más tiempo, unos 6 meses antes."),
  ("¿Hace falta hablar inglés?", "No hace falta hablarlo perfecto. Hay mapas en español y mucho personal que habla español."),
 ]),
 "dormir-dentro-o-fuera-de-disney": ('<h2 id="nuestro-consejo">', [
  ("¿Qué ventajas tiene alojarse en un hotel de Disney?", "Tres concretas: entran 30 minutos antes a cualquiera de los 4 parques, todos los días; reservan Lightning Lane desde 7 días antes del check-in para toda la estadía, y reservan los restaurantes de todo el viaje 60 días antes de llegar."),
  ("¿Por qué elegir un hotel fuera de Disney?", "Por precio y espacio: por lo general sale menos por noche, y un departamento o una casa con cocina y un cuarto para cada uno rinde mucho en familias grandes."),
  ("¿Con cuántos días de parque conviene el hotel de Disney?", "Desde 4 días de parques de Disney, la media hora extra de cada mañana y las filas rápidas reservadas antes empiezan a pesar mucho en la cuenta."),
  ("¿Y si también van a Universal?", "Un hotel entre los dos complejos les ahorra traslados. Si la mitad del viaje es Universal, otra opción es dividir: unas noches de cada lado."),
 ]),
 "fechas-mas-baratas-disney-2027": ('<h2 id="que-la-app-los-ayude-a-elegir">', [
  ("¿Cuál es la época más barata para ir a Disney en 2027?", "Agosto y septiembre, con entradas desde USD 119 por día en un parque, más impuestos."),
  ("¿Cuándo es más caro ir a Disney?", "En las fiestas de fin de año, cuando un día en un parque llega a USD 229."),
  ("¿Qué hay que tener en cuenta si van en agosto o septiembre?", "Hace calor fuerte y llueve más a la tarde. Lleguen a la apertura, descansen al mediodía, lleven agua, gorra y poncho, y guarden las atracciones bajo techo para las horas de más sol."),
  ("¿Precio más bajo quiere decir menos gente?", "Casi siempre: el precio de cada día es una pista de cuánta gente espera Disney. Para elegir la semana, miren también nuestro semáforo de multitudes."),
 ]),
 "epic-universe-guia-primera-visita": ('<hr />', [
  ("¿Cuándo abrió Epic Universe?", "El 22 de mayo de 2025. Es el parque más nuevo de Universal Orlando."),
  ("¿Cuánto cuesta un día en Epic Universe?", "Arranca en USD 139 más impuestos y cambia según la fecha. Con entradas de 3 días o más pueden volver a Epic varios días."),
  ("¿El Express de los hoteles de Universal sirve en Epic Universe?", "No. El Express Unlimited de Hard Rock, Portofino Bay y Royal Pacific no sirve en Epic. Ahí el Express se compra aparte, aunque se alojen en Helios Grand."),
  ("¿Hace falta un día entero para Epic Universe?", "Sí: si tienen pocos días, Epic merece un día propio. Universal Studios e Islands of Adventure se combinan bien en otro, con Park-to-Park."),
 ]),
 "cuando-hay-menos-gente-disney": ('<h2 id="como-armamos-el-semaforo">', [
  ("¿Cuál es la semana más llena del año en Disney?", "Del 26 de diciembre al 5 de enero. Los primeros días de enero pueden ser peores que Navidad."),
  ("¿Qué semanas de enero y febrero de 2027 son tranquilas?", "Del 11 al 14 de enero y del 22 de febrero al 5 de marzo. Son las dos ventanas que más rinden en las vacaciones de verano del sur."),
  ("¿Qué día de la semana hay menos gente en Disney?", "El miércoles es el mejor día y el lunes, el más lleno en todos los parques. En Magic Kingdom, eviten el lunes."),
  ("¿Conviene ir a Disney en diciembre?", "Antes del 18, sí: los parques están decorados para las fiestas y todavía no llegan las multitudes de Navidad. Ojo con el lunes 14."),
 ]),
 "express-pass-universal-hoteles": ('<hr />', [
  ("¿Qué hoteles de Universal incluyen el Express?", "Hard Rock Hotel, Portofino Bay Hotel y Royal Pacific Resort. Traen Express Unlimited, que sirve en Universal Studios Florida y en Islands of Adventure."),
  ("¿El Express del hotel sirve en Epic Universe?", "No. En Epic Universe el Express se compra aparte, también para quienes se alojan en Helios Grand."),
  ("¿El Express incluido sirve en Volcano Bay?", "No. Solo vale en Universal Studios Florida y en Islands of Adventure, hasta el cierre de los parques del día que se van."),
  ("¿El Express funciona en el horario anticipado?", "No siempre. En Early Park Admission, que deja entrar hasta 1 hora antes, cuenten con hacer las primeras atracciones en la fila común."),
 ]),
 "mejores-atracciones-magic-kingdom": ('<h2 id="armen-su-plan-gratis">', [
  ("¿Cuáles son las atracciones imperdibles de Magic Kingdom?", "Haunted Mansion, TRON Lightcycle / Run, Pirates of the Caribbean, Seven Dwarfs Mine Train y Space Mountain. Pirates se puede subir hasta el domingo 10 de enero de 2027. Con chicos chiquitos, sumen Peter Pan's Flight y \"it's a small world\"."),
  ("¿Qué atracciones de Magic Kingdom están cerradas?", "Tiana's Bayou Adventure volvió a abrir el 12 de diciembre de 2026. Pirates of the Caribbean cierra el 11 de enero de 2027 y vuelve hacia fines de 2027. Carousel of Progress reabre a fines de la primavera boreal de 2027, y la estación Frontierland del tren sigue cerrada, sin fecha."),
  ("¿Qué atracciones de Magic Kingdom no entran en el Multi Pass?", "TRON Lightcycle / Run y Seven Dwarfs Mine Train. Las dos van con Single Pass, que se paga aparte por atracción, o con la fila común: a primera hora es cuando menos se espera."),
  ("¿Qué altura piden las montañas rusas de Magic Kingdom?", "The Barnstormer, 89 cm; Seven Dwarfs Mine Train y Big Thunder Mountain, 97 cm; Tiana's Bayou Adventure, 102 cm; Space Mountain, 112 cm, y TRON, 122 cm."),
 ]),
 "mejores-atracciones-islands-of-adventure": ('<h2 id="armen-su-plan-gratis">', [
  ("¿Qué está cerrado en Islands of Adventure en enero de 2027?", "Jurassic Park River Adventure, hasta el 26 de enero (reabre el 27); Dudley Do-Right's Ripsaw Falls, del 4 al 8 de enero, y Popeye & Bluto's Bilge-Rat Barges, del 9 de enero al 2 de febrero. Después, Forbidden Journey cierra del 8 al 19 de febrero."),
  ("¿El Express del hotel sirve en Hagrid's?", "No. Hagrid's Magical Creatures Motorbike Adventure no acepta Express, ni siquiera el Express Unlimited de los hoteles. Vayan apenas abre el parque o usen el Single Rider."),
  ("¿Qué altura piden VelociCoaster y Hagrid's?", "VelociCoaster pide 130 cm (51\") y Hagrid's, 122 cm (48\"). Entre la altura mínima y 122 cm, el chico sube con un acompañante de 14 años o más."),
  ("¿Qué pueden hacer los más chicos en Islands of Adventure?", "Seuss Landing es su lugar: One Fish, Two Fish y el Caro-Seuss-el son para cualquier altura, y The Cat in the Hat pide 91 cm. Con 91 cm ya se suman Flight of the Hippogriff y Pteranodon Flyers."),
 ]),
 "mejores-atracciones-epcot": ('<h2 id="armen-su-plan-gratis">', [
  ("¿Cuáles son las atracciones imperdibles de EPCOT?", "Guardians of the Galaxy: Cosmic Rewind, Test Track, Remy's Ratatouille Adventure, Soarin' Across America y Frozen Ever After. Con chicos chiquitos, Frozen, Remy y Living with the Land son para cualquier altura."),
  ("¿Qué atracciones de EPCOT no entran en el Multi Pass?", "Guardians of the Galaxy: Cosmic Rewind. Va con Single Pass, que se paga aparte, o con la fila común, que ya no usa cola virtual. Y del Grupo 1 (Test Track, Remy y Frozen) se elige una sola."),
  ("¿Hay algo cerrado en EPCOT?", "Las atracciones del top 10 están funcionando. Spaceship Earth y Journey into Imagination van a renovarse, todavía sin fecha de cierre, y el restaurante Rose & Crown cierra desde el 11 de enero de 2027."),
  ("¿Qué hay en EPCOT en Navidad?", "Hasta el 30 de diciembre de 2026, el Festival of the Holidays con comidas navideñas de distintos países y el Candlelight Processional, con funciones a las 4:45, 6:30 y 8:00 p. m. en el America Gardens Theatre."),
 ]),
 "mejores-atracciones-hollywood-studios": ('<h2 id="armen-su-plan-gratis">', [
  ("¿Cuáles son las atracciones imperdibles de Hollywood Studios?", "Star Wars: Rise of the Resistance, Tower of Terror, Slinky Dog Dash, Toy Story Mania! y Mickey & Minnie's Runaway Railway. Con chicos chiquitos, Toy Story Mania! y Mickey & Minnie son para cualquier altura."),
  ("¿Qué atracciones de Hollywood Studios no entran en el Multi Pass?", "Star Wars: Rise of the Resistance. Va con Single Pass, que se paga aparte, o con la fila común. Y del Grupo 1 (Slinky Dog Dash, Mickey & Minnie, Rock 'n' Roller y Smugglers Run) se elige una sola."),
  ("¿Qué hay en Hollywood Studios en Navidad?", "Hasta el 6 de enero de 2027, Sunset Seasons Greetings con luces y proyecciones en la torre de Tower of Terror, el final navideño del show de Frozen y Toy Story Land decorada, todo con la entrada común. Jollywood Nights es una fiesta aparte, con entrada propia."),
  ("¿Qué días cierra temprano Hollywood Studios en diciembre?", "Las noches de Jollywood Nights: el 12, 14, 19, 21 y 23 de diciembre, y el 3 y 5 de enero de 2027. Esos días cierra hacia las 7 de la tarde para la entrada común."),
 ]),
 "mejores-atracciones-animal-kingdom": ('<h2 id="armen-su-plan-gratis">', [
  ("¿Cuáles son las atracciones imperdibles de Animal Kingdom?", "Avatar Flight of Passage, Expedition Everest, Kilimanjaro Safaris, Na'vi River Journey y Festival of the Lion King. Con chicos chiquitos, el safari, Na'vi River Journey y los shows son para cualquier altura."),
  ("¿A qué hora conviene hacer el safari?", "A primera hora: con el fresco, los animales están más activos. Al mediodía muchos duermen la siesta."),
  ("¿Qué hay en Animal Kingdom en Navidad?", "Hasta el 6 de enero de 2027, Merry Menagerie con títeres gigantes de animales del Ártico en Discovery Island, el Árbol de la Vida con su show navideño al anochecer, Mickey y Minnie con ropa de fiesta y Santa cerca del teatro de Finding Nemo, todo con la entrada común."),
  ("¿Sigue abierto DINOSAUR?", "No. DINOSAUR cerró para siempre el 2 de febrero de 2026. DinoLand U.S.A. se transforma en Tropical Americas, que llega en 2027."),
 ]),
}
def slug(t): return "pf-" + re.sub(r"[^a-z0-9]+", "-", t.lower().translate(str.maketrans("áéíóúñ¿?", "aeioun  "))).strip("-")[:50]
os.chdir(sys.argv[1] if len(sys.argv) > 1 else "web")
for nota, (ancla, qs) in FAQS.items():
    f = f"blog/{nota}/index.html"; s = open(f, encoding="utf-8").read()
    if 'id="preguntas-frecuentes"' in s: print("ya tiene:", nota); continue
    assert s.count(ancla) >= 1, (nota, ancla)
    bloque = '<h2 id="preguntas-frecuentes">Preguntas frecuentes</h2>\n' + "".join(f'<h3 id="{slug(q)}">{q}</h3>\n<p>{a}</p>\n' for q, a in qs)
    i = s.index(ancla, s.index('<div class="cuerpo">')); s = s[:i] + bloque + s[i:]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script></head>", 1)
    s = re.sub(r'(<nav class="lat-caja lat-indice"[^>]*>.*?)(</ol>)', lambda m: m.group(1) + '<li><a href="#preguntas-frecuentes">Preguntas frecuentes</a></li>' + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'"dateModified": "[\d-]+"', f'"dateModified": "{HOY}"', s)
    s = re.sub(r'Actualizado el \d+ de \w+ de \d{4}', FECHA_TXT, s)
    open(f, "w", encoding="utf-8").write(s)
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(rf"(/blog/{nota}/</loc><lastmod>)[\d-]+", rf"\g<1>{HOY}", sm)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("OK", nota, len(qs))
