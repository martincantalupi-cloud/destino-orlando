"""Guías por atracción, tanda 3 (Universal). Base: conocimiento/atracciones-universal.md y la guía de alturas de Universal.
Correr desde la raíz del repo."""
import json, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parent
ALT = '<a href="/herramientas/a-que-atracciones-llega-mi-hijo/">calculadora de alturas</a>'
EXP = '<a href="/blog/express-pass-universal-hoteles/">qué hoteles incluyen el Express</a>'
CS = ('Universal tiene cambio de padres (Child Swap) en las atracciones con altura mínima: un adulto espera con el chico en una zona aparte '
      'y después cambian, sin volver a hacer la fila. Funciona igual que el <a href="/blog/cambio-de-padres-rider-switch/">Rider Switch de Disney</a>.')
ACOMP = 'Entre la altura mínima y los 122 cm, el chico tiene que subir con un acompañante de 14 años o más.'
PQ = {"IOA": ("/blog/mejores-atracciones-islands-of-adventure/", "las mejores atracciones de Islands of Adventure"),
      "USF": ("/blog/mejores-atracciones-universal-studios-florida/", "las mejores atracciones de Universal Studios"),
      "EU": ("/blog/mejores-atracciones-epic-universe/", "las mejores atracciones de Epic Universe")}
