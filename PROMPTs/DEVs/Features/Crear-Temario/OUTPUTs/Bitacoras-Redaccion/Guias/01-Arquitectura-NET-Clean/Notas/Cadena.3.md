# Cadena, eslabón 3 (retrabajo de la 1202, carta 021): EJ-N2.14 y EJ-N2.15

**Hecho** (sin commit; SDK 10.0.403; PostGIS `18-3.7`, digest `d15ce495…3f21269`; turnos 933 base y 934 SDK, 05:14–05:16 UTC; 931/932, corrida anterior con CS1705):
- `EJ-N2.14-Seguimiento-Y-Relaciones/` = copia de EJ-N2.7 primera parte (`EJ-N2.7.` → `EJ-N2.14.` sólo en `.csproj` y `.slnx`) + `Bacheo` y `EstadoDeBacheo` en Domain, `BacheoConfiguration` y `DbSet<Bacheo>` en el mismo `TramosDbContext` (sin herencia ni proyecto aparte). El Demo pasó a pruebas: `tests/…Infrastructure.Tests/Seguimiento/` (8 `[Category("Base")]` con `ConnectionStrings__TramosPruebas`; sin la variable, `Assert.Ignore`) y 2 sin base (Singleton/Scoped). 63/63 (33, 6, 22, 2); sin base, 55. Con el panel y las validaciones (carta 024, turno 967): 74/74 (42, 8, 22, 2); sin base, 66. Falla provocada: sin la variable, 8 `Skipped`. Respaldo del viejo: `f741df5`.
- `EJ-N2.15-Anexo-Mapeos/`: sin `.config/` (usa el manifiesto de la raíz), `Relational` directo, `tests/` nuevo (13: migración presente y `HasPendingModelChanges` falso), «P-11» fuera del código. Las 13 filas, la falla TPT/TPC y las dos combinaciones dan lo mismo que antes; la cita de EF 11, reabierta hoy.
- H10: 12 proyectos más en `Ejemplos.sln` (build 0/0; 161 pruebas) y 2 filas en el catálogo. H11: barrido de las dos carpetas, limpio. SALIDA recapturadas enteras, con la orden como la correría el lector.

**Para el eslabón 4 (segunda parte de EJ-N2.7):**
- Infrastructure de EJ-N2.14 sigue sin proveedor: Npgsql 10.0.3 y Relational 10.0.12 están sólo en `EJ-N2.14.Tramos.Infrastructure.Tests`. Cuando EJ-N2.7 sume Npgsql a Infrastructure, EJ-N2.14 no lo hereda: es copia de la primera parte.
- **Medido:** un proyecto que recibe Npgsql por referencia de proyecto, con `Design` en `PrivateAssets="all"`, resuelve EF Core 10.0.4 y no compila (CS1705). Quien use Npgsql referencia `Relational` directo.
- Nombres medidos: tabla `Bacheos`, FK `FK_Bacheos_Tramos_TramoId` (RESTRICT, 23001), índice `IX_Bacheos_TramoId`; `RutaCodigo` queda completo por `TramoRepository`.

**Decisiones técnicas que se avisan:**
1. El recorrido del Demo pasó a pruebas con aserciones (estados, comandos SQL, 23001): sin proyecto extra, un proyecto por capa.
2. El proveedor va sólo en las pruebas de Infrastructure; la primera migración sigue siendo de U-N2.3. EJ-N2.14 usa `EnsureCreated`.
3. Sin la variable, las pruebas con base se ignoran (no fallan), para que `dotnet test Ejemplos.sln` corra sin base.
4. EJ-N2.15 suma `tests/` (hallazgo 10): no corre la base, compara modelo y migración.

**Para la presidencia:**
- EJ-N3.3 no puede copiar EJ-N2.14 y tener la migración: o copia EJ-N2.7 completo y suma el bacheo, o la segunda parte llega también a EJ-N2.14. Sigue abierto (Cadena.2).
- Del host, sólo `docker run` con turno y `docker version`; sin volúmenes; corrida sobre una copia de `RG/`.
