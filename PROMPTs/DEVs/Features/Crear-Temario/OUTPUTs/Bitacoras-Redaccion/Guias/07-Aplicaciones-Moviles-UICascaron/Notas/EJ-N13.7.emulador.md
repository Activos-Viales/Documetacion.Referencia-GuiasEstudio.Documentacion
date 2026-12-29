Método: corrida con turno (despacho 1155, dec. 2 y 6) · 2026-12-09 14:30–15:15 · ejecutor del emulador

# EJ-N13.7, vuelta atrás con la 0.1.3

**Hecho.** `GuiaMovil` con la plantilla `v0.1.3` (`c7b7ff4`, `git archive`), feed local, sin token; la caché propia no tenía `uicascaron.*/0.1.3`. Receptor propio en i9dev (8131) y emulador `guias-emu-1155` en hpdev (5053/6103; API 33, WebView 109). `fc-android-emu-hpdev` no se tocó.

**Resultado**. Tras V2, el Diagnóstico muestra «current / previous: 1.1.0+local / 1.0.0+local». `publicar sin-listo` (1.2.0): arranque 1, baja; 2, la activa sin Listo; 3, «sigue pendiente de Listo (1 de 2)»; 4: «rollback: 1.2.0+local empezó a cargar 2 veces sin confirmar Listo; queda como fallida», «vuelve a previous 1.1.0+local» y «Rechazado FallidaLocal». Después: «current / previous: 1.1.0+local / —» y «Fallidas: 1.2.0+local»: la retención borró 1.0.0 al activar 1.2.0.

**H4 (para UICascaron).** En la app de la plantilla 0.1.3, `publicar sin-listo` sí avisa Listo: la 1.2.0 llegó a «puente Listo(1.2.0+local)» y a AlDia. El `#if !CONTENIDO_SIN_LISTO` está en `BridgeSession.cs` del paquete `Content.Kit` (compilado); la app define la constante sólo en su proyecto de contenido. **Adaptación:** en `src/GuiaMovil.Content/Layout/MainLayout.razor`, `#if !CONTENIDO_SIN_LISTO` … `#endif` alrededor de `AvisarListoAsync()`. Para volver a correr, se apartó la 1.2.0 sana, se volvió a firmar y se reinstaló la app. Reutiliza la identidad 1.2.0 (P7): sólo vale con el teléfono reinstalado.

**H2 resuelto en la 0.1.3:** la barra dice «GuiaM…».

**Capturas** (`EM/EJ-N13.7-V1-A-V2/capturas/`): `0.1.3-1-v1`, `-2-v2-current-previous`, `-3-sin-listo-activa`, `-4-vuelve-a-1.1.0` y `-5-fallida-current-previous` (.png).

**Turnos.** kvm 1294 cerrado. i9dev: 1296 (build), 1304 (receptor), 1305 (v2: cancelado por la salida 130 del `timeout`, con verificar OK), 1307, 1315 y 1317 (terminados). emu-slot liberado (`emu bajar`). Contenedor y volumen `guias-emu-1155` borrados; queda su `.env` de noVNC en hpdev.

**Observación.** `crear-emu-hpdev.sh` fija `--cpus 3 --memory 7g`, por encima del turno de 2 CPU y 4 GB.

**Para U-N13.5.** T-N13.5.3 puede ir como corrida con la 0.1.3, con H4 y la adaptación en las órdenes del lector. Falta sumarlo a `SALIDA.md`.

Borrador, con los logcat tapados: `g7emu-1155/` en el scratchpad de la presidencia.

Nada encendido. `docker ps` de hpdev (15:15): `chrome-juicio Up 7 days | almacen-instaladores-hpdev Up 7 days`; ningún `guias-`.
