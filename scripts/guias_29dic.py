"""29 dic 2026: enlaza las 3 guías nuevas (Alien Swirling Saucers, Spaceship Earth, The American Adventure)
desde las guías de parque y la tabla de atracciones. Correr después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
LISTAS = {
 "hollywood-studios": [("alien-swirling-saucers", "Alien Swirling Saucers")],
 "epcot": [("spaceship-earth-epcot", "Spaceship Earth"), ("the-american-adventure-epcot", "The American Adventure")],
}
for p, nuevas in LISTAS.items():
    f = W / f"mejores-atracciones-{p}/index.html"; s = f.read_text(encoding="utf-8")
    cola = ". Altura, cuánto asusta"
    assert s.count(cola) == 1, p
    add = "".join(" · " + A(sl, t) for sl, t in nuevas if f"/blog/{sl}/" not in s)
    s = s.replace(cola, add + cola, 1)
    f.write_text(s, encoding="utf-8")
f = W / "atracciones-disney-universal-orlando/index.html"; s = f.read_text(encoding="utf-8")
FILAS = [
 ("/blog/slinky-dog-dash/", ("alien-swirling-saucers", "Alien Swirling Saucers", "Hollywood Studios", "81 cm", "Suave (gira)", "Multi Pass")),
 ("/blog/living-with-the-land-epcot/", ("spaceship-earth-epcot", "Spaceship Earth", "EPCOT", "Sin mínimo", "Suave (baja de espaldas)", "Multi Pass")),
 ("/blog/living-with-the-land-epcot/", ("the-american-adventure-epcot", "The American Adventure (show)", "EPCOT", "Sin mínimo", "Suave", "No tiene")),
]
for ancla, (sl, n, par, alt, inten, fr) in FILAS:
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    s = s.replace(fila, fila + f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>', 1)
f.write_text(s, encoding="utf-8")
print("ok")
