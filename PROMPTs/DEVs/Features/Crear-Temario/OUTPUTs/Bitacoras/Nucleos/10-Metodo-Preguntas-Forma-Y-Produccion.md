| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N10 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera y §0 con su «Mapa de carga» (L1-L111); para una comisión: §5.2 (carta), §2.2, §3.2, §3.3 y §4. Además, `Cadena-De-Consecuencias` 2.0 §2. `Rule-Escalas-De-Juicio` §3.3 (clases de ancla). Base: IA.Knowledge.Base @ 4947314 (`git log -1`, 2026-12-06) |
| Lo que cargué de ellas | Clase «diseño de una norma o decisión»: fuentes externas con autor o URL (§2.2); un `C` sólo funda una pregunta (§3.2); se elige por lo que produce donde cae, y lo reversible gana (Cadena §2); P0–P3 de `002` §4 |

# N10 — Método didáctico de preguntas, forma y producción

**Siglas de anclas.** La raíz es `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `EX/` = `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`; `001` y `002` = la evidencia 001 y la actuación 002 de `EX/`; `PRF` = `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`; `RS` = `IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md`; `R-x` = `IA/PROMPTs/IA.Prompts/PromptFramework/Rules/Rule-x.md`; `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `ARQ` = `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `REST` = `LD/Guides/RestAPI/RestAPI-Guide.md`; `CONV` = `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/00-Marco-de-Referencia/Convenciones.md`; `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/`; `S:` = `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/`; `tRC` = tesela del mapa-simple (R5 §0). Cada ancla declara su clase entre corchetes cuando funda una decisión: [E1] comando con salida, [E2] cita con archivo y línea, [E3] contraejemplo, [E4] regla o restricción del folio 002, [C] conjetura.

## Índice

1. [Propósito y alcance](#1-propósito-y-alcance)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [El método integrativo de preguntas y respuestas](#3-el-método-integrativo-de-preguntas-y-respuestas)
4. [Plantilla del tema](#4-plantilla-del-tema)
5. [Forma de cada tema en el temario](#5-forma-de-cada-tema-en-el-temario)
6. [Marcas de evidencia](#6-marcas-de-evidencia)
7. [Metodología de producción y evaluación del material](#7-metodología-de-producción-y-evaluación-del-material)
8. [Base del plan de la segunda instancia (Q7)](#8-base-del-plan-de-la-segunda-instancia-q7)
9. [K18 y las demás filas K](#9-k18-y-las-demás-filas-k)
10. [Fuentes](#10-fuentes)
11. [Lo que revisé y está bien](#11-lo-que-revisé-y-está-bien)
12. [Preguntas abiertas](#12-preguntas-abiertas)
13. [Control de cambios](#13-control-de-cambios)

## 1. Propósito y alcance

N10 no enseña tecnología: fija cómo se enseña y cómo se produce lo que se enseña, para N1 a N9, NI y la segunda instancia. Es la raíz de la forma, sin dependencias de entrada (`00-Nucleos-Y-Cohesion.md` §3).

| Frase o pregunta | Qué toma N10 | Ancla |
| --- | --- | --- |
| F7 | El método: preguntas y respuestas explicativas que «deben servir para identificar el concepto», con el mapa-simple como «mejor ejemplo» | `001:L38` [E2]; `002:L38` |
| F17 | Secciones jerárquicas, definiciones, explicaciones, ejemplos, mermaid, autocontenido, no delta, con índice | `001:L74`; `002:L48` [E4] |
| F20 | El Profile Study-Guide y su RuleSet, que son decisión cerrada | `001:L103`; `002:L51`, `L120` [E4] |
| Q3, partes didáctica y de producción | Cómo se enseña cada concepto; cómo se produce y se evalúa el material | `002:L94-L95` |
| Q7 | Qué queda para la segunda instancia y con qué plan | `002:L99` |

**Fuera de alcance:** contenidos de cada tema (N1 a N9), caso de estudio (NI), redactar material y construir ejemplos (`002:L124`) [E4], y los métodos de desarrollo de Q3 (N7 y N8).

**Lector.** El practicante de la Tecnicatura, en un organismo sin personal en .NET ni PostgreSQL (`00-Nucleos-Y-Cohesion.md` §1.3; R1 §2). Cada decisión de forma se juzga por lo que le cuesta a ese lector.

## 2. Voces de la comisión

Las voces son las que el mapa convoca para N10: V-ACA, V-EDM, V-EDL, V-REV, V-COO, V-PRO y V-AGI (`00-Nucleos-Y-Cohesion.md` §2, N10). Quedan fuera V-NET, V-OPS, V-QA, V-WEB y V-UX, porque no deciden la forma didáctica (misma fila).

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-ACA | Doble función de la pregunta (§3.5); objetivos con verbo observable; nivel anclado al Plan (§5) | Un nivel sin ancla: va «sin fuente» |
| V-EDM | Plantilla del tema desde CONV y REST (§4); rótulos de procedencia (§6) | Una plantilla rellenada sin voz (`R-Narrative-Voice:L13`); resuelto por L41 |
| V-EDL | Estilo y voz al final del flujo (§7) | Publicar con ejemplos pendientes: es la compuerta G2 |
| V-REV | Criterios y prueba del «modelo malo» por compuerta (§7.3) | Una compuerta de forma sola: se exigen G1 a G4 |
| V-COO | Flujo y asignación de roles (§7.1, §7.2) | Una sola voz técnica: revisión por foco |
| V-PRO | Orden de la segunda instancia y piloto (§8) | Umbrales antes de medir: A CONSTRUIR |
| V-AGI | El mapa como caso que funciona (§3.3); el tema terminado como incremento (§7) | Copiar los errores del mapa (K9): el contenido de Scrum es de N7 |

**Desacuerdos y su resolución.**

1. **Dónde va la pregunta (K11).** V-AGI la quería encabezando, como en el mapa; V-EDM, en el cuarto lugar del Profile. Se resolvió con dos tipos de pregunta (§3.5).
2. **Umbrales.** V-REV quería cifras para G4; V-PRO objetó que ninguna fuente abierta las da. Ganó V-PRO: una cifra sin medir es invento (`002:L113`) [E4]. Se fijan en el piloto (§8.2).
3. **Quién edita el estilo.** Se tomó la división de O'Reilly entre editor de desarrollo, corrector y editor de producción (§7.1).

## 3. El método integrativo de preguntas y respuestas

### 3.1 El patrón abstraído del mapa-simple

El mapa desciende «desde una necesidad del negocio hasta las tareas que implementa el equipo» (`tRC` t01 135,48, transcripto en R5 §1.1). Cada paso repite la misma secuencia, que R5 abstrae así: «pregunta y concepto, definición o negación, ejemplo, artefacto, flecha al siguiente» (R5 §2) [E2].

| Elemento | Qué hace en el mapa | Ejemplo literal |
| --- | --- | --- |
| Pregunta que identifica | Nombra la necesidad a la que el concepto responde | «¿Qué valor concreto queremos entregar al finalizar este Sprint?» (`tRC` t20 729,207) |
| Respuesta breve | Define en una frase | «Ese objetivo guía todo el Sprint.» |
| Qué no es | Lo separa del concepto vecino | «No es una lista de tareas.» «Es un resultado.» (`tRC` t20 978,309) |
| Caso único conducido | El mismo ejemplo atraviesa todos los pasos | reclamos municipales, pasos 1 a 10 |
| Malo frente a bueno | Muestra el criterio de calidad | «Malo: Login, API, Base de datos»; «Bueno: El ciudadano podrá registrar un reclamo desde la aplicación.» (`tRC` t20 858,359) |
| Artefacto | Lo que sale del paso | caja del diagrama (R5 §1.3) |
| Flecha | Lo que el paso le entrega al siguiente | «Luego cada historia se transforma en tareas» (`tRC` t00 562,882) |

### 3.2 Cómo una pregunta identifica un concepto

Una pregunta identifica un concepto cuando el concepto es la única respuesta correcta dentro del recorrido. «¿Qué valor concreto queremos entregar al finalizar este Sprint?» no se responde con «el Sprint Backlog»: el mapa lo dice al separar los dos con el par «¿Qué queremos lograr?» y «¿Qué trabajo haremos?» (`tRC` t21 0,203 y 326,205). Por eso la pregunta y el «qué no es» van juntos: la negación descarta al vecino que el novel confundiría.

De ahí salen tres condiciones para una pregunta identificadora. Son criterio de esta comisión, derivado del mapa y de F7, y el refutador puede atacarlas:

1. **Nombra una necesidad, no el término.** «¿Qué es un repositorio?» no identifica nada (ILUSTRATIVO).
2. **Discrimina.** Existe al menos un concepto vecino que no la responde, y el tema lo nombra en «qué no es».
3. **Encadena.** La respuesta produce un artefacto que la pregunta siguiente necesita: es la flecha del mapa.

La compuerta G1 las verifica en el texto y G4 las pone a prueba con el concepto oculto (§7.3).

La guía de arquitectura de LD ya usa la misma forma. Allí, cada decisión va «formulada como pregunta —con la respuesta primero, en negrita, su porqué y, cuando la pregunta admite más de una manera de resolverla, ejemplos que cumplen (✅) y que no cumplen (❌)», con una pregunta de cierre sobre cuándo no aplica (`ARQ:L64`) [E2]. El título «### 1.3 ¿Por qué una referencia es una flecha con dirección?» va seguido de «**Respuesta: porque el compilador deja usar los tipos del proyecto referenciado, y nunca al revés.**» (`ARQ:L166-L168`) [E2]. Es el patrón del mapa aplicado a .NET, dentro de la base documental que el pedido nombra (F4).

### 3.3 El mapa como caso que funciona

Mesa-De-Expertos-A-Pedido pide tomar el caso que funciona antes de diseñar, con su tabla diferencial (§3.3, «Caso que funciona antes que diseño»).

| Eje | Mapa-simple | Temario de activos viales | ¿Cambia? |
| --- | --- | --- | --- |
| Secuencia por concepto | pregunta, respuesta, negación, ejemplo, artefacto, flecha (R5 §2) | la misma | No |
| Caso conducido | reclamos municipales (`tRC` t01 647,117), uno solo para todos los pasos | activos viales (F1), uno solo para toda la guía: E1 → E2 (§3.5) | **Sí** el dominio, por K13 (§9); **no** la unicidad |
| Escenarios | uno (R5 §5) | E1 a E7 (`00-Nucleos-Y-Cohesion.md` §1.1) | **Sí**: el Profile pide aplicación por escenario (`PRF:L59`) |
| Formato | imagen BMP | Markdown con mermaid (`R-Dual-Audience:L24`) | **Sí**: el mapa se cita como fuente y no se reproduce |

Se iguala la secuencia; el resto se adapta con ancla.

### 3.4 Ejemplo trabajado: el tramo

ILUSTRATIVO. Muestra la secuencia del mapa sobre un concepto del dominio vial. No sale de ningún material existente y no es contenido del temario: el contenido de «tramo» lo fijan N2 y N9.

- **Paso: Tramo.** Pregunta que identifica: «¿Sobre qué unidad se ubica y se mide todo lo que hay en una ruta?»
- **Respuesta.** Un tramo es un segmento de ruta entre dos progresivas, un par origen–destino, y es la «unidad central» del dominio (`S:indexes/03_DOMINIO.md:L56`) [E2].
- **Qué no es.** No es la ruta, que es un código de 6 caracteres con PK inicial y final (L52). Tampoco es la zona, que agrupa rutas y recibe presupuesto (L51) [E2].
- **Caso conducido.** El escenario E1, «alta, modificación y consulta de un tramo con superficie», que el Plan pide demostrar desde otra computadora (`P:indexes/02_PLAN-ANEXOS.md:L205`) [E2].
- **Malo frente a bueno.** ILUSTRATIVO. Malo: «Tramo 1, ruta 5». Bueno: «`RN99990020`, ruta `RN9999`, con progresivas de origen y de destino». El código es sintético: respeta el formato y no copia ningún valor de SigmaVial (K22). El formato sale de `S:indexes/03_DOMINIO.md`: la ruta es un «Código de 6 caracteres (2 prefijo + 4 número)» (L52), `RN` es un prefijo válido (L53) y el código de tramo es «Ruta + 4 dígitos de orden, 10 caracteres», con «saltos de 10» (L57) [E2]. `RN9999` no aparece en la ia-db de SigmaVial [E1: `grep -rn RN9999` da 0 líneas], pero esa ia-db no lista las 21 rutas [E1: `grep -rnoE 'R[NHI][0-9]{4}'` halla cuatro códigos distintos]: que el valor no coincida con una ruta real queda SIN VERIFICAR. Que el bueno sea mejor es criterio de esta comisión.
- **Artefacto.** La fila del tramo con su superficie, que es la entrada de E2 (el alta de un bacheo).
- **Flecha.** «¿Qué cuelga de un tramo?» lleva al activo vial (`S:indexes/03_DOMINIO.md:L256-L264`, tabla de tipos).

### 3.5 Tensiones K11 y K13, resueltas

**K11: dónde va la pregunta.** En el mapa, la pregunta encabeza e identifica (R5 §2). En el Profile es la cuarta sección y sirve «para producir o evaluar el artefacto tratado» (`PRF:L61`) [E2]. Dual-Audience pide cerrar las secciones densas con preguntas guía (`R-Dual-Audience:L14`) [E2].

| Opción | Dónde cae su costo | Qué pierde | ¿Reversible? |
| --- | --- | --- | --- |
| A. Reordenar el Profile y poner la pregunta primero | Rompe «el mismo patrón» (`PRF:L56`), que es decisión cerrada (`002:L120`) [E4] | El orden común que el lector aprende una sola vez | Sí, pero contradice una decisión cerrada |
| B. Seguir el Profile y usar sólo preguntas de cierre | Rompe F7, que es requisito (`002:L38`) [E4] | La función identificadora | Sí |
| C. Dos tipos de pregunta, cada una en su lugar | Alarga cada tema en unas líneas | Nada de lo exigido | Sí, y barato |

Se toma **C** (Cadena §2, paso 4). La **pregunta identificadora** abre cada concepto dentro de la sección 2 de la plantilla, Definición (la 1 del Profile). Las **preguntas guía** van en la sección 5 de la plantilla, que es la 4 del Profile, y sirven para producir o evaluar. El mapa conceptual conserva las tres entradas que fija el Profile, «por escenario, por contexto y por artefacto» (`PRF:L46`) [E2]; sumarle una cuarta entrada por pregunta identificadora es **propuesta de esta comisión**, no pieza del Profile, y la decide la integración. CONV pide que la Definición diga «qué problema resuelve» (`CONV:L68`) [E2], y la pregunta identificadora es esa forma. Condición de revisión: que el piloto (§8.2) muestre que el lector no distingue los dos tipos.

**K13: el dominio del ejemplo.** Los modelos usan reclamos municipales (R5 §5; R4 §4, punto 5). El Profile pide «casos reales del dominio» (`PRF:L60`) [E2] y el objetivo es un temario de activos viales (`002:L74`) [E4]. Se copia el patrón y no el contenido (`00-Nucleos-Y-Cohesion.md` §5, riesgo 5).

**Un solo caso conducido para toda la guía.** En el mapa, el mismo ejemplo atraviesa todos los pasos (§3.1), y Dual-Audience pide narrar los flujos «de punta a punta con un caso concreto» (`R-Dual-Audience:L12`) [E2]. Por eso la guía no elige un caso por tema: tiene uno común, anclado en la idea `Relevamiento-Tramos-Viales-V1`, que el pedido destina a «ejemplos puntuales y de integración demostrativa» (`001:L40`) [E2], y conducido por la cadena E1 → E2: el alta del tramo con superficie entrega la fila que usa el alta del bacheo (§3.4). Los escenarios E3 a E7 entran como variaciones de ese mismo caso, no como casos nuevos, y cada tema toma el paso del caso que le corresponde. NI fija el detalle del caso; N10 fija que es uno solo.

Los datos son sintéticos, «realistas pero sintéticos» (`R-Dual-Audience:L12`) [E2], y nunca se transcriben de SigmaVial (K22). El mapa sigue siendo fuente del método, y su Scrum, fuente de N7.

### 3.6 Qué integra el método

El pedido llama al método «metologia integrativa» y no dice qué integra (`001:L38`) [E2]. Lectura de esta comisión, anclada en lo que esa misma línea sí dice («estas pregutnas deben servir para identificar el concepto» y el mapa como «mejor ejemplo»):

1. **Los conceptos entre sí:** cada respuesta produce el artefacto que la pregunta siguiente necesita, también de un tema a otro. Es la flecha del mapa (§3.1) y la condición 3 de §3.2.
2. **Los temas en un caso:** todos los temas recorren el mismo caso conducido, E1 → E2 (§3.5), como el mapa recorre un solo caso.
3. **Los focos B y C:** la sección de aplicación por escenario muestra, en el contexto C1, la diferencia entre el desarrollo tradicional y SDD sobre la misma arquitectura (F5; §4).

```mermaid
flowchart LR
  P1[Pregunta del tema k] --> A1[Artefacto]
  A1 --> P2[Pregunta del tema k+1]
  P2 --> A2[Artefacto]
  C[Caso conducido E1 → E2] -.-> A1
  C -.-> A2
