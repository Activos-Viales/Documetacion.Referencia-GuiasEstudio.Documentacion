# U-N2.2 · Ejecución (fase 1145, cap. 17)

Fecha: 2026-12-09. Rol: ejecutor (carta 019 §2.2; despacho 1145).

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N2.6 (T-N2.2.1) | E para el despacho; E\* en `ART` (texto sintético, sin salida). No se corre: fixture que no compila sola | `LD/…/80-Implementacion-en-NET/Pruebas-de-API.md:L263` (`UseNpgsql` en `ConfigureTestServices`). `LD/` público (`VIS`). HEAD `19fa5b9b4edd`; último commit del archivo `82b2fe1` (2026-09-28) | — |
| EJ-N2.7, 2.ª parte (T-N2.2.1) | cadena: no se toca | su `SALIDA.md`, pasos 8 a 19: el cambio de proveedor, corrido (paso 9) | — |
| EJ-N2.10 (T-N2.2.3) | AC: construido y corrido | `RG/Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/SALIDA.md` | 984 (migración); 1004 base y 1005 SDK, 09:51–09:52 UTC |

**EJ-N2.10** = copia de EJ-N2.7 completo + `Tramo.Geometria` (`LineString?`, sin método que la cambie) + NTS 10.0.3 en Infrastructure + `UseNetTopologySuite()` + `HasColumnType("geometry(LineString, 4326)")` + migración `Geometria`. 75/75; sin base, 62. SDK 10.0.403 `212fe4cb…e61e`; PostGIS `d15ce495…3f21269` (PG 18.7, PostGIS 3.7.0, PROJ 9.9.0).

**Para la escritura (medido):**
- 5348 está en `spatial_ref_sys` («POSGAR 2007 / Argentina 6», `lon_0=-57`): no hizo falta el plan B.
- Largo: **0,05385 grados** en 4326 (igual en NTS y en LINQ → `ST_Length`); 5.095,457 m en 5348; 5.094,459 m geography; diferencia 0,998 m (0,02 %). La pregunta de T-N9.2.3 se escribe con 0,05, no 0,02.
- La migración pide `CREATE EXTENSION IF NOT EXISTS postgis`. Sin `UseNetTopologySuite`, `InvalidOperationException` al armar el modelo.
- La columna rechaza un punto y SRID 5348 (22023); SRID 0 entra y queda en 4326.
- El `INSERT` de EF nombra `Geometria` aunque vaya `NULL`: con permiso de columna sin la línea, el alta da 42501.

**Decisiones técnicas, que se avisan:**
1. El Domain referencia `NetTopologySuite` 2.6.0 (estable vigente en nuget.org, del 2025-03-12; mínima de `Npgsql.NetTopologySuite` 10.0.3), sumada a la raíz. La prueba de referencias del Domain lo admite como excepción declarada; sin ella, roja (falla provocada, paso 7).
2. Sonda de permisos de T-N2.2.2 dentro de EJ-N2.10 (cuenta `app_tramos`, ILUSTRATIVA): T-N2.2.2 no tenía ejemplo.
3. Nombre `Geometria` y SRC: ILUSTRATIVOS; el diccionario v1 no trae geometría.
4. Las pruebas de EJ-N2.7 que contaban una sola migración cuentan dos.
5. `SALIDA.md`: la IP interna de la base se reemplazó por `<ip-de-la-base>` (los contenedores se vieron por la red por omisión, no con `--network container:`).
6. El digest, con `docker image inspect` de las dos imágenes, porque la carta 019 §4 pide capturarlo. Fuera de eso, del host sólo `docker version`.

Sin volúmenes; contenedores con `--rm`; corridas sobre una copia de `RG/`, que queda sin commit.

**Cola:** a las 06:00 las bases 975 y 976 ocupaban los dos cupos y sus SDK (982, 992) esperaban detrás: se trabó hasta que se pararon. Mi par se pidió seguido.

Sin BLOQUEO.
