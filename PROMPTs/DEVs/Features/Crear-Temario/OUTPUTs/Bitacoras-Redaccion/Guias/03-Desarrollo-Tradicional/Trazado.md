| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G3 · Guía 3 · Desarrollo tradicional (N7, `ART` §5.3) |
| Fase y carta | 1138 (etapa 0); `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 |
| Autor | trazador de G3, con las voces V-AGI (técnica), V-EDM, V-ACA, UX y V-NOV |
| Secciones de `ART` 2.1 leídas | §0, §2, §3.1, §3.2, §3.3, §4 (4.1 a 4.6), §5.3.1 entera; de §5.2.1, las filas U-N5.6, U-N5.7, T-N5.1.4, T-N5.6.x, T-N5.7.x y «Las pruebas por línea»; §6 (ejemplos de N7); §7; §10 y §10.1 |
| Otras lecturas | `PLAN` §3.5, §4, §5, §6; `MR` y `PL` enteros; N7 1.1 entero; `T07` §1, §3 (ejemplos), §4 a §8; `ENM-A` A4 y B5; `ENM-B` §3.2, §3.3, §3.9, §3.10, §6; `ENM-C` (menciones de N7); `REV` (no toca la guía 3); `Fases-Construccion.md` §2 y §3; LC-00, especificación §3.7 |

**Siglas.** Raíz `/vm_ext/workspaces/workspace-dev`; `CT/`, `EXP2/`, `ART`, `PLAN`, `REV`, `DEV`, `RG/`, `COH`, `TPL` y `TCS` como en `ART` §0; `Fases-Construccion.md` en `CT/OUTPUTs/Bitacoras/Integracion-2/`; `BR/` = `CT/OUTPUTs/Bitacoras-Redaccion/`; `MR` y `PL`, el marco y la plantilla 0.2 de `BR/`. `N7` = `CT/OUTPUTs/Bitacoras/Nucleos/07-Desarrollo-Tradicional-Scrum.md` (1.1); `T07` = `CT/ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md`; `ENM-x` en `CT/OUTPUTs/Bitacoras/Enmiendas/`. `LD/` = `LAB/Lab-Documentos/Lab-Documentos/` en `19fa5b9` (`main...origin/main`; último commit en `Guides/Metodologia-Agiles/`: `82b2fe1`, 2026-09-28) [E1: `git log`, `git status`, 2026-12-08]; `SGD`, `EG`, `CE1`, `JG`, `GJ`, `MD` como en N7 §0. `TDS` = `CT/INPUTs/Temario-Desarrollo-Software.md`; `IDEA`, `PC`, `PA`, `PG`, `R5`, `R6`, `tXY` como en `ART` §0 y N7 §0. `SG` = https://scrumguides.org/scrum-guide.html, versión «November 2020», licencia CC BY-SA 4.0 [E1: `curl` 200, 34.943 bytes, 2026-12-08].

## Índice

0. Voces · 1. Ficha · 2. Índice de la guía · 3. Tabla de capítulos · 4. Remisiones · 5. Plantillas · 6. Lámina · 7. Documento · 8. Orden de escritura · 9. Pendiente · 10. Ajustes de `MR` y `PL` · Control de cambios

## 0. Voces

| Voz | Qué aportó | Qué objetó y cómo quedó |
| --- | --- | --- |
| V-AGI | Contenido de Scrum desde `SG`, no desde el mapa (N7 §7, K9); orden de U-N7.6 como el de `SG` | Que la lámina copie el paso 8 del mapa: se corrige como en N7 §3.2 (§6) |
| V-EDM | El capítulo de pruebas sin id propio (§2); una sola guía dueña por tema (§4) | Que la «definición de terminado» tenga dos dueños, T-N7.5.3 y T-N5.6.3: queda como cruce (§9.4) |
| V-ACA | Marca PPS por tema, no sólo por unidad (§3); verbo observable en cada «qué deja» | Que T-N7.1.1 lleve una sola marca: va partida por disciplina |
| UX | La lámina con la columna pregunta → artefacto de LC-00, para que la 5 cuelgue de ella | Que Planning, Sprint Backlog y Retrospective se dibujen igual que lo esencial: van a trazos |
| V-NOV | Marcó: «Sprint» sin decir que el Plan cuenta en horas; «T1» con tres sentidos (tarea, tramo de horas, documento de UICascaron); «Encuentro» sin definir; «SAER» sin explicar | El capítulo 0 da «período» y «Encuentro» en una línea; los dos y «tarea n del Plan», al glosario de `MR` (§10); «SAER», a §9.2 |

## 1. La ficha de la guía

- **Para quién.** El practicante novel (perfiles A, B y C, `ART` §2.3) que tiene que pasar del problema del organismo a las tareas del equipo antes de escribir código; y quien entra por RL-3 sólo a U-N7.3.
- **Qué deja.** El descenso vial completo de la línea B sobre la porción E1 → E2: problema, visión y Product Goal; épicas e historias con criterios «dado, cuando, entonces»; tareas por capa que forman una porción vertical; el Product Backlog ordenado en compromiso, Bloques y horizonte; el Sprint Goal del primer período; un `gantt` de la porción con los Encuentros; y el plan de pruebas de la línea. Son los artefactos de I0 (`ART` §7) y la entrada de `Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/`.
- **Qué hay que saber antes.**
  - *Por guía:* el marco (`01-Marco-De-Referencia/`: caso, E7, E1, E2, C1, C3, actores, I0 e I3). De la guía 1, sólo las capas que nombra U-N7.4 (U-N1.2). De la guía 2, lo que aplica el capítulo de pruebas (T-N5.1.4, U-N5.6, U-N5.7). De los complementos, U-N6.1 (`ART:L449`) y U-N9.1 → U-N9.2 (`ART:L450`; `PLAN` §6.3), U-N6.1 pendiente de §9.4.4; U-N9.1 y U-N9.2, por T-N7.3.2 (§9.4.4, resuelta en la 2.1.1). No pide C#.
  - *Por unidad* (`ART` §5.3.1): U-N7.1, nada; U-N7.2, U-N7.1; U-N7.3, U-N7.2; U-N7.4, U-N7.3 y las capas (`PC:L339`), en paralelo con U-N1.2, y el terminado (T-N5.6.3 en RL-1; en RL-4, `ART:L451-L452`, una línea en su apertura que remite adelante); U-N7.5, U-N7.3 y U-N7.4; U-N7.7, U-N7.5; U-N7.6, U-N7.5 y los Encuentros de T-N7.7.2 (`ART:L1012`, `L1015`); pruebas, U-N7.3, U-N7.5 y la guía 2.
- **Rutas de lectura** (`ART` §4.3.2). RL-1, entera, después de la 1 y la 2. RL-3, sólo U-N7.3, antes de U-N12.2. RL-4, la ruta de la PPS: U-N7.1 (parte esencial) → U-N7.2 → U-N7.3 en T1–T2; U-N7.4 en T3; U-N7.5 → U-N7.7 → U-N7.6 esencial en T4 (`ART:L452`: paralelas); lo opcional, hasta las 200 h (`ART` §4.3.3). RL-5, por pregunta: CON-2 entra por U-N7.4 (`ART` §8). RL-2 la salta: U-N8.0 resume el nivel de producto en una línea por paso. RL-6 no la nombra, aunque la metodología de N13 usa sus artefactos (§9.4).
- **Escenarios.** Propio: E7. Caso conducido: E1 (EJ-N7.9) y E2 (EJ-N7.7). E5 y E6 aparecen sólo como origen de EJ-N7.5 (la idea trata de relevamiento, K14) y no se aplican. Contextos: C1 y C3.

## 2. El índice de la guía

Como lo ve el lector. Un capítulo por unidad, en el orden de `ART` salvo U-N7.7, antes de U-N7.6 (al pie); el último es el capítulo de pruebas, que aplica la guía 2 y no tiene id propio (`ART` §4.1.1, «Los capítulos de pruebas de las guías 3 y 5 aplican temas de la guía 2 y no son dueños de ninguno»).

0. **Cómo leer esta guía:** lámina, qué deja, el caso, la marca PPS; «período», «Encuentro» y el terminado con que se evalúa, una línea cada uno.
1. **U-N7.1 Disciplinas, marcos y «tradicional»** — ¿quién estudia cada parte del problema, y qué es un marco de trabajo?
   T-N7.1.1 Seis disciplinas · T-N7.1.2 Disciplina no es marco · T-N7.1.3 Tradicional frente a Scrum · T-N7.1.4 Seis etapas del recorrido
2. **U-N7.2 Del problema al Product Goal** — ¿qué problema resolvemos y qué objetivo tiene esta etapa? (Product Goal: el objetivo del producto en esta etapa)
   T-N7.2.1 Problema · T-N7.2.2 Visión · T-N7.2.3 Product Goal
3. **U-N7.3 Épicas, descubrimiento e historias** — ¿qué necesita cada rol, y cómo sabemos que está cumplido?
   T-N7.3.1 Épica · T-N7.3.2 Descubrir funcionalidades · T-N7.3.3 Historia de usuario · T-N7.3.4 Criterio de aceptación
4. **U-N7.4 De la historia a la tarea técnica** — ¿qué trabajo de implementación pide una historia, capa por capa? (porción vertical: atraviesa todas las capas y entrega una funcionalidad)
   T-N7.4.1 Análisis funcional y técnico · T-N7.4.2 Tarea técnica · T-N7.4.3 Porción vertical
5. **U-N7.5 Backlog, priorización e incrementos** — ¿en qué orden se hace, y qué versión demostrable sale? (Bloques: grupos de prioridad del Plan; terminado: las condiciones para dar un ítem por hecho)
   T-N7.5.1 Product Backlog · T-N7.5.2 Refinamiento · T-N7.5.3 Incremento y terminado
6. **U-N7.7 Hitos, dependencias y riesgos por horas** — ¿dónde cae mi porción en los Encuentros, y qué la puede frenar?
   T-N7.7.1 Hito · T-N7.7.2 Plan por horas · T-N7.7.3 Dependencias y riesgos
7. **U-N7.6 El Sprint** — ¿qué se entrega en este período, y cómo se sigue y se revisa? (Sprint: el período; Planning: su planificación; Goal: su objetivo; Backlog: su plan; Daily: el seguimiento; Review: el resultado; Retrospective: la forma de trabajar)
   T-N7.6.1 Sprint Planning (opcional) · T-N7.6.2 Sprint Goal · T-N7.6.3 Sprint Backlog (opcional) · T-N7.6.4 Daily Scrum · T-N7.6.5 Sprint Review · T-N7.6.6 Retrospective (opcional)
8. **Las pruebas en la línea tradicional** (aplica la guía 2) — ¿cómo se demuestra que la porción cumple?
   8.1 De la historia al caso · 8.2 Qué prueba lleva cada tarea · 8.3 El plan de pruebas de la línea · 8.4 Ver fallar la prueba antes de aceptarla, y cerrar con el terminado

Los títulos con id son los de `ART`; la glosa va en la línea de qué responde.

El orden respeta los prerrequisitos: ningún capítulo pide uno posterior. Dentro de U-N7.1, T-N7.1.1 nombra las etapas en su «qué no es» antes de T-N7.1.4: es un vecino, no un prerrequisito, y se dice en una línea con enlace. U-N7.6 va después de U-N7.7 porque usa sus Encuentros (T-N7.6.5 es «el Encuentro 3»). El terminado que usan U-N7.2 a U-N7.4 lo da el capítulo 0 en una línea; lo enseñan T-N5.6.3 y T-N7.5.3.

## 3. La tabla de capítulos

Marca PPS, escenarios y ejemplos por sección, como en la línea de cabecera de `PL` §5.1. Largo: unos 6.000 caracteres por sección (4.000 a 8.000), SIN MEDIR hasta el piloto; la apertura de cada capítulo, unos 1.500 (criterio de este trazado). Ejemplos A CONSTRUIR en `RG/Ejemplos/03-Tradicional/` (§3.2).

| Capítulo | Secciones · Marca PPS · Escenarios · Ejemplos | Fuentes de quien escriba (ruta y sección) | Largo |
| --- | --- | --- | --- |
| U-N7.1 | T-N7.1.1: esencial en Análisis de Negocio, Gestión de Producto y Dirección de Proyectos; opcional en Ingeniería de Sistemas y de Procesos; Ingeniería de Software no se marca aquí (sus prácticas son de N1, N5 y N6) · E7 · ninguno · T-N7.1.2: complementario · E7 · EJ-N7.11 (E) · T-N7.1.3: complementario · E7 · EJ-N7.1 (E), EJ-N7.4 (E) · T-N7.1.4: complementario · E7 · ninguno | `ART` §5.3.1; N7 §1.4, §4 U-N7.1, §7 K8; `T07` §3 U-N7.1; `TDS:L14-L158` (`L120`, `L146`); `SG` («purposefully incomplete»); `t11`; `JG:L240-L252`; `MD:L41` | 4 × 6.000 = 24.000 |
| U-N7.2 | T-N7.2.1 · T-N7.2.2 · T-N7.2.3: esenciales (tarea 1) · E7 · EJ-N7.6 (AC) en las tres; EJ-N7.5 (E) en T-N7.2.1; EJ-N7.2 (E) en T-N7.2.2 | N7 §3.2 (pasos 1 a 3), §4 U-N7.2; `PC:L100`, `L151-L152`, `L178-L179`; `EG:L52-L64`; `SG` (Product Goal); `IDEA:L9-L15` | 18.000 |
| U-N7.3 | T-N7.3.1 · T-N7.3.2 · T-N7.3.3 · T-N7.3.4: esenciales (tarea 2, `PC:L338`) · E7; E1 y E2 en T-N7.3.3 y T-N7.3.4 · T-N7.3.1: EJ-N7.6 (AC, paso «Épica») · T-N7.3.2: EJ-N7.5 (E) · T-N7.3.3: EJ-N7.3 (E), EJ-N7.7 (AC) · T-N7.3.4: EJ-N7.7 (AC) | N7 §2 (desacuerdo 3), §3.2, §4 U-N7.3, §7 K10; `T07` §3 «Tres prácticas fuera de la Scrum Guide»; `PG:L67-L69`; `PA:L239` (punto 1), `PA:L384`; `EG:L70`, `L86-L96`; `CE1:L39-L41`, `L56`, `L66-L67`, `L85-L92`; `GJ:L66-L70`; `IDEA:L220-L283` (y `L285-L305`, ILUSTRATIVO); `R6` §4.1-§4.2 | 24.000 |
| U-N7.4 | T-N7.4.1 · T-N7.4.2 · T-N7.4.3: esenciales (tarea 6, `PC:L342`) · E7, E1 · EJ-N7.9 (AC) en las tres | N7 §2 (desacuerdo 2), §3.1, §4 U-N7.4, §6; `R5` §1.3-§1.4; `GJ:L70-L72`; `PC:L255`, `L339`, `L341`; `PA:L239` (puntos 2 y 3); `ENM-A` A4 (recorrido CON-2) | 18.000 |
| U-N7.5 | T-N7.5.1 · T-N7.5.2 · T-N7.5.3: esenciales (tarea 4); la DoR, opcional, dentro de T-N7.5.2 · E7 · T-N7.5.1: EJ-N7.2 (E), EJ-N7.8 (AC) · T-N7.5.2: EJ-N7.2 (E) · T-N7.5.3: EJ-N7.6 (AC, paso «Incremento») | N7 §3.2, §4 U-N7.5, §7 K9; `SG` (Product Backlog, refinamiento, incremento); `t11` 521,145; `PC:L340`, `L398-L403`; `PA:L239`, `L304`; `PG:L43-L44`; `EG:L114` | 18.000 |
| U-N7.7 | T-N7.7.1 · T-N7.7.2 · T-N7.7.3: esenciales · E7 · EJ-N7.10 (AC) en las tres | N7 §4 U-N7.7, §7 K10; `R6` §4.1 (SEBoK); `TDS:L61-L69`; `PG:L46`; `PC:L382-L403` | 18.000 |
| U-N7.6 | T-N7.6.1: opcional · T-N7.6.2: esencial · T-N7.6.3: opcional · T-N7.6.4: esencial · T-N7.6.5: esencial · T-N7.6.6: opcional (`COH` §7, P-5) · E7 · EJ-N7.1 (E, con la corrección de K9) en T-N7.6.1 a T-N7.6.3; EJ-N7.11 (E) en las seis | N7 §1.3 (responsabilidades), §2 (desacuerdo 1), §3.2, §4 U-N7.6, §7 K8 y K9; `SG`; `R5` §1.2; `t20`, `t21`; `PA:L279-L282`; `PC:L382-L389` | 36.000 |
| 8 · Pruebas (aplica la guía 2) | 8.1 a 8.4, sin id; cada una lleva la marca del tema que aplica (esencial; T-N5.6.2, complementario) · E7, E1, E2 · sin ejemplos propios: usa EJ-N7.7 y EJ-N7.9, y remite a EJ-N5.6 (E, `TPL`, `TCS`) | `ART` §5.2.1 («Las pruebas por línea», filas U-N5.6, U-N5.7, T-N5.1.4); `ENM-A` B5; `PLAN` §3.5 («Probar», «Cerrar»); `DEV:L242-L244`, `L403` | 4 × 2.000 = 8.000 (criterio de este trazado, bajo el rango: sólo resumen, aplicación y remisión; §10) |

### 3.1 Los ejemplos, con estado y carpeta

| Id | Estado | Dónde (existentes, con revisión) o carpeta propuesta (A CONSTRUIR) |
| --- | --- | --- |
| EJ-N7.1 | E | `CT/INPUTs/mapa-simple.bmp`; en el repo, la copia de `02-Mapa-Conceptual/` (`PLAN` §5.4), que la etapa 5 publica (§9.2). El dominio de reclamos no se copia (K13) |
| EJ-N7.2 | E | `LD/Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md` @ `82b2fe1` (`EG:L148`, `L257`, `L363`) |
| EJ-N7.3 | E | `LD/…/Scrum-Guide/Caso-De-Estudio-1-Guide.md` @ `82b2fe1` (`L39-L41`, `L85-L92`) |
| EJ-N7.4 | E | `LD/…/Scrum-Guide/ Metodologias-Agiles-Jira-Guide.md` @ `82b2fe1` (`L240-L252`; el nombre empieza con un espacio) |
| EJ-N7.5 | E | `IDEA:L220-L283` (`ART:L1415`); `L285-L305`, que la idea rotula «ilustrativo», va ILUSTRATIVO (§9.4.8). Repo no público (§9.1): se cita por su texto |
| EJ-N7.6 | AC | `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/` (integración parcial; `B-Tradicional/` la enlaza) |
| EJ-N7.7 | AC | `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/` (datos sintéticos, ILUSTRATIVO) |
| EJ-N7.8 | AC | `Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado/` |
| EJ-N7.9 | AC | `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/` |
| EJ-N7.10 | AC | `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/` (`gantt` en mermaid) |
| EJ-N7.11 | E | `SGD/2020-Scrum-Guide-US.pdf` @ `82b2fe1`, como en `ART:L1415`; que coincida con `SG` sigue SIN VERIFICAR |

Son documentos, no código (N7 §5): entran como archivos de la solución (`ART:L1399`). Cada AC lleva `README.md`, el documento y `SALIDA.md`, sin `src/` ni `tests/` (`PLAN` §5.5): criterio de este trazado, a `PL` (§10), con qué registra `SALIDA.md` sin ejecución.

### 3.2 Cobertura

Unidades: 7 de 7. Temas: 26 de 26 (4 + 3 + 4 + 3 + 3 + 6 + 3). Ejemplos: 11 de 11. Nada fuera de `ART`: el capítulo 8 no crea ids. [E1: `grep -o` y `comm` sobre `ART`: 39 ids únicos (7 U, 26 T, 6 EJ: `ART` abrevia los otros 5); los 11 EJ, en `ART` §6.] No hay alias de N7.

## 4. Las remisiones

**Lo que la guía 3 toma de otras** (una o dos líneas y enlace a la sección dueña):

| Dónde, en la guía 3 | Toma | De | Resumen que lleva |
| --- | --- | --- | --- |
| Apertura y todos los capítulos | E7, E1, E2, C1, C3, actores, I0, I3 | Marco (`01-Marco-De-Referencia/`) | Por id, sin redefinir |
| U-N7.4 | Las capas y su regla de dependencia | Guía 1, U-N1.2 | «Dominio, aplicación, infraestructura, API y panel (`PC:L339`); el contenido de cada capa es de la guía 1» |
| U-N7.4 | Del backlog a las clases | Guía 1, T-N1.9.4 y U-N1.5 | «La historia llega al caso de uso: cómo se ubica cada clase lo enseña la guía 1» |
| U-N7.4 (metodología) | Rama corta y revisión del compañero | Complemento de entorno, U-N6.1 | «Cada tarea viaja en una rama de ≤ 8 h con revisión» |
| T-N7.3.2 | Vocabulario de la geometría del relevamiento de T1 («proceso actual con geometría», `PA:L384`) | Complemento de mapas, U-N9.1 y U-N9.2 | Una línea; ver §9.4 |
| T-N7.3.4, T-N7.5.3 | El criterio vuelto caso; la definición de terminado | Guía 2, U-N5.6 (T-N5.6.3) | «El criterio pertenece a la historia; el caso, a la prueba» |
| Capítulo 8 | Qué prueba lleva cada capa; criterio → caso; plan; usabilidad; aceptación | Guía 2, T-N5.1.4, U-N5.6, U-N5.7 | La tabla B5 de `ENM-A`, columna B |
| Líneas «Con C» de cada capítulo | Qué cambia con SDD; tradicional frente a SDD | Guía 5, U-N8.0 y U-N8.1 | «La historia sigue en el nivel de producto; cada historia elegida baja a una spec» (`ART` §5.3.1). La comparación no se explica aquí |

**Lo que otras toman de la guía 3** (la remisión debe ser recíproca):

| Quién | Toma | Tema dueño en la guía 3 |
| --- | --- | --- |
| Guía 1 | Historias, catálogo y lista priorizada del caso, como dato (`Caso-De-Estudio.md`); U-N1.4 pide «T2 de N7»; T-N1.9.4 y U-N1.9 remiten a U-N7.4 (`DEV:L402`); U-N4.2 pide U-N7.3; la matriz de U-N3.4 como documento de la tarea 4 pide U-N7.3 y U-N7.5 | T-N7.3.3, T-N7.3.4, T-N7.4.2, T-N7.4.3, U-N7.5 |
| Guía 2 | U-N5.6 pide U-N7.3 y usa las historias como dato | T-N7.3.4 |
| Guía 5 | U-N8.0 pide U-N7.3 a U-N7.5 y lo esencial de U-N7.6, y resume el nivel de producto; usa EJ-N7.1, EJ-N7.6 y EJ-N7.9; U-N8.1 y U-N8.2 piden U-N7.3 a U-N7.5 | U-N7.2 a U-N7.6 |
| Guía 6 | U-N12.2 pide U-N7.3 (RL-3) | U-N7.3 |
| Guía 7 | La integración de N13 es la porción E5 «con historias, backlog y plan de pruebas (guía 3)» (`ART` §5.7.1) | U-N7.3, U-N7.5, capítulo 8 |
| Piezas (`02-…`, `03-…`) | Mapa-simple; CON-2 entra por U-N7.4; `Tradicional-Frente-A-SDD.md` (EJ-N8.12) | U-N7.4; el descenso entero |
| Integración | `B-Tradicional/`: historias, backlog y plan de pruebas de la línea B, enlazados a ID-1 | EJ-N7.6 a EJ-N7.9; capítulo 8 |
| Guía 4 | La historia de usuario, que redacta la variante B de la skill (T-N11.3.1); los roles de Scrum, para compararlos con los de BMAD (T-N11.5.1) (G4 §4; Coordinación R3) | U-N7.3; U-N7.6, que usa los roles sin tema propio (§10) |
| Complemento de Entorno | En la metodología de U-N6.1: la historia y sus criterios que se vuelven rama y PR (C-ENT §4; Coordinación R4) | U-N7.3, U-N7.4 |
| Complemento de Mapas | En la metodología de cada capítulo: las pruebas del Anexo B como criterio de aceptación (B). No toma el escenario E3; la única unión en sentido inverso es T-N7.3.2, que toma U-N9.1 y U-N9.2 (arriba; §9.4, cruce 4) (C-MAP §4; Coordinación R6) | U-N7.3 |

## 5. Las plantillas de la guía

Un archivo propio en `RG/Guias/03-Desarrollo-Tradicional/` (`PLAN` §5.3, con su actualización 2.1.1). Cada campo lleva la pregunta que lo completa (`PL` §5.2, parte 7).

**`Plantilla-Historia-De-Usuario.md`** — se presenta en el anexo de T-N7.3.3 con los campos de U-N7.3; los de capítulos posteriores llevan «se completa en el capítulo n» y se presentan en el anexo de su tema.

| Campo | Pregunta que lo completa | Se presenta en |
| --- | --- | --- |
| Id y título | ¿Cómo la nombro sin nombrar tecnología? | Cap. 3, T-N7.3.3 |
| Épica | ¿Qué capacidad grande la contiene? | Cap. 3, T-N7.3.3 |
| Rol · acción · beneficio («Como…, quiero…, para…») | ¿Quién la usa (un rol, no un componente, `CE1:L56`), qué hace y para qué? | Cap. 3, T-N7.3.3 |
| Criterios «dado, cuando, entonces» (CA-1…) | ¿Cómo sabe un compañero que está cumplida? | Cap. 3, T-N7.3.4 |
| Tareas por capa | ¿Qué trabajo de implementación pide, capa por capa? | Cap. 4, T-N7.4.2 |
| Lugar en el backlog | ¿Compromiso, Bloque 1, 2 o 3, u horizonte? | Cap. 5, T-N7.5.1 |
| Refinamiento | ¿Qué falta para poder elegirla en un período? | Cap. 5, T-N7.5.2 |
| Casos que demuestran cada criterio | ¿Qué caso de la guía 2 demuestra cada CA? | Cap. 8, 8.1 |
| Estado frente al terminado | ¿Cuáles de los puntos del terminado cumple? (los seis de `PA:L239`, condicional a §9.2) | Cap. 8, 8.4 |

**`Plantilla-Plan-De-Pruebas.md`** — desde la 2.1.1 es de la guía 2 (decisión P2 de quien pidió; T-N5.7.1 la comenta en su parte 7, y sus campos están en el trazado de la guía 2, §5). El capítulo 8 (8.3) la aplica a la porción de la línea B y remite.

## 6. El concepto de la lámina

`Lamina-Workflow.png`, «workflow al estilo mapa-simple.bmp» (`DEV:L616`, decisión), con su `.def.json` al lado; en la fase 1139, LG-03.

- **La pregunta que abre:** «¿Qué problema queremos resolver?» (`IDEA:L11`; paso 1 del mapa).
- **Qué se ve primero:** la columna vertical de preguntas a la izquierda y artefactos en pastilla sobre el eje, de arriba abajo, como la columna B de LC-00. Disciplinas y etapas, en banda lateral; los hitos, en riel aparte.
- **Las hermanas:** la 3 y la 5 comparten el recorrido (`PLAN` §5.2). La 3 dibuja el nivel de producto; desde el paso 11, donde está la historia elegida para el período, sale a trazos «Con SDD: guía 5», donde LG-05 cuelga el nivel de porción: «cada historia elegida baja a una spec» (`ART:L1018`; Coordinación L2). La banda de LG-05 repite, literales, las pastillas 1, 2, 3, 4, 6 y 9. Los pasos comunes preguntan lo mismo en las dos y en LC-00 (§9.4.6); el 13 («Probar») es el que la 5 dibuja como matriz criterio → prueba.

**Las preguntas en orden, con su artefacto.** Fuente: la cadena de N7 §3.2 (`N7:L134-L148`), ajustada a `SG` (K9); el paso 5 sale de T-N7.3.2; el 13, de «Probar» (`PLAN` §3.5); «Cerrar» va en la pastilla del incremento (T-N7.5.3). Un solo término, «período (Sprint)»: el Sprint no aplica en un plan por horas (`ART` §5.3.1).

| # | Pregunta | Artefacto |
| --- | --- | --- |
| 1 | ¿Qué problema queremos resolver? | Problema |
| 2 | ¿Qué producto imaginamos para resolverlo? | Visión |
| 3 | ¿Cuál es el gran objetivo del producto en esta etapa? | Product Goal |
| 4 | ¿Qué grandes capacidades necesita el producto? | Épicas |
| 5 | ¿Cómo sabemos qué necesita cada rol del sistema? | Funcionalidades descubiertas |
| 6 | ¿Qué puede hacer un usuario concreto? | Historia con criterios |
| 7 | ¿Qué trabajo de implementación hace falta? | Tareas por capa: una porción vertical |
| 8 | ¿Qué trabajo conocido existe para hacer evolucionar el producto? | Product Backlog · refinamiento continuo |
| 9 | ¿Qué subconjunto de ese trabajo vamos a completar ahora? | Período (Sprint): hasta el próximo Encuentro |
| 10 | ¿Qué valor concreto queremos entregar al finalizar este período (Sprint)? | Sprint Goal: un resultado, no una lista de tareas |
| 11 | ¿Qué plan reúne el porqué, el qué y el cómo de este período (Sprint)? | Planning → Sprint Backlog (a trazos: opcionales) |
| 12 | ¿Cómo vamos hacia el objetivo del período y qué hay que ajustar? | Incidencia al día |
| 13 | ¿Cómo demuestro que la historia cumple sus criterios? | Casos y plan de pruebas (guía 2) |
| 14 | ¿Qué versión demostrable sale de este período? | Incremento: sólo lo que cumple el terminado |
| 15 | ¿Qué resultado dio el período y qué se adapta? | Compromiso validado |

**Elementos, con su texto exacto** (20, el tope):
1. Título: «Guía 3 · Desarrollo tradicional: del problema a las tareas del equipo»; subtítulo: «Lo dibujado a trazos es opcional para la PPS»
2. a 16. Los quince pasos, pregunta y pastilla; el 1 hace de cartel de entrada. El refinamiento y el «Bueno» del Sprint Goal van en sus pastillas (8 y 10); «Malo: Login, API, Base de datos», a la explicación del capítulo 0.
17. Lazo de 15 a 8, a trazos: «Retrospective (opcional): ¿Cómo trabajamos mejor el próximo período?»
18. Riel de hitos: «Hitos por horas: Encuentros a 16, 32, 51 y 60 h · No es trabajo. No tiene duración. · Dependencias y riesgos: se declaran y se vigilan» (las horas, condicionales a §9.2)
19. Banda lateral: «Disciplinas: Negocio · Producto · Proyectos (esenciales) · Sistemas · Software · Procesos»
20. Nota sin flecha, como la LG-03 2.1: «Con C (guía 5): otra línea, como contraste», sin puente (errata 2.1.3; carta 028; antes, «Con SDD: cada historia elegida baja a una spec (guía 5)», a trazos desde el paso 11)

**Boceto:**

```text
 GUÍA 3 · DESARROLLO TRADICIONAL     Disciplinas: Negocio·Producto·Proyectos
 [¿Qué problema queremos resolver?]  (Sistemas·Software·Procesos)
  n: la pregunta n de la tabla, a la izquierda
  1 ──► (Problema)
  2 ──► (Visión)
  3 ──► (Product Goal)
  4 ──► (Épicas)
  5 ──► (Funcionalidades)
  6 ──► (Historia + criterios)
  7 ──► (Tareas por capa: porción vertical)
  8 ──► (Product Backlog · refinamiento continuo) ◄┄╮
  9 ──► (Período (Sprint))                          ┊
 10 ──► (Sprint Goal: un resultado, no una lista)   ┊
 11 ┄┄► (Planning → Sprint Backlog) ┄► SDD (guía 5) ┊
 12 ──► (Incidencia al día)                         ┊
 13 ──► (Casos y plan de pruebas)                   ┊
 14 ──► (Incremento: cumple el terminado)           ┊
 15 ──► (Compromiso validado) ┄ Retrospective (opc.)╯
 ══ Hitos: Encuentros 16·32·51·60 h — No es trabajo. No tiene duración. · Dependencias y riesgos ══
