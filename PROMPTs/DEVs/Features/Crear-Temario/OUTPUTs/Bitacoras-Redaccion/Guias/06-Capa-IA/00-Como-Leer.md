<a id="g6-como-leer"></a>
## Cómo leer esta guía

Sin marca PPS: este capítulo no es una unidad del temario ni es dueño de ningún tema. Se lee antes del capítulo 1, en cualquier ruta.<!-- etapa 6: TR-G6 §2, «Apertura de la guía» -->

**Qué es.** La guía 6 enseña la capa de IA de una aplicación .NET y las aplicaciones conversacionales: cómo se le suma a la aplicación de la guía 1 un **asistente conversacional**, un programa que conversa con la persona en lenguaje natural, y cómo se lo defiende pieza por pieza. Es complementaria de la guía 1: acá la IA vive **dentro** de la aplicación, como una parte más del software, mientras que en la guía 5 la IA ayuda a construirla. El recorrido empieza por una pregunta que puede terminar en «no»: ¿hace falta un modelo? Si hace falta, el lector lo ubica detrás de una interfaz propia, diseña la conversación antes del código, monta la consola en el panel con sus estados, cambia de proveedor sólo por configuración, decide qué sabe el modelo y qué puede hacer, con aprobación y con el autor tomado de la identidad, prueba sin modelo y mide la conducta con el modelo, y deja escritas las decisiones y los riesgos. Este capítulo no enseña un tema: dice cómo está armada la guía.

