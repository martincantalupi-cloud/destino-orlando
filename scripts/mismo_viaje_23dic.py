#!/usr/bin/env python3
"""Reescribe y amplía «Disney y Universal en el mismo viaje» (23 dic 2026).
Cuerpo nuevo, título y descripción para Google, FAQ + FAQPage, índice lateral, fecha, sitemap y tarjeta del blog.
Uso: python3 scripts/mismo_viaje_23dic.py  (desde la raíz del repo)"""
import json, re, html

RUTA = "web/blog/disney-y-universal-mismo-viaje/index.html"
URL = "https://habiaunavezorlando.com/blog/disney-y-universal-mismo-viaje/"
HOY = "2026-12-23"
FECHA_TXT = "Actualizado el 23 de diciembre de 2026"
TITULO = "Viaje a Disney y Universal: cómo armarlo en 7, 10 o 14 días"
DESC = ("Planes día por día para juntar Disney y Universal en un viaje: cuántos días darle a cada uno, "
        "qué entrada de Universal sirve, dónde dormir y cómo moverse.")
fotos = json.load(open("scripts/fotos-commons.json", encoding="utf-8"))

def foto(archivo, alt, clase="foto"):
    it = next(v for v in fotos.values() if v["archivo"] == archivo)
    lic = f'<a href="{it["licencia_url"]}" rel="noopener" target="_blank">{it["licencia"]}</a>' if it["licencia_url"] else it["licencia"]
    return (f'<figure class="{clase}"><img src="/fotos/commons/{archivo}" alt="{alt}" loading="lazy" decoding="async">'
            f'<figcaption>Foto: {html.escape(it["autor"])} · {lic} · <a href="{it["pagina"]}" rel="noopener" target="_blank">vía Wikimedia Commons</a></figcaption></figure>')

def tabla(cab, filas):
    t = "<table tabindex=\"0\"><thead><tr>" + "".join(f"<th scope=\"col\">{c}</th>" for c in cab) + "</tr></thead><tbody>"
    for f in filas:
        t += "<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>"
    return t + "</tbody></table>"

FAQ = [
 ("¿Cuántos días hacen falta para Disney y Universal en el mismo viaje?",
  "Unos 10 días: los 4 parques de Disney, los 3 de Universal con Epic Universe en un día propio, un día de descanso en el medio, la llegada y la vuelta. Con 7 días se puede, eligiendo."),
 ("¿Se puede usar la misma entrada en Disney y en Universal?",
  "No. Son dos empresas distintas: el Park Hopper de Disney sirve solo entre parques de Disney y el Park-to-Park de Universal, solo entre parques de Universal. Hacen falta dos entradas."),
 ("¿Cuánto se tarda de Disney a Universal?",
  "Son unos 15 km por la autopista I-4: entre 15 y 30 minutos en auto si no hay tránsito. No hay transporte oficial entre los dos; un Uber suele salir entre USD 25 y 50 por tramo."),
 ("¿Conviene un hotel o dos?",
  "Con 9 días o más, dos: unas noches del lado de Disney y otras del lado de Universal, con el cambio en el día de descanso. Con menos días, un hotel en International Drive, entre los dos complejos, ahorra la mudanza."),
]

SEC = []  # (id, título)
def h2(id_, t):
    SEC.append((id_, t)); return f'<h2 id="{id_}">{t}</h2>\n'

c = ""
c += f'<p class="meta">{FECHA_TXT}</p><p><em>Que sea como lo soñaron.</em></p>\n'
c += ("<p>Orlando son dos mundos separados por unos 15 kilómetros: los cuatro parques de Disney de un lado y los tres de Universal del otro. "
      "Juntarlos en un mismo viaje es lo que hacen muchísimas familias latinoamericanas, y sale redondo si respetan tres reglas: "
      "<strong>cada complejo en su bloque de días, Epic Universe en un día propio y un descanso cada tres días de parque</strong>.</p>\n")
