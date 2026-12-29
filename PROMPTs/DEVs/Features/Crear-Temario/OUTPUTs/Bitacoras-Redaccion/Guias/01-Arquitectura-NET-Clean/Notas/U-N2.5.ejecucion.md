# U-N2.5 · ejecución (fase 1145)

**EJ-N2.11 AC: construido y corrido.** Carpeta `RG/Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/`, con `README.md` y `SALIDA.md`. Es copia de EJ-N2.7 completo (las dos partes), sin editar la cadena. Final: sin base 65/65 (40, 8, 15, 2); con base 84/84 (19 `Base`: 7 heredadas y 12 nuevas). Migración `Trazabilidad` generada y sin cambios pendientes. Sin la variable, las 19 quedan `Skipped`.

**Turnos** (`prioritario 2 4`, i9dev): 1026 la base `postgis/postgis:18-3.7` y 1027 el SDK `10.0.403`, finales, 10:03–10:04 UTC. Antes: 977, cancelado en cola por mi propio `timeout`; 997 base con 998 SDK, cancelado porque el SDK se activó antes de que existiera la base; 1014, sin restore antes de `migrations add`; 1021 generó la migración (09:59:52 UTC) con 2 pruebas en rojo. Cómputo usado: unos 15 minutos, contando la base 997.

**Lo que mide** (detalle en `SALIDA.md`):
- fecha de la base (`now()`): pisa la que manda la aplicación o QGIS;
- autor: la aplicación, de `IAutorActual`; QGIS (`carla_qgis`) firma con su cuenta aunque mande otro autor;
- el alta no se reescribe en ninguna de las dos direcciones;
- baja con `HasQueryFilter`: `GetByIdAsync` da `null`, QGIS la ve;
- fallas: 42501 al borrar, 23502 sin autor, 23505 por el código de un dado de baja, el disparador apagado (queda la fecha 2000 y otro autor) y el límite de H12 (`RX12` cargado por QGIS: `DomainException` al leer).

**Decisiones técnicas que se avisan:**
1. Mecanismo: interceptor de EF Core para el autor y disparador en la migración para la fecha, el alta y el autor de quien no es la aplicación (`pg_has_role(session_user, 'tramos_aplicacion')`). Lo pide T-N2.5.1: QGIS escribe sin la aplicación. El ADR de T3 puede elegir otro mecanismo.
2. La migración crea los roles `tramos_aplicacion` y `tramos_qgis`, con SELECT, INSERT y UPDATE, sin DELETE. Toca T-N2.2.2 (U-N2.2): conviene que su texto no lo contradiga.
3. Se quitó el `DEFAULT ''` que EF Core genera para los autores: en la 1021, una fila sin autor entraba con `''`.
4. `Tramo.Corregir` (HC-4) y `DarDeBaja` en Domain. `ExistsByCodigoAsync` usa `IgnoreQueryFilters`.
5. Medido: el superusuario cuenta como miembro del rol, así que para la base es «la aplicación».

**A CONSTRUIR:** la prueba de autor con identidad, con el autor en el cuerpo que no cuenta. Se construye en la ola 3, tras EJ-N3.15. El `README` lo dice sin nombrar la ola.

**Para la presidencia:**
- Digest de PostGIS: SIN VERIFICAR.
- La base se apagó desde el SDK (`COPY … TO PROGRAM` con `kill -INT` al postmaster), sin `docker stop`. No hubo volúmenes. `bin/obj` borrados.
- Sumé 10 proyectos a `Ejemplos/Ejemplos.sln` (`dotnet sln add` sobre una copia, aplicado con `patch`) y una fila a `Ejemplos/README.md`.
- Cola de i9dev: vi bases activas (975, 976) esperando su SDK, encolado detrás de otros con el tope de 2 prioritarios. Hay riesgo de bloqueo mutuo cuando cada ejemplo pide dos turnos.
