"""Genera /herramientas/a-que-atracciones-llega-mi-hijo/ con las alturas oficiales
de las guías de alturas (Disney y Universal). Correr desde la raíz del repo."""
import re, json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent / "web"
MODELO = (RAIZ / "blog/test-que-parque-es-tu-familia/index.html").read_text()
estilos = "".join(re.findall(r"<style>.*?</style>", MODELO, re.S)[:2])
script_mail = re.search(r'<script>\(function\(\)\{var A="https://88bda.*?</script>', MODELO, re.S).group(0)

MK, EP, HS, AK = "Magic Kingdom", "EPCOT", "Hollywood Studios", "Animal Kingdom"
US, IOA, EU = "Universal Studios", "Islands of Adventure", "Epic Universe"
# (nombre, parque, cm mínimos; 0 = sin mínimo)
A = [
 ("The Barnstormer", MK, 89), ("Big Thunder Mountain Railroad", MK, 97), ("Seven Dwarfs Mine Train", MK, 97),
 ("Tiana's Bayou Adventure", MK, 102), ("Space Mountain", MK, 112), ("TRON Lightcycle / Run", MK, 122),
 ("Tomorrowland Speedway (manejar)", MK, 137),
 ("Haunted Mansion", MK, 0), ("Pirates of the Caribbean", MK, 0), ("Peter Pan's Flight", MK, 0),
 ("\"it's a small world\"", MK, 0), ("Jungle Cruise", MK, 0), ("Dumbo the Flying Elephant", MK, 0),
 ("The Many Adventures of Winnie the Pooh", MK, 0), ("Under the Sea ~ Journey of the Little Mermaid", MK, 0),
 ("Tomorrowland Transit Authority PeopleMover", MK, 0),
 ("Mission: SPACE", EP, 102), ("Soarin' Across America", EP, 102), ("Test Track", EP, 102),
 ("Guardians of the Galaxy: Cosmic Rewind", EP, 107),
 ("Remy's Ratatouille Adventure", EP, 0), ("Frozen Ever After", EP, 0), ("Spaceship Earth", EP, 0), ("Living with the Land", EP, 0),
 ("Alien Swirling Saucers", HS, 81), ("Millennium Falcon: Smugglers Run", HS, 97), ("Slinky Dog Dash", HS, 97),
 ("Star Tours", HS, 102), ("Star Wars: Rise of the Resistance", HS, 102), ("Tower of Terror", HS, 102),
 ("Rock 'n' Roller Coaster Starring The Muppets", HS, 122),
 ("Toy Story Mania!", HS, 0), ("Mickey & Minnie's Runaway Railway", HS, 0),
 ("Kali River Rapids", AK, 97), ("Avatar Flight of Passage", AK, 112), ("Expedition Everest", AK, 112),
 ("Kilimanjaro Safaris", AK, 0), ("Na'vi River Journey", AK, 0),
 ("Villain-Con Minion Blast", US, 0), ("E.T. Adventure", US, 87), ("Trolls Trollercoaster", US, 92),
 ("Despicable Me Minion Mayhem", US, 102), ("The Simpsons Ride", US, 102), ("TRANSFORMERS: The Ride-3D", US, 102),
 ("Race Through New York", US, 102), ("Harry Potter and the Escape from Gringotts", US, 107), ("MEN IN BLACK Alien Attack", US, 107),
 ("Revenge of the Mummy", US, 122),
 ("Flight of the Hippogriff", IOA, 92), ("The Cat in the Hat", IOA, 92), ("The High in the Sky Seuss Trolley Train Ride!", IOA, 92),
 ("Skull Island: Reign of Kong", IOA, 92), ("Pteranodon Flyers", IOA, 92), ("The Amazing Adventures of Spider-Man", IOA, 102),
 ("Jurassic Park River Adventure", IOA, 107), ("Popeye & Bluto's Bilge-Rat Barges", IOA, 107), ("Dudley Do-Right's Ripsaw Falls", IOA, 112),
 ("Hagrid's Magical Creatures Motorbike Adventure", IOA, 122), ("Harry Potter and the Forbidden Journey", IOA, 122),
 ("Jurassic World VelociCoaster", IOA, 130), ("Doctor Doom's Fearfall", IOA, 133), ("The Incredible Hulk Coaster", IOA, 138),
 ("Constellation Carousel", EU, 0), ("Fyre Drill", EU, 0), ("Yoshi's Adventure", EU, 87),
 ("Mario Kart: Bowser's Challenge", EU, 102), ("Mine-Cart Madness", EU, 102), ("Hiccup's Wing Gliders", EU, 102),
 ("Curse of the Werewolf", EU, 102), ("Harry Potter and the Battle at the Ministry", EU, 102),
 ("Stardust Racers", EU, 122), ("Dragon Racer's Rally", EU, 122), ("Monsters Unchained: The Frankenstein Experiment", EU, 122),
]
PARQUES = [MK, EP, HS, AK, US, IOA, EU]
data = [{"n": n, "p": PARQUES.index(p), "cm": cm} for n, p, cm in A]

