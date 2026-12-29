Método: constructor del incremento (despacho 1157, rol 3; V-OPS), fase 1157
Fecha-hora: 2026-12-09T21:20-03:00
Quién: constructor de I5 y PdC-1

# ID-1 · I5 · ejecución

**Estado: BLOQUEO de cómputo. Compila (0/0) y pasan las pruebas sin base (Domain 57, Application 31, Infrastructure 13). El sistema desde cero, la aceptación y PdC-1 NO corrieron.** Salida parcial: `RG/Integracion/ID-1-…/SALIDA-I5.md`. Parte de `id1-i4`.

| Turno | Qué | Resultado |
| --- | --- | --- |
| 1437 | migración `CatalogoV1`, esquema, compilar | hecho; 3 rojas de `ModeloSinBaseTests` (ver decisión 3) |
| 1458 | recompilar | en cola 10 min; lo corté yo, sin correr |
| 1471 | compose `-p guias-id1-4b` | build y up fallaron por mi override; la aceptación llegó a la suite WebAPI y la corté por tiempo |

**El BLOQUEO.** Desde las 20:53:45 el motor de contenedores de i9dev no crea ni borra contenedores: `docker rm -f` lleva más de 20 min, `docker inspect` del contenedor se cuelga, y las `docker run` de la 1328 tampoco crean nada. Hay 108 contenedores corriendo. Causa SIN VERIFICAR (¿inotify? `max_user_instances` da 1024). Hace falta que INFRA o el PO miren dockerd y containerd, con sudo.

**Encendido:** quedan `guias-id1-4b-db-1` y `guias-id1-4b-integracion-run-ebffd4e9c82f`, que figuran «Up» y no se pueden borrar, y el volumen `guias-id1-4b_datos`. Dejé corriendo, separado de la sesión, `scratchpad/i5/limpiar-y-cerrar.sh`, que vence a las 00:13: cuando el motor vuelva a responder, borra los dos contenedores, los volúmenes y la red, y cierra el turno 1471. Registro: `scratchpad/i5/limpiar.log`.

**Decisiones técnicas (se avisan):**
1. **HC-1 por la API**, código propio porque ningún ejemplo lo tiene: `ZonasController` (cinco GET), `IConsultaDeZonas` y `ConsultaDeZonas`, «Zonas» en `PoliticasDeLaMatriz`, POST/PUT/DELETE → 405. Lo piden HC-9.2 y `PA:L205` (cláusula A).
2. **El catálogo v1 entra por migración** (EJ-N2.I por ruta, más `ClavesDelCatalogo` propio). La red de ejemplo sigue en `sembrar.sql`, porque con `HasData` chocaría con la siembra y con el disparador del autor.
3. Sale `ModeloSinBaseTests` de EJ-N4.20, que describe 4 entidades; lo reemplaza `ModeloDeI5Tests`. Además, `MigracionesDeI4Tests` pasa a ser `MigracionesDeI5Tests`.
4. **U-N5.6:** `aceptacion/criterios.psv` (HC-1 a HC-9, más RNF-M) y `matriz.psv`, con la herramienta de EJ-N5.9 y sus casos por ruta (`pruebas/aceptacion.sh`). Quedan así: HC-7.3, sin caso (el panel); HC-8.3 y RNF-M, parciales; HC-9.1, parcial (el clon limpio es de PdC-1).
5. `SinSesionTodaOperacionTests` cubre HC-7.4 enumerando los endpoints. `SistemaDesdeCeroTests` (la categoría «DesdeCero» de `integracion.sh`) mira las migraciones aplicadas, la semilla, PostGIS y el recorrido de HC-9.2.
6. **U-N4.7 → U-N5.7:** EJ-N4.14 y EJ-N5.10 se citan, no se portan. La prueba de arquitectura es RNF-M (las `Referencias*` de EJ-N4.20).

**Para la presidencia:** I5 no corrió desde cero. Sugiero no poner `id1-i5` hasta la corrida. Las órdenes están en `scratchpad/i5/correr-i5.sh` (corregido: dos override) y en la nota de PdC-1.
