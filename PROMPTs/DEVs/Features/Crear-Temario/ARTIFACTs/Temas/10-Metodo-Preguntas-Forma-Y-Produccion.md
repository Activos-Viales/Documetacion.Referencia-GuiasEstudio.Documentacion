# Método didáctico de preguntas, forma y producción

**Foco del temario:** transversal. Fija la forma común de los focos A, B y C y de los temas derivados; no enseña tecnología.

Versión 1.0 · Fecha 2026-12-06 · Origen: núcleo N10 (`CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`, versión 1.1), expediente `EX/` (0001-Temario-Activo-Viales). Lector: autores de la segunda instancia, docentes y estudiantes avanzados. Siglas: §8.1. Anclas: [E1] comando con salida, [E2] cita con archivo y línea, [E3] contraejemplo, [E4] regla del folio 002, [C] conjetura.

## Índice

1. Propósito, alcance y lugar · 2. Mapa conceptual y cadena de preguntas · 3. Unidades y temas (3.1 método de preguntas · 3.2 plantilla · 3.3 ficha de unidad · 3.4 ficha de tema · 3.5 frontmatter · 3.6 marcas · 3.7 producción y evaluación) · 4. Ejemplos · 5. Evaluación y nivel · 6. Relación con otros temas · 7. Insumos para la segunda instancia · 8. Fuentes

## 1. Propósito, alcance y lugar en el temario

