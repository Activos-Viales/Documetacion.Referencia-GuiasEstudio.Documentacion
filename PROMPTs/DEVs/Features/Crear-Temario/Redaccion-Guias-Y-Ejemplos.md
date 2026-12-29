 # Tool-Prompt — Redactar guias y ejemplos 

> **Invocación**:
> - Leer y ejecutar `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/Redaccion-Guias-Y-Ejemplos.md`
>
> **Overview**: Crear Temario - Guías - Ejemplos

---

## Contexto

  El temario ya está hecho, en su versión 2.1: la 2.0, con mi devolución incorporada, más mi revisión del 8/12. Ahora se construye el material: las guías de estudio (el material teórico), sus ejemplos y el ejemplo integrador, para desarrolladores que recién comienzan.

 Leer  `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`

  Es mi devolución al informe del temario. Lo que escribí yo es decisión. Lo marcado [MC] es una propuesta, y vale como la resolvió la mesa en el temario 2.0: adoptada, adaptada o rechazada. Ante una duda sobre lo que dije, mandan los dictados literales de su anexo B.

 Leer `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`

  Es mi revisión del 8/12, con diez ajustes (AJ-1 a AJ-10) y mi texto literal, y también es decisión mía. Ese día acepté las propuestas de la nota de la mesa: rige la opción recomendada del Plan, §9.

  Ojo: hay dos archivos que se llaman `Plan-De-Desarrollo.md`. El de `Mis-Devoluciones/` es mi devolución. El de `Crear-Temario/OUTPUTs/` es el plan de la mesa.

  El proyecto de activos viales se define por los siguientes documentos:

  - Leer `/GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/README.md` trata sobre un relevamiento de sistema que sirve de referencia.

  - Leer `/GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/README.md` trata sobre el plan de trabajo del proyecto a desarrollar.

  El bagaje documental con ejemplos que ya tenemos:

  - Leer `/LAB/Lab-Documentos/Lab-Documentos.Documentacion/ia-db/README.md`. Sus guías en `/LAB/Lab-Documentos/Lab-Documentos/Guides/` son la base que el temario cita: entre otras, la serie de pruebas vigente (`Testing/Lab-E2E.WebBlazor-Guides/`, no la copia vieja de `Testing/E2E-Guide/`) para la guía 2; `IA/Claude-Guide/` para la 4; `IA/SDD-Guide/` para la 5; e `IA/Dot-Net-Integration-AI-Layer-Guide/` para la 6.
  - Leer `/LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md`
  - Leer `/LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md`. Entre estas ideas está `Relevamiento-Tramos-Viales-V1`, la PoC de relevamiento vial: es el caso de estudio y el vehículo con que el novato va armando su cadena de razonamiento, en los ejemplos puntuales y en la integración.
  - Para el SDD: `https://agentfactory.panaversity.org/docs/getting-started` y `https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course`.
  - Para la guía 7: el framework UICascaron, en `/UICascaron-Framework/UICascaron/UICascaron/` (`Developer-Guide.md`, `MAUI-Framework-Developer-Guide.md`, 00 a 08, 99 y `Demo/`). Se cita siempre por commit. Lo que falta se coordina con la sesión UICascaron por consulta registrada en INFRA, como la consulta 40.
  - Para el diseño de interfaz, que es el estilo de PushDispatch, y para la consola conversacional: los conocimientos de `/IA/IA.Knowledge.Base/Knowledges/` (cada archivo se llama `Knowledge-<nombre>.md`):
    - `Template-HTML-Sistema-De-Diseno-V2`;
    - `Template-HTML-Panel-De-Control` y `Template-HTML-Panel-De-Control-Recorridos`;
    - `Template-Blazor-Interactive-Server-SDD-Default`, `Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2`, `Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2-Componentes` y `Template-Blazor-Interactive-Server-Panel-De-Control`;
    - `Bundle-JS`;
    - `AI-Layer-Chat-Console-Interface`, `AI-Layer-Console-Assistant-Building` y `AI-Layer-Conversational-Design`.

    Esa base y PushDispatch son privados: se leen y su contenido se traslada a las guías con ejemplos propios del caso. No se enlazan ni se nombra PushDispatch en el material.

  Lo que dejó la primera instancia, y que la construcción sigue:

  - El temario 2.1: `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`. Es la fuente del contenido: guías, unidades, temas con sus ids, cadenas de preguntas, catálogo de ejemplos, caso de estudio, etapas de la construcción y preguntas abiertas para el piloto.
  - Sus documentos de detalle, uno por núcleo de N1 a N10 (N11, N12 y N13 no tienen: su insumo es su documento de núcleo), en `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/ARTIFACTs/Temas/`. Son anteriores a la 2.0 en forma y ruta: donde difieren, manda el temario.
  - Los núcleos, en `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/Nucleos/` (N1 a N13, cada uno con su refutación y su aplicación), y las enmiendas ENM-A a ENM-F, en `…/OUTPUTs/Bitacoras/Enmiendas/`. N1 a N9 y N11 a N13 cierran con sus «Insumos para la segunda instancia»; N10 no los tiene, porque es el método.
  - Los expedientes 0001 y 0002: `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` y `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0002-Construccion-Guias/`, el de la construcción. Sus folios guardan las decisiones y las restricciones que siguen valiendo.
  - El Plan de Desarrollo: `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Plan-De-Desarrollo.md`. Dice qué se construye, en qué orden, con qué mesas, con qué compuertas y a qué costo, y trae el árbol tentativo del repo de guías y la estimación por etapa.
  - El mapa-simple: `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/mapa-simple.bmp`.

  El Plan y el temario no se repiten acá: se leen. Este prompt fija lo que la construcción no puede saltear.

