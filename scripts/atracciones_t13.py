"""Guías por atracción, tanda 13 (22 dic 2026): Despicable Me Minion Mayhem (Universal Studios Florida), cuarta y última del
grupo de Universal Studios (plan SEO del 18 dic). Arma ficha + cuerpo en scripts/notas/, corre nota_nueva.py y suma la atracción a
la guía de Universal Studios, a la de The Simpsons Ride, a la de alturas de Universal y a la tabla de atracciones.
Datos de Ana (22 dic): web oficial de Universal (102 cm / 40"; menores de 122 cm / 48" con un acompañante; simulador; zona
Illumination's Minion Land; Express; para todas las edades; fiesta de baile de los Minions al salir), Orlando Informer (abrió el 2 jul
2012; asientos fijos para quienes no llegan a los 102 cm; con silla de ruedas común se queda en la silla en la zona fija; nació en 3D
y unos siete años después pasó a 2D; movimiento suave; la fila crece rápido: temprano o al final del día; fiesta de baile a la salida),
The Mouse For Less (reemplazó a Jimmy Neutron's Nicktoon Blast; sin fila individual; Child Swap; Express; unos 45 min de espera típica;
sin foto del paseo; cerca: Minion Cafe, Super Silly Stuff, Villain-Con Minion Blast; aroma a banana), TouringPlans (14 min toda la
experiencia; Child Swap; en su lista de filas individuales figura como "casi siempre", mientras Undercover Tourist y The Mouse For Less
dicen que no: se escribe que no tiene fila individual fija), blog de TouringPlans (fila con video, la sala de la casa de Gru y el
laboratorio antes de entrar; una sola sala, por eso la fila crece), Discover Universal (vehículos de 8; asientos fijos con lugar para
silla de ruedas, audio asistido y subtítulos; viento, llovizna, agua y aromas; fiesta de baile), Undercover Tourist (cerca de la
entrada; primera hora o última; mejor vista en el centro de las filas del medio), Theme Park Shark (unos 23 min de promedio un martes,
de 10 a 38; pico hacia las 11 de la mañana, hasta unos 50 un lunes; lo más bajo hacia las 6 de la tarde; miércoles el día más
tranquilo y sábado el más lleno).
Foto: fachada de la casa de Gru con el cartel (Benoît Prieur, CC0), ya guardada.
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
WEB = R.parent / "web"
US = '<a href="/blog/mejores-atracciones-universal-studios-florida/">las mejores atracciones de Universal Studios Orlando</a>'
SIM = '<a href="/blog/the-simpsons-ride-universal/">The Simpsons Ride</a>'
ALT = '<a href="/blog/alturas-minimas-universal-orlando/">las alturas mínimas de Universal</a>'
EXP = '<a href="/blog/express-pass-universal-hoteles/">los hoteles con Express gratis</a>'
CP = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://www.universalorlando.com/web/en/us/things-to-do/rides-attractions/despicable-me-minion-mayhem">página oficial de la atracción</a>, '
          'la ficha de <a rel="noopener" target="_blank" href="https://orlandoinformer.com/universal/despicable-me-minion-mayhem/">Orlando Informer</a> '
          'y la de <a rel="noopener" target="_blank" href="https://www.themouseforless.com/universal-orlando-resort/universal-studios/despicable-me-minion-mayhem/">The Mouse For Less</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Universal cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-universal-studios-florida/", "/blog/the-simpsons-ride-universal/", "/blog/alturas-minimas-universal-orlando/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

SLUG = "minion-mayhem-universal"
A = dict(foto="despicable-me-minion-mayhem-orlando-may-2023.jpg",
  alt="Entrada de Despicable Me Minion Mayhem en Universal Studios Orlando: la casa gris y puntiaguda de Gru con el cartel rojo de la atracción y familias entrando",
  tit="Minion Mayhem: ¿marea? Altura y cuándo ir",
  h1="Despicable Me Minion Mayhem en Universal Studios Orlando: altura, asientos fijos y cuándo ir",
  desc="El simulador de los Minions: 102 cm, asientos fijos para los más chicos, cuánto marea y a qué hora la fila baja a 10 minutos.",
  bajada="La primera que ven al entrar y la que más piden los chicos. Altura, asientos fijos, cuánto marea y a qué hora ir.",
  cuerpo=f"""<p><strong>Despicable Me Minion Mayhem es un simulador: se sientan en un vehículo que se mueve frente a una pantalla gigante y viven una película de los Minions como si estuvieran adentro. Piden 102 cm, pero tiene asientos fijos para que los más chicos la vean con la familia. Es la primera atracción que aparece al entrar a Universal Studios y por eso la fila crece rápido: háganla apenas abre el parque o al final de la tarde.</strong> Para los fanáticos de Mi villano favorito es parada obligada, y a la salida los espera una fiesta de baile.</p>