N10 no enseña tecnología: fija cómo se enseña y cómo se produce lo que se enseña, para N1 a N9, el núcleo de integración NI y la segunda instancia. Es la raíz de la forma, sin dependencias de entrada ni unidades (`CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §3) [E2].

Qué toma N10 del pedido: **F7**, el método de preguntas y respuestas que «deben servir para identificar el concepto», con el mapa-simple como «mejor ejemplo» (`001:L38` [E2]; `002:L38`); **F17**, secciones jerárquicas, definiciones, explicaciones, ejemplos, mermaid, autocontenido, no delta, con índice (`001:L74`; `002:L48` [E4]); **F20**, el Profile Study-Guide y su RuleSet, decisión cerrada (`001:L103`; `002:L51`, `L120` [E4]); **Q3**, cómo se enseña cada concepto y cómo se produce y evalúa el material (`002:L94-L95`); **Q7**, qué queda para la segunda instancia y con qué plan (`002:L99`).

**Fuera de alcance:** los contenidos de cada tema (N1 a N9), el caso de estudio (NI), redactar material y construir ejemplos (`002:L124`) [E4], y los métodos de desarrollo de Q3 (N7 y N8).

**Lugar en el temario.** Foco transversal: A en N1 (con N2 y N3 como capas), B en N7, C en N8; los derivados de F6 son N4, N5 y N9, y N6 concreta el «etc.» (F5). N10 es la forma común. **Prerrequisitos:** ninguno; los demás temas dependen de él. **Escenarios y contextos:** se aplica a todos; la plantilla obliga a cada tema a tratar E1 a E7 y los contextos C1 a C5, y en C1 muestra B frente a C sobre la misma arquitectura. **Lector:** el practicante de la Tecnicatura, en un organismo sin personal en .NET ni PostgreSQL (R1 §2); la forma se juzga por lo que le cuesta. **Actores:** roles de F14 y revisor novel (§3.7).

## 2. Mapa conceptual y cadena de preguntas

N10 reúne tres piezas en cadena: el **método** (cómo se pregunta y responde, §3.1), la **forma** (plantilla, fichas, frontmatter, nivel, evaluación y marcas, §3.2 a §3.6) y la **producción** (roles, flujo y compuertas, §3.7).

Cadena de preguntas, cada respuesta con el artefacto que la siguiente necesita: (1) ¿cómo logra un concepto que el novel lo identifique y no lo confunda con su vecino? Con una pregunta que nombra una necesidad y un «qué no es» → el patrón de preguntas (§3.1); (2) ¿dónde va cada tipo de pregunta? → la plantilla de siete secciones (§3.2); (3) ¿cómo se ve un tema en el temario? → las fichas (§3.3, §3.4); (4) ¿cómo se distingue lo comprobado de lo supuesto? → cuatro marcas de evidencia (§3.6); (5) ¿quién produce y quién aprueba? → roles de F14 y cinco compuertas (§3.7); (6) ¿en qué orden se produce la segunda instancia? → el plan de §7.

## 3. Unidades y temas

N10 **no tiene unidades `U-N10.k`**: no enseña contenido técnico, sino la forma de enseñar y producir los demás. Lo que sigue son sus componentes, cada uno con qué es, qué problema resuelve, qué no es y su ancla.

### 3.1 El método integrativo de preguntas y respuestas

#### 3.1.1 El patrón abstraído del mapa-simple

El mapa desciende «desde una necesidad del negocio hasta las tareas que implementa el equipo» (`tRC` t01 135,48, transcripto en R5 §1.1). Cada paso repite la secuencia que R5 abstrae: «pregunta y concepto, definición o negación, ejemplo, artefacto, flecha al siguiente» (R5 §2) [E2].

| Elemento | Qué hace en el mapa | Ejemplo literal |
| --- | --- | --- |
| Pregunta que identifica | Nombra la necesidad a la que el concepto responde | «¿Qué valor concreto queremos entregar al finalizar este Sprint?» (`tRC` t20 729,207) |
| Respuesta breve | Define en una frase | «Ese objetivo guía todo el Sprint.» |
| Qué no es | Lo separa del concepto vecino | «No es una lista de tareas.» «Es un resultado.» (`tRC` t20 978,309) |
| Caso único conducido | El mismo ejemplo atraviesa todos los pasos | reclamos municipales, pasos 1 a 10 |
| Malo frente a bueno | Muestra el criterio de calidad | «Malo: Login, API, Base de datos»; «Bueno: El ciudadano podrá registrar un reclamo desde la aplicación.» (`tRC` t20 858,359) |
| Artefacto | Lo que sale del paso | caja del diagrama (R5 §1.3) |
| Flecha | Lo que el paso entrega al siguiente | «Luego cada historia se transforma en tareas» (`tRC` t00 562,882) |

#### 3.1.2 Cómo una pregunta identifica un concepto

Una pregunta identifica un concepto cuando el concepto es la única respuesta correcta dentro del recorrido. «¿Qué valor concreto queremos entregar al finalizar este Sprint?» no se responde con «el Sprint Backlog»: el mapa separa los dos con el par «¿Qué queremos lograr?» y «¿Qué trabajo haremos?» (`tRC` t21 0,203 y 326,205). Por eso la pregunta y el «qué no es» van juntos: la negación descarta al vecino que el novel confundiría.

Tres condiciones de una pregunta identificadora, criterio de N10 derivado del mapa y de F7, sujeto a refutación:

1. **Nombra una necesidad, no el término.** «¿Qué es un repositorio?» no identifica nada (ILUSTRATIVO).
2. **Discrimina.** Existe al menos un concepto vecino que no la responde, y el tema lo nombra en «qué no es».
3. **Encadena.** La respuesta produce un artefacto que la pregunta siguiente necesita: es la flecha del mapa.

G1 las verifica en el texto y G4 las pone a prueba con el concepto oculto (§3.7.3). La guía de arquitectura de LD ya usa la misma forma. Allí cada decisión va «formulada como pregunta —con la respuesta primero, en negrita, su porqué y, cuando la pregunta admite más de una manera de resolverla, ejemplos que cumplen (✅) y que no cumplen (❌)», con una pregunta de cierre sobre cuándo no aplica (`ARQ:L64`) [E2]. El título «### 1.3 ¿Por qué una referencia es una flecha con dirección?» va seguido de «**Respuesta: porque el compilador deja usar los tipos del proyecto referenciado, y nunca al revés.**» (`ARQ:L166-L168`) [E2]. Es el patrón del mapa aplicado a .NET, dentro de la base documental que el pedido nombra (F4).

#### 3.1.3 El mapa como caso que funciona

Antes de diseñar se toma el caso que funciona, con su tabla diferencial (Mesa-De-Expertos-A-Pedido §3.3, «Caso que funciona antes que diseño»).

| Eje | Mapa-simple | Temario de activos viales | ¿Cambia? |
| --- | --- | --- | --- |
| Secuencia por concepto | pregunta, respuesta, negación, ejemplo, artefacto, flecha (R5 §2) | la misma | No |
| Caso conducido | reclamos municipales (`tRC` t01 647,117), uno solo para todos los pasos | activos viales (F1), uno solo para toda la guía: E1 → E2 (§3.1.5) | **Sí** el dominio; **no** la unicidad |
| Escenarios | uno (R5 §5) | E1 a E7 (`00-Nucleos-Y-Cohesion.md` §1.1) | **Sí**: el Profile pide aplicación por escenario (`PRF:L59`) |
| Formato | imagen BMP | Markdown con mermaid (`R-Dual-Audience:L24`) | **Sí**: el mapa se cita como fuente y no se reproduce |

Se iguala la secuencia; el resto se adapta con ancla.

#### 3.1.4 Ejemplo trabajado: el tramo

ILUSTRATIVO. Muestra la secuencia sobre un concepto del dominio vial; no sale de material existente ni es contenido del temario (el contenido de «tramo» lo fijan N2 y N9).

- **Pregunta que identifica:** «¿Sobre qué unidad se ubica y se mide todo lo que hay en una ruta?»
- **Respuesta:** un tramo es un segmento de ruta entre dos progresivas, un par origen–destino, la «unidad central» del dominio (`S:indexes/03_DOMINIO.md:L56`) [E2].
- **Qué no es:** no es la ruta, un código de 6 caracteres con PK inicial y final (L52); tampoco la zona, que agrupa rutas y recibe presupuesto (L51) [E2].
- **Caso:** E1, «alta, modificación y consulta de un tramo con superficie», que el Plan pide demostrar desde otra computadora (`P:indexes/02_PLAN-ANEXOS.md:L205`) [E2].
- **Malo frente a bueno** (ILUSTRATIVO): malo, «Tramo 1, ruta 5»; bueno, «`RN99990020`, ruta `RN9999`, con progresivas de origen y de destino». El código es sintético: respeta el formato de `S:indexes/03_DOMINIO.md` y no copia ningún valor de SigmaVial. Ruta de «6 caracteres (2 prefijo + 4 número)» (L52), prefijo `RN` (L53), tramo de «Ruta + 4 dígitos de orden, 10 caracteres», con «saltos de 10» (L57) [E2]. `RN9999` no aparece en la ia-db [E1: `grep -rn RN9999` da 0 líneas], pero esa ia-db no lista las 21 rutas [E1: `grep -rnoE 'R[NHI][0-9]{4}'` halla cuatro códigos]: que no coincida con una ruta real queda SIN VERIFICAR. Que el bueno sea mejor es criterio de N10.
- **Artefacto:** la fila del tramo con su superficie, entrada de E2 (el alta de un bacheo).
- **Flecha:** «¿Qué cuelga de un tramo?» lleva al activo vial (`S:indexes/03_DOMINIO.md:L256-L264`).

#### 3.1.5 Dónde va la pregunta y qué dominio usa el ejemplo

**Dónde va la pregunta.** En el mapa la pregunta encabeza e identifica (R5 §2); en el Profile es la cuarta sección y sirve «para producir o evaluar el artefacto tratado» (`PRF:L61`) [E2]. Reordenar el Profile rompe «el mismo patrón» (`PRF:L56`), decisión cerrada (`002:L120`) [E4]; usar sólo preguntas de cierre rompe F7 (`002:L38`) [E4]. Se toman **dos tipos de pregunta**: la **identificadora** abre cada concepto en la sección 2 de la plantilla (Definición); las **guías** van en la sección 5 y sirven para producir o evaluar. El mapa conceptual conserva las tres entradas del Profile, «por escenario, por contexto y por artefacto» (`PRF:L46`) [E2]; una cuarta entrada por pregunta identificadora es **propuesta de N10**. CONV pide que la Definición diga «qué problema resuelve» (`CONV:L68`) [E2]: la pregunta identificadora es esa forma. Se revisa si el piloto (§7.2) muestra que el lector no distingue los dos tipos.

**Dominio y caso conducido.** Los modelos usan reclamos municipales (R5 §5; R4 §4, punto 5); el Profile pide «casos reales del dominio» (`PRF:L60`) [E2] y el objetivo es un temario de activos viales (`002:L74`) [E4]: se copia el patrón y no el contenido (`CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §5, riesgo 5). En el mapa el mismo ejemplo atraviesa todos los pasos, y Dual-Audience pide narrar «de punta a punta con un caso concreto» (`R-Dual-Audience:L12`) [E2]. La guía tiene **un solo caso**, anclado en la idea `Relevamiento-Tramos-Viales-V1`, que el pedido destina a «ejemplos puntuales y de integración demostrativa» (`001:L40`) [E2], conducido por E1 → E2: el alta del tramo con superficie entrega la fila que usa el alta del bacheo (§3.1.4). E3 a E7 son variaciones del mismo caso y cada tema toma su paso. NI fija el detalle del caso; N10 fija que es uno solo. Los datos son «realistas pero sintéticos» (`R-Dual-Audience:L12`) [E2], nunca transcritos de SigmaVial.


