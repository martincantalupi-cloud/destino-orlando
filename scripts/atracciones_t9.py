"""Guías por atracción, tanda 9 (18 dic 2026): Mickey & Minnie's Runaway Railway (Hollywood Studios). Arma ficha + cuerpo en scripts/notas/,
corre nota_nueva.py y suma la atracción a la guía de Hollywood Studios y a la tabla de atracciones.
Datos de Ana (18 dic): web oficial de Disney (cualquier altura, Hollywood Boulevard, primera atracción con Mickey y sus amigos como protagonistas,
basada en los cortos animados), WDWInfo (abrió el 4 mar 2020; 4 min 50 s; Goofy maneja el tren; feria, cascada que termina bajo el agua y ciudad;
hay que pasar de la silla de ruedas al vehículo), Undercover Tourist (2 min de corto en la previa + 5 de paseo; Multi Pass; menos fila en las dos
primeras y las dos últimas horas; adentro del Teatro Chino; menores de 7 con alguien de 14 o más; 24 personas por vehículo; audiodescripción y
subtítulos), TouringPlans (5 min, sin altura, sin Rider Switch), Disney Food Blog (paseo oscuro sin rieles; reemplazó a The Great Movie Ride, cerrada
en ago 2017; en la previa el tren "choca" contra la sala; Multi Pass del grupo 1 en Disney World), The Mouse For Less (fila que suele pasar la hora;
con aire acondicionado; prestar atención a la previa), Theme Park Shark (promedio de unos 49 min; picos cerca del mediodía; lo más bajo, de noche).
Foto: los vagones del tren por dentro (Jeremy Thompson, CC BY 2.0, ya guardada).
Correr desde la raíz del repo."""
import json, subprocess, pathlib, re

R = pathlib.Path(__file__).resolve().parent
WEB = R.parent / "web"
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
HS = '<a href="/blog/mejores-atracciones-hollywood-studios/">las mejores atracciones de Hollywood Studios</a>'
TSM = '<a href="/blog/toy-story-mania/">Toy Story Mania!</a>'
CHICOS = '<a href="/blog/disney-con-chicos-de-2-a-6-anos/">Disney con chicos de 2 a 6 años</a>'
ABUELOS = '<a href="/blog/abuelos-en-disney/">Disney con abuelos</a>'
SLINKY = '<a href="/blog/slinky-dog-dash/">Slinky Dog Dash</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://disneyworld.disney.go.com/attractions/hollywood-studios/mickey-minnies-runaway-railway/">página oficial de la atracción</a>, '
          'la ficha de <a rel="noopener" target="_blank" href="https://touringplans.com/hollywood-studios/attractions/mickey-minnies-runaway-railway">TouringPlans</a> '
          'y la de <a rel="noopener" target="_blank" href="https://www.undercovertourist.com/orlando/disneys-hollywood-studios/mickey-and-minnies-runaway-railway/">Undercover Tourist</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-hollywood-studios/", "/blog/toy-story-mania/", "/blog/disney-con-chicos-de-2-a-6-anos/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

