<a id="u-n7-2"></a>
## U-N7.2 Del problema al Product Goal

Marca PPS: esencial (tarea 1 del Plan de Trabajo)<!-- etapa 6: ART:L985; PC:L153 -->

**Qué es.** Antes de escribir la primera historia de usuario, el equipo tiene que poder decir tres cosas en pocas líneas: qué le pasa al organismo, qué producto imagina para resolverlo y qué parte de ese producto se construye ahora. Son los tres primeros pasos del descenso que recorre esta guía, del problema a las tareas del equipo: el **problema**, la **visión** y el **Product Goal** (el objetivo del producto en esta etapa). En el caso de estudio, el Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) ya trae las tres piezas, con palabras del organismo y con otros nombres. Este capítulo enseña a reconocerlas en el Plan, a redactarlas para el caso y a separar cada una de la pieza vecina con la que se confunde.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), en el escenario E7 del marco, «Del problema a las tareas del equipo» ([§2](#mr-escenarios)<!-- etapa 6 -->): el que va a la reunión de arranque de la tarea 1 del Plan, que se hace «para conocer el problema», y tiene que dejar por escrito lo que entendió. En la ruta de lectura de la PPS, el capítulo va en el primer tramo de horas, hasta las 16 h.<!-- etapa 6: ART:L451; Plan, Tarea 1 (L526) -->

**Qué deja.** Tres piezas escritas para el caso: el enunciado del problema, en una o dos oraciones; la frase de visión, con la plantilla de cinco huecos; y el Product Goal de la etapa base, con la tabla de lo que entra y lo que no entra en las 60 horas del compromiso. Se comprueba de dos maneras. Con la prueba de identificación: dada una frase del caso, decir si es un problema, una visión, un Product Goal o uno de sus vecinos (una solución, un eslogan, una lista de funcionalidades). Y con el punto 6 de la definición de terminado del Plan, que el Plan pone para cada historia de usuario: «Su documentación y el registro de avance están actualizados» (Anexo B). Por analogía (criterio de esta guía), vale también para las tres piezas, que abren la documentación del proyecto.<!-- etapa 6: Final-Plan-Trabajo.md:L1555, L1564; PA:L239; ART:L985, «DoD 6» -->

**Qué hay que saber antes.**
- [U-N7.1](#u-n7-1) (esta guía, «Disciplinas, marcos y "tradicional"»): sobre todo qué estudian el análisis de negocio y la gestión de producto ([T-N7.1.1](#t-n7-1-1)), y las dos primeras etapas del recorrido, comprender el problema y formular la solución ([T-N7.1.4](#t-n7-1-4)).
- El caso de estudio, en el [Marco de referencia, §1](#mr-caso)<!-- etapa 6 -->. No hace falta saber programar.

**Una palabra con tres sentidos.** En este capítulo, «etapa» es una etapa de la hoja de ruta del sistema: el Plan ordena el sistema completo en seis, y la práctica empieza la primera, la **etapa base** (Plan de Trabajo, §2.3). No son las seis etapas del recorrido de [T-N7.1.4](#t-n7-1-4) ni las etapas I0 a I7 del caso ([Marco de referencia, §5](#mr-incrementos)<!-- etapa 6 -->).

**Ejemplo base: EJ-N7.6 (AC, con `SALIDA.md`).** Las tres secciones usan el mismo ejemplo, cada una un paso. Demuestra el descenso entero de la línea B (el desarrollo tradicional con Scrum, [Marco de referencia, §7](#mr-lineas)<!-- etapa 6 -->) sobre la porción conducida del caso, E1 → E2: el alta de un tramo con su superficie y el alta de un bacheo sobre ese tramo, en quince pasos, del problema al compromiso validado en el Encuentro 3. Cada paso trae seis campos: la pregunta, la respuesta en el caso, el «qué no es», el artefacto, el tema que lo enseña y el paso siguiente. Este capítulo usa los pasos 1 a 3. Precondiciones: el marco (§2 y §7) y las historias HC-1 a HC-9 del [caso de estudio dado, §3](#cde-historias)<!-- etapa 6 -->; un visor de Markdown. Resultado esperado: en cada uno de los tres pasos, decir qué pregunta responde, qué artefacto deja y qué paso lo usa; distinguir el problema de la solución, la visión del Product Goal, y el Product Goal de una lista de funcionalidades. Dónde: `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/Descenso-Vial.md`, en este repositorio. Es un documento y no tiene ejecución: su `SALIDA.md` registra la verificación del documento contra su lista (la estructura, los seis campos de cada paso, las historias, las remisiones y las citas), con el `sha256` del documento verificado, `9ba8b9d2…`.

**Temas.** [T-N7.2.1 Problema](#t-n7-2-1) · [T-N7.2.2 Visión](#t-n7-2-2) · [T-N7.2.3 Product Goal](#t-n7-2-3)

Los tres pasos del capítulo, con su pregunta y el vecino que no responde la pregunta. El paso 4, las épicas, ya es del capítulo siguiente.

```mermaid
flowchart TD
  P["1 · Problema<br/>¿Qué problema queremos resolver?<br/>no es la solución"] --> V["2 · Visión<br/>¿Qué producto imaginamos para resolverlo?<br/>no es un eslogan ni el objetivo de la etapa"]
  V --> G["3 · Product Goal<br/>¿Cuál es el gran objetivo del producto en esta etapa?<br/>no es toda la visión ni una lista de funcionalidades"]
  G -.-> E["4 · Épicas<br/>(U-N7.3)"]
```

<a id="t-n7-2-1"></a>
### T-N7.2.1 Problema

Marca PPS: esencial (tarea 1) · Escenarios: E7 · Ejemplos: EJ-N7.6 (AC, paso 1; ver la [apertura](#u-n7-2)) · EJ-N7.5 (AC, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir en una o dos oraciones la necesidad que justifica el proyecto, sin nombrar todavía pantallas, tablas ni tecnología, y a distinguirla de la solución y de la queja.

**Qué se necesita.** El caso de estudio ([Marco de referencia, §1](#mr-caso)<!-- etapa 6 -->) y la etapa 1 del recorrido, comprender el problema ([T-N7.1.4](#t-n7-1-4)).

Todo descenso empieza por una pregunta que parece obvia y que casi nunca se responde por escrito: qué le pasa hoy a quien va a usar el sistema. La respuesta es el problema, el primer artefacto de esta guía. Se escribe antes que nada porque todo lo que viene después se juzga contra él: una visión que no lo resuelve, una historia que no lo acerca o una tarea que no sirve a ninguna historia son trabajo que sobra. Es trabajo del análisis de negocio, la disciplina que estudia cómo convertir las necesidades de una organización en soluciones ([T-N7.1.1](#t-n7-1-1)). En el caso, el organismo ya lo dijo en el Plan de Trabajo; esta sección enseña a leerlo, a bajarlo a la porción del caso y a escribir el propio sin colar la solución.

#### 2. Definición

**¿Qué le pasa hoy al organismo que justifica construir algo, dicho antes de decidir qué se va a construir?**

**Respuesta: el problema: la necesidad de alguien, escrita en una o dos oraciones que todavía no nombran la solución.**

Resuelve tener un punto fijo contra el que se mide todo lo demás. El Plan de Trabajo lo dice así: «El organismo necesita reemplazar su sistema vigente, el SAER, por un sistema web propio, de código abierto y documentado, que pueda mantener sin depender de un proveedor» (Plan de Trabajo, §1)<!-- etapa 6: PC:L100; Final-Plan-Trabajo.md:L90-L91 -->. El SAER es el sistema que el organismo usa hoy, y el Plan lo nombra así. En la porción del caso, la misma necesidad se vuelve concreta: el organismo «necesita registrar su red (zonas, rutas y tramos) y los elementos que cuelgan de cada tramo, empezando por el bacheo, con dos tipos de usuario, uno que consulta y otro que carga, y sabiendo siempre quién cargó qué y cuándo» ([caso de estudio dado, §1](#cde-problema)<!-- etapa 6 -->).

El enunciado del Plan nombra un tipo de sistema («web propio, de código abierto y documentado») y, aun así, es un problema y no una solución: esas palabras son condiciones que pone quien pide, no decisiones del equipo. Ningún diseño las cambia. Lo que el enunciado no nombra es lo que el equipo todavía tiene que decidir: pantallas, tablas, mapas, tecnología. Separar las condiciones de quien pide de las decisiones del equipo es criterio de esta guía.

**Qué no es:** la solución. «Necesitamos una pantalla de alta de tramos con un mapa» ya eligió la pantalla y el mapa; el problema dice qué necesita el organismo, no cómo se lo va a dar. Tampoco es la queja: el organismo describe su sistema como «viejo, sin actualización, riesgo de obsolescencia», pero el Plan registra cuál es la falla de fondo, porque el organismo «identifica esa dependencia», la de un proveedor, «como la falla que dejó a su sistema vigente en riesgo» (Plan de Trabajo, §2.1)<!-- etapa 6: Final-Plan-Trabajo.md:L133-L137 -->. Un sistema nuevo que siguiera dependiendo de un proveedor resolvería la queja y no el problema. Y no es el producto imaginado: eso es la visión ([T-N7.2.2](#t-n7-2-2)).

El enunciado del problema es lo que usa la pregunta siguiente: ¿qué producto imaginamos para resolverlo? ([T-N7.2.2](#t-n7-2-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Abre el descenso: el enunciado es el primer artefacto de I0, la etapa del caso que va del problema a la lista sin escribir código | C3: el problema es el mismo para el compromiso y para los Bloques; lo que cambia es cuánto se resuelve en cada uno ([T-N7.2.3](#t-n7-2-3)) |
| E1, E2 | Bajan el problema a la porción: registrar tramos con su superficie y bacheos sobre cada tramo, con quien consulta y quien carga, y con fecha y autor | C4: la superficie entra en el enunciado de E1 porque el alta del tramo la exige |
| E3 | La corrección de la geometría desde QGIS, el sistema de información geográfica que usan los técnicos, es parte del mismo problema, pero no del compromiso | C3: Bloques 1 y 2 |
| E4 | «Que pueda mantener sin depender de un proveedor» se comprueba, en parte, levantando el sistema desde cero en otra computadora (criterio de esta guía) | C3: compromiso (HC-9, que se demuestra en el Encuentro 4) |
| E5, E6 · No aplica | Son la extensión opcional `X` (el relevamiento sin señal y la revisión en oficina), que el Plan no incluye | — |

E1 a E7 son los escenarios del [Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->, y C1 a C5, sus contextos ([§3](#mr-contextos)<!-- etapa 6 -->); I0 es la primera etapa del caso ([§5](#mr-incrementos)<!-- etapa 6 -->), y HC-1 a HC-9, las historias del caso ([caso de estudio dado, §3](#cde-historias)<!-- etapa 6 -->).

En C1 hay diferencia. La línea B, la de esta guía, baja desde el problema del organismo hasta las tareas. La línea C, el desarrollo guiado por especificaciones (SDD, *Spec-Driven Development*) que enseña la guía 5, arranca de una funcionalidad ya elegida: algo concreto que se quiere que el sistema haga (criterio de esta guía). Contraste con C: [T-N8.1.1](#t-n8-1-1)<!-- etapa 6: tema dueño de la tabla B ↔ C, TR-G5 §3 -->.

#### 4. Ejemplos concretos

**EJ-N7.6, paso 1 (AC; ver la [apertura](#u-n7-2)).** Lo que usa esta sección es el paso 1, «Problema». Su respuesta en el caso trae la cita del Plan de la parte 2 y la baja a la porción E1 → E2: registrar tramos y bacheos, con un usuario que consulta y otro que carga, y saber quién cargó cada dato y cuándo. Su «qué no es» trae este par, que es redacción del ejemplo:

| Malo (es una solución) | Bueno (es una necesidad) |
| --- | --- |
| «Necesitamos una pantalla de alta de tramos con un mapa.» | «El organismo necesita registrar sus tramos y saber quién cargó cada uno.» |

El artefacto del paso es el enunciado del problema, en una o dos oraciones, y el paso siguiente es la visión.

**EJ-N7.5 (AC, con `SALIDA.md`).** La idea inicial del caso. Demuestra cómo luce una idea antes de que existan historias: el problema, quiénes participan, el producto que se imagina y los pedidos sueltos de cada usuario («Quiero…»). Esta sección usa sus secciones 2 a 4, quiénes participan, el producto y los pedidos, para escribir el problema, y su sección 1, el problema, para compararlo; [T-N7.3.2](#t-n7-3-2) usa las secciones 4 a 6, los pedidos y adónde llegó cada uno. Precondiciones: haber leído el [Marco de referencia, §1](#mr-caso)<!-- etapa 6 -->. Resultado esperado: escribir con tus palabras, desde pedidos que ya traen la solución puesta («en un mapa», «rápido»), el problema en una oración que no nombre pantallas ni tecnología, y recién después compararla con la sección 1 del documento. Dónde: `Ejemplos/03-Tradicional/EJ-N7.5-Idea-Y-Descubrimiento/Idea-Inicial.md`, en este repositorio. Es un documento redactado desde el caso de estudio dado, con datos ILUSTRATIVOS, y no tiene ejecución: su `SALIDA.md` registra la verificación del documento (sus seis secciones, los doce pedidos con su destino y las historias del caso), con el `sha256` del documento verificado, `cbfc0f9e…`. Una de sus casillas es justamente que el problema «no nombra pantallas ni tecnología», comprobada por lectura.

**Para reproducirlo** (una variante del paso 1 de «Cómo se usa», en el `README.md` de EJ-N7.5: aquí la sección 1 se lee al final, para que el ejercicio no se resuelva copiándola):
1. Abrí `Idea-Inicial.md` y leé sólo las secciones 2 a 4: quiénes participan, el producto que se imagina y los pedidos. Varios pedidos traen la solución puesta, como «Quiero ver los tramos dibujados en un mapa» o «Quiero que el sistema sea rápido».
2. Escribí, desde esos pedidos, el problema en una oración que no nombre pantallas ni tecnología: qué necesidad hay detrás de cada «Quiero…».
3. Pasale a tu oración la lista de verificación de la parte 7.
4. Recién entonces comparala con la sección 1 de `Idea-Inicial.md`, que va abajo, y con el paso 1 de `Descenso-Vial.md` (EJ-N7.6).

Para el paso 4, su sección 1, entera:

> Un organismo vial tiene que registrar su red, es decir, sus zonas, sus rutas y los tramos de cada ruta, y también los elementos que cuelgan de cada tramo, empezando por los bacheos. Unas personas sólo consultan esos datos y otras los cargan. El organismo necesita saber siempre quién cargó cada dato y cuándo.
>
> Hoy el organismo trabaja con un sistema que quiere reemplazar por uno propio, que pueda mantener sin depender de un proveedor.

El primer párrafo es el problema de la porción; el segundo, el del Plan, sin la queja.

#### 5. Preguntas guía

- Un compañero escribe: «El problema es que necesitamos una API para cargar tramos». ¿Qué parte es solución, y cómo lo reescribís como necesidad?
  *Pista:* el primer «qué no es» de la parte 2 y el par malo y bueno del paso 1, en la parte 4.
- El organismo dice que su sistema es «viejo, sin actualización». ¿Es ese el problema? ¿Qué le preguntarías para llegar a la falla de fondo?
  *Pista:* la cita del Plan, §2.1, en el segundo «qué no es» de la parte 2.
- En el enunciado del Plan aparece «sistema web propio, de código abierto». ¿Es una solución colada en el problema? ¿Por qué?
  *Pista:* el segundo párrafo de la parte 2, sobre las condiciones de quien pide.
- ¿Qué cambia en el enunciado cuando lo bajás a la porción E1 → E2?
  *Pista:* la fila E1, E2 de la parte 3 y el primer párrafo de la sección 1 de EJ-N7.5.
- ¿Cuándo no aplica? Cuando no hay una necesidad nueva: una corrección puntual sobre algo que ya existe parte del problema de la historia que corrige, y no se escribe otro. En la PPS siempre aplica: la tarea 1 arranca «para conocer el problema».
  *Pista:* la fila E7 de la parte 3 y el bloque «Para quién» de la apertura.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Necesitamos un sistema con mapa y usuarios» (nombra la solución) | «El organismo necesita registrar sus tramos y los bacheos de cada tramo, y saber quién cargó cada dato y cuándo» |
| «El SAER es viejo» (la queja) | «El organismo depende de un proveedor para mantener su sistema, y esa dependencia lo dejó en riesgo» (redacción de esta guía sobre el Plan, §2.1) |
| «Mejorar la gestión vial» (sirve para cualquier organismo y no dice a quién le pasa qué) | «Quien carga necesita registrar los tramos y sus bacheos; quien consulta, verlos sin poder cambiarlos» |

Las frases de la tabla son redacción de esta guía, salvo las que dicen de dónde salen.

**Antipatrones.** Escribir el problema después de la solución, para justificarla; un enunciado de una página, que nadie relee; inventar cifras del organismo («se pierden el 40 % de los datos») y presentarlas como dichas por él; copiar la queja tal como llegó; meter en el problema las decisiones del equipo (Blazor, PostgreSQL, un mapa).

**Puntos clave.**
- El problema es una necesidad de alguien, en una o dos oraciones, sin pantallas ni tecnología.
- Las condiciones que pone quien pide (propio, abierto, sin proveedor) pueden estar en el enunciado; las decisiones del equipo, no.
- La queja no es el problema: hay que llegar a la falla de fondo.
- Todo lo que sigue en el descenso se juzga contra este enunciado.

#### 7. Anexo

El enunciado no tiene archivo propio en la guía: se comenta aquí. Va al principio de la documentación de la tarea 1, junto a la minuta de arranque (criterio de esta guía: el Plan pide la minuta, no un documento con este nombre).

| Campo | Pregunta que lo completa |
| --- | --- |
| A quién le pasa | ¿Qué actor del marco tiene la necesidad? Un rol o una organización, nunca un componente |
| Qué le pasa hoy | ¿Qué no puede hacer, o qué hace mal, con lo que tiene? |
| Por qué importa | ¿Qué riesgo o qué costo trae no resolverlo? Si la respuesta es una queja, preguntá una vez más «¿y por qué eso es un problema?» |
| Condiciones de quien pide | ¿Qué exigió quien pide, que el equipo no puede cambiar? |
| De dónde sale | ¿Dónde lo dijo quien pide: la minuta de arranque, una entrevista, el Plan? |

**Lista de verificación.**
- [ ] Cabe en una o dos oraciones.
- [ ] Dice a quién le pasa.
- [ ] No nombra pantallas, tablas, mapas ni tecnología, salvo como condición de quien pide.
- [ ] Llega a la falla de fondo, no se queda en la queja.
- [ ] Dice de dónde sale.

**Fuentes.**
- En este repositorio: `01-Marco-De-Referencia/Marco-De-Referencia.md`, §1, §2, §3, §4, §5 y §7; `01-Marco-De-Referencia/Caso-De-Estudio.md` (versión 0.2.0), §1 y §3; `Ejemplos/03-Tradicional/EJ-N7.5-Idea-Y-Descubrimiento/` y `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/`.

<a id="t-n7-2-2"></a>
### T-N7.2.2 Visión

Marca PPS: esencial (tarea 1) · Escenarios: E7 · Ejemplos: EJ-N7.6 (AC, paso 2; ver la [apertura](#u-n7-2)) · EJ-N7.2 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la visión del producto en una sola frase, con una plantilla de cinco huecos, y a probar si es específica o si serviría para cualquier otro producto.

**Qué se necesita.** El enunciado del problema de [T-N7.2.1](#t-n7-2-1).

Con el problema escrito, la pregunta siguiente es qué producto lo resolvería. La respuesta es la visión: una frase que dice para quién es el producto, qué necesita esa persona u organización, qué es el producto, qué le da y en qué se distingue de lo que se usa hoy. Sirve para decidir: cuando dos pedidos compiten, gana el que acerca la visión. Es trabajo de la gestión de producto ([T-N7.1.1](#t-n7-1-1)), en la etapa 2 del recorrido, formular la solución ([T-N7.1.4](#t-n7-1-4)). Scrum no la pide: la plantilla sale de la guía de estudio de Scrum de Lab-Documentos (EJ-N7.2), que la pone como primer paso, antes de armar el Product Backlog.

#### 2. Definición

**¿Qué producto imaginamos para resolverlo?**

**Respuesta: la visión: una frase que dice para quién es el producto, qué necesita, qué es el producto, qué beneficio le da y frente a qué alternativa.**

Resuelve priorizar. La guía de estudio de EJ-N7.2 lo dice así: «La visión es una frase única que ancla todas las decisiones de priorización. Sin ella, cualquier feature parece igual de importante.» (*feature* es una funcionalidad). En el caso, el Plan de Trabajo da el producto con palabras del organismo, como «objetivo del sistema»: un «sistema web propio, accesible desde cualquier máquina, de código abierto y documentado, que releve la red, evalúe su estado, la priorice con un motor propio y arme un plan anual básico» (Plan de Trabajo, §2.2)<!-- etapa 6: PC:L151; Final-Plan-Trabajo.md:L203-L205 -->. El Plan no usa la palabra «visión» para esto, ni para nada: la palabra no aparece en su texto completo (búsqueda de «visión» como palabra entera, 2026-12-09). Leer su «objetivo del sistema» como la visión del producto es criterio de esta guía. Al objetivo del Plan le faltan, para ser una visión completa, para quién es y frente a qué alternativa: los huecos que agrega la plantilla (parte 4).

**Qué no es:** el objetivo de esta etapa. La visión abarca el sistema entero, que el Plan reparte en seis etapas; la práctica empieza sólo la primera, y su objetivo es el Product Goal ([T-N7.2.3](#t-n7-2-3)). Tampoco es un eslogan: «si la visión se puede aplicar a cualquier producto, es demasiado vaga» (EJ-N7.2, paso 1). No es el problema, que todavía no imagina ningún producto ([T-N7.2.1](#t-n7-2-1)). Y no es un artefacto de Scrum: *The Scrum Guide*, la fuente que define Scrum, no la nombra; la palabra *vision* no aparece en su texto (búsqueda en la versión web, 2026-12-09). Sus tres artefactos son el Product Backlog, el Sprint Backlog y el Incremento.

La frase de visión es lo que usa la pregunta siguiente: ¿cuál es el gran objetivo del producto en esta etapa? ([T-N7.2.3](#t-n7-2-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La frase ancla las decisiones del descenso: una épica o una historia que no acerca la visión se discute antes de entrar al backlog | C3: la visión es la misma para el compromiso, los Bloques y las etapas siguientes; lo que cambia con el alcance es el Product Goal |
| E1, E2 | El tramo y el bacheo son parte de «releve la red»: la porción no cambia la frase | — |
| E3, E4 · No cambian la visión | La edición desde QGIS (E3) y la demostración en contenedores (E4) son maneras de usar y de entregar el mismo producto; entran en el Product Goal ([T-N7.2.3](#t-n7-2-3)), no en esta frase | C3: E3, Bloques 1 y 2; E4, compromiso |
| E5, E6 · No aplica | Son la extensión opcional `X`, fuera del Plan | — |

En C1, la misma diferencia que en [T-N7.2.1](#t-n7-2-1).

#### 4. Ejemplos concretos

**EJ-N7.2 (E).** La guía de estudio «Cómo arrancar un proyecto con Scrum», de Lab-Documentos, en su «Paso 1 — Formalizar la Visión del producto». Demuestra la plantilla de visión de cinco huecos y su criterio de calidad, y tres visiones completas en dominios ajenos al caso: un sistema de turnos para una clínica, uno de inventario para una ferretería y una plataforma de cursos en línea. Precondiciones: ninguna; un visor de Markdown. Resultado esperado: encontrar la plantilla y el criterio en el paso 1, y en cada uno de los ejemplos A, B y C, su visión con los cinco huecos llenos. Dónde: repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md`, en `82b2fe1`. Lo usan también [T-N7.5.1](#t-n7-5-1) y [T-N7.5.2](#t-n7-5-2).

La plantilla, tal como la da el paso 1:

```text
"Para [quién], que [necesita],
el sistema [nombre del producto] es [qué tipo de sistema]
que [beneficio clave],
a diferencia de [alternativa actual que el cliente usa hoy]."
```

La plantilla tiene seis corchetes y esta guía cuenta cinco huecos: el nombre y el tipo de sistema forman uno solo, qué es el producto, porque se llenan juntos (criterio de esta guía). Las tablas de esta parte y del anexo cuentan así.

Y la visión de su ejemplo A, la clínica: «Para pacientes que necesitan sacar turno médico sin llamar por teléfono, el sistema TurnoYa es una aplicación web que permite reservar, cancelar y reprogramar turnos en tiempo real, a diferencia de llamar al consultorio en horario de atención y esperar en línea.»

**EJ-N7.6, paso 2 (AC; ver la [apertura](#u-n7-2)).** Lo que usa esta sección es el paso 2, «Visión»: la plantilla de EJ-N7.2 llena con el caso. La frase es redacción del ejemplo:

> Para el organismo vial, que necesita conocer su red y su inventario y saber quién cargó cada dato, el Sistema de Gestión de la Conservación Vial es un sistema web propio, de código abierto y documentado, que registra la red, evalúa su estado, la prioriza y arma un plan anual básico, a diferencia del sistema vigente, que el organismo quiere reemplazar por uno que pueda mantener sin depender de un proveedor.

De dónde sale cada hueco:

| Hueco | En el caso | De dónde sale |
| --- | --- | --- |
| Para [quién] | El organismo vial | El problema ([T-N7.2.1](#t-n7-2-1)) |
| que [necesita] | Conocer su red y su inventario, y saber quién cargó cada dato | El problema de la porción ([caso de estudio dado, §1](#cde-problema)<!-- etapa 6 -->) |
| el sistema [nombre] es [tipo] | Sistema de Gestión de la Conservación Vial; un sistema web propio, de código abierto y documentado | El título del Plan y su objetivo del sistema (§2.2) |
| que [beneficio clave] | Registra la red, evalúa su estado, la prioriza y arma un plan anual básico | El objetivo del sistema (§2.2) |
| a diferencia de [alternativa] | El sistema vigente, que no puede mantener sin un proveedor | El problema del Plan (§1) |

El «qué no es» del paso trae el par: la frase vaga «Un sistema moderno y eficiente para el organismo.», redacción del ejemplo, frente a la visión de arriba, que nombra quién, qué necesita y qué la distingue de lo que se usa hoy.

**Para reproducirlo:**
1. Copiá la plantilla de EJ-N7.2.
2. Llená cada hueco con tu enunciado del problema ([T-N7.2.1](#t-n7-2-1)) y con el objetivo del sistema del Plan (§2.2).
3. Hacé la prueba del cambio de nombre de la parte 6.
4. Compará tu frase con el paso 2 de `Descenso-Vial.md` (EJ-N7.6) y anotá qué hueco llenaste distinto.

#### 5. Preguntas guía

- Cambiá en tu visión sólo el nombre del producto por el de un sistema de turnos, y dejá todo lo demás igual. ¿Sigue siendo verdadera? Si es así, resiste el cambio de nombre y es vaga: ¿qué hueco quedó vago?
  *Pista:* la cita «si la visión se puede aplicar a cualquier producto…», en el «qué no es» de la parte 2, y la prueba de la parte 6.
- ¿Qué huecos de la plantilla se llenan con el problema de [T-N7.2.1](#t-n7-2-1), y cuál dice en qué se distingue el producto de lo que se usa hoy?
  *Pista:* la tabla «De dónde sale cada hueco», en la parte 4.
- Un compañero propone como visión «Iniciar el módulo de red vial e inventario». ¿Qué escribió, en realidad?
  *Pista:* el primer «qué no es» de la parte 2 y la parte 2 de [T-N7.2.3](#t-n7-2-3).
- ¿Por qué la plantilla no sale de la Scrum Guide, y de dónde sale?
  *Pista:* el último «qué no es» de la parte 2 y EJ-N7.2, en la parte 4.
- ¿Cuándo no aplica? Cuando el producto ya tiene una visión escrita y vigente: se usa y no se reescribe en cada período. En la PPS aplica una vez, al arrancar: el Plan da el objetivo del sistema, pero no para quién es ni frente a qué alternativa.
  *Pista:* el final del primer párrafo de la parte 2 y la fila E7 de la parte 3.

#### 6. Criterios de calidad

**La prueba del cambio de nombre** (criterio de esta guía, que pone en práctica el de EJ-N7.2): se reemplaza sólo el nombre del producto por el de otro, de otro rubro, y se relee la frase. Si sigue siendo verdadera, resiste el cambio de nombre, y eso quiere decir que es vaga. La buena visión no lo resiste.

| Malo | Bueno |
| --- | --- |
| «Un sistema moderno y eficiente para el organismo» (resiste el cambio de nombre: sirve para cualquiera, es vaga) | La visión del paso 2 de EJ-N7.6: dice quién, qué necesita y frente a qué alternativa |
| «Un sistema en .NET con Blazor y PostgreSQL» (nombra la tecnología, no el beneficio) | «… que registra la red, evalúa su estado, la prioriza y arma un plan anual básico» |
| «Alta de tramos, alta de bacheos, consulta y usuarios» (es una lista de funcionalidades) | Una sola frase con los cinco huecos; las funcionalidades llegan después, como épicas e historias ([U-N7.3](#u-n7-3)) |

Las frases de la tabla son redacción de esta guía, salvo las que dicen de dónde salen.

**Antipatrones.** Escribir la visión con la tecnología elegida; una visión de un párrafo, que ya no ancla nada; cambiar la visión en cada período; olvidar el hueco «a diferencia de», que es el que obliga a decir por qué el producto vale la pena; confundir la visión con el objetivo de la etapa.

**Puntos clave.**
- La visión es una sola frase con cinco huecos: para quién, qué necesita, qué es, qué le da y frente a qué.
- Si sirve para cualquier producto, es vaga.
- Abarca el sistema entero; el objetivo de la etapa es el Product Goal.
- Scrum no la pide: es una práctica de la gestión de producto.

#### 7. Anexo

La visión no tiene archivo propio en la guía: se comenta aquí la plantilla de EJ-N7.2.

| Hueco | Pregunta que lo completa |
| --- | --- |
| Para [quién] | ¿Quién recibe el producto? La organización o el rol que tiene el problema |
| que [necesita] | ¿Qué necesidad del enunciado del problema resuelve? |
| el sistema [nombre del producto] es [qué tipo de sistema] | ¿Cómo se llama el producto, y qué clase de cosa es, con las condiciones de quien pide? |
| que [beneficio clave] | ¿Qué podrá hacer quien lo recibe que hoy no puede? |
| a diferencia de [alternativa actual] | ¿Qué usa hoy, y en qué falla? |

**Lista de verificación.**
- [ ] Es una sola frase.
- [ ] Tiene los cinco huecos llenos.
- [ ] No resiste el cambio de nombre: con el nombre de otro producto deja de ser verdadera.
- [ ] No nombra tecnología, salvo las condiciones de quien pide.
- [ ] Abarca el sistema, no sólo la etapa que se empieza.

**Fuentes.**
- Guía de estudio «Cómo arrancar un proyecto con Scrum», repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md`, en `82b2fe1` (2026-09-28), consultado el 2026-12-09, «Paso 1 — Formalizar la Visión del producto» y «Ejemplo A» (EJ-N7.2).
- *The Scrum Guide*, Ken Schwaber y Jeff Sutherland, noviembre de 2020, licencia CC BY-SA 4.0: <https://scrumguides.org/scrum-guide.html>, consultada el 2026-12-09 (en adelante, la Scrum Guide).
- En este repositorio: `01-Marco-De-Referencia/Caso-De-Estudio.md`, §1; `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/`.

<a id="t-n7-2-3"></a>
### T-N7.2.3 Product Goal

Marca PPS: esencial (tarea 1) · Escenarios: E7 · Ejemplos: EJ-N7.6 (AC, paso 3; ver la [apertura](#u-n7-2))

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir en una frase el objetivo del producto para la etapa que se empieza, a ubicarlo dentro de la visión, y a separar la parte que se compromete con las horas mínimas de la que queda para después.

**Qué se necesita.** La visión de [T-N7.2.2](#t-n7-2-2).

La visión describe el sistema entero, y nadie lo construye de una vez. El Product Goal recorta de ella el estado del producto que el equipo persigue ahora, y todo lo que se planifique en la etapa se mide contra él. Es la pieza que une la visión con el Product Backlog: la Scrum Guide lo pone adentro del backlog, como su compromiso. En el caso, el Plan de Trabajo lo da como «objetivo general de la práctica»: iniciar el módulo de red vial e inventario, la etapa base. Como estado del producto, es ese módulo completo. Y como las horas de cada practicante tienen un mínimo, el Plan separa dentro de ese objetivo la parte que se compromete con 60 horas; esa tabla responde qué queda afuera.

#### 2. Definición

**¿Hacia qué estado del producto apunta el equipo durante toda esta etapa, de modo que todo lo que planifique se mida contra él?**

**Respuesta: el Product Goal: el estado futuro del producto que el equipo persigue en esta etapa; en el caso, el módulo de red vial e inventario completo, que es la etapa base.**

Resuelve que el equipo sepa qué entra y qué no entra en lo que planifica. La Scrum Guide lo define así: «The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against.» (el Product Goal describe un estado futuro del producto que le sirve al equipo de blanco para planificar). Y lo ubica: «The Product Goal is in the Product Backlog.» Es el compromiso de ese artefacto: «For the Product Backlog it is the Product Goal.» Hay uno por vez: «The Product Goal is the long-term objective for the Scrum Team. They must fulfill (or abandon) one objective before taking on the next.» Lo desarrolla y lo comunica el Product Owner, que responde por «Developing and explicitly communicating the Product Goal». En la versión web de la Scrum Guide no aparece que el Product Owner lo apruebe (búsqueda de *approv-* en su texto, 2026-12-09: ninguna coincidencia). En el caso, el Product Owner tiene un análogo parcial en los tutores que aprueban la lista ([Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->): el tutor de la entidad aprueba «el catálogo, las historias, el diccionario de datos, el plan de incrementos y cada demostración» (Plan de Trabajo, §2.5)<!-- etapa 6: Final-Plan-Trabajo.md:L434 -->. El objetivo general, en cambio, está escrito en el Plan, que aprueba la facultad (§1)<!-- etapa 6: Final-Plan-Trabajo.md:L75 -->.

El Plan de Trabajo lo da como «objetivo general de la práctica»: «Iniciar […] el desarrollo del módulo de red vial e inventario del Sistema de Gestión de la Conservación Vial, que constituye la etapa base de su hoja de ruta» (Plan de Trabajo, §2.2)<!-- etapa 6: PC:L152; Final-Plan-Trabajo.md:L208-L210 -->. El Plan lo escribe como objetivo de la práctica: «Iniciar…» es algo que hacen los practicantes, no un estado del producto. Como estado del producto, es el módulo de red vial e inventario de la etapa base, completo. El Plan no usa la expresión «Product Goal» (búsqueda en su texto completo, 2026-12-09): leer ese objetivo así, como el Product Goal, es criterio de esta guía. La hoja de ruta tiene seis etapas, y la regla de la Scrum Guide de un objetivo por vez encaja con ella: cada etapa sería un Product Goal, y el de la práctica es el primero.

**Qué no es:** toda la visión. La visión habla del sistema completo, que también evalúa la red y la prioriza; el Product Goal es sólo la etapa base. Tampoco es una lista de funcionalidades: es un estado del producto. No son los «objetivos de producto» del Plan, aunque se llamen casi igual: son siete metas de la etapa base (la red vial e inventario, la fecha y el autor de toda escritura, el trabajo desde QGIS, el mapa web, los contenedores y el traspaso, el acceso de sólo lectura desde QGIS y el estudio de factibilidad), y las que describen una capacidad funcional se vuelven épicas en el paso siguiente ([T-N7.3.1](#t-n7-3-1)). Y no es el Sprint Goal, el objetivo de un solo período ([T-N7.6.2](#t-n7-6-2)).

**¿Qué parte de ese estado se promete con las horas mínimas de cada practicante, y qué queda para las horas que las superen?**

**Respuesta: el compromiso: la parte del Product Goal que el Plan se compromete a entregar con 60 horas por practicante; el resto es el alcance de ampliación, en los Bloques 1 a 3.**

Resuelve que el equipo sepa qué se evalúa como cumplimiento. El Plan lo dice así: «Los objetivos de producto describen la etapa base completa. Con el mínimo de sesenta horas, la práctica compromete la parte de ellos que cabe en su primer incremento» (Plan de Trabajo, §2.2)<!-- etapa 6: PC:L156-L164; Final-Plan-Trabajo.md:L250-L251 -->. Lo que sigue se hace con las horas que sobren, y «El cumplimiento del plan no depende de que un practicante supere el mínimo» (§2.3)<!-- etapa 6: PC:L179; Final-Plan-Trabajo.md:L307 -->. Los Bloques 1 y 2 completan la etapa base, y el Bloque 3 la excede (§2.3); los términos están en el [Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->. **Qué no es:** un segundo Product Goal. Es un corte del mismo objetivo, que se entrega primero (criterio de esta guía); el objetivo sigue siendo la etapa base completa. Tampoco es una fecha: el Plan fija sus puntos de control en horas acumuladas ([T-N7.7.2](#t-n7-7-2)).

```mermaid
flowchart TD
  VI["Visión: el sistema completo<br/>(hoja de ruta de seis etapas)"] --> EB["Product Goal: la etapa base<br/>el módulo de red vial e inventario, completo"]
  VI --> EH["Etapas del horizonte<br/>(propuestas para planes siguientes)"]
  EB --> CO["Compromiso: 60 h por practicante<br/>(primer incremento)"]
  EB --> BL["Alcance de ampliación<br/>Bloques 1 y 2 completan la etapa;<br/>Bloque 3 la excede"]
```

El Product Goal, con la tabla de lo comprometido, es lo que usa la pregunta siguiente: ¿qué grandes capacidades necesita el producto? ([T-N7.3.1](#t-n7-3-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Fija qué se descompone en épicas ([T-N7.3.1](#t-n7-3-1)) y qué se ordena en el Product Backlog ([T-N7.5.1](#t-n7-5-1)) | C3: el compromiso, los Bloques 1 y 2 (completan la etapa base) y el Bloque 3 (la excede) |
| E1, E2 | Caen enteros en la parte comprometida del objetivo de producto 1: zonas y rutas, el tramo con su superficie y el bacheo | C3: compromiso; C4: la superficie del tramo está en el objetivo |
| E3 | Es el objetivo de producto 3, alta y corrección desde QGIS: nada en el compromiso | C3: Bloques 1 y 2 |
| E4 | Es la parte comprometida del objetivo de producto 5: contenedores, documentación e informe de traspaso, sin el respaldo | C3: compromiso (HC-9, que se demuestra en el Encuentro 4) |
| E5, E6 · No aplica | Son la extensión opcional `X`, fuera de la etapa base | — |

En C1, la misma diferencia que en [T-N7.2.1](#t-n7-2-1).

#### 4. Ejemplos concretos

**EJ-N7.6, paso 3 (AC; ver la [apertura](#u-n7-2)).** Lo que usa esta sección es el paso 3, «Product Goal». Su respuesta en el caso trae el objetivo general del Plan, dice que el Plan lo escribe como objetivo de la práctica y lo lee como estado del producto, en una forma corta que es redacción del ejemplo: «el módulo de red vial e inventario de la etapa base, completo» (parte 2). Trae también las dos citas de la Scrum Guide de la parte 2 y esta tabla, que arma con el Plan (§2.2, último párrafo):

| Objetivo de producto (Plan, §2.2) | Parte comprometida con 60 h |
| --- | --- |
| 1 · Red vial e inventario | Zonas y rutas como datos iniciales, el tramo con su superficie y el primer tipo de elemento, el bacheo |
| 2 · Fecha y autor de toda escritura | Sólo por la vía de la aplicación |
| 3 · Alta y corrección desde QGIS | Nada |
| 4 · Mapa web de consulta | Nada |
| 5 · Contenedores, respaldo, documentación y traspaso | Contenedores, documentación técnica e informe de traspaso, sin respaldo |
| 6 · Acceso de sólo lectura desde QGIS | Nada |
| 7 · Estudio de factibilidad | El estudio, sin la prueba exploratoria |

La porción E1 → E2 está entera dentro del objetivo 1 comprometido. El «qué no es» del paso separa el Product Goal de toda la visión y de una lista de funcionalidades, y su paso siguiente, el 4, parte el Product Goal en épicas.

El último párrafo de §2.2 del Plan, del que sale la segunda columna, dice:

> Los objetivos de producto describen la etapa base completa. Con el mínimo de sesenta horas, la práctica compromete la parte de ellos que cabe en su primer incremento: del objetivo 1, las zonas y rutas cargadas como datos iniciales, el tramo con su tipo de superficie y el primer tipo de elemento, el bacheo o daño de pavimento; del objetivo 2, el registro de la fecha y el autor por la vía de la aplicación; del objetivo 5, el sistema en contenedores, la documentación técnica y el informe de traspaso; y el objetivo 7, sin la prueba exploratoria. […]<!-- etapa 6: Final-Plan-Trabajo.md:L250-L254 -->

**Para reproducirlo:**
1. Leé el objetivo general de la práctica, citado en la parte 2, y escribí el Product Goal en una frase que nombre un estado del producto: ni una lista ni una actividad.
2. Armá la tabla: una fila por cada uno de los siete objetivos de producto (el tercer «qué no es» de la parte 2), y en la segunda columna la parte que compromete el párrafo citado arriba.
3. Marcá en qué fila cae la porción E1 → E2, y qué filas quedan en «Nada».
4. Compará tu frase y tu tabla con el paso 3 de `Descenso-Vial.md` (EJ-N7.6).

#### 5. Preguntas guía

- ¿Qué del Product Goal queda fuera de las 60 horas del compromiso?
  *Pista:* la tabla del paso 3, en la parte 4, y el segundo bloque de la parte 2.
- Tu equipo escribe como Product Goal «Alta de tramos, alta de bacheos, inicio de sesión». ¿Qué es eso, y cómo lo reescribís?
  *Pista:* el «qué no es» del primer bloque de la parte 2, sobre la lista de funcionalidades.
- ¿Por qué los siete «objetivos de producto» del Plan no son el Product Goal, si se llaman casi igual? ¿En qué se convierten?
  *Pista:* el tercer «qué no es» del primer bloque de la parte 2, y el paso 4 de `Descenso-Vial.md`.
- Si en el Encuentro 1 el organismo pidiera pasar a otra etapa de la hoja de ruta, ¿qué dice la Scrum Guide que tiene que pasar con el objetivo de ahora?
  *Pista:* la cita «fulfill (or abandon)», en el primer bloque de la parte 2.
- ¿Quién cumple en el caso parte de la función del Product Owner, y qué aprueba?
  *Pista:* el final del primer párrafo de la parte 2 y el [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->.
- ¿Cuándo no aplica? En Scrum siempre hay uno, porque es el compromiso del Product Backlog. En un producto chico puede coincidir con la visión, pero se escribe igual (criterio de esta guía). En la PPS no coinciden: la visión abarca seis etapas y la práctica empieza la primera.
  *Pista:* la cita «For the Product Backlog it is the Product Goal», en el primer bloque de la parte 2, y el diagrama del segundo bloque.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «ABM de tramos y bacheos» (una lista; ABM es alta, baja y modificación) | «El módulo de red vial e inventario de la etapa base, completo» (un estado del producto) |
| «Un sistema que releve, evalúe y priorice la red» (es la visión entera) | El Product Goal de la etapa base, con la tabla de lo comprometido |
| «Terminar todo en 60 horas» (confunde el objetivo con el compromiso) | El objetivo es la etapa base completa; el compromiso es la parte de él que se entrega con 60 horas |

Las frases de la tabla son redacción de esta guía, salvo las que dicen de dónde salen.

**Antipatrones.** Tener dos Product Goal a la vez; escribirlo como lista de pantallas; no separar lo comprometido de lo que queda para las horas que sobren, y después no saber qué se evalúa; fijarlo en fechas; confundirlo con el Sprint Goal de un período.

**Puntos clave.**
- El Product Goal es un estado futuro del producto: el blanco contra el que se planifica.
- Uno por vez: se cumple o se abandona antes de tomar el siguiente.
- En el caso, es el módulo de red vial e inventario de la etapa base, completo; el compromiso de 60 horas es la parte que se entrega primero.
- Los «objetivos de producto» del Plan no son el Product Goal: los funcionales se vuelven épicas.

#### 7. Anexo

El Product Goal no tiene archivo propio en la guía: se comenta aquí. Va al principio del Product Backlog, que es donde lo pone la Scrum Guide ([T-N7.5.1](#t-n7-5-1)).

| Campo | Pregunta que lo completa |
| --- | --- |
| Product Goal | ¿Qué estado del producto se persigue en esta etapa? Una frase, sin lista |
| Etapa | ¿Qué etapa de la hoja de ruta es? |
| Lo comprometido | ¿Qué parte de cada objetivo de producto se entrega con las horas mínimas? |
| Lo que queda afuera | ¿Qué va a los Bloques, y qué a las etapas siguientes? |
| Quién lo desarrolla y lo comunica | ¿Quién cumple en el caso esa parte de la función del Product Owner? |
| Cómo se sabe que se cumplió | ¿Contra qué criterio se valida? El criterio de cierre del Plan (Anexo B) y el incremento ([T-N7.5.3](#t-n7-5-3)) |

**Lista de verificación.**
- [ ] Es una sola frase que describe un estado del producto.
- [ ] Es más chico que la visión y cabe en una etapa.
- [ ] Hay uno solo.
- [ ] La tabla dice qué se compromete de cada objetivo de producto y qué queda afuera.
- [ ] Dice quién lo desarrolla y lo comunica.

**Fuentes.**
- La Scrum Guide (ver [T-N7.2.2](#t-n7-2-2)): «Product Owner», «Scrum Artifacts» y «Commitment: Product Goal».
- En este repositorio: `01-Marco-De-Referencia/Marco-De-Referencia.md`, §4 y §9; `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/`.
