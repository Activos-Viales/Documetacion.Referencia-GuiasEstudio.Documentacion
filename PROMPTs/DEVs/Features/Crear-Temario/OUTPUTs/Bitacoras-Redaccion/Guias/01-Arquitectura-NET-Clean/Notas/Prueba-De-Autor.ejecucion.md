# Fase 1215 · pieza 3, la prueba de autor en U-N2.5 y U-N3.6 · ejecución

**Nada que correr: la prueba ya existe en EJ-N3.15.** No se escribió código, no se corrió nada, no se pidió turno y no se levantó ningún contenedor. EJ-N2.11 no se tocó.

**La prueba que se cita (E, con salida registrada).**
- Carpeta: `RG/Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/`, rama `construccion/escritura`, `git rev-parse HEAD` = `73a6603388762ede85c8c4e319fe4eebd06f936d` (commit de la ola 2, 2026-12-09 09:11); `git status` de la carpeta, limpio.
- Archivo: `tests/EJ-N3.15.Tramos.WebAPI.Tests/Api/AutorSinSuplantacionTests.cs`, categoría `Base`.
  - `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` (L24-L41): `operador` manda un alta con `"autor":"consulta"`, `"autorDelAlta":"admin"` y `"autorDeLaModificacion":"admin"` en el cuerpo; 201, y la fila, leída con SQL aparte de la API, guarda `operador` en los dos autores.
  - `Cada_cuenta_de_carga_firma_con_su_nombre` (L43-L64): el mismo cuerpo desde `otra.carga` guarda `otra.carga`; la siembra, `siembra.de.prueba`.
- Corrida: 2026-12-09 08:33-08:35, SDK 10.0.403 y `postgis/postgis:18-3.7`, digests en `SALIDA.md` L8.

**Tramos de `SALIDA.md` para la mesa.**
- Paso 6, L256-L307: la orden en L257 (`dotnet test tests/EJ-N3.15.Tramos.WebAPI.Tests --no-build --filter "FullyQualifiedName~AutorSinSuplantacionTests|FullyQualifiedName~AutorDeLaSesionTests" --logger "console;verbosity=normal"`); el pedido y el 201 en L263-L266; la fila en L273-L275; `Passed` de las dos pruebas en L295-L296.
- Paso 7, falla provocada (la API acepta el autor del cuerpo), L308-L498: rc 1; la fila queda firmada `consulta` (L372) y las dos pruebas fallan (L374 y L427).
- Los contenedores que el lector corre, en L13-L25; la tabla de resultados, en L33-L45.
- La orden del paso 11 (carta 026): la de L257, precedida por las de L13-L25.

**Para la mesa y la presidencia (no van al texto).**
- U-N2.5 L459 dice que la prueba «se suma a esta misma carpeta» (EJ-N2.11), y L82 que «lo probará EJ-N2.11». Con el despacho, la prueba es la de EJ-N3.15: esas frases cambian al reemplazar la marca.
- El README de EJ-N3.15, L52 («Lo que queda para después»), dice que la prueba de autor de EJ-N2.11 «se suma a ese ejemplo». Con el despacho deja de ser cierto. No lo edité (no es de mi rol): queda para la presidencia.
- La vía de QGIS (una cuenta que no es la de la aplicación firma con su nombre) ya está en EJ-N2.11; EJ-N3.15 no la repite (`SALIDA.md` L54).

**Al terminar:** `docker ps --filter name=guias-` no muestra ningún contenedor mío; no levanté ninguno.
