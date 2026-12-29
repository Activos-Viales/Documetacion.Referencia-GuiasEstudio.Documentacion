# Informe del redactor de bloques de la 2.1 (fase 1134, carta 006)

Fecha: 2026-12-08. Molde: `ART` §0, la subsección de N12 y la de N9, leídas en `ART-2.0.copia.md`. `ART` no se tocó.

## Bloques

| Archivo | Caracteres | Contenido |
| --- | --- | --- |
| `Bloque-N13.md` | 23.265 | `#### N13 — Aplicaciones móviles con UICascaron`: propósito, 8 unidades, 32 temas, metodología, contradicciones, versiones y documento de la guía |
| `Bloque-CATALOGO.md` | 5.928 | Carpetas (`01-Clean`, `06-Capa-IA`, `07-Movil`), anexo de mapeos, fila N13 de existentes, ids nuevos de «A CONSTRUIR» |
| `Bloque-FUENTES.md` | 10.138 | Parte 1: 23 filas de siglas para §0. Parte 2: 13 filas para §11 |

## Ids por bloque, comparados con la fuente

| Bloque | Fuente | Ids | Resultado |
| --- | --- | --- | --- |
| N13 | N13 §4 y §5 | U-N13.1 a .8; 32 T-N13; EJ-N13.1 a .15 | Iguales [E1: `diff` de los ids: 8 y 32; las 15 EJ, con la forma abreviada de `ART` («EJ-N13.1, 13.2»)] |
| CATALOGO | `ENM-D` D1, D6-D11, D14; `ENM-E` E8; `ENM-F` F-4, F-6; N13 §5 | 28 nuevos: EJ-N1.20-22, EJ-N2.14-17, EJ-N3.16, EJ-N4.19-21, EJ-N12.25-26, EJ-N13.1-15 | Iguales a la fuente |
| FUENTES | Siglas de `ENM-D`, `ENM-E`, `ENM-F` y N13 §0 | 23 filas | `grep -c` = 0 en la copia de la 2.0, salvo `KAI-Chat` y `KAI-Build` (ya en §10, sin archivo) |

Ningún id nuevo está en `ART` [E1: `grep -c` sobre la copia y sobre `ART` en curso, 2026-12-08: 0 para U-N13, T-N13, EJ-N13 y cada EJ nuevo de las enmiendas].

Ayuda para la cuenta de la presidencia (no es la cifra final): 28 ejemplos nuevos, 16 AC (8 de `ENM-D`, 3 de `ENM-E`, 2 de `ENM-F`, 3 de N13), 4 E, 6 E\* y 2 Ext, todos de N13. Sobre 168 de la 2.0: 196 en total, 96 AC, 68 E, 25 E\*, 4 Er y 3 Ext.

## Lo que no pude trasladar tal cual, y por qué

1. **Carpeta de la guía 7.** N13 §5 propone `07-Aplicaciones-Moviles-UICascaron/` (`PLAN:L319`), que es la carpeta del documento de la guía. La de los ejemplos es `Ejemplos/07-Movil/` (`PLAN:L324`), la que nombra la carta. Va esta, y la otra queda como carpeta del documento.
2. **`MS-HOST` tiene dos significados:** en `ENM-D` es *generic host*, y en N13, *hosting models*. El texto de la 2.1 ya usa el de `ENM-D`. Va una fila de dos significados, como `TUS` en §0, y en el bloque N13 se escribe «`MS-HOST`, en el sentido de N13». Lo decide la presidencia.
3. **Autorreferencias `ART:L<n>` de N13** (L145, L142, L154, L691, L733, L1071, L1088, L1153, L1256): en la 2.1 cambia la numeración. Se citan por id o por sección (E5 y §2.1, U-N4.8, U-N6.6, PdC-8 y §7, K-N11.2…).
4. **«La unidad de AJ-9»** de N13 se escribe U-N1.10, el id que le da `ENM-D` D1.
5. **Guías por tema:** el molde de `ART` tiene tres columnas. Las dos preguntas guía de cada tema remiten a N13 §4.
6. **Fuera del bloque, por ser internos:** las voces, los desacuerdos, las preguntas a UICascaron como tabla (U-1 a U-5 se citan) y el control de cambios.
7. **Sin nombre propio en la fuente:** las carpetas de EJ-N13.12 a .14 (las fija el trazado).
8. **Dudas para la presidencia:**
   - EJ-N13.15 «no existe», pero N13 lo marca Ext, y `ART` cuenta los Ext como existentes.
   - K-N13.1 (U-N4.8 frente a la guía 7) sigue elevada.
   - El aviso de `REV:L58` a quien pidió sigue pendiente.
9. **Barrido de `ENM-F`:** «de la casa» se cambió por «de referencia» en las filas de §11.

Sigue: inserción de bloques · presidencia
