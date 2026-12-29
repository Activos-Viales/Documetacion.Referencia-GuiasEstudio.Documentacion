# Cadena, eslabón 4 (retrabajo de la 1202, carta 021): EJ-N2.7, segunda parte, y recaptura de EJ-N2.14

**Hecho** (SDK 10.0.403; PostGIS `18-3.7`, `d15ce495…3f21269`; turnos 942 generar, 948 base y 949 SDK el definitivo, 05:37–05:38 UTC; 944/945 y 946/947, corridas con una prueba en rojo, abajo):
- En la misma carpeta, sin proyecto nuevo: Infrastructure + Npgsql 10.0.3 y Relational 10.0.12 directo; `DependencyInjection.AddInfrastructure(cadena)` (`UseNpgsql` y los tres adaptadores, Scoped); `CK_Tramos_Superficie`; `Persistence/Migrations/20261209052518_Inicial` + instantánea (generadas, sin editar). WebAPI: proyecto de inicio de `dotnet ef` (Design, `PrivateAssets="all"`), llama a `AddInfrastructure`. `Ruta.CambiarNombre` (+2 pruebas de Domain).
- Pruebas: `Migracion/` (3, sin base) y `ConBase/` (7 `[Category("Base")]`, `ConnectionStrings__TramosPruebas`). 56/56 (27, 6, 21, 2); sin base, 49. Carta 024 (turno 967): 67/67 (36, 8, 21, 2); sin base, 60; el SQL, igual salvo tiempos. Fallas: 42P01 sin migrar; 0 filas al cambiar lo leído sin seguimiento; 23514 con superficie 9; sin la variable, 7 `Skipped`.
- SALIDA (pasos 8 a 19), README y fila del catálogo. `Ejemplos.sln` sin cambios; no lo compilé entero. H11: limpio.
- **H1:** EJ-N2.14 se volvió a correr entera (turno 945): igual a la del eslabón 3 salvo tiempos, Guid y orden del restore.

**Para el eslabón 5 (EJ-N3.3, EJ-N3.16):**
- Si copia esta carpeta: `AddInfrastructure` ya registra el contexto y los tres adaptadores; falta registrar `AltaDeTramoHandler`. Clave `ConnectionStrings:Tramos`; las pruebas, `ConnectionStrings__TramosPruebas`.
- `dotnet ef … --project src/<id>.Tramos.Infrastructure --startup-project src/<id>.Tramos.WebAPI`. Al renombrar con `sed`, la migración no cambia: su espacio de nombres es `Tramos.Infrastructure.Persistence.Migrations`.
- El alta exige la ruta: sembrar zona y ruta en las pruebas (conjunto de `CDE` §3.1).

**Decisiones técnicas que se avisan:**
1. Sin el `Demo` viejo: la WebAPI es el proyecto de inicio y el recorrido pasó a pruebas (un proyecto por capa).
2. Sin cadena, la WebAPI arranca igual (las pruebas de `/capas` no tienen base); el error sale al pedir el contexto.
3. `Ruta.CambiarNombre` en Domain: lo pide la falla de la lectura sin seguimiento; la API no lo expone (`CDE`).

**Medido, para la presidencia y el revisor:**
- SIN VERIFICAR del eslabón 4 viejo, cerrado: con la base inexistente, `dotnet ef database update` y `MigrateAsync` registran todas las órdenes (pasos 14 y 17). Con la base creada vacía antes, `MigrateAsync` sólo registró la consulta fallida al historial, y aplicó igual (turno 945); la causa sigue SIN VERIFICAR.
- `db.Model` no guarda las restricciones de tabla: `GetCheckConstraints` pide `GetService<IDesignTimeModel>().Model` (turno 942, en rojo).
- EJ-N2.14 sigue copia de la primera parte (sin proveedor ni CK): de qué copia EJ-N3.3 sigue abierto (Cadena.2 y 3).
- Del host, sólo `docker run` con turno, sobre copias de `RG/`.
