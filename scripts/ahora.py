#!/usr/bin/env python3
"""Arma web/ahora/index.html: "¿Qué hago ahora?" en chico (Tomás + Emi + Ana, 10 dic 2026).
Una pantalla: elijan el parque donde están y les decimos qué conviene hacer ya, con las esperas que guarda
el registrador cada 15 min (/ahora del Worker registrador-esperas) cruzadas con nuestros imperdibles y trucos
(ATRACCIONES del planificador) y la altura del más bajito (del plan guardado en el navegador, si hay).
Uso: python3 scripts/ahora.py  (desde la raíz del repo). Vuelvan a correrlo si cambian ATRACCIONES en web/index.html."""
import re, os, json
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(f"{RAIZ}/web")
app = open("index.html", encoding="utf-8").read()
atr = json.loads(re.search(r"const ATRACCIONES = (\{.*?\});\n", app).group(1))
# los trucos usan **negrita** en markdown: se pasa a <strong>
for lista in atr.values():
    for a in lista:
        for k in ("t", "ojo"):
            a[k] = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", a[k])
base_css = re.findall(r"<style>(.*?)</style>", open("blog/test-que-parque-es-tu-familia/index.html", encoding="utf-8").read(), re.S)[0]
API = "https://registrador-esperas.mesatruco.workers.dev"

CSS = """
.bajada{font-size:1.1rem;margin:0 0 1.2em}
.parques{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:0 0 1em;padding:0;border:0}
.parques legend{font-weight:700;color:var(--indigo);margin-bottom:8px}
.parques button{min-height:48px;border-radius:14px;border:2px solid #C9C2DD;background:var(--paper);color:var(--indigo);font:700 1rem Arial,sans-serif;padding:8px 12px;cursor:pointer;text-align:left}
.parques button[aria-pressed="true"]{background:var(--indigo);border-color:var(--indigo);color:var(--cream)}
.parques button:focus-visible,.fila button:focus-visible,.fila input:focus-visible{outline:3px solid var(--violet);outline-offset:3px}
.fila{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;margin:0 0 1.4em}
.fila label{font-weight:700;color:var(--indigo)}
.fila input{width:6.5em;min-height:44px;font-size:1rem;padding:8px 10px;border:2px solid #C9C2DD;border-radius:12px;background:#fff;color:var(--ink)}
.fila button{min-height:44px;padding:8px 18px;border-radius:999px;border:0;background:var(--mint);color:var(--indigo);font:700 1rem Arial,sans-serif;cursor:pointer}
.estado{color:var(--muted);font-size:.95rem;margin:0 0 1em}
.ya{list-style:none;padding:0;margin:0 0 1.5em;display:grid;gap:12px}
.ya li{background:var(--paper);border:1px solid #DED7EA;border-radius:18px;padding:16px 18px;display:grid;grid-template-columns:auto 1fr;gap:4px 14px;align-items:start}
.ya .min{grid-row:span 2;min-width:64px;text-align:center;background:var(--lavender);color:var(--indigo);border-radius:14px;padding:8px 6px;font:700 1.5rem/1 Georgia,serif}
.ya .min small{display:block;font:700 .75rem Arial,sans-serif;margin-top:4px}
.ya.primero li:first-child{border:2px solid var(--violet)}
.ya.primero li:first-child .min{background:var(--indigo);color:var(--cream)}
.ya .n{font-family:Georgia,serif;font-size:1.2rem;color:var(--indigo);line-height:1.25}
.ya p{margin:0;font-size:.95rem}
.ya .ojo{color:var(--muted);font-size:.9rem}
.todas{background:var(--paper);border:1px solid #DED7EA;border-radius:18px;padding:10px 18px;margin:1em 0}
.todas summary{min-height:44px;display:flex;align-items:center;font-weight:700;color:var(--indigo);cursor:pointer}
.todas ul{list-style:none;padding:0;margin:0 0 10px}.todas li{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid #EEE9F5;padding:6px 0;font-size:.95rem}
.todas li span:last-child{white-space:nowrap;font-weight:700;color:var(--indigo)}.todas li.cerrada span:last-child{color:var(--muted);font-weight:400}
.aviso{background:var(--lavender);border-radius:14px;padding:14px 18px;margin:0 0 1.5em}
.credito{font-size:.85rem;color:var(--muted)}
.chispa{display:inline-block}
@media (prefers-reduced-motion:no-preference){.ya li{animation:entra .35s ease both}.ya li:nth-child(2){animation-delay:.06s}.ya li:nth-child(3){animation-delay:.12s}
@keyframes entra{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}}
"""

