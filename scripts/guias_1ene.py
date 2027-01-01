"""1 ene 2027: enlaza las 2 guías nuevas (Buzz Lightyear's Space Ranger Spin y Dumbo) desde la guía de
Magic Kingdom y la tabla de atracciones. Correr después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
NUEVAS = [("buzz-lightyear-space-ranger-spin", "Buzz Lightyear's Space Ranger Spin"), ("dumbo-magic-kingdom", "Dumbo")]
f = W / "mejores-atracciones-magic-kingdom/index.html"; s = f.read_text(encoding="utf-8")
cola = ". Altura, cuánto asusta"
assert s.count(cola) == 1
add = "".join(" · " + A(sl, t) for sl, t in NUEVAS if f"/blog/{sl}/" not in s[s.index(cola)-3000:s.index(cola)])
s = s.replace(cola, add + cola, 1)
f.write_text(s, encoding="utf-8")
f = W / "atracciones-disney-universal-orlando/index.html"; s = f.read_text(encoding="utf-8")
FILAS = [
 ("/blog/peoplemover-magic-kingdom/", ("buzz-lightyear-space-ranger-spin", "Buzz Lightyear's Space Ranger Spin", "Magic Kingdom", "Sin mínimo", "Suave (juego de tiro)", "Multi Pass")),
 ("/blog/peoplemover-magic-kingdom/", ("dumbo-magic-kingdom", "Dumbo the Flying Elephant", "Magic Kingdom", "Sin mínimo", "Suave", "Multi Pass")),
]
for ancla, (sl, n, par, alt, inten, fr) in FILAS:
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    s = s.replace(fila, fila + f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>', 1)
f.write_text(s, encoding="utf-8")
print("ok")
