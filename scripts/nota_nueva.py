#!/usr/bin/env python3
"""Arma una nota nueva del blog a partir de una ficha (scripts/notas/<slug>.json) y su cuerpo (scripts/notas/<slug>.html).
Hace: página con lateral, JSON-LD (Article + migas + FAQPage si hay preguntas), tarjeta primera en /blog/, sitemap y enlaces desde notas relacionadas.
Uso: python3 scripts/nota_nueva.py <slug>   (desde la raíz del repo)
En el cuerpo, una foto se pone con una línea {{foto archivo.jpg | texto alternativo}}."""
import re, json, html, os, sys, datetime, unicodedata
SLUG = sys.argv[1]
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ficha = json.load(open(f"{RAIZ}/scripts/notas/{SLUG}.json", encoding="utf-8"))
cuerpo = open(f"{RAIZ}/scripts/notas/{SLUG}.html", encoding="utf-8").read()
os.chdir(f"{RAIZ}/web")
HOY = datetime.date.today()
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
B = "https://habiaunavezorlando.com"; URL = f"{B}/blog/{SLUG}/"
TIT, H1, DESC, HERO = ficha["titulo_seo"], ficha["h1"], ficha["descripcion"], ficha["hero"]
meta = {v["archivo"]: v for v in json.load(open(f"{RAIZ}/scripts/fotos-commons.json")).values() if not v.get("falta")}
def cap(a):
    m = meta[a]; lic = html.escape(m["licencia"] or "Dominio público")
    l = f'<a href="{html.escape(m["licencia_url"])}" rel="noopener" target="_blank">{lic}</a>' if m["licencia_url"] else lic
    return f'<figcaption>Foto: {html.escape(m["autor"])} · {l} · <a href="{html.escape(m["pagina"])}" rel="noopener" target="_blank">vía Wikimedia Commons</a></figcaption>'
def fig(m):
    a, alt = m.group(1).strip(), m.group(2).strip()
    return f'<figure class="foto"><img src="/fotos/commons/{a}" alt="{html.escape(alt)}" loading="lazy" decoding="async">{cap(a)}</figure>'
cuerpo = re.sub(r"\{\{foto ([^|]+)\|([^}]+)\}\}", fig, cuerpo)
def slugify(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60]
h2s = []
def pid(m):
    i = slugify(html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))); h2s.append((i, m.group(1))); return f'<h2 id="{i}">{m.group(1)}</h2>'
cuerpo = re.sub(r"<h2>(.*?)</h2>", pid, cuerpo)
qs = ficha.get("preguntas", [])
if qs:
    def pf(t): return "pf-" + slugify(t)[:50]
    cuerpo += '<h2 id="preguntas-frecuentes">Preguntas frecuentes</h2>\n' + "".join(f'<h3 id="{pf(q)}">{q}</h3>\n<p>{a}</p>\n' for q, a in qs)
    h2s.append(("preguntas-frecuentes", "Preguntas frecuentes"))
