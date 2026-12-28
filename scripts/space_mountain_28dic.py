#!/usr/bin/env python3
"""28 dic 2026: guía de Space Mountain (Magic Kingdom) ampliada.
Search Console, 28 días: «space mountain» 35 impresiones en el puesto 11,6; «cuanto dura space
mountain» 7,7; «altura minima space mountain» 10; también «space mountain es fuerte» y
«space mountain orlando».
Datos de Ana: página oficial de Disney (112 cm, montaña rusa a oscuras); WDWInfo (2 min 30 s,
28,7 mph, menores de 7 con un adulto, espalda y cuello); The Mouse For Less (2 min 35 s, 27 mph,
asientos en fila de a uno, sin Single Rider, Baby Swap); Undercover Tourist (28 mph, casi 3 min,
3 asientos por carrito, sin asientos lado a lado, fila normal si marca 30 min o menos); AllEars
(dos minutos y medio, 28 mph, cohetes de 6 en fila de a uno, Rider Switch); TouringPlans (más
movida que Big Thunder, Rider Switch); Theme Park Shark (esperas por hora del lunes, martes el
día más tranquilo, sábado el más cargado, 7 min los miércoles a las 8, 85 % abierta, 1,4 pausas
por día); Disney Tourist Blog, BlogMickey e Inside the Magic (pasa al segundo grupo del Multi
Pass el 11 ene 2027; primer grupo: Big Thunder, Jungle Cruise, Peter Pan, Tiana's; Pirates
cierra el 11 ene); BlogMickey y WDWNT (prueba de Single Rider del 27 ene 2026, unas horas);
BlogMickey (calendario de cierres: Space Mountain sin cierre; Skyliner 24 al 30 ene 2027);
Inside the Magic (renovación de 2027 sin confirmar por Disney); WDWInfo y Disney Food Blog
(teléfonos y objetos sueltos); TouringPlans y Disney Food Blog (Disneyland: 40 pulgadas,
asientos de a dos, parlantes en el carrito, menos brusca).
El cuerpo y las preguntas salen de scripts/notas/space-mountain-disney.{html,json}.
Uso: python3 scripts/space_mountain_28dic.py
"""
import json, re, html, pathlib, unicodedata

BASE = pathlib.Path(__file__).resolve().parent
RAIZ = BASE.parent / "web"
URL = "https://habiaunavezorlando.com/blog/space-mountain-disney/"
P = RAIZ / "blog/space-mountain-disney/index.html"
s = P.read_text(encoding="utf-8")
nota = json.loads((BASE / "notas/space-mountain-disney.json").read_text(encoding="utf-8"))
cuerpo = (BASE / "notas/space-mountain-disney.html").read_text(encoding="utf-8").strip()

TIT, H1, DESC = nota["titulo_seo"], nota["h1"], nota["descripcion"]
HOY, HOY_TXT = "2026-12-28", "28 de diciembre de 2026"
assert len(TIT) <= 60 and "Space Mountain" in TIT, len(TIT)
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
TIT_VIEJO = "Space Mountain: cuánto dura, altura y cuánto asusta"
H1_VIEJO = "Space Mountain en Magic Kingdom: altura, cuánto asusta y cuándo ir"
DESC_VIEJA = ("Una montaña rusa totalmente a oscuras que pide 112 cm. Qué se siente, para quién es, "
              "cuándo hay menos fila y cómo usar el Multi Pass.")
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
    corto = {"cuanto-dura-space-mountain": "¿Cuánto dura?",
             "que-tan-fuerte-es-space-mountain": "¿Qué tan fuerte es?"}.get(i, re.sub(r"<[^>]+>", "", texto))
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

# Sitemap
sm = RAIZ / "sitemap.xml"
t = sm.read_text(encoding="utf-8")
v = f"<loc>{URL}</loc><lastmod>2026-12-13</lastmod>"
assert t.count(v) == 1
sm.write_text(t.replace(v, v.replace("2026-12-13", HOY)), encoding="utf-8")
print("ok:", len(indice), "secciones,", len(preg), "preguntas")
