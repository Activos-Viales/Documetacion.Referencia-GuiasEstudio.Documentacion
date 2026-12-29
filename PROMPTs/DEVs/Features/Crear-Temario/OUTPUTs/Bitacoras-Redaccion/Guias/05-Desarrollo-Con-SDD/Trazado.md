| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-09 |
| Pieza | G5 · Guía 5 · «SDD (Spec Kit)» (U-N8.0 y N8): el SDD de Spec Kit, la herramienta abierta de GitHub (quien pidió, P-9, 9/12 14:34) |
| Fase | 1237; carta `EXP2/evidencia/028-carta-rediseno-guia-5-sdd-estandar.md` §3.7. Ajuste 2.1: fase 1244; carta `EXP2/evidencia/029-carta-vuelta-corta-lg-05e.md` §2.2. Ajuste 2.2: fase 1251; carta `EXP2/evidencia/034-carta-investigacion-sdd.md` §2.1 |
| Autor | retrazador de la pieza G5; el ajuste 2.1, el ajustador del trazado; el ajuste 2.2, el ajustador de la fase 1251 |
| Temario que traza | `RN8` = `Notas/Rediseno/Rediseno-N8.md`, con la refutación aplicada; donde `RN8` dice «=», `ART` 2.1 §5.5. La errata 2.1.3 §1 (`CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`) todavía no está aplicada a `ART`: hasta entonces, si difieren, manda `RN8` |
| Fuentes leídas | Carta 028, entera; `RN8`, entero; `Rediseno.aplicacion.md`; `REF` = `Rediseno.refutacion.md`; `SKI` = `SpecKit.investigacion.md`; `Guia-Equipo.semilla.md` §4; la errata 2.1.3 §1; el trazado 2.1, entero (`Trazado-2.1.md`); `LAM/LG-05E-SDD-Estandar/LEEME.md` y los textos de `LG-05E.def.json`; `ART:L241`, `L497` y `L1021`; el índice de `TR4`. **Ajuste 2.2:** la carta 034, entera; `IS/Plan.md` e `IS/Sintesis.md`, enteros; de `IS/Fuentes.md`, las filas de las claves que este trazado cita; `Verificacion-3.md` |
| Investigación propia | Ninguna búsqueda ni página abierta: el dominio lo investigaron `SKI` y `EQI` en esta fase. Las citas de Spec Kit son de segunda mano, por `SKI`, `REF` y `RN8`; no abrí el clon. **Ajuste 2.1:** el ajustador miró la imagen de `ESQ` y abrió el 9/12/2026 la página de su video y, de `SK` en `v1.4.9`, `docs/installation.md`, `templates/commands/converge.md` y `README.md`: las citas de §3 y §6 que llevan esos archivos son de primera mano. **Ajuste 2.2:** ninguna búsqueda ni página abierta: la investigación es la de `IS` (fase 1250), y sus búsquedas están en `IS/Busquedas.md`. El ajustador cotejó el 9/12/2026 cada cita que entra: las de `SK`, en el clon `v1.4.9` (`LICENSE`, `SUPPORT.md:14`, `docs/guides/agentic-sdlc.md:284` y `extensions/github/README.md:3`), de primera mano; las de páginas web (I1-F01, I1-F03, I1-F05, I1-F07, I1-F09, I1-F10 y R-F03), en los textos que bajó `IS`, no en la página |

# Trazado de la guía 5 · SDD (Spec Kit)

Raíz y siglas: las del trazado 2.1 y las de la carta 028 §2. `SK` es Spec Kit en la etiqueta `v1.4.9` (commit `37ab63b`, 8/12/2026); `SK-n`, el paso n del ciclo (`SKI` §2); `BB`, `KI`, `BM` y `EQI`, las de `SKI` §0 y de `RN8`; `ESQ`, el esquema SDLC ↔ SDD que trajo quien pidió, con su video (§3); `IS` = `Notas/Investigacion-SDD/`, la investigación de la fase 1250 (2.2): las claves `I1-…` a `I4-…` y `R-…` son las de `IS/Fuentes.md`, que da de cada una la URL, el tipo, el peso y cuánto se leyó. Este trazado es la spec de la guía (`PLAN` §6.3): la etapa 2 escribe a partir de él y no vuelve a decidir. El trazado anterior queda en `Trazado-2.1.md`, sin cambios.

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

**Qué cambia y qué se conserva** (carta 028 §0; `RN8` §0).
- La guía enseña el SDD de Spec Kit, puro: una persona con su agente, por funcionalidad, para el diseño y para las pruebas.
- **Salen** el puente al descenso de producto (los dos niveles, T-N8.0.2) y el equipo, que van a la guía aparte; y `DOC-SDD`, con las siete propiedades y los arcos de vuelta.
- **Entran** el mapa de la estructura, que abre la guía; el ciclo de Spec Kit 1.4.9, SK-0 a SK-9; y cuatro temas nuevos, contra uno que sale.
- **Se conservan** del trazado 2.1 las dos partes, el bloque de aplicación de la guía 2 sin id y el orden de lectura dentro de U-N8.1 y U-N8.4. La matriz criterio → prueba y la revisión por criterios quedan rotuladas «criterio de esta guía».
- «Porción» pasa a «funcionalidad», y «asistente», a «agente».
- **Ajuste 2.2** (carta 034 §2.1; `IS/Sintesis.md` §2). No cambian las unidades, los temas ni el orden. «Estándar» se define con su fuente oficial (§2, apertura). Las críticas publicadas entran, citadas, en T-N8.1.1, T-N8.1.2 y T-N8.4.3. T-N8.0.3 pregunta primero si el cambio lleva spec. T-N8.3.2 remite a la guía de equipo por los issues. El detalle, en §3, «Ajustes por tema».

## 1. Ficha de la guía

**Para quién.** El practicante de la PPS, perfiles A, B y C (`ART` §2.3), que ya sabe la arquitectura de la guía 1, ya escribió a mano una skill y un agente con la guía 4 y va a construir una funcionalidad del caso con un agente de código. No hace falta haber leído la guía 3: la guía arranca de una funcionalidad en una frase («quiero que el sistema haga esto») y no de una historia que baja de un Sprint.

**Qué deja.** Al terminar, el lector:
- **ubica** cada pieza y cada paso: dice quién orquesta, qué artefacto falta y qué decide la persona (U-N8.0);
- **explica** en qué difiere SDD del pedido suelto, de la cascada y de la documentación generada, **nombra** los pasos del ciclo y **elige** el nivel de spec (U-N8.1);
- **escribe** la constitución del proyecto vial, **especifica** E1 en `spec.md` desde una frase y **corre** Clarify (U-N8.2);
- **deriva** `plan.md` y `tasks.md`, **ordena** por capa, **revisa** los artefactos antes de implementar e **implementa** con un agente (U-N8.3);
- **pide** las pruebas desde la spec, **corre** converge, **arma** la matriz criterio → prueba sin filas vacías, **distingue** un defecto de implementación de un cambio de intención y **actualiza** la spec cuando E2 cambia el comportamiento (U-N8.4).

Los artefactos que quedan son los de EJ-N8.5 a EJ-N8.9, EJ-N8.17 y EJ-N8.18, sobre la funcionalidad E1. **Se comprueba** con la prueba de identificación y con los puntos 1, 2, 3, 4 y 6 de la definición de terminado (`PA:L239`). Los puntos 1 y 4 («demostrados ante un compañero», «revisada») son exigencia del Plan al pasante, fuera del ciclo. U-N8.0 se evalúa ubicando cinco artefactos de E1 sobre EJ-N8.18 (`RN8` §0 y §2; `REF` 3).

**Qué hay que saber antes, por guía.** Guía 1 (U-N1.2, U-N1.4 a U-N1.6, U-N3.2); guía 2 (U-N5.2 y U-N5.3; U-N5.5 para la E2E); guía 4 (U-N11.2 y U-N11.3, con su prerrequisito U-N11.1); complemento de Entorno (U-N6.1). La guía 3 deja de ser requisito: U-N7.3 a U-N7.5 son sólo recomendadas para U-N8.1. La guía 5 espera la 4, no la 3 (`RN8` §8, sobre `PLAN` §6.3).

**Por unidad** (`RN8` §2; «=» resuelto con `ART` §5.5):

| Unidad | Prerrequisitos |
| --- | --- |
| U-N8.0 | U-N11.2 y U-N11.3 (guía 4). Para T-N8.0.5: Python 3.11+, `uv` y la clave de integración del agente (§9.3, cruce 8) |
| U-N8.1 | U-N1.2. Recomendadas: U-N7.3, U-N7.4 y U-N7.5 |
| U-N8.2 | U-N8.1; U-N1.2, U-N1.6. Sin U-N7.3: la frase de E1 la da `Caso-De-Estudio.md` |
| U-N8.3 | U-N8.2; U-N1.4 a U-N1.6; U-N5.2; U-N6.1 |
| U-N8.4 | U-N8.3; U-N5.2, U-N5.3; U-N3.2; U-N5.5, para la E2E (EJ-N8.17) |