JS = r"""
(function(){
var API = %(api)s, ATR = %(atr)s;
var NOMBRES = {MK:"Magic Kingdom",EP:"EPCOT",HS:"Hollywood Studios",AK:"Animal Kingdom",US:"Universal Studios",IOA:"Islands of Adventure",EU:"Epic Universe"};
var $ = function(id){ return document.getElementById(id); };
var ls = { get:function(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } }, set:function(k,v){ try{ localStorage.setItem(k,v); }catch(e){} } };
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }
function clave(n){ return String(n).normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase().replace(/[^a-z0-9 ]+/g," ")
  .split(" ").filter(function(w){ return w && ["the","and","of","a","starring"].indexOf(w) < 0; }).slice(0,3).join(" "); }
// altura del más bajito: la del plan abierto (o el último) que guardó el planificador en este navegador
function alturaGuardada(){
  try{
    var i = JSON.parse(ls.get("habiaUnaVezPlanes") || "null"); if (!i || !i.planes || !i.planes.length) return null;
    var id = i.activo || i.planes[i.planes.length-1].id;
    var s = JSON.parse(ls.get("habiaUnaVezPlan:" + id) || "null");
    return s && s.perfil && s.perfil.altura ? s.perfil.altura : null;
  }catch(e){ return null; }
}
var parque = ls.get("habiaUnaVezAhoraParque"), altura = Number(ls.get("habiaUnaVezAhoraAltura")) || alturaGuardada();
if (altura) $("altura").value = altura;
var botones = document.querySelectorAll(".parques button");
function marcar(){ botones.forEach(function(b){ b.setAttribute("aria-pressed", b.dataset.p === parque ? "true" : "false"); }); }
botones.forEach(function(b){ b.addEventListener("click", function(){ parque = b.dataset.p; ls.set("habiaUnaVezAhoraParque", parque); marcar(); cargar(); }); });
$("form-altura").addEventListener("submit", function(e){ e.preventDefault(); var v = Math.round(Number($("altura").value));
  altura = v >= 60 && v <= 230 ? v : null; ls.set("habiaUnaVezAhoraAltura", altura || ""); if (!altura) $("altura").value = ""; if (parque) cargar(); });
$("refrescar").addEventListener("click", function(){ if (parque) cargar(); });

function haceCuanto(iso){
  var m = Math.round((Date.now() - new Date(iso).getTime()) / 60000);
  return m <= 1 ? "recién" : m < 60 ? "hace " + m + " minutos" : "hace " + Math.round(m/60) + " h";
}
function cargar(){
  var out = $("resultado"); $("estado").textContent = "Mirando las esperas de " + NOMBRES[parque] + "…"; out.innerHTML = "";
  fetch(API + "/ahora?parque=" + parque, {cache:"no-store"}).then(function(r){ if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(pintar).catch(function(){
      $("estado").textContent = "";
      out.innerHTML = '<p class="aviso">Ahora no llegamos a las esperas: puede ser la señal del parque. Prueben de nuevo en un rato con <strong>Actualizar</strong>. Mientras, la app oficial del parque tiene las mismas esperas.</p>';
    });
}
function pintar(d){
  var out = $("resultado"), filas = d.atracciones || [];
  var ultima = filas.reduce(function(m, f){ return f.actualizado && f.actualizado > m ? f.actualizado : m; }, "");
  var vieja = !ultima || (Date.now() - new Date(ultima).getTime()) > 3 * 3600e3;
  var abiertas = filas.filter(function(f){ return f.abierta && f.espera != null; });
  if (vieja || !abiertas.length){
    $("estado").textContent = "";
    out.innerHTML = '<p class="aviso"><strong>' + NOMBRES[parque] + ' está cerrado en este momento</strong> (o recién está abriendo). Cuando estén adentro, vuelvan a esta pantalla y les decimos por dónde arrancar.</p>' + consejosPrevios();
    return;
  }
  $("estado").textContent = "Esperas de " + haceCuanto(ultima) + ". Se actualizan solas cada 15 minutos.";
  var porClave = {}; filas.forEach(function(f){ porClave[clave(f.atraccion)] = f; });
  var nuestras = (ATR[parque] || []).map(function(a){
    var k = clave(a.n), f = porClave[k];
    if (!f) for (var kk in porClave) if (kk.indexOf(k) === 0 || k.indexOf(kk) === 0){ f = porClave[kk]; break; }
    return { a:a, f:f };
  }).filter(function(x){ return x.f; });
  var noLlegan = [], cerradas = [], ya = [], tarde = [];
  nuestras.forEach(function(x){
    if (altura && x.a.cm && altura < x.a.cm) noLlegan.push(x);
    else if (!x.f.abierta || x.f.espera == null) cerradas.push(x);
    else (x.f.espera <= 30 ? ya : tarde).push(x);
  });
  // "ya": lo imperdible con poca fila, en el orden de importancia de nuestra lista; "tarde": de menor a mayor espera
  tarde.sort(function(p, q){ return p.f.espera - q.f.espera; });
  var html = "";
  if (ya.length){
    html += '<h2><span class="chispa" aria-hidden="true">✨</span> Vayan ahora</h2><p>De lo que más vale la pena en ' + NOMBRES[parque] + ', esto tiene poca fila en este momento' + (altura ? ' y su familia llega a la altura' : '') + '. Arranquen por la primera.</p>';
    html += '<ol class="ya primero">' + ya.slice(0,3).map(tarjeta).join("") + '</ol>';
  } else {
    html += '<h2>Ahora el parque está cargado</h2><p>Nada de lo imperdible baja de 30 minutos en este momento. Buen rato para comer, ver un show o una atracción tranquila, y volver a mirar en 15 minutos.</p>';
  }
  if (ya.length > 3) html += '<h2>También con poca fila</h2><ol class="ya">' + ya.slice(3).map(tarjeta).join("") + '</ol>';
  if (tarde.length) html += '<h2>Para un poco más tarde</h2><p>Ahora tienen más de media hora de fila. Vuelvan a mirar en un rato o úsenlas con Lightning Lane o Express.</p><ol class="ya">' + tarde.map(tarjeta).join("") + '</ol>';
  if (cerradas.length) html += '<p class="estado"><strong>Cerradas ahora:</strong> ' + cerradas.map(function(x){ return esc(x.a.n); }).join(", ") + '. Suelen reabrir en el día; si es por rayos, al pasar la tormenta.</p>';
  if (noLlegan.length) html += '<p class="estado"><strong>Por altura (' + altura + ' cm) quedan para otro viaje:</strong> ' + noLlegan.map(function(x){ return esc(x.a.n) + ' (' + x.a.cm + ' cm)'; }).join(", ") + '. Si el resto quiere subir, usen el cambio de padres.</p>';
  var todas = filas.slice().sort(function(p, q){ var A = p.abierta && p.espera != null, B = q.abierta && q.espera != null; return A !== B ? (A ? -1 : 1) : (A ? p.espera - q.espera : p.atraccion.localeCompare(q.atraccion)); });
  html += '<details class="todas"><summary>Todas las esperas de ' + NOMBRES[parque] + ' (' + abiertas.length + ' abiertas)</summary><ul>' + todas.map(function(f){
    var ab = f.abierta && f.espera != null;
    return '<li' + (ab ? '' : ' class="cerrada"') + '><span>' + esc(f.atraccion) + '</span><span>' + (ab ? f.espera + ' min' : 'cerrada') + '</span></li>';
  }).join("") + '</ul></details>';
  out.innerHTML = html;
}
// momento del día en Orlando (mo de la lista: 0 mañana, 1 cualquiera, 2 mediodía, 3 tarde, 4 noche)
function momento(){
  var h = Number(new Intl.DateTimeFormat("en-US", {timeZone:"America/New_York", hour:"numeric", hourCycle:"h23"}).format(new Date()));
  return h < 11 ? 0 : h < 15 ? 2 : h < 18 ? 3 : 4;
}
function tarjeta(x){
  var mo = x.a.mo, ahora = momento(), truco;
  if (mo === 0 && x.f.espera > 30) truco = "Mañana, vayan apenas abre el parque: es cuando menos fila tiene.";
  else if (mo === 1 || mo === ahora) truco = x.a.t.charAt(0).toUpperCase() + x.a.t.slice(1);
  else truco = x.f.espera <= 30 ? "Ahora tiene poca fila: es buen momento para subir." : ["Rinde más a primera hora", "", "Rinde más al mediodía", "Rinde más a media tarde", "Rinde más de noche"][mo] + ": si pueden, déjenla para ese momento.";
  return '<li><span class="min">' + x.f.espera + '<small>min</small></span><span class="n">' + esc(x.a.n) + (x.a.cm ? ' · ' + x.a.cm + ' cm' : '') + '</span><p>' + truco + (x.a.ojo ? ' <span class="ojo">Ojo: ' + x.a.ojo + '</span>' : '') + '</p></li>';
}
function consejosPrevios(){
  var pri = (ATR[parque] || []).filter(function(a){ return a.mo === 0 && !(altura && a.cm && altura < a.cm); }).slice(0,3);
  if (!pri.length) return "";
  return '<h2>Para cuando abra</h2><p>Lo que conviene hacer a primera hora, antes de que se armen las filas:</p><ol class="ya">' + pri.map(function(a){
    return '<li><span class="min" aria-hidden="true">🌅</span><span class="n">' + esc(a.n) + (a.cm ? ' · ' + a.cm + ' cm' : '') + '</span><p>' + a.t.charAt(0).toUpperCase() + a.t.slice(1) + '</p></li>'; }).join("") + '</ol>';
}
marcar(); if (parque) cargar();
})();
"""