#### 3.1.6 Qué integra el método

El pedido llama al método «metologia integrativa» sin decir qué integra (`001:L38`) [E2]. La lectura de N10, anclada en esa línea y en F5, se sostiene en el temario (`001:L38`; `001:L31-L34`) [E2]. Integra:

1. **Los conceptos entre sí:** cada respuesta produce el artefacto que la pregunta siguiente necesita, también de un tema a otro (la flecha del mapa; condición 3 de §3.1.2).
2. **Los temas en un caso:** todos recorren el mismo caso conducido, E1 → E2 (§3.1.5).
3. **Los focos B y C:** la aplicación por escenario muestra, en C1, la diferencia entre desarrollo tradicional y SDD sobre la misma arquitectura (F5).

```mermaid
flowchart LR
  P1[Pregunta del tema k] --> A1[Artefacto]
  A1 --> P2[Pregunta del tema k+1]
  P2 --> A2[Artefacto]
  C[Caso conducido E1 → E2] -.-> A1
  C -.-> A2
  C1{C1: B o C} -.-> A1
```

### 3.2 Plantilla del tema

Combina las seis secciones del Profile (`PRF:L54-L63`) con el resumen ejecutivo de Dual-Audience (`R-Dual-Audience:L11`) y el patrón de preguntas. CONV ya hizo esa combinación en siete secciones numeradas (`CONV:L63-L75`) [E2], y la plantilla la sigue: la sección *n* es la *n* de CONV y, de la 2 a la 7, la *n − 1* del Profile. Cada tema es un documento con frontmatter YAML (§3.5).

