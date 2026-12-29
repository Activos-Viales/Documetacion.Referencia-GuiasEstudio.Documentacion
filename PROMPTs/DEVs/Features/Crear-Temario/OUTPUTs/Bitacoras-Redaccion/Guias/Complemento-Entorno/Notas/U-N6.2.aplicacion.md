Método: aplicador del capítulo (carta 019 §2.5), fase 1143 · Fecha: 2026-12-09

# U-N6.2 · Aplicación

Aplicados 10 de 12; H7 y H12 no tocan el capítulo (no rechazados). Anclas verificadas: `PA:L422`, `L431` (H1); `correr.sh:L17`, `L23`, `L32-L36`, `L42-L45` (H2, H5); `e4-uid-en-bind-mount/experimento.sh:L3` y `N5X/README.md:L11` (H6, H9). Abiertas hoy: *Dockerfile reference*, `VOLUME` (H4) y github.com/docker/compose, «Apache-2.0 license» (H10). Las citas de Docker Hub `_/postgres`, *docker container run* y la fecha de etiquetas se toman de la revisión.

- **H1 (P1):** T-N6.2.4 §2: el Plan propone Docker Engine en el subsistema de Linux de Windows (WSL, definido), SIN VERIFICAR, a confirmar por el organismo; ajustados escenario E4, fila de calidad, punto clave, ficha, lista y resumen. **Errata de `DET` §3.2 y `N` K-N6.c para el coordinador** («sin fuente abierta» es falso: `PA:L431`).
- **H2 (P1):** plantilla con `--env-file .env` (el de T-N6.1.3) y `-p 127.0.0.1:5432:5432`; párrafo con las dos citas y por qué EJ-N6.6 anda (L23). Sigue SIN VERIFICAR. **Pendiente de corrida** (presidencia, opcional).
- **H3:** citas de `_/postgres` y `postgis/postgis` en T-N6.2.2 §2 y en el antipatrón de T-N6.2.3. Montar en `…/data` con la 18: **pendiente de corrida** (opcional).
- **H4:** cita de volúmenes anónimos que persisten salvo `--rm`, ancla de `VOLUME`, huérfano dicho como deducción; punto clave reescrito.
- **H5:** «equivale a lo que corre `correr.sh` (L17 y L32-L36)»; igual para B (L42-L45).
- **H6:** «no se arregla con permisos del repositorio» con la cita de `experimento.sh:L3`; UID/GID definidos.
- **H7:** `EJ-N6.6/README.md` para la presidencia, antes del commit (no es archivo de este rol).
- **H8:** «Para quién» suma la guía 4 (apertura de U-N11.4) y la 7 (U-N13.5, sólo ejercicios), sin enlace hasta la etapa 6.
- **H9:** definidos SDK, `iconv`, `file`, codificación (UTF-8, cp1252), puerto; cp1252 es el del README y «ISO-8859» es lo que informa `file`; quitados I6, «perfil A», «alcance C3» y L-3. Al glosario de la pieza (etapa 6).
- **H10:** «It's still a process»; `19-3.7` con enlace a la lista de etiquetas y su fecha; Compose con su licencia en github.com/docker/compose.
- **H11:** «Fuentes» pasa a comentario HTML (28 `####` = 4 × 7), con las fuentes nuevas y los enlaces a otras guías marcados para la etapa 6. Cómo se lista el Plan: decisión de la presidencia.
- **H12:** dato para el recálculo; sin recortes.

**Largo.** Total 49.106 (antes 44.545; trazado 25.500, 1,93×): H1, H2, H3, H4 y H9 suman texto.

## Caracteres finales (`wc -m`)

| Sección | Caracteres |
| --- | --- |
| Apertura U-N6.2 | 2.200 |
| T-N6.2.1 | 11.272 |
| T-N6.2.2 | 12.130 |
| T-N6.2.3 | 14.616 |
| T-N6.2.4 | 7.590 |
| Fuentes (comentario) | 1.298 |
| Total | 49.106 |
