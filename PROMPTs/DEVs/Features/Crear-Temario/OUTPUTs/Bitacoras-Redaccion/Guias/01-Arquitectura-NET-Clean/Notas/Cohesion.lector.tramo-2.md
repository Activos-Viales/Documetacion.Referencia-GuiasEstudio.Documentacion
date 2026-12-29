# Cohesión · lector · guía 1, tramo 2 de 12 (U-N1.10, U-N1.2, U-N1.3)

Fase 1163, 10/12. Leídos como el pasante, en ese orden, más `TR` §1-§2, `PLAN` §4.2, `Aplicacion-Cruces.md` y `Pendientes-Presidencia-G1.md`. Sin editar.

| # | Tipo | Archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | VOC | U-N1.10:L1062-1075, L1010; U-N1.3:L116, L310 | v3: `ITramoRepository` en Application, síncrona; U-N1.3: en Domain, async. L1010: «En U-N1.3, el alta pasó a pedir interfaces: `ITramoRepository` en vez de `TramosEnMemoria`» (allá son `AltaDeTramoHandler` y `TramoRepositoryEnMemoria`) | L1010: avisar que v3 es reducida y pone el puerto en Application; remitir a U-N1.3:L263 («en el proyecto que la usa, o más adentro») |
| 2 | NE | U-N1.3:L508 | «La pregunta siguiente… ([T-N1.4.1])» | Lo siguiente es el cierre (`TR` §2, cap. 7): el puente va a T-N1.10.4 |
| 3 | NE | U-N1.10:L328 vs L1344, L1618 | «su tercer caso: … se estudia entero en T-N1.10.7» / «el tercero se estudia en U-N3.4» | L328: «en U-N3.4» (U-N3.4:L32 ya dice «viene de T-N1.10.7») |
| 4 | REM | U-N1.10:L651; U-N1.3:L80 | «Por qué esconde lo que la clase necesita es de T-N1.3.1»; T-N1.3.1 repite la cita del localizador y remite a T-N1.10.5 | Remisión circular sin el porqué: una línea en T-N1.3.1, que es la dueña; T-N1.10.5 remite sin la cita |
| 5 | VOC | U-N1.10:L482, L488, L601; U-N1.3:L463, L474 | *dispose* = «libera» / «descartar» | Un solo término («descartar», definido en U-N1.3:L463), al glosario |
| 6 | VOC | U-N1.10:L8; U-N1.2:L8; U-N1.3:L8 | «perfiles A, B y C… en C1, B es el método tradicional y C, SDD» | Remitir a la advertencia del marco (`Marco-De-Referencia.md`:L133, «tres usos distintos») |
| 7 | NE | U-N1.10:L17 | «Queda anotado como deuda del temario» | Es bitácora (regla 1): se quita; la deuda va a `ERR` |
| 8 | NE | U-N1.2:L35 | «(`ARQ` §2.1, L255)» | La sigla se define recién en L256 (Fuentes): explicarla en el primer uso, como U-N1.3:L66 |
| 9 | PAR | U-N1.10:L660; U-N1.3:L463 | Dos definiciones del ámbito (*scope*) | U-N1.3 remite a T-N1.10.5 |
| 10 | NE | U-N1.3:L360 | «en el bloque hay que sumar uno» | Usar los números del bloque o sacar del bloque la línea de la ruta |
| 11 | NE | U-N1.2:L64, L480; U-N1.3:L653 | «`SALIDA.md`, «Lo que sirve a quien escribe»» | El título de `RG/` le habla al autor: lo decide la presidencia (`RG/Ejemplos` no es de esta fase) |

**REM.** No hay remisiones rotas. Se corrió `grep -on '](#…)'` en los tres archivos y, por cada id, `grep -rl 'id="<id>"'` en `BR/Guias/`. Los `#mr-*` están en `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`. Cada `T-N…`/`U-N…` nombrado tiene su `<a id>`.

**PEND (Pendientes-Presidencia-G1).**
- U-N1.10, H12, `Ripio`: hecho. `grep -c Ripio` da 0 en los tres archivos.
- `EJ-N1.22/SALIDA.md` L32, «cuatro compilaciones»: hecho. `RG/` dice «cinco».
- El hash de EJ-N1.14 (U-N1.3:L24, `264647b`): hecho. Coincide con `git -C RG log -1` de su carpeta. También coinciden `aa7a889` (EJ-N1.21, .22, .11) y `264647b` (EJ-N1.2, .7).
- U-N1.2, `883da15`: ya no aplica (0 menciones).
- U-N1.2, anclas `001`/`DET`/`N` a la vista: hecho (0 fuera de comentarios).
- U-N1.2, el mermaid (L49): vigente. El dibujo SIN VERIFICAR (1165).
- Las marcas E, E\*, AC y Ext sin explicar (U-N1.10:L22, L69, L466; U-N1.2:L311): vigente. Va la línea de la apertura.
- Las anclas del Plan: hecho. `PC`, `PA`, `PG` y `ART` aparecen sólo dentro de `<!-- etapa 6 -->`.

**Los tres más graves:** 1 (el mismo puerto con dos lugares y dos firmas, y una cita de U-N1.3 que no es cierta), 2 (el hilo salta el cierre que viene) y 3 (dos destinos para el tercer caso de EJ-N1.22).