| # | Sección | Qué lleva | Pregunta guía que la completa |
| --- | --- | --- | --- |
| 1 | Resumen ejecutivo | Qué es, para qué sirve, a quién le sirve; en prosa, de tres a seis frases (`R-Dual-Audience:L11`; `CONV:L67`). Abre con «Qué se aprende» y «Qué se necesita», como el capítulo para principiantes de REST (`REST:L47`, `L49`) | ¿Qué podrá hacer el lector al terminar que antes no podía? |
| 2 | Definición | Por concepto: **pregunta identificadora** como título o primera línea, respuesta en una frase, qué problema resuelve, **qué no es** y con qué se confunde, y el ancla de la definición | ¿Qué necesidad nombra la pregunta, y qué concepto vecino no la responde? |
| 3 | Aplicación por escenario | Tabla de E1 a E7 que el tema toca, con lo que aporta en cada uno y lo que cambia por contexto C1 a C5; la fila que no aplica se conserva y se explica (`CONV:L75`). En C1, la diferencia entre B y C cuando la hay | ¿En qué escenario lo necesito, y qué cambia si trabajo con B o con C? |
| 4 | Ejemplos concretos | El paso del caso conducido (§3.1.5) que el tema toca: existentes con ruta y rótulo de procedencia, A CONSTRUIR con lo que demuestran, ILUSTRATIVOS marcados (§3.6); para cada uno, qué demuestra, precondiciones y resultado esperado (`R-Dual-Audience:L15`) | ¿Qué artefacto sale de este paso, y qué paso siguiente lo usa? |
| 5 | Preguntas guía | Las de producción y evaluación del artefacto (`PRF:L61`), más la de cierre: «¿cuándo no aplica?» (`ARQ:L64`) | ¿Qué tengo que poder responder para producir este artefacto o juzgar uno ajeno? |
| 6 | Criterios de calidad | Malo frente a bueno, como en el mapa (`tRC` t20 858,359), y antipatrones (`CONV:L72`). Cierra el cuerpo con «Puntos clave», como REST (`REST:L159`) | ¿Cómo distingo una versión buena de una pobre sin preguntarle al autor? |
| 7 | Anexo | Plantilla comentada del artefacto, con la pregunta que guía cada campo (`PRF:L63`), y lista de verificación | ¿Qué pregunta guía cada campo de la plantilla? |

**Apertura y cierre para principiantes.** R2 §4 llama al capítulo para principiantes de REST «el modelo más cercano al pedido» (R2:L93) [E2]. Sus piezas entran en las secciones fijas, sin agregar secciones, porque la estructura «se respeta sin variaciones» (`CONV:L65`) [E2]: «Qué se aprende» y «Qué se necesita» abren la sección 1 (coinciden con objetivo y prerrequisitos de §3.3); «Puntos clave» cierra la sección 6, que es la última del cuerpo, porque el Anexo es material de consulta (lugar propuesto por N10).

**Reglas.** Orden fijo, ninguna sección se omite: si no aplica, se conserva y se explica, porque la estructura prevalece sobre la voz (`R-Narrative-Voice:L41`). Prosa propia de cada tema, sin muletillas (L13, L30); secciones densas cerradas con preguntas guía (`R-Dual-Audience:L14`); mermaid en lugar de imágenes, salvo que no haya alternativa (L24); cada término se define en su primer uso y entra al glosario común (L13).

### 3.3 Ficha de unidad

Las fichas del temario las convierte la segunda instancia en documentos con la plantilla de §3.2.

| Campo | Qué lleva | Regla |
| --- | --- | --- |
| Id y título | `U-<NÚCLEO>.k` y un título con el concepto | IDs con prefijo (`R-Dual-Audience:L22`) |
| Foco | A, B, C o derivado, y escenarios E# | Ninguna unidad sin escenario ni contexto (`PRF:L33`) |
| Objetivo de aprendizaje | Qué va a poder **hacer** el novel, con verbo observable y su artefacto | Criterio de N10; la fuente externa quedó SIN VERIFICAR (§8.2) |
| Prerrequisitos | Unidades de este núcleo o de otros, por ID | Coherentes con el mapa de dependencias |
| Nivel | esencial, complementario u opcional | §5.1 |
| Evaluación | Qué entrega o demuestra el novel | §5.2 |

### 3.4 Ficha de tema

Cada tema `T-<NÚCLEO>.k.j` repite los campos de la unidad acotados al tema y suma cuatro: **contenidos** (por concepto, qué es, qué problema resuelve y qué no es, con fuente o con la marca de §3.6); **preguntas** (la identificadora de cada concepto y al menos dos guías de producción o evaluación: forma mínima, no umbral de calidad); **metodología** (actividades del novel, con B y con C cuando aplica, F5); **ejemplos** (`EJ-<NÚCLEO>.k`, con estado, ruta verificada con `ls` o descripción, y escenario).

### 3.5 Frontmatter del documento temático

El frontmatter de REST tiene `doc_id`, `doc_type`, `title`, `version`, `status`, `origin`, `confidence`, `owner`, `last_review`, `audience`, `prerequisites`, `sdk_validado` y `related`; ARQ suma `traces` [E1: `awk 'NR<=16'` sobre cada archivo; `title` en L4, `sdk_validado` en L13, `traces` en L14 de ARQ]. La lista de R2 §4 (R2:L90) omite `title` y `sdk_validado`; la plantilla sigue al archivo y no a la ficha. Dual-Audience exige `title` y pide `traces` (`R-Dual-Audience:L21`) [E2]. La plantilla usa esos campos y suma `escenarios`, `nivel` y `ejemplos` (propuesta de N10). `sdk_validado` es obligatorio en todo tema con ejemplos existentes: fija con qué SDK se obtuvo la salida, y lo revisa G2 (§3.7.3).

### 3.6 Marcas de evidencia

#### 3.6.1 Las cuatro marcas