URL = "https://habiaunavezorlando.com/herramientas/a-que-atracciones-llega-mi-hijo/"
TITULO = "¿A qué atracciones llega mi hijo? Calculadora de alturas"
H1 = "¿A qué atracciones llega mi hijo? La calculadora de alturas"
DESC = ("Pongan cuánto mide su hijo y vean a qué atracciones de Disney y Universal Orlando puede subir, "
        "cuáles le faltan y cuántos centímetros necesita para cada una.")
FOTO = "https://habiaunavezorlando.com/fotos/commons/slinky-dog-dash-sunset.jpg"
HOY = "2026-12-13"
FAQ = [
 ("¿Cuánto tiene que medir un chico para subir a las montañas rusas de Disney?",
  "Las montañas rusas familiares de Disney (Seven Dwarfs Mine Train, Big Thunder Mountain y Slinky Dog Dash) piden 97 cm. "
  "Las más fuertes, como TRON y Rock 'n' Roller Coaster, piden 122 cm."),
 ("¿Qué atracción de Universal pide más altura?",
  "The Incredible Hulk Coaster, con 138 cm. Le siguen Doctor Doom's Fearfall (133 cm) y Jurassic World VelociCoaster (130 cm), "
  "todas en Islands of Adventure."),
 ("¿Y si un hermano llega y el otro no?",
  "Usen el cambio de padres (Rider Switch): un adulto espera con el más chico, el resto sube, y después el adulto que esperaba "
  "sube sin volver a hacer toda la fila."),
]
ld_app = {"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "description": DESC, "url": URL,
          "inLanguage": "es", "applicationCategory": "TravelApplication", "operatingSystem": "Cualquiera (funciona en el navegador)",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "publisher": {"@type": "Organization", "name": "Había una vez Orlando", "url": "https://habiaunavezorlando.com"},
          "image": FOTO, "dateModified": HOY, "datePublished": HOY}
