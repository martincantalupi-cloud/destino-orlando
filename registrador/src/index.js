/* Registrador de esperas — Había una vez Orlando
   Cada 15 minutos lee las esperas públicas de Queue-Times.com (Powered by Queue-Times.com, https://queue-times.com/)
   de los 7 parques de Orlando y las guarda en D1. Una sola lectura por parque y por corrida; Queue-Times actualiza cada 5 min.
   De madrugada resume el día anterior (espera media por atracción y por hora) y borra el detalle de más de 120 días. */

const PARQUES = {           // código nuestro → nombre en Queue-Times (se busca el id en parks.json, no se adivina)
  MK: "Magic Kingdom", EP: "Epcot", HS: "Hollywood Studios", AK: "Animal Kingdom",
  US: "Universal Studios", IOA: "Islands Of Adventure", EU: "Epic Universe",
};
import { ESQUEMA_CUENTAS, rutasCuentas, limpiarCuentas } from "./cuentas.js";

const UA = "HabiaUnaVezOrlando-registrador/1.0 (+https://habiaunavezorlando.com)";
const ORIGENES = ["https://habiaunavezorlando.com", "https://www.habiaunavezorlando.com"];

const ESQUEMA = [
  `CREATE TABLE IF NOT EXISTS esperas (ts TEXT NOT NULL, parque TEXT NOT NULL, atraccion_id INTEGER NOT NULL, atraccion TEXT NOT NULL, abierta INTEGER NOT NULL, espera INTEGER, actualizado TEXT)`,
  `CREATE INDEX IF NOT EXISTS esperas_parque_ts ON esperas (parque, ts)`,
  `CREATE TABLE IF NOT EXISTS resumen_hora (fecha TEXT NOT NULL, parque TEXT NOT NULL, atraccion_id INTEGER NOT NULL, atraccion TEXT NOT NULL, hora INTEGER NOT NULL, espera_media REAL, espera_max INTEGER, muestras INTEGER, PRIMARY KEY (fecha, parque, atraccion_id, hora))`,
  `CREATE TABLE IF NOT EXISTS corridas (ts TEXT PRIMARY KEY, filas INTEGER, parques_ok INTEGER, errores TEXT)`,
  `CREATE TABLE IF NOT EXISTS ids_parques (codigo TEXT PRIMARY KEY, qt_id INTEGER, nombre TEXT, zona TEXT)`,
];

async function esquema(db) { await db.batch([...ESQUEMA, ...ESQUEMA_CUENTAS].map(q => db.prepare(q))); }

async function getJSON(url) {
  const r = await fetch(url, { headers: { "user-agent": UA, accept: "application/json" }, cf: { cacheTtl: 60 } });
  if (!r.ok) throw new Error(`${url} → HTTP ${r.status}`);
  return r.json();
}

/* ids de Queue-Times: se resuelven por nombre una vez y quedan guardados */
export function buscarIds(grupos) {
  const parques = grupos.flatMap(g => g.parks || []);
  const out = {};
  for (const [cod, nombre] of Object.entries(PARQUES)) {
    const n = nombre.toLowerCase();
    const p = parques.find(x => (x.name || "").toLowerCase().includes(n) && /america\/new_york/i.test(x.timezone || "") );
    if (p) out[cod] = { qt_id: p.id, nombre: p.name, zona: p.timezone };
  }
  return out;
}

async function idsParques(env) {
  const { results } = await env.DB.prepare("SELECT codigo, qt_id, nombre, zona FROM ids_parques").all();
  if (results.length === Object.keys(PARQUES).length) return Object.fromEntries(results.map(r => [r.codigo, r]));
  const ids = buscarIds(await getJSON(`${env.QT_BASE}/parks.json`));
  await env.DB.batch(Object.entries(ids).map(([c, v]) =>
    env.DB.prepare("INSERT OR REPLACE INTO ids_parques (codigo, qt_id, nombre, zona) VALUES (?, ?, ?, ?)").bind(c, v.qt_id, v.nombre, v.zona)));
  return ids;
}

/* Las atracciones vienen dentro de "lands" y a veces también sueltas en "rides" */
export function atracciones(json) {
  const todas = [...(json.lands || []).flatMap(l => l.rides || []), ...(json.rides || [])];
  const vistas = new Set();
  return todas.filter(r => r && r.id != null && !vistas.has(r.id) && vistas.add(r.id));
}

export async function registrar(env, ahora = new Date()) {
  await esquema(env.DB);
  const ts = ahora.toISOString().slice(0, 16) + "Z";
  const errores = []; let filas = 0, ok = 0;
  let ids = {};
  try { ids = await idsParques(env); } catch (e) { errores.push(`parks.json: ${e.message}`.slice(0, 200)); }   // queda anotado en corridas
  for (const [cod, p] of Object.entries(ids)) {
    try {
      const rides = atracciones(await getJSON(`${env.QT_BASE}/parks/${p.qt_id}/queue_times.json`));
      if (!rides.some(r => r.is_open)) { ok++; continue; }          // parque cerrado: no gasta filas
      const borrar = env.DB.prepare("DELETE FROM esperas WHERE ts = ? AND parque = ?").bind(ts, cod);   // corrida repetida en el mismo minuto
      const ins = env.DB.prepare("INSERT INTO esperas (ts, parque, atraccion_id, atraccion, abierta, espera, actualizado) VALUES (?, ?, ?, ?, ?, ?, ?)");
      await env.DB.batch([borrar, ...rides.map(r => ins.bind(ts, cod, r.id, String(r.name).slice(0, 120), r.is_open ? 1 : 0,
        Number.isFinite(r.wait_time) ? r.wait_time : null, r.last_updated || null))]);
      filas += rides.length; ok++;
    } catch (e) { errores.push(`${cod}: ${e.message}`.slice(0, 200)); }
  }
  if (Object.keys(ids).length) for (const c of Object.keys(PARQUES)) if (!ids[c]) errores.push(`${c}: no está en parks.json`);
  await env.DB.prepare("INSERT OR REPLACE INTO corridas (ts, filas, parques_ok, errores) VALUES (?, ?, ?, ?)")
    .bind(ts, filas, ok, errores.join(" | ") || null).run();
  return { ts, filas, parques_ok: ok, errores };
}

