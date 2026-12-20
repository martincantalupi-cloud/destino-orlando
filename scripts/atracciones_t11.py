"""Guías por atracción, tanda 11 (20 dic 2026): MEN IN BLACK Alien Attack (Universal Studios Florida), segunda del grupo de
Universal Studios (plan SEO del 18 dic). Arma ficha + cuerpo en scripts/notas/, corre nota_nueva.py y suma la atracción a la guía
de Universal Studios y a la tabla de atracciones.
Datos de Ana (20 dic): web oficial de Universal (107 cm / 42"; menores de 122 cm / 48" con un acompañante; zona World Expo;
simulador con movimiento para grupos de seis; Universal Express), Undercover Tourist (4 min; Express; mejores horas: las dos primeras
y las dos últimas; el botón rojo al final; los extraterrestres devuelven el tiro y hacen girar el vehículo), TouringPlans (5 min,
Child Swap; ficha y nota "Getting to know": Single Rider, Express, vehículos de 6, otro vehículo en la vía de al lado, el auto con más
puntos gana, blancos chicos y lejanos valen más, giros que pueden marear, lockers gratis, vehículos accesibles con silla de ruedas
común y desde scooter hay que pasar a silla), The Mouse For Less (abrió el 18 abr 2000; 4 min; 10 a 50 min de espera; Single Rider,
Express y Child Swap; puntaje máximo 999.999; sin foto del paseo; lockers obligatorios), Discover Universal (blog oficial, 5 trucos:
mantener el gatillo apretado, los blancos chicos y escondidos valen más, insistir en un mismo blanco, la luz azul arriba del otro
vehículo, apretar primero el botón rojo da 100.000 puntos), WDW News Today (refacción del 1 al 16 jun 2026: niebla nueva, algunos
extraterrestres nuevos, blancos y sonido renovados; el paseo es el mismo).
Foto: zona de carga de los vehículos de entrenamiento (Jeremy Thompson, CC BY 2.0, ya guardada).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
WEB = R.parent / "web"
US = '<a href="/blog/mejores-atracciones-universal-studios-florida/">las mejores atracciones de Universal Studios Orlando</a>'
MOMIA = '<a href="/blog/revenge-of-the-mummy-universal/">Revenge of the Mummy</a>'
ALT = '<a href="/blog/alturas-minimas-universal-orlando/">las alturas mínimas de Universal</a>'
EXP = '<a href="/blog/express-pass-universal-hoteles/">los hoteles con Express gratis</a>'
CP = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://www.universalorlando.com/web/en/us/things-to-do/rides-attractions/men-in-black-alien-attack">página oficial de la atracción</a>, '
          'los <a rel="noopener" target="_blank" href="https://blog.discoveruniversal.com/extras/5-tips-for-men-in-black">trucos del blog de Universal</a> '
          'y la ficha de <a rel="noopener" target="_blank" href="https://www.themouseforless.com/universal-orlando-resort/universal-studios/men-in-black-alien-attack/">The Mouse For Less</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Universal cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-universal-studios-florida/", "/blog/revenge-of-the-mummy-universal/", "/blog/alturas-minimas-universal-orlando/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

SLUG = "men-in-black-alien-attack"
A = dict(foto="men-in-black-alien-attack-1.jpg",
  alt="Zona de carga de MEN IN BLACK Alien Attack: familias haciendo la última parte de la fila junto a los vehículos de seis asientos con pistolas láser, bajo un cartel de Training Vehicle Loading Zone",
  tit="MEN IN BLACK Alien Attack: trucos para ganar y cuándo ir",
  h1="MEN IN BLACK Alien Attack en Universal Studios Orlando: cómo sumar más puntos, altura mínima y cuándo ir",
  desc="Disparan a extraterrestres y compiten con el auto de al lado: 107 cm, 4 minutos, los 5 trucos para ganar y a qué hora hay menos fila.",
  bajada="Disparan a extraterrestres por Nueva York y compiten con el auto de al lado. Altura, si marea y los trucos para sacar más puntos.",
  cuerpo=f"""<p><strong>MEN IN BLACK Alien Attack es un juego de disparar a extraterrestres sobre un vehículo que gira, para chicos de 107 cm en adelante. Dura unos 4 minutos, cada uno tiene su pistola láser y su marcador, y al final gana el auto que sumó más puntos. La fila suele andar entre 10 y 50 minutos; lo más corto, en las dos primeras y las dos últimas horas del parque.</strong> Es de las pocas atracciones donde toda la familia juega a la vez, y casi todos salen pidiendo la revancha.</p>
