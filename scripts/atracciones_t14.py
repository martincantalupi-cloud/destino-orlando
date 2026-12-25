"""Guías por atracción, tanda 14 (25 dic 2026): The Amazing Adventures of Spider-Man (Islands of Adventure), primera del grupo de
Marvel Super Hero Island después de la del Hulk. Arma ficha + cuerpo en scripts/notas/, corre nota_nueva.py y suma la atracción a la
guía de Islands of Adventure, a la de alturas de Universal y a la tabla de atracciones.
Datos de Ana (25 dic): web oficial de Universal (102 cm / 40"; menores de 122 cm / 48" con un acompañante; simulador 3-D/4-D con
anteojos; Marvel Super Hero Island; Express; caída simulada de 400 pies; Stan Lee aparece), The Mouse For Less (abrió el 28 may 1999;
mejoras de imagen en alta definición, luces y sonido en 2012; 7 min; 30 a 50 min de espera típica; fila individual; Child Swap; Express;
hay que pasar de la silla de ruedas al vehículo; foto del paseo para comprar; menos intensa que Forbidden Journey, para todas las edades;
cerca: Doctor Doom's Fearfall, Hulk, Café 4, Captain America Diner), TouringPlans (7 min; 13 escenas; vehículos que giran y se inclinan
entre decorados reales y proyecciones 3D; Child Swap), blog de TouringPlans (fila por la redacción del Daily Bugle; vehículos SCOOP que
se sacuden, giran y vibran; puede marear; fila individual "a veces", preguntar en la entrada; sigue abierta con mal tiempo; la fila crece
con tormentas y calor), Orlando Informer (abrió el 28 may 1999; fila individual y Express; Child Swap; película renovada en 4K en 2012;
3 de 5 en susto: los villanos que se tiran encima, pero entretiene más de lo que asusta; muy familiar), Undercover Tourist (acompañante
de 14 años o más para menores de 122 cm; Child Swap), Mickey Visit (Express y fila individual; paseo oscuro, no de adrenalina),
Theme Park Shark (unos 28 min de promedio un viernes, de 9 a 44; pico hacia las 11, hasta unos 50 un sábado; lo más bajo a las 9 de la
mañana; jueves el día más tranquilo y sábado el más lleno; abierta el 99% de las horas del último mes).
Sin cierres anunciados (BlogMickey 17 dic e Inside the Magic: nada para Marvel Super Hero Island).
Foto: arco del Daily Bugle junto al edificio de la atracción (Theme Park Tourist, CC BY 2.0), ya guardada.
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
WEB = R.parent / "web"
IOA = '<a href="/blog/mejores-atracciones-islands-of-adventure/">las mejores atracciones de Islands of Adventure</a>'
HULK = '<a href="/blog/incredible-hulk-coaster/">The Incredible Hulk Coaster</a>'
ALT = '<a href="/blog/alturas-minimas-universal-orlando/">las alturas mínimas de Universal</a>'
EXP = '<a href="/blog/express-pass-universal-hoteles/">los hoteles con Express gratis</a>'
CP = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres</a>'
LLUVIA = '<a href="/blog/lluvia-disney-universal-orlando/">qué hacer cuando llueve en los parques</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://www.universalorlando.com/web/en/us/things-to-do/rides-attractions/the-amazing-adventures-of-spider-man">página oficial de la atracción</a>, '
          'la ficha de <a rel="noopener" target="_blank" href="https://orlandoinformer.com/universal/amazing-adventures-of-spider-man/">Orlando Informer</a> '
          'y la de <a rel="noopener" target="_blank" href="https://www.themouseforless.com/universal-orlando-resort/islands-of-adventure/the-amazing-adventures-of-spider-man/">The Mouse For Less</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Universal cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-islands-of-adventure/", "/blog/incredible-hulk-coaster/", "/blog/alturas-minimas-universal-orlando/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

SLUG = "amazing-adventures-of-spider-man"
A = dict(foto="the-amazing-adventures-of-spider-man-universal-s-islands-of-adventure-1.jpg",
  alt="Arco blanco con el cartel del Daily Bugle y un portón azul, junto al edificio de The Amazing Adventures of Spider-Man en Islands of Adventure",
  tit="Spider-Man en Universal: ¿asusta? Altura y cuándo ir",
  h1="The Amazing Adventures of Spider-Man en Islands of Adventure: cuánto asusta, altura mínima y cuándo ir",
  desc="El paseo en 3D de Spider-Man: 102 cm, unos 7 minutos, cuánto asusta a los chicos, fila individual y la hora en que la espera baja a menos de 10 minutos.",
  bajada="Un clásico que sigue entre los mejores de Orlando. Altura, cuánto asusta, fila individual y a qué hora ir.",
  cuerpo=f"""<p><strong>The Amazing Adventures of Spider-Man es un paseo oscuro en 3D: se ponen los anteojos, suben a un vehículo que gira, se inclina y se sacude entre decorados reales y pantallas, y acompañan a Spider-Man en una persecución por Nueva York. Piden 102 cm, dura unos 7 minutos y entretiene mucho más de lo que asusta. La fila es más corta a primera hora: si llegan a la apertura, es de las primeras que conviene hacer en Marvel Super Hero Island.</strong> Tiene casi 30 años y los que más saben de parques la siguen poniendo entre las mejores de Orlando.</p>
