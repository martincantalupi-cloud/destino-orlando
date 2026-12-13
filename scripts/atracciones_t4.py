"""Guías por atracción, tanda 4. Reusa encabezados de t2 (Disney) y t3 (Universal). Correr desde la raíz del repo."""
import json, subprocess, pathlib, runpy
R = pathlib.Path(__file__).resolve().parent
src2 = (R/"atracciones_t2.py").read_text(); src3 = (R/"atracciones_t3.py").read_text()
D = {"__file__": str(R/"atracciones_t2.py")}; exec(src2[:src2.index("A = [")], D)
U = {"__file__": str(R/"atracciones_t3.py")}; exec(src3[:src3.index("A = [")], U)
tabla, ALT, RS, LL, lkD = D["tabla"], D["ALT"], D["RS"], D["LL"], D["lk"]
A = [
 dict(u=False, slug="haunted-mansion-disney", p="MK", foto="the-haunted-mansion-magic-kingdom-walt-disney-world.jpg",
  alt="La mansión de Haunted Mansion en Liberty Square, Magic Kingdom",
  tit="Haunted Mansion en Disney: ¿da miedo a los chicos?",
  h1="Haunted Mansion en Magic Kingdom: cuánto asusta, sin altura mínima y cuándo ir",
  desc="Haunted Mansion no tiene altura mínima y dura unos 7 minutos. Cuánto asusta a los chicos, cuándo hay menos fila y cómo usarla en el Multi Pass.",
  bajada="La casa embrujada de Magic Kingdom: sin altura mínima, más divertida que aterradora y con menos fila a media tarde.",
  cuerpo="""<p><strong>Haunted Mansion es un paseo en carrito por una casa embrujada en Liberty Square: no tiene altura mínima, dura unos 7 minutos y es más divertida que aterradora.</strong> Es oscura y un poco tétrica, pero casi nunca da demasiado miedo a los chicos. A media tarde suele tener menos espera.</p>
<h2>La ficha</h2>
"""+tabla([("Parque y zona","Magic Kingdom, Liberty Square"),("Tipo","Paseo a oscuras, en carrito"),("Altura mínima","Ninguna: pueden subir todos"),("Intensidad","Suave"),("¿Asusta?","Es oscura y un poco tétrica; puede inquietar a los muy chiquitos"),("Duración","Unos 7 minutos"),("Fila rápida","Lightning Lane Multi Pass")])+f"""
<h2>¿Para quién es?</h2>
<p>Para toda la familia. Los fantasmas son más simpáticos que espantosos y el carrito va despacio. A los más chiquitos la oscuridad los puede inquietar: cuéntenles antes que es un paseo de mentira y tómenlos de la mano.</p>
<h2>Cuándo ir</h2>
<p>A media tarde la fila suele aflojar. Si compran el Multi Pass, guárdenla para la tarde y usen las primeras reservas en las que más fila tienen. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Muy cerca están Pirates of the Caribbean y Big Thunder Mountain. Para ver a qué atracciones llega cada uno, la {ALT}. Todo el parque, en <a href="/blog/mejores-atracciones-magic-kingdom/">las mejores atracciones de Magic Kingdom</a>.</p>""",
  faq=[("¿Haunted Mansion da miedo a los chicos?","Es oscura y un poco tétrica, pero casi nunca da demasiado miedo. A los muy chiquitos la oscuridad los puede inquietar."),
       ("¿Haunted Mansion tiene altura mínima?","No. Pueden subir todos."),
       ("¿Cuándo hay menos fila en Haunted Mansion?","A media tarde suele tener menos espera.")]),
 dict(u=False, slug="expedition-everest", p="AK", foto="expedition-everest-16616700773.jpg",
  alt="La montaña de Expedition Everest en Animal Kingdom",
  tit="Expedition Everest: altura, el Yeti y cuándo ir",
  h1="Expedition Everest en Animal Kingdom: altura mínima, cuánto asusta y cuándo ir",
  desc="Expedition Everest pide 112 cm, tiene un tramo hacia atrás a oscuras y el Yeti. Para quién es, cuándo ir y qué cambió con la fila individual.",
  bajada="La montaña rusa del Yeti: 112 cm, un tramo hacia atrás a oscuras y ya sin fila individual.",
  cuerpo="""<p><strong>Expedition Everest es la montaña rusa del Himalaya en Animal Kingdom: pide 112 cm, dura unos 3 minutos y medio, y tiene un tramo hacia atrás a oscuras antes de cruzarse con el Yeti.</strong> Entra en el Lightning Lane Multi Pass. Desde septiembre de 2026 ya no tiene fila individual (Single Rider).</p>
<h2>La ficha</h2>
"""+tabla([("Parque y zona","Animal Kingdom, Asia"),("Tipo","Montaña rusa"),("Altura mínima","112 cm (44 pulgadas)"),("Intensidad","Fuerte: caídas y un tramo hacia atrás a oscuras"),("¿Asusta?","El Yeti puede asustar a los chicos"),("Duración","Unos 3 minutos y medio"),("Fila rápida","Lightning Lane Multi Pass"),("Fila individual","Ya no tiene: terminó en septiembre de 2026")])+f"""
<h2>¿Para quién es?</h2>
<p>Para los que disfrutan las montañas rusas con historia. No tiene loops, pero sí una caída fuerte y el tramo hacia atrás en la oscuridad, que es lo que más sorprende. Si un chico se asusta con monstruos, avísenle del Yeti.</p>
<p>¿Alguien no llega a los 112 cm? El {RS} resuelve. La {ALT} les muestra el resto.</p>
<h2>Cuándo ir</h2>
<p>Temprano, pero no como primera atracción del día: a primera hora conviene Avatar Flight of Passage o el safari. Con Multi Pass, resérvenla para la media mañana. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>En Asia también está Kali River Rapids (97 cm), donde se mojan. Todo el parque, en {lkD("AK")}.</p>""",
  faq=[("¿Cuánto hay que medir para Expedition Everest?","112 cm (44 pulgadas)."),
       ("¿Expedition Everest tiene Single Rider?","Ya no: la fila individual terminó en septiembre de 2026."),
       ("¿Expedition Everest va hacia atrás?","Sí, tiene un tramo hacia atrás a oscuras.")]),
 dict(u=False, slug="kilimanjaro-safaris", p="AK", foto="kilimanjaro-safaris-elephants.jpg",
  alt="Elefantes en la sabana de Kilimanjaro Safaris, Animal Kingdom",
  tit="Kilimanjaro Safaris: a qué hora ir y qué se ve",
  h1="Kilimanjaro Safaris en Animal Kingdom: a qué hora ir para ver más animales",
  desc="Kilimanjaro Safaris no tiene altura mínima y dura unos 18 minutos. Por qué conviene ir a primera hora, qué se ve y cómo usarla en el Multi Pass.",
  bajada="El safari en camión de Animal Kingdom: sin altura mínima, 18 minutos y animales más activos a la mañana.",
  cuerpo="""<p><strong>Kilimanjaro Safaris es un paseo de unos 18 minutos en camión por una sabana africana con animales de verdad: no tiene altura mínima y es para toda la familia.</strong> Vayan a primera hora: con el fresco de la mañana, los animales están más activos. Lleven la cámara a mano.</p>
<h2>La ficha</h2>
"""+tabla([("Parque y zona","Animal Kingdom, Africa"),("Tipo","Paseo en camión de safari"),("Altura mínima","Ninguna: pueden subir todos"),("Intensidad","Suave: pequeños sacudones del camino"),("Duración","Unos 18 minutos"),("Fila rápida","Lightning Lane Multi Pass")])+f"""
<h2>¿Para quién es?</h2>
<p>Para todos, de los bebés a los abuelos. No asusta: lo único son los sacudones del camino de tierra. Cada vuelta es distinta, porque depende de dónde estén los animales ese día.</p>
<h2>Cuándo ir</h2>
<p>A primera hora, cuando los animales se mueven más. Si tienen la entrada anticipada del hotel de Disney, combínenla con Avatar Flight of Passage. Con Multi Pass, resérvenla temprano. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Al lado está Gorilla Falls Exploration Trail, un sendero a pie a su ritmo, y Festival of the Lion King, un show de unos 30 minutos. Todo el parque, en {lkD("AK")}.</p>""",
  faq=[("¿A qué hora conviene ir a Kilimanjaro Safaris?","A primera hora: con el fresco de la mañana, los animales están más activos."),
       ("¿Cuánto dura Kilimanjaro Safaris?","Unos 18 minutos."),
       ("¿Kilimanjaro Safaris tiene altura mínima?","No. Pueden subir todos.")]),
 dict(u=False, slug="remys-ratatouille-adventure", p="EPCOT", foto="epcot-france-pavilion-by-ckramer.jpg",
  alt="El pabellón de Francia en EPCOT, donde está Remy's Ratatouille Adventure",
  tit="Remy's Ratatouille Adventure: altura, fila y Single Rider",
  h1="Remy's Ratatouille Adventure en EPCOT: sin altura mínima, fila individual y cuándo ir",
  desc="Remy's Ratatouille Adventure no tiene altura mínima, dura unos 4 minutos y medio y tiene fila individual. Para quién es y cómo evitar la espera.",
  bajada="El paseo 3D del pabellón de Francia: sin altura mínima, de las más pedidas de EPCOT y con fila individual.",
  cuerpo="""<p><strong>Remy's Ratatouille Adventure es un paseo 3D sin rieles por una cocina de París, en el pabellón de Francia de EPCOT: no tiene altura mínima y dura unos 4 minutos y medio.</strong> Es de las más pedidas del parque, así que conviene el Multi Pass. Si no les importa separarse, tiene fila individual (Single Rider).</p>
<h2>La ficha</h2>
"""+tabla([("Parque y zona","EPCOT, World Showcase (Francia)"),("Tipo","Paseo a oscuras, sin rieles, en 3D"),("Altura mínima","Ninguna: pueden subir todos"),("Intensidad","Suave, con tramos oscuros"),("Duración","Unos 4 minutos y medio"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas"),("Fila individual","Sí (Single Rider)")])+f"""
<h2>¿Para quién es?</h2>
<p>Para toda la familia. Van del tamaño de una rata por la cocina y el comedor, con anteojos 3D. Es tranquila y divertida, ideal para los más chicos.</p>
<h2>Cuándo ir</h2>
<p>Con Multi Pass, elíjanla entre las primeras. Sin fila rápida, la fila individual es la mejor opción si no les importa subir separados. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Después, una vuelta por World Showcase: a pocos pasos está Frozen Ever After, en Noruega. Todo EPCOT, en {lkD("EPCOT")}.</p>""",
  faq=[("¿Remy's Ratatouille Adventure tiene altura mínima?","No. Pueden subir todos."),
       ("¿Remy tiene Single Rider?","Sí, tiene fila individual."),
       ("¿Cuánto dura Remy's Ratatouille Adventure?","Unos 4 minutos y medio.")]),
 dict(u=False, slug="toy-story-mania", p="HS", foto="toy-story-mania-disney-s-hollywood-studios-1.jpg",
  alt="La entrada de Toy Story Mania! en Toy Story Land, Hollywood Studios",
  tit="Toy Story Mania!: sin altura y con fila rápida que vuela",
  h1="Toy Story Mania! en Hollywood Studios: sin altura mínima y su fila rápida se agota enseguida",
  desc="Toy Story Mania! no tiene altura mínima y es un juego de tiro en 3D que gusta a todos. Por qué su fila rápida se agota y cuándo ir.",
  bajada="El juego de tiro en 3D de Toy Story Land: sin altura mínima, para todas las edades y con fila rápida que vuela.",
  cuerpo="""<p><strong>Toy Story Mania! es un juego de tiro en 3D en Toy Story Land: no tiene altura mínima, no asusta y gusta a todas las edades.</strong> Entra en el Lightning Lane Multi Pass, pero su fila rápida se agota muy rápido: si la quieren, resérvenla de las primeras.</p>
<h2>La ficha</h2>
"""+tabla([("Parque y zona","Hollywood Studios, Toy Story Land"),("Tipo","Juego interactivo en 3D"),("Altura mínima","Ninguna: pueden subir todos"),("Intensidad","Suave: no asusta"),("Fila rápida","Lightning Lane Multi Pass; se agota rápido")])+f"""
<h2>¿Para quién es?</h2>
<p>Para todos, y sobre todo para los chicos: compiten por puntos con un lanzador mientras el carrito pasa de un juego a otro. Los grandes terminan tan enganchados como los chicos.</p>
<h2>Cuándo ir</h2>
<p>Con Multi Pass, temprano en la lista de reservas, junto con Slinky Dog Dash. Sin fila rápida, a la apertura o al final del día. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Al lado están Slinky Dog Dash (97 cm) y Alien Swirling Saucers (81 cm). La {ALT} les dice a qué llega cada uno. Todo el parque, en {lkD("HS")}.</p>""",
  faq=[("¿Toy Story Mania! tiene altura mínima?","No. Pueden subir todos."),
       ("¿Toy Story Mania! da miedo?","No. Es un juego de tiro en 3D, tranquilo, para todas las edades."),
       ("¿Toy Story Mania! entra en el Multi Pass?","Sí, pero su fila rápida se agota muy rápido: resérvenla de las primeras.")]),
 dict(u=True, slug="incredible-hulk-coaster", p="IOA", foto="incrediblehulkentrance.jpg",
  alt="La entrada de The Incredible Hulk Coaster en Marvel Super Hero Island, Islands of Adventure",
  tit="Hulk Coaster: altura, inversiones y cuándo ir",
  h1="The Incredible Hulk Coaster: altura mínima, 7 inversiones y el mejor momento",
  desc="La Hulk pide 138 cm, la altura más alta de Orlando, y tiene lanzamiento y 7 inversiones. Para quién es, casilleros y por qué conviene de noche.",
  bajada="La montaña rusa que más altura pide en Orlando: 138 cm, lanzamiento, 7 inversiones y mejor de noche.",
  cuerpo="""<p><strong>The Incredible Hulk Coaster es la montaña rusa que más altura pide en todo Orlando: 138 cm.</strong> Arranca con un lanzamiento en subida y tiene 7 inversiones. Hay que dejar las cosas en un casillero, con detector de metales. Acepta Express y tiene fila individual (Single Rider), y se disfruta especialmente de noche.</p>
<h2>La ficha</h2>
"""+tabla([("Parque y zona","Islands of Adventure, Marvel Super Hero Island"),("Tipo","Montaña rusa lanzada, con inversiones"),("Altura mínima","138 cm (54 pulgadas)"),("Intensidad","Fuerte: 7 inversiones"),("Casilleros","Sí, con detector de metales"),("Express","Sí"),("Fila individual","Sí (Single Rider)")])+f"""
<h2>¿Para quién es?</h2>
<p>Para fanáticos de las montañas rusas fuertes. Con 138 cm, deja afuera a muchos chicos que ya suben a casi todo lo demás. {U["CS"]}</p>
<p>Para saber cuántos centímetros le faltan a cada uno, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>De noche, con la montaña rusa iluminada sobre la laguna, es cuando más se disfruta. Con Express o por la fila individual se ahorra tiempo. Antes de pagar el Express, {U["EXP"]}.</p>
<h2>Para seguir el día</h2>
<p>En la misma isla están The Amazing Adventures of Spider-Man (102 cm), para toda la familia, y Doctor Doom's Fearfall (133 cm), una caída libre. Todo el parque, en {U["lk"]("IOA")}.</p>""",
  faq=[("¿Cuánto hay que medir para la Hulk?","138 cm (54 pulgadas). Es la altura más alta que pide una atracción en Orlando."),
       ("¿Cuántas inversiones tiene la Hulk?","Siete, después de un lanzamiento en subida."),
       ("¿Cuándo conviene subir a la Hulk?","De noche, cuando está iluminada. Con Express o fila individual se ahorra tiempo.")]),
]
PQD = {"MK": "/blog/mejores-atracciones-magic-kingdom/", "EPCOT": "/blog/mejores-atracciones-epcot/", "HS": "/blog/mejores-atracciones-hollywood-studios/", "AK": "/blog/mejores-atracciones-animal-kingdom/"}
for a in A:
    if a["u"]:
        rel = [U["PQ"][a["p"]][0], "/blog/alturas-minimas-universal-orlando/", "/blog/express-pass-universal-hoteles/"]; ci = U["CIERRE"]
    else:
        rel = [PQD[a["p"]], "/blog/alturas-minimas-disney/", "/blog/vale-la-pena-lightning-lane/"]
        ci = D["cierre"](a["p"]) if a["p"] in D["FUENTES"] else D["cierre"]("HS").replace(D["FUENTES"]["HS"], '<a rel="noopener" target="_blank" href="https://magicguides.com/best-magic-kingdom-rides/">MagicGuides</a>')
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": rel, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]], "cierre": ci}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