botones = "".join(f'<button type="button" data-p="{c}" aria-pressed="false">{n}</button>' for c, n in
                  [("MK", "Magic Kingdom"), ("EP", "EPCOT"), ("HS", "Hollywood Studios"), ("AK", "Animal Kingdom"),
                   ("US", "Universal Studios"), ("IOA", "Islands of Adventure"), ("EU", "Epic Universe")])
pagina = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>¿Qué hago ahora? — Había una vez Orlando</title><meta name="robots" content="noindex, follow">
<meta name="description" content="Elijan el parque donde están y les decimos qué conviene hacer ahora, con las esperas de recién y la altura de su familia.">
<meta name="theme-color" content="#27205F"><link rel="icon" href="/marca/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<style>{base_css}{CSS}</style></head>
<body>
<header class="top"><a href="/" aria-label="Había una vez Orlando, inicio"><img src="/marca/logo-principal.svg" alt="Había una vez Orlando" width="170" height="70"></a>
<nav aria-label="Principal"><a href="/blog/">Guías</a><a href="/#planes">Planes</a><a href="/#empezar">Empezar mi plan</a></nav></header>
<main>
<h1>¿Qué hago ahora?</h1>
<p class="bajada">Están en el parque y no saben para dónde ir. Elijan dónde están y les decimos qué conviene hacer en este momento, con las esperas de recién y nuestros trucos de cada atracción.</p>
<fieldset class="parques"><legend>¿En qué parque están?</legend>{botones}</fieldset>
<form class="fila" id="form-altura"><label for="altura">Altura del más bajito (cm)</label><input id="altura" name="altura" type="number" inputmode="numeric" min="60" max="230" placeholder="ej. 105"><button type="submit">Listo</button><button type="button" id="refrescar">Actualizar</button></form>
<p class="estado" id="estado" aria-live="polite"></p>
<div id="resultado" aria-live="polite"></div>
<p class="credito">Esperas: <a href="https://queue-times.com/" rel="noopener" target="_blank">Powered by Queue-Times.com</a>. Las leemos cada 15 minutos; en la puerta de cada atracción manda el cartel.</p>
</main>
<footer>Planificador independiente. Sin afiliación con Disney ni Universal. · <a href="/">habiaunavezorlando.com</a> · <a href="/creditos/">Créditos de fotos</a></footer>
<script>{JS % {"api": json.dumps(API), "atr": json.dumps(atr, ensure_ascii=False)}}</script>
</body></html>
"""
os.makedirs("ahora", exist_ok=True)
open("ahora/index.html", "w", encoding="utf-8").write(pagina)
print("web/ahora/index.html", len(pagina), "bytes;", sum(len(v) for v in atr.values()), "atracciones")
