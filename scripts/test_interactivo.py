#!/usr/bin/env python3
"""Test "¿qué parque de Orlando es su familia?" interactivo (Tomás y Emi, 9 dic 2026).
Reemplaza las preguntas sueltas por un formulario de un toque por respuesta, con resultado,
foto del parque, compartir (?r=A..E) y "volver a hacer el test". Sin JS se lee igual (lista de resultados).
Uso: python3 scripts/test_interactivo.py web"""
import re, sys, os, datetime, html
os.chdir(sys.argv[1] if len(sys.argv) > 1 else "web")
F = "blog/test-que-parque-es-tu-familia/index.html"
HOY = datetime.date.today()
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
s = open(F, encoding="utf-8").read()
if 'id="test-form"' in s:
    print("ya es interactivo"); sys.exit(0)

PREGUNTAS = [
 ("Un sábado ideal en familia es…", ["Una película de las de siempre, todos juntos en el sillón.", "Probar un restaurante de comida de otro país.", "Ir al cine a ver el estreno de acción.", "Una caminata con picnic al aire libre.", "Una maratón de videojuegos."]),
 ("¿Quién manda en el viaje?", ["Los más chicos.", "Los curiosos que preguntan todo.", "Los que quieren adrenalina.", "Los amantes de los animales.", "Los fanáticos de las sagas."]),
 ("¿Qué no puede faltar en la mochila?", ["Las orejitas y la cámara.", "Una libreta para anotar sabores.", "Ganas de gritar.", "Binoculares.", "La remera de su saga favorita."]),
 ("¿Fila larga o show bajo techo?", ["Fila, si al final hay un personaje.", "Show, si aprendemos algo.", "Fila, si la bajada vale la pena.", "Ni una ni otra: preferimos pasear.", "Fila, si es la atracción nueva."]),
 ("¿Cómo termina el día perfecto?", ["Con fuegos artificiales.", "Con una cena larga y un postre raro.", "Con las piernas temblando.", "Con el atardecer.", "Con una foto épica."]),
 ("¿Qué frase define a su familia?", ["\"Que nunca se termine la infancia.\"", "\"Hay que conocer el mundo.\"", "\"La vida es una película.\"", "\"La naturaleza es mágica.\"", "\"Lo nuevo primero.\""]),
 ("Si su familia pudiera tener un superpoder…", ["Volar.", "Hablar todos los idiomas.", "Ser invencibles.", "Hablar con los animales.", "Viajar entre mundos."]),
]
LET = "ABCDE"

def foto(arch, alt, autor, lic, lic_url, pag):
    return (f'<figure class="foto"><img src="/fotos/commons/{arch}" alt="{alt}" loading="lazy" decoding="async" width="960" height="640">'
            f'<figcaption>Foto: {autor} · <a href="{lic_url}" rel="noopener" target="_blank">{lic}</a> · '
            f'<a href="{pag}" rel="noopener" target="_blank">vía Wikimedia Commons</a></figcaption></figure>')