c += "<p>Acá van los planes que armaríamos nosotros para 7, 10 y 14 días, día por día, con la entrada que necesita cada uno, dónde dormir y cómo moverse entre los dos lados.</p>\n"

c += h2("lo-que-hay-en-cada-lado", "Lo que hay en cada lado")
c += ("<ul>\n<li><strong>Disney World:</strong> <a href=\"/blog/mejores-atracciones-magic-kingdom/\">Magic Kingdom</a>, <a href=\"/blog/mejores-atracciones-epcot/\">EPCOT</a>, "
      "<a href=\"/blog/mejores-atracciones-hollywood-studios/\">Hollywood Studios</a> y <a href=\"/blog/mejores-atracciones-animal-kingdom/\">Animal Kingdom</a>, más dos parques de agua.</li>\n"
      "<li><strong>Universal Orlando:</strong> <a href=\"/blog/mejores-atracciones-universal-studios-florida/\">Universal Studios</a>, <a href=\"/blog/mejores-atracciones-islands-of-adventure/\">Islands of Adventure</a> "
      "y <a href=\"/blog/mejores-atracciones-epic-universe/\">Epic Universe</a>, más el parque de agua Volcano Bay, que está cerrado por temporada y vuelve a abrir a más tardar el 1 de abril de 2027.</li>\n</ul>\n")
c += ("<p>Las entradas no se cruzan: el Park Hopper de Disney sirve solo entre parques de Disney y el Park-to-Park de Universal, solo entre parques de Universal. "
      "Son dos compras distintas, y por eso conviene pensar el viaje como dos bloques.</p>\n")
c += foto("cinderella-castle-january-2021.jpg", "El castillo de Cenicienta al fondo de Main Street, en Magic Kingdom")

c += h2("cuantos-dias-para-cada-uno", "¿Cuántos días para cada uno?")
c += "<p>Depende de quién viaja. Esto es lo que recomendamos según la edad de los chicos, contando la llegada y la vuelta en el total:</p>\n"
c += tabla(["Quién viaja", "Disney", "Universal", "Total del viaje"], [
    ["Chicos de hasta 7 años", "4 o 5 días", "2 días (Universal Studios y Epic)", "8 a 10 días"],
    ["Chicos de 8 a 12 años", "4 días", "3 días", "9 o 10 días"],
    ["Adolescentes y fanáticos de la adrenalina", "3 o 4 días", "3 o 4 días", "9 a 11 días"],
])
c += ("<p>Con los más chicos, Disney pesa más: Magic Kingdom y Animal Kingdom son su mundo, y en Universal muchas de las grandes piden 122 cm o más. "
      "Con adolescentes es al revés: VelociCoaster, Hagrid's y Stardust Racers suelen ser lo que más recuerdan. "
      "Si quieren el detalle por parque, lo tienen en <a href=\"/blog/cuantos-dias-disney-universal/\">cuántos días hacen falta para Disney y Universal</a>.</p>\n")

c += h2("7-dias-lo-esencial-de-los-dos", "7 días: lo esencial de los dos")
c += "<p>Es el viaje más apretado que armaríamos, y funciona si eligen. Queda afuera Animal Kingdom; con chicos chicos, cámbienlo por Hollywood Studios.</p>\n"
c += tabla(["Día", "Plan"], [
    ["1", "Llegada. Tarde tranquila en el hotel o paseo por Disney Springs."],
    ["2", "Magic Kingdom, de la apertura a los fuegos."],
    ["3", "EPCOT. Si están cansados, entren tarde: es el parque que mejor se disfruta de noche."],
    ["4", "Hollywood Studios."],
    ["5", "Epic Universe, el día entero."],
    ["6", "Universal Studios e Islands of Adventure el mismo día, con Park-to-Park."],
    ["7", "Vuelta. Si el vuelo es a la tarde, mañana de piscina."],
])
c += ("<p><strong>La entrada de Universal para este plan:</strong> el día 6 necesita Park-to-Park, porque el tren que une Universal Studios con Islands of Adventure solo lo pueden tomar quienes lo tienen. "
      "Fíjense que su entrada traiga las dos cosas: un día de Epic y Park-to-Park para el otro día, porque no todas las de 2 días las combinan. "
      "Hay promociones que suman un día de Epic a una de 2 días con Park-to-Park, y desde 2026 las de 3 días o más con Park-to-Park incluyen Epic Universe.</p>\n")
