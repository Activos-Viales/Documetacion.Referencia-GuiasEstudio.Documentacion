# Discusión: el SDD estándar, el SDD del PO y CDD

**Qué es.** Un documento de trabajo, anexo a la devolución 0003 (`20261220-Devolucion-Consultas.md`). Ordena lo que el PO y Mi-Claudia van analizando sobre tres formas de hacer desarrollo guiado por especificaciones:
- la estándar de la industria;
- la que armó el PO;
- CDD, la versión evolucionada de la del PO.

Suma como referencia un método de la industria parecido al del PO, BMAD. Crece a medida que avanza la discusión.

**Cómo empezó.** Fue el domingo 20/12/2026, a pedido del PO, en tres mensajes:
- **16:23:** «esta tablita agrega un documento addicional, que sea Discusión-SDD.md - y agrega esa tabla y lo que vayamos analizando, obviamente anda ordenando las ideas y conceptos».
- **16:25,** sobre CDD: «que sumes en este documento, en una tercera columna a CDD, es privado, pero no importa, esto es academico».
- **16:33,** sobre BMAD: «agrega en el documento una sesion completa sobre esto […] busca referencias, definiciones y ejemplos».

> Lo marcado **[MC]** es análisis de Mi-Claudia, no del PO. Lo marcado **[a verificar]** sale de memoria y falta contrastarlo con la fuente.
> CDD vive en repositorios privados. El PO autorizó citarlo acá porque es un trabajo académico. Este archivo va al respaldo privado y no se publica.

## Índice