| Marca | Significa | Forma en el texto | Origen |
| --- | --- | --- | --- |
| **Existente** | Material o ejemplo de la base documental, con ruta verificada con `ls` | Ruta desde la raíz y, si es código o salida, el rótulo de su guía: `[Compilado: …, l. x–y]` o `[Capturado: …]` | `REST:L144-L155` [E2] |
| **A CONSTRUIR** | No existe; lo produce la segunda instancia | Qué demuestra, escenario y núcleo responsable | `EX/evidencia/010-carta-comision-constructora.md`, regla 1; `00-Nucleos-Y-Cohesion.md` §5, riesgo 1 |
| **ILUSTRATIVO** | No sale de una fuente ni de una ejecución; sirve para entender | «ILUSTRATIVO» y su motivo, sin ruta | `R-Markdown:L32`; `REST:L152` [E2] |
| **SIN VERIFICAR** | Afirmación que no se pudo comprobar | «SIN VERIFICAR» y qué faltó | `R-Evidences:L11` [E2] |

Se conserva el rótulo «criterio de N10» (en un tema, «criterio del autor») para opinión o recomendación (`REST:L154`), que separa hecho de interpretación (`R-Evidences:L33`). El error que las marcas previenen lo nombra REST: «tomar un fragmento ilustrativo por código del ejemplo» (`REST:L157`) [E2]. LD usa marcas distintas por guía (R2 §4); el temario unifica en estas cuatro y cada núcleo traduce la de la guía que cita.

#### 3.6.2 Ejemplos «obtenidos en la ejecución» sin cómputo

`R-Markdown:L32` pide ejemplos «Reales, obtenidos en la ejecución; los ilustrativos se marcan como tales» [E2]. La corrida que produjo el temario no ejecuta nada (`002:L116`) [E4]; la misma línea trae la salida: lo que no se ejecutó se marca. Resolución:

1. **En el temario** hay tres estados: existente, A CONSTRUIR o ILUSTRATIVO. Un existente se cita con la ejecución que ya registró su guía (la captura de REST, `REST:L151`; la «Salida registrada» de ARQ, `ARQ:L164`); no se vuelve a ejecutar ni se afirma que corra hoy. Sin salida registrada, se cita como existente «sin salida registrada» y cuenta como A CONSTRUIR: no pasa G2 hasta capturarla.
2. **En la segunda instancia**, un ejemplo pasa de A CONSTRUIR (o de existente «sin salida registrada») a existente con salida sólo con su salida capturada y versionada, con SDK fijo en contenedor, como los laboratorios de LD (R2 §4, «Laboratorios»): compuerta G2.
3. **Lo ILUSTRATIVO nunca se presenta como resultado:** no lleva ruta ni salida. NI comparte esta regla y decide qué ejemplos del caso se construyen.


### 3.7 Metodología de producción y evaluación del material

#### 3.7.1 Roles de F14

F14 pide editores, revisores, coordinadores y productores «que coordinen y gestionen los flujos de actividades y evaluación del material» (`001:L66`) [E2]. La correspondencia con la edición técnica sale de la página editorial de O'Reilly (https://app.oreilly.com/authors/editorial.csp, consultada 2026-12-06): el editor de desarrollo edita «focusing on organization, clarity, cohesion, concision, flow» y también tiene tareas de gestión: «Performing project management duties, including keeping your book schedule on track, coordinating tech reviews»; los revisores van «from relative novices to subject matter experts»; «The work of the copy editor is done a bit further down the line, during production», y «O’Reilly copy editors will smooth out voice and style»; la producción comprende «copy editing, art rendering, layout, proofreading, indexing, quality control, and printing», a cargo del «production editor». La página no dice quién indexa: sólo pone el índice dentro de la producción. La correspondencia es **propuesta de N10**.

| Rol F14 | Equivalente editorial | Responsabilidad en el material |
| --- | --- | --- |
| Editor de material bibliográfico (V-EDM) | Editor de desarrollo (edición) | Plantilla de §3.2, preguntas que identifican, nivel novel |
| Editor de libros (V-EDL) | Corrector de estilo | Estilo y voz únicos (`R-Markdown:L21`) |
| Revisor (V-REV) | Revisor técnico | Exactitud contra fuente o salida, por foco: V-NET (A), V-AGI (B), V-SDD (C), V-QA, V-GIS, V-WEB, V-UX y V-OPS (devops; revisa N6) |
| Especialista en contenidos académicos (V-ACA) | — | Nivel novel anclado al Plan; objetivos con verbo observable |
| Revisor novel | Revisor que recién aprende | Responde sin ayuda las preguntas identificadoras; propuesta: un practicante |
| Coordinador (V-COO) | Editor de desarrollo (gestión) | Turnos, asignación de revisores, seguimiento de compuertas |
| Productor (V-PRO) | Editor de producción | Orden de producción, maquetación, enlaces, publicación e índice de la ia-db (`R-Indexing:L15`, `L26`) |

Un responsable por tarea: V-EDL corrige estilo y voz; V-PRO maqueta, publica e indexa.

#### 3.7.2 Flujo de actividades

