"""Guías de parque para subir de puesto en Google (18 dic 2026, Nico con Ana y Bruno; pedido de Martín).
Search Console (28 días al 15 dic): "mejores atracciones de universal studios" puesto 38-50, "island of adventure" 38-57,
"atracciones animal kingdom" 44-59, "magic kingdom atracciones" 35-48. Lo que se hace, todo dentro de las reglas de Google:
1) Las palabras con las que buscan las familias, dichas con naturalidad: "Universal Studios Orlando" (no solo "Florida"),
   "Island of Adventure" / "Isla de la Aventura", "juegos".
2) Respuesta directa arriba: las 10, en orden, en una lista (lo que Google suele mostrar como fragmento destacado).
3) Datos al día (Ana): Horror Make-Up Show volvió el 11 dic 2026 como "Universal Horror Make-Up Show featuring Blumhouse"
   (BlogMickey). Jurassic Park River Adventure reabre el 27 ene 2027 (Inside Universal, BlogMickey, WDWMagic: dato ya en la guía).
4) Bruno: alturas en cm redondeadas hacia arriba como en la tabla oficial de alturas y en las calculadoras (34" = 87 cm, 36" = 92 cm);
   las guías de parque decían 86 y 91.
Uso: python3 scripts/seo_parques.py web   (desde la raíz del repo)"""
import re, os, sys, datetime, html
os.chdir(sys.argv[1])
HOY = datetime.date.today()
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
FECHA = f"Actualizado el {HOY.day} de {MESES[HOY.month-1]} de {HOY.year}"

def leer(p): return open(p, encoding="utf-8").read()
def escribir(p, s): open(p, "w", encoding="utf-8").write(s)

def lista_top(s, intro):
    """Lista numerada de las 10 (de los h2/h3 "N. Nombre"), con enlace a cada sección, justo antes de la primera sección."""
    a = s.index('<div class="cuerpo">'); b = s.index('<aside')
    cuerpo = s[a:b]
    if 'class="top10"' in cuerpo: return s
    items = []
    def poner_id(m):
        tag, attrs, num, nombre = m.group(1), m.group(2), m.group(3), m.group(4)
        idm = re.search(r'id="([^"]+)"', attrs)
        if idm: i = idm.group(1)
        else:
            i = "top-" + num
            attrs = attrs + f' id="{i}"'
        items.append((i, nombre))
        return f"<{tag}{attrs}>{num}. {nombre}</{tag}>"
    cuerpo2 = re.sub(r'<(h[23])([^>]*)>(\d{1,2})\. (.*?)</\1>', poner_id, cuerpo)
    if len(items) < 8: return s
    lis = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", n)}</a></li>' for i, n in items[:10])
    bloque = f'<p><strong>{intro}</strong></p>\n<ol class="top10">{lis}</ol>\n'
    pos = cuerpo2.index("<h2")
    cuerpo2 = cuerpo2[:pos] + bloque + cuerpo2[pos:]
    return s[:a] + cuerpo2 + s[b:]

def fecha(s):
    s = re.sub(r'<p class="meta">Actualizado el [^<]*</p>', f'<p class="meta">{FECHA}</p>', s, count=1)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{HOY.isoformat()}"', s, count=1)
    return s

