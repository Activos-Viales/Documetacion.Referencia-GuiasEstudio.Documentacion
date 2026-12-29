# LG-06E · proyección (etiqueta: proyeccion)

2026-12-15 14:11. `proyeccion/`: definición, `Generadores/proyeccion.py`, `verificar_proyeccion.py`, `hoja-01…06` (SVG y PNG de 1920 × 1080). Veredicto §5.

## Lo que se lee en 10 s (mirado en cada PNG)
1. Dos modelos: uno da los vectores y otro redacta; Anthropic no ofrece el de embeddings.
2. Indexar baja en escalera y llena la tabla.
3. Cuatro lugares; Origen, tildado, lleva a memoria.
4. La pregunta pasa el permiso, se divide en coseno y términos y llega a la tabla con el mismo modelo.
5. Las dos listas se juntan por puesto; B le gana a A.
6. Siete reglas con escudo; lo que se mide, aparte; Voyage AI, SIN VERIFICAR.

## Apartamientos
- Carpeta `Poster/proyeccion/` y esta nota, como dice el encargo; la carta pedía `LG-06E/Proyeccion/` con un `LEEME`.
- Hoja 4: el servicio de embeddings (6), para que el brazo (9) salga de algo. El verificador lo admite sólo ahí.
- Hoja 3: los «nombres» de 19, 22 y 23 son los de las filas; las placas quedan para el póster.
- Hoja 4: «aquí se encuentran…» va sin la marca «(ad.)».
- Hoja 5: las ramas llevan su nombre (27 y 28). Saqué los casilleros con A y B: ataban el cálculo a los dos ejemplos.
- Trazos de 10 px, rayas 28/16 y glifo de 12 px (en el póster: 14 px y rayas 40/24). Gris medido en el PNG: 58 y 106.
- Render: `timeout 60 taskset -c 21` (la carta pide un núcleo por render; `render.sh` usa el 23).
- El revisor de anclaje no dejó P0. Su P1 (revisión de las citas) y Δ1 y Δ2 no se dibujan; la fecha de la cita es la de Δ3.

## Verificador
15 controles: lienzo, a lo sumo 6 hojas, letra ≥ 40, texto dentro de la hoja y de su caja, encimados, trazos, cada texto con su número en §4.4 o en la línea de §5, título y pie, la cita literal en el capítulo, cifras, contraste, los dos caminos, lo privado (con la lista vacía, rojo), medición con Inkscape (real/estimado ≤ 0,968) y gris. Verde; 27 fallas plantadas, todas en rojo. Lista en memoria: 26 términos.

## Control de cambios

| Versión | Fecha | Qué |
| --- | --- | --- |
| 1.0 | 2026-12-15 | La de arriba; guardada entera en `proyeccion/version-1.0/` |
| 1.1 | 2026-12-15 | Revisión aplicada (`Aplicacion.md`): hoja 1, la cita entre «» (H7); hoja 4, el trazo del encuentro (K2g, ocre fino del primer glifo del registro al de la lista por coseno, cruzando la barra), «permiso antes» arranca en la barra y deja de quedar sobre la tabla, «pregunta» se corre a la derecha (H5), y el rótulo de los brazos es la R1, «el mismo modelo indexa y consulta», con fuente 37 admitida en la hoja 4 (H4). Verificador: 16 encuentro, 17 comillas, 18 vocabulario (rojo contra la 1.0, 5 fallas; verde ahora); dos trazos del mismo camino (K2…) pueden cruzarse; sin `--medir` dice «14 medir: no corrió» (H8). Verde: 17 controles; con `--medir`, 18. Hojas 2, 3, 5 y 6 sin cambio (SVG iguales byte a byte). Recorte `proyeccion/recortes/apl-01-hoja04-encuentro.png` |
| 1.1 | 2026-12-15 | Hoja 2: «Dónde viven los vectores», con tilde, como el póster y la hoja 3 (P2-1 de `Revision-Ejemplo-Laminas.md`). Sólo cambia `hoja-02` (SVG en un renglón, PNG regenerado); las otras cinco, iguales byte a byte. Verificador: `ERRATAS` corrige la forma sin tilde de la especificación (§4.4, elemento 17) antes de comparar, porque el 7 la exigía literal. VERDE: 17 controles (18 con `--medir`); con la lista vacía, rojo en el 13 |
