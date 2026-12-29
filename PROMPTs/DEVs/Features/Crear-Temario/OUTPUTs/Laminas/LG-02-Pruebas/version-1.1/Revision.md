# LG-02 · Revisión (carta 014, §3.2) · 2026-12-08

Revisé: `LG-02-pantalla.png` entero, recortes del PNG de impresión (`recortes/rev-*.png`), `verificar_lg02.py` (**verde**: 11 controles y lo privado; largos UNI 150 < DOB 390 < PROC 890 < PG 975 < E2E 2410), el concepto (`BR/Guias/02-Pruebas/Trazado.md` §6), `ART` 2.1 §5.2.1 y LG-01 (la hermana).

**Sin hallazgos en:**
- **Lo privado:** cero coincidencias en la definición, el SVG y el LEEME.
- **Los 19 elementos:** están todos, con su texto exacto.
- **Las cifras de `ART`:** «201 y 400» (U-N5.3), «fecha y autor» (U-N5.4), «seis puntos» (T-N5.6.3), «stub, fake o mock» (T-N5.2.2), la frase de la pirámide (T-N5.1.3) y «.NET 10» (`ART:L132`).
- **Lo que enciende cada sonda:** coincide con T-N5.1.4.
- **El cartel:** se lee en 30 s.
- **La familia:** el encabezado, el cartel verde, la paleta, la calzada y el rótulo son los de LG-01 y LC-00.

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección |
| --- | --- | --- | --- | --- |
| H1 | P1 | **El recorrido no tiene orden visible.** Las 13 preguntas no llevan número, y el ojo no sabe adónde ir después del cartel. La n.º 1 está en la leyenda (abajo a la derecha), la 2 en la regla (abajo al centro), la 3 en el cabezal de más a la derecha y la 9 a la 12 en la escalera. LG-01 numera su recorrido con círculos y lo explica en la leyenda («círculo = paso del recorrido»). | Pantalla; definición `S-*` (L574–L652), `E13`–`E16`, `REGLA` (L885), `LEY` (L980) | Un círculo numerado del 1 al 13 junto a cada pregunta, tomado de la columna «#» del trazado §6, con el estilo de LG-01, y su renglón en la leyenda. No es contenido nuevo. |
| H2 | P2 | **La flecha de dependencia no está en la leyenda.** Dentro del núcleo bajan en el mismo sentido dos clases de flecha: las negras («depende de») y las rojas (las sondas). La leyenda sólo explica las sondas. | `recortes/rev-e2e-horizontal.png`; `LEY` L980 | Sumar «flecha gruesa = depende de», el texto de la leyenda de LG-01. |
| H3 | P2 | **El tramo horizontal de la E2E se lee como un conducto entre las capas externas** (Panel → WebAPI → Infrastructure), y G1 §6 no tiene esa unión. Después baja al núcleo por fuera de la columna de Infrastructure, y su punta en Domain queda a unos 50 px (en pantalla) de la de PostGIS. Respuesta a la pregunta del LEEME sobre A2: **no** se lee como «entra por el Panel y pasa por todas». | `recortes/rev-sondas-capas.png` y `rev-e2e-horizontal.png`; `SONDA-E2E` L1292 | Que ninguna línea una por dentro las capas externas. Una opción: la sonda baja recta por el Panel hasta Domain, y WebAPI e Infrastructure se encienden con una llave punteada «la E2E las ejercita todas», sobre las tres, por encima de la calzada. Si cambia el largo, que siga siendo el mayor (el verificador lo controla). Separar las puntas tanto como las demás. |
| H4 | P2 | **La flecha de C llega a la historia.** La pastilla «C: el caso sale de la spec» apunta a «Historia: dado, cuando, entonces», y eso contradice a C: `ART` §5.2.1, en la metodología, dice «de la historia y la tarea 8 (B) o de la spec y la matriz de U-N8.4 (C)». Además, el escalón 12 se corta en tres flechas: «… entonces → Matriz criterio → / caso». | `recortes/rev-bifurcacion.png`; `E12` L374; `BIF-C>E12` L1133 | Partir el escalón 12 en dos cajas, «Historia: dado, cuando, entonces» y «Matriz criterio → caso». B llega a la historia y C a la matriz. El texto del elemento 12 no cambia. |
| H5 | P2 | **La cinta no muestra su condición.** `ART:L914` dice que en U-N5.8 «la parte de CI, opcional condicionada (U-N6.6)». La cinta va llena, y la leyenda de la misma lámina dice «Línea llena: esencial». | `CINTA` L1075; pantalla, abajo | Dejar el texto 17 literal y marcar la condición con el lenguaje de la leyenda: el riel punteado, o, en chico, «opcional condicionada (U-N6.6)», que sale de `ART`. |
| H6 | P3 | **El cabezal de la E2E lleva borde lleno,** aunque la sonda es opcional y va punteada. | `recortes/rev-cabezales.png`; `S-E2E` L574 | Borde punteado en `S-E2E`, coherente con la leyenda. |
| H7 | P3 | **El «·» queda colgado** al final del nombre de cada capa («Panel ·», «Application ·», «Domain ·»). Es el mismo caso de H4 en la revisión de LG-01. | `recortes/rev-e2e-horizontal.png`; `PANEL` L702, `APP` L816, `DOM` L841 | Seguir lo que decida el aplicador de LG-01, para que las hermanas queden iguales (A13). |
| H8 | P3 | **La familia con LG-01:** allá el artefacto va en una pastilla oscura y acá en negrita, después de «→». | Pantallas de LG-01 y de LG-02 | Una sola convención entre las hermanas. Si se adopta la pastilla, cuidar el ancho de los cabezales. |
| H9 | P3 | **Sobra aire:** la caja de la regla 9 está casi vacía y la escalera deja unos 450 px libres al pie. | Pantalla, Z1 y Z2, abajo | Usar ese lugar para H1 y H2, y achicar la caja de la regla o agrandar su texto. Si sobra, acercar el semáforo a la sonda unitaria. |

## Respuestas a «Para la revisión» del LEEME

- **A6 (la pregunta 9 sólo en el escalón 13):** se acepta. Con H4, el escalón 12 queda dividido, y la pregunta sigue bien en «Terminado».
- **El cable gris (A4):** no se confunde con una sonda. Mide 5 px gris contra 16 px rojo, y la leyenda dibuja la sonda en rojo. No hace falta cambio.
- **La E2E (A2):** ver H3.
- **El aire al pie:** ver H9.