**Rutas de lectura** (`ART` §4.3.2). RL-1, después de la 4 «si va a trabajar con SDD»; RL-2 (1, 2, 4 y 5); RL-4, sólo si la ruta de la PPS toma C: U-N8.0, T-N8.2.2 y T-N8.4.1, con U-N11.1 a U-N11.3 antes, y ya sin U-N7.5 (`RN8` §8); RL-5, por pregunta. No la usan RL-3 ni RL-6.

**Escenarios.** E1 en todas (la funcionalidad conducida: el alta de un tramo) y E2 en U-N8.3 y U-N8.4 (el cambio que entra por la spec). El foco de U-N8.0 pasa a «C · E1». E7 sale de las unidades y queda sólo en EJ-N8.10 y EJ-N8.12 (`RN8` §2; `REF` 7). Contextos: C1 en todas y C4 en U-N8.2. E3 a E7 van «No aplica» en la parte 3 de cada sección, con su motivo.

## 2. Índice de la guía, como lo ve el lector

El orden de los capítulos es el de `ART`. Las secciones van en orden de lectura, no por número de id (`RN8` §2), y la apertura de cada capítulo lo avisa:
- en U-N8.0, las piezas (T-N8.0.5 y T-N8.0.6) se leen antes que el ciclo (T-N8.0.4), y ubicarse (T-N8.0.3) cierra;
- T-N8.1.2 cierra U-N8.1, como en el 2.1;
- checklist corre entre plan y tasks (SK-5), pero T-N8.3.4 se lee después de Tareas;
- converge (T-N8.4.4) abre la parte 2, porque es el paso que cierra el ciclo; T-N8.4.3 va antes de T-N8.4.2, como en el 2.1. Converge no corre pruebas: contrasta el código con la spec, el plan y las tareas, y agrega tareas (§6). Las pruebas se corren en T-N8.4.1 y en el bloque de la guía 2;
- en pasos, el corte es éste: **la parte 1 va de SK-0 a SK-8** (implement, T-N8.3.3, queda en el diseño) **y la parte 2 empieza en SK-9.** La lámina corta en el mismo lugar (§6).

**SDD (Spec Kit)**

*Apertura de la guía:* qué es, para quién, qué deja, qué hay que saber antes, cómo se lee (las dos partes) y la lámina. Dice qué es Spec Kit y qué no es, con esta línea: «Spec Kit es la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad; no es una norma de un organismo ni un consenso de la industria» (I1-F01; I1-F02: `LICENSE` y `SUPPORT.md`; la mitad negativa, «no es una norma… ni un consenso», es una ausencia y la sostienen las búsquedas R-B01, R-B05 y R-B16 de `IS/Busquedas.md`, que no hallaron a nadie que lo llame norma ni estándar de la industria; la desarrolla T-N8.1.1, §3). Lleva **una sola línea** sobre el equipo: «Cómo trabaja un equipo con SDD es la guía 8», con enlace a U-N14.5 (errata 2.1.3, `ERR` §2; antes, «…es otra guía, A CONSTRUIR»: carta 028 §0.2; `RN8` §4).

*Parte 1 · El diseño* (sobre la arquitectura de la guía 1; la guía 4 es la primera parte)

1. **U-N8.0 El mapa de la estructura: de una funcionalidad al código** — Tengo una funcionalidad en una frase: ¿qué piezas hay entre lo que pido y el código, y quién decide cada paso?
   - T-N8.0.1 De una funcionalidad a la spec
   - T-N8.0.5 Las capas de la estructura
   - T-N8.0.6 Quién orquesta: las variantes
   - T-N8.0.4 Quién hace qué en cada paso
   - T-N8.0.3 Ubicarse: qué paso aplico
2. **U-N8.1 Qué es SDD y por qué existe** — ¿Qué artefacto manda, en qué orden se produce y cuánto tiene que vivir?
   - T-N8.1.1 SDD y sus vecinos
   - T-N8.1.3 El ciclo de Spec Kit
   - T-N8.1.2 Los tres niveles
3. **U-N8.2 Constitución y especificación** — ¿Qué reglas valen siempre, y qué debe hacer esta funcionalidad sin decir cómo?
   - T-N8.2.1 Constitución
   - T-N8.2.2 Specify
   - T-N8.2.3 Clarify
4. **U-N8.3 Del plan al código sobre Clean** — ¿Cómo paso de la spec al código por capas, sin que el agente decida?
   - T-N8.3.1 Plan
   - T-N8.3.2 Tareas
   - T-N8.3.4 Checklist y analyze
   - T-N8.3.3 Implementar con un agente

*Parte 2 · Las pruebas*

5. **U-N8.4 Verificar contra la spec** — ¿Cómo sé que el código hace lo que la spec pide, y qué hago cuando no?
   - T-N8.4.4 Converge
   - T-N8.4.1 Verificación de conformidad
   - *Las pruebas de la guía 2, pedidas desde la spec* (bloque de remisión, sin id: §4; va junto a la matriz y lleva EJ-N8.17)
   - T-N8.4.3 Revisión humana y firma
   - T-N8.4.2 Deriva: el cambio entra por la spec

Las preguntas de U-N8.0, U-N8.2 y U-N8.3 las ajustó este trazado a «funcionalidad» y «agente»: `RN8` no trae la pregunta de las unidades.

**Cuenta** [sobre `RN8` §2, con `grep -o` y `sort -u`: §8]: 5 unidades y 19 temas, cada uno una sola vez. T-N8.0.2 se retira y no se reusa. Son nuevos T-N8.0.5, T-N8.0.6, T-N8.3.4 y T-N8.4.4.

**Consultas** (`ART` §8): CON-4 → T-N8.1.1 (dueña) y T-N8.0.1; CON-5 → T-N8.1.3; CON-6 → T-N8.0.3; CON-7 → guía 4, y remite T-N8.0.5; CON-2, con SDD → U-N8.3. CON-5 y CON-7 cambian de tema por `RN8` §8.

## 3. Tabla de capítulos

**Los temas.** El paso, la pregunta identificadora y el «qué es · qué no es» de los 19 están en `RN8` §2, y quien escribe los toma de ahí, con los «Ajustes por tema» de más abajo (2.2), que mandan donde difieran de `RN8`; el paso de cada tema está también en la tabla de §6.
- **Nuevos:** T-N8.0.5, T-N8.0.6, T-N8.3.4 y T-N8.4.4.
- **Cambian de título:** T-N8.0.1 (antes «Qué cambia con el SDD»), T-N8.1.3 («El ciclo adoptado»), T-N8.2.2 («Research y Specify»), T-N8.3.3 («…con un asistente») y T-N8.4.2 («Deriva y arcos de vuelta»).
- **Identificadora nueva:** los cuatro nuevos, T-N8.0.1, T-N8.0.3 y T-N8.2.2. Las otras doce son las de `ART` §5.5, sin cambio.
- **Sin paso propio:** T-N8.0.1, T-N8.0.3, T-N8.0.6, T-N8.1.1, T-N8.1.2, T-N8.4.1, T-N8.4.2 y T-N8.4.3.

**Ajustes por tema** (2.2: carta 034 §2.1; `IS/Sintesis.md` §2). Seis temas suman o cambian texto sobre lo que trae `RN8` §2. Donde difieran, manda esta tabla. Las citas van literales, con su clave de `IS/Fuentes.md`; quien escribe toma de ahí la URL y la fecha de lectura.

