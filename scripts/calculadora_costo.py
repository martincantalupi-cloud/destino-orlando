"""Genera /herramientas/cuanto-cuesta-disney/ (calculadora de presupuesto).

Reusa los estilos, el pie y el formulario de avisos del test de parques
para que la página se vea igual que el resto del sitio.
Correr desde la raíz del repo: python3 scripts/calculadora_costo.py
"""
import re, json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent / "web"
MODELO = (RAIZ / "blog/test-que-parque-es-tu-familia/index.html").read_text()

estilos = "".join(re.findall(r"<style>.*?</style>", MODELO, re.S)[:2])
script_mail = re.search(r'<script>\(function\(\)\{var A="https://88bda.*?</script>', MODELO, re.S).group(0)

URL = "https://habiaunavezorlando.com/herramientas/cuanto-cuesta-disney/"
TITULO = "Calculadora: ¿cuánto cuesta Disney desde su país?"
H1 = "¿Cuánto les cuesta Disney? La calculadora del viaje"
DESC = ("Calculen cuánto cuesta su viaje a Disney y Universal en 2027: entradas, hotel, comida, "
        "filas rápidas, traslados y vuelos, para toda la familia y desde su país.")
FOTO = "https://habiaunavezorlando.com/fotos/commons/cinderella-castle-january-2021.jpg"
HOY = "2026-12-13"

FAQ = [
    ("¿Cuánto cuesta un viaje a Disney para una familia de 4?",
     "Depende sobre todo de cuántos días de parque hacen, dónde duermen y cuándo van. Con la calculadora "
     "ponen su familia y sus días, y les da un rango con cada parte de la cuenta. Los vuelos los suman ustedes, "
     "porque cambian mucho según el país y la fecha."),
    ("¿Por qué la entrada de varios días sale menos por día?",
     "Disney baja el precio por día a medida que suman días: una entrada de 7 días sale bastante menos por día "
     "que una de 2. Por eso la calculadora usa el precio por día que corresponde a la cantidad de días que eligen."),
    ("¿Los chicos pagan entrada en Disney?",
     "Los menores de 3 años no pagan entrada. De 3 a 9 años pagan la tarifa de chico, que es apenas más barata "
     "que la de adulto. Desde los 10 años pagan como adultos."),
    ("Si pago con tarjeta desde Argentina, ¿cuánto se suma?",
     "Si pagan el resumen en pesos, se suma una percepción del 30% a cuenta de Ganancias. Se evita pagando "
     "el resumen con dólares propios, y quien no paga Ganancias ni Bienes Personales puede pedir la devolución a ARCA."),
]

ld_article = {"@context": "https://schema.org", "@type": "WebApplication", "name": H1,
              "description": DESC, "url": URL, "inLanguage": "es", "applicationCategory": "TravelApplication",
              "operatingSystem": "Cualquiera (funciona en el navegador)",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "publisher": {"@type": "Organization", "name": "Había una vez Orlando",
                            "url": "https://habiaunavezorlando.com"},
              "image": FOTO, "dateModified": HOY, "datePublished": HOY}
