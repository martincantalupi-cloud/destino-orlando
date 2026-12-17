#!/usr/bin/env python3
"""Busca fotos con licencia libre en categorías de Wikimedia Commons.

Corre en GitHub Actions (desde la sesión, Wikimedia devuelve 429).
Uso: python scripts/buscar_fotos.py "Category:Jungle Cruise (Magic Kingdom)" "Category:..."
Guarda scripts/busquedas-fotos/<categoria>.json con nombre, descripción, autor,
licencia, tamaño y link de cada archivo (incluye subcategorías, un nivel).
Solo lista: elegir la foto la hace el equipo, mirando que muestre lo que dice la sección.
"""
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "scripts" / "busquedas-fotos"
UA = "HabiaUnaVezOrlando/1.0 (https://habiaunavezorlando.com; github.com/martincantalupi-cloud/destino-orlando)"
LIBRES = re.compile(r"^(cc0|cc[ -]by(-sa)?[ -]?\d|public domain|pd)", re.I)


def api(**p):
    p.update(format="json", formatversion=2, action="query")
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for intento in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                time.sleep(2)
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(int(e.headers.get("Retry-After") or 30 * (intento + 1)))
                continue
            raise
    raise RuntimeError("Wikimedia no respondió")


def miembros(cat, tipo):
    out, cont = [], {}
    while True:
        d = api(list="categorymembers", cmtitle=cat, cmtype=tipo, cmlimit=200, **cont)
        out += [m["title"] for m in d["query"]["categorymembers"]]
        if "continue" not in d:
            return out
        cont = {"cmcontinue": d["continue"]["cmcontinue"]}


def limpiar(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    for cat in sys.argv[1:]:
        cat = cat if cat.startswith("Category:") else "Category:" + cat
        archivos = miembros(cat, "file")
        subcats = miembros(cat, "subcat")
        for sc in subcats[:15]:
            archivos += miembros(sc, "file")
        archivos = list(dict.fromkeys(archivos))[:200]
        filas = []
        for i in range(0, len(archivos), 40):
            d = api(titles="|".join(archivos[i:i + 40]), prop="imageinfo",
                    iiprop="url|extmetadata|size", iiurlwidth=960)
            for p in d["query"]["pages"]:
                if "imageinfo" not in p:
                    continue
                ii = p["imageinfo"][0]
                em = ii.get("extmetadata", {})
                g = lambda k: limpiar(em.get(k, {}).get("value"))
                lic = g("LicenseShortName")
                filas.append({
                    "archivo": p["title"][5:], "pagina": ii["descriptionurl"],
                    "original": ii["url"], "miniatura": ii.get("thumburl"),
                    "ancho": ii.get("width"), "alto": ii.get("height"),
                    "descripcion": g("ImageDescription")[:300], "fecha": g("DateTimeOriginal")[:20],
                    "autor": g("Artist")[:120], "licencia": lic, "libre": bool(LIBRES.match(lic)),
                    "categorias": g("Categories")[:300],
                })
        nombre = re.sub(r"[^a-z0-9]+", "-", cat[9:].lower()).strip("-")
        (SALIDA / f"{nombre}.json").write_text(json.dumps(
            {"categoria": cat, "subcategorias": subcats, "archivos": filas}, ensure_ascii=False, indent=1))
        print(f"{cat}: {len(filas)} archivos ({sum(f['libre'] for f in filas)} libres), {len(subcats)} subcategorías")


if __name__ == "__main__":
    main()
