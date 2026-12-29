# Revisión de los ejemplos · G1-EF (2.2) · rev-ejemplos

2026-12-17, 06:15 a 06:25. Revisión c0919ba (archivos de la ampliación: `git diff --name-only 5ae745b c0919ba`). Copia con `git archive` en el scratchpad, borrada al terminar. Base `postgis/postgis:18-3.7` en el turno 2154 (activo antes de cada arranque; sigue activo, no lo cerré); SDK `mcr.microsoft.com/dotnet/sdk:10.0.403` con `correr-con-turno.sh` (turnos 2155 a 2161, todos «terminado»). Una base por ejemplo, parada entre uno y otro. Al final, `docker ps --filter name=ej-n2-rev` vacío.

## Veredicto

**CONFORME CON OBSERVACIONES.** P0: 0 · P1: 0 · P2: 4. Los tres ejemplos corren y dan lo que dice su SALIDA.md. Las fallas que provoqué dieron rojo donde el texto dice que lo dan.

## Las corridas

**EJ-N2.17** (sin proyecto de pruebas).
- `dotnet build`: 0 avisos y 0 errores.
- `-- A B C B-1 B-2 C-1 D`: rc 0. Su salida es igual a la «Salida completa» (SALIDA.md L63-L229): `diff` vacío después de normalizar los ms.
- `-- D-EF D-EF-1 INY Q F-1 F-2 P-OUT`: rc 0, con 9 «Comprobación: bien». Es igual al bloque de L261-L365, salvo el recorte que el propio bloque declara (D-EF-1 con el código libre).
- Leí el código:
  - `SqlPropioConEf.cs` L48-L70: `BeginTransactionAsync` va antes de `SaveChangesAsync` y del `CALL` por `ExecuteSqlAsync` interpolado.
  - L127 y L147, L161, L203: `FromSql`, `SqlQuery` y `CALL` interpolados.
  - L100-L114: la siembra lleva `$1`.
  - La única concatenación con `+` es la de INY (L136).
  - `ContrasteDbContext.cs` L56-L62: `HasNoKey`, `ToTable(…, ExcludeFromMigrations)` y `HasDbFunction(...).HasName("area_bacheada_m2")`.
- **Rojo provocado en la copia:** D-EF sin transacción (L37) y `max` en lugar de `sum` en `esquema.sql` L83. Dio «Comprobaciones en rojo: 3» (D-EF con el código repetido, Q y F-2) y rc 1.

**EJ-N2.15.**
- `dotnet tool restore` y `dotnet build`: 0 avisos.
- `dotnet test`: 17 de 17.
- `dbcontext list`: 15 contextos de fila y 3 de falla.
- `-- filas`: rc 0, sin FALLA. Las filas 14 y 15 son iguales a SALIDA.md L1939-L2080 y las filas 1 a 13 a L206-L999 (con los GUID y los ms normalizados).
- `-- falla-tpt`: rc 0.
- **Rojos provocados:**
  - Fila 15 con `HasName("area_bacheada")`: 1 de 17 en rojo, como el paso 27.
  - Fila 14 sin `ExcludeFromMigrations`: **17 de 17 en verde**, como el paso 25 (ver P2-1).

**EJ-N2.19** (los ocho pasos, sobre el estado publicado).
- Paso 1: `psql` y `base-existente.sql`.
- Paso 3: los dos cambios por `dotnet run -- sql`.
- Paso 5: `database update` termina con `42P07: relation "rutas" already exists` y rc 1.
- Paso 6: el script hasta `LineaBase`, recortado con el `awk` de SALIDA.md (7 líneas) y aplicado. `migrations list` deja pendiente sólo `SumaFechaDeRelevamiento`.
- Paso 7: `database update` la aplica. `has-pending-model-changes` dice que no hay cambios. El programa lista los tres tramos.
- Paso 8d: `tramos_nueva_2` aplica las dos migraciones. El `pg_dump -s` da 170 contra 170 líneas y el `diff` queda vacío. Un `CALL registrar_tramo(…,'pavimento')` choca con `ck_tramos_superficie`.
- **Rojo (8b):** `LineaBase` sin las líneas L61-L83 (la reposición), sobre `tramos_nueva`, da 170 contra 132 líneas. Faltan exactamente la función, el procedimiento, el `CHECK` y la vista.
- **Scaffold (pasos 2 y 3a):** lo regeneré en una copia y lo comparé con `Datos/`, sin contar los fines de línea. `Ruta.cs` y `TramosPorRutum.cs` son idénticos. `Tramo.cs` difiere sólo en lo que el README declara a mano: `[Column]` y `[StringLength(200)]` de `Observaciones` y `FechaRelevamiento`. `TramosContext.cs` difiere sólo en la configuración de `observaciones` que el paso 3b no regeneró.