| Tema | Qué suma o cambia | Fuente |
| --- | --- | --- |
| T-N8.1.1 | **Qué es Spec Kit y qué no es** (el título de la guía es «SDD (Spec Kit)», P-9). Lleva la línea de la apertura (§2), en lugar de «"estándar" es una convención» (`RN8` §0 y §2). La sostienen el anuncio, «Spec Kit, our new open sourced toolkit for spec-driven development» (blog de GitHub, 2/9/2025); la licencia, «MIT License / Copyright GitHub, Inc.» (`SK`, `LICENSE`); y quién lo mantiene, «maintained by GitHub staff and the community» (`SK`, `SUPPORT.md:14`). **Sale el apoyo en `BB`:** su frase, «the term "spec-driven development" isn't very well defined yet», habla del término SDD, no de «estándar». **La mitad negativa** («no es una norma de un organismo ni un consenso de la industria») es una ausencia: la sostienen R-B01 (la documentación de GitHub), R-B05 (la web, «de facto standard») y R-B16 (Hacker News, «de facto» e «industry standard»), registradas en `IS/Busquedas.md`, sin aciertos | I1-F01; I1-F02; I1-F03; R-B01, R-B05, R-B16 |
| T-N8.1.1 | **«No es cascada»** va con la crítica y con la respuesta, las dos citadas. La crítica: «SDD reminds me of the Waterfall model» (F. Zaninotto, Marmelab, 12/11/2025). La respuesta del autor de Spec Kit: «It's also not about waterfall planning» (D. Delimarsky, 15/9/2025). Que eso dependa del tamaño de la spec va rotulado como inferencia (`IS/Sintesis.md` §2) | I1-F09; I1-F10, leída en parte |
| T-N8.0.3 | Antes de elegir el paso, **si el cambio lleva spec:** «A small change can stay in an issue and PR» (`SK`, `docs/guides/agentic-sdlc.md:284`). Suma el dato de una medición, rotulado **autopublicado** (una consultora sobre sí misma, sin revisión externa): 50 tickets, una spec por ticket; «A spec paid for itself on feature and data-pipeline tickets and did not pay for itself on bug-fix, refactor, or test-writing tickets». Con su límite, que la fuente declara: «One team ran the benchmark» | I3-F1; R-F03, leída en parte |
| T-N8.1.2 | «spec-first only» va **con su fecha:** Böckeler, 15/10/2025. Suma el riesgo de conservar todo: «verbose, unmaintained and contradictory specs» (Thoughtworks, Radar, «AI-driven documentation sprawl», Caution, 4/11/2026) | I1-F03; I1-F07 |
| T-N8.4.3 | **El costo de revisar:** «I'd rather review code than all these markdown files» (Böckeler). Y su mitigación: «Customizing Spec Kit templates and instructions» (Thoughtworks, Radar, «GitHub Spec Kit», Assess, 15/4/2026) | I1-F03; I1-F05 |
| T-N8.3.2 | **Una línea:** las tareas de `tasks.md` pasan a issues de GitHub con la extensión `github`, incluida y opcional («bundled, **opt-in** extension»; su comando, `speckit.github.taskstoissues`: `SK`, `extensions/github/README.md:3`). No se enseña acá: remite a la guía 8, U-N14.5 (errata 2.1.3; antes, «A CONSTRUIR») (§4) | I3-F1 |

**Marca PPS.** Las cinco unidades y los 19 temas: «sin fuente en el Plan» (`ART:L497`). «Ruta PPS si toma C», como recomendación en la línea de cabecera (§10, PL-1): **esencial** T-N8.0.1, T-N8.0.3, T-N8.0.4, T-N8.0.5 (sin SK-0 no corre T-N8.2.2), T-N8.2.2 y T-N8.4.1; **opcional** las demás, con T-N8.0.6, T-N8.3.4 y T-N8.4.4 (`RN8` §2; `REF` 4).

**Carpetas** (`ART` §6, «Dónde viven»; `DEV:L379`): los A CONSTRUIR, en `RG/Ejemplos/05-SDD/EJ-N8.k-<nombre-corto>/`, con `README.md` y `SALIDA.md`. EJ-N8.10, en `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md`. EJ-N8.16 es externo: se cita con URL, etiqueta y fecha, y no se copia. Los nombres de carpeta de EJ-N8.9 y EJ-N8.17 son propuesta de este trazado.

**Largo.** Unos 6.000 caracteres por sección (rango 4.000 a 8.000) y unos 1.500 por apertura de capítulo: SIN MEDIR hasta el piloto.

| Capítulo | Secciones | Escenarios | Ejemplos (id · estado · dónde) | Fuentes que lee quien escribe | Largo estimado |
| --- | --- | --- | --- | --- | --- |
| **U-N8.0** El mapa de la estructura | T-N8.0.1; T-N8.0.5; T-N8.0.6; T-N8.0.4; T-N8.0.3 | E1 · C1 | T-N8.0.1: ninguno (§9.4). T-N8.0.5: EJ-N8.5 · AC, se cita (lo construye U-N8.2); EJ-N8.18 · AC · `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`. T-N8.0.6: EJ-N8.18. T-N8.0.4: ninguno (§9.3, cruce 9). T-N8.0.3: EJ-N8.18, que además evalúa la unidad | `RN8` §0, §1, §2 y §4 (las dos tablas del mapa se copian con sus fuentes); `SKI` §1, §2, §4 y §6; `REF` 6 y 12; de `SK`: `README.md`, `docs/installation.md:31`, `docs/how-to/existing-projects.md:16`, `docs/workflows/overview.md:77`; `KI`; `BM` (`docs/start/`, `docs/agents/`); `EQI` §2; T-N11.2.1, T-N11.2.3, T-N11.3.1, T-N11.3.2 y T-N11.5.1, sólo para remitir; (2.2) de `IS`, para T-N8.0.3: I3-F1 y R-F03 | 5 × 6.000 + 1.500 ≈ 31.500 (21.500–41.500); las dos tablas suman unos 2.000 |
| **U-N8.1** Qué es SDD y por qué existe | T-N8.1.1; T-N8.1.3; T-N8.1.2 | E1 · C1 (§9.3, cruce 10) | T-N8.1.1, dueña de tradicional frente a SDD: EJ-N8.12 · AC · `03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md`, que es la tabla B ↔ C de `RN8` §5; la tabla SDLC ↔ SDD de este §3, que va en el texto y no cambia EJ-N8.12; EJ-N8.4 · E, contraejemplo · la ruta de `ART` §6; EJ-N8.10 · AC · ILUSTRATIVO, se cita. T-N8.1.3: EJ-N8.16 · Ext (la página del ciclo). T-N8.1.2: ninguno (hueco declarado en `ART`) | `RN8` §2 y §5; `SKI` §2, §5, §7 y §8; `BB`; de `SK`: `docs/reference/agentic-sdd.md:15`, `README.md:105-121`, `docs/how-to/persisting-specs.md`; `CURSO` y `KI`, como contraste; `ESQ`, que se cita y no se reproduce; `ART` §5.5.2; `N8` §4.1 y §7.1; `SDDG:L55-L63`, SIN VERIFICAR; (2.2) de `IS`: I1-F01 e I1-F02 («estándar»), I1-F09 e I1-F10 (cascada), I1-F03, que es `BB` releída entera, e I1-F07 (niveles) | 3 × 6.000 + 1.500 ≈ 19.500 (13.500–25.500); la tabla B ↔ C suma unos 2.000, y la SDLC ↔ SDD, unos 1.500 (SIN MEDIR) |
| **U-N8.2** Constitución y especificación | T-N8.2.1; T-N8.2.2; T-N8.2.3 | E1 · C1, C4 | T-N8.2.1: EJ-N8.5 · AC · `Ejemplos/05-SDD/EJ-N8.5-Constitucion/` (Spec Kit fijado, `specify init` sobre el esqueleto EJ-N1.11 y la constitución vial). T-N8.2.2: EJ-N8.16 · Ext (`spec-template.md`); EJ-N8.6 · AC · `Ejemplos/05-SDD/EJ-N8.6-Spec-E1/`, con el pedido suelto como versión mala. T-N8.2.3: EJ-N8.7 · AC · `Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/`, corrido con SK-3 | `RN8` §2 y §7; `SKI` §2 y §3; `REF` 6; de `SK`: `templates/spec-template.md`, `templates/commands/` (constitution, specify y clarify), `docs/reference/agentic-sdd.md:55`; `ART` §5.5.2; `PC:L221`, `L229-L237`, `L338` y `PA:L239`, para la constitución vial; `Caso-De-Estudio.md`, la frase de E1 | 19.500 (13.500–25.500) |
| **U-N8.3** Del plan al código sobre Clean | T-N8.3.1; T-N8.3.2; T-N8.3.4; T-N8.3.3 | E1, E2 · C1 | T-N8.3.1 y T-N8.3.2: EJ-N8.16 · Ext (`plan-template.md`, `tasks-template.md`); EJ-N8.8 · AC · `Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/`. T-N8.3.4: EJ-N8.8 (el checklist y el informe de analyze). T-N8.3.3: EJ-N8.9 · AC (implement) | `RN8` §2; `SKI` §2 y §3; `REF` 8 y 12; de `SK`: `templates/plan-template.md`, `templates/tasks-template.md`, `templates/commands/` (plan, checklist, tasks, analyze e implement); `EQI` F10; `ART` §5.5.2; `PC:L232`; `PA:L280`; `BB` (costo); (2.2) de `IS`, para T-N8.3.2: I3-F1 (`extensions/github/README.md`) | 4 × 6.000 + 1.500 ≈ 25.500 (17.500–33.500) |
| **U-N8.4** Verificar contra la spec | T-N8.4.4; T-N8.4.1; bloque de la guía 2; T-N8.4.3; T-N8.4.2 | E1, E2 · C1 | T-N8.4.4, T-N8.4.1, T-N8.4.3 y T-N8.4.2: EJ-N8.9 · AC · `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/` (implement con las pruebas pedidas en SK-2, converge, la matriz y el cambio de E2 por la spec). Bloque: EJ-N8.17 · AC · `Ejemplos/05-SDD/EJ-N8.17-E2E-Desde-La-Spec/`, partes a y b | `RN8` §2, §3 y §5; `SKI` §3 y §5; `REF` 1, 2, 3, 8 y 10; de `SK`: `templates/commands/tasks.md:148`, `templates/commands/converge.md`, `docs/how-to/evolving-specs.md`; `EQI` F3 y F6; `ART` §5.5.2 y, de §5.2.1, U-N5.8 y la tabla B5; `ENM-A` B5 y B6; `PA:L239`; (2.2) de `IS`, para T-N8.4.3: I1-F03 e I1-F05 | 4 × 6.000 + 1.500 + 2.500 (bloque) ≈ 28.000 (19.000–36.500) |