---

## Objetivos

  Construir el material bibliográfico con sus ejemplos y sus pruebas de concepto de integración, tal como lo planifica el temario 2.1:

  - **Siete guías y dos complementos**, en este orden:
    1. Arquitectura .NET Clean. Incluye el arranque de .NET (`Program.cs`, el registro de servicios y la inyección de dependencias), EF Core con sus prácticas, la herencia y un contraste con DAO y transacciones propagadas, más un anexo de mapeos. También la API con controladores y DTO con su mapeo, y la interfaz con el sistema de diseño V2 y la integración por bundle JS.
    2. Pruebas: unitarias, de integración y E2E.
    3. Desarrollo tradicional.
    4. Agentes, orquestación, skills y memoria, que cierra con los seis frameworks y su ejemplo común.
    5. Desarrollo con SDD: parte 1, el diseño, y parte 2, las pruebas.
    6. Capa de IA y aplicaciones conversacionales, con la consola conversacional en el panel.
    7. Aplicaciones móviles con UICascaron: los fundamentos de MAUI y Blazor, siempre mediante el framework. El contenido es Blazor WebAssembly servido en un `HybridWebView`, no Blazor Hybrid, que entra sólo como contraste en una línea (consulta 40).

    Los complementos son Entorno, contenedores, Git y CI, y Mapas y GIS. Cada guía lleva su documento, su lámina, sus plantillas y sus imágenes.
  - **Los ejemplos puntuales**, uno por carpeta, con su `README.md` y su salida capturada, todos abiertos desde `Ejemplos/Ejemplos.sln`, con el catálogo en `Ejemplos/README.md`.
  - **La integración del caso de estudio, del ID-1 al ID-3**: el ID-1 por incrementos, con una etiqueta de git por incremento; el ID-2, la línea con SDD como aplicación propia (ID-2C), que crece de I0 a I5, y su `Comparacion.md` con la línea tradicional sobre la misma porción (E1); el ID-3, el tramo en el mapa. Y las pruebas de concepto, PdC-1 a PdC-8, cada una con su estado.
  - **Las piezas comunes**: el marco de referencia, el mapa conceptual con la lámina del conjunto, los métodos y marcos, los anexos, el README con las rutas de lectura y el CHANGELOG.

---

