# Borrador del despacho de la fase 1161 (anexo de la carta 019) — P, la versión preliminar de las guías 1 a 3

- **La pieza.** La preliminar para la reunión de quien pidió con los pasantes. Su fila en `PLAN` §6.1 dice: «Recorte de las guías 1 a 3 revisadas, marcado «preliminar»… (planificador 50 y 51)» (`DEV:L451`). Quien pidió agregó: «Se arma con lo ya revisado y no se publica sin mi revisión» (`CT/Redaccion-Guias-Y-Ejemplos.md` L97). La revisión de quien pidió es la 1162, que no tiene vencimiento.
- **TR:** se usan los tres trazados: TR-G1, TR-G2 y TR-G3 (`BR/Guias/0n-…/Trazado.md`). De cada uno se leen §1, §2 y §7, y de §3, sólo la marca PPS y los ejemplos.
- **Base:** sin cómputo; 160 ktok (tope 200), 1 h, opus high.
- **Es una fase de armado:** no escribe capítulos, no edita ninguno y no corre ejemplos.

## Lo que ya está escrito y la fase usa

- **Guía 1:** `BR/Guias/01-Arquitectura-NET-Clean/`, con 37 `U-N*.md` (las 41 filas de TR-G1 §3, contando los partidos), `H-1.md` y `Anexo-Mapeos.md`, después de las costuras (1234) y de lo que le faltaba (1236).
- **Guía 2:** `BR/Guias/02-Pruebas/U-N5.1.md` a `U-N5.8.md`. **Hoy no existen** (`ls`): los escribe la 1149 (U-N5.1 a U-N5.7), y la 1221 escribe U-N5.8 y la parte 4 de T-N5.4.2.
- **Guía 3:** `BR/Guias/03-Desarrollo-Tradicional/U-N7.1.md` a `U-N7.7.md` y el capítulo 8, que no tiene id. **Hoy no existen:** los escribe la 1151, sobre la errata 2.1.3.
- **Láminas:** `CT/OUTPUTs/Laminas/LG-01-…/LG-01-pantalla.png`, `LG-02-…/LG-02-pantalla.png` y `LG-03-…/LG-03-pantalla.png`. Son pizarras pendientes de la 1188, así que van rotuladas «borrador».
- **El caso:** `BR/01-Marco-De-Referencia/Caso-De-Estudio.md` (30.729 caracteres), que la guía 1 usa como dato.

## El recorte (propuesta del borrador)

La guía 1 sola mide unos 1,77 M de caracteres. Un documento por guía, en este orden:
1. **El rótulo**, al principio del documento y en la primera línea de cada capítulo: «PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.»
2. **«Cómo leer esta guía»** (≤ 3.000), escrita desde TR §1: para quién es, qué deja, qué hay que saber antes, la ruta RL-1 y qué es la marca PPS.
3. **La lámina** (el PNG de pantalla), con su explicación en texto.
4. **El índice completo** (TR §2), con la marca PPS de cada capítulo y la indicación de cuáles van enteros.
5. **La apertura de cada capítulo** (el bloque `## U-…` hasta el primer `###`), sin cambios.
6. **Un capítulo entero por guía:**
   - G1: U-N1.1, el del piloto (48.187 caracteres);
   - G2: U-N5.1, el dueño de T-N5.1.4 («la prueba depende de la capa»);
   - G3: U-N7.3, la historia de usuario, que la guía 6 espera.

   Son los de la prueba de identificación (P-5).

Además, un `LEEME.md` común (≤ 4.000): qué trae, qué falta (guías 4 a 7, complementos, integración), la ruta RL-1 y el caso como anexo, sin cambios.

**Dónde va:** en `BR/Preliminar/` (no existe todavía). Lleva `LEEME.md`, `Guia-1-Preliminar.md`, `Guia-2-Preliminar.md`, `Guia-3-Preliminar.md`, `Caso-De-Estudio.md`, `Images/`, `Prueba-Identificacion.md`, `armar.sh` y `Notas/`. **Nada va a `RG/`:** es público, y publicar es la 1165, después de la 1164. Tampoco va al `.Documentacion` versionado. Ni commit ni push.

## Los roles

1. **Armador (con un script, sin cómputo).** Escribe `BR/Preliminar/armar.sh` (bash, awk y sed; no instala nada), que se puede volver a correr. El script:
   - extrae las aperturas y copia los tres capítulos enteros;
   - quita los comentarios HTML que están fuera de los bloques de código (`<!-- etapa 6 -->`, `<!-- presidencia -->` y marcas);
   - convierte en texto cada enlace a un ancla que no entra en la preliminar: «(en la guía completa: T-…)». (U-N1.1 enlaza `#t-n1-0-1`, `#t-n1-6-3`…);
   - copia los PNG a `Images/`.

   **Las comprobaciones** van con su salida en `Notas/Armado.md` (≤ 3.000):
   - los caracteres de cada documento, medidos con `wc -m`;
   - el rótulo, con `grep -c`: capítulos más uno;
   - ningún enlace roto;
   - ninguna ancla de la bitácora fuera de un bloque de código (`PC:L`, `ART` L, `K-`, `P-`, `PN-`, `AJ-` ni ids de fase);
   - ningún host propio (regla 10) ni repositorio privado de `VIS`.

   No corrige capítulos: lo que encuentra va a `Notas/Preliminar.hallazgos.md`, para la 1163. Una fuente privada nombrada se quita de la copia (P0).