```

Si quien pidió quiso otra cosa con «integrativa», la integración lo eleva (§12).

## 4. Plantilla del tema

La forma común combina las seis secciones del Profile (`PRF:L54-L63`) con el resumen ejecutivo de Dual-Audience (`R-Dual-Audience:L11`) y con el patrón de preguntas (§3). CONV ya hizo esa combinación en LD, en siete secciones numeradas de 1 a 7 (`CONV:L63-L75`) [E2], y esta plantilla la sigue con la misma numeración: la sección *n* de la plantilla es la *n* de CONV y, de la 2 a la 7, la *n − 1* del Profile, que no tiene resumen ejecutivo. Cada tema es un documento con frontmatter YAML (§5.3).

| # | Sección | Qué lleva | Pregunta guía que la completa |
| --- | --- | --- | --- |
| 1 | Resumen ejecutivo | Qué es, para qué sirve, a quién le sirve; en prosa, de tres a seis frases (`R-Dual-Audience:L11`; `CONV:L67`). Abre con «Qué se aprende» y «Qué se necesita», como el capítulo para principiantes de REST (`REST:L47`, `L49`) | ¿Qué podrá hacer el lector al terminar que antes no podía? |
| 2 | Definición | Por concepto: la **pregunta identificadora** como título o primera línea, la respuesta en una frase, qué problema resuelve, **qué no es** y con qué se confunde, y el ancla de la definición | ¿Qué necesidad nombra la pregunta, y qué concepto vecino no la responde? |
| 3 | Aplicación por escenario | Tabla de E1 a E7 que el tema toca, con lo que aporta en cada uno y lo que cambia por contexto C1 a C5. La fila que no aplica se conserva y se explica (`CONV:L75`). En C1, la diferencia entre el desarrollo tradicional (B) y SDD (C) cuando la hay | ¿En qué escenario lo necesito, y qué cambia si trabajo con B o con C? |
| 4 | Ejemplos concretos | El paso del caso conducido común (§3.5) que el tema toca: los existentes con ruta y rótulo de procedencia, los A CONSTRUIR con lo que demuestran, los ILUSTRATIVOS marcados (§6). Para cada uno, qué demuestra, sus precondiciones y su resultado esperado (`R-Dual-Audience:L15`) | ¿Qué artefacto sale de este paso, y qué paso siguiente lo usa? |
| 5 | Preguntas guía | Las de producción y evaluación del artefacto (`PRF:L61`), más la de cierre: «¿cuándo no aplica?» (`ARQ:L64`) | ¿Qué tengo que poder responder para producir este artefacto o juzgar uno ajeno? |
| 6 | Criterios de calidad | Malo frente a bueno, como en el mapa (`tRC` t20 858,359), y los antipatrones (`CONV:L72`). Cierra el cuerpo del tema con «Puntos clave», como REST (`REST:L159`) | ¿Cómo distingo una versión buena de una pobre sin preguntarle al autor? |
| 7 | Anexo | Plantilla comentada del artefacto, con la pregunta que guía cada campo (`PRF:L63`) y una lista de verificación | ¿Qué pregunta guía cada campo de la plantilla? |

**Apertura y cierre para principiantes.** R2 §4 llama al capítulo para principiantes de REST «el modelo más cercano al pedido» (R2:L93) [E2]. Sus tres piezas se incorporan dentro de las secciones fijas, sin agregar secciones, porque la estructura «se respeta sin variaciones» (`CONV:L65`) [E2]: «Qué se aprende» y «Qué se necesita» abren la sección 1 y coinciden con el objetivo y los prerrequisitos de la ficha (§5.1); «Puntos clave» cierra la sección 6, que es la última del cuerpo, porque el Anexo es material de consulta. El lugar de «Puntos clave» es propuesta de esta comisión.

**Reglas de la plantilla.** El orden es fijo y ninguna sección se omite: si no aplica, se conserva y se explica, porque la estructura prevalece sobre la voz (`R-Narrative-Voice:L41`). La prosa es propia de cada tema, sin muletillas (L13, L30). Las secciones densas cierran con preguntas guía (`R-Dual-Audience:L14`). Mermaid en lugar de imágenes, salvo que no haya alternativa (L24). Cada término se define en su primer uso y entra al glosario común (L13).

## 5. Forma de cada tema en el temario

El temario (`ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, F11) no contiene los temas desarrollados: los presenta como fichas que la segunda instancia convierte en documentos con la plantilla de §4. Los núcleos N1 a N9 llenan estas fichas.

