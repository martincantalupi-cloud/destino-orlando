"""27 dic 2026: enlaza las 4 guías nuevas (Hogwarts Express, PeopleMover, Festival of the Lion King, Indiana Jones)
desde las guías de parque y la tabla de atracciones. Correr desde la raíz del repo, después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
LISTAS = {
 "magic-kingdom": ('<a href="/blog/jungle-cruise-disney/">Jungle Cruise</a>', [("peoplemover-magic-kingdom", "PeopleMover")]),
 "hollywood-studios": ('<a href="/blog/star-tours-hollywood-studios/">Star Tours</a>', [("indiana-jones-stunt-spectacular", "el show de Indiana Jones")]),
 "animal-kingdom": ('<a href="/blog/kali-river-rapids/">Kali River Rapids</a>', [("festival-of-the-lion-king", "Festival of the Lion King")]),
 "islands-of-adventure": ('<a href="/blog/skull-island-reign-of-kong/">Reign of Kong</a>', [("hogwarts-express-universal", "Hogwarts Express")]),
 "universal-studios-florida": ('<a href="/blog/et-adventure-universal/">E.T. Adventure</a>', [("hogwarts-express-universal", "Hogwarts Express")]),
}
for p, (ult, nuevas) in LISTAS.items():
    f = W / f"mejores-atracciones-{p}/index.html"; s = f.read_text(encoding="utf-8")
    viejo = ult + ". Altura, cuánto asusta"
    assert viejo in s, p
    add = "".join(" · " + A(sl, t) for sl, t in nuevas if f"/blog/{sl}/" not in s)
    s = s.replace(viejo, ult + add + ". Altura, cuánto asusta", 1)
    f.write_text(s, encoding="utf-8")
f = W / "atracciones-disney-universal-orlando/index.html"; s = f.read_text(encoding="utf-8")
FILAS = [
 ("/blog/jungle-cruise-disney/", ("peoplemover-magic-kingdom", "Tomorrowland Transit Authority PeopleMover", "Magic Kingdom", "Sin mínimo", "Suave", "No tiene")),
 ("/blog/star-tours-hollywood-studios/", ("indiana-jones-stunt-spectacular", "Indiana Jones Epic Stunt Spectacular! (show)", "Hollywood Studios", "Sin mínimo", "Suave (fuego y explosiones)", "Multi Pass")),
 ("/blog/kali-river-rapids/", ("festival-of-the-lion-king", "Festival of the Lion King (show)", "Animal Kingdom", "Sin mínimo", "Suave", "Multi Pass")),
 ("/blog/skull-island-reign-of-kong/", ("hogwarts-express-universal", "Hogwarts Express (pide Park-to-Park)", "Universal Studios e Islands", "Sin mínimo", "Suave", "Express")),
]
for ancla, (sl, n, par, alt, inten, fr) in FILAS:
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    s = s.replace(fila, fila + f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>', 1)
f.write_text(s, encoding="utf-8")
print("ok")
