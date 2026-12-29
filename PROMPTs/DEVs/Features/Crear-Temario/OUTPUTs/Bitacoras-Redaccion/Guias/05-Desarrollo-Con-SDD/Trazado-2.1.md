| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G5 · Guía 5 · Desarrollo con SDD (U-N8.0 y N8, `ART` §5.5) |
| Fase | 1138, etapa 0; carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 |
| Autor | trazador de la pieza G5, con las voces V-SDD (voz técnica), V-EDM, V-ACA, UX (lámina) y V-NOV |
| Secciones de `ART` 2.1 leídas | §0; §2; §3.1, §3.2 y §3.3; §4.1 a §4.3 (con §4.3.3, «Ruta C»); §5.5 entera; de §5.2.1, la fila de U-N5.8 y la tabla B5, que tocan la parte 2; §6 (EJ-N7.1 y EJ-N8.x, «Dónde viven», «A CONSTRUIR»); §7; §10 y §10.1 |
| Otras fuentes leídas | `PLAN` §4, §5 y §6; `MR` 0.2 y `PL` 0.2, enteros; `N8` 1.1 §0, §3.2, §4 a §9; `ENM-B` §0 a §8; `ENM-A` B5 y B6; `CT/ARTIFACTs/Temas/08-Desarrollo-Asistido-IA-SDD.md` §2.2, §4.1 y §8; `REV` AJ-4, AJ-6, AJ-10 y la aclaración del gateway; R5 §1.2; `CT/OUTPUTs/Laminas/LC-00-Conjunto/LEEME.md` y los nodos `G5-*` y `C1`–`C6` de `LC-00.def.json`; árbol de `DEV:L296-L395` |
| Investigación propia | una página abierta: https://github.com/github/spec-kit (2026-12-08), para Clarify (§9). Ninguna búsqueda: el dominio no es nuevo (N8, ENM-B y R6 ya lo investigaron) |

# Trazado de la guía 5 · Desarrollo con SDD

Raíz y siglas: las de `EXP2/evidencia/002-carta-constructora-version-2-1.md` §1 a §3 y de `ART` §0; `BR/`, `MR` y `PL`, las de la carta 012. Este trazado es la spec de la guía (`PLAN` §6.3): la etapa 2 escribe a partir de él y no vuelve a decidir.

## Índice