<p>Funciona desde 2012 en el edificio donde antes estaba Jimmy Neutron's Nicktoon Blast, y hoy es el corazón de Illumination's Minion Land, la zona de los Minions, a pocos pasos de la entrada del parque. La historia los recluta como Minions nuevos y los manda a un entrenamiento que, como era de esperar, sale todo mal.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Universal Studios Florida, Illumination's Minion Land (cerca de la entrada)"),("Tipo","Simulador con movimiento frente a una pantalla gigante, con viento, llovizna y aromas"),("Altura mínima","102 cm (40 pulgadas); menores de 122 cm suben con un adulto"),("Si no llegan a la altura","Asientos fijos, sin movimiento, en la misma sala"),("Intensidad","Suave a media: se mueve, pero sin caídas ni sustos"),("Duración","Unos 15 minutos entre la previa y el paseo"),("Fila rápida","Universal Express; no tiene fila individual fija"),("Cambio de padres","Sí (Child Swap)"),("Silla de ruedas","Con silla común se quedan en la silla, en la zona de asientos fijos"),("Foto del paseo","No hay")])}
<h2>Cómo es el paseo</h2>
<p>La fila es casi toda al aire libre pero techada, con videos que repasan la primera película. Después entran a la casa de Gru: primero la sala de estar y después el laboratorio, donde las chicas y el doctor Nefario les dan la bienvenida al entrenamiento. Esa previa es parte de la gracia, así que no la apuren.</p>
<p>En la sala principal se sientan en vehículos de 8 lugares que se inclinan y se sacuden al ritmo de la película. Suman viento, unas gotas de agua y hasta aroma a banana en el momento justo. Cuando abrió se veía con anteojos 3D; hoy se ve sin anteojos. Para ver mejor la pantalla, lo ideal es quedar en el centro de las filas del medio.</p>
<p>Al salir, antes de la tienda, hay una fiesta de baile con música y luces, y a veces se suma algún Minion a bailar. Es el momento de las mejores fotos y videos del día con los chicos.</p>
<h2>¿Marea? ¿Asusta?</h2>
<p>Marea menos que {SIM}, el simulador que más marea del parque, pero el movimiento frente a la pantalla puede caer mal a quien se marea en el auto o en barco. Para esa persona, los asientos fijos son la solución perfecta: ve la misma película al lado de la familia, sin moverse.</p>
<p>No da miedo. El humor es de dibujo animado, con golpes y caídas que hacen reír, sin oscuridad ni escenas de terror. Ayuda que los chicos hayan visto al menos la primera película antes de ir: disfrutan mucho más cada chiste.</p>
<h2>Con chicos que no llegan a la altura</h2>
<p>Acá está la gran ventaja de Minion Mayhem: los que no llegan a los 102 cm pueden sentarse en los asientos fijos, en la misma sala, y ver todo con el resto de la familia. Lo piden en la entrada y los ubican.</p>
<p>Si prefieren que el chico se quede afuera con un adulto, también tienen el {CP} (Child Swap): uno sube, el otro espera, y después se cambian sin volver a hacer la fila. Los chicos de 102 a 122 cm suben con un adulto al lado. Para ver a qué más llega cada uno, miren {ALT}.</p>
<h2>Cuándo ir</h2>
<p>En días comunes la fila suele andar entre 20 y 45 minutos, y pasa la hora en temporada alta. Lo peor es de media mañana al mediodía, cuando todos los que acaban de entrar la tienen enfrente. Lo más corto: la primera media hora del parque o desde las 5 o 6 de la tarde, cuando suele bajar a unos 10 minutos. Los miércoles suelen ser los más tranquilos y los sábados, los más llenos.</p>
<p>Nuestra recomendación: si llegan a la apertura y no tienen Express, vayan derecho a esta, que está a pocos pasos de la entrada, y sigan después hacia el resto del parque.</p>
<h2>Express y fila individual</h2>
<p>Entra en Universal Express, así que con Express la pueden dejar para la hora de más calor. Si se alojan en uno de {EXP}, es de las que más conviene usar con Express a media mañana. No tiene una fila individual fija: algunos días el personal la habilita, pero no conviene contar con eso.</p>
<h2>Muy cerca</h2>
<p>En Minion Land también están Illumination's Villain-Con Minion Blast, para cualquier altura, donde avanzan sobre una cinta mientras disparan a blancos; Illumination's Minion Cafe, para comer algo rápido; y la tienda Super Silly Stuff. Todo el parque, con las otras imperdibles y dónde comer, en {US}.</p>""",
  faq=[("¿Cuál es la altura mínima de Despicable Me Minion Mayhem?","102 cm (40 pulgadas). Los chicos de menos de 122 cm suben con un adulto, y los que no llegan pueden verla desde los asientos fijos, sin movimiento, en la misma sala."),
       ("¿Minion Mayhem marea?","Puede marear a quien sufre en el auto o en barco, aunque bastante menos que The Simpsons Ride. Esa persona puede sentarse en los asientos fijos y ver la misma película sin moverse."),
       ("¿Cuánto dura Despicable Me Minion Mayhem?","Unos 15 minutos entre la previa en la casa de Gru y el paseo. A la salida hay una fiesta de baile con los Minions."),
       ("¿A qué hora conviene ir a Minion Mayhem?","Apenas abre el parque o desde las 5 o 6 de la tarde. De media mañana al mediodía es cuando más fila tiene.")])

ficha = {"titulo_seo": A["tit"], "h1": A["h1"], "descripcion": A["desc"], "hero": A["foto"], "hero_alt": A["alt"],
         "bajada_tarjeta": A["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in A["faq"]],
         "cierre": CIERRE}
(R / "notas" / f"{SLUG}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
(R / "notas" / f"{SLUG}.html").write_text(A["cuerpo"])
subprocess.run(["python3", str(R / "nota_nueva.py"), SLUG], check=True)

# Guía de Universal Studios: enlace en la ficha del puesto 8, texto alternativo y lista de guías por atracción
p = WEB / "blog/mejores-atracciones-universal-studios-florida/index.html"
s = p.read_text(encoding="utf-8")
viejo = "<p>Simulador con los Minions, en Minion Land.</p>"
if viejo in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(viejo, f'<p>Simulador con los Minions, en Minion Land. Asientos fijos, cuánto marea y a qué hora hay menos fila, en la <a href="/blog/{SLUG}/">guía de Minion Mayhem</a>.</p>', 1)
lista = 'The Simpsons Ride</a>. Altura, cuánto asusta'
if lista in s and f'/blog/{SLUG}/">Despicable' not in s:
    s = s.replace(lista, f'The Simpsons Ride</a> · <a href="/blog/{SLUG}/">Despicable Me Minion Mayhem</a>. Altura, cuánto asusta', 1)
s = s.replace('alt="8. Despicable Me Minion Mayhem"', 'alt="La casa gris y puntiaguda de Gru con el cartel rojo de Despicable Me Minion Mayhem, en la entrada de la atracción"', 1)
p.write_text(s, encoding="utf-8")


# Alturas de Universal: enlace en el párrafo de los asientos fijos
p = WEB / "blog/alturas-minimas-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
viejo = "En Despicable Me Minion Mayhem, los que no llegan a 102 cm"
if viejo in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(viejo, f'En <a href="/blog/{SLUG}/">Despicable Me Minion Mayhem</a>, los que no llegan a 102 cm', 1)
p.write_text(s, encoding="utf-8")

# Tabla de atracciones: fila nueva después de The Simpsons Ride
p = WEB / "blog/atracciones-disney-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
fila = '<tr><td><a href="/blog/the-simpsons-ride-universal/">The Simpsons Ride</a></td><td>Universal Studios</td><td>102 cm</td><td>Media</td><td>Express</td></tr>'
if fila in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(fila, fila + f'<tr><td><a href="/blog/{SLUG}/">Despicable Me Minion Mayhem</a></td><td>Universal Studios</td><td>102 cm</td><td>Suave</td><td>Express</td></tr>', 1)
p.write_text(s, encoding="utf-8")
