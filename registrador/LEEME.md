# Registrador de esperas

Worker de Cloudflare que cada 15 minutos guarda las esperas de los 7 parques de Orlando
(Magic Kingdom, EPCOT, Hollywood Studios, Animal Kingdom, Universal Studios, Islands of Adventure y Epic Universe)
en una base D1 llamada `esperas`. Datos: Powered by Queue-Times.com (https://queue-times.com/), que los actualiza cada 5 minutos.

- Parque cerrado: no guarda nada (ahorra filas del plan gratis de D1).
- Todos los días a las 9:00 UTC resume el día anterior por atracción y por hora (`resumen_hora`) y borra el detalle de más de 120 días.
- `/estado`: últimas corridas y cuántas filas hay. `/ahora?parque=MK`: esperas de la última corrida (para "¿Qué hago ahora?").
- Se publica solo con Workers Builds: raíz `registrador/`, comando `npx wrangler deploy`. La base D1 la crea Wrangler en el primer deploy.
- Prueba local: `npm install && npx wrangler dev --test-scheduled --var QT_BASE:http://localhost:9911 --var CLAVE:prueba` contra un servidor de prueba.

## Cuentas opcionales por mail (`src/cuentas.js`, desde el 11 dic 2026)

Sin contraseña: la familia escribe su mail en Mis planes, le llega un enlace (Brevo) y entra en `/cuenta/` de la web. Se guarda el mail y sus planes (sin datos de multitudes). Tablas en la misma D1: `cuentas`, `enlaces` (solo el hash, 30 min, un uso), `sesiones` (solo el hash, 180 días) y `planes`.

- Rutas: `GET /cuentas/estado`, `POST /cuentas/enlace`, `POST /cuentas/entrar`, `GET|PUT /cuentas/planes`, `DELETE /cuentas/planes/:id`, `POST /cuentas/salir`, `DELETE /cuentas`.
- Se prende sola cuando el Worker tiene los secretos `BREVO_API_KEY` y `REMITENTE` (Settings → Variables and Secrets, tipo Secret). Sin ellos `/cuentas/estado` da `listo:false` y la web no muestra la caja.
- Tope: 3 enlaces por mail por hora. Limpieza diaria junto con el resumen de esperas.
- Prueba local: `npx wrangler dev --var BREVO_BASE:http://127.0.0.1:9912 --var BREVO_API_KEY:x --var REMITENTE:prueba@example.com` con un servidor que responda 201 en `/v3/smtp/email`.
