# Encargo de las tres láminas de la Presentación 002

Mismo formato y compuerta que las nuevas de la 001 (`Presentaciones/Presentacion-001/Laminas/LEEME.md`: 1920 × 1080, estilo de pizarra, ningún cuerpo bajo 40 px, x ≥ 2 % del alto). Pocas palabras: se leen desde el fondo. Destino: `Presentaciones/Presentacion-002/Laminas/`. `TR` = `Ejemplos/03-Tradicional/EJ-N7.14-Traspaso-Desde-I5/TRASPASO.md`; `P9` = `Integracion/Pruebas-De-Concepto/PdC-9-Continuar-Sin-Los-Autores/SALIDA.md`; `P1` = `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/README.md`.

## `01-Portada.png`

- Título: «El material de estudio y el sistema que reciben».
- Subtítulo: «Presentación 002 · para un grupo que continúa un sistema hecho».
- Dos partes: «1 · El material» y «2 · Lo que reciben y el tablero que heredan».
- Un rótulo con la etiqueta: `id1-i5`.
- Fuente: Guion.md de la 002, agenda; la etiqueta, `TR` línea 3.

## `31-Lo-que-reciben.png`

Tres columnas o franjas:
1. **Hecho:** I0 (sin etiqueta) · I1 `id1-i1` · I2 `id1-i2` · I3 `id1-i3` · I4 `id1-i4` · **I5 `id1-i5`** (destacada). Fuente: `TR` §1, tabla.
2. **Levantar y comprobar:** `git switch --detach id1-i5`; `bash pruebas/desde-cero.sh … id1-i5 …` (con «…», el resto no entra a 40 px). Debajo, lo que tiene que dar: «96 bien, 0 mal» · «paso 7 en rojo, a propósito» · «salida 0» · «aceptación: 304 verdes, 5 ignoradas, 0 rojas». Fuente: `TR` §4 y firma; `P1` línea 47; `P9` §2, corridas A y B.
3. **Declarado y por hacer:** «D1 HC-9.1 parcial» · «D2 README viejo en i3 e i4» · «D3 dos frases viejas en i5»; «I6: una pieza (HC-10 a HC-14)». Pie: «Se firma después de comprobar». Fuente: `TR` §1 «Los defectos declarados», §3 y «Firma de recibido».

## `32-El-tablero-que-heredan.png`

Un tablero de tres columnas, en el estilo de la pizarra:
- **Hecho:** «E1 a E6 = I0 a I5». Fuente: épicas 1 a 6 de `Presentaciones/Presentacion-001/Plan-Ejecucion-Tradicional.csv`, cuyos nombres coinciden con los incrementos de `TR` §1.
- **Abierto (del traspaso):** cinco tarjetas cortas: «HC-7.3 caso y navegador · C→C», «HC-8.3 y RNF-M.1 · C→C», «HC-9.1 con PdC-1 · A→A», «D2 y D3 · B→B», «ADR propio y CODEOWNERS · tutor→A». La flecha es dueño saliente → entrante. Fuente: `TR` §5.
- **Por tomar:** «E8 · Bloque 1 (I6): una pieza». Fuente: `TR` §3; épica 8 del CSV.
- Franja de abajo: «Leer antes de cambiar · el orden: lo distinto → lo parcial → la pieza». Fuente: T-N7.8.3, §2 (guía 3).
