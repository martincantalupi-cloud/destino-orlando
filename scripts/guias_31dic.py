"""31 dic 2026: enlaza las 3 guías nuevas (Monsters Unchained, Mine-Cart Madness y Gran Fiesta Tour)
desde las guías de parque y la tabla de atracciones. Correr después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
LISTAS = {
 "epic-universe": [("monsters-unchained-frankenstein-experiment", "Monsters Unchained"), ("mine-cart-madness", "Mine-Cart Madness")],
 "epcot": [("gran-fiesta-tour-epcot", "Gran Fiesta Tour")],
}
for p, nuevas in LISTAS.items():
    f = W / f"mejores-atracciones-{p}/index.html"; s = f.read_text(encoding="utf-8")
    cola = ". Altura, cuánto asusta"
    assert s.count(cola) == 1, p
    add = "".join(" · " + A(sl, t) for sl, t in nuevas if f"/blog/{sl}/" not in s[s.index(cola)-3000:s.index(cola)])
    s = s.replace(cola, add + cola, 1)
    f.write_text(s, encoding="utf-8")
f = W / "atracciones-disney-universal-orlando/index.html"; s = f.read_text(encoding="utf-8")
FILAS = [
 ("/blog/curse-of-the-werewolf-epic-universe/", ("monsters-unchained-frankenstein-experiment", "Monsters Unchained", "Epic Universe", "122 cm", "Fuerte (oscura, brazo robótico)", "Express de Epic (aparte)")),
 ("/blog/curse-of-the-werewolf-epic-universe/", ("mine-cart-madness", "Mine-Cart Madness", "Epic Universe", "102 cm", "Media (sacude)", "Express de Epic (aparte)")),
 ("/blog/remys-ratatouille-adventure/", ("gran-fiesta-tour-epcot", "Gran Fiesta Tour", "EPCOT", "Sin mínimo", "Suave", "No tiene")),
]
for ancla, (sl, n, par, alt, inten, fr) in FILAS:
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    s = s.replace(fila, fila + f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>', 1)
f.write_text(s, encoding="utf-8")
print("ok")
