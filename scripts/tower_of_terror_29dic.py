#!/usr/bin/env python3
"""29 dic 2026: guía de Tower of Terror (Hollywood Studios) ampliada.
Search Console, 28 días al 26 dic: «ascensor del terror disney», «elevador del terror disney», «torre del terror
disney», «tower of terror», «cuánto mide», todas en el puesto 10 a 11 y 0 clics (96 impresiones en 28 días).
Datos de Ana (29 dic): tabla oficial de alturas de Disney (102 cm); página oficial de fotos (foto en la caída,
Memory Maker, Multi Pass); TouringPlans (199 pies por la luz de la FAA, caída de 130 pies, 39 mph, 15 min de
experiencia, caídas al azar desde dic 2002, vista al parque, Rider Switch, objetos sueltos); AllEars, Mental Floss y
Disney Food Blog (tirado hacia abajo más rápido que la gravedad, al menos una caída completa por viaje, salida antes
de subir, cámara); Mickey Visit, AllEars y Mousehacking (unos 4 min de viaje); Undercover Tourist y WDWNT (Multi
Pass grupo 2; grupo 1: Slinky, Runaway Railway, Smugglers Run, Rock 'n' Roller Coaster); Theme Park Shark (esperas
por hora, miércoles 9 am unos 17 min); Disney Tourist Blog, WDWNT y BlogMickey (sin cierres ene–mar 2027); Inside
the Magic (fachada renovada en 2026 sin cerrar); Disney Food Blog y WDWNT (Jollywood Nights 3 y 5 ene);
TouringPlans y Yesterland (California 2004–2017, París sin quinta dimensión).
El cuerpo y las preguntas salen de scripts/notas/tower-of-terror-disney.{html,json}.
Uso: python3 scripts/tower_of_terror_29dic.py
"""
import json, re, html, pathlib, unicodedata

BASE = pathlib.Path(__file__).resolve().parent
RAIZ = BASE.parent / "web"
URL = "https://habiaunavezorlando.com/blog/tower-of-terror-disney/"
P = RAIZ / "blog/tower-of-terror-disney/index.html"
s = P.read_text(encoding="utf-8")
nota = json.loads((BASE / "notas/tower-of-terror-disney.json").read_text(encoding="utf-8"))
cuerpo = (BASE / "notas/tower-of-terror-disney.html").read_text(encoding="utf-8").strip()

TIT, H1, DESC = nota["titulo_seo"], nota["h1"], nota["descripcion"]
HOY, HOY_TXT = "2026-12-29", "29 de diciembre de 2026"
assert len(TIT) <= 60 and "Torre del Terror" in TIT, len(TIT)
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
TIT_VIEJO = "Tower of Terror, el ascensor del terror: ¿asusta? Altura"
H1_VIEJO = "Tower of Terror en Hollywood Studios: altura mínima, cuánto asusta y cómo evitar la fila"
DESC_VIEJA = ("Un ascensor que cae 13 pisos en un orden distinto cada vez. Pide 102 cm: para quién es, "
              "cuánto asusta de verdad y cómo esquivar la fila con el Multi Pass.")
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
    corto = {"cuanto-mide-y-cuanto-cae-la-torre-del-terror": "¿Cuánto mide y cuánto cae?",
             "cuando-ir-para-hacer-menos-fila": "Cuándo ir",
             "esta-abierta-cierres-y-novedades": "Cierres y novedades",
             "es-igual-a-la-de-disneyland-y-paris": "Disneyland y París"}.get(i, re.sub(r"<[^>]+>", "", texto))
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
