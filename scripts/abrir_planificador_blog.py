"""Blog: el plan gratis abrió (8 dic). Los llamados pasan de 'muy pronto / anótense' a 'empiecen'.
Solo se promete en presente lo que el planificador hace hoy (revisado por Bruno contra web/index.html)."""
import re, glob
GEN = [
 ('<p>Muy pronto, su plan día por día, gratis y en español. <a href="/#empezar">Anótense y les avisamos ✨</a></p>',
  '<p>Su plan día por día, gratis y en español: lo arman en un minuto.</p>'),
 ('<h2>Su plan gratis, muy pronto ✨</h2><p>Estamos terminando el planificador que arma el viaje de su familia solo. Les avisamos apenas abra.</p>',
  '<h2>Su plan gratis ✨</h2><p>Qué parque cada día, qué reservar y cuándo, y a qué puede subir cada uno. Se arma en un minuto. <a href="/#empezar"><strong>Empezar mi plan →</strong></a></p><p>¿Quieren las novedades de los parques por mail?</p>'),
 ('<button type="submit">Avísenme</button>', '<button type="submit">Anotarme</button>'),
 ('>Muy pronto, su plan gratis</', '>Su plan gratis</'),
 ('>Muy pronto, su plan gratis<', '>Su plan gratis<'),
]
PARQUE_VIEJO = re.compile(r'Eso es lo que va a hacer el planificador que estamos terminando(?:, día por día)?[.:] ?(?:<strong>)?<a href="/#empezar">[Aa]nótense y les avisamos</a>(?:</strong>)? apenas abra\.')
PARQUE_NUEVO = 'Eso hace el planificador: cuéntenle cómo es su familia y les arma cada día de parque en orden, con lo que puede subir cada uno. <a href="/#empezar">Armen su plan gratis</a>.'
PUNTUAL = {
 "cuanto-cuesta-disney-2027": [
  ('>Muy pronto, que la app haga la cuenta<', '>Armen su plan gratis<'),
  ('<p>Pongan cuántos son y <a href="/blog/cuantos-dias-disney-universal/">cuántos días</a> van, y el planificador que estamos terminando les va a calcular el total estimado, con moneda y fecha. <a href="/#empezar">Anótense y les avisamos</a> apenas abra.</p>',
   '<p>Pongan cuántos son y <a href="/blog/cuantos-dias-disney-universal/">cuántos días</a> van, y el planificador les arma el viaje día por día, con lo que tienen que reservar y cuándo. <a href="/#empezar">Empezar mi plan gratis</a>.</p>')],
 "cuantos-dias-disney-universal": [
  ('>Muy pronto, el suyo armado solo<', '>El suyo, armado solo<'),
  ('<p>Estamos terminando el planificador: con cuántos son y cuántos días van, va a armar el borrador con descansos y parques alternados, y ustedes lo van a poder cambiar como quieran. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>Con cuántos son y cuántos días van, el planificador arma el borrador con descansos y parques alternados, y ustedes lo cambian como quieran.</p>')],
 "disney-y-universal-mismo-viaje": [
  ('>Muy pronto, que la app lo arme<', '>Que la app lo arme<'),
  ('<p>El planificador que estamos terminando va a mezclar los dos complejos solo, con descansos y parques alternados, y después lo van a poder cambiar como quieran. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>El planificador mezcla los dos complejos solo, con descansos y parques alternados, y después lo cambian como quieran. <a href="/#empezar">Empezar mi plan gratis</a>.</p>')],
 "calendario-viaje-disney": [
  ('>Muy pronto, que la app se acuerde por ustedes<', '>Que la app se acuerde por ustedes<'),
  ('<p>Estamos terminando el planificador: con su fecha de llegada va a armar este calendario, les va a avisar qué toca y va a celebrar con ustedes cada paso cumplido. <a href="/#empezar">Anótense y les avisamos</a> apenas abra.</p>',
   '<p>Con su fecha de llegada, el planificador arma este calendario, les muestra qué toca y celebra con ustedes cada paso cumplido. Cada paso se puede agendar en su calendario con un toque.</p>')],
 "disney-world-primera-vez-guia-familias": [
  ('>Muy pronto: su plan en 2 minutos<', '>Su plan en 2 minutos<'),
  ('<p>Estamos terminando el planificador de Había una vez Orlando. Con cuántos son y cuántos días van, les va a armar un borrador día por día, con descansos y parques alternados, y los va a acompañar: qué hacer antes de viajar y qué hacer primero cada día en el parque. <a href="/#empezar">Anótense y les avisamos</a> apenas abra.</p>',
   '<p>Con cuántos son y cuántos días van, el planificador de Había una vez Orlando les arma un borrador día por día, con descansos y parques alternados, y los acompaña: qué hacer antes de viajar y qué hacer primero cada día en el parque.</p>')],
 "mejores-atracciones-epic-universe": [
  ('Ya saben qué vale la pena y qué estará cerrado. Ahora falta el orden: por qué mundo empezar, a qué puede subir cada uno y dónde reservar la cena. Eso es lo que va a hacer el planificador que estamos terminando, día por día. <strong><a href="/#empezar">Anótense y les avisamos</a></strong> apenas abra.',
   'Ya saben qué vale la pena y qué estará cerrado. Ahora falta el orden: qué hacer primero y a qué puede subir cada uno. Eso hace el planificador, día por día. <strong><a href="/#empezar">Armen su plan gratis</a></strong>.')],
 "epic-universe-o-universal-studios": [
  ('<p>Muy pronto, con cuántos días tienen para Universal y quién viaja, el planificador les va a proponer qué parque va cada día y qué tipo de entrada conviene mirar. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>Con cuántos días tienen y quién viaja, el planificador les propone qué parque va cada día, y lo cambian con un toque. <a href="/#empezar">Armen su plan gratis</a>.</p>')],
 "express-pass-universal-hoteles": [
  ('<p>Muy pronto, con su hotel y los días de Universal, el planificador les va a avisar qué días tienen Express incluido, en qué parques sirve y en cuáles no, para que nadie se lleve la sorpresa en la entrada de la fila. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>El planificador les arma los días de Universal y, si duermen en un hotel de Universal, les recuerda en cada día la entrada anticipada. <a href="/#empezar">Armen su plan gratis</a>.</p>')],
 "truco-recuerdos-disney": [
  (' Muy pronto, el planificador lo va a hacer por ustedes: <a href="/#empezar">anótense y les avisamos</a>.', '')],
 "fechas-mas-baratas-disney-2027": [
  ('<p>Estamos armando un semáforo de multitudes día por día. Muy pronto, el planificador les va a decir qué parque conviene cada día de su viaje.</p>',
   '<p>Nuestro <a href="/blog/cuando-hay-menos-gente-disney/">semáforo de multitudes</a> les dice cómo viene cada semana, y el plan gratis se lo muestra en cada día de Disney de su viaje. <a href="/#empezar">Empezar mi plan gratis</a>.</p>')],
 "cambio-de-padres-rider-switch": [
  ('<p>Muy pronto, con la altura de cada chico, el planificador les va a marcar en cada día qué atracciones van a necesitar cambio de padres. Ustedes solo van a elegir quién sube primero. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>Con la altura del más bajito, el planificador les marca en cada día de parque qué atracciones van a necesitar cambio de padres. Ustedes solo eligen quién sube primero. <a href="/#empezar">Armen su plan gratis</a>.</p>')],
 "cuando-hay-menos-gente-disney": [
  ('y muy pronto va a estar adentro de su plan gratis, día por día.', 'y ya está adentro del plan gratis: lo ven en cada día de Disney de su viaje.')],
}