## Solicitudes

  - Construir las guías, sus ejemplos y el ejemplo integrador por etapas, con las compuertas del temario 2.1. **Nada arranca antes de mi OK sobre este prompt y el Plan.** Cada etapa se estima y se carga a INFRA antes de lanzarla; la estimación está en el Plan.

    - **Primero, la versión 2.1 del temario.** Llevar mis ajustes AJ-1 a AJ-4 y AJ-6 a AJ-10 al temario con la mesa (enmienda con su constructora, refutador y aplicador; integración; jurado) y, si hace falta, al Plan. La lámina del conjunto ya tiene un borrador en `OUTPUTs/Laminas/LC-00-Conjunto/`, que el trazado ajusta. AJ-5, la guía de infraestructura, lo dejé para después, y el gateway con clave de API es sólo una idea para el material: ninguno de los dos entra en la 2.1.

    0. **Trazado y láminas.** Llevar el temario a las guías: capítulos, qué unidades cubre cada uno, sus ejemplos y sus fuentes, y el borrador de la lámina de cada guía. Lo apruebo yo antes de que se escriba una línea.
    1. **Piloto.** Un capítulo pasa por todas las mesas: T-N1.1.2, o T-N7.3.3 si no hay cómputo. Deja el molde del capítulo, el costo medido por capítulo, los umbrales de G4, la decisión de partir o no la guía 1 y la respuesta a las preguntas abiertas que el temario le deja al piloto (su §10.1 dice cuáles responde el piloto y cuáles las etapas 2 y 4).
    2. **Escritura, en el orden de las guías,** porque cada una se apoya en las anteriores. La guía 7 va última: espera la entrega de UICascaron (su fase 537, con paquetes y plantilla, y la 594, si la guía cubre estilo) y, para su ejemplo integrador, RelevamientoVial. Una mesa especializada por guía y una por complemento, y de cada complemento, la parte que una guía usa va antes de esa guía (el Entorno va por tramos, como dice el Plan). Cada mesa construye y captura los ejemplos puntuales de sus capítulos.
    3. **Revisión por capítulo.** Otra mesa contrasta cada capítulo con sus fuentes, con su código y con el Profile. Quien escribe un capítulo no lo revisa.
    4. **Integración del caso:** ID-1, ID-2C con su comparación, ID-3 y las pruebas de concepto, sobre capítulos ya revisados.
    5. **Piezas transversales:** marco, mapa conceptual, métodos y marcos, glosario y listas de verificación. Resumen y remiten a la sección dueña.
    6. **Cohesión final.** Una mesa lee todo junto y da coherencia, cohesión e integración a todas las temáticas, sin que los temas pierdan su identidad, de modo que cada guía sirva para consulta o referencia de cada tema.

  - Crear la aplicación demo: la aplicación y el servicio, completa y operativa. Es la integración del caso de estudio, del ID-1 al ID-3, recorrida completa por las dos líneas, la tradicional (guía 3) y la de SDD con agentes (guía 5). Los ejemplos necesarios ya están determinados en el catálogo del temario: los que faltan se construyen, y los que existen se citan.

  - Las preguntas de consulta son el criterio de aceptación del conjunto (lo propuso la mesa y quedó adoptado en el temario 2.0, `ENM-C` C-11). Cada pregunta del criterio, que son las mías y van literales en el temario, tiene que llevar, por ancla de id, a las secciones que la responden. La cohesión final no acepta el conjunto si alguna queda sin recorrido. Las preguntas reales de tutores y pasantes que aparezcan en la construcción se suman como candidatas.

  - Una versión preliminar para los pasantes, para la reunión que tengo pendiente con ellos, en el punto que fije el Plan de Desarrollo. Se arma con lo ya revisado y no se publica sin mi revisión.

  - Realizar una revisión generalizada y plantear planes de integración y revisión, reedición del material, relectura y retrabajo de todo el material. Se debe buscar integrar correctamente todo el material.

  - Tener en cuenta que en principio este grupo de trabajo desarrollará las bases del desarrollo, pero se plantea dejar las bases para grupos posteriores.

  - Vas a tener que tener especial cuidado en la cuestión de métodos ágiles , y tecnicas scrum, casos de usos, ahi tenes que consultar fuentes externas como se piensan , como se trabaja con los requerimietnos y se van traduciendo y gestionando estos requerimientos mediantes estas tencias hacia la materializacion del proyecto en código, como se crean las capas a partir de esta documentación de diseño y gestión. Así que ahi plantea ejemplos muy concretos que permitan significar de manera tangible y práctica esos conceptos tremendamente abstractos. Consulta las fuentes de los autores. Quiero que tengas en cuenta este grafico como pilar de trabajo: `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/mapa-simple.bmp`

  - Crea una mesa de expertos basado en los conocimientos conocimiento: `/IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md` y `IA/IA.Knowledge.Base/Knowledges/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md`, revisar lo detallado en la sección de contexto, trabajar en el temario, y proponer en base al Temario elaborado un caso de estudio. 

    Trabajar en el temario, en la construcción, es corregirlo por errata: el temario queda fijo en la 2.1, la que sale de mi revisión, y ninguna mesa lo edita. Un error va como errata al expediente de la construcción, la presidencia lo resuelve y sale una 2.x con su control de cambios. Lo que toque una decisión mía pasa antes por mí.
   
    Vas a necesitar incluir en la mesa expertos referentes en .NET, Metodologias agiles, especialistas en conteneidos académicos, devops, QAs, Diseñadores web, especialistas en experiencia de usuario y flujo de usuario, Editores de material bibliografico y editores de libros, revisores, coordinadores y productores que coordinen y gestionen los flujos de actividades y evaluación del material. A la mesa presentale el contexto, objetivos y las soliticitudes junto con las reglas dadas. La mesa debería abrir los expedientes si se requiere tal seguimiento.

    El caso de estudio ya está propuesto en el temario: la mesa lo construye, no propone otro. Para la construcción, la mesa suma cuatro voces: un especialista en agentes y frameworks de IA, para la guía 4; uno en capa de IA y diseño conversacional, para la 6; uno en aplicaciones móviles con UICascaron, para la 7, con la consulta a la sesión UICascaron; y un lector novato, que lee como el estudiante y marca dónde se pierde, sin decidir contenido. El lector novato no reemplaza a la compuerta G4, que sigue con un lector humano. Siguen las voces de mapas y GIS y de SDD que ya tenía la mesa del temario. La mesa abre un expediente nuevo para la construcción, en `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/`, con el número que sigue al 0001.

  - El destino es el repo `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio`, con el árbol del Plan, que ajusta el trazado. Al repo de guías va sólo el material terminado; publicar es hacer push a su rama principal en el remoto. Los borradores y los archivos de trabajo de las mesas van a `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion`: cada mesa escribe su capítulo en su archivo, y la cohesión final los arma en el documento de la guía. El repo de guías y este `.Documentacion` son públicos: así los midió la presidencia el 2026-12-08 con la API de GitHub. Por eso no llevan nada privado de los repos que citan, y este repo se versiona como acepté en el Plan, §9.4 (a): con el barrido de G5.