1. [Palabras](#1-palabras)
2. [Las tres formas, en pocas líneas](#2-las-tres-formas-en-pocas-líneas)
3. [La tabla comparativa](#3-la-tabla-comparativa)
4. [Dónde nace cada una: el producto o la funcionalidad](#4-dónde-nace-cada-una-el-producto-o-la-funcionalidad)
5. [La crítica «hay que pensar el proyecto entero» y los ciclos de retroalimentación](#5-la-crítica-hay-que-pensar-el-proyecto-entero-y-los-ciclos-de-retroalimentación)
6. [BMAD: un método de la industria parecido](#6-bmad-un-método-de-la-industria-parecido)
7. [El nombre de la variante del PO](#7-el-nombre-de-la-variante-del-po)
8. [Preguntas abiertas](#8-preguntas-abiertas)
9. [Fuentes](#9-fuentes)

## 1. Palabras

- **SDD (desarrollo guiado por especificaciones):** escribir primero lo que el sistema tiene que hacer y después construirlo contrastándolo con eso. En el desarrollo con IA, la especificación es el contrato que guía al agente.
- **Spec:** el documento que dice qué tiene que hacer una funcionalidad y por qué, sin decir cómo.
- **Spec Kit:** la herramienta abierta de GitHub que propone el ciclo estándar: constitución, spec, plan, tareas e implementación. Las guías la estudian en la versión 1.4.9.
- **Constitución:** en Spec Kit, los principios del proyecto. Hay una por proyecto y valen para todas las funcionalidades.
- **Funcionalidad:** una capacidad del sistema que se pide de una vez, como «quiero dar de alta un tramo».
- **Requisito funcional:** una capacidad que el sistema debe tener, dicha sin tecnología. En la spec de Spec Kit lleva un id: `FR-001`, `FR-002`…
- **Producto:** lo que se piensa para cubrir las necesidades de alguien, como un todo integrado, antes de partirlo en funcionalidades.
- **Concepto de producto:** la idea del producto entero, con sus necesidades, ventajas y alternativas.
- **Intake:** el documento de entrada que resume lo que pide quien encarga el producto. En CDD es el «normalizado» firmado.
- **Mapa tradicional (mapa-simple):** el recorrido del desarrollo tradicional con Scrum, del problema al Sprint. Es la base de la guía 3.
- **Orquestar:** decidir qué paso va, en qué orden y cuándo se pasa al siguiente.
- **Categoría:** en el SDD del PO, cada disciplina del desarrollo (necesidades del negocio, especificación funcional, UX, arquitectura, DevOps…), con su carpeta de documentos y su archivo de reglas.
- **CDD:** el método que hizo el PO a partir de su SDD.
- **Corpus:** en CDD, la verdad documental del producto: la visión y los requisitos, cada uno con id, versión, historial y prueba.
- **Requisito (en CDD):** cada cosa verificable del producto, en un archivo propio. La categoría queda en el prefijo: `REQ-EPI-` es una épica, `REQ-HIS-` una historia, `REQ-REG-` una regla y `REQ-ENT-` una entidad.
- **Parcela:** en CDD, una unidad chica de trabajo que agrega requisitos al corpus o les sube la versión, con su plan, su evidencia y su cierre.
- **Lazo:** en CDD, el camino por el que vuelve al corpus lo que aparece trabajando: dudas, hallazgos y cambios.
- **Compuerta:** un chequeo automático que dice PASA o FALLA.
- **K3:** en CDD, una decisión que es del dueño del producto y no se delega.
- **ADR (registro de decisión de arquitectura):** un documento corto que dice una decisión de arquitectura, su contexto y sus consecuencias. Cuando la decisión cambia, no se reescribe: se escribe un ADR nuevo que la reemplaza.
- **PRD (documento de requisitos del producto):** un acuerdo escrito sobre qué tiene que hacer un producto o una funcionalidad.
- **Épica:** un trabajo grande que se parte en historias.
- **Retroalimentación:** volver a una etapa anterior con lo que se aprendió en una posterior, y corregirla.
- **Diseño completo por adelantado:** pensar y especificar todo el sistema antes de construir. En inglés se lo llama *big design up front*, y los métodos ágiles lo critican.
- **Diseño evolutivo:** el diseño que se completa y se corrige mientras se construye, en lugar de cerrarse al principio.

## 2. Las tres formas, en pocas líneas

- **El SDD estándar (Spec Kit).** Es una persona con su agente, una funcionalidad por vez. Se escribe una frase con lo que se quiere, el agente arma la spec, la persona la revisa, y de ahí salen el plan, las tareas y el código. El proyecto crece sumando funcionalidades.
- **El SDD del PO.** Toma el mapa tradicional con Scrum y le agrega un orquestador con agentes y reglas. El PO lo contó así el 9/12: «cuando inicie en el tema, simplemente se me ocurrio tomar ese mapa que te pase y agregarle un orquestado con agentes y reglas, a eso le llame SDD y hice una versión evolucionada llamandole CDD». Está escrito en Lab-Documentos, en la *Metodología de prompting colaborativo para SDD*.
- **CDD.** Es la versión evolucionada del SDD del PO. Su propia documentación dice que «amalgama» tres intentos anteriores:
  - **el SDD por ejemplo:** las categorías ágiles como forma del documento;
  - **el SDD orquestado,** que es el del PO: un orquestador con especialistas y la separación entre las reglas del juego y lo que se especifica;
  - **la spec estándar:** especificaciones que crecen por agregado.

  Lo que CDD suma es la **trazabilidad verificable**: cada frase cita su fuente, cada cambio queda versionado con su motivo, y las compuertas comprueban que coincidan lo dicho, lo especificado y lo hecho.

## 3. La tabla comparativa

| | SDD estándar (Spec Kit) | SDD del PO | CDD |
|---|---|---|---|
| **Alcance** | Una funcionalidad: «quiero que el sistema haga esto» → spec → plan → tareas → código | Todo el producto, con una cadena completa: visión → necesidades del negocio → casos de uso → reglas → decisiones de arquitectura → historias → backlog → plan de sprint → pruebas → CI/CD | Todo el producto: de lo que dice quien pide a un resumen firmado, de ahí a la visión y los requisitos, y después a sprints y parcelas |
| **Dónde nace** (§4) | De una frase que pide una funcionalidad | De las necesidades de alguien y del producto que las cubre: necesidades, ventajas y alternativas | De las fuentes de quien pide (el pedido, notas, capturas, conversaciones), guardadas con versión. Cada frase del planteo cita su fuente |
| **Unidad de especificación** | La funcionalidad (`spec.md`) | El paquete de documentos del producto, ordenado por disciplina | El requisito, con versión, prueba, código y fuente |
| **Agentes** | Uno, el del editor | Doce agentes por disciplina, cada uno dueño de una sección de la documentación: product manager, analista de negocio, analista funcional, arquitecto, scrum master, QA, DevOps, redactor técnico, entre otros | Orquestadores, mesas y comisiones de agentes especializados, que trabajan en parcelas |
| **Quién orquesta** | La persona, que corre los comandos | Un agente estratega que diseña los prompts y evalúa, y otro ejecutor que trabaja en el editor. El equipo humano decide entre los dos: aprueba, rechaza y dice cuándo avanzar | El framework, con pasos fijos (de la fase previa al lazo) y compuertas automáticas. El dueño firma el resumen y toma las decisiones K3 |
| **Trabajo en equipo** | Un desarrollador con su máquina | Montado sobre Scrum: backlog, sprints, definición de listo y de terminado | La base es Scrum: sprints y parcelas, con las decisiones K3 del dueño |
| **Cómo crece** (§5) | De a partes: cada funcionalidad se suma a lo anterior | Al principio, con un intake cerrado. Después, con ciclos de retroalimentación: se vuelve a etapas anteriores y se escriben o extienden ADR, backlog, etc. | Piensa el producto, pero crece por agregado: cada parcela agrega requisitos o les sube la versión, sin reescribir el corpus. Lo que aparece trabajando vuelve por el lazo |
| **La ambigüedad** | La marca `[NEEDS CLARIFICATION]` hasta que se resuelva | La resuelve el especialista de la categoría | Una decisión registrada que cita la fuente. Si es un supuesto, queda marcado con su pregunta abierta |
| **Vuelta al pedido del cliente** | En prosa | Necesidad → caso de uso → regla | Cita literal de la fuente en cada requisito |
| **Atado al código** | Por el plan y las tareas | No | Cada requisito dice qué rutas del código toca, y las compuertas lo comprueban |
| **Si algo cambia** | Una carpeta de funcionalidad nueva | Se retocan varias categorías | Una parcela que sube versiones, con su historial |
| **Método de trabajo** | Los comandos de la herramienta | Un ciclo de seis fases y patrones de prompt: leer antes de actuar, de a uno con confirmación, diagnosticar antes de planificar, corregir desvíos y revisar coherencia antes de cambiar | Una fase previa (relevamiento, integrador y resumen firmado), el trabajo por sprints y parcelas, y un lazo que devuelve al corpus lo que aparece trabajando |
| **Para qué sirve** | Desarrollo, y también pruebas punta a punta | Según el PO (9/12): «el mio esta solo enfocado a creación de proyectos» | Crear productos y hacerlos evolucionar. Lo usan, por ejemplo, Trayecto, RelevamientoVial y DeviceManager |

**En una línea [MC]:**
- **El estándar** es una persona con su agente, por funcionalidad.
- **El del PO** es un equipo de agentes por disciplina que baja todo el producto, de la visión al deploy.
- **CDD** junta las dos cosas: piensa el producto como el del PO, crece por agregado como el estándar, y agrega que todo se pueda verificar contra su fuente.

Los renglones de la ambigüedad, la vuelta al pedido, el código y los cambios salen de la comparación que hace la propia documentación de CDD con un mismo requisito de ejemplo (§9).

## 4. Dónde nace cada una: el producto o la funcionalidad

**Lo que dijo el PO.**
- **16:23:** «vos decis que el spec kit se basa en el spec - el spec nacia del requicito funcional si no mal lo recuerdo, el mio nacia en un concepto de producto, donde se planteaban necedidades , ventajas, alternativas y luego encaraba un marco de preguntas conceptuales dentro del desarrollo agil».
- **16:33:** «pensaba en un producto, que nace de alguien necesidades y que se piensa un producto que supla esas necesidades - y no de funcinalidades sueltas que no estan en principio integradas».

**Lo que dicen las fuentes [MC].**
- **En Spec Kit, la spec nace de una frase que pide una funcionalidad,** no de un requisito funcional suelto. Los requisitos funcionales (`FR-001`…) son una parte de la spec, junto con las historias con prioridad, los escenarios «dado, cuando, entonces», los criterios de éxito y los supuestos. La guía 5 lo resume así: Spec Kit escribe la spec «a partir de una frase, con una plantilla de secciones fijas». Spec Kit pide que la spec diga «el qué y el porqué», que esté escrita para la gente del negocio y que el agente marque lo que no sabe con `[NEEDS CLARIFICATION]`.
- **El recuerdo del PO va bien encaminado:** el centro de la spec son los requisitos funcionales de una funcionalidad. La diferencia es que el punto de partida es la funcionalidad, y los requisitos salen de ella.
- **En el SDD del PO, el punto de partida es el producto.** La fase 1 contextualiza el proyecto entero. La fase 2, «Definición de la idea», es una conversación en la que el agente estratega «cuestiona, propone alternativas, evalúa decisiones de arquitectura», y el equipo aporta ejemplos y restricciones. Recién después se generan los documentos por disciplina, del contexto y las necesidades del negocio hacia abajo.
- **En CDD, el punto de partida son las palabras de quien pide.** Primero se juntan sus fuentes y se arma un planteo en el que cada frase dice de dónde salió. Después viene un documento integrador que el dueño revisa, y un resumen que firma. Ese resumen siembra la visión y los requisitos.

**La diferencia de fondo.**
- **Spec Kit** pregunta «¿qué tiene que hacer esta funcionalidad?». El producto es lo que queda cuando se juntan las funcionalidades.
- **El SDD del PO** pregunta primero «¿quién necesita algo, qué necesita, y qué producto lo cubre?», y después, dentro del marco ágil, «¿qué funcionalidades salen de ahí?». Lo dice el PO: un producto pensado para cubrir necesidades, y no funcionalidades sueltas que al principio no están integradas.
- **CDD** pregunta antes que nada «¿qué dijo exactamente quien pide, y dónde lo dijo?», y no da nada por especificado sin esa cita.

**El centro de cada una.** El PO preguntó a las 16:4x: «el spect kit el centro es la especificacion del requisito- nosotros seria la especificacion del producto?». La respuesta [MC]:

| | Qué se especifica en el centro | Cómo está hecha esa especificación |
|---|---|---|
| **Spec Kit** | La **funcionalidad** (*feature specification*). Los requisitos funcionales son partes de ella | Un `spec.md` por funcionalidad. La constitución es del proyecto, pero son principios, no la especificación del producto |
| **SDD del PO** | **El producto** | Un paquete de documentos por disciplina: visión, necesidades, casos de uso, reglas, arquitectura y backlog. No es un documento, es una cadena |
| **CDD** | **El producto, como un corpus de requisitos** | La visión y cada requisito en su archivo, con versión, prueba, código y fuente. El centro es el producto, y la unidad es el requisito |

Matices:
- En Spec Kit el centro no es «el requisito» suelto, sino la funcionalidad que lo contiene.
- La especificación del producto tiene antecedentes conocidos:
  - el SRS de la ingeniería de requisitos tradicional, que especifica el sistema entero en un documento que se congela;
  - el PRD de BMAD, que su documentación define como «a shared written agreement on what a product or feature must do».
- La diferencia del SDD del PO con el SRS es que su especificación está repartida por disciplina, la mantienen agentes y se corrige con ciclos (§5).
- CDD da un paso más: el producto queda especificado, pero cada pieza es un requisito chico que crece por agregado.

Esto le da peso al nombre «SDD de producto» (§7): el estándar especifica funcionalidades, y el del PO especifica productos.

**Por qué importa [MC].** Con funcionalidades sueltas, la integración aparece tarde: cada spec es coherente consigo misma, pero nadie miró antes si juntas forman un producto que cubre la necesidad. Pensar el producto primero pone esa pregunta al principio. El costo es el riesgo de la sección 5: especificar de más antes de saber.

## 5. La crítica «hay que pensar el proyecto entero» y los ciclos de retroalimentación

### 5.1 La crítica

**Lo que dijo el PO (16:23):** «La critica que me hicieron fue que habia pensarlo entero al proyecto - cosa que el speckit es como se va pensando de apartes y se va sumando».

Lo que la crítica tiene de cierto: pensar y especificar todo el producto antes de construir es el diseño completo por adelantado. Los métodos ágiles lo desaconsejan, porque se decide con poca información y después cuesta cambiar.

### 5.2 Lo que el PO cambió: de un intake cerrado a los ciclos

**Lo que dijo el PO (16:33):** «Fue el error mio al principio, buscaba un documento intake muy cerrado y definidio […] pero despues introdujimos la idea de volver a etapas anteriores, introduciendo ciclos de retroalimentación. y así podiamos escalar el diseño, con la posibilidad de escribir nuevos ADR o extender ADR , backlog , etc».

Ordenado [MC], el recorrido tiene tres momentos:
1. **El intake cerrado.** Al principio se buscaba un documento de entrada completo y definido antes de bajar. Es el punto que la crítica ataca con razón.
2. **Los ciclos de retroalimentación.** Después se aceptó volver a etapas anteriores con lo aprendido en las posteriores. El intake deja de ser un contrato congelado y pasa a ser un punto de partida que se corrige.
3. **El diseño que escala.** Con esos ciclos, el diseño crece sin rehacerse. Se escribe un ADR nuevo cuando aparece una decisión, se extiende uno que se quedó corto, y se suman ítems al backlog.

**Cómo quedó eso en CDD.** La versión evolucionada lo tiene como mecanismo:
- **El lazo:** devuelve al corpus lo que aparece trabajando, sean dudas, hallazgos o cambios.
- **Las parcelas:** agregan requisitos o les suben la versión, con su historial, sin reescribir lo anterior.
- **Las decisiones:** las de peso van como ADR y las menores a un registro, siempre con su fuente.

### 5.3 Por qué los ciclos responden a la crítica [MC]

- **Pensar no es especificar.** Se puede pensar el producto entero, quién lo necesita, qué cubre y qué alternativas tiene, y especificar sólo lo próximo. La visión y el objetivo del producto de Scrum son eso: un nivel de producto que se piensa una vez y se revisa.
- **La lámina de la variante ya lo dibuja.** La LG-05 de la guía 5 se llama «el mapa en dos niveles». Arriba está el producto, como en el mapa tradicional; abajo, cada historia del Sprint se construye con el ciclo de SDD, de a una. O sea, el producto se piensa entero, pero se construye de a partes.
- **Spec Kit tampoco es puro «de a partes».** La constitución es una capa del proyecto entero: se escribe una vez y vale para todas las funcionalidades.
- **La crítica vale contra el intake cerrado, no contra los ciclos.** Con ciclos, lo que se pensó primero se corrige con lo que se aprende construyendo.

### 5.4 Lo que dice la literatura

Son referencias clásicas, citadas de memoria [a verificar los datos exactos de cada una]:
- **Royce (1970), «Managing the Development of Large Software Systems».** Es el artículo que se suele citar como origen de la «cascada», pero el propio Royce advierte que hacer cada etapa una sola vez es riesgoso. Propone iterar entre etapas vecinas y hacer una primera versión para aprender. La cascada estricta es una mala lectura de ese artículo.
- **Boehm (1988), «A Spiral Model of Software Development and Enhancement».** Propone el modelo en espiral: ciclos sucesivos, cada uno con su planificación, su análisis de riesgo, su construcción y su evaluación. Es la retroalimentación hecha método.
- **El Manifiesto Ágil (2001).** Uno de sus valores: «responder al cambio por sobre seguir un plan».
- **Poppendieck y Poppendieck (2003), *Lean Software Development*.** Proponen decidir lo más tarde posible, en el «último momento responsable», cuando hay más información.
- **Fowler (2004), «Is Design Dead?».** Contrapone el diseño planificado y el evolutivo, y defiende un poco de diseño al principio, el suficiente, que después se mejora.
- **Nygard (2011), «Documenting Architecture Decisions».** Propone los ADR. Cada uno tiene un estado (propuesto, aceptado, obsoleto, reemplazado) y no se reescribe: si la decisión cambia, se escribe otro que lo reemplaza. Es exactamente «escribir nuevos ADR o extender ADR».
- **Ford, Parsons y Kua (2017), *Building Evolutionary Architectures*.** Plantean la arquitectura evolutiva, que se diseña para cambiar de forma guiada, con chequeos automáticos que vigilan que las propiedades importantes se mantengan. En CDD, las compuertas cumplen un papel parecido.
- **Böckeler**, citada en la lámina LG-05. Distingue tres niveles de SDD:
  - **spec-first:** la spec guía y después se descarta;
  - **spec-anchored:** la spec vive con el código;
  - **spec-as-source:** la spec es la fuente y el código se genera.

  CDD, con requisitos versionados atados al código, está en el segundo nivel.

### 5.5 Cómo lo describe el PO, y lo que hay que precisar

**Lo que dijo el PO (16:4x):**

> «claro, nace desde las necesidades, seria como el objetivo del producto […] lo vi mas del producto como objetivo a cubrir una necedidad especifica. tambien me parecio bien aplicar metodos agiles integrados con otros de forma telogocia, y esta pensado en tres lineas - una es la autodocumentación, el autocodeo con orquestado autonomo (en lo posible, siempre hay interversion humana, pero minima.)
>
> partiendo de un documento donde se plantea el producto , y que pretende, y los conocimientos constructivos de un producto similar , - los agentes orquestadores construyen una especificación basado en metodos agiles tradicionales completa y luego codean esa especificación.
>
> a mi me parecio - y anda corrigiendo mis conceptos, porque sino van a quedar como referencias, no las tome validas, contrastalas y arreglalas, - que el spec kit es mas dinamico, es como se plantea un requerimiento y se va trabajando - cosa que el mio no es tan así , aunque el metodo agil decis que no es así, pero viene porque el documental plantea todo la problematica y luegos los agentes que internvienen saben como diseñar y plantear una propuesta funcional»

**El recorrido del SDD del PO, ordenado [MC]:**
1. **La entrada:** un documento que plantea el producto, qué pretende y qué necesidad cubre, junto con los conocimientos de cómo se construyó un producto parecido.
2. **La especificación:** los agentes orquestadores arman, con los artefactos de Scrum, una especificación completa del producto.
3. **El código:** después, los agentes codifican esa especificación.
4. **La persona:** interviene lo mínimo posible, pero siempre interviene.

**Lo que dijo el PO, contrastado [MC].** Pidió que se corrijan sus conceptos, para que no queden como referencia sin verificar.

| Lo que dijo el PO | Qué dicen la literatura o el material | Precisión |
|---|---|---|
| «nace desde las necesidades, seria como el objetivo del producto» | En la Guía de Scrum (2020), el objetivo del producto es «un estado futuro del producto» que el equipo usa como meta para planificar. La necesidad está antes: es el problema que el producto viene a resolver | **Casi.** La necesidad es el punto de partida; el objetivo del producto es el estado futuro del producto que la cubre. El SDD del PO nace de la necesidad y se orienta al objetivo del producto |
| «metodos agiles integrados con otros de forma telogocia» | «Teleológico» quiere decir orientado a un fin. En ingeniería de requisitos hay una escuela con esa idea, la **ingeniería de requisitos orientada a objetivos** (en inglés, GORE). En ella los requisitos se deducen de los objetivos, con métodos como KAOS e i*. Una referencia es van Lamsweerde (2001) [a verificar] | **La palabra es correcta.** El nombre académico más cercano es «orientado a objetivos» |
| «metodos agiles tradicionales» | La literatura opone ágil y tradicional. Boehm y Turner (2003) hablan de métodos ágiles frente a métodos guiados por el plan [a verificar]. La guía 3 usa «tradicional» en dos sentidos, definir todo al inicio o la línea B (sin SDD), y advierte no confundirlos (T-N7.1.3) | **Conviene no decir «ágiles tradicionales»,** porque suena a contradicción. Mejor «con Scrum» o «ágiles, sin IA» |
| «autodocumentación» | En la literatura, el «código autodocumentado» es el código que se entiende sin comentarios: es otra cosa | **El nombre preciso** es «documentación generada por agentes» o «generación automática de documentación» |
| «autocodeo con orquestado autonomo» | Se habla de generación de código por agentes y de orquestación de agentes. A que una persona apruebe en los puntos clave se lo llama tener al humano en el circuito (*human-in-the-loop*) | **Nombres precisos:** generación de código por agentes, y orquestación autónoma con la persona en el circuito |
| «tres lineas» | En el mensaje aparecen la documentación generada, el código generado y la orquestación autónoma | **Si la orquestación es la tercera, son esas tres.** Falta que el PO lo confirme (§8) |
| «los conocimientos constructivos de un producto similar» | Se parece a reutilizar una arquitectura de referencia o una plantilla de proyecto. La fase 1 de su metodología usa la documentación de un proyecto existente «como plantilla para un nuevo proyecto». En CDD eso pasó a ser **conocimientos** que los agentes cargan | **Nombre preciso:** arquitectura de referencia o plantilla de producto |
| «el spec kit es mas dinamico, es como se plantea un requerimiento y se va trabajando» | Spec Kit trabaja una funcionalidad por vez y la especifica cuando hace falta. Pero dentro de cada funcionalidad el ciclo es en orden: especificar, planificar, partir en tareas, implementar, con una revisión de la persona entre paso y paso | **Correcto a grandes rasgos.** Lo dinámico es elegir la próxima funcionalidad, no el ciclo de cada una |
| «el mio no es tan así, aunque el metodo agil decis que no es así» | Lo que hace ágil a un proceso no son sus artefactos (backlog, sprints) sino los ciclos entre construir y especificar. El Manifiesto Ágil pone primero «responder al cambio» y el «software funcionando» | **Tiene razón, y me corrijo.** El SDD del PO en su forma original arma la especificación completa y después codifica. Usa los artefactos de Scrum, pero el flujo es primero el plan. Lo ágil le llega con los ciclos de retroalimentación (§5.2), que en CDD son el lazo y las parcelas |
| «el documental plantea todo la problematica y luegos los agentes […] saben como diseñar y plantear una propuesta funcional» | Es la fuerza del método: los agentes tienen conocimiento de diseño y proponen. El riesgo es el que la guía 5 marca en Spec Kit: lo que el documento no dice, el agente lo completa con un supuesto, y lo supuesto se lee igual que lo decidido | **Precisión:** la calidad depende del documento de entrada. Spec Kit marca los huecos con `[NEEDS CLARIFICATION]` y CDD cita la fuente de cada frase; el SDD original no tenía una marca así |

**Corrección mía:** en §5.3 dije que pensar el producto no obliga a especificarlo entero. Vale como principio, pero el SDD original del PO sí lo especificaba entero antes de codificar. La respuesta a la crítica está en los ciclos y en CDD, no en el SDD original.

## 6. BMAD: un método de la industria parecido

### 6.1 Qué es

**Definición.** BMAD Method se presenta en su README como «Agile AI-Driven Development — turn an idea or change request into working software without giving up the thinking»: desarrollo ágil guiado por IA, que convierte una idea o un pedido de cambio en software que funciona, sin renunciar a pensar. Su portada lo resume así: «Turn ideas into software. At any scale.»

**Cómo funciona.** Es un conjunto de roles y flujos escritos como skills, es decir, instrucciones con nombre que un agente de código carga. Funciona sobre Claude Code, Codex o Cursor, entre otros. Lo mantiene BMad Code, es de código abierto, tiene licencia MIT y vive en el repositorio `bmad-code-org/BMAD-METHOD`.

**Qué no es** (guía 4, T-N11.5.1):
- No es un agente de código: no ejecuta un modelo ni trae herramientas propias.
- No es un equipo de subagentes con un orquestador: los roles los adopta el mismo agente de código, de a uno, cuando la persona los llama.
- No es Scrum, aunque use nombres de roles parecidos.

**Versión.** La documentación actual habla de la v7. La guía 4 de los estudiantes instaló y estudió la 7.2.1; la v6.12 quedó como versión vieja, sólo con arreglos.

### 6.2 Los roles y el recorrido

**Los roles,** según el README y la documentación de la v7, en el orden del recorrido completo:

| Rol | Persona | Qué hace |
|---|---|---|
| Analista de negocio | Mary | Aclara el pedido |
| Product manager | John | Escribe el PRD, «a shared written agreement on what a product or feature must do» |
| Diseñadora de UX | Sally | Diseña la experiencia; produce `DESIGN.md`, `EXPERIENCE.md` y `BRAND.md` |
| Arquitecto | Winston | Escribe la arquitectura compartida, los ADR y los contratos de la API |
| Product owner | Sofia | Mide el tamaño, escribe la iniciativa o la épica y la parte en historias, en un árbol de tickets |
| Desarrolladora | Amelia | Construye y verifica |

Por encima de todos está el agente `bmad`, el «Chief of Staff», que coordina qué correr después. El README lo resume así: «Mary to clarify, John, Sally, and Winston to plan and design, Sofia to slice, and Amelia to build and verify».

**Lo importante: no siempre planifica todo.** BMAD se adapta al tamaño del trabajo:
- **Los cambios chicos van directo a construir:** «Small changes go straight to build», sin documentos de planificación.
- **Los grandes suman especificaciones compartidas:** «larger initiatives scale into shared specs, UX, architecture, and tickets when the work needs them».
- **Hay cuatro caminos de desarrollo:** trivial, una sesión, del tamaño de una épica y del tamaño de un proyecto. Todos usan el mismo patrón de entrega, y los más grandes «add context and repeat smaller units».
- **El criterio para elegir el camino** («Size and Stakes»): el alcance y el acoplamiento deciden cuántas historias o épicas hacen falta. Lo que está en juego decide cuánto se planifica y se aprueba al principio.
- **El orden no es obligatorio:** «The activities are not a sequence». El recorrido de izquierda a derecha es lo habitual, pero se puede entrar por cualquier actividad.
- **Cada épica se planifica justo antes de construirla** (*epic inception*). Las épicas que vienen después quedan livianas hasta que les toca.

**Corrección [MC]:** antes dije de memoria que BMAD «primero planifica con roles el producto entero y después baja a historias». Eso vale sólo para el trabajo del tamaño de un proyecto. En la v7, cuánto se planifica depende del tamaño y de lo que está en juego.

### 6.3 Cómo vuelve atrás

BMAD tiene ciclos de retroalimentación escritos:
- **Un cambio a mitad de camino** se le plantea a Sofia: «this changed, what now». Ella revisa la especificación, las historias y los documentos afectados, y propone opciones: ajustar las historias que faltan, agregar una de seguimiento, revertir código o recortar alcance. Decide la persona: «You make the call».
- **Si el cambio invalida el PRD, la UX o la arquitectura,** primero lo actualiza el rol dueño de ese documento (John, Sally o Winston) y después Sofia replanifica. Los cambios quedan como decisiones con fecha.
- **Lo terminado no se reescribe:** «Finished stories are never silently rewritten; they stay as the historical record while a new story carries the change».
- **Al cerrar una épica hay una retrospectiva,** con veredicto: aceptada, aceptada con pendientes o rechazada. Lo diferido va a una lista que se revisa antes de la épica siguiente, y las lecciones al `AGENTS.md`.
- **«Aprender y ajustar» vuelve a planificar:** «Learn and adjust returns to Plan for the next epic or a replan».

### 6.4 Comparación con el SDD del PO y con CDD [MC]

| | SDD del PO | CDD | BMAD v7 |
|---|---|---|---|
| **Roles** | Doce agentes por disciplina, cada uno dueño de una sección de documentos | Orquestadores, mesas y comisiones | Seis roles con nombre de persona, que adopta un mismo agente de código, de a uno |
| **Quién decide** | El equipo humano, entre el estratega y el ejecutor | El dueño, con las decisiones K3 y la firma del resumen | La persona: «You make the call» |
| **Dónde nace** | En el producto y sus necesidades | En las palabras citadas de quien pide | En una idea o un pedido de cambio, de cualquier tamaño |
| **Cuánto planifica antes** | Todo el producto; al principio, con un intake cerrado | La visión y los requisitos sembrados del resumen firmado; después, por parcelas | Según el tamaño y lo que está en juego: nada para lo trivial, PRD, UX y arquitectura para un proyecto |
| **Cómo vuelve atrás** | Ciclos de retroalimentación: ADR nuevos o extendidos, backlog | El lazo y las parcelas que suben versiones | Sofia replanifica; el rol dueño actualiza su documento; retrospectiva por épica |
| **Lo hecho, si cambia** | Se retocan las categorías | Sube la versión del requisito, con historial | Una historia nueva lleva el cambio; la terminada queda como registro |
| **Decisiones de arquitectura** | ADR | ADR y un registro de decisiones menores | ADR que escribe Winston |
| **Verificación automática** | No | Las compuertas | No aparece en las fuentes leídas |

**Lo que se parece:**
- Los tres reparten el trabajo en roles especializados.
- Los tres piensan más allá de la funcionalidad suelta cuando el trabajo es grande.
- Los tres usan ADR.
- Los tres aceptan volver atrás sin borrar lo anterior.

**Lo que BMAD aporta a la discusión: la medida.** Decide cuánto pensar antes según el tamaño y lo que está en juego. Esa es una respuesta posible a la crítica: pensar el producto entero cuando el trabajo es del tamaño de un producto, y no cuando es un cambio chico.

**Lo que CDD tiene y BMAD no muestra en las fuentes leídas:** la cita de la fuente en cada requisito y las compuertas automáticas.

### 6.5 Un ejemplo: el mismo pedido en los dos tamaños [MC]

Se usa el pedido que usa la documentación de CDD: «una lista de las localidades que mi equipo pueda cargar, corregir y borrar», sin dos localidades iguales escritas distinto. El recorrido es ilustrativo, armado con la documentación de BMAD, y no se corrió.

1. **Si es un cambio chico en un sistema que ya existe** (por ejemplo, sumar el chequeo de duplicados a un alta que ya anda): va directo a Amelia. Ella construye y verifica el chequeo en una sesión, sin PRD ni arquitectura.
2. **Si es parte de un producto nuevo:**
   - Mary aclara qué quiere decir «escrita distinto»: mayúsculas, tildes o espacios.
   - John escribe el PRD del catálogo de localidades.
   - Winston decide dónde vive la regla de unicidad y lo deja en un ADR.
   - Sofia lo parte en una épica, «Catálogo de localidades», con historias: alta, edición, baja y rechazo del duplicado, cada una con sus criterios.
   - Amelia construye historia por historia.
   - Si a mitad de camino se suma un campo, Sofia replanifica: agrega una historia nueva y la terminada queda como está.

**El mismo pedido en las otras tres formas** está en la documentación de CDD, §3: Spec Kit lo escribe en una spec con `FR-002`, el SDD del PO en una regla `RN-00001` dentro de la especificación funcional, y CDD en un requisito `REQ-REG-Localidad-Duplicado` con su cita.

## 7. El nombre de la variante del PO

**Qué pasa.** La variante del PO tiene tres nombres en el material, y ninguno sale de una decisión suya:
- **«SDD continuo»** está en la lámina LG-05 publicada. Activos-Viales lo tomó el 9/12 de la frase del PO «dejala continua», que leyó como nombre. Ellos mismos lo reconocen como una inferencia.
- **«SDD por categorías»** está en la tabla comparativa del material de CDD.
- **«SDD orquestado»** está en el fundamento del material de CDD: es el segundo de los tres intentos que CDD amalgama.

**Opciones según lo que la distingue [MC]:**
1. **«SDD orquestado»:** ya está en el material de CDD y dice lo mismo que el PO: «agregarle un orquestado con agentes y reglas».
2. **«SDD de producto»:** nace del producto y de las necesidades, no de la funcionalidad (§4). Con lo que dijo el PO a las 16:33, es el rasgo que él mismo pone primero.
3. **«SDD por disciplinas»:** nombra los agentes por especialidad.
4. **«SDD en dos niveles»:** lo que dibuja la lámina (§5.3).

**Dos más que propuso el PO (16:4x):** «digo, que le valdria mas el nombre de SDD scrum , jaja? si queres?» y «o SDD agil?». Análisis [MC]:
- **«SDD ágil» confunde.** Por §5.5, el SDD original no es ágil en su flujo: arma la especificación completa y después codifica. Además, «ágil» no lo distingue de los otros: BMAD se presenta como «Agile AI-Driven Development», y Spec Kit trabaja de a una funcionalidad.
- **«SDD sobre Scrum» es exacto.** Toma el mapa de Scrum y le agrega la orquestación de agentes, y usa sus artefactos: backlog, sprints y definición de listo y de terminado. Para un estudiante, conecta la guía 3 (Scrum) con la guía 5 (SDD). Lo que no dice es que nace del producto ni que reparte el trabajo por disciplina. Se lee mejor «SDD sobre Scrum» que «SDD Scrum».

**Lo que sigue.** Con el nombre que elija el PO, Activos-Viales planifica cómo corregirlo en todos lados: la lámina, la guía 5, el complemento de CDD y la tabla de CDD.

**Respuesta del PO.**
- **16:48:** «me gusto lo de SDD agil, aunque en la practica no es tan agil, pero si usa metodos agiles los agentes que intervienen».
- **16:48,** al cerrar: «si queda sdd agil, me gusto».

**Decidido: «SDD ágil».** Antes de que eligiera, Mi-Claudia le planteó dos cosas: el riesgo de que un estudiante lea que Spec Kit no es ágil, y la alternativa «SDD con métodos ágiles». El PO eligió «SDD ágil». La razón que da es que los agentes que intervienen usan métodos ágiles. Activos-Viales planifica la corrección en la lámina LG-05, la guía 5, el complemento de CDD y la presentación 001, y CDD en su material privado.

## 8. Preguntas abiertas

1. ~~¿Qué nombre lleva la variante del PO? (§7)~~ Decidido: «SDD ágil» (16:48).
2. ¿El «marco de preguntas conceptuales dentro del desarrollo ágil» del SDD del PO está escrito en algún documento? Si está, conviene citarlo acá.
3. ¿Los ciclos de retroalimentación del SDD del PO (§5.2) quedaron escritos en la metodología de Lab-Documentos, o sólo en CDD? En la versión leída aparecen la fase de coherencia y los patrones de corrección de desvío, pero no la vuelta a etapas anteriores como regla.
4. ¿La medida de BMAD, que planifica según el tamaño y lo que está en juego, sirve para CDD? Hoy CDD siempre pasa por la fase previa y el resumen firmado, aun para un cambio chico [a verificar en el framework].
5. **Los casos de uso** (fila #768) recorren las formas de manera distinta:
   - en el SDD del PO son un eslabón de la cadena (CU-XX), con sus reglas de negocio;
   - en CDD pasaron a ser historias colgadas de una épica, con escenarios y criterios;
   - en Spec Kit no existen como tales;
   - en BMAD no aparecen en las fuentes leídas: John escribe el PRD y Sofia las historias.

   Las guías hoy no los enseñan como técnica de diseño; el PO pidió que vayan en la guía 3. ¿La discusión de ese tema se suma acá?

## 9. Fuentes

**Propias:**
- **SDD del PO:** `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md`: §2 y §3 (los dos agentes y el equipo humano), §4 (las seis fases), §5 (los patrones), §6 (los doce agentes por disciplina) y §12 (la cadena de trazabilidad).
- **CDD:** `IA/CDD/IA.CDD.Documentacion/Guides/Driven-Development/Driven-Development-Methodology-And-Architecture.md` (repositorio privado):
  - §1.2, el fundamento: los tres intentos y la amalgama;
  - §1.3 y §1.4, la arquitectura y el recorrido, con el lazo;
  - §2, «Si venís del SDD», cómo pasa cada categoría del SDD a CDD;
  - §3, cuatro metodologías con un mismo requisito y su tabla de comparación.
- **Spec Kit en las guías:** `Documetacion.Referencia-GuiasEstudio/Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md`, T-N8.2.2 «Specify», y `Plantilla-Spec.md`, con la plantilla de la spec y sus `FR-###`. Versión estudiada: Spec Kit 1.4.9.
- **BMAD en las guías:** `Documetacion.Referencia-GuiasEstudio/Guias/04-Agentes/Agentes.md`, T-N11.5.1 «BMAD Method», con la 7.2.1 instalada y corrida en EJ-N11.13.
- **La lámina LG-05:** en la carpeta de la guía 5, `LG-05.def.json`, «Variante: SDD continuo · el mapa en dos niveles».
- **Los dichos del PO del 9/12:** citados en la carta 028 de la mesa de las guías, `PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/028-carta-rediseno-guia-5-sdd-estandar.md`, §0 y §1.
- **El origen de «SDD continuo»:** la carta 037, decisión 6, y la respuesta de Activos-Viales del 20/12.

**BMAD, leídas el 20/12/2026:**
- Portada de la documentación: https://docs.bmad-method.org/
- README: https://github.com/bmad-code-org/BMAD-METHOD
- «How BMad Works»: https://docs.bmad-method.org/start/how-bmad-works/
- «Learn and Adjust»: https://docs.bmad-method.org/learn/learn-and-adjust/
- Los agentes: https://docs.bmad-method.org/agents/agents/

**Literatura** (de memoria; falta verificar los datos exactos):
- Royce, W. W. (1970). «Managing the Development of Large Software Systems». *Proceedings of IEEE WESCON*.
- Boehm, B. (1988). «A Spiral Model of Software Development and Enhancement». *IEEE Computer*, 21(5).
- Beck, K. y otros (2001). *Manifesto for Agile Software Development*. agilemanifesto.org.
- Poppendieck, M. y Poppendieck, T. (2003). *Lean Software Development: An Agile Toolkit*. Addison-Wesley.
- Fowler, M. (2004). «Is Design Dead?». martinfowler.com.
- Nygard, M. (2011). «Documenting Architecture Decisions». cognitect.com.
- Ford, N., Parsons, R. y Kua, P. (2017). *Building Evolutionary Architectures*. O'Reilly.
- Böckeler, B., sobre los niveles de SDD, citada en la LG-05 de la guía 5.
