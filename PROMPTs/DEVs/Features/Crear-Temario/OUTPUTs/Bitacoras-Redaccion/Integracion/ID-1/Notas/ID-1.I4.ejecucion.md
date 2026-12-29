Método: constructor del incremento (despacho 1157, rol 2; V-NET y V-QA), fase 1157
Fecha-hora: 2026-12-09T20:15-03:00
Quién: constructor de I4 y PdC-3

# ID-1 · I4 · ejecución

**Estado: corrido, rc 0.** Salida: `RG/Integracion/ID-1-…/SALIDA-I4.md`. Parte de `id1-i3`.

| Corrida | Turno | Resultado |
| --- | --- | --- |
| migración `TrazabilidadDelBacheo` (`dotnet ef`) | 1426 | generada; disparador a mano |
| `generar-esquema.sh` | 1428 | `esquema.sql` (4 migraciones) y `cuentas.sql` |
| compose `-p guias-id1-4b`, 8280/8281: `build --no-cache`, `up --wait`, `probar.sh`, `run --rm integracion`, PdC-3, `down -v` | 1429 | 92/92; Base 90 verdes; CuentaDeLaApp 8 verdes |
| `compilar.sh` | 1427 y 1430 (final) | 0/0; 186 verdes (D 57, A 31, I 18, P 69, W 11) |

En la 1429, una primera vuelta dio 1 MAL y 9 rojas, errores míos de prueba (una comprobación; la siembra sin ruta). Corregidos, `down -v`; la registrada es la segunda, desde cero.

**Decisiones técnicas (se avisan):**
1. **La matriz como convención** (`PoliticasDeLaMatriz`): GET → «Lectura»; POST, PUT y DELETE → «AltaYModificacion», en `EndpointMetadata`. Así `TramosController` de EJ-N4.20 se compila por ruta, sin copiarlo para ponerle atributos. La baja (DELETE) va con la carga: la matriz no la fija (I6).
2. **Interceptor propio**: el de EJ-N3.15 elige filas por la columna `AutorDelAlta`, no por `Tramo`. Mismo nombre y espacio.
3. **Trazabilidad legible con sesión**: `GET /api/{tramos|bacheos}/{id}/trazabilidad`, aparte de `TramoResponse`, que no cambia (el autor es dato personal, CDE §4.5).
4. **Siembra como la dueña** (`db/50-datos.sh`): con `postgres` el alta sin autor se rechaza (superusuario = miembro de `tramos_aplicacion`). Lo sembrado queda a nombre de `tramos_duenio`.
5. **Roles en `20-cuentas.sh`** (como EJ-N5.8): la dueña no puede crearlos.
6. **Cuentas de prueba** por `pruebas/cuentas-de-prueba.yaml` (`Development` + `CuentasDeEjemplo__Clave`): EJ-N3.15 sólo las crea en desarrollo.
7. **Suite con la cuenta de la app** propia (`tests/ID-1.Tramos.PostGIS.Tests`, forma de EJ-N5.8, ruta RH0001): las de EJ-N5.8 dan de alta RN99990020/30, que la siembra de ID-1 ya trae. La de la API sigue con `postgres` (borra y crea su base).
8. **Salen** las pruebas con base de Infrastructure de EJ-N4.20 (escriben sin autor; cuentan 2 migraciones); las reemplaza `MigracionesDeI4Tests`.

**Para el escritor:** HC-7 por panel está SIN VERIFICAR en navegador (SALIDA-I4 §3); el panel no esconde botones al nivel 1 ni muestra la trazabilidad. README e INSTALACION siguen en I3: cuentas `consulta`/`carga`, `CUENTAS_DE_PRUEBA_CLAVE`, volumen `claves`.

**Para la presidencia:** PdC-3 está en `Integracion/Pruebas-De-Concepto/`, fuera del `git add` del etiquetador: queda sin commit.

**Encendido:** `docker ps -a --filter name=guias-` da 0 y `docker volume ls --filter name=guias-id1-` da 0. Quedan las imágenes `tramos-api:i4` y `tramos-panel:i4`. Claves y override, fuera de `RG/`, borrados.
