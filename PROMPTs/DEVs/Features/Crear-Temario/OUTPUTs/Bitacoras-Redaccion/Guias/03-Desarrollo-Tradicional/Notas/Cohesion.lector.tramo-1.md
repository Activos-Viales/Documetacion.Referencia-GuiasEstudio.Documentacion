Lector · guía 3, tramo 1 de 2 (fase 1163, 2026-12-10): 00-Como-Leer, U-N7.1 a U-N7.4. Sin editar. MR = `01-Marco-De-Referencia/Marco-De-Referencia.md`.

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | VOC (dec. 13) | U-N7.1:L68; U-N7.3:L189 | «el ciclo SDD estándar parte de una funcionalidad» | «SDD (Spec Kit)». El despacho §3 sólo nombra U-N7.5: `grep -n -i "SDD estándar"` en los 5 archivos da 2 |
| 2 | PEND, vigente | MR:L190, L192, L246 | «Parte del mismo descenso de producto que B»; «sale de una historia del Sprint» | Errata de MR §7 y §9: choca con 00-Como-Leer:L58, U-N7.2:L70 y U-N7.3:L77. `grep "MR §7\|B8"` en `ERR`: 0, sin fila |
| 3 | PEND H12, vigente | U-N7.3:L522 frente a U-N7.4:L207 | «2) regla en la capa de aplicación con pruebas unitarias» / «2. Su regla de negocio está implementada…» | El mismo punto 2, «textual» de dos maneras (paráfrasis del índice y Anexo B), como U-N7.6:L10. Citar el Anexo B en todas |
| 4 | PAR, contradicción | U-N7.3:L204 frente a U-N7.2:L84-L88 | «Leé las secciones 1 a 3 de `Idea-Inicial.md`» | U-N7.2 deja la sección 1 al final para no resolver copiando. Alinear U-N7.3; el `README.md` de EJ-N7.5:L23 va a `Corridas-Pendientes.md` |
| 5 | PAR, copia entera | U-N7.4:L73-L118, L229-L255, L421-L451; U-N7.3:L372-L401 | secciones 1 a 4 de `TAREAS-HC-2.md`; el `verificar.sh` de EJ-N7.7 | Carta 026 §3, l. 3: dejar la tabla t1-t8 y remitir por ruta a `Ejemplos/03-Tradicional/…`. Decide el crítico: U-N7.3 dice que va entero porque no es archivo |
| 6 | VOC | U-N7.1:L265; U-N7.4:L53, L177 | `JG` y `GJ`, en `19fa5b9` | Dos siglas casi iguales para dos guías de Jira, y otra revisión de Lab-Documentos (el resto, `82b2fe1`: 5 veces). Sigla distinta y revisar la revisión |
| 7 | NE | U-N7.1:L284 frente a 00-Como-Leer:L60 | «se corrigen en U-N7.6 y T-N7.5.1» | El refinamiento es T-N7.5.2: alinear |
| 8 | NE | U-N7.2:L18 | «HC-1 a HC-8» | HC-1 a HC-9, como en 00-Como-Leer:L75 y U-N7.3:L17 |
| 9 | PAR, menor | 00-Como-Leer:L128; U-N7.3:L36; U-N7.4:L191 | «período», definido tres veces | Está en MR §9: una línea y `#mr-glosario` |
| 10 | REM, etapa 6 | U-N7.3:L404 (y L407, L439, L558) | «01-Marco-De-Referencia/ todavía no está en RG/» | Sigue sin existir (`ls RG/01-Marco-De-Referencia`). Para el armador |
| 11 | REM, etapa 6 | U-N7.1:L284; U-N7.3:L90, L215, L442, L571 | «revisión del commit que agrega…» | mapa-simple: `git -C RG log -1` da `7cbcc15`, como U-N7.1:L242. Para el armador |
| 12 | PEND, vigente | 00-Como-Leer:L62 | «la diferencia de B8 va a la errata de LC-00 (cohesión)» | `grep B8` en `ERR`: 0. Sin fila: al crítico |
| 13 | PEND, ya no aplica | `00-Frontmatter.md`:L23 | `related`: `…/B-Tradicional/` | Existe en `RG/Integracion/ID-2-…/`: queda |
| 14 | PEND, tramo 2 | U-N7.7; campo 1 de la plantilla de la guía 2 | — | No los lee este tramo |

**Ausencias comprobadas.**
- REM: 72 ids remitidos y todos resuelven (`grep -rl 'id="<id>"'` en `BR/Guias/` y `01-Marco-De-Referencia/`). Los 4 duplicados están en `Trazado.md` y en `Notas/diffs/`.
- V2: 0 coincidencias fuera de comentarios, con el bloque del despacho y Python.
- Anclas de la bitácora fuera de comentarios: 0.
- Ninguna sección pasa de 30.000; la mayor es T-N7.3.3, con 21.482 bytes.
- Para la 1397: nada.

**Las tres más graves.** La 1, porque V1 la marca en `RG/` y el despacho no la tiene. La 2, porque el marco contradice a cuatro capítulos sobre la línea C. La 4, porque el ejercicio de EJ-N7.5 se resuelve copiando.