PARQUES = {
 "A": ("Magic Kingdom", "🏰", "/blog/mejores-atracciones-magic-kingdom/",
       "Su familia es de clásicos. Castillo, desfiles y fuegos: es el parque donde la infancia no se termina. Vayan el primer día completo y quédense hasta el final.",
       foto("cinderella-castle-january-2021.jpg", "Castillo de Cenicienta visto desde Main Street U.S.A. en un día soleado, Magic Kingdom", "Backattaxk251", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "https://commons.wikimedia.org/wiki/File:Cinderella_Castle_January_2021.jpg")),
 "B": ("EPCOT", "🌐", "/blog/mejores-atracciones-epcot/",
       "Curiosos y viajeros. El mundo en un parque, sabores de muchos países y atracciones grandes. Dejen los pabellones de los países para la tarde.",
       foto("spaceship-earth-at-night.jpg", "Spaceship Earth iluminada de noche en EPCOT", "Benjamin D. Esham (bdesham)", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "https://commons.wikimedia.org/wiki/File:Spaceship_Earth_at_night.jpg")),
 "C": ("Hollywood Studios", "🎬", "/blog/mejores-atracciones-hollywood-studios/",
       "Familia de película. Acción, emoción y atracciones que se sienten como entrar en la pantalla. La primera hora vale oro.",
       foto("the-twilight-zone-tower-of-terror-2024.jpg", "El edificio de Tower of Terror en Sunset Boulevard, Hollywood Studios", "Jedi94", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "https://commons.wikimedia.org/wiki/File:The_Twilight_Zone_Tower_of_Terror,_2024.jpg")),
 "D": ("Animal Kingdom", "🌳", "/blog/mejores-atracciones-animal-kingdom/",
       "Aventureros de alma. Animales de verdad, paisajes increíbles y ritmo más tranquilo. Lleguen temprano, que los animales están más activos.",
       foto("giraffes-grazing-among-trees-on-kilimanjaro-safaris-savanna-disney-s-animal-king.jpg", "Jirafas caminando entre árboles de la sabana de Kilimanjaro Safaris en Animal Kingdom", "ThrillZing", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0", "https://commons.wikimedia.org/wiki/File:Giraffes_grazing_among_trees_on_Kilimanjaro_Safaris_savanna,_Disney%27s_Animal_Kingdom,_June_2006_-_ThrillZing.jpg")),
 "E": ("Epic Universe", "✨", "/blog/epic-universe-guia-primera-visita/",
       "Lo nuevo es lo suyo. Mundos enteros detrás de portales y la sensación de estrenar algo. Elijan un mundo y vayan directo.",
       foto("stardust-racers-in-twilight.jpg", "La montaña rusa Stardust Racers al atardecer en Epic Universe", "Gfgbeach", "CC0", "http://creativecommons.org/publicdomain/zero/1.0/deed.en", "https://commons.wikimedia.org/wiki/File:Stardust_Racers_in_twilight.jpg")),
}

form = ['<p>Siete preguntas, un toque por respuesta, y al final les decimos qué parque va con su familia. Háganlo juntos: discutir cada respuesta es la mitad de la gracia.</p>',
        '<form id="test-form" class="test" novalidate><p class="test-avance" id="test-avance" aria-live="polite">Respondieron 0 de 7</p>']
for i, (q, ops) in enumerate(PREGUNTAS, 1):
    form.append(f'<fieldset class="preg" id="p{i}"><legend><span class="num">{i}</span> {html.escape(q, quote=False)}</legend>')
    for l, o in zip(LET, ops):
        form.append(f'<label class="op"><input type="radio" name="p{i}" value="{l}" required> <span>{html.escape(o, quote=False)}</span></label>')
    form.append('</fieldset>')
form.append('<p class="test-falta" id="test-falta" role="alert"></p><button type="submit" class="btn btn-test">Ver nuestro parque ✨</button></form>')

res = ['<section class="res" id="resultado" hidden tabindex="-1" aria-labelledby="res-titulo">',
       '<p class="res-compartido" id="res-compartido" hidden>Este es el resultado que les compartieron. Hagan el test y comparen.</p>',
       '<div class="res-foto" id="res-foto"></div><p class="res-eti">Su parque es</p><h2 id="res-titulo"></h2><p id="res-texto"></p>',
       '<p id="res-empate" hidden></p><p><a id="res-guia" href="#">Leer la guía del parque →</a></p>',
       '<div class="res-botones"><button type="button" class="btn" id="res-compartir">Compartir nuestro resultado</button>',
       '<a class="btn btn-borde" href="/#empezar">Armar el plan con su parque →</a>',
       '<button type="button" class="btn-link" id="res-otra">Volver a hacer el test</button></div><p class="res-estado" id="res-estado" aria-live="polite"></p></section>']

stat = ['<h2 id="resultados">Los cinco resultados</h2>']
for l, (n, e, url, txt, _) in PARQUES.items():
    stat.append(f'<p><strong>Mayoría {l}: <a href="{url}">{html.escape(n)}</a> {e}.</strong> {txt}</p>')
stat.append('<p><strong>¿Empate?</strong> Buenísimo: su viaje necesita los dos parques.</p>')

plantillas = "".join(f'<template id="foto-{l}">{p[4]}</template>' for l, p in PARQUES.items())
datos = "{" + ",".join(f'"{l}":{{"n":"{p[0]}","e":"{p[1]}","u":"{p[2]}","t":"{html.escape(p[3], quote=False)}"}}' for l, p in PARQUES.items()) + "}"

js = """<script>(function(){var P=%s,f=document.getElementById('test-form');if(!f)return;
var R=document.getElementById('resultado'),av=document.getElementById('test-avance'),fa=document.getElementById('test-falta'),est=document.getElementById('res-estado'),L='ABCDE',N=7,ultimo=null;
function cont(){var c=0;for(var i=1;i<=N;i++)if(f.querySelector('input[name=p'+i+']:checked'))c++;return c}
f.addEventListener('change',function(e){av.textContent='Respondieron '+cont()+' de '+N;fa.textContent='';
 var fs=e.target.closest('fieldset'),sig=fs&&fs.nextElementSibling;if(sig&&sig.tagName==='FIELDSET'&&!sig.querySelector('input:checked')&&window.matchMedia('(max-width:700px)').matches){var r=matchMedia('(prefers-reduced-motion: reduce)').matches;sig.scrollIntoView({behavior:r?'auto':'smooth',block:'start'})}});
function mostrar(top,emp,compartido){var p=P[top];ultimo=top;
 document.getElementById('res-titulo').textContent=p.n+' '+p.e;document.getElementById('res-texto').textContent=p.t;
 var g=document.getElementById('res-guia');g.href=p.u;g.textContent='Leer la guía de '+p.n+' →';
 var ft=document.getElementById('res-foto');ft.innerHTML='';ft.appendChild(document.getElementById('foto-'+top).content.cloneNode(true));
 var em=document.getElementById('res-empate');if(emp){em.hidden=false;em.textContent='Empate con '+P[emp].n+' '+P[emp].e+': buenísimo, su viaje necesita los dos parques.'}else{em.hidden=true}
 document.getElementById('res-compartido').hidden=!compartido;est.textContent='';
 R.hidden=false;R.classList.remove('aparece');void R.offsetWidth;R.classList.add('aparece');R.focus({preventScroll:true});
 R.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})}
f.addEventListener('submit',function(e){e.preventDefault();var n={A:0,B:0,C:0,D:0,E:0};
 for(var i=1;i<=N;i++){var x=f.querySelector('input[name=p'+i+']:checked');if(!x){fa.textContent='Les falta la pregunta '+i+'.';var q=f.querySelector('input[name=p'+i+']');q.focus();document.getElementById('p'+i).scrollIntoView({block:'center'});return}n[x.value]++}
 var o=L.split('').sort(function(a,b){return n[b]-n[a]||L.indexOf(a)-L.indexOf(b)});
 mostrar(o[0],n[o[1]]===n[o[0]]?o[1]:null,false);
 try{history.replaceState(null,'','?r='+o[0]+(n[o[1]]===n[o[0]]?o[1]:'')+'#resultado')}catch(_){}});
document.getElementById('res-otra').addEventListener('click',function(){f.reset();av.textContent='Respondieron 0 de '+N;R.hidden=true;try{history.replaceState(null,'',location.pathname)}catch(_){}f.querySelector('input').focus();document.getElementById('p1').scrollIntoView({block:'start'})});
document.getElementById('res-compartir').addEventListener('click',function(){if(!ultimo)return;var p=P[ultimo],u=location.origin+location.pathname+location.search,
 t='En el test de Había una vez Orlando nos salió '+p.n+' '+p.e+'. ¿Qué parque les sale a ustedes?';
 if(navigator.share){navigator.share({title:'¿Qué parque de Orlando es su familia?',text:t,url:u}).catch(function(){})}
 else if(navigator.clipboard){navigator.clipboard.writeText(t+' '+u).then(function(){est.textContent='¡Listo! Copiamos el enlace para que lo peguen donde quieran.'},function(){est.textContent=u})}else{est.textContent=u}});
var m=/[?&]r=([A-E])([A-E])?/.exec(location.search);if(m)mostrar(m[1],m[2]||null,true);
})();</script>""" % datos

css = """<style>/* test interactivo */
.test{margin:1.2em 0 0}.test-avance{position:sticky;top:0;z-index:2;background:var(--cream,#FFF8EA);margin:0;padding:8px 0;font-weight:700;color:var(--indigo,#27205F);font-size:.95rem}
.preg{border:0;margin:0 0 22px;padding:0;scroll-margin-top:48px}.preg legend{font-family:Georgia,serif;font-size:1.3rem;color:var(--indigo,#27205F);margin:0 0 10px;padding:0;line-height:1.25}
.preg .num{display:inline-grid;place-items:center;width:1.7em;height:1.7em;border-radius:50%;background:var(--violet,#5A43C4);color:#fff;font:700 .8em Arial,sans-serif;margin-right:6px;vertical-align:.15em}
.op{display:flex;gap:12px;align-items:center;min-height:48px;padding:10px 16px;margin:0 0 8px;background:var(--paper,#FFFCFA);border:2px solid #DED7EA;border-radius:16px;cursor:pointer;line-height:1.35;font-size:1rem}
.op input{width:22px;height:22px;flex:none;accent-color:var(--violet,#5A43C4);margin:0}.op:hover{border-color:#B9AEE6}
.op:has(input:checked){background:var(--lavender,#EAE6FF);border-color:var(--violet,#5A43C4)}.op:has(input:focus-visible){outline:3px solid var(--violet,#5A43C4);outline-offset:2px}
.test-falta{min-height:1.3em;color:#9B1C31;font-weight:700;margin:0 0 8px}.btn-test{border:0;cursor:pointer;font:700 17px Arial,sans-serif}
.res{background:var(--indigo,#27205F);color:var(--cream,#FFF8EA);border-radius:22px;padding:22px;margin:28px 0;scroll-margin-top:12px}.res:focus{outline:none}
.res h2{color:var(--cream,#FFF8EA);margin:.1em 0 .3em;font-size:2rem}.res a{color:var(--mint,#85E8D7)}.res .foto{margin:0 0 14px}.res .foto figcaption,.res .foto figcaption a{color:#CFC8F0}
.res-eti{margin:0;text-transform:uppercase;letter-spacing:.08em;font-size:.8rem;color:var(--mint,#85E8D7);font-weight:700}
.res-compartido{background:rgba(255,255,255,.1);border-radius:12px;padding:8px 12px;font-size:.95rem}
.res-botones{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:14px}.res-botones .btn{border:0;cursor:pointer;font:700 16px Arial,sans-serif}
.btn-borde{background:transparent!important;color:var(--cream,#FFF8EA)!important;box-shadow:inset 0 0 0 2px var(--mint,#85E8D7)}
.btn-link{background:none;border:0;color:var(--cream,#FFF8EA);text-decoration:underline;font:16px Arial,sans-serif;min-height:44px;cursor:pointer;padding:0 6px}
.res-estado{min-height:1.2em;margin:8px 0 0;font-weight:700;font-size:.95rem;overflow-wrap:anywhere}
.res.aparece{animation:res-aparece .6s ease-out}.res.aparece h2::after{content:" ✦";color:#F2B84B;display:inline-block;animation:res-chispa 1.2s ease-out}
@keyframes res-aparece{from{opacity:0;transform:translateY(14px) scale(.98)}to{opacity:1;transform:none}}
@keyframes res-chispa{0%{opacity:0;transform:scale(.2) rotate(-40deg)}60%{opacity:1;transform:scale(1.4) rotate(10deg)}100%{transform:none}}
@media (prefers-reduced-motion:reduce){.res.aparece,.res.aparece h2::after{animation:none}}
</style>"""

ini = s.index('<p class="meta">'); ini = s.index('</p>', ini) + 4
fin = s.index('<div class="cta">', ini)
nuevo = "\n" + "\n".join(form) + "\n" + "".join(res) + "\n" + "\n".join(stat) + "\n" + plantillas + "\n"
s = s[:ini] + nuevo + s[fin:]
s = s.replace("</head>", css + "</head>", 1)
s = s.replace("</body>", js + "</body>", 1)
s = re.sub(r'<nav class="lat-caja lat-indice"([^>]*)><h2>En esta guía</h2><ol>.*?</ol>',
           r'<nav class="lat-caja lat-indice"\1><h2>En esta guía</h2><ol><li><a href="#test-form">El test</a></li><li><a href="#resultados">Los cinco resultados</a></li></ol>', s, count=1, flags=re.S)
s = re.sub(r'Actualizado el \d+ de \w+ de \d{4}', f"Actualizado el {HOY.day} de {MESES[HOY.month-1]} de {HOY.year}", s)
s = re.sub(r'"dateModified": "[\d-]+"', f'"dateModified": "{HOY}"', s)
open(F, "w", encoding="utf-8").write(s)
sm = open("sitemap.xml", encoding="utf-8").read()
sm = re.sub(r"(/blog/test-que-parque-es-tu-familia/</loc><lastmod>)[\d-]+", rf"\g<1>{HOY}", sm)
open("sitemap.xml", "w", encoding="utf-8").write(sm)
print("OK test interactivo")