ld_migas = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://habiaunavezorlando.com/"},
    {"@type": "ListItem", "position": 2, "name": "Guías", "item": "https://habiaunavezorlando.com/blog/"},
    {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

CSS_CALC = """<style>/* calculadora */
.calc{background:var(--paper);border:1px solid #DED7EA;border-radius:22px;padding:20px;margin:1.2em 0}
.calc fieldset{border:0;margin:0 0 18px;padding:0}.calc legend{font-family:Georgia,serif;font-size:1.25rem;color:var(--indigo);margin:0 0 8px;padding:0}
.fila{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.campo{display:grid;gap:4px;font-size:.95rem;align-content:start}.campo span{color:var(--muted);font-size:.85rem;line-height:1.3}
.campo input,.campo select{min-height:46px;padding:8px 12px;border:2px solid #DED7EA;border-radius:14px;font:16px Arial,Helvetica,sans-serif;background:#fff;color:var(--ink);width:100%}
.campo input:focus-visible,.campo select:focus-visible{outline:3px solid var(--violet);outline-offset:2px;border-color:var(--violet)}
.ops{display:grid;gap:8px}.ops .op{display:flex;gap:10px;align-items:flex-start;padding:10px 14px;border:2px solid #DED7EA;border-radius:14px;background:#fff;cursor:pointer;font-size:.97rem;line-height:1.35}
.ops .op input{width:20px;height:20px;margin:2px 0 0;accent-color:var(--violet);flex:none}.ops .op:has(input:checked){background:var(--lavender);border-color:var(--violet)}
.ops .op small{display:block;color:var(--muted);font-size:.85rem}
.oculto{display:none!important}
.total{position:sticky;bottom:0;z-index:3;background:var(--indigo);color:var(--cream);border-radius:20px 20px 0 0;padding:14px 18px;margin:0 -20px -20px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;justify-content:space-between}
.total b{font-family:Georgia,serif;font-weight:400;font-size:1.6rem;color:#fff}.total small{color:#CFC8F0}
.res{background:var(--indigo);color:var(--cream);border-radius:22px;padding:22px;margin:24px 0}.res h2{color:var(--cream);margin:.1em 0 .3em}
.res table{display:table;font-size:.95rem}.res th{background:rgba(255,255,255,.12);color:var(--cream)}.res td,.res th{border-bottom:1px solid rgba(255,255,255,.18)}
.res td.n,.res th.n{text-align:right;white-space:nowrap}.res td,.res th{padding:8px 6px}.res a.btn{color:var(--indigo)}
@media (max-width:480px){.res{padding:18px 14px}.res table{font-size:.88rem}}.res tr.suma td{font-weight:700;border-bottom:0}.res a{color:var(--mint)}
.res .nota{font-size:.92rem;color:#E4DFFA;margin:.6em 0 0}.res .pais{background:rgba(133,232,215,.14);border-radius:14px;padding:12px 14px;margin:14px 0 0;font-size:.95rem}
.res-botones{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}.res-botones .btn{border:0;cursor:pointer;font:700 16px Arial,sans-serif}
.btn-borde{background:transparent!important;color:var(--cream)!important;box-shadow:inset 0 0 0 2px var(--mint)}
.estado-c{min-height:1.2em;font-weight:700;font-size:.95rem;margin:8px 0 0}
</style>"""

CUERPO = r"""
<p><strong>Pongan cuántos son, cuántos días de parque quieren y dónde duermen, y les damos el número del viaje con cada parte de la cuenta.</strong> Es la misma cuenta que hacemos nosotros antes de cada viaje, con los precios de 2027 que publicó la prensa que sigue los parques de cerca. Todo en dólares, y con lo que cambia según el país desde donde viajan.</p>
<form id="calc" class="calc" novalidate>
<fieldset><legend>¿Desde dónde viajan?</legend><div class="fila">
<label class="campo">País<select id="pais"><option value="AR">Argentina</option><option value="MX">México</option><option value="CO">Colombia</option><option value="CL">Chile</option><option value="PE">Perú</option><option value="UY">Uruguay</option><option value="EC">Ecuador</option><option value="ES">España</option><option value="OT">Otro país</option></select></label>
<label class="campo">Vuelo ida y vuelta, por persona (USD)<input id="vuelo" type="number" min="0" step="10" inputmode="numeric" placeholder="Ej.: 900"><span>Lo ponen ustedes: cambia mucho según la fecha y desde dónde salen.</span></label>
</div></fieldset>
<fieldset><legend>¿Quiénes van?</legend><div class="fila">
<label class="campo">Adultos y chicos de 10 o más<input id="adultos" type="number" min="1" max="12" value="2" inputmode="numeric"></label>
<label class="campo">Chicos de 3 a 9 años<input id="chicos" type="number" min="0" max="10" value="2" inputmode="numeric"></label>
<label class="campo">Menores de 3<input id="bebes" type="number" min="0" max="6" value="0" inputmode="numeric"><span>No pagan entrada.</span></label>
</div></fieldset>
<fieldset><legend>Los días</legend><div class="fila">
<label class="campo">Días de parque en Disney<input id="ddisney" type="number" min="0" max="10" value="4" inputmode="numeric"></label>
<label class="campo">Días de parque en Universal<input id="duniversal" type="number" min="0" max="5" value="2" inputmode="numeric"></label>
<label class="campo">Noches de hotel<input id="noches" type="number" min="1" max="30" value="8" inputmode="numeric"></label>
</div></fieldset>
<fieldset><legend>¿Dónde duermen?</legend><div class="ops">
<label class="op"><input type="radio" name="aloj" value="value" checked><span>Hotel económico de Disney (Pop Century, All-Star, Art of Animation)<small>Entre USD 150 y 320 por noche con impuestos, según la fecha. Incluye el bus a los parques.</small></span></label>
<label class="op"><input type="radio" name="aloj" value="otro"><span>Otro hotel, departamento o casa<small>Pongan el precio por noche con impuestos.</small></span></label>
</div><label class="campo oculto" id="caja-noche" style="margin-top:10px">Precio por noche con impuestos (USD)<input id="noche" type="number" min="0" step="5" inputmode="numeric" placeholder="Ej.: 140"></label></fieldset>
<fieldset><legend>¿Cómo se mueven?</legend><div class="ops">
<label class="op"><input type="radio" name="mov" value="uber" checked><span>Sin auto<small>Uber del aeropuerto al hotel y vuelta: entre USD 35 y 65 cada tramo. Adentro de Disney, los buses del hotel. A Universal, Uber: lo calculamos como el del aeropuerto, que es un viaje más largo, así que sobra.</small></span></label>
<label class="op"><input type="radio" name="mov" value="auto"><span>Auto alquilado<small>Estacionamiento de los parques: USD 35 por día (gratis en Disney si duermen en un hotel de Disney).</small></span></label>
</div><label class="campo oculto" id="caja-auto" style="margin-top:10px">Alquiler del auto por día, con seguro (USD)<input id="auto" type="number" min="0" step="5" inputmode="numeric" placeholder="Ej.: 60"></label></fieldset>
<fieldset><legend>Comida y extras</legend><div class="ops">
<label class="op"><input type="radio" name="comida" value="aj" checked><span>Mostradores y snacks propios<small>Unos USD 60 por adulto y 30 por chico, por día.</small></span></label>
<label class="op"><input type="radio" name="comida" value="mesa"><span>Una comida en restaurante con mesa por día<small>Unos USD 100 por adulto y 45 por chico, por día, con propina.</small></span></label>
</div><div class="fila" style="margin-top:12px">
<label class="campo">Días con Lightning Lane Multi Pass<input id="ll" type="number" min="0" max="10" value="2" inputmode="numeric"><span>Entre USD 16 y 45 por persona y por día, según parque y fecha.</span></label>
<label class="campo">Tope para recuerdos, total del viaje (USD)<input id="recuerdos" type="number" min="0" step="10" value="200" inputmode="numeric"></label>
</div></fieldset>
<div class="total" aria-live="polite"><small>Su viaje, estimado</small><b id="total-vivo">—</b><small id="pp-vivo"></small></div>
</form>
<section class="res" id="resultado" aria-labelledby="res-t"><h2 id="res-t">La cuenta, parte por parte</h2>
<table><thead><tr><th>Qué</th><th class="n">Desde</th><th class="n">Hasta</th></tr></thead><tbody id="tabla"></tbody></table>
<p class="nota" id="nota-dia"></p><div class="pais" id="nota-pais"></div>
<div class="res-botones"><a class="btn" href="/#empezar">Armar el plan con estos días ✨</a><button type="button" class="btn btn-borde" id="compartir">Compartir esta cuenta</button></div><p class="estado-c" id="estado-c" aria-live="polite"></p></section>

<h2 id="como">Cómo hacemos la cuenta</h2>
<p><strong>Entradas de Disney.</strong> El precio por día baja a medida que suman días. Un solo día va de USD 119 a 219 según la fecha y el parque; con 5 días anda entre USD 107 y 164 por día, y con 7, entre 83 y 130. Los chicos de 3 a 9 pagan unos USD 5 menos por día. Son entradas de un parque por día, sin Park Hopper, y les sumamos el impuesto de Florida (entre 6,5% y 7,5%).</p>
<p><strong>Entradas de Universal.</strong> Las de 3 días para los tres parques arrancan en USD 85 por día en promoción y suelen andar cerca de USD 126 por día con Park-to-Park. Para un solo día usamos el piso de Epic Universe, USD 139,99. En fechas pico sale más: por eso la parte alta del rango deja margen. Para 2, 4 y 5 días estimamos con la misma lógica, bajando un poco el precio por día cuantos más días suman.</p>
<p><strong>Comida, filas y traslados.</strong> Usamos lo que contamos en <a href="/blog/cuanto-dinero-llevar-por-dia-disney/">cuánto dinero llevar por día</a>: mostradores, helado de la tarde, Multi Pass por persona y estacionamiento. La comida se cuenta todos los días del viaje, también los de pileta o compras.</p>
<p><strong>Lo que no entra:</strong> el seguro de viaje, el chip o eSIM del celular, las compras fuera de los parques y los recargos de su banco. Para esos, tienen la lista de <a href="/blog/gastos-ocultos-disney-orlando/">gastos que nadie cuenta</a>.</p>
<h2 id="bajar">Si el número asusta</h2>
<ol>
<li><strong>Sumen días, no los resten.</strong> Suena raro, pero 6 días de entrada salen poco más que 4, y el viaje se disfruta mucho más.</li>
<li><strong>Muevan la fecha.</strong> Agosto y septiembre tienen las entradas más baratas del año. Miren el <a href="/blog/cuando-hay-menos-gente-disney/">semáforo de multitudes</a>.</li>
<li><strong>Multi Pass solo en los días más llenos.</strong> Lo explicamos en <a href="/blog/vale-la-pena-lightning-lane/">¿vale la pena Lightning Lane?</a></li>
<li><strong>Un día libre cada tres de parque.</strong> No paga entrada y llegan enteros al final.</li>
</ol>
<h2 id="preguntas">Preguntas frecuentes</h2>
"""

faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in FAQ)

