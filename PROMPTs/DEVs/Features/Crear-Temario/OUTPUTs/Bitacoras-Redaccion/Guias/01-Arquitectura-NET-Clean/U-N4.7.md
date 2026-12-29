<a id="u-n4-7"></a>
## U-N4.7 Usabilidad breve y accesibilidad

Marca PPS: esencial (la prueba con un usuario y su tasa de éxito) · complementario (heurísticas, tiempo en tarea y accesibilidad) · opcional (SUS)<!-- etapa 6: ART:L850 -->

**Qué es.** La pantalla del alta de un tramo ya está especificada ([U-N4.2](#u-n4-2)) y construida ([U-N4.3](#u-n4-3)), y sus pruebas automáticas dicen que hace lo que el flujo pide. Ninguna de esas pruebas dice si una persona de carga, sentada frente a la pantalla por primera vez, la puede usar. Esta unidad enseña a averiguarlo con cuatro instrumentos que miden cosas distintas: la revisión de un especialista contra una lista, sin participantes ([T-N4.7.1](#t-n4-7-1)); la prueba de una tarea con una persona real, que da la tasa de éxito ([T-N4.7.2](#t-n4-7-2)); el tiempo en tarea y el cuestionario SUS, que sirven para comparar dos versiones ([T-N4.7.3](#t-n4-7-3)); y los requisitos de accesibilidad escritos de modo que una prueba los pueda hacer fallar ([T-N4.7.4](#t-n4-7-4)). Es la «usabilidad breve» que pide el Plan de Trabajo de la PPS: «Usabilidad de una sola tarea (alta de tramo y bacheo) con un usuario de carga» (tarea T8)<!-- etapa 6: PA:L309 -->.

**Para quién.** El practicante (perfiles A, B y C) que cierra el panel del caso: el alta del tramo (E1, el escenario conducido del [marco de referencia](#mr-escenarios)<!-- etapa 6 -->) y, con el mismo guion, la del bacheo (E2). Las tablas de la parte 3 nombran también los otros [escenarios](#mr-escenarios)<!-- etapa 6 --> (E3 a E7) y los [contextos](#mr-contextos)<!-- etapa 6 --> C1 a C5, que cambian la respuesta dentro de un escenario. El actor que se observa es un usuario de carga, el nivel 2 del caso. La unidad entra en el incremento I5, el cierre, antes de [U-N5.7](#u-n5-7)<!-- etapa 6 --> de la guía 2<!-- etapa 6: ART:L473 -->. Allí, [T-N5.7.2](#t-n5-7-2)<!-- etapa 6 -->, «Usabilidad breve», hace la misma pregunta que esta unidad, con las dos tareas: «¿Puede una persona dar de alta un tramo y un bacheo sin ayuda?»<!-- etapa 6: ART:L937 -->. Esta unidad enseña a conducir y medir la prueba; U-N5.7 la pone en el plan de pruebas y registra los defectos que deja.

**Qué deja.** Un guion y una planilla para la prueba de una tarea, una sesión conducida por un practicante y observada por otro, con su registro (tarea, resultado y hallazgos), y dos requisitos de accesibilidad con su identificador, su criterio de WCAG 2.2 y una prueba que falla cuando el requisito no se cumple. Se comprueba con el registro de la sesión (la evaluación que fija la unidad<!-- etapa 6: ART:L850 -->) y con el punto 1 de la definición de terminado del Plan de Trabajo, «criterios de aceptación demostrados ante un compañero»<!-- etapa 6: PA:L239 -->: el compañero que observa es quien da fe del resultado.

**Qué hay que saber antes.**
- [U-N4.2](#u-n4-2) (guía 1, «Flujo e inventario de estados»): el flujo `FLU-ALTA-TRAMO`, la tabla de estados y el texto de cada error. La pantalla que se evalúa aquí es esa.
- [U-N4.3](#u-n4-3) (guía 1, «Formularios, validación y ABM»): el formulario del alta y el rechazo de la API mostrado en su campo.
- [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 --> (guía 1): qué quieren decir 400 y 422.
- La historia HC-2 del caso, con sus criterios «dado, cuando, entonces»: se da hecha en `Caso-De-Estudio.md`; se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Leer una prueba con bUnit: se da hecho en las pruebas del ejemplo; se aprende en la guía 2, [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->.
- Correr un contenedor: [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno).

**Ejemplo base: EJ-N4.14 (AC), la evaluación del alta de un tramo.** Lo usan las cuatro secciones; cada una muestra la parte que le toca.
- **Qué demuestra.** Cómo se evalúa la pantalla `/tramos/nuevo` después de construirla: el guion y la planilla de la prueba con un usuario de carga (`USABILIDAD/Guion.md` y `USABILIDAD/Registro.md`), la revisión heurística con su evidencia (`USABILIDAD/Revision-Heuristica.md`) y dos requisitos de accesibilidad de nivel A (`ACCESIBILIDAD.md`), cada uno con sus pruebas y una falla provocada que la prueba detecta.
- **Precondiciones.** Es una copia de EJ-N4.10, el ejemplo de [U-N4.2](#u-n4-2), con el prefijo cambiado: la misma solución, un proyecto por capa, el panel que nombra sólo `Contracts`. Lo que crece: cada campo del formulario dice, con `aria-describedby`, dónde están su ayuda y su mensaje de error, y se suman las pruebas de `tests/EJ-N4.14.Tramos.Panel.Tests/Accesibilidad/`. Pide el SDK que fija `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; para las pruebas con base y con la API, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Las pruebas usan NUnit 4.3.2 y bUnit 2.15.2, las versiones de `Directory.Packages.props` en la raíz del repositorio de guías. Para la prueba con un usuario: el panel y la API corriendo, un navegador, una persona de carga que no vio la pantalla y dos practicantes.
- **Resultado esperado.** 194 pruebas en verde con base y con la API (72 del panel); 14 de ellas comprueban los dos requisitos de accesibilidad, 10 sin API y 4 contra la API por loopback. Dos fallas provocadas fallan como corresponde, y en las dos la pantalla se ve igual y las pruebas del flujo siguen en verde ([T-N4.7.4](#t-n4-7-4), parte 4).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/` del repositorio de guías, con `README.md`, `FLU-ALTA-TRAMO.md`, `ACCESIBILIDAD.md`, `USABILIDAD/` y `SALIDA.md` (corrida del 2026-12-09); revisión `aa7a889`.
- **Lo que no se comprobó** (SIN VERIFICAR): **la prueba con un usuario no se condujo**, y `Registro.md` es la planilla vacía: ninguna tasa de éxito ni tiempo en tarea de este capítulo sale de una sesión. Tampoco se miró la pantalla en un navegador (el recorrido con Tab, el foco visible, lo que anuncia un lector de pantalla): las pruebas leen el HTML que dibuja bUnit y el que manda el servidor. El alta del bacheo, la otra tarea de T8, no está en esta copia: su pantalla es la de EJ-N4.11 ([U-N4.3](#u-n4-3)), y su consigna está en la parte 4 de [T-N4.7.2](#t-n4-7-2).
- **Los datos** (el tramo `RN99990040`, la ruta `RN9999`) son los del conjunto de ejemplo del caso: ILUSTRATIVO.

**Temas.** [T-N4.7.1 Heurísticas de Nielsen](#t-n4-7-1) · [T-N4.7.2 Tasa de éxito de tarea](#t-n4-7-2) · [T-N4.7.3 Tiempo en tarea y SUS](#t-n4-7-3) · [T-N4.7.4 Accesibilidad verificable](#t-n4-7-4)

<a id="t-n4-7-1"></a>
### T-N4.7.1 Heurísticas de Nielsen

Marca PPS: complementario<!-- etapa 6: ART:L850 --> · Escenarios: E1, E2 · C2, C4, C5 · Ejemplos: EJ-N4.14 (AC, ver la [apertura](#u-n4-7); aquí, `USABILIDAD/Revision-Heuristica.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A revisar una pantalla contra las diez heurísticas de Nielsen sin reclutar a nadie, a anotar cada fila con su evidencia, y a separar lo que la revisión encuentra (sospechas de un especialista) de lo que sólo una persona usando la pantalla puede confirmar.

**Qué se necesita.** La pantalla del alta y su flujo ([U-N4.2](#u-n4-2)), y la salida de sus pruebas.

Antes de traer a una persona de carga conviene limpiar lo que se ve sin ella: un botón que no avisa que espera al servidor, un rechazo que dice sólo «Error». La evaluación heurística es eso: alguien que conoce los principios recorre la pantalla con una lista de diez y anota dónde no se cumplen. Es barata y rápida, y tiene un costo conocido: encuentra problemas que en el uso real no molestan a nadie. Por eso su resultado no es un veredicto sino una lista de cosas para mirar en la prueba con un usuario ([T-N4.7.2](#t-n4-7-2)).

#### 2. Definición

Dos términos de apoyo. Una **heurística** es una regla práctica, general, que orienta el juicio sin dar una respuesta exacta. Un **hallazgo** es un problema observado en una pantalla, escrito como lo que pasa (no como la solución), con la pantalla y el elemento donde pasa.

**¿Con qué lista revisa un especialista una pantalla sin reclutar usuarios?**

**Respuesta: con las diez heurísticas de usabilidad de Nielsen, en una evaluación heurística.**

La guía de UX de Lab-Documentos describe el instrumento así: la evaluación heurística, «hecha por especialistas contra un conjunto de principios, encuentra problemas sin necesidad de reclutar usuarios y a cambio produce falsos positivos: detecta violaciones de principio que en el contexto real no molestan a nadie» (guía de UX de Lab-Documentos, en adelante `DOC-UX`<!-- etapa 6: DOC-UX:L117 -->), y las diez heurísticas de Jakob Nielsen «siguen siendo el conjunto de referencia para esa evaluación» (`DOC-UX`<!-- etapa 6: DOC-UX:L119 -->). La lista la publica el Nielsen Norman Group (NN/g), con estos nombres: Visibility of System Status; Match Between the System and the Real World; User Control and Freedom; Consistency and Standards; Error Prevention; Recognition Rather than Recall; Flexibility and Efficiency of Use; Aesthetic and Minimalist Design; Help Users Recognize, Diagnose, and Recover from Errors; Help and Documentation (`NNG-10`). Resuelve llegar a la prueba con usuarios sin los problemas evidentes, que gastarían la sesión en tropiezos que cualquiera ve. **Qué no es:**
- **La prueba con un usuario.** En la revisión nadie intenta la tarea: el especialista imagina el uso. Lo que encuentra es una opinión fundada, con falsos positivos (`DOC-UX`<!-- etapa 6: DOC-UX:L117 -->). Si una persona de carga tropieza en el mismo lugar durante la prueba, el hallazgo pasa de sospecha a observación.
- **Una lista de accesibilidad.** Las heurísticas preguntan si la pantalla se entiende y se usa bien; los criterios de WCAG preguntan si se puede usar con teclado, con lector de pantalla o sin ver el color. Son listas distintas, y la de accesibilidad es de [T-N4.7.4](#t-n4-7-4).
- **Las pruebas automáticas.** `FlujoDelAltaTests` dice que la pantalla pasa al estado correcto en cada rama; no dice si la persona entiende el estado.

Las dos heurísticas que más se cruzan con lo que ya hizo el capítulo [U-N4.2](#u-n4-2) son la primera y la novena. La primera pide que el diseño mantenga a la persona informada de lo que pasa: «The design should always keep users informed about what is going on, through appropriate feedback» (`NNG-10`, heurística 1). La novena, que los mensajes de error estén «expressed in plain language (no error codes)» y digan con precisión cuál es el problema (`NNG-10`, heurística 9). La guía de Lab-Documentos da el ejemplo de cada una: «un botón Confirmar que no informa que está esperando al servidor viola la primera, y un `409` traducido como «Error» viola la novena» (`DOC-UX`<!-- etapa 6: DOC-UX:L119 -->).

El artefacto que deja la sección, la revisión con sus hallazgos, es la lista de lugares que la prueba con un usuario tiene que mirar ([T-N4.7.2](#t-n4-7-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La revisión de `/tramos/nuevo` antes de la prueba con la persona de carga | C2: se revisa el panel web; la captura del teléfono tiene sus propias pantallas (guía 7). C4: la superficie se elige de una lista, y eso cumple la heurística 6 (reconocer antes que recordar). C5: con un dato que falta o que no está en el diccionario, la que manda es la 9: el rechazo tiene que decir qué dato y qué hacer |
| E2 | La misma revisión, aplicada a la pantalla del alta del bacheo de EJ-N4.11 ([U-N4.3](#u-n4-3)); esa pantalla no se revisó en este ejemplo | C4 y C5: los valores de catálogo, como la superficie del tramo, se eligen de una lista |
| E7 | La revisión se planifica junto con la prueba: entra en la tarea del cierre como paso previo | — |
| E3 a E6 · No aplica | E3 se trabaja desde QGIS, con su propia interfaz; E4 levanta el sistema, no lo evalúa; E5 es de la app de la guía 7; E6 queda fuera del compromiso | — |

#### 4. Ejemplos concretos

**EJ-N4.14 (AC, ver la [apertura](#u-n4-7)): la revisión heurística del alta.** La revisión la hizo quien construyó el ejemplo, leyendo el código y las salidas de las pruebas. Es una debilidad, y el archivo la dice: lo ideal es que revise alguien que no hizo la pantalla. Cada fila lleva su evidencia: un paso de una `SALIDA.md` o un archivo del ejemplo; lo que sólo se ve en un navegador dice «no revisado». El archivo, completo (se escribe a mano):

~~~markdown
# Revisión heurística · La pantalla de alta de un tramo

La pantalla `/tramos/nuevo` mirada contra las diez heurísticas de Nielsen, **sin participantes**. La hizo quien construyó el ejemplo, leyendo el código y las salidas medidas: es la opinión de un revisor, con su evidencia al lado, y puede tener falsos positivos. No reemplaza la prueba con un usuario ([`Guion.md`](Guion.md)); sirve para llegar a ella sin los problemas que se ven sin nadie.

Fuente de las heurísticas: Jakob Nielsen, «10 Usability Heuristics for User Interface Design», Nielsen Norman Group, publicado el 24/4/1994 y revisado el 30/1/2024 (https://www.nngroup.com/articles/ten-usability-heuristics/), consultado el 2026-12-09. Los nombres en castellano son traducción de este ejemplo; entre paréntesis, el original.

**Evidencia:** «EJ-N4.10, paso n» es un paso de `../EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md`; «paso n» a secas, de `SALIDA.md` de esta carpeta. Lo que pide un navegador y no se miró dice «no revisado».

| N.º | Heurística | Lo que hace la pantalla | Evidencia | Hallazgo |
| --- | --- | --- | --- | --- |
| 1 | Que se vea el estado del sistema (Visibility of System Status) | Mientras espera a la API, el botón dice «Guardando…» y queda deshabilitado; al guardar, «Tramo RN99990040 guardado.» con los datos que publicó la API | EJ-N4.10, paso 4 | — |
| 2 | Que hable como el mundo real (Match Between the System and the Real World) | Los rótulos son los del diccionario del caso: código, superficie, progresiva de origen y de destino en km. El 400 del framework, en inglés, no se muestra: el panel pone su texto | EJ-N4.10, pasos 4 y 7 | — |
| 3 | Control y libertad (User Control and Freedom) | «Cancelar» vuelve a la lista sin guardar; después del alta, «Cargar otro tramo» y «Ver los tramos» | `AltaDeTramo.razor` | H1: un alta guardada por error no se deshace desde esta pantalla (la baja es otro tema) |
| 4 | Consistencia y estándares (Consistency and Standards) | Botón primario y secundario con las clases de la hoja del panel; el formulario usa controles nativos | `AltaDeTramo.razor`, `panel.css` | no revisado en navegador |
| 5 | Prevenir errores (Error Prevention) | La guarda de `Enviando` impide un segundo alta con un doble envío. Las reglas (ruta que existe, rango de progresivas, formato) se conocen recién al guardar | EJ-N4.10, paso 12 | H2: el rango de las progresivas no se dice antes de guardar |
| 6 | Reconocer antes que recordar (Recognition Rather than Recall) | La superficie se elige de una lista. El código hay que escribirlo, y la ruta tiene que existir: la persona tiene que recordar qué rutas hay | `AltaDeTramo.razor`; el 422 «La ruta RN1234 no existe.», EJ-N4.10, paso 9 | H3: no hay lista ni ayuda de las rutas existentes |
| 7 | Flexibilidad y eficiencia (Flexibility and Efficiency of Use) | Una sola tarea, de cuatro campos: no hay atajos que evaluar | — | no aplica a esta prueba |
| 8 | Diseño estético y mínimo (Aesthetic and Minimalist Design) | Cuatro campos, una ayuda y dos botones | `AltaDeTramo.razor` | no revisado en navegador |
| 9 | Reconocer, diagnosticar y recuperarse de los errores (Help Users Recognize, Diagnose, and Recover from Errors) | Cada rechazo va debajo de su campo, con el texto de la regla; lo cargado queda; al corregir, el mensaje se va. Si el 422 se tratara como un error cualquiera, la persona leería «…(respuesta 422)…» sin saber qué campo cambiar | EJ-N4.10, pasos 9 y 11; pasos 3 y 5 de esta carpeta | — |
| 10 | Ayuda y documentación (Help and Documentation) | Sólo el código tiene un ejemplo («Por ejemplo, RN99990040.»); las progresivas no dicen su formato decimal | `AltaDeTramo.razor` | H4: ¿coma o punto en «31,5»? Lo dirá la prueba con usuario |

**Las dos preguntas del tema.** Si el alta no avisara que espera al servidor, fallaría la 1. Si un rechazo de la API se mostrara sólo como «Error», fallaría la 9: es la falla 1 de EJ-N4.10 (paso 11).

**Lo que sigue.** H2, H3 y H4 son lo que la prueba con un usuario de carga tiene que mirar: si la persona tropieza ahí, el hallazgo pasa de opinión a observación, y va a `Registro.md`.
~~~

Cómo leer la tabla. Las filas 1, 2 y 9 no tienen hallazgo porque [U-N4.2](#u-n4-2) ya las trabajó: el estado «Enviando» con su texto, los rótulos del diccionario y el mensaje de cada regla en su campo. La falla provocada 1 de EJ-N4.10 es justamente la heurística 9 rota a propósito: sin la rama del 422, el rechazo cae en el error inesperado y la persona lee «respuesta 422» sin saber qué campo cambiar (`EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md`, paso 11, en [T-N4.2.3](#t-n4-2-3)). Las filas 4 y 8 dicen «no revisado en navegador», porque el aspecto no se mira leyendo el código. Las filas 5, 6 y 10 dejan tres hallazgos (H2 a H4) que son sospechas: la prueba con un usuario dirá si molestan.

#### 5. Preguntas guía

- ¿Qué heurística falla si el alta no informa que espera al servidor?; ¿cuál, si un rechazo de la API se muestra sólo como «Error»?
  *Pista:* [T-N4.7.1](#t-n4-7-1): la parte 2, el último párrafo, y la tabla de la parte 4.
- Tomá la pantalla del alta del bacheo de [U-N4.3](#u-n4-3) y revisala con la misma tabla: ¿qué heurística aprovecha que el tipo de bacheo salga del catálogo?
  *Pista:* [T-N4.7.1](#t-n4-7-1): la tabla de la parte 4, y cómo el ejemplo trata la superficie.
- ¿Qué hallazgo de la tabla puede ser un falso positivo, y qué tendría que pasar en la prueba con un usuario para descartarlo?
  *Pista:* [T-N4.7.1](#t-n4-7-1): la cita de `DOC-UX`<!-- etapa 6: DOC-UX:L117 --> en la parte 2 y el párrafo «Lo que sigue» del ejemplo.
- ¿Por qué conviene que la revise alguien que no construyó la pantalla?
  *Pista:* [T-N4.7.1](#t-n4-7-1): el primer párrafo de la parte 4.
- ¿Cuándo no aplica? Cuando no hay pantalla que una persona use (una API sin interfaz, un proceso nocturno): ahí no hay estado que mostrar ni error que leer. Tampoco reemplaza la prueba con un usuario cuando lo que se quiere saber es si la tarea se completa.
  *Pista:* [T-N4.7.1](#t-n4-7-1): la parte 2, «Qué no es».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La pantalla es intuitiva» | Diez filas, una por heurística, cada una con lo que hace la pantalla y su evidencia |
| Un hallazgo que dice la solución: «Agregar un desplegable de rutas» | Un hallazgo que dice lo observado: «no hay lista ni ayuda de las rutas existentes» (H3) |
| Una fila sin evidencia | La fila apunta a un paso de `SALIDA.md` o a un archivo; lo que no se miró dice «no revisado» |
| La revisión como veredicto: «aprobada» | La revisión como lista de lo que la prueba con un usuario tiene que mirar |
| Revisa sólo quien hizo la pantalla, sin decirlo | Se dice quién revisó; si fue quien construyó, se declara como debilidad |

**Antipatrones.** La heurística como adorno: nombrar las diez sin aplicarlas a ningún elemento. La revisión que se presenta como prueba de usabilidad: nadie usó la pantalla. El hallazgo que culpa a la persona («el usuario no lee la ayuda»). Arreglar los hallazgos antes de la prueba sin decirlo: la prueba ya no puede confirmar si molestaban.

**Puntos clave.**
- La evaluación heurística encuentra problemas sin reclutar a nadie, y produce falsos positivos.
- Cada fila lleva su evidencia; lo que no se miró se dice.
- Un hallazgo describe lo que pasa, no la solución.
- Lo que la revisión sospecha, la prueba con un usuario lo confirma o lo descarta.

#### 7. Anexo

Plantilla comentada de la revisión heurística (una fila por heurística; el archivo de EJ-N4.14, `USABILIDAD/Revision-Heuristica.md`, es el modelo):

| Campo | Pregunta que lo completa |
| --- | --- |
| N.º y heurística | ¿Cuál de las diez, con su nombre original al lado si se traduce? |
| Lo que hace la pantalla | ¿Qué hace la pantalla, en concreto, respecto de esta heurística? (no si la cumple: qué hace) |
| Evidencia | ¿En qué paso de una `SALIDA.md`, archivo o captura se ve? ¿O dice «no revisado»? |
| Hallazgo | ¿Qué problema se observa, sin proponer la solución? ¿Con qué número (H1, H2…) lo va a buscar la prueba con un usuario? |
| Encabezado | ¿Quién revisó, sobre qué versión, con qué fuente de las heurísticas y en qué fecha? |

**Lista de verificación.**
- [ ] Están las diez heurísticas, con la fuente y la fecha de consulta.
- [ ] Cada fila tiene evidencia o dice «no revisado».
- [ ] Ningún hallazgo propone la solución.
- [ ] Se dice quién revisó y si construyó la pantalla.
- [ ] Los hallazgos pasan a la prueba con un usuario como cosas para mirar.

**Fuentes.**
- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos, revisión `19fa5b9`: la guía de UX (`DOC-UX`), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`, L117, L119.
- Jakob Nielsen, *10 Usability Heuristics for User Interface Design* (`NNG-10`), Nielsen Norman Group, https://www.nngroup.com/articles/ten-usability-heuristics/ (publicado el 24/4/1994, revisado el 30/1/2024; consultado el 2026-12-09).
- `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/USABILIDAD/Revision-Heuristica.md` y `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md` del repositorio de guías (corridas del 2026-12-09).

<a id="t-n4-7-2"></a>
### T-N4.7.2 Tasa de éxito de tarea

Marca PPS: esencial<!-- etapa 6: PA:L309; ART:L850 --> · Escenarios: E1, E2 · C1, C2 · Ejemplos: EJ-N4.14 (AC, ver la [apertura](#u-n4-7); aquí, `USABILIDAD/Guion.md` y `USABILIDAD/Registro.md`; la sesión, sin conducir)

#### 1. Resumen ejecutivo

**Qué se aprende.** A conducir la prueba de una tarea con una persona de carga, sin ayudarla; a decidir de antemano qué cuenta como «sin ayuda»; a registrar lo que pasa con la hora; y a informar la tasa de éxito con el número de participantes al lado.

**Qué se necesita.** El panel y la API corriendo sobre la base sembrada (EJ-N4.14), un navegador, una persona de carga que no haya visto la pantalla y dos practicantes: uno conduce y otro observa.

Las pruebas automáticas de [U-N4.2](#u-n4-2) dicen que la pantalla pasa al estado correcto cuando la API responde. No dicen si la persona encuentra dónde se da de alta un tramo, si entiende «progresiva de origen» o si sabe qué hacer después de un rechazo. Eso sólo se ve mirando a alguien que lo intenta. La tasa de éxito es el número que sale de mirar: cuántos de los que lo intentaron lo completaron sin ayuda. El Plan de Trabajo pide la prueba de una tarea<!-- etapa 6: PA:L309 -->; la tasa es la medida que la guía de UX da para aceptar un flujo (`DOC-UX`<!-- etapa 6: DOC-UX:L125 -->). Las dos juntas son la parte esencial de esta unidad.

#### 2. Definición

Dos términos de apoyo. Un **participante** es la persona que intenta la tarea en la prueba; no es quien la conduce ni quien la observa. **Pensar en voz alta** es pedirle al participante que diga lo que va pensando mientras hace la tarea, para que quien observa sepa por qué duda.

**¿Cómo se comprueba, observando a un usuario real, si completa el alta sin ayuda?**

**Respuesta: con una prueba de usabilidad de una tarea, cuyo resultado es la tasa de éxito: la proporción de participantes que completan la tarea sin ayuda.**

La definición es de la guía de UX de Lab-Documentos, que la da como instrumento de medición: la tasa de éxito de tarea mide la eficacia, se obtiene como la «Proporción de participantes que completan la tarea sin ayuda» y su uso característico es el «Criterio de aceptación de un flujo» (`DOC-UX`<!-- etapa 6: DOC-UX:L125 -->). La misma guía dice por qué conviene: las pruebas de usabilidad moderadas, «observar a alguien intentando completar una tarea real sin ayuda», son «el instrumento de mayor retorno por hora invertida y el que produce evidencia directamente convertible en requisitos» (`DOC-UX`<!-- etapa 6: DOC-UX:L117 -->). El Nielsen Norman Group la define igual, como «the percentage of users who were able to complete a task in a study», y la pone en el centro: «User success is the bottom line of usability» (`NNG-EXITO`). Resuelve saber si la pantalla sirve para lo que se hizo, con una persona que hace ese trabajo. **Qué no es:**
- **La opinión de quien revisa.** La guía de UX lo pregunta así: «¿Se midió algo antes de rediseñar, o el criterio de mejora va a ser la opinión del que revise?» (`DOC-UX`<!-- etapa 6: DOC-UX:L388 -->). Que a quien construyó la pantalla le parezca clara no cuenta; tampoco la revisión heurística de [T-N4.7.1](#t-n4-7-1).
- **Una prueba automática.** Una prueba de bUnit o de Playwright ([T-N5.5.1](#t-n5-5-1)<!-- etapa 6 -->) repite pasos que alguien escribió; no puede dudar, ni leer mal un rótulo, ni buscar el alta en el lugar equivocado. Esta prueba no se automatiza ni se delega en un agente: la hace una persona.
- **El tiempo en tarea.** Cuánto tardó es otra medida, de eficiencia, y sirve para comparar versiones ([T-N4.7.3](#t-n4-7-3)).

**¿Qué cuenta como «sin ayuda»?**

**Respuesta: lo que el guion fija antes de la sesión, igual para todos: quien conduce no responde preguntas sobre la pantalla, y si interviene, el resultado es «con ayuda» y no suma a la tasa.**

Resuelve que el número no dependa del humor de quien conduce. Si cada uno decide en el momento cuándo dar una pista, dos sesiones con la misma pantalla dan resultados distintos. El guion de EJ-N4.14 lo resuelve así: a una pregunta, quien conduce responde «¿Qué harías si yo no estuviera?»; si la persona sigue trabada dos minutos o pide ayuda dos veces, quien conduce ayuda con lo mínimo y se anota «con ayuda» con lo que se dijo (parte 4). Los dos umbrales son decisión del guion, no de una norma: lo importante es fijarlos antes y aplicarlos igual (criterio de esta guía). **Qué no es:** un puntaje parcial. El Nielsen Norman Group admite a veces crédito parcial por una tarea a medias, con niveles nombrados con palabras (`NNG-EXITO`); esta guía no lo usa en la tasa: la definición de `DOC-UX`<!-- etapa 6: DOC-UX:L125 --> cuenta sólo a quien completa sin ayuda, y los otros dos resultados («con ayuda», «no completó») quedan en el registro con lo que pasó, que es lo que sirve para arreglar la pantalla.

**¿Qué dice una tasa calculada con una sola persona?**

**Respuesta: si esa persona pudo, no cuántas podrían; por eso la tasa se informa con el número de participantes al lado, «1 de 1» o «3 de 5», y nunca como porcentaje solo.**

Resuelve que un número chico no se lea como una medida del público entero. Con un participante la tasa es 0 o 1; con cinco, un participante cambia el resultado en veinte puntos. **Qué no es:** una estadística de la población de usuarios. La prueba breve del Plan de Trabajo es de un usuario de carga<!-- etapa 6: PA:L309 -->: sirve para encontrar dónde se traba una persona real, no para decir qué porcentaje de las personas de carga completa el alta.

El artefacto que deja la sección es el registro de la sesión: tarea, resultado, lo observado con la hora y los hallazgos. Con él, la guía 2 planifica la prueba y registra los defectos ([T-N5.7.2](#t-n5-7-2)<!-- etapa 6 -->), y la sección siguiente pregunta qué medir si se quiere comparar con otra versión.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La prueba del alta del tramo (HC-2) con una persona de carga, con su tasa | C2: se prueba el panel web en un navegador; con la captura del teléfono (guía 7) la tarea y el dispositivo cambian |
| E2 | La misma prueba con el alta del bacheo (HC-5), la otra tarea de T8: el guion sirve igual, con la consigna y los datos del bacheo que están en la parte 4; la pantalla es la de EJ-N4.11 ([U-N4.3](#u-n4-3)) | C5: si se le da un dato incompleto a propósito, lo que se observa es cómo se recupera del rechazo |
| E4 | La sesión se corre sobre el sistema levantado desde cero en el cierre (I5): el guion pide la base sembrada otra vez antes de cada sesión | — |
| E7 | La tasa de éxito es el criterio de aceptación de la tarea de usabilidad: «completó sin ayuda» se escribe antes de la sesión | C1, ver el párrafo de abajo |
| E3, E5, E6 · No aplica | E3 se trabaja desde QGIS; E5 es de la app de la guía 7; E6 queda fuera del compromiso | — |

**En C1, B frente a C.** Con B, la prueba es la aceptación de la tarea de usabilidad, con el criterio escrito en la historia. Con C, el guion y el criterio pueden ir a la especificación, pero la sesión no se delega: un agente puede escribir el guion, no puede ser el participante.

#### 4. Ejemplos concretos

**EJ-N4.14 (AC, ver la [apertura](#u-n4-7)): el guion, la planilla y cómo se levanta la pantalla.** La sesión no se condujo: lo que sigue es el material para conducirla, no un resultado.

Para levantar la pantalla, desde la carpeta del ejemplo, en tres terminales. Son las órdenes del lector, las de `README.md`; `SALIDA.md` (pasos 4 y 5) corrió lo mismo dentro del contenedor del SDK, unido a la red de la base (`--network container:tramos-pg`), sin publicar el puerto y con `dotnet run --no-build` (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# 1. la base
docker run --rm --name tramos-pg -e POSTGRES_PASSWORD=guias -p 127.0.0.1:5432:5432 \
  -v tramos-pg:/var/lib/postgresql postgis/postgis:18-3.7
# 2. la semilla y la API (la semilla borra la base «tramos»: correla con la API parada)
export ConnectionStrings__Tramos="Host=127.0.0.1;Port=5432;Username=postgres;Password=guias;Database=tramos"
dotnet run --project tests/EJ-N4.14.Tramos.Semilla
dotnet run --project src/EJ-N4.14.Tramos.WebAPI --urls http://127.0.0.1:5071
# 3. el panel, para la prueba con un usuario
dotnet run --project src/EJ-N4.14.Tramos.Panel --urls http://127.0.0.1:5081
```

La semilla deja «Sembrado: 2 zonas, 3 rutas y 2 tramos.» (`SALIDA.md`, paso 4). Se abre `http://127.0.0.1:5081/tramos`, no `/tramos/nuevo`: encontrar el alta es parte de la tarea. Antes de cada sesión, con la API parada, se vuelve a sembrar: la tarea da de alta `RN99990040`, y la sesión siguiente lo encontraría repetido.

El guion, completo (se escribe a mano):

~~~markdown
# Guion de la prueba de usabilidad · El alta de un tramo

Una prueba de **una tarea** con **un usuario de carga**: ¿completa el alta de un tramo sin ayuda? La conduce un practicante y la observa otro. El resultado va en [`Registro.md`](Registro.md), una planilla por sesión.

**Qué mide:** la tasa de éxito de la tarea, la proporción de participantes que la completan sin ayuda. Con un participante, es 0 o 1: dice si esta persona pudo, no cuántas podrían. **Qué no mide:** si la pantalla «gusta», ni lo que opina quien la construyó.

## 1. Antes de la sesión

- **El panel y la API corren** sobre la base sembrada con el conjunto de ejemplo del caso (ILUSTRATIVO), como dice `README.md`. Se abre `/tramos` en el navegador, no `/tramos/nuevo`: encontrar el alta es parte de la tarea.
- **Se prueba que la tarea se puede hacer** con el código de la consigna: si `RN99990040` ya está cargado por un ensayo anterior, se para la API, se vuelve a sembrar y se arranca de nuevo.
- **Roles.** Quien **conduce** lee la consigna, responde sólo lo que este guion permite y decide cuándo termina la tarea. Quien **observa** no habla: anota en el registro lo que la persona hace, dice y duda, con la hora.
- **El participante** es una persona de carga (o alguien que hace ese trabajo) que no vio esta pantalla. No se anota su nombre ni ningún dato personal: es «P1», «P2»…

## 2. Lo que se le dice al participante (leído, igual para todos)

> Gracias por venir. Vamos a probar una pantalla del panel, no a vos: si algo no sale, es un problema de la pantalla y es lo que queremos encontrar. Te voy a dar una tarea; hacela como lo harías en tu trabajo. Si podés, contá en voz alta lo que vas pensando. No te puedo ayudar mientras la hacés; si querés dejarla, decilo y está bien.

## 3. La tarea (leída y entregada en papel)

> Llegó el alta de un tramo nuevo de la ruta RN9999: el tramo RN99990040, pavimentado, que va del kilómetro 20 al 31,5. Cargalo en el panel. Avisá cuando creas que terminaste.

Los datos son los de la historia HC-2 del caso (ILUSTRATIVOS). La consigna no nombra botones ni menús.

## 4. Durante la tarea

- **Quien conduce no ayuda.** A una pregunta responde: «¿Qué harías si yo no estuviera?». Si la persona sigue trabada **dos minutos** sin avanzar, o pide ayuda dos veces (los dos umbrales son una decisión de este guion, no de una norma: se fijan antes y valen igual para todos), quien conduce ayuda con lo mínimo y se anota **«con ayuda»**, con lo que se dijo.
- **Quien observa anota,** con la hora: dónde busca el alta, qué campo duda, qué mensaje lee, qué hace después de un rechazo, cuándo dice que terminó.
- **Si aparece un rechazo** (por ejemplo, un dato mal tipeado), no se interviene: cómo se recupera es parte de lo que se observa.
- **El tiempo en tarea** se toma desde que termina de leerse la consigna hasta que la persona dice que terminó (opcional: sirve para comparar con otra versión, no para juzgar esta).

## 5. Qué cuenta como resultado

| Resultado | Cuándo |
| --- | --- |
| **Completó sin ayuda** | La pantalla muestra «Tramo RN99990040 guardado.» con los datos de la consigna, y nadie la ayudó |
| **Completó con ayuda** | Lo guardó, pero quien conduce intervino (§4) |
| **No completó** | Lo dejó, se agotó el tiempo (diez minutos), o dijo que terminó sin haberlo guardado, o guardó otros datos |

Sólo «completó sin ayuda» suma a la tasa de éxito. Que el tramo quede bien guardado se mira en la pantalla de éxito (los datos los publica la API) o en `/tramos`.

## 6. Al terminar

- Una sola pregunta abierta: «¿Hubo algo que te costó o te sorprendió?». Se anota tal cual.
- El cuestionario SUS es **opcional**: mide la satisfacción percibida y sirve para comparar mediciones, no da un valor absoluto. Si se usa, va aparte, con su fuente.
- Quien observa pasa los hallazgos a `Registro.md` el mismo día: qué pasó, en qué pantalla, y la heurística que toca (ver [`Revision-Heuristica.md`](Revision-Heuristica.md)), sin proponer todavía el arreglo.

## 7. Lo que esta prueba no es

No es la revisión heurística: ahí un especialista mira la pantalla contra una lista, sin participantes. No es una prueba automática: las pruebas de `tests/` dicen si la pantalla hace lo que el flujo pide; esta dice si una persona la puede usar.
~~~

Cuatro decisiones del guion, para mirar con cuidado. La consigna da los datos de la historia HC-2 («del kilómetro 20 al 31,5») y no nombra ni un botón: si dijera «tocá Nuevo tramo», la prueba mediría si la persona sabe seguir instrucciones. Los umbrales (dos minutos trabada, dos pedidos de ayuda, diez minutos en total) se escriben antes y no se cambian en la sesión. El participante no tiene nombre en el registro: es «P1», sin datos personales. Y el éxito se comprueba en la pantalla, con el texto que muestra el panel sólo cuando la API dijo que sí («Tramo RN99990040 guardado.», el acuse de [T-N4.3.5](#t-n4-3-5)), no con lo que la persona cree.

**La otra mitad de T8: el alta del bacheo.** El Plan pide la prueba con las dos altas, «alta de tramo y bacheo»<!-- etapa 6: PA:L309 -->. El guion de EJ-N4.14 trae sólo la del tramo, porque la pantalla del bacheo es la de EJ-N4.11 ([U-N4.3](#u-n4-3)). Para el bacheo se usa el mismo guion con otra consigna, armada con los datos de la historia HC-5 del caso (ILUSTRATIVOS) y, otra vez, sin nombrar botones ni menús:

> Se detectó un bacheo en el tramo RN99990020, en el kilómetro 3,25, de 1,80 metros cuadrados. Cargalo en el panel. Avisá cuando creas que terminaste.

El éxito se mira igual, en la pantalla: el panel de EJ-N4.11 muestra el acuse sólo con el bacheo que la API acaba de guardar, «Bacheo guardado en el tramo RN99990020, progresiva 3,25 km.» (`SALIDA.md` de EJ-N4.11, paso 10). Esa semilla ya trae un bacheo en el km 3,25 (`SALIDA.md` de EJ-N4.11, paso 7): verlo en la lista no prueba que la persona haya cargado el suyo; lo prueba el acuse. Esta consigna no se probó con ninguna sesión, como la del tramo.

La planilla, completa (se escribe a mano; en el ejemplo está vacía, como corresponde a una sesión que no se condujo):

~~~markdown
# Registro de la sesión · El alta de un tramo

Una copia de esta planilla por sesión (`Registro-P1.md`, `Registro-P2.md`…). Se llena durante y después de la sesión, según [`Guion.md`](Guion.md). **Esta planilla está vacía:** con este ejemplo no se condujo ninguna sesión con un usuario, y ningún resultado de aquí sale de una.

## Datos de la sesión

| Dato | Valor |
| --- | --- |
| Participante | P_ (sin nombre ni datos personales) |
| Fecha y hora | |
| Conduce | |
| Observa | |
| Versión del panel | (la revisión del repositorio, `git rev-parse --short HEAD`) |
| Navegador y dispositivo | |

## La tarea

| Dato | Valor |
| --- | --- |
| Resultado | Completó sin ayuda / Completó con ayuda / No completó |
| Si hubo ayuda, qué se dijo y cuándo | |
| Tiempo en tarea (opcional) | mm:ss |
| Lo que dijo al terminar | |

## Lo observado, con la hora

| Hora | Pantalla | Qué hizo o dijo |
| --- | --- | --- |
| | | |

## Hallazgos

| N.º | Qué pasó (lo observado, no la solución) | Pantalla y elemento | Heurística | ¿Impidió completar la tarea? |
| --- | --- | --- | --- | --- |
| 1 | | | | Sí / No |

## La tasa de éxito, con todas las sesiones

tasa de éxito = participantes que completaron sin ayuda ÷ participantes

Se informa con el número de participantes al lado («1 de 1», «3 de 5»): con pocos, el porcentaje solo engaña.
~~~

La columna «¿Impidió completar la tarea?» reemplaza una escala de gravedad: con una sola tarea, lo que importa de cada hallazgo es si dejó a la persona sin terminar. Una escala de gravedad propia no se adoptó porque no se verificó ninguna (criterio de esta guía). La fila «Versión del panel» ata el resultado a un commit: si la pantalla cambia, la tasa de antes no vale para la nueva.

**Lo que queda por hacer, y quién lo hace.** Conducir la sesión es la actividad de la unidad: la hace el practicante, con una persona de carga, sobre la pantalla que construyó. Ningún resultado de este capítulo la reemplaza: la tasa de EJ-N4.14 no existe hasta que alguien la mida.

#### 5. Preguntas guía

- ¿Qué cuenta como «sin ayuda»? Si la persona pregunta «¿la progresiva va con coma?» y quien conduce dice «probá», ¿fue ayuda?
  *Pista:* [T-N4.7.2](#t-n4-7-2): el segundo bloque de la parte 2 y el §4 del guion.
- «¿Se midió algo antes de rediseñar?» (`DOC-UX`<!-- etapa 6: DOC-UX:L388 -->): si después de la sesión se cambia la ayuda de las progresivas, ¿qué hay que hacer para saber si mejoró?
  *Pista:* [T-N4.7.2](#t-n4-7-2): el tercer bloque de la parte 2, y [T-N4.7.3](#t-n4-7-3).
- La persona dice «listo» con el formulario todavía abierto y un mensaje de error debajo del código. ¿Qué resultado se anota?
  *Pista:* [T-N4.7.2](#t-n4-7-2): el §5 del guion.
- ¿Por qué la consigna no dice «tocá Nuevo tramo»?
  *Pista:* [T-N4.7.2](#t-n4-7-2): el párrafo «Cuatro decisiones del guion».
- ¿Qué hallazgos de la revisión heurística de [T-N4.7.1](#t-n4-7-1) hay que mirar durante la sesión?
  *Pista:* [T-N4.7.2](#t-n4-7-2): el párrafo «Lo que sigue» de `Revision-Heuristica.md`.
- ¿Cuándo no aplica? Cuando no hay una tarea que una persona haga en la pantalla (un servicio sin interfaz), o cuando no se consigue ninguna persona que haga ese trabajo: una sesión con un compañero que construyó el panel no mide lo mismo, y si se hace, se dice.
  *Pista:* [T-N4.7.2](#t-n4-7-2): la parte 2, «Qué no es», y el §1 del guion, «El participante».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Se la mostramos a un compañero y le gustó» | Una persona de carga intentó la tarea sin ayuda; el resultado está en el registro con la hora |
| La consigna dice qué botones tocar | La consigna da los datos de la historia y no nombra la interfaz |
| Quien conduce decide en el momento cuándo ayudar | Los umbrales se fijan en el guion, antes, y valen igual para todos |
| «Tasa de éxito: 100 %» | «1 de 1 completó sin ayuda», con la versión del panel |
| El registro anota la solución: «poner un desplegable» | El registro anota lo que pasó: «buscó la ruta en la lista de tramos» |
| El participante con nombre y apellido | «P1», sin datos personales |

**Antipatrones.** Ayudar «un poquito» y anotar «sin ayuda». Probar con quien hizo la pantalla. Explicar la pantalla antes de la tarea. Defender la pantalla durante la sesión («es que ese campo…»). Informar un porcentaje sin el número de participantes. Probar contra una base que ya tiene el tramo de la consigna: la persona falla por el dato, no por la pantalla.

**Puntos clave.**
- La tasa de éxito es la proporción de participantes que completan la tarea sin ayuda.
- «Sin ayuda» se define en el guion, antes de la sesión.
- Con pocos participantes, la tasa se informa como «n de m».
- La prueba la hace una persona real; no se automatiza ni se delega.

#### 7. Anexo

Plantilla comentada del guion (el de EJ-N4.14 es el modelo; la planilla se comenta con él):

| Parte | Pregunta que la completa |
| --- | --- |
| Qué mide y qué no | ¿Qué número sale de la prueba, y qué cosas no dice? |
| Antes de la sesión | ¿Qué tiene que estar corriendo, con qué datos, y cómo se comprueba que la tarea se puede hacer? |
| Roles | ¿Quién conduce, quién observa, y qué puede decir cada uno? |
| Participante | ¿Quién es (rol, no nombre) y por qué no vio la pantalla? |
| Texto de bienvenida | ¿Qué se le dice, igual para todos, para que sepa que se prueba la pantalla y no a la persona? |
| Consigna | ¿Qué datos de la historia se le dan, sin nombrar la interfaz? |
| Durante la tarea | ¿Qué responde quien conduce a una pregunta? ¿Con qué umbrales interviene? ¿Qué anota quien observa? |
| Resultados | ¿Qué cuenta como «completó sin ayuda», «con ayuda» y «no completó», y dónde se mira que el dato quedó guardado? |
| Al terminar | ¿Qué única pregunta se hace, y adónde van los hallazgos? |
| Planilla | ¿Qué versión del panel se probó, con qué navegador? ¿Cómo se calcula e informa la tasa? |

**Lista de verificación.**
- [ ] La consigna da datos de la historia y no nombra botones ni menús.
- [ ] Los umbrales de ayuda y de tiempo están escritos antes de la sesión.
- [ ] El éxito se comprueba en la pantalla, con el dato guardado.
- [ ] El registro tiene la versión del panel y ningún dato personal.
- [ ] La tasa se informa como «n de m».
- [ ] Los hallazgos dicen lo que pasó, no la solución.

**Fuentes.**
- `DOC-UX` (ver [T-N4.7.1](#t-n4-7-1)): L117, L125, L388.
- Jakob Nielsen y Raluca Budiu, *Success Rate: The Simplest Usability Metric* (`NNG-EXITO`), Nielsen Norman Group, https://www.nngroup.com/articles/success-rate-the-simplest-usability-metric/ (publicado el 17/2/2001, revisado el 20/7/2021; consultado el 2026-12-09).
- `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/README.md`, `USABILIDAD/Guion.md`, `USABILIDAD/Registro.md` y `SALIDA.md` (pasos 4 y 5) del repositorio de guías (2026-12-09); `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/SALIDA.md` (pasos 7 y 10), para la consigna del bacheo.

<a id="t-n4-7-3"></a>
### T-N4.7.3 Tiempo en tarea y SUS

Marca PPS: complementario (tiempo en tarea) · opcional (SUS)<!-- etapa 6: ART:L850 --> · Escenarios: E1, E2 · Ejemplos: EJ-N4.14 (AC, ver la [apertura](#u-n4-7); aquí, la medición del tiempo en el guion y la columna de la planilla; sin medición)

#### 1. Resumen ejecutivo

**Qué se aprende.** A medir el tiempo en tarea para comparar dos versiones de una pantalla, a resumirlo con la mediana, y a leer un puntaje SUS como lo que es: una medida para comparar, no una nota.

**Qué se necesita.** El guion de [T-N4.7.2](#t-n4-7-2) y dos versiones de la pantalla que se quieran comparar.

La prueba de [T-N4.7.2](#t-n4-7-2) dice si la persona pudo. Cuando la pantalla cambia (por ejemplo, después de arreglar la ayuda de las progresivas), aparece otra pregunta: ¿la nueva se usa más rápido que la anterior? Para eso sirven el tiempo en tarea, que mide eficiencia, y el cuestionario SUS, que mide la satisfacción percibida. Las dos son medidas de comparación: con una sola versión no dicen nada que se pueda usar. Por eso en EJ-N4.14 quedan como opcionales y sin medir.

#### 2. Definición

Un término de apoyo. La **mediana** de una lista de números es el valor del medio cuando se los ordena; si la lista es par, el promedio de los dos del medio. A diferencia del promedio, un valor extremo (alguien que tardó diez minutos) no la arrastra.

**¿Cómo se sabe si la versión nueva se usa más rápido que la anterior?**

**Respuesta: midiendo el tiempo en tarea con la misma tarea en las dos versiones y comparando las medianas.**

La guía de UX de Lab-Documentos lo da como segundo instrumento: el tiempo en tarea mide la eficiencia, se obtiene como la «Mediana del tiempo hasta completar» y su uso característico es la «Comparación entre versiones» (`DOC-UX`<!-- etapa 6: DOC-UX:L126 -->). Resuelve decidir con un dato si un cambio mejoró la pantalla. Como la fuente lo define «hasta completar», el tiempo se toma de quienes completaron la tarea; quien no la completó queda en la tasa, no en el tiempo (criterio de esta guía, leído de esa definición). **Qué no es:** la tasa de éxito. La tasa mide eficacia (¿pudo?) y el tiempo mide eficiencia (¿cuánto le costó?) (`DOC-UX`<!-- etapa 6: DOC-UX:L125-L126 -->): una pantalla puede ser más rápida y dejar a más gente sin terminar. Tampoco es un juicio sobre una sola versión: «tardó 3 minutos» no dice si es mucho o poco sin otra versión al lado.

Un cálculo, para ver la mediana (ILUSTRATIVO: los tiempos son inventados, no salen de ninguna sesión). Si cinco personas completan el alta en 1:40, 2:05, 2:10, 2:30 y 9:50, la mediana es 2:10, el tercer valor ordenado; el promedio sería 3:39, arrastrado por quien tardó casi diez minutos. Ese caso extremo no se borra: va al registro, porque es probable que ahí haya un hallazgo.

**¿Cómo se compara lo que las personas sienten al usar dos versiones de la pantalla?**

**Respuesta: con el cuestionario SUS (System Usability Scale), diez preguntas que dan un puntaje de 0 a 100 que sirve para comparar mediciones del mismo instrumento.**

La guía de UX lo describe como el tercer instrumento: mide la «Satisfacción percibida», con un «Cuestionario de 10 ítems, puntaje 0–100», y su uso característico es el «Seguimiento longitudinal; comparación entre productos» (`DOC-UX`<!-- etapa 6: DOC-UX:L127 -->). Lo propuso John Brooke, y su puntaje «no es un porcentaje y no debe leerse como tal; su utilidad está en la comparación entre mediciones del mismo instrumento, no en su valor absoluto» (`DOC-UX`<!-- etapa 6: DOC-UX:L129 -->). El Nielsen Norman Group dice lo mismo: «the 0–100 score is not equivalent to a percentage score, such as on an exam» (`NNG-SUS`). Resuelve tener una medida de la impresión de la persona que se puede repetir igual en otra versión. **Qué no es:** una nota ni una tasa. Un 70 no quiere decir que «al 70 % le gustó», ni que la pantalla aprobó. Y no reemplaza la observación: una persona puede puntuar alto una pantalla con la que no completó la tarea. El texto de las diez preguntas no se transcribe aquí porque no se verificó contra la fuente original: quien lo use lo toma de su fuente y la cita (SIN VERIFICAR).

El artefacto que deja la sección es una columna más en el registro (el tiempo, en `mm:ss`) y, si se usa, el puntaje SUS de cada participante, siempre con la versión del panel al lado. Con eso, la sección siguiente pasa de cómo se usa la pantalla a quién puede usarla: con teclado, sin ver el borde rojo ([T-N4.7.4](#t-n4-7-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Comparar el alta del tramo antes y después de un cambio (por ejemplo, la ayuda de las progresivas, H4 de [T-N4.7.1](#t-n4-7-1)) | C2: un tiempo medido en el navegador de escritorio no se compara con uno medido en el teléfono |
| E2 | Lo mismo con el alta del bacheo | C5: si la consigna trae un dato que la API rechaza, el tiempo incluye la recuperación; las dos versiones tienen que tener la misma consigna |
| E3 a E7 · No aplica | E3 se trabaja desde QGIS; E4 levanta el sistema; E5 es de la guía 7; E6 queda fuera; en E7 el Plan pide la prueba de una tarea<!-- etapa 6: PA:L309 -->, que se acepta con la tasa (`DOC-UX`<!-- etapa 6: DOC-UX:L125 -->), no con el tiempo | — |

La fuente nombra otro uso del tiempo en tarea, la comparación «entre origen y destino» en un escenario de su propio ejemplo (`DOC-UX`<!-- etapa 6: DOC-UX:L126 -->). En el caso no se mide: el sistema de referencia es contraste, no requisito.

#### 4. Ejemplos concretos

**EJ-N4.14 (AC, ver la [apertura](#u-n4-7)): dónde se mide, y por qué no hay medición.** El ejemplo tiene una sola versión de la pantalla, así que no hay nada que comparar: el tiempo y el SUS quedan preparados y sin medir. El guion fija cuándo empieza y cuándo termina el tiempo (§4): «se toma desde que termina de leerse la consigna hasta que la persona dice que terminó (opcional: sirve para comparar con otra versión, no para juzgar esta)». La planilla tiene su fila: «Tiempo en tarea (opcional) | mm:ss». Y el SUS queda en el §6 del guion como opcional: «mide la satisfacción percibida y sirve para comparar mediciones, no da un valor absoluto. Si se usa, va aparte, con su fuente». El guion y la planilla completos están en la parte 4 de [T-N4.7.2](#t-n4-7-2).

Para comparar dos versiones con este material hacen falta tres cosas que el ejemplo no tiene: la segunda versión de la pantalla, con su commit en la fila «Versión del panel»; la misma consigna y el mismo tipo de participante en las dos; y quién mide el tiempo, que es quien observa, con un reloj, desde el final de la lectura de la consigna hasta el «terminé». Un tiempo tomado de los registros del servidor no sirve: mide desde que llega el pedido, no desde que la persona empieza a buscar el alta.

#### 5. Preguntas guía

- ¿Contra qué versión se compara? Si sólo hay una, ¿qué se hace con el tiempo medido?
  *Pista:* [T-N4.7.3](#t-n4-7-3): el primer bloque de la parte 2 y el primer párrafo de la parte 4.
- ¿Por qué el puntaje SUS no se lee como porcentaje?
  *Pista:* [T-N4.7.3](#t-n4-7-3): el segundo bloque de la parte 2, las dos citas.
- En el cálculo de la parte 2, ¿qué cambia si se usa el promedio en vez de la mediana, y qué se hace con quien tardó 9:50?
  *Pista:* [T-N4.7.3](#t-n4-7-3): el cálculo ILUSTRATIVO de la parte 2.
- ¿Se puede comparar el tiempo de quien no completó la tarea?
  *Pista:* [T-N4.7.3](#t-n4-7-3): la definición de `DOC-UX`<!-- etapa 6: DOC-UX:L126 --> y lo que esta guía lee de ella.
- ¿Cuándo no aplica? Cuando hay una sola versión y nada con qué compararla: medir el tiempo no da información, y la prueba breve del Plan es de una tarea<!-- etapa 6: PA:L309 -->, que se acepta con la tasa (`DOC-UX`<!-- etapa 6: DOC-UX:L125 -->). Tampoco cuando las dos versiones se probaron con tareas o personas distintas.
  *Pista:* [T-N4.7.3](#t-n4-7-3): el «Qué no es» del primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Tardó 3 minutos: es rápida» | «Mediana 2:10 en la versión nueva frente a 3:05 en la anterior, misma consigna, 5 y 5 participantes» (la forma; los números de este ejemplo serían inventados) |
| El promedio, con un caso extremo adentro | La mediana, y el caso extremo como hallazgo en el registro |
| «SUS de 70: el 70 % está satisfecho» | «SUS de 70 en la versión nueva frente a 62 en la anterior, mismo cuestionario» |
| El tiempo tomado de los registros del servidor | El tiempo tomado por quien observa, desde el final de la consigna |
| Se compara el tiempo de quien no terminó | El tiempo es de quienes completaron; los demás quedan en la tasa |

**Antipatrones.** Medir el tiempo de una sola versión y presentarlo como juicio. Cambiar la consigna entre las dos versiones. Mezclar participantes de carga con compañeros del equipo. Apurar a la persona porque se mide el tiempo: la prueba deja de medir lo que mide. Leer el SUS como nota.

**Puntos clave.**
- El tiempo en tarea mide eficiencia; la tasa de éxito, eficacia.
- El tiempo se resume con la mediana y sirve para comparar versiones.
- El SUS da de 0 a 100 y no es un porcentaje: sirve para comparar mediciones del mismo instrumento.
- Con una sola versión, el tiempo y el SUS quedan preparados y sin conclusiones.

#### 7. Anexo

Plantilla comentada de la comparación entre versiones (sin archivo propio: va como un apartado del registro cuando hay dos versiones):

| Campo | Pregunta que lo completa |
| --- | --- |
| Versiones | ¿Qué dos commits del panel se comparan, y qué cambió entre ellos? |
| Consigna | ¿Es la misma en las dos? |
| Participantes | ¿Cuántos en cada versión, y del mismo tipo (personas de carga que no vieron la pantalla)? |
| Tasa | ¿«n de m» en cada versión? |
| Tiempo | ¿Mediana de quienes completaron, en cada versión, tomada por quien observa? |
| SUS (opcional) | ¿El mismo cuestionario, con su fuente? ¿Puntajes por participante y su resumen? |
| Lectura | ¿Qué cambió, y qué no se puede concluir con tan pocos participantes? |

**Lista de verificación.**
- [ ] Hay dos versiones, cada una con su commit.
- [ ] La consigna y el tipo de participante son los mismos.
- [ ] El tiempo es de quienes completaron, resumido con la mediana.
- [ ] El SUS, si se usa, va con su fuente y no se lee como porcentaje.
- [ ] La conclusión dice cuántos participantes la sostienen.

**Fuentes.**
- `DOC-UX` (ver [T-N4.7.1](#t-n4-7-1)): L125, L126, L127, L129.
- Page Laubheimer, *Beyond the NPS: Measure Perceived Usability with the SUS, NASA-TLX, and the Single Ease Question* (`NNG-SUS`), Nielsen Norman Group, https://www.nngroup.com/articles/measuring-perceived-usability/ (publicado el 11/2/2018, revisado el 19/8/2026; consultado el 2026-12-09).
- `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/USABILIDAD/Guion.md` y `USABILIDAD/Registro.md` del repositorio de guías (2026-12-09).

<a id="t-n4-7-4"></a>
### T-N4.7.4 Accesibilidad verificable

Marca PPS: complementario<!-- etapa 6: ART:L850 --> · Escenarios: E1, E2 · C1, C2, C5 · Ejemplos: EJ-N4.14 (AC, ver la [apertura](#u-n4-7); aquí, `ACCESIBILIDAD.md`, el cambio de la pantalla, las pruebas de `Accesibilidad/` y las dos fallas provocadas)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir un requisito de accesibilidad con un identificador, un criterio de éxito de WCAG 2.2 con su número y su nivel, lo que se comprueba y la prueba que lo comprueba; a escribir esa prueba sobre el HTML de la pantalla; y a provocar la falla para ver que la prueba la detecta, aunque la pantalla se vea igual.

**Qué se necesita.** La pantalla del alta (EJ-N4.10, [U-N4.2](#u-n4-2)), leer una prueba de bUnit ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->) y el SDK o la imagen de la [apertura](#u-n4-7).

«El panel es accesible» no se puede comprobar: no dice para quién, con qué criterio ni cómo se sabría que no lo es. Esta sección escribe dos requisitos que sí se pueden comprobar, para el alta del tramo: que se complete sólo con teclado (criterio 2.1.1 de WCAG 2.2) y que un dato rechazado quede identificado y descrito en texto (criterio 3.3.1). Cada uno tiene su prueba, y cada prueba tiene una falla provocada: un cambio de una línea que no altera lo que se ve y que la prueba del flujo no detecta, pero la de accesibilidad sí. El Plan de Trabajo de la PPS no pide accesibilidad de la interfaz: buscada la raíz «accesib» en su texto completo, aparece cuatro veces, y las cuatro hablan de acceso: «accesible desde cualquier equipo»<!-- etapa 6: FPT:L135 -->, «accesible desde cualquier máquina»<!-- etapa 6: FPT:L203 --> y dos veces accesible «desde QGIS»<!-- etapa 6: FPT:L991, L1980 -->; WCAG no aparece. El tema es complementario, con dos criterios de nivel A.

#### 2. Definición

Cinco términos de apoyo. **WCAG** (Web Content Accessibility Guidelines) es la recomendación del W3C, el consorcio que publica los estándares de la web, sobre accesibilidad del contenido web; la edición vigente de la versión 2.2 es del 12 de diciembre de 2024. Un **criterio de éxito** es una condición numerada de WCAG que se cumple o no («2.1.1 Teclado»), con un **nivel de conformidad**: A, AA o AAA. Un **lector de pantalla** es el programa que lee en voz alta (o en braille) lo que hay en la pantalla, para quien no la ve. **ARIA** es un conjunto de atributos HTML (`aria-…`) que le dicen a ese programa lo que el HTML solo no dice: `aria-invalid="true"` marca un campo con error, y `aria-describedby` nombra los elementos que lo describen. El **foco** es el elemento que recibe lo que se teclea; `Tab` lo mueve al siguiente, y `tabindex="-1"` saca un elemento de ese recorrido.

**¿Cómo se escribe un requisito de accesibilidad que una prueba pueda hacer fallar?**

**Respuesta: con un identificador, el criterio de éxito de WCAG 2.2 que cumple (número, nombre y nivel), lo que se comprueba en esta pantalla y la prueba que lo comprueba.**

La guía de UX de Lab-Documentos lo plantea así: «La formulación inaceptable es «la aplicación debe ser accesible». La formulación verificable declara nivel de conformidad, alcance y criterios concretos de `WCAG 2.2`» (`DOC-UX`<!-- etapa 6: DOC-UX:L314 -->), y cierra su tabla de requisitos con la diferencia: «accesibilidad como intención y accesibilidad como requisito: la segunda tiene ID, dueño y prueba que falla» (`DOC-UX`<!-- etapa 6: DOC-UX:L327 -->). Su tabla de ejemplo, para otro dominio, ya trae los dos criterios de esta sección: 2.1.1 Teclado, nivel A (`DOC-UX`<!-- etapa 6: DOC-UX:L321 -->), y 3.3.1 Identificación de errores, nivel A (`DOC-UX`<!-- etapa 6: DOC-UX:L323 -->). WCAG 2.2 define tres niveles: «A (lowest), AA, and AAA (highest)» (WCAG 2.2, en adelante `WCAG22`, «Conformance»). Resuelve que el requisito se pueda verificar en cada cambio, sin discutir qué quería decir. **Qué no es:**
- **La accesibilidad declarativa.** «El sistema cumplirá con estándares de accesibilidad.» La guía de UX la pone entre los antipatrones: «No cita nivel, no cita criterio, no genera ninguna prueba que pueda fallar. Es indistinguible de no haber escrito nada, salvo por el efecto tranquilizador» (`DOC-UX`<!-- etapa 6: DOC-UX:L409 -->).
- **La revisión heurística.** Las heurísticas de [T-N4.7.1](#t-n4-7-1) preguntan si la pantalla se entiende; un criterio de WCAG pregunta si se puede usar sin mouse o sin ver.
- **Cumplir WCAG entera.** Dos criterios de nivel A cubren sólo lo que dicen. La conformidad de una página con un nivel pide todos los criterios de ese nivel, y eso esta sección no lo afirma.

**¿Qué pide el requisito de teclado, y cómo se comprueba sin un navegador?**

**Respuesta: que toda la funcionalidad se pueda operar con el teclado (2.1.1, nivel A); se comprueba en el HTML buscando acciones atadas sólo al puntero y elementos sacados del recorrido de `Tab`.**

El criterio dice: «All functionality of the content is operable through a keyboard interface without requiring specific timings for individual keystrokes», con una excepción para lo que depende del recorrido del movimiento, como dibujar a mano alzada (`WCAG22-TECLADO`). Resuelve que quien no usa mouse (por una discapacidad motora, porque usa un lector de pantalla, o porque carga datos rápido con el teclado) pueda dar de alta un tramo. La página de WCAG que explica el criterio lista, entre las técnicas suficientes, «H91: Using HTML form controls and links», y entre las fallas, «F54: Failure of Success Criterion 2.1.1 due to using only pointing-device-specific event handlers (including gesture) for a function» (`WCAG22-TECLADO`). De ahí sale la comprobación de EJ-N4.14: todo elemento con un manejador de puntero (`@onclick` y parecidos) tiene que ser un control nativo (`button`, `input`, `select`, `textarea`, `form`) o un enlace con `href`, porque un `div` con `@onclick` no recibe el foco ni responde a Enter. Y ningún control (nativo, enlace o con manejador) lleva `tabindex` negativo: un botón fuera del recorrido de `Tab` hace algo que el teclado no alcanza (criterio de esta guía; la página no da una falla con ese número). La regla es para los controles, no para todo elemento: `tabindex="-1"` también sirve para lo que no se recorre con Tab pero tiene que recibir el foco desde el código. MDN da dos ejemplos, el diálogo que se abre y el mensaje de error: «`tabindex="-1"` may be useful for elements that should not be navigated to directly using the Tab key, but need to have keyboard focus set to them» (`MDN-TABINDEX`). **Qué no es:** el destino de un foco programático (el título de un diálogo, el aviso de error al que se lleva el foco); ese `tabindex="-1"` no viola nada. Tampoco es el foco visible. Que el foco se vea al pasar con `Tab` es otro criterio, 2.4.7, de nivel AA (`DOC-UX`<!-- etapa 6: DOC-UX:L322 -->), y no se comprueba aquí.

**¿Qué pide el requisito de error, y qué hace falta además del borde rojo?**

**Respuesta: que el campo con error quede identificado y el error se describa en texto (3.3.1, nivel A); en la pantalla del alta, el texto de la regla debajo del campo y asociado a él, para que un lector de pantalla lo lea al llegar.**

El criterio dice: «If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text» (`WCAG22`, 3.3.1). Su intención es que la persona sepa que hubo un error y pueda determinar qué está mal (`WCAG22-ERROR`, «Intent»). Entre sus técnicas suficientes está «G85: Providing a text description when user input falls outside the required format or values» (`WCAG22-ERROR`): el texto de la regla, que la pantalla del alta ya muestra desde [T-N4.2.3](#t-n4-2-3). Resuelve que el error no dependa del color: el borde rojo solo no lo ve quien no distingue el rojo ni quien no ve la pantalla. **Qué no es:**
- **Sólo `aria-invalid`.** La marca dice que el campo tiene un error, no cuál. La página del criterio no lista el uso de `aria-invalid` entre sus técnicas suficientes (`WCAG22-ERROR`): lo que cumple el criterio es el texto.
- **El texto suelto.** El mensaje debajo del campo se ve, pero un lector de pantalla que llega al campo no sabe que ese párrafo le corresponde. EJ-N4.14 lo asocia con `aria-describedby`. Esa asociación es criterio de esta guía, para que la descripción llegue a quien usa lector de pantalla; la página de 3.3.1 no la exige.

El artefacto que deja la sección, `ACCESIBILIDAD.md` con sus dos requisitos y sus pruebas, cierra el capítulo: con la revisión, el guion, la planilla y los requisitos, la pantalla del alta tiene su evaluación entera, y la guía 2 la toma para su plan de pruebas ([U-N5.7](#u-n5-7)<!-- etapa 6 -->).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Los dos requisitos del alta del tramo, con sus 14 pruebas | C2: se prueba el panel web; la app del teléfono (guía 7) tiene otras herramientas de accesibilidad. C5: cada rechazo de un dato incompleto o fuera del diccionario es un caso de A11Y-ALTA-2 (la ruta que no existe, la progresiva fuera del diccionario, el destino igual al origen, la superficie que falta) |
| E2 | Los mismos dos requisitos valen para el alta del bacheo (EJ-N4.11): un valor de catálogo rechazado tiene que quedar en su campo, descrito en texto. No se probaron en esa pantalla | C4 y C5: igual que en E1 |
| E4 | Las pruebas de accesibilidad son parte de `dotnet test`: corren en la computadora nueva como las demás | — |
| E7 | El requisito con ID entra a la lista como un requisito no funcional, con su prueba; «el panel será accesible» no entra | C1, ver el párrafo de abajo |
| E3, E5, E6 · No aplica | E3 se trabaja desde QGIS; E5 es de la app de la guía 7; E6 queda fuera del compromiso | — |

**En C1, B frente a C.** Con B, el requisito se escribe en la tarea y la prueba se suma con la pantalla. Con C, el requisito con su ID va a la especificación y su prueba es la compuerta: un agente que genera un `div` con `@onclick` no la pasa. En los dos, quien escribe la prueba la hace fallar una vez a propósito.

#### 4. Ejemplos concretos

**EJ-N4.14 (AC, ver la [apertura](#u-n4-7)): los dos requisitos, sus pruebas y sus dos fallas.**

Lo que sigue va en este orden: el documento de los requisitos (`ACCESIBILIDAD.md`); el cambio en la pantalla; las comprobaciones (`Requisitos.cs`); las pruebas sin API y la prueba contra la API; cómo se corre, con su salida; y las dos fallas provocadas. Los tres archivos de código se escriben enteros; si es la primera lectura, conviene leer los requisitos y saltar a «Cómo se corre», y volver al código después.

**El documento de los requisitos,** completo (se escribe a mano):

~~~markdown
# Requisitos de accesibilidad del alta de un tramo

Dos requisitos de nivel A de WCAG 2.2, escritos para que una prueba los pueda hacer fallar: cada uno tiene un ID, el criterio que cita, lo que se comprueba y la prueba que lo comprueba. Lo que la prueba no alcanza está dicho al final de cada uno.

Fuente: WCAG 2.2, Recomendación del W3C (https://www.w3.org/TR/WCAG22/), y sus páginas «Understanding» de cada criterio (https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html y https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html), consultadas el 2026-12-09.

## A11Y-ALTA-1 · El alta se completa sólo con teclado

- **Criterio:** WCAG 2.2, 2.1.1 Keyboard (nivel A): «All functionality of the content is operable through a keyboard interface».
- **Qué se comprueba:**
  1. Ningún elemento de la pantalla de alta ni de la barra y el menú tiene un manejador del puntero (`@onclick` y parecidos) si no es un control nativo (`button`, `input`, `select`, `textarea`, `form`) o un enlace con `href`. Un `div` con `@onclick` no recibe el foco ni responde a Enter: el teclado no llega (la falla F54 de WCAG: «using only pointing-device-specific event handlers»).
  2. Ningún control lleva `tabindex` negativo: ni un control nativo, ni un enlace con `href`, ni un elemento con un manejador del puntero. El destino de un foco programático (un aviso al que el código lleva el foco) puede llevar `tabindex="-1"`: no es un control y no sale del recorrido de `Tab` nada que el teclado tenga que usar.
  3. Cada campo del formulario tiene su etiqueta (`label for`), y «Guardar» es el botón de envío del formulario.
  4. Las excepciones se escriben con su equivalente de teclado, y el equivalente tiene su prueba. Hay una: el fondo oscuro que cierra el menú lateral con un clic; con teclado, lo cierra el mismo botón que lo abrió.
- **Pruebas:** `tests/EJ-N4.14.Tramos.Panel.Tests/Accesibilidad/AccesibilidadDelAltaTests.cs`, las que empiezan con `A11Y_ALTA_1`, y `El_fondo_que_cierra_el_menu_tiene_su_equivalente_de_teclado`. Miran el formulario vacío, después de un rechazo, después del alta y la barra con el menú abierto.
- **Cómo falla:** si al botón «Cargar otro tramo» se le pone `tabindex="-1"`, el clic sigue andando y la prueba del flujo que lo usa sigue en verde; la de accesibilidad falla y nombra el botón, porque el Tab ya no llega a él (`SALIDA.md`, paso 7).
- **Lo que no comprueba** (SIN VERIFICAR): el recorrido real con Tab en un navegador, el orden del foco y que el foco se vea (2.4.7). Las pruebas leen el HTML que dibuja bUnit, sin navegador.

## A11Y-ALTA-2 · Un dato rechazado queda identificado y descrito en texto

- **Criterio:** WCAG 2.2, 3.3.1 Error Identification (nivel A): «If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text».
- **Qué se comprueba,** cuando la API rechaza un dato (un 422 de una regla o un 400 del contrato):
  1. El campo que lo rompió lleva `aria-invalid="true"`, y ningún otro.
  2. El `aria-describedby` del campo nombra el elemento que tiene el texto del error, y ese texto es el de la regla (o el del panel, en el 400). El borde rojo solo no alcanza: el error se describe en texto y queda asociado a su campo.
  3. Arriba del formulario, un aviso con `role="alert"` dice que hay datos marcados.
  4. Al corregir el campo, la marca y el mensaje se van.
- **Pruebas:** las `A11Y_ALTA_2` de `AccesibilidadDelAltaTests.cs` (sin API, con un manejador falso) y de `AccesibilidadContraLaApiTests.cs` (contra la API de verdad: la ruta que no existe, la progresiva fuera del diccionario, el destino igual al origen y la superficie que falta).
- **Cómo falla:** si al campo «Código» se le borra el `aria-describedby`, el mensaje sigue debajo y se ve igual, y las pruebas del flujo de EJ-N4.10 siguen en verde; la de accesibilidad falla, porque el lector de pantalla no lo asocia al campo (`SALIDA.md`, paso 6).
- **Lo que no comprueba** (SIN VERIFICAR): qué anuncia un lector de pantalla real, y en qué orden.

## Lo que no es

Un requisito como «el panel es accesible» no se puede hacer fallar: no dice qué criterio, qué nivel ni qué prueba. Estos dos dicen las tres cosas, y cubren sólo lo que dicen.
~~~

**El cambio en la pantalla.** `src/EJ-N4.14.Tramos.Panel/Components/Pages/AltaDeTramo.razor` es el de EJ-N4.10 ([U-N4.2](#u-n4-2) y [U-N4.3](#u-n4-3)) con una sola diferencia, en el formulario: cada campo nombra, con `aria-describedby`, su ayuda y el contenedor de su mensaje, y cada mensaje va dentro de un contenedor con `id`. Como `diff` contra EJ-N4.10, sin el comentario que la copia suma arriba del formulario:

```diff
-                <InputText id="codigo" class="form__input" @bind-Value="modelo.Codigo" autocomplete="off" />
-                <p class="form__hint">Por ejemplo, RN99990040.</p>
-                <ValidationMessage For="() => modelo.Codigo" />
+                <InputText id="codigo" class="form__input" @bind-Value="modelo.Codigo" autocomplete="off"
+                           aria-describedby="codigo-ayuda codigo-error" />
+                <p id="codigo-ayuda" class="form__hint">Por ejemplo, RN99990040.</p>
+                <div id="codigo-error"><ValidationMessage For="() => modelo.Codigo" /></div>
 ...
-                <InputSelect id="superficie" class="form__input" @bind-Value="modelo.Superficie">
+                <InputSelect id="superficie" class="form__input" @bind-Value="modelo.Superficie"
+                             aria-describedby="superficie-error">
 ...
-                <ValidationMessage For="() => modelo.Superficie" />
+                <div id="superficie-error"><ValidationMessage For="() => modelo.Superficie" /></div>
 ...
-                <InputNumber id="origen" class="form__input" @bind-Value="modelo.ProgresivaOrigenKm" step="0.001" />
-                <ValidationMessage For="() => modelo.ProgresivaOrigenKm" />
+                <InputNumber id="origen" class="form__input" @bind-Value="modelo.ProgresivaOrigenKm" step="0.001"
+                             aria-describedby="origen-error" />
+                <div id="origen-error"><ValidationMessage For="() => modelo.ProgresivaOrigenKm" /></div>
 ...
-                <InputNumber id="destino" class="form__input" @bind-Value="modelo.ProgresivaDestinoKm" step="0.001" />
-                <ValidationMessage For="() => modelo.ProgresivaDestinoKm" />
+                <InputNumber id="destino" class="form__input" @bind-Value="modelo.ProgresivaDestinoKm" step="0.001"
+                             aria-describedby="destino-error" />
+                <div id="destino-error"><ValidationMessage For="() => modelo.ProgresivaDestinoKm" /></div>
```

Lo que el ejemplo no escribe: `aria-invalid="true"`. Lo pone Blazor en el campo que tiene un mensaje de validación, sin que el ejemplo lo pida; se ve en el paso 6 de `SALIDA.md`, donde la marca sigue aunque se borre el `aria-describedby`. Los contenedores `…-error` no llevan clase: una primera versión les puso `form__error`, y la prueba de la hoja del panel la rechazó porque esa clase no está en la hoja ([U-N4.9](#u-n4-9)).

**Las comprobaciones,** completas (se escriben a mano). Cada requisito es una función que recibe el HTML que dibujó bUnit y devuelve la lista de lo que no cumple: vacía, el requisito pasa; con algo, la prueba falla y dice qué elemento y por qué.

```csharp
// tests/EJ-N4.14.Tramos.Panel.Tests/Accesibilidad/Requisitos.cs
using AngleSharp.Dom;
using TestContext = NUnit.Framework.TestContext;

namespace Tramos.Panel.Tests.Accesibilidad;

/// <summary>
/// Los dos requisitos de accesibilidad del alta (ACCESIBILIDAD.md), escritos como comprobaciones sobre el HTML que
/// dibuja bUnit. Cada una devuelve la lista de lo que no cumple: vacía, el requisito pasa; con algo, la prueba falla
/// y dice qué elemento y por qué.
/// </summary>
internal static class Requisitos
{
    /// <summary>Los elementos que el teclado alcanza y usa sin ayuda de un script (WCAG 2.1.1, técnica H91).</summary>
    private static readonly string[] ControlesNativos = ["button", "input", "select", "textarea", "form"];

    /// <summary>
    /// Los eventos que sólo dispara un puntero (mouse, dedo). Un clic sobre un botón o un enlace también lo dispara el
    /// teclado (Enter o Espacio en un botón; Enter en un enlace); sobre un div, no. Un onkeydown en un contenedor no entra: es justamente lo que hace
    /// andar el teclado (Escape cierra el menú de la barra).
    /// </summary>
    private static bool DelPuntero(string evento) =>
        evento is "blazor:onclick" or "blazor:ondblclick" or "blazor:oncontextmenu"
        || evento.StartsWith("blazor:onmouse", StringComparison.Ordinal)
        || evento.StartsWith("blazor:onpointer", StringComparison.Ordinal)
        || evento.StartsWith("blazor:ontouch", StringComparison.Ordinal);

    /// <summary>
    /// A11Y-ALTA-1 (WCAG 2.1.1, nivel A). Todo elemento con un manejador de puntero de Blazor (bUnit los muestra como
    /// atributos «blazor:onclick» y parecidos) tiene que ser un control nativo o un enlace con href, y ningún control
    /// (nativo, enlace con href o elemento con manejador) lleva tabindex negativo: el destino de un foco programático,
    /// como un aviso al que se lleva el foco, puede llevarlo. Las excepciones van con su equivalente de teclado escrito,
    /// y una prueba aparte lo comprueba.
    /// </summary>
    public static List<string> SoloConTeclado(IEnumerable<IElement> elementos, IReadOnlyDictionary<string, string>? excepciones = null)
    {
        var faltas = new List<string>();
        foreach (var e in elementos)
        {
            var eventos = e.Attributes.Select(a => a.Name).Where(DelPuntero).ToArray();
            var tabindex = e.GetAttribute("tabindex");
            if (eventos.Length == 0 && tabindex is null) continue;

            var etiqueta = e.LocalName;
            var nativo = ControlesNativos.Contains(etiqueta) || (etiqueta == "a" && e.HasAttribute("href"));
            var clase = e.ClassList.FirstOrDefault() ?? "";
            var nombre = $"<{etiqueta}{(e.Id is { Length: > 0 } id ? "#" + id : "")}{(clase == "" ? "" : "." + clase)}>";

            if (eventos.Length > 0 && !nativo)
            {
                if (excepciones is not null && excepciones.TryGetValue("." + clase, out var equivalente))
                    TestContext.Out.WriteLine($"  excepción: {nombre} [{string.Join(", ", eventos)}]; con teclado: {equivalente}");
                else
                    faltas.Add($"{nombre} [{string.Join(", ", eventos)}]: no es un control nativo ni un enlace con href; el teclado no llega");
            }
            if ((nativo || eventos.Length > 0) && tabindex is not null && int.TryParse(tabindex, out var t) && t < 0)
                faltas.Add($"{nombre}: tabindex=\"{tabindex}\" lo saca del orden del teclado");
        }
        return faltas;
    }

    /// <summary>Cada campo del formulario tiene su etiqueta (label for=id): es lo que el lector de pantalla lee al llegar.</summary>
    public static List<string> CamposConEtiqueta(IElement raiz)
    {
        var faltas = new List<string>();
        foreach (var campo in raiz.QuerySelectorAll("input, select, textarea"))
        {
            if (campo.GetAttribute("type") is "hidden") continue;
            if (string.IsNullOrEmpty(campo.Id) || raiz.QuerySelector($"label[for='{campo.Id}']") is null)
                faltas.Add($"<{campo.LocalName}#{campo.Id}>: sin label for");
        }
        return faltas;
    }

    /// <summary>
    /// A11Y-ALTA-2 (WCAG 3.3.1, nivel A). El campo con error queda identificado (aria-invalid="true") y el error se
    /// describe en texto: alguno de los elementos que nombra su aria-describedby tiene el texto del mensaje. Devuelve
    /// lo que falta y, en <paramref name="leido"/>, lo que un lector de pantalla asocia al campo.
    /// </summary>
    public static List<string> ErrorIdentificadoYDescrito(IElement raiz, string id, string mensaje, out string leido)
    {
        var faltas = new List<string>();
        var campo = raiz.QuerySelector($"#{id}");
        leido = "";
        if (campo is null) return [$"#{id}: no está"];

        if (campo.GetAttribute("aria-invalid") != "true")
            faltas.Add($"#{id}: sin aria-invalid=\"true\" (el campo no queda identificado)");

        var referidos = (campo.GetAttribute("aria-describedby") ?? "")
            .Split(' ', StringSplitOptions.RemoveEmptyEntries)
            .Select(r => raiz.QuerySelector($"#{r}"))
            .Where(r => r is not null)
            .Select(r => r!.TextContent.Trim())
            .Where(t => t != "")
            .ToArray();
        leido = string.Join(" | ", referidos);
        if (!referidos.Any(t => t.Contains(mensaje, StringComparison.Ordinal)))
            faltas.Add($"#{id}: su aria-describedby no lleva al texto «{mensaje}» (lleva a: «{leido}»)");

        return faltas;
    }

    /// <summary>Ningún campo sin error queda marcado como inválido.</summary>
    public static List<string> SoloLosCamposConError(IElement raiz, params string[] conError) =>
        raiz.QuerySelectorAll("[aria-invalid=true]")
            .Where(c => !conError.Contains(c.Id))
            .Select(c => $"#{c.Id}: aria-invalid sin error")
            .ToList();
}
```

Tres decisiones de este archivo. La comprobación de teclado mira sólo los eventos del puntero: una primera versión marcaba todo manejador fuera de un control nativo y falló con los `onkeydown` de dos contenedores de la barra, que son justamente los que cierran los menús con Escape; era un falso positivo. La lista de excepciones es explícita y cada excepción dice su equivalente de teclado, que tiene su propia prueba. Y `ErrorIdentificadoYDescrito` devuelve en `leido` lo que el campo tiene asociado, para que la salida muestre qué se comprobó y no sólo «pasó».

**Por qué el `tabindex` cuenta sólo en un control.** La primera versión de `SoloConTeclado` marcaba el `tabindex` negativo en cualquier elemento. Era más amplia que el criterio: el destino de un foco programático, como el aviso de error al que se lleva el foco, puede llevar `tabindex="-1"` sin romper 2.1.1 (parte 2). La versión de arriba lo mira sólo en los controles: los nativos, los enlaces con `href` y los elementos con un manejador. En el código es una condición más, `(nativo || eventos.Length > 0)`. La segunda corrida de `SALIDA.md` (pasos 9.2 a 9.4) lo mide: la falla provocada 2 sigue fallando, porque «Cargar otro tramo» es un `button`; el aviso con `role="alert"` y `tabindex="-1"` pasa; y con la condición de antes, ese mismo aviso falla:

```text
$ dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build --filter 'FullyQualifiedName~A11Y_ALTA_1' …
  Failed A11Y_ALTA_1_con_un_error_y_despues_del_exito_tambien [501 ms]
  But was:  < "<div.alerta>: tabindex="-1" lo saca del orden del teclado" >
Failed!  - Failed:     1, Passed:     2, Skipped:     0, Total:     3, Duration: 534 ms - Tramos.Panel.Tests.dll (net10.0)
```

En el teclado, el patrón de enlace de las prácticas de ARIA del W3C da «Enter: Executes the link and moves focus to the link target», sin Espacio (`APG-ENLACE`): por eso el comentario de `DelPuntero` distingue el botón del enlace.

**Las pruebas sin API,** completas (se escriben a mano). Usan los ayudantes `Cargar`, `Guardar`, `Esperar` y `Estado` de `tests/EJ-N4.14.Tramos.Panel.Tests/Alta/Pantalla.cs` y el `ManejadorFalso` de la misma carpeta, que vienen de EJ-N4.10 sin cambios ([U-N4.2](#u-n4-2)); cómo se escribe una prueba de bUnit es de [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->.

```csharp
// tests/EJ-N4.14.Tramos.Panel.Tests/Accesibilidad/AccesibilidadDelAltaTests.cs
using System.Net;
using AngleSharp.Dom;
using Bunit;
using TestContext = NUnit.Framework.TestContext;
using Microsoft.AspNetCore.Components;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Contracts;
using Tramos.Panel.Alta;
using Tramos.Panel.Components.Layout;
using Tramos.Panel.Components.Pages;
using Tramos.Panel.Tests.Alta;
using static Tramos.Panel.Tests.Alta.Pantalla;

namespace Tramos.Panel.Tests.Accesibilidad;

/// <summary>
/// Los requisitos A11Y-ALTA-1 (WCAG 2.1.1, teclado) y A11Y-ALTA-2 (WCAG 3.3.1, identificación del error) de
/// ACCESIBILIDAD.md, sin API: la pantalla habla con el manejador falso, como en FlujoDelAltaTests. Cada prueba
/// imprime lo que miró, para que la salida muestre qué se comprobó y no sólo «pasó».
/// </summary>
public class AccesibilidadDelAltaTests
{
    private BunitContext ctx = null!;

    private static readonly TramoResponse TramoNuevo =
        new(Guid.Parse("6f1c2b8e-0000-4000-8000-000000000040"), "RN99990040", "Pavimentada", 20m, 31.5m);

    /// <summary>
    /// La única acción del panel que no está en un control nativo: el fondo oscuro que cierra el menú lateral con un
    /// clic. Con teclado, lo cierra el mismo botón que lo abrió (lo comprueba
    /// El_fondo_que_cierra_el_menu_tiene_su_equivalente_de_teclado).
    /// </summary>
    private static readonly Dictionary<string, string> Excepciones = new()
    {
        [".sidebar__backdrop"] = "el botón «Cerrar menú» (.topbar__menu) hace lo mismo",
    };

    [SetUp]
    public void Preparar()
    {
        ctx = new BunitContext();
        ctx.JSInterop.Setup<string>("tema.actual").SetResult("claro");
    }

    [TearDown]
    public void Limpiar() => ctx.Dispose();

    private IRenderedComponent<AltaDeTramo> Dibujar(Func<HttpRequestMessage, Task<HttpResponseMessage>> responder)
    {
        ctx.Services.AddSingleton(new ClienteDeTramos(new HttpClient(new ManejadorFalso(responder)) { BaseAddress = ManejadorFalso.Base }));
        return ctx.Render<AltaDeTramo>();
    }

    private static void Mirar(string momento, IEnumerable<IElement> elementos)
    {
        var conManejador = elementos
            .Where(e => e.Attributes.Any(a => a.Name.StartsWith("blazor:on", StringComparison.Ordinal)))
            .Select(e => $"<{e.LocalName}{(e.Id is { Length: > 0 } id ? "#" + id : "")}> "
                + string.Join(",", e.Attributes.Where(a => a.Name.StartsWith("blazor:on")).Select(a => a.Name["blazor:".Length..])))
            .ToArray();
        TestContext.Out.WriteLine($"{momento}: {conManejador.Length} elementos con manejador");
        foreach (var c in conManejador) TestContext.Out.WriteLine($"  {c}");
        Assert.That(conManejador, Is.Not.Empty, "la comprobación tiene que ver los manejadores: si no ve ninguno, no prueba nada");
    }

    // ---------- A11Y-ALTA-1 · WCAG 2.1.1 Teclado ----------

    [Test]
    public void A11Y_ALTA_1_el_formulario_vacio_se_usa_solo_con_teclado()
    {
        var cut = Dibujar(ManejadorFalso.Estado(HttpStatusCode.OK));
        Mirar("formulario vacío", cut.FindAll("*"));

        Assert.That(Requisitos.SoloConTeclado(cut.FindAll("*")), Is.Empty);
        Assert.That(Requisitos.CamposConEtiqueta(cut.Find("form")), Is.Empty);
        Assert.That(cut.Find("form").QuerySelector("button[type=submit]"), Is.Not.Null,
            "Guardar es el botón de envío del formulario: se activa con el teclado como cualquier botón");
    }

    [Test]
    public void A11Y_ALTA_1_con_un_error_y_despues_del_exito_tambien()
    {
        var conError = Dibujar(ManejadorFalso.Problema(422, "La ruta RN1234 no existe.", new() { ["Codigo"] = ["La ruta RN1234 no existe."] }));
        Cargar(conError, "RN12340010", "Pavimentada", "0", "5");
        Guardar(conError);
        Esperar(conError);
        Mirar("después del 422", conError.FindAll("*"));
        Assert.That(Requisitos.SoloConTeclado(conError.FindAll("*")), Is.Empty);

        ctx.Dispose();
        Preparar();
        var exito = Dibujar(ManejadorFalso.Creado(TramoNuevo));
        Cargar(exito, "RN99990040", "Pavimentada", "20", "31.5");
        Guardar(exito);
        Esperar(exito);
        Mirar("después del 201", exito.FindAll("*"));
        Assert.That(Requisitos.SoloConTeclado(exito.FindAll("*")), Is.Empty);
    }

    [Test]
    public void A11Y_ALTA_1_la_barra_y_el_menu_lateral_se_usan_con_teclado()
    {
        ctx.Services.GetRequiredService<NavigationManager>().NavigateTo("/tramos/nuevo");
        var nav = ctx.Render<Navegacion>();
        nav.Find(".topbar__menu").Click();   // con el cajón abierto aparece el fondo
        Mirar("barra y menú, con el cajón abierto", nav.FindAll("*"));

        Assert.That(Requisitos.SoloConTeclado(nav.FindAll("*"), Excepciones), Is.Empty);
    }

    [Test]
    public void El_fondo_que_cierra_el_menu_tiene_su_equivalente_de_teclado()
    {
        ctx.Services.GetRequiredService<NavigationManager>().NavigateTo("/tramos/nuevo");
        var nav = ctx.Render<Navegacion>();

        nav.Find(".topbar__menu").Click();
        Assert.That(nav.Find("#menu-lateral").ClassList, Does.Contain("is-open"));
        Assert.That(nav.Find(".topbar__menu").GetAttribute("aria-label"), Is.EqualTo("Cerrar menú"));

        nav.Find(".topbar__menu").Click();   // el mismo botón, que el teclado alcanza
        Assert.That(nav.Find("#menu-lateral").ClassList, Does.Not.Contain("is-open"));
        Assert.That(nav.FindAll(".sidebar__backdrop"), Is.Empty);
        TestContext.Out.WriteLine("el botón del menú abre y cierra el cajón: el fondo no es la única forma de cerrarlo");
    }

    // ---------- A11Y-ALTA-2 · WCAG 3.3.1 Identificación del error ----------

    [TestCase("Codigo", "codigo", "La ruta RN1234 no existe.")]
    [TestCase("Codigo", "codigo", "Ya existe un tramo con el código RN99990040.")]
    [TestCase("ProgresivaOrigenKm", "origen", "La progresiva de origen no puede pasar de 999999.999 km.")]
    [TestCase("ProgresivaDestinoKm", "destino", "La progresiva de destino tiene que ser mayor que la de origen.")]
    public void A11Y_ALTA_2_un_422_identifica_el_campo_y_describe_el_error_en_texto(string campo, string id, string regla)
    {
        var cut = Dibujar(ManejadorFalso.Problema(422, regla, new() { [campo] = [regla] }));
        Assert.That(cut.FindAll("[aria-invalid=true]"), Is.Empty, "antes de guardar, ningún campo marcado");

        Cargar(cut, "RN12340010", "Pavimentada", "20", "31.5");
        Guardar(cut);
        Esperar(cut);

        var raiz = cut.Find("div.alta");
        var faltas = Requisitos.ErrorIdentificadoYDescrito(raiz, id, regla, out var leido);
        faltas.AddRange(Requisitos.SoloLosCamposConError(raiz, id));
        TestContext.Out.WriteLine($"422 en {campo}: #{id} aria-invalid=\"{cut.Find($"#{id}").GetAttribute("aria-invalid")}\", "
            + $"aria-describedby=\"{cut.Find($"#{id}").GetAttribute("aria-describedby")}\" -> «{leido}»");
        TestContext.Out.WriteLine($"  aviso (role=alert): {cut.Find("[role=alert]").TextContent.Trim()}");

        Assert.That(faltas, Is.Empty);
        Assert.That(cut.Find("[role=alert]").TextContent.Trim(), Is.EqualTo(TextosDelAlta.ResumenDeEntrada));
    }

    [Test]
    public void A11Y_ALTA_2_un_400_por_la_superficie_identifica_la_lista_con_el_texto_del_panel()
    {
        var cut = Dibujar(ManejadorFalso.Problema(400, null, new() { ["Superficie"] = ["The Superficie field is required."] }));
        Cargar(cut, "RN99990040", "", "20", "31.5");
        Guardar(cut);
        Esperar(cut);

        var raiz = cut.Find("div.alta");
        var faltas = Requisitos.ErrorIdentificadoYDescrito(raiz, "superficie", TextosDelAlta.FaltaElDato("Superficie"), out var leido);
        faltas.AddRange(Requisitos.SoloLosCamposConError(raiz, "superficie"));
        TestContext.Out.WriteLine($"400 en Superficie: #superficie aria-invalid=\"{cut.Find("#superficie").GetAttribute("aria-invalid")}\" -> «{leido}»");
        TestContext.Out.WriteLine($"  aviso (role=alert): {cut.Find("[role=alert]").TextContent.Trim()}");

        Assert.That(faltas, Is.Empty);
        Assert.That(cut.Find("[role=alert]").TextContent.Trim(), Is.EqualTo(TextosDelAlta.ResumenDeEntrada));
    }

    [Test]
    public void A11Y_ALTA_2_al_corregir_el_campo_deja_de_estar_marcado()
    {
        var regla = "La ruta RN1234 no existe.";
        var cut = Dibujar(ManejadorFalso.Problema(422, regla, new() { ["Codigo"] = [regla] }));
        Cargar(cut, "RN12340010", "Pavimentada", "0", "5");
        Guardar(cut);
        Esperar(cut);
        Assert.That(cut.Find("#codigo").GetAttribute("aria-invalid"), Is.EqualTo("true"));

        cut.Find("#codigo").Change("RN99990010");
        TestContext.Out.WriteLine($"después de corregir: aria-invalid=\"{cut.Find("#codigo").GetAttribute("aria-invalid")}\", "
            + $"#codigo-error «{cut.Find("#codigo-error").TextContent.Trim()}»");
        Assert.That(cut.Find("#codigo").GetAttribute("aria-invalid"), Is.Not.EqualTo("true"));
        Assert.That(cut.Find("#codigo-error").TextContent.Trim(), Is.Empty, "el mensaje ya no describe lo que hay");
    }
}
```

La función `Mirar` está para que la prueba no pase en el vacío: si la comprobación no viera ningún manejador (por ejemplo, porque bUnit cambió cómo los muestra), no estaría probando nada, y la prueba lo dice en vez de quedar verde.

La prueba del 400 sin API mira lo mismo que las del 422: la lista de la superficie marcada y descrita, ningún otro campo marcado y el aviso con `role="alert"`. Pasa (segunda corrida de `SALIDA.md`, paso 9.1):

```text
400 en Superficie: #superficie aria-invalid="true" -> «Elegí la superficie: pavimentada o no pavimentada.»
  aviso (role=alert): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
  Passed A11Y_ALTA_2_un_400_por_la_superficie_identifica_la_lista_con_el_texto_del_panel [14 ms]
```

**La prueba contra la API,** completa (se escribe a mano). Hace lo mismo que el segundo bloque de arriba, pero con los rechazos de la API de verdad, que corre aparte. Lee la dirección de la API de la variable `Api__TramosPruebas`, como `AltaContraLaApiTests` de EJ-N4.10; sin la variable, queda ignorada. Sólo manda pedidos que la API rechaza, así que no escribe nada en la base y se puede repetir.

```csharp
// tests/EJ-N4.14.Tramos.Panel.Tests/Accesibilidad/AccesibilidadContraLaApiTests.cs
using Bunit;
using TestContext = NUnit.Framework.TestContext;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Panel.Alta;
using Tramos.Panel.Components.Pages;
using Tramos.Panel.Tests.Alta;
using static Tramos.Panel.Tests.Alta.Pantalla;

namespace Tramos.Panel.Tests.Accesibilidad;

/// <summary>
/// A11Y-ALTA-2 (WCAG 3.3.1) con los rechazos de la API de verdad, que corre aparte (variable Api__TramosPruebas,
/// como AltaContraLaApiTests). Sólo pedidos que la API rechaza y no escriben nada: se pueden repetir en cualquier orden.
/// Sin la variable, quedan ignoradas.
/// </summary>
[Category("Base")]
[NonParallelizable]
public class AccesibilidadContraLaApiTests
{
    private Uri api = null!;
    private BunitContext ctx = null!;

    [OneTimeSetUp]
    public void BuscarLaApi()
    {
        var variable = Environment.GetEnvironmentVariable(AltaContraLaApiTests.Variable) ?? "";
        if (variable == "")
            Assert.Ignore($"Sin API: falta la variable {AltaContraLaApiTests.Variable}.");
        api = new Uri(variable);
    }

    [SetUp]
    public void Preparar()
    {
        ctx = new BunitContext();
        ctx.Services.AddSingleton(new ClienteDeTramos(new HttpClient { BaseAddress = api }));
    }

    [TearDown]
    public void Limpiar() => ctx.Dispose();

    [TestCase("RN12340010", "Pavimentada", "0", "5", "codigo", "La ruta RN1234 no existe.")]
    [TestCase("RN99990050", "NoPavimentada", "1000000", "1000001", "origen", "La progresiva de origen no puede pasar de 999999.999 km.")]
    [TestCase("RN99990050", "NoPavimentada", "31.5", "31.5", "destino", "La progresiva de destino tiene que ser mayor que la de origen.")]
    [TestCase("RN99990050", "", "31.5", "40", "superficie", "Elegí la superficie: pavimentada o no pavimentada.")]
    public void A11Y_ALTA_2_el_rechazo_de_la_API_identifica_el_campo_y_lo_describe_en_texto(
        string codigo, string superficie, string origen, string destino, string id, string mensaje)
    {
        var cut = ctx.Render<AltaDeTramo>();
        Cargar(cut, codigo, superficie, origen, destino);
        Guardar(cut);
        Esperar(cut);
        Assert.That(Estado(cut), Is.EqualTo("ErrorDeEntrada"));

        var raiz = cut.Find("div.alta");
        var faltas = Requisitos.ErrorIdentificadoYDescrito(raiz, id, mensaje, out var leido);
        faltas.AddRange(Requisitos.SoloLosCamposConError(raiz, id));
        TestContext.Out.WriteLine($"alta de «{codigo}», «{superficie}», de «{origen}» a «{destino}»: #{id} "
            + $"aria-invalid=\"{cut.Find($"#{id}").GetAttribute("aria-invalid")}\" -> «{leido}»");
        Assert.That(faltas, Is.Empty);
        Assert.That(cut.Find("[role=alert]").TextContent.Trim(), Is.EqualTo(TextosDelAlta.ResumenDeEntrada));
    }
}
```

**Cómo se corre.** Desde la carpeta del ejemplo, sin base ni API, compilar y correr las pruebas de accesibilidad con la salida detallada (paso 3 de `SALIDA.md`):

```bash
dotnet build EJ-N4.14-Usabilidad-Alta.slnx
dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build \
  --filter "FullyQualifiedName~Accesibilidad&Category!=Base" --logger "console;verbosity=detailed"
```

La compilación da «0 Warning(s)» y «0 Error(s)», y las pruebas, «Total tests: 10» y «Passed: 10» (`SALIDA.md`, pasos 1 y 3). Lo que imprimen las de A11Y-ALTA-2, tal cual (tramo de la salida del paso 3):

```text
400 en Superficie: #superficie aria-invalid="true" -> «Elegí la superficie: pavimentada o no pavimentada.»
422 en Codigo: #codigo aria-invalid="true", aria-describedby="codigo-ayuda codigo-error" -> «Por ejemplo, RN99990040. | La ruta RN1234 no existe.»
  aviso (role=alert): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
422 en Codigo: #codigo aria-invalid="true", aria-describedby="codigo-ayuda codigo-error" -> «Por ejemplo, RN99990040. | Ya existe un tramo con el código RN99990040.»
  aviso (role=alert): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
422 en ProgresivaOrigenKm: #origen aria-invalid="true", aria-describedby="origen-error" -> «La progresiva de origen no puede pasar de 999999.999 km.»
  aviso (role=alert): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
422 en ProgresivaDestinoKm: #destino aria-invalid="true", aria-describedby="destino-error" -> «La progresiva de destino tiene que ser mayor que la de origen.»
  aviso (role=alert): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
```

El código lee dos cosas: su ayuda y su error («Por ejemplo, RN99990040. | La ruta RN1234 no existe.»), porque su `aria-describedby` nombra dos elementos. Y lo que imprime A11Y-ALTA-1 para la barra con el cajón abierto muestra la única excepción y su equivalente:

```text
barra y menú, con el cajón abierto: 9 elementos con manejador
  <button> onclick
  <div> onkeydown
  <button> onclick,onfocus,onfocusout
  <div> onkeydown
  <button> onclick
  <button#tema> onclick
  <button> onclick
  <button> onclick
  <div> onclick
  excepción: <div.sidebar__backdrop> [blazor:onclick]; con teclado: el botón «Cerrar menú» (.topbar__menu) hace lo mismo
```

Los dos `div` con `onkeydown` son los que cierran los menús con Escape: no son del puntero y la comprobación no los marca. El último `div`, con `onclick`, es el fondo del cajón.

Con la base, la semilla y la API corriendo como en [T-N4.7.2](#t-n4-7-2) (parte 4), las cuatro de la API (paso 5 de `SALIDA.md`):

```bash
Api__TramosPruebas=http://127.0.0.1:5071/ dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build \
  --filter "FullyQualifiedName~AccesibilidadContraLaApi" --logger "console;verbosity=detailed"
```

```text
alta de «RN12340010», «Pavimentada», de «0» a «5»: #codigo aria-invalid="true" -> «Por ejemplo, RN99990040. | La ruta RN1234 no existe.»
alta de «RN99990050», «NoPavimentada», de «1000000» a «1000001»: #origen aria-invalid="true" -> «La progresiva de origen no puede pasar de 999999.999 km.»
alta de «RN99990050», «NoPavimentada», de «31.5» a «31.5»: #destino aria-invalid="true" -> «La progresiva de destino tiene que ser mayor que la de origen.»
alta de «RN99990050», «», de «31.5» a «40»: #superficie aria-invalid="true" -> «Elegí la superficie: pavimentada o no pavimentada.»
```

con «Total tests: 4» y «Passed: 4». El mismo paso pide la pantalla al panel corriendo (`curl -s http://127.0.0.1:5081/tramos/nuevo`), y el HTML que manda el servidor ya trae la asociación, por ejemplo `<input id="codigo" autocomplete="off" aria-describedby="codigo-ayuda codigo-error" name="modelo.Codigo" class="form__input valid" />` (`SALIDA.md`, paso 5).

**Falla provocada 1 (A11Y-ALTA-2): el código pierde su `aria-describedby`.** Se borra el atributo del campo «Código» y se corren las pruebas de accesibilidad y las del flujo (paso 6 de `SALIDA.md`):

```bash
cp src/EJ-N4.14.Tramos.Panel/Components/Pages/AltaDeTramo.razor /tmp/AltaDeTramo.razor
sed -i 's/aria-describedby="codigo-ayuda codigo-error" //' src/EJ-N4.14.Tramos.Panel/Components/Pages/AltaDeTramo.razor
dotnet build tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj
Api__TramosPruebas=http://127.0.0.1:5071/ dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build \
  --filter "FullyQualifiedName~Accesibilidad" --logger "console;verbosity=normal"
dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build --filter "FullyQualifiedName~FlujoDelAlta"
cp /tmp/AltaDeTramo.razor src/EJ-N4.14.Tramos.Panel/Components/Pages/AltaDeTramo.razor
```

Lo que sale (tramos de la salida del paso 6):

```text
alta de «RN12340010», «Pavimentada», de «0» a «5»: #codigo aria-invalid="true" -> «»
...
 422 en Codigo: #codigo aria-invalid="true", aria-describedby="" -> «»
...
Total tests: 14
     Passed: 11
     Failed: 3
...
Passed!  - Failed:     0, Passed:    15, Skipped:     0, Total:    15, Duration: 546 ms - Tramos.Panel.Tests.dll (net10.0)
```

Fallan 3 de 14: los dos 422 del código sin API y la ruta que no existe contra la API. El campo sigue marcado (`aria-invalid="true"`, que pone Blazor), pero lo que tiene asociado queda vacío. Y las 15 pruebas del flujo, `FlujoDelAltaTests`, siguen en verde: el mensaje sigue debajo del código y el borde sigue rojo. Lo que enseña: una pantalla que se ve igual puede dejar de cumplir el requisito, y sólo la prueba del requisito se entera.

**Falla provocada 2 (A11Y-ALTA-1): «Cargar otro tramo» fuera del recorrido de `Tab`.** Con la pantalla restaurada, se le pone `tabindex="-1"` al botón que aparece después del alta (paso 7 de `SALIDA.md`):

```bash
sed -i 's/<button type="button" class="btn btn--primario" @onclick="CargarOtro">/<button type="button" class="btn btn--primario" tabindex="-1" @onclick="CargarOtro">/' src/EJ-N4.14.Tramos.Panel/Components/Pages/AltaDeTramo.razor
dotnet build tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj
dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build \
  --filter "FullyQualifiedName~A11Y_ALTA_1" --logger "console;verbosity=normal"
dotnet test tests/EJ-N4.14.Tramos.Panel.Tests/EJ-N4.14.Tramos.Panel.Tests.csproj --no-build --filter "FullyQualifiedName~Cargar_otro"
cp /tmp/AltaDeTramo.razor src/EJ-N4.14.Tramos.Panel/Components/Pages/AltaDeTramo.razor
```

```text
  Failed A11Y_ALTA_1_con_un_error_y_despues_del_exito_tambien [385 ms]
  Error Message:
     Assert.That(Requisitos.SoloConTeclado(exito.FindAll("*")), Is.Empty)
  Expected: <empty>
  But was:  < "<button.btn>: tabindex="-1" lo saca del orden del teclado" >
...
Total tests: 3
     Passed: 2
     Failed: 1
...
Passed!  - Failed:     0, Passed:     1, Skipped:     0, Total:     1, Duration: 356 ms - Tramos.Panel.Tests.dll (net10.0)
```

Falla 1 de 3, y el mensaje nombra el botón y el motivo. La prueba del flujo que hace clic en «Cargar otro tramo» sigue en verde: el clic de bUnit no pasa por el teclado, así que no se entera de que `Tab` ya no llega al botón.

Al final, con la base sembrada otra vez y la API corriendo, la solución entera da 194 en verde (`SALIDA.md`, paso 8): 10 de aplicación, 45 de dominio, 72 del panel, 34 de infraestructura y 33 de la API.

**Lo que este ejemplo no alcanza** (SIN VERIFICAR, en `SALIDA.md`): el recorrido real con `Tab` en un navegador, el orden del foco, que el foco se vea, y lo que anuncia un lector de pantalla al llegar al campo y cuando aparece el aviso. El aviso con `role="alert"` aparece recién con el error, dentro de un `@if`; si un lector de pantalla lo anuncia igual quedó sin comprobar, como dice el antipatrón de [T-N4.2.3](#t-n4-2-3). Esas comprobaciones piden un navegador; una prueba con Playwright podría cubrir el recorrido con `Tab` ([T-N5.5.1](#t-n5-5-1)<!-- etapa 6 -->).

#### 5. Preguntas guía

- «¿Los criterios de accesibilidad citan un criterio de éxito concreto de `WCAG 2.2` y un nivel?» (`DOC-UX`<!-- etapa 6: DOC-UX:L383 -->). ¿Los de `ACCESIBILIDAD.md`?
  *Pista:* [T-N4.7.4](#t-n4-7-4): el primer bloque de la parte 2 y el campo «Criterio» de cada requisito.
- ¿Se completa el alta del tramo sólo con teclado? ¿Qué parte de esa pregunta responde la prueba y qué parte queda para un navegador?
  *Pista:* [T-N4.7.4](#t-n4-7-4): el segundo bloque de la parte 2 y «Lo que no comprueba» de A11Y-ALTA-1.
- En la falla provocada 1, ¿por qué las 15 pruebas del flujo siguen en verde?
  *Pista:* [T-N4.7.4](#t-n4-7-4): el párrafo después de la salida de la falla 1.
- ¿Por qué `aria-invalid` solo no cumple 3.3.1, y qué hace que el ejemplo lo cumpla?
  *Pista:* [T-N4.7.4](#t-n4-7-4): el tercer bloque de la parte 2, «Qué no es».
- El diálogo de confirmación de [T-N4.4.2](#t-n4-4-2) no se cierra con Escape ni lleva el foco al abrirse. ¿Cómo escribirías su requisito de teclado, con ID, criterio y prueba?
  *Pista:* [T-N4.7.4](#t-n4-7-4): la plantilla de la parte 7 y A11Y-ALTA-1 como modelo.
- ¿Por qué la comprobación de teclado no marca los `onkeydown` de la barra?
  *Pista:* [T-N4.7.4](#t-n4-7-4): las tres decisiones de `Requisitos.cs`, en la parte 4.
- ¿Cuándo no aplica? Cuando no hay interfaz que una persona opere (una API sin pantalla), o cuando el requisito no se puede comprobar con ninguna prueba ni recorrido: ahí no se escribe como requisito sino como deuda, con lo que faltaría para verificarlo.
  *Pista:* [T-N4.7.4](#t-n4-7-4): la parte 2, «Qué no es» del primer bloque.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El panel será accesible» | «A11Y-ALTA-1 · El alta se completa sólo con teclado · WCAG 2.2, 2.1.1, nivel A», con lo que se comprueba y su prueba |
| El error marcado sólo con el borde rojo | El texto de la regla debajo del campo, asociado con `aria-describedby`, y el campo con `aria-invalid="true"` |
| Un `div` con `@onclick` como botón | Un `button` (o un enlace con `href`), que el teclado alcanza |
| Una prueba que pasa sin mirar nada | Una prueba que imprime lo que miró y falla si no vio ningún manejador |
| La prueba nunca vio fallar su requisito | Una falla provocada, con la salida que la muestra |
| «Cumple WCAG» | «Cumple 2.1.1 y 3.3.1 en esta pantalla; el foco visible y el lector de pantalla, sin verificar» |

**Antipatrones.** La accesibilidad declarativa (`DOC-UX`<!-- etapa 6: DOC-UX:L409 -->). Una excepción sin equivalente de teclado. Un `tabindex` positivo, o uno negativo en un control, para «arreglar» el orden. Mostrar el error sólo con color. Afirmar lo que anuncia un lector de pantalla sin haberlo usado. Confiar en que las pruebas del flujo cubren la accesibilidad: en las dos fallas siguieron en verde.

**Puntos clave.**
- Un requisito de accesibilidad verificable tiene ID, criterio de WCAG con número y nivel, lo que se comprueba y una prueba que falla.
- 2.1.1: toda acción con teclado; un control nativo, no un `div` con `@onclick`, y ningún control fuera del recorrido de `Tab` (el destino de un foco programático puede llevar `tabindex="-1"`).
- 3.3.1: el campo identificado y el error descrito en texto; `aria-invalid` solo no alcanza.
- Una pantalla que se ve igual puede romper un requisito: la falla provocada lo muestra.
- Lo que pide un navegador o un lector de pantalla se dice, y no se afirma sin probarlo.

#### 7. Anexo

Plantilla comentada de un requisito de accesibilidad (`ACCESIBILIDAD.md` de EJ-N4.14 es el modelo):

| Campo | Pregunta que lo completa |
| --- | --- |
| ID y título | ¿Qué identificador lleva (`A11Y-<PANTALLA>-<n>`), y qué dice en una frase que se pueda comprobar? |
| Criterio | ¿Qué criterio de éxito de WCAG 2.2, con número, nombre, nivel y su texto citado? |
| Qué se comprueba | ¿Qué condiciones concretas de esta pantalla, en una lista numerada, cumplen el criterio? |
| Excepciones | ¿Qué elemento no cumple la condición, y cuál es su equivalente, con su prueba? |
| Pruebas | ¿Qué archivo y qué pruebas lo comprueban, y en qué estados de la pantalla miran? |
| Cómo falla | ¿Qué cambio de una línea lo rompe, sin cambiar lo que se ve, y qué paso de `SALIDA.md` lo muestra? |
| Lo que no comprueba | ¿Qué parte del criterio pide un navegador o una persona, y queda SIN VERIFICAR? |

**Lista de verificación.**
- [ ] Cada requisito tiene ID, criterio con número y nivel, y la fuente con su fecha.
- [ ] Lo que se comprueba es una lista de condiciones de esta pantalla, no una paráfrasis del criterio.
- [ ] Cada excepción tiene su equivalente y su prueba.
- [ ] Cada requisito tiene una falla provocada, y la salida la muestra.
- [ ] La prueba imprime lo que miró.
- [ ] Lo que no se comprobó está dicho como SIN VERIFICAR.

**Fuentes.**
- `DOC-UX` (ver [T-N4.7.1](#t-n4-7-1)): L314, L321, L322, L323, L327, L383, L409.
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2* (`WCAG22`), W3C Recommendation del 12/12/2024, https://www.w3.org/TR/WCAG22/ (consultada el 2026-12-09): «Conformance»; criterios 2.1.1 y 3.3.1.
- W3C WAI, *Understanding SC 2.1.1: Keyboard* (`WCAG22-TECLADO`), https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html (consultada el 2026-12-09): técnica H91, falla F54.
- W3C WAI, *Understanding SC 3.3.1: Error Identification* (`WCAG22-ERROR`), https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html (consultada el 2026-12-09): «Intent», técnica G85.
- MDN Web Docs, *tabindex* (`MDN-TABINDEX`), https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex (modificada el 17/4/2026; consultada el 2026-12-09): la nota sobre `tabindex="-1"`.
- W3C WAI, *ARIA Authoring Practices Guide: Link Pattern* (`APG-ENLACE`), https://www.w3.org/WAI/ARIA/apg/patterns/link/ (consultada el 2026-12-09): «Keyboard Interaction».
- `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/ACCESIBILIDAD.md` y `SALIDA.md` (pasos 1, 3, 5, 6, 7 y 8) del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`).
