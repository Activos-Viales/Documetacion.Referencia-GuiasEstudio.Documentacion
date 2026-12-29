Método: copia literal del archivo de quien pidió, antes de editarlo (folio 011 §5, punto 6)
Fecha-hora: 2026-12-08T01:21-03:00
Quién: presidencia de la mesa
Origen: PROMPTs/DEVs/Features/Crear-Temario/Redaccion-Guias-Y-Ejemplos.md (sha256 2297066140f9f53c)

---

 # Tool-Prompt — Redactar guias y ejemplos 

> **Invocación**:
> - Leer y ejecutar `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/Redaccion-Guias-Y-Ejemplos.md`
>
> **Overview**: Crear Temario - Guías - Ejemplos

---

## Contexto

 Leer  `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`
  

---

## Solicitudes

  
  - Crear una guía de temas , con sus unidades, descripción de cada tema, cada unidad debe agruparse por su tema nucleo conceptual. Se puede partir desde el `Temario tentativo` . Elaborar un caso de estudio integrador basado en `Caso de estudio integrador tentativo`. El `Caso de estudio integrador tentativo` es una propuesta de ejemplos, se debe estudiar para que cumpla fines academicos y se desprenda de esta idea el árbol de ejemplos en base a este usandolo como tematica, la mesa debe diseñar la aplicación  y el servicio completa y operativa.

  - Crear la aplicación demo y consecuentemente determinar los ejemplos necesarios.

  - Realizar una revisión generalizada y plantear planes de integración y revisión, reedición del material, relectura y retrabajo de todo el material. Se debe buscar integrar correctamente todo el material.

  - Tener en cuenta que en principio este grupo de trabajo desarrollará las bases del desarrollo, pero se plantea dejar las bases para grupos posteriores.

  - Vas a tener que tener especial cuidado en la cuestión de métodos ágiles , y tecnicas scrum, casos de usos, ahi tenes que consultar fuentes externas como se piensan , como se trabaja con los requerimietnos y se van traduciendo y gestionando estos requerimientos mediantes estas tencias hacia la materializacion del proyecto en código, como se crean las capas a partir de esta documentación de diseño y gestión. Así que ahi plantea ejemplos muy concretos que permitan significar de manera tangible y práctica esos conceptos tremendamente abstractos. Consulta las fuentes de los autores. Quiero que tengas en cuenta este grafico como pilar de trabajo: `/GROUPs/Activo-Viales/Guias-Y-Ejemplos/Guias-Y-Ejemplos.Documentacion/PROMPTs/Crear-Temario-Guias-Ejemplos/INPUTs/mapa-simple.bmp`

  - Crea una mesa de expertos basado en los conocimientos conocimiento: `/IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md` y `IA/IA.Knowledge.Base/Knowledges/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md`, revisar lo detallado en la sección de contexto, trabajar en el temario, y proponer en base al Temario elaborado un caso de estudio. 
   
    Vas a necesitar incluir en la mesa expertos referentes en .NET, Metodologias agiles, especialistas en conteneidos académicos, devops, QAs, Diseñadores web, especialistas en experiencia de usuario y flujo de usuario, Editores de material bibliografico y editores de libros, revisores, coordinadores y productores que coordinen y gestionen los flujos de actividades y evaluación del material. A la mesa presentale el contexto, objetivos y las soliticitudes junto con las reglas dadas. La mesa debería abrir los expedientes si se requiere tal seguimiento.

  - Los documentos los podes ir organizando por el temario como un documento, y luego los diferentes documetnos por tema especifico.

---

## Reglas

  - Los documentos markdown de documentación deben estar organizados en secciones jerárquicas. Deben incluir definiciones, explicaciones, ejemplos claros y en cuando sea necesario gráficos mermaid. Debe ser autocontenida y no delta. Los documentos creados deben tener índices.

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


--- 

## Framework

### Profile

  Aplicar:
  - `/IA/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`