"""Guías por atracción, tanda 12 (21 dic 2026): The Simpsons Ride (Universal Studios Florida), tercera del grupo de
Universal Studios (plan SEO del 18 dic). Arma ficha + cuerpo en scripts/notas/, corre nota_nueva.py y suma la atracción a la guía
de Universal Studios, a la de MEN IN BLACK y a la tabla de atracciones.
Datos de Ana (21 dic): web oficial de Universal (102 cm / 40"; menores de 122 cm / 48" con un acompañante; zona Springfield;
simulador en una cúpula de 80 pies; animación hecha para el paseo, la previa y la fila; Express), The Mouse For Less (abrió el 15 may
2008 en el lugar de Back to the Future; unos 4 minutos y medio; 15 a 60 min de fila; Child Swap; hay que pasar de la silla de ruedas al
vehículo; mucha gente sale mareada; humor pensado para adultos; guiños a Back to the Future en la previa; sin foto del paseo; cerca:
Twirl 'n' Hurl, MEN IN BLACK, Moe's Tavern, Duff Brewery, Fast Food Boulevard), TouringPlans (8 min con la previa; Child Swap),
Undercover Tourist (mejores horas: las dos primeras y las dos últimas; de las que más marean de Universal; consejos generales para el
mareo), Orlando Informer y Undercover Tourist (lista de filas individuales de Universal Studios: The Simpsons Ride NO tiene),
AllEars (mala idea para quien se marea; caída final; Twirl 'n' Hurl como opción más suave), Theme Park Shark (unos 16 min de
promedio un lunes; lo más bajo hacia las 10 de la mañana; pico de unos 30 min un sábado a las 2 de la tarde).
Fotos (bajadas el 21 dic con la acción de GitHub): entrada con el cartel y la cabeza de payaso (Joe Shlabotnik, CC BY 2.0) y
entrada de Krustyland con gente (Mel 23, dominio público).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
WEB = R.parent / "web"
US = '<a href="/blog/mejores-atracciones-universal-studios-florida/">las mejores atracciones de Universal Studios Orlando</a>'
MIB = '<a href="/blog/men-in-black-alien-attack/">MEN IN BLACK Alien Attack</a>'
ALT = '<a href="/blog/alturas-minimas-universal-orlando/">las alturas mínimas de Universal</a>'
EXP = '<a href="/blog/express-pass-universal-hoteles/">los hoteles con Express gratis</a>'
CP = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://www.universalorlando.com/web/en/us/things-to-do/rides-attractions/the-simpsons-ride">página oficial de la atracción</a>, '
          'la ficha de <a rel="noopener" target="_blank" href="https://www.themouseforless.com/universal-orlando-resort/universal-studios/simpsons-ride/">The Mouse For Less</a> '
          'y la de <a rel="noopener" target="_blank" href="https://www.undercovertourist.com/orlando/universal-studios-florida/the-simpsons-ride/">Undercover Tourist</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Universal cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-universal-studios-florida/", "/blog/men-in-black-alien-attack/", "/blog/alturas-minimas-universal-orlando/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

SLUG = "the-simpsons-ride-universal"
A = dict(foto="the-simpsons-ride-may-9-2008.jpg",
  alt="Entrada de The Simpsons Ride en Universal Studios Orlando: el cartel redondo con luces, la cabeza gigante de un payaso y familias caminando frente a los juegos de feria",
  tit="The Simpsons Ride: ¿marea? Altura y cuándo ir",
  h1="The Simpsons Ride en Universal Studios Orlando: cuánto marea, altura mínima y cuándo ir",
  desc="Un simulador frente a una pantalla gigante: 102 cm, unos 4 minutos y medio, cuánto marea de verdad y a qué hora hay menos fila.",
  bajada="Un paseo a toda velocidad por un parque de diversiones de mentira. Altura, cuánto marea y a qué hora conviene ir.",
  cuerpo=f"""<p><strong>The Simpsons Ride es un simulador: se sientan en un vehículo que se mueve frente a una pantalla gigante en forma de cúpula, y el cuerpo siente una montaña rusa que en realidad no existe. Piden 102 cm, el paseo dura unos 4 minutos y medio, y en días comunes la fila no suele pasar de media hora. Es de las atracciones que más marean de Universal: si alguien de la familia sufre en el auto o en barco, mejor que espere afuera.</strong> Para quien la aguanta, es una de las más divertidas del parque, con chistes de punta a punta.</p>