### 5.1 Ficha de unidad

| Campo | Qué lleva | Regla |
| --- | --- | --- |
| Id y título | `U-<NÚCLEO>.k` y un título con el concepto | IDs con prefijo (`R-Dual-Audience:L22`) |
| Foco | A, B, C o derivado, y escenarios E# | Ninguna unidad sin escenario ni contexto (`PRF:L33`) |
| Objetivo de aprendizaje | Qué va a poder **hacer** el novel, con un verbo observable y su artefacto | Criterio de esta comisión; la fuente externa quedó SIN VERIFICAR (§10) |
| Prerrequisitos | Unidades de este núcleo o de otros, por ID | Coherentes con el mapa §3 |
| Nivel | esencial, complementario u opcional | §5.4 |
| Evaluación | Qué entrega o qué demuestra el novel | §5.5 |

### 5.2 Ficha de tema

Cada tema `T-<NÚCLEO>.k.j` repite los campos de la unidad acotados al tema y suma cuatro:
- **contenidos:** por concepto, qué es, qué problema resuelve y qué no es, con fuente o con la marca de §6;
- **preguntas:** la identificadora de cada concepto y al menos dos guías de producción o evaluación (forma mínima, no umbral de calidad);
- **metodología:** actividades del novel, con B y con C cuando aplica (F5);
- **ejemplos:** `EJ-<NÚCLEO>.k`, con estado, ruta verificada con `ls` o descripción, y escenario.

