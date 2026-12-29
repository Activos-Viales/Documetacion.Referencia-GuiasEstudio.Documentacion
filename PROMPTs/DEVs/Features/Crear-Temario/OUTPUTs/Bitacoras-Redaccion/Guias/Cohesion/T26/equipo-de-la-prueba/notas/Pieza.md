# PdC-9 · Pieza de I6 (etiqueta pieza)
Inicio 2026-12-22 13:01:50 · Fin 2026-12-22 13:11. Turno 2660 = `activo` antes del primer contenedor y antes de la ruta B. Salidas en notas/salidas/30 a 40.

## La pieza y por qué
HC-10, primer criterio (Caso-De-Estudio.md §3.3): «Dado RN99990040 recién dado de alta, cuando se publica la capa, el tramo existe sin línea, la capa no lo trae y avisa que le falta el dibujo». Es el primero de I6 y el más chico con código nuevo y una prueba: HC-13.1 (nivel 1 no da de baja) ya está en verde en MatrizDelCompromisoTests; HC-14 y HC-11 piden columnas y migración. Rama local `pdc9/i6-pieza` desde `id1-i5`, commit df4f97e, parche en notas/pieza/0001-….patch.
Forma de ID-1 (la de Zonas, HC-1): IConsultaDeLaCapa (Application/Lectura), ConsultaDeLaCapa (Infrastructure, registrada en DependencyInjection), CapaController `GET /api/capa` y «Capa» en PoliticasDeLaMatriz. Prueba: tests/ID-1.Tramos.WebAPI.Tests/Api/CapaDelCompromisoTests.cs, categoría Base.
Límite declarado (R2): sin columna de línea todos los tramos van «sin dibujo» y la capa sale vacía; una capa siempre vacía pasaría esta prueba. La que lo delata es HC-10.2 (la línea en EPSG:4326 con su largo), que trae la columna de EJ-N2.10. La prueba no discrimina la convención de políticas.

## Rojo y verde (run --rm integracion, sólo la prueba)
- Rojo (30): alta 201; `GET /api/capa` → «Expected: OK But was: NotFound», Total 1, rc 1.
- Verde (31): «Passed El_tramo_recien_dado_de_alta_no_va_en_la_capa_y_la_capa_avisa_que_le_falta_el_dibujo», rc 0.

## Suites anteriores, sobre la rama (INSTALACION §8, -p guias-pdc9, limites.yaml al final)
- down -v, build --no-cache, up -d --wait: rc 0 (32-34). Límites y etiquetas: db 2 CPU/3 GiB, api y panel 1/2 GiB, turno-2660, Activos-Viales, sin GPU (35).
- probar.sh: 96 bien, 0 mal, rc 0 (36).
- Base nueva (37-38) y aceptación con integracion.yaml + limites-integracion.yaml (39): 57+31+13+122+69+13 = 305 en verde (la nueva suma 1 a WebAPI), 5 ignoradas, 0 en rojo; rc 1 por los mismos 4 criterios (HC-7.3 sin caso; HC-8.3, HC-9.1, RNF-M.1 parciales). Informe en /vm/wt/pdc9/informe-pieza.
- PdC-1 no se corrió sobre la pieza: toma una etiqueta (pregunta 13).

## Lo que tomé de ID-3
Sólo nombres: la ruta `/api/capa`, el tipo `application/geo+json` y el encabezado `X-Tramos-Sin-Dibujo` (con «ninguno» si no falta ninguno), de sistema/README y CapaController.cs. No tomé su código.

## Limpieza (40)
down -v rc 0; borradas tramos-api y tramos-panel con la etiqueta de viales.env (0 y 0 quedan); 0 contenedores, 0 volúmenes y 0 redes de guias-pdc9; 0 contenedores con turno-2660. No construí otras imágenes.

## Preguntas
5 nuevas (9 a 13 en preguntas.md; 13 en total): historias de I6 sin ruta, código compilado desde Ejemplos/, política de un controlador nuevo, cómo correr una prueba de base sola, PdC-1 sobre una rama. 4 resueltas leyendo o probando, 1 sin resolver (13). Unos 14 min.
