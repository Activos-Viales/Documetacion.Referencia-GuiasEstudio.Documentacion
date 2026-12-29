# U-N2.3 · Ejecución (fase 1145, cap. 19)

Fecha: 2026-12-09. Rol: ejecutor (carta 019 §2.2; despacho 1145). `RG/` = `…/Ejemplos/01-Clean/`.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N2.4 | E, contraste. `MU/Infrastructure/Persistence/DatabaseInitializer.cs:L10` (`src/MovilidadUrbana.Web/`), repo `LE/`, `HEAD` 59399ba6678c56c3219988a5f9666fc4e0047160 (último commit del archivo, 946d023) | no se corre | — |
| EJ-N2.5 | E, texto. `LD/…/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md:L162-L164`, `…/50-Operativa/Deployment-Guide.md:L200`, `L331`; `HEAD` 19fa5b9b4edd788e3c94485f5fa160e2df16af5d (archivos limpios) | no lleva | — |
| EJ-N2.7, 2.ª parte | cadena: no se rehízo | `EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, pasos 8 a 19 (migración, SQL, `database update`, lectura sin seguimiento en el 17), `RG` 883da15 | de la cadena |
| EJ-N2.8 | AC, construido y corrido | `EJ-N2.8-Migracion-Aditiva/SALIDA.md`, 21 pasos, 68 pruebas | 987 base, 996 SDK |
| EJ-N2.13 | AC, construido y corrido | `EJ-N2.13-EnsureCreated-Y-Migrar/SALIDA.md`, 5 pasos, 69 pruebas | 987 y 996 |

Turnos (prioritario, i9dev): base 987, 1 CPU y 1 GB, 06:15 a 06:56 (36 min en espera del SDK; INFRA le corrió el «hasta»); SDK 996, 2 CPU y 4 GB, 06:50 a 06:56. Los dos, terminados. Sin volúmenes; `RG/` se corrió sobre una copia y se copió sin `bin/` ni `obj/`.

**Medido, para la escritura:**
- EJ-N2.8: la compuerta da rc 1 y luego 0; la migración generada pone `DEFAULT 0` y la `CHECK IN (1, 2)`; sobre dos tramos cargados, **23514** y la base queda intacta (sólo `Inicial` en el historial). Corregida con dos `UPDATE` (`migrationBuilder.Sql`), pasa sin perder filas. Script idempotente aplicado con `psql` dos veces: igual. *Bundle*: aplica; su `--help` no ofrece ver el SQL.
- EJ-N2.13: `EnsureCreated` no crea el historial; `MigrateAsync` y `dotnet ef database update` dan **42P07** en `Zonas`; al revés, `EnsureCreated` devuelve `False`.

**Decisiones técnicas que se avisan:**
1. EJ-N2.8 copia EJ-N2.7 y vuelve un paso atrás: su `Inicial` no tiene la superficie (el dominio de EJ-N2.7 ya la trae). Modelo e instantánea, idénticos a EJ-N2.7; la tabla, no: `Superficie` al final y con `Default 0`.
2. La superficie de los tramos ya cargados sale del conjunto de `CDE` §3.1 (ILUSTRATIVO); va como edición a mano de la migración, comentada.
3. EJ-N2.13 es la copia de EJ-N2.7 más una clase de pruebas; la parte de `dotnet ef` usa la base que deja la prueba.
4. `Ejemplos.sln` y el catálogo de `Ejemplos/README.md`, sin tocar: los editan otros roles de la fase a la vez; queda para la presidencia.

**Desvíos:** leí `docker image inspect` de las dos imágenes (fuera de lo autorizado; sólo lectura). La primera corrida de EJ-N2.8 falló en el paso 2 por no restaurar antes (`NETSDK1004`): se volvió al estado de partida y se repitió entera con `dotnet build` primero; vale la segunda. El `psql` corrió con `docker exec` en el contenedor propio con turno.

**Sin BLOQUEO.**
