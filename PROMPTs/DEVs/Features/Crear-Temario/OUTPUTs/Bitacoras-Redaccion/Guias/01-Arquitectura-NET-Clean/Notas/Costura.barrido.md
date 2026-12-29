Método: barrido, sin cómputo (carta 027 §3; despacho 1234), 39 archivos · 2026-12-09 10:5x

# Costura · barrido de la guía 1

**Veredicto: OBSERVADA.** Las remisiones están bien, pero falta el frontmatter, G6 sigue abierto y quedan 7 «pendiente de corrida».

## 1. Remisiones por id

Script con cercos CommonMark (``` y ~~~).
- Hay 166 anclas, ninguna repetida. Cada `### T-` (123) y cada `## U-` (37 + 4 bloques de cierre o continuación) tiene su `<a id>`.
- De 2.436 enlaces `](#…)`, ninguno está roto. 195 van a otras guías: todos los ids existen en `ART` y llevan `<!-- etapa 6 -->`. Los 16 a `mr-*`, `cde-*` y `h-2` existen en el marco o en `ART`, marcados.
- Todo `U-`, `T-` y `EJ-` en prosa existe en `ART`, en `Temas/` o en `RG/`. EJ-N3.1, .4, .7 y .10 quedan «Ext pendiente» (P-7).
- **Corregí con Edit dos cosas de forma:**
  - U-N4.4 L1945: `AbmDeTramosTests.cs:L186` pasó a `L187`. La aserción de «Cancelar» bajó una línea por la que G10 sumó en L128 (`git diff`).
  - U-N4.7 L750: un cierre de cerco con texto pegado (``` En el teclado…) dejaba abierto el bloque y desarmaba el resto del capítulo. Partí la línea; no queda otro en los 39.
- **Para la etapa 6:** de 357 enlaces que cruzan de un documento a otro (las cuatro partes de `PL` §2), 9 no tienen `<!-- etapa 6 -->`: U-N2.3 L497, U-N2.5 L459, U-N3.6 L10, L86, L680 y L771, y U-N4.8 L17 (dos) y L100.

## 2. Frontmatter e índice común (`PL` §2 y §3)

**No existen.** No hay `00-Frontmatter.md` ni ningún `doc_id` en la guía, sólo el borrador de `TR` §7, de un solo documento, con tres partes como propuesta. Según la carta 019 L128, los escribe la última fase de la pieza. Hacen falta:
- cuatro frontmatters, `guia-01-…-parte-<n>`, con `traces` propios y `related` cruzado: N1 con U-N1.9 y U-N1.10; N2 con el anexo; N3; N4 con H-1;
- el índice común, en el orden de `TR` §2.

Para `sdk_validado`: SDK 10.0.403 (EJ-N1.14, G2), PostGIS con digest, Node 22, Playwright `v1.62.1-noble` y `playwright-core@1.62.1` (G7).

## 3. Alarma de largo (carta 026, línea 13), por sección

Medí 124 secciones (los 123 temas y H-1) con caracteres (`wc -m`), desde `###` hasta el siguiente `##` o `###` fuera de código. Coincide con las notas (T-N3.6.1: 51.245 frente a 51.255). La mediana es 18.406, P10 10.582 y P90 39.046: el P90 ya no es el 26.000 de la carta.
- **Más de 40.000 (11):** T-N3.3.2 62.471, T-N4.7.4 53.331, T-N3.6.1 51.245, T-N4.3.3 47.313, T-N4.5.2 47.187, T-N3.4.1 46.547, T-N2.5.1 45.751, T-N3.1.2 45.638, T-N4.9.1 45.568, T-N4.1.1 45.273, T-N4.3.2 42.741.
- **30.000 a 40.000 (12):** T-N4.9.3 39.293, T-N3.2.1 38.800, T-N3.3.1 38.086, T-N4.2.2 34.960, T-N4.3.1 33.269, T-N3.3.3 32.926, T-N2.6.2 30.807, T-N4.10.4 30.783, T-N3.4.4 30.610, T-N3.4.3 30.597, T-N3.5.2 30.562, T-N4.5.1 30.281.
- **26.000 a 30.000 (5):** T-N1.0.2, T-N3.2.3, T-N4.6.1, T-N2.4.2, T-N4.4.1.
- **Menos de 11.000 (13):** T-N1.2.3 4.757, T-N3.4.5 7.176, T-N2.3.4 8.764, T-N3.1.4 9.346, T-N1.10.8 9.750, T-N1.6.3 9.815, T-N1.7.1 9.877, T-N1.4.4 10.454, T-N1.5.4 10.570, T-N4.7.3 10.594. Cortos por diseño: T-N4.8.1 (580), T-N4.8.3 (460) y H-1 (3.832).
- **Cinco definiciones o más (bloques `**Respuesta` de la parte 2):** T-N1.0.2 (13), T-N3.3.2 (7), T-N3.1.1 (6), y con 5 T-N1.10.3, T-N2.5.1, T-N3.1.3, T-N3.3.3 y T-N4.9.1.

## 4. Lo que queda en el texto (presidencia y commit)

- **G6 sigue OBSERVADA:** no hubo ejecutor. Faltan las corridas de U-N3.1, U-N3.2 y EJ-N1.20.
- **7 «pendiente de corrida»:** U-N3.1 L388, L777 y L1315; U-N3.2 L61, L530 y L1271 (G6); U-N4.4 L359 (G11, «Ripio» y «Tierra»: se decide).
- **6 comentarios a la presidencia:** U-N2.2 L24, U-N2.5 L26 y U-N2.6 L24 y L447, que son del commit (G4 no vio el de U-N2.2), y U-N4.3 L8 (HC-6) y L1634 (el 422).
- **Al hacer el commit:** 36 «revisión pendiente» en 10 capítulos y 21 `<rev>` en 7.

## 5. A la cohesión

- **Paráfrasis entre capítulos:** las cuatro preguntas de T-N1.0.2 y T-N1.1.3 (G1). U-N2.6:116 ← U-N2.2:248. U-N1.5:432 y U-N4.9:466 ← U-N1.2:536 (`Largo.redundancia.md` §3).
- **Un solo cambio:**
  - «por omisión» → «de respaldo»: U-N3.2, U-N3.3, U-N3.4 L766 y L1206, y EJ-N3.6 y EJ-N3.9, con corrida (G6, G8);
  - el 422 con campo, `errors` frente a `Extensions["dato"]` (G9, G10);
  - «no se da de baja» frente a «no se puede borrar» (G11);
  - la atribución de Leaflet y las órdenes del anexo frente al README de EJ-N2.15 (G12);
  - T-N2.1.1 y `ComplexProperty`; el nombre del archivo del anexo.
- **Erratas a la 2.1.3:**
  - U-N1.7 H11 (T-N1.7.3);
  - HC-6 sin lugar (U-N4.3);
  - `ART:L867` y `ART:L738`;
  - `ART:L826` (U-N3.5 H6);
  - la guía QGIS ↔ sistema (H-1 H7);
  - las erratas de `ART` T-N4.9.1 y `ENM-E` E1 (U-N4.9);
  - EJ-N4.17 y EJ-N4.18 (EXP2);
  - subdividir los temas de más de 40.000 (§3) y U-N4.3.
- **Propuestas de G4, sin aplicar:**
  - U-N4.1: la clave de T-N4.1.1 y la pregunta de T-N4.1.2;
  - U-N4.2: la pregunta 2 de T-N4.2.2 y la de T-N4.2.3;
  - U-N4.3: las tres preguntas, para `ART` 2.1.x;
  - U-N2.4: T-N2.4.3.