---

## Reglas

  - Los documentos markdown de documentación deben estar organizados en secciones jerárquicas. Deben incluir definiciones, explicaciones, ejemplos claros y en cuando sea necesario gráficos mermaid. Debe ser autocontenida y no delta. Los documentos creados deben tener índices.

  - Un documento autocontenido por guía, con su índice y un solo frontmatter. Adentro, el capítulo es la unidad y la sección es el tema, con el id del temario en su título («T-N1.1.2 …») para que el ancla sea estable. Cada tema conserva las siete partes de la plantilla del temario. Lo que una guía toma de otra lo resume en una o dos líneas y remite a su sección dueña: cada tema tiene un solo lugar dueño.

  - Las láminas son la excepción a mermaid. Una por guía, en PNG, con su fuente editable al lado, como la LD-01 de Lab-Documentos, y con su explicación en texto dentro del documento. Se hacen primero, en el trazado. Los diagramas chicos siguen en mermaid.

  - Vos y toda la mesa y sus subagentes debe seguir el concepto a apliciar como estrategia de descomposición conceptual sobre la totalidad del prompt. 

    Identifica y agrupa las ideas que presenten una relación temática, semántica o de  dependencia fuerte, formando núcleos conceptuales coherentes. No fragmentes el  contenido únicamente por extensión o por párrafos: la unidad de segmentación debe
    estar determinada por la afinidad y dependencia entre las ideas.

    Aborda el análisis y la planificación por estos núcleos conceptuales o ejes  temáticos, documentando cada uno en un documento Markdown independiente. Mantén además un documento de cohesión global que describa las relaciones, dependencias, referencias y vínculos existentes entre los distintos núcleos.

    La segmentación debe permitir trabajar cada eje con mayor precisión sin perder  contexto ni relaciones con los demás. Cada núcleo debe poder analizarse, planificarse y validarse de manera relativamente independiente, pero debe conservarse la trazabilidad necesaria para integrarlo posteriormente en una solución global.

    Una vez abordados los distintos núcleos conceptuales, realiza una fase de integración en la que se consoliden sus resultados, se resuelvan dependencias o contradicciones entre ellos y se reconstruya el modelo completo.

    El objetivo de esta estrategia es transformar un prompt de gran volumen y alta  complejidad en un conjunto de unidades conceptuales manejables, manteniendo entre ellas una estructura de cohesión, dependencia y trazabilidad que permita presentar cada eje a la mesa evaluadora y planificadora y, finalmente, integrarlos en un todo coherente.
    
    Para poder cumplir con esta regla aproyate en ir generando registros que puedas retomar y evaluar markdowns en `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion`

  - No inventar información. 

  - Toda afirmación debe estar respaldada por evidencia verificable.

  - «No inventar» alcanza a los frameworks: cada framework, biblioteca o herramienta va con su versión fija, su fuente oficial y la fecha de verificación, en cada sección que lo usa. Se fija la versión con la que corrieron los ejemplos existentes; la vigente entra sólo con una corrida que la verifique. Rige igual en todas las guías, también en la 4 y en la 6. Al escribir cada sección se vuelve a verificar. Lo que no se pudo verificar va «SIN VERIFICAR».

  - Los ejemplos con IA no usan datos reales de SigmaVial ni del organismo. Usan datos inventados del caso de estudio, marcados ILUSTRATIVO.

  - Los ejemplos existentes se citan, no se copian: con su ruta y su revisión, como hace el catálogo del temario. Los que sólo están en el remoto se citan con su commit y su marca, como en el catálogo. Lo que hay que construir se construye en el repo de guías, uno por carpeta, con su salida capturada y el SDK con que se obtuvo, en una rama local y sin push: entra a la rama principal recién cuando pasó la revisión por capítulo y la mía.

  - Los ids del temario no cambian. Un ejemplo que usan dos guías tiene un solo id y un solo tema dueño; no se crean alias. El marco de referencia (escenarios, contextos y actores) es el del temario y se define una sola vez: un escenario nuevo no entra sin pasar antes por mí.

  - La IA local se nombra «servidor Ollama local», o a lo sumo «servidor Ollama hogareño»; nunca «de la casa». Ninguna guía nombra infraestructura propia, ni un servicio ni un host nuestro: cada pasante monta su servicio, y la dirección sale de la configuración. Los ejemplos con IA eligen el modelo por configuración (servidor Ollama local, Gemini en su nivel gratuito o Claude por su API) y nunca usan una suscripción de consumo como motor.

  - En la guía 1, la API se hace con controladores y DTO con su mapeo; Minimal APIs va como contraste, con lo que recomienda Microsoft dicho tal cual.

  - Toda interfaz usa el sistema de diseño V2: el panel, la consola conversacional y, donde aplique, la app móvil.

  - Cada guía va completa. «Esencial», «complementario» y «opcional» son marcas de la ruta de lectura de la PPS, no niveles del tema (las marcas las propuso la mesa, `ENM-C` C-8, y las confirmó la presidencia).

  - Cada concepto se presenta con el método de preguntas y respuestas del temario (§3.1): su pregunta identificadora abre la definición, y la respuesta deja el artefacto que lleva a la pregunta siguiente.

  - Las corridas de código (builds, pruebas, contenedores) siguen la condición de cómputo del temario y van con su turno.

  - Nada de la construcción se publica sin mi revisión.


--- 

## Framework

### Profile

  Aplicar:
  - `/IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`

  El Profile cita su RuleSet con una ruta vieja; el vigente es `/IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md`.