1. [Ficha de la guía](#1-ficha-de-la-guía)
2. [Índice de la guía, como lo ve el lector](#2-índice-de-la-guía-como-lo-ve-el-lector)
3. [Tabla de capítulos](#3-tabla-de-capítulos)
4. [Remisiones](#4-remisiones)
5. [Plantillas y anexos](#5-plantillas-y-anexos)
6. [Concepto de la lámina](#6-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [Orden de escritura](#8-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [Ajuste de MR y de PL](#10-ajuste-de-mr-y-de-pl)

**Voces.** V-SDD fijó el ciclo y el orden de las secciones por la cadena de preguntas de `N8` §3.2; V-EDM, la forma en dos partes y el bloque de aplicación de la parte 2; V-ACA, los objetivos con verbo observable y la evaluación por la definición de terminado (`PA:L239`); UX, la lámina; V-NOV marcó «porción», «constitución», los nombres en inglés de las fases, «subagente», «matriz criterio → prueba» y «deriva» (§9.4). Desacuerdo resuelto: V-SDD pedía separar la parte 2 en un capítulo por cada unidad de N5 aplicada; V-EDM lo objetó porque duplicaría a la guía 2, dueña (`ART` §4.1.1; `ENM-A` B5). Se adopta un bloque de aplicación sin id dentro del capítulo de U-N8.4 (§2).

## 1. Ficha de la guía

**Para quién.** El practicante de la PPS, perfiles A, B y C (`ART` §2.3), que ya sabe la arquitectura de la guía 1 y viene del descenso del mapa-simple (guía 3) o del ciclo tradicional (RL-2), y va a construir una porción del caso con un asistente de código. Para quien no leyó la guía 3, U-N8.0 abre con un resumen del nivel de producto, una línea por paso, y remite (`ART` §5.5.1).

**Qué deja.** Al terminar, el lector:
- **ubica** una porción del caso en el mapa en dos niveles: nombra el paso, el artefacto que falta y qué pieza del asistente actúa, y dice qué paso del mapa-simple le corresponde (U-N8.0);
- **explica** en qué difiere SDD del pedido suelto, de la cascada y de la documentación generada, y **elige** el nivel de spec (U-N8.1);
- **escribe** la constitución del proyecto vial, **especifica** E1 en `spec.md` y **corre** Clarify (U-N8.2);
- **deriva** `plan.md` y `tasks.md`, **ordena** por capa e **implementa** una tarea con un asistente, primero en modo que no escribe (U-N8.3);
- **arma** la matriz criterio → prueba sin filas vacías, **distingue** un defecto de implementación de uno de spec y **actualiza** la spec cuando E2 cambia el comportamiento (U-N8.4).

Los artefactos que quedan son los de EJ-N8.5 a EJ-N8.9, sobre la porción E1. Se comprueba con los puntos 1, 2, 3, 4 y 6 de la definición de terminado (`PA:L239`) y con la prueba de identificación (`ART` §5.5.2, columna «Evaluación»).

**Qué hay que saber antes, por guía.** Guía 1 (U-N1.2, U-N1.4 a U-N1.6, U-N3.2); guía 2 (U-N5.2, U-N5.3); guía 3 (U-N7.3 a U-N7.5 y lo esencial de U-N7.6); guía 4 (U-N11.2 y U-N11.3, con su prerrequisito U-N11.1); complemento de Entorno (U-N6.1). `PLAN` §6.3 lo confirma: «la 5 y la 6 esperan la 3 y la 4».

**Por unidad** (`ART` §5.5.1 y §5.5.2, columna «Prerreq.»):

| Unidad | Prerrequisitos |
| --- | --- |
| U-N8.0 | U-N7.3, U-N7.4, U-N7.5 y, en lo esencial, U-N7.6 (guía 3); U-N11.2 y U-N11.3 (guía 4) |
| U-N8.1 | U-N7.3, U-N7.4, U-N7.5; U-N1.2 |
| U-N8.2 | U-N8.1; U-N7.3; U-N1.2, U-N1.6 |
| U-N8.3 | U-N8.2; U-N1.4–U-N1.6; U-N5.2; U-N6.1 |
| U-N8.4 | U-N8.3; U-N5.2, U-N5.3; U-N3.2 |

**Rutas de lectura** (`ART` §4.3.2). RL-1, después de la 4 «si va a trabajar con SDD»; RL-2 (1, 2, 4 y 5); RL-4, sólo si la ruta de la PPS toma C: U-N8.0, T-N8.2.2 y T-N8.4.1, con U-N11.1 a U-N11.3 antes (`ART` §4.3.3, «Ruta C»); RL-5, por pregunta, como toda guía. No la usan RL-3 ni RL-6.

**Escenarios.** E7 (U-N8.0 a U-N8.2), E1 (todas: la porción conducida) y E2 (U-N8.3 y U-N8.4: el cambio que entra por la spec). Contextos C1 en todas y C4 en U-N8.2. E3 a E6 no los toca ninguna unidad de N8 (`ART` §2.1): en la parte 3 de cada sección van «No aplica» con su motivo (cruce con el complemento de Mapas en §9.3).

## 2. Índice de la guía, como lo ve el lector

El orden de los capítulos es el de `ART` (U-N8.0 → U-N8.1 → U-N8.2 → U-N8.3 → U-N8.4, `ENM-B` §3.1). **Decisión del trazado sobre el orden de las secciones,** con los ids intactos: en U-N8.1 y U-N8.4 van en orden de lectura, no por número de id (V-NOV: la apertura lo avisa). T-N8.1.2 (P13) cierra U-N8.1, como cierra la cadena de `N8` §3.2: «la tarea» de su pregunta es un paso del ciclo (T-N8.1.3). Su «qué no es» descarta el ciclo, ya leído; la deriva (T-N8.4.2) va sólo como remisión. T-N8.4.3 (P11) va antes de T-N8.4.2 (P12), como en `N8` §3.2 y en la tabla del mapa (`ART` §5.5.1).

**Desarrollo con SDD**

*Apertura de la guía:* qué es, para quién, qué deja, qué hay que saber antes, cómo se lee (las dos partes) y la lámina.

*Parte 1 · El diseño* (sobre la arquitectura de la guía 1)

1. **U-N8.0 Del mapa-simple al SDD: el mapa en dos niveles** — ¿Dónde está mi porción, y qué cambia cuando se construye con SDD?
   - T-N8.0.1 Qué cambia con el SDD
   - T-N8.0.2 El mapa en dos niveles
   - T-N8.0.3 Ubicarse: qué paso aplico
   - T-N8.0.4 Quién hace qué en cada paso
2. **U-N8.1 Qué es SDD y por qué existe** — ¿Qué artefacto manda, en qué orden se produce y cuánto tiene que vivir?
   - T-N8.1.1 SDD y sus vecinos
   - T-N8.1.3 El ciclo adoptado
   - T-N8.1.2 Los tres niveles
3. **U-N8.2 Constitución y especificación** — ¿Qué reglas valen siempre, y qué debe hacer esta porción sin decir cómo?
   - T-N8.2.1 Constitución
   - T-N8.2.2 Research y Specify
   - T-N8.2.3 Clarify
4. **U-N8.3 Del plan al código sobre Clean** — ¿Cómo paso de la spec al código por capas, sin que el asistente decida?
   - T-N8.3.1 Plan
   - T-N8.3.2 Tareas
   - T-N8.3.3 Implementar con un asistente

*Parte 2 · Las pruebas*

5. **U-N8.4 Verificar contra la spec** — ¿Cómo sé que el código hace lo que la spec pide, y qué hago cuando no?
   - T-N8.4.1 Verificación de conformidad
   - *Las pruebas de la guía 2, aplicadas a la matriz* (bloque de remisión, sin id: §4; va junto a la matriz, `ART` §5.5.1)
   - T-N8.4.3 Revisión humana y firma
   - T-N8.4.2 Deriva y arcos de vuelta

**Cuenta** [E1 sobre `ART` §5.5, por lectura de sus tablas]: 5 unidades y 16 temas, todos de `ART` §5.5, cada uno una sola vez; ningún id nuevo. Ningún alias de N8 tiene dueño fuera de la guía.

**Consultas** (`ART` §8): CON-4 → T-N8.1.1 (dueña) y T-N8.0.1; CON-5 → T-N8.0.2; CON-6 → T-N8.0.3; CON-7 → guía 4, T-N8.0.4 remite; CON-2, con SDD → U-N8.3.

## 3. Tabla de capítulos

**Marca PPS.** Las cinco unidades y los dieciséis temas: «sin fuente en el Plan» (`ART` §3.1 y §5.5.2). La columna «Ruta PPS si toma C» de `ART` va en la línea de cabecera como recomendación (§10, ajuste PL-1): **esencial** T-N8.0.1 a T-N8.0.4, T-N8.2.2 (la spec de E1; `RFC 2119`, opcional) y T-N8.4.1 (contrato OpenAPI en el pipeline, opcional); **opcional** las demás.

**Carpetas** (`ART` §6, «Dónde viven»; `DEV:L379`): los puntuales A CONSTRUIR, en `RG/Ejemplos/05-SDD/EJ-N8.k-<nombre-corto>/`, con `README.md` y `SALIDA.md`, y `src/` y `tests/` sólo si llevan código; los ejemplos de texto entran como archivos de la solución. EJ-N8.10, en `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md` (`ART` §7). EJ-N8.11 y EJ-N8.12 viven fuera de la guía (`ART` §5.5.1). Los existentes se citan con ruta y revisión, sin copiarlos.

**Largo.** Unos 6.000 caracteres por sección (rango 4.000 a 8.000) y unos 1.500 por apertura de capítulo: SIN MEDIR hasta el piloto.

| Capítulo | Secciones | Escenarios | Ejemplos (id · estado · dónde) | Fuentes que lee quien escribe | Largo estimado |
| --- | --- | --- | --- | --- | --- |
| **U-N8.0** Del mapa-simple al SDD | T-N8.0.1; T-N8.0.2; T-N8.0.3; T-N8.0.4 | E7, con la porción E1 · C1 | T-N8.0.1: ninguno (§9.4). T-N8.0.2: EJ-N7.1 · E · `CT/INPUTs/mapa-simple.bmp`, en el repo `02-Mapa-Conceptual/mapa-simple.png` (`ART` §8, ajuste 3); EJ-N8.11 · AC · `02-Mapa-Conceptual/Mapa-En-Dos-Niveles.md`, con la lámina; EJ-N8.12 · AC · `03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md`; EJ-N8.15 · E (texto) · `MPS:L647-L656`, se cita el patrón; EJ-N8.10 · AC · ILUSTRATIVO · `Integracion/…/Comparacion.md`. T-N8.0.3: EJ-N8.11. T-N8.0.4: EJ-N8.10 | `ART` §5.5.1 entera (la tabla del mapa se copia con sus anclas); `ENM-B` §2, §2.1, §3.2 y §4; R5 §1.2–§1.4 (pasos del mapa-simple); `CURSO`, `CC-EXT` y `MEM` (citas de `ENM-B` §7); `DOC-SDD:L32`, `L48`, `L56`; `PC:L255`; T-N7.4.3, T-N7.5.2, T-N7.5.3 y T-N11.2.2, T-N11.3.1, T-N11.3.2 sólo para remitir | 4 × 6.000 + 1.500 ≈ 25.500 (17.500–33.500); la tabla del mapa suma unos 3.000 |
| **U-N8.1** Qué es SDD y por qué existe | T-N8.1.1; T-N8.1.3; T-N8.1.2 | E7 · C1 | T-N8.1.1, dueña de tradicional frente a SDD (§9.3, cruce 5): EJ-N8.1 · E · `DOC-SDD:L125-L229`; EJ-N8.4 · E, contraejemplo · `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/`; EJ-N8.10 · AC · ILUSTRATIVO, se cita. T-N8.1.3: EJ-N8.1. T-N8.1.2: ninguno (hueco declarado en `ART`) | `ART` §5.5.2; `N8` §4.1, §7.1 y §7.2; detalle 08 §3.1 y §3.5; `DOC-SDD:L32-L68`, `L70-L88`; `SDDG:L7-L63` (tabla de decisión SIN VERIFICAR); `TEM07:L49-L52`, `L81`; Böckeler y Spec Kit (URL en `N8` §9) | 3 × 6.000 + 1.500 ≈ 19.500 (13.500–25.500) |
| **U-N8.2** Constitución y especificación | T-N8.2.1; T-N8.2.2; T-N8.2.3 | E7, E1 · C1, C4 | T-N8.2.1: EJ-N8.5 · AC · `Ejemplos/05-SDD/EJ-N8.5-Constitucion/`. T-N8.2.2: EJ-N8.1 · E; EJ-N8.2 · E · `DOC-SDD:L408-L478`; EJ-N8.6 · AC · `Ejemplos/05-SDD/EJ-N8.6-Spec-E1/`. T-N8.2.3: EJ-N8.7 · AC · `Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/` | `ART` §5.5.2; `ENM-B` §3.6; `N8` §4.2, con el ejemplo trabajado RF-TRA-01 (ILUSTRATIVO); `DOC-SDD:L109-L123`, `L368-L376`, `L400-L402`, `L522`; `CURSO` (secciones de `spec.md`; «have it interview you»); `MEM`; `PC:L221`, `L229-L237`, `L338`; `PA:L239` | 19.500 (13.500–25.500) |
| **U-N8.3** Del plan al código sobre Clean | T-N8.3.1; T-N8.3.2; T-N8.3.3 | E1, E2 · C1 | T-N8.3.1: EJ-N8.1 · E (plan de RF-014); EJ-N8.8 · AC · `Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/`. T-N8.3.2: EJ-N8.8; EJ-N8.10 · AC · ILUSTRATIVO. T-N8.3.3: EJ-N8.10 · AC · ILUSTRATIVO | `ART` §5.5.2; `ENM-B` §3.6; `N8` §4.3; `DOC-SDD:L100`, `L198`, `L219-L224`, `L398`; `CURSO` («plan first…», «The agent maintains its own task list; you supervise it»); `PC:L232`; `PA:L280`; Böckeler (costo) | 19.500 (13.500–25.500) |
| **U-N8.4** Verificar contra la spec | T-N8.4.1; bloque de aplicación de la guía 2; T-N8.4.3; T-N8.4.2 | E1, E2, E7 · C1 | T-N8.4.1: EJ-N8.9 · AC · `Ejemplos/05-SDD/EJ-N8.9-Matriz-E1/`. T-N8.4.3: EJ-N8.10 · AC · ILUSTRATIVO. T-N8.4.2: EJ-N8.3 · E, opcional · `TEM07:L189-L205`; EJ-N8.9 | `ART` §5.5.2 y, de §5.2.1, U-N5.8 y la tabla B5; `ENM-A` B5 y B6; `N8` §4.4; `DOC-SDD:L90`, `L342-L362`, `L369-L373`, `L386`, `L392-L394`; `PA:L239` | 3 × 6.000 + 1.500 + 2.500 (bloque) ≈ 22.000 (15.000–28.500) |

**Catálogo de la pieza** (cada id una vez; `ART` §6 y §5.5): EJ-N7.1 (de N7, lo usa T-N8.0.2); EJ-N8.1, 8.2, 8.3, 8.4 y 8.15, existentes; EJ-N8.5 a EJ-N8.12, A CONSTRUIR. EJ-N8.13 y EJ-N8.14 no se usan (`ART` §6). Todos los ejemplos con asistente usan datos inventados del caso, ILUSTRATIVOS (`ART` §10, L-2).

**Metodología B frente a C** (`ART` §5.5.1 y §5.5.2). Cada sección dice en su parte 3 qué hace la línea B; en T-N8.0.3, T-N8.0.4, T-N8.2.1, T-N8.2.3, T-N8.3.1 y T-N8.4.2, B «no aplica», y la parte lo explica en una frase.

## 4. Remisiones

**Lo que la guía 5 toma de otras** (una o dos líneas y el enlace al ancla del tema, `PL` §2):

| De | Qué | Dónde lo usa |
| --- | --- | --- |
| Guía 3 | El nivel de producto, del problema al Sprint (N7 §3.2); la historia con criterios (U-N7.3); la porción vertical (T-N7.4.3); refinamiento (T-N7.5.2); el incremento (T-N7.5.3), que nombra el terminado en una línea; el Sprint (U-N7.6); EJ-N7.6 y EJ-N7.9, la porción E1 con B | U-N8.0 entero; U-N8.1 y U-N8.2 como contraste |
| Guía 4 | Subagente (T-N11.2.2), skill (T-N11.3.1) y memoria como mecanismo (T-N11.3.2); las skills de especificar y verificar y el revisor de la porción, que construye la metodología de U-N11.2 y U-N11.3 (`ART` §5.4.1): EJ-N8.10 los usa y no los vuelve a construir; `Plantilla-CLAUDE.md` | T-N8.0.4, T-N8.2.1, T-N8.2.2, T-N8.4.3 |
| Guía 1 | Regla de dependencia (U-N1.2); capas Domain y Application y su estructura física (U-N1.4 a U-N1.6); el contrato OpenAPI (U-N3.2); el sistema de diseño V2 para la pantalla de la porción (`PLAN` §5.5) | U-N8.2, U-N8.3, T-N8.4.1 |
| Guía 2 | La prueba depende de la capa (T-N5.1.4); unitarias (U-N5.2); integración en proceso (U-N5.3) y contra PostGIS (U-N5.4); E2E (U-N5.5); del criterio al caso (U-N5.6) y plan de pruebas (U-N5.7), como contraste con B; U-N5.8, en su parte de verificación de la spec, con T-N5.8.2 (toda prueba generada con IA se ve fallar antes de aceptarla); la definición de terminado, cuyo dueño es T-N5.6.3 (`ART:L933`; Coordinación R9) | Bloque de aplicación de U-N8.4 (`ENM-A` B5: los capítulos de pruebas de la 5 «aplican» y no son dueños); U-N8.0, donde el incremento cumple el terminado |
| Complemento de Entorno | Git y ramas cortas (U-N6.1); la CI (U-N6.6) para el contrato en el pipeline, opcional | U-N8.3; T-N8.4.1 |

**Lo que otras toman de la guía 5:**

| Quién | Qué |
| --- | --- |
| Guía 4 | La constitución como artefacto SDD (T-N8.2.1; `PLAN` §4.2); la porción de N8 sobre la que construye sus piezas; U-N8.1, lectura recomendada para U-N11.5 (`ART` §5.4.1) |
| Guía 3 | El contraste historia frente a spec (`N8` §6); U-N8.0 remite de vuelta a la 3 por el nivel de producto |
| Guía 2 | Los criterios de la spec como fuente de casos (U-N5.8, parte de spec, pide U-N8.4) |
| Guía 6 | La batería desde la matriz criterio → prueba (U-N8.4), de lectura (`ART` §4.2 y §5.6.1, metodología con C) |
| Guía 7 | Spec, plan y tareas para su integración, con C (`ART` §5.7.1, metodología) |
| Piezas transversales | `Mapa-En-Dos-Niveles.md` (EJ-N8.11), que resume y remite a U-N8.0, su dueño; `Tradicional-Frente-A-SDD.md` (EJ-N8.12), que remite a T-N8.1.1, dueña (§9.3, cruce 5) |
| Caso | ID-2C y `Comparacion.md` (EJ-N8.10), etapa 4 (`ART` §7) |
| Guía 1 | T-N8.2.1, la constitución, cuando su metodología dice «con C»; U-N8.1, tradicional frente a SDD (G1 §4; Coordinación R1) |
| Complemento de Entorno | U-N8.3: spec, plan y tareas que se versionan; una línea en la metodología de U-N6.1, sin enseñar specs (C-ENT §4; Coordinación R4) |
| Complemento de Mapas | N8, la spec: en la metodología de cada capítulo, las pruebas del Anexo B como criterio de la spec (C). No usa el escenario E3 (§9.3, cruce 2) (C-MAP §4; Coordinación R6) |

## 5. Plantillas y anexos

Las tres de `PLAN` §5.3, en `RG/Guias/05-Desarrollo-Con-SDD/`. Los campos son criterio del trazado, anclados a sus fuentes; el piloto los confirma.

| Archivo | Campos | Se presenta en |
| --- | --- | --- |
| `Plantilla-Spec.md` | id del requisito; origen (historia y escenario); objetivo; escenarios; requisitos con `DEBE`/`NO DEBE`; casos borde; restricciones negativas; fuera de alcance; criterios de aceptación con id; `traces` (las secciones de `CURSO` y las siete propiedades de `DOC-SDD:L109-L123`; la forma de RF-TRA-01, `N8` §4.2) | T-N8.2.2, parte 7 |
| `Plantilla-Plan.md` | spec que aborda; enfoque con el stack; capas que toca y en qué orden; decisiones que firma una persona; ambigüedades subidas a la spec; contexto que necesita el agente (`traces`) (`DOC-SDD:L198`, `L219-L222`, `L375`) | T-N8.3.1, parte 7 |
| `Plantilla-Tasks.md` | id; tarea; capa; criterio de aceptación que la cierra; orden regla → API → pantalla; quién la generó; quién la revisó; estado (`DOC-SDD:L224`; `PC:L232`; `CURSO`) | T-N8.3.2, parte 7 |

**Sin archivo propio:** la constitución usa `Plantilla-CLAUDE.md` de la guía 4 (`ART` §8, ajuste 7), y T-N8.2.1, parte 7, comenta su contenido como artefacto SDD y remite; el registro de Clarify (pregunta de la IA, decisión, quién firma) y la matriz criterio → prueba (criterio, prueba, tipo según T-N5.1.4, resultado, fila vacía marcada) van comentados en la parte 7 de T-N8.2.3 y de T-N8.4.1. La guía 5 no tiene anexo; sus listas van a `Anexos/Listas-De-Verificacion/`.

## 6. Concepto de la lámina

**Archivo:** `RG/Guias/05-Desarrollo-Con-SDD/Lamina-Workflow.png` (`DEV:L341-L344`), con su fuente editable `Lamina-Workflow.def.json` al lado (`PLAN` §5.2). Es el mapa en dos niveles dibujado (`ART` §5.5.1, EJ-N8.11).

**La pregunta que abre:** «Si ya sé bajar de un problema a las tareas, ¿qué cambia cuando una porción se construye con SDD?» (T-N8.0.1).

**Las preguntas en orden y su artefacto** (literales de `ART` §5.5.1 y de la cadena de `N8` §3.2):

| # | Pregunta | Artefacto |
| --- | --- | --- |
| P | ¿Qué problema, visión, Goal, épicas e historias? | Los de la guía 3 (banda de producto) |
| S | ¿Qué historias entran en este período? | Sprint Goal y Sprint Backlog |
| 0 | ¿Qué es siempre cierto en este proyecto? | Constitución (`CLAUDE.md` o `AGENTS.md`) |
| 1 | ¿Qué existe, qué opciones hay y qué no sé? | Notas de una página, con fuente |
| 2 | ¿Qué debe hacer y por qué, sin decir cómo? | `spec.md` |
| 3 | ¿Qué quedó ambiguo o sin decir? | La spec corregida |
| 4a | Build: plan · ¿Cómo se hace con nuestro stack y nuestras capas? | `plan.md` |
| 4b | Build: tareas · ¿En qué orden, y qué criterio cierra cada paso? | La lista de tareas |
| 4c | Build: implementar · ¿Cómo hago esta tarea sin decidir lo que la spec no dice? | El código de la tarea |
| 4d | Build: verificar · ¿Hace lo que la spec pide? | Matriz criterio → prueba |
| ↺ | ¿El código descubrió un caso que nadie previó? | Primero la spec, después el código |
| ↺ | ¿Qué regla o procedimiento repetimos mal? | Constitución o skill corregida |

**Qué se ve primero:** arriba, la banda del nivel de producto con el mismo dibujo que la lámina de la guía 3, atenuada; una historia sale de la banda y baja como «porción» al ciclo, que ocupa el centro. 4a a 4d son sub-cajas de «4 · Build» (`ART` §5.5.1). Pastillas sólo donde la persona firma o actúa una pieza nueva, con el texto literal de `ART` §5.5.1 (elementos 13 a 16).

**Hermanas.** La 3 y la 5 comparten el recorrido (`PLAN` §5.2): misma gramática (pregunta → artefacto, número en círculo, vuelta curva), mismos colores para los pasos de producto. La 5 suma las columnas «Persona» y «Asistente». Lo que la 5 le pide a la 3: que la banda de producto use sus pasos y su texto, para poder repetirlos sin redibujar.

**Elementos con su texto exacto (20):**
1. Título: «Guía 5 · Desarrollo con SDD: el mapa en dos niveles»
2. Pregunta de entrada: «Si ya sé bajar de un problema a las tareas, ¿qué cambia cuando una porción se construye con SDD?»
3. Banda: «Nivel de producto (guía 3): Problema → Visión → Product Goal → Épicas → Historia con criterios → Período (Sprint): hasta el próximo Encuentro». Son las pastillas 1, 2, 3, 4, 6 y 9 de LG-03, con su texto literal (G3 §6; Coordinación L2)
4. Flecha de bajada: «Una historia del Sprint es la porción: una funcionalidad que atraviesa todas las capas»
5. a 12. Pasos 0 a 3 y 4a a 4d: cada caja con el texto exacto de su fila de la tabla, «número · pregunta → artefacto»
13. Pastilla de persona en el paso 2: «La firma»
14. Pastilla de asistente en el paso 1: «Subagentes: cada uno investiga un área y devuelve un resumen»
15. Pastilla de persona en el paso 4a: «Lo aprueba antes del código»
16. Pastilla de persona en el paso 4d: «Revisa y firma»
17. Vuelta 1: «↺ Volver: primero la spec, después el código»
18. Vuelta 2: «↺ Mejorar el cómo: constitución o skill corregida»
19. Nota: «Lo que decide la persona no se delega»
20. Pie: «Parte 1, el diseño: pasos 0 a 4c · Parte 2, las pruebas: paso 4d y las vueltas»

**Boceto:**

```text
┌─ Guía 5 · Desarrollo con SDD: el mapa en dos niveles ─
│ ¿Qué cambia cuando una porción se construye con SDD?
│ [Producto (guía 3)] Problema → Visión → Product Goal → Épicas → Historia con criterios → Período (Sprint)…
│                                    └ una historia del Sprint = la porción ↓
│ 0 Constitución ─ 1 Research ─ 2 spec.md ─ 3 Clarify ─ [4 Build: 4a plan ─ 4b tareas ─ 4c código ─ 4d matriz]
│ pastillas: 1 (Subagentes) · 2 (La firma) · 4a (Lo aprueba…) · 4d (Revisa y firma)
│ ↺ Mejorar el cómo → constitución / skill    ↺ Volver a la spec ◄─┘
└─ Parte 1: 0–4c · Parte 2: 4d y las vueltas
```

**Diferencia con LC-00.** La lámina del conjunto dibuja la guía 5 con seis pasos (constitución, spec, plan, tareas, verificación, spec actualizada; nodos `C1`–`C6` de `LC-00.def.json`), sin Research, Clarify ni implementar: resumen válido; lo decide la coordinación (§9.3, cruce 3).

## 7. El documento

**Ruta:** `RG/Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md` (`ART` §5.5.1). Las mesas escriben en `BR/Guias/05-Desarrollo-Con-SDD/`, un archivo por capítulo (`U-N8.k.md`) y `00-Frontmatter.md` (`PL` §2).

**Frontmatter** (campos de `PL` §3):

```yaml
---
doc_id: guia-05-desarrollo-con-sdd            # propuesta del trazado
doc_type: study-guide
title: Desarrollo con SDD
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: alta en lo citado y capturado; media en lo rotulado «criterio de esta guía»
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [practicante que ya construyó con la guía 1 y va a trabajar con un asistente de código]
prerequisites: ["Guía 1: U-N1.2, U-N1.4 a U-N1.6, U-N3.2", "Guía 2: U-N5.2, U-N5.3", "Guía 3: U-N7.3 a U-N7.6", "Guía 4: U-N11.1 a U-N11.3", "Complemento de Entorno: U-N6.1"]
sdk_validado: "<SDK de global.json>; asistente de código y versión con que se capturó cada sesión"   # §10, PL-3
traces: [U-N8.0, U-N8.1, U-N8.2, U-N8.3, U-N8.4, T-N8.0.1, T-N8.0.2, T-N8.0.3, T-N8.0.4, T-N8.1.1, T-N8.1.2, T-N8.1.3, T-N8.2.1, T-N8.2.2, T-N8.2.3, T-N8.3.1, T-N8.3.2, T-N8.3.3, T-N8.4.1, T-N8.4.2, T-N8.4.3, EJ-N7.1, EJ-N8.1, EJ-N8.2, EJ-N8.3, EJ-N8.4, EJ-N8.5, EJ-N8.6, EJ-N8.7, EJ-N8.8, EJ-N8.9, EJ-N8.10, EJ-N8.11, EJ-N8.12, EJ-N8.15]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/03-Desarrollo-Tradicional/, Guias/04-Agentes-Orquestacion-Skills-Memoria/, Ejemplos/05-SDD/, Integracion/ID-2-Misma-Porcion-B-Y-C/, 02-Mapa-Conceptual/Mapa-En-Dos-Niveles.md, 03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md]
guia: 5
nucleos: [N8]
escenarios: [E1, E2, E7]
---
```

**Partición:** no se propone. Las dos partes van en un solo documento, como separador del índice y no como nivel de título (§10, PL-2).

**Largo total estimado:** cinco capítulos ≈ 106.000, más la apertura de la guía y de las partes ≈ 4.000: **unos 110.000 caracteres** (rango 75.000–140.000), SIN MEDIR.

## 8. Orden de escritura

**Antes de la guía 5** (`PLAN` §6.3, actualización 18:1x): la guía 3 y la 4 terminadas. En concreto: EJ-N7.6 y EJ-N7.9 (la porción E1 con B), las piezas de U-N11.2 y U-N11.3 y `Plantilla-CLAUDE.md`; de la 1, EJ-N1.11 (esqueleto) y el contrato de U-N3.2; de la 2, U-N5.2, U-N5.3 y T-N5.8.2 escritas antes de la tanda 3 (§9.3, cruce 1); y la lámina de la guía 5 aprobada (`PLAN` §5.2), que pide EJ-N8.11.

```mermaid
flowchart LR
  G3[Guía 3: EJ-N7.6, EJ-N7.9] --> T1
  G4[Guía 4: U-N11.2, U-N11.3] --> T1
  LAM[Lámina de la guía 5 aprobada] --> U0
  subgraph T1[Tanda 1, en paralelo]
    U0[U-N8.0] 
    U1[U-N8.1]
    U2[U-N8.2: EJ-N8.5 a 8.7]
  end
  U2 --> U3[U-N8.3: EJ-N8.8]
  G1[Guía 1: EJ-N1.11] --> U3
  U3 --> U4[U-N8.4: EJ-N8.9]
  G2[Guía 2: U-N5.2, U-N5.3, T-N5.8.2] --> U4
  U4 -.etapa 4.-> C[ID-2C y EJ-N8.10]
```

- **Tanda 1, en paralelo:** U-N8.0, U-N8.1 y U-N8.2. EJ-N8.6 (`spec.md` de E1) sale de la historia de E1 de la guía 3.
- **Tanda 2:** U-N8.3, que pide EJ-N8.6 para EJ-N8.8 y el esqueleto de la guía 1 para implementar una tarea.
- **Tanda 3:** U-N8.4, que pide EJ-N8.8 y las pruebas de la guía 2 para EJ-N8.9.
- **EJ-N8.10** queda A CONSTRUIR en el texto y se verifica con G2 en la etapa 4, con ID-2C (`PL` §9, G2).

## 9. Lo pendiente

### 9.1 SIN VERIFICAR

1. **Clarify en Spec Kit.** La página abierta hoy dice: «For clarification, checklists, and consistency analysis, see the SDD walkthrough» (https://github.com/github/spec-kit, 2026-12-08), sin un comando de aclaración entre los del flujo central. Sigue SIN VERIFICAR, como en `ART` §3.2.
2. **La tabla de decisión de niveles** de `SDDG:L55-L63` (`ART` §5.5.2, T-N8.1.2).
3. **Versiones de las herramientas del ciclo.** `ENM-B` §0 midió Claude Code 2.1.339, Spec Kit 1.4.8 y OpenCode v2.4.5 (con `opencode-ai` 1.19.6 en npm, discrepantes); `ART` §5.4.1 fija Claude Code 2.1.332 (`stable`) para la guía 4. `ART` no fija versiones para la 5: se propone la de la guía 4 (§3.1), y la mesa de escritura la confirma con fuente y fecha.
4. **Si OpenCode corre con el servidor Ollama local** y con qué calidad para Clarify: SIN VERIFICAR. Rige `ART` §5.4.1 (`REV`, AJ-4 y gateway): el asistente con suscripción es herramienta del pasante, nunca motor que sirve a otros.
5. **Horas de la ruta C** (`ART` §4.3.3): SIN VERIFICAR.

### 9.2 Preguntas abiertas de `ART` §10 que tocan la guía

- **L-4** (los tutores, ¿evalúan con la definición de terminado?): la evaluación de U-N8.2 a U-N8.4 se ancla a `PA:L239`.
- **PP-2** (la prueba de identificación como evaluación, umbrales de G4): las trece identificadoras de N8 y las cuatro de U-N8.0.
- **PP-3** (¿cambiar un solo eje alcanza?): EJ-N8.10, en la etapa 4 con PdC-6.
- **PN-3**, respondida: «mapa-medio» se lee como el mapa-simple (U-N8.0).

### 9.3 Cruces para la coordinación

1. **U-N5.8.** `ART` §5.2.1 lo pone en la guía 2, y §4.3.1 y §5.5.2 dicen que su parte de verificación de la spec «va en la parte 2 de la guía 5». Este trazado **no** lo lista como capítulo ni sección: lo aplica en el bloque de U-N8.4 y lo cuenta en la guía 2. Si el trazado de la guía 2 lo excluye, queda sin dueño. Sin ciclo: T-N5.8.2 no espera a U-N8.4 (`ART:L914`: «sólo para la parte de spec»); esa parte va en el bloque de U-N8.4.
2. **El complemento de Mapas** «lo usan las guías 3 y 5 en el escenario del tramo (E3)» (`ART` §4.1.1; `PLAN` §4.1; `MR` §8), pero ninguna unidad de N8 tiene E3 ni pide N9 (`ART` §2.1 y §5.5). Se propone corregir la fila del complemento en una errata, o declarar qué tema de la 5 lo usa. **Aplicada en la 2.1.1 (E1):** la 5 no usa el complemento ni E3 (`ART` §4.1.1), y RL-2 no lo lee (E11, `ART` §4.3.2).
3. **LC-00** dibuja seis pasos para la guía 5; esta lámina, ocho y dos vueltas (§6).
4. **U-N5.4** se aplica en la parte 2 (`ART` §5.5.2) pero no es prerrequisito de U-N8.4: quien escriba la matriz con pruebas contra PostGIS remite a U-N5.4 sin pedirla.
5. **Errata de `ART`.** `ART:L370` y `PLAN:L224` dan el contraste tradicional frente a SDD a U-N8.1, con EJ-N8.10 «como su ejemplo medido»; §5.5.1 pone EJ-N8.12 en U-N8.0 y llama ILUSTRATIVA a EJ-N8.10. El trazado sigue a L370 en el dueño y a §5.5 en el rótulo. **Aplicada en la 2.1.1 (E5):** `ART` §4.1.1 da el dueño a T-N8.1.1; EJ-N8.12 resume y remite, y EJ-N8.10 es la comparación de la etapa 4, con su parte ILUSTRATIVA (`ART` §4.1.1, §5.5.1 y §6). El terminado ya remitía a T-N5.6.3 (1.2, R9): E8 no cambia esta pieza.

### 9.4 Marcas de V-NOV y lo que mide el piloto

- **V-NOV:** «porción» tiene dos sentidos (la del compromiso, A, B y C, y la porción vertical de T-N7.4.3): la guía 5 la glosa en su primer uso y remite (§10, MR-1). Research, Specify, Clarify y Build van con su glosa en español la primera vez. «Subagente» y «deriva», con definición mínima y remisión. T-N8.0.1 y T-N8.1.2 no tienen ejemplo: la parte 4 lo dice y explica por qué (`PL` §5.1).
- **Referencia hacia adelante:** T-N8.1.2 nombra la deriva sólo como remisión (§2).
- **El piloto mide:** el largo real de una sección y de la tabla del mapa; si las identificadoras de N8 pasan G4; cuánto cuesta capturar una sesión con asistente (EJ-N8.7), que no es determinista: el `SALIDA.md` registra una corrida con herramienta, modelo, versión y fecha.

## 10. Ajuste de MR y de PL

Lo que la guía 5 necesita, sin editarlos:

- **MR-1.** En el glosario (`MR` §9), una entrada «Porción (vertical)»: «una funcionalidad que atraviesa todas las capas» (`PC:L255`; T-N7.4.3), que en la guía 5 sale de una historia del Sprint; y que se distinga de «Porción» A, B y C del compromiso.
- **MR-2.** En §7, línea C, los nombres del curso con su glosa: Research (investigar), Specify (especificar), Clarify (aclarar), Build (construir: plan, tareas, implementar y verificar) (`ART` §5.5.1).
- **MR-3.** En §8, la fila del complemento de Mapas dice «Guías 3 y 5 (E3)»: ver §9.3, cruce 2. La del complemento de Entorno omite la guía 7 (`ART` §4.1.1).
- **MR-4.** En §10, `ART` es la 2.1, no la 2.0.
- **PL-1.** La línea de cabecera de las guías 4, 5 y 6 admite la recomendación de la ruta: «Marca PPS: sin fuente en el Plan (ruta C: esencial) · Escenarios: … · Ejemplos: …».
- **PL-2.** Las partes de una guía (la 5: «Parte 1 · El diseño», «Parte 2 · Las pruebas») van como separador sin nivel de título, para no cambiar los niveles de `PL` §2 ni las anclas.
- **PL-3.** `sdk_validado` suma el asistente de código y su versión cuando la salida capturada es una sesión con asistente.
- **PL-4.** La parte 4 de un ejemplo con asistente dice que la corrida no es determinista y registra herramienta, modelo, versión y fecha.
- **PL-5.** En la parte 3, cuando cuatro o más escenarios no aplican por la misma razón (en la 5, E3 a E6), se admite una fila «E3 a E6 · No aplica: …». Es criterio de `PL` §10, punto 4: lo decide el piloto.
- **PL-6.** El bloque de aplicación sin id dentro de un capítulo (U-N8.4) es una remisión ampliada: nombra cada tema dueño de la guía 2 en una o dos líneas y no lleva las siete partes.

## Control de cambios

| Versión | Quién | Cambio |
| --- | --- | --- |
| 1.0 | trazador de G5 | Trazado |
| 1.1 | aplicador de G5 | Aplica la refutación: `Trazado.aplicacion.md` |
| 1.2 | Aplicador de los cruces (carta `EXP2/evidencia/015`), 2026-12-08 | Aplica los cruces de `Coordinacion-Trazados.md` §2: R1, R4 y R6 (§4: guía 1, complemento de Entorno y complemento de Mapas entre quienes toman de la 5); R9 (§4: el terminado remite a T-N5.6.3); L2 (§6, elemento 3 y boceto: pastillas 1, 2, 3, 4, 6 y 9 de LG-03, literales). Detalle en `../Aplicacion-Cruces.md` |
| 1.3 · 2.1.1 | Aplicador de la 2.1.1 (carta `EXP2/evidencia/016`, fase 1186), 2026-12-08 | §6, paso 1: «Notas de una página, con fuente», el literal de `ART` §5.5.1 (E10). §9.3: cruces 2 (E1 y E11) y 5 (E5) resueltos. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` |

Sigue: refutación · refutador G5
