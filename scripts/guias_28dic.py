"""28 dic 2026: enlaza las 4 guías nuevas (Bilge-Rat Barges, Race Through New York, Curse of the Werewolf,
Living with the Land) desde las guías de parque y la tabla de atracciones. Correr después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
LISTAS = {
 "epcot": ('<a href="/blog/mission-space-epcot/">Mission: SPACE</a>', [("living-with-the-land-epcot", "Living with the Land")]),
 "epic-universe": ('<a href="/blog/hiccups-wing-gliders/">Hiccup\'s Wing Gliders</a>', [("curse-of-the-werewolf-epic-universe", "Curse of the Werewolf")]),
 "islands-of-adventure": ('<a href="/blog/hogwarts-express-universal/">Hogwarts Express</a>', [("popeye-bilge-rat-barges", "Bilge-Rat Barges")]),
 "universal-studios-florida": ('<a href="/blog/hogwarts-express-universal/">Hogwarts Express</a>', [("race-through-new-york-jimmy-fallon", "Race Through New York")]),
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
 ("/blog/mission-space-epcot/", ("living-with-the-land-epcot", "Living with the Land", "EPCOT", "Sin mínimo", "Suave", "Multi Pass")),
 ("/blog/hiccups-wing-gliders/", ("curse-of-the-werewolf-epic-universe", "Curse of the Werewolf", "Epic Universe", "102 cm", "Media (carritos que giran)", "Express de Epic (aparte)")),
 ("/blog/skull-island-reign-of-kong/", ("popeye-bilge-rat-barges", "Popeye &amp; Bluto's Bilge-Rat Barges", "Islands of Adventure", "107 cm", "Suave (moja mucho)", "Express")),
 ("/blog/et-adventure-universal/", ("race-through-new-york-jimmy-fallon", "Race Through New York Starring Jimmy Fallon", "Universal Studios", "102 cm", "Suave (simulador 3D)", "Express")),
]
for ancla, (sl, n, par, alt, inten, fr) in FILAS:
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    s = s.replace(fila, fila + f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>', 1)
f.write_text(s, encoding="utf-8")
print("ok")
