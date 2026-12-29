# PdC-9 · Informe (etiqueta informe)
2026-12-22 13:14. Al empezar: rama `construccion/2.9`, HEAD `00d90e9`, `status --porcelain` vacío. Sin commit. R = repo público.

## Archivos tocados en R
- Nuevo `Integracion/Pruebas-De-Concepto/PdC-9-Continuar-Sin-Los-Autores/`: README.md (forma PdC-1: estado, qué valida, qué la pasaría, límite literal, composición, cómo se repite, la pieza con `git am`, datos ILUSTRATIVOS), SALIDA.md (corridas A, B y C recortadas, 13 preguntas con clase y corrección, rojo y verde, firma 2026-12-22, veredicto «pasa con fallas»), pieza/0001-….patch (copia del de notas/pieza).
- `Ejemplos/03-Tradicional/EJ-N7.14-Traspaso-Desde-I5/TRASPASO.md`: las 5 correcciones (a).
- `Ejemplos/…/EJ-N7.14…/README.md`: línea «Probado en PdC-9», con veredicto y enlace.
- `CHANGELOG.md`: 0.7.1 (cl-0-7-1) arriba de la 0.7.0, apertura y dos viñetas.
Proyecto y etiqueta de imagen van como `<proyecto>` y `<etiqueta>` (la etiqueta es un valor del archivo de variables). Barrido de palabras y rutas prohibidas: 0.

## Correcciones al traspaso (a)
1. Encabezado: rutas con `Ejemplos/`, `Guias/`, `Integracion/`, `01-Marco-De-Referencia/` desde la raíz; las demás, de la carpeta.
2. Marco con ruta en §3 (I7) y §6 (sección 4).
3. §1 I5: «304 en verde y 5 ignoradas (309 en total)»; D3 suma la línea 3 de SALIDA-I5.
4. §1 I5, Corrida: `ec0b2e6` más tres archivos; `e06c32b` tal cual el 2026-12-22 (PdC-1 0, 96/96, 304+5), con enlace a la SALIDA de PdC-9.
9. §3 I6: historias en `Caso-De-Estudio.md` §3.3; incremento en el marco §5.
Sin tocar: §2 cita «marco, «La IA en el caso»» sin ruta (no lo marcó la evaluación); el comentario del README de EJ-N7.14 «309 en verde» describe lo que dice SALIDA-I5:L3, se dejó.

## Para la plantilla (no aplicado)
(i) parte «Cómo se sigue construyendo»: mapa del código, convenciones que fallan en silencio, una prueba sola, verificar un cambio sin etiqueta; (ii) en §1, commit de la corrida aparte del de la etiqueta; (iii) regla de base de las rutas en el encabezado. Mejora b: §4 punto 3 podría nombrar `aceptacion.sh`.

## Fuentes del armado (no tocadas; PdC-9 falta sumar)
- 01-Marco §6 «Son ocho» (L183) y tabla X (L164): Bitacoras-Redaccion/01-Marco-De-Referencia/Marco-De-Referencia.md.
- 02-Mapa/README.md L129 «PdC-1 a PdC-8»: Bitacoras-Redaccion/Piezas/02-Mapa-Conceptual/README.md.
- 02-Mapa/LC-00.def.json y .svg (peajes): Cohesion/armado/laminas/ (LC-00-Conjunto).
- Estoy-Aca, Guía 7, LG-07 y 00-Temario L465 nombran PdC-8 por su tema, no listan: sin cambio.