CIERRE = """<p>Para esta calculadora nos apoyamos en los precios que siguen de cerca WDWInfo, Disney Tourist Blog, Inside the Magic y la web de Universal, y lo cruzamos con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Los precios cambian seguido: el número final es el que les muestre la web oficial el día que compren.</p>
<div class="cta"><p>¿Ya tienen los días? Armen el plan día por día, gratis y en español.</p><a class="btn" href="/#empezar">Empezar mi plan ✨</a></div>"""

LATERAL = """<aside class="lateral" aria-label="Más de esta guía"><nav class="lat-caja lat-indice" aria-label="En esta guía"><h2>En esta página</h2><ol><li><a href="#calc">La calculadora</a></li><li><a href="#resultado">La cuenta, parte por parte</a></li><li><a href="#como">Cómo hacemos la cuenta</a></li><li><a href="#bajar">Si el número asusta</a></li><li><a href="#preguntas">Preguntas frecuentes</a></li></ol></nav><div class="lat-caja lat-mail"><h2>Cuando cambien los precios, les avisamos ✨</h2><p>Novedades de los parques y suba de precios, por mail. Sin spam.</p><form class="form-aviso" novalidate><label for="aviso-mail" style="position:absolute;left:-9999px">Su mail</label><input id="aviso-mail" type="email" name="EMAIL" autocomplete="email" placeholder="su@mail.com" required><button type="submit">Anotarme</button><p class="estado" role="status" aria-live="polite"></p></form></div><div class="lat-caja lat-guias"><h2>Sigan leyendo</h2><ul><li><a href="/blog/cuanto-cuesta-disney-2027/"><img src="/fotos/commons/cinderella-castle-january-2021.jpg" alt="" loading="lazy" decoding="async" width="72" height="54"><span>¿Cuánto cuesta Disney en 2027? Presupuesto real por familia</span></a></li><li><a href="/blog/cuantos-dias-disney-universal/"><img src="/fotos/commons/spaceship-earth-at-night.jpg" alt="" loading="lazy" decoding="async" width="72" height="54"><span>¿Cuántos días necesito para Disney y Universal?</span></a></li><li><a href="/blog/dormir-dentro-o-fuera-de-disney/"><img src="/fotos/commons/magic-kingdom-firework.jpg" alt="" loading="lazy" decoding="async" width="72" height="54"><span>¿Dormir dentro o fuera de Disney? La cuenta honesta</span></a></li></ul></div></aside>"""