PUNTUAL.update({
 "abuelos-en-disney": [('<p>Estamos terminando el planificador: van a cargar quién viaja, abuelos incluidos, y el plan va a armar días más livianos, pausas al mediodía y un día libre cada tres. <a href="/#empezar">Anótense y les avisamos</a> apenas abra.</p>',
   '<p>En el planificador cargan quién viaja, abuelos incluidos, y el plan les suma pausas a la sombra, la del mediodía y un día libre cada tres. <a href="/#empezar">Armen su plan gratis</a>.</p>')],
 "centro-cuidado-bebes-disney": [('<p>Estamos terminando el planificador: si viajan con bebé, va a armar cada día con llegada temprano, pausa al mediodía y menos caminatas, y les va a recordar dónde queda el centro de cuidado de bebés del parque que les toca. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>Si viajan con bebé, el planificador les arma cada día de parque con la pausa del mediodía y les recuerda buscar el centro de cuidado de bebés apenas entran. <a href="/#empezar">Armen su plan gratis</a>.</p>')],
 "gastos-ocultos-disney-orlando": [('<p>El planificador que estamos terminando va a armar el presupuesto del viaje con estas líneas incluidas, para que vean el número completo antes de pagar nada. <a href="/#empezar">Anótense y les avisamos</a>.</p>',
   '<p>Con esta lista al lado, armen su plan gratis: el planificador les ordena los días y les marca qué reservar y cuándo, así cada gasto llega con tiempo y sin sorpresas. <a href="/#empezar">Empezar mi plan</a>.</p>')],
 "errores-primera-vez-disney": [('<p>El planificador que estamos terminando va a evitar la mitad de estos errores solo: va a armar los días con descansos, avisarles cuándo reservar cada cosa y decirles cada mañana qué hacer primero. <a href="/#empezar">Anótense y les avisamos</a> apenas abra.</p>',
   '<p>El planificador les evita la mitad de estos errores solo: arma los días con descansos, les avisa cuándo reservar cada cosa y les dice cada mañana qué hacer primero. <a href="/#empezar">Armen su plan gratis</a>.</p>')],
 "test-que-parque-es-tu-familia": [('Buenísimo: su viaje necesita los dos parques. Muy pronto, el planificador los va a combinar solo.',
   'Buenísimo: su viaje necesita los dos parques. <a href="/#empezar">El planificador los combina solo</a>.')],
 "alturas-minimas-disney": [
  ('Anótenla junto a la lista de atracciones de cada día. Muy pronto el planificador lo va a hacer por ustedes: <a href="/#empezar">anótense y les avisamos</a>.',
   'Anótenla junto a la lista de atracciones de cada día, o dejen que lo haga el planificador: cuéntenle cuánto mide el más bajito y en cada día les marca a qué no llega. <a href="/#empezar">Armen su plan gratis</a>.'),
  ('La tabla de Universal Studios, Islands of Adventure y <a href="/blog/epic-universe-guia-primera-visita/">Epic Universe</a> llega en una próxima nota.',
   'La tabla de Universal Studios, Islands of Adventure y <a href="/blog/epic-universe-guia-primera-visita/">Epic Universe</a> está en nuestra nota de <a href="/blog/alturas-minimas-universal-orlando/">alturas mínimas en Universal</a>.')],
})
PUNTUAL["calendario-viaje-disney"].append(('Es el mismo que va a tener el planificador que estamos terminando, con las fechas calculadas para su llegada.', 'Es el mismo que arma el planificador, con las fechas calculadas para su llegada.'))
for f in sorted(glob.glob("web/blog/*/index.html")):
    nota = f.split("/")[2]; s = o = open(f, encoding="utf-8").read()
    for a, b in GEN: s = s.replace(a, b)
    for a, b in PUNTUAL.get(nota, []):
        if a not in s and (not b or b in s): continue
        assert a in s, (nota, a[:60]); s = s.replace(a, b)
    s = PARQUE_VIEJO.sub(PARQUE_NUEVO, s)
    if s != o: open(f, "w", encoding="utf-8").write(s); print("OK", nota)
