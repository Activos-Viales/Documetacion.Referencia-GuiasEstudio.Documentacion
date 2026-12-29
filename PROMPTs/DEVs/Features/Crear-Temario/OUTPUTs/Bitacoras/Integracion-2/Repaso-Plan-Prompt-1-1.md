| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | el revisor (carta 041, fase 1130) |
| Corrige | — |

# Repaso del Plan 1.1 y del prompt contra la revisión de quien pidió

## Índice

1. [Lo que está en orden](#1-lo-que-está-en-orden)
2. [Hallazgos](#2-hallazgos)

Siglas de la carta 041. `P` = `CT/OUTPUTs/Plan-De-Desarrollo.md`; `PR` = `CT/Redaccion-Guias-Y-Ejemplos.md`; `EST` y `ART`, como en `P`. «L» es la línea del archivo hoy.

## 1. Lo que está en orden

- **Cifras.** `P` §7 (L498-L504) copia `EST` §4 y §4 bis: ≈ 19.600 (13.700 – 26.600) y ≈ 23.300 (16.400 – 31.600). Las sumas de los totales cierran.
- **Decisiones.** `P` §9 (L529) da 9.1 a 9.11 por aceptadas (14:40), y 9.12 (15:12) y 9.13 (15:15), por decididas.
- **Idea y red.** El gateway figura como idea y AJ-5 como diferido (`P` L95, L101-L104). MyAI no se abre (L106).
- **Rutas.** Existen todas las que nombran `PR` y `P` §11 (`ls`). También `OUTPUTs/Laminas/LC-00-Conjunto/`.
- **Voz.** El `diff` de `PR` contra `PROMPT-pre-1130.md` sólo suma. Contra el original (029), lo que cambió tiene motivo: la ruta original del mapa-simple y la del Profile no existen, y el documento por tema lo reemplaza `DEV:L397`.

## 2. Hallazgos

| # | Nivel | Dónde | Evidencia | Dirección |
| --- | --- | --- | --- | --- |
| H-1 | P1 | `P` L87, L384; `PR` L20, L83; `ART` L6 | `P` L87 dice «Todos entran al temario en la versión 2.1», y L95, que AJ-5 «No entra en la 2.1». L384: «Lleva AJ-1 a AJ-10 al temario». `PR` L83: «Llevar mis ajustes AJ-1 a AJ-10 al temario», sin decir que AJ-5 está diferido ni que el gateway es sólo una idea. `ART` L6: «AJ-1 a AJ-10, pendientes de la versión 2.1», y además «Para la revisión de quien pidió», que ya ocurrió | En los cuatro lugares: «AJ-1 a AJ-4 y AJ-6 a AJ-10; AJ-5, diferido». En `PR`, una línea con AJ-5 diferido y el gateway sólo como idea. En `ART` L6, sacar «Para la revisión de quien pidió» |
| H-2 | P1 | `P` L77, L358, L516, L521 | Muestran como pendiente lo que se aceptó a las 14:40. L77: «quien pidió las vuelve a ver en la revisión (§9.5)». L358: «lo decide quien pidió (§9.7)». L516: «Decide quien pidió (§9.4)». L521: «PA-1 va a §9.7» | Pasarlo a pasado y a la opción que rige: «confirmadas (§9.5)», «se enlaza (§9.7, a)», «aceptada §9.4 (a)» |
| H-3 | P1 | `PR` L113 | «qué se versiona de este repo lo decido yo (Plan, §9.4)». Contradice a L20 («rige la opción recomendada del Plan, §9») | «se versiona como dice el Plan, §9.4 (a), con el barrido de G5» |
| H-4 | P1 | `P` L518 (§8, «El costo») | Dice «≈ 19.600 ktok, con un rango de 13.700 a 26.600», que es el total de la 2.0. §7 L504 da ≈ 23.300 (16.400 – 31.600) | Poner el total con la revisión, o los dos totales con su nombre |
| H-5 | P2 | `P` L385 frente a L285 | §6.1, etapa 0: «nueve láminas en borrador». §5.2: «con la guía 7 son diez láminas» | «diez láminas», o nueve más la de la guía 7 |
| H-6 | P2 | `P` L459 frente a L384; `PR` L107 frente a L83; `PR` L61, L81 | «La 2.0 queda fija y ninguna mesa edita `ART`» (`P` L459, `PR` L107), pero la 2.1 la hace «la mesa» (`P` L384, `PR` L83). `PR` L61 construye «tal como lo planifica el temario 2.0» y lista siete guías, que la 2.0 no tiene | Decir que la 2.1 es la versión que sale de la revisión de quien pidió y que después queda fija la 2.1. En `PR` L61 y L81: «temario 2.1» |
| H-7 | P2 | `PR` L70 | «los fundamentos de MAUI y Blazor, siempre mediante el framework». Falta la corrección de la consulta 40 (`REV` §2 bis): el contenido es Blazor WebAssembly en `HybridWebView`, no Blazor Hybrid. `P` L92 sí la dice, pero el texto literal de AJ-2 que la mesa lee dice «blazor hibrido» | Sumar: «Blazor WebAssembly en `HybridWebView`; Blazor Hybrid, sólo como contraste en una línea» |
| H-8 | P2 | `PR` L111; `P` L420 | `PR` suma «tres voces» (agentes, capa de IA y lector novato), pero `P` §6.2 (L418, L430) propone V-MOV para la guía 7. `P` L420, revisión de la etapa 3: «V-AGT en la 4, V-CAI en la 6», sin revisor del foco para la 7 | `PR`: cuatro voces, con V-MOV y la consulta a UICascaron. `P` L420: «V-MOV en la 7» |
| H-9 | P2 | `P` L533 frente a L529 y L384 | 9.1 (a) dice «ahora la 0; la 1, al aprobar el trazado». La intro de §9 y §6.1 ponen la 2.1 primero | Sumar a 9.1 la nota «con la 2.1 antes de la 0 (§6.1)», sin cambiar la opción aceptada |
| H-10 | P3 | `P` L501; `EST` L74; `P` L506 | En la fila 2.1, 4 × 160 + 350 + 150 + 80 da 1.220, no 1.260. L506 dice «unas tres veces eso» (6.500), y con la revisión son ≈ 3,6 | Corregir la cuenta (1.220) o declarar el redondeo. En L506, «entre tres y cuatro veces» |
| H-11 | P3 | `EST` L12-L17, L21, L90, L92 | El índice no tiene §4 bis. L21: «las siete de ENM-C», sin la 2.1. L90: «las 8 guías en paralelo», que con la 7 son 9. L92: «1 → 2 → 3 → 4 → 5 → 6», sin la 7, que `P` L450 pone última | Sumar la entrada de §4 bis al índice, la 2.1 en §1 y la guía 7 al orden y a la cuenta de §6 |
| H-12 | P3 | `P` L308, L376, L515, L248-L256 | El README dice «rutas RL-1 a RL-5», y RL-6 está propuesta (L242). L376: «lo parte en siete etapas», sin la 2.1. L515: «31 unidades», cuando la 2.1 suma unos 7 capítulos a la guía 1 (L502). §4.4 no trae la marca «esencial» de la unidad de AJ-9 (`REV` AJ-9: «Marca PPS: esencial») | Actualizar las tres cuentas y sumar la marca a §4.4 |
| H-13 | P3 | `PR` L38-L42; `P` L584 | `PR` nombra los conocimientos sin «Knowledge-» ni «.md». `ls …/Knowledges/Template-HTML-Sistema-De-Diseno-V2*` falla, y el archivo es `Knowledge-Template-HTML-Sistema-De-Diseno-V2.md`. `P` L584 abrevia «`-Sistema-De-Diseno-V2`» después de «`…-SDD-Default`», y se lee como `…SDD-Default-Sistema…`, que no existe | En `PR`, el nombre de archivo completo, o aclarar el prefijo una vez. En `P` L584, los nombres completos como en `PR` L40 |
| H-14 | P3 | `PR` L152; `P` L94; `PR` L144, `P` L82 | Falta el matiz literal de AJ-4: nunca MyAI, i9dev ni «de la casa»; a lo sumo, «hogareño»; la dirección, por configuración. `PR` L144 y `P` L82 hablan de «la versión de la casa», que un escritor puede pasar a la guía | En `PR` L152, sumar la lista de nombres prohibidos y «hogareño». La regla de versiones, en el material: «la versión con que corrieron los ejemplos» |
| H-15 | P3 | `P` L106, L516; `PR` L37-L44 | `P` nombra MyAI y PushDispatch, y `PR`, PushDispatch y la base privada. Con §9.4 (a), el `.Documentacion` se versiona público con el barrido. Hoy el barrido de G5 (L516) se describe sólo para el material | Decir en `P` L516 que el barrido del `.Documentacion` cubre también el Plan, el prompt y `REV` |

Sigue: el aplicador (carta 041)
