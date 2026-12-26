"""26 dic 2026: títulos para Google alineados con lo que busca la gente (Search Console vía Rampify, 28 días al 23 dic),
en las páginas con impresiones y sin clics. Pedido de Martín: más clics desde Google. TRON: 96 → 95 km/h (59,3 mph),
igual que la tabla de velocidades. Correr desde la raíz del repo."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent / "web"
T = {
 "blog/tower-of-terror-disney": "Tower of Terror, el ascensor del terror: ¿asusta? Altura",
 "blog/tron-lightcycle-run": "TRON: a qué velocidad va (95 km/h) y cuánto asusta",
 "blog/space-mountain-disney": "Space Mountain: cuánto dura, altura y cuánto asusta",
 "blog/mejores-atracciones-universal-studios-florida": "Mejores atracciones de Universal Studios Orlando: las 10",
 "blog/mejores-atracciones-islands-of-adventure": "Islands of Adventure: las 10 mejores atracciones (2027)",
 "en/universal-express-pass-hotels": "Universal hotels with Express Pass included (not Epic)",
}
for p, t in T.items():
    f = W / p / "index.html"; s = f.read_text(encoding="utf-8")
    s = re.sub(r"<title>[^<]*</title>", f"<title>{t}</title>", s, 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s, 1)
    if "tron" in p:
        s = s.replace("96 km/h", "95 km/h")
    f.write_text(s, encoding="utf-8")
    assert len(t) <= 60, t
print("ok")
