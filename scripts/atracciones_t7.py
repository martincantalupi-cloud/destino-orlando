"""Guías por atracción, tanda 7 (16 dic 2026): "it's a small world" (Magic Kingdom). Arma ficha + cuerpo en scripts/notas/ y corre nota_nueva.py.
Datos de Ana (16 dic): web oficial de Disney (cualquier altura, paseo en bote de unos 10 minutos por Fantasyland, la canción en muchos idiomas),
TouringPlans (carga continua: rara vez más de una hora de espera, lo normal 25 a 40 minutos; fila casi toda bajo techo y con aire acondicionado;
funciona con lluvia; sin bajadas; abre en Early Entry y en las noches extendidas; un bote para silla de ruedas, con scooter hay que pasar a una silla;
Multi Pass, aunque hay mejores para reservar antes), The Mouse For Less (10 min 30 s; escalón para bajar al bote, asientos bajos; aire acondicionado),
WDWMagic (inaugurada el 1 de octubre de 1971; pasar del scooter a la silla de ruedas).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
MK = '<a href="/blog/mejores-atracciones-magic-kingdom/">las mejores atracciones de Magic Kingdom</a>'
CHICOS = '<a href="/blog/disney-con-chicos-de-2-a-6-anos/">Disney con chicos de 2 a 6 años</a>'
PETER = '<a href="/blog/peter-pans-flight/">Peter Pan\'s Flight</a>'
PIRATES = '<a href="/blog/pirates-of-the-caribbean-disney/">Pirates of the Caribbean</a>'
ABUELOS = '<a href="/blog/abuelos-en-disney/">Disney con abuelos</a>'
LLUVIA = '<a href="/blog/lluvia-disney-universal-orlando/">qué hacer cuando llueve</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://disneyworld.disney.go.com/attractions/magic-kingdom/its-a-small-world/">página oficial de la atracción</a> '
          'y la ficha de <a rel="noopener" target="_blank" href="https://touringplans.com/blog/five-things-to-know-about-its-a-small-world/">TouringPlans</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-magic-kingdom/", "/blog/peter-pans-flight/", "/blog/disney-con-chicos-de-2-a-6-anos/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

A = [
 dict(slug="its-a-small-world-disney", foto="its-a-small-world-at-magic-kingdom-florida.jpg",
  alt="La entrada de it's a small world en Magic Kingdom, con el cartel de un bote lleno de chicos y luces en el borde",
  tit="\"it's a small world\" en Disney: cuánto dura y cuándo ir",
  h1="\"it's a small world\" en Magic Kingdom: cuánto dura, si vale la pena y cuándo ir",
  desc="\"it's a small world\" es el paseo en bote de Fantasyland: sin altura mínima, unos 10 minutos con aire acondicionado. Cuándo ir y si conviene el Multi Pass.",
  bajada="Diez minutos en bote, con aire acondicionado y la canción que nadie se saca de la cabeza. Para toda la familia, a cualquier altura.",
  cuerpo=f"""<p><strong>"it's a small world" es el paseo en bote de Fantasyland: no tiene altura mínima, dura unos 10 minutos y no tiene bajadas. La fila es casi toda bajo techo y con aire acondicionado, y las esperas suelen ser de 25 a 40 minutos.</strong> Es la vuelta al mundo en miniatura de Magic Kingdom: cientos de muñecos vestidos con trajes de cada país cantan la misma canción en muchos idiomas. Los más chicos la aman; los grandes salen tarareándola todo el día.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Fantasyland"),("Tipo","Paseo en bote bajo techo, por escenas de todo el mundo"),("Altura mínima","No tiene: suben todos"),("Intensidad","Muy suave: sin bajadas ni sustos"),("¿Moja?","No"),("Duración","Unos 10 minutos"),("Fila rápida","Lightning Lane Multi Pass"),("Silla de ruedas","Hay un bote para subir sin dejar la silla; con scooter, hay que pasar a una silla de ruedas")])}
<h2>¿Vale la pena?</h2>
<p>Sí, sobre todo con chicos de menos de 8 años y con abuelos. Es una de las atracciones que abrieron con el parque, en 1971, y sigue siendo de las que más fotos y sonrisas sacan. No es emocionante para un adolescente, pero son 10 minutos sentados, al fresco y sin fila al sol, y eso en Orlando vale oro.</p>
<p>Para bebés también funciona: no hay oscuridad que asuste, ni ruidos fuertes, ni bajadas. Más de uno se duerme a la mitad del paseo. Más ideas para esa edad, en {CHICOS}.</p>
<h2>Cuándo ir</h2>
<p>Como los botes no paran nunca de cargar, la fila avanza rápido y rara vez pasa de una hora, aun en días llenos. Nuestra recomendación: <strong>déjenla para el mediodía o la primera hora de la tarde</strong>, cuando el calor aprieta y los chicos piden un descanso. La fila con aire acondicionado y el paseo sentados son el mejor recreo del parque.</p>
<p>También es buen plan para un chaparrón: funciona con lluvia y la fila está bajo techo. Lo tienen todo en {LLUVIA}.</p>
<p>Si duermen en un hotel de Disney, abre en la media hora temprana y en las noches extendidas, cuando la espera casi no existe.</p>
<h2>¿Conviene el Multi Pass?</h2>
<p>Entra en el Lightning Lane Multi Pass, pero en general no es la mejor elección para las primeras reservas: la fila común avanza rápido. Úsenlo primero en las que se agotan o tienen esperas largas, como Peter Pan's Flight o Seven Dwarfs Mine Train, y sumen esta más tarde si todavía hay lugar. Antes de pagar, lean {LL}.</p>
<h2>Con silla de ruedas o cochecito</h2>
<p>Para subir al bote hay que pasar un borde bajo y bajar un escalón, y los asientos son bajitos. Hay un bote preparado para subir sin dejar la silla de ruedas; con scooter, hay que pasar a una silla de ruedas común. El cochecito queda en el estacionamiento de cochecitos, antes de la fila. Más consejos para quien camina poco, en {ABUELOS}.</p>
<h2>Muy cerca</h2>
<p>A pocos pasos está {PETER}, otra para cualquier altura, aunque con fila mucho más larga. Y si después quieren otro paseo en bote, {PIRATES} está en Adventureland hasta el 10 de enero de 2027. Todo el parque, en {MK}.</p>""",
  faq=[("¿Cuánto dura \"it's a small world\" en Disney World?","Unos 10 minutos, sentados en un bote, por escenas de todo el mundo."),
       ("¿\"it's a small world\" tiene altura mínima?","No: suben todos, bebés incluidos. No tiene bajadas ni sustos y no moja."),
       ("¿Cuánto se espera en \"it's a small world\"?","En general entre 25 y 40 minutos, y rara vez más de una hora: los botes cargan sin parar. La fila es casi toda bajo techo y con aire acondicionado."),
       ("¿Conviene usar el Multi Pass en \"it's a small world\"?","Entra en el Multi Pass, pero la fila común avanza rápido. Conviene guardar las primeras reservas para las que tienen esperas más largas, como Peter Pan's Flight.")]),
]

for a in A:
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]],
             "cierre": CIERRE}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
