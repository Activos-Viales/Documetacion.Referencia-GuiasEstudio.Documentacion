Método: aplicador del capítulo (carta 019 §2.5; despacho 1150; carta 026 §3), fase 1150 · Fecha: 2026-12-09

# U-N6.6 · Aplicación

Los 12 aplicados en el texto (H10 en parte); ninguno rechazado. Abiertas hoy, con cita literal: GitHub Docs *workflow-syntax* («Example: Including paths», leída en el HTML), martinfowler.com (Kent Beck), `actions/runner-images` y su `Ubuntu2404-Readme.md`, `actions/checkout/releases`. Locales: `docs-guard.yml@19fa5b9` L59, L68, L73; `GHA` L255-L268 y L743-L749; `LE ci.yml@1f02f40` L160-L181 (`ci-ok`, `if: always()`).

- **H1:** el «qué no es» del bloque 2 de T-N6.6.2 trae la cita de GitHub Docs, el bloqueo del PR y las dos salidas (filtro sólo en `push`, o resumen sin filtro, como EJ-N6.13). Ajustados la pregunta y su pista, la casilla de la protección, la fila de criterios y un aviso en el bloque 4 de T-N6.6.1. **Presidencia:** decidir si `ci.yml` de `RG/` pasa el filtro a sólo `push` (o suma un resumen); si cambia, la transcripción se actualiza igual (hoy `diff` vacío). `ci.sh` no cambia: sin corrida local.
- **H2:** «en su artículo de referencia».
- **H3:** fila del anexo reescrita: `-u` corta; `pipefail` sin `-e` no corta.
- **H4:** la migración gradual («1-2 months»), el aviso de noviembre y la imagen 24.04 (Docker 28.0.4, Compose 2.38.2); el SIN VERIFICAR cubre las dos. Fuente sumada.
- **H5:** ancla a `docs-guard.yml:L68`, `L73`, con la línea del SHA.
- **H6:** las cinco piezas como las da la fuente (evento, workflow, job, step, action) y el runner «transversal».
- **H7:** «en cada PR del propio repositorio» y «cada paso de verificación», en la parte 2 y en el contraste (con `L59`, el fork).
- **H8:** `git switch -c prueba/rojo`, la edición según el `diff`, y `git restore <ruta>`, `git switch main`, `git branch -d`. **Presidencia:** esas órdenes no están en `SALIDA.md` §2 (la corrida fue sobre una copia fuera de `RG/`): sumarlas a §2 y al `README.md` L52.
- **H9:** C3 («el compromiso, las 60 horas mínimas») y C1 (método B o C) en la apertura, como U-N6.5.
- **H10 (en parte):** el texto dice que 0 y 1 salen con el código de Docker y que «no encuentro» sale con 2; la lista de verificación, ajustada. Un código propio para la ruta pide cambiar `ci.sh`: **pendiente de corrida**.
- **H11:** `actions/checkout/releases` en Fuentes, con v7.0.0 y v7.0.1 (la página no muestra el año).
- **H12:** «¿Qué hace la máquina, en orden, y qué pasa cuando algo falla?».

**Largo (026, l. 12 y 13):** antes 48.562; después 51.631 (+3.069, +6,3 %). Lo sumado: la cita y las salidas de H1, las órdenes de H8 (l. 11), la imagen 24.04 y la fuente de checkout (M5). Quitado: nada. Las dos secciones, dentro de 11.000–26.000; cuatro definiciones por sección.

## Caracteres finales (`wc -m`)

| Sección | Antes | Después |
| --- | --- | --- |
| Apertura | 5.601 | 5.721 |
| T-N6.6.1 | 22.248 | 23.468 |
| T-N6.6.2 | 20.713 | 22.442 |
| Total | 48.562 | 51.631 |

Sin cómputo: no se levantó nada.
