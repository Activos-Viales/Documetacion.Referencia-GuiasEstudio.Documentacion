# Notas de las láminas de la Presentación 002 (etiqueta: laminas)

Inicio 2026-12-24 11:09. Rama `construccion/2.10`, HEAD `35fbbdb`. `status --porcelain` al empezar: ` M CHANGELOG.md`, ` M Presentaciones/Presentacion-001/Guion.md`, `?? Presentaciones/Presentacion-002/` (del guion; no los toqué salvo la viñeta del CHANGELOG). Fin 11:13 y notas.

## Hecho
- `Presentacion-002/Laminas/`: `01-Portada.png`, `31-Lo-que-reciben.png`, `32-El-tablero-que-heredan.png` (1920 × 1080); fuentes `fuentes/LP-portada|LP-lo-que-reciben|LP-tablero.def.json` (+ .svg y .mapa.json generados), `fuentes/nuevas.json`, `fuentes/orden.json` (34 entradas).
- `Generadores/laminas.py`: importa `comun`, `nuevas` y `verificar` de la 001 y les cambia `comun.RAIZ`/`FUENTES_DIR`. El control 6 del verificador (lee `LP-dos-planes.def.json` sin condición) se neutraliza sólo si ese archivo no existe en la 002, con aviso «no aplica». `sys.dont_write_bytecode`.
- `LEEME.md` de la 002 (orden por ruta relativa, N.º = prefijo del archivo como en la 001; 25 y 29 de apoyo, según el guion L161 y L168; 13 no es apoyo en la 002, L97).
- CHANGELOG, sección cl-0-7-2: viñeta de las láminas.
- El enlace de la 001 a la 002 ya lo había puesto el guion (diff de `Guion.md`); no lo toqué.

## Fuentes de cada dato
- Portada: títulos del encargo y agenda del guion; `id1-i5`, TRASPASO.md L3.
- 31: etiquetas I1–I5, TR §1 L15–20 (I0 «ninguna»); `git switch --detach id1-i5`, TR §4 L54; `desde-cero.sh … id1-i5 …`, PdC-1 README L47; «96 bien, 0 mal» y «paso 7: rc=1», PdC-9 SALIDA L27–29, `rc=0` L33; 304/5/0, SALIDA L43 y guion §6; D1–D3, TR L24–26; I6 HC-10 a HC-14, TR §3; firma, TR L88–90.
- 32: E1–E6 = I0–I5 y E8 «Bloque 1: geometría, mapa y QGIS», CSV épicas 1–6 y 8; las cinco tarjetas y perfiles, TR §5 L65–69; el orden, guía 3 T-N7.8.3 L4428 y guion §7.

## Verificación
- `laminas.py verificar --prohibidos …/Laminas.prohibidos.json`: RESULTADO ok; %EH mínimo 2,04 % en las tres; calibración 22 px.
- Regenerar dos veces: sha256 de PNG y SVG idénticos (h1 = h2 = h3).
- Fallas sembradas en LP-tablero (cuerpo 30, banda encimada): el verificador, por el envoltorio, las detecta (FALLA 2); restituido y con hash igual al original.
- Negativo: una palabra de jerga sembrada no la marcó. Prueba en memoria: la lista de prohibidos (15 + 5 expresiones) no cubre fase, turno, sesión, carta, presidencia, costos, «del PO» ni IP; es de otro alcance. Lo cubrí con un grep propio sobre `Laminas/` de la 002: limpio. Fila abierta: si se quiere esa compuerta en el verificador, ampliar la lista (dueño: quien mantiene la lista).
- Revisé a ojo cada PNG entera y recortes de las zonas densas (31 col. 2–3, 32 col. 3 y banda): se lee, nada se pisa ni se corta.
- `git status --porcelain Presentacion-001/Laminas`: vacío.