c += foto("hogsmeade-station-islands-of-adventure-hogwarts-express-sept2018.jpg", "Estación de Hogsmeade con el tren rojo que une Islands of Adventure con Universal Studios")

c += h2("10-dias-el-equilibrio", "10 días: el equilibrio")
c += "<p>Es el viaje que más recomendamos para una primera vez con los dos complejos: entran los siete parques, cada uno en su día, y hay un descanso justo cuando el cansancio empieza a notarse.</p>\n"
c += tabla(["Día", "Plan"], [
    ["1", "Llegada."],
    ["2", "Magic Kingdom."],
    ["3", "Animal Kingdom. Suele cerrar más temprano que los otros: la tarde queda libre."],
    ["4", "EPCOT."],
    ["5", "Hollywood Studios."],
    ["6", "Descanso. Si dividen el alojamiento, hoy es el día de mudarse."],
    ["7", "Epic Universe."],
    ["8", "Universal Studios, con escapada a Islands of Adventure en el tren."],
    ["9", "Islands of Adventure, y repetir lo favorito de los dos parques con Park-to-Park."],
    ["10", "Vuelta."],
])
c += ("<p><strong>Entradas:</strong> 4 días de Disney y 3 días de Universal con Park-to-Park. "
      "Si prefieren arrancar por Universal, den vuelta los bloques: el orden no cambia nada, lo que importa es no mezclar.</p>\n")
c += foto("islands-of-adventure-orlando-51149417278.jpg", "El lago de Islands of Adventure con la montaña rusa VelociCoaster al fondo")

c += h2("14-dias-el-viaje-sonado", "14 días: el viaje soñado")
c += "<p>Con dos semanas ya no hay que elegir: entran los siete parques, se repiten los favoritos y hay tres días de descanso. Con chicos, esos días no son tiempo perdido: son los que salvan el viaje.</p>\n"
c += tabla(["Día", "Plan"], [
    ["1", "Llegada."],
    ["2", "Magic Kingdom."],
    ["3", "Animal Kingdom."],
    ["4", "Descanso."],
    ["5", "EPCOT."],
    ["6", "Hollywood Studios."],
    ["7", "El parque de Disney que más les gustó, otra vez."],
    ["8", "Descanso y cambio de hotel."],
    ["9", "Epic Universe."],
    ["10", "Universal Studios."],
    ["11", "Islands of Adventure."],
    ["12", "Descanso o parque de agua. Volcano Bay vuelve a abrir a más tardar el 1 de abril de 2027; si viajan antes, el plan es un parque de agua de Disney."],
    ["13", "Repetir lo mejor de Universal con Park-to-Park, o un segundo día en Epic."],
    ["14", "Vuelta."],
])
c += "<p><strong>Entradas:</strong> 5 días de Disney y 4 días de Universal con Park-to-Park.</p>\n"

c += h2("primero-disney-o-primero-universal", "¿Primero Disney o primero Universal?")
c += ("<p>No hay un orden correcto, pero sí uno que conviene a cada familia. Nuestra recomendación: <strong>dejen para el final el lado que más ilusiona a los chicos</strong>. "
      "Con chicos chicos, eso suele ser Disney, y un último día en Magic Kingdom es la mejor despedida. Con adolescentes, terminen en Universal.</p>\n")
c += ("<p>Lo que sí tiene peso es el calendario de cada parque. Miren en qué semana caen y eviten los días más llenos: para Disney, tienen el "
      "<a href=\"/blog/cuando-hay-menos-gente-disney/\">semáforo de multitudes de diciembre a marzo</a>.</p>\n")

