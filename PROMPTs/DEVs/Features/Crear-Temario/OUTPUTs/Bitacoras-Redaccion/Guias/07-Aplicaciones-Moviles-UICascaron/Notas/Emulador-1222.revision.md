Método: revisión sin cómputo (carta 023 §2): lectura, grep, `docker ps` de sólo lectura y consulta de turnos
Fecha-hora: 2026-12-09T02:4x-03:00
Quién: revisor de la fase 1222 (G7-a-emu)

# Revisión de la 1222: EJ-N13.7 y EJ-N13.9

**Veredicto: OBSERVADA** (O1 a O3; las tres se arreglan sin volver a correr).

**Observaciones**
- **O1. H11 en `RG/`.** Las líneas 1 a 3 de los dos `SALIDA.md` son un encabezado de bitácora: «Quién: … de la fase 1222 (G7-a-emu)». Ningún otro `SALIDA.md` de `Ejemplos/` lo trae: arrancan con `# EJ-…`. Se borran las tres líneas.
- **O2. Una afirmación sin corrida (M5).** EJ-N13.7 `SALIDA.md` L36 y las notas («la base de T-N13.5.3») dicen que, tras el paso 4, el Diagnóstico muestra «current / previous: 1.1.0+local / 1.0.0+local». No figura en ninguna captura ni en ningún registro, tampoco en el borrador: sólo está en `gen.py`. Se marca SIN VERIFICAR, o se captura en la próxima corrida.
- **O3. La «salida completa» está recortada.** `build-dentro.sh` y `v2-dentro.sh` pasan cada paso por `tail -12/-5/-4`, `head` o `grep`, y la compilación del receptor va a `/tmp` y no se muestra. §6.1 y §6.3 no lo dicen. Hay que rotularlas como extracto y decir qué se recortó, porque los registros completos se perdieron.

**Avisos para la 1155 (no traban)**
- **T-N13.5.3, vuelta atrás.** No hay corrida de la vuelta atrás. La plantilla trae `publicar sin-listo` (`guion.sh` L13-14), que es el paso 7 de `DG` §5.3, pero no se corrió. La 1155 no puede escribir la vuelta atrás como corrida.
- **T-N13.6.2 y T-N13.6.5.** Están declarados: «Por enviar: 0», porque la app no tiene outbox, y el ingreso con Keycloak queda SIN CAPTURA, porque la imagen no estaba autorizada. Para 6.5 sólo hay «Esta app no usa cuenta».
- **Lo que quedó en hpdev.** `guias-emu-1222` está detenido (Exited) y su volumen `guias-emu-1222-home` sigue ahí. `recurso.sh emu bajar` sólo apaga, como con los demás emuladores, pero la carta 019 §2.2 pide borrar los volúmenes `guias-`. Lo decide la presidencia.

**Comprobado**
- **Capturas:** las 9 muestran lo que dice su fila de §2. La 3 es idéntica (md5) a `ev/13.7-2c`, y en la 5 la dirección del receptor está tapada.
- **Hosts, IP, turnos y claves en `RG/`:** el grep sólo encontró O1. La clave SPKI es pública y de demostración.
- **Órdenes del lector:** coinciden con `guion.sh` de la 0.1.2 (`apk`, `FC_RID`, `FC_URL_CANAL`, `FC_TLS_DNS`) y con el `receptor.sh` corrido. Las diferencias están en §4. H1 se confirma en `guion.sh` L88-89.
- **`TR-G7`:** EJ-N13.7 cubre 5.1 y la parte de ida de 5.3. EJ-N13.9 cubre 6.4, y 6.5 en parte. La forma de E\* de §9 (README y SALIDA, sin `src/`) se cumple. `DG` ej. 9 y 10 están en L410 y L431, también en `v0.1.2` (`fc9615f`).
- **Nada encendido:** en hpdev, `docker ps` muestra sólo `chrome-juicio` y `almacen-instaladores-hpdev`. En i9dev hay 0 `guias-*`. Los turnos 935 a 943 están cerrados (el 936, kvm, terminado a las 02:28).
