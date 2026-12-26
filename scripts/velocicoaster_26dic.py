#!/usr/bin/env python3
"""26 dic 2026: guía de VelociCoaster ampliada (Search Console: «velocicoaster velocidad»
en el puesto 10 a 11, 149 impresiones en 28 días y 0 clics).
Datos de Ana: Undercover Tourist (2,4 s a 113 km/h, unos 2 min, 12 s de airtime),
SlashGear (lanzamientos de 80 y de 64 a 113 km/h, 1.430 m, inversiones), Islands.com
(sombrero de copa de 47 m, caída de 43 m a 80 grados, barra en la falda, barrel roll sobre
la laguna, se cruza 40 veces), Comcast (lanzada más alta y rápida de Florida),
AttractionTickets (ranking de velocidad de Orlando, 11 dic 2026), Theme Park Shark
(esperas por día y hora, 92 % abierta, 2,5 pausas por día) y Mickey Visit (clima,
fila individual lenta, Child Swap, Early Park Admission).
Uso: python3 scripts/velocicoaster_26dic.py
"""
import json, re, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent / "web"
P = RAIZ / "blog/jurassic-world-velocicoaster/index.html"
s = P.read_text(encoding="utf-8")

TIT = "VelociCoaster: velocidad (113 km/h), altura y cuánto asusta"
DESC = ("VelociCoaster va de 0 a 80 km/h y después a 113 km/h en 2,4 segundos, pide 130 cm "
        "y dura unos 2 minutos. Cuánto asusta, cómo se compara con Hulk y cuándo hay menos fila.")
H1 = "Jurassic World VelociCoaster: velocidad, altura mínima y qué tan fuerte es"
HOY, HOY_TXT = "2026-12-26", "26 de diciembre de 2026"

def rep(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:60], s.count(viejo))
    s = s.replace(viejo, nuevo)

# Cabecera
rep("<title>VelociCoaster: 113 km/h y 4 inversiones. ¿Se animan?</title>", f"<title>{TIT}</title>")
rep('<meta property="og:title" content="VelociCoaster: 113 km/h y 4 inversiones. ¿Se animan?">',
    f'<meta property="og:title" content="{TIT}">')
viejo_desc = ("VelociCoaster pide 130 cm, llega a 113 km/h y tiene 4 inversiones. Para quién es, "
              "cuánto se siente de verdad, los casilleros obligatorios y cuándo ir.")
s = s.replace(viejo_desc, DESC)
s = s.replace("Jurassic World VelociCoaster: altura mínima, qué tan fuerte es y cómo prepararse", H1)
s = s.replace('"dateModified": "2026-12-13"', f'"dateModified": "{HOY}"')
rep('<p class="meta">Actualizado el 13 de diciembre de 2026</p>', f'<p class="meta">Actualizado el {HOY_TXT}</p>')

# Entrada
rep("<p><strong>Jurassic World VelociCoaster es la montaña rusa más intensa de Islands of Adventure: pide 130 cm, tiene dos lanzamientos, 4 inversiones y llega a 113 km/h (70 millas).</strong> Antes de la fila hay que dejar todo en un casillero, con detector de metales. Acepta Express y tiene fila individual (Single Rider).</p>",
    "<p><strong>Jurassic World VelociCoaster es la montaña rusa más intensa de Islands of Adventure: pide 130 cm, tiene dos lanzamientos, 4 inversiones y llega a 113 km/h (70 millas). El segundo lanzamiento la lleva a esa velocidad en 2,4 segundos.</strong> Dura unos 2 minutos. Antes de la fila hay que dejar todo en un casillero, con detector de metales. Acepta Express y tiene fila individual (Single Rider).</p>")

# Ficha
rep("<tr><td>Intensidad</td><td>Fuerte: 4 inversiones y hasta 113 km/h</td></tr>",
    "<tr><td>Velocidad máxima</td><td>113 km/h (70 millas), en el segundo lanzamiento</td></tr>"
    "<tr><td>Altura máxima</td><td>47 metros (155 pies), con caída a 80 grados</td></tr>"
    "<tr><td>Duración</td><td>Unos 2 minutos</td></tr>"
    "<tr><td>Intensidad</td><td>Muy fuerte: 4 inversiones, lanzamientos y solo barra en la falda</td></tr>")