CAMBIOS = {
 "blog/mejores-atracciones-universal-studios-florida/index.html": [
  ("<h1>Las mejores atracciones de Universal Studios Florida (y dónde comer)</h1>",
   "<h1>Las mejores atracciones de Universal Studios Orlando (y dónde comer)</h1>"),
  ("Había una vez una familia que entró a Universal Studios Florida sin plan",
   "Había una vez una familia que entró a Universal Studios Orlando sin plan"),
  ("<p>Aquí tienen las 10 atracciones que más valen la pena, con la altura, qué tan intensas son y un truco para cada una. Al final, dónde comer y qué hacer con los más chiquitos.</p>",
   "<p>Aquí tienen las 10 atracciones de Universal Studios Orlando que más valen la pena (los «juegos», como les dicen los chicos), con la altura, qué tan intensas son y un truco para cada una. Al final, dónde comer y qué hacer con los más chiquitos. Es el parque de al lado de <a href=\"/blog/mejores-atracciones-islands-of-adventure/\">Islands of Adventure</a>; el más nuevo, <a href=\"/blog/mejores-atracciones-epic-universe/\">Epic Universe</a>, tiene su propia guía.</p>"),
  ('(pulgadas × 2,54, redondeado)', '(pulgadas × 2,54, redondeado hacia arriba para que no haya sorpresas en la puerta)'),
  ('<li><strong>Universal Horror Make-Up Show</strong> no tiene funciones desde el 12 de mayo de 2026. Vuelve en el "invierno 2026" con temática Blumhouse, sin fecha exacta.</li>',
   '<li><strong>Universal Horror Make-Up Show</strong> volvió el 11 de diciembre de 2026, renovado y con Blumhouse: cómo se hacen los sustos del cine de terror, con humor. No es para los más chicos.</li>'),
  ('86 cm (34")', '87 cm (34")'), ('91 cm (36")', '92 cm (36")'),
  ('(86 cm)', '(87 cm)'), ('(91 cm)', '(92 cm)'),
 ],
 "blog/mejores-atracciones-islands-of-adventure/index.html": [
  ("<h1>Las mejores atracciones de Islands of Adventure (y dónde comer)</h1>",
   "<h1>Las mejores atracciones de Islands of Adventure, la Isla de la Aventura (y dónde comer)</h1>"),
  ("<p>Aquí tienen las 10 atracciones que más valen la pena, con la altura, qué tan intensas son, si se mojan y un truco para cada una. Al final, dónde comer y qué hacer con los más chiquitos.</p>",
   "<p>Aquí tienen las 10 atracciones de Islands of Adventure que más valen la pena, con la altura, qué tan intensas son, si se mojan y un truco para cada una. Muchos lo buscan como «Island of Adventure» o «la Isla de la Aventura»: es el mismo parque de Universal Orlando, el de Hogwarts, Hulk y los dinosaurios. Al final, dónde comer y qué hacer con los más chiquitos.</p>"),
  ('(pulgadas × 2,54, redondeado)', '(pulgadas × 2,54, redondeado hacia arriba para que no haya sorpresas en la puerta)'),
  ('91 cm (36")', '92 cm (36")'), ('91 cm.', '92 cm.'), ('Con 91 cm', 'Con 92 cm'), ('91 cm ya se suman', '92 cm ya se suman'),
 ],
 "blog/mejores-atracciones-epic-universe/index.html": [
  ('86 cm (34")', '87 cm (34")'), ('86 cm,', '87 cm,'),
 ],
}
INTRO = {
 "blog/mejores-atracciones-universal-studios-florida/index.html": "Las 10 de Universal Studios Orlando, en orden:",
 "blog/mejores-atracciones-islands-of-adventure/index.html": "Las 10 de Islands of Adventure, en orden:",
 "blog/mejores-atracciones-magic-kingdom/index.html": "Las 10 atracciones de Magic Kingdom que más valen la fila, en orden:",
 "blog/mejores-atracciones-epcot/index.html": "Las 10 atracciones de EPCOT, en orden:",
 "blog/mejores-atracciones-hollywood-studios/index.html": "Las 10 atracciones de Hollywood Studios, en orden:",
 "blog/mejores-atracciones-animal-kingdom/index.html": "Las 10 atracciones y shows de Animal Kingdom, en orden:",
}
for f, cambios in CAMBIOS.items():
    s = leer(f)
    for viejo, nuevo in cambios:
        if viejo not in s and nuevo in s: continue
        assert viejo in s, (f, viejo)
        s = s.replace(viejo, nuevo)
    escribir(f, s)
for f, intro in INTRO.items():
    s = leer(f)
    s2 = lista_top(s, intro)
    assert s2 != s or 'class="top10"' in s, f
    s2 = fecha(s2)
    # Article headline sigue al h1
    h1 = re.search(r"<h1>(.*?)</h1>", s2).group(1)
    s2 = re.sub(r'("@type": "Article", "headline": ")[^"]*', lambda m: m.group(1) + html.unescape(h1).replace('"', '\\"'), s2, count=1)
    escribir(f, s2)
for f in CAMBIOS:
    if f not in INTRO: escribir(f, fecha(leer(f)))
# estilo de la lista (una vez, en cada página que la tiene)
for f in INTRO:
    s = leer(f)
    if ".top10{" not in s:
        s = s.replace("</style>", ".top10{background:#fff;border:1px solid #DED7EA;border-radius:16px;padding:14px 18px 14px 40px;margin:0 0 1.4em}.top10 li{margin:4px 0}.top10 a{font-weight:700}</style>", 1)
        escribir(f, s)
print("ok")
