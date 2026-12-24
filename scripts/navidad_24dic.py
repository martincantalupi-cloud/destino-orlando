#!/usr/bin/env python3
"""Navidad y Año Nuevo al día (24 dic 2026).
Guía de Navidad: sección nueva de Año Nuevo (fuegos y horarios del 31 en Disney y Universal), 2 FAQ + FAQPage,
título y descripción para Google, índice lateral, fecha. Guías de Magic Kingdom, EPCOT, Hollywood Studios y
Animal Kingdom: qué hay en cada una la noche del 31. Sitemap y tarjeta del blog.
Uso: python3 scripts/navidad_24dic.py  (desde la raíz del repo)"""
import json, re

HOY = "2026-12-24"
FECHA = "Actualizado el 24 de diciembre de 2026"

def leer(p): return open(p, encoding="utf-8").read()
def escribir(p, s): open(p, "w", encoding="utf-8").write(s)
def rep(s, a, b, n=1):
    assert s.count(a) >= 1, f"no está: {a[:80]}"
    return s.replace(a, b) if n == 0 else s.replace(a, b, n)

def fecha(s, vieja):
    s = rep(s, f'<p class="meta">{vieja}</p>', f'<p class="meta">{FECHA}</p>')
    s = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{HOY}"', s)
    return s

# ---------- Guía de Navidad ----------
P = "web/blog/navidad-disney-world/index.html"
s = leer(P)
T_VIEJO = "Navidad en Disney World 2026: desfiles, fuegos y fechas"
T_NUEVO = "Navidad y Año Nuevo en Disney 2026: fuegos y fechas"
D_VIEJA = "Fiestas, desfiles, fuegos y adornos de Navidad 2026 en Disney World y Universal, con fechas, y qué semanas de diciembre tienen menos gente."
D_NUEVA = "Los fuegos de Año Nuevo con horario en cada parque, las fiestas de Navidad 2026 en Disney World y Universal y qué semanas de diciembre tienen menos gente."
s = rep(s, T_VIEJO, T_NUEVO, 0)
s = rep(s, D_VIEJA, D_NUEVA, 0)
s = fecha(s, "Actualizado el 7 de diciembre de 2026")

s = rep(s, "<p>Acá va lo que hay en cada parque estas fiestas, con fechas, y cómo elegir la semana.</p>",
        "<p>Acá va lo que hay en cada parque estas fiestas, con fechas, cómo elegir la semana y, para quienes reciben el año en Orlando, "
        "<a href=\"#ano-nuevo-en-los-parques\">los fuegos de Año Nuevo con su horario</a>.</p>")

def tabla(cab, filas):
    t = "<table tabindex=\"0\"><thead><tr>" + "".join(f"<th scope=\"col\">{c}</th>" for c in cab) + "</tr></thead><tbody>"
    for f in filas:
        t += "<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>"
    return t + "</tbody></table>"