def lk(p): return f'<a href="{PQ[p][0]}">{PQ[p][1]}</a>'
def tabla(f): return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in f) + "</tbody></table>"
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (las guías oficiales de seguridad de Universal para '
          '<a rel="noopener" target="_blank" href="https://www.universalorlando.com/contentdata/uor/en/us/files/Documents/universal-orlando-riders-guide.pdf">Universal Studios e Islands of Adventure</a> y para '
          '<a rel="noopener" target="_blank" href="https://www.universalorlando.com/contentdata/uor/en/us/files/Documents/epic-universe-guide-for-safety-and-accessibility.pdf">Epic Universe</a>, '
          'la <a rel="noopener" target="_blank" href="https://www.universalorlando.com/web/en/us/tickets-packages/express-passes/index.html">página oficial del Express</a>, '
          '<a rel="noopener" target="_blank" href="https://orlandoinformer.com/universal/single-riders-lines/">Orlando Informer</a> y '
          '<a rel="noopener" target="_blank" href="https://www.undercovertourist.com/blog/universal-orlando-height-requirements/">Undercover Tourist</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Universal cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
A = [
 dict(slug="jurassic-world-velocicoaster", p="IOA", foto="velocicoaster-2.jpg", alt="La montaña rusa Jurassic World VelociCoaster en Islands of Adventure",
  tit="VelociCoaster: altura, velocidad y lockers",
  h1="Jurassic World VelociCoaster: altura mínima, qué tan fuerte es y cómo prepararse",
  desc="VelociCoaster pide 130 cm, llega a 113 km/h y tiene 4 inversiones. Para quién es, cómo funcionan los casilleros obligatorios y cuándo ir.",
  bajada="La montaña rusa más fuerte de Islands of Adventure: 130 cm, dos lanzamientos y casillero obligatorio.",
  cuerpo=f"""<p><strong>Jurassic World VelociCoaster es la montaña rusa más intensa de Islands of Adventure: pide 130 cm, tiene dos lanzamientos, 4 inversiones y llega a 113 km/h (70 millas).</strong> Antes de la fila hay que dejar todo en un casillero, con detector de metales. Acepta Express y tiene fila individual (Single Rider).</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Islands of Adventure, Jurassic Park"),("Tipo","Montaña rusa lanzada, con inversiones"),("Altura mínima","130 cm (51 pulgadas)"),("Intensidad","Fuerte: 4 inversiones y hasta 113 km/h"),("Casilleros","Obligatorios, con detector de metales"),("Express","Sí"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Solo para fanáticos de las montañas rusas fuertes. Tiene una subida en forma de sombrero de copa de 47 metros (155 pies) y la sensación de ir colgado en las inversiones. Si alguien dudó en la Hulk, esta es todavía más.</p>
<p>130 cm deja afuera a muchos chicos. {CS} Para ver a qué atracciones llega cada uno, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>Temprano o con Express. Calculen unos minutos extra para el casillero antes de entrar a la fila. Si van solos o no les importa subir separados, la fila individual ahorra mucho tiempo. Antes de pagar el Express, miren {EXP}.</p>
<h2>Para seguir el día</h2>
<p>En la misma zona están Pteranodon Flyers (para chicos) y Jurassic Park River Adventure, que moja mucho. Todo el parque, en {lk("IOA")}.</p>""",
  faq=[("¿Cuánto hay que medir para VelociCoaster?","130 cm (51 pulgadas)."),
       ("¿Hay que dejar las cosas en un casillero para VelociCoaster?","Sí. El casillero es obligatorio y hay detector de metales antes de la fila."),
       ("¿VelociCoaster tiene Single Rider?","Sí, y también acepta Universal Express.")]),
 dict(slug="hagrids-magical-creatures-motorbike-adventure", p="IOA", foto="hagrid-s-magical-creatures-motorbike-adventure-3.jpg",
  alt="La montaña rusa de Hagrid's Magical Creatures Motorbike Adventure en Hogsmeade, Islands of Adventure",
  tit="Hagrid's: altura, sin Express y cómo evitar la fila",
  h1="Hagrid's Magical Creatures Motorbike Adventure: altura mínima y cómo hacerla sin Express",
  desc="Hagrid's pide 122 cm y no acepta Express, ni siquiera el de los hoteles. Cuándo ir, moto o sidecar, y cómo usar la fila individual.",
  bajada="La montaña rusa de las motos de Hogsmeade: 122 cm, sin Express y con un plan para la fila.",
  cuerpo=f"""<p><strong>Hagrid's Magical Creatures Motorbike Adventure es la montaña rusa en moto de Hogsmeade: pide 122 cm, tiene un tramo hacia atrás y no acepta Express, ni siquiera el Express Unlimited que viene con los hoteles de Universal.</strong> Para no perder la mañana, vayan apenas abre Islands of Adventure o usen la fila individual (Single Rider).</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Islands of Adventure, Hogsmeade"),("Tipo","Montaña rusa, con un tramo hacia atrás"),("Altura mínima","122 cm (48 pulgadas)"),("Intensidad","Media a fuerte"),("Casilleros","Sí"),("Express","No acepta Express"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Para familias con chicos que ya pasaron los 122 cm y disfrutan las montañas rusas. No tiene inversiones, pero sí un tramo hacia atrás que sorprende. Se elige entre ir en la moto o en el sidecar: son dos formas distintas de vivirla, y muchos la repiten para probar la otra.</p>
<p>{CS} Para revisar alturas, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>Apenas abre el parque. Como no tiene Express, su fila es de las más largas de todo Universal. Para saber qué incluye cada hotel de Universal, miren {EXP}.</p>
<h2>Para seguir el día</h2>
<p>En Hogsmeade también están Flight of the Hippogriff, una montaña rusa familiar, y Harry Potter and the Forbidden Journey, dentro del castillo. Todo el parque, en {lk("IOA")}.</p>""",
  faq=[("¿Cuánto hay que medir para Hagrid's?","122 cm (48 pulgadas)."),
       ("¿Hagrid's acepta Express?","No. Ni el Express que se compra ni el Express Unlimited de los hoteles de Universal."),
       ("¿Cuál es la mejor forma de hacer Hagrid's sin tanta fila?","Ir apenas abre el parque o usar la fila individual (Single Rider).")]),
 dict(slug="escape-from-gringotts", p="USF", foto="gringotts-dragon-42428008435.jpg",
  alt="El dragón sobre el banco de Gringotts en Diagon Alley, Universal Studios",
  tit="Escape from Gringotts: altura, 3D y cuándo ir",
  h1="Harry Potter and the Escape from Gringotts: altura mínima, qué se siente y cuándo ir",
  desc="Escape from Gringotts pide 107 cm: montaña rusa a oscuras con escenas 3D en Diagon Alley. Para quién es, el Single Rider y la mejor hora.",
  bajada="La montaña rusa a oscuras de Diagon Alley: 107 cm, escenas 3D y fila que crece al mediodía.",
  cuerpo=f"""<p><strong>Harry Potter and the Escape from Gringotts es una montaña rusa a oscuras con escenas en 3D, adentro del banco de Diagon Alley: pide 107 cm, acepta Express y tiene fila individual (Single Rider).</strong> Su fila es de las más largas del mediodía: vayan a primera hora o antes de las 11.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Universal Studios Florida, Diagon Alley"),("Tipo","Montaña rusa a oscuras, con escenas 3D"),("Altura mínima","107 cm (42 pulgadas)"),("Intensidad","Media a fuerte: giros y caídas"),("Casilleros","Sí"),("Express","Sí"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Es más una atracción oscura con mucha historia que una montaña rusa extrema: tiene caídas y giros, pero el centro son las escenas con pantallas y anteojos 3D. A quien se marea con el 3D le puede costar.</p>
<p>{CS} {ACOMP} Para ver a qué llega cada uno, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>A primera hora o antes de las 11. La fila individual suele estar abierta y va más rápido, pero se saltea parte de la fila temática, que vale la pena ver al menos una vez. Antes de pagar el Express, {EXP}.</p>
<h2>Para seguir el día</h2>
<p>Desde Diagon Alley sale el Hogwarts Express hacia Islands of Adventure (hace falta entrada Park-to-Park). En el parque, Revenge of the Mummy es la siguiente para los que llegan a 122 cm. Todo el parque, en {lk("USF")}.</p>""",
  faq=[("¿Cuánto hay que medir para Escape from Gringotts?","107 cm (42 pulgadas)."),
       ("¿Gringotts es una montaña rusa?","Sí, a oscuras y con escenas 3D. Tiene giros y caídas, pero no es de las más extremas."),
       ("¿Gringotts tiene Single Rider?","Sí. Suele estar abierto y ahorra tiempo, aunque se saltea parte de la fila temática.")]),
 dict(slug="mario-kart-bowsers-challenge", p="EU", foto="super-nintendo-world-epic-universe-orlando-florida.jpg",
  alt="La entrada de Super Nintendo World en Epic Universe",
  tit="Mario Kart en Epic Universe: altura y cómo se juega",
  h1="Mario Kart: Bowser's Challenge en Epic Universe: altura mínima y cómo se juega",
  desc="Mario Kart: Bowser's Challenge pide 102 cm y se juega con realidad aumentada. Cómo funciona, para quién es, el Express de Epic y la fila individual.",
  bajada="La carrera con realidad aumentada de Super Nintendo World: 102 cm, giros y un sistema que cuesta la primera vez.",
  cuerpo=f"""<p><strong>Mario Kart: Bowser's Challenge es una atracción a oscuras con realidad aumentada en Super Nintendo World, dentro de Epic Universe: pide 102 cm y se juega tirando caparazones mientras el kart gira y va hacia atrás por momentos.</strong> Tiene fila individual (Single Rider) y acepta el Express de Epic, que se compra aparte.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Epic Universe, Super Nintendo World"),("Tipo","Atracción a oscuras con realidad aumentada"),("Altura mínima","102 cm (40 pulgadas)"),("Intensidad","Media: giros y tramos hacia atrás"),("Express","Sí, el de Epic, que se compra aparte"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Para toda la familia que llegue a 102 cm, sobre todo si en casa juegan Mario Kart. El sistema tarda un poco en entenderse: no se frustren si en la primera vuelta no suman muchos puntos.</p>
<p>{CS} {ACOMP} Si el más chico no llega, en la misma zona está Yoshi's Adventure, un paseo lento que pide 87 cm. La {ALT} les muestra todo.</p>
<h2>Cuándo ir</h2>
<p>A primera hora o con Express. Ojo: en Epic Universe el Express se compra aparte siempre, aunque duerman en Helios Grand; lo explicamos en {EXP}. Si no les importa subir separados, la fila individual ahorra tiempo.</p>
<h2>Para seguir el día</h2>
<p>En Super Nintendo World también está Mine-Cart Madness, en la zona de Donkey Kong, que es más brusca de lo que parece. Todo el parque, en {lk("EU")}.</p>""",
  faq=[("¿Cuánto hay que medir para Mario Kart en Epic Universe?","102 cm (40 pulgadas)."),
       ("¿Mario Kart: Bowser's Challenge tiene Express?","Sí, el Express de Epic Universe, que se compra aparte. El Express de los hoteles no sirve en Epic."),
       ("¿Mario Kart marea?","Tiene giros y tramos hacia atrás, con intensidad media. A quien se marea fácil le puede costar.")]),
 dict(slug="stardust-racers", p="EU", foto="stardust-racers-in-twilight.jpg",
  alt="La montaña rusa Stardust Racers al atardecer en Epic Universe",
  tit="Stardust Racers: altura, lockers y qué tan fuerte es",
  h1="Stardust Racers en Epic Universe: altura mínima, qué tan fuerte es y cómo ir",
  desc="Stardust Racers pide 122 cm: dos montañas rusas que corren juntas, con lanzamiento e inversión. Para quién es, casilleros obligatorios, Express y fila individual.",
  bajada="La montaña rusa doble de Celestial Park: 122 cm, lanzamiento, una inversión y casillero obligatorio.",
  cuerpo=f"""<p><strong>Stardust Racers son dos montañas rusas que corren una al lado de la otra en Celestial Park, el corazón de Epic Universe: pide 122 cm, tiene lanzamiento y una inversión, y hay que dejar todo en un casillero antes de entrar.</strong> Es muy intensa, pero vale probarla al menos una vez si les gustan las montañas rusas.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Epic Universe, Celestial Park"),("Tipo","Montaña rusa doble, con lanzamiento"),("Altura mínima","122 cm (48 pulgadas)"),("Intensidad","Fuerte: lanzamiento y una inversión"),("Casilleros","Obligatorios: hay que guardar todo"),("Express","Sí, el de Epic, que se compra aparte"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Para los que aman las montañas rusas. Los dos trenes se cruzan y parece que van a chocar, y esa sensación es parte de la gracia. Si alguien de la familia prefiere algo más tranquilo, en el mismo parque está Constellation Carousel, sin altura mínima.</p>
<p>{CS} Para ver a qué llega cada uno, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>De noche, con el parque iluminado, es espectacular. Para hacerla sin mucha fila, temprano, con el Express de Epic (que se compra aparte, ver {EXP}) o por la fila individual.</p>
<h2>Para seguir el día</h2>
<p>Desde Celestial Park se entra a los demás mundos del parque: Super Nintendo World, el de Harry Potter, Isle of Berk y Dark Universe. Todo, en {lk("EU")}.</p>""",
  faq=[("¿Cuánto hay que medir para Stardust Racers?","122 cm (48 pulgadas)."),
       ("¿Hay que dejar las cosas en un casillero para Stardust Racers?","Sí, hay que guardar todo antes de entrar a la fila."),
       ("¿Stardust Racers tiene inversiones?","Una, además del lanzamiento. Es de las más intensas de Epic Universe.")]),
 dict(slug="battle-at-the-ministry", p="EU", foto="skylineof-wizarding-world-ministry-of-magic-at-night.jpg",
  alt="El mundo de Harry Potter, Ministry of Magic, iluminado de noche en Epic Universe",
  tit="Battle at the Ministry: altura y qué se siente",
  h1="Harry Potter and the Battle at the Ministry: altura mínima, qué se siente y cuándo ir",
  desc="Battle at the Ministry pide 102 cm y es una atracción a oscuras intensa, con giros, caídas y sacudones. Para quién es, la fila temática y cuándo ir.",
  bajada="La atracción de Harry Potter en Epic Universe: 102 cm, pero intensa, con una fila que vale la pena.",
  cuerpo=f"""<p><strong>Harry Potter and the Battle at the Ministry es la atracción del mundo de Harry Potter en Epic Universe: pide 102 cm, pero es intensa, con giros, caídas, inclinaciones fuertes y sacudones.</strong> La fila temática es parte de la experiencia: calculen tiempo extra. Tiene fila individual (Single Rider) y acepta el Express de Epic, que se compra aparte.</p>
<h2>La ficha</h2>
{tabla([("Parque y zona","Epic Universe, The Wizarding World of Harry Potter: Ministry of Magic"),("Tipo","Atracción a oscuras"),("Altura mínima","102 cm (40 pulgadas)"),("Intensidad","Fuerte: giros, caídas, inclinación y sacudones"),("Express","Sí, el de Epic, que se compra aparte"),("Fila individual","Sí (Single Rider)")])}
<h2>¿Para quién es?</h2>
<p>Que pida solo 102 cm no quiere decir que sea suave: es de las más movidas del parque. Para chicos sensibles a los sacudones, mejor que la conozcan por los relatos de los grandes. Para los fanáticos de la saga, es imperdible.</p>
<p>{CS} {ACOMP} Para revisar alturas, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>Temprano, o con el Express de Epic, que se compra aparte aunque duerman en Helios Grand (lo explicamos en {EXP}). Muchos la quieren repetir para ver lo que se perdieron la primera vez.</p>
<h2>Para seguir el día</h2>
<p>En el mismo mundo hay dos opciones de comida rápida muy buscadas y el show Le Cirque Arcanus. Todo el parque, en {lk("EU")}.</p>""",
  faq=[("¿Cuánto hay que medir para Battle at the Ministry?","102 cm (40 pulgadas)."),
       ("¿Battle at the Ministry es tranquila?","No. Aunque pide solo 102 cm, tiene giros, caídas, inclinaciones fuertes y sacudones."),
       ("¿Battle at the Ministry tiene Single Rider?","Sí, y acepta el Express de Epic Universe, que se compra aparte.")]),
]
for a in A:
    rel = [PQ[a["p"]][0], "/blog/alturas-minimas-universal-orlando/", "/blog/express-pass-universal-hoteles/"]
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": rel, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]], "cierre": CIERRE}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
