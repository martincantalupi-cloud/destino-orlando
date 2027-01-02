"""2 ene 2027: enlaza las 3 guías nuevas (Prince Charming Regal Carrousel, The Barnstormer y Tomorrowland Speedway)
desde la guía de Magic Kingdom y la tabla de atracciones. Correr después de nota_nueva.py."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web/blog"
A = lambda s, t: f'<a href="/blog/{s}/">{t}</a>'
NUEVAS = [("prince-charming-regal-carrousel", "Prince Charming Regal Carrousel"), ("the-barnstormer-magic-kingdom", "The Barnstormer"), ("tomorrowland-speedway", "Tomorrowland Speedway")]
f = W / "mejores-atracciones-magic-kingdom/index.html"; s = f.read_text(encoding="utf-8")
cola = ". Altura, cuánto asusta"
assert s.count(cola) == 1
add = "".join(" · " + A(sl, t) for sl, t in NUEVAS if f"/blog/{sl}/" not in s[s.index(cola)-3000:s.index(cola)])
s = s.replace(cola, add + cola, 1)
f.write_text(s, encoding="utf-8")
f = W / "atracciones-disney-universal-orlando/index.html"; s = f.read_text(encoding="utf-8")
FILAS = [
 ("/blog/dumbo-magic-kingdom/", ("prince-charming-regal-carrousel", "Prince Charming Regal Carrousel", "Magic Kingdom", "Sin mínimo", "Suave", "No tiene")),
 ("/blog/dumbo-magic-kingdom/", ("the-barnstormer-magic-kingdom", "The Barnstormer", "Magic Kingdom", "89 cm", "Moderada (montaña rusa para chicos)", "Multi Pass")),
 ("/blog/peoplemover-magic-kingdom/", ("tomorrowland-speedway", "Tomorrowland Speedway", "Magic Kingdom", "81 cm (137 cm para manejar)", "Suave", "Multi Pass")),
]
for ancla, (sl, n, par, alt, inten, fr) in FILAS:
    if f"/blog/{sl}/" in s: continue
    fila = next(r for r in re.findall(r"<tr>.*?</tr>", s) if ancla in r)
    s = s.replace(fila, fila + f'<tr><td>{A(sl, n)}</td><td>{par}</td><td>{alt}</td><td>{inten}</td><td>{fr}</td></tr>', 1)
f.write_text(s, encoding="utf-8")
print("ok")
