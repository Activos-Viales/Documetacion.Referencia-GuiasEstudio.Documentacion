Método: revisor de costura, grupo ENT-a (carta 039 §2.2; despacho 1328), sin cómputo · Fecha: 2026-12-09 · U-N6.1 a U-N6.5

# Costura ENT-a · revisión

**Veredicto: CONFORME.** Cada pendiente está hecho o tiene su motivo. Corregí cinco cosas de forma. Ocho filas de U-N6.5 pasan a la presidencia.

## Lo comprobado
- **Los pendientes** (sección 1148 de `Pendientes-Presidencia-ENT.md` y las `U-N6.{1..5}.aplicacion.md`) coinciden fila por fila con la nota del ejecutor. U-N6.1 a U-N6.3 los cerró la 1143 (`Cierre-1143.md`).
- **U-N6.4 H4:** el turno 1460 de `infra.turno` dice `terminado`, de 20:42:47 a 20:48:39. En la §7 de EJ-N6.10, la corrida B sale toda `CACHED`. En la C, los pasos 2 a 9 salen `CACHED` y se rehacen el 10, el 11 y el `COPY --from`. El tramo de T-N6.4.1 es igual a la salida.
- **U-N6.5 H5:** el `permisos-antes.txt` pegado en `EJ-N6.12/SALIDA.md` §5, paso 1, tiene 40 líneas. Un `diff` contra el archivo de la corrida de las 10:37 no da diferencias.
- **El motivo de las ocho filas que no se hicieron** (H1, H2, H4, H5b, H6, H7, H9 y H10) vale: sus salidas van en `RG/Integracion/`, que es sólo de INT (carta 039 §1), y el despacho no las trae. El texto las deja SIN VERIFICAR (L364 y L473) o las acota (H7).
- **Las remisiones:** existen las 24 anclas `#u-n6-*` y `#t-n6-*`, y cada `T-N6.x.y` y `EJ-N6.x` citado.
- **El código copiado** coincide con `RG/` en la revisión `95c5fdd`: los 4 archivos de EJ-N6.10 en U-N6.4 y los 9 de ID-1 en U-N6.5. En `HEAD` difieren 2 de EJ-N6.10 y 7 de ID-1, porque ID-1 cambió esos archivos después (`73400dc`; I1 a I4).
- **En la carpeta `Entorno/` de `RG/` no queda nada de la bitácora** después de la corrección 5. No queda ningún contenedor `guias-ent-*` ni ninguna imagen `guias-ent-a-cache`.

## Lo corregido (con Edit, en esas líneas)
1. U-N6.3, L192: «una regla propia para `.slnx` queda pendiente de una corrida» pasa a «el repositorio de guías no le suma una regla propia». Así lo decidió la 1143 (§6), y en `RG/.gitattributes` no hay regla para `.slnx`.
2. U-N6.5, Estado (L23): I4 ya no figura A CONSTRUIR; está construida, con la etiqueta `id1-i4` (`987e043`). I5 sigue A CONSTRUIR, porque no hay etiqueta `id1-i5`.
3. U-N6.5, Dónde (L27): se agrega la revisión `95c5fdd`, la de las transcripciones.
4. U-N6.4, Dónde (L24): los Dockerfiles y los `.dockerignore` se transcriben como están en `95c5fdd`, y se dice qué les sumó `73400dc`.
5. `RG/…/EJ-N6.10/SALIDA.md` §7: salen «turno 1460 (perfil prioritario)» y «fase 1328», que son de la bitácora. Así queda como la §7 de EJ-N6.6; el turno está en la nota del ejecutor.

## Para la presidencia
- Las filas H1, H2, H4, H5b, H6, H7, H9 y H10 de U-N6.5 van sobre ID-1, después de la 1157 y la 1158. Si H9 o H10 cambian `INSTALACION.md` o `20-cuentas.sh` en `HEAD`, U-N6.5 transcribe `95c5fdd`: hay que decidir qué revisión se cita.
- El `README.md` de ID-1 todavía dice «A CONSTRUIR: … la identidad (I4)». Es de la 1157.
- T-N6.5.1 (35.747) va a la cohesión. T-N6.4.1 mide 27.782.
