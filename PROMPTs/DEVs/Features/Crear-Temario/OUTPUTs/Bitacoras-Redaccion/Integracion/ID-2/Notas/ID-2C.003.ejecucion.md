# ID-2C.003 — `id2c-i4` (HC-7, HC-8): no se construyó

Fase 1158 · constructor de C para `i4` · 2026-12-09

## Estado: A CONSTRUIR

- **La hora:** `date` dio mié 09/12/2026 22:33:00 -03.
- **La ventana en la base:** `infra-db.sh -c "select id, fin_plan, estado from infra.tarea_fase where id=1158"` (sólo lectura) dio `fin_plan` 2026-12-09 22:10:00-03, `en_curso`. La ventana ya había cerrado 23 min antes: no quedaban los 75 min que pide el encargo.
- **`i3`:** sí se construyó (cerró a las 22:30, `ID-2C.002.ejecucion.md`, «Al terminar» y «Para la presidencia»). La causa es sólo la hora.
- **La regla de `ID-2.alcance.md` §3** (decisión 1 del despacho) tampoco se cumplía: `i4` empezaba sólo si, al etiquetar `i3`, la hora más el reloj de `i3` no pasaba de las 21:25.
- No amplié el tope ni pedí turno. No corrí ningún contenedor, ni una sonda.

## Lo que dejé

- Una fila en `Bitacoras/Integracion-2/Errata-2-1-3.md` §2: `id2c-i4` queda A CONSTRUIR en C y no se etiqueta. La fila general de `ART` §7 ya lo preveía como condición; la nueva lo deja como hecho, con la hora y la ventana medidas.
- Nada en `RG/`: ni `specs/003-…`, ni `SALIDA.md`, ni etiqueta.
- `i5` (HC-9) no es de este encargo. Por la misma regla (empieza después de `i4`), tampoco entra.

## Al terminar

`docker ps -a --filter name=guias-id2`: 0. `docker volume ls --filter name=guias-id2`: 0. El repo de trabajo `scratchpad/id2c-1158/` ya no existe: lo borró el constructor de `i3`. No quedó nada encendido.