### 5.3 Frontmatter del documento temático (segunda instancia)

El frontmatter de REST tiene `doc_id`, `doc_type`, `title`, `version`, `status`, `origin`, `confidence`, `owner`, `last_review`, `audience`, `prerequisites`, `sdk_validado` y `related` [E1: `awk 'NR<=16' REST`; `title` en L4, `sdk_validado` en L13]. ARQ tiene los mismos campos y además `traces` [E1: `awk 'NR<=16' ARQ`; `sdk_validado` en L13, `traces` en L14]. La lista de R2 §4 (R2:L90) omite `title` y `sdk_validado`; esta plantilla sigue al archivo y no a la ficha. Dual-Audience exige `title` y pide además `traces` (`R-Dual-Audience:L21`) [E2]. La plantilla usa esos campos y suma tres: `escenarios`, `nivel` y `ejemplos`. La suma es propuesta de esta comisión. `sdk_validado` es obligatorio en todo tema con ejemplos existentes: fija con qué SDK se obtuvo la salida, y lo revisa G2 (§7.3).

### 5.4 Nivel

Ningún temario de referencia declara nivel (R4 §6). El ancla disponible es el alcance del Plan [E2]:

| Nivel | Criterio | Ancla |
| --- | --- | --- |
| Esencial | Lo necesita el compromiso de 60 h, directamente o como prerrequisito: «relevamiento (incluida la geometría); catálogo v1; …; tramo con superficie; bacheo…». Son esenciales también las capacidades de base que el Plan exige y el texto del compromiso no nombra: C# sobre .NET 10 (R1 §3, ítem 1) y Git (R1 §3, ítem 11), con sus prerrequisitos | `P:indexes/01_PLAN-CUERPO.md:L178`; `P:indexes/00_MASTER-INDEX.md:L44`; C#: `P:indexes/01_PLAN-CUERPO.md:L229`; Git: `L341` |
| Complementario | Lo necesitan los Bloques 1 y 2, que completan la etapa base hasta las 136 h (perfil C: hasta las 140 h) | `P:indexes/01_PLAN-CUERPO.md:L179`, `L398-L402` («C: 97–132», «C: 133–140») |
| Opcional | Lo necesita el Bloque 3, desde las 137 h (perfil C: desde las 141 h), o no lo necesita el Plan ni como prerrequisito | `P:indexes/01_PLAN-CUERPO.md:L403` («C: 141»); techo de 200 h en `P:indexes/00_MASTER-INDEX.md:L45` |

