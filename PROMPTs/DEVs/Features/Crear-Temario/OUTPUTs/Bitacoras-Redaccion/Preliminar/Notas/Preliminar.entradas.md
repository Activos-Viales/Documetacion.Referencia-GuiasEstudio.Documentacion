# Fase 1161 · notas del redactor de las entradas (rol 2)

2026-12-09. Voces V-EDM, V-ACA y V-NOV.

## Archivos y largo (`wc -m`)

| Archivo | Total | Tope |
| --- | --- | --- |
| `LEEME.md` | 3.455 | 4.000 |
| `Prueba-Identificacion.md` | 3.993 | 4.000 |
| `Entradas/Guia-1-Entrada.md` | 11.814 (Cómo leer 2.847; lámina 1.419; índice el resto) | Cómo leer 3.000 |
| `Entradas/Guia-2-Entrada.md` | 5.624 (Cómo leer 2.732; lámina 1.346) | ídem |
| `Entradas/Guia-3-Entrada.md` | 5.724 (Cómo leer 2.676; lámina 1.275) | ídem |

## Para el armador

- Cada `Entradas/Guia-n-Entrada.md` trae, en orden: el título `#`, el rótulo (la «+1» del `grep -c`), «Cómo leer esta guía», «La lámina» e «Índice de la guía». El documento sigue con las aperturas y el capítulo entero.
- Las láminas se enlazan como `Images/LG-01-pantalla.png`, `LG-02-pantalla.png` y `LG-03-pantalla.png` (las de la 1325 en LG-01 y LG-03).
- El índice va sin enlaces, para no depender de que las aperturas conserven su `<a id>`.
- `Prueba-Identificacion.md` enlaza `Guia-n-Preliminar.md#t-…` de las secciones de los tres capítulos enteros: necesita que se copien con sus `<a id>`.

## Decisiones

- Las láminas no van rotuladas «borrador»: quien pidió las aprobó (decisión 6 del despacho).
- El marco de referencia no entra en la preliminar, así que cada «Cómo leer» explica las siglas que usa (regla 9 de la carta 026 §3) y el LEEME lo nombra entre lo que falta.
- Decisión 4 del despacho: el LEEME dice que los ejemplos se nombran por id y carpeta, y que su código no viaja; no enlaza `RG/`.
- La marca PPS del índice sale de la línea «Marca PPS» de cada capítulo escrito, abreviada y sin anclas de la bitácora. En U-N2.7, «TPT y TPC en detalle, opcional» va en el cierre, como dice TR-G1 §3; el archivo la pone en la apertura. Para la 1163.
- G1, «33 de los 41 capítulos son esenciales, al menos en parte»: recuento sobre TR-G1 §3; 8 no lo son (U-N1.8, U-N2.6, U-N2.9, U-N3.7, U-N4.4, U-N4.6, U-N4.10 y U-N4.8).
- G3: no se reusa `00-Como-Leer.md` de la 1151 (18.745 caracteres). La entrada lo resume y toma de ahí la lectura de la lámina.
- P-5: el LEEME no nombra `Prueba-Identificacion.md`. Si quien pidió dice que sí, se suma una fila a «Qué trae».

## Prueba de identificación

- Las 23 preguntas son las identificadoras en negrita de la parte 2 de cada sección, copiadas sin cambios.
- T-N5.1.3 no tiene pregunta propia: en su parte 2 dice «Este tema no tiene pregunta propia: mira la suma de las respuestas…». Se busca `^\*\*¿` en la parte 2 de las 11 secciones y sólo ésa no tiene una. No se inventa una.
- El umbral queda como PROPUESTA, como en `Piloto/Revision.md` §3 (la crítica completa y 3 de 4). No se transcribe, porque se fija con los pasantes.

## Lo que marcó V-NOV

Se glosan, la primera vez, PPS, Clean, PostGIS, EF Core, DAL, DAO, ADR, ABM, E2E, CI, SDD, Product Goal, porción vertical, Encuentro, la definición de listo y los eventos del Sprint. Sin glosa: OpenAPI, Interactive Server y bundle JS, que explica su capítulo.
