"""Datos del lunes 21 dic 2026 (Ana): Universal movió los cierres de 2027 en Islands of Adventure.
- Bilge-Rat Barges: del 15 ene al 15 feb 2027 (antes, 9 ene al 2 feb).
- Ripsaw Falls: del 17 al 21 feb 2027 (antes, 4 al 8 ene).
- Forbidden Journey: Universal la sacó del calendario de refacciones el 18 dic; hoy sin fecha de cierre.
Fuentes: BlogMickey (17 y 18 dic), Theme Park Shark (19 dic), Inside the Magic (titular del 18 dic), WDWMagic (17 dic).
- Disney Skyliner sin servicio del 24 al 30 ene 2027, con buses (Mickey Visit, WDWNT, Laughing Place, Inside the Magic).
Correr desde la raíz del repo."""
import pathlib, re, sys  # también sube el caché de sw.js a v4-14 (a mano)
R = pathlib.Path(__file__).resolve().parent.parent
HOY_ISO, HOY = "2026-12-21", "21 de diciembre de 2026"

FAQ_IOA_V = "Jurassic Park River Adventure, hasta el 26 de enero (reabre el 27); Dudley Do-Right's Ripsaw Falls, del 4 al 8 de enero, y Popeye & Bluto's Bilge-Rat Barges, del 9 de enero al 2 de febrero. Después, Forbidden Journey cierra del 8 al 19 de febrero."
FAQ_IOA_N = "Jurassic Park River Adventure, hasta el 26 de enero (reabre el 27), y Popeye & Bluto's Bilge-Rat Barges, del 15 de enero al 15 de febrero. Después, Dudley Do-Right's Ripsaw Falls cierra del 17 al 21 de febrero."
FAQ_C_V = "En Islands of Adventure, Jurassic Park River Adventure hasta el 26 (reabre el 27), Ripsaw Falls del 4 al 8 y Bilge-Rat Barges desde el 9. En Epic Universe, Fyre Drill desde el 25. Y Volcano Bay sigue cerrado."
FAQ_C_N = "En Islands of Adventure, Jurassic Park River Adventure hasta el 26 (reabre el 27) y Bilge-Rat Barges desde el 15. En Epic Universe, Fyre Drill desde el 25. Y Volcano Bay sigue cerrado."

