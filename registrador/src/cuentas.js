/* Cuentas opcionales de Había una vez Orlando (Tomás + Emi, aprobado por Martín el 27 nov).
   Sin contraseña: la familia escribe su mail, le llega un enlace y con eso entra.
   Se guarda lo mínimo: el mail y sus planes (nombre del plan, fechas, y de la familia solo apodo, edad y altura).
   El mail sale por Brevo (API transaccional). Mientras no estén cargados los secretos BREVO_API_KEY y REMITENTE,
   /cuentas/estado dice listo:false y la web no muestra nada: no hay forma de crear cuentas a medias. */

const ORIGENES = ["https://habiaunavezorlando.com", "https://www.habiaunavezorlando.com"];
const WEB = "https://habiaunavezorlando.com";
const MIN_ENLACE = 30;            // el enlace del mail vale 30 minutos y una sola vez
const DIAS_SESION = 180;          // la sesión en ese navegador dura 6 meses
const MAX_ENLACES_HORA = 3;       // por mail, para que nadie use el formulario para llenarle la casilla a otro
const MAX_PLANES = 20;
const MAX_BYTES_PLAN = 150000;

export const ESQUEMA_CUENTAS = [
  `CREATE TABLE IF NOT EXISTS cuentas (id TEXT PRIMARY KEY, email TEXT NOT NULL UNIQUE, creada TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS enlaces (hash TEXT PRIMARY KEY, email TEXT NOT NULL, creado TEXT NOT NULL, vence TEXT NOT NULL, usado INTEGER NOT NULL DEFAULT 0)`,
  `CREATE INDEX IF NOT EXISTS enlaces_email ON enlaces (email, creado)`,
  `CREATE TABLE IF NOT EXISTS sesiones (hash TEXT PRIMARY KEY, cuenta_id TEXT NOT NULL, vence TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS planes (cuenta_id TEXT NOT NULL, plan_id TEXT NOT NULL, nombre TEXT NOT NULL, datos TEXT NOT NULL, actualizado TEXT NOT NULL, PRIMARY KEY (cuenta_id, plan_id))`,
];

export const cuentasListas = env => !!(env.BREVO_API_KEY && env.REMITENTE);

function cabeceras(req) {
  const o = req.headers.get("origin");
  const h = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", vary: "origin" };
  if (o && ORIGENES.includes(o)) {
    h["access-control-allow-origin"] = o;
    h["access-control-allow-methods"] = "GET, POST, PUT, DELETE, OPTIONS";
    h["access-control-allow-headers"] = "content-type, authorization";
    h["access-control-max-age"] = "86400";
  }
  return h;
}
const json = (req, datos, status = 200) => new Response(JSON.stringify(datos), { status, headers: cabeceras(req) });