<p>Funciona desde 2008 en el lugar donde antes estaba Back to the Future, en la zona de Springfield, pegada a World Expo. La historia los mete en Krustyland, un parque de diversiones barato y mal mantenido, con la familia de la serie a bordo y alguien que quiere sabotear todo.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Universal Studios Florida, zona de Springfield (al lado de World Expo)"),("Tipo","Simulador con movimiento frente a una pantalla en cúpula de 24 metros"),("Altura mínima","102 cm (40 pulgadas); menores de 122 cm suben con un adulto"),("Intensidad","Media a fuerte: no hay caídas de verdad, pero marea mucho"),("Duración","Unos 4 minutos y medio de paseo; con la previa, unos 8"),("Fila rápida","Universal Express; no tiene fila individual (Single Rider)"),("Cambio de padres","Sí (Child Swap)"),("Silla de ruedas","Hay que pasar de la silla al vehículo"),("Foto del paseo","No hay")])}
<h2>Cómo es el paseo</h2>
<p>Primero hay una previa en video, mientras esperan para entrar a la sala. Los fanáticos de Volver al futuro van a encontrar guiños escondidos, porque el paseo ocupa el mismo edificio. Después se sientan en un auto para toda la familia que se levanta y queda frente a una cúpula enorme, con la imagen alrededor de todo lo que ven.</p>
<p>Desde ahí, el vehículo se sacude, se inclina y acompaña cada subida y bajada de la película: montaña rusa, agua y una caída al final que se siente de verdad aunque el auto apenas se mueve. Suman humo, una llovizna fina y sonido envolvente. La animación se hizo especialmente para la atracción.</p>
{{{{foto krustyland-orlando.jpg|Entrada de Krustyland en Universal Studios Orlando: una cabeza gigante de payaso sirve de puerta, con juegos de feria a los costados y familias caminando por el paseo}}}}
<h2>¿Cuánto marea?</h2>
<p>Mucho más de lo que parece. Es de las atracciones de Universal que más gente deja mareada, incluso a quienes nunca se marean. La mezcla de movimiento con una imagen que ocupa todo lo que ven es lo que lo provoca.</p>
<p>Si igual quieren subir, ayudan algunas cosas simples: comer algo liviano media hora antes (ni con la panza vacía ni recién salidos de un almuerzo grande), mantener la cabeza quieta contra el asiento, respirar despacio y cerrar los ojos un momento si empieza a molestar. A quien sabe que se marea, Kang &amp; Kodos' Twirl 'n' Hurl, al lado, es una opción mucho más suave para no quedarse afuera de Springfield.</p>
<h2>¿Es para chicos?</h2>
<p>Los chicos que llegan a la altura suelen salir riéndose, y no tiene partes de terror. Eso sí: el humor está pensado para grandes, y muchos chistes los entienden solo los adultos. A los más chicos les puede impresionar la caída del final y la sensación de que el auto se va a caer.</p>
<p>Nuestra recomendación: si es la primera vez para un chico de 102 a 110 cm, siéntenlo al lado de un adulto y avísenle antes que es «una película que se mueve», no una montaña rusa.</p>
<h2>Cuándo ir</h2>
<p>En días comunes la fila suele andar entre 10 y 30 minutos, y en temporada alta puede llegar a una hora. Lo más corto está en las dos primeras y las dos últimas horas del parque; a media tarde de un sábado es cuando más se llena.</p>
<p>Como queda al lado de {MIB}, la combinación ideal es hacer una detrás de la otra, sobre todo temprano.</p>
<h2>Express y cambio de padres</h2>
<p>Entra en Universal Express, así que con Express la pueden dejar para cualquier momento. Si se alojan en uno de {EXP}, es buena para usarlo a la hora de más calor. No tiene fila individual: todos hacen la misma fila.</p>
<p>Si uno de los chicos no llega a los 102 cm, pidan el {CP} (Child Swap) en la entrada: un adulto sube mientras el otro se queda con el chico, y después se cambian sin volver a hacer la fila. Los chicos de 102 a 122 cm suben con un adulto al lado. Para ver a qué más llega cada uno, miren {ALT}.</p>
<h2>Muy cerca</h2>
<p>En Springfield también están Moe's Tavern, Fast Food Boulevard (con varias opciones de comida rápida en un mismo lugar) y Duff Brewery. A pocos pasos, {MIB}, ideal para competir en familia. Todo el parque, con las otras imperdibles y dónde comer, en {US}.</p>""",
  faq=[("¿Cuál es la altura mínima de The Simpsons Ride?","102 cm (40 pulgadas). Los chicos de menos de 122 cm suben con un adulto, y quien no llega puede esperar con el cambio de padres (Child Swap)."),
       ("¿The Simpsons Ride marea?","Sí, bastante: es de las atracciones de Universal que más gente deja mareada. Quien se marea en el auto o en barco puede probar Kang & Kodos' Twirl 'n' Hurl, al lado, que es mucho más suave."),
       ("¿Cuánto dura The Simpsons Ride?","Unos 4 minutos y medio de paseo, más la previa en video. La fila suele andar entre 10 y 30 minutos."),
       ("¿The Simpsons Ride tiene fila individual?","No. Tiene Universal Express y cambio de padres, pero no Single Rider.")])