JS = r"""<script>(function(){
var DIS={1:[119,219,115,214],2:[160,194,155,189],3:[128,190,123,185],4:[123,182,118,177],5:[107,164,102,159],6:[94,146,89,141],7:[83,130,78,125],8:[78,118,73,113],9:[71,106,66,101],10:[66,98,61,93]};
var UNI={1:[139.99,199],2:[110,160],3:[85,140],4:[80,130],5:[75,120]};
var TAX=[1.065,1.075];
var PAISES={AR:"Argentina",MX:"México",CO:"Colombia",CL:"Chile",PE:"Perú",UY:"Uruguay",EC:"Ecuador",ES:"España",OT:"su país"};
var f=document.getElementById('calc'),$=function(i){return document.getElementById(i)};
function n(i,max){var v=parseFloat($(i).value);if(isNaN(v)||v<0)v=0;if(max!=null&&v>max)v=max;return v}
function radio(nm){var x=f.querySelector('input[name='+nm+']:checked');return x?x.value:''}
function usd(v){return 'USD '+Math.round(v).toLocaleString('es-AR')}
function calcular(){
 var ad=Math.max(1,n('adultos',12)),ch=n('chicos',10),bb=n('bebes',6),pagan=ad+ch,todos=ad+ch+bb;
 var dd=Math.round(n('ddisney',10)),du=Math.round(n('duniversal',5)),no=Math.max(1,Math.round(n('noches',30))),dias=no+1;
 var aloj=radio('aloj'),mov=radio('mov'),com=radio('comida');
 $('caja-noche').classList.toggle('oculto',aloj!=='otro');$('caja-auto').classList.toggle('oculto',mov!=='auto');
 var L=[];
 if(dd>0){var p=DIS[dd];L.push(['Entradas de Disney ('+dd+(dd>1?' días':' día')+')',(ad*p[0]+ch*p[2])*dd*TAX[0],(ad*p[1]+ch*p[3])*dd*TAX[1]])}
 if(du>0){var u=UNI[du];L.push(['Entradas de Universal ('+du+(du>1?' días':' día')+')',pagan*u[0]*du*TAX[0],pagan*u[1]*du*TAX[1]])}
 if(aloj==='value'){var hab=Math.max(1,Math.ceil(todos/4));L.push(['Hotel de Disney ('+no+' noches'+(hab>1?', '+hab+' habitaciones':'')+')',150*no*hab,320*no*hab])}
 else{var pn=n('noche');L.push(['Alojamiento ('+no+' noches)',pn*no,pn*no])}
 var cA=com==='mesa'?100:60,cC=com==='mesa'?45:30;L.push(['Comida ('+dias+' días)',(ad*cA+ch*cC)*dias,(ad*cA+ch*cC)*dias*1.15]);
 var ll=Math.min(Math.round(n('ll',10)),dd);if(ll>0)L.push(['Lightning Lane Multi Pass ('+ll+(ll>1?' días':' día')+')',pagan*16*ll*TAX[0],pagan*45*ll*TAX[1]]);
 if(mov==='auto'){var ap=n('auto'),est=(aloj==='value'?0:dd*35)+du*35;L.push(['Auto y estacionamiento',ap*dias+est,ap*dias+est])}
 else{L.push(['Traslados (aeropuerto'+(du>0?' y Universal':'')+')',70+du*70,130+du*130])}
 var rec=n('recuerdos');if(rec>0)L.push(['Recuerdos (su tope)',rec,rec]);
 var vu=n('vuelo');if(vu>0)L.push(['Vuelos ('+pagan+' pasajes)',vu*pagan,vu*pagan]);
 var mi=0,ma=0,h='';L.forEach(function(r){mi+=r[1];ma+=r[2];h+='<tr><td>'+r[0]+'</td><td class="n">'+usd(r[1])+'</td><td class="n">'+usd(r[2])+'</td></tr>'});
 h+='<tr class="suma"><td>Total del viaje</td><td class="n">'+usd(mi)+'</td><td class="n">'+usd(ma)+'</td></tr>';$('tabla').innerHTML=h;
 var rango=Math.round(mi)===Math.round(ma)?usd(mi):usd(mi)+' a '+usd(ma).replace('USD ','');
 $('total-vivo').textContent=rango;$('pp-vivo').textContent='Unos '+usd(mi/todos)+' a '+usd(ma/todos).replace('USD ','')+' por persona';
 $('nota-dia').textContent=(vu>0?'':'Todavía sin vuelos: súmenlos arriba para ver el viaje completo. ')+'La diferencia entre el "desde" y el "hasta" es, sobre todo, la fecha: los mismos días cuestan mucho menos en agosto que en las fiestas.';
 var pa=$('pais').value,txt;
 if(pa==='AR')txt='<strong>Desde Argentina:</strong> si pagan con tarjeta y cancelan el resumen en pesos, se suma una percepción del 30% a cuenta de Ganancias. Con esta cuenta serían entre '+usd(mi*.3)+' y '+usd(ma*.3).replace('USD ','')+' más en pesos al dólar oficial. Se evita pagando el resumen con dólares propios, y quien no paga Ganancias ni Bienes Personales puede pedir la devolución a ARCA.';
 else if(pa==='ES')txt='<strong>Desde España:</strong> paguen en dólares y no acepten la conversión a euros que ofrecen algunos comercios y cajeros: casi siempre sale más cara. Pregunten a su banco la comisión por pagos en otra moneda.';
 else txt='<strong>Desde '+PAISES[pa]+':</strong> pregunten a su banco cuánto cobra por pagar en dólares en el exterior y qué tipo de cambio usa. Si tienen una tarjeta o cuenta en dólares, suele salir mejor. Y cuando la terminal ofrezca cobrarles en su moneda, elijan dólares.';
 $('nota-pais').innerHTML=txt;
 return {ad:ad,ch:ch,bb:bb,dd:dd,du:du,no:no,aloj:aloj,mov:mov,com:com,ll:ll,pa:pa,mi:mi,ma:ma};
}
var CAMPOS=['pais','vuelo','adultos','chicos','bebes','ddisney','duniversal','noches','noche','auto','ll','recuerdos'];
f.addEventListener('input',calcular);f.addEventListener('change',calcular);f.addEventListener('submit',function(e){e.preventDefault()});
try{var q=new URLSearchParams(location.search);CAMPOS.forEach(function(c){if(q.has(c))$(c).value=q.get(c)});['aloj','mov','comida'].forEach(function(r){if(q.has(r)){var x=f.querySelector('input[name='+r+'][value="'+q.get(r)+'"]');if(x)x.checked=true}})}catch(_){}
calcular();
$('compartir').addEventListener('click',function(){var r=calcular(),q=new URLSearchParams();CAMPOS.forEach(function(c){if($(c).value!=='')q.set(c,$(c).value)});q.set('aloj',r.aloj);q.set('mov',r.mov);q.set('comida',r.com);
 var url=location.origin+location.pathname+'?'+q.toString(),t='Nos dio entre '+usd(r.mi)+' y '+usd(r.ma).replace('USD ','')+' el viaje a Orlando. Hagan su cuenta:';
 if(navigator.share){navigator.share({title:'¿Cuánto cuesta Disney?',text:t,url:url}).catch(function(){})}
 else if(navigator.clipboard){navigator.clipboard.writeText(t+' '+url).then(function(){$('estado-c').textContent='¡Listo! Copiamos el enlace con su cuenta.'},function(){$('estado-c').textContent=url})}else{$('estado-c').textContent=url}});
})();</script>"""

