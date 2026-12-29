Método: vuelta corta de la lámina (carta 029 §2.1, fase 1244)
Fecha-hora: 2026-12-09T10:17-03:00
Quién: constructor de la lámina

# LG-05E 1.1: lo que se corrigió y lo que se sumó

**Dónde:** `LAM/` (definición, generador, verificador, SVG, PNG de 2.400 × 7.649 y de 3.600, `LEEME.md` y dos recortes nuevos en `recortes/`). La LG-05 no se tocó: sus cinco md5 son los de antes.

## Se corrige (las tres observaciones)

1. **Converge** (paso 9): decía «converge verifica contra la spec». Ahora contrasta el código con la spec, el plan y las tareas, agrega tareas, y «No es: una corrida de pruebas». `converge.md` de `v1.4.9` no trae «test».
2. **Las partes:** la parte 1, el diseño, llega a SK-8 (implement); la parte 2, las pruebas, empieza en SK-9, como `TR5` §2.
3. **La versión** (paso 0): `uv tool install specify-cli --from git+<repo de Spec Kit>@v1.4.9` (`docs/installation.md:31`). La dirección va como marcador porque el control 10 no deja URL.

## Se suma

- **Ids:** los 19 conceptos llevan su `T-N8.k.j`, y también las capas, las variantes, las notas y las vueltas. La lista y su porqué, en el LEEME («Cobertura»). Sin dibujar, como ya dice `TR5` §6: T-N8.0.3 y T-N8.4.3.
- **Contraste SDLC ↔ SDD** (T-N8.1.1), debajo del mapa: tabla propia de siete filas. La fila de las pruebas dice que choca y que manda Spec Kit. «Análisis de requisitos», repetido en el esquema, va en una fila; «Cambios iniciados», literal.
- **Fuente:** «El fin del Vibe Coding: Crea software robusto con este método», canal MoureDev by Brais Moure, 2026-08-27. El título y el canal salen del oEmbed; la fecha, del `publishDate` de la página. SIN VERIFICAR: que el esquema sea de ese video (no se miró el video).

## Verificación

- **Verde en 15 controles.** Son nuevos el 13 (ids en `TR5` §2), el 14 (partes, converge y versión) y el 15 (contraste y fuente).
- **Prueba aislada (R4):** 13 roturas, de a una, y rojo sólo en el control esperado cada vez. La definición 1.0 da rojo en el 11, el 13, el 14 y el 15.
- **Ancho estimado frente a Inkscape:** real/estimado ≤ 0,977.
- **Límite (R2):** el control 13 no ve un id existente puesto en el concepto equivocado. Eso se revisa contra la lista del LEEME.

## Para el verificador

Las vueltas de SK-9 llevan T-N8.1.3, T-N8.4.4 y T-N8.4.2. Los ids se leen en el SVG y en los PNG.