Un fundamento que el Plan exige nunca va como opcional: si sin él no se puede hacer lo esencial, es esencial. Un tema que no se puede ubicar en esta tabla va con «nivel: sin fuente» y lo decide la integración. El nivel mide lo que el proyecto necesita, no la dificultad: un tema difícil y esencial se parte en más pasos.

### 5.5 Evaluación

La evaluación del aprendizaje se ancla a la definición de terminado del Plan, que fija cuándo una tarea está terminada: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …» (`P:indexes/02_PLAN-ANEXOS.md:L239`) [E2]. Esa línea no dice que los tutores evalúen con ella; si lo hacen es pregunta abierta (§12). Cada tema dice cuál de esos puntos ejercita. A eso se suma una prueba de identificación: dada la pregunta identificadora, el novel nombra el concepto y su vecino. Esa prueba es criterio de esta comisión, sin fuente externa abierta [C, funda una pregunta al piloto].

## 6. Marcas de evidencia

### 6.1 Las cuatro marcas

| Marca | Significa | Forma en el texto | Origen |
| --- | --- | --- | --- |
| **Existente** | Material o ejemplo que está en la base documental, con ruta verificada con `ls` | Ruta desde la raíz y, si es código o salida, el rótulo de su guía de origen: `[Compilado: …, l. x–y]` o `[Capturado: …]` | `REST:L144-L155` [E2] |
| **A CONSTRUIR** | No existe y lo produce la segunda instancia | Qué demuestra, escenario y núcleo responsable | Carta 010, regla 1; `00-Nucleos-Y-Cohesion.md` §5, riesgo 1 |
| **ILUSTRATIVO** | Ejemplo que no sale de una fuente ni de una ejecución y sirve para entender | «ILUSTRATIVO» y su motivo, sin ruta de archivo | `R-Markdown:L32`; `REST:L152` [E2] |
| **SIN VERIFICAR** | Afirmación que no se pudo comprobar | «SIN VERIFICAR» y qué faltó | `R-Evidences:L11` [E2] |

También se conserva el rótulo «criterio de esta comisión» para opinión o recomendación (`REST:L154`), que separa hecho de interpretación (`R-Evidences:L33`). El error que las marcas previenen lo nombra REST: «tomar un fragmento ilustrativo por código del ejemplo» (`REST:L157`) [E2]. LD usa marcas distintas por guía (R2 §4); el temario unifica en estas cuatro y cada núcleo traduce la de la guía que cita.

### 6.2 K12: ejemplos «obtenidos en la ejecución» en una corrida sin cómputo

`R-Markdown:L32` pide ejemplos «Reales, obtenidos en la ejecución; los ilustrativos se marcan como tales» [E2]. Esta corrida no ejecuta nada (`002:L116`) [E4]. La misma línea de la regla trae la salida: lo que no se ejecutó se marca. Resolución en tres partes:

1. **En el temario** sólo hay tres estados: existente, A CONSTRUIR o ILUSTRATIVO. Un ejemplo existente se cita con la ejecución que ya registró su guía de origen: la captura de REST (`REST:L151`) o la «Salida registrada» de ARQ (`ARQ:L164`). No se vuelve a ejecutar ni se afirma que corra hoy. Si la guía no registra salida, el ejemplo se cita como existente «sin salida registrada», y para la segunda instancia cuenta como A CONSTRUIR: no pasa G2 hasta que su salida se capture (punto 2).
2. **En la segunda instancia**, un ejemplo pasa de A CONSTRUIR (o de existente «sin salida registrada») a existente con salida sólo con su salida capturada y versionada, con SDK fijo en contenedor, como los laboratorios de LD (R2 §4, «Laboratorios»). Es la compuerta G2 (§7.3).
3. **Lo ILUSTRATIVO nunca se presenta como resultado.** No lleva ruta ni salida.

NI comparte K12. Esta resolución le fija la regla de marcas, y NI decide qué ejemplos del caso de estudio se construyen.

## 7. Metodología de producción y evaluación del material

### 7.1 Roles de F14

F14 pide editores, revisores, coordinadores y productores «que coordinen y gestionen los flujos de actividades y evaluación del material» (`001:L66`) [E2]. La correspondencia con la edición técnica sale de la página editorial de O'Reilly (https://app.oreilly.com/authors/editorial.csp, consultada 2026-12-06): el editor de desarrollo edita «focusing on organization, clarity, cohesion, concision, flow» y también tiene tareas de gestión: «Performing project management duties, including keeping your book schedule on track, coordinating tech reviews»; los revisores van «from relative novices to subject matter experts»; «The work of the copy editor is done a bit further down the line, during production», y «O’Reilly copy editors will smooth out voice and style»; la producción comprende «copy editing, art rendering, layout, proofreading, indexing, quality control, and printing», a cargo del «production editor». La página no dice quién indexa: sólo pone el índice dentro de la producción. La correspondencia es **propuesta de esta comisión**.

