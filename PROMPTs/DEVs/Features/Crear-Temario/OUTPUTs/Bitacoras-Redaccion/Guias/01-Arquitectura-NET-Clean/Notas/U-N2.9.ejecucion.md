# U-N2.9 · ejecución (fase 1145, carta 019 §2.2)

**EJ-N2.17 AC: CORRIDO.** `RG/Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/`, con `README.md` y `SALIDA.md`. SDK 10.0.403, `postgis/postgis:18-3.7` (PostgreSQL 18.7), EF Core 10.0.12, Npgsql 10.0.3 (transitivo del proveedor; no se tocó `Directory.Packages.props`). Corrida: 2026-12-09 09:51:54–09:59:18 UTC, sobre una copia de la carpeta. Build 0/0; `dotnet run` rc 0.

**Turnos:** 1003 (SDK, terminado) y 1016 (base, terminado). Antes, 980 (base, terminado sin uso) y 1001 (SDK, cancelado en cola). Volúmenes: ninguno (tmpfs). Del host, sólo `docker run` con turno.

**Lo medido** (código libre: las dos escrituras en las siete; código repetido, 23505 en `IX_Tramos_Codigo`):
- A, DAO sin transacción: a medias (bacheo sí, tramo incompleto).
- B, transacción propagada: nada (ROLLBACK).
- C, EF con un `SaveChangesAsync`: nada. EF manda INSERT y UPDATE en **un solo lote**, en una transacción que abre él («Began… ReadCommitted», «Committed»). Con el fallo, el registro no muestra evento de reversión; la captura muestra la base vacía.
- B-1, el servicio no pasa la transacción (misma conexión): nada. Con Npgsql la transacción es de la conexión. Otros proveedores: SIN VERIFICAR.
- B-2, un DAO abre su conexión: a medias.
- C-1, EF con dos `SaveChangesAsync`: a medias.
- D, procedimiento con un `CALL`: nada.

**Decisiones técnicas que se avisan (para la mesa de escritura):**
1. «Cambio de estado de su tramo» (`ART` §5, EJ-N2.17): el diccionario v1 no da estado al tramo. Se usó el único que nombra: **incompleto → completo** (ponerle código y ruta). El fallo es una regla del diccionario (código único, la base lo hace cumplir). El alta omite a propósito la pregunta por el código repetido.
2. B-1, B-2, C-1 y D exceden las tres variantes del temario: responden las preguntas guía y la fila 3 de T-N2.9.3. D es ILUSTRATIVA; su forma en PostgreSQL ya está corrida.
3. Un proyecto con carpetas por capa y clases propias reducidas; no copia la cadena. El esquema replica a mano `Inicial` + `Bacheos` de EJ-N3.3.
4. El registro de EF usa `SingleLine`, que pega líneas del SQL (`"Superficie"FROM`): está dicho en `SALIDA.md`; no se volvió a correr.

**Para la presidencia:**
- No se sumó a `Ejemplos/Ejemplos.sln` (archivo común).
- Digest de PostGIS: SIN VERIFICAR (del host sólo `docker version`).
- **BLOQUEO resuelto, con aviso:** pares base+SDK con el tope de 2 lotes prioritarios en i9dev se trabaron dos veces: primero 976 (base de U-N1.9) y mi 980, después 976 y 987 (base de U-N2.3), ocupando los dos lugares mientras sus SDK esperaban en cola. Liberé 980. La corrida salió abriendo primero el SDK y uniendo la base a su red, con espera acotada (8 min). Conviene una regla común para los pares.