CAMBIOS = {
 "web/blog/mejores-atracciones-islands-of-adventure/index.html": [
  (FAQ_IOA_V, FAQ_IOA_N),
  ("<li><strong>Dudley Do-Right's Ripsaw Falls:</strong> cerrada del <strong>4 al 8 de enero de 2027</strong>.</li> <li><strong>Popeye &amp; Bluto's Bilge-Rat Barges:</strong> cerrada del <strong>9 de enero al 2 de febrero de 2027</strong>.</li> <li><strong>Harry Potter and the Forbidden Journey:</strong> cerrada del <strong>8 al 19 de febrero de 2027</strong>.</li>",
   "<li><strong>Popeye &amp; Bluto's Bilge-Rat Barges:</strong> cerrada del <strong>15 de enero al 15 de febrero de 2027</strong>.</li> <li><strong>Dudley Do-Right's Ripsaw Falls:</strong> cerrada del <strong>17 al 21 de febrero de 2027</strong>.</li> <li><strong>Harry Potter and the Forbidden Journey:</strong> tenía una refacción anunciada para febrero de 2027, pero Universal la sacó del calendario: hoy no tiene fecha de cierre.</li>"),
  ("mezcla escenografía real con pantallas. <strong>Cerrada del 8 al 19 de febrero de 2027.</strong>", "mezcla escenografía real con pantallas."),
  ("<strong>Cerrada del 9 de enero al 2 de febrero de 2027.</strong>", "<strong>Cerrada del 15 de enero al 15 de febrero de 2027.</strong>"),
  ("Express y Single Rider; cerrada del 4 al 8 de enero de 2027)", "Express y Single Rider; cerrada del 17 al 21 de febrero de 2027)"),
  ("Si viajan en enero, de los tres juegos de agua del parque nunca van a encontrar los tres abiertos.",
   "Si viajan entre enero y el 21 de febrero, de los tres juegos de agua del parque nunca van a encontrar los tres abiertos."),
 ],
 "web/blog/atracciones-cerradas-disney-universal-2027/index.html": [
  (FAQ_C_V, FAQ_C_N),
  ("Typhoon Lagoon reabre el 27 y ese día cierra Blizzard Beach.</td><td>Jurassic Park River Adventure, cerrada hasta el 26; reabre el 27. Ripsaw Falls, del 4 al 8. Bilge-Rat Barges, desde el 9.",
   "Typhoon Lagoon reabre el 27 y ese día cierra Blizzard Beach. Skyliner (las góndolas), sin servicio del 24 al 30: ponen buses.</td><td>Jurassic Park River Adventure, cerrada hasta el 26; reabre el 27. Bilge-Rat Barges, desde el 15."),
  ("<td>Bilge-Rat Barges, hasta el 2. Fyre Drill, hasta el 4. Harry Potter and the Forbidden Journey, del 8 al 19. Volcano Bay, cerrado.</td>",
   "<td>Fyre Drill, hasta el 4. Bilge-Rat Barges, hasta el 15. Ripsaw Falls, del 17 al 21. Volcano Bay, cerrado.</td>"),
  ("Ripsaw Falls cierra del 4 al 8, y Bilge-Rat Barges, del 9 de enero al 2 de febrero.",
   "Bilge-Rat Barges cierra del 15 de enero al 15 de febrero, y Ripsaw Falls, del 17 al 21 de febrero."),
  ("Enero junta tres cierres en el mismo parque.", "Entre enero y febrero se turnan tres cierres en el mismo parque."),
  ("si viajan en la primera quincena de enero, no paguen de más por un día de agua en Islands.",
   "si viajan entre enero y el 21 de febrero, no paguen de más por un día de agua en Islands."),
  ("En febrero, el que cierra es Forbidden Journey, del 8 al 19: si su grupo es fanático de Harry Potter, eviten esa semana.",
   "Forbidden Journey tenía una refacción anunciada para febrero, pero Universal la sacó del calendario: hoy no tiene fecha de cierre."),
 ],
 "scripts/notas/atracciones-cerradas-disney-universal-2027.json": [(FAQ_C_V, FAQ_C_N)],
 "scripts/faq.py": [(FAQ_IOA_V, FAQ_IOA_N)],
 "web/index.html": [
  ("mezcla escenografía real con pantallas. **Cerrada del 8 al 19 de febrero de 2027.**", "mezcla escenografía real con pantallas."),
  ("**Cerrada del 9 de enero al 2 de febrero de 2027.**", "**Cerrada del 15 de enero al 15 de febrero de 2027.**"),
 ],
 "web/ahora/index.html": [
  ("mezcla escenografía real con pantallas. <strong>Cerrada del 8 al 19 de febrero de 2027.</strong>", "mezcla escenografía real con pantallas."),
  ("<strong>Cerrada del 9 de enero al 2 de febrero de 2027.</strong>", "<strong>Cerrada del 15 de enero al 15 de febrero de 2027.</strong>"),
 ],
}
# el cuerpo guardado de la guía de cierres usa las mismas frases que la página
CAMBIOS["scripts/notas/atracciones-cerradas-disney-universal-2027.html"] = CAMBIOS["web/blog/atracciones-cerradas-disney-universal-2027/index.html"][1:]

for rel, pares in CAMBIOS.items():
    p = R / rel; s = p.read_text(encoding="utf-8")
    for v, n in pares:
        pat = re.escape(v).replace(r">\ <", r">\s*<")
        k = len(re.findall(pat, s))
        if k == 0 and n in s: continue
        if k == 0: sys.exit(f"No encontré en {rel}: {v[:80]}")
        s = re.sub(pat, lambda m: n, s)
    if rel.startswith("web/blog/"):
        s = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{HOY_ISO}"', s)
        s = re.sub(r"Actualizado el \d+ de \w+ de 2026", f"Actualizado el {HOY}", s)
    p.write_text(s, encoding="utf-8")
    print("ok", rel)

sm = R / "web/sitemap.xml"; s = sm.read_text(encoding="utf-8")
for slug in ("mejores-atracciones-islands-of-adventure", "atracciones-cerradas-disney-universal-2027"):
    s = re.sub(rf"(<loc>https://habiaunavezorlando.com/blog/{slug}/</loc>\s*<lastmod>)[0-9-]+", rf"\g<1>{HOY_ISO}", s)
sm.write_text(s, encoding="utf-8")