<p>Está en la zona de World Expo, al fondo del parque, y funciona desde el año 2000. En junio de 2026 tuvo una refacción corta: sumó niebla, algunos extraterrestres nuevos, blancos renovados y mejor sonido. El paseo es el mismo de siempre.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Universal Studios Florida, zona de World Expo"),("Tipo","Paseo oscuro interactivo: se dispara y se suman puntos"),("Altura mínima","107 cm (42 pulgadas); menores de 122 cm suben con un adulto"),("Intensidad","Media: el vehículo gira de golpe cuando les «aciertan»"),("Duración","Unos 4 minutos"),("Vehículo","Autos de 6 personas que compiten con otro en la vía de al lado"),("Fila rápida","Universal Express y fila individual (Single Rider)"),("Cambio de padres","Sí (Child Swap)"),("Silla de ruedas","Hay vehículos para subir en silla de ruedas común; desde un scooter hay que pasar a silla"),("Cosas sueltas","Van a los lockers gratis de la entrada")])}
<h2>Cómo funciona</h2>
<p>La historia es simple: son reclutas en entrenamiento y la primera práctica se convierte en una misión de verdad por las calles de Nueva York. Cada asiento tiene una pistola láser y un marcador propio. Cada extraterrestre que tocan suma puntos y reacciona con un efecto, y los extraterrestres también disparan: si les dan, el vehículo gira sin control por unos segundos.</p>
<p>En paralelo va otro auto con seis personas más, y los dos se tiran entre ellos. Al final, el marcador dice cuál de los dos autos ganó y qué tal les fue a cada uno. Es ideal para hermanos que compiten por todo.</p>
<h2>Cinco trucos para sumar más puntos</h2>
<ol>
<li><strong>No suelten el gatillo.</strong> Disparar sin parar suma más, porque se aciertan más blancos.</li>
<li><strong>Busquen los extraterrestres chicos y lejanos.</strong> Valen mucho más que los grandes que tienen enfrente. Hay varios escondidos entre los arbustos, después de la emboscada.</li>
<li><strong>Insistan con uno.</strong> Rinde más disparar al mismo extraterrestre hasta que desaparece que repartir tiros entre varios.</li>
<li><strong>Apunten al otro auto.</strong> Arriba del vehículo de al lado hay una lucecita azul que titila: si le dan, suman muchos puntos y lo hacen girar.</li>
<li><strong>Sean los primeros en apretar el botón rojo.</strong> Cerca del final les piden apretar un botón rojo para terminar con el extraterrestre gigante. El primero de cada auto que lo aprieta se lleva 100.000 puntos extra.</li>
</ol>
<p>El puntaje máximo es de 999.999 y cada vuelta es distinta, así que es de las atracciones que más ganas dan de repetir.</p>
<h2>¿Marea o asusta?</h2>
<p>No es una montaña rusa: no hay caídas ni velocidad. Lo que puede molestar son los giros, que llegan de golpe cuando los extraterrestres les aciertan. A quien se marea fácil en las tazas o en los autos chocadores, conviene avisarle antes.</p>
<p>Para los chicos, el tono es más de comedia que de terror. Hay extraterrestres que aparecen de repente, partes oscuras y ruido, pero la mayoría de los chicos que llegan a la altura la disfrutan mucho más que {MOMIA}, que sí está hecha para asustar.</p>
<h2>Cuándo ir</h2>
<p>La fila suele andar entre 10 y 50 minutos y se mueve bastante rápido. Lo más corto está en las dos primeras y las dos últimas horas del parque. Un detalle: a veces la fila de afuera parece larga, pero adentro está casi vacía, así que antes de descartarla miren el tiempo de espera en la app.</p>
<p>Nuestra recomendación: <strong>háganla temprano, antes de que se llene la zona de World Expo</strong>, o vuelvan de noche para la revancha.</p>
<h2>Express y fila individual</h2>
<p>Entra en Universal Express, así que con Express la pueden dejar para cualquier hora del día. Si se alojan en uno de {EXP}, es de las mejores para usarlo varias veces.</p>
<p>La fila individual suele ir mucho más rápida, pero suben separados y pierden la gracia de competir en familia. Sirve para adolescentes y adultos que quieren repetir rápido; para la primera vuelta, mejor todos juntos en la fila común.</p>
<h2>Con chicos que no llegan a la altura</h2>
<p>Si uno de los chicos no llega a los 107 cm, pidan el {CP} (Child Swap) en la entrada: un adulto sube mientras el otro se queda con el chico, y después se cambian sin volver a hacer la fila. Los chicos de 107 a 122 cm pueden subir, siempre con un adulto al lado. Para ver a qué más llega cada uno, miren {ALT}.</p>
<p>Las mochilas, gorras y anteojos van a los lockers gratis de la entrada: con los giros, lo suelto se puede caer. No hay foto del paseo, así que no hace falta esperar a la salida.</p>
<h2>Muy cerca</h2>
<p>En la misma zona está The Simpsons Ride, y a pocos minutos caminando, E.T. Adventure, ideal para los más chicos. Todo el parque, con las otras imperdibles y dónde comer, en {US}.</p>""",
  faq=[("¿Cuál es la altura mínima de MEN IN BLACK Alien Attack?","107 cm (42 pulgadas). Los chicos de menos de 122 cm suben con un adulto, y quien no llega puede esperar con el cambio de padres (Child Swap)."),
       ("¿Cómo se gana en MEN IN BLACK Alien Attack?","Disparen sin soltar el gatillo, busquen los extraterrestres chicos y lejanos, apunten a la luz azul del otro auto y sean los primeros en apretar el botón rojo del final: da 100.000 puntos."),
       ("¿Cuánto dura MEN IN BLACK Alien Attack?","Unos 4 minutos de paseo, con una fila que suele andar entre 10 y 50 minutos."),
       ("¿MEN IN BLACK Alien Attack tiene fila individual?","Sí, tiene Single Rider y también entra en Universal Express.")])

ficha = {"titulo_seo": A["tit"], "h1": A["h1"], "descripcion": A["desc"], "hero": A["foto"], "hero_alt": A["alt"],
         "bajada_tarjeta": A["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in A["faq"]],
         "cierre": CIERRE}
(R / "notas" / f"{SLUG}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
(R / "notas" / f"{SLUG}.html").write_text(A["cuerpo"])
subprocess.run(["python3", str(R / "nota_nueva.py"), SLUG], check=True)

# Guía de Universal Studios: enlace en la ficha del top 3 y en la lista de guías por atracción
p = WEB / "blog/mejores-atracciones-universal-studios-florida/index.html"
s = p.read_text(encoding="utf-8")
viejo = "<p><strong>El truco:</strong> el Single Rider suele avanzar rápido.</p>"
if viejo in s:
    s = s.replace(viejo, f'<p><strong>El truco:</strong> el Single Rider suele avanzar rápido. Cómo sumar más puntos y cuándo hay menos fila, en la <a href="/blog/{SLUG}/">guía de MEN IN BLACK Alien Attack</a>.</p>', 1)
lista = 'Revenge of the Mummy</a>. Altura, cuánto asusta'
if lista in s and f"/blog/{SLUG}/\">MEN" not in s:
    s = s.replace(lista, f'Revenge of the Mummy</a> · <a href="/blog/{SLUG}/">MEN IN BLACK Alien Attack</a>. Altura, cuánto asusta', 1)
s = s.replace('alt="3. MEN IN BLACK Alien Attack"', 'alt="Zona de carga de MEN IN BLACK Alien Attack, con los vehículos de seis asientos y sus pistolas láser"', 1)
p.write_text(s, encoding="utf-8")

# Tabla de atracciones: fila nueva después de Revenge of the Mummy
p = WEB / "blog/atracciones-disney-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
fila = '<tr><td><a href="/blog/revenge-of-the-mummy-universal/">Revenge of the Mummy</a></td><td>Universal Studios</td><td>122 cm</td><td>Fuerte</td><td>Express</td></tr>'
if fila in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(fila, fila + f'<tr><td><a href="/blog/{SLUG}/">MEN IN BLACK Alien Attack</a></td><td>Universal Studios</td><td>107 cm</td><td>Media</td><td>Express</td></tr>', 1)
p.write_text(s, encoding="utf-8")
