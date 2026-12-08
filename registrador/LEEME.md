# Registrador de esperas

Worker de Cloudflare que cada 15 minutos guarda las esperas de los 7 parques de Orlando
(Magic Kingdom, EPCOT, Hollywood Studios, Animal Kingdom, Universal Studios, Islands of Adventure y Epic Universe)
en una base D1 llamada `esperas`. Datos: Powered by Queue-Times.com (https://queue-times.com/), que los actualiza cada 5 minutos.

- Parque cerrado: no guarda nada (ahorra filas del plan gratis de D1).
- Todos los días a las 9:00 UTC resume el día anterior por atracción y por hora (`resumen_hora`) y borra el detalle de más de 120 días.
- `/estado`: últimas corridas y cuántas filas hay. `/ahora?parque=MK`: esperas de la última corrida (para "¿Qué hago ahora?").
- Se publica solo con Workers Builds: raíz `registrador/`, comando `npx wrangler deploy`. La base D1 la crea Wrangler en el primer deploy.
- Prueba local: `npm install && npx wrangler dev --test-scheduled --var QT_BASE:http://localhost:9911 --var CLAVE:prueba` contra un servidor de prueba.