ld_migas = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://habiaunavezorlando.com/"},
    {"@type": "ListItem", "position": 2, "name": "Guías", "item": "https://habiaunavezorlando.com/blog/"},
    {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

CSS = """<style>
.alt{background:var(--paper);border:1px solid #DED7EA;border-radius:22px;padding:20px;margin:1.2em 0}
.alt-medida{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}.alt-medida b{font-family:Georgia,serif;font-weight:400;font-size:3rem;color:var(--indigo);line-height:1}
.alt-medida span{color:var(--muted)}
.alt input[type=range]{width:100%;height:44px;accent-color:var(--violet);margin:10px 0}
.alt-fila{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.alt-fila label{display:flex;gap:6px;align-items:center;font-size:.95rem}
.alt-fila input[type=number]{width:110px;min-height:44px;padding:8px 12px;border:2px solid #DED7EA;border-radius:14px;font:16px Arial,sans-serif}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.chip{border:2px solid #DED7EA;background:#fff;border-radius:999px;padding:8px 14px;font:700 14px Arial,sans-serif;color:var(--indigo);cursor:pointer;min-height:40px}
.chip[aria-pressed=true]{background:var(--indigo);color:var(--cream);border-color:var(--indigo)}
.resumen{background:var(--indigo);color:var(--cream);border-radius:20px;padding:18px 20px;margin:18px 0}.resumen b{font-family:Georgia,serif;font-weight:400;font-size:1.6rem;color:#fff}
.resumen p{margin:.3em 0}.resumen .prox{color:var(--mint)}
.grupo h3{margin:1.2em 0 .4em}.lst{list-style:none;padding:0;margin:0;display:grid;gap:6px}
.lst li{display:flex;justify-content:space-between;gap:10px;padding:10px 14px;border-radius:14px;background:#fff;border:1px solid #DED7EA;font-size:.97rem}
.lst li small{color:var(--muted);white-space:nowrap}.lst li.si{border-left:6px solid #2FB59A}.lst li.no{border-left:6px solid #E5A93B;opacity:.9}
.lst li.no small{color:#8A5A00;font-weight:700}
</style>"""

CUERPO = """
<p><strong>Muevan la barra hasta la altura de su hijo y vean a qué atracciones de Disney y Universal puede subir, cuáles le faltan y por cuántos centímetros.</strong> Usamos las alturas mínimas oficiales de cada atracción, las mismas de nuestras guías de <a href="/blog/alturas-minimas-disney/">alturas de Disney</a> y de <a href="/blog/alturas-minimas-universal-orlando/">alturas de Universal</a>.</p>
<form class="alt" id="alt" novalidate onsubmit="return false">
<div class="alt-medida"><b id="cm-ver">100 cm</b><span id="in-ver">39 pulgadas</span></div>
<input type="range" id="cm" min="75" max="150" step="1" value="100" aria-label="Altura en centímetros">
<div class="alt-fila"><label>O escriban la altura: <input type="number" id="cm-num" min="60" max="200" value="100" inputmode="numeric"> cm</label></div>
<div class="chips" id="chips" role="group" aria-label="Parques">
<button type="button" class="chip" data-g="d" aria-pressed="true">Disney</button><button type="button" class="chip" data-g="u" aria-pressed="true">Universal</button>
</div></form>
<div class="resumen" aria-live="polite"><p><b id="res-n"></b></p><p class="prox" id="res-prox"></p></div>
<div id="lista"></div>
<p>¿Un hermano llega y el otro no? Para eso está el <a href="/blog/cambio-de-padres-rider-switch/">cambio de padres (Rider Switch)</a>: un adulto espera con el más chico y después sube sin volver a hacer la fila. Y si quieren saber qué parque va mejor con su familia, tienen <a href="/blog/test-que-parque-es-tu-familia/">el test</a>.</p>
<h2 id="como">Cómo se usa</h2>
<ol><li><strong>Midan a su hijo descalzo y parado contra la pared.</strong> Si queda justo en el límite, cuenten con que en la entrada de la atracción lo van a medir de nuevo.</li>
<li><strong>Muevan la barra hasta esa altura.</strong> Las que puede hacer aparecen con verde; las que le faltan, con naranja y los centímetros que le faltan.</li>
<li><strong>Miren la línea de abajo del resumen:</strong> les dice qué atracciones se suman con unos pocos centímetros más. Sirve para decidir si conviene esperar un año para el viaje.</li></ol>
<h2 id="preguntas">Preguntas frecuentes</h2>
"""
faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in FAQ)
CIERRE = """<p>Las alturas son las oficiales de Disney y de Universal, cruzadas con lo que aprendimos en más de 10 años y cientos de visitas a los parques. Las atracciones cambian y algunas cierran por renovación: antes de viajar, denle una última mirada a la web oficial.</p>
<div class="cta"><p>¿Ya saben a qué puede subir? Armen el plan día por día, gratis y en español.</p><a class="btn" href="/#empezar">Empezar mi plan ✨</a></div>"""
LATERAL = """<aside class="lateral" aria-label="Más de esta guía"><nav class="lat-caja lat-indice" aria-label="En esta página"><h2>En esta página</h2><ol><li><a href="#alt">La calculadora</a></li><li><a href="#como">Cómo se usa</a></li><li><a href="#preguntas">Preguntas frecuentes</a></li></ol></nav><div class="lat-caja lat-mail"><h2>Novedades de los parques ✨</h2><p>Aperturas, cierres y cambios de altura, por mail. Sin spam.</p><form class="form-aviso" novalidate><label for="aviso-mail" style="position:absolute;left:-9999px">Su mail</label><input id="aviso-mail" type="email" name="EMAIL" autocomplete="email" placeholder="su@mail.com" required><button type="submit">Anotarme</button><p class="estado" role="status" aria-live="polite"></p></form></div><div class="lat-caja lat-guias"><h2>Sigan leyendo</h2><ul><li><a href="/blog/disney-con-chicos-de-2-a-6-anos/"><img src="/fotos/commons/its-a-small-world-at-magic-kingdom-florida.jpg" alt="" loading="lazy" decoding="async" width="72" height="54"><span>Disney con chicos de 2 a 6 años</span></a></li><li><a href="/herramientas/cuanto-cuesta-disney/"><img src="/fotos/commons/cinderella-castle-january-2021.jpg" alt="" loading="lazy" decoding="async" width="72" height="54"><span>Calculadora: ¿cuánto les cuesta Disney?</span></a></li><li><a href="/blog/cambio-de-padres-rider-switch/"><img src="/fotos/commons/seven-dwarfs-mine-train-magic-kingdom-1.jpg" alt="" loading="lazy" decoding="async" width="72" height="54"><span>Cambio de padres (Rider Switch)</span></a></li></ul></div></aside>"""

