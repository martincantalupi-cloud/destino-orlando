"""Guías por atracción, tanda 8 (17 dic 2026): Jungle Cruise (Magic Kingdom). Arma ficha + cuerpo en scripts/notas/ y corre nota_nueva.py.
Datos de Ana (17 dic): web oficial de Disney (cualquier altura, unos 10 minutos, paseo en bote con capitán por ríos de Asia, África y Sudamérica;
hasta el 4 ene 2027 es Jingle Cruise), BlogMickey (último día de Jingle Cruise el lun 4 ene 2027; vuelve la versión de siempre el mar 5),
TouringPlans (unos 8 minutos, sin altura, Jingle Cruise del 3 nov 2026 al 4 ene 2027), The Mouse For Less (esperas que suelen llegar a 50 min
y en días llenos a 90; el templo oscuro puede asustar a los más chicos; se puede subir sin dejar la silla de ruedas o el scooter; menores de 7 con
alguien de 14 o más; sin Rider Switch; la experiencia depende mucho del capitán), AllEars (menos espera a primera hora o después de los fuegos;
de noche es otra experiencia, más fresca y un poco más misteriosa), Wandering in Disney (Multi Pass, conviene reservarla temprano porque al
mediodía la fila crece), WDWMagic (abrió el 1 oct 1971; 2021: más humor, escenas nuevas, oficina de los capitanes en la fila; menores de 7 acompañados).
Fotos: Sankuru Sadie (bote de Magic Kingdom), capitán con micrófono y cartel de Jingle Cruise, de Wikimedia Commons (buscar_fotos.py + bajar_fotos.py).
Correr desde la raíz del repo."""
import json, subprocess, pathlib

R = pathlib.Path(__file__).resolve().parent
LL = '<a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a>'
MK = '<a href="/blog/mejores-atracciones-magic-kingdom/">las mejores atracciones de Magic Kingdom</a>'
INGLES = '<a href="/blog/disney-sin-hablar-ingles/">Disney sin hablar inglés</a>'
NAVIDAD = '<a href="/blog/navidad-disney-world/">Navidad en Disney World</a>'
PIRATES = '<a href="/blog/pirates-of-the-caribbean-disney/">Pirates of the Caribbean</a>'
CHICOS = '<a href="/blog/disney-con-chicos-de-2-a-6-anos/">Disney con chicos de 2 a 6 años</a>'
ABUELOS = '<a href="/blog/abuelos-en-disney/">Disney con abuelos</a>'
CIERRE = ('Para esta guía nos apoyamos en las fuentes más confiables (la <a rel="noopener" target="_blank" '
          'href="https://disneyworld.disney.go.com/attractions/magic-kingdom/jungle-cruise/">página oficial de la atracción</a>, '
          'la ficha de <a rel="noopener" target="_blank" href="https://touringplans.com/magic-kingdom/attractions/jungle-cruise">TouringPlans</a> '
          'y la de <a rel="noopener" target="_blank" href="https://www.themouseforless.com/walt-disney-world/parks/magic-kingdom/jungle-cruise/">The Mouse For Less</a>) '
          'y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Disney cambia reglas y atracciones '
          'seguido: antes de viajar, denle una última mirada a la web oficial.')
REL = ["/blog/mejores-atracciones-magic-kingdom/", "/blog/pirates-of-the-caribbean-disney/", "/blog/disney-sin-hablar-ingles/"]

def ficha_tabla(filas):
    return "<table><thead><tr><th>Dato</th><th>Detalle</th></tr></thead><tbody>" + "".join(
        f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas) + "</tbody></table>"