**Para quién.** El practicante de la práctica profesional supervisada (PPS), de cualquiera de los tres perfiles del Plan de Trabajo (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), que integra IA en la aplicación. La recorre entera la ruta RL-3, la del grupo que integra IA: guías 1, 2, 4 y 6, más [U-N7.3](#u-n7-3)<!-- etapa 6 --> de la guía 3 antes de [U-N12.2](#u-n12-2). Quien entra por una pregunta (RL-5) va directo a la sección que la responde, con la lista de 0.2. Las rutas RL-1 y RL-2 sólo llegan a [T-N12.3.5](#t-n12-3-5), desde la guía 4, para montar el servidor Ollama local. Las rutas de lectura están en el [Marco de referencia, §8](#mr-lectura)<!-- etapa 6 -->. En los ejemplos, el usuario del asistente es el **inspector**, de consulta (nivel 1) o de carga (nivel 2); el nombre es ILUSTRATIVO.

**Qué deja.** Un asistente de inspección dentro de la aplicación de la guía 1, que se puede defender ante un compañero con seis artefactos: la decisión de si hace falta un modelo ([U-N12.1](#u-n12-1)), el mapa conversacional ([U-N12.2](#u-n12-2)), la tabla de estados de la consola ([U-N12.9](#u-n12-9)), la batería de aceptación firmada ([U-N12.6](#u-n12-6)), la ficha de riesgo y los registros de decisión ([U-N12.7](#u-n12-7)), y la tabla de lo que cambió en la aplicación ([U-N12.8](#u-n12-8)). El ejemplo integrador es EJ-N12.I.

**Qué hay que saber antes.**
- **Guía 1:** las capas y la regla de dependencia ([U-N1.2](#u-n1-2)<!-- etapa 6 -->), la inyección ([U-N1.3](#u-n1-3)<!-- etapa 6 -->), el dominio y el caso de uso ([U-N1.4](#u-n1-4)<!-- etapa 6 --> y [U-N1.5](#u-n1-5)<!-- etapa 6 -->), los registros de decisión ([U-N1.7](#u-n1-7)<!-- etapa 6 -->), `Program.cs` ([U-N1.10](#u-n1-10)<!-- etapa 6 -->), el repositorio ([U-N2.1](#u-n2-1)<!-- etapa 6 -->), los niveles, los secretos y el autor desde la identidad ([U-N3.4](#u-n3-4)<!-- etapa 6 --> a [U-N3.6](#u-n3-6)<!-- etapa 6 -->), y el panel con su sistema de diseño V2 ([U-N4.1](#u-n4-1)<!-- etapa 6 -->, [U-N4.2](#u-n4-2)<!-- etapa 6 -->, [U-N4.4](#u-n4-4)<!-- etapa 6 -->, [U-N4.7](#u-n4-7)<!-- etapa 6 --> y [U-N4.9](#u-n4-9)<!-- etapa 6 -->).
- **Guía 2:** los dobles de prueba ([U-N5.2](#u-n5-2)<!-- etapa 6 -->) y la integración en proceso ([U-N5.3](#u-n5-3)<!-- etapa 6 -->).
- **Guía 3:** las historias y sus criterios ([U-N7.3](#u-n7-3)<!-- etapa 6 -->), antes de [U-N12.2](#u-n12-2).
- **Guía 4:** modelo, contexto y herramienta ([U-N11.1](#u-n11-1)<!-- etapa 6 -->), agente y escalera de agencia ([U-N11.2](#u-n11-2)<!-- etapa 6 -->), MCP ([T-N11.3.3](#t-n11-3-3)<!-- etapa 6 -->) y el ejemplo común del asistente de inspección ([T-N11.6.1](#t-n11-6-1)<!-- etapa 6 -->).
- **Complemento de Entorno:** contenedores ([U-N6.2](#u-n6-2)<!-- etapa 6 -->), para montar el servidor Ollama local; de lectura, Compose ([U-N6.5](#u-n6-5)<!-- etapa 6 -->).
- **De lectura, sólo en la línea C:** la matriz criterio → prueba de la guía 5 ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

<a id="g6-como-leer-1"></a>
### 0.1 La lámina

![Guía 6 · La IA dentro de la aplicación vial](Lamina-Capa-IA.png)<!-- etapa 6: LG-06 2.1, OUTPUTs/Laminas/LG-06-Capa-IA/LG-06.png, con su LG-06.def.json -->

La lámina es una pizarra de la guía entera, para tenerla a mano mientras se lee. Debajo del título va la frase del arco: «cómo se le suma a la aplicación de la guía 1 un asistente conversacional que se puede defender pieza por pieza». Después vienen tres partes.

**La entrada.** A la izquierda, el inspector. Al centro, el turno de una conversación, de punta a punta: «inspector → consola → anillos → caso de uso o redacción → respuesta con rótulo de origen». Los anillos son la frontera de lo que el asistente contesta, deriva o rechaza ([T-N12.2.2](#t-n12-2-2)); el rótulo de origen dice si la respuesta es fija o la redactó el modelo ([T-N12.9.1](#t-n12-9-1)). A la derecha, cómo se lee la lámina, y una nota: «Datos inventados · todo corre también sin modelo».

**Los nueve pasos.** Uno por capítulo, en el orden de lectura, de arriba abajo. Cada paso tiene tres columnas:
- **Izquierda:** el nombre del paso, su id y la pregunta que responde; debajo, sus temas, cada uno con una línea «qué es · no es».
- **Centro, en caja gris:** el artefacto que deja el paso, con sus campos, y la flecha al paso siguiente. Algunos pasos se abren en ramas: en el paso 1, «No: una pantalla o una función sin modelo», a trazos, que termina ahí, y «Sí: la llamada vive detrás de un puerto propio»; en el paso 4, los tres proveedores; en el paso 5, la escalera de conocimiento; en el paso 6, sólo lectura o escritura; en el paso 7, garantía o conducta.
- **Derecha:** un ejemplo del caso vial, entre comillas y con su marca ILUSTRATIVO; un par «malo frente a bueno»; y las remisiones a otras guías, como «→ guía 1, U-N1.2 · U-N1.3 · U-N1.5», que dicen dónde se explica algo que el paso sólo nombra.

**La vuelta y el ecosistema.** Al pie de los pasos, «Medición en uso (etapa 7 del CDF)», con una flecha por el borde derecho que sube hasta el paso 2: lo que la medición muestra, como preguntas sin respuesta o pedidos fuera de alcance, vuelve al mapa de anillos, y la frontera se corre ([T-N12.2.1](#t-n12-2-1)). Debajo, la zona «Tu ecosistema de IA local», que abre con «¿Está listo mi servidor?» y resume [T-N12.3.5](#t-n12-3-5) y [T-N12.3.6](#t-n12-3-6): qué modelo entra en la máquina, qué servicios se montan, quién llega al servidor y por qué puerta, cómo se sabe que está listo y qué tan rápido responde, medido en la máquina de cada uno. El cierre dice lo que queda fuera de la guía (entrenar modelos, marcos que no son .NET, datos reales) y explica las siglas.

**Lámina complementaria, LG-06E.**

![LG-06E](LG-06E-pantalla.png)

Es el póster «Embeddings y búsqueda vectorial en .NET», el panorama de [T-N12.4.3](#t-n12-4-3) a [T-N12.4.5](#t-n12-4-5): dos modelos, el de embeddings que da los vectores y el de chat que redacta; dos caminos, Indexar y Preguntar, que salen del mismo modelo de embeddings y se encuentran en la tabla donde viven los vectores, con el permiso en medio; las cuatro maneras de guardar los vectores con sus cinco criterios; la fusión por puesto; las reglas que fija el código, lo que se mide y lo que queda SIN VERIFICAR. Viene del paso 5 de la LG-06, «RAG con citas (fragmentos)».

Archivos: [LG-06E-pantalla.png](LG-06E-pantalla.png) (pantalla), [LG-06E.png](LG-06E.png) (impresión), [LG-06E.svg](LG-06E.svg) y su definición, [LG-06E.def.json](LG-06E.def.json). Toda corrección va en la definición; el generador está en [`tools/laminas/`](../../tools/laminas/).

<a id="g6-como-leer-2"></a>
### 0.2 El orden de lectura y los ids

**Los números de los ids no son el orden.** Los capítulos tienen el id de su unidad en el temario, y el orden de lectura no lo sigue en dos lugares:
- **U-N12.9, la consola en el panel, se lee tercera,** después de [U-N12.2](#u-n12-2). La consola se construye primero con respuestas fijas, sin modelo, y el modelo entra después, con el adaptador de [U-N12.3](#u-n12-3).
- **U-N12.5 empieza en T-N12.5.2.** T-N12.5.1 y T-N12.5.4 no existen: su contenido es de la guía 4 ([U-N11.2](#u-n11-2)<!-- etapa 6 --> y [T-N11.3.3](#t-n11-3-3)<!-- etapa 6 -->), y U-N12.5 remite.

Tres remisiones van hacia adelante, y ninguna es prerrequisito: la consola ([T-N12.9.5](#t-n12-9-5)) nombra la aprobación, que se enseña en [T-N12.5.3](#t-n12-5-3); la consola corre con modelo usando el adaptador de [U-N12.3](#u-n12-3), y antes, sin modelo; y el estado «redactando» de la consola ([T-N12.9.2](#t-n12-9-2)) depende de la respuesta por partes de [T-N12.3.1](#t-n12-3-1). Cada una lleva una línea que dice qué es y adónde ir.

```mermaid
flowchart LR
  U1[U-N12.1] --> U2[U-N12.2] --> U9[U-N12.9]
  U1 --> U3[U-N12.3] --> U4[U-N12.4] --> U5[U-N12.5] --> U7[U-N12.7]
  U2 --> U6[U-N12.6]
  U7 & U6 & U9 --> U8[U-N12.8]
  U9 -. anticipa .-> U3
```

**El índice, con la pregunta de cada capítulo y la de cada sección.** Quien entra por una pregunta la busca acá.

1. **[U-N12.1](#u-n12-1) ¿Hace falta un modelo, y dónde vive la capa de IA?** · ¿Qué gana el usuario con un modelo, y dónde vive la llamada sin que el dominio dependa de él?
   - [T-N12.1.1](#t-n12-1-1) ¿Hace falta un modelo? · ¿Qué gana el usuario con un modelo que no le dé una pantalla?
   - [T-N12.1.2](#t-n12-1-2) Puerto propio e `IChatClient` · ¿Qué capa define el contrato con el modelo, y cuál lo implementa?
   - [T-N12.1.3](#t-n12-1-3) Configuración por variable · ¿Dónde se elige el modelo sin recompilar?
2. **[U-N12.2](#u-n12-2) Diseño conversacional: frontera, vocabulario y forma** · ¿Qué va a preguntar el inspector, con qué palabras, y qué queda afuera?
   - [T-N12.2.1](#t-n12-2-1) Flujo de las etapas 0 a 7 del CDF · ¿En qué etapa estoy, y qué entregable la cierra?
   - [T-N12.2.2](#t-n12-2-2) Anillos de competencia · ¿Qué preguntas contesta el asistente, cuáles deriva y cuáles rechaza?
   - [T-N12.2.3](#t-n12-2-3) Vocabulario y destinos · ¿Con qué palabras pregunta el inspector, y a qué pantalla lo lleva la respuesta?
   - [T-N12.2.4](#t-n12-2-4) El código elige, el modelo redacta · ¿Qué parte de la respuesta puede cambiar entre corridas?
3. **[U-N12.9](#u-n12-9) La consola conversacional en el panel: superficie, estados y operación** · ¿Dónde conversa la persona dentro del panel, y qué ve en cada estado?
   - [T-N12.9.1](#t-n12-9-1) Anatomía y rótulo de origen · ¿Qué pieza de cada respuesta me dice cuánto confiar en ella?
   - [T-N12.9.2](#t-n12-9-2) Estados visibles · ¿Qué ve la persona cuando el modelo no contesta o no está configurado?
   - [T-N12.9.3](#t-n12-9-3) Superficies y capas sobre V2 · Al abrir la consola en el teléfono, ¿qué queda alcanzable del panel?
   - [T-N12.9.4](#t-n12-9-4) Teclado, foco y anuncio · ¿Cómo se entera alguien que no ve la pantalla de que llegó la respuesta?
   - [T-N12.9.5](#t-n12-9-5) Lo que la consola no hace · ¿Qué control de la consola podría guardar o borrar un dato, y por qué no existe?
4. **[U-N12.3](#u-n12-3) Hablar con el modelo desde .NET** · ¿Cómo le hablo al modelo, qué hago con lo que contesta y cómo cambio de proveedor?
   - [T-N12.3.1](#t-n12-3-1) `IChatClient` · ¿Qué tipo de .NET me deja cambiar de modelo sin tocar el caso de uso?
   - [T-N12.3.2](#t-n12-3-2) Salida estructurada · ¿Cómo convierto una frase en una propuesta de observación?
   - [T-N12.3.3](#t-n12-3-3) La salida es una propuesta · ¿Quién decide si lo propuesto se guarda?
   - [T-N12.3.4](#t-n12-3-4) Tres proveedores, tres adaptadores, un puerto · ¿Qué tengo que cambiar para que el mismo caso de uso hable con otro proveedor, y qué no tengo que tocar?
   - [T-N12.3.5](#t-n12-3-5) Montar tu ecosistema de IA local con Compose · ¿Cómo sé que mi servidor Ollama local está listo antes de correr el ejemplo?
   - [T-N12.3.6](#t-n12-3-6) Conectar el editor a tu servidor local (opcional) · ¿Qué forma de pedido entiende tu servidor que también entienden los editores, sin un complemento hecho para Ollama?
5. **[U-N12.4](#u-n12-4) ¿Qué sabe el modelo? La escalera de conocimiento** · ¿La respuesta es un dato exacto o un conocimiento que hay que recuperar?
   - [T-N12.4.1](#t-n12-4-1) El dato exacto se consulta · ¿La calcula una consulta o la redacta un texto?
   - [T-N12.4.2](#t-n12-4-2) Contexto fijo y prefijo · ¿Entra todo lo necesario en el pedido?
   - [T-N12.4.3](#t-n12-4-3) RAG con citas · ¿De qué fragmento sale esta respuesta?
6. **[U-N12.5](#u-n12-5) ¿Qué puede hacer el modelo? Herramientas, aprobación y agencia** · ¿El modelo sólo redacta o actúa, con qué caso de uso, y qué ve la persona antes de que se guarde?
   - [T-N12.5.2](#t-n12-5-2) Caso de uso como herramienta · ¿Qué caso de uso existente responde esto?
   - [T-N12.5.3](#t-n12-5-3) Aprobación humana · ¿Qué ve la persona antes de que se guarde?
7. **[U-N12.6](#u-n12-6) Probar y medir una capa de IA** · ¿Lo que afirmo es una garantía del código o una conducta del modelo?
   - [T-N12.6.1](#t-n12-6-1) Garantía y conducta · ¿Lo que afirmo vale en cada corrida o sólo en las entradas que probé?
   - [T-N12.6.2](#t-n12-6-2) Cliente guionado y contrato · ¿Cómo pruebo el cableado sin servidor?
   - [T-N12.6.3](#t-n12-6-3) Batería, oro y aceptación · ¿Contra qué preguntas, fijadas antes, acepto el asistente?
   - [T-N12.6.4](#t-n12-6-4) Pares a ciegas y juez · ¿La redacción del modelo mejora o empeora la respuesta fija?
8. **[U-N12.7](#u-n12-7) Asegurar, operar y decidir** · ¿Qué puede romper un texto que no escribió la aplicación, y qué decisión dejo escrita?
   - [T-N12.7.1](#t-n12-7-1) Inyección y agencia excesiva · ¿Qué texto que no escribió la aplicación llega al modelo?
   - [T-N12.7.2](#t-n12-7-2) Datos hacia el modelo · ¿Qué dato sale de la aplicación cuando pregunto?
   - [T-N12.7.3](#t-n12-7-3) Telemetría y costo · ¿Qué veo de una llamada sin ver lo que dijo la persona?
   - [T-N12.7.4](#t-n12-7-4) Decisiones de la capa · ¿Qué decisión tiene que sobrevivir al cambio de modelo?
9. **[U-N12.8](#u-n12-8) Integración: el asistente de inspección dentro de la aplicación vial** · ¿Qué se suma al asistente de la guía 4 cuando vive en la aplicación?
   - [T-N12.8.1](#t-n12-8-1) Tabla de delta · ¿Qué cambió en la aplicación para que entre el asistente?
   - [T-N12.8.2](#t-n12-8-2) De la guía 4 a la 6 · ¿Qué le falta al asistente de la guía 4 para vivir en la aplicación?

Algunas palabras de los títulos se explican en su primer uso y no antes: CDF, el método de diseño conversacional por etapas, en [T-N12.1.1](#t-n12-1-1); `IChatClient`, en [T-N12.1.2](#t-n12-1-2); V2, el sistema de diseño del panel, en [U-N12.9](#u-n12-9); RAG, recuperar fragmentos y responder con ellos, en [T-N12.4.3](#t-n12-4-3); «oro» y «k de M», en [U-N12.6](#u-n12-6).

<a id="g6-como-leer-3"></a>
### 0.3 Los ejemplos: todo corre sin modelo

**Todo corre también sin modelo.** Cada ejemplo con código tiene un camino sin modelo: un cliente guionado, un doble que responde lo que tiene escrito y que a veces responde mal a propósito, para que se vea qué hace el código cuando el modelo se equivoca ([T-N12.6.2](#t-n12-6-2)). Ese camino es el que se prueba en cada compilación. Las corridas con modelo son aparte, y lo que muestran no es determinista: la misma pregunta puede dar otra respuesta en la corrida siguiente. Por eso cada una va con su rótulo: el modelo, el servidor con su versión y la fecha. Lo que una corrida mostró vale para esa corrida; lo que el código garantiza vale siempre, y la guía no mezcla las dos cosas ([T-N12.6.1](#t-n12-6-1)).

**Los datos son inventados.** Los tramos, los bacheos y las preguntas del inspector son ILUSTRATIVOS: salen del conjunto de ejemplo del caso de estudio, no de datos reales del organismo ni de ningún sistema en uso. Ningún ejemplo con IA le manda a un modelo un dato real.

**Tres proveedores, uno que corre.** El modelo se elige por configuración entre tres proveedores ([T-N12.3.4](#t-n12-3-4)):
- el **servidor Ollama local**, que cada pasante monta en su propia máquina, dentro de contenedores ([T-N12.3.5](#t-n12-3-5)), y es el camino sin costo. Es el único que la guía corre de verdad;
- **Gemini**, en su nivel gratuito: sólo con datos inventados, porque las condiciones de ese nivel le dejan al proveedor usar lo que recibe; cómo se leen esas condiciones, con su fecha, es de [T-N12.7.2](#t-n12-7-2);
- **Claude**, por su API.

Los adaptadores de Gemini y de Claude se escriben y se compilan, y sus pruebas llevan su propia categoría, pero no corren en la guía: para correrlos hace falta la clave propia de cada pasante, y su `SALIDA.md` dice SIN VERIFICAR. Ningún ejemplo usa una suscripción de consumo como motor de la aplicación.

Los vectores de la búsqueda ([T-N12.4.4](#t-n12-4-4)) también los da el servidor Ollama local, con un modelo de embeddings aparte del que redacta. Sin él, EJ-N12.27 corre con `--guion`, unos vectores de regla fija que prueban el cableado y no la calidad, y trae las dos listas; sin modelo y sin `--guion`, busca sólo por términos. Anthropic no ofrece un modelo de embeddings propio, y su documentación nombra a Voyage AI: la guía también lo nombra, sin adaptador.

**Dónde están.** Los ejemplos propios de la guía van en `Ejemplos/06-Capa-IA/`, cada uno en su carpeta, con un `README.md` que dice qué demuestra y cómo se corre, y un `SALIDA.md` con las órdenes y su salida, la imagen o el SDK y la fecha. Los existentes son de la guía de la capa de IA y de la guía de diseño conversacional del repositorio público Lab-Documentos, en la revisión `19fa5b9`, y de Lab-E2E.WebBlazor en `1f02f40`. Las dos guías de Lab-Documentos se citan por sigla en toda la guía: `AIL` es *Integración de una capa de IA en aplicaciones .NET — guía de estudio y de criterios*, versión 1.2.0 (`Dot-Net-Integration-AI-Layer-Guide.md`), y CDF, por *Conversational Design Framework*, es *Diseño conversacional de un asistente de producto — un método por competencia*, versión 1.6.0 (`Conversational-Design-Framework-Guide.md`); las dos están en `Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`. Usan otro caso, Movilidad Urbana, y la guía los cita con su ruta y su revisión, sin copiarlos. Los temas [T-N12.4.4](#t-n12-4-4) y [T-N12.4.5](#t-n12-4-5) citan `AIL` en la revisión `9572a63`, versión 1.3.0, y sus números de línea son los de esa revisión.

**Las marcas de cada ejemplo,** en la línea de cabecera de cada sección:

| Marca | Qué quiere decir |
| --- | --- |
| E | Existente: el ejemplo ya está en un repositorio público, citado con su ruta y su revisión |
| E\* | Existía sin salida: esta guía la capturó en su `SALIDA.md` |
| Er | Existente sólo en el repositorio remoto, en el commit que se indica |
| AC | A construir por la guía: tiene su carpeta en `Ejemplos/06-Capa-IA/` y su `SALIDA.md` |
| Ext | Externo: se cita con su URL |
| ILUSTRATIVO | No sale de una fuente ni de una corrida: es un ejemplo inventado para explicar |
| SIN VERIFICAR | Se afirma, pero no se pudo comprobar; al lado dice qué faltó |

**El integrador.** EJ-N12.I ([U-N12.8](#u-n12-8)) parte de una versión fija de la integración ID-1 del caso ([Marco de referencia, §6](#mr-integraciones)<!-- etapa 6 -->) y le suma la capa de IA, con la consola sobre el panel de la guía 1, y la tabla de lo que cambió.<!-- etapa 6: cotejado con EJ-N12.I, README.md L5 y L13: ID-1 en la revisión 95c5fdd, extraída con git archive -->

<a id="g6-como-leer-4"></a>
### 0.4 Cómo está armado cada capítulo

Cada capítulo abre con qué es, para quién es, qué deja, cómo se comprueba y qué hay que saber antes, y termina en la lista de sus temas. Si un ejemplo atraviesa el capítulo entero, se presenta en la apertura una sola vez. Cada sección es un tema, con siete partes en el mismo orden:
1. **Resumen ejecutivo:** qué se aprende y qué se necesita.
2. **Definición:** cada concepto empieza con una pregunta que no contiene el término; después vienen la respuesta, qué problema resuelve, **qué no es** y de dónde sale.
3. **Aplicación por escenario:** una tabla con los escenarios del marco. La guía 6 trabaja sobre E1 (el alta de un tramo con superficie y su consulta de sólo lectura; la guía usa la consulta, ahora por el asistente) y E2 (el alta de un bacheo, con aprobación); E4 aparece sólo en [U-N12.7](#u-n12-7). Los contextos son C1 (el método: desarrollo tradicional, línea B, o guiado por especificaciones, línea C), C2 (el cliente) y CTX-EXISTENTE: la capa de IA se agrega a una aplicación que ya existe ([Marco de referencia, §2 y §3](#mr-escenarios)<!-- etapa 6 -->).
4. **Ejemplos concretos:** cada ejemplo con lo que demuestra, sus precondiciones, el resultado esperado y dónde está. El código que el lector escribe a mano va completo, y toda salida pegada salió de una corrida.
5. **Preguntas guía:** cada una con su pista, que dice dónde está la respuesta sin darla. La última es siempre «¿Cuándo no aplica?».
6. **Criterios de calidad:** pares malo frente a bueno, antipatrones y puntos clave.
7. **Anexo:** la plantilla del artefacto, comentada campo por campo, la lista de verificación y las fuentes de la sección.

**La marca PPS** dice cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan. Todos los capítulos y temas de esta guía llevan «sin fuente en el Plan»: en el Plan de Trabajo de la PPS no aparece la capa de IA.<!-- etapa 6: búsqueda del 2026-12-09 en Final-Plan-Trabajo.md (fbc6653, 2.501 líneas), grep -w -i: «inteligencia artificial», «IA», «AI», «chatbot», «asistente», «LLM», «modelo de lenguaje», «conversacional», «Ollama», «machine learning», «aprendizaje automático» = 0; «modelo» aparece sólo como modelo de negocio, de dominio y de deterioro (L78, L556, L982-L983) --> La guía va completa igual, para el grupo que la necesite. Lo que es recomendación de la guía, y no de una fuente, va rotulado «criterio de esta guía».

**Las tres plantillas de la guía,** en la carpeta de su ejemplo: `Plantilla-Mapa-Conversacional.md` ([T-N12.2.2](#t-n12-2-2) y [T-N12.2.3](#t-n12-2-3)), `Plantilla-Bateria-De-Aceptacion.md` ([T-N12.6.3](#t-n12-6-3)) y `Plantilla-Ficha-De-Riesgo.md` ([T-N12.7.1](#t-n12-7-1)). Los registros de decisión usan `Plantilla-ADR.md`, la de la guía 1 ([T-N12.7.4](#t-n12-7-4)), en la carpeta de su ejemplo. Los demás artefactos (la hoja de compuerta, el diagrama de capas, la tabla de configuración, la tabla de estados, la tabla de delta) se comentan en la parte 7 de su sección. La guía 6 no tiene anexo.
