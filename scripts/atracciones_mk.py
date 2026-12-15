"""Guías por atracción (Magic Kingdom, tanda 1). Arma ficha + cuerpo en scripts/notas/ y corre nota_nueva.py.
Datos: conocimiento/atracciones-disney.md (base de Ana) y las guías de alturas. Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
ALT = '<a href="/herramientas/a-que-atracciones-llega-mi-hijo/">calculadora de alturas</a>'
RS = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres (Rider Switch)</a>'
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
MK = '<a href="/blog/mejores-atracciones-magic-kingdom/">las mejores atracciones de Magic Kingdom</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://disneyworld.disney.go.com/faq/parks/height-requirements/">tabla oficial de alturas de Disney</a>, '
          'las guías de <a rel="noopener" target="_blank" href="https://magicguides.com/list-of-magic-kingdom-rides/">MagicGuides</a> '
          'y la lista de Lightning Lane de <a rel="noopener" target="_blank" href="https://www.resortsgal.com/lightning-lanes/attractions">ResortsGal</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-magic-kingdom/", "/blog/alturas-minimas-disney/", "/blog/cambio-de-padres-rider-switch/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

A = [
 dict(slug="seven-dwarfs-mine-train", foto="seven-dwarfs-mine-train-magic-kingdom-1.jpg",
  alt="El tren minero de Seven Dwarfs Mine Train sale de una curva entre árboles en Fantasyland, con pasajeros levantando los brazos",
  tit="Seven Dwarfs Mine Train: altura, filas y cuándo ir",
  h1="Seven Dwarfs Mine Train: altura mínima, filas y el mejor momento para subir",
  desc="Seven Dwarfs Mine Train en Magic Kingdom: pide 97 cm, dura unos 3 minutos y no entra en el Multi Pass. Cuándo ir, para quién es y qué hacer si el más chico no llega.",
  bajada="La montaña rusa familiar más pedida de Magic Kingdom: 97 cm, Single Pass aparte y una regla de oro para la fila.",
  cuerpo=f"""<p><strong>Seven Dwarfs Mine Train es la montaña rusa familiar de Fantasyland: pide 97 cm, dura unos 3 minutos y su fila rápida se compra aparte, porque no entra en el Multi Pass.</strong> Si quieren hacerla sin pagar extra, vayan apenas abre el parque: es el momento con menos espera de todo el día.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Fantasyland"),("Tipo","Montaña rusa familiar"),("Altura mínima","97 cm (38 pulgadas)"),("Intensidad","Media: caídas rápidas y algunos tramos oscuros"),("Duración","Unos 3 minutos"),("Fila rápida","Lightning Lane Single Pass, se paga aparte (no entra en el Multi Pass)")])}