**Catálogo de la pieza** (cada id una vez; `RN8` §7): EJ-N8.4, existente; EJ-N8.16, externo; EJ-N8.5 a EJ-N8.10, EJ-N8.12, EJ-N8.17 y EJ-N8.18, A CONSTRUIR. **Salen de la guía 5** EJ-N8.1, 8.2, 8.3 y 8.15 (con `DOC-SDD`) y EJ-N8.11 (a la semilla de la guía aparte). EJ-N7.1 deja de usarse acá: lo usaba T-N8.0.2. EJ-N8.13 y EJ-N8.14 siguen sin uso.

**Quién corre los ejemplos** (`RN8` §7). El ejecutor de la mesa, con Spec Kit 1.4.9 y su agente de código, que es su herramienta de trabajo y nunca el motor de una aplicación (AJ-4). Cada `SALIDA.md` registra herramienta, modelo, versión y fecha. Ningún ejemplo promete el ciclo con un modelo local (§9.1). Los datos del caso son inventados, ILUSTRATIVOS (`ART` §10, L-2).

**B frente a C, como contraste** (`RN8` §5). La tabla B ↔ C vive en T-N8.1.1 (decisión de este trazado: es la dueña del contraste, `ART` §4.1.1) y EJ-N8.12 la resume. Se lee lado a lado, y ninguna fila dice que una línea baja a la otra. Sus equivalencias son analogías, «criterio de esta guía», y la fila «Reglas de siempre» va rotulada como inferencia (`REF` 11). En la parte 3 de cada sección, B se nombra en una línea y remite a esa tabla. `ART` §5.5 da B «no aplica» en T-N8.0.3, T-N8.0.4, T-N8.2.1, T-N8.2.3, T-N8.3.1 y T-N8.4.2; este trazado propone lo mismo para los cuatro temas nuevos. Donde la tabla trae una analogía (Clarify y el refinamiento, por ejemplo), la parte la cita como tal.

**El SDLC clásico frente al SDD, como contraste** (carta 029 §1.3). Quien pidió trajo un esquema, `ESQ`, que pone lado a lado las fases del ciclo de vida clásico del desarrollo de software (SDLC) y las del «SDD moderno». La guía arma su propia tabla y cita la fuente; no reproduce la imagen. La tabla vive en T-N8.1.1, junto a la B ↔ C, y se lee igual: lado a lado, sin que una columna baje a la otra. Las dos primeras columnas son los rótulos de `ESQ`; las otras dos son de este trazado, sobre `SK`. **Donde el esquema y Spec Kit no coinciden, la fila lo dice y manda Spec Kit.**

| SDLC clásico (`ESQ`) | SDD moderno (`ESQ`) | En Spec Kit 1.4.9 (§6) | Diferencia con Spec Kit |
| --- | --- | --- | --- |
| Planificación + Estándares | Constitución del Proyecto | SK-1 · `constitution.md` | Coincide en los estándares: la constitución son principios para todas las funcionalidades. No planifica plazos ni alcance (inferencia de este trazado, sobre la fila «Lo que C no trae» de `RN8` §5) |
| Análisis de Requisitos | Especificación - Spec | SK-2 · `spec.md`; SK-3 clarify, opcional | Coincide. En `SK` la spec es de una funcionalidad, no del sistema entero |
| Diseño | Plan Técnico | SK-4 · `plan.md` | Coincide |
| Desglose de Trabajo | Tareas | SK-6 · `tasks.md`; SK-5 checklist y SK-7 analyze, opcionales | Coincide. Los dos opcionales revisan lo escrito (los requisitos y la consistencia): no desglosan |
| Implementación | Implementación - IA + Revisión | SK-8 · el código | En `SK` la revisión no es un paso: la persona revisa el resultado de cada comando antes de seguir («reviewing each result before continuing», `README.md:107`). La revisión por criterios y la firma (T-N8.4.3) son criterio de esta guía |
| Testing / QA | Validación contra Spec | SK-9 converge; las pruebas, en T-N8.4.1 y el bloque de la guía 2 | **Choca, y manda Spec Kit.** entre los comandos de `SK` v1.4.9 no hay un paso propio de pruebas ni de validación. Converge contrasta el código con la spec, el plan y las tareas, y agrega tareas a `tasks.md` (`templates/commands/converge.md`). Las pruebas hay que pedirlas en la spec (`REF` 1); verificar es correrlas y llenar la matriz, que es criterio de esta guía |
| Mantenimiento | Cambios iniciados | ↺ V2 · T-N8.4.2 | Coincide en el sentido: si cambia un requisito, primero cambia la spec. En la imagen la caja dice sólo «Cambios iniciados»; «en la spec» es la lectura de la carta 029 |

**Otras diferencias con Spec Kit.** El esquema son siete fases en fila, una contra una. El ciclo de `SK` tiene diez pasos, SK-0 a SK-9: suma preparar el repo, tres pasos opcionales (clarify, checklist y analyze) y converge. La constitución se escribe una vez por proyecto; lo demás se repite por funcionalidad, con dos vueltas (§6).

**La fuente de `ESQ`.**
- **La imagen:** `CT/INPUTs/Equivalencia-Tracicional-Medologia-Tradicional-Vs-SDD.bmp`, de quien pidió (`CT/INPUTs/Fuentes.md`). La miré: trae los siete pares de la tabla, bajo los rótulos «SDLC (Ciclo de Vida del Desarrollo de Software) Clásico» y «SDD Moderno».
- **El video:** «El fin del Vibe Coding: Crea software robusto con este método», del canal MoureDev by Brais Moure, publicado el 27/8/2026, de 2 h 3 min: https://www.youtube.com/watch?v=5HaOxAAA5qI. Abrí la página el 9/12/2026; el título y el canal coinciden con los del servicio oEmbed de YouTube. El autor, Brais Moure, sale del nombre del canal.
- **Lo que dice la página:** la descripción lo presenta como «Curso completo de Spec-Driven Development (SDD) desde cero», y trae los capítulos «00:15:47 | El flujo de desarrollo clásico» y «01:42:18 | Paso 7: Validación».
- **La procedencia:** la da quien pidió, que vio el video (9/12 09:5x: «el autor plantea ese esquema en su canal»). Sin verificar quedan sólo el minuto y la última caja (§9.1, punto 10).

Quien escribe cita el canal, el título, la fecha y la URL, y no copia la imagen.

**Lo que se rotula «criterio de esta guía»:** la matriz criterio → prueba (ancla: la cobertura requisito → tarea de analyze), la revisión por criterios y no por el diff, y el orden regla → API → pantalla, que entra como regla de la constitución.

## 4. Remisiones

**Lo que la guía 5 toma de otras** (una o dos líneas y el enlace al ancla del tema, `PL` §2):