c += h2("donde-dormir-un-hotel-o-dos", "Dónde dormir: un hotel o dos")
c += ("<p>Con 9 días o más, nosotros dividiríamos el alojamiento: unas noches del lado de Disney y otras del lado de Universal, con la mudanza en el día de descanso. "
      "Cada lado tiene sus ventajas para quien duerme adentro:</p>\n")
c += ("<ul>\n<li><strong>Hotel de Disney:</strong> entran 30 minutos antes a cualquiera de los cuatro parques, todos los días, y reservan Lightning Lane desde 7 días antes del check-in (sin hotel de Disney, desde 3 días antes).</li>\n"
      "<li><strong>Hotel de Universal:</strong> entran hasta una hora antes, con algunas atracciones ya abiertas, también el día que llegan y el día que se van. "
      "Hard Rock, Portofino Bay y Royal Pacific traen <a href=\"/blog/express-pass-universal-hoteles/\">Express Unlimited</a> para Universal Studios e Islands of Adventure, pero no sirve en Epic Universe.</li>\n</ul>\n")
c += ("<p>Con menos días, un solo hotel en International Drive, que queda entre los dos complejos, les ahorra armar y desarmar el equipaje. "
      "Pierden las entradas tempranas, pero ganan tiempo y, muchas veces, plata. Lo comparamos con más detalle en "
      "<a href=\"/blog/dormir-dentro-o-fuera-de-disney/\">dormir dentro o fuera de Disney</a>.</p>\n")

c += h2("como-moverse-entre-disney-y-universal", "Cómo moverse entre Disney y Universal")
c += ("<p>Los dos complejos están a unos 15 km por la autopista I-4: entre 15 y 30 minutos en auto si no hay tránsito, bastante más en hora pico. "
      "<strong>No hay transporte oficial entre Disney y Universal</strong>, así que las opciones son estas:</p>\n")
c += tabla(["Cómo", "Cuánto sale", "Para quién"], [
    ["Uber o Lyft", "USD 25 a 50 por tramo, más en horas pico", "Sin auto y con 1 o 2 cruces en todo el viaje"],
    ["Taxi", "USD 45 a 65 por tramo", "Si prefieren no usar aplicaciones"],
    ["Auto alquilado", "Alquiler más estacionamiento: USD 35 por día en Disney y en Universal", "Si duermen fuera de los dos complejos o cruzan seguido"],
    ["Bus público", "USD 2 el viaje, pero más de una hora y con trasbordo", "No lo recomendamos con chicos"],
])
c += "<p>Si dudan entre alquilar o no, en <a href=\"/blog/auto-o-traslado-aeropuerto-orlando/\">conviene alquilar auto en Orlando</a> tienen la cuenta opción por opción.</p>\n"

c += h2("que-entradas-comprar", "Qué entradas comprar")
c += ("<ul>\n<li><strong>Disney:</strong> una entrada por la cantidad de días de Disney del plan. El precio cambia según la fecha y baja por día cuantos más días compran. "
      "Para estos planes no hace falta Park Hopper. Los números de cada temporada están en <a href=\"/blog/cuanto-cuesta-disney-2027/\">cuánto cuesta Disney en 2027</a>.</li>\n"
      "<li><strong>Universal:</strong> si van a Universal Studios e Islands el mismo día, necesitan Park-to-Park. Epic Universe entra en las de 3 días o más y en las combinaciones de 2 días que traen un día de Epic. "
      "En la descripción de cada entrada dice cuántos días de Epic trae. Si dudan entre los parques, miren <a href=\"/blog/epic-universe-o-universal-studios/\">Epic Universe o Universal Studios</a>.</li>\n"
      "<li><strong>Filas rápidas:</strong> no hace falta pagarlas todos los días. Guárdenlas para los días más llenos; en <a href=\"/blog/vale-la-pena-lightning-lane/\">si vale la pena Lightning Lane</a> les contamos cómo elegir.</li>\n</ul>\n")

