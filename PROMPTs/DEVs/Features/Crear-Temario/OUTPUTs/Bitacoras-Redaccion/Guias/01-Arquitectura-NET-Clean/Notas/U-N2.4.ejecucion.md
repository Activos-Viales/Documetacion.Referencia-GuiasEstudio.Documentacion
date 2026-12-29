# U-N2.4 · ejecución (fase 1145, cap. 21)

**EJ-N2.9 · AC · construido y corrido**, `RG/Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla/`, con `SALIDA.md` (pasos 1 a 14) y `README.md`. SDK 10.0.403; `postgis/postgis:18-3.7` (digest SIN VERIFICAR: sólo podía leer `docker version`); EF Core 10.0.12, Npgsql 10.0.3, `dotnet-ef` 10.0.12. Sin paquetes nuevos.

**Turnos** (2026-12-09, UTC): 979 cancelado (corrió sobre una carpeta vacía, abajo); 1002 generar `Bacheos` y `CatalogoYSemilla`, 09:51–09:52; 1017 base, 10:00–10:05, parada por señal propia; 1022 SDK con base, 10:01–10:02; 1025 y 1028, fallas sin `tool restore` y sin build (descartadas); 1029 fallas, 10:04; 1030 `psql`, 10:05. Cómputo real, unos 10 min. Sin volúmenes (`--tmpfs`).

**Qué es.** Copia de EJ-N2.7 completo + `Bacheo`/`EstadoDeBacheo`/`BacheoConfiguration` de EJ-N2.14 (sin cambios) + `Catalogos/` (tablas `Superficies`, `EstadosDeBacheo`, `TiposDeActivo`, con `HasData` desde los enum) + `Semilla/RedDeEjemplo.cs` (CDE §3.1: 2 zonas, 3 rutas, 2 tramos con Guid fijo) + migraciones `Bacheos` y `CatalogoYSemilla`, generadas y sin editar. 70 pruebas sin base, 81 con base.

**Medido.** Aplicar dos veces no duplica nada (`dotnet ef`, `MigrateAsync` y el script idempotente con `psql`). Estado 9 → 23503 (`FK_Bacheos_EstadosDeBacheo_Estado`). Superficie 9 → 23514: la CK salta antes que la FK nueva. Cambiar `Detectado = 1` por 3 → `DeleteData` + `InsertData`; con un bacheo en 1, **23001** (RESTRICT, no 23503) y la migración queda Pending. Cambiar una descripción → un `UpdateData`, con el aviso «may result in the loss of data». El script idempotente trae 20 `INSERT INTO`, cada uno dentro de un `IF NOT EXISTS` sobre el historial; los `INSERT` no llevan `ON CONFLICT`.

**Decisiones técnicas que se avisan:**
1. Copia de EJ-N2.7 completo, no de EJ-N3.3: la API es del cap. 25.
2. El catálogo como tabla con código entero y FK, como dice CDE §5.2 («sus códigos son los que guardan los ejemplos»). La fila 10 del anexo (EJ-N2.15) guarda el estado como texto y remite a T-N2.4.2: sirve de contraste.
3. FK también en la superficie; la CK de `Inicial` queda. CDE §4.4 («la base no restringe» el estado) queda atrasado para EJ-N2.9.
4. Las pruebas heredadas de EJ-N2.7 dejan de sembrar zonas y rutas, y el alta usa `RN99980010`: la semilla choca con los datos de prueba.

**Para la presidencia:**
- No toqué `Ejemplos/Ejemplos.sln` ni la tabla de `Ejemplos/README.md`, que son comunes: faltan 10 proyectos y una fila de EJ-N2.9.
- El scratchpad es compartido entre ejecutores. Mi primera copia fue a `scratchpad/rg/`, que ya usaba otro ejecutor (EJ-N2.10), y la carpeta EJ-N2.9 de ahí era de root y estaba vacía (turno 979). También escribí `g1.sh`, `g2.sh`, `c2.sh`, `c3.sh`, `g.sh` y `overlay/` en la raíz del scratchpad. Los moví o borré; no sé si pisé otros con ese nombre. Después, `scratchpad/un24/`.
- Del host, sólo `docker run` con turno; la base se paró sola, por una señal en un archivo propio.
