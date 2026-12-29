# 1828 · armado · mié 16/12/2026 17:45 · HECHO

**Al empezar:** rama `construccion/2.2`, HEAD `022dbbd`, status vacío. Respaldo: `scratchpad/g1ef-respaldo/armado/` (`armado/salida/` y `Preliminar/`). Logs: `scratchpad/armado-logs/`.

**Scripts** (en orden):
- `armar.py`: rc 0 · «documentos: 27 · copias: 12 · remisiones sin destino: 0 · ambiguas: 0 · ids repetidos: 0» y «revisiones cambiadas: 171; renglones conservados por D10: 6».
- `laminas_rg.py`: rc 0, 0 líneas BLOQUEO, `laminas.json` de 17:43; 13 láminas (LC-00 a LG-MAP, sin LG-01E), todas `generador_reproduce_svg` true, `fuentes_que_quedan` y `v1_generador` vacíos.
- `temario.py`: rc 0 · «175964 caracteres · ids sin destino 6 · V1 0 · V2 {} · siglas de fuente que quedan 6 · restos 0 · reescrituras 6».
- `prueba_identidad.py`: rc 0 · «comparados: 26 · distintos: 0 · etapa 6: 0 · comentarios: 0».
- `comprobar.py`: rc 1 · «V1: 7 en 3 archivos · V2: 3 · rotos 0 · repetidas 0»; `comprobar.json` idéntico al anterior (D11, D13).
- Preliminar (usa G1 y LG-01, que cambiaron): `armar.sh` rc 0, `--comprobar` rc 0; enlaces rotos 0, rótulos 42/9/9, láminas igual-a-Laminas. Control 4: una línea de Guia-1 (L1458), ya presente en la copia previa. Cambian Guia-1-Preliminar.md y Images/LG-01-pantalla.png.

**Temario (git diff):** la cabecera (fecha 2026-12-14 → 2026-12-16), las filas U-N2.7 y U-N2.8 y las tres nuevas. Filas: 98 unidades y 347 temas; guía 1, 127 (N2, 34): las de Diseno §3. Sin restos en las filas nuevas.

**Sólo «revisión `h`»:** `Guias/06-Capa-IA/Capa-IA.md` (4, `eee92fb`→`5ae745b`); además, dentro de archivos que cambian por otra cosa: Persistencia-EF-Core 9 y Anexo-Mapeos 2 (`aa7a889`→`022dbbd`). `Arquitectura-NET-Clean.md`: sólo `traces` (+3 temas, +EJ-N2.19).

**Ejemplos/README.md:** sin cambios; de N2 lista sólo EJ-N2.7, .11, .14 y .15.

**CHANGELOG:** entrada «Guía 1» en «Sin publicar · temario 2.2» (la sección ya existía), antes de la de la guía 6. Ajustes a §6: LG-01 2.2.2, ningún paquete, cinco SIN VERIFICAR (de Sql/Integracion/Estrategias) y el hueco de `ExcludeFromMigrations`; las horas de la ruta no van (no son públicas). Enlaces 8/8, V2 0, sin términos de bitácora.

**Status al terminar:** M en 00-Temario/README.md, 02-Mapa-Conceptual/Preguntas-De-Consulta.md, Anexos/Glosario.md, CHANGELOG.md, Guias/01-…/{Anexo-Mapeos-EF-Core, Arquitectura-NET-Clean-2-Persistencia-EF-Core, Arquitectura-NET-Clean}.md y LG-01{-pantalla.png, .def.json, .png, .svg}, Guias/06-Capa-IA/Capa-IA.md.