c += foto("usf-entrance.jpg", "Arco de entrada de Universal Studios Florida")
c += h2("errores-que-vemos-siempre", "Errores que vemos siempre")
c += ("<ol>\n<li><strong>Ir y venir entre complejos día por medio.</strong> Cada cruce es tiempo de auto o de Uber que se le resta al parque.</li>\n"
      "<li><strong>Meter Universal Studios, Islands y Epic en dos días.</strong> Epic necesita su día entero, y los otros dos juntos solo funcionan con Park-to-Park.</li>\n"
      "<li><strong>Siete parques seguidos sin un descanso.</strong> Desde el cuarto día el cansancio se nota, sobre todo en los más chicos y en los abuelos.</li>\n"
      "<li><strong>Dejar el parque más esperado para el último día.</strong> Si llueve o alguien amanece mal, no hay revancha. Mejor en el medio del bloque.</li>\n"
      "<li><strong>Comprar las entradas antes de cerrar el orden de los días.</strong> Primero el plan, después las entradas: así compran exactamente lo que usan.</li>\n</ol>\n")

c += h2("que-el-plan-lo-arme", "Que el plan lo arme")
c += ("<p>El planificador mezcla los dos complejos solo, con descansos y parques alternados, y después lo cambian como quieran. "
      "<a href=\"/#empezar\">Empezar mi plan gratis</a>.</p>\n")

c += h2("preguntas-frecuentes", "Preguntas frecuentes")
for q, a in FAQ:
    c += f"<h3>{q}</h3>\n<p>{a}</p>\n"

c += ("<p>Para esta guía nos apoyamos en las fuentes más confiables (la web oficial de Disney, la de Universal y sitios que siguen los parques todos los días, "
      "como Undercover Tourist, Disney Food Blog y MagicGuides) y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. "
      "Precios, horarios y reglas cambian seguido: antes de viajar, denle una última mirada a la web oficial.</p>\n")
c += '\n<div class="cta"><p>Su plan día por día, gratis y en español: lo arman en un minuto.</p><a class="btn" href="/#empezar">Empezar mi plan ✨</a></div>'

s = open(RUTA, encoding="utf-8").read()
a = s.index('<p class="meta">'); b = s.index('<aside class="lateral"')
s = s[:a] + c + "</div>" + s[b:]
# índice lateral
idx = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in SEC)
s = re.sub(r'(<nav class="lat-caja lat-indice" aria-label="En esta guía"><h2>En esta guía</h2><ol>).*?(</ol>)', lambda m: m.group(1) + idx + m.group(2), s, flags=re.S)
# head
s = re.sub(r"<title>.*?</title>", f"<title>{TITULO}</title>", s)
s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITULO, s)
s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + DESC, s)
s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s)
def art(m):
    d = json.loads(m.group(1)); d["dateModified"] = HOY; d["description"] = DESC
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
s = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "Article".*?)</script>', art, s, flags=re.S)
faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>', "", s, flags=re.S)
s = s.replace("<style>", '<script type="application/ld+json">' + json.dumps(faqld, ensure_ascii=False) + "</script><style>", 1)
open(RUTA, "w", encoding="utf-8").write(s)

# sitemap
sm = open("web/sitemap.xml", encoding="utf-8").read()
sm = re.sub(r"(<loc>" + re.escape(URL) + r"</loc><lastmod>)[^<]*", r"\g<1>" + HOY, sm)
open("web/sitemap.xml", "w", encoding="utf-8").write(sm)
# tarjeta del blog
bi = open("web/blog/index.html", encoding="utf-8").read()
bi = re.sub(r'(<a href="/blog/disney-y-universal-mismo-viaje/">.*?</a><p>)[^<]*', lambda m: m.group(1) + DESC, bi, count=1, flags=re.S)
open("web/blog/index.html", "w", encoding="utf-8").write(bi)
print("ok", len(re.sub(r"<[^>]+>", " ", c).split()), "palabras")
