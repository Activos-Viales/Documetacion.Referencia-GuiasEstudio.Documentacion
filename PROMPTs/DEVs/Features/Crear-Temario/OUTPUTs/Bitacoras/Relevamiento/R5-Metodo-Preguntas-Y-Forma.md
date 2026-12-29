| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | relevador del método didáctico y de forma (R5) |
| Corrige | — |

# R5 — Método de preguntas del mapa-simple y forma del Profile Study-Guide

## Índice

0. Siglas de anclas
1. Transcripción estructurada del mapa-simple
2. El patrón didáctico abstraído
3. Temario-Desarrollo-Software
4. Requisitos de forma del Profile Study-Guide y de sus reglas
5. Cómo se compatibilizan el patrón del mapa y el Profile
6. Lo que revisé y está bien
7. Huecos y contradicciones detectadas

## 0. Siglas de anclas

Raíz: `/vm_ext/workspaces/workspace-dev`.

| Sigla | Ruta |
| --- | --- |
| `CT/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |
| `EX/` | `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` |
| `tRC` | `EX/evidencia/local/mapa-simple-tile-RC.png` (1366×1023 px); se cita «tRC x,y» en px aproximados |
| `TDS` | `CT/INPUTs/Temario-Desarrollo-Software.md` |
| `PRF` | `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md` |
| `RS` | `IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md` |
| `R-x` | `IA/PROMPTs/IA.Prompts/PromptFramework/Rules/Rule-x.md` |
| `FOL` | `EX/actuaciones/002-providencia-contrato-de-entrada.md` |

Las teselas recortan `CT/INPUTs/mapa-simple.bmp` (`EX/evidencia/002-mapa-simple-teselas.txt:L1-L14`). El mapa es el «caso que funciona» del método (`FOL:L38`, F7).

## 1. Transcripción estructurada del mapa-simple

### 1.1 Disposición

Tres franjas: paso y pregunta a la izquierda (`t00`, `t10`, `t20`), diagrama al centro (`t01`, `t11`, `t21` x≈0-410) y ejemplos a la derecha (x≈420-1300). Subtítulo: «cómo se desciende desde una necesidad del negocio hasta las tareas que implementa el equipo.» (`t01` 135,48); su comienzo no está en ninguna tesela: ILEGIBLE.

### 1.2 Pasos

| Paso | Nombre | Pregunta (literal) | Definición (literal) | Ejemplo (literal) | Ancla |
| --- | --- | --- | --- | --- | --- |
| 1 | Problema | «¿Qué problema queremos resolver?» | — | «La municipalidad dice: "Los reclamos llegan por teléfono y se pierden."» | `t00` 930,124; `t01` 470,117 |
| 2 | Visión | «¿Qué producto imaginamos para resolverlo?» (partida entre teselas) | — | «"Gestionar reclamos ciudadanos desde el ingreso hasta su resolución."» | `t00` 926,200; `t01` 0,200 y 470,181 |
| 3 | Product Goal | «¿Cuál es el gran objetivo del producto en esta etapa?» (partida) | — | «"Implementar un sistema básico de gestión de reclamos."» | `t00` 922,284; `t01` 470,274 |
| 4 | Épica | «¿Qué grandes capacidades necesita el producto?» | «las épicas son una herramienta para descubrir y organizar funcionalidades.» | Gestión de Reclamos, Reportes, otras dos | `t00` 926,374; `t01` 15,391 |
| 4 bis | Descubrir funcionalidades | — | «Se hacen reuniones con usuarios:» | Ciudadanos «Quiero registrar reclamos.»; Inspectores «Quiero ver reclamos asignados.»; Administradores «Quiero ver estadísticas.» | `t01` 484,520 |
| 5 | Se convierten funcionalidades en elementos del backlog | — | «el Product Backlog no es un plan completo del proyecto.» | Categorías Funcional, Técnico, Calidad, Seguridad, Investigación, Bugs; lista 1-8 | `t11` 465,112 a 1250,705 |
| 6 | ausente | — | — | — | — |
| 7 | Product Backlog | «¿Qué trabajo conocido existe para hacer evolucionar el producto?» | «Es el inventario priorizado de todo el trabajo.» | Historias, Tareas Técnicas, Bugs, Spike; prioridad Alta, Media, Baja | `t10` 897,249; `t11` 0,363 |
| — | Sprint | «¿Qué subconjunto de ese trabajo vamos a completar ahora?» (partida) | — | — | `t10` 1081,720; `t11` 0,720 |
| 8 | Sprint Planning | «¿Qué trabajo vamos a realizar en este Sprint y cómo vamos a hacerlo?» | «Aquí ocurre la selección.» | evalúa «prioridad, dependencias, capacidad del equipo, riesgos, objetivo del Sprint» | `t10` 791,794; `t11` 0,938 |
| 9 | Sprint Goal | «¿Qué valor concreto queremos entregar al finalizar este Sprint?» | «Ese objetivo guía todo el Sprint.» «No es una lista de tareas.» «Es un resultado.» | «Malo: Login, API, Base de datos»; «Bueno: El ciudadano podrá registrar un reclamo desde la aplicación.» | `t20` 729,207 |
| 10 | Sprint Backlog | «¿Cuál es el trabajo comprometido para cumplir el Sprint Goal?» | «Ahora sí aparecen las historias y tareas concretas.» | Goal «Registrar reclamos ciudadanos»; Registrar reclamo: Crear tabla SQL, Crear API, Crear pantalla; Adjuntar fotografías: Subida, Almacenamiento | `t21` 445,91 |

### 1.3 Relaciones y flechas del diagrama central

1. Problema / Necesidad → Visión del negocio → Product Goal → Épicas → cuatro épicas (`t01` 240,118-462).
2. Épicas → «Análisis Funcional», «del que salen las historias», y «Análisis Técnico», «del que salen tareas de» «Trabajo Técnico» (`t00` 1244,620; `t01` 170,627-752).
3. Historias de Usuario (Registrar, Consultar, Modificar, Adjuntar fotografías, Cerrar reclamo) → tareas (Crear tabla SQL, endpoint, formulario, Validaciones, Pruebas) (`t01` 0,815; `t00` 1250,925).
4. → Product Backlog: Funcional, Técnico, Correcciones (`t11` 85,270) → Sprint Planning (`t11` 133,907).
5. → Sprint Goal («¿Qué queremos lograr? Resultado esperado») y Sprint Backlog («¿Qué trabajo haremos? Trabajo comprometido») (`t21` 0,203 y 326,205).
6. → Desarrollo del Sprint → Incremento → Sprint Review → Retrospective → Backlog Refinement; «se realimenta» con retorno al Product Backlog (`t21` 150,488-743; `t11` 230,74). Caja «Milestones» en la línea del Sprint (`t10` 686,698).

### 1.4 Recuadros laterales

- **Paralelismo.** «el análisis funcional y técnico ocurren en paralelo»; «El arquitecto ya está pensando: ¿Necesitamos autenticación? …» (`t00` 564,603-748).
- **De historia a tarea.** «¿Qué puede hacer un usuario concreto? Luego cada historia se transforma en tareas.» → «¿Qué trabajo de implementación hace falta? una historia no genera una única tarea técnica.» → «Tareas Técnicas»; «Los dos generan trabajo que termina en el Product Backlog.» (`t00` 562,790-1023).
- **Tradicional frente a Scrum.** «En metodologías tradicionales se intentaba definir al inicio: "Estos son todos los requisitos …"»; «En Scrum se asume que el conocimiento aparece progresivamente» (`t11` 443,234-391).
- **Hito.** «El hito (Milestone) no pertenece específicamente a Scrum.» «Un hito es un punto de control importante que indica que se alcanzó un objetivo significativo.» «No es trabajo.» «No tiene duración.» «Es simplemente un evento.» (`t10` 118,705-1023). Ejemplo: Milestone 1 (MVP) tras Sprint 1-3 (`t20` 269,79-430).
- **Resultados del Sprint Planning.** «Scrum Guide dice que …: 1. ¿Por qué es valioso este Sprint? → Sprint Goal 2. ¿Qué se hará? → Selección de Product Backlog Items 3. ¿Cómo se hará? → Plan de trabajo (Sprint Backlog)» (`t20` 787,55-144).
- **Dependencia mutua entre Sprint Goals y Sprint Backlog.** «se refinan juntos hasta que ambos quedan coherentes.» «Al cambiar el Sprint Goal, cambia el Sprint Backlog. Y al revés.» (`t20` 731,472-962). En el diagrama: «el Sprint Goal no genera el Sprint Backlog, ni el Sprint Backlog genera el Sprint Goal.» (`t21` 123,157-245).
- **Backlog vivo.** «el Product Backlog está "vivo". después de cada Sprint se incorpora el aprendizaje … el plan queda definido al inicio del proyecto.» (`t21` 670,639-742).
- **Fragmento.** «diagrama represente Scrum completo,» (`t21` 419,48), sin comienzo visible: ILEGIBLE.

## 2. El patrón didáctico abstraído

| Elemento | Dónde (ancla) |
| --- | --- |
| Número y nombre («Paso n: Concepto») | todos (§1.2) |
| Pregunta que identifica, en primera persona plural; desde el paso 7 con rótulo «Pregunta que responde:» | pasos 1-4, 7-10 y Sprint (`t10` 899,300) |
| Respuesta explicativa breve | pasos 4, 5, 7, 8, 9, 10 |
| Qué no es | paso 5 (`t11` 521,145), paso 9 (`t20` 978,309), hito (`t10` 134,968) |
| Ejemplo de un único caso conducido (reclamos municipales) | pasos 1-5, 7, 9, 10 |
| Malo frente a bueno | paso 9 (`t20` 858,359) |
| Artefacto que sale (caja del diagrama) | §1.3 |
| Vínculo con el siguiente | «Luego cada historia se transforma en tareas» (`t00` 562,882) |
| Pregunta → concepto con flecha | «¿Por qué es valioso este Sprint? → Sprint Goal» (`t20` 853,92) |
| Contraste tradicional frente a Scrum | paso 5 e hito (§1.4) |

En los pasos 1-4 la pregunta va junto al nombre (`t00` 1055,374); en los 7-10, rotulada bajo la definición (`t10` 899,300). Secuencia: pregunta y concepto, definición o negación, ejemplo, artefacto, flecha al siguiente.

## 3. Temario-Desarrollo-Software

Se presenta como un esquema que «combina prácticas de Scrum con disciplinas de ingeniería de software, análisis de sistemas, gestión de productos y gestión de proyectos» y nombra el mapa-simple (`TDS:L4`).

Disciplinas principales: Ingeniería de Sistemas (`TDS:L14-L21`), Ingeniería de Software (L25-L33), Análisis de Negocio, con «Identificación del problema» e «Historias de usuario» (L37-L45; paso 1), Gestión de Producto, con «Visión del producto», «Product Goal» y «Priorización del Product Backlog» (L49-L57; pasos 2, 3, 7), Dirección de Proyectos, con «Hitos (Milestones)», «Dependencias» y «Riesgos» (L61-L69; hito y paso 8), e Ingeniería de Procesos (L73-L81).

Diez disciplinas relacionadas, de Investigación Operativa a Ingeniería de Decisiones (`TDS:L83-L98`). Métodos y marcos, separados de las disciplinas: Scrum, Kanban, XP, Lean, Design Thinking, PRINCE2, PMBOK, RUP, Six Sigma, TOGAF, BPMN (`TDS:L100-L116`). Relaciones: seis dimensiones de un mismo problema, de la identificación a la evolución (`TDS:L118-L144`), que «pueden solaparse y retroalimentarse» (L146). Orden recomendado: Systems Engineering, Requirements Engineering, Business Analysis, Decision Engineering, Project Management (`TDS:L148-L156`). Cierre: Scrum organiza el trabajo pero no dice cómo investigar, demostrar ni decidir (`TDS:L158`). Seis imágenes apuntan a `images.openai.com` (L12-L71): SIN VERIFICAR.

## 4. Requisitos de forma del Profile Study-Guide y de sus reglas

El Profile aplica el RuleSet (`PRF:L15-L17`), que suma Rule-Dual-Audience y Rule-Narrative-Voice a las de Documentation (`RS:L13-L23`). Sus rutas `/IA/IA.Prompts/...` (`PRF:L17`; `RS:L15-L23`) no existen; los archivos están bajo `IA/PROMPTs/IA.Prompts/` (`ls`, 2026-12-06).

**Estructura de cada documento temático** (`PRF:L54-L63`), con «el mismo patrón» para todos (L56): 1 Definición, con qué no es; 2 Aplicación por escenario y contexto; 3 Ejemplos, «casos reales del dominio»; 4 Preguntas guía, «las que el lector debe poder responder para producir o evaluar el artefacto»; 5 Criterios de calidad, versión buena frente a pobre; 6 Anexo con plantilla comentada.

**Marco de referencia** (`PRF:L23-L35`): escenarios, contextos y actores, definidos una vez; un tema sin escenario ni contexto «sobra o está mal delimitado» (L33); orden «mapa conceptual → ejes → un documento por tema → anexos» (L35).

**Piezas** (`PRF:L41-L50`): marco; mapa conceptual «estoy acá → qué aplico» (L46); documentos por tema; métodos y marcos (L48); anexos; README con ruta de lectura (L50). **Calidad** (`PRF:L67-L73`): formativo, trazable, consistente, interconectado, verificable; diagramas como código (L79).

| Regla | Requisitos | Ancla |
| --- | --- | --- |
| Evidences | marcar lo no verificado; ruta, referencia y fecha; hechos aparte de interpretaciones | `R-Evidences:L11`, `L19-L27`, `L33` |
| Markdown | jerarquía sin saltos; índice; Mermaid; ejemplos «reales, obtenidos en la ejecución; los ilustrativos se marcan como tales» | `R-Markdown:L11-L12`, `L31-L32` |
| Documentation | «estado real»; explicar qué es, para qué y relaciones; un dato en un solo documento | `R-Documentation:L11-L13`, `L28` |
| Indexing | consultar la ia-db antes y actualizarla después | `R-Indexing:L15`, `L26` |
| Dual-Audience | resumen ejecutivo; caso de punta a punta; glosario; «cerrar las secciones densas con preguntas guía»; frontmatter YAML; IDs con prefijo | `R-Dual-Audience:L11-L14`, `L21-L22` |
| Narrative-Voice | «no a una plantilla rellenada»; sin muletillas; prevalece la regla estructural | `R-Narrative-Voice:L13`, `L30`, `L41` |

## 5. Cómo se compatibilizan el patrón del mapa y el Profile

**Coincidencias.** «Qué no es» (`PRF:L58`) con las negaciones del mapa (§2). Los «casos reales del dominio» (`PRF:L60`) y el caso «de punta a punta» (`R-Dual-Audience:L12`) con el caso único de reclamos. Lo «bueno» frente a lo «pobre» (`PRF:L62`) con «Malo / Bueno» (`t20` 858,359). «Interconectado» y de lo general a lo particular (`PRF:L72`, `L35`) con las flechas y el descenso hasta las tareas (`t01` 135,48). «Métodos y marcos» (`PRF:L48`) con el recuadro tradicional frente a Scrum (`t11` 443,234). La pregunta guía sobre el artefacto (`PRF:L61`) con la caja que sale de cada paso.

**Tensiones.**
- **Función de la pregunta.** En el mapa identifica el concepto y lo encabeza (§2), como pide F7: «estas pregutnas deben servir para identificar el concepto» (`EX/evidencia/001-pedido-tool-prompt.md:L38`). En el Profile es la cuarta sección y sirve para producir o evaluar (`PRF:L61`); Dual-Audience la pone al cierre (`R-Dual-Audience:L14`).
- **Escenarios.** El Profile exige aplicación por escenario y contexto (`PRF:L33`, `L59`); el mapa tiene un solo escenario.
- **Dominio del ejemplo.** Reclamos municipales (`t01` 647,117), no activos viales (F1, `FOL:L32`).
- **Diagrama binario.** El mapa es un BMP; Dual-Audience admite binarios «solo cuando no existe alternativa» (`R-Dual-Audience:L24`).
- **Ejemplos reales.** «obtenidos en la ejecución» (`R-Markdown:L32`) frente a una corrida sin cómputo (`FOL:L116`).
- **Plantilla frente a voz.** «el mismo patrón» (`PRF:L56`) frente a «no a una plantilla rellenada» (`R-Narrative-Voice:L13`); gana la estructura (L41).
- **Estado real.** «nunca configuraciones hipotéticas» (`R-Documentation:L11`) frente a un temario que es diseño (`FOL:L69`).

## 6. Lo que revisé y está bien

1. Las seis teselas cubren el mapa (2×1366 = 2732 px; 3×1023 ≈ 3068; `EX/evidencia/002-mapa-simple-teselas.txt:L1`).
2. Los tres temas que el mapa atribuye a la Scrum Guide (`t20` 853,92) coinciden con la fuente oficial: «Topic One: Why is this Sprint valuable?», «Topic Two: What can be Done this Sprint?», «Topic Three: How will the chosen work get done?» (https://scrumguides.org/scrum-guide.html, consultada 2026-12-06).
3. Las seis reglas existen bajo `IA/PROMPTs/IA.Prompts/PromptFramework/Rules/`.

## 7. Huecos y contradicciones detectadas

- **Numeración**: falta el paso 6 y el paso 4 está dos veces (`t00` 926,374; `t01` 484,520).
- **Backlog vivo**: la última línea, «el plan queda definido al inicio del proyecto.» (`t21` 670,742), repite la postura que el mapa atribuye a las metodologías tradicionales (`t11` 443,235).
- **Sprint Backlog**: el mapa lo iguala a «Plan de trabajo» (`t20` 877,144) y separa Goal y Backlog (`t21` 123,157). La guía dice: «The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how).» (https://scrumguides.org/scrum-guide.html, consultada 2026-12-06). La palabra «milestone» no aparece en esa guía, lo que respalda el recuadro del hito.
- **ILEGIBLE**: comienzo del subtítulo (`t01` 135,48), «diagrama represente Scrum completo,» (`t21` 419,48), cuarta tarea de «Registrar reclamo» (`t21` 588,375). Cajas vacías bajo tres épicas y bajo las historias (`t01` 113,506; 30,890).
- **TDS**: Testing y DevOps figuran en las relaciones (`TDS:L136`, `L140`) sin entrada propia; el orden recomendado no sigue el de las dimensiones.
- **Rutas rotas** en Profile y RuleSet (`PRF:L17`; `RS:L15-L23`).
- **`mapa-1.jpg` y `mapa-2.jpg`** (`CT/INPUTs/Images/`) no aportan al método: un mapa web de Google con marcadores sobre Sídney y un visor GIS catastral con capas y leyenda en polaco. Ilustran `CT/INPUTs/Temario-Manejo-Mapas.md:L29` y `L53`.

Sigue: segmentación en núcleos · segmentador
