"""Guías por atracción, tanda 6 (15 dic 2026): Pirates of the Caribbean (Magic Kingdom). Arma ficha + cuerpo en scripts/notas/ y corre nota_nueva.py.
Datos de Ana (15 dic): web oficial de Disney (sin altura mínima; cierra desde el 11 ene 2027 y vuelve cerca de fin de año),
WDW Magazine (último día el 10 ene; mismas escenas, efectos nuevos en la gruta y la tormenta), BlogMickey (anuncio de Disney, sin escenas nuevas),
TouringPlans (unos 8 minutos), AllEars (una bajada de unos 4 metros al principio, hay que pasar de la silla de ruedas al bote; fila casi toda bajo techo),
Mouse Hacking (salpica poco, en los costados; la gruta y la batalla pueden asustar a los más chicos; Multi Pass con buena disponibilidad).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
MK = '<a href="/blog/mejores-atracciones-magic-kingdom/">las mejores atracciones de Magic Kingdom</a>'
CERR = '<a href="/blog/atracciones-cerradas-disney-universal-2027/">atracciones cerradas en 2027, mes por mes</a>'
CHICOS = '<a href="/blog/disney-con-chicos-de-2-a-6-anos/">Disney con chicos de 2 a 6 años</a>'
TIANA = '<a href="/blog/tianas-bayou-adventure/">Tiana\'s Bayou Adventure</a>'
HM = '<a href="/blog/haunted-mansion-disney/">Haunted Mansion</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://disneyworld.disney.go.com/attractions/magic-kingdom/pirates-of-the-caribbean/">página oficial de la atracción</a>, '
          'los detalles de la renovación que publicó <a rel="noopener" target="_blank" href="https://www.wdw-magazine.com/pirates-of-the-caribbean-closing-2027/">WDW Magazine</a> '
          'y la ficha de <a rel="noopener" target="_blank" href="https://touringplans.com/magic-kingdom/attractions/pirates-of-the-caribbean">TouringPlans</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-magic-kingdom/", "/blog/atracciones-cerradas-disney-universal-2027/", "/blog/tianas-bayou-adventure/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

A = [
 dict(slug="pirates-of-the-caribbean-disney", foto="pirates-of-the-caribbean-magic-kingdom.jpg",
  alt="El cartel de tela de Pirates of the Caribbean colgado de unos mástiles en la entrada de la atracción, en Adventureland",
  tit="Pirates of the Caribbean: cierre 2027, si asusta y cuándo ir",
  h1="Pirates of the Caribbean en Magic Kingdom: cuándo cierra en 2027, si asusta y cuándo ir",
  desc="Pirates of the Caribbean cierra desde el 11 de enero de 2027 y vuelve hacia fin de año. Sin altura mínima, unos 8 minutos en bote: si asusta y cuándo ir.",
  bajada="El paseo en bote de Adventureland se despide el 10 de enero y vuelve hacia fines de 2027. Si viajan antes, no se lo pierdan.",
  cuerpo=f"""<p><strong>Pirates of the Caribbean es el paseo en bote de Adventureland: no tiene altura mínima, dura unos 8 minutos y tiene una sola bajada corta. Cierra desde el lunes 11 de enero de 2027 y vuelve hacia fines de 2027.</strong> El último día para subir es el domingo 10 de enero. Si su viaje cae antes, es de las que no se pueden dejar afuera; si cae durante 2027, acá les contamos qué hacer en su lugar.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Adventureland"),("Tipo","Paseo en bote por cuevas y un pueblo del Caribe, bajo techo"),("Altura mínima","No tiene: suben todos"),("Intensidad","Suave, con una bajada corta (unos 4 metros) al principio"),("¿Moja?","Poco: alguna salpicadura en la bajada, sobre todo en los costados del bote"),("Duración","Unos 8 minutos"),("Fila rápida","Lightning Lane Multi Pass"),("Silla de ruedas","Hay que pasar al bote, bajando un escalón")])}
<h2>El cierre de 2027: qué pasa y hasta cuándo</h2>
<p>Disney la cierra para una renovación larga: arreglos de los decorados y del sistema de botes, que llevan más de 50 años con agua, y efectos nuevos dentro de las mismas escenas. La gruta del principio va a tener luces y efectos nuevos, y la tormenta, efectos más modernos. La historia y las escenas siguen siendo las mismas.</p>
<p>La vuelta está anunciada para cerca de fin de año, antes de las fiestas, todavía sin día. Si viajan entre mediados de enero y noviembre de 2027, cuenten con que va a estar cerrada. Todo lo que cierra ese año, en {CERR}.</p>
<h2>¿Asusta a los chicos?</h2>
<p>Para la mayoría, no: es un paseo tranquilo, con canciones, cañonazos de mentira y muchísimo para mirar. Lo que puede asustar a los más chicos es el arranque, que es oscuro y tiene esqueletos, la bajada en la oscuridad y la batalla con cañones que viene enseguida. Con chicos de 2 o 3 años que se asustan con lo oscuro, mejor sentarlos en el medio del bote y contarles antes lo que van a ver.</p>
<p>Como no tiene altura mínima, sirve para toda la familia, abuelos incluidos. Más ideas para los más chicos, en {CHICOS}.</p>
<h2>Cuándo ir</h2>
<p>La fila es casi toda bajo techo y fresca, así que es un muy buen refugio al mediodía, cuando el calor aprieta. A primera hora casi no hay espera. Con Multi Pass suele haber lugar, así que pueden dejarla para la segunda o la tercera elección y reservar las primeras para las que se agotan antes. Antes de pagar, lean {LL}.</p>
<p>En estas últimas semanas antes del cierre, sobre todo entre Navidad y el 10 de enero, esperen más gente de lo normal: mucha familia quiere despedirla.</p>
<h2>Si viajan con Pirates cerrada</h2>
<p>Adventureland y Frontierland tienen otras para el mismo rato. {TIANA} es el paseo en troncos de al lado: pide 102 cm y moja más. Jungle Cruise es otro paseo en bote, al aire libre y con chistes del capitán. Y si lo que les gusta es lo oscuro y misterioso, {HM} queda a pocos pasos, en Liberty Square. Todo el parque, en {MK}.</p>""",
  faq=[("¿Cuándo cierra Pirates of the Caribbean en Disney World?","Cierra desde el lunes 11 de enero de 2027 por renovación. El último día para subir es el domingo 10 de enero."),
       ("¿Cuándo vuelve a abrir Pirates of the Caribbean?","Disney anunció la vuelta para cerca de fin de 2027, antes de las fiestas, todavía sin día. Mantiene la historia y las escenas, con efectos nuevos."),
       ("¿Pirates of the Caribbean tiene altura mínima?","No: suben todos, bebés incluidos. Tiene una sola bajada corta al principio y algunas escenas oscuras."),
       ("¿Pirates of the Caribbean entra en el Multi Pass?","Sí, entra en el Lightning Lane Multi Pass. Suele haber lugar, así que conviene guardar las primeras elecciones para las que se agotan antes.")]),
]

for a in A:
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]],
             "cierre": CIERRE}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