cuerpo += f'<hr />\n<p class="fuentes"><em>{ficha["cierre"]}</em></p>\n'
fecha = f'<p class="meta">Actualizado el {HOY.day} de {MESES[HOY.month-1]} de {HOY.year}</p>'
hero = f'<h1>{H1}</h1><figure class="foto hero"><img src="/fotos/commons/{HERO}" alt="{html.escape(ficha["hero_alt"])}" decoding="async">{cap(HERO)}</figure>{fecha}'
s = open("blog/fechas-mas-baratas-disney-2027/index.html", encoding="utf-8").read()
s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(TIT)}</title>", s, count=1)
for a, b in [(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(DESC)}">'),
             (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">'),
             (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(TIT)}">'),
             (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(DESC)}">'),
             (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">'),
             (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{B}/fotos/commons/{HERO}">')]:
    s, n = re.subn(a, b.replace("\\", "\\\\"), s, count=1); assert n == 1, a
for a, b in [(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{html.escape(TIT)}">'),
             (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{html.escape(DESC)}">'),
             (r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{B}/fotos/commons/{HERO}">')]:
    s = re.sub(a, b.replace("\\", "\\\\"), s, count=1)
# fuera todos los JSON-LD de la nota modelo; van los de esta nota
s = re.sub(r'<script type="application/ld\+json">.*?</script>', "", s, flags=re.S)
art = {"@context": "https://schema.org", "@type": "Article", "headline": H1, "description": DESC, "inLanguage": "es", "mainEntityOfPage": URL,
       "publisher": {"@type": "Organization", "name": "Había una vez Orlando", "url": B}, "author": {"@type": "Organization", "name": "Había una vez Orlando"},
       "datePublished": str(HOY), "dateModified": str(HOY), "image": f"{B}/fotos/commons/{HERO}", "url": URL}
mig = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Guías", "item": B + "/blog/"},
    {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]}
lds = [art, mig] + ([{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}] if qs else [])
s = s.replace("</head>", "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" for x in lds) + "</head>", 1)
ini = s.index('<div class="cuerpo">') + len('<div class="cuerpo">'); fin = s.index('<aside class="lateral"')
s = s[:ini] + hero + cuerpo + '<div class="cta"><p>Muy pronto, su plan día por día, gratis y en español. <a href="/#empezar">Anótense y les avisamos ✨</a></p><a class="btn" href="/#empezar">Empezar mi plan ✨</a></div>' + "</div>" + s[fin:]
ind = "".join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in h2s)
s = re.sub(r'(<nav class="lat-caja lat-indice"[^>]*><h2>En esta guía</h2><ol>).*?(</ol>)', lambda m: m.group(1) + ind + m.group(2), s, count=1, flags=re.S)
idx = open("blog/index.html", encoding="utf-8").read()
tarj = {u: (img, t) for u, img, t in re.findall(r'<li class="card"><a href="(/blog/[^"]+/)"><img src="([^"]+)"[^>]*><span class="card-t">([^<]+)</span>', idx)}
rel = ficha["relacionadas"]
guias = "".join(f'<li><a href="{u}"><img src="{tarj[u][0]}" alt="" loading="lazy" decoding="async" width="72" height="54"><span>{tarj[u][1]}</span></a></li>' for u in rel)
s = re.sub(r'(<div class="lat-caja lat-guias"><h2>Sigan leyendo</h2><ul>).*?(</ul>)', lambda m: m.group(1) + guias + m.group(2), s, count=1, flags=re.S)
os.makedirs(f"blog/{SLUG}", exist_ok=True)
open(f"blog/{SLUG}/index.html", "w", encoding="utf-8").write(s)
card = f'<li class="card"><a href="/blog/{SLUG}/"><img src="/fotos/commons/{HERO}" alt="" loading="lazy" decoding="async" width="640" height="400"><span class="card-t">{H1}</span></a><p>{ficha["bajada_tarjeta"]}</p></li>'
if f"/blog/{SLUG}/" not in idx:
    idx = idx.replace('<ul class="lista">', '<ul class="lista">' + card, 1)
    def il(m):
        d = json.loads(m.group(1))
        if d.get("@type") == "CollectionPage":
            l = d["mainEntity"]["itemListElement"]; l.insert(0, {"@type": "ListItem", "position": 1, "url": URL, "name": H1})
            for k, x in enumerate(l): x["position"] = k + 1
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
    idx = re.sub(r'<script type="application/ld\+json">(.*?)</script>', il, idx, flags=re.S)
    open("blog/index.html", "w", encoding="utf-8").write(idx)
sm = open("sitemap.xml").read()
if URL not in sm:
    sm = sm.replace("</urlset>", f"  <url><loc>{URL}</loc><lastmod>{HOY}</lastmod></url>\n</urlset>")
sm = re.sub(r"(<loc>https://habiaunavezorlando.com/blog/</loc><lastmod>)[^<]+", rf"\g<1>{HOY}", sm)
open("sitemap.xml", "w").write(sm)
for u, texto in ficha.get("enlazar_desde", {}).items():
    f = u.strip("/") + "/index.html"; t = open(f, encoding="utf-8").read()
    if f"/blog/{SLUG}/" in t: continue
    t = t.replace('</div><aside class="lateral"', f"<p>{texto}</p>" + '</div><aside class="lateral"', 1)
    open(f, "w", encoding="utf-8").write(t)
print("ok", SLUG, len(h2s), "secciones", len(qs), "preguntas")