<p>Abrió el 28 de mayo de 1999, el mismo día que Islands of Adventure, y fue la primera en mezclar película 3D, movimiento y decorados reales. En 2012 le renovaron la película con imagen en alta definición, animaciones nuevas, luces y sonido, así que no se siente vieja. La historia los convierte en reporteros del Daily Bugle, el diario donde trabaja Peter Parker, justo el día en que el Doctor Octopus y su banda de villanos se roban la Estatua de la Libertad.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Islands of Adventure, Marvel Super Hero Island"),("Tipo","Paseo oscuro con película 3D, vehículo con movimiento y decorados reales; con anteojos"),("Altura mínima","102 cm (40 pulgadas); menores de 122 cm suben con un acompañante de 14 años o más"),("Intensidad","Media: giros, sacudidas y una caída simulada, sin caídas de verdad"),("Duración","Unos 7 minutos"),("Fila rápida","Universal Express y fila individual (Single Rider)"),("Cambio de padres","Sí (Child Swap)"),("Silla de ruedas","Hay que pasar de la silla al vehículo"),("Con lluvia","Es bajo techo y sigue funcionando"),("Foto del paseo","Sí, para comprar")])}
<h2>Cómo es el paseo</h2>
<p>La fila entra al edificio del Daily Bugle y recorre la redacción del diario, con el retrato de J. Jonah Jameson, el jefe gruñón, que los recibe en el hall. Ahí se enteran de que los villanos tienen la Estatua de la Libertad y de que ustedes son los reporteros que van a cubrir la noticia.</p>
<p>Suben a los vehículos del diario y arranca la persecución por 13 escenas en las calles de Nueva York. El auto gira para que miren a cada villano, se inclina en las curvas y vibra con cada golpe. Suma efectos que se sienten en el cuerpo, lo que Universal llama 4D. El punto más famoso es la caída desde lo alto de un edificio: se siente como una caída de 400 pies (unos 120 metros), pero es una ilusión que arman la película y el movimiento del vehículo. Busquen a Stan Lee, uno de los creadores de Spider-Man, que aparece más de una vez.</p>
<h2>¿Asusta? ¿Marea?</h2>
<p>Asusta poco. Los villanos se les tiran encima con el 3D, y eso puede sorprender a los más chicos, pero el tono es de historieta y Spider-Man siempre llega a tiempo. Es bastante más suave que Harry Potter and the Forbidden Journey, y de las que pueden hacer juntos chicos y grandes. Si el chico se asusta con la oscuridad o los ruidos fuertes, avísenle antes que todo es un juego de película.</p>
<p>Los giros y el 3D pueden marear a quien sufre en el auto o en barco. Si alguien de la familia se marea fácil, que lo piense antes de subir.</p>
<h2>Con chicos que no llegan a la altura</h2>
<p>Los que no llegan a los 102 cm no pueden subir, y acá no hay asientos fijos como en otros simuladores. Para eso está el {CP} (Child Swap): uno sube, el otro espera con el chico, y después se cambian sin volver a hacer la fila. Se pide en la entrada. Los chicos de 102 a 122 cm suben con un acompañante de 14 años o más. Para ver a qué más llega cada uno, miren {ALT}.</p>
<h2>Cuándo ir</h2>
<p>En días comunes la fila suele andar entre 20 y 50 minutos. Lo peor es hacia las 11 de la mañana y el comienzo de la tarde. Lo más corto es la primera hora del parque, cuando suele estar en menos de 10 minutos. Los jueves y los miércoles suelen ser los más tranquilos, y los sábados, los más llenos.</p>
<p>Como es bajo techo, la fila crece cuando llueve o hace mucho calor, porque todos buscan atracciones cubiertas. Para armar el día con lluvia, miren {LLUVIA}.</p>
<p>Nuestra recomendación: si arrancan el día por Marvel Super Hero Island, háganla apenas abre el parque junto con {HULK}. Si en cambio arrancan por el mundo de Harry Potter, déjenla para más tarde y usen la fila individual o el Express.</p>
<h2>Express y fila individual</h2>
<p>Entra en Universal Express. Si se alojan en uno de {EXP}, es de las que más conviene usar con Express a media mañana, cuando la fila común está en su peor momento.</p>
<p>También tiene fila individual (Single Rider), que suele ser bastante más corta. La familia sube en autos distintos, pero el paseo dura solo 7 minutos y se encuentran a la salida. Algunos días no la abren: pregunten en la entrada de la atracción.</p>
<h2>Muy cerca</h2>
<p>En Marvel Super Hero Island también están The Incredible Hulk Coaster, la montaña rusa verde que se ve desde la entrada; Doctor Doom's Fearfall, la torre que dispara hacia arriba; y Storm Force Accelatron, las tazas que giran. Para comer, Café 4 y Captain America Diner están a pocos pasos. Todo el parque, con las otras imperdibles y dónde comer, en {IOA}.</p>""",
  faq=[("¿Cuál es la altura mínima de The Amazing Adventures of Spider-Man?","102 cm (40 pulgadas). Los chicos de menos de 122 cm suben con un acompañante de 14 años o más. Para los que no llegan está el cambio de padres (Child Swap)."),
       ("¿El juego de Spider-Man de Universal asusta?","Asusta poco: los villanos se tiran encima con el 3D y hay una caída simulada, pero el tono es de historieta. Es más suave que Harry Potter and the Forbidden Journey."),
       ("¿Cuánto dura The Amazing Adventures of Spider-Man?","Unos 7 minutos de paseo, más la fila por la redacción del Daily Bugle."),
       ("¿Spider-Man tiene fila individual y Express?","Sí, tiene Universal Express y fila individual (Single Rider). Algunos días la fila individual no abre: conviene preguntar en la entrada.")])

