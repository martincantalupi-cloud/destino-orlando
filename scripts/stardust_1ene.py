#!/usr/bin/env python3
"""1 ene 2027: guía de Stardust Racers (Epic Universe) ampliada.
Search Console, 28 días al 29 dic: «stardust racers» puesto 11,8, «cuanto dura stardust racers» 9,5,
«stardust racers cual es mas fuerte» 7,5, 0 clics. Suma duración, lado verde o amarillo, comparación con otras
montañas rusas, esperas, casilleros, accesibilidad y cierres.
El cuerpo y las preguntas salen de scripts/notas/stardust-racers.{html,json}.
Uso: python3 scripts/stardust_1ene.py
"""
import json, re, html, pathlib, unicodedata

BASE = pathlib.Path(__file__).resolve().parent
RAIZ = BASE.parent / "web"
URL = "https://habiaunavezorlando.com/blog/stardust-racers/"
P = RAIZ / "blog/stardust-racers/index.html"
s = P.read_text(encoding="utf-8")
nota = json.loads((BASE / "notas/stardust-racers.json").read_text(encoding="utf-8"))
cuerpo = (BASE / "notas/stardust-racers.html").read_text(encoding="utf-8").strip()

TIT, H1, DESC = nota["titulo_seo"], nota["h1"], nota["descripcion"]
HOY, HOY_TXT = "2027-01-01", "1 de enero de 2027"
assert len(TIT) <= 60 and "Stardust" in TIT, len(TIT)
assert 140 <= len(DESC) <= 155, len(DESC)

def rep(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

def slug(t):
    t = unicodedata.normalize("NFKD", html.unescape(re.sub(r"<[^>]+>", "", t)))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def attr(t):
    return html.escape(t, quote=True)

# Cabecera
TIT_VIEJO = "Stardust Racers: dos montañas rusas que corren juntas"
H1_VIEJO = "Stardust Racers en Epic Universe: altura mínima, qué tan fuerte es y cómo ir"
DESC_VIEJA = ("Stardust Racers pide 122 cm: dos montañas rusas que corren a la par, con lanzamiento e inversión. "
              "Para quién es, casilleros, Express y fila individual.")
rep(f"<title>{TIT_VIEJO}</title>", f"<title>{TIT}</title>")
rep(f'<meta property="og:title" content="{TIT_VIEJO}">', f'<meta property="og:title" content="{attr(TIT)}">')
rep(f'<meta name="description" content="{DESC_VIEJA}">', f'<meta name="description" content="{attr(DESC)}">')
rep(f'<meta property="og:description" content="{DESC_VIEJA}">', f'<meta property="og:description" content="{attr(DESC)}">')
rep(f"<h1>{H1_VIEJO}</h1>", f"<h1>{H1}</h1>")
rep('<p class="meta">Actualizado el 13 de diciembre de 2026</p>', f'<p class="meta">Actualizado el {HOY_TXT}</p>')

# Cuerpo: de la fecha al CTA (incluye preguntas frecuentes y cierre)
ini = s.index(f'<p class="meta">Actualizado el {HOY_TXT}</p>') + len(f'<p class="meta">Actualizado el {HOY_TXT}</p>')
fin = s.index('<div class="cta">')
assert s[ini:fin].count('<h2 id="preguntas-frecuentes">') == 1

indice = []
def con_id(m):
    texto = m.group(1)
    i = slug(texto)
    corto = {"cuanto-dura": "¿Cuánto dura?", "cual-es-mas-fuerte-el-lado-verde-o-el-amarillo": "Verde o amarillo",
             "es-mas-fuerte-que-otras-montanas-rusas": "Comparada con otras", "para-quien-es": "¿Para quién es?"}.get(i, re.sub(r"<[^>]+>", "", texto))
    indice.append((i, corto))
    return f'<h2 id="{i}">{texto}</h2>'
cuerpo_ids = re.sub(r"<h2>(.*?)</h2>", con_id, cuerpo)
assert "{{" not in cuerpo_ids
assert len(indice) == len(set(i for i, _ in indice))

preg = nota["preguntas"]
assert 5 <= len(preg) <= 6
faq_html = '<h2 id="preguntas-frecuentes">Preguntas frecuentes</h2>\n' + "".join(
    f'<h3 id="pf-{slug(q)}">{q}</h3>\n<p>{a}</p>\n' for q, a in preg)
nuevo = ("" + cuerpo_ids + faq_html + "<hr />\n"
         f'<p class="fuentes"><em>{nota["cierre"]}</em></p>\n')
s = s[:ini] + nuevo + s[fin:]

# JSON-LD: Article, BreadcrumbList y FAQPage
def ld(tipo):
    m = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "' + tipo + r'".*?)</script>', s)
    assert m, tipo
    return m.group(1), json.loads(m.group(1))

viejo, art = ld("Article")
assert art["dateModified"] == "2026-12-13"
art.update(headline=H1, description=DESC, dateModified=HOY)
s = s.replace(viejo, json.dumps(art, ensure_ascii=False))

viejo, bc = ld("BreadcrumbList")
assert bc["itemListElement"][2]["item"] == URL
bc["itemListElement"][2]["name"] = H1
s = s.replace(viejo, json.dumps(bc, ensure_ascii=False))

viejo, faq = ld("FAQPage")
faq["mainEntity"] = [{"@type": "Question", "name": q,
                      "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}}
                     for q, a in preg]
s = s.replace(viejo, json.dumps(faq, ensure_ascii=False))

# Índice lateral «En esta guía»
m = re.search(r'(<nav class="lat-caja lat-indice" aria-label="En esta guía"><h2>En esta guía</h2><ol>)(.*?)(</ol></nav>)', s)
assert m
items = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in indice + [("preguntas-frecuentes", "Preguntas frecuentes")])
s = s[:m.start(2)] + items + s[m.end(2):]

# Controles finales
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S):
    json.loads(b)
for i, _ in indice:
    assert s.count(f'id="{i}"') == 1, i
assert s.count("<h1>") == 1
P.write_text(s, encoding="utf-8")

# Tarjeta en /blog/ y lista JSON-LD del índice
B = RAIZ / "blog/index.html"; t = B.read_text(encoding="utf-8")
c = t.count(H1_VIEJO); assert c >= 2, c
t = t.replace(H1_VIEJO, H1)
m = re.search(r'(<a href="/blog/stardust-racers/">.*?</a><p>)(.*?)(</p>)', t); assert m
t = t[:m.start(2)] + nota["bajada_tarjeta"] + t[m.end(2):]
B.write_text(t, encoding="utf-8")

# Sitemap
sm = RAIZ / "sitemap.xml"
t = sm.read_text(encoding="utf-8")
v = f"<loc>{URL}</loc><lastmod>2026-12-13</lastmod>"
assert t.count(v) == 1
sm.write_text(t.replace(v, v.replace("2026-12-13", HOY)), encoding="utf-8")
print("ok:", len(indice), "secciones,", len(preg), "preguntas")
