"""28 dic 2026, datos del lunes (Ana): Space Mountain pasa al Grupo 2 del Multi Pass desde el 11 ene 2027
(Disney Tourist Blog, BlogMickey, Inside the Magic) y no tiene fila individual (solo una prueba de unas horas en
enero de 2026: BlogMickey, WDWNT). Cierres de enero ya al día en la guía de cerradas 2027.
Uso: python3 scripts/datos_28dic.py"""
import pathlib, re
P = pathlib.Path(__file__).resolve().parent.parent / "web/blog/popeye-bilge-rat-barges/index.html"
s = P.read_text(encoding="utf-8")
s = s.replace("Ripsaw Falls, que figuraba cerrado del 4 al 8 de enero, pasó a cerrar del 17 al 21 de febrero.", "Ripsaw Falls cierra del 17 al 21 de febrero.")
P.write_text(s, encoding="utf-8")
N = P.parents[1] / "../../scripts/notas/popeye-bilge-rat-barges.html"
n = N.resolve().read_text(encoding="utf-8").replace("Ripsaw Falls, que figuraba cerrado del 4 al 8 de enero, pasó a cerrar del 17 al 21 de febrero.", "Ripsaw Falls cierra del 17 al 21 de febrero.")
N.resolve().write_text(n, encoding="utf-8")
M = P.parents[1] / "mejores-atracciones-magic-kingdom/index.html"
s = M.read_text(encoding="utf-8")
v1 = '<li><strong>Lightning Lane:</strong> Multi Pass Grupo 1</li>\n</ul>\n<p><strong>El truco:</strong> por la mañana hay menos espera. Está probando fila individual (Single Rider) solo "a veces": no cuenten con ella.</p>'
assert s.count(v1) == 1
s = s.replace(v1, '<li><strong>Lightning Lane:</strong> Multi Pass Grupo 1 hasta el 10 de enero de 2027; desde el 11, Grupo 2</li>\n</ul>\n<p><strong>El truco:</strong> por la mañana hay menos espera. No tiene fila individual. Desde el 11 de enero, al pasar al Grupo 2, ya no compite con Peter Pan\'s Flight, Big Thunder, Jungle Cruise ni Tiana\'s: se puede reservar junto con una del Grupo 1. Más detalles en <a href="/blog/space-mountain-disney/">nuestra guía de Space Mountain</a>.</p>')
s = re.sub(r'"dateModified": "[^"]+"', '"dateModified": "2026-12-28"', s, count=1)
s = re.sub(r'<p class="meta">Actualizado el [^<]+</p>', '<p class="meta">Actualizado el 28 de diciembre de 2026</p>', s, count=1)
M.write_text(s, encoding="utf-8")
sm = P.parents[2] / "sitemap.xml"; t = sm.read_text()
t = re.sub(r"(<loc>https://habiaunavezorlando.com/blog/mejores-atracciones-magic-kingdom/</loc><lastmod>)[^<]+", r"\g<1>2026-12-28", t)
sm.write_text(t); print("ok")