| De | Qué | Dónde lo usa |
| --- | --- | --- |
| Guía 4, la primera parte | El agente (T-N11.2.1), la orquestación (T-N11.2.3), la skill (T-N11.3.1), la memoria como mecanismo (T-N11.3.2) y BMAD (T-N11.5.1). Allí se escriben a mano una skill y un agente; acá Spec Kit es eso mismo, empaquetado por paso. **Hueco:** el prompt estructurado no lo enseña ninguno de sus 17 temas (§9.3, cruce 5) | U-N8.0 entero; T-N8.2.1; EJ-N8.10 («C a mano» frente a «C con Spec Kit») |
| Guía 1 | Regla de dependencia (U-N1.2); capas Domain y Application y su estructura física (U-N1.4 a U-N1.6); el contrato OpenAPI (U-N3.2); el esqueleto EJ-N1.11, sobre el que corre `specify init`; el sistema de diseño V2 para la pantalla (`PLAN` §5.5) | T-N8.0.5, U-N8.2, U-N8.3, T-N8.4.1 |
| Guía 2 | La prueba depende de la capa (T-N5.1.4); unitarias (U-N5.2); integración en proceso (U-N5.3) y contra PostGIS (U-N5.4); **E2E (U-N5.5), con la que se escribe el caso de EJ-N8.17**; del criterio al caso (U-N5.6) y plan de pruebas (U-N5.7), como contraste con B; U-N5.8, en su parte de verificación de la spec, con T-N5.8.2 (toda prueba generada con IA se ve fallar antes de aceptarla); la definición de terminado, cuyo dueño es T-N5.6.3 | Bloque de U-N8.4 (los capítulos de pruebas de la 5 «aplican» y no son dueños: `ENM-A` B5); T-N8.4.1 |
| Guía 3 | Sólo como contraste, en la tabla B ↔ C: la historia con criterios (U-N7.3), el refinamiento (T-N7.5.2) y las tareas por capa (EJ-N7.9). Ninguna sección la pide | T-N8.1.1 |
| Complemento de Entorno | Git y ramas cortas (U-N6.1); la CI (U-N6.6) para el contrato en el pipeline, opcional | U-N8.3; T-N8.4.1 |
| Guía 8, «SDD en equipo» (N14; `ART` 2.1.3) | Existe desde la 2.1.3. La tabla de T-N8.0.2 entra reducida, como hipótesis, en T-N14.1.3; EJ-N8.11 no se retoma (`TR8` §3). T-N8.0.3 remite a T-N14.4.1 para clasificar el pedido | Una línea, en la apertura; (2.2) otra en T-N8.3.2, por las tareas que pasan a issues (§3) |

**Lo que otras toman de la guía 5:**

| Quién | Qué |
| --- | --- |
| Guía 4 | La constitución como artefacto SDD (T-N8.2.1); U-N8.1, lectura recomendada para U-N11.5; la remisión a Spec Kit como sus piezas empaquetadas, y T-N11.5.1 cotejado con `SKI` §6 (`RN8` §8) |
| Guía 3 | El contraste historia frente a spec. Su metodología «con C» (`ART:L1021`) deja de bajar la historia a una spec; U-N8.0 ya no remite de vuelta por el nivel de producto |
| Guía 2 | Los criterios de la spec como fuente de casos (U-N5.8, parte de spec, pide U-N8.4); U-N5.5 recibe la remisión de EJ-N8.17 |
| Guía 6 | La batería desde la matriz criterio → prueba (U-N8.4), de lectura (`ART` §4.2 y §5.6.1) |
| Guía 7 | La variante C de U-N13.8: los mismos artefactos, más converge |
| Piezas transversales | `Mapa-De-La-Estructura-SDD.md` (EJ-N8.18), que resume U-N8.0 y remite; `Tradicional-Frente-A-SDD.md` (EJ-N8.12), que remite a T-N8.1.1. `Mapa-En-Dos-Niveles.md` (EJ-N8.11) sale |
| Caso | ID-2C (fase 1158): una carpeta `specs/NNN-…/` por funcionalidad y la constitución, una vez; sale «el nivel de producto es el de B». `Comparacion.md` (EJ-N8.10), etapa 4 |
| Guía 1 | T-N8.2.1, cuando su metodología dice «con C»; U-N8.1, tradicional frente a SDD (Coordinación R1) |
| Complemento de Entorno | U-N8.3: spec, plan y tareas que se versionan; una línea en U-N6.1 (Coordinación R4) |
| Complemento de Mapas | N8, la spec: las pruebas del Anexo B como criterio de la spec (C); no usa E3 (Coordinación R6) |

## 5. Plantillas y anexos

Las tres de `PLAN` §5.3, en `RG/Guias/05-Desarrollo-Con-SDD/`. Pasan a ser **las de Spec Kit `v1.4.9`** (`RN8` §8): cada archivo lista las secciones de la plantilla original, comentadas en español, con su URL y su etiqueta. Si además se copia el texto original, lo decide la mesa de escritura después de leer la licencia de Spec Kit. El 2.2 la abrió: es MIT («MIT License / Copyright GitHub, Inc.»: `SK`, `LICENSE`; I1-F02). Si se copia, y con qué aviso, lo sigue decidiendo esa mesa.

| Archivo | Secciones (`SKI` §3) | Se presenta en |
| --- | --- | --- |
| `Plantilla-Spec.md` | «User Scenarios & Testing *(mandatory)*»: historias con prioridad (P1, P2…), cada una con «Independent Test» y «Acceptance Scenarios» (Given / When / Then), y «Edge Cases»; «Requirements *(mandatory)*»: `FR-###` («System MUST…») y «Key Entities»; «Success Criteria *(mandatory)*»: `SC-###`, medibles; «Assumptions», donde va lo que queda fuera de alcance. Hasta tres `[NEEDS CLARIFICATION]` | T-N8.2.2, parte 7 |
| `Plantilla-Plan.md` | Summary; Technical Context, con Testing; Constitution Check; Project Structure. Lo acompañan `research.md`, `data-model.md`, `contracts/` y `quickstart.md` | T-N8.3.1, parte 7 |
| `Plantilla-Tasks.md` | `[ID] [P?] [Story] Description`, con una fase por historia. Las tareas de prueba sólo aparecen si se piden (§6 y `REF` 1) | T-N8.3.2, parte 7 |

**Sin archivo propio:**
- la constitución la deja SK-1 en `.specify/memory/constitution.md` y se muestra con EJ-N8.5. Ya no usa `Plantilla-CLAUDE.md` de la guía 4: no es el archivo de memoria del agente (§9.3, cruce 7);
- Clarify vuelca las respuestas en la spec, así que no hay registro aparte;
- el checklist, el informe de analyze y la salida de converge («Converged», o tareas nuevas en `tasks.md`) son salidas de EJ-N8.8 y EJ-N8.9;
- la matriz criterio → prueba (criterio, prueba, tipo según T-N5.1.4, resultado, fila vacía marcada) va comentada en la parte 7 de T-N8.4.1.

La guía 5 no tiene anexo; sus listas van a `Anexos/Listas-De-Verificacion/`.

## 6. Concepto de la lámina

**La lámina de la guía es la LG-05E,** «C · SDD (Spec Kit)», en `LAM/LG-05E-SDD-Estandar/` (`LG-05E.def.json`, que es la fuente; `LG-05E.svg`; `LG-05E-pantalla.png` y `LG-05E.png`). Es una pizarra (carta 018), ya construida; su LEEME da el verificador en verde, y no lo volví a correr. El trazado 2.0 se hizo sobre la hoja 1.0. La 1.1 la deja el constructor de la fase 1244 (carta 029 §2.1), en paralelo con el ajuste 2.1 de este trazado, que no la tuvo a la vista. La 1.2 le sumó el árbol del proyecto (carta 032). **La 1.3** (carta 034 §2.1, fase 1251) completa ese árbol con los siete archivos que `specify init` deja en `.specify/` y que faltaban, cambia en la nota «Lo que se parece y no es» la línea de Böckeler por la de «estándar» de §2, abreviada, y fecha «Spec-first» (10/2025); el ajustador corrió su verificador, que dio verde en los dieciséis controles. En el repo de la guía ocupa el lugar que el 2.1 fijaba para la lámina: `RG/Guias/05-Desarrollo-Con-SDD/Lamina-Workflow.png`, con su `.def.json` al lado (`DEV:L341-L344`; `PLAN` §5.2).

**La LG-05 2.0 queda como complementaria** y no se toca. La carta 028 la rotula «variante: el SDD del PO»; para el lector es «otra variante: un SDD propio, con orquestador y reglas». La guía la nombra una sola vez, en T-N8.0.6, y no la enseña (`RN8` §6). Las dos comparten la estructura de pasos, la caja de artefacto y el estilo, para ponerlas lado a lado. Con qué nombre de archivo va en el repo de la guía, lo decide la coordinación (§9.3, cruce 4).

**La pregunta que abre** (literal de la hoja): «Quiero que el sistema haga esto: ¿cómo lo llevo, con mi agente, a un código que cumple la spec?».

**Qué se ve primero.** Arriba, en el lugar que en la LG-05 ocupa la banda de producto, **el mapa de la estructura:**
- a la izquierda, seis capas en estratos, sin flechas: quién orquesta (arriba y con borde), la persona, el agente, los prompts estructurados y las skills, la memoria (la constitución) y los artefactos en el repo;
- a la derecha, la tabla de variantes: Spec Kit (la persona), Spec Kit con un workflow (el CLI), Kiro (el producto) y BMAD 7.2.1 (la persona, con un agente guía).

