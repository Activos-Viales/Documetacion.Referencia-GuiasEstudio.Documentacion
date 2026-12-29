# Verificación final de la fase 1157 (2026-12-09 21:3x)

Sin cómputo; no corrige.

**1. Etiquetas: CONFORME.** En `construccion/escritura`: `id1-i3` (f8b1f82, 47 archivos), `id1-i4` (987e043, 48) e `id1-i5` (1ccaf82, 35). Según `git diff-tree`, ninguna de las tres toca algo fuera de `Integracion/ID-1-Compromiso-Desde-Cero/`. Nota: `id1-i5` se puso sobre un I5 que no corrió desde cero, aunque el ejecutor sugería esperar.

**2. SALIDA de I3 a I5, PdC-3 y PdC-1: OBSERVADA.**
- I3: `SALIDA-I3.md`, rc=0. I4: `SALIDA-I4.md`, con 92 comprobaciones bien y 0 mal.
- I5: `SALIDA-I5.md` es parcial. Compila y pasa sin base; no corrieron el sistema desde cero ni la aceptación.
- PdC-3: `SALIDA.md` con rojo (modelo malo, 4 de 4; la prueba débil pasa en verde) y verde (5 de 5; rc 0). Conforme.
- **PdC-1 no tiene `SALIDA.md`:** BLOQUEO de cómputo, según `PdC-1.ejecucion.md`. Su README la da como «pendiente de corrida», no como ejecutada.

**3. README e INSTALACION frente a NI §4.2: CONFORME en la cobertura.**
- I3: puntos 1 a 4 y el rechazo según el diccionario.
- I4: punto 5 y las dos cláusulas de `PA:L207-L208`.
- I5: los seis puntos, las cláusulas y H-1 y H-2 como A CONSTRUIR.
- INSTALACION cubre I4 en §7 (cuentas de prueba) e I5 en §8 (desde cero).
- Lo que sigue pendiente se dice con honestidad: en I5, los puntos 1, 3 y 4 y la cláusula A; en I4, el panel del nivel 1. El terminado de I5 no está alcanzado.
- Nota: esa documentación vive en la rama y no en las etiquetas, como lo declara el README.

**4. Lo nuevo de `Integracion/`: CONFORME.**
- Revisé 101 archivos: el diff de ID-1 desde `id1-i2`, los cambios sin commit y PdC-1 y PdC-3 sin versionar.
- Busqué números de fase, turno, presidencia, `infra.`, ids K-, P- y PP-, anclas `PA:L`/`PC:L`, voces V-, Claude, `workspace-dev`, nombres de host, rutas `/vm*`, scratchpad, IP privadas, tokens, claves con valor y cadenas de 40+ caracteres.
- No apareció nada de esta fase. Lo único fue `192.168.32.3`, de la red interna de Compose, en `SALIDA.md`; viene de 73400dc, de la 1156, y no es un host.
- El único `.env` es `.env.example` (claves vacías).

**5. Contenedores y volúmenes: CONFORME.**
- `docker ps -a --filter name=guias-` muestra sólo `guias-1328-i1-panel-1`, del proyecto `guias-1328-i1` de la fase 1328.
- `docker volume ls --filter name=guias-id1-` está vacío.
- Los restos de I5 (`guias-id1-4b`) los borró `limpiar-y-cerrar.sh` a las 21:28; el turno 1471 figura cancelado.
- Quedan imágenes, no contenedores: `tramos-api` y `tramos-panel` con etiquetas `i3` e `i4`.

**Resultado:** OBSERVADA en el punto 2, CONFORME en 1, 3, 4 y 5.
- Para la presidencia hay tres pendientes: correr I5 desde cero y PdC-1 cuando el motor de contenedores responda; volver a escribir `SALIDA-I5.md`; hacer un commit con README, INSTALACION, `SALIDA-I4.md` y `SALIDA-I5.md` y con PdC-1 y PdC-3, que hoy están sin versionar.
- Además, conviene revisar si `id1-i5` se mueve después de esa corrida.
