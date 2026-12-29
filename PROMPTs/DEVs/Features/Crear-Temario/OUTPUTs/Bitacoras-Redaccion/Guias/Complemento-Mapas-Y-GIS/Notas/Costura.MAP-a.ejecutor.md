Método: ejecutor de corridas (carta 039 §2.1; despacho 1328), grupo MAP-a
Fecha-hora: 2026-12-09T20:5x-03:00
Quién: ejecutor de MAP-a (U-N9.1, U-N9.2)

# Costura MAP-a · ejecutor

Lista: `Pendientes-Presidencia-MAP.md`, «Para la 1328», U-N9.1 y U-N9.2. Las `*.aplicacion.md` no traen otro «pendiente de corrida».

| Pendiente | Estado |
| --- | --- |
| U-N9.1, búsqueda 4 sobre `372f648`, sólo en el código | **Hecho, y contradice el texto.** Se corrió en un clon limpio posicionado en `372f648`. Con `--include` da `rc=0`: EJ-N9.6 (fondo con `?fondo=osm`) y EJ-N9.8 (sólo su falla provocada), y ningún archivo de EJ-N4.21. Corregí el párrafo de T-N9.1.1 y `SALIDA.md` §2 a §4 |
| U-N9.1, búsqueda 7 sobre `372f648` | **Hecho.** Da once líneas en diez archivos, no cinco en cuatro. Corregí la salida y las cifras en T-N9.1.2 y T-N9.1.3, y también `SALIDA.md` |
| U-N9.1, citar `372f648` en vez de `8c097dc` | **Hecho**, en la apertura y en las tres «Fuentes». Quité los dos comentarios a la presidencia |
| `Piezas.md` sigue al capítulo | **Hecho.** Puse QGIS 3.44.16, NTS 2.6.0 y Npgsql NTS 10.0.3, «el rol del que son miembros las cuentas» y la glosa de ASP.NET Core. En §3, el análisis lo hace el organismo. Las 7 filas de §1 = T-N9.1.3 (`diff`) |
| U-N9.2, F5 en `fallas.sql` (`6460000 6170000` sin SRID) | **Hecho y confirma el texto.** Entra con 00000 y queda con SRID 4326 y los mismos números. Quité el SIN VERIFICAR de T-N9.2.3, sumé F5 a la copia entera de T-N9.2.1 y a la salida de T-N9.2.3, y corregí la pista de la pregunta |
| U-N9.2, la distancia del punto a la línea sobre `geometry` | **Hecho y confirma.** Sumé una columna al paso 5 de `medir.sql`. Da `3.3249862390241703e-15` grados: 0, salvo el redondeo de la máquina. Quité el SIN VERIFICAR y el «probablemente», y actualicé la copia y la salida del paso 5 |
| `EJ-N9.2/SALIDA.md` §2, paso 5, «del primero» → «de la línea» | **Hecho.** Rehíce §1, §2, §3 (fila F5) y §5 con la corrida nueva. Fuera de lo nuevo, la salida es igual a la de las 12:25 (`git diff`) |

## Lo que encontré fuera de la lista

- **La búsqueda 9 de EJ-N9.1 da `rc=0` sobre `372f648`.** Encuentra el `.csproj` de pruebas de EJ-N9.10, que tiene un `<None Include>` hacia la carpeta `EJ-N9.3-KMZ-En-QGIS`, y eso no es una dependencia. No cambié la orden: corregí la afirmación en T-N9.1.2 y en `SALIDA.md` («ninguna dependencia nombra a QGIS»). Una variante restringida a `Reference Include` y a las claves de `package.json` da `rc=1`, y `rc=0` contra un control positivo. No la apliqué: es para la cohesión.
- **ugrep no devuelve siempre en el mismo orden la salida de `grep -r`.** En dos corridas, la búsqueda 7 listó los archivos en otro orden. Lo agregué en `SALIDA.md` §4.
- **Queda un solo SIN VERIFICAR en U-N9.2** (T-N9.2.4: qué hace con la altura el «Pegar» de QGIS de escritorio), y no está en la lista. Pide QGIS con interfaz gráfica.

## Cómputo

- **EJ-N9.2:** turno **1463**, prioritario, 2 CPU, 4 GB y 0,25 h. Estuvo en cola de 20:34 a ~20:46. Corrió a las 20:47 con `postgis/postgis:18-3.7` (`sha256:d15ce495…1269`), `--network none` y rc 0, y se cerró como «terminado».
- **EJ-N9.1:** sin contenedor. Son búsquedas `grep` sobre un clon local en el scratchpad.
- **Cierre:** `docker ps --filter name=guias-ej-n9` da 0. Sin volúmenes `guias-ej-n9*`.

Archivos: `U-N9.1.md` y `U-N9.2.md`. En `RG/`: `EJ-N9.1-Piezas/{Piezas.md,SALIDA.md}` y `EJ-N9.2-Largo-En-Metros/{src/fallas.sql,src/medir.sql,SALIDA.md}`. Todo sin commit.