Debajo, un paso por comando. Los pasos 0 y 1 se hacen una vez por proyecto y van sin flecha; la cadena arranca en la funcionalidad.

**Los pasos, con su pregunta, lo que dejan y el tema que los desarrolla** (preguntas literales de `LG-05E.def.json` 1.0; lo que deja, de `SKI` §2):

| Paso | Nombre · comando | Pregunta | Lo que deja | Tema |
| --- | --- | --- | --- | --- |
| SK-0 | Preparar el repo · `specify init` | ¿Con qué agente voy a trabajar, y qué le deja Spec Kit en el repo? | `.specify/` y los comandos o skills del agente | T-N8.0.5 |
| SK-1 | Constitución · `/speckit.constitution` | ¿Qué principios valen para todas las funcionalidades del proyecto? | `.specify/memory/constitution.md` | T-N8.2.1 |
| SK-2 | Especificar · `/speckit.specify` | ¿Qué debe hacer la funcionalidad, y por qué, sin decir con qué? | `specs/NNN-nombre/spec.md` | T-N8.2.2; lo anticipa T-N8.0.1, que no tiene paso propio (§3) |
| SK-3 | Aclarar · `/speckit.clarify` (opcional) | ¿Qué quedó sin decidir en la spec antes de planificar? | `spec.md` corregida | T-N8.2.3 |
| SK-4 | Planificar · `/speckit.plan` | ¿Con qué stack y con qué diseño se construye, sin romper la constitución? | `plan.md` y lo que lo acompaña | T-N8.3.1 |
| SK-5 | Revisar los requisitos · `/speckit.checklist` (opcional) | ¿Los requisitos están bien escritos: claros, completos y medibles? | `checklists/*.md` | T-N8.3.4 |
| SK-6 | Tareas · `/speckit.tasks` | ¿En qué tareas, y en qué orden, se construye? | `tasks.md` | T-N8.3.2 |
| SK-7 | Analizar · `/speckit.analyze` (opcional) | ¿La spec, el plan y las tareas dicen lo mismo? | Un informe | T-N8.3.4 |
| SK-8 | Implementar · `/speckit.implement` | ¿Cómo se pasa de las tareas al código? | El código | T-N8.3.3 |
| SK-9 | Converger · `/speckit.converge` | ¿El código hace lo que dicen la spec, el plan y las tareas? | «Converged», o tareas nuevas en `tasks.md` | T-N8.4.4 |
| ↺ V1 | «se realimenta: implement y converge se repiten hasta «Converged»» | — | — | T-N8.1.3, T-N8.4.4 |
| ↺ V2 | «se realimenta: si cambia un requisito, primero la spec» | — | — | T-N8.4.2 |

T-N8.0.4 usa esta misma tabla, con las columnas «Persona» y «Agente» que la hoja trae debajo de cada caja. El resto: el mapa, T-N8.0.5 (capas) y T-N8.0.6 (variantes); la nota «Spec-first», T-N8.1.2; la nota sobre BMAD y «estándar» (desde la 1.3, con la línea de §2, abreviada), T-N8.1.1; y la zona SDLC ↔ SDD, nueva en la hoja 1.1, T-N8.1.1 (la tabla de §3).

**Tres cosas que la hoja y la guía dicen igual que el temario** (carta 029 §1.1):
- **Converge no corre pruebas.** Contrasta el código con la spec, el plan y las tareas, y agrega tareas: «Assess the current codebase against the feature's spec, plan, and tasks, then append any remaining unbuilt work as new tasks to tasks.md so implement can complete it» (`SK`, `templates/commands/converge.md`, campo `description`). El archivo no trae la palabra «test» (`grep -ci test`: 0), y su única escritura es agregar tareas a `tasks.md`. Ningún texto dice que converge «verifica» o «valida» como si probara.
- **Las partes se cortan donde las corta §2:** la parte 1, el diseño, va de SK-0 a SK-8; la parte 2, las pruebas, empieza en SK-9, con converge.
- **La versión se fija al instalar,** con la orden de `SK`, `docs/installation.md:31`, que es «`uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX.Y.Z`», puesta en `v1.4.9`:

  ```bash
  uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.9
  ```

  `uv tool install specify-cli`, a secas, es la orden de `README.md:80` y la de «Install from PyPI»: no nombra la versión, así que no la fija (`REF` 6). La usan SK-0, T-N8.0.5 y EJ-N8.5.

**Boceto:**

```text
┌─ Guía 5 · C, SDD (Spec Kit): el ciclo ─
│ Quiero que el sistema haga esto: ¿cómo lo llevo, con mi agente, a un código que cumple la spec?
│ [Mapa de la estructura] quién orquesta / persona / agente / prompts y skills / constitución / artefactos
│                         variantes: Spec Kit · Spec Kit con workflow · Kiro · BMAD 7.2.1
│ una vez por proyecto:  0 specify init ─ 1 constitución
│ [SDLC clásico ↔ SDD] zona chica, como contraste: siete pares, con su fuente
│ por funcionalidad:     2 spec.md ─ 3 clarify ─ 4 plan.md ─ 5 checklist ─ 6 tasks.md ─ 7 analyze ─ 8 código ─ 9 converge
│ parte 1, el diseño: pasos 0 a 8          parte 2, las pruebas: desde el paso 9
│ ↺ V1 converge → tasks.md          ↺ V2 cambia un requisito → spec.md
└─ → guía 4 · → guía 1 · → guía 2 · → LG-05 (complementaria) · → guía aparte, A CONSTRUIR
```

**Lo que la hoja 1.0 y este trazado no decían igual, y cómo queda** (carta 029 §1; no edité la hoja). En los puntos 1 a 3 y en el 5 manda el temario, y los corrige la hoja 1.1. El punto 4 sigue abierto.
1. **Las partes.** La hoja 1.0 ponía el corte entre SK-7 y SK-8 («Parte 1, el diseño: pasos 0 a 7 · Parte 2, la construcción y las pruebas: pasos 8 y 9»). Queda el del temario: implement (T-N8.3.3, SK-8) va en la parte 1, y la parte 2 se llama «Las pruebas» y empieza en SK-9 (§2; `RN8` §2).
2. **Converge.** El concepto «Las pruebas salen de la spec», del paso 9, decía «converge verifica contra la spec». Queda lo del temario: converge no ejecuta pruebas; verificar es correr las pruebas y llenar la matriz (`REF` 2).
3. **Los ids.** Los conceptos de la hoja 1.0 no llevaban id `T-N8.k.j`. La hoja 1.1 los toma de la tabla de arriba y de §2; la zona SDLC ↔ SDD lleva T-N8.1.1.
4. **Lo que la hoja no dibuja.** La matriz criterio → prueba (T-N8.4.1), la revisión y la firma (T-N8.4.3) y, de los tres niveles (T-N8.1.2), más que spec-first: `matriz`, `firma`, `anchored` y `as-source` dan 0 en `LG-05E.def.json`. La carta 018 pide que la pizarra reúna todos los temas.
5. **La versión.** La hoja 1.0 rotulaba «la versión, fijada» sobre `uv tool install specify-cli`, que no la fija. Queda la orden de arriba, con `--from git+…@v1.4.9`.

**LC-00.** Sus nodos `C1` a `C6` se alinean con los seis pasos mínimos (constitution, specify, plan, tasks, implement y converge). La LG-03 deja de ser hermana de la lámina de la guía 5: la banda de producto que compartían queda sólo en la LG-05 (`RN8` §8).

## 7. El documento

**Ruta:** `RG/Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md` (`ART` §5.5.1). Las mesas escriben en `BR/Guias/05-Desarrollo-Con-SDD/`, un archivo por capítulo (`U-N8.k.md`) y `00-Frontmatter.md` (`PL` §2).

**Frontmatter** (campos de `PL` §3):