A = [
 dict(slug="jungle-cruise-disney", foto="sankuru-sadie.jpg",
  alt="Un bote de Jungle Cruise con techo a rayas, cargando pasajeros en el muelle de Adventureland, en Magic Kingdom",
  tit="Jungle Cruise en Disney: chistes, esperas y cuándo ir",
  h1="Jungle Cruise en Magic Kingdom: de qué se trata, cuánto se espera y cuándo ir",
  desc="Jungle Cruise es el paseo en bote con capitán de Adventureland: sin altura mínima y unos 10 minutos. Cuándo hay menos fila, Jingle Cruise y Multi Pass.",
  bajada="Un paseo en bote por ríos de selva con un capitán que no para de hacer chistes. Para cualquier altura, y con su versión navideña hasta el 4 de enero.",
  cuerpo=f"""<p><strong>Jungle Cruise es el paseo en bote de Adventureland: no tiene altura mínima, dura entre 8 y 10 minutos y lo guía un capitán que cuenta chistes todo el viaje. Al mediodía la fila suele pasar los 45 minutos; a primera hora o después de los fuegos, baja mucho.</strong> Elefantes bañándose, hipopótamos que asoman, una cascada, un templo perdido en la selva: es una de las atracciones que abrieron con el parque, en 1971, y sigue siendo de las que más risas sacan.</p>
<p><strong>Hasta el lunes 4 de enero de 2027 funciona como Jingle Cruise</strong>, la versión navideña: el mismo recorrido, con adornos de Navidad en el muelle y en la selva, y chistes de temporada. El martes 5 de enero vuelve la Jungle Cruise de siempre. Lo demás que pasa en esas semanas, en {NAVIDAD}.</p>
<h2>La ficha</h2>
{ficha_tabla([("Parque y zona","Magic Kingdom, Adventureland"),("Tipo","Paseo en bote al aire libre, con capitán que narra en inglés"),("Altura mínima","No tiene: suben todos"),("Intensidad","Suave: sin bajadas. Un tramo oscuro en el templo"),("Duración","Entre 8 y 10 minutos"),("Fila rápida","Lightning Lane Multi Pass"),("Chicos","Los menores de 7 años suben con alguien de 14 o más"),("Silla de ruedas","Se puede subir al bote sin dejar la silla ni el scooter")])}
<h2>Los chistes del capitán (y si no hablan inglés)</h2>
{{{{foto jungle-cruise-at-magic-kingdom.jpg|El capitán de un bote de Jungle Cruise habla por el micrófono mientras los pasajeros miran la selva}}}}
<p>Lo que hace distinta a Jungle Cruise no son los animales, es el capitán. Cada bote lo maneja un empleado del parque que narra el viaje con juegos de palabras, chistes malos a propósito y bromas con los pasajeros. Por eso nunca hay dos vueltas iguales: depende mucho de quién les toque.</p>
<p>Los chistes son en inglés y rápidos. Si en la familia nadie lo habla, igual vale la pena: los chicos disfrutan los animales, la cascada y el templo, y el tono del capitán se entiende aunque no se entienda cada palabra. Más ideas para moverse sin inglés, en {INGLES}.</p>
<p>En 2021 Disney renovó el paseo: sumó escenas nuevas, más humor y una oficina de los capitanes en la fila, llena de detalles para mirar mientras esperan.</p>
<h2>Cuándo ir</h2>
<p>Es de las filas más largas de Adventureland en las horas de calor: suele rondar los 50 minutos y en los días más llenos llega a 90. Nuestra recomendación: <strong>vayan apenas abre el parque o después de los fuegos</strong>, cuando mucha gente se va. Mientras estén en la fila antes del cierre, los dejan subir.</p>
<p>Si pueden, súbanse una vez de noche: es más fresco, el paseo tiene otro clima y el templo se pone un poco más misterioso. De día, en cambio, se ven mejor los detalles y los animales.</p>
<p>El bote tiene techo, pero los costados quedan abiertos. Con sol fuerte, protector y gorra; con lluvia, ponchos.</p>
<h2>¿Conviene el Multi Pass?</h2>
<p>Sí, es de las que más rinden en Magic Kingdom: la fila crece al mediodía. Si no la hacen a primera hora, conviene que esté entre sus primeras reservas del Multi Pass. Antes de pagar, lean {LL}.</p>
<h2>Con chicos chicos</h2>
<p>No tiene altura mínima y es muy suave, así que funciona desde bebés. El único momento que puede asustar a los más chicos es el templo camboyano: un tramo oscuro dentro de unas ruinas. Dura poco y con un abrazo se pasa. Los menores de 7 años tienen que ir con alguien de 14 o más. Más ideas para esa edad, en {CHICOS}.</p>
<p>Para quien camina poco, es de las más cómodas del parque: se puede subir sin dejar la silla de ruedas o el scooter. Más consejos en {ABUELOS}.</p>
<h2>Muy cerca</h2>
{{{{foto jingle-cruise-sign.jpg|El cartel de Jingle Cruise en Magic Kingdom, decorado con guirnaldas, luces de colores y adornos de Navidad}}}}
<p>A pocos pasos está {PIRATES}, otro paseo en bote, que cierra desde el 11 de enero de 2027 por renovación. Si viajan en enero, Jungle Cruise es justo la que llena ese hueco en Adventureland. Todo el parque, en {MK}.</p>""",
  faq=[("¿Cuánto dura Jungle Cruise en Disney World?","Entre 8 y 10 minutos, en un bote con un capitán que narra el viaje por ríos de selva."),
       ("¿Jungle Cruise tiene altura mínima?","No: suben todos, bebés incluidos. Los menores de 7 años tienen que ir con alguien de 14 o más."),
       ("¿Cuándo hay menos fila en Jungle Cruise?","Apenas abre Magic Kingdom o después de los fuegos. Al mediodía suele pasar los 45 minutos y en días llenos llega a 90."),
       ("¿Qué es Jingle Cruise y hasta cuándo está?","Es la versión navideña de Jungle Cruise, con adornos y chistes de temporada. Está hasta el lunes 4 de enero de 2027; el 5 vuelve la de siempre.")]),
]

for a in A:
    ficha = {"titulo_seo": a["tit"], "h1": a["h1"], "descripcion": a["desc"], "hero": a["foto"], "hero_alt": a["alt"],
             "bajada_tarjeta": a["bajada"], "relacionadas": REL, "enlazar_desde": {}, "preguntas": [list(x) for x in a["faq"]],
             "cierre": CIERRE}
    (R / "notas" / f"{a['slug']}.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=1))
    (R / "notas" / f"{a['slug']}.html").write_text(a["cuerpo"])
    subprocess.run(["python3", str(R / "nota_nueva.py"), a["slug"]], check=True)
