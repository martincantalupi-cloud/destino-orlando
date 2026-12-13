"""Guías por atracción, tanda 2 (EPCOT, Hollywood Studios, Animal Kingdom). Base: conocimiento/atracciones-disney.md.
Correr desde la raíz del repo."""
import json, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parent
ALT = '<a href="/herramientas/a-que-atracciones-llega-mi-hijo/">calculadora de alturas</a>'
RS = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres (Rider Switch)</a>'
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
PQ = {"EPCOT": ("/blog/mejores-atracciones-epcot/", "las mejores atracciones de EPCOT"),
      "HS": ("/blog/mejores-atracciones-hollywood-studios/", "las mejores atracciones de Hollywood Studios"),
      "AK": ("/blog/mejores-atracciones-animal-kingdom/", "las mejores atracciones de Animal Kingdom")}
FUENTES = {"EPCOT": '<a rel="noopener" target="_blank" href="https://magicguides.com/best-epcot-attractions/">MagicGuides</a> y <a rel="noopener" target="_blank" href="https://wanderingindisney.com/2026/10/30/epcot-attraction-rankings/">Wandering in Disney</a>',
           "HS": '<a rel="noopener" target="_blank" href="https://magicguides.com/best-hollywood-studios-rides/">MagicGuides</a> y <a rel="noopener" target="_blank" href="https://touringplans.com/hollywood-studios/attractions/star-wars-rise-of-the-resistance">TouringPlans</a>',
           "AK": '<a rel="noopener" target="_blank" href="https://magicguides.com/best-animal-kingdom-rides/">MagicGuides</a> y <a rel="noopener" target="_blank" href="https://mousehacking.com/blog/best-animal-kingdom-rides">Mouse Hacking</a>'}
def cierre(p):
    return ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
            'href="https://disneyworld.disney.go.com/faq/parks/height-requirements/">tabla oficial de alturas de Disney</a>, '
            f'{FUENTES[p]}, y la lista de Lightning Lane de <a rel="noopener" target="_blank" href="https://www.resortsgal.com/lightning-lanes/attractions">ResortsGal</a>) '
            'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
            'seguido: antes de viajar, denle una última mirada a la web oficial.')
def tabla(f): return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in f) + "</tbody></table>"
def lk(p): return f'<a href="{PQ[p][0]}">{PQ[p][1]}</a>'