/* Resumen del día anterior (hora local de Orlando) y limpieza */
export async function resumir(env, ahora = new Date()) {
  await esquema(env.DB);
  const ayer = new Date(ahora.getTime() - 24 * 3600e3);
  const fecha = new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York" }).format(ayer); // AAAA-MM-DD
  // ts está en UTC; Orlando es UTC-5 (invierno) o UTC-4 (verano): se calcula el desfase del día
  const off = -Number(new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", timeZoneName: "shortOffset" })
    .formatToParts(ayer).find(x => x.type === "timeZoneName").value.replace("GMT", "") || 0);
  await env.DB.prepare(
    `INSERT OR REPLACE INTO resumen_hora (fecha, parque, atraccion_id, atraccion, hora, espera_media, espera_max, muestras)
     SELECT ?1, parque, atraccion_id, MAX(atraccion),
            CAST(strftime('%H', datetime(substr(ts,1,16), ?2)) AS INTEGER) AS hora,
            ROUND(AVG(espera), 1), MAX(espera), COUNT(*)
     FROM esperas
     WHERE abierta = 1 AND espera IS NOT NULL AND date(datetime(substr(ts,1,16), ?2)) = ?1
     GROUP BY parque, atraccion_id, hora`).bind(fecha, `-${off} hours`).run();
  await env.DB.prepare("DELETE FROM esperas WHERE ts < ?").bind(new Date(ahora.getTime() - 120 * 864e5).toISOString()).run();
  await env.DB.prepare("DELETE FROM corridas WHERE ts < ?").bind(new Date(ahora.getTime() - 30 * 864e5).toISOString()).run();
  return { fecha };
}

function responder(req, datos, status = 200) {
  const o = req.headers.get("origin");
  const h = { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=120" };
  if (o && ORIGENES.includes(o)) h["access-control-allow-origin"] = o;
  return new Response(JSON.stringify(datos), { status, headers: h });
}

export default {
  async scheduled(evento, env, ctx) {
    const ahora = new Date(evento.scheduledTime);
    ctx.waitUntil((async () => {
      try {
        console.log("registrar", JSON.stringify(await registrar(env, ahora)));
        if (ahora.getUTCHours() === 9 && ahora.getUTCMinutes() < 15) { console.log("resumir", JSON.stringify(await resumir(env, ahora))); await esquema(env.DB); await limpiarCuentas(env); } // 4 o 5 a. m. en Orlando
      } catch (e) { console.error("falló la corrida:", e.stack || e.message); throw e; }
    })());
  },
  async fetch(req, env) {
    const url = new URL(req.url);
    await esquema(env.DB);
    const cuentas = await rutasCuentas(req, env, url);   // /cuentas/*: cuentas opcionales por mail (cuentas.js)
    if (cuentas) return cuentas;
    if (url.pathname === "/estado") {
      const { results } = await env.DB.prepare("SELECT ts, filas, parques_ok, errores FROM corridas ORDER BY ts DESC LIMIT 12").all();
      const total = await env.DB.prepare("SELECT COUNT(*) AS n, MIN(ts) AS desde FROM esperas").first();
      return responder(req, { ultimas_corridas: results, filas_guardadas: total.n, desde: total.desde, datos: "Powered by Queue-Times.com — https://queue-times.com/" });
    }
    if (url.pathname === "/ahora") {          // esperas de la última corrida, para "¿Qué hago ahora?"
      const parque = (url.searchParams.get("parque") || "").toUpperCase();
      if (!PARQUES[parque]) return responder(req, { error: "parque: MK, EP, HS, AK, US, IOA o EU" }, 400);
      const { results } = await env.DB.prepare(
        `SELECT atraccion, abierta, espera, actualizado FROM esperas
         WHERE parque = ?1 AND ts = (SELECT MAX(ts) FROM esperas WHERE parque = ?1) ORDER BY atraccion`).bind(parque).all();
      return responder(req, { parque, atracciones: results, datos: "Powered by Queue-Times.com — https://queue-times.com/" });
    }
    const conClave = !!env.CLAVE && url.searchParams.get("clave") === env.CLAVE;   // sin CLAVE configurada, estas rutas no existen
    if (url.pathname === "/correr" && conClave) return responder(req, await registrar(env));
    if (url.pathname === "/resumir" && conClave) return responder(req, await resumir(env, new Date(url.searchParams.get("hasta") || Date.now())));
    return responder(req, { servicio: "Registrador de esperas de Había una vez Orlando", rutas: ["/estado", "/ahora?parque=MK"] });
  },
};