```mermaid
flowchart TD
  P[Plan del tema: fichas de §3.3 y §3.4] --> B[Borrador con la plantilla de §3.2]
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

#### 3.7.3 Criterios de evaluación y compuertas

Cada compuerta dice qué material malo la pasaría; si es fácil, no sirve sola.

| Compuerta | Qué verifica | Material malo que la pasaría | Se combina con |
| --- | --- | --- | --- |
| G1 Forma | Siete secciones, frontmatter, IDs, índice, mermaid válido, sin secciones vacías (`R-Markdown:L39`); y las tres condiciones de §3.1.2 en cada pregunta identificadora: (1) no contiene el término que identifica; (2) el «qué no es» nombra un vecino que no la responde; (3) la respuesta produce un artefacto que nombra la pregunta siguiente | Plantilla de frases vacías; pregunta que cumple la letra pero el novel no sabe responder | G3 y G4 |
| G2 Evidencia | Todo existente con ruta, salida capturada y `sdk_validado` (§3.5); ningún A CONSTRUIR ni existente «sin salida registrada» en un tema publicado; ILUSTRATIVOS marcados; toda afirmación con ancla o SIN VERIFICAR (`R-Evidences:L39`) | Anclas válidas que no sostienen lo afirmado | G3 |
| G3 Exactitud | El revisor de foco contrasta definiciones con su fuente y ejemplos con su salida | Un tema exacto que el novel no entiende | G4 |
| G4 Identificación | Concepto oculto: el novel recibe sólo las preguntas identificadoras, sin título, respuesta ni «qué no es», nombra el concepto y un vecino que no la responde | Preguntas triviales que repiten el término: «¿Qué es un repositorio?» seguida de «Un repositorio es…» (ILUSTRATIVO) | G1, que la rechaza por la condición 1 |
| G5 Publicación | Estilo único, enlaces válidos, índice de la ia-db actualizado | Un tema bien escrito sin las compuertas anteriores | G1 a G4: no corre sin ellas |

Vara de toda revisión: los cinco criterios del Profile (formativo, trazable, consistente, interconectado, verificable) (`PRF:L69-L73`) [E2]. **Umbrales: A CONSTRUIR.** Ninguna fuente abierta da cifras para G4 (preguntas por concepto, aciertos del novel); se miden en el piloto (§7.2) y se fijan con su medida y su rango.

#### 3.7.4 Ciclo de revisión

La unidad de revisión es el tema completo, y quien lo escribe no lo aprueba: lo revisa otra voz. Ambas reglas son **propuesta de N10**, tomadas por analogía de dos convenciones que rigen la mesa y no la producción del material: «La unidad de aplicación es el documento» (Mesa-De-Expertos-A-Pedido §3.3) y «Quien diseña un parche no lo vota; quien lo aplica lo verifica» (§3.2, `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md:L280`). La falla en G3 o G4 devuelve el tema al borrador, no al paso anterior, porque cambia el texto y no sólo el ejemplo. Los hallazgos de lectores entran como nuevo borrador, con `version` y `last_review` actualizados.

## 4. Ejemplos

**Existentes.** El catálogo de ejemplos `EJ-…` del temario cubre N1 a N9. Los existentes que N10 usa como modelo de forma son [E2]:

Mapa-simple (`CT/INPUTs/mapa-simple.bmp`; teselas en `EX/evidencia/local/`): pregunta, negación, ejemplo, artefacto y flecha con un caso único (§3.1.1); se cita, no se reproduce. `ARQ:L64`, `L164`, `L166-L168`: decisión como pregunta con la respuesta primero y «Salida registrada». `REST:L1-L15`, `L47`, `L49`, `L144-L159`: frontmatter, capítulo para principiantes y rótulos (`Guides/RestAPI/` sin versionar). `CONV:L63-L75`: las siete secciones de la plantilla.

**ILUSTRATIVOS.** El ejemplo del tramo (§3.1.4) y la pregunta «¿Qué es un repositorio?» (contraejemplo de la condición 1).

**A CONSTRUIR.** N10 no declara ejemplos `EJ-N10.k`. Queda A CONSTRUIR: los **umbrales de G4** (demuestran que el concepto oculto separa una pregunta buena de una trivial) y el **marco y la plantilla comentada** (compuertas G1 y G3 sobre el marco): paso 1 y piloto de §7.2, sin incremento propio en el caso de estudio. Los A CONSTRUIR y los existentes «sin salida registrada» del temario siguen §3.6.2.

## 5. Evaluación y nivel

### 5.1 Nivel

Ningún temario de referencia declara nivel (R4 §6). El ancla es el alcance del Plan [E2]:

| Nivel | Criterio | Ancla |
| --- | --- | --- |
| Esencial | Lo necesita el compromiso de 60 h, directo o como prerrequisito: «relevamiento (incluida la geometría); catálogo v1; …; tramo con superficie; bacheo…». También las capacidades de base que el Plan exige: C# sobre .NET 10 (R1 §3, ítem 1) y Git (R1 §3, ítem 11), con sus prerrequisitos | `P:indexes/01_PLAN-CUERPO.md:L178`; `P:indexes/00_MASTER-INDEX.md:L44`; C#: `…01_PLAN-CUERPO.md:L229`; Git: `L341` |
| Complementario | Lo necesitan los Bloques 1 y 2, hasta las 136 h (perfil C: 140 h) | `P:indexes/01_PLAN-CUERPO.md:L179`, `L398-L402` («C: 97–132», «C: 133–140»); 140 h del perfil C también en `L57` y `L306` [E1: `sed -n`] |
| Opcional | Lo necesita el Bloque 3, desde las 137 h (perfil C: 141 h), o no lo necesita el Plan ni como prerrequisito | `P:indexes/01_PLAN-CUERPO.md:L403` («C: 141»); techo de 200 h en `P:indexes/00_MASTER-INDEX.md:L45` |

Un fundamento que el Plan exige nunca va como opcional: si sin él no se puede hacer lo esencial, es esencial. Un tema que no se puede ubicar en esta tabla va con «nivel: sin fuente» y lo decide la integración. El nivel mide lo que el proyecto necesita, no la dificultad: un tema difícil y esencial se parte en más pasos.

### 5.2 Evaluación

La evaluación se ancla a la definición de terminado del Plan: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …» (`P:indexes/02_PLAN-ANEXOS.md:L239`) [E2]. Esa línea no dice que los tutores evalúen con ella (§5.3). Cada tema dice cuál de esos puntos ejercita. Se suma una prueba de identificación: dada la pregunta identificadora, el novel nombra el concepto y su vecino; es criterio de N10, sin fuente externa abierta [C, funda una pregunta al piloto].

### 5.3 Preguntas abiertas [C]

1. ¿Los tutores evalúan con la definición de terminado? Se eleva a quien pidió (L-4 del temario), con recomendación: anclar a la definición de terminado y, si usan otro criterio, reanclar §5.2. Sin respuesta, rige.
2. ¿La prueba de identificación sirve como evaluación de cada unidad, y con qué umbral de G4? Los fija el piloto.

## 6. Relación con otros temas

**Qué toma.** N10 no toma contenido técnico de otros temas: toma las decisiones cerradas del pedido y del Profile (F7, F17, F20), el patrón del mapa-simple y la base documental de LD.

**Qué entrega.** A cada tema, la plantilla, las fichas, el nivel, las marcas y las compuertas. Con NI comparte la regla de marcas (§3.6.2) y el caso conducido único (§3.1.5). El mapa-simple es fuente del Scrum de N7.

Hermanos, en `ARTIFACTs/Temas/`: `01-Arquitectura-Clean-NET-Y-Dependencias.md` (N1; abre el orden de estudio y aloja el piloto), `02-Persistencia-Y-Esquema-Versionado.md` (N2), `03-Web-API-Identidad-Y-Autorizacion.md` (N3), `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` (N4), `05-Testing-Variantes-Y-Criterios.md` (N5), `06-Entorno-Contenedores-Git-CICD.md` (N6; lo revisa V-OPS), `07-Desarrollo-Tradicional-Scrum.md` (N7; abre el orden de estudio, segundo candidato a piloto), `08-Desarrollo-Asistido-IA-SDD.md` (N8; en C1, B frente a C) y `09-Mapas-Y-GIS.md` (N9; aplica «se copia el patrón, no el contenido» a `Temario-Manejo-Mapas`).

## 7. Insumos para la segunda instancia

### 7.1 Qué se produce

En orden de dependencia: marco de referencia con E1–E7, C1–C5, actores y glosario (`PRF:L33`, `L45`); mapa conceptual «estoy acá → qué aplico» con entradas por escenario, contexto y artefacto (`PRF:L46`), más la entrada por pregunta identificadora si se acepta §3.1.5; un documento por tema con la plantilla de §3.2 (`PRF:L47`; F16); métodos y marcos, B frente a C (`PRF:L48`; F5); ejemplos con salida capturada y pruebas de concepto de NI (F8, F10); anexos con README y ruta de lectura (`PRF:L49-L50`). El temario lo concreta (`CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` §8): los 62 ejemplos A CONSTRUIR y los 19 existentes sin salida registrada, con salida capturada; las pruebas de concepto de NI §6; la guía de usuario por nivel y el manual técnico, con dueños N4 y N6 (temario §9, Q2).

### 7.2 Orden y compuertas

1. **Marco y plantilla.** Sin vocabulario común no hay temas consistentes (`PRF:L23`). Compuerta: G1 y G3 sobre el marco.
2. **Piloto.** Un tema esencial recorre el flujo de §3.7.2: **T-N1.1.2 «Solución, proyecto, referencia»** (U-N1.1), con EJ-N1.1. Si no hay cómputo para repetir la salida de EJ-N1.1 con el SDK fijado (lo comprueba el coordinador al empezar), el piloto es **T-N7.3.3 «Historia de usuario»** (U-N7.3), con EJ-N7.3, que no pide C# ni cómputo. Lo eligió la presidencia de la mesa y lo conduce el coordinador (V-COO). Compuertas G1 a G5. Mide lo que §3.7.3 dejó A CONSTRUIR y responde la pregunta 2 de §5.3.
3. **Calibrar.** Se fijan los umbrales de G4 con la medida del piloto; si la plantilla falla, se corrige antes de multiplicarla (Cadena §2, paso 4).
4. **Temas**, en el orden global de estudio del temario (`CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` §4.3: por unidad y tramo del Plan, corte T-22); esenciales primero. Compuertas G1 a G5 por tema.
5. **Integración.** Ejemplos de integración y caso de estudio de NI, sobre temas ya publicados: PdC-4 y PdC-2, luego PdC-3 y PdC-1, PdC-6 y, en el Bloque 1, PdC-5 (NI §6); compuerta G2, con SDK fijo. Antes de integrar I1 e I2, el coordinador (V-COO) resuelve el terminado de I1 y la pantalla de I2 (temario §7).
6. **README y verificación global.** La guía completa contra el mapa, en busca de huecos, solapamientos y contradicciones (`PRF:L73`).

**Condición previa:** la segunda instancia ejecuta ejemplos y requiere el cómputo que la corrida del temario no tuvo (`002:L116`).

## 8. Fuentes

### 8.1 Siglas de anclas

Raíz: `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `EX/` = `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`; `001` y `002` = evidencia 001 y actuación 002 de `EX/`; `PRF` = `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`; `RS` = `IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md`; `R-x` = `IA/PROMPTs/IA.Prompts/PromptFramework/Rules/Rule-x.md`; `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `ARQ` = `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `REST` = `LD/Guides/RestAPI/RestAPI-Guide.md`; `CONV` = `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/00-Marco-de-Referencia/Convenciones.md`; `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/`; `S:` = `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/`; `tRC` = tesela del mapa-simple (R5 §0).

