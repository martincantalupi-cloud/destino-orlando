"""Guías por atracción, tanda 10 (19 dic 2026): Revenge of the Mummy (Universal Studios Florida), primera del grupo de Universal Studios
que sigue a Gringotts. Arma ficha + cuerpo en scripts/notas/, corre nota_nueva.py y suma la atracción a la guía de Universal Studios
y a la tabla de atracciones.
Datos de Ana (19 dic): web oficial de Universal (122 cm / 48", emoción fuerte, zona New York, Express; para adultos, adolescentes y chicos
de 7 a 12; huida de Imhotep, caída en la oscuridad, fuego, insectos y momias guerreras), TouringPlans (5 min, Child Swap),
Undercover Tourist (5 min, hasta 45 mph, Express, mejores horas: las dos primeras y las dos últimas; etiquetas oscura, ruidosa, brusca,
mareo, susto), The Mouse For Less (abrió el 21 may 2004; lanzamientos hacia atrás; paredes de fuego; Single Rider, Express y Child Swap;
10 a 60 min de espera, más de una hora al mediodía en temporada alta; no apta para chicos chicos; pasar de la silla al vehículo; tour
de producción si el parque está tranquilo), Discover Universal (blog oficial: lockers obligatorios para lo suelto, tramo hacia atrás,
niebla y destellos, sin vueltas completas), Theme Park Shark (promedio de unos 43 min un sábado, picos cerca de las 4 p. m.,
lo más bajo a media mañana de semana; abierta el 95% del horario en los últimos 30 días). Refacción corta del 21 al 27 ene 2026
(Inside the Magic): ya funcionando.
Foto: entrada del Museum of Antiquities en la zona de New York (Rmkf1982, CC BY-SA 3.0, ya guardada).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
WEB = R.parent / "web"
US = '<a href="/blog/mejores-atracciones-universal-studios-florida/">las mejores atracciones de Universal Studios Orlando</a>'
GRIN = '<a href="/blog/escape-from-gringotts/">Escape from Gringotts</a>'
ALT = '<a href="/blog/alturas-minimas-universal-orlando/">las alturas mínimas de Universal</a>'
EXP = '<a href="/blog/express-pass-universal-hoteles/">los hoteles con Express gratis</a>'
CP = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://www.universalorlando.com/web/en/us/things-to-do/rides-attractions/revenge-of-the-mummy">página oficial de la atracción</a>, '
          'la ficha de <a rel="noopener" target="_blank" href="https://www.undercovertourist.com/orlando/universal-studios-florida/revenge-of-the-mummy/">Undercover Tourist</a> '
          'y la de <a rel="noopener" target="_blank" href="https://www.themouseforless.com/universal-orlando-resort/universal-studios/revenge-the-mummy/">The Mouse For Less</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Universal cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-universal-studios-florida/", "/blog/escape-from-gringotts/", "/blog/alturas-minimas-universal-orlando/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

SLUG = "revenge-of-the-mummy-universal"
A = dict(foto="universalstudiosrevengeofthemummyentrance.jpg",
  alt="Entrada de Revenge of the Mummy, un museo de fachada dorada con columnas en la zona de New York de Universal Studios, con gente caminando por la calle",
  tit="Revenge of the Mummy: ¿asusta? Altura y cuándo ir",
  h1="Revenge of the Mummy en Universal Studios Orlando: cuánto asusta, altura mínima y cuándo ir",
  desc="La montaña rusa de la momia: 122 cm, a oscuras, con fuego y un tramo para atrás. Si asusta a los chicos, cuándo hay menos fila y cómo usar la fila individual.",
  bajada="Montaña rusa a oscuras con fuego, momias y un tramo marcha atrás. Para quién es, cuánto asusta y a qué hora la fila se achica.",
  cuerpo=f"""<p><strong>Revenge of the Mummy es una montaña rusa bajo techo, casi toda a oscuras, para chicos de 122 cm en adelante. El paseo dura unos 5 minutos, llega a unos 72 km/h, tiene un tramo marcha atrás y una pared de fuego cuyo calor se siente en la cara. La fila suele andar entre 20 y 55 minutos; lo más corto, en las dos primeras y las dos últimas horas del parque.</strong> Para muchas familias es la mejor de Universal Studios después de Gringotts.</p>
