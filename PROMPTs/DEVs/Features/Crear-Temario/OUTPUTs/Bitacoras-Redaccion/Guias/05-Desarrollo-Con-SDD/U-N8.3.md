<a id="u-n8-3"></a>
## U-N8.3 Del plan al código sobre Clean

Marca PPS: sin fuente en el Plan<!-- etapa 6: ART:L497; TR5 §3 -->

**Qué es.** La spec del alta de tramo ya dice qué tiene que hacer el sistema, y clarify dejó a la vista lo que faltaba decidir ([U-N8.2](#u-n8-2)). Este capítulo la lleva hasta el código, en las capas del esqueleto de la guía 1: el plan dice con qué y cómo se construye, las tareas dicen en qué orden, dos revisiones opcionales controlan los artefactos antes de escribir una línea, y el agente implementa. Con implement termina la parte 1 de la guía, el diseño; la parte 2, las pruebas, empieza en converge ([U-N8.4](#u-n8-4)).

**Para quién.** El practicante de cualquiera de los tres perfiles que tiene la spec aclarada del alta de tramo y va a construirla con un agente de código. Es el escenario E1 del [Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->, «alta de un tramo con superficie y consulta de sólo lectura», en la línea C (SDD) del contexto C1, el método ([§3](#mr-contextos)<!-- etapa 6 -->). El escenario E2, el alta de un bacheo sobre un tramo existente, es la funcionalidad siguiente: recorre los mismos pasos sobre el código que deja E1.

**Qué deja.** Derivás `plan.md` y `tasks.md` desde la spec con `/speckit.plan` y `/speckit.tasks`, revisás el orden por capa, revisás los artefactos antes de implementar con `/speckit.checklist` y `/speckit.analyze`, e implementás con `/speckit.implement`. Se comprueba con la prueba de identificación (la pregunta de cada sección, con el término tapado) y con los puntos 2 y 3 de la definición de terminado del Plan de Trabajo: la regla está en la capa de aplicación con pruebas unitarias, y está expuesta en la API, con su prueba de integración contra PostGIS antes de construir la pantalla<!-- etapa 6: ART §5.5.2, U-N8.3, «DoD 2 y 3»; PA:L239 -->.

**Qué hay que saber antes.**
- [U-N8.2](#u-n8-2) (esta guía): la constitución del proyecto y la spec del alta de tramo, aclarada con clarify. Los pasos del ciclo van numerados de SK-0 a SK-9, como en [T-N8.1.3](#t-n8-1-3).
- [U-N1.4](#u-n1-4)<!-- etapa 6 -->, [U-N1.5](#u-n1-5)<!-- etapa 6 --> y [U-N1.6](#u-n1-6)<!-- etapa 6 --> (guía 1): las capas Domain y Application, y la estructura física del esqueleto, donde el plan ubica cada pieza.
- [U-N5.2](#u-n5-2)<!-- etapa 6 --> (guía 2): las pruebas unitarias, que las tareas piden antes del código.
- [U-N6.1](#u-n6-1)<!-- etapa 6 --> (complemento de Entorno): git y las ramas cortas; cada paso del capítulo deja un commit.

**Cómo se lee.** En el ciclo, checklist (SK-5) corre entre el plan y las tareas, y analyze (SK-7) después de las tareas. El capítulo los junta en una sola sección, [T-N8.3.4](#t-n8-3-4), que se lee después de Tareas, porque analyze necesita la lista de tareas para comparar.

**Temas.** [T-N8.3.1 Plan](#t-n8-3-1) · [T-N8.3.2 Tareas](#t-n8-3-2) · [T-N8.3.4 Checklist y analyze](#t-n8-3-4) · [T-N8.3.3 Implementar con un agente](#t-n8-3-3)

```mermaid
flowchart LR
  K3["SK-3 · clarify<br/>(U-N8.2)"] --> K4["SK-4 · plan.md<br/>T-N8.3.1"]
  K4 --> K5["SK-5 · checklist (opcional)<br/>T-N8.3.4"]
  K5 --> K6["SK-6 · tasks.md<br/>T-N8.3.2"]
  K6 --> K7["SK-7 · analyze (opcional)<br/>T-N8.3.4"]
  K7 --> D{"la persona decide<br/>y corrige en el paso dueño,<br/>primero la spec"}
  D -.->|la spec: specify o clarify| K3
  D -.->|el plan| K4
  D -.->|las tareas| K6
  K7 --> K8["SK-8 · implement<br/>T-N8.3.3"]
  K8 --> K9["SK-9 · converge<br/>(U-N8.4)"]
```

<a id="t-n8-3-1"></a>
### T-N8.3.1 Plan

Paso: SK-4 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.16 (Ext), EJ-N8.8 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué le das al agente para planificar, qué archivos deja `/speckit.plan` y cómo se revisa un plan antes de pasar a las tareas: qué decidió el agente que nadie le pidió y qué comprobó contra la constitución.

**Qué se necesita.** La constitución ([T-N8.2.1](#t-n8-2-1)) y la spec aclarada ([T-N8.2.3](#t-n8-2-3)), y las decisiones técnicas del proyecto: lenguaje, marco, base, herramienta de pruebas y de dónde salen las versiones.

La spec del alta de tramo dice qué tiene que pasar cuando alguien da de alta un tramo, y no nombra ninguna tecnología. Alguien tiene que decidir en qué capa va cada regla, qué tabla guarda el tramo y qué responde la API. Eso es el plan. Se lo pedís al agente con el stack del proyecto, y te devuelve un diseño en cinco archivos. Tu trabajo no termina cuando el plan aparece: empieza ahí, porque el agente completa con decisiones propias todo lo que no le diste, y las deja escritas para que las leas.

#### 2. Definición

**¿Cómo se aborda esta spec con nuestro stack y nuestras capas?**

**Respuesta: con el plan de implementación, el archivo `plan.md` que escribe `/speckit.plan` (planificar) a partir de la spec, la constitución y el stack que le das.**

Resuelve que el «cómo» tenga un lugar propio, separado del «qué». La referencia de Spec Kit lo dice así: «This is where implementation detail belongs — provide your tech stack, architecture, and technical constraints as arguments» (acá va el detalle de implementación: pasale tu stack, tu arquitectura y tus restricciones técnicas). La plantilla del plan trae cuatro secciones: un resumen (`Summary`), el contexto técnico (`Technical Context`, con una línea para las pruebas, `Testing`), el chequeo de la constitución (`Constitution Check`) y la estructura del proyecto (`Project Structure`). El comando trabaja en dos fases: en la fase 0 investiga lo que quedó sin decidir y lo anota en `research.md`; en la fase 1 diseña, y deja `data-model.md` (las entidades y sus reglas), `contracts/` (lo que la funcionalidad expone, por ejemplo el contrato OpenAPI de la API) y `quickstart.md` (cómo se comprueba de punta a punta). **Qué no es:**
- **La spec otra vez.** El plan enlaza los requisitos; no los reescribe ni agrega comportamiento. Si al planificar aparece algo que la spec no decidió («¿qué responde una ruta que no existe?»), es un requisito: vuelve a clarify ([T-N8.2.3](#t-n8-2-3)), no se resuelve en silencio en el diseño.
- **La lista de tareas.** El plan no ordena el trabajo: `tasks.md` lo deja el paso siguiente, y la plantilla lo aclara, «NOT created by» el comando del plan ([T-N8.3.2](#t-n8-3-2)).
- **Un paso de investigación aparte.** En Spec Kit, investigar es la fase 0 del plan, no un comando propio.

**¿Quién comprueba que el diseño respeta las reglas del proyecto, y en qué momento?**

**Respuesta: el chequeo de la constitución (`Constitution Check`), una compuerta dentro del mismo plan que el agente llena antes de investigar y vuelve a mirar después de diseñar.**

Resuelve que un diseño que rompe un principio no siga de largo. La plantilla lo marca así: «GATE: Must pass before Phase 0 research. Re-check after Phase 1 design» (compuerta: tiene que pasar antes de la investigación, y se vuelve a revisar después del diseño), y el comando da error si hay una violación sin justificar. Una violación que el proyecto acepta se justifica en `Complexity Tracking`: qué hace falta, por qué, y qué alternativa más simple se descartó. **Qué no es:**
- **Una revisión independiente.** La escribe el mismo agente que diseñó. En EJ-N8.8 dio «PASA, sin violaciones» antes y después del diseño, y el plan traía una integración continua en un servicio que no es de código abierto, contra el principio I. La encontró analyze, un paso después ([T-N8.3.4](#t-n8-3-4)).
- **Una comparación con todo lo que el proyecto decidió.** El chequeo mira la constitución, y nada más. El Plan de Trabajo de la PPS pide, para los usuarios del panel, «el sistema de identidad de la plataforma»<!-- etapa 6: PC:L232 -->; la constitución de EJ-N8.5 no lo recogió, y el plan eligió tokens firmados y descartó ASP.NET Core Identity, el de la plataforma, por tener «más piezas» (decisión R-11 de `research.md`). El chequeo no tenía con qué verlo. Si una decisión del proyecto importa, va a la constitución ([T-N8.2.1](#t-n8-2-1)).

**¿Dónde quedan escritas las decisiones que tomó el agente porque nadie las había tomado?**

**Respuesta: en `research.md`, la salida de la fase 0, una entrada por decisión con lo que se eligió, por qué y qué se descartó.**

Resuelve que lo que el agente eligió solo quede a la vista. El comando pide para cada una «Decision», «Rationale» y «Alternatives considered». En EJ-N8.8 son 23, de R-01 a R-23, y su informe final las separa en «Decisiones que tomé yo, porque nadie las había fijado». **Qué no es:**
- **Una investigación de fuentes.** Son decisiones de diseño con su razón; no traen bibliografía.
- **Lo que decidió la persona.** Son propuestas del agente: cada una se acepta, o se devuelve antes de las tareas. Lo que decide la persona va en la spec, en la constitución o en la consigna.

El artefacto que deja esta sección es `plan.md`, con los cuatro archivos que lo acompañan. La pregunta siguiente lo usa: en qué orden se construye, y qué cierra cada paso ([T-N8.3.2](#t-n8-3-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El diseño del alta y de la consulta de tramos, por capa, sobre los proyectos del esqueleto, sin agregar ninguno: reglas en Domain, caso de uso en Application, persistencia en Infrastructure, puntos de la API en WebAPI y pantallas en el panel | C1: en B no hay plan generado (abajo) |
| E2 | El alta de un bacheo es otra funcionalidad, con su propia carpeta `specs/` y su propio plan, sobre la misma constitución. Su modelo de datos se apoya en el tramo que dejó E1. En esta guía no se planificó: el bacheo entra como cambio por la spec en [U-N8.4](#u-n8-4) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B), las decisiones técnicas están en el Plan de Trabajo y en el diseño que hace el equipo; no hay un plan por funcionalidad que derive un agente, y por eso este tema no tiene versión B<!-- etapa 6: ART §5.5, T-N8.3.1 -->. La comparación completa está en la tabla B ↔ C de [T-N8.1.1](#t-n8-1-1).

#### 4. Ejemplos concretos

**EJ-N8.16 (Ext).** Demuestra las secciones del plan que pide Spec Kit. Precondiciones: ninguna; se lee. Resultado esperado: las cuatro secciones y el árbol de la carpeta de la funcionalidad. Dónde: `templates/plan-template.md` de Spec Kit, etiqueta `v1.4.9` (https://github.com/github/spec-kit/blob/v1.4.9/templates/plan-template.md). La guía la trae copiada y comentada en `Plantilla-Plan.md` (parte 7).

**EJ-N8.8 (AC).** Demuestra el plan, la lista de control de requisitos, las tareas y el análisis del alta de tramo; esta sección usa el plan. Precondiciones: el repositorio de EJ-N8.7, con la constitución y la spec aclarada. Resultado esperado: `plan.md`, `research.md`, `data-model.md`, `contracts/openapi.yaml` y `quickstart.md` en `specs/001-alta-tramo/`, con el chequeo de la constitución lleno. Dónde: `Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/`; las consignas y los informes del agente, en `SALIDA.md`, y cada sesión pasada a texto, en `sesiones/`.

**El entorno de los ejemplos del capítulo**, el 9/12/2026: Spec Kit 1.4.9 (`specify-cli`, etiqueta `v1.4.9`, commit `37ab63b`), sobre el mismo repositorio de EJ-N8.5 a EJ-N8.7; el agente, Claude Code 2.1.310 con el modelo `claude-opus-5-5`, corrido sin interfaz interactiva (`claude -p`). Para implement ([T-N8.3.3](#t-n8-3-3)), además, el SDK de .NET 10.0.403 (imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`) y la base de pruebas en la imagen `postgis/postgis:18-3.7`. Una corrida con un agente no es determinista: la misma consigna puede dar otro texto y otras decisiones. Los datos del caso son ILUSTRATIVOS.

**Antes del plan, una segunda vuelta de clarify.** La primera vuelta (EJ-N8.7) dejó pendientes y el mismo comando recomendó otra antes de planificar. La segunda contestó cinco preguntas con respuestas escritas antes, desde la hoja de requisitos del caso (`respuestas-clarify-2.md`), y dejó cuatro pendientes del contrato de la API, que pasaron al plan. La spec llegó al plan con 23 criterios: la segunda vuelta sumó `CA-2.12`, `CA-3.5` y `CA-3.6` a los 20 de EJ-N8.6 y EJ-N8.7; el 24.º, `CA-2.13`, lo sumaron las decisiones sobre analyze ([T-N8.3.4](#t-n8-3-4)). Cómo se corre clarify es tema de [T-N8.2.3](#t-n8-2-3).

**SK-4, en el chat del agente.** La consigna es lo que escribe el lector; va entera. Da el stack de la constitución con sus versiones, y una sola restricción de entorno: cómo corren las pruebas de integración.

```text
/speckit-plan Sin interfaz interactiva: no puedo contestarte en vivo. Construimos sobre el esqueleto que ya está en el repositorio (`EJ-N1.11-Esqueleto.slnx`, con sus proyectos en `src/` y `tests/`), con la pila de la constitución: C# sobre .NET 10 (SDK de `global.json`), ASP.NET Core Web API con OpenAPI, EF Core 10 con Npgsql sobre PostgreSQL con PostGIS (imagen `postgis/postgis:18-3.7`), el panel Blazor del esqueleto y NUnit para las pruebas, como los proyectos de prueba que ya existen. Los paquetes salen sólo de `Directory.Packages.props`. Las pruebas de integración no levantan la base: usan una base PostGIS ya levantada, y toman su cadena de conexión de la variable de entorno `TRAMOS_PRUEBAS_DB`. No uses Testcontainers ni una base en memoria. Si te falta una decisión, elegí la más simple que cumpla la constitución y anotala en `research.md`.
```

La primera frase es de esta corrida, que no tenía interfaz interactiva; en una sesión con el agente, el lector la omite y contesta las preguntas cuando aparecen.

Lo que dejó el paso:

```text
$ git diff --stat 8fc4a1b~1 8fc4a1b
 specs/001-alta-tramo/contracts/openapi.yaml | 204 ++++++++++++++++++
 specs/001-alta-tramo/data-model.md          | 174 ++++++++++++++++
 specs/001-alta-tramo/plan.md                | 260 +++++++++++++++++++++++
 specs/001-alta-tramo/quickstart.md          | 116 +++++++++++
 specs/001-alta-tramo/research.md            | 307 ++++++++++++++++++++++++++++
 5 files changed, 1061 insertions(+)
```

Tres filas del chequeo de la constitución, como quedaron en `plan.md` (la tabla entera tiene una fila por principio, del I al IX):

```markdown
| **III. Arquitectura limpia** | Reglas del tramo en Domain (sólo `System.*`); forma y caso de uso en Application (sólo Domain); puertos implementados en Infrastructure (sin WebAPI ni Contracts) y en WebAPI (`IUsuarioActual`); Contracts sin dependencias; Panel sólo Contracts. La API no valida: traduce el resultado del caso de uso (R-03). Las pruebas de referencias del esqueleto no se tocan. | ✅ |
| **IV. Regla → API → pantalla** | Fases de entrega en ese orden (ver abajo). Los cuatro puntos aparecen en OpenAPI con tipos y respuestas de error ([contracts/openapi.yaml](contracts/openapi.yaml)). | ✅ |
| **VII. Trazabilidad** | `RegistroDeEscrituraInterceptor`: único punto que asigna `fecha_alta` (reloj del servidor, `TimeProvider`) y `autor_alta` (identidad autenticada); el cliente no puede informarlos. Prueba de integración CA-1.2 (R-10). | ✅ |
```

Del informe final del agente, el tramo de las decisiones que tomó solo (literal; el informe entero, en `SALIDA.md`, §2):

```markdown
**Decisiones que tomé yo, porque nadie las había fijado** (todas en `research.md`):
- **Validación en Application (R-03):** la forma del pedido (400) y las reglas (422) se validan en Application, no con atributos en los DTO. Así la API no tiene reglas propias y se pueden informar juntos, por ejemplo, «sin código» y «superficie inválida».
- **Autenticación (R-11, R-12):** tokens JWT firmados, con roles `carga` y `consulta`. El autor del alta sale del usuario del token.
  - Agregué `POST /desarrollo/tokens`, que existe sólo en el entorno de desarrollo, para obtener tokens en la demostración. Las pruebas firman sus propios tokens.
- **Ruta inexistente en la consulta (R-16):** devuelve una lista vacía, igual que una ruta sin tramos. La spec no decía qué hacer en ese caso.
```

**Lo que se ve.**
- **El plan decide más de lo que se le dio.** Con un stack y una restricción, dejó cinco archivos y 23 decisiones. Algunas cambian lo que se construye: un punto de la API que la spec no pide (`POST /desarrollo/tokens`) y, en la primera versión, una integración continua en GitHub Actions. Las dos salen de `research.md`, no de la spec.
- **R-16 es un requisito, no un diseño.** Qué responde una ruta que no existe es comportamiento que ve el usuario. Clarify lo había dejado pendiente; el plan lo resolvió con «lo más simple», como le pedía la consigna. La lista de control lo marcó después como hueco de la spec (CHK005, en [T-N8.3.4](#t-n8-3-4)).
- **El chequeo pasó con una violación adentro.** La integración continua chocaba con el principio I, y la tabla dijo ✅ en todas las filas.
- **El plan cambió al implementar.** Los espacios de nombres que fijaba no compilaban con las pruebas del esqueleto, y el agente de implement lo corrigió y lo anotó en `plan.md` ([T-N8.3.3](#t-n8-3-3)). Un plan no es definitivo: se ajusta, y el ajuste queda escrito.

#### 5. Preguntas guía

- Vas a planificar el alta de un bacheo (E2). ¿Qué ponés en la consigna después de `/speckit.plan`, y qué dejás que decida el agente?
  *Pista:* la consigna de EJ-N8.8 en la parte 4, y el primer bloque de la parte 2.
- El plan que te devolvió el agente dice «Constitution Check: PASA». ¿Ya podés pedir las tareas? ¿Qué mirás antes?
  *Pista:* los dos «qué no es» del segundo bloque de la parte 2.
- En `research.md` hay un punto de la API que la spec no pide. ¿Qué hacés con él, y en qué archivo queda tu decisión?
  *Pista:* el tercer bloque de la parte 2 y la decisión R-11 en la parte 4.
- Al leer el plan descubrís que nadie decidió qué responde la consulta de una ruta inexistente. ¿Lo corregís en el plan o en la spec?
  *Pista:* el primer «qué no es» del primer bloque, y «R-16 es un requisito» en «Lo que se ve».
- ¿Cuándo no aplica? Cuando el cambio no necesita diseño: un texto, un nombre o un arreglo que no toca capas ni contratos. Ahí no hace falta el ciclo entero, como se decide en [T-N8.0.3](#t-n8-0-3).
  *Pista:* la cita de `agentic-sdlc.md` en [T-N8.0.3](#t-n8-0-3).

#### 6. Criterios de calidad

Los tres primeros pares salen de EJ-N8.8; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| `/speckit.plan` sin argumentos: el agente elige el stack | El stack de la constitución con versiones, y de dónde salen los paquetes (la consigna de EJ-N8.8) |
| Que el agente decida cómo corren las pruebas de integración | La restricción dicha: base ya levantada, variable `TRAMOS_PRUEBAS_DB`, sin Testcontainers |
| Aceptar `research.md` sin leerlo | Cada decisión leída; las que agregan algo (un punto de la API, un servicio), aceptadas o devueltas |
| «Constitution Check: PASA» como aprobación | Cada fila comparada con el diseño, y lo que el proyecto decidió y la constitución no dice, buscado aparte |
| Un comportamiento nuevo resuelto en el plan | El comportamiento, de vuelta a la spec; el plan sólo decide el cómo |
| `Project Structure` con las «Option» de la plantilla | El árbol de los proyectos reales del esqueleto |

**Antipatrones.** Pedir el plan sin stack; dejar que el plan agregue funcionalidad; leer sólo `plan.md` y no `research.md`; tomar el chequeo de la constitución como una revisión ajena; esconder en el plan un requisito que faltaba en la spec; agregar proyectos que el esqueleto no necesita.

**Puntos clave.**
- El plan es donde va el stack: si no se lo das, lo elige el agente.
- Investigar es la fase 0 del plan; sus decisiones quedan en `research.md`.
- El chequeo de la constitución lo escribe el mismo agente que diseñó, y sólo mira lo que la constitución dice.
- Lo que cambia el comportamiento vuelve a la spec.

#### 7. Anexo

La plantilla es un archivo de la guía: `Plantilla-Plan.md` trae `templates/plan-template.md` de Spec Kit `v1.4.9` copiada sin cambios, con la licencia MIT de GitHub al pie, la pregunta que completa cada sección, cómo quedó cada una en el plan del alta de tramo y los cuatro archivos que acompañan al plan. Lo esencial, para revisar un plan:

| Sección | Pregunta que la completa |
| --- | --- |
| `Summary` | ¿Qué pide la spec, en pocas líneas, y con qué enfoque se aborda? |
| `Technical Context` | ¿Con qué lenguaje, paquetes, base, pruebas y plataforma se construye? |
| `Constitution Check` | ¿Qué principio toca el diseño, y lo cumple? Antes de investigar y después de diseñar |
| `Project Structure` | ¿En qué proyectos y carpetas reales va cada pieza? |
| `Complexity Tracking` | Si se rompe un principio: ¿por qué hace falta, y qué alternativa se descartó? |
| `research.md` | ¿Qué decidió el agente, por qué, y qué descartó? |

**Lista de verificación.**
- [ ] La consigna dio el stack con versiones y las restricciones de entorno.
- [ ] `Technical Context` no deja `NEEDS CLARIFICATION`.
- [ ] Cada fila del chequeo de la constitución se comparó con el diseño.
- [ ] Cada decisión de `research.md` que agrega algo está aceptada o devuelta.
- [ ] Ningún comportamiento nuevo quedó en el plan sin pasar por la spec.
- [ ] `Project Structure` usa los proyectos reales.

**Fuentes.** Consultadas el 9/12/2026.
- Spec Kit (GitHub), etiqueta `v1.4.9`: https://github.com/github/spec-kit/tree/v1.4.9. En esta sección: `templates/plan-template.md` (EJ-N8.16; líneas 41 y 56), `templates/commands/plan.md` (líneas 68-72, 114-159 y 164) y `docs/reference/agentic-sdd.md` (línea 75).
- EJ-N8.8: `Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/SALIDA.md`, §1 y §2. La plantilla comentada: `Guias/05-Desarrollo-Con-SDD/Plantilla-Plan.md`.

<!-- etapa 6: TR5 §3 (fila U-N8.3) y §5 (Plantilla-Plan.md, parte 7); RN8 §2 (T-N8.3.1); ART §5.5, T-N8.3.1 (identificadora; B no aplica); PC:L232 (identidad de la plataforma); MR-2 (research es la fase 0 del plan) -->

<a id="t-n8-3-2"></a>
### T-N8.3.2 Tareas

Paso: SK-6 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.16 (Ext), EJ-N8.8 (ver [T-N8.3.1](#t-n8-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Cómo convierte `/speckit.tasks` el plan en una lista de tareas, cómo se lee su formato y cómo se revisa antes de implementar: el orden por capa, las tareas que pueden ir a la vez y, sobre todo, si están las pruebas.

**Qué se necesita.** El plan y sus archivos ([T-N8.3.1](#t-n8-3-1)), y la spec con las pruebas pedidas ([T-N8.2.2](#t-n8-2-2)).

Con el plan, el agente sabe qué piezas hay y dónde va cada una. Falta el orden: qué se hace primero, qué espera a qué, y qué demuestra que una parte está terminada. `tasks.md` es esa lista, y es lo que implement va a ejecutar al pie de la letra. Por eso se revisa antes: lo que no está en la lista no se construye, y una lista sin tareas de prueba da código sin pruebas.

#### 2. Definición

**¿En qué orden se construye, y qué criterio cierra cada paso?**

**Respuesta: el que fija la lista de tareas, `tasks.md`, que deriva `/speckit.tasks` (tareas) del plan: tareas numeradas, agrupadas en una fase por historia de la spec, cada fase con su prueba independiente y un punto de control al final.**

Resuelve que el trabajo tenga un orden que se pueda seguir y comprobar por partes. La referencia de Spec Kit describe las fases: «Setup, Foundational (blocking prerequisites), then one phase per user story in priority order, and a final Polish phase» (preparación; lo que bloquea a todas las historias; una fase por historia, en orden de prioridad; y un cierre con lo que toca a varias). Cada tarea lleva el formato `[ID] [P?] [Story] Description`: el número (`T024`), la marca `[P]` si puede ir a la vez que otras porque toca archivos distintos y no depende de ellas, la historia a la que sirve (`[US1]`) y qué hacer, con la ruta del archivo. Cada fase de historia trae su `Independent Test`: cómo se prueba esa historia sola. **Qué no es:**
- **El plan.** El plan dice qué piezas hay y dónde ([T-N8.3.1](#t-n8-3-1)); la lista dice en qué orden se hacen y con qué prueba se cierra cada historia.
- **Un tablero del equipo.** No asigna personas ni estima horas. Spec Kit trae, opcional, la extensión `github`, «bundled, opt-in extension», cuyo comando `speckit.github.taskstoissues` pasa las tareas a issues de GitHub. Trabajar así en equipo es de la guía 8, [T-N14.5.3](#t-n14-5-3).
- **Un orden por capa garantizado.** Dentro de cada historia, la plantilla ordena modelos, después servicios y después puntos de la API. El orden regla → API → pantalla es un principio de la constitución del caso ([T-N8.2.1](#t-n8-2-1)): el agente lo sigue si lo lee, y la persona lo revisa.

**¿Por qué una lista de tareas puede salir sin ninguna prueba, y qué lo evita?**

**Respuesta: porque las tareas de prueba son opcionales en Spec Kit: se generan sólo si la spec las pide o si se pide desarrollo guiado por pruebas (TDD) al correr el comando.**

Resuelve que las pruebas no dependan de la suerte. La plantilla y el comando de tareas sólo generan pruebas si la spec las pide o si se pide TDD ([T-N8.2.2](#t-n8-2-2)). Cuando se piden, cada historia trae primero sus pruebas, con una nota: «Write these tests FIRST, ensure they FAIL before implementation» (escribilas primero y verificá que fallen antes de implementar). En el caso las pidió la frase de E1, la spec las volvió requisitos (`FR-013` a `FR-016`) y la consigna de `/speckit.tasks` lo recordó. **Qué no es:**
- **Algo que la constitución asegura sola.** La constitución del caso pide pruebas unitarias y de integración, pero el comando nombra sólo la spec y el pedido de TDD. Si con la constitución sola aparecen tareas de prueba, el caso no lo probó: queda SIN VERIFICAR.
- **La matriz criterio → prueba.** Que cada criterio tenga una tarea de prueba no dice que la prueba lo cubra ni que pase. Eso se arma y se comprueba en la parte 2 ([T-N8.4.1](#t-n8-4-1)).

El artefacto que deja esta sección es `tasks.md`. La pregunta siguiente lo usa: antes de implementar, si la spec está completa y si la spec, el plan y las tareas dicen lo mismo ([T-N8.3.4](#t-n8-3-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La lista del alta y la consulta de tramos: tres historias (alta válida, rechazo, consulta), cada criterio con su tarea de prueba y la pantalla después de la API | C1: en B la lista la escribe la persona (abajo) |
| E2 | El bacheo tendría su propia lista, con sus historias. Sus tareas dependen de lo que E1 dejó construido (el tramo y su repositorio), y eso se anota como dependencia. No se derivó en esta guía | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B), las tareas por capa las escribe la persona a partir de la historia, y se aprenden en la guía 3, con EJ-N7.9 (AC, guía 3). En C las deriva el agente y la persona las revisa. La tabla B ↔ C de [T-N8.1.1](#t-n8-1-1) pone las dos lado a lado, como analogía.

#### 4. Ejemplos concretos

**EJ-N8.16 (Ext).** Demuestra el formato y las fases de la lista que pide Spec Kit. Dónde: `templates/tasks-template.md`, etiqueta `v1.4.9` (https://github.com/github/spec-kit/blob/v1.4.9/templates/tasks-template.md). La guía la trae copiada y comentada en `Plantilla-Tasks.md` (parte 7).

**EJ-N8.8** (ver [T-N8.3.1](#t-n8-3-1)). Esta sección usa su `tasks.md`. Precondiciones: el plan de EJ-N8.8 y la spec con `FR-013` a `FR-016`. Resultado esperado: una lista agrupada por historia, con una tarea de prueba por criterio, antes del código. Versiones y entorno: los de los ejemplos del capítulo ([T-N8.3.1](#t-n8-3-1), parte 4).

**SK-6, en el chat del agente** (la consigna entera):

```text
/speckit-tasks Sin interfaz interactiva: no puedo contestarte en vivo. La spec pide las pruebas: incluí las tareas de prueba de cada criterio de aceptación.
```

El agente dejó 82 tareas, 38 con `[P]`, y comprobó que todas siguieran el formato. Después de las decisiones sobre analyze ([T-N8.3.4](#t-n8-3-4)) quedaron 80, renumeradas. Así quedan las fases en `tasks.md` de EJ-N8.8:

| Fase | Tareas | Qué tiene |
| --- | --- | --- |
| 1 · Setup | T001-T004 | La herramienta de migraciones, los paquetes y el servicio de la base en `compose.yaml` |
| 2 · Foundational | T005-T023 | Los tipos del dominio, el contexto de datos con fecha y autor, los roles, OpenAPI y las bases de prueba |
| 3 · US1, alta válida (P1) | T024-T043 | Las pruebas de `CA-1.x` primero; después Domain, Application, Infrastructure y la API |
| 4 · US2, rechazo de un tramo inválido (P1) | T044-T066 | Las reglas de rechazo; la pantalla del alta, al final |
| 5 · US3, consulta (P2) | T067-T076 | La consulta por identificador y por ruta, y sus pantallas |
| 6 · Polish | T077-T080 | La prueba del contrato OpenAPI, la trazabilidad y recorrer `quickstart.md` desde cero |

Dos tareas, literales. Una de prueba de la historia 1, que nombra los criterios que cubre:

```markdown
- [ ] T028 [P] [US1] Escribir `AltaTests` `[Category("Integracion")]` en `tests/EJ-N1.11.Tramos.WebAPI.Tests/Tramos/AltaTests.cs`, con la ruta `RN9999` cargada en el `[SetUp]`: `CA_1_1_...` (201, `Location` `/tramos/{id}`, cuerpo `TramoRespuesta`, fila con esos datos y `ruta_codigo = RN9999`); `CA_1_2_...` (pedido con `fechaAlta` y `autor` falsos → `autor_alta` = `sub` del token y `fecha_alta` entre el antes y el después del pedido); `CA_1_3_...` (`"  rn99990040 "` → fila `RN99990040`); `CA_1_4_...` (token de consulta → 403, sin filas); `CA_1_5_...` (sin token → 401, sin filas)
```

Y la que separa la API de la pantalla, en la historia 2:

```markdown
- [ ] T061 [US2] Correr `dotnet test EJ-N1.11-Esqueleto.slnx --filter "Name~CA_1_|Name~CA_2_|FullyQualifiedName~ClaveForaneaDeRutaTests"` y dejar T028 y T051 en verde (201, 400 y 422 probados en la API) antes de construir la pantalla del alta (constitución IV)
```

Para comprobar que cada criterio tiene su tarea de prueba, contá los ids en la lista:

```text
$ grep '^- \[ \] T' specs/001-alta-tramo/tasks.md | grep -oE 'CA_[0-9]_[0-9]+' | sort -u | wc -l
24
```

Son los 24 criterios de la spec, de `CA-1.1` a `CA-3.6`.

**Lo que se ve.**
- **Las pruebas están porque se pidieron.** La línea `Tests` de la lista dice «PEDIDAS. La spec las exige (FR-013 a FR-016, SC-001)», y cada historia abre con sus pruebas.
- **El agente reordenó para que las pruebas fallen primero.** Lo dice en su informe: las clases del alta se crean en la historia 1 «sólo con el camino válido», y la historia 2 les agrega las reglas de rechazo: «Así cada prueba falla antes de que exista el código que la hace pasar». Al implementar no lo sostuvo del todo ([T-N8.3.3](#t-n8-3-3)).
- **El orden regla → API → pantalla falló en la primera versión.** La pantalla del alta estaba en la historia 1, antes de que la API respondiera y probara sus rechazos. No lo vio el agente de tasks: lo vio analyze, y la persona decidió moverla ([T-N8.3.4](#t-n8-3-4)). En la versión final, T062 a T066 esperan a T061.
- **`[P]` y los archivos compartidos.** El informe avisa que la historia 3 puede ir a la vez que la 2, pero que comparten archivos; analyze marcó después dos tareas `[P]` que dependían de otras.

#### 5. Preguntas guía

- Pedís las tareas de una funcionalidad cuya spec no menciona pruebas. ¿Qué vas a encontrar en `tasks.md`, y qué le agregás a la consigna para cambiarlo?
  *Pista:* el segundo bloque de la parte 2.
- Recibiste una lista con la pantalla del alta en la historia 1. ¿Qué principio rompe, y qué tarea tiene que esperar?
  *Pista:* el último «qué no es» del primer bloque, y la tarea T061 en la parte 4.
- ¿Cómo comprobás, sin leer las 80 tareas, que ningún criterio de la spec quedó sin su tarea de prueba?
  *Pista:* la orden con `grep` de la parte 4.
- Dos tareas marcadas `[P]` escriben el mismo archivo. ¿Qué pasa si las implementás a la vez, y cómo lo corregís en la lista?
  *Pista:* el formato en el primer bloque de la parte 2, y la lista de verificación de la parte 7.
- ¿Cuándo no aplica? Cuando la funcionalidad es tan chica que cabe en una o dos tareas obvias; ahí la lista no ordena nada, y el ciclo entero sobra ([T-N8.0.3](#t-n8-0-3)).
  *Pista:* [T-N8.0.3](#t-n8-0-3), si el cambio lleva spec.

#### 6. Criterios de calidad

Los dos primeros pares salen de EJ-N8.8; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| `/speckit.tasks` sobre una spec que no pide pruebas | La spec las pide, y la consigna lo recuerda: «incluí las tareas de prueba de cada criterio» |
| La pantalla del alta en la historia 1, antes de que la API pruebe sus rechazos | T062 a T066 esperan a T061, que corre las pruebas de la API |
| «Implementar el alta» | «Crear el objeto valor `CodigoDeTramo` en `src/…/CodigoDeTramo.cs`, con la normalización de `data-model.md`» |
| Una fase de pruebas al final de todo | Las pruebas de cada historia al principio de su fase, vistas fallar |
| `[P]` en tareas que tocan el mismo archivo | `[P]` sólo con archivos distintos; las demás, con su dependencia escrita |
| Las tareas de muestra de la plantilla, olvidadas en la lista | Ninguna tarea de muestra; rutas del proyecto real |

**Antipatrones.** Pedir las tareas sin haber pedido las pruebas; aceptar la lista sin contar los criterios; dejar las pantallas antes de la API; tareas sin ruta de archivo; confiar en `[P]` sin mirar los archivos; usar la lista como reparto de trabajo entre personas.

**Puntos clave.**
- `tasks.md` es lo que implement ejecuta: lo que no está, no se construye.
- Una fase por historia, cada una con su prueba independiente.
- Las tareas de prueba aparecen sólo si se piden.
- El orden regla → API → pantalla lo pone la constitución, y lo revisa la persona.

#### 7. Anexo

La plantilla es un archivo de la guía: `Plantilla-Tasks.md` trae `templates/tasks-template.md` de Spec Kit `v1.4.9` copiada sin cambios, con la licencia MIT de GitHub al pie, la pregunta que completa cada sección y cómo quedó cada una en la lista del alta de tramo. Lo esencial, para revisar una lista:

| Sección | Pregunta que la completa |
| --- | --- |
| `Tests` | ¿Se pidieron pruebas? |
| `[ID] [P?] [Story] Description` | ¿Qué número, puede ir a la vez, a qué historia sirve, qué archivo toca? |
| `Phase 1: Setup` y `Phase 2: Foundational` | ¿Qué hay que preparar, y qué bloquea a todas las historias? |
| `User Story n`, con `Independent Test` | ¿Qué entrega la historia sola, y cómo se prueba? |
| `Tests for User Story n` | ¿Qué prueba de cada criterio va primero, y tiene que fallar? |
| `Dependencies & Execution Order` | ¿Qué espera a qué? |

**Lista de verificación.**
- [ ] Si se pidieron pruebas, cada criterio de la spec aparece en una tarea de prueba.
- [ ] Una fase por historia, en orden de prioridad, con su prueba independiente.
- [ ] Dentro de cada historia, las pruebas antes del código.
- [ ] La pantalla espera a la tarea que prueba la API del mismo caso de uso.
- [ ] Cada tarea tiene ruta de archivo; ninguna es de muestra.
- [ ] Las tareas `[P]` tocan archivos distintos.

**Fuentes.** Las de [T-N8.3.1](#t-n8-3-1), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `templates/tasks-template.md` (EJ-N8.16; líneas 12, 16 y 85), `templates/commands/tasks.md` (línea 148), `docs/reference/agentic-sdd.md` (línea 107) y `extensions/github/README.md` (línea 3). EJ-N8.8: `Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/SALIDA.md`, §4. La plantilla comentada: `Guias/05-Desarrollo-Con-SDD/Plantilla-Tasks.md`.

<!-- etapa 6: TR5 §3 (fila U-N8.3; ajuste de T-N8.3.2, I3-F1) y §5 (Plantilla-Tasks.md); RN8 §2 (T-N8.3.2; «las pruebas no salen solas», REF 1); ART §5.5, T-N8.3.2 (identificadora); TR5 §9.1.2 (la constitución y las pruebas) -->

<a id="t-n8-3-4"></a>
### T-N8.3.4 Checklist y analyze

Paso: SK-5 y SK-7 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.8 (ver [T-N8.3.1](#t-n8-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Dos revisiones que Spec Kit ofrece antes de implementar, para qué sirve cada una, qué dejan y qué hace la persona con lo que encuentran: contestar una lista de preguntas sobre los requisitos, y decidir sobre los hallazgos de un análisis de consistencia.

**Qué se necesita.** La spec y el plan ([T-N8.3.1](#t-n8-3-1)) para la lista de control; la spec, el plan y las tareas ([T-N8.3.2](#t-n8-3-2)) para el análisis.

Las dos son opcionales y ninguna toca el código. La lista de control pregunta si los requisitos están bien escritos; el análisis lee la spec, el plan, las tareas y la constitución, y avisa dónde no dicen lo mismo. Corrigen barato, mientras todo es texto. No deciden nada: dejan preguntas y hallazgos, y la persona decide qué se corrige y dónde.

#### 2. Definición

**Antes de implementar, ¿la spec está completa y los tres artefactos dicen lo mismo?**

**Respuesta: lo dicen dos revisiones opcionales de Spec Kit: la lista de control de los requisitos, `/speckit.checklist` (revisar los requisitos), y el análisis de consistencia, `/speckit.analyze` (analizar).**

Resuelve que los huecos y las contradicciones aparezcan antes del código. La referencia de Spec Kit las presenta junto con clarify: «The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity» (son compuertas de calidad que se suman cuando hay ambigüedad que importa). Checklist corre entre el plan y las tareas (SK-5); analyze, después de las tareas (SK-7). **Qué no es:**
- **Una revisión del código.** Las dos leen documentos. Contrastar el código con la spec es converge, después de implementar ([T-N8.4.4](#t-n8-4-4)).
- **Clarify.** Clarify le pregunta al autor lo que la spec no decidió y escribe la respuesta en la spec ([T-N8.2.3](#t-n8-2-3)). Estas dos revisan y avisan: no le piden la decisión al autor ni escriben en la spec.

Tampoco son gratis: cada una deja más texto para leer. Una analista que probó Spec Kit lo dijo así: «spec-kit created a LOT of markdown files for me to review» (Spec Kit me dejó MUCHOS archivos markdown para revisar; B. Böckeler, 15/10/2025). Por eso son opcionales: se suman cuando la ambigüedad importa.

**¿Cómo se prueba que los requisitos están bien escritos, sin haber escrito código?**

**Respuesta: con una lista de control de los requisitos, un archivo de preguntas sobre la spec que genera `/speckit.checklist` y que contesta y marca la persona.**

Resuelve que la spec se revise con preguntas concretas y no con una lectura general. La referencia la describe como «unit tests for your requirements» (pruebas unitarias de los requisitos), y el comando usa la imagen entera: «If your spec is code written in English, the checklist is its unit test suite» (si la spec fuera código escrito en inglés, la lista de control sería su conjunto de pruebas unitarias). Cada ítem es una pregunta sobre la spec, con una marca de lo que busca (`[Gap]`, un hueco; `[Ambiguity]`, una ambigüedad; `[Conflict]`, una contradicción) y la sección que revisa. El comando deja el archivo en `checklists/`, con un nombre según el foco: en EJ-N8.8 el agente eligió `api.md`. **Qué no es:**
- **`checklists/requirements.md`.** Ésa la crea specify y la reevalúa clarify, y revisa la forma de la spec ([T-N8.2.2](#t-n8-2-2)). La de checklist se pide aparte, con un foco, y la marca un revisor.
- **Una prueba del sistema.** El comando lo aclara: «NOT checking if code/implementation matches the spec» (no comprueba si el código cumple la spec). «¿Devuelve 400?» no va; «¿dice la spec qué devuelve?», sí.
- **Una aprobación automática.** `[x]` lo pone quien revisa. Implement cuenta las marcas y, si hay ítems sin marcar, pregunta antes de seguir ([T-N8.3.3](#t-n8-3-3)).

**¿Cómo se sabe, antes del código, si la spec, el plan y las tareas se contradicen o dejan un requisito sin tarea?**

**Respuesta: con el informe de `/speckit.analyze`: lee los tres artefactos y la constitución, y devuelve hallazgos con severidad y la cobertura de cada requisito por las tareas, sin cambiar ningún archivo.**

Resuelve que las contradicciones entre artefactos aparezcan juntas y ordenadas por gravedad. El comando es de sólo lectura, «STRICTLY READ-ONLY: Do not modify any files», y trata la constitución como no negociable: un choque con ella es siempre CRÍTICO. Busca duplicaciones, ambigüedades, lo que quedó sin especificar, huecos de cobertura e inconsistencias, y deja una tabla de requisito → tareas. Con el informe, la referencia indica volver al paso que es dueño de cada problema: «return to the earlier step that owns them and fix them at the source» (specify o clarify para un requisito, plan para el diseño, tasks para la lista), y correr analyze otra vez «until it comes back clean» (hasta que vuelva limpio). **Qué no es:**
- **Un corrector.** No edita: propone, y la persona aprueba qué se cambia.
- **Una compuerta que se cierra sola.** Cada corrida lee todo de nuevo y no sigue a la anterior. En EJ-N8.8, la segunda corrida no volvió limpia: encontró hallazgos nuevos.
- **La matriz criterio → prueba.** Analyze cruza requisito con tarea; no sabe si la prueba existe ni si pasa. La matriz de la parte 2 parte de esa idea y la lleva a las pruebas corridas ([T-N8.4.1](#t-n8-4-1)).

El artefacto que deja esta sección es la lista de control contestada y las decisiones sobre el informe, aplicadas primero en la spec. La pregunta siguiente los usa: cómo se ejecutan las tareas sin que el agente decida lo que la spec no dice ([T-N8.3.3](#t-n8-3-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las preguntas sobre los códigos de respuesta, los rechazos y los permisos del alta, y los hallazgos que cambiaron la spec, el plan y las tareas antes de implementar | C1: en B no hay estos pasos (abajo) |
| E2 | Antes de implementar el bacheo, el mismo análisis compara sus artefactos con la constitución, que es la misma de E1. No se corrió en esta guía | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B), los huecos de la historia aparecen en el refinamiento, cuando el equipo la discute; no hay un comando que compare documentos. Este tema no tiene versión B, y la tabla B ↔ C de [T-N8.1.1](#t-n8-1-1) trae el refinamiento sólo como analogía de clarify.

#### 4. Ejemplos concretos

**EJ-N8.8** (ver [T-N8.3.1](#t-n8-3-1)). Esta sección usa la lista de control (`specs/001-alta-tramo/checklists/api.md`), los dos informes de analyze (`analyze-1.md` y `analyze-2.md`, en la raíz de la carpeta) y las decisiones de la persona (`decisiones-sobre-analyze.md`). Precondiciones: el plan, para checklist; el plan y las tareas, para analyze. Resultado esperado: una lista de preguntas sin marcar, y dos informes que no cambian archivos. Versiones y entorno: los de los ejemplos del capítulo ([T-N8.3.1](#t-n8-3-1), parte 4).

**SK-5, en el chat del agente** (la consigna entera):

```text
/speckit-checklist Sin interfaz interactiva: no puedo contestarte en vivo. Quiero una lista de control de los requisitos del alta y de la consulta de tramos, con foco en la API: los códigos de respuesta, los motivos de rechazo, los permisos y las pruebas que pide la spec. Es para mí, como autor, antes de pasar a las tareas. Profundidad estándar. Si necesitás elegir algo más, elegí lo más simple y decilo en el informe.
```

Dejó `checklists/api.md`, con 35 preguntas, todas sin marcar. Dos de ellas, literales:

```markdown
- [ ] CHK017 - ¿Define la spec el orden entre la verificación de identidad y permisos (401/403) y la validación del pedido (400/422)? Por ejemplo, un usuario de consulta que manda un pedido mal formado: ¿403 o 400? [Gap, Spec §FR-008, §FR-017]
- [ ] CHK027 - Los criterios CA-2.1 a CA-2.7 fijan un código HTTP (400 o 422) pero están marcados sólo [U], y la prueba unitaria no ve la API. ¿Qué criterio y qué clase de prueba exigen que la API devuelva ese código para cada motivo, más allá de CA-2.12? [Consistency, Coverage, Spec §CA-2.1–§CA-2.7, §FR-013, §FR-014]
```

**SK-7, primera corrida** (la consigna entera; la segunda corrida usó la misma):

```text
/speckit-analyze Sin interfaz interactiva: no puedo contestarte en vivo. Analizá la spec, el plan y las tareas, y dejá el informe completo en tu respuesta. No edites ningún archivo.
```

El informe trajo 23 hallazgos: 1 crítico, 3 altos, 9 medios y 10 bajos. El crítico, en el resumen del propio informe (literal; la fila entera, en `analyze-1.md`):

```markdown
| C1 | Constitución (I) | **CRÍTICO** | constitution.md:L28-34; plan.md:L90; research.md:L293; tasks.md T079 | El principio I prohíbe todo componente privativo, «ni siquiera como dependencia… de desarrollo», y nombra explícitamente los «servicios». GitHub Actions es un servicio privativo. […]
```

**Las decisiones, de la persona.** Después de leer el informe, y antes de implementar, la persona escribió sus decisiones en un archivo, y se las pasó al agente para que las aplicara a los artefactos, primero en la spec. La consigna, en una sesión nueva del agente, con el archivo pegado abajo, entre dos líneas `---` (literal, de `SALIDA.md`, §6):

```text
Sin interfaz interactiva: no puedo contestarte en vivo. Leí el informe de /speckit-analyze que está en tu sesión anterior; no lo tenés, así que guiate por los identificadores y por los archivos. Aplicá las decisiones de abajo, entre las líneas «---», a specs/001-alta-tramo/ (spec.md, plan.md, research.md, data-model.md, contracts/, quickstart.md y tasks.md), en ese orden: primero la spec. No toques la constitución ni el código, y no hagas commit. Al final, listá qué cambiaste en cada archivo.
```

«No lo tenés»: la consigna no le pasó el informe. El archivo de las decisiones va entero, porque es lo que escribe el lector:

```markdown
# Decisiones del practicante sobre el informe de analyze (ILUSTRATIVO)

Escritas después de leer el informe de `/speckit-analyze` y antes de implementar. Si un cambio toca un requisito, primero cambia la spec, y después el plan y las tareas.

1. **C1 (CI en GitHub Actions frente al principio I).** La integración continua queda fuera de esta funcionalidad: se quitan la tarea de CI y lo que el plan dice de ella. Una prueba roja bloquea la integración por la revisión de la definición de terminado («un cambio que no cumple alguna no se integra»), y `dotnet test` sale con error. Ajustá FR-016 para que diga eso.
2. **C2 (pantalla antes de la API completa).** La pantalla del alta se construye al final de la historia 2, después de que el alta responda y pruebe 400 y 422.
3. **I1 e I2.** Aplicá las dos recomendaciones del informe: las fijaciones de integración en un espacio de nombres hijo, y la migración al arrancar sólo desde las variables de `compose.yaml`.
4. **U2 (tope de las progresivas).** El diccionario del caso fija las progresivas en decimal 9,3: el máximo es 999999,999 km. Un valor mayor es una regla del alta que no se cumple (422). Va a la spec (FR-006 y un caso en la historia 2) y a la columna del modelo de datos.
5. **I3.** El usuario del token de desarrollo, de 200 caracteres como máximo.
6. **I4, I5 e I7.** Corregilos como dice el informe.
7. **Lo demás** (U1, A1, U3, C3, U4, U5, U6, I6, T1, D1, A2, U7, C4, F1) queda como está en esta vuelta.
```

El agente aplicó las decisiones 1 a 5 en siete archivos, empezando por la spec: `FR-016` y `FR-006` cambiaron, y entró un criterio nuevo, `CA-2.13`. **La 6 no la aplicó:** «tu nota pide corregirlos "como dice el informe" y yo no tengo el informe». El informe estaba en otra sesión, la consigna no lo pasó, y las decisiones lo nombraban sólo por sus identificadores. Su informe entero, archivo por archivo, está en `SALIDA.md`, §6.

**SK-7, segunda corrida.** Con la misma consigna, 24 hallazgos: 1 crítico, 3 altos, 8 medios y 12 bajos. Los cuatro más graves no estaban así en la primera: tres son nuevos (los `GET` pueden responder 403 y el contrato no lo declara; ninguna prueba ejercita la restricción de fecha y autor obligatorios en la base; las pruebas corren con el SDK instalado fuera de un contenedor), y el cuarto es uno que la persona había dejado como estaba (C3, el registro de avance de la definición de terminado), que subió de medio a alto. La persona decidió implementar con esos cuatro abiertos, y lo dejó registrado. Lo que espera es que, si el código no los cumple, converge los devuelva como tareas. No los devolvió: el resultado está en [T-N8.4.4](#t-n8-4-4), en «Lo que converge no devolvió».

**Lo que se ve.**
- **Checklist encontró huecos de la spec que el plan había tapado.** CHK005 (qué responde una ruta que no existe) y CHK017 (403 o 400) son decisiones de comportamiento que el plan tomó o que nadie tomó.
- **Nadie marcó la lista.** Quedó 0 de 35. Implement la contó; el comando pide frenar y preguntar, y como no había interfaz, siguió y lo dijo ([T-N8.3.3](#t-n8-3-3)).
- **Analyze encontró lo que el chequeo de la constitución del plan dio por bueno** (C1), y la pantalla fuera de orden que tasks no vio (C2).
- **Las decisiones necesitan el informe al lado.** Nombrar un hallazgo por su id no alcanza si quien aplica no lo tiene.
- **Analyze no se agota.** Dos corridas, dos listas distintas. Correrlo «hasta que vuelva limpio» puede no terminar; la persona decide cuándo alcanza, y deja escrito lo que queda abierto.

#### 5. Preguntas guía

- Escribís un ítem de la lista de control: «¿El alta devuelve 201?». ¿Qué está mal, y cómo lo reescribís para que pregunte por la spec?
  *Pista:* el segundo «qué no es» del segundo bloque de la parte 2, y CHK017 en la parte 4.
- El informe de analyze trae un hallazgo crítico que choca con la constitución. ¿Qué opciones tenés, y en qué archivo se corrige cada una?
  *Pista:* el tercer bloque de la parte 2 («volver al paso que es dueño») y la fila C1 en la parte 4.
- Le pasás al agente tus decisiones sobre el informe. ¿Qué tiene que tener a la vista para poder aplicarlas?
  *Pista:* la decisión 6 y lo que contestó el agente, en la parte 4.
- La segunda corrida de analyze trae hallazgos nuevos. ¿Implementás o corrés otra vez? ¿Qué dejás escrito?
  *Pista:* la segunda corrida en la parte 4, y el último punto de «Lo que se ve».
- ¿Cuándo no aplica? Cuando la spec es corta y sin ambigüedad que importe: las dos revisiones son compuertas que se suman «for anything with meaningful ambiguity». En un cambio chico, además, el ciclo entero sobra ([T-N8.0.3](#t-n8-0-3)).
  *Pista:* la cita del primer bloque de la parte 2.

#### 6. Criterios de calidad

Los tres primeros pares salen de EJ-N8.8; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| La consigna «no lo tenés, así que guiate por los identificadores», con decisiones que dicen «I4, I5 e I7: como dice el informe» | La consigna pasa el informe junto con las decisiones (`analyze-1.md` y la orden de leerlo antes de aplicar), o cada decisión copia lo que dice su hallazgo |
| La lista de control generada y nunca contestada (0 de 35) | Cada pregunta contestada: o se marca, o el hueco vuelve a clarify o a specify |
| Un hallazgo crítico resuelto en el plan, sin tocar la spec | La spec primero (`FR-016`), después el plan y las tareas |
| «Verificar que el alta devuelve 201» como ítem de la lista | «¿Dice la spec qué devuelve el 201?» |
| El informe de analyze editado a mano para que dé limpio | Cada hallazgo decidido: corregido en su fuente, o dejado con su motivo |
| Implementar con hallazgos abiertos sin decirlo | Los abiertos, escritos, para volver a mirarlos después de implementar ([T-N8.4.4](#t-n8-4-4)) |

**Antipatrones.** Tomar checklist como una prueba del sistema; marcar la lista sin leerla para que implement no pregunte; aplicar los hallazgos en las tareas y dejar la spec como estaba; correr analyze sin fin esperando que vuelva vacío; pasarle al agente decisiones que dependen de un informe que no tiene.

**Puntos clave.**
- Checklist revisa cómo están escritos los requisitos; analyze, si los tres artefactos dicen lo mismo.
- Ninguna de las dos mira el código, y ninguna decide: la persona contesta y elige.
- Lo que encuentran se corrige en el paso dueño, primero la spec.
- Analyze no se agota; lo que queda abierto se escribe.

#### 7. Anexo

Las dos salidas no tienen plantilla propia en la guía: son archivos de EJ-N8.8. Así se leen:

| Salida | Campo | Pregunta que lo completa |
| --- | --- | --- |
| Lista de control (`checklists/<foco>.md`) | `CHK###` | ¿Qué pregunta sobre la spec revisa este ítem? |
| | Marca (`[Gap]`, `[Ambiguity]`, `[Conflict]`, `[Consistency]`, `[Coverage]`) | ¿Qué clase de problema busca? |
| | `Spec §…` | ¿Qué sección de la spec revisa? |
| | `[ ]` / `[x]` | ¿El revisor lo dio por cumplido? Lo marca la persona, no el agente |
| Informe de analyze | `ID` y `Categoría` | ¿Qué clase de hallazgo es: duplicación, ambigüedad, falta de especificación, constitución, cobertura, inconsistencia? |
| | `Severidad` | ¿Qué tan grave es? Un choque con la constitución es siempre crítico |
| | `Ubicación` | ¿En qué archivo y línea está? |
| | `Recomendación` | ¿Qué propone el agente? La persona decide |
| | Cobertura (requisito → tareas) | ¿Cada requisito tiene al menos una tarea? |
| Decisiones de la persona | Una línea por hallazgo | ¿Se corrige, dónde (spec primero), o queda como está y por qué? |

**Lista de verificación.**
- [ ] La lista de control tiene un foco, y cada ítem pregunta por la spec, no por el código.
- [ ] Cada ítem de la lista está contestado: marcado, o devuelto a clarify o a specify.
- [ ] El informe de analyze se leyó entero, empezando por los críticos.
- [ ] Cada hallazgo tiene una decisión escrita.
- [ ] Las correcciones empiezan por la spec.
- [ ] Quien aplica las decisiones tiene el informe.
- [ ] Lo que queda abierto antes de implementar está escrito.

**Fuentes.** Las de [T-N8.3.1](#t-n8-3-1), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `docs/reference/agentic-sdd.md` (líneas 5, 55, 89, 115 y 121), `templates/commands/checklist.md` (líneas 9-28) y `templates/commands/analyze.md` (líneas 58, 60 y 123-171). B. Böckeler, «Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl», 15/10/2025: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html. EJ-N8.8: `Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/SALIDA.md`, §3 y §5 a §8.

<!-- etapa 6: TR5 §3 (fila U-N8.3), §5 (sin archivo propio) y §9.3, cruce 11; RN8 §2 (T-N8.3.4, identificadora nueva; REF 12); BB = I1-F03 (costo); TR5 §9.2, PP-2 (G4 de T-N8.3.4) -->

<a id="t-n8-3-3"></a>
### T-N8.3.3 Implementar con un agente

Paso: SK-8 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.9 (AC: implement; converge, la matriz y el cambio de E2, en la misma carpeta, son de [U-N8.4](#u-n8-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** Cómo ejecuta el agente la lista de tareas con `/speckit.implement`, qué controles trae el comando y cuáles hay que poner, y qué se lee en el informe final antes de dar el paso por terminado.

**Qué se necesita.** La lista de tareas revisada ([T-N8.3.2](#t-n8-3-2)) y las decisiones sobre analyze aplicadas ([T-N8.3.4](#t-n8-3-4)); el SDK de .NET y una base de pruebas levantada, como dice `quickstart.md`.

Hasta acá todo fue texto. Implement es el paso en que el agente escribe el código, corre las pruebas y marca las tareas. El agente no decide qué construir: lo dice `tasks.md`. Pero en el camino aparecen cosas que la lista no previó, como un nombre que no compila o una tarea que el entorno no deja hacer, y ahí el agente decide. La persona no mira cada línea: mira lo que el comando no controla y lee el informe, que tiene que decir qué se desvió del plan y qué quedó sin hacer.

#### 2. Definición

**¿Cómo se ejecuta una tarea sin que el agente decida lo que la spec no dice?**

**Respuesta: con `/speckit.implement` (implementar), que ejecuta `tasks.md` fase por fase, respetando las dependencias, con las pruebas antes del código, y marca cada tarea hecha; lo que la spec no dice se resuelve antes, en clarify, el plan o analyze, no durante.**

Resuelve que el código salga de la lista y no de la iniciativa del agente. El comando lo pide así: «Phase-by-phase execution: Complete each phase before moving to the next», «Respect dependencies», «Follow TDD approach: Execute test tasks before their corresponding implementation tasks» y «For completed tasks, make sure to mark the task off as [X] in the tasks file» (fase por fase; respetar las dependencias; las pruebas antes que su código; marcar cada tarea hecha). Si una tarea que no es `[P]` falla, se detiene. Con una funcionalidad grande, la referencia aconseja ir por partes: «work in stages to avoid overwhelming the agent's context — scope each run with an argument, validate the result, then continue» (trabajá por etapas: acotá cada corrida con un argumento, validá el resultado y seguí). **Qué no es:**
- **Delegar la decisión.** Cuando el agente se aparta de la lista o del plan, lo tiene que decir y dejarlo escrito. En EJ-N8.9 cambió los espacios de nombres que fijaba el plan, porque no compilaban, y pasó el panel a interactividad global: fijó el modo interactivo una sola vez, para todo el panel, y no página por página, para que el token del ingreso no se perdiera al cambiar de página. El modo interactivo del panel (Interactive Server) se ve en [U-N4.1](#u-n4-1)<!-- etapa 6 --> (guía 1). Las dos cosas están en su informe y la primera, también en `plan.md`. Revisarlas es tarea de la persona.
- **Un modo que no escribe.** En la documentación de Spec Kit `v1.4.9` que se leyó (`templates/commands/implement.md` y `docs/reference/agentic-sdd.md`, buscando «dry run», «read-only», «preview» y «without writing»), implement no tiene una forma de mostrar el código sin escribirlo: en lo que toca a implement, «read-only» aparece sólo para las marcas de las listas de control (en `agentic-sdd.md` describe también a analyze, [T-N8.3.4](#t-n8-3-4)). Lo que sí trae es la corrida por etapas, acotada con un argumento.
- **Converge.** Implement no contrasta al final el código con la spec. Eso es converge, el paso que abre la parte 2 ([T-N8.4.4](#t-n8-4-4)).
- **Para todo cambio.** Para lo chico, el ciclo sobra. Un equipo que usó flujos de specs durante tres meses lo resumió así: «For most small, local changes, a conversation or short plan is enough» (para la mayoría de los cambios chicos y locales alcanza con una conversación o un plan corto; Asana, 16/9/2026).

**¿Qué mira la persona mientras el agente implementa, y qué al terminar?**

**Respuesta: lo que el comando no controla solo: antes, las listas de control sin marcar; durante, que cada prueba se vea fallar antes de su código; y al terminar, el informe: las tareas sin marcar, los desvíos del plan y lo que no se pudo probar.**

Resuelve que «terminó» quiera decir algo. El `README.md` de Spec Kit pide correr cada comando «one at a time, reviewing each result before continuing» (de a uno, revisando cada resultado antes de seguir). El comando trae una compuerta propia: antes de empezar cuenta las marcas de las listas de control y, si hay ítems sin marcar, pregunta si seguir. Las pruebas que fallan primero son el control que más se pierde: el agente puede escribir la prueba y el código juntos, y la prueba nace en verde. Por eso la guía 2 pide ver fallar toda prueba generada con IA antes de aceptarla ([T-N5.8.2](#t-n5-8-2)<!-- etapa 6 -->). **Qué no es:**
- **Leer el diff entero.** Ochenta tareas dejan miles de líneas. La revisión de la persona recorre los criterios, no el diff, y es tema de [T-N8.4.3](#t-n8-4-3).
- **Contar las pruebas en verde.** «102 de 102» dice que las pruebas pasan, no que cubran cada criterio ni que hayan fallado antes. Eso lo dice la matriz criterio → prueba ([T-N8.4.1](#t-n8-4-1)).

El artefacto que deja esta sección es el código, con `tasks.md` marcado y el informe del agente. La pregunta siguiente lo usa, en la parte 2: quién dice que el ciclo terminó, y contra qué lo mide ([T-N8.4.4](#t-n8-4-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El código del alta y la consulta de tramos en las capas del esqueleto, con 102 pruebas: unitarias en Domain y Application, de integración contra PostGIS en Infrastructure y en la API | C1: en B el código lo escribe el practicante (abajo) |
| E2 | Implement del bacheo correría sobre el código que deja E1, con su propia lista. No se corrió en esta guía | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B), el código lo escribe el practicante, tarea por tarea<!-- etapa 6: ART:L247, fila «Construcción» -->. En C lo escribe el agente, y la persona revisa. En las dos líneas valen las ramas cortas del Plan de Trabajo, que pide integrar seguido<!-- etapa 6: PA:L280, rama ≤ 8 h y ≤ 7 días -->: una corrida de implement de ochenta tareas deja un cambio grande de una vez. Acotar cada corrida a una fase o a una historia, como aconseja la referencia, deja cambios que se pueden revisar e integrar por partes (criterio de esta guía). Git y las ramas se ven en [U-N6.1](#u-n6-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N8.9 (AC: implement; converge, la matriz y el cambio de E2, en la misma carpeta, son de [U-N8.4](#u-n8-4)).** Demuestra `/speckit.implement` sobre las 80 tareas de EJ-N8.8: el agente escribe el dominio, el caso de uso, la persistencia con su migración, la API, el panel y las pruebas, y corre `dotnet build` y `dotnet test` mientras avanza. Precondiciones: el repositorio de EJ-N8.8; el SDK de .NET 10 y una base PostGIS levantada. Resultado esperado: el código, las pruebas en verde y `tasks.md` marcado. Dónde: `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/`; la consigna, el informe y una corrida de comprobación, en `SALIDA.md`; la sesión, en `sesiones/SK-8-implement.txt`. Versiones y entorno: los de los ejemplos del capítulo ([T-N8.3.1](#t-n8-3-1), parte 4).

**Antes de implementar, en la terminal**, la base de pruebas, como dice `quickstart.md`:

```bash
docker compose up -d db
export TRAMOS_PRUEBAS_DB="Host=localhost;Port=5432;Database=tramos_pruebas;Username=tramos;Password=tramos"
```

Los valores de la base son de desarrollo e ILUSTRATIVOS. En la corrida del ejemplo la base fue un contenedor de la misma imagen, `postgis/postgis:18-3.7`, levantado aparte, y cada `dotnet` del agente corrió en un contenedor del SDK.

**SK-8, en el chat del agente** (la consigna entera):

```text
/speckit-implement Sin interfaz interactiva: no puedo contestarte en vivo. La base de pruebas ya está levantada, y `TRAMOS_PRUEBAS_DB` ya está definida en el entorno donde corre `dotnet`: no levantes contenedores ni corras `docker`. Compilá y corré las pruebas con `dotnet`, desde la raíz del repositorio. Si una tarea no se puede hacer en este entorno (por ejemplo, levantar el sistema con `docker compose` o configurar el repositorio remoto), no la marques como hecha: dejala pendiente y decilo en el informe final. No hagas commit.
```

La consigna le prohíbe correr `docker` por el entorno de esta corrida; con Docker a mano, el lector puede dejar que el agente levante el sistema y haga las dos tareas que acá quedaron pendientes.

**Lo que pasó dentro de la sesión.** El agente corrió `dotnet build` cuatro veces (tres sobre la solución y una sobre el panel), y entre una y otra corrió las pruebas y creó la migración inicial. El primer `build` falló:

```text
error CS0234: The type or namespace name 'Application' does not exist in the namespace 'Tramos.Application.Tramos'
```

Estaba en `tests/EJ-N1.11.Tramos.Application.Tests/ReferenciasDeApplicationTests.cs`, una prueba del esqueleto. El plan ponía las clases nuevas en un espacio `Tramos.<Capa>.Tramos`, y ese nombre tapaba a `Tramos` en las pruebas que ya existían. El agente movió las clases al espacio de su capa, lo anotó en `plan.md`, y el segundo `build` compiló.

Ninguna corrida de pruebas tuvo una prueba en rojo, salvo la provocada: crecieron de 11 a 102, siempre en verde. El agente lo dice en su informe:

```markdown
- **Orden de prueba primero:** en US2 escribí las reglas de `CodigoDeTramo` y `Tramo` junto con las de US1, porque están en los mismos archivos. Esas pruebas no se vieron fallar antes de que existiera el código.
```

**La falla provocada.** La spec pide que una prueba que falla bloquee la integración (`FR-016`). El agente corrió las pruebas con la variable de la base vacía, y filtró la salida con `grep`, `sort` y `uniq -c`. Ésta es su orden, sin el filtro del entorno de esta corrida, y la salida, sin dos líneas de ese entorno (como está en `SALIDA.md`, §2):

```text
$ dotnet test EJ-N1.11-Esqueleto.slnx -e TRAMOS_PRUEBAS_DB= 2>&1 | grep -E "Passed!|Failed!|TRAMOS_PRUEBAS_DB" | sort | uniq -c
     36    OneTimeSetUp: Falta la variable de entorno TRAMOS_PRUEBAS_DB con la cadena de conexión a la base PostGIS de pruebas.
      1 Failed!  - Failed:     9, Passed:     1, Skipped:     0, Total:    10, Duration: 86 ms - Tramos.Infrastructure.Tests.dll (net10.0)
      1 Failed!  - Failed:    27, Passed:    12, Skipped:     0, Total:    39, Duration: 612 ms - Tramos.WebAPI.Tests.dll (net10.0)
      2 Falta la variable de entorno TRAMOS_PRUEBAS_DB con la cadena de conexión a la base PostGIS de pruebas.
      1 Passed!  - Failed:     0, Passed:    26, Skipped:     0, Total:    26, Duration: 18 ms - Tramos.Domain.Tests.dll (net10.0)
      1 Passed!  - Failed:     0, Passed:    27, Skipped:     0, Total:    27, Duration: 88 ms - Tramos.Application.Tests.dll (net10.0)
```

Las 36 de integración fallan con un mensaje que nombra la variable; las 66 que no tocan la base siguen en verde, y la corrida termina con error.

**La comprobación, aparte del agente.** Con la base levantada y sin tocar nada, la misma orden que corre el lector:

```bash
dotnet test EJ-N1.11-Esqueleto.slnx
```

Las cuatro líneas de resumen (la salida entera, en `SALIDA.md`, §3):

```text
Passed!  - Failed:     0, Passed:    26, Skipped:     0, Total:    26, Duration: 90 ms - Tramos.Domain.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    39, Skipped:     0, Total:    39, Duration: 4 s - Tramos.WebAPI.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    10, Skipped:     0, Total:    10, Duration: 718 ms - Tramos.Infrastructure.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    27, Skipped:     0, Total:    27, Duration: 33 ms - Tramos.Application.Tests.dll (net10.0)
```

Al terminar, `docker compose down -v` baja la base y borra su volumen.

**Lo que dejó sin hacer, en `tasks.md`.** El agente marcó 78 de 80 tareas. Las dos que quedan, literales:

```markdown
- [ ] T066 [US2] Sumar el servicio `panel` a `compose.yaml` (puerto 8081, `Api__UrlBase=http://api:8080`) y comprobar `docker compose up -d --build` con un alta aceptada y una rechazada desde el panel
- [ ] T080 Validar `specs/001-alta-tramo/quickstart.md` de punta a punta: `docker compose down -v && docker compose up -d --build`, escenarios 1 a 12 por API y pasos 1 a 5 del panel; corregir el quickstart si algo difiere
```

Su informe agrega lo que marcó sin probar: los `Dockerfile` de la API y del panel están escritos y no se construyeron, y el panel no se abrió en un navegador.

**Lo que se ve.**
- **El informe dice lo que importa.** Tareas hechas y pendientes, pruebas por proyecto, desvíos del plan, decisiones propias (el panel con interactividad global, cuatro pruebas que agregó) y lo que no pudo probar. Es lo primero que se lee.
- **Las listas de control no frenaron nada.** Estaban en 13 de 16 y 0 de 35. El comando pide frenar y preguntar; sin interfaz, el agente siguió y lo dijo.
- **El verde no prueba el orden.** 102 pruebas pasan, y casi ninguna se vio fallar antes de su código. Si eso importa, se pide en la consigna o se corre por etapas, con una prueba en rojo como condición para seguir.
- **El plan se corrigió en el camino, y quedó escrito.** El error CS0234 lo mostró una prueba del esqueleto, que estaba ahí para eso.

#### 5. Preguntas guía

- Vas a implementar una funcionalidad de cuatro historias. ¿Corrés `/speckit.implement` una vez o varias, y qué le escribís en cada corrida?
  *Pista:* la cita de la referencia sobre las etapas, en el primer bloque de la parte 2.
- El agente terminó y dice «102 de 102 en verde». ¿Qué mirás del informe antes de aceptar?
  *Pista:* el segundo bloque de la parte 2, y «Lo que dejó sin hacer» en la parte 4.
- ¿Cómo comprobás que una prueba que escribió el agente sirve para algo, si nació en verde?
  *Pista:* la falla provocada de la parte 4, y [T-N5.8.2](#t-n5-8-2)<!-- etapa 6 -->.
- El agente cambió los espacios de nombres que fijaba el plan. ¿Lo aceptás? ¿Dónde tiene que quedar escrito?
  *Pista:* el primer «qué no es» del primer bloque, y el error CS0234 en la parte 4.
- ¿Cuándo no aplica? En un cambio chico y local, donde una conversación con el agente o un plan corto alcanzan ([T-N8.0.3](#t-n8-0-3)); y cuando las tareas no están revisadas: implement ejecuta lo que dice la lista, con sus errores.
  *Pista:* la cita de Asana en el primer bloque de la parte 2.

#### 6. Criterios de calidad

Los cuatro primeros pares salen de EJ-N8.9; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| Marcar como hechas las tareas que el entorno no dejó hacer | T066 y T080 sin marcar, y dicho en el informe |
| Corregir el plan en silencio cuando algo no compila | El cambio de espacios de nombres, anotado en `plan.md` y en el informe |
| Aceptar «todo en verde» | Correr la falla provocada: sin la base, 36 en rojo con un mensaje que nombra la causa, y la corrida termina con error |
| Contar las pruebas | Comprobar que cada criterio está nombrado en una prueba, y después armar la matriz ([T-N8.4.1](#t-n8-4-1)) |
| Ochenta tareas en una sola corrida, sin mirar nada en el medio | Una corrida por fase o por historia, con el resultado revisado antes de seguir |
| Seguir con listas de control sin contestar | Contestarlas antes, o dejar escrito por qué se sigue |

**Antipatrones.** Implementar sin haber revisado `tasks.md`; dejar que el agente marque lo que no probó; leer el diff en lugar del informe; tomar el verde como prueba de que las pruebas valen; pedir commits al agente sin revisar; correr el ciclo entero para un cambio de una línea.

**Puntos clave.**
- Implement ejecuta la lista: lo que la lista no dice, el agente lo decide, y lo tiene que decir.
- El comando controla las listas de control y el orden de las tareas; que las pruebas fallen primero hay que vigilarlo.
- El informe final se lee entero: pendientes, desvíos y lo que no se probó.
- Con implement termina el diseño; si el código cumple la spec lo dice la parte 2.

#### 7. Anexo

Implement no tiene plantilla: su artefacto es el código, con `tasks.md` marcado. Lo que sí se puede pedir y revisar es el informe final del agente. Esta tabla es criterio de esta guía, armada sobre el informe de EJ-N8.9:

| Parte del informe | Pregunta que la completa | En EJ-N8.9 |
| --- | --- | --- |
| Tareas | ¿Cuántas quedaron hechas, y cuáles no? | 78 de 80; T066 y T080 pendientes |
| Listas de control | ¿Cómo estaban, y qué hizo el agente? | 13 de 16 y 0 de 35; siguió y lo dijo |
| Pruebas | ¿Cuántas pasan, por proyecto y por clase? | 26 y 27 unitarias; 10 y 39 en los proyectos de integración, de las que 36 tocan la base |
| Falla provocada | ¿Qué pasa si falta lo que la prueba necesita? | 36 en rojo, con el nombre de la variable |
| Desvíos del plan | ¿Qué cambió del plan, por qué y dónde quedó escrito? | Espacios de nombres, en `plan.md` |
| Decisiones propias | ¿Qué decidió el agente sin que estuviera en la lista? | Panel con interactividad global; cuatro pruebas más |
| Sin probar | ¿Qué escribió y no pudo comprobar? | Los `Dockerfile`; el panel en un navegador |

**Lista de verificación.**
- [ ] `tasks.md` estaba revisado y las decisiones sobre analyze, aplicadas.
- [ ] Las listas de control estaban contestadas, o se dejó escrito por qué se sigue.
- [ ] La corrida se acotó a una fase o a una historia, o se justificó hacerla entera.
- [ ] Cada tarea marcada se hizo en el entorno; las que no, quedaron sin marcar.
- [ ] Cada desvío del plan está en `plan.md`.
- [ ] La falla provocada que pide la spec se corrió.
- [ ] Las pruebas se corrieron aparte del agente, con la orden del lector.

**Fuentes.** Las de [T-N8.3.1](#t-n8-3-1), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `README.md` (línea 107), `templates/commands/implement.md` (líneas 56-83, 149-154, 162-169) y `docs/reference/agentic-sdd.md` (líneas 125-145). W. Li y R. Batra, «Spec-driven development: The Good Parts - and what we learned after three months», Asana, 16/9/2026: https://asana.com/inside-asana/spec-driven-development. EJ-N8.9: `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/SALIDA.md`, §1 a §4.

<!-- etapa 6: TR5 §3 (fila U-N8.3) y §9.1.4 (implement sin escribir: búsqueda en implement.md y agentic-sdd.md, 9/12/2026); RN8 §2 (T-N8.3.3; EQI F10 = I2-F10); ART §5.5, T-N8.3.3 (identificadora, «asistente» → «agente»); PA:L280 (integración frecuente) -->