JS = """<script>(function(){
var P=%s,D=%s;
var r=document.getElementById('cm'),nu=document.getElementById('cm-num'),grupos={d:true,u:true};
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function pinta(cm){
 document.getElementById('cm-ver').textContent=cm+' cm';document.getElementById('in-ver').textContent=Math.round(cm/2.54)+' pulgadas';
 var vis=D.filter(function(a){return (a.p<4&&grupos.d)||(a.p>=4&&grupos.u)}),si=vis.filter(function(a){return a.cm<=cm}),h='';
 P.forEach(function(pq,i){var l=vis.filter(function(a){return a.p===i});if(!l.length)return;
  l.sort(function(a,b){return (a.cm<=cm)===(b.cm<=cm)?a.cm-b.cm||a.n.localeCompare(b.n):(a.cm<=cm?-1:1)});
  var ok=l.filter(function(a){return a.cm<=cm}).length;
  h+='<section class="grupo"><h3>'+pq+' <small style="font-size:.6em;color:var(--muted)">'+ok+' de '+l.length+'</small></h3><ul class="lst">'+l.map(function(a){var s=a.cm<=cm;
   return '<li class="'+(s?'si':'no')+'"><span>'+esc(a.n)+'</span><small>'+(s?(a.cm?'pide '+a.cm+' cm ✓':'sin altura mínima ✓'):'le faltan '+(a.cm-cm)+' cm')+'</small></li>'}).join('')+'</ul></section>'});
 document.getElementById('lista').innerHTML=h;
 document.getElementById('res-n').textContent='Puede subir a '+si.length+' de '+vis.length+' atracciones';
 var falt=vis.filter(function(a){return a.cm>cm}).map(function(a){return a.cm}).sort(function(a,b){return a-b}),px='';
 if(falt.length){var sig=falt[0],nuevas=vis.filter(function(a){return a.cm===sig});px='Con '+(sig-cm)+' cm más ('+sig+' cm) se suma'+(nuevas.length>1?'n ':' ')+nuevas.slice(0,3).map(function(a){return a.n}).join(', ')+(nuevas.length>3?' y '+(nuevas.length-3)+' más':'')+'.'}
 else px='Llega a todas: ¡que no se escape ninguna!';
 document.getElementById('res-prox').textContent=px;
 try{history.replaceState(null,'','?cm='+cm)}catch(_){}
}
function set(v){v=Math.max(60,Math.min(200,Math.round(+v||0)));r.value=Math.max(75,Math.min(150,v));nu.value=v;pinta(v)}
r.addEventListener('input',function(){set(r.value)});nu.addEventListener('input',function(){if(nu.value!=='')set(nu.value)});
document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){var g=b.dataset.g,on=b.getAttribute('aria-pressed')!=='true';
 if(!on&&!grupos[g==='d'?'u':'d'])return;grupos[g]=on;b.setAttribute('aria-pressed',on);pinta(+nu.value)})});
var m=/[?&]cm=(\\d+)/.exec(location.search);set(m?m[1]:100);
})();</script>""" % (json.dumps(PARQUES, ensure_ascii=False), json.dumps(data, ensure_ascii=False))

html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITULO}</title><meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1"><meta name="twitter:card" content="summary_large_image"><meta name="description" content="{DESC}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{TITULO}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta property="og:locale" content="es_LA"><meta property="og:image" content="{FOTO}">
<meta name="theme-color" content="#27205F"><link rel="icon" href="/marca/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{json.dumps(ld_app, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_migas, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>{estilos}{CSS}</head><body>
<header class="top"><a href="/" aria-label="Había una vez Orlando, inicio"><img src="/marca/logo-principal.svg" alt="Había una vez Orlando" width="170" height="70"></a>
<nav aria-label="Principal"><a href="/blog/">Guías</a><a href="/#planes">Planes</a><a href="/#empezar">Empezar mi plan</a></nav></header>
<main class="con-lateral"><div class="cuerpo"><h1>{H1}</h1><p class="meta">Actualizado el 13 de diciembre de 2026</p>
{CUERPO}{faq_html}{CIERRE}</div>{LATERAL}</main>
<footer>Planificador independiente. Sin afiliación con Disney ni Universal. · <a href="/">habiaunavezorlando.com</a> · <a href="/creditos/">Créditos de fotos</a></footer>{script_mail}{JS}</body></html>"""
dest = RAIZ / "herramientas/a-que-atracciones-llega-mi-hijo/index.html"
dest.parent.mkdir(parents=True, exist_ok=True); dest.write_text(html); print("ok", len(html), len(data), "atracciones")