ficha = {"titulo_seo": A["tit"], "h1": A["h1"], "descripcion": A["desc"], "hero": A["foto"], "hero_alt": A["alt"],
         "bajada_tarjeta": A["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in A["faq"]],
         "cierre": CIERRE}
(R / "notas" / f"{SLUG}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
(R / "notas" / f"{SLUG}.html").write_text(A["cuerpo"])
subprocess.run(["python3", str(R / "nota_nueva.py"), SLUG], check=True)

# Guía de Universal Studios: enlace en la ficha del puesto 6, texto alternativo y lista de guías por atracción
p = WEB / "blog/mejores-atracciones-universal-studios-florida/index.html"
s = p.read_text(encoding="utf-8")
viejo = "Si en su familia alguien se marea con los simuladores, que espere afuera.</p>"
if viejo in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(viejo, f'Si en su familia alguien se marea con los simuladores, que espere afuera. Cuánto marea y a qué hora hay menos fila, en la <a href="/blog/{SLUG}/">guía de The Simpsons Ride</a>.</p>', 1)
lista = 'MEN IN BLACK Alien Attack</a>. Altura, cuánto asusta'
if lista in s and f'/blog/{SLUG}/">The Simpsons' not in s:
    s = s.replace(lista, f'MEN IN BLACK Alien Attack</a> · <a href="/blog/{SLUG}/">The Simpsons Ride</a>. Altura, cuánto asusta', 1)
s = s.replace('alt="6. The Simpsons Ride"', 'alt="Las figuras de la familia de la serie arriba de un carrito de montaña rusa, en la entrada de The Simpsons Ride"', 1)
p.write_text(s, encoding="utf-8")

# Guía de MEN IN BLACK: enlace a la guía nueva en "Muy cerca"
p = WEB / "blog/men-in-black-alien-attack/index.html"
s = p.read_text(encoding="utf-8")
s = s.replace("En la misma zona está The Simpsons Ride,", f'En la misma zona está <a href="/blog/{SLUG}/">The Simpsons Ride</a>,', 1)
p.write_text(s, encoding="utf-8")
c = R / "notas/men-in-black-alien-attack.html"
c.write_text(c.read_text(encoding="utf-8").replace("En la misma zona está The Simpsons Ride,", f'En la misma zona está <a href="/blog/{SLUG}/">The Simpsons Ride</a>,', 1), encoding="utf-8")

# Tabla de atracciones: fila nueva después de MEN IN BLACK
p = WEB / "blog/atracciones-disney-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
fila = '<tr><td><a href="/blog/men-in-black-alien-attack/">MEN IN BLACK Alien Attack</a></td><td>Universal Studios</td><td>107 cm</td><td>Media</td><td>Express</td></tr>'
if fila in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(fila, fila + f'<tr><td><a href="/blog/{SLUG}/">The Simpsons Ride</a></td><td>Universal Studios</td><td>102 cm</td><td>Media</td><td>Express</td></tr>', 1)
p.write_text(s, encoding="utf-8")
