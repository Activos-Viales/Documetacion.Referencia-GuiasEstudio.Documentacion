Método: barrido, sin cómputo (carta 039 §3; despacho 1328), 9 capítulos y el frontmatter · 2026-12-09 21:0x

# Costura · barrido de la guía 3

**Veredicto: CONFORME, con una corrida ajena sin dueño.** G3-a y G3-b, CONFORMES. Lo único abierto es el rojo de TC-203 a TC-207, que está en EJ-N5.9 (guía 2).

## 1. Remisiones por id

Script con cercos CommonMark; no corregí nada.
- **Anclas:** 44 `<a id>`, sin repetidas. Ningún cerco abierto.
- **Enlaces `](#…)`:** 595, ninguno roto. 385 son locales. Los otros 210 van a otras piezas o al marco: todos los ids existen allí y todos llevan `<!-- etapa 6 -->`.
- **Ids en prosa** (`U-`, `T-`, `EJ-`): 89. Todos existen en `ART`, `Temas/`, `RG/Ejemplos/` o en la pieza. EJ-N7.4 y EJ-N7.11 son (E) y se definen en U-N7.1 (L286 y L180), según `TR` L85 y L92.

## 2. Frontmatter

`00-Frontmatter.md` existe. Sus `traces` (7 U, 25 T y 11 EJ) coinciden con lo escrito: no hay ninguno de más ni ninguno de menos. `related`: `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/` ya existe, así que se cierra el punto «si no existe, se saca» de `Pendientes-Presidencia-G3.md`.

Para la cohesión: `sdk_validado` dice «sin ejemplos con código», pero EJ-N7.7 y EJ-N7.10 traen `verificar.sh` y un programa Python 3.13.5: «sin código compilable».

## 3. Alarma de largo (carta 026, línea 13)

`wc -m` de `###` al siguiente `##`/`###` fuera de código.
- **Ninguna sección pasa de 30.000.** La más larga es T-N7.5.1, con 24.894, seguida de T-N7.3.3 (21.481) y T-N7.4.2 (19.474).
- **Menos de 11.000:** T-N7.6.2 a T-N7.6.6 (7.855 a 9.891) y T-N7.1.2 y T-N7.1.4 (unos 9.200). Son cortas por diseño (decisión 8 de la 1151).
- **Capítulos:** U-N7.3 tiene 62.534 y U-N7.6, 62.014.

## 4. Lo que queda en el texto (presidencia y commit)

- **«pendiente de corrida» y «A CONSTRUIR (11xx)»:** no queda ninguno. El «A CONSTRUIR» de 00-Como-Leer L109 explica la marca: no la usa.
- **Comentarios a la presidencia:** ninguno. Los comentarios son todos `etapa 6`.
- **SIN VERIFICAR (7), todos con motivo:**
  - Windows: U-N7.3 L291;
  - macOS: U-N7.3 L442 y U-N7.5 L170;
  - el dibujo del `gantt`: U-N7.7 L20 y 00-Como-Leer L82 (1165);
  - el rojo de TC-203 a TC-207: G3-Pruebas L113 y la tabla 8.1.
- **Al hacer el commit, 10 revisiones:**
  - «revisión del commit que agrega el ejemplo»: U-N7.3 L90, L215, L442 y L571;
  - «revisión al confirmar»: G3-Pruebas L48, L75, L104 y L134;
  - U-N7.5 L82 (EJ-N7.8; la anterior es `7cbcc15`);
  - U-N7.1 L284: el comentario ya puede decir `7cbcc15`.
- **El render de mermaid** de T-N7.3.1 y U-N7.6 queda SIN VERIFICAR por la decisión 3, pero el texto no lo marca: sólo marca el `gantt`. Va a la 1165.
- **TC-203, TC-205, TC-206 y TC-207 en rojo:**
  - el dueño es EJ-N5.9 (G2-c);
  - `Pendientes-Presidencia-G2.md` no lo recoge, y `SALIDA.md` de EJ-N5.9 sólo los tiene en `Passed` (L241, L251, L544 y L554);
  - lo asiento en `Cohesion/Corridas-Pendientes.md`;
  - si se corre, pasan a «sí» HC-2.3 a HC-2.5 en 8.1 y cambia el párrafo de 8.4 (L113).

## 5. A la cohesión

**Paráfrasis entre capítulos** (tramos de 14 palabras compartidos):
- U-N7.6 L10 pone entre comillas «documentación y registro de avance al día», que es la paráfrasis de `PA:L239`. U-N7.2 cita `FPT:L1564` (U-N7.2 H12). Va la cita literal.
- La frase «Con C … lado a lado en la tabla B ↔ C de la guía 5 (U-N8.1)» se repite en 00-Como-Leer L58, U-N7.4 L65 y L413, U-N7.5 L78 y U-N7.6 L77, L194 y L654.
- La definición de terminado, puntos 2 y 3, aparece en U-N7.4 L207 y L234 y en U-N7.5 L434. Es una cita: se mira si alcanza con remitir.
- El glosario («un requisito es una condición…») está en U-N7.1 L259 y U-N7.3 L297. El entregable de la tarea 1 está en U-N7.1 L37 y U-N7.3 L166.
- No se lista lo repetido por diseño (apertura y fuentes por capítulo, carta 026).

**De `Pendientes-Presidencia-G3.md` «Para la 1163»:**
- `MR` §7 y §9: U-N7.1 H5, U-N7.2 H10, U-N7.4 H9 y 00-Como-Leer H4;
- U-N7.7: el enlace de mermaid repetido y la fecha en las tres «Fuentes» (H11, rechazado en parte);
- el campo 1 de la plantilla de la guía 2: dice «historias del período» y debe decir «compromiso».

**Erratas a la 2.1.3:**
- `ART:L1011-L1013`: las preguntas identificadoras de T-N7.6.1 a T-N7.6.3 contienen «Sprint», el término (U-N7.6 H7, rechazado por la carta 019 §1.2);
- las preguntas de `ART` de T-N7.2.1 y T-N7.2.3 contienen el término (U-N7.2, escritura, G1);
- N7/T07 y R5 §1.4 omiten «necesariamente» en la cita del mapa simple (U-N7.4, escritura, punto 2);
- aparte, para la errata de la lámina LC-00 y no de `ART`: la diferencia de B8 (00-Como-Leer, escritura, punto 3).

**Propuestas de G4 (lectura crítica, PP-2) sin aplicar:** ninguna. U-N7.1 H12, U-N7.2 H5, U-N7.3 H8, U-N7.5 H2 y G3-Pruebas H11 se aplicaron. El único resto es el `README.md` de EJ-N7.5 («secciones 1 a 3», U-N7.2 H5). Lo dejó G3-a con motivo: el capítulo lo presenta como variante.

**Revisión cruzada:** LG-03 remite a T-N8.1.1 y los capítulos a U-N8.1 (00-Como-Leer H12 los une).
