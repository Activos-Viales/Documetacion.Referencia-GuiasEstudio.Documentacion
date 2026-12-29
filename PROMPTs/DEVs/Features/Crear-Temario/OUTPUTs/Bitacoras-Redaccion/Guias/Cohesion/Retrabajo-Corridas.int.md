# Retrabajo de las corridas · grupo int (ID-1 y PdC-1), 2026-12-10

Un turno `prioritario` 2/4 en i9dev, por `pedir_turno_perfil` (compose): 1736, activo 22:13:44 y sin cola, cerrado «terminado» a las 22:19:48.

| Punto | Estado |
| --- | --- |
| 1. `PGCTLTIMEOUT` | hecho. `compose.yaml`, base: `PGCTLTIMEOUT: "600"`: el archivo de límites ya no lo trae. `docker inspect` del contenedor de la base durante la corrida: «PGCTLTIMEOUT=600». Fuentes abiertas hoy: la doc. de `pg_ctl` («If not set, the default is 60 seconds») y el `docker-entrypoint.sh` oficial (`docker_temp_server_stop`). `INSTALACION.md` §8: un párrafo de una línea. No alarga la espera del healthcheck |
| 2. Archivos temporales | hecho. `probar.sh` y `desde-cero.sh`: `T=$(mktemp -d); trap 'rm -rf "$T"' EXIT`. El echo del ingreso ahora muestra `<sesion-$cuenta.txt>`. Medido: los `/tmp/*` fijos con la misma hora antes y después (06:16 y 06:17), sin `pdc1-*.log` y las mismas 5 `/tmp/tmp.*` |
| 3. PdC-1 desde un clon | hecho, rc 0: «[rc desde-cero.sh: 0]»; paso 5, «comprobaciones: 96 bien, 0 mal»; paso 6 rc 0, Base 110, CuentaDeLaApp 8, **DesdeCero «Passed: 5»**; paso 7, «rc=1 (se espera distinto de 0)». Fuente: `f8544cf` + `git diff` de RG, en la rama `rc-int` de `clon-rc-int/fuente`; el árbol de ID-1 es `8ef89ea`, con los mismos blobs que RG (`hash-object`). Carpeta y commit, borrados |
| 4. Textos viejos | hecho. SALIDA-I5 §3: las dos viñetas, en «Hecho el 2026-12-10» (la corrida sigue igual); README de PdC-1, la línea de las esperas; SALIDA de PdC-1, la §8 nueva y su entrada en el índice |

La §8 declara `<rama>` y `<commit descartable>`, deja `8ef89ea` y la etiqueta `rc-int` sin marcador, y dice lo que no prueba: la base estuvo sana en unos 15 s, así que un compose sin la variable también pasaba esta corrida. Que 600 s alcancen con el equipo cargado queda SIN VERIFICAR; no se corrieron dos `probar.sh` a la vez. En RG/ no quedó nada de la bitácora (`grep`, vacío).

## Archivos que cambié

`RG/` (sin commit; rama `construccion/escritura`):
- `Integracion/ID-1-Compromiso-Desde-Cero/compose.yaml`, `pruebas/probar.sh`, `INSTALACION.md` (§8), `SALIDA-I5.md` (§3)
- `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/pruebas/desde-cero.sh`, `README.md`, `SALIDA.md` (índice y §8)

Capítulos: ninguno. Ninguno copia `desde-cero.sh` ni el `probar.sh` actual: U-N6.5 copia los de `95c5fdd`. Ninguno nombra `/tmp/respuesta.txt` ni `PGCTLTIMEOUT` (`grep` en `BR/Guias/*/U-*.md`). PdC-6 usa `probar.sh` de `id1-i2` (con `git archive`): no le afecta. Sin fila en `Corridas-Pendientes.md`. Sin push ni etiquetas: `id1-i5` no se movió.

## Docker, antes y después

`docker ps -aq`, `volume ls -q`, `network ls -q` e `image ls -q`: la diferencia es vacía en los cuatro (111, 4, 22 y 83, antes y después). Imágenes `tramos-api:rc-int` y `tramos-panel:rc-int`, que borró el paso 8. Proyecto `guias-id1-cero`, que fija el guion. Puertos 19380 y 19381. Sin Testcontainers. Las imágenes base ya estaban: no se bajó ninguna.