SLUG = "mickey-minnies-runaway-railway"
A = dict(slug=SLUG, foto="mickey-minnie-s-runaway-railway-disney-s-hollywood-studios-1.jpg",
  alt="Los vagones del tren de Runaway Railway por dentro, con asientos rojos y amarillos y paredes de madera pintada",
  tit="Mickey & Minnie's Runaway Railway: esperas y consejos",
  h1="Mickey & Minnie's Runaway Railway en Hollywood Studios: de qué se trata, cuánto se espera y cuándo ir",
  desc="Runaway Railway es el paseo dentro de un dibujo animado de Mickey: sin altura mínima y unos 5 minutos. Cuándo hay menos fila, Multi Pass y chicos chicos.",
  bajada="Un paseo sin rieles adentro de un corto animado de Mickey, para cualquier altura. Cuándo ir para no esperar una hora y qué esperar con los más chicos.",
  cuerpo=f"""<p><strong>Mickey &amp; Minnie's Runaway Railway es un paseo oscuro para toda la familia: no tiene altura mínima, el viaje dura unos 5 minutos (más 2 de corto animado antes de subir) y la fila suele rondar los 50 minutos durante el día. Lo más corto, a primera hora o en las dos últimas horas del parque.</strong> Es la atracción que mejor funciona cuando en la familia hay chicos de todas las edades: los más grandes se ríen con el humor de los cortos y los más chicos no se pierden nada.</p>
<p>Está adentro del Teatro Chino, el edificio rojo al fondo de Hollywood Boulevard, y abrió en 2020 en el lugar donde antes funcionaba The Great Movie Ride. Fue la primera atracción de Disney con Mickey y sus amigos como protagonistas.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Hollywood Studios, Hollywood Boulevard (Teatro Chino)"),("Tipo","Paseo oscuro en un tren sin rieles, bajo techo y con aire acondicionado"),("Altura mínima","No tiene: suben todos"),("Intensidad","Suave: giros y alguna frenada de sorpresa, sin bajadas"),("Duración","Unos 5 minutos de paseo, más 2 de corto en la sala previa"),("Fila rápida","Lightning Lane Multi Pass (del grupo de las más pedidas)"),("Chicos","Los menores de 7 años suben con alguien de 14 o más"),("Silla de ruedas","Hay que pasar de la silla o el scooter al vehículo")])}
<h2>Cómo es por dentro</h2>
<p>La idea es simple y está muy bien hecha: entran a un cine para ver un corto nuevo de Mickey, algo sale mal en la pantalla y terminan adentro del dibujo animado, subidos a un tren que maneja Goofy. A partir de ahí, el tren se suelta y recorre una feria, un parque con cascada que termina bajo el agua y una ciudad llena de detalles.</p>
<p>Los vehículos no van sobre rieles: se separan, giran y se vuelven a juntar, así que cada vagón ve las escenas desde un ángulo distinto. Disney lo llama 2½D: dibujos planos que parecen salir de la pared. Por eso vale la pena repetirla si la fila acompaña.</p>
<p>Presten atención a la sala previa: el corto arma la historia, y el final, con el tren "atravesando" la pantalla, es el momento que más sorprende. Es un efecto de imagen y sonido, nada se mueve de verdad.</p>
<h2>Cuándo ir</h2>
<p>Es de las filas más parejas del parque: casi nunca está vacía. En un día común ronda los 50 minutos, con los picos cerca del mediodía, y en los días más llenos pasa la hora. Lo más corto suele estar en la primera hora y, sobre todo, a la noche, en las dos últimas horas antes del cierre.</p>
<p>Nuestra recomendación: <strong>dejen la mañana para las que más rápido se llenan, como {SLINKY}, y hagan Runaway Railway a la noche</strong>, cuando mucha gente se va o está esperando el show de cierre. Mientras estén en la fila antes del horario de cierre, los dejan subir.</p>
<p>Al ser bajo techo, también es un buen refugio para la hora de más calor o para cuando se larga una tormenta de la tarde.</p>
<h2>¿Conviene el Multi Pass?</h2>
<p>En Hollywood Studios es de las que más rinden con el Multi Pass, porque la fila es larga todo el día y no hay una hora en la que se vacíe del todo. Está en el grupo de las más pedidas del parque, así que compite con otras grandes para la primera reserva. Si su prioridad es otra, hagan esta a la noche sin pagar. Antes de comprar, lean {LL}.</p>
<h2>Con chicos chicos</h2>
<p>No tiene altura mínima y no asusta: es de las primeras que recomendamos para chicos de 2 a 6 años. Hay tramos oscuros, ruidos fuertes y algún giro rápido que toma de sorpresa, pero todo en clave de dibujo animado. Los menores de 7 años tienen que ir con alguien de 14 o más. Más ideas para esa edad, en {CHICOS}.</p>
<p>Para quien camina poco, la fila es bajo techo pero larga, y para subir hay que pasar de la silla de ruedas o el scooter al vehículo. Tiene audiodescripción y subtítulos para quien los necesite. Más consejos en {ABUELOS}.</p>
<h2>Muy cerca</h2>
<p>Desde la puerta del Teatro Chino se llega caminando en pocos minutos a {TSM}, la otra que funciona para cualquier altura en el parque: juntas arman una mañana o una noche ideal con chicos chicos. Todo el parque, en {HS}.</p>""",
  faq=[("¿Cuánto dura Mickey & Minnie's Runaway Railway?","Unos 5 minutos de paseo, más unos 2 minutos de corto animado en la sala previa."),
       ("¿Runaway Railway tiene altura mínima?","No: suben todos, bebés incluidos. Los menores de 7 años tienen que ir con alguien de 14 o más."),
       ("¿Cuándo hay menos fila en Runaway Railway?","En la primera hora y, sobre todo, en las dos últimas horas antes del cierre. Cerca del mediodía suele rondar los 50 minutos o más."),
       ("¿Runaway Railway asusta a los chicos?","En general no: tiene tramos oscuros, ruidos fuertes y giros de sorpresa, pero todo en clave de dibujo animado.")])

ficha = {"titulo_seo": A["tit"], "h1": A["h1"], "descripcion": A["desc"], "hero": A["foto"], "hero_alt": A["alt"],
         "bajada_tarjeta": A["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in A["faq"]],
         "cierre": CIERRE}
(R / "notas" / f"{SLUG}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
(R / "notas" / f"{SLUG}.html").write_text(A["cuerpo"])
subprocess.run(["python3", str(R / "nota_nueva.py"), SLUG], check=True)

# Guía de Hollywood Studios: enlace en la sección 6 y en la lista de guías por atracción
p = WEB / "blog/mejores-atracciones-hollywood-studios/index.html"
s = p.read_text(encoding="utf-8")
viejo = "<p>Un paseo oscuro sin rieles en Hollywood Boulevard.</p>"
if viejo in s:
    s = s.replace(viejo, f'<p>Un paseo oscuro sin rieles en Hollywood Boulevard. Esperas, cuándo ir y qué esperar con los más chicos, en la <a href="/blog/{SLUG}/">guía de Mickey &amp; Minnie\'s Runaway Railway</a>.</p>', 1)
lista = '<a href="/blog/toy-story-mania/">Toy Story Mania!</a>. Altura, cuánto asusta'
if lista in s and f"/blog/{SLUG}/\">Runaway" not in s:
    s = s.replace(lista, f'<a href="/blog/toy-story-mania/">Toy Story Mania!</a> · <a href="/blog/{SLUG}/">Runaway Railway</a>. Altura, cuánto asusta', 1)
p.write_text(s, encoding="utf-8")

# Tabla de atracciones: fila nueva después de Toy Story Mania!
p = WEB / "blog/atracciones-disney-universal-orlando/index.html"
s = p.read_text(encoding="utf-8")
fila_tsm = '<tr><td><a href="/blog/toy-story-mania/">Toy Story Mania!</a></td><td>Hollywood Studios</td><td>Sin mínimo</td><td>Suave</td><td>Multi Pass</td></tr>'
if fila_tsm in s and f"/blog/{SLUG}/" not in s:
    s = s.replace(fila_tsm, fila_tsm + f'<tr><td><a href="/blog/{SLUG}/">Mickey &amp; Minnie\'s Runaway Railway</a></td><td>Hollywood Studios</td><td>Sin mínimo</td><td>Suave</td><td>Multi Pass</td></tr>', 1)
p.write_text(s, encoding="utf-8")