html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITULO}</title><meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1"><meta name="twitter:card" content="summary_large_image"><meta name="description" content="{DESC}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{TITULO}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta property="og:locale" content="es_LA"><meta property="og:image" content="{FOTO}">
<meta name="theme-color" content="#27205F"><link rel="icon" href="/marca/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{json.dumps(ld_article, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_migas, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>{estilos}{CSS_CALC}</head><body>
<header class="top"><a href="/" aria-label="Había una vez Orlando, inicio"><img src="/marca/logo-principal.svg" alt="Había una vez Orlando" width="170" height="70"></a>
<nav aria-label="Principal"><a href="/blog/">Guías</a><a href="/#planes">Planes</a><a href="/#empezar">Empezar mi plan</a></nav></header>
<main class="con-lateral"><div class="cuerpo"><h1>{H1}</h1><p class="meta">Actualizado el 13 de diciembre de 2026</p>
{CUERPO}{faq_html}{CIERRE}</div>{LATERAL}</main>
<footer>Planificador independiente. Sin afiliación con Disney ni Universal. · <a href="/">habiaunavezorlando.com</a> · <a href="/creditos/">Créditos de fotos</a></footer>{script_mail}{JS}</body></html>"""

destino = RAIZ / "herramientas/cuanto-cuesta-disney/index.html"
destino.parent.mkdir(parents=True, exist_ok=True)
destino.write_text(html)
print("ok", destino, len(html))
