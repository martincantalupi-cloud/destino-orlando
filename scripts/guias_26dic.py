"""26 dic 2026: enlaza las 12 guías nuevas (11 por atracción + montañas rusas más rápidas) desde las guías de parque,
la tabla de atracciones, VelociCoaster y las alturas. Correr desde la raíz del repo, después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
LISTAS = {
 "epcot": ('<a href="/blog/remys-ratatouille-adventure/">Remy\'s Ratatouille Adventure</a>', [("soarin-epcot","Soarin'"),("mission-space-epcot","Mission: SPACE")]),
 "animal-kingdom": ('<a href="/blog/kilimanjaro-safaris/">Kilimanjaro Safaris</a>', [("navi-river-journey","Na'vi River Journey"),("kali-river-rapids","Kali River Rapids")]),
 "hollywood-studios": ('<a href="/blog/mickey-minnies-runaway-railway/">Runaway Railway</a>', [("millennium-falcon-smugglers-run","Smugglers Run"),("star-tours-hollywood-studios","Star Tours")]),
 "islands-of-adventure": ('<a href="/blog/amazing-adventures-of-spider-man/">The Amazing Adventures of Spider-Man</a>', [("harry-potter-forbidden-journey","Forbidden Journey"),("jurassic-park-river-adventure","Jurassic Park River Adventure"),("skull-island-reign-of-kong","Reign of Kong")]),
 "universal-studios-florida": ('<a href="/blog/minion-mayhem-universal/">Despicable Me Minion Mayhem</a>', [("et-adventure-universal","E.T. Adventure")]),
 "epic-universe": ('<a href="/blog/battle-at-the-ministry/">Battle at the Ministry</a>', [("hiccups-wing-gliders","Hiccup's Wing Gliders")]),
}
for p, (ult, nuevas) in LISTAS.items():
    f = W / f"mejores-atracciones-{p}/index.html"; s = f.read_text(encoding="utf-8")
    viejo = ult + ". Altura, cuánto asusta"
    if viejo in s:
        add = "".join(" · " + A(sl, t) for sl, t in nuevas if f"/blog/{sl}/" not in s.split(viejo)[0][-2000:])
        s = s.replace(viejo, ult + add + ". Altura, cuánto asusta", 1)
    if p in ("islands-of-adventure", "epic-universe") and "montanas-rusas-mas-rapidas-orlando" not in s:
        s = s.replace(". Altura, cuánto asusta, Express, fila individual y cuándo ir.",
                      ". Altura, cuánto asusta, Express, fila individual y cuándo ir. Y para comparar todas: " + A("montanas-rusas-mas-rapidas-orlando", "las montañas rusas más rápidas de Orlando") + ".", 1)
    f.write_text(s, encoding="utf-8")

# Tabla de atracciones: filas nuevas
f = W / "atracciones-disney-universal-orlando/index.html"; s = f.read_text(encoding="utf-8")
FILAS = [  # (después de la fila que contiene, fila nueva)
 ("/blog/remys-ratatouille-adventure/", ("soarin-epcot","Soarin'","EPCOT","102 cm","Suave","Multi Pass")),
 ("/blog/remys-ratatouille-adventure/", ("mission-space-epcot","Mission: SPACE (Naranja / Verde)","EPCOT","112 / 102 cm","Fuerte / Suave","Multi Pass")),
 ("/blog/mickey-minnies-runaway-railway/", ("millennium-falcon-smugglers-run","Millennium Falcon: Smugglers Run","Hollywood Studios","97 cm","Media","Multi Pass")),
 ("/blog/mickey-minnies-runaway-railway/", ("star-tours-hollywood-studios","Star Tours: The Adventures Continue","Hollywood Studios","102 cm","Media","Multi Pass")),
 ("/blog/kilimanjaro-safaris/", ("navi-river-journey","Na'vi River Journey","Animal Kingdom","Sin mínimo","Suave","Multi Pass")),
 ("/blog/kilimanjaro-safaris/", ("kali-river-rapids","Kali River Rapids","Animal Kingdom","97 cm","Media (moja)","Multi Pass")),
 ("/blog/minion-mayhem-universal/", ("et-adventure-universal","E.T. Adventure","Universal Studios","87 cm","Suave","Express")),
 ("/blog/amazing-adventures-of-spider-man/", ("harry-potter-forbidden-journey","Harry Potter and the Forbidden Journey","Islands of Adventure","122 cm","Media a fuerte","Express")),
 ("/blog/amazing-adventures-of-spider-man/", ("jurassic-park-river-adventure","Jurassic Park River Adventure (cerrada hasta el 27 ene)","Islands of Adventure","107 cm","Media (moja)","Express")),
 ("/blog/amazing-adventures-of-spider-man/", ("skull-island-reign-of-kong","Skull Island: Reign of Kong","Islands of Adventure","92 cm","Media","Express")),
 ("/blog/battle-at-the-ministry/", ("hiccups-wing-gliders","Hiccup's Wing Gliders","Epic Universe","102 cm","Media","Express de Epic (aparte)")),
]
filas = re.findall(r"<tr>.*?</tr>", s)
for ancla, (sl, n, par, alt, inten, fr) in reversed(FILAS):
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    nueva = f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>'
    s = s.replace(fila, fila + nueva, 1)
f.write_text(s, encoding="utf-8")

# VelociCoaster: la tabla de velocidades remite a la lista completa
f = W / "jurassic-world-velocicoaster/index.html"; s = f.read_text(encoding="utf-8")
v = "<p>La velocidad no lo es todo:"
if "montanas-rusas-mas-rapidas-orlando" not in s:
    s = s.replace(v, "<p>La lista completa, con las 18 de Disney y Universal y su altura mínima, está en " + A("montanas-rusas-mas-rapidas-orlando", "las montañas rusas más rápidas de Orlando") + ".</p>\n" + v, 1)
f.write_text(s, encoding="utf-8")
print("ok")
