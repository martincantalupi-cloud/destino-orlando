"""Guías por atracción, tanda 5 (14 dic 2026): Tiana's Bayou Adventure. Arma ficha + cuerpo en scripts/notas/ y corre nota_nueva.py.
Datos de Ana (14 dic): web oficial de Disney (102 cm, caída de 50 pies), Disney Parks Blog (puede mojar, foto en la caída),
TouringPlans (unos 9 minutos, mejores horarios, Multi Pass), reapertura anticipada el sáb 12 dic (WDWNT e Inside the Magic; estaba anunciada para el 18).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
ALT = '<a href="/herramientas/a-que-atracciones-llega-mi-hijo/">calculadora de alturas</a>'
RS = '<a href="/blog/cambio-de-padres-rider-switch/">cambio de padres (Rider Switch)</a>'
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
MK = '<a href="/blog/mejores-atracciones-magic-kingdom/">las mejores atracciones de Magic Kingdom</a>'
MOCHI = '<a href="/blog/que-llevar-mochila-disney-universal/">qué llevar en la mochila</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://disneyworld.disney.go.com/attractions/magic-kingdom/tianas-bayou-adventure/">página oficial de la atracción</a>, '
          'el <a rel="noopener" target="_blank" href="https://disneyparksblog.com/wdw/everything-to-know-before-you-drop-into-tianas-bayou-adventure-at-disney-world/">blog de los parques de Disney</a> '
          'y los tiempos de <a rel="noopener" target="_blank" href="https://touringplans.com/blog/when-to-ride-tianas-bayou-adventure/">TouringPlans</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-magic-kingdom/", "/blog/alturas-minimas-disney/", "/blog/big-thunder-mountain-railroad/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

A = [
 dict(slug="tianas-bayou-adventure", foto="tiana-s-bayou-adventure-magic-kingdom-1.jpg",
  alt="La montaña de Tiana's Bayou Adventure al atardecer, con la bajada final y el canal de los troncos bajo un puente de piedra",
  tit="Tiana's Bayou Adventure: altura, cuánto moja y cuándo ir",
  h1="Tiana's Bayou Adventure: altura mínima, cuánto moja y cuándo ir (ya reabrió)",
  desc="Tiana's Bayou Adventure volvió a abrir en Magic Kingdom: pide 102 cm, dura unos 9 minutos y la bajada moja. Para quién es, cuándo ir y el Multi Pass.",
  bajada="El paseo en troncos de Magic Kingdom volvió antes de lo anunciado: 102 cm, una bajada de 15 metros y mojadura asegurada.",
  cuerpo=f"""<p><strong>Tiana's Bayou Adventure es el paseo en troncos de Magic Kingdom: pide 102 cm, dura unos 9 minutos y termina con una bajada de 15 metros que moja.</strong> Estuvo cerrada por mantenimiento desde el 2 de noviembre y volvió a abrir el sábado 12 de diciembre, casi una semana antes de lo anunciado. Si viajan en estas fiestas, ya la tienen.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Frontierland"),("Tipo","Paseo en troncos por el agua, con una gran bajada final"),("Altura mínima","102 cm (40 pulgadas)"),("Intensidad","Media: el viaje es tranquilo y musical, la emoción está en la bajada"),("¿Moja?","Sí. En la bajada final, bastante; adelante, más"),("Duración","Unos 9 minutos"),("Fila rápida","Lightning Lane Multi Pass, entre las más buscadas del parque")])}
<h2>¿Para quién es?</h2>
<p>Casi todo el viaje es un paseo suave por el pantano, con música, animales que cantan y una fiesta de carnaval al final. Lo que asusta a algunos chicos es la bajada: unos 15 metros (50 pies) de golpe, justo antes del final. Si a su hijo le gustó Big Thunder Mountain, esta la va a disfrutar.</p>
<p>Los 102 cm son el filtro. ¿El más chico no llega? Pidan el {RS} en la entrada: un adulto espera con él y después cambian sin volver a hacer la fila. Para ver a qué otras atracciones llega, usen la {ALT}.</p>
<h2>Cuánto moja (y qué hacer)</h2>
<p>Moja. Algunos bajan con unas gotas y otros, empapados: depende del asiento y de la suerte. Los de adelante se llevan la peor parte. En diciembre, con las mañanas frescas de Orlando, conviene no hacerla a primera hora si no quieren pasar el resto de la mañana con frío.</p>
<p>Nuestra recomendación: un poncho liviano en la mochila (en el parque los venden, pero más caros) y una bolsa para el celular. Lo demás que conviene llevar, en {MOCHI}. En la bajada les sacan una foto que después pueden ver en la app de Disney.</p>
<h2>Cuándo ir</h2>
<p>Las esperas más cortas suelen darse en tres momentos: apenas abre el parque, a la tarde durante el desfile y entre las 5 y las 6. En días de calor, de noche también es buena idea: el agua refresca y la montaña iluminada es otra cosa.</p>
<p>Ojo con estos primeros días: después de una reapertura, la atracción puede frenar un rato o abrir más tarde mientras terminan de ajustarla. Antes de cruzar el parque, miren en la app si figura abierta.</p>
<p>Con el Multi Pass, elíjanla entre las primeras: es de las que se agotan antes, sobre todo en temporada alta. Antes de pagar, lean {LL}.</p>
<h2>Para seguir el día</h2>
<p>Big Thunder Mountain Railroad queda al lado, en Frontierland, y pide 97 cm. <a href="/blog/pirates-of-the-caribbean-disney/">Pirates of the Caribbean</a>, a pocos pasos en Adventureland, es un paseo en bote sin altura mínima, pero cierra desde el 11 de enero de 2027 hasta fines de 2027: si viajan antes, no se la pierdan. Todo el parque, en {MK}.</p>""",
  faq=[("¿Tiana's Bayou Adventure está abierta?","Sí. Volvió a abrir el 12 de diciembre de 2026, después de estar cerrada por mantenimiento desde el 2 de noviembre. En los primeros días puede tener pausas: miren su estado en la app antes de ir."),
       ("¿Cuánto hay que medir para Tiana's Bayou Adventure?","102 cm (40 pulgadas). Si alguien no llega, el cambio de padres permite que el resto suba sin volver a hacer la fila."),
       ("¿Tiana's Bayou Adventure moja mucho?","Sí, sobre todo en la bajada final y en los asientos de adelante. Un poncho liviano y una bolsa para el celular resuelven."),
       ("¿Tiana's Bayou Adventure entra en el Multi Pass?","Sí, entra en el Lightning Lane Multi Pass y es de las más buscadas de Magic Kingdom: conviene elegirla entre las primeras.")]),
]

for a in A:
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]],
             "cierre": CIERRE}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