2. **Redactor de las entradas** (un agente, con V-EDM, V-ACA y V-NOV). Escribe:
   - `LEEME.md` y las tres «Cómo leer esta guía», desde TR §1 y §2;
   - `Prueba-Identificacion.md` (≤ 4.000): para cada capítulo entero, las preguntas identificadoras de sus secciones con el concepto oculto (G4), sin las respuestas. Va aparte, fuera de los documentos de las guías.
3. **Revisor** (V-EDL, V-NOV y V-NET como revisor del foco, que no armó). Lee lo armado como lo leería el pasante y comprueba:
   - el rótulo;
   - que cada apertura se entienda sola;
   - que nada prometa un capítulo que no está;
   - que no haya nada de la bitácora ni nada privado.

   **La revisión, con G4 como lectura crítica (PP-2):** umbral PROPUESTA; no aprueba ni rechaza. Escribe `Notas/Preliminar.revision.md` (≤ 5.000), con hasta 12 hallazgos de P0 a P3.
4. **Aplicador.** Aplica en el script y en las entradas, vuelve a correr `armar.sh` y las comprobaciones, y escribe `Notas/Preliminar.aplicacion.md` (≤ 3.000).

## Lo común

- **Imágenes y cómputo: ninguno.** Ni `docker run`, ni compose, ni turno, ni nombres `guias-`; ningún contenedor ajeno.
- **Al terminar no queda nada encendido:** `docker ps --filter name=guias-` no muestra nada de la 1161, y no queda ningún volumen suyo.
- **La regla del largo:** las 13 líneas de la carta 026 §3.
  - En las entradas nuevas valen las líneas 5, 8, 9 y 10: la fuente completa una vez, sin avisos a la presidencia, las siglas explicadas o remitidas al marco, y las preguntas con su pista.
  - La 13 se informa por capítulo entero: las secciones de más de 30.000 caracteres se señalan.
- **En `RG/` no va nada de la bitácora,** y esta fase no escribe nada en `RG/`.
- **Carta 019:** lector novel (§1.4); fuentes privadas y hosts (§1.5); el Plan de Trabajo se cita (§5).

## Las decisiones de quien pidió

- **P-1** está aprobada y no toca las guías 1 a 3. **P-4** y **P-6** tampoco las tocan.
- **P-2 (QGIS), P-3 (ryuk) y P-7 (`Guides/RestAPI`):** la preliminar copia lo que dejaron la 1145 y la 1150, la 1149 y la 1146, con respuesta o sin ella, y no corre nada.
  - Si la respuesta llega después, la preliminar se rearma con `armar.sh`.
  - Sin respuesta, las líneas SIN VERIFICAR o «Ext pendiente» quedan como en el capítulo (plan B de `Propuestas-Prerrequisitos.md`).
- **P-5 (pasantes para G4):**
  - si la respuesta es sí, `Prueba-Identificacion.md` va con la preliminar, y el umbral se fija con las respuestas de los pasantes;
  - sin respuesta, el archivo queda en `BR/Preliminar/` sin entregarse, G4 sigue como PROPUESTA y la pregunta se repite en la 1164 (`Propuestas-Prerrequisitos-C.md`, fila 19).

## El cotejo (contra TR §3 y §8)

- **G1:** las 41 filas, más H-1 y el anexo, entran con su apertura (H-1 y el anexo, con el título y una línea). U-N1.1 va entera.
- **G2:** U-N5.1 a U-N5.8 entran con su apertura. U-N5.1 va entera.
- **G3:** U-N7.1 a U-N7.7 y el capítulo 8 entran con su apertura. U-N7.3 va entera.
- **Ejemplos:** ninguno se construye ni se corre.
  - U-N1.1: EJ-N1.1 (E), en Lab-Documentos, que es público.
  - U-N5.1: no tiene ejemplos con sede; usa EJ-N1.13 y EJ-N1.17 por id.
  - U-N7.3: EJ-N7.3 (E), y EJ-N7.5, EJ-N7.6 y EJ-N7.7 (AC, de la 1151).
  - Por id, sin enlace a `RG/`, que no está publicado.
- **TR-G3 §8.5** (la preliminar espera la guía 3): cubierto por 1161 ← 1151.

## Para la presidencia

1. **Cargar la dependencia 1161 ← 1236,** que ya pide la 1234.
   - Hoy la 1161 sólo pide la 1151 y la 1221, y la guía 1 queda «revisada» recién con la 1236.
   - En el plan, la 1236 cierra 15:26 y la 1161 abre 17:45: sin la dependencia, un atraso de la 1236 no la frena.
2. **Decidir el recorte y los tres capítulos enteros** (la propuesta de arriba). Descartada: la parte esencial de la ruta PPS (en la guía 1 casi todo es esencial).
3. **El formato:** Markdown con los PNG. Para un PDF hace falta cómputo, con turno y con `mcr.microsoft.com/playwright:v1.62.1-noble`, ya en i9dev, imprimiendo un HTML. Pasar el Markdown a HTML pide un paquete de npm, que es software de terceros: es una pregunta a quien pidió, sólo si en la 1162 pide el PDF.
4. **¿Va el código de los ejemplos de los tres capítulos enteros?** `RG/` no está publicado. Lo decide quien pidió en la 1162. U-N1.1 sólo cita Lab-Documentos, que es público.
5. **El aviso de la 1162 a quien pidió y a Mi-Claudia** con los archivos, no sólo la ruta, y sin fecha; P-5, en mensaje aparte.
6. **Las láminas LG-01 a LG-03** dependen de la 1188: si la 1188 cambia algo, la preliminar se rearma.
7. **El reparto de los 160 ktok:** armador, 25; entradas y prueba, 50; revisor, 40; aplicador, 20; hilo, 25. SIN MEDIR.
