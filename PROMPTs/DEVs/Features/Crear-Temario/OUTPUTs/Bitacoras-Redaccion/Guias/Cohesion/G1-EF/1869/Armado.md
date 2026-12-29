# 1869 · armado · jue 17/12/2026 07:43-07:55 · HECHO

**Al empezar:** `construccion/2.2`, HEAD `c0919ba`; status: 6 `M` en Ejemplos/ (EJ-N2.15 README, SALIDA, FilasYMigracionesTests.cs; EJ-N2.17 SALIDA; EJ-N2.19 README, SALIDA). Respaldo: g1ef-respaldo/1869/armado/ (armado/salida/ y Preliminar/). Los P1 y P2 los aplicaron 1869/texto y 1869/ejemplos; acá sólo se rearma.

**Scripts:**
- `armar.py` rc 0 · «documentos: 27 · copias: 12 · remisiones sin destino: 0 · ambiguas: 0 · ids repetidos: 0 · revisiones cambiadas: 171; D10: 6».
- `laminas_rg.py` rc 0 · 0 BLOQUEO · 13 láminas, todas `generador_reproduce_svg` true.
- `temario.py` rc 0 · «175995 caracteres · ids sin destino 6 · V1 0 · V2 {} · siglas 6 · restos 0 · reescrituras 6». Diff: una palabra en la fila T-N2.8.5 («y» → «y, por deducción (no se corrió),», P2-9 de texto). 98 unidades, 347 temas, guía 1 127.
- `prueba_identidad.py` rc 0 · «comparados: 26 · distintos: 0 · etapa 6: 0 · comentarios: 0».
- `comprobar.py` rc 1 · «V1: 7 en 3 archivos · V2: 3 · rotos 0 · repetidas 0»; comprobar.json idéntico (cmp) al previo: D11/D13, no BLOQUEO.
- Preliminar (G1 lee U-N2.7/U-N2.8): `armar.sh` rc 0, `--comprobar` rc 0; rótulos 42/9/9, rotos 0, láminas igual-a-Laminas, control 4 sólo Guia-1 L1458 (ya estaba). Ningún archivo cambia (cmp contra respaldo).

**Sólo «revisión `h`»:** ninguno. Las 6 de EJ-N2.15/.17/.19 siguen en `022dbbd` dentro de renglones que cambian por texto. Tras el commit quedan viejas: rearmar.

**CHANGELOG L10:** «Ninguna prueba de la fila 14 ve todavía que falte `ExcludeFromMigrations`» → lo ve la prueba de la función (modelo de diseño); la de migración y modelo, no.

**Para la presidencia:** P2-4 (lista SIN VERIFICAR presentada como cerrada): decisión, no tocada.

**Status al terminar:** M en 00-Temario/README.md, Anexos/Glosario.md, CHANGELOG.md, Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md y los 6 de Ejemplos/ del comienzo.
