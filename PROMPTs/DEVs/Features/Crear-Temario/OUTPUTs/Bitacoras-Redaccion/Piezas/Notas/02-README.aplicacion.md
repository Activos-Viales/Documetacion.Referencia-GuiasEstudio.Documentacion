# 02-Mapa-Conceptual/README.md · aplicación (unidad 1, fase 1160)

Aplicador de la unidad 1. Sin cómputo: no levanté nada. Cada cita de la lámina la volví a leer en `LC-00.def.json` (`python3 -I`) y en el `LEEME.md` de LC-00 antes de escribirla.

## Hallazgos

- **R-1 · P2 · aplicado.** El obrador ya no da 196 y 97 como vigentes: dice que las cifras de la lámina son de una versión anterior y remite a la carpeta `Ejemplos/` del repositorio, que existe (no hay `Ejemplos/README.md`, así que no lo enlacé). La cuenta final, con EJ-N8.17 y EJ-N8.18, queda en un comentario de etapa 6 con la errata 2.1.3. «Uno por carpeta, en una sola solución» vale ahora sólo para los que se construyen, como dice el inventario de LC-00 (L75).
- **R-2 · P2 · aplicado.** Las glosas van en el primer uso, en §2.6: EF Core, PostgreSQL, Web API REST y OpenAPI, Blazor Interactive Server, contenedor, Docker Engine y Compose, Git, OpenStreetMap, `Microsoft.Extensions.AI`, Ollama, MAUI y Blazor WebAssembly. Leaflet se glosa ahora en el punto del panel, que es su primer uso, y en los paradores queda corto. ID-2 dice qué es una integración demostrativa y remite a §2.4, y PdC-6 dice qué es una prueba de concepto.
- **R-3 · P3 · aplicado.** Las tres cosas:
  - «Código · *implement*», en el paso 5 de la guía 5;
  - la placa «N10 no es una guía: es el método con que se escriben todas», con una frase que dice por qué no hay una guía de N10;
  - ID-3 entre quienes usan Mapas.

  La errata de la guía 5 (que la lámina la cuenta y el temario no) sigue en su comentario.
- **R-4 · P3 · aplicado.** El punto del panel quedó partido: una lista de tres elementos para el panel, una oración para la consola (con «compositor» glosado) y otra para quién enseña cada uno. El paréntesis de Spec Kit pasó a ser una oración propia, antes de la tabla.
- **R-5 · P3 · aplicado.** «abajo, bajo la red» (Z3: 120,3720 – 4520,4841, según el `LEEME.md`).

Rechazos: ninguno. Pendiente de corrida: ninguno.

## Comprobación
- Las remisiones `#u-…` y `#t-…` tienen su `<a id>` en `BR/Guias/*/U-*.md`.
- Fuera de los comentarios no hay lenguaje de la bitácora: `perl` quita los comentarios y `grep` busca ART, L…, AJ-, K-, P-, fase, turno y hosts. Da 0.
- Largo total: 20.269 caracteres (`wc -m`), antes 18.718. No pasa de 30.000.

## Caracteres por sección (`wc -m` por partes)
Qué es 1.212 · Índice 599 · §1 1.948 · §2 385 · §2.1 709 · §2.2 693 · §2.3 5.481 · §2.4 1.946 · §2.5 2.775 · §2.6 1.640 · §2.7 488 · §2.8 1.019 · §3 844 · §4 488.

## Para la presidencia
La cuenta final de ejemplos (R-1) es de la cohesión, con la errata 2.1.3.