```yaml
---
doc_id: guia-05-desarrollo-con-sdd
doc_type: study-guide
title: SDD (Spec Kit)
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: alta en lo citado y capturado; media en lo rotulado «criterio de esta guía»; SIN VERIFICAR, lo de §9.1
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [practicante que ya construyó con la guía 1, leyó la guía 4 y va a trabajar con un agente de código]
prerequisites: ["Guía 1: U-N1.2, U-N1.4 a U-N1.6, U-N3.2", "Guía 2: U-N5.2, U-N5.3, U-N5.5", "Guía 4: U-N11.1 a U-N11.3", "Complemento de Entorno: U-N6.1"]
sdk_validado: "<SDK de global.json>; Spec Kit v1.4.9; agente de código, modelo y versión con que se capturó cada sesión"   # §10, PL-3
traces: [U-N8.0, U-N8.1, U-N8.2, U-N8.3, U-N8.4, T-N8.0.1, T-N8.0.3, T-N8.0.4, T-N8.0.5, T-N8.0.6, T-N8.1.1, T-N8.1.2, T-N8.1.3, T-N8.2.1, T-N8.2.2, T-N8.2.3, T-N8.3.1, T-N8.3.2, T-N8.3.3, T-N8.3.4, T-N8.4.1, T-N8.4.2, T-N8.4.3, T-N8.4.4, EJ-N8.4, EJ-N8.5, EJ-N8.6, EJ-N8.7, EJ-N8.8, EJ-N8.9, EJ-N8.10, EJ-N8.12, EJ-N8.16, EJ-N8.17, EJ-N8.18]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/04-Agentes-Orquestacion-Skills-Memoria/, Ejemplos/05-SDD/, Integracion/ID-2-Misma-Porcion-B-Y-C/, 02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md, 03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md]
guia: 5
nucleos: [N8]
escenarios: [E1, E2]
---
```

**Partición:** no se propone. Las dos partes van en un solo documento, como separador del índice y no como nivel de título (§10, PL-2).

**Largo total estimado:** cinco capítulos ≈ 124.000, más la apertura de la guía y de las partes ≈ 4.000: **unos 128.000 caracteres** (rango 89.000–166.000), SIN MEDIR. Son unos 18.000 más que en el 2.1, por los tres temas netos que se suman.

## 8. Orden de escritura

**Antes de la guía 5:** la guía 4 terminada en U-N11.2 y U-N11.3 (ya no la 3: `RN8` §8). En concreto:
- de la guía 1, el esqueleto EJ-N1.11, que ahora hace falta desde la primera tanda, porque `specify init` corre sobre él (EJ-N8.5); y el contrato de U-N3.2;
- de la guía 2, U-N5.2, U-N5.3, U-N5.5 y T-N5.8.2, escritas antes de la tanda 3;
- la frase de E1, en `Caso-De-Estudio.md`;
- la LG-05E, aprobada por quien pidió (hoy es «borrador para la revisión»);
- el entorno del ejecutor: Python 3.11+, `uv`, Spec Kit fijado en `v1.4.9` con la orden de §6 (`--from git+…@v1.4.9`) y la clave de integración de su agente (`REF` 6).

```mermaid
flowchart LR
  G4[Guía 4: U-N11.2, U-N11.3] --> T1
  G1[Guía 1: EJ-N1.11] --> U2
  LAM[LG-05E aprobada] --> U0
  subgraph T1[Tanda 1, en paralelo]
    U0[U-N8.0: EJ-N8.18]
    U1[U-N8.1: EJ-N8.12, EJ-N8.16]
    U2[U-N8.2: EJ-N8.5 a 8.7]
  end
  U2 -.->|EJ-N8.5| U0
  U2 --> U3[U-N8.3: EJ-N8.8]
  U3 --> U4[U-N8.4: EJ-N8.9, EJ-N8.17]
  G2[Guía 2: U-N5.2, U-N5.3, U-N5.5, T-N5.8.2] --> U4
  U4 -.->|etapa 4| C[ID-2C y EJ-N8.10]
```

- **Tanda 1, en paralelo:** U-N8.0, U-N8.1 y U-N8.2. EJ-N8.5 lo construye la mesa de U-N8.2 y lo cita T-N8.0.5, que se cierra cuando EJ-N8.5 tiene su `SALIDA.md`. EJ-N8.6 sale de la frase de E1.
- **Tanda 2:** U-N8.3, que pide EJ-N8.6 para EJ-N8.8.
- **Tanda 3:** U-N8.4. Las pruebas de EJ-N8.9 se piden en la descripción de SK-2: EJ-N8.6 las tiene que pedir desde la tanda 1, o se rehace. EJ-N8.17 sale de la historia P1 de EJ-N8.6.
- **EJ-N8.10** queda A CONSTRUIR en el texto y se verifica con G2 en la etapa 4, con ID-2C (`PL` §9, G2).
- **Los ejemplos AC son una cadena de corridas** (EJ-N8.5 → 8.6 → 8.7 → 8.8 → 8.9 → 8.17) sobre el mismo repo: conviene un solo ejecutor.

**Comprobación de este trazado:** los ids `U-N8.k` y `T-N8.k.j` de `RN8` §2 y los de este archivo, con `grep -o`, `sort -u` y `comm`: 25 ids en cada lado, sin faltantes ni sobrantes. Son las 5 unidades, los 19 temas y T-N8.0.2, que en los dos archivos sólo se nombra como retirado.

## 9. Lo pendiente

### 9.1 SIN VERIFICAR

1. **El ciclo con un modelo local** (por ejemplo, con el servidor Ollama local). `SK` avisa: «Heavy reliance on advanced AI model capabilities». Ningún ejemplo lo promete antes de una corrida propia de SK-2 y SK-3 sobre E1 que mida si cierra y en cuántas vueltas (`SKI` §4; `RN8` §7).
2. **Si la constitución alcanza para pedir las pruebas.** La fuente sólo dice que se piden en la spec o como TDD (`REF` 1). Lo mide EJ-N8.9.
3. **La variante E2E que nombró quien pidió:** una spec cuya funcionalidad es la batería E2E de una pantalla que ya existe. `SK` admite el proyecto existente, pero su documentación (v1.4.9, la leída) no trae ese caso: hasta la corrida de EJ-N8.17, parte b.
4. **Implement sin escribir** (un modo de `CURSO`): en las fuentes que leyó la mesa (`SKI`, Spec Kit v1.4.9) ninguna dice que `/speckit.implement` sirva así (`REF` 8); no se buscó afuera.
5. **Cómo carga cada agente la constitución** junto a su archivo de memoria.
6. **La tabla de decisión de niveles** de `SDDG:L55-L63` (T-N8.1.2).
7. **Las citas de `KI`, `BM` y `EQI` F5, F7 a F9, F11 y F12** no las releyó nadie después de la investigación, y las de páginas web pasaron por un extractor (`SKI` §0): quien escribe las relee en la página antes de imprimirlas. **Ya no están en ese caso** (2.2): `BB`, releída entera en la fase 1250 (I1-F03), y `EQI` F6 y F10 (I2-F7 e I2-F10). La de Asana (`EQI` F10) es del 16/9/2026, por los metadatos de su página.
8. **La versión.** Spec Kit saca una cada pocos días. Se fija `v1.4.9` con la orden de §6, y la mesa confirma con fecha la que usó, con `specify version` (`SK`, `docs/installation.md:158`). `ENM-B` había medido la 1.4.8.
9. **Horas de la ruta C** (`ART` §4.3.3).
10. **El video de `ESQ`** (§3). La procedencia la da quien pidió, que lo vio; la mesa sólo abrió su página. Quedan sin verificar el minuto en que aparece el esquema (el capítulo «El flujo de desarrollo clásico», de 00:15:47, es el candidato); si la última caja dice «Cambios iniciados en la spec», porque en la imagen se lee «Cambios iniciados»; y con qué herramienta trabaja el curso (Spec Kit figura entre las etiquetas de la página, no en la descripción). Quien escribe T-N8.1.1 lo mira antes de citar el minuto.

Queda cerrado el SIN VERIFICAR del 2.1 sobre Clarify: existe, y es SK-3 (`SKI` §2).

### 9.2 Preguntas abiertas de `ART` §10 que tocan la guía

- **L-4** (los tutores, ¿evalúan con la definición de terminado?): la evaluación de U-N8.2 a U-N8.4 se ancla a `PA:L239`; los puntos 1 y 4 quedan fuera del ciclo (§1).
- **PP-2** (la prueba de identificación como evaluación, umbrales de G4): las cinco identificadoras de U-N8.0 y las de N8, que suman las de T-N8.3.4 y T-N8.4.4.
- **PP-3** (¿cambiar un solo eje alcanza?): EJ-N8.10, en la etapa 4 con PdC-6.
- **PN-3** («mapa-medio» se lee como el mapa-simple): U-N8.0 ya no es el puente; la respuesta pasa a la guía aparte.

### 9.3 Cruces para la coordinación

Siguen del 2.1: (1) U-N5.8 se cuenta en la guía 2 y se aplica en el bloque de U-N8.4; (2) U-N5.4 se aplica sin ser prerrequisito. Los cruces 2 y 5 del 2.1 ya estaban resueltos en la 2.1.1; el cruce L2 de la coordinación (las pastillas de la LG-03 en la banda de producto) queda sin objeto en la LG-05E.

Nuevos, por el rediseño:

3. **La LG-05E y el temario.** Las partes, converge, los ids y la versión quedan resueltos por la carta 029 §1: manda el temario, y los corrige la hoja 1.1 (§6, puntos 1 a 3 y 5). Sigue abierto que la hoja no dibuja la matriz ni la firma (§6, punto 4).
4. **La LG-05 en el repo de la guía:** nombre de archivo y lugar de la lámina complementaria. El 2.1 cita `DEV:L341-L344` para un solo archivo de lámina; no abrí `DEV`.
5. **Guía 4, el prompt estructurado.** Quien pidió lo quiere en la primera parte y ninguno de sus 17 temas lo enseña (`REF` 5). La capa «Prompts estructurados y skills» de T-N8.0.5 hoy sólo puede remitir a T-N11.3.1, la skill. Tema nuevo (T-N11.3.4, libre en `ART`) o dentro de T-N11.3.1: lo decide la cohesión. La guía 4 está en construcción.
6. **Lo que arrastra fuera de la guía** (`RN8` §8, ya en la errata 2.1.3 §1): `ART` §3.2, §2.1, §4.1.1, §4.2, §4.3.2, §4.3.3 y §8; `PLAN` §6.3; la guía 3 «con C»; ID-2C; U-N13.8; LC-00.
7. **`Plantilla-CLAUDE.md`.** `ART` §8, ajuste 7, la daba como plantilla de la constitución. Con T-N8.2.1 sobre `SK` ya no lo es (§5). No vi una fila propia en la errata: la cubre, si acaso, la de «Prerrequisitos y rutas […] §8».
8. **El entorno de T-N8.0.5.** `uv`, `specify init` y `specify-cli` dan 0 en `ART`: ningún tema dice hoy quién los instala. Python sí aparece, 3.13.18, como entorno de los ejemplos de N11 (`ART:L1064`), y cumple el 3.11+.
9. **T-N8.0.4 queda sin ejemplo.** El 2.1 le daba EJ-N8.10, que `RN8` §7 deja en la etapa 4. Lo cubre EJ-N8.18 si su mapa trae la tabla del ciclo: lo decide la cohesión.
10. **El escenario de U-N8.1.** Al salir E7, `RN8` no dice cuál queda; este trazado pone E1.
11. **Si T-N8.3.4 se parte en dos temas** (checklist y analyze): lo decide la cohesión (`RN8` §10).

### 9.4 Marcas para el novato y lo que mide el piloto

- **Palabras.** «Funcionalidad» reemplaza a «porción» en toda la guía. Los nombres de los pasos van en inglés, como en la herramienta, con su glosa la primera vez: constitution (constitución), specify (especificar), clarify (aclarar), plan (planificar), checklist (revisar los requisitos), tasks (tareas), analyze (analizar), implement (implementar) y converge (contrastar y completar). «Skill», «integración» y «deriva», con definición mínima y remisión.
- **Sin ejemplo:** T-N8.0.1, T-N8.0.4 y T-N8.1.2. La parte 4 lo dice y explica por qué (`PL` §5.1).
- **Lo propio no se enseña como estándar.** La guía no nombra infraestructura propia; el SDD propio aparece una vez, como variante (T-N8.0.6).
- **El piloto mide:** el largo real de una sección y de las tablas del mapa; si las identificadoras pasan G4; cuánto cuesta capturar una corrida del ciclo, que no es determinista.

## 10. Ajuste de MR y de PL

Lo que la guía 5 necesita, sin editarlos:

- **MR-1.** En el glosario (`MR` §9), una entrada «Funcionalidad» (la *feature* de Spec Kit): lo que se pide en una frase y recibe su carpeta `specs/NNN-nombre/`. La guía 5 ya no usa «porción».
- **MR-2.** En §7, línea C, los nombres de los pasos de Spec Kit con su glosa (§9.4). Research deja de ser un paso: es la fase 0 del plan.
- **MR-3** y **MR-4,** como en el 2.1: la fila del complemento de Mapas, y `ART` es la 2.1.
- **MR-5** (nuevo). En el glosario, «agente» en lugar de «asistente» para la línea C, como lo usan `SK` y la LG-05E.
- **PL-1** a **PL-4** y **PL-6,** como en el 2.1: la recomendación de ruta en la cabecera; las partes como separador sin nivel de título; `sdk_validado` con el agente y su versión; la corrida no determinista; y el bloque de aplicación sin id.
- **PL-5.** La fila «No aplica» agrupada vale ahora para E3 a E7.
- **PL-7** (nuevo). La línea de cabecera de una sección de la 5 admite el paso: «Paso: SK-n · Marca PPS: … · Escenarios: … · Ejemplos: …».

## Control de cambios

| Versión | Quién | Cambio |
| --- | --- | --- |
| 1.0 a 1.3 | trazador, aplicadores | El trazado sobre `ART` 2.1 y 2.1.1: queda en `Trazado-2.1.md` |
| 2.0 · 2.1.3 | retrazador (carta `EXP2/evidencia/028`, fase 1237), 2026-12-09 | Rehecho sobre `RN8`: el SDD estándar (Spec Kit 1.4.9), el mapa de la estructura, 19 temas; sin el puente a Scrum ni el equipo; §6 con la LG-05E como lámina de la guía y la LG-05 como complementaria. Detalle en `Notas/Rediseno/Trazado.aplicacion.md` |
| 2.0.1 | verificador (carta `EXP2/evidencia/028` §3.8, fase 1237), 2026-12-09 | De forma: en la tabla de §6, la fila SK-2 deja a T-N8.2.2 como tema del paso y a T-N8.0.1 como el que lo anticipa, sin paso propio, como dicen `RN8` §2 y §3. Detalle en `Notas/Rediseno/Verificacion.md` |
| 2.1 | ajustador del trazado (carta `EXP2/evidencia/029` §2.2, fase 1244), 2026-12-09 | Suma, en §3, la tabla SDLC clásico ↔ SDD como contraste, junto a la B ↔ C, con la fuente (`ESQ`: la imagen de quien pidió y su video) y las diferencias con Spec Kit; la fila de pruebas choca, y manda Spec Kit. Alinea con las tres observaciones de la verificación: converge no corre pruebas (§2, §3, §5 y §6), las partes en pasos (SK-0 a SK-8, y desde SK-9: §2 y §6) y la orden que fija la versión (`docs/installation.md:31`: §6, §8 y §9.1). §6 y §9.3 dan por resueltas las diferencias con la hoja que corrige la LG-05E 1.1. Sin ids nuevos. Detalle en `Notas/Rediseno/Trazado.v2-1.md` |
| 2.2 | ajustador (carta `EXP2/evidencia/034` §2.1, fase 1251), 2026-12-09 | Aplica la lista de `IS/Sintesis.md` §2, la investigación de la fase 1250. La apertura (§2) y T-N8.1.1 dicen qué es «estándar», con su fuente oficial, en lugar de «es una convención»; sale el apoyo en `BB`. §3 suma «Ajustes por tema», con seis temas: «no es cascada» con la crítica y la respuesta (T-N8.1.1), si el cambio lleva spec (T-N8.0.3), la fecha de «spec-first only» y el riesgo de conservar todo (T-N8.1.2), el costo de revisar (T-N8.4.3) y las tareas que pasan a issues (T-N8.3.2). §9.1, punto 7: lo que ya se releyó, y la fecha de Asana. Siglas y fuentes de §3: `IS`. De consistencia, fuera de la lista: §5 deja de dar la licencia por no abierta (es MIT) y §6 nombra la LG-05E 1.3. **No cambian** el título, las unidades, los 19 temas, los ids ni la línea del equipo. Detalle en `Notas/Rediseno/Ajuste-2-2.md` |
| 2.3 | presidencia, 2026-12-09 14:3x | **P-9 resuelta por quien pidió (14:34):** el título de la guía 5 y de su lámina es «SDD (Spec Kit)». «Estándar de la industria» servía para distinguir el SDD de la industria del de quien pidió, no para afirmar que hubiera una norma; «SDD (Spec Kit)» lo distingue igual. Cambian: la ficha, el título (§2 y §7), la línea de la apertura (ahora dice qué es Spec Kit y qué no es, con las mismas claves y búsquedas), T-N8.1.1, el rótulo de la LG-05E (§6) y el esquema. La carpeta `05-Desarrollo-Con-SDD` no cambia: es un id. La lámina y la serie las ajusta la cohesión || 2.3.1 | aplicador de la errata (carta `EXP2/evidencia/037` §3.4; fase 1163), 2026-12-10 | Con `ART` 2.1.3: T-N8.1.3 se titula «El ciclo de Spec Kit» (§2; `COH/Critica.md` §4), y la línea de la apertura, T-N8.3.2 y la remisión a la guía aparte (§4) nombran la guía 8 en lugar de «A CONSTRUIR» (`ERR` §2). Sin ids nuevos ni cambiados |

Sigue: verificación · verificador de la fase 1251