### 8.2 Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `001:L38`, `L40`, `L66`, `L74`, `L103`; `002` §1 a §5; `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §0 a §5 | F7, F8, F14, F17, F20; objetivo, Q3, Q7, restricciones; marco y orden |
| R5 §1, §2, §5 (teselas en `EX/evidencia/local/`) | Transcripción y patrón del mapa |
| `PRF:L23-L73`; `RS:L13-L23` | Marco, piezas, estructura temática, criterios; rutas rotas |
| `R-Markdown`, `R-Dual-Audience`, `R-Narrative-Voice`, `R-Evidences`, `R-Indexing`, en las líneas citadas | Forma, marcas, voz, verificación, índice |
| `CONV:L63-L75`; `REST:L1-L15`, `L47`, `L49`, `L144-L159`; `ARQ:L1-L16`, `L64`, `L164`, `L166-L168`; R2:L90, L93 | Documento temático de LD, frontmatter, capítulo para principiantes, rótulos, pregunta con respuesta primero |
| `S:indexes/03_DOMINIO.md:L51-L58`; `P:indexes/00_MASTER-INDEX.md:L44-L45`; `P:indexes/01_PLAN-CUERPO.md:L178-L179`, `L229`, `L341`, `L398-L403`; R1 §3, ítems 1 y 11; `P:indexes/02_PLAN-ANEXOS.md:L205`, `L239` | Ejemplo del tramo, niveles, escenario E1, definición de terminado |
| `Knowledge-Mesa-De-Expertos-A-Pedido` 3.3; `Knowledge-Cadena-De-Consecuencias` 2.0 | Caso que funciona, ciclo de revisión, elección entre opciones |
| https://app.oreilly.com/authors/editorial.csp (consultada 2026-12-06) | Roles editoriales; gestión del proyecto a cargo del editor de desarrollo; revisores de novel a especialista; índice dentro de la producción. Página oficial para su propio proceso |
| Anderson y Krathwohl (eds.) (2001), *A Taxonomy for Learning, Teaching, and Assessing* | Verbos observables. **SIN VERIFICAR**: sólo resultados de búsqueda (Iowa State dio 404) |
| Dunlosky et al. (2013), *Psychological Science in the Public Interest*, DOI 10.1177/1529100612453266 | Interrogación elaborativa. **SIN VERIFICAR** (APS 403, PubMed pidió cookies); no sostiene decisión alguna |

