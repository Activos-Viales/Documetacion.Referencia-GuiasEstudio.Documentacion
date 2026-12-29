Método: aplicador del capítulo (carta 019 §2.5; despacho 1148), fase 1148 · Fecha: 2026-12-09

# U-N6.5 · Aplicación

En el texto, 9 de 12 (H5 y H6 en parte); H8, H9 y H10 van a la presidencia (`RG/`); ninguno rechazado. Abiertas hoy: *Dockerfile reference*, *Bind mounts*, docker-library `postgres` y Spring Boot *Development-time Services*, con cita literal. Base: `correr-1148.sh`, `diag-1148.sh` y `respaldo/permisos-antes.txt` (scratchpad de la fase, `u-n6-5/`).

- **H1:** paso 3 con el bucle de `curl`, los tres `docker inspect` y `logs --timestamps db`, de los guiones (puerto 8080). **Presidencia:** sumarlos a `SALIDA.md` §6, que hoy dice `curl ...` y `docker inspect ...`.
- **H2:** la orden del `DELETE` con `tramos_app` y su salida. **Presidencia:** la orden en `SALIDA.md` paso 5.
- **H3:** espera de `/capas` en los pasos 4 y 8 de T-N6.5.3.
- **H4:** cita de `start_period` («Probe failure… retries»). Qué hace Compose con la API si la base queda `unhealthy`: SIN VERIFICAR, **pendiente de corrida**.
- **H5 (en parte):** el párrafo bajo los avisos dice de dónde sale cada fila. La MIT de docker-postgis, `image.source` y `POSTGIS_VERSION`: SIN VERIFICAR, **pendiente de corrida** (5b). Dos filas de `\dp` copiadas de `permisos-antes.txt` (corrida de las 10:37); **presidencia:** sumarlo a `SALIDA.md` de EJ-N6.12.
- **H6 (en parte):** el texto dice que faltan los NuGet de la API (licencias SIN VERIFICAR). **Pendiente de corrida/presidencia:** sus filas en `THIRD-PARTY-NOTICES.md`.
- **H7:** criterio y casilla: literales sólo la clave que falta y el `HTTP 500`; el puerto ocupado se describe. **Pendiente de corrida** si se quiere su mensaje.
- **H8:** presidencia, con U-N6.4 H1.
- **H9 y H10:** son de `RG/` (`INSTALACION.md` §1 y el comentario de `20-cuentas.sh`). **Presidencia:** aplicar la dirección en `RG/` y la misma línea en la transcripción (L1061 y L194), para que el `diff` siga en cero.
- **H11 (G4, PROPUESTA):** las dos preguntas de parte 2 reformuladas como pide; las respuestas nombran `-h 127.0.0.1` y `up --wait`.
- **H12:** Spring Boot citado; «taparía» con la cita de *Bind mounts* y `SALIDA.md` §4; cita del locale completa. Dos fuentes nuevas en T-N6.5.1.

**Línea 8:** salió la historia de L589 (3.ª y 5.ª corrida; está en `SALIDA.md` §4); L846, una línea que explica la espera. L567 queda: el SIN VERIFICAR limita la afirmación y lo usa una pregunta guía.

**Largo (026, l. 12 y 13):** antes 103.284; después 107.352 (+4.068, +3,9 %). Lo sumado: órdenes (l. 11), citas y procedencia (M5). Quitado: L589 y L846. **Presidencia:** T-N6.5.1, en 35.747, pasa de 30.000 (M4: seis archivos enteros; cuatro definiciones).

## Caracteres finales (`wc -m`)

| Sección | Antes | Después |
| --- | --- | --- |
| Apertura | 7.553 | 7.553 |
| T-N6.5.1 | 34.237 | 35.747 |
| T-N6.5.2 | 20.451 | 22.047 |
| T-N6.5.3 | 17.910 | 18.642 |
| T-N6.5.4 | 20.500 | 20.730 |
| H-2 | 2.633 | 2.633 |
| Total | 103.284 | 107.352 |

Sin cómputo: no se levantó nada.