<p>Está en la zona de New York, adentro de un museo de antigüedades de fachada dorada, y funciona desde 2004. Universal la recomienda para adolescentes, adultos y chicos de 7 a 12 años.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Universal Studios Florida, zona de New York"),("Tipo","Montaña rusa bajo techo, con tramo de paseo oscuro"),("Altura mínima","122 cm (48 pulgadas)"),("Intensidad","Fuerte: oscuridad total, lanzamientos, caídas, fuego y un tramo hacia atrás"),("Duración","Unos 5 minutos"),("Fila rápida","Universal Express y fila individual (Single Rider)"),("Cambio de padres","Sí (Child Swap)"),("Silla de ruedas","Hay que pasar de la silla al vehículo"),("Cosas sueltas","Van a los lockers de la entrada")])}
<h2>¿Asusta?</h2>
<p>Sí, y está hecha para eso. No da vueltas completas, pero juega con todo lo que inquieta: insectos que parecen caminar por todos lados, momias guerreras que aparecen de golpe, niebla, destellos y una caída en la oscuridad total. El momento que todos recuerdan es cuando el carro frena, se apagan las luces y aparece una pared de fuego: se siente el calor un segundo antes de salir disparados.</p>
<p>Con chicos de 7 a 10 años que miden lo justo, depende mucho del chico. A los que les gustan las películas de aventura y no tienen problema con la oscuridad, les encanta. A los que se asustan con ruidos fuertes o con lo que aparece de golpe, mejor que primero prueben {GRIN}, que es más suave y bien iluminada. Si alguien se marea fácil, también conviene saltarla.</p>
<h2>Cuándo ir</h2>
<p>Es una de las filas más largas del parque, pero se mueve rápido. En un día común ronda los 40 minutos, con picos de 50 a 60 a media tarde, y en las semanas más llenas pasa la hora cerca del mediodía. Lo más corto suele estar a media mañana entre semana y en las dos últimas horas antes del cierre.</p>
<p>Nuestra recomendación: <strong>háganla apenas salen de Gringotts a primera hora</strong>, porque quedan a pocos minutos caminando, o déjenla para la noche, cuando las familias con chicos chicos ya se fueron.</p>
<h2>Express y fila individual</h2>
<p>Entra en Universal Express, así que si tienen Express la pueden dejar para el mediodía sin problema. Si se alojan en uno de {EXP}, es de las que más rinden.</p>
<p>Sin Express, la fila individual es la gran aliada: suele ir mucho más rápida que la común. Sirve para adolescentes y adultos que no tienen problema en subir separados; los chicos más chicos que miden lo justo, mejor con un adulto en la fila común.</p>
<h2>Con chicos que no llegan a la altura</h2>
<p>Si uno de los chicos no llega a los 122 cm, pidan el {CP} (Child Swap) en la entrada: un adulto sube mientras el otro se queda con el chico, y después se cambian sin volver a hacer la fila. Para ver a qué más llega cada chico, miren {ALT}.</p>
<p>Las mochilas, gorras y anteojos van a los lockers de la entrada antes de la fila: calculen unos minutos extra para eso.</p>
<h2>Un secreto para días tranquilos</h2>
<p>Cuando el parque está tranquilo, a veces se puede pedir en la entrada el tour de producción: un recorrido corto por la zona de mantenimiento, desde donde se ve pasar el carro por arriba. No siempre está disponible, pero si lo ofrecen, a los fanáticos de cómo funcionan las cosas les encanta.</p>
<h2>Muy cerca</h2>
<p>A pocos minutos caminando está Diagon Alley, con Gringotts. Todo el parque, con las otras imperdibles y dónde comer, en {US}.</p>""",
  faq=[("¿Cuál es la altura mínima de Revenge of the Mummy?","122 cm (48 pulgadas). Quien no llega puede esperar con un adulto mientras el otro sube, con el cambio de padres (Child Swap)."),
       ("¿Revenge of the Mummy asusta a los chicos?","Sí: es casi toda a oscuras, tiene momias que aparecen de golpe, fuego y un tramo marcha atrás. Universal la recomienda desde los 7 años."),
       ("¿Cuánto dura Revenge of the Mummy?","Unos 5 minutos, con una velocidad máxima de unos 72 km/h."),
       ("¿Revenge of the Mummy tiene fila individual?","Sí, tiene Single Rider y también entra en Universal Express.")])

ficha = {"titulo_seo": A["tit"], "h1": A["h1"], "descripcion": A["desc"], "hero": A["foto"], "hero_alt": A["alt"],
         "bajada_tarjeta": A["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in A["faq"]],
         "cierre": CIERRE}
(R / "notas" / f"{SLUG}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
(R / "notas" / f"{SLUG}.html").write_text(A["cuerpo"])
subprocess.run(["python3", str(R / "nota_nueva.py"), SLUG], check=True)

# Guía de Universal Studios: enlace en la ficha del top 2 y en la lista de guías por atracción
p = WEB / "blog/mejores-atracciones-universal-studios-florida/index.html"
s = p.read_text(encoding="utf-8")
viejo = "<p><strong>El truco:</strong> tiene fila larga. Háganla justo después de Gringotts.</p>"
if viejo in s:
    s = s.replace(viejo, f'<p><strong>El truco:</strong> tiene fila larga. Háganla justo después de Gringotts. Cuánto asusta, fila individual y mejores horas, en la <a href="/blog/{SLUG}/">guía de Revenge of the Mummy</a>.</p>', 1)
lista = 'Escape from Gringotts</a>. Altura, cuánto asusta'
if lista in s and f"/blog/{SLUG}/\">Revenge" not in s:
    s = s.replace(lista, f'Escape from Gringotts</a> · <a href="/blog/{SLUG}/">Revenge of the Mummy</a>. Altura, cuánto asusta', 1)
p.write_text(s, encoding="utf-8")

# Tabla de atracciones: fila nueva después de Gringotts
p = WEB / "blog/atracciones-disney-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
fila = '<tr><td><a href="/blog/escape-from-gringotts/">Harry Potter and the Escape from Gringotts</a></td><td>Universal Studios</td><td>107 cm</td><td>Media a fuerte</td><td>Express</td></tr>'
if fila in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(fila, fila + f'<tr><td><a href="/blog/{SLUG}/">Revenge of the Mummy</a></td><td>Universal Studios</td><td>122 cm</td><td>Fuerte</td><td>Express</td></tr>', 1)
p.write_text(s, encoding="utf-8")