Diátaxis se buscó y no se usa: el Profile ya fija otra forma, que es decisión cerrada.


### 8.3 Diferencias entre el núcleo y el artefacto

Manda el artefacto. (1) El núcleo no nombra V-OPS ni V-ACA; el artefacto los suma (V-OPS revisa N6; V-ACA: nivel novel anclado al Plan, verbo observable): rige el artefacto (§3.7.1). (2) El núcleo dice «un tema de N7 o de N1», a elegir por la integración; el artefacto fija T-N1.1.2, o T-N7.3.3 si no hay cómputo, elegido por la presidencia: rige el artefacto (§7.2). (3) La lectura de «integrativa» y la evaluación con la definición de terminado eran preguntas abiertas del núcleo: el artefacto sostiene la primera (§3.1.6) y eleva la segunda a quien pidió (§5.3). (4) Las referencias rotas del pedido, del Profile y de `INPUTs/` no se corrigen, porque las fuentes son del PO o son fuentes (`002:L114-L115`) [E4]; el temario cita siempre la ruta real. Las referencias rotas, verificadas el 2026-12-06, que el dictamen presenta a quien pidió:

| Dónde | Referencia | Ruta real | Prueba |
| --- | --- | --- | --- |
| `001:L103`; `PRF:L17`; `RS:L15-L23` | `/IA/IA.Prompts/PromptFramework/…` | `IA/PROMPTs/IA.Prompts/PromptFramework/…` | [E1] `ls`: la primera «No existe», la segunda sí |
| `CT/INPUTs/Temario-Integral-Temas.md:L4`, `L6`, `L8`, `L10` | `INPUTs/Web-API-Authentificacion.md`, `Manejo-Mapas.md`, `Stack-Dot-NET.md`, `SDD-En-Dot.ENT.md` | Los mismos con prefijo `Temario-`, y `Temario-SDD-En-Dot.NET.md` | [E1] `grep -n` sobre el archivo y `ls INPUTs` |
| `CT/INPUTs/TMP/Base-Documental-Y-Ejemplos-Existente.md:L3`, `L5` | `/LAB/Lab-Documentos.Documentacion/…`, `/LAB/Lab-E2E.WebBlazor.Documentacion/…` | Con una carpeta más (`LAB/Lab-Documentos/Lab-Documentos.Documentacion/…`, ídem E2E) | [E1] `ls -d` |
