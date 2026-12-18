"""Títulos y descripciones que tientan (18 dic 2026, pedido de Martín: "muchas impresiones y pocos clics, nos vendemos mal en Google").
Search Console (vía Rampify, 28 días al 15 dic): 2.059 impresiones, 12 clics (0,6%). Los títulos eran fichas técnicas
("altura, velocidad y lockers") y las descripciones, listas de campos ("con altura en cm, intensidad, Lightning Lane").
Regla nueva: el título dice el beneficio o la pregunta de la familia con la palabra que buscan; la descripción promete
lo que la nota de verdad tiene (Bruno revisa cada promesa contra el cuerpo), con un dato concreto y una invitación.
Uso: python3 scripts/titulos2.py web   (desde la raíz del repo)"""
import re, glob, html, os, sys
os.chdir(sys.argv[1])
T = {
 "blog/mejores-atracciones-universal-studios-florida": "Universal Studios Orlando: las 10 que no se pueden perder",
 "blog/alturas-minimas-disney": "Alturas mínimas de Disney 2027: ¿a qué sube su hijo?",
 "blog/mejores-atracciones-magic-kingdom": "Magic Kingdom: las 10 atracciones que valen la fila (2027)",
 "blog/cuanto-cuesta-disney-2027": "¿Cuánto cuesta Disney en 2027? Los números de verdad",
 "blog/express-pass-universal-hoteles": "Hoteles de Universal con Express Pass gratis: cuáles son",
 "blog/mejores-atracciones-islands-of-adventure": "Islands of Adventure: las 10 mejores, de Hagrid a Hulk",
 "blog/mejores-atracciones-epcot": "EPCOT: las 10 mejores atracciones y dónde comer rico",
 "blog/epic-universe-o-universal-studios": "¿Epic Universe o Universal Studios? Así reparten los días",
 "blog/alturas-minimas-universal-orlando": "Alturas mínimas en Universal y Epic 2027: ¿a qué sube?",
 "blog/atracciones-cerradas-disney-universal-2027": "Qué va a estar cerrado en 2027: Disney y Universal mes a mes",
 "blog/mejores-atracciones-epic-universe": "Epic Universe: las mejores atracciones, en orden (2027)",
 "blog/mejores-atracciones-animal-kingdom": "Animal Kingdom: las 10 mejores atracciones y shows (2027)",
 "blog/lluvia-disney-universal-orlando": "¿Llueve en Orlando? Qué hacer en Disney y Universal",
 "blog/navidad-disney-world": "Navidad en Disney World 2026: desfiles, fuegos y fechas",
 "blog/cuanto-se-camina-disney": "¿Cuánto se camina en Disney? Hasta 20 km por día",
 "blog/vale-la-pena-lightning-lane": "¿Vale la pena Lightning Lane? Cuándo sí y cuándo no",
 "blog/cuando-hay-menos-gente-disney": "¿Cuándo hay menos gente en Disney? Semáforo hasta marzo",
 "blog/disney-y-universal-mismo-viaje": "Disney y Universal en un viaje: planes de 7, 10 y 14 días",
 "blog/cuanto-dinero-llevar-por-dia-disney": "¿Cuánto dinero llevar por día a Disney? De USD 180 a 510",
 "blog/jurassic-world-velocicoaster": "VelociCoaster: 113 km/h y 4 inversiones. ¿Se animan?",
 "blog/que-llevar-mochila-disney-universal": "Qué llevar a Disney y Universal: la lista de la mochila",
 "blog/tower-of-terror-disney": "Tower of Terror: ¿cuánto asusta? Altura y cuándo ir",
 "blog/disney-sin-hablar-ingles": "¿Disney sin hablar inglés? Sí se puede, y así de fácil",
 "blog/mejores-atracciones-hollywood-studios": "Hollywood Studios: las 10 atracciones que valen la fila",
 "blog/tron-lightcycle-run": "TRON en Magic Kingdom: de 0 a 96 km/h en 2,5 segundos",
 "blog/fechas-mas-baratas-disney-2027": "Fechas más baratas para Disney 2027: desde USD 119",
 "blog/gastos-ocultos-disney-orlando": "Gastos ocultos de Disney y Universal: que no los sorprendan",
 "blog/stardust-racers": "Stardust Racers: dos montañas rusas que corren juntas",
 "blog/space-mountain-disney": "Space Mountain: ¿cuánto asusta? Altura y menos fila",
 "blog/incredible-hulk-coaster": "Hulk Coaster: 138 cm, la altura más exigente de Orlando",
 "blog/disney-world-primera-vez-guia-familias": "Disney World por primera vez: la guía completa en español",
 "blog/epic-universe-guia-primera-visita": "Epic Universe por primera vez: cómo recorrerlo sin perderse",
}
D = {
 "blog/mejores-atracciones-universal-studios-florida": "Las 10 atracciones de Universal Studios que más valen la fila, con altura en cm y un truco para cada una. Qué hacer a primera hora para que la mañana rinda.",
 "blog/alturas-minimas-disney": "La tabla de alturas de los 4 parques de Disney World en centímetros. Midan a sus chicos en casa y sepan antes de viajar a qué suben y qué hacer si no llegan.",
 "blog/mejores-atracciones-magic-kingdom": "Lo imperdible de Magic Kingdom, con altura en cm, cuánto asusta y un truco para esquivar la fila en cada una. Y 5 lugares donde comer rico en el parque.",
 "blog/cuanto-cuesta-disney-2027": "Entradas, hotel, comida y filas rápidas para una familia, con precios 2027 y una calculadora gratis. Y cómo bajar el total sin perder la magia.",
 "blog/express-pass-universal-hoteles": "Tres hoteles de Universal Orlando traen Express Unlimited incluido: menos fila todo el día sin pagar el pase. Cuáles son, por qué no vale en Epic y cuándo conviene.",
 "blog/mejores-atracciones-islands-of-adventure": "Hagrid, VelociCoaster, Spider-Man y Hulk: las 10 de Islands of Adventure con altura en cm, cierres de 2027 con fecha y qué hacer con los más chicos.",
 "blog/mejores-atracciones-epcot": "Guardians, Remy, Frozen, Test Track y Soarin': las 10 de EPCOT con altura en cm y un truco para cada una. Más 5 lugares para comer muy bien.",
 "blog/epic-universe-o-universal-studios": "¿1, 2 o 3 días en Universal? Qué parque priorizar según la edad de sus hijos y su entrada, para no pagar de más ni perderse lo mejor.",
 "blog/alturas-minimas-universal-orlando": "Cuánto tienen que medir los chicos para cada atracción de Universal Studios, Islands y Epic Universe, en cm y de menor a mayor. Mídanlos antes de viajar.",
 "blog/atracciones-cerradas-disney-universal-2027": "Antes de sacar los pasajes, sepan qué va a estar cerrado en su fecha: Pirates of the Caribbean, Volcano Bay y más, mes a mes en Disney y Universal 2027.",
 "blog/mejores-atracciones-epic-universe": "Las 11 atracciones de Epic Universe con altura en cm, cuánto asustan, Express y fila individual, y dónde comer en cada mundo. Para que el primer día rinda.",
 "blog/mejores-atracciones-animal-kingdom": "Avatar, Everest, el safari y los shows que valen la pena: las 10 de Animal Kingdom con altura en cm, un truco para cada una y dónde comer.",
 "blog/lluvia-disney-universal-orlando": "En Orlando la lluvia suele ser fuerte y corta, y casi nunca arruina el día. Qué sigue abierto, qué cierra y cómo aprovechar las filas que se achican.",
 "blog/navidad-disney-world": "Fiestas, desfiles, fuegos y adornos de Navidad 2026 en Disney World y Universal, con fechas, y qué semanas de diciembre tienen menos gente.",
 "blog/cuanto-se-camina-disney": "Un día de parque son entre 15 y 20 km. Qué parque cansa más, qué zapatillas llevar y cómo cuidar las piernas de chicos y abuelos para no terminar rendidos.",
 "blog/vale-la-pena-lightning-lane": "Qué es cada pase de Lightning Lane, cuándo reservarlo y en qué días les ahorra horas de fila. Y cuándo pueden ahorrarse ese dinero sin perderse nada.",
 "blog/cuando-hay-menos-gente-disney": "Las semanas con menos gente en Disney World de diciembre a marzo 2027, en un semáforo de colores, y qué día conviene cada parque para esquivar filas.",
 "blog/disney-y-universal-mismo-viaje": "Cómo combinar Disney y Universal sin correr: planes armados de 7, 10 y 14 días, dónde dormir y qué entradas comprar para no perder tiempo ni dinero.",
 "blog/cuanto-dinero-llevar-por-dia-disney": "La cuenta real de un día de parque para una familia de 4, sin entradas ni hotel: comida, Lightning Lane, estacionamiento y recuerdos. Con trucos para gastar menos.",
 "blog/jurassic-world-velocicoaster": "VelociCoaster pide 130 cm, llega a 113 km/h y tiene 4 inversiones. Para quién es, cuánto se siente de verdad, los casilleros obligatorios y cuándo ir.",
 "blog/que-llevar-mochila-disney-universal": "La lista para que no les falte nada en el parque, el tamaño máximo de mochila y lo que no dejan entrar en Disney y Universal. Para revisar la noche antes.",
 "blog/tower-of-terror-disney": "Un ascensor que cae 13 pisos en un orden distinto cada vez. Pide 102 cm: para quién es, cuánto asusta de verdad y cómo esquivar la fila con el Multi Pass.",
 "blog/disney-sin-hablar-ingles": "Ayuda en español en los parques, la app en español, frases útiles y trucos para que su familia disfrute Disney World aunque nadie hable inglés.",
 "blog/mejores-atracciones-hollywood-studios": "Star Wars, Toy Story, Tower of Terror y más: lo imperdible de Hollywood Studios con altura en cm, un truco para cada una y 5 lugares para comer.",
 "blog/tron-lightcycle-run": "TRON Lightcycle / Run pide 122 cm y sale disparada como una moto. Para quién es, cuánto se siente y por qué durante los fuegos artificiales hay menos fila.",
 "blog/fechas-mas-baratas-disney-2027": "Los meses de 2027 con entradas a Disney desde USD 119 por día, qué tienen que compensar y cómo aprovecharlos viajando desde Latinoamérica.",
 "blog/stardust-racers": "Stardust Racers pide 122 cm: dos montañas rusas que corren a la par, con lanzamiento e inversión. Para quién es, casilleros, Express y fila individual.",
 "blog/space-mountain-disney": "Una montaña rusa totalmente a oscuras que pide 112 cm. Qué se siente, para quién es, cuándo hay menos fila y cómo usar el Multi Pass.",
 "blog/incredible-hulk-coaster": "La Hulk pide 138 cm, la altura más alta de Orlando, y tiene lanzamiento y 7 inversiones. Para quién es, casilleros y por qué conviene de noche.",
}
for k in T: assert len(T[k]) <= 62, (k, len(T[k]))
for k in D: assert 110 <= len(D[k]) <= 165, (k, len(D[k]))
n = 0
for k in set(T) | set(D):
    f = f"{k}/index.html"
    s = s0 = open(f, encoding="utf-8").read()
    if k in T:
        t = html.escape(T[k], quote=False)
        s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{t}</title>", s, count=1)
        s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{html.escape(T[k])}">', s, count=1)
        s = re.sub(r'<meta name="twitter:title" content="[^"]*">', lambda m: f'<meta name="twitter:title" content="{html.escape(T[k])}">', s, count=1)
    if k in D:
        d = html.escape(D[k])
        s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{d}">', s, count=1)
        s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{d}">', s, count=1)
        s = re.sub(r'<meta name="twitter:description" content="[^"]*">', lambda m: f'<meta name="twitter:description" content="{d}">', s, count=1)
        s = re.sub(r'("@type": "Article".*?"description": ")[^"]*', lambda m: m.group(1) + D[k].replace('"', '\\"'), s, count=1, flags=re.S)
    assert s != s0, k
    open(f, "w", encoding="utf-8").write(s); n += 1
print("páginas:", n)