ficha = {"titulo_seo": A["tit"], "h1": A["h1"], "descripcion": A["desc"], "hero": A["foto"], "hero_alt": A["alt"],
         "bajada_tarjeta": A["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in A["faq"]],
         "cierre": CIERRE}
(R / "notas" / f"{SLUG}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
(R / "notas" / f"{SLUG}.html").write_text(A["cuerpo"])
subprocess.run(["python3", str(R / "nota_nueva.py"), SLUG], check=True)

# Guía de Islands of Adventure: enlace en la ficha del puesto 4, texto alternativo y lista de guías por atracción
p = WEB / "blog/mejores-atracciones-islands-of-adventure/index.html"
s = p.read_text(encoding="utf-8")
viejo = "<p>Clásico oscuro en 3D, en Marvel Super Hero Island.</p>"
if viejo in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(viejo, f'<p>Clásico oscuro en 3D, en Marvel Super Hero Island. Cuánto asusta, fila individual y a qué hora hay menos espera, en la <a href="/blog/{SLUG}/">guía de Spider-Man</a>.</p>', 1)
lista = 'Incredible Hulk Coaster</a>. Altura, cuánto asusta'
if lista in s and f'/blog/{SLUG}/">The Amazing' not in s:
    s = s.replace(lista, f'Incredible Hulk Coaster</a> · <a href="/blog/{SLUG}/">The Amazing Adventures of Spider-Man</a>. Altura, cuánto asusta', 1)
s = s.replace('alt="4. The Amazing Adventures of Spider-Man"', 'alt="Arco del Daily Bugle con un portón azul, junto al edificio de The Amazing Adventures of Spider-Man"', 1)
p.write_text(s, encoding="utf-8")

# Alturas de Universal: enlace en la fila de 102 cm
p = WEB / "blog/alturas-minimas-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
viejo = "The Amazing Adventures of Spider-Man (Islands of Adventure)"
if viejo in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(viejo, f'<a href="/blog/{SLUG}/">The Amazing Adventures of Spider-Man</a> (Islands of Adventure)', 1)
p.write_text(s, encoding="utf-8")

# Tabla de atracciones: fila nueva después de Hulk
p = WEB / "blog/atracciones-disney-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
fila = '<tr><td><a href="/blog/incredible-hulk-coaster/">The Incredible Hulk Coaster</a></td><td>Islands of Adventure</td><td>138 cm</td><td>Fuerte</td><td>Express</td></tr>'
if fila in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(fila, fila + f'<tr><td><a href="/blog/{SLUG}/">The Amazing Adventures of Spider-Man</a></td><td>Islands of Adventure</td><td>102 cm</td><td>Media</td><td>Express</td></tr>', 1)
p.write_text(s, encoding="utf-8")
