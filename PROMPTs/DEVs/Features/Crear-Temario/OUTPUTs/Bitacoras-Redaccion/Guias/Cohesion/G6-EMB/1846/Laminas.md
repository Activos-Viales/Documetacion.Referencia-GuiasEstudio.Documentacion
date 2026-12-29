# 1846 · laminas · ejemplo y láminas de la guía 6

Mar 2026-12-15, desde 21:45 (-03). Repo de las guías al empezar: rama `construccion/2.2`, HEAD `47cf7ac`, `status --porcelain` vacío. Respaldo en el scratchpad (`g6emb-respaldo/1846/laminas/`).

## Hallazgos (de `Revision-Ejemplo-Laminas.md`)

- **P1-1, aplicado.** Comprobado: `"estado": "en revisión"` en `meta` y en el rótulo. Sale de la definición y del dibujo, como la LG-06. SVG regenerado: cambian sólo 2 renglones.
- **P2-1, aplicado.** «Dónde viven los vectores» en el póster (C2) y en la hoja 2. Sólo cambia `hoja-02`. El verificador del póster ya pide la tilde. El de la proyección comparaba con `Veredicto.md` §4.4 (dice «Donde»): primera corrida, rojo en el 7. Lo corregí con `ERRATAS` y la segunda dio verde.
- **P2-pre, aplicado.** `verificar_lg06.py` saca `OUTPUTS` de `__file__` (TRAZADO y TEMARIO). Primera corrida: `NameError` (TEMARIO también usaba la ruta). Una corrección.
- **P2-2, aplicado (aviso).** Debajo de la orden: con escritura deja `bin/` y `obj/`, la salida es de la copia a `/tmp/repo`, y cómo copiar. No escribí una orden nueva que no se corrió.
- **P2-3, aplicado con reparo.** El código lo confirma (`BuscadorEnAlmacen`: `Exigir` sobre `hibrida`, después). La viñeta nueva va en «Lo que conviene saber». **Pero SALIDA.md no lo explica**: L213 habla del orden, no de la evidencia. Lo dejo para que la presidencia decida.
- **P2-6 del texto, aplicado.** El compose publica `127.0.0.1:${ALMACEN_PUERTO:-}:5432`. SALIDA L10 dice ahora que el compose lo publica pero que el SDK no pasó por él.
- **P2-4 y README del catálogo:** sin cambios (D65). No cambié código del ejemplo.

## Verificadores

- `verificar_lg06e.py`: el 16 va sin estado y se suma el **23, sin estado** (ni `meta.estado` ni «en revisión», «borrador» o «aprobada» en lo dibujado ni en el SVG). Contra la versión de antes: **ROJO**, 5 fallas en 1, 16 y 23. Después: **VERDE · 23 controles** (gris 47/48). Con la lista vacía: ROJO en el 14. La copia de `Poster/LG-06E/` también da verde.
- `verificar_proyeccion.py`: **VERDE: 17** (18 con `--medir`). Con la lista vacía: ROJO en el 13.
- `verificar_lg06.py`: **VERDE: los catorce**, 35 temas. Con la lista vacía: ROJO en el [11].
- Las líneas que agregué al repo, contra la lista V2 (en memoria, 26 términos): 0 coincidencias.

## PNG

Los miré entero y en recorte. Render con `taskset -c 23` y un tope de 180 s (1,0 s y 2,2 s).
- `OUTPUTs/Laminas/LG-06E-Embeddings/LG-06E-pantalla.png` (2400 × 1697) y `LG-06E.png` (7016 × 4961).
- `…/recortes/apl-1846-01-rotulo.png` y `apl-1846-02-donde.png`.
- Las mismas copias en `G6-EMB/Poster/LG-06E/`, y `G6-EMB/Poster/proyeccion/hoja-02.png` (1920 × 1080).

## Pendiente

- El armado: `Guias/06-Capa-IA/` todavía tiene el PNG con «en revisión».
- La fila del LEEME de la LG-06 por P2-pre, que no se pidió.
- Hay filas nuevas en los LEEME y en `Proyeccion.nota.md`.
- El repo: sólo README.md y SALIDA.md modificados.
