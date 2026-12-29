# ID-2 · B · Escritura (1158, punto 2)

9/12, sin cómputo: sólo `git` de lectura (`tag -l`, `ls-tree`, `show`, `diff --stat`, `for-each-ref`). Ningún contenedor.

## Qué dejé

- `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/README.md`: 10.965 caracteres (`wc -m`), una sola pieza. Sin código copiado: el código va por `id1-i1` (`fd95a76`) e `id1-i2` (`09991a8`), etiquetas livianas (`for-each-ref`), y por la ruta de EJ-N4.20 leída en la etiqueta.
- Creé la carpeta `ID-2-Misma-Porcion-B-Y-C/` (no existía: `ls`). `C-Con-SDD/` y `Comparacion.md` los enlazo y **todavía no existen** (`test -e`): son de los puntos 3 y 5. Si no llegan, la revisión saca esos dos enlaces.

## Decisiones técnicas (se avisan)

1. **Sumé EJ-N7.8 y EJ-N5.9** a EJ-N7.6, 7.7 y 7.9 del despacho. EJ-N7.8 es «ítem de la lista» de `NI` §5.4; EJ-N5.9 es el paso 13 del descenso (EJ-N7.6, L192) y la tarea HC-2-t6. EJ-N6.3 va con su salvedad: muestra la rama y el merge, y su `SALIDA.md` L32 dice que el PR «se captura con la publicación». No dice que haya revisión: la fila dice «integración».
2. **Sólo `id1-i1` e `id1-i2`** (decisiones 4 y 7). `git tag -l 'id*'` trae también `id1-i3` e `id1-i4`: no se enlazan, porque son de la 1328. El texto dice «la carpeta de ID-1 sigue creciendo después de I2», sin anunciar pendientes (026 §3, regla 8).
3. **Tabla «De la tarea al código»:** HC-2-t1 a t8 (EJ-N7.9 §3) contra los proyectos de `id1-i2` (el `.slnx` en la etiqueta) y los números de `SALIDA-I2.md` §2. `git diff --stat id1-i2 HEAD -- Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos` sale vacío: EJ-N4.20 no cambió después de la etiqueta. Igual se pide leer en la etiqueta.
4. **HC-2 y HC-3 se comparan; HC-1 y HC-4 quedan sin par** (`ID-2.alcance.md` §2). B no se instrumentó para medir tiempos: no lo pongo en el README (026 §3, regla 8). Le toca a `Comparacion.md`.
5. **Siglas** E1, E2, HC y las líneas, con el título del marco (`MR` L74-L75, §7). Las anclas de la bitácora van sólo en comentarios `<!-- etapa 6 -->` (regla 9).

## Ausencias, con su evidencia

- **Las tareas de HC-3:** EJ-N7.9 baja sólo HC-2 (su README, «Escenario» y «Cómo se usa» 4). Lo busqué en `Ejemplos/03-Tradicional/` con `grep -rl 'HC-3'`: está en EJ-N7.5 a 7.8, nunca como tareas; EJ-N7.9 no la nombra.
- **OpenAPI en `id1-i2`:** el README de ID-1 en la etiqueta lo dice (L229). `git grep -i 'openapi\|swagger' id1-i2 -- …EJ-N4.20…/src` no trae nada.
- **HC-1 por la API:** `SALIDA-I2.md` §3, en la etiqueta.

## Lo que no resolví (para la presidencia y la 1163)

- **El plan de pruebas lleno de B.** `G3-Pruebas.revision.md` H3 lo asigna a `B-Tradicional/` (1158). El despacho no lo pide («un `README.md` con los artefactos del método»), y rige. Escribí la fila de EJ-N5.9, no un plan. Si va, es una pieza nueva con su `SALIDA.md`: a la 1163 o a la errata.
- El `related` del frontmatter de la guía 3 ya apunta a una carpeta que existe (`Pendientes-Presidencia-G3.md` L36).
