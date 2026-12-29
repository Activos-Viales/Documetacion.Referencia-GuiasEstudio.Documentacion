# Cadena: el panel en cada paso, las validaciones del diccionario y la limpieza de `RG/` (carta 024)

**Corrida** (sin commit, sobre `8c59f17`): turno 965, control sin base; 966, `postgis/postgis:18-3.7` con el volumen `guias-c24-pg` en `/var/lib/postgresql` (borrado); 967, `sdk:10.0.403` en su red, 06:26–06:31 UTC. Una copia de `RG/`; de vuelta, sólo `Ejemplos.sln`.

**1. El panel.** `EJ-N1.11.Tramos.Panel` vuelve de `f741df5` sin cambios (Panel → Contracts), y su copia, con el prefijo de cada paso, va en 1.12, 1.13, 2.7, 2.14, 3.3 y 3.16, en cada `.slnx` y en `Ejemplos.sln` (7 proyectos). Compila 0/0 en los siete. 1.11 suma `dotnet list … reference` de los seis proyectos y corre el panel (`/`, 200).

**2. Las validaciones** (`CDE` §4).
- `Tramo.Crear`: tope 999999.999 y tres decimales (`decimal.Round(x, 3) != x`), con 6 pruebas más; `CodigoDeTramo`, con 3 casos más (`RX12`, `RP99990020`, `RN999A0020`). El formato ya lo validaba el dominio.
- El alta: 2 pruebas más (no guarda ni confirma).
- API (3.3 y 3.16): el código sin `[Required]` y 422 con `1000000`, `12.3456` y el código vacío o ausente (4 pruebas).
- 3.16: `ConsultaDeTramos` busca la ruta con `Trim().ToUpperInvariant()` (2 pruebas: `rn9999`, `%20RN9999%20`).
- Copiado igual a cada paso; los archivos copiados eran idénticos antes.

**3. Recaptura** (todas las pruebas en verde):

| | sin base | con base |
| --- | --- | --- |
| 1.11 / 1.12 / 1.13 | 5 / 25 / 32 | — |
| 2.7 (1.ª / 2.ª parte) | 54 / 60 | 67 |
| 2.14 | 66 | 74 |
| 3.3 / 3.16 | 72 / 74 | 102 / 112 |
| `Ejemplos.sln` | 347, 83 ignoradas, 29 proyectos | — |

El SQL de las migraciones de 2.7, igual salvo tiempos.

**4. `RG/`.** Fuera: la cabecera, los turnos, las 18 líneas del lanzador y «presidencia/fase» de EJ-N6.6 (y su README:41); los turnos de EJ-N6.3; los P-…, K-N11.2, «piloto» y «etapa 0» de `Directory.Packages.props`, `.gitattributes` y `SALIDA-base-tecnica.md`. La salida capturada no se tocó.

**Decisiones técnicas que se avisan:**
1. La 1.ª parte de 2.7 se corrió sobre la carpeta sin la 2.ª (la copia de mi eslabón 2, más estos cambios), y su SALIDA lo dice. Con la carpeta completa, los pasos 3 y 4 cambian.
2. Una base para toda la corrida: `dotnet ef database drop` de `tramos` entre 2.7 y 3.3, fuera de la salida. Las SALIDA conservan la orden del lector (base por ejemplo).
3. La normalización de la ruta va en el adaptador. Puede ir al dominio (`Ruta`) si la mesa lo prefiere.
4. Las líneas `$` muestran ahora las comillas.
5. 1.11, falla 2: MSB4006 señala ahora Infrastructure, no Application (anotado; causa sin medir).

**Para la mesa de escritura y la presidencia:**
- Bacheo: progresiva 9,3 y área 7,2 del diccionario, sin tope ni decimales en el dominio. La carta pidió sólo `Tramo`: no se inventó.
- `?ruta=` con otro formato (`RX`) da `[]`: el diccionario no dice qué responde una consulta.
- `CDE` atrasado: §4.3, «Código», dice «contrato» y es caso de uso (422); §8, «qué hace la base con un número que excede la precisión», ya está medido (22003 y redondeo) y ahora lo frena el dominio; «`pavimentada` … SIN VERIFICAR» ya es 400.
- El digest de PostGIS no se volvió a medir: sólo podía leer `docker version`. Las SALIDA conservan `d15ce495…` (SIN VERIFICAR en esta corrida).
- Quedan en `RG/`, para el revisor: la rama `construccion/base-tecnica` en EJ-N6.3/SALIDA.md:17 y EJ-N6.6/SALIDA.md:24 («sin commitear»).
- Del host: `docker run` con turno, `docker version` y `docker volume rm guias-c24-pg` (mío).