# Sección nueva de velocidad, antes de «¿Para quién es?»
VEL = """<h2 id="velocidad">¿A qué velocidad va VelociCoaster?</h2>
<p><strong>Llega a 113 km/h (70 millas por hora).</strong> Lo hace en dos lanzamientos: el primero, al poco de salir de la estación, la lleva a unos 80 km/h; el segundo, a mitad de recorrido, la acelera de unos 64 a 113 km/h en 2,4 segundos, justo antes de subir al sombrero de copa de 47 metros y caer 43 metros a 80 grados, casi en vertical, hacia la laguna.</p>
<p>Son unos 1.430 metros de vía que se cruza consigo misma unas 40 veces, con 4 inversiones: la más famosa es la última, un giro completo sobre el agua a toda velocidad. Suma unos 12 segundos de esa sensación de flotar sobre el asiento, y la sujeción es solo una barra en la falda, sin arnés sobre los hombros: por eso se siente más suelta que otras.</p>
<p>Es la montaña rusa más rápida de Universal Orlando y la lanzada más alta y más rápida de Florida. En todo Orlando solo la supera Mako, en SeaWorld, por 4 km/h. Así queda al lado de las que la familia ya conoce:</p>
<table><thead><tr><th>Montaña rusa</th><th>Parque</th><th>Velocidad máxima</th></tr></thead><tbody>
<tr><td><strong>VelociCoaster</strong></td><td>Islands of Adventure</td><td><strong>113 km/h</strong></td></tr>
<tr><td><a href="/blog/incredible-hulk-coaster/">The Incredible Hulk Coaster</a></td><td>Islands of Adventure</td><td>108 km/h</td></tr>
<tr><td><a href="/blog/stardust-racers/">Stardust Racers</a></td><td>Epic Universe</td><td>100 km/h</td></tr>
<tr><td><a href="/blog/guardians-of-the-galaxy-cosmic-rewind/">Guardians of the Galaxy: Cosmic Rewind</a></td><td>EPCOT</td><td>97 km/h</td></tr>
<tr><td><a href="/blog/tron-lightcycle-run/">TRON Lightcycle / Run</a></td><td>Magic Kingdom</td><td>95 km/h</td></tr>
<tr><td><a href="/blog/hagrids-magical-creatures-motorbike-adventure/">Hagrid’s Magical Creatures Motorbike Adventure</a></td><td>Islands of Adventure</td><td>80 km/h</td></tr>
<tr><td><a href="/blog/expedition-everest/">Expedition Everest</a></td><td>Animal Kingdom</td><td>80 km/h</td></tr>
</tbody></table>
<p>La velocidad no lo es todo: Hulk va casi igual de rápido, pero VelociCoaster se siente más fuerte por la caída casi vertical, los tramos colgados y la barra suelta.</p>
"""
rep('<h2 id="para-quien-es">¿Para quién es?</h2>', VEL + '<h2 id="para-quien-es">¿Para quién es?</h2>')

rep("<p>Solo para fanáticos de las montañas rusas fuertes. Tiene una subida en forma de sombrero de copa de 47 metros (155 pies) y la sensación de ir colgado en las inversiones. Si alguien dudó en la Hulk, esta es todavía más.</p>",
    "<p>Solo para fanáticos de las montañas rusas fuertes. Tiene una subida en forma de sombrero de copa de 47 metros (155 pies) y la sensación de ir colgado en las inversiones. Si alguien dudó en la Hulk, esta es todavía más. Nuestra recomendación para medir el miedo: si Hulk les encantó, VelociCoaster es el siguiente paso; si Hagrid’s ya les pareció mucho, mejor esperar a la próxima visita.</p>"
    "<p>Una buena noticia para quien le teme a la subida lenta: acá no hay cadena que suba despacio, la arrancan los lanzamientos. Y sale enseguida: en unos 2 minutos están otra vez en la estación.</p>")

# Cuándo ir
rep("<p>Temprano o con Express. Calculen unos minutos extra para el casillero antes de entrar a la fila. Si van solos o no les importa subir separados, la fila individual ahorra mucho tiempo. Antes de pagar el Express, miren <a href=\"/blog/express-pass-universal-hoteles/\">qué hoteles incluyen el Express</a>.</p>",
    "<p><strong>La fila normal suele rondar la hora, y en las fiestas pasa de los 90 minutos.</strong> Los días más tranquilos son los miércoles, con menos de 20 minutos a primera hora; los sábados, de las 11 a las 6 de la tarde, se va a 65 u 80 minutos.</p>"
    "<p>Las dos mejores jugadas son la primera hora del parque o el Express. Ojo con la Early Park Admission: quienes duermen en hoteles de Universal corren justo a VelociCoaster y a Hagrid’s, así que esa media hora antes ya tiene fila. Si les toca un día sin entrada anticipada en Islands, lleguen media hora antes de la apertura y vayan directo a Jurassic Park.</p>"
    "<p>Calculen unos minutos extra para el casillero antes de entrar a la fila. La fila individual existe, pero a veces avanza lento: conviene cuando la normal pasa largo la hora. Antes de pagar el Express, miren <a href=\"/blog/express-pass-universal-hoteles/\">qué hoteles incluyen el Express</a>.</p>"
    "<p>Es al aire libre: cierra con rayos cerca, viento fuerte o lluvia fuerte, algo común las tardes de verano. Además tiene unas dos o tres pausas cortas por día, de un cuarto de hora más o menos. Si la ven cerrada, sigan con otra cosa de la zona y vuelvan en un rato. Más ideas para esos días, en <a href=\"/blog/lluvia-disney-universal-orlando/\">qué hacer cuando llueve en los parques</a>.</p>")