| Rol F14 | Equivalente editorial | Responsabilidad en el material |
| --- | --- | --- |
| Editor de material bibliográfico (V-EDM) | Editor de desarrollo, en su función de edición | Plantilla de §4, preguntas que identifican, nivel novel |
| Editor de libros (V-EDL) | Corrector de estilo (copy editor) | Estilo y voz únicos (`R-Markdown:L21`) |
| Revisor (V-REV) | Revisor técnico | Exactitud contra fuente o salida, por foco: V-NET (A), V-AGI (B), V-SDD (C), V-QA, V-GIS, V-WEB y V-UX |
| Revisor novel | Revisor que recién aprende (O'Reilly) | Responde sin ayuda las preguntas identificadoras; propuesta: un practicante |
| Coordinador (V-COO) | Editor de desarrollo, en su función de gestión del proyecto | Turnos, asignación de revisores y seguimiento de compuertas |
| Productor (V-PRO) | Editor de producción | Orden de producción, maquetación, enlaces, publicación e índice de la ia-db (`R-Indexing:L15`, `L26`) |

Así queda un solo responsable por tarea: V-EDL corrige estilo y voz; V-PRO maqueta, publica e indexa.

### 7.2 Flujo de actividades

```mermaid
flowchart TD
  P[Plan del tema: ficha de §5] --> B[Borrador con la plantilla de §4]
  B --> G1{G1 Forma}
  G1 -- falla --> B
  G1 --> E[Ejemplos: construir, ejecutar, capturar]
  E --> G2{G2 Evidencia}
  G2 -- falla --> E
  G2 --> T[Revisión técnica por foco]
  T --> G3{G3 Exactitud}
  G3 -- falla --> B
  G3 --> N[Lectura de un revisor novel]
  N --> G4{G4 Identificación}
  G4 -- falla --> B
  G4 --> D[Edición de desarrollo y de estilo]
  D --> G5{G5 Publicación}
  G5 -- falla --> D
  G5 --> PUB[Publicado e indexado]
  PUB -. hallazgos de lectores .-> B
```

### 7.3 Criterios de evaluación y compuertas

Cada compuerta lleva la prueba que pide el protocolo de la casa: qué material malo la pasaría. Si pasarla es fácil, la compuerta no sirve sola.

| Compuerta | Qué verifica | Qué material malo la pasaría | Por eso se combina con |
| --- | --- | --- | --- |
| G1 Forma | Las siete secciones, frontmatter, IDs, índice, mermaid válido, sin secciones vacías (`R-Markdown:L39`). Además, las tres condiciones de §3.2 sobre cada pregunta identificadora, como criterio verificable en el texto: (1) la pregunta no contiene el término que identifica; (2) el «qué no es» nombra al menos un concepto vecino que no la responde; (3) la respuesta produce un artefacto que nombra la pregunta siguiente | Una plantilla llena de frases vacías; una pregunta que cumple la letra de las tres condiciones pero que el novel no sabe responder | G3 y G4 |
| G2 Evidencia | Todo ejemplo existente con ruta y salida capturada, y `sdk_validado` en el frontmatter (§5.3); ningún A CONSTRUIR ni existente «sin salida registrada» en un tema publicado; ILUSTRATIVOS marcados; toda afirmación con ancla o con SIN VERIFICAR (`R-Evidences:L39`) | Un tema con anclas válidas que no sostienen lo que se afirma | G3 |
| G3 Exactitud | El revisor de foco contrasta cada definición con su fuente y cada ejemplo con su salida | Un tema exacto que el novel no entiende | G4 |
| G4 Identificación | Prueba con el concepto oculto: el revisor novel recibe sólo las preguntas identificadoras, sin el título, la respuesta ni el «qué no es», nombra el concepto de cada una y nombra un vecino que no la responde | Preguntas triviales que repiten el término, como «¿Qué es un repositorio?» seguida de «Un repositorio es…» (ILUSTRATIVO) | G1, que rechaza esa pregunta por la condición 1 de §3.2 antes de que llegue al novel |
| G5 Publicación | Estilo único, enlaces válidos, índice de la ia-db actualizado | Un tema bien escrito sin las compuertas anteriores | G1 a G4: G5 no corre sin ellas |

La vara de toda revisión son los cinco criterios del Profile: formativo, trazable, consistente, interconectado y verificable (`PRF:L69-L73`) [E2].

**Umbrales: A CONSTRUIR.** Ninguna fuente abierta da cifras para G4 (preguntas por concepto, aciertos del novel). Se miden en el piloto (§8.2) y se fijan con su medida y su rango.

### 7.4 Ciclo de revisión

La unidad de revisión es el tema completo, y quien escribe un tema no lo aprueba: lo revisa otra voz. Las dos reglas son **propuesta de esta comisión**, tomadas por analogía de dos convenciones que rigen la mesa y no la producción del material: «La unidad de aplicación es el documento» (Mesa-De-Expertos-A-Pedido §3.3) y «Quien diseña un parche no lo vota; quien lo aplica lo verifica» (§3.2, `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md:L280`). La falla en G3 o en G4 devuelve el tema al borrador, no al paso anterior, porque cambia el texto y no sólo el ejemplo. Después de publicar, los hallazgos de lectores entran como nuevo borrador, con `version` y `last_review` actualizados en el frontmatter.

## 8. Base del plan de la segunda instancia (Q7)

### 8.1 Qué se produce

Se producen, en este orden de dependencia: el marco de referencia, con E1–E7, C1–C5, actores y glosario (`PRF:L33`, `L45`); el mapa conceptual «estoy acá → qué aplico», con sus entradas por escenario, por contexto y por artefacto (`PRF:L46`), más la entrada por pregunta identificadora si la integración acepta la propuesta de §3.5; un documento por tema con la plantilla de §4 (`PRF:L47`; F16); la pieza de métodos y marcos, B frente a C (`PRF:L48`; F5); los ejemplos puntuales y de integración con salida capturada, y las pruebas de concepto que NI defina (F8, F10); y los anexos con el README y su ruta de lectura (`PRF:L49-L50`).

### 8.2 Orden y compuertas

1. **Marco y plantilla.** Sin el vocabulario común no hay temas consistentes (`PRF:L23`). Compuerta: G1 y G3 sobre el marco.
2. **Piloto.** Un tema esencial recorre el flujo completo de §7.2. Propuesta: un tema de N7 o de N1, porque abren el orden de estudio (`00-Nucleos-Y-Cohesion.md` §3). Lo elige la integración. Mide lo que §7.3 dejó A CONSTRUIR.
3. **Calibrar.** Se fijan los umbrales de G4 con la medida del piloto. Si la plantilla falla, se corrige antes de multiplicarla (Cadena §2, paso 4).
4. **Temas**, en el orden de estudio del mapa: N7 → N1 → N6 → N2, N3, N4 → N9 → N5 → N8 (`00-Nucleos-Y-Cohesion.md` §3). Los esenciales van antes que los complementarios dentro de cada núcleo. Compuertas G1 a G5 por tema.
5. **Integración.** Los ejemplos de integración y el caso de estudio de NI, sobre temas ya publicados.
6. **README y verificación global.** Se revisa la guía completa contra el mapa en busca de huecos, solapamientos y contradicciones (`PRF:L73`).

**Condición previa:** la segunda instancia ejecuta ejemplos, y eso requiere el cómputo que esta corrida no tiene (`002:L116`).

## 9. K18 y las demás filas K

| Id | Resolución |
| --- | --- |
| K11 | Resuelta: pregunta identificadora en la Definición (sección 2 de la plantilla); preguntas guía en la sección 5; la entrada por pregunta en el mapa conceptual queda como propuesta (§3.5) [E2, E4] |
| K12 | Resuelta en la regla: tres estados, lo existente con su ejecución registrada y G2 en la segunda instancia (§6.2); NI decide qué se construye |
| K13 | Resuelta: se copia el patrón, no el contenido (§3.5); N9 la aplica a `Temario-Manejo-Mapas` |
| K18 | Resuelta para el temario; elevada a la integración como observación (abajo) |

**K18: referencias rotas.** Verificadas el 2026-12-06:

| Dónde | Referencia | Existe | Ruta real | Prueba |
| --- | --- | --- | --- | --- |
| `001:L103`; `PRF:L17`; `RS:L15-L23` | `/IA/IA.Prompts/PromptFramework/…` | No | `IA/PROMPTs/IA.Prompts/PromptFramework/…` | [E1] `ls`: la primera «No existe», la segunda sí |
| `CT/INPUTs/Temario-Integral-Temas.md:L4`, `L6`, `L8`, `L10` | `INPUTs/Web-API-Authentificacion.md`, `Manejo-Mapas.md`, `Stack-Dot-NET.md`, `SDD-En-Dot.ENT.md` | No | Los mismos con prefijo `Temario-`, y `Temario-SDD-En-Dot.NET.md` | [E1] `grep -n` sobre el archivo y `ls INPUTs` |
| `CT/INPUTs/TMP/Base-Documental-Y-Ejemplos-Existente.md:L3`, `L5` | `/LAB/Lab-Documentos.Documentacion/…`, `/LAB/Lab-E2E.WebBlazor.Documentacion/…` | No | Con una carpeta más (`LAB/Lab-Documentos/Lab-Documentos.Documentacion/…`, ídem E2E) | [E1] `ls -d` |

**Resolución.** Las fuentes no se corrigen: el tool-prompt e `INPUTs/` son del PO, y el Profile y el RuleSet son fuentes (`002:L114-L115`) [E4]. El temario cita siempre la ruta real. La tabla sube a la integración, para que el dictamen la presente como observación a quien pidió.

**Ancla corregida.** El mapa cita REST en `L45-L47`; «Qué se aprende» está en L47 y «Qué se necesita» en L49 [E1: `grep -n`].

## 10. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `001:L38`, `L40`, `L66`, `L74`, `L103`; `002` §1 a §5; `00-Nucleos-Y-Cohesion.md` §0 a §5 | F7, F8, F14, F17, F20; objetivo, Q3, Q7, restricciones; voces, marco, orden y filas K |
| R5 §1, §2, §5, §7 (teselas en `EX/evidencia/local/`, `ls`) | Transcripción y patrón del mapa; tensiones |
| `PRF:L23-L73`; `RS:L13-L23` | Marco, piezas, estructura temática, criterios; rutas rotas |
| `R-Markdown`, `R-Dual-Audience`, `R-Narrative-Voice`, `R-Evidences`, en las líneas citadas | Forma, marcas, voz, verificación |
| `CONV:L63-L75`; `REST:L1-L15`, `L47`, `L49`, `L144-L159`; `ARQ:L1-L16`, `L64`, `L164`, `L166-L168`; R2:L90, L93 | Documento temático de LD, frontmatter, capítulo para principiantes, rótulos, pregunta con respuesta primero. `Guides/RestAPI/` sin versionar (`git status`, K17) |
| `S:indexes/03_DOMINIO.md:L51-L58`; `P:indexes/00_MASTER-INDEX.md:L44-L45`; `P:indexes/01_PLAN-CUERPO.md:L178-L179`, `L229`, `L341`, `L398-L403`; R1 §3, ítems 1 y 11; `P:indexes/02_PLAN-ANEXOS.md:L205`, `L239` | Ejemplo del tramo, niveles, escenario E1, definición de terminado |
| `Knowledge-Mesa-De-Expertos-A-Pedido` 3.3; `Knowledge-Cadena-De-Consecuencias` 2.0 (@ 4947314) | Forma de la comisión y elección entre opciones |
| https://app.oreilly.com/authors/editorial.csp (consultada 2026-12-06) | Roles editoriales; gestión del proyecto a cargo del editor de desarrollo; revisores de novel a especialista; índice dentro de la producción. Reabierta por el aplicador el 2026-12-06. Página abierta, oficial para su propio proceso |
| Anderson y Krathwohl (eds.) (2001), *A Taxonomy for Learning, Teaching, and Assessing* | Verbos observables. **SIN VERIFICAR**: sólo resultados de búsqueda (Iowa State dio 404) |
| Dunlosky et al. (2013), *Psychological Science in the Public Interest*, DOI 10.1177/1529100612453266 | Interrogación elaborativa. **SIN VERIFICAR** (APS 403, PubMed pidió cookies); no sostiene ninguna decisión |

Investigación propia: cuatro búsquedas web y cinco intentos de apertura, uno logrado. Diátaxis se buscó y no se usa: el Profile ya fija otra forma, que es decisión cerrada.

## 11. Lo que revisé y está bien

1. La forma del Profile y la de LD coinciden: CONV declara que la estructura «La fija el Profile `Study-Guide-Documentation` y se respeta sin variaciones» (`CONV:L65`), y sólo le suma el resumen ejecutivo de Dual-Audience y los antipatrones. La plantilla de §4 no inventa secciones.
2. El patrón de pregunta y respuesta del mapa ya existe en una guía .NET de la base (`ARQ:L64`, `L166-L168`), así que F7 tiene un modelo en el dominio técnico y no sólo en Scrum.
3. Las seis teselas que cita R5 están en `EX/evidencia/local/`, y las rutas de K18 se comportan como dice la tabla (`ls`, `grep`).

## 12. Preguntas abiertas

Preguntas que la refutación dejó y que no fundan una corrección [C]:

1. **¿Los tutores evalúan con la definición de terminado?** `P:indexes/02_PLAN-ANEXOS.md:L239` define cuándo una tarea está terminada, no con qué evalúan los tutores (H-N10.11). Si la evaluación de los tutores usa otro criterio, la evaluación de §5.5 se ancla a él. Para la integración o para quien pidió.
2. **¿Qué quiso decir quien pidió con «integrativa»?** §3.6 declara una lectura de esta comisión (H-N10.10). Si quien pidió quiso otra cosa, la integración lo eleva en el dictamen.

## 13. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N10 | Comisión: documento inicial |
| 1.1 | 2026-12-06 | aplicador N10 | Aplicación de la refutación (`10-Metodo-Preguntas-Forma-Y-Produccion.refutacion.md`): H-N10.1, caso conducido único (§3.3, §3.5, §4); H-N10.2, condiciones de §3.2 en G1 y G4 con el concepto oculto (§3.2, §7.3); H-N10.3, «esencial» anclado también a R1 §3 y cortes del perfil C (§5.4); H-N10.4, tránsito del existente «sin salida registrada» (§6.2, §7.3); H-N10.5, mapa conceptual con las tres entradas del Profile y la cuarta como propuesta (§3.5, §8.1, §9); H-N10.6, `title` y `sdk_validado` en el frontmatter (§5.3, §7.3); H-N10.7, código de tramo sintético (§3.4); H-N10.8, apertura y cierre del capítulo para principiantes (§4); H-N10.9, deslinde de V-EDL y V-PRO (§2, §7.1), en parte; H-N10.10, lectura de «integrativa» (§3.6, §12); H-N10.11, anclas rebajadas a propuesta y afirmación sin ancla retirada (§5.5, §7.4, §12); H-N10.12, rama de falla de G5 y numeración 1 a 7 (§4, §7.2) |

Sigue: integración (WF3) · presidencia