<h2>¿Para quién es?</h2>
<p>Es la primera montaña rusa de verdad de muchos chicos. Tiene bajadas rápidas y curvas, pero nada de loops ni caídas enormes. Si su hijo ya subió a la Barnstormer (89 cm) y le gustó, esta es el paso siguiente.</p>
<p>¿El más chico todavía no llega a los 97 cm? Pidan el {RS} en la entrada: un adulto espera con él mientras el resto sube, y después cambian sin volver a hacer la fila. Para saber a qué otras atracciones llega, usen la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>Apenas abre el parque. Más tarde, la espera crece rápido. Si se alojan en un hotel de Disney, usen la media hora de entrada anticipada para hacerla primera.</p>
<p>Si prefieren dormir un poco más, el Single Pass les asegura la hora. Antes de pagarlo, lean {LL}: en días tranquilos, llegando temprano, no hace falta.</p>
<h2>Para seguir el día</h2>
<p>Al lado tienen The Many Adventures of Winnie the Pooh y Under the Sea, dos paseos tranquilos sin altura mínima. Peter Pan's Flight queda a pocos pasos y suele tener fila larga y lenta: buena candidata para el Multi Pass. El resto del parque, en {MK}.</p>""",
  faq=[("¿Cuánto tiene que medir un chico para Seven Dwarfs Mine Train?","97 cm (38 pulgadas). Si no llega, pueden usar el cambio de padres para que el resto de la familia suba sin volver a hacer la fila."),
       ("¿Seven Dwarfs Mine Train entra en el Multi Pass?","No. Su fila rápida es un Lightning Lane Single Pass que se paga aparte, por persona."),
       ("¿Cuál es el mejor momento para subir a Seven Dwarfs Mine Train?","Apenas abre Magic Kingdom. Es cuando menos espera tiene en todo el día.")]),
 dict(slug="space-mountain-disney", foto="space-mountain-in-the-magic-kingdom-in-2021.jpg",
  alt="La cúpula blanca de Space Mountain en Tomorrowland, Magic Kingdom",
  tit="Space Mountain en Disney: altura, miedo y cuándo ir",
  h1="Space Mountain en Magic Kingdom: altura, cuánto asusta y cuándo ir",
  desc="Space Mountain pide 112 cm y es una montaña rusa totalmente a oscuras. Qué se siente, para quién es, cuándo hay menos fila y cómo usar el Multi Pass.",
  bajada="La montaña rusa a oscuras de Tomorrowland: 112 cm, curvas cerradas y menos fila a la mañana.",
  cuerpo=f"""<p><strong>Space Mountain es una montaña rusa totalmente a oscuras en Tomorrowland: pide 112 cm, dura unos 3 minutos y entra en el Lightning Lane Multi Pass.</strong> No es la más rápida del parque, pero la oscuridad hace que cada caída y cada curva se sientan más fuertes de lo que son.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Tomorrowland"),("Tipo","Montaña rusa a oscuras"),("Altura mínima","112 cm (44 pulgadas)"),("Intensidad","Fuerte: oscuridad total, caídas y curvas cerradas"),("Duración","Unos 3 minutos"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas")])}
<h2>¿Para quién es?</h2>
<p>Para chicos que ya disfrutaron Big Thunder Mountain o Seven Dwarfs y quieren algo más. Si a alguien le da miedo la oscuridad o no le gustan las sacudidas, mejor que la deje para otro viaje: no se ve nada y los movimientos llegan sin aviso.</p>
<p>Si el más chico no llega a los 112 cm, usen el {RS}. Y para ver de un vistazo a qué atracciones llega, tienen la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>A la mañana hay menos espera. Como está entre las más buscadas del Multi Pass, conviene elegirla entre las primeras al reservar. Disney está probando una fila individual (Single Rider) solo algunas veces: si la ven abierta, aprovéchenla, pero no cuenten con ella.</p>
<h2>Para seguir el día</h2>
<p>En la misma zona está TRON Lightcycle / Run, más intensa todavía, y el PeopleMover, un paseo tranquilo en tren elevado que pasa por adentro de Space Mountain y es ideal de noche. Todo el parque, en {MK}.</p>""",
  faq=[("¿Cuánto hay que medir para Space Mountain?","112 cm (44 pulgadas)."),
       ("¿Space Mountain da miedo?","Es una montaña rusa totalmente a oscuras, con caídas y curvas cerradas. No tiene loops, pero la oscuridad la hace sentir más intensa. A los chicos que no les gusta la oscuridad suele no gustarles."),
       ("¿Space Mountain tiene Lightning Lane?","Sí, entra en el Lightning Lane Multi Pass y es de las más buscadas: elíjanla entre las primeras.")]),
 dict(slug="tron-lightcycle-run", foto="tron-lightcycle-run.jpg",
  alt="El techo iluminado de TRON Lightcycle / Run en Tomorrowland, Magic Kingdom",
  tit="TRON Lightcycle / Run: altura, velocidad y cómo subir",
  h1="TRON Lightcycle / Run: altura mínima, qué se siente y cómo evitar la fila",
  desc="TRON Lightcycle / Run pide 122 cm y acelera de 0 a 96 km/h en 2,5 segundos. Para quién es, cuándo ir y por qué los fuegos artificiales son el mejor momento.",
  bajada="La montaña rusa más rápida de Magic Kingdom: 122 cm, de 0 a 96 km/h en 2,5 segundos y un truco con los fuegos.",
  cuerpo=f"""<p><strong>TRON Lightcycle / Run es la montaña rusa más intensa de Magic Kingdom: pide 122 cm, acelera de 0 a 96 km/h (60 millas) en 2,5 segundos y se maneja sentados como en una moto.</strong> Su fila rápida es un Single Pass que se paga aparte. El mejor momento para hacerla sin pagar es durante los fuegos artificiales, cuando la fila suele bajar.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Tomorrowland"),("Tipo","Montaña rusa lanzada, con tramos a oscuras"),("Altura mínima","122 cm (48 pulgadas)"),("Intensidad","Fuerte: lanzamiento de 0 a 96 km/h en 2,5 s y caídas grandes"),("Duración","Unos 2 minutos"),("Fila rápida","Lightning Lane Single Pass, se paga aparte")])}
<h2>¿Para quién es?</h2>
<p>Para los que aman la adrenalina. El arranque es lo más fuerte: un empujón seco hacia adelante. Si en su familia hay alguien que dudó en Space Mountain, esta va a ser más intensa.</p>
<p>Ojo con la altura: 122 cm deja afuera a muchos chicos de primaria. Usen la {ALT} para ver cuánto les falta, y el {RS} para que nadie se quede sin subir.</p>
<h2>Cuándo ir</h2>
<p>Durante los fuegos artificiales de la noche la espera suele bajar, porque mucha gente está mirando el castillo. Si los fuegos son lo que más les importa, hagan la fila justo antes o paguen el Single Pass: lean {LL} para decidir.</p>
<h2>Para seguir el día</h2>
<p>Space Mountain queda al lado y es la otra montaña rusa fuerte de Tomorrowland. Para bajar un cambio, el PeopleMover está a pocos pasos. El resto del parque, en {MK}.</p>""",
  faq=[("¿Cuánto hay que medir para TRON?","122 cm (48 pulgadas)."),
       ("¿Qué tan rápida es TRON Lightcycle / Run?","Acelera de 0 a 96 km/h (60 millas por hora) en 2,5 segundos, con tramos a oscuras y caídas grandes."),
       ("¿Cuándo hay menos fila en TRON?","Durante los fuegos artificiales de la noche la espera suele bajar. Si no, la alternativa es pagar el Lightning Lane Single Pass.")]),
 dict(slug="big-thunder-mountain-railroad", foto="big-thunder-mountain-railroad-2.jpg",
  alt="El tren minero de Big Thunder Mountain Railroad entre las rocas rojas de Frontierland",
  tit="Big Thunder Mountain: altura, si moja y cuándo ir",
  h1="Big Thunder Mountain Railroad: altura mínima, si moja y cuándo hay menos fila",
  desc="Big Thunder Mountain pide 97 cm, dura unos 3 minutos y puede mojar un poco. Para quién es, cuándo ir y cómo usarla en el Multi Pass.",
  bajada="La montaña rusa del oeste en Frontierland: 97 cm, curvas y bajadas, y puede mojar un poco.",
  cuerpo=f"""<p><strong>Big Thunder Mountain Railroad es la montaña rusa del oeste en Frontierland: pide 97 cm, dura unos 3 minutos y entra en el Lightning Lane Multi Pass.</strong> Tiene curvas cerradas y bajadas bruscas, y en un tramo pasa bajo una cascada que puede mojar un poco. A primera hora la espera es mínima.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Frontierland"),("Tipo","Montaña rusa"),("Altura mínima","97 cm (38 pulgadas)"),("Intensidad","Media: curvas cerradas y bajadas bruscas"),("¿Moja?","Puede mojar un poco: pasa bajo una cascada"),("Duración","Unos 3 minutos"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas")])}
<h2>¿Para quién es?</h2>
<p>Pide la misma altura que Seven Dwarfs Mine Train, pero se siente más larga y con más sacudones. Si a los chicos les gustó la de los enanitos, esta es la siguiente. Reabrió en mayo de 2026 con vía nueva.</p>
<p>¿Alguien no llega a los 97 cm? El {RS} resuelve. Para ver el resto de las alturas, la {ALT}.</p>
<h2>Cuándo ir</h2>
<p>A primera hora, cuando la espera es mínima. Si la reservan en el Multi Pass, elíjanla entre las primeras, porque es de las más buscadas. De noche, con el paisaje iluminado, también vale la pena.</p>
<h2>Para seguir el día</h2>
<p>En Frontierland y Adventureland, a pocos pasos, están <a href="/blog/tianas-bayou-adventure/">Tiana's Bayou Adventure</a> (102 cm; moja, sobre todo adelante) y <a href="/blog/pirates-of-the-caribbean-disney/">Pirates of the Caribbean</a>, un paseo en bote sin altura mínima. Todo el parque, en {MK}.</p>""",
  faq=[("¿Cuánto hay que medir para Big Thunder Mountain?","97 cm (38 pulgadas), lo mismo que Seven Dwarfs Mine Train."),
       ("¿Big Thunder Mountain moja?","Puede mojar un poco: en un tramo pasa bajo una cascada."),
       ("¿Big Thunder Mountain entra en el Multi Pass?","Sí, y está entre las más buscadas: elíjanla entre las primeras al reservar.")]),
 dict(slug="peter-pans-flight", foto="peter-pan-s-flight-at-magic-kingdom.jpg",
  alt="La entrada de Peter Pan's Flight en Fantasyland, Magic Kingdom",
  tit="Peter Pan's Flight: sin altura mínima y con mucha fila",
  h1="Peter Pan's Flight: sin altura mínima, ideal para los más chicos (y con mucha fila)",
  desc="Peter Pan's Flight no tiene altura mínima y es de las mejores para chicos de 2 a 5 años. Por qué su fila es tan lenta y cómo resolverla con el Multi Pass.",
  bajada="Un vuelo suspendido sobre Londres, sin altura mínima: de las favoritas de los más chicos y con una fila lentísima.",
  cuerpo=f"""<p><strong>Peter Pan's Flight es un paseo en un barco que vuela colgado del techo, sobre una Londres de noche: no tiene altura mínima, dura unos 3 minutos y es de las mejores atracciones para chicos de 2 a 5 años.</strong> El problema es la fila, larga y lenta todo el día. Por eso es una de las mejores para reservar con el Lightning Lane Multi Pass.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Fantasyland"),("Tipo","Paseo a oscuras, en barco suspendido"),("Altura mínima","Ninguna: pueden subir todos"),("Intensidad","Suave: tramos oscuros y pequeñas bajadas"),("Duración","Unos 3 minutos"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas")])}
<h2>¿Para quién es?</h2>
<p>Para toda la familia, y sobre todo para los más chicos: pueden subir los bebés en brazos. Es oscura, pero tranquila, y la sensación de ir volando sobre la ciudad gusta a todas las edades.</p>
<h2>Cuándo ir</h2>
<p>La fila avanza muy despacio, así que sin fila rápida se pierde mucho tiempo. Lo más práctico es reservarla con el Multi Pass y elegirla entre las primeras. Si no lo compran, vayan apenas abre el parque. Lean {LL} para decidir si les conviene pagarlo.</p>
<h2>Para seguir el día</h2>
<p>Muy cerca están "it's a small world", ideal al mediodía para descansar con aire acondicionado, y Seven Dwarfs Mine Train, si los chicos llegan a los 97 cm. ¿No saben a qué llegan? La {ALT} se los dice en un segundo. Todo el parque, en {MK}.</p>""",
  faq=[("¿Peter Pan's Flight tiene altura mínima?","No. Pueden subir todos, incluso los bebés en brazos."),
       ("¿Por qué Peter Pan's Flight tiene tanta fila?","La fila avanza muy despacio y la atracción es de las favoritas de las familias. Por eso conviene reservarla con el Lightning Lane Multi Pass."),
       ("¿Peter Pan's Flight da miedo?","No. Es un paseo suave, con tramos oscuros y bajadas pequeñas, pensado para los más chicos.")]),
]

for a in A:
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]],
             "cierre": CIERRE}
    cuerpo = a["cuerpo"].replace("{{foto " + a["foto"] + " |", "{{foto " + a["foto"] + " |")
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(cuerpo)
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
