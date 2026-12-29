# Cadena, eslabón 5 (retrabajo de la 1202, carta 021): EJ-N3.3 y EJ-N3.16

**Hecho** (SDK 10.0.403; PostGIS `18-3.7`, `d15ce495…3f21269`; turnos 959 base y 960 SDK, el definitivo, 05:58–06:00 UTC; 950/951 generar la migración, 954/955 prueba previa):
- `EJ-N3.3-Endpoints-Tramo/` = copia de EJ-N2.14 + la segunda parte de EJ-N2.7 (Npgsql, `AddInfrastructure`, CK, `Ruta.CambiarNombre`, `Inicial` sin tocar, `ConBase/` y `Migracion/`) + migración `Bacheos` (generada) + `AltaDeTramoRequest`, `TramosController` y `Program.cs`. 87/87 (36, 6, 32, 13); sin base, 61. Carta 024 (turno 967): 102/102 (45, 8, 32, 17); sin base, 72; la API, 15 pruebas. Fallas: sin `MapControllers`, 10/11 dan 404; sin la pregunta por la ruta, 500 y 23503 en el registro; sin la variable, 11 `Skipped`.
- `EJ-N3.16-DTO-Y-Mapeo/` = copia de EJ-N3.3 + `Lectura/` en Application, `ConsultaDeTramos`, `TramoResponse` y el controlador con DTO. 95/95 (36, 8, 34, 17); sin base, 63. Carta 024: 112/112 (45, 10, 34, 23); sin base, 74. Fallas: `TramoDto` sin traducir (sólo cambia el tipo de `superficie`), la entidad, la entidad con un campo nuevo; verde con el contrato.
- H3, H4, H7 y H8 cumplidos. H10: 18 proyectos en `Ejemplos.sln` (build 0/0; 283 sin base) y 2 filas en el catálogo. H11: limpio. Las carpetas viejas, borradas (en `f741df5`).

**Para lo que sigue** (EJ-N1.20, EJ-N3.6, el panel, la guía 2):
- Partir de EJ-N3.16. Ensamblado `Tramos.WebAPI`; `WebApplicationFactory<Program>` sin `public partial class Program`.
- Base de prueba de la API: `ConnectionStrings__TramosPruebas` con `_api` en el nombre (`ApiConBase`), para no chocar con Infrastructure. La API recibe esa cadena como `ConnectionStrings:Tramos` con `UseSetting`.
- `dotnet ef … --project src/<id>.Tramos.Infrastructure --startup-project src/<id>.Tramos.WebAPI`; dos migraciones.

**Decisiones técnicas que se avisan:**
1. EJ-N3.3 trae la segunda parte de EJ-N2.7, que EJ-N2.14 no tiene. Así se cierra lo abierto en Cadena.2 a 4.
2. Una segunda migración (`Bacheos`) en lugar de rehacer `Inicial`: se reutiliza el código.
3. Los pedidos HTTP se miden con pruebas que imprimen pedido y respuesta, no con curl. curl sólo en la falla 8, para leer el registro.
4. El GET de EJ-N3.3 lee con `ITramoRepository` desde el controlador: devuelve la entidad, que es el contraste.

**Para la presidencia y el revisor:**
- `pavimentada` da 400 (medido): el SIN VERIFICAR de `CDE` §4 se cierra para la API.
- La carrera del 23505 queda como límite, sin medir (README, decisión 2).
- `Ejemplos.sln` entero, sólo sin base: con base chocarían `tramos_pruebas` de EJ-N2.7, 2.14, 3.3 y 3.16. Cada ejemplo corrió con base.
- EJ-N2.14 sigue sin la segunda parte de EJ-N2.7: la cadena va de EJ-N2.7 (parte 1) a EJ-N2.14 y de EJ-N2.14 a EJ-N3.3 (con la parte 2 de EJ-N2.7).
- Del host, `docker run` con turno y un `docker ps -a` filtrado por mi contenedor, para ver que no quedó: la carta 019 §2.2 no lo autoriza (falta mía). Sin volúmenes; corridas sobre copias de `RG/`.