A = [
 dict(slug="guardians-of-the-galaxy-cosmic-rewind", p="EPCOT", foto="guardians-of-the-galaxy-cosmic-rewind-at-epcot.jpg",
  alt="El edificio de Guardians of the Galaxy: Cosmic Rewind en EPCOT",
  tit="Guardians of the Galaxy Cosmic Rewind: altura y fila",
  h1="Guardians of the Galaxy: Cosmic Rewind: altura mínima, qué se siente y cuándo ir",
  desc="Cosmic Rewind pide 107 cm: montaña rusa cubierta con autos que giran 360° y un lanzamiento hacia atrás. Para quién es, cuándo ir y cómo funciona su fila hoy.",
  bajada="La montaña rusa de EPCOT con autos que giran: 107 cm, lanzamiento hacia atrás y fila normal, sin cola virtual.",
  cuerpo=f"""<p><strong>Guardians of the Galaxy: Cosmic Rewind es la montaña rusa cubierta de EPCOT: pide 107 cm, dura poco menos de 4 minutos y los autos giran sobre sí mismos para que miren siempre hacia la escena.</strong> Ya no tiene cola virtual: se hace la fila normal o se paga el Lightning Lane Single Pass. Lo mejor es ir temprano.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","EPCOT, World Discovery"),("Tipo","Montaña rusa cubierta, con autos que giran 360°"),("Altura mínima","107 cm (42 pulgadas)"),("Intensidad","Fuerte: lanzamiento hacia atrás y giros"),("Duración","Poco menos de 4 minutos"),("Fila rápida","Lightning Lane Single Pass, se paga aparte")])}
<h2>¿Para quién es?</h2>
<p>Para los que disfrutan las montañas rusas. No tiene loops, pero el lanzamiento hacia atrás y los giros del auto la hacen intensa. Si alguien se marea con facilidad, que lo piense dos veces.</p>
<p>¿El más chico no llega a los 107 cm? Usen el {RS}. Para ver a qué otras atracciones llega, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>A primera hora. En EPCOT conviene hacer las atracciones grandes a la mañana y dejar World Showcase, la vuelta al mundo por países, para la tarde y la noche. Si prefieren no madrugar, el Single Pass asegura el horario: lean {LL} antes de pagarlo.</p>
<h2>Para seguir el día</h2>
<p>En la misma zona está Test Track (102 cm), con una fila individual (Single Rider) muy confiable. Del otro lado del parque, Remy's Ratatouille Adventure y Frozen Ever After, sin altura mínima. Todo EPCOT, en {lk("EPCOT")}.</p>""",
  faq=[("¿Cuánto hay que medir para Cosmic Rewind?","107 cm (42 pulgadas)."),
       ("¿Cosmic Rewind todavía tiene cola virtual?","No. Ya tiene fila normal. También se puede pagar el Lightning Lane Single Pass."),
       ("¿Cosmic Rewind tiene loops?","No, pero tiene un lanzamiento hacia atrás y los autos giran 360°, así que se siente intensa.")]),
 dict(slug="rise-of-the-resistance", p="HS", foto="rise-of-the-resistance-entrance-48512194827.jpg",
  alt="La entrada de Star Wars: Rise of the Resistance en Galaxy's Edge, Hollywood Studios",
  tit="Rise of the Resistance: altura, fila y Single Rider",
  h1="Star Wars: Rise of the Resistance: altura mínima, fila y cómo ahorrar tiempo",
  desc="Rise of the Resistance pide 102 cm y es la atracción con más espera de Hollywood Studios. Qué se siente, para quién es, el truco del Single Rider y cuándo ir.",
  bajada="La atracción con más espera de Hollywood Studios: 102 cm, una experiencia larga y un Single Rider que ayuda.",
  cuerpo=f"""<p><strong>Star Wars: Rise of the Resistance es la atracción con más espera de Hollywood Studios: pide 102 cm y combina vehículos sin rieles, un simulador y pequeñas caídas.</strong> Para no perder la mañana en la fila hay dos caminos: pagar el Lightning Lane Single Pass o usar la fila individual (Single Rider), que a veces hasta saltea las escenas previas.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Hollywood Studios, Star Wars: Galaxy's Edge"),("Tipo","Atracción a oscuras, sin rieles, con simulador y caídas"),("Altura mínima","102 cm (40 pulgadas)"),("Intensidad","Media: oscura, pequeñas caídas y sonido fuerte"),("Fila rápida","Lightning Lane Single Pass, se paga aparte"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Para toda la familia que llegue a los 102 cm, sean o no fanáticos de la saga. Es oscura y ruidosa, con caídas cortas: a los chicos sensibles al sonido fuerte puede costarles.</p>
<p>Si el más chico no llega, el {RS} resuelve. Y para ver de un vistazo a qué llega, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>Es la de más espera del parque, así que sin fila rápida conviene llegar a la apertura. Si en su grupo no les molesta subir separados, la fila individual ahorra mucho tiempo. Para decidir si pagar el Single Pass, lean {LL}.</p>
<h2>Para seguir el día</h2>
<p>En Galaxy's Edge también está Millennium Falcon: Smugglers Run (97 cm), donde pilotean la nave. Cerca, en Toy Story Land, Slinky Dog Dash. Todo el parque, en {lk("HS")}.</p>""",
  faq=[("¿Cuánto hay que medir para Rise of the Resistance?","102 cm (40 pulgadas)."),
       ("¿Rise of the Resistance tiene Single Rider?","Sí. La fila individual ahorra mucho tiempo y a veces saltea las escenas previas."),
       ("¿Rise of the Resistance entra en el Multi Pass?","No. Su fila rápida es un Lightning Lane Single Pass que se paga aparte.")]),
 dict(slug="slinky-dog-dash", p="HS", foto="slinky-dog-dash-sunset.jpg",
  alt="La montaña rusa Slinky Dog Dash al atardecer en Toy Story Land, Hollywood Studios",
  tit="Slinky Dog Dash: altura, fila y Lightning Lane",
  h1="Slinky Dog Dash: altura mínima y por qué conviene elegirla primera en el Multi Pass",
  desc="Slinky Dog Dash pide 97 cm y es la montaña rusa familiar de Toy Story Land. Por qué es la que más tiempo ahorra con el Multi Pass y cuándo ir sin fila rápida.",
  bajada="La montaña rusa familiar de Toy Story Land: 97 cm y la que más tiempo ahorra con el Multi Pass.",
  cuerpo=f"""<p><strong>Slinky Dog Dash es la montaña rusa familiar de Toy Story Land: pide 97 cm, tiene dos lanzamientos y no da miedo.</strong> Es la que más tiempo ahorra con el Lightning Lane Multi Pass (unos 40 minutos) y sus reservas se agotan enseguida: si compran el Multi Pass para Hollywood Studios, elíjanla primera.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Hollywood Studios, Toy Story Land"),("Tipo","Montaña rusa familiar, con lanzamientos"),("Altura mínima","97 cm (38 pulgadas)"),("Intensidad","Media: no asusta y no es de las más intensas"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas")])}
<h2>¿Para quién es?</h2>
<p>Es una de las mejores primeras montañas rusas: divertida, al aire libre y sin oscuridad. Si a los chicos les gustó Seven Dwarfs Mine Train en Magic Kingdom, esta les va a encantar.</p>
<p>¿Alguno no llega a los 97 cm? En la misma zona está Alien Swirling Saucers, que pide 81 cm, y con el {RS} el resto de la familia sube sin volver a hacer la fila. La {ALT} les muestra todo lo que pueden hacer.</p>
<h2>Cuándo ir</h2>
<p>Con Multi Pass, elíjanla primera al reservar. Sin fila rápida, vayan a la apertura o al final del día. De noche, con las luces, se ve hermosa. Para decidir si pagar, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Toy Story Mania!, al lado, no tiene altura mínima y gusta a todos, pero su fila rápida también se agota rápido. Todo el parque, en {lk("HS")}.</p>""",
  faq=[("¿Cuánto hay que medir para Slinky Dog Dash?","97 cm (38 pulgadas)."),
       ("¿Slinky Dog Dash da miedo?","No. Tiene dos lanzamientos y curvas, pero es al aire libre y no es de las más intensas."),
       ("¿Conviene Slinky Dog Dash en el Multi Pass?","Sí: es la que más tiempo ahorra (unos 40 minutos) y se agota enseguida. Elíjanla primera.")]),
 dict(slug="tower-of-terror-disney", p="HS", foto="the-twilight-zone-tower-of-terror-2024.jpg",
  alt="El edificio de Tower of Terror en Sunset Boulevard, Hollywood Studios",
  tit="Tower of Terror en Disney: altura, miedo y fila",
  h1="Tower of Terror en Hollywood Studios: altura mínima, cuánto asusta y cómo evitar la fila",
  desc="Tower of Terror pide 102 cm: un ascensor que cae 13 pisos en un orden distinto cada vez. Para quién es, cuánto asusta y por qué reservarla temprano en el Multi Pass.",
  bajada="El ascensor que cae 13 pisos: 102 cm, de las que más asustan, y su fila rápida se agota temprano.",
  cuerpo=f"""<p><strong>The Twilight Zone Tower of Terror es un ascensor de hotel embrujado que sube y cae 13 pisos, en un orden distinto cada vez: pide 102 cm y es de las atracciones que más asustan de Disney.</strong> Entra en el Lightning Lane Multi Pass, pero se agota temprano: si la quieren con fila rápida, resérvenla apenas puedan.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Hollywood Studios, Sunset Boulevard"),("Tipo","Caída libre en ascensor"),("Altura mínima","102 cm (40 pulgadas)"),("Intensidad","Fuerte: oscura, con caídas de 13 pisos en orden al azar"),("Fila rápida","Lightning Lane Multi Pass; se agota temprano")])}
<h2>¿Para quién es?</h2>
<p>Para los que se animan a las caídas. La historia del hotel y la oscuridad suman suspenso, y las caídas sorprenden porque nunca se sabe cuándo vienen. A los chicos que no les gusta el vértigo, mejor dejarla para otro viaje.</p>
<p>Si alguien no llega o no quiere subir, el {RS} sirve también para eso. Para revisar alturas, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>Su fila rápida se agota temprano, así que con Multi Pass resérvenla de las primeras. Sin fila rápida, vayan a la apertura o a última hora. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Enfrente está Rock 'n' Roller Coaster Starring The Muppets (122 cm), la montaña rusa a oscuras con loops del parque. Todo Hollywood Studios, en {lk("HS")}.</p>""",
  faq=[("¿Cuánto hay que medir para Tower of Terror?","102 cm (40 pulgadas)."),
       ("¿Tower of Terror da mucho miedo?","Es de las que más asustan de Disney: oscura, con caídas de 13 pisos en un orden distinto cada vez."),
       ("¿Tower of Terror entra en el Multi Pass?","Sí, pero su fila rápida se agota temprano. Resérvenla de las primeras.")]),
 dict(slug="avatar-flight-of-passage", p="AK", foto="avatar-flight-of-passage-33825577724.jpg",
  alt="La entrada de Avatar Flight of Passage en Pandora, Animal Kingdom",
  tit="Avatar Flight of Passage: altura, fila y cuándo ir",
  h1="Avatar Flight of Passage: altura mínima, qué se siente y la mejor hora para ir",
  desc="Flight of Passage pide 112 cm: un simulador 3D en el que vuelan sobre Pandora. Para quién es, cuándo hay menos fila y si conviene el Single Pass.",
  bajada="El simulador de vuelo de Pandora: 112 cm, la más pedida de Animal Kingdom y un plan para la fila.",
  cuerpo=f"""<p><strong>Avatar Flight of Passage es un simulador 3D en el que vuelan sobre Pandora: pide 112 cm y es la atracción más pedida de Animal Kingdom.</strong> Si tienen la entrada anticipada del hotel de Disney, empiecen el día acá. Si no, vayan al final del día o paguen el Lightning Lane Single Pass.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Animal Kingdom, Pandora"),("Tipo","Simulador 3D de vuelo"),("Altura mínima","112 cm (44 pulgadas)"),("Intensidad","Media: picadas y efectos sensoriales"),("Fila rápida","Lightning Lane Single Pass, se paga aparte")])}
<h2>¿Para quién es?</h2>
<p>Para casi todos los que llegan a los 112 cm. No es una montaña rusa: van sentados como en una moto, con la pantalla adelante, y las picadas se sienten en el cuerpo. A quien se marea con los simuladores le puede costar.</p>
<p>Si el más chico no llega, en Pandora tienen Na'vi River Journey, un paseo en bote sin altura mínima. Con el {RS}, el resto sube sin volver a hacer la fila. La {ALT} les muestra el resto.</p>
<h2>Cuándo ir</h2>
<p>Con hotel de Disney, aprovechen la media hora de entrada anticipada y vayan directo. Sin eso, al final del día suele bajar la espera. Para decidir si pagar el Single Pass, {LL}.</p>
<h2>Para seguir el día</h2>
<p>Después, Na'vi River Journey en la misma zona. A la mañana temprano, Kilimanjaro Safaris, cuando los animales están más activos. Todo el parque, en {lk("AK")}.</p>""",
  faq=[("¿Cuánto hay que medir para Flight of Passage?","112 cm (44 pulgadas)."),
       ("¿Flight of Passage marea?","Es un simulador 3D con picadas. A quienes se marean con los simuladores les puede costar."),
       ("¿Cuándo hay menos fila en Flight of Passage?","Con la entrada anticipada del hotel de Disney, a primera hora. Si no, al final del día.")]),
 dict(slug="frozen-ever-after", p="EPCOT", foto="frozen-ever-after-epcot-02.jpg",
  alt="La entrada de Frozen Ever After en el pabellón de Noruega, EPCOT",
  tit="Frozen Ever After en EPCOT: altura, si moja y fila",
  h1="Frozen Ever After en EPCOT: sin altura mínima, si moja y cómo evitar la fila",
  desc="Frozen Ever After no tiene altura mínima, dura unos 5 minutos y puede mojar un poco. Para quién es y por qué conviene reservarla con el Multi Pass.",
  bajada="El paseo en bote del pabellón de Noruega: sin altura mínima, puede mojar un poco y su fila es larga.",
  cuerpo=f"""<p><strong>Frozen Ever After es un paseo en bote por el pabellón de Noruega de EPCOT: no tiene altura mínima, dura unos 5 minutos y puede mojar un poco cuando baja por unas cascaditas.</strong> La espera suele ser larga, así que conviene reservarla con el Lightning Lane Multi Pass.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","EPCOT, World Showcase (Noruega)"),("Tipo","Paseo a oscuras en bote"),("Altura mínima","Ninguna: pueden subir todos"),("Intensidad","Suave, con tramos oscuros"),("¿Moja?","Puede mojar un poco: baja por cascaditas"),("Duración","Unos 5 minutos"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas")])}
<h2>¿Para quién es?</h2>
<p>Para toda la familia, y sobre todo para los más chicos. Es tranquila, con una bajada corta hacia el final. Si algún chico se asusta con la oscuridad, avísenle antes: hay tramos oscuros.</p>
<h2>Cuándo ir</h2>
<p>Como la fila es larga casi todo el día, lo más práctico es el Multi Pass. Si no lo compran, vayan a última hora o apenas abre World Showcase. Para decidir, {LL}.</p>
<h2>Para seguir el día</h2>
<p>A pocos pasos, en el pabellón de Francia, está Remy's Ratatouille Adventure, también sin altura mínima y con fila individual. Y para los que llegan a los 107 cm, Cosmic Rewind del otro lado del parque. La {ALT} les dice a qué llega cada uno. Todo EPCOT, en {lk("EPCOT")}.</p>""",
  faq=[("¿Frozen Ever After tiene altura mínima?","No. Pueden subir todos."),
       ("¿Frozen Ever After moja?","Puede mojar un poco: el bote baja por unas cascaditas."),
       ("¿Conviene Frozen Ever After en el Multi Pass?","Sí. Su espera suele ser larga y está entre las más buscadas del Multi Pass.")]),
]
for a in A:
    rel = [PQ[a["p"]][0], "/blog/alturas-minimas-disney/", "/blog/vale-la-pena-lightning-lane/"]
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": rel, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]], "cierre": cierre(a["p"])}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