```

## 7. El documento

- **Archivo:** `RG/Guias/03-Desarrollo-Tradicional/Desarrollo-Tradicional.md` (`DEV:L615-L616`), con `Lamina-Workflow.png`, su `.def.json`, las dos plantillas e `Images/`.
- **Frontmatter** (`PL` §3):

```yaml
doc_id: guia-03-desarrollo-tradicional
doc_type: study-guide
title: "Guía 3 · Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo citado del Plan de Trabajo y de la Scrum Guide; media en lo rotulado criterio de esta guía"
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [practicante que tiene que pasar del problema a las tareas antes de escribir código]
prerequisites: ["Marco de referencia", "Guía 1: las capas (U-N1.2)", "Guía 2: T-N5.1.4, U-N5.6 y U-N5.7, para el capítulo de pruebas", "Complemento de entorno: U-N6.1 (pendiente de §9.4.4)", "Complemento de mapas: U-N9.1 y U-N9.2 (por T-N7.3.2; 2.1.1)"]
sdk_validado: "no aplica: la guía no tiene ejemplos con código"
traces: [U-N7.1 … U-N7.7, T-N7.1.1 … T-N7.7.3, EJ-N7.1 … EJ-N7.11]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/05-Desarrollo-Con-SDD/, Ejemplos/03-Tradicional/, Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/]
guia: 3
nucleos: [N7]
escenarios: [E7, E1, E2]
```

  En `traces`, la lista completa de ids, sin rangos (el rango de arriba abrevia este trazado).
- **Partir:** no. Un documento.
- **Largo total estimado:** 26 secciones × 6.000 = 156.000; aperturas, 7 × 1.500 = 10.500; capítulo 8, 8.000; apertura de la guía y explicación de la lámina, 6.000. **Unos 180.000 caracteres** (de 120.000 a 240.000), SIN MEDIR.

## 8. El orden de escritura

Fase 1151 (`Fases-Construccion.md` §2). La guía no pide código; sí revisión de V-AGI.

1. **Las historias.** EJ-N7.7 copia palabra por palabra las de `Caso-De-Estudio.md`, que la guía 1 usa como dato (`ART:L420`), y EJ-N7.6 las toma de ahí: no se adelantan a la guía 1.
2. **En paralelo, al abrir la fase:** U-N7.1, U-N7.2, U-N7.3, U-N7.5, U-N7.6 y U-N7.7, con EJ-N7.8 y EJ-N7.10 y `Plantilla-Historia-De-Usuario.md`. U-N7.3 va primero en la cola de revisión: la espera la guía 6 (U-N12.2).
3. **Después de la guía 1 revisada (G1-a):** U-N7.4 y EJ-N7.9, por U-N1.2 y la remisión recíproca con T-N1.9.4.
4. **Después de la guía 2 revisada:** el capítulo 8, que aplica `Plantilla-Plan-De-Pruebas.md` de la guía 2 (2.1.1).
5. **Quién espera a la guía 3:** la 5 (U-N7.3 a U-N7.6), la 6 (U-N7.3), ID-1 y la preliminar de las guías 1 a 3 (`PLAN` §6.1).
6. **Piden N7 sin esperarla** (el orden sigue los prerrequisitos, `PLAN` §6.3, 18:1x): U-N1.4, U-N1.5 y U-N4.2 (`ART:L633`, `L634`, `L843`) y U-N5.6 (`ART:L912`), cubiertas por las historias del marco (punto 1).
7. **Antes de la 3:** U-N9.1 y U-N9.2 (`PLAN` §6.3), por T-N7.3.2 (§9.4.4, resuelta en la 2.1.1).

## 9. Lo pendiente

### 9.1 SIN VERIFICAR

- EJ-N7.11 contra `SG`: no se abrió el PDF.
- La definición de manual de un proceso dirigido por el plan (SEBoK dio 404, N7 §7 K8).
- La lectura de épica en Jira y el PMI Lexicon (N7 §7 K10).
- **Medido (1.1):** el repo de `IDEA` no es público: 404 sin sesión; control, `RG/`: 200 [E1: `curl`, 2026-12-08 19:25]. EJ-N7.5 se cita por su texto.
- **Resuelto por este trazado** [E1: `grep` del HTML de `SG`, 2026-12-08]: «Definition of Ready», «user stor», «epic», «milestone», «velocity»: 0; «ready for selection», «ongoing activity», «15-minute», «purposefully incomplete»: 1. DoR, historia, épica e hito no están en la Scrum Guide (de C a E1; lo citan N7 §7 K10 y U-N7.5).

### 9.2 Lo privado y lo que no tiene ancla pública

- **«SAER»** es el sistema actual del organismo (`PC:L100`). La guía no nombra sistemas del organismo (`PL` §7): T-N7.2.1 dice «el sistema actual», con la cita del Plan en la nota de trazado. Lo confirma la presidencia.
- **`TDS` y `mapa-simple.bmp`** están en `CT/INPUTs/`, que no se versiona (`PLAN` §5.7). T-N7.1.1 y T-N7.1.4 se apoyan sólo en `TDS`: necesitan un ancla pública o van como «criterio de esta guía». El mapa-simple se cita desde `02-Mapa-Conceptual/` cuando la etapa 5 lo publique.
- **El Plan de Trabajo** (`PC`, `PA`, `PG`) es la fuente de casi todas las respuestas viales. Cómo lo cita una guía pública lo decide el marco (§10).
  - **Medido (1.1):** sus dos repos no son públicos (404 sin sesión, como en §9.1), y `PL` §7 prohíbe datos reales del organismo. Quedan **condicionales** hasta que decida el marco los textos que lo copian: las horas de los Encuentros (lámina, elemento 18; T-N7.6.5; U-N7.7), los seis puntos de `PA:L239` (capítulo 0, plantilla), `PC:L100`, `L151` y `L152` (U-N7.2) y `PA:L279-L282` (T-N7.6.4). Si no se cita, pasan a datos del marco, ILUSTRATIVO.

### 9.3 Preguntas de `ART` §10 que tocan la guía

- **L-4:** la evaluación de cada capítulo se ancla a `PA:L239`; si los tutores usan otro criterio, se reancla.
- **PP-1:** T3 suma U-N7.4 a la carga de un novel.
- **PP-2:** la prueba de identificación como evaluación de U-N7.1 y U-N7.6.
- **PP-3:** la línea B es una de las dos corridas de `Comparacion.md`.
- **Piloto alternativo:** si no hay cómputo, el piloto es T-N7.3.3 con EJ-N7.3.
- **P-14:** SAER, SIN VERIFICAR.

### 9.4 Cruces para la coordinación (V-COO)

1. **Dos dueños de la definición de terminado.** T-N5.6.3 se titula «Definición de terminado»; `PLAN` §3.5 y la tabla de U-N8.0 la atribuyen a T-N7.5.3. Propuesta: el dueño es T-N5.6.3; T-N7.5.3 es dueño del incremento y nombra el terminado en una línea.
2. **`Plantilla-Plan-De-Pruebas.md`** está en la guía 3 (`PLAN` §5.3), pero el plan de pruebas es T-N5.7.1 (guía 2), que se lee antes. Propuesta: la plantilla pasa a la guía 2, o T-N5.7.1 la anuncia y remite hacia adelante. **Resuelta en la 2.1.1:** pasa a la guía 2 (P2 de quien pidió).
3. **«Historias, diccionario, matriz»** (`ART` §4.3.1; `MR` §8): la guía 3 enseña historias y lista priorizada; el diccionario es de U-N2.1 (P-7) y la matriz de permisos, de U-N3.4. Errata para `ART` y ajuste de `MR`. **Aplicada en la 2.1.1 (E2):** `ART` §4.3.1 y nota fechada en `MR` §8.
4. **Complemento de mapas.** `ART` §4.1.1 dice que la guía 3 lo usa «en el escenario del tramo (E3)», pero N7 no tiene E3 ni dependencia con N9 (`T07` §6). La única unión es la geometría del relevamiento de T1 (§4). Errata o una línea de remisión: lo decide la coordinación. Hasta entonces, §1 y §7 llevan U-N6.1, U-N9.1 y U-N9.2 como pendientes. **Aplicada en la 2.1.1 (E1):** `ART` §4.1.1 dice que la 3 usa el complemento sólo en T-N7.3.2 (U-N9.1 y U-N9.2), sin E3; la remisión de U-N9.1 y U-N9.2 deja de estar pendiente.
5. **RL-6** no incluye la guía 3, aunque la integración de N13 usa sus historias, backlog y plan de pruebas. **Aplicada en la 2.1.1 (E3):** RL-6 suma U-N7.3 y U-N7.5 como remisión (`ART` §4.3.2).
6. **LC-00 (B1–B8) frente a LG-03** (`LC-00.def.json`). Preguntas iguales en B1–B4 y B5–B8 (LG-03 1–4 y 6–9). Pastillas distintas: B1 «Problema / Necesidad», B2 «Visión del negocio», B5 «Historias de usuario», B6 «Tareas técnicas» (LG-03: Problema, Visión, Historia con criterios, Tareas por capa; N7: Enunciado, Frase de visión, Capacidades, Lista ordenada). B8 da «Sprint Backlog» al subconjunto; LG-03, «Período (Sprint)», como N7, y el Sprint Backlog va al 11. LC-00 no tiene el paso 5 ni los 10 a 15. LG-03, LG-05 y LC-00 tienen que pedir lo mismo: elige V-COO.
7. **U-N6.1:** `T07` §6 dice que pide U-N7.4; `ART` §5.8.1 le da «terminal y editor». Rige `ART`.
8. **EJ-N7.5:** `ART:L1415` da `IDEA:L220-L283`; `L285-L305` va aparte, ILUSTRATIVO. Si entra al catálogo, decide V-COO.

### 9.5 Lo que el piloto tiene que medir

- Las constantes del piloto T-N1.1.2 no se trasladan a la guía 3, que no tiene código (R4): el primer capítulo que se escriba mide el largo real de una sección de documento y su costo.
- Si la parte 3 con siete filas sirve cuando sólo aplican E7, E1 y E2.
- Qué registra `SALIDA.md` en un ejemplo sin ejecución.
- Si 2.000 caracteres alcanzan en el capítulo 8.
- El umbral de G4 para pares vecinos de esta guía: historia y tarea; Daily Scrum y Review; hito y tarea.

## 10. El ajuste de `MR` y de `PL`

**`MR`:**
- §8: RL-6 como la fija `ART` 2.1 (con el complemento de entorno); «de la 1 a la 6» pasa a «de la 1 a la 7»; el complemento de entorno lo usan también la 7, y el de mapas, la 7.
- §8, «Dos dependencias invertidas»: separar historias (guía 3), diccionario (U-N2.1) y matriz de permisos (U-N3.4) (§9.4, punto 3).
- §9, glosario: «Encuentro» (punto de control del Plan por horas acumuladas, `PC:L382-L389`); «tarea n del Plan» (T1 a T10), distinta del tramo de horas «T1–T2» de la ruta de la PPS y de los documentos T00 a T08 de UICascaron; «período» como el tramo hasta el próximo Encuentro.
- §4: una línea con las responsabilidades de Scrum (Developers, los practicantes; Product Owner, análogo parcial en los tutores que aprueban la lista, `PA:L387`; Scrum Master, sin análogo), que U-N7.6 usa sin tema propio (N7 §1.3).
- §10: cómo cita una guía pública el Plan de Trabajo (§9.2).

**`PL`:**
- §2: los archivos de trabajo van en `BR/Guias/<nn>-<Guia>/U-<NÚCLEO>.k.md`, la carpeta de este trazado, no en `BR/<nn>-<Guia>/`.
- §4 y §6: la forma de un capítulo sin id que aplica otra guía (el capítulo 8): título sin `U-`, ancla `<a id="g3-pruebas">` y secciones con resumen, aplicación a la porción y remisión, sin las siete partes.
- §5.2, parte 4: qué es `SALIDA.md` en un ejemplo de documento; propuesta: la revisión de un compañero contra la lista de verificación de su plantilla, con fecha.
- §7 y `PLAN` §5.5: el ejemplo sin código, sin `src/` ni `tests/` (`ART:L1399`); la sección del capítulo sin id, de unos 2.000 caracteres.
- §10, criterio 3: confirmado por esta guía (`sdk_validado` con «no aplica»).
- §5.1: en un tema con dos marcas (T-N7.1.1), la línea de cabecera lleva las dos, cada una con su parte.

## Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | Trazador de G3 | Trazado inicial (carta 012 §3.1) |
| 1.1 | 2026-12-08 | Aplicador de G3 | Aplica H1 a H11 de `Trazado.refutacion.md` (detalle en `Trazado.aplicacion.md`): U-N7.7 antes de U-N7.6; capítulo 0; lámina de 15 pasos; §1, §5, §8, §9.2 y §9.4 |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Aplica los cruces de `Coordinacion-Trazados.md` §2: R3, R4 y R6 (§4: guía 4, complemento de Entorno y complemento de Mapas entre quienes toman de la 3); L2 (§6: la bajada a SDD sale del paso 11, la historia elegida; elemento 20, hermanas y boceto). Detalle en `../Aplicacion-Cruces.md` |
| 1.3 · 2.1.1 | 2026-12-08 | Aplicador de la 2.1.1 (carta `EXP2/evidencia/016`, fase 1186) | §5: `Plantilla-Plan-De-Pruebas.md` pasa a la guía 2 (P2), con sus campos; queda la remisión. §8, punto 4. §9.4: puntos 2 (P2), 3 (E2), 4 (E1) y 5 (E3) resueltos. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` || 1.4 · 2.1.3 | 2026-12-10 | Aplicador de la errata (carta `EXP2/evidencia/037` §3.4; fase 1163) | §6, elemento 20: la bajada a SDD pasa a la nota sin flecha de la LG-03 2.1 (`CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §2). Detalle en `../Cohesion/Aplicacion-Errata-2-1-3.md` |

Sigue: refutación · refutador G3