# FAQ visibles
FAQ_NUEVAS = [
    ("pf-a-que-velocidad-va-velocicoaster", "¿A qué velocidad va VelociCoaster?",
     "Llega a 113 km/h (70 millas por hora) en el segundo lanzamiento, que la acelera de unos 64 a 113 km/h en 2,4 segundos."),
    ("pf-cuanto-dura-velocicoaster", "¿Cuánto dura VelociCoaster?",
     "Unos 2 minutos de recorrido, sin contar la fila ni el casillero."),
    ("pf-velocicoaster-es-mas-fuerte-que-hulk", "¿VelociCoaster es más fuerte que Hulk?",
     "Sí. Va apenas más rápido (113 contra 108 km/h), pero tiene una caída casi vertical de 43 metros, tramos colgados y solo barra en la falda."),
]
bloque = "".join(f'<h3 id="{i}">{q}</h3>\n<p>{a}</p>\n' for i, q, a in FAQ_NUEVAS)
rep('<h3 id="pf-cuanto-hay-que-medir-para-velocicoaster">', bloque + '<h3 id="pf-cuanto-hay-que-medir-para-velocicoaster">')
rep("<p>Sí, y también acepta Universal Express.</p>",
    "<p>Sí, aunque a veces avanza lento. También acepta Universal Express.</p>")

# FAQPage en JSON-LD
m = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', s)
faq = json.loads(m.group(1))
for q in faq["mainEntity"]:
    if q["name"] == "¿VelociCoaster tiene Single Rider?":
        q["acceptedAnswer"]["text"] = "Sí, aunque a veces avanza lento. También acepta Universal Express."
faq["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                     for _, q, a in FAQ_NUEVAS] + faq["mainEntity"]
s = s.replace(m.group(1), json.dumps(faq, ensure_ascii=False))

# Cierre con las fuentes en la frase
rep('<a rel="noopener" target="_blank" href="https://www.undercovertourist.com/blog/universal-orlando-height-requirements/">Undercover Tourist</a>) y lo cruzamos',
    '<a rel="noopener" target="_blank" href="https://www.undercovertourist.com/blog/universal-orlando-height-requirements/">Undercover Tourist</a>, '
    'con su <a rel="noopener" target="_blank" href="https://www.undercovertourist.com/orlando/islands-of-adventure/jurassic-world-velocicoaster/">ficha de la atracción</a>, '
    'la <a rel="noopener" target="_blank" href="https://corporate.comcast.com/press/releases/jurassic-world-velocicoaster-to-open-at-universal-orlando-resort">presentación oficial de Universal</a>, '
    'el <a rel="noopener" target="_blank" href="https://www.attractiontickets.com/en/latest-news/orlando/every-orlando-roller-coaster-ranked-top-speed">ranking de velocidad de AttractionTickets</a>, '
    'las esperas de <a rel="noopener" target="_blank" href="https://themeparkshark.com/2026/03/10/velocicoaster-tips-best-time-to-ride-2026-data/">Theme Park Shark</a> '
    'y la guía de <a rel="noopener" target="_blank" href="https://mickeyvisit.com/how-to-ride-velocicoaster/">Mickey Visit</a>) y lo cruzamos')

# Índice lateral
rep('<li><a href="#la-ficha">La ficha</a></li>', '<li><a href="#la-ficha">La ficha</a></li><li><a href="#velocidad">¿A qué velocidad va?</a></li>')

P.write_text(s, encoding="utf-8")

# Sitemap
sm = RAIZ / "sitemap.xml"
t = sm.read_text(encoding="utf-8")
v = "<loc>https://habiaunavezorlando.com/blog/jurassic-world-velocicoaster/</loc><lastmod>2026-12-13</lastmod>"
assert t.count(v) == 1
sm.write_text(t.replace(v, v.replace("2026-12-13", HOY)), encoding="utf-8")

# Tarjeta del blog (descripción) si existe
bi = RAIZ / "blog/index.html"
b = bi.read_text(encoding="utf-8")
if viejo_desc in b:
    bi.write_text(b.replace(viejo_desc, DESC), encoding="utf-8")
print("ok")
# (aplicado aparte con sed el 26 dic: título visible y bajada de la tarjeta en /blog/ y otras páginas que la listan)