function azar(bytes = 32) {
  const a = crypto.getRandomValues(new Uint8Array(bytes));
  return btoa(String.fromCharCode(...a)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
async function hashear(t) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, "0")).join("");
}
const mailValido = m => typeof m === "string" && m.length <= 254 && /^[^\s@<>()",;:]+@[^\s@<>()",;:]+\.[^\s@<>()",;:]{2,}$/.test(m);
const enMin = (min, base = Date.now()) => new Date(base + min * 60000).toISOString();

async function leerJSON(req) {
  const t = await req.text();
  if (t.length > MAX_PLANES * MAX_BYTES_PLAN + 10000) throw new Error("muy grande");
  return t ? JSON.parse(t) : {};
}

async function cuentaDeSesion(req, env) {
  const m = (req.headers.get("authorization") || "").match(/^Bearer\s+([\w-]{20,100})$/);
  if (!m) return null;
  const s = await env.DB.prepare("SELECT cuenta_id, vence FROM sesiones WHERE hash = ?1").bind(await hashear(m[1])).first();
  if (!s || s.vence < new Date().toISOString()) return null;
  return env.DB.prepare("SELECT id, email FROM cuentas WHERE id = ?1").bind(s.cuenta_id).first();
}

function textoMail(enlace) {
  const html = `<!doctype html><html lang="es"><body style="margin:0;background:#FFF8EA;font-family:Arial,Helvetica,sans-serif;color:#201D35">
<div style="max-width:520px;margin:0 auto;padding:28px 22px">
<p style="font-family:Georgia,serif;font-size:22px;color:#27205F;margin:0 0 18px">Había una vez Orlando</p>
<p style="font-size:16px;line-height:1.5">¡Hola! Toquen el botón para entrar a sus planes. Así los tienen en cualquier celular o computadora.</p>
<p style="margin:26px 0"><a href="${enlace}" style="background:#5A43C4;color:#fff;text-decoration:none;padding:14px 22px;border-radius:999px;font-weight:bold;display:inline-block">Entrar a mis planes ✨</a></p>
<p style="font-size:14px;line-height:1.5;color:#55506E">El enlace sirve una sola vez y durante 30 minutos. Si no pidieron entrar, ignoren este mail: sin el enlace nadie puede abrir su cuenta.</p>
<p style="font-size:13px;color:#55506E">Planificador independiente. Sin afiliación con Disney ni Universal.</p>
</div></body></html>`;
  return html;
}

async function mandarMail(env, para, enlace) {
  const r = await fetch((env.BREVO_BASE || "https://api.brevo.com") + "/v3/smtp/email", {   // BREVO_BASE solo para pruebas locales
    method: "POST",
    headers: { "api-key": env.BREVO_API_KEY, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({
      sender: { name: "Había una vez Orlando", email: env.REMITENTE },
      to: [{ email: para }],
      subject: "Su enlace para entrar a sus planes",
      htmlContent: textoMail(enlace),
    }),
  });
  if (r.status !== 201) {
    console.error("Brevo no mandó el mail:", r.status, (await r.text()).slice(0, 300));
    return false;
  }
  return true;
}

export async function rutasCuentas(req, env, url) {
  if (!url.pathname.startsWith("/cuentas")) return null;
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cabeceras(req) });
  const ruta = url.pathname.replace(/\/+$/, "");
  const listo = cuentasListas(env);

  if (ruta === "/cuentas/estado") return json(req, { listo });
  if (!listo) return json(req, { error: "Las cuentas todavía no están abiertas." }, 503);

  try {
    // 1) Pedir el enlace por mail
    if (ruta === "/cuentas/enlace" && req.method === "POST") {
      const b = await leerJSON(req);
      const email = String(b.email || "").trim().toLowerCase();
      if (!mailValido(email)) return json(req, { error: "Revisen el mail: parece que le falta algo." }, 400);
      const desde = enMin(-60);
      const n = await env.DB.prepare("SELECT COUNT(*) AS n FROM enlaces WHERE email = ?1 AND creado > ?2").bind(email, desde).first();
      if (n.n >= MAX_ENLACES_HORA) return json(req, { error: "Ya les mandamos varios enlaces. Busquen el último en su casilla (también en spam) o prueben en una hora." }, 429);
      const token = azar();
      await env.DB.prepare("INSERT INTO enlaces (hash, email, creado, vence) VALUES (?1, ?2, ?3, ?4)")
        .bind(await hashear(token), email, new Date().toISOString(), enMin(MIN_ENLACE)).run();
      const ok = await mandarMail(env, email, `${WEB}/cuenta/#t=${token}`);
      if (!ok) return json(req, { error: "No pudimos mandar el mail. Prueben de nuevo en un rato." }, 502);
      return json(req, { ok: true });
    }

    // 2) Entrar con el enlace: crea la cuenta si es la primera vez y devuelve una sesión
    if (ruta === "/cuentas/entrar" && req.method === "POST") {
      const b = await leerJSON(req);
      const token = String(b.token || "");
      if (!/^[\w-]{20,100}$/.test(token)) return json(req, { error: "El enlace no es válido." }, 400);
      const h = await hashear(token);
      const e = await env.DB.prepare("SELECT email, vence, usado FROM enlaces WHERE hash = ?1").bind(h).first();
      if (!e || e.usado || e.vence < new Date().toISOString())
        return json(req, { error: "Este enlace ya se usó o venció. Pidan uno nuevo: llega en un minuto." }, 410);
      await env.DB.prepare("UPDATE enlaces SET usado = 1 WHERE hash = ?1").bind(h).run();
      let c = await env.DB.prepare("SELECT id FROM cuentas WHERE email = ?1").bind(e.email).first();
      if (!c) {
        c = { id: azar(12) };
        await env.DB.prepare("INSERT INTO cuentas (id, email, creada) VALUES (?1, ?2, ?3)").bind(c.id, e.email, new Date().toISOString()).run();
      }
      const sesion = azar();
      await env.DB.prepare("INSERT INTO sesiones (hash, cuenta_id, vence) VALUES (?1, ?2, ?3)")
        .bind(await hashear(sesion), c.id, enMin(DIAS_SESION * 24 * 60)).run();
      return json(req, { sesion, email: e.email });
    }

    const cuenta = await cuentaDeSesion(req, env);
    if (!cuenta) return json(req, { error: "Su sesión terminó. Entren de nuevo con su mail." }, 401);

    // 3) Planes de la cuenta
    if (ruta === "/cuentas/planes" && req.method === "GET") {
      const { results } = await env.DB.prepare("SELECT plan_id, nombre, datos, actualizado FROM planes WHERE cuenta_id = ?1 ORDER BY actualizado DESC").bind(cuenta.id).all();
      return json(req, { email: cuenta.email, planes: results.map(p => ({ id: p.plan_id, nombre: p.nombre, actualizado: p.actualizado, datos: JSON.parse(p.datos) })) });
    }
    if (ruta === "/cuentas/planes" && req.method === "PUT") {
      const b = await leerJSON(req);
      const planes = Array.isArray(b.planes) ? b.planes : [];
      if (planes.length > MAX_PLANES) return json(req, { error: "Llegaron al máximo de planes guardados." }, 400);
      const ops = [];
      for (const p of planes) {
        const id = String(p.id || ""), datos = JSON.stringify(p.datos ?? null);
        if (!/^[a-z0-9]{4,24}$/.test(id) || datos.length > MAX_BYTES_PLAN) continue;
        ops.push(env.DB.prepare(`INSERT INTO planes (cuenta_id, plan_id, nombre, datos, actualizado) VALUES (?1, ?2, ?3, ?4, ?5)
          ON CONFLICT (cuenta_id, plan_id) DO UPDATE SET nombre = excluded.nombre, datos = excluded.datos, actualizado = excluded.actualizado
          WHERE excluded.actualizado >= planes.actualizado`)
          .bind(cuenta.id, id, String(p.nombre || "Mi viaje a Orlando").slice(0, 60), datos, String(p.actualizado || new Date().toISOString()).slice(0, 30)));
      }
      if (ops.length) await env.DB.batch(ops);
      return json(req, { ok: true, guardados: ops.length });
    }
    if (ruta.startsWith("/cuentas/planes/") && req.method === "DELETE") {
      const id = ruta.split("/").pop();
      await env.DB.prepare("DELETE FROM planes WHERE cuenta_id = ?1 AND plan_id = ?2").bind(cuenta.id, id).run();
      return json(req, { ok: true });
    }

    // 4) Salir y borrar la cuenta
    if (ruta === "/cuentas/salir" && req.method === "POST") {
      const m = req.headers.get("authorization").match(/^Bearer\s+(.+)$/);
      await env.DB.prepare("DELETE FROM sesiones WHERE hash = ?1").bind(await hashear(m[1])).run();
      return json(req, { ok: true });
    }
    if (ruta === "/cuentas" && req.method === "DELETE") {
      await env.DB.batch([
        env.DB.prepare("DELETE FROM planes WHERE cuenta_id = ?1").bind(cuenta.id),
        env.DB.prepare("DELETE FROM sesiones WHERE cuenta_id = ?1").bind(cuenta.id),
        env.DB.prepare("DELETE FROM enlaces WHERE email = ?1").bind(cuenta.email),
        env.DB.prepare("DELETE FROM cuentas WHERE id = ?1").bind(cuenta.id),
      ]);
      return json(req, { ok: true });
    }
  } catch (e) {
    console.error("cuentas:", e.stack || e.message);
    return json(req, { error: "Algo salió mal. Prueben de nuevo." }, 400);
  }
  return json(req, { error: "Ruta desconocida." }, 404);
}

/* Limpieza diaria: enlaces de más de 2 días y sesiones vencidas */
export async function limpiarCuentas(env) {
  await env.DB.batch([
    env.DB.prepare("DELETE FROM enlaces WHERE creado < ?1").bind(enMin(-2 * 24 * 60)),
    env.DB.prepare("DELETE FROM sesiones WHERE vence < ?1").bind(new Date().toISOString()),
  ]);
}