**Incidentes míos, que no cuentan como reintento:** la primera corrida de EJ-N2.17 escribió la salida fuera del volumen; el scaffold necesitó una vuelta más (`NETSDK1004`, el mismo intento que registra la SALIDA.md de EJ-N2.19).

## README y versiones

- Las versiones coinciden con `Directory.Packages.props` en c0919ba: EF Core, Relational y Design 10.0.12; Npgsql.EntityFrameworkCore.PostgreSQL (y NTS) 10.0.3. `dotnet-ef` es la 10.0.12 del manifiesto (`dotnet ef --version` dio 10.0.12) y el SDK, el 10.0.403 de `global.json`.
- Las imágenes llevan etiqueta fija en los tres ejemplos.
- La ampliación no suma paquetes y no hay `bin/` ni `obj/` en el árbol.
- El README de EJ-N2.19 L24 explica cómo repetir los pasos desde una copia con el estado inicial.

## Hallazgos

**P2-1 · EJ-N2.15: el README promete una garantía que la prueba no da.**
- Evidencia: `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/README.md` L11 dice que la prueba comprueba «ninguna tabla para una entidad sin clave». `FilasYMigracionesTests.cs` L49-L50 dice «Falla si … crea una tabla para una entidad sin clave».
- Medido hoy: quité `ExcludeFromMigrations` de `Fila14EntidadSinClave.cs` L47 y las pruebas dieron `Passed! - Failed: 0, Passed: 17`. La prueba lee la migración ya escrita, no el modelo.
- La guía (`Arquitectura-NET-Clean-2-Persistencia-EF-Core.md` L3352) y SALIDA.md (paso 25) declaran el límite; el README no lo dice.
- Por R2, un modelo malo pasa esta compuerta.
- Dirección: decir el límite en el README, o sumar una aserción sobre el modelo. Por ejemplo, que toda entidad sin clave con tabla tenga `IsTableExcludedFromMigrations()`, con su corrida en rojo.

**P2-2 · EJ-N2.17: hay nueve comprobaciones, no ocho, y una no discrimina.**
- Evidencia: SALIDA.md L247 dice «Comprobaciones en rojo: 8 (las ocho, una vez cada una)». El programa emite 9 comprobaciones; las conté en la corrida de hoy.
- La de D-EF con el código libre (`SqlPropioConEf.cs` L95-L96) no se pone en rojo con ninguno de los cambios listados. Sin la transacción sigue en verde, comprobado en mi rojo.
- Dirección: corregir el número y decir que ese caso es de control, sin poder para separar D-EF de D-EF-1.

**P2-3 · EJ-N2.17: el título del bloque de salida no dice lo que muestra.**
- Evidencia: SALIDA.md L261 lo titula «Salida (D-EF-1 con el código libre, recortada)». En realidad es la corrida entera de las siete variantes nuevas, y lo recortado es justamente D-EF-1 con el código libre (la línea «(…) lo mismo que D-EF…»).
- Dirección: titularlo «Salida de las siete variantes (recortada: D-EF-1 con el código libre)».

**P2-4 · La guía cita como «antes de la reposición» un paso que es posterior.**
- Evidencia: `Arquitectura-NET-Clean-2-Persistencia-EF-Core.md` L5130 dice «los dos dieron verde en EJ-N2.19 antes de la reposición (pasos 6 y 8d, `SALIDA.md:L710`-`L716` y `L936`-`L942`)».
- En SALIDA.md, L936-L942 son el paso 8d, que corre después de la reposición del 8c (L868). Las dos órdenes de antes de la reposición están en L710 y L714.
- Dirección: citar L710-L718 para «antes», y el 8d como «y otra vez después».

## Lo que no se revisó

Quedó fuera la cohesión de texto. Sí comprobé las citas a los ejemplos en T-N2.7.6 (L3310 y L3344-L3352) y en T-N2.8.5 (L5114, L5130 y L5155): son correctas, salvo la de P2-4. No corrí EF Core 10.0.16.