SEC = ('<h2 id="ano-nuevo-en-los-parques">Año Nuevo en los parques: fuegos y horarios</h2>\n'
 "<p>Recibir el año en Disney o en Universal es de esas noches que la familia no se olvida, y también de las más llenas del año. "
 "<strong>El 31 de diciembre de 2026 hay fuegos a la medianoche en tres parques de Disney y cuenta regresiva en los tres de Universal.</strong> "
 "Esto es lo que hay en cada uno:</p>\n"
 + tabla(["Parque", "Qué hay la noche del 31", "Hora"], [
    ["Magic Kingdom", "Fantasy in the Sky, los fuegos de Año Nuevo. Se repiten igual el 30.", "6:30 p. m. y 11:50 p. m."],
    ["EPCOT", "Luminous The Symphony of Us, los fuegos de siempre, más temprano", "6:30 p. m."],
    ["EPCOT", "Cheers to the New Year: A Sparkling Celebration, la cuenta regresiva con fuegos", "11:54 p. m."],
    ["Hollywood Studios", "Fuegos de la cuenta regresiva de Año Nuevo", "11:57 p. m."],
    ["Animal Kingdom", "Cierra a la tarde y no tiene fuegos", "—"],
    ["Universal Studios", "CineSational con un momento especial de Año Nuevo y cuenta regresiva con fuegos", "Medianoche"],
    ["Islands of Adventure", "Fiesta con DJ y cuenta regresiva propia", "Medianoche"],
    ["Epic Universe", "Cuenta regresiva con fuegos, fuentes y luces en la Cosmos Fountain de Celestial Park", "Medianoche"],
 ])
 + "<p>Nuestras recomendaciones para esa noche:</p>\n<ol>\n"
 "<li><strong>Con chicos chicos, los fuegos de las 6:30 p. m. en Magic Kingdom.</strong> Es el mismo show que a la medianoche, con menos gente y sin chicos dormidos en brazos a la una de la mañana.</li>\n"
 "<li><strong>El 30 es la jugada.</strong> Magic Kingdom repite Fantasy in the Sky las dos noches, y el 30 suele estar algo menos lleno que el 31.</li>\n"
 "<li><strong>Un solo parque para la noche, y temprano.</strong> En noches así, Magic Kingdom puede cerrar la entrada por tramos cuando se llena: los que llegan tarde se quedan afuera.</li>\n"
 "<li><strong>Planeen la vuelta.</strong> Después de la medianoche hay filas largas en buses, monorriel, estacionamientos y Uber. En Universal, el estacionamiento puede llenarse temprano esa noche.</li>\n"
 "</ol>\n"
 "<p>Si viajan en esas fechas, miren <a href=\"/blog/cuando-hay-menos-gente-disney/\">el semáforo de multitudes</a>: los primeros días de enero siguen muy llenos.</p>\n")
ANCLA = '<h2 id="nuestros-consejos-para-diciembre">'
s = rep(s, ANCLA, SEC + ANCLA)
s = rep(s, '<li><a href="#nuestros-consejos-para-diciembre">',
        '<li><a href="#ano-nuevo-en-los-parques">Año Nuevo en los parques</a></li><li><a href="#nuestros-consejos-para-diciembre">')

