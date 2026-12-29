# Corridas 1398 · grupo int (D24, PdC-1)

2026-12-10. Ejecutor con turno prioritario (carta 019 §2.2, §8).

| Punto | Estado |
| --- | --- |
| D24.1 Corregir `desde-cero.sh` | hecho: `fallas` por paso (4, 5, 6, 7 sin rojo, `up`/volumen de 3, 6 y 7, restos del 8) y `exit "$fallas"` al final; `ALTO` sigue en 3; `pipefail` ya estaba. Misma forma que `integracion.sh` de ID-1 |
| D24.2 Falla provocada | hecho, sin contenedores ni turno: `docker` falso en el `PATH` y repo falso, en el scratchpad (no queda en el árbol). Guion viejo: rc 0 en los 7 casos; corregido: 0 en verde y 1 en probar, integración, consulta del paso 4, paso 7 en verde, `up` del 7 y volumen. Salida igual sin las horas en los 7 |
| D24.3 PdC-1 entera desde `clon-1398-int` (`id1-i5` = `bb0be81`) | hecho, turno 1545 (06:14–06:32, terminado): `[rc desde-cero.sh: 0]`; paso 5 «comprobaciones: 96 bien, 0 mal»; paso 6 rc 0, Base 110, cuenta de la app 8, **DesdeCero 5 de 5**; paso 7 «rc=1 (se espera distinto de 0)» |
| Intento 1 | turno 1524 (05:48–06:00, cancelado): paso 6, `pg_ctl: server does not shut down` tras los guiones de inicio (carga 22/24), `ALTO: no levantó sobre la base nueva`, rc 3. Una corrección (`PGCTLTIMEOUT=600` en el override de la base, fuera del repo; doc oficial de `pg_ctl` citada en la SALIDA) y un reintento |
| Corridas-Pendientes.md | sin fila del grupo int (D24 está sólo en Decisiones-Presidencia): no marqué nada |

Puertos 18980/18981. Proyecto `guias-id1-cero` (lo fija el guion), imágenes `tramos-*:c1398-int`, borradas por el paso 8. El clon y el directorio de prueba, borrados. Sin commit ni push.

## Archivos de RG/ que cambié

- `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/pruebas/desde-cero.sh`
- `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/SALIDA.md`: sección 7 nueva (7.1 falla provocada, 7.2 corrida entera con salida recortada, `<corrida>` por la etiqueta); 1 a 6 sin tocar
- `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/README.md`: estado, «El código de salida», esperas de la base en un equipo cargado

Capítulos: ninguno. Ninguno copia `desde-cero.sh` ni tiene una frase SIN VERIFICAR sobre su código de salida.

## Para la presidencia

1. U-N6.5 L23 (Entorno) dice que la aceptación de I5 no se cumple «porque la prueba del recorrido de HC-9 falla»: con la 1397 y esta corrida, `DesdeCero` da 5 de 5. Lo cambia el aplicador de Entorno; no es SIN VERIFICAR y no está en mi lista.
2. Con carga alta, la base de ID-1 puede no apagarse en 60 s después de sus guiones de inicio. Proponer que `compose.yaml` de ID-1 o `INSTALACION.md` lleven `PGCTLTIMEOUT` (es de Integracion/ID-1: no lo toqué).
3. La corrección del guion vale desde el árbol de trabajo: `id1-i5` no la tiene. Commit y etiqueta, de quien integra.
4. El guion deja `/tmp/pdc1-build.log` y `/tmp/pdc1-probar.log`, que comparten nombre entre corridas, como `/tmp/respuesta.txt` de `probar.sh`.

`docker ps --filter name=guias-`: (vacío)
