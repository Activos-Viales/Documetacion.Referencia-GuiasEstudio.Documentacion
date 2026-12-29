# ID-2C.004 — `id2c-i5` (HC-9): no se construyó

Fase 1158 · constructor de C para `i5` · 2026-12-09

## Estado: A CONSTRUIR

- **La hora:** `date` dio 2026-12-09 22:33:52 -03.
- **La ventana en la base:** `infra-db.sh -c "select id, fin_plan, estado from infra.tarea_fase where id=1158"` (sólo lectura) dio `fin_plan` 2026-12-09 22:10:00-03, `en_curso`. La ventana había cerrado 23 min antes, y el encargo pedía 75 min por delante.
- **`i4`:** no se construyó (`ID-2C.003.ejecucion.md`, «Estado: A CONSTRUIR»; fila de `id2c-i4` en `Errata-2-1-3.md` §2). Según `ID-2.alcance.md` §3, `i5` va después de `i4`.
- No se cumple ninguna de las dos condiciones. No amplié el tope ni pedí turno. No corrí ningún contenedor, ni siquiera una sonda.

## Lo que dejé

- Una fila en `Bitacoras/Integracion-2/Errata-2-1-3.md` §2, a continuación de la de `i4`: `id2c-i5` (spec 004, HC-9) queda A CONSTRUIR en C y no se etiqueta, con las dos causas.
- Nada en `RG/`: ni `specs/004-…`, ni `SALIDA.md`, ni etiqueta.

## Al terminar

`docker ps -a --filter name=guias-id2`: 0. `docker volume ls --filter name=guias-id2`: 0. El repo de trabajo `scratchpad/id2c-1158/` no existe (`ls`: «No existe el fichero o el directorio»). No quedó nada encendido.