FAQ_NUEVAS = [
 ("¿Hay fuegos de Año Nuevo en Disney World?",
  "Sí. El 31 de diciembre de 2026 hay fuegos en Magic Kingdom (11:50 p. m., y una función más temprano, a las 6:30 p. m.), en EPCOT (11:54 p. m.) y en Hollywood Studios (11:57 p. m.). Animal Kingdom cierra a la tarde. Magic Kingdom repite los fuegos el 30."),
 ("¿Qué hay en Universal Orlando la noche de Año Nuevo?",
  "Cuenta regresiva a la medianoche en Universal Studios, Islands of Adventure y Epic Universe, con fuegos en Universal Studios y en Epic Universe, DJ y animación en los tres parques."),
]
def slug(t):
    import unicodedata
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return ("pf-" + re.sub(r"[^a-z0-9]+", "-", t).strip("-"))[:55]
vis = "".join(f'<h3 id="{slug(q)}">{q}</h3>\n<p>{a}</p>\n' for q, a in FAQ_NUEVAS)
s = rep(s, '<hr />\n<p class="fuentes">', vis + '<hr />\n<p class="fuentes">')
m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "FAQPage".*?)(</script>)', s)
fq = json.loads(m.group(2))
for q, a in FAQ_NUEVAS:
    fq["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
s = s[:m.start(2)] + json.dumps(fq, ensure_ascii=False) + s[m.end(2):]
s = rep(s, 'Universal</a>, entre otras)', 'Universal</a>, entre otras, y los horarios de fuegos que publicó cada parque para Año Nuevo)')
escribir(P, s)

# ---------- Guías de parque ----------
P = "web/blog/mejores-atracciones-magic-kingdom/index.html"
s = fecha(leer(P), "Actualizado el 18 de diciembre de 2026")
s = rep(s, "abiertos a todos los que entren al parque (lo contamos en nuestra <a href=\"/blog/navidad-disney-world/\">guía de Navidad en Disney World</a>). Vuelven el 1 de enero.</p>",
        "abiertos a todos los que entren al parque (lo contamos en nuestra <a href=\"/blog/navidad-disney-world/\">guía de Navidad en Disney World</a>). Vuelven el 1 de enero.</p>\n"
        "<p><strong>Año Nuevo en Magic Kingdom:</strong> el 30 y el 31 de diciembre el parque queda abierto hasta tarde y tiene dos funciones de Fantasy in the Sky, los fuegos de Año Nuevo: a las 6:30 p. m. y a las 11:50 p. m. Con chicos chicos, la de las 6:30 es el mismo show con mucha menos gente. Esas noches el parque puede cerrar la entrada por tramos cuando se llena: lleguen temprano.</p>")
escribir(P, s)

P = "web/blog/mejores-atracciones-epcot/index.html"
s = fecha(leer(P), "Actualizado el 18 de diciembre de 2026")
s = rep(s, "<p><strong>En Navidad, EPCOT cambia:</strong> miren <a href=\"/blog/navidad-disney-world/\">qué hay en el festival de las fiestas y en los otros parques</a>.</p>",
        "<p><strong>En Navidad, EPCOT cambia:</strong> miren <a href=\"/blog/navidad-disney-world/\">qué hay en el festival de las fiestas y en los otros parques</a>. "
        "<strong>El 31 de diciembre</strong> el parque queda abierto pasada la medianoche y tiene dos funciones de fuegos: Luminous a las 6:30 p. m. y la cuenta regresiva de Año Nuevo, Cheers to the New Year, a las 11:54 p. m.</p>")
escribir(P, s)

P = "web/blog/mejores-atracciones-hollywood-studios/index.html"
s = fecha(leer(P), "Actualizado el 18 de diciembre de 2026")
s = rep(s, "<p><strong>¿Algo cerrado?</strong> Las 10 de esta lista están funcionando. Se está construyendo",
        "<p><strong>Año Nuevo:</strong> el 31 de diciembre el parque queda abierto hasta la medianoche y despide el año con fuegos a las 11:57 p. m.</p>\n"
        "<p><strong>¿Algo cerrado?</strong> Las 10 de esta lista están funcionando. Se está construyendo")
escribir(P, s)

P = "web/blog/mejores-atracciones-animal-kingdom/index.html"
s = fecha(leer(P), "Actualizado el 18 de diciembre de 2026")
s = rep(s, "<p><strong>¿Algo cerrado?</strong> Las 10 de esta lista están funcionando. Lo que cambia",
        "<p><strong>Año Nuevo:</strong> el 31 de diciembre Animal Kingdom cierra a la tarde y no tiene fuegos. Es un buen parque para la mañana de ese día; para la noche, elijan Magic Kingdom, EPCOT o Hollywood Studios.</p>\n"
        "<p><strong>¿Algo cerrado?</strong> Las 10 de esta lista están funcionando. Lo que cambia")
escribir(P, s)

# ---------- Sitemap y tarjeta ----------
P = "web/sitemap.xml"
s = leer(P)
for slug_ in ["navidad-disney-world", "mejores-atracciones-magic-kingdom", "mejores-atracciones-epcot",
              "mejores-atracciones-hollywood-studios", "mejores-atracciones-animal-kingdom"]:
    s, n = re.subn(rf'(<loc>https://habiaunavezorlando.com/blog/{slug_}/</loc><lastmod>)[0-9-]+', rf'\g<1>{HOY}', s)
    assert n == 1, slug_
escribir(P, s)
P = "web/blog/index.html"
s = leer(P)
s = rep(s, "Qué hay en cada parque estas fiestas, con fechas, y qué semanas de diciembre conviene elegir.",
        "Qué hay en cada parque estas fiestas, los fuegos de Año Nuevo con su horario y qué semanas de diciembre conviene elegir.")
escribir(P, s)
print("OK")
