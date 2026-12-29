<a id="u-n8-1"></a>
## U-N8.1 Qué es SDD y por qué existe

Marca PPS: sin fuente en el Plan<!-- etapa 6: ART:L497; TR5 §3 -->

**Qué es.** En [U-N8.0](#u-n8-0) viste las piezas que hay entre lo que pedís y el código. Este capítulo dice qué es el método que las ordena, el desarrollo guiado por especificaciones (SDD, *Spec-Driven Development*), por qué apareció y en qué se diferencia de tres cosas con las que se confunde: pedirle código a un agente en una frase suelta, la cascada y la documentación que se escribe mirando el código. Después nombra los pasos del ciclo de Spec Kit y cierra con una decisión que el ciclo deja abierta: cuánto tiene que vivir una spec cuando la funcionalidad ya está hecha.

**Para quién.** El practicante de cualquiera de los tres perfiles (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->) que va a construir una funcionalidad del caso con un agente de código. El escenario es E1 del marco, el alta de un tramo ([§2](#mr-escenarios)<!-- etapa 6 -->), y el contexto, C1: la misma arquitectura construida con el método tradicional (línea B, la guía 3) o con SDD (línea C, esta guía) ([§3](#mr-contextos) y [§7](#mr-lineas)<!-- etapa 6 -->). Cómo trabaja un equipo con SDD está en la guía 8, [«SDD en equipo»](#u-n14-1).

**Qué deja.** Al terminar, explicás con tus palabras en qué difiere SDD del pedido suelto, de la cascada y de la documentación generada desde el código; nombrás en orden los pasos del ciclo y decís cuáles son opcionales; y elegís, para una funcionalidad del caso, qué queda de su spec después de entregarla, con su motivo. Se comprueba con la prueba de identificación: ante la pregunta de [T-N8.1.1](#t-n8-1-1), nombrás «especificación» y su vecino, el «prompt suelto». Este capítulo todavía no ejercita puntos de la definición de terminado<!-- etapa 6: ART §5.5.2, U-N8.1, «identificación (P1)»; N8 §4.1 -->.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2)<!-- etapa 6 --> (guía 1, «Regla de dependencia y Clean»): la arquitectura que el método construye. SDD no la cambia: cambia el camino hasta el código.
- [U-N8.0](#u-n8-0) (esta guía): el mapa de la estructura, que se lee antes.
- Recomendadas, no obligatorias: [U-N7.3](#u-n7-3)<!-- etapa 6 -->, [U-N7.4](#u-n7-4)<!-- etapa 6 --> y [U-N7.5](#u-n7-5)<!-- etapa 6 --> (guía 3: historias con criterios, tareas por capa, backlog y terminado). Sin ellas se entiende el capítulo; con ellas, la tabla de [T-N8.1.1](#t-n8-1-1) se lee mejor.

**Temas.** Van en orden de lectura, no por número: primero qué es, después el ciclo y al final cuánto dura la spec. [T-N8.1.1 SDD y sus vecinos](#t-n8-1-1) · [T-N8.1.3 El ciclo de Spec Kit](#t-n8-1-3) · [T-N8.1.2 Los tres niveles](#t-n8-1-2)

<a id="t-n8-1-1"></a>
### T-N8.1.1 SDD y sus vecinos

Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1 · Ejemplos: EJ-N8.12 (AC), EJ-N8.4 (E, contraejemplo), EJ-N8.10 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es una spec y qué es SDD; qué es Spec Kit y qué no es; y por qué SDD no es un pedido suelto, ni la cascada, ni documentación escrita después del código, ni el fin de la revisión. Y cómo se lee, lado a lado, la línea tradicional frente a SDD.

**Qué se necesita.** Saber qué es una historia de usuario con criterios «dado, cuando, entonces» ayuda (guía 3), pero no es obligatorio.

Durante décadas el código fue lo único que mandaba: los documentos de requisitos se escribían para empezar y quedaban atrás en cuanto el código avanzaba. Con un agente de código el problema se agranda, porque una frase alcanza para que el agente escriba cientos de líneas, y nadie dejó escrito qué tenían que hacer. SDD da vuelta el orden: primero se escribe qué debe hacer la funcionalidad y por qué, y el código se construye y se contrasta contra eso. Esta guía sigue el SDD tal como lo plantea Spec Kit, la herramienta de GitHub. Esta sección es la dueña del contraste con la línea tradicional: la tabla que pone las dos lado a lado está en la parte 4.

#### 2. Definición

Los términos de apoyo (artefacto, agente de código y funcionalidad) se definen en [T-N8.0.1](#t-n8-0-1).

**¿Qué artefacto, escrito antes del código, fija qué debe hacer el sistema y por qué?**

**Respuesta: la especificación (spec); el método que la pone en el centro es el desarrollo guiado por especificaciones, SDD.**

Resuelve que el comportamiento quede escrito antes de construirlo, y que haya contra qué contrastar lo que se construyó. La documentación de Spec Kit lo plantea como una inversión: «For decades, code has been king — specifications were just scaffolding we built and discarded once the "real work" of coding began» (durante décadas el código fue el rey y las especificaciones, un andamio que se tiraba al empezar el «trabajo de verdad»; traducción de esta guía), y en SDD «The specification becomes the primary artifact»: la spec pasa a ser el artefacto primario. Pide que la spec diga el qué antes del cómo: «specifications define the "*what*" before the "*how*"». El curso de SDD de Panaversity lo resume así: «In SDD, the spec is the source of truth, and code is a build output» (la spec es la fuente de verdad, y el código, un producto de la construcción). En Spec Kit, la spec de una funcionalidad es el archivo `spec.md`, con historias, escenarios de aceptación, requisitos `FR-###` y criterios de éxito `SC-###`; cómo se escribe es tema de [T-N8.2.2](#t-n8-2-2). El término todavía no tiene una definición única: Birgitta Böckeler, de Thoughtworks, escribió que «the term "spec-driven development" isn't very well defined yet» (15/10/2025). Por eso esta guía toma el de una herramienta concreta, Spec Kit. **Qué no es:**
- **Un pedido suelto.** Pedirle código al agente en una frase y aceptar lo que devuelve, sin nada escrito antes, es lo que el curso llama *vibe coding*. Spec Kit pone a SDD en el lugar opuesto: «Multi-step refinement rather than one-shot code generation from prompts», refinar en varios pasos y no generar el código de una sola vez desde un prompt.
- **La cascada.** La crítica existe y se publicó: «SDD reminds me of the Waterfall model, which required massive documentation before coding» (F. Zaninotto, Marmelab, 12/11/2025). Uno de los dos creadores de Spec Kit había respondido antes, en un artículo sobre la herramienta: «It's also not about waterfall planning or trying to predict the future through extensive planning exercises» (D. Delimarsky, 15/9/2025). La diferencia que sostiene Spec Kit es el tamaño: la spec es de una funcionalidad, no del sistema entero, y el ciclo se repite por funcionalidad («repeat the remaining steps for each feature»). El curso de Panaversity lo dice desde el otro lado: escribir la spec una vez y delegar para siempre «is Waterfall, not SDD». Que SDD se vuelva cascada cuando la spec crece hasta cubrir todo el sistema es inferencia de esta guía.
- **Documentación escrita mirando el código.** Documentar una aplicación que ya existe, con anclas al código, sirve a otro fin: ahí el código manda y el documento lo describe. EJ-N8.4, en la parte 4, es ese caso.
- **El fin de la revisión.** La persona revisa el resultado de cada paso antes de seguir: los comandos se corren «one at a time, reviewing each result before continuing». La revisión por criterios es tema de [T-N8.4.3](#t-n8-4-3).
- **La historia de usuario de la línea B.** También se escribe antes del código y fija qué y por qué, pero es la pieza de otro método, con su backlog y su equipo; la tabla de la parte 4 pone las dos lado a lado, en la fila «Qué fija el comportamiento».
- **Las pruebas.** La spec dice qué se espera; las pruebas comprueban que el código lo cumple. En Spec Kit no salen solas: el comando de tareas genera tareas de prueba sólo si la spec las pide o si se pide TDD, el desarrollo guiado por pruebas ([T-N8.2.2](#t-n8-2-2); [T-N8.4.1](#t-n8-4-1)).

**¿Quién publica la herramienta cuyo ciclo sigue esta guía, y qué autoridad tiene sobre el método?**

**Respuesta: Spec Kit, la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad; no es una norma de un organismo ni un consenso de la industria.**

Resuelve qué se puede afirmar como «lo que dice el método» y qué no. Las tres partes de la frase tienen su fuente. GitHub lo anunció en su blog el 2/9/2025: «Spec Kit, our new open sourced toolkit for spec-driven development». Su licencia, en el archivo `LICENSE` del repositorio, es «MIT License», «Copyright GitHub, Inc.». Y quién lo mantiene lo dice su `SUPPORT.md`: «maintained by GitHub staff and the community». Esta guía fija la versión 1.4.9 (etiqueta `v1.4.9`, del 8/12/2026), porque sale una nueva cada pocos días. **Qué no es:** una norma. En las fuentes buscadas no aparece nadie que la llame así: el 9/12/2026 se buscó en la documentación de GitHub («spec kit», «spec-driven», «speckit» y «specification driven development»: ninguno de los resultados mirados trata de Spec Kit; de la última consulta, que dio 1.482, se miraron los 8 primeros), en la web («"Spec Kit" "de facto standard"»: ninguno usa la frase) y en Hacker News («"spec kit" "de facto standard"» y «"spec kit" "industry standard"»: 0). Es una búsqueda acotada: no dice que nadie lo afirme, sino que en esas tres no apareció. Tampoco es la única herramienta de SDD: Kiro, de AWS, y BMAD organizan el trabajo de otra manera ([T-N8.0.6](#t-n8-0-6)).<!-- etapa 6: I1-F01; I1-F02 (LICENSE:1-3, SUPPORT.md:14); R-B01, R-B05, R-B16 de IS/Busquedas.md; TR5 §2 y §3, ajustes por tema; decisión 17 del despacho 1153 -->

El artefacto que deja esta sección es la tabla de contraste de la parte 4: qué fija cada línea, eje por eje. La pregunta siguiente es en qué orden se producen los artefactos de la columna C ([T-N8.1.3](#t-n8-1-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta de un tramo es la funcionalidad que la guía lleva de una frase al código. Acá sólo se ve qué la fija: en B, la historia HC-2 con sus criterios ([Caso de estudio, §3](#cde-historias)<!-- etapa 6 -->); en C, su `spec.md` | C1: es el contexto de este tema (abajo) |
| E2 | No aplica en este tema: el cambio que entra por la spec es de [T-N8.4.2](#t-n8-4-2) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2. E7, del problema a las tareas del equipo, es de la línea B: aparece sólo como columna de la tabla B ↔ C | — |

En C1 hay diferencia, y esta sección es su dueña. La línea B parte de un problema y baja, con Scrum, hasta la historia y sus tareas; la línea C parte de una funcionalidad en una frase y la lleva a una spec. Las dos apuntan a la misma funcionalidad sobre la misma arquitectura; si llegan al mismo resultado es lo que compara EJ-N8.10. La tabla de la parte 4 las pone lado a lado, eje por eje.

#### 4. Ejemplos concretos

**EJ-N8.12 (AC).** Demuestra el contraste entre la línea tradicional (B) y SDD con Spec Kit (C), eje por eje, con el ancla de cada fila. Precondiciones: `git`. Resultado esperado: las anclas de la tabla están donde la tabla dice («Resultado: 0 sin encontrar»). Dónde: `03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md`, su `Tradicional-Frente-A-SDD.SALIDA.md` y el guion `ej-n8-12.sh`, en el repositorio de las guías; comprobado el 9/12/2026 contra Spec Kit `v1.4.9` (commit `37ab63b`).

La tabla se lee **lado a lado**: ninguna fila dice que una línea se convierte en la otra ni que una «baja» a la otra. Las equivalencias entre filas son analogías, criterio de esta guía.

| Eje | B · tradicional (guía 3) | C · SDD con Spec Kit 1.4.9 (guía 5) |
| --- | --- | --- |
| Punto de partida | Un problema: visión, Product Goal y épicas | Una funcionalidad descrita en una frase |
| Qué fija el comportamiento | La historia de usuario y sus criterios «dado, cuando, entonces» | `spec.md`: historias, escenarios de aceptación, requisitos `FR-###` y criterios de éxito `SC-###` |
| Reglas de siempre | La definición de terminado | La constitución (analogía: inferencia de esta guía) |
| Dudas | El refinamiento | Clarify (`/speckit.clarify`, opcional), que escribe las respuestas en la spec |
| Diseño técnico y tareas | El análisis técnico y las tareas por capa | `plan.md` y `tasks.md` |
| Comprobar que está hecho | Los criterios demostrados ante un compañero | Las pruebas, pedidas en la spec y corridas, y la matriz criterio → prueba (criterio de esta guía). Converge contrasta el código con la spec, el plan y las tareas, y no corre pruebas |
| Un cambio | Un ítem nuevo en el backlog | Una spec nueva o una spec revisada |
| Lo que C no trae | Product Backlog, Sprint, asignación y eventos | Ni su `README.md` ni sus plantillas los nombran; `tasks-template.md` esboza sólo un reparto de historias entre desarrolladores («Parallel Team Strategy») |
| Fijo en los dos | El esqueleto de la solución, el entorno, el contrato de la API, el terminado y los datos inventados del caso | ídem |

De dónde sale cada fila de B: [T-N7.2.2](#t-n7-2-2)<!-- etapa 6 -->, [T-N7.2.3](#t-n7-2-3)<!-- etapa 6 --> y [T-N7.3.1](#t-n7-3-1)<!-- etapa 6 --> (punto de partida); [T-N7.3.3](#t-n7-3-3)<!-- etapa 6 --> y [T-N7.3.4](#t-n7-3-4)<!-- etapa 6 --> (historia y criterios); [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 --> (terminado); [T-N7.5.2](#t-n7-5-2)<!-- etapa 6 --> (refinamiento); [T-N7.4.1](#t-n7-4-1)<!-- etapa 6 --> y [T-N7.4.2](#t-n7-4-2)<!-- etapa 6 --> (análisis y tareas); [T-N7.5.1](#t-n7-5-1)<!-- etapa 6 --> (backlog). Las de C son archivos de Spec Kit `v1.4.9`, con su línea, en la §2 del documento. Tres filas piden cuidado:
- **«Reglas de siempre»** es una inferencia: la constitución es un conjunto de principios que se escribe una vez por proyecto, y que cumpla el papel de la definición de terminado lo dice esta guía, no Spec Kit. Se escribe en [T-N8.2.1](#t-n8-2-1).
- **«Dudas»** es una analogía: el refinamiento es una actividad continua del equipo, y clarify, un paso del ciclo de una persona con su agente.
- **«Lo que C no trae»** es una ausencia, y lleva su búsqueda. Se buscaron las palabras «backlog», «sprint» y «scrum» (palabra entera, sin distinguir mayúsculas) en todo el repositorio de Spec Kit `v1.4.9`: ninguna en `README.md` ni en `templates/`, y una sola en `docs/`, en la página de un proyecto de la comunidad. No se buscaron sinónimos («iteration», «work item»): la fila dice sólo lo que la búsqueda encontró.

Clarify, converge, `plan.md` y `tasks.md` aparecen en la tabla antes de explicarse: los explica [T-N8.1.3](#t-n8-1-3).

Para comprobar la tabla vos mismo, desde la raíz del repositorio de las guías, con el guion `03-Metodos-Y-Marcos/ej-n8-12.sh`:

```bash
git clone --depth 1 --branch v1.4.9 https://github.com/github/spec-kit.git ../spec-kit
bash 03-Metodos-Y-Marcos/ej-n8-12.sh ../spec-kit
```

El final de la salida registrada:

```text
## C · la ausencia: «backlog», «sprint», «scrum» (palabra entera, sin mayúsculas)
README.md: 0 líneas
templates: 0 líneas
docs: 1 líneas
...
## converge y las pruebas: líneas con «test» en converge.md
0
## Resultado: 0 sin encontrar
```

La salida completa, con las 23 anclas una por una, está en `Tradicional-Frente-A-SDD.SALIDA.md`.

**La otra tabla: el ciclo de vida clásico frente al SDD.** El ciclo de vida del desarrollo de software (SDLC, *Software Development Life Cycle*) es la serie de fases con que se enseña tradicionalmente un proyecto: planificar, analizar, diseñar, construir, probar y mantener. Las dos primeras columnas son los rótulos de un esquema que acompaña el curso «El fin del Vibe Coding: Crea software robusto con este método», del canal MoureDev by Brais Moure (27/8/2026); en qué minuto del video aparece queda SIN VERIFICAR. Las dos últimas son de esta guía, sobre Spec Kit 1.4.9. Se lee igual que la anterior, lado a lado, y **donde el esquema y Spec Kit no coinciden, manda Spec Kit**. La versión dibujada está en la zona «SDLC ↔ SDD» de la lámina de la guía.

| SDLC clásico (esquema) | SDD moderno (esquema) | En Spec Kit 1.4.9 | Diferencia con Spec Kit |
| --- | --- | --- | --- |
| Planificación + Estándares | Constitución del Proyecto | SK-1 · `constitution.md` | Coincide en los estándares: la constitución son principios para todas las funcionalidades. No planifica plazos ni alcance (inferencia de esta guía) |
| Análisis de Requisitos | Especificación - Spec | SK-2 · `spec.md`; SK-3 clarify, opcional | Coincide. En Spec Kit la spec es de una funcionalidad, no del sistema entero |
| Diseño | Plan Técnico | SK-4 · `plan.md` | Coincide |
| Desglose de Trabajo | Tareas | SK-6 · `tasks.md`; SK-5 checklist y SK-7 analyze, opcionales | Coincide. Los dos opcionales revisan lo escrito; no desglosan |
| Implementación | Implementación - IA + Revisión | SK-8 · el código | En Spec Kit la revisión no es un paso: la persona revisa el resultado de cada comando antes de seguir. La revisión por criterios y la firma son criterio de esta guía ([T-N8.4.3](#t-n8-4-3)) |
| Testing / QA | Validación contra Spec | SK-9 converge; las pruebas, en [T-N8.4.1](#t-n8-4-1) | **Choca, y manda Spec Kit.** Entre sus comandos no hay un paso propio de pruebas. Converge contrasta el código con la spec, el plan y las tareas, y agrega a `tasks.md` lo que falta; las pruebas hay que pedirlas (en la spec, o pidiendo TDD) y correrlas |
| Mantenimiento | Cambios iniciados | El cambio entra por la spec ([T-N8.4.2](#t-n8-4-2)) | Coincide en el sentido: si cambia un requisito, primero cambia la spec |

Otra diferencia que la tabla no muestra: el esquema son siete fases en fila, una contra una; el ciclo de Spec Kit tiene diez pasos, del SK-0 al SK-9, y se repite por funcionalidad. Lo cuenta [T-N8.1.3](#t-n8-1-3).

**EJ-N8.4 (E, contraejemplo).** Demuestra el vecino «documentación escrita mirando el código». Es una demo pública de Lab-Documentos que documenta una aplicación que ya existe (MovilidadUrbana, de otro repositorio) sin copiar su código: fija el commit del código en un archivo, `source.lock`, y cada regla de negocio tiene su ficha con anclas de la forma `ruta#Símbolo@SHA`, que una compuerta comprueba contra ese commit. Su `README.md` rotula esas fichas «ficha propia, sin SDD». Precondiciones: `git`. Resultado esperado: diez archivos, ninguno de ellos una spec. Dónde: repositorio [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), carpeta `Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/`, en `4510b22` (el último commit que toca la carpeta, 4/11/2026). La orden y su salida, del 9/12/2026, están en `Ejemplos/05-SDD/EJ-N8.4-Documentacion-Desde-El-Codigo/SALIDA.md`.

```bash
git clone https://github.com/hdcm-dev/Lab-Documentos.git
git -C Lab-Documentos ls-tree -r --name-only 4510b22 -- Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo
```

```text
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/README.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/contracts/openapi.json
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/docs/_requisitos.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/docs/ayuda/alta-de-localidad.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/docs/fichas/RN-LOC-01.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/docs/fichas/RN-LOC-02.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/docs/tecnica/arquitectura.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/docs/tecnica/compilar-y-primer-pedido.md
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/source.lock
Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/verificar.sh
```

Lo que enseña está en su §7, «El caso real: RN-LOC-01 y el 60/80». Al escribir la ayuda apareció que la pantalla promete «Entre 3 y 60 caracteres» y el campo deja escribir 80. La primera ficha copió la promesa de la pantalla y la compuerta dio rojo; la segunda «dice lo que el código hace y deja la decisión a una persona». Ahí está la diferencia con SDD: en la documentación escrita desde el código, el código es la referencia y el documento lo sigue. En SDD la referencia es la spec, escrita antes, y una divergencia como la del 60/80 se resuelve decidiendo qué se quiere y cambiando primero la spec ([T-N8.4.2](#t-n8-4-2)).

**EJ-N8.10 (AC).** La misma funcionalidad, el alta de un tramo, hecha con B y con C, y con C a mano (con las piezas de la guía 4) frente a C con Spec Kit. Es ILUSTRATIVO: muestra el recorrido, no mide cuál conviene, y usa los datos inventados del caso. Dónde: [`Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md`](../../Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md).

#### 5. Preguntas guía

- Un compañero le pide al agente «hacé el alta de tramos con validaciones» y acepta el código que sale. ¿Qué artefacto falta para que dos corridas del agente no den comportamientos distintos, y qué tendría que decir?
  *Pista:* el primer bloque de la parte 2 y la fila «Qué fija el comportamiento» de la tabla B ↔ C.
- Otro compañero dice que SDD «es la cascada con IA». ¿Qué le contestás, con qué fuente, y en qué caso tendría razón?
  *Pista:* el segundo «qué no es» del primer bloque de la parte 2: la crítica, la respuesta y la inferencia rotulada.
- Te piden escribir en el informe que Spec Kit es «la norma» del SDD. ¿Qué podés afirmar de Spec Kit con fuente, y qué no?
  *Pista:* el segundo bloque de la parte 2, con sus tres citas y su búsqueda.
- En EJ-N8.4, ¿por qué la segunda ficha no decide entre 60 y 80? ¿Qué haría SDD con esa misma divergencia?
  *Pista:* el último párrafo de EJ-N8.4 en la parte 4.
- En la tabla SDLC ↔ SDD, ¿qué fila choca con Spec Kit, y qué hace converge en lugar de lo que dice el esquema?
  *Pista:* la fila «Testing / QA» de la segunda tabla de la parte 4.
- ¿Cuándo no aplica? En un cambio chico: corregir un texto o un valor por defecto no necesita spec, plan ni tareas. Cuándo un cambio lleva spec y cuándo alcanza con un issue lo trata [T-N8.0.3](#t-n8-0-3).
  *Pista:* la primera viñeta de la §3 de `Tradicional-Frente-A-SDD.md`.

#### 6. Criterios de calidad

Los pares que no llevan fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «SDD es usar IA para programar» | SDD es escribir antes qué debe hacer la funcionalidad, y construir y contrastar contra eso |
| «Spec Kit es la norma del SDD» | Spec Kit es la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad |
| «La constitución es la definición de terminado de SDD» | La constitución cumple un papel parecido: analogía de esta guía, no de Spec Kit |
| «Converge valida contra la spec» | Converge contrasta el código con la spec, el plan y las tareas y agrega lo que falta; las pruebas se piden y se corren aparte |
| Una spec de todo el sistema antes de escribir una línea | Una spec por funcionalidad, y el ciclo se repite |
| Documentar el código y llamarlo spec | La spec se escribe antes; lo que describe código ya hecho es documentación |

**Antipatrones.** Pedirle código al agente sin nada escrito y llamarlo SDD; leer la tabla B ↔ C como un pasaje de una línea a la otra; presentar una analogía de la tabla como regla de la herramienta; afirmar que «nadie» dice algo sin decir dónde se buscó.

**Puntos clave.**
- La spec es el artefacto primario: dice qué y por qué, antes del código.
- SDD no es un pedido suelto, ni la cascada, ni documentación del código, ni el fin de la revisión.
- Spec Kit es una herramienta de GitHub, no una norma.
- B y C se leen lado a lado; sus equivalencias son analogías.

#### 7. Anexo

El artefacto de este tema es la tabla de contraste. Cada eje responde una pregunta, y se completa igual para comparar SDD con otro método:

| Eje | Pregunta que lo completa |
| --- | --- |
| Punto de partida | ¿De qué parte el trabajo: de un problema o de una funcionalidad ya elegida? |
| Qué fija el comportamiento | ¿Qué artefacto dice qué tiene que pasar, y con qué forma (criterios, escenarios, requisitos)? |
| Reglas de siempre | ¿Qué vale para todas las funcionalidades, y dónde está escrito? |
| Dudas | ¿Quién detecta lo que quedó sin decidir, y dónde se escribe la respuesta? |
| Diseño técnico y tareas | ¿Dónde se decide el cómo, y quién lo parte en tareas? |
| Comprobar que está hecho | ¿Qué prueba que el código cumple, y quién lo comprueba? |
| Un cambio | ¿Por qué artefacto entra un requisito nuevo? |
| Lo que no trae | ¿Qué tiene un método que el otro no nombra? Con su búsqueda |
| Fijo en los dos | ¿Qué no cambia, sea cual sea el método? |

**Lista de verificación.**
- [ ] Cada fila tiene su ancla en las dos columnas.
- [ ] Ninguna fila dice que una línea se convierte en la otra.
- [ ] Las analogías y las inferencias están rotuladas.
- [ ] Toda ausencia dice qué se buscó, dónde y con qué palabras.
- [ ] Ninguna celda dice que converge «valida» o «verifica».

**Fuentes.** Consultadas el 9/12/2026.
- Spec Kit, etiqueta `v1.4.9` (commit `37ab63b`), licencia MIT, Copyright GitHub, Inc.: https://github.com/github/spec-kit/tree/v1.4.9. Archivos citados: `docs/how-to/sdd.md` (líneas 3, 9 y 11), `spec-driven.md` (línea 49), `README.md` (líneas 105 a 107), `LICENSE`, `SUPPORT.md` (línea 14), `docs/overview/history.md` (líneas 31 y 32), `templates/commands/tasks.md` (línea 148) y `templates/commands/converge.md`.
- D. Delimarsky, «Spec-driven development with AI: Get started with a new open source toolkit», GitHub Blog, 2/9/2025: https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
- D. Delimarsky, «Diving Into Spec-Driven Development With GitHub Spec Kit», Microsoft for Developers, 15/9/2025: https://developer.microsoft.com/blog/spec-driven-development-spec-kit/
- F. Zaninotto, «Spec-Driven Development: The Waterfall Strikes Back», Marmelab, 12/11/2025: https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html
- B. Böckeler, «Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl», 15/10/2025: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- Panaversity, «Spec-Driven Development Crash Course» («current as of June 2026»): https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course
- MoureDev by Brais Moure, «El fin del Vibe Coding: Crea software robusto con este método», 27/8/2026: https://www.youtube.com/watch?v=5HaOxAAA5qI (se cita; el esquema no se reproduce).
- Lab-Documentos, mini demo MovilidadUrbana, en `4510b22`: https://github.com/hdcm-dev/Lab-Documentos (EJ-N8.4).
- En este repositorio: `03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md` y su `SALIDA.md` (EJ-N8.12); `Ejemplos/03-Tradicional/` (las anclas de B).

<!-- etapa 6: TR5 §3 (tabla SDLC ↔ SDD, ESQ, ajustes por tema de T-N8.1.1); RN8 §5; I1-F01, I1-F02, I1-F03, I1-F09, I1-F10 (IS/Fuentes.md); CURSO releído el 9/12/2026; EJ-N8.4: ART §6, N8 §5, TEM07:L81 -->

<a id="t-n8-1-3"></a>
### T-N8.1.3 El ciclo de Spec Kit

Paso: SK-1 a SK-9 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1 · Ejemplos: EJ-N8.16 (Ext)

#### 1. Resumen ejecutivo

**Qué se aprende.** El orden en que Spec Kit produce los artefactos de una funcionalidad, cuáles de sus pasos son obligatorios y cuáles opcionales, qué se hace una vez por proyecto y qué se repite, y por dónde vuelve el trabajo.

**Qué se necesita.** Lo que es una spec ([T-N8.1.1](#t-n8-1-1)) y el mapa de piezas de [U-N8.0](#u-n8-0).

El ciclo de este tema es el que documenta Spec Kit 1.4.9, la herramienta que sigue esta guía; no es una norma ([T-N8.1.1](#t-n8-1-1)). Ese ciclo es una cadena de comandos que la persona corre en el chat de su agente, de a uno, revisando cada resultado. La constitución se escribe una vez por proyecto; lo demás se repite por cada funcionalidad. Seis pasos forman el mínimo, tres son revisiones opcionales, y hay dos vueltas: la del código, que se repite hasta que converge dice que alcanzó lo escrito, y la del cambio, que empieza por la spec. Cada paso tiene su tema en esta guía; acá se ven todos juntos, para ubicarse.

#### 2. Definición

Un término de apoyo. Un **comando** de Spec Kit es una instrucción que se escribe en el chat del agente, como `/speckit.plan`, y que el agente ejecuta con un prompt preparado por la herramienta. La forma exacta depende del agente; esta guía los escribe con punto ([T-N8.0.4](#t-n8-0-4)).

**¿En qué orden se producen los artefactos, y por dónde vuelve el trabajo?**

**Respuesta: en el ciclo de Spec Kit: la constitución una vez por proyecto, y por cada funcionalidad specify → plan → tasks → implement → converge, con clarify, checklist y analyze como revisiones opcionales.**

Resuelve que cada artefacto llegue cuando el siguiente lo necesita, y que nadie implemente sin spec ni planifique sin saber qué se quiere. El `README.md` de Spec Kit da el mínimo: «Create a constitution once per project and repeat the remaining steps for each feature. Run these skills in your agent's chat, not your terminal, one at a time, reviewing each result before continuing» (la constitución, una vez por proyecto; el resto, por cada funcionalidad; de a uno, en el chat del agente, revisando cada resultado antes de seguir). La referencia de comandos da el orden completo: `/speckit.constitution -> /speckit.specify -> /speckit.clarify -> /speckit.plan -> /speckit.checklist -> /speckit.tasks -> /speckit.analyze -> /speckit.implement -> /speckit.converge`. Y dice qué es obligatorio: «only `/speckit.specify` is strictly required before `/speckit.plan`. The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity» (sólo la spec es imprescindible antes del plan; clarify, checklist y analyze son compuertas de calidad que se agregan cuando hay ambigüedad que importa). Antes del primer comando, en la terminal, `specify init` prepara el repositorio para el agente: es el paso SK-0, de [T-N8.0.5](#t-n8-0-5). **Qué no es:**
- **El ciclo de otro marco.** El curso de Panaversity organiza el trabajo en «The constitution, then the four phases: Research → Specify → Clarify → Build». En Spec Kit, investigar no es un paso: es la fase 0 del plan, que escribe `research.md`. Kiro, de AWS, tiene tres fases y tres archivos: «Every spec generates three key files», `requirements.md`, `design.md` y `tasks.md`, y «All specs follow a three-phase workflow». Los nombres no se traducen uno a uno: esta guía sigue el de Spec Kit.
- **Una pasada única para todo el sistema.** El ciclo es por funcionalidad, y vuelve; eso lo separa de la cascada ([T-N8.1.1](#t-n8-1-1)) y de las fases del SDLC clásico, que la tabla SDLC ↔ SDD de ese tema pone en fila, una contra una.

**¿Qué se repite hasta que el código alcanza lo escrito, y qué se toca primero cuando cambia lo que se quiere?**

**Respuesta: dos vueltas: implement y converge se repiten hasta que converge informa «Converged»; y si cambia un requisito, primero cambia la spec y después el plan y las tareas.**

Resuelve que el código no quede a medias sin que nadie lo note, y que un cambio de intención no entre por el código. La primera vuelta está en el `README.md`: «Repeat implement and converge until convergence reports `Converged`». Converge (contrastar y completar) compara el código con la spec, el plan y las tareas, y agrega a `tasks.md` lo que falta construir: «Assess the current codebase against the feature's spec, plan, and tasks, then append any remaining unbuilt work as new tasks to tasks.md». La segunda vuelta es la de un cambio de requisitos: la guía de Spec Kit para ese caso arranca «when requirements change» y pide decidir, según la convención del equipo, «whether to create a new feature directory or revise retained artifacts», si se abre una funcionalidad nueva o se revisa la spec que ya está. **Qué no es:** una corrida de pruebas. Si abrís el archivo de converge vas a leer «Verify current behavior against the spec, plan, tasks, and constitution» (línea 148), y cinco líneas después, cómo: «inspect the current code in scope» (línea 153). Esa comprobación es leer el código, no correrlo. En ese archivo no aparece la palabra «test» (0 líneas en `v1.4.9`), y «run» (palabra entera, 8 líneas) se usa sólo para otros comandos, los previos o los siguientes, para los ganchos y para una nueva pasada de converge. Si el gancho de alguna extensión puede correr pruebas queda SIN VERIFICAR. Las pruebas se piden (en la spec, o pidiendo TDD) y se corren aparte ([T-N8.4.4](#t-n8-4-4) y [T-N8.4.1](#t-n8-4-1)). Tampoco es la deriva: la deriva es cuando el código y la spec dejan de decir lo mismo; la segunda vuelta es la manera de evitarla ([T-N8.4.2](#t-n8-4-2)).

El artefacto que deja esta sección es el mapa del ciclo de la parte 4: cada paso con su comando, lo que deja y su tema. La pregunta siguiente es cuánto de lo que deja ese ciclo se conserva cuando la funcionalidad ya está entregada ([T-N8.1.2](#t-n8-1-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta de un tramo recorre el ciclo entero: constitución del proyecto vial, spec, aclaración, plan, tareas, código y converge. Los ejemplos de U-N8.2 a U-N8.4 lo hacen paso a paso | C1: es la línea C (abajo) |
| E2 | No aplica en este tema: el alta de un bacheo entra por la segunda vuelta, y lo hace [T-N8.4.2](#t-n8-4-2) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En B, la historia baja a tareas por capa y el equipo las elige para un período; en C, la funcionalidad pasa por spec, plan y tareas con un agente, y vuelve por converge. La comparación fila por fila está en la tabla B ↔ C de [T-N8.1.1](#t-n8-1-1).

#### 4. Ejemplos concretos

**EJ-N8.16 (Ext).** Demuestra el ciclo mínimo tal como lo escribe Spec Kit. Precondiciones: ninguna; se lee. Resultado esperado: el lector ubica los seis comandos del mínimo, en orden, y la vuelta entre implement y converge. Dónde: `README.md` de Spec Kit, líneas 105 a 121, en la etiqueta `v1.4.9`: https://github.com/github/spec-kit/blob/v1.4.9/README.md#L105-L121 (leído el 9/12/2026). El bloque de comandos, literal (la sintaxis con guion es la de GitHub Copilot):

```text
/speckit-constitution Create principles focused on code quality, testing, and maintainability.
/speckit-specify Build a photo organizer with albums grouped by date and a tile preview of each album.
/speckit-plan Use Vite with vanilla JavaScript. Keep images local and store metadata in SQLite.
/speckit-tasks
/speckit-implement
/speckit-converge
```

Tres cosas para mirar. La constitución lleva principios, no una funcionalidad. Specify recibe una frase que dice qué quiere el usuario, sin tecnología; la tecnología («Vite», «SQLite») aparece recién en plan. Y tasks, implement y converge no llevan texto: trabajan sobre lo que ya está escrito. Las corridas sobre el caso son EJ-N8.5 a EJ-N8.9, en los capítulos siguientes.

**El mapa del ciclo.** Los pasos de Spec Kit 1.4.9 con su nombre, su glosa en español y el tema de esta guía que los desarrolla. «SK-n» es el número de paso que usan esta guía y su lámina.

| Paso | Comando · glosa | Cuándo | Lo que deja | Tema |
| --- | --- | --- | --- | --- |
| SK-0 | `specify init` (en la terminal) · preparar el repo | Una vez por proyecto | `.specify/` y los comandos o skills del agente | [T-N8.0.5](#t-n8-0-5) |
| SK-1 | `/speckit.constitution` · constitución | Una vez; se actualiza si cambian los principios | `.specify/memory/constitution.md` | [T-N8.2.1](#t-n8-2-1) |
| SK-2 | `/speckit.specify` · especificar | Por funcionalidad | `specs/NNN-nombre/spec.md` | [T-N8.2.2](#t-n8-2-2) |
| SK-3 | `/speckit.clarify` · aclarar (opcional) | Antes del plan | `spec.md` corregida | [T-N8.2.3](#t-n8-2-3) |
| SK-4 | `/speckit.plan` · planificar | Por funcionalidad | `plan.md` y lo que lo acompaña (`research.md`, `data-model.md`, `contracts/`, `quickstart.md`) | [T-N8.3.1](#t-n8-3-1) |
| SK-5 | `/speckit.checklist` · revisar los requisitos (opcional) | Entre plan y tasks | `checklists/*.md` | [T-N8.3.4](#t-n8-3-4) |
| SK-6 | `/speckit.tasks` · tareas | Por funcionalidad | `tasks.md` | [T-N8.3.2](#t-n8-3-2) |
| SK-7 | `/speckit.analyze` · analizar (opcional) | Después de tasks, antes de implementar | Un informe | [T-N8.3.4](#t-n8-3-4) |
| SK-8 | `/speckit.implement` · implementar | Por funcionalidad | El código | [T-N8.3.3](#t-n8-3-3) |
| SK-9 | `/speckit.converge` · contrastar y completar | Hasta «Converged» | «Converged», o tareas nuevas en `tasks.md` | [T-N8.4.4](#t-n8-4-4) |

```mermaid
flowchart LR
  S0["SK-0 specify init"] --> S1["SK-1 constitución"]
  S1 -.->|una vez por proyecto| S2
  subgraph F["Por cada funcionalidad"]
    S2["SK-2 spec.md"] --> S3["SK-3 clarify<br/>(opcional)"]
    S3 --> S4["SK-4 plan.md"]
    S4 --> S5["SK-5 checklist<br/>(opcional)"]
    S5 --> S6["SK-6 tasks.md"]
    S6 --> S7["SK-7 analyze<br/>(opcional)"]
    S7 --> S8["SK-8 implement"]
    S8 --> S9["SK-9 converge"]
    S9 -->|"V1: faltan tareas"| S8
  end
  S9 -->|Converged| FIN["Funcionalidad hecha"]
  CAMBIO["Cambia un requisito"] -->|"V2: primero la spec"| S2
```

Los pasos opcionales están en el diagrama en su lugar; si no se corren, la flecha pasa de largo. La guía se parte en el mismo lugar que la lámina: la parte 1, el diseño, va de SK-0 a SK-8, y la parte 2, las pruebas, empieza en SK-9.

#### 5. Preguntas guía

- Tenés la spec del alta de un tramo y querés pasar al plan. ¿Qué paso es obligatorio antes, y cuáles podés agregar si la spec tiene ambigüedades?
  *Pista:* la cita de la referencia de comandos en el primer bloque de la parte 2.
- En el bloque de EJ-N8.16, ¿en qué comando aparece la tecnología por primera vez, y por qué no en el de specify?
  *Pista:* el primer párrafo después del bloque de comandos, en la parte 4.
- Converge agregó tres tareas a `tasks.md`. ¿Qué corrés después, y cuándo termina la vuelta?
  *Pista:* el segundo bloque de la parte 2 y la flecha V1 del diagrama.
- Una compañera trae el ciclo de Panaversity y pregunta dónde quedó «Research» en Spec Kit. ¿Qué le contestás?
  *Pista:* el primer «qué no es» del primer bloque de la parte 2.
- ¿Cuándo no aplica? El ciclo completo, a un cambio que no cambia el comportamiento (un texto, un estilo, un nombre interno): ahí sobra. Los pasos opcionales, cuando la spec no tiene ambigüedades que importen. Lo primero es criterio de esta guía; lo segundo lo dice Spec Kit.
  *Pista:* «quality gates you add for anything with meaningful ambiguity», en el primer bloque de la parte 2; y [T-N8.0.3](#t-n8-0-3).

#### 6. Criterios de calidad

Los pares que no llevan fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| Una constitución por funcionalidad | Una constitución por proyecto; spec, plan y tareas por funcionalidad |
| Pasar de la spec a implement sin plan ni tareas | specify → plan → tasks → implement → converge, como mínimo |
| Correr los nueve comandos seguidos, sin leer lo que dejó cada uno | De a uno, revisando cada resultado antes de seguir |
| Terminar en implement | Repetir implement y converge hasta «Converged» |
| Arreglar en el código lo que cambió el usuario | Cambiar primero la spec, después plan y tareas |
| Contar «Research» como paso de Spec Kit | Investigar es la fase 0 del plan |

**Antipatrones.** Tratar los pasos opcionales como obligatorios para un cambio chico, o saltarlos cuando la spec tiene dudas; decir que converge «prueba» el código; mezclar los nombres de dos marcos en el mismo ciclo.

**Puntos clave.**
- La constitución, una vez; el resto, por funcionalidad.
- El mínimo son seis comandos: constitution, specify, plan, tasks, implement y converge.
- Clarify, checklist y analyze son compuertas de calidad opcionales.
- Dos vueltas: implement y converge hasta «Converged»; un cambio, primero por la spec.

#### 7. Anexo

Este tema no tiene plantilla propia: cada paso tiene la suya, y se comenta en su tema. Las de spec, plan y tareas son las de Spec Kit `v1.4.9`, en `Plantilla-Spec.md` ([T-N8.2.2](#t-n8-2-2)), `Plantilla-Plan.md` ([T-N8.3.1](#t-n8-3-1)) y `Plantilla-Tasks.md` ([T-N8.3.2](#t-n8-3-2)). Para ubicarse en el ciclo, el mapa de la parte 4 se usa como lista, con una pregunta por paso:

| Paso | Pregunta antes de correrlo |
| --- | --- |
| SK-1 | ¿Existe la constitución, y vale todavía? |
| SK-2 | ¿Está escrito qué debe hacer la funcionalidad y por qué, sin tecnología? |
| SK-3 | ¿Quedó algo sin decidir que cambie el plan? |
| SK-4 | ¿Está el stack, y el plan respeta la constitución? |
| SK-5 | ¿Los requisitos están claros, completos y se pueden medir? |
| SK-6 | ¿Está la lista de tareas, en orden de dependencia? |
| SK-7 | ¿La spec, el plan y las tareas dicen lo mismo? |
| SK-8 | ¿Revisé las tareas antes de mandar a implementar? |
| SK-9 | ¿Converge dijo «Converged», o agregó tareas? |

**Lista de verificación.**
- [ ] Sé qué pasos son de una vez y cuáles por funcionalidad.
- [ ] Sé cuáles son opcionales y cuándo conviene correrlos.
- [ ] La vuelta de implement y converge terminó en «Converged».
- [ ] Un cambio de requisito empezó por la spec.

**Fuentes.** Consultadas el 9/12/2026.
- Spec Kit `v1.4.9`: `README.md` (líneas 105 a 121, EJ-N8.16), `docs/reference/agentic-sdd.md` (líneas 5 y 15), `templates/commands/converge.md` (líneas 2, 148 y 153), `templates/commands/plan.md` («Phase 0: Outline & Research») y `docs/how-to/evolving-specs.md` (líneas 3 y 28): https://github.com/github/spec-kit/tree/v1.4.9
- Panaversity, «Spec-Driven Development Crash Course» (ver [T-N8.1.1](#t-n8-1-1)).
- Kiro, documentación, «Specs»: https://kiro.dev/docs/specs/

<!-- etapa 6: TR5 §2 y §6 (tabla de pasos, V1 y V2, corte de las partes); RN8 §2; SKI §2 y §7; I1-F18 (Kiro, leída en parte por IS) -->

<a id="t-n8-1-2"></a>
### T-N8.1.2 Los tres niveles

Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** Los tres niveles con que se describe cuánto vive una spec (spec-first, spec-anchored y spec-as-source), dónde queda Spec Kit, y cómo decidir qué archivos de una funcionalidad entregada se conservan en el repositorio.

**Qué se necesita.** El ciclo de [T-N8.1.3](#t-n8-1-3): qué artefactos deja una funcionalidad.

Cuando el alta de un tramo está entregada, en su carpeta quedan la spec, el plan, las tareas y lo que los acompaña. ¿Se borran, se dejan como historia o se siguen editando? La pregunta tiene dos caras. Una es de método: cuánto tiene que importar la spec después de la tarea. La otra es de práctica: qué archivos quedan y quién los mantiene. Spec Kit deja la segunda en manos del equipo y no trae ninguna opción por defecto. Conservar todo tiene un riesgo publicado: repositorios llenos de specs largas, viejas y contradictorias. Esta sección da los nombres de los niveles, la decisión que propone Spec Kit y el riesgo.

#### 2. Definición

**¿Cuánto tiene que vivir esta spec después de la tarea?**

**Respuesta: lo dice su nivel: spec-first (se escribe antes y sirve para esa tarea), spec-anchored (se conserva y se usa para los cambios siguientes) o spec-as-source (es lo único que la persona edita).**

Resuelve que el equipo sepa si la spec vieja sigue mandando o no. Los niveles son de Böckeler (15/10/2025), literales:
- **Spec-first:** «A well thought-out spec is written first, and then used in the AI-assisted development workflow for the task at hand» (una spec pensada se escribe primero y se usa en el desarrollo asistido para la tarea del momento);
- **Spec-anchored:** «The spec is kept even after the task is complete, to continue using it for evolution and maintenance of the respective feature» (la spec se conserva después de terminar la tarea, para seguir usándola en la evolución y el mantenimiento de esa funcionalidad);
- **Spec-as-source:** «The spec is the main source file over time, and only the spec is edited by the human, the human never touches the code» (la spec es el archivo fuente principal y la persona nunca toca el código).

Y agrega: «All SDD approaches and definitions I've found are spec-first, but not all strive to be spec-anchored or spec-as-source». De Spec Kit dijo, en esa fecha, que era «spec-first only, not spec-anchored over time». Es una lectura del 15/10/2025, sobre una versión anterior a la 1.0, que según la historia del proyecto salió el 21/8/2026 («released version 1.0.0 on August 21, 2026»). Spec Kit 1.4.9 documenta hoy cómo conservar las specs (el bloque siguiente). Si eso lo vuelve spec-anchored es inferencia y queda abierto: depende del modelo que elija cada equipo. **Qué no es:** la deriva ([T-N8.4.2](#t-n8-4-2)). El nivel dice cuánto tiene que durar la spec; la deriva es lo que pasa cuando la spec y el código dejan de decir lo mismo.

Una guía de Lab-Documentos propone una tabla de decisión: trabajo individual de una sesión, spec-first; equipo de dos o más personas, o sistema con mantenimiento de seis meses o más, spec-anchored; código repetitivo o desechable con pruebas, o un experimento personal con buena cobertura, spec-as-source. Esa tabla es SIN VERIFICAR: su única referencia es una página de Panaversity que no se abrió para este tema, y el curso de Panaversity que sí se leyó trae otra tabla que la contradice en un punto. En su columna «Use it when», spec-first es «Most features. The default.»; spec-anchored, «Anything you will maintain for months»; y spec-as-source, «Mature, high-discipline teams and tooling», no lo desechable ni lo personal. Ninguna otra fuente leída sostiene la tabla de Lab-Documentos. Sirve como punto de partida para discutir, no como regla.

**¿Qué archivos de una funcionalidad entregada quedan en el repositorio, y quién lo decide?**

**Respuesta: los que fija el modelo de persistencia que elige el equipo; Spec Kit describe cuatro y no impone ninguno.**

Resuelve que cada uno no haga lo suyo con las carpetas viejas. Spec Kit lo dice así: «This page describes four models so teams can make that choice explicit. None is the default, and none is required by Spec Kit» (describe cuatro modelos para que el equipo haga explícita su elección; ninguno viene por defecto y ninguno es obligatorio). En los cuatro, la constitución sigue gobernando el proyecto; lo que cambia es qué queda de cada funcionalidad:

| Modelo | Qué se hace después de entregar | Le conviene a | Riesgo |
| --- | --- | --- | --- |
| Flow-back | Lo que se descubre se vuelca en cualquier artefacto y después se reconcilian | Iterar rápido, con colaboración estrecha | Que los artefactos dejen de coincidir sin que nadie lo note |
| Flow-forward | Un requisito nuevo abre una carpeta de funcionalidad nueva; la vieja queda como historia | Quien necesita historial y auditoría | Contexto repetido o partido |
| Living spec | Se edita `spec.md` y se regeneran los demás | Quien usa la spec como contrato | Perder el porqué que estaba en los archivos regenerados |
| Constitution-only | Queda la constitución; las carpetas de funcionalidad se retiran | Quien guarda el conocimiento en otro lugar | Perder requisitos o motivos que no tenían dónde quedar |

(Traducción y resumen de esta guía de la tabla «Choosing a Model» de Spec Kit.) **Qué no es:** una opción de la herramienta. «The model is a team convention, not a CLI setting»: es una convención del equipo, que se escribe en la constitución o en las notas de incorporación del equipo. Tampoco es «conservar todo por las dudas»: el Radar de Thoughtworks marcó en «Caution» (4/11/2026) la técnica «AI-driven documentation sprawl», porque con herramientas como Spec Kit o BMAD «repositories rapidly accumulate verbose, unmaintained and contradictory specs that developers lack the time to clean up» (los repositorios juntan rápido specs largas, sin mantener y contradictorias, que nadie tiene tiempo de limpiar).

La relación entre los dos bloques la escribe Spec Kit: cita los tres niveles de Böckeler y dice que su página responde «a second question», la de qué se conserva. Que «Living spec» se parezca a spec-anchored, y «Constitution-only» a spec-first, es lectura de esta guía.

El artefacto que deja esta sección es la convención de persistencia del proyecto (parte 7), que esta guía propone escribir en la constitución ([T-N8.2.1](#t-n8-2-1)). La pregunta siguiente ya es de otro capítulo: qué reglas valen para todas las funcionalidades ([U-N8.2](#u-n8-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Decide qué queda de la carpeta del alta de un tramo cuando se entrega | C1: en B la historia y sus criterios quedan en el backlog; en C, lo decide la convención de persistencia |
| E2 | No aplica en este tema; pero el modelo elegido decide cómo entra el bacheo: carpeta nueva (flow-forward) o spec del tramo revisada ([T-N8.4.2](#t-n8-4-2)) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

#### 4. Ejemplos concretos

Este tema no tiene ejemplo asignado, y queda declarado como hueco. No hay una corrida que mostrar, porque el nivel no lo produce un comando: lo decide el equipo. En su lugar, un ejercicio para hacer con un compañero (ILUSTRATIVO: los tres pedidos son redacción de esta guía, sobre los datos inventados del caso):

```text
Clasificá cada pedido como pedido suelto, spec-first o spec-anchored, y decí qué
modelo de persistencia de Spec Kit le corresponde.

1. «Agente, agregá validación al alta de tramos.» (sin nada escrito)
2. Se escribe specs/001-alta-tramo/spec.md, se construye el alta y, al entregar,
   la carpeta se borra; queda sólo la constitución.
3. Se escribe la spec del alta; meses después, el alta de un bacheo cambia una regla
   del tramo, y primero se edita esa misma spec.
```

Lo que se espera discutir: el 1 no tiene spec; el 2 usó la spec para la tarea y la retiró; el 3 la conserva y la usa para el cambio. Las respuestas no se dan acá: salen de los dos bloques de la parte 2.

#### 5. Preguntas guía

- ¿La spec cambió alguna vez desde que empezó el desarrollo? Si no, ¿alguien la está usando?
  *Pista:* la definición de spec-anchored en el primer bloque de la parte 2.
- El equipo de la práctica son tres personas y el sistema se va a mantener después de la entrega. ¿Qué modelo de persistencia propondrías, y qué riesgo vigilarías?
  *Pista:* la tabla de modelos del segundo bloque de la parte 2, columnas «Le conviene a» y «Riesgo».
- Un compañero cita a Böckeler para decir que Spec Kit «no sirve para mantener specs». ¿Qué le falta a esa afirmación?
  *Pista:* la fecha de la cita y la frase que sigue en el primer bloque de la parte 2.
- ¿Por qué la tabla de decisión de Lab-Documentos no se toma como regla?
  *Pista:* el último párrafo del primer bloque de la parte 2.
- ¿Cuándo no aplica? En un prototipo que se va a tirar: decidir qué se conserva no tiene objeto. Es criterio de esta guía.
  *Pista:* la fila «Constitution-only» de la tabla de modelos.

#### 6. Criterios de calidad

Los pares que no llevan fuente son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «Spec Kit no conserva las specs» | Spec Kit deja la decisión al equipo y describe cuatro modelos; ninguno viene por defecto |
| Cada uno decide qué hace con su carpeta | La convención está escrita en la constitución o en las notas de incorporación del equipo |
| Conservar todo por las dudas | Conservar lo que alguien va a mantener |
| Citar «spec-first only» sin fecha | «spec-first only» (Böckeler, 15/10/2025) |
| La tabla de decisión como regla | La tabla de decisión como punto de partida, SIN VERIFICAR |

**Antipatrones.** Confundir el nivel con la deriva; editar el código y dejar la spec como estaba, en un proyecto que dice ser spec-anchored; elegir modelo sin escribirlo.

**Puntos clave.**
- Spec-first, spec-anchored y spec-as-source dicen cuánto importa la spec después de la tarea.
- Spec Kit describe cuatro modelos de persistencia; ninguno viene por defecto.
- El modelo es una convención del equipo y se escribe en la constitución o en las notas de incorporación del equipo.
- Conservar todo sin mantenerlo es un riesgo publicado.

#### 7. Anexo

La convención de persistencia del proyecto, comentada. Sus tres campos salen de las tres preguntas que Spec Kit propone para elegir modelo; la forma es criterio de esta guía:

```markdown
## Convención de persistencia de las specs

Modelo: <flow-back | flow-forward | living spec | constitution-only>

1. ¿Las carpetas de funcionalidad entregadas quedan en el repositorio?
   <sí | no; si no, dónde quedan los requisitos y las decisiones que duran>
2. Si quedan, ¿son historia o se siguen editando?
   <historia: un cambio abre una carpeta nueva | se editan>
3. ¿La spec conservada es la única fuente de verdad, o plan.md y tasks.md también?
   <sólo spec.md | los tres>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Modelo | ¿Cuál de los cuatro describe lo que el equipo va a hacer de verdad? |
| 1 | Si se borra la carpeta, ¿dónde va a buscar el próximo practicante por qué el alta rechaza un código repetido? |
| 2 | Cuando llegue el bacheo, ¿se abre una carpeta o se edita la del tramo? |
| 3 | Si el plan y la spec dicen cosas distintas, ¿a cuál se le cree? |

**Lista de verificación.**
- [ ] El modelo está escrito en la constitución o en las notas del equipo.
- [ ] Las tres preguntas tienen respuesta.
- [ ] Alguien es responsable de mantener lo que se conserva.

**Fuentes.** Consultadas el 9/12/2026.
- B. Böckeler (ver [T-N8.1.1](#t-n8-1-1)).
- Spec Kit `v1.4.9`, `docs/how-to/persisting-specs.md` (líneas 7-8, 26-39, 153-176): https://github.com/github/spec-kit/blob/v1.4.9/docs/how-to/persisting-specs.md; y `docs/overview/history.md` (línea 155, la 1.0.0).
- Panaversity, «Spec-Driven Development Crash Course», tabla de niveles con «Use it when» (ver [T-N8.1.1](#t-n8-1-1)).
- Thoughtworks Technology Radar, «AI-driven documentation sprawl», Caution, 4/11/2026: https://www.thoughtworks.com/radar/techniques/ai-driven-documentation-sprawl
- Lab-Documentos, `Guides/IA/SDD-Guide/Spec-Driven Development-SDD.md`, «Marco de Decisión», en `82b2fe1`: https://github.com/hdcm-dev/Lab-Documentos (tabla SIN VERIFICAR).

<!-- etapa 6: TR5 §3, ajustes por tema de T-N8.1.2 (I1-F03, I1-F07); RN8 §2; SKI §5 y §7; SDDG:L55-L63; ART §5.5.2 (sin ejemplo, hueco); N8 §4.1 -->
