**Parte 2 · Las pruebas**

<a id="u-n8-4"></a>
## U-N8.4 Verificar contra la spec

Marca PPS: sin fuente en el Plan<!-- etapa 6: ART:L497; TR5 §3 -->

**Qué es.** Implement dejó el código del alta de tramo, con 102 pruebas en verde y 78 de 80 tareas marcadas ([U-N8.3](#u-n8-3)). Ese verde no dice todavía que el código haga lo que pide la spec: dice que las pruebas que escribió el agente pasan. Este capítulo cierra el ciclo. Converge contrasta el código con la spec, el plan y las tareas, y agrega lo que falta. Después se corren las pruebas que la spec pidió y se arma la matriz criterio → prueba. Con eso, la persona revisa y firma. Y cuando lo que cambia es lo que se quiere, el cambio entra primero por la spec. Es la parte 2 de la guía, las pruebas: las de la guía 2 se aplican aquí, pedidas desde la spec.

**Para quién.** El practicante de cualquiera de los tres perfiles que tiene el código del alta de tramo hecho con un agente y tiene que decir si está terminado. Es el escenario E1 del [Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->, «alta de un tramo con superficie y consulta de sólo lectura», en la línea C (SDD) del contexto C1, el método ([§3](#mr-contextos)<!-- etapa 6 -->). El escenario E2, el alta de un bacheo sobre un tramo existente, entra aquí por un cambio que pide a E1: consultar un tramo por su código.

**Qué deja.** Corrés `/speckit.converge` hasta que informe «Converged», corrés las pruebas que pidió la spec y armás la matriz criterio → prueba sin filas vacías, con cada prueba vista en rojo, pedís desde la spec la prueba de punta a punta de la historia P1, revisás por criterios antes de firmar, y distinguís un defecto de implementación de un cambio de intención, que entra primero por la spec. Se comprueba con la prueba de identificación (la pregunta de cada sección, con el término tapado) y con los puntos 1, 4 y 6 de la definición de terminado del Plan de Trabajo de la PPS: «criterios de aceptación demostrados ante un compañero»; «revisada (…), integrada, y el sistema levanta desde cero»; «documentación y registro de avance al día»<!-- etapa 6: ART §5.5.2, U-N8.4, «DoD 1, 4 y 6»; PA:L239 -->. Los puntos 1 y 4 piden un compañero: son una exigencia del Plan al pasante, fuera del ciclo de Spec Kit.

**Qué hay que saber antes.**
- [U-N8.3](#u-n8-3) (esta guía): implement, y el repositorio que deja. Los pasos del ciclo van numerados de SK-0 a SK-9, como en [T-N8.1.3](#t-n8-1-3). En los comandos, la guía usa el punto (`/speckit.converge`); la forma de cada agente está en [T-N8.0.4](#t-n8-0-4).
- [U-N5.2](#u-n5-2)<!-- etapa 6 --> y [U-N5.3](#u-n5-3)<!-- etapa 6 --> (guía 2): las pruebas unitarias y las de integración de la API en proceso; [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->: qué prueba lleva cada capa.
- [T-N5.8.2](#t-n5-8-2)<!-- etapa 6 --> (guía 2): una prueba generada con IA se acepta después de verla en rojo.
- [U-N3.2](#u-n3-2)<!-- etapa 6 --> (guía 1): el contrato OpenAPI de la API.
- [U-N5.5](#u-n5-5)<!-- etapa 6 --> (guía 2), sólo para la prueba de punta a punta del bloque de la guía 2.

**Cómo se lee.** Converge abre la parte 2 porque es el paso que cierra el ciclo, pero no corre pruebas: las pruebas se corren en [T-N8.4.1](#t-n8-4-1) y en el bloque de la guía 2, que va junto a la matriz. Después viene la revisión y la firma ([T-N8.4.3](#t-n8-4-3)), y al final el cambio que entra por la spec ([T-N8.4.2](#t-n8-4-2)), que devuelve el trabajo al principio del ciclo. El orden es de lectura, no de numeración.

**Ejemplo base: EJ-N8.9, converge y la matriz del alta de tramo.** Atraviesa el capítulo: [T-N8.4.4](#t-n8-4-4) usa sus tres vueltas de converge; [T-N8.4.1](#t-n8-4-1), su corrida y su matriz; [T-N8.4.3](#t-n8-4-3), lo que esas dos dejan abierto; [T-N8.4.2](#t-n8-4-2), el defecto que corrigió converge y el cambio de E2.
- **Estado:** AC, corrido entero el 2026-12-09. Implement, que también es de este ejemplo, está en [T-N8.3.3](#t-n8-3-3).
- **Qué demuestra:** converge hasta «Converged» (una tarea nueva en la primera vuelta, ninguna en la segunda); las pruebas pedidas en la spec, corridas, y la matriz criterio → prueba, con 18 cambios hechos a propósito para ver qué prueba se pone en rojo; y el cambio de E2 que baja desde la spec por el plan, las tareas, analyze, implement y una tercera vuelta de converge.
- **Precondiciones:** el repositorio que dejó implement ([T-N8.3.3](#t-n8-3-3)); Claude Code con los comandos que instala Spec Kit; el SDK de .NET 10 y una base PostGIS levantada, como dice `specs/001-alta-tramo/quickstart.md`; Python 3, para armar la matriz.
- **Resultado esperado:** «Converged» con `tasks.md` sin cambios; 118 pruebas en verde; una matriz de 28 filas sin filas vacías.
- **Dónde:** `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/` del repositorio de guías: `SALIDA.md`, §5 a §11, con las consignas y los informes literales del agente; `sesiones/`, cada sesión pasada a texto; `matriz/`, los guiones de la matriz.
- **Entorno de las salidas de este capítulo,** el 9/12/2026: Spec Kit 1.4.9 (`specify-cli`, etiqueta `v1.4.9`, commit `37ab63b`); el agente, Claude Code 2.1.310 con el modelo `claude-opus-5-5`, corrido sin interfaz interactiva (`claude -p`); el SDK de .NET 10.0.403 (imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`); la base, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`). Para EJ-N8.17, además, Docker Engine 29.10.1 y Docker Compose v5.8.1, `mcr.microsoft.com/dotnet/aspnet:10.0.14`, `mcr.microsoft.com/playwright:v1.62.1-noble` con el servidor `playwright@1.62.0`, y los paquetes `Microsoft.Playwright.NUnit` 1.62.0 y NUnit 4.3.2. La versión de Python con que se armó la matriz no quedó registrada: SIN VERIFICAR. Una corrida con un agente no es determinista: la misma consigna puede dar otro texto y otras decisiones. Los datos del caso y los valores de desarrollo son ILUSTRATIVOS. Desde aquí se dice «el entorno del capítulo».

**Temas.** [T-N8.4.4 Converge](#t-n8-4-4) · [T-N8.4.1 Verificación de conformidad](#t-n8-4-1) · [Las pruebas de la guía 2, pedidas desde la spec](#g5-pruebas) · [T-N8.4.3 Revisión humana y firma](#t-n8-4-3) · [T-N8.4.2 Deriva: el cambio entra por la spec](#t-n8-4-2)

```mermaid
flowchart LR
  K8["SK-8 · implement<br/>(U-N8.3)"] --> K9["SK-9 · converge<br/>T-N8.4.4"]
  K9 -->|"tareas nuevas en tasks.md"| K8
  K9 -->|"Converged"| P["pruebas corridas y matriz<br/>T-N8.4.1 · bloque de la guía 2"]
  P --> R{"revisión por criterios<br/>T-N8.4.3"}
  R -->|"falta algo"| K8
  R -->|"cambia lo que se quiere"| C
  R -->|"firma"| I["integrar"]
  C["cambia lo que se quiere<br/>T-N8.4.2"] --> S["spec.md, primero"]
  S --> PL["plan · tasks · analyze"]
  PL --> K8
```

<a id="t-n8-4-4"></a>
### T-N8.4.4 Converge

Paso: SK-9 · Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.9 (ver la apertura: las tres vueltas de converge)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué hace `/speckit.converge` (contrastar y completar), qué deja en el repositorio, cómo se lee su informe, cuándo se repite, y qué no puede ver aunque diga que no falta nada.

**Qué se necesita.** El código que dejó implement sobre el `tasks.md` actual ([T-N8.3.3](#t-n8-3-3)): el comando no corre antes de eso.

Implement marca tareas, y una tarea marcada no prueba nada: la marcó el mismo agente que escribió el código. Converge es el paso que vuelve a mirar el código contra lo que se pidió. El agente lee la spec, el plan, las tareas y la constitución, recorre el código y, si encuentra algo que falta o que contradice lo pedido, lo agrega como tarea nueva al final de `tasks.md`; si no encuentra nada, informa «Converged» y no toca ningún archivo. Implement y converge se repiten hasta ese «Converged». En el alta de tramo, la primera vuelta encontró algo que ninguna de las 102 pruebas había encontrado: el panel repetía una regla del dominio. Lo que converge no hace es correr las pruebas, y eso define lo que su «Converged» quiere decir.

#### 2. Definición

**¿Quién dice que el ciclo terminó, y contra qué lo mide?**

**Respuesta: `/speckit.converge` (contrastar y completar), que dice cuándo terminó el ciclo de Spec Kit (implement ↔ converge), no la funcionalidad: el agente compara el código, tal como está, con la spec, el plan, las tareas y la constitución, y o bien informa «Converged» sin tocar nada, o bien agrega al final de `tasks.md` las tareas que faltan, para que implement las haga; implement y converge se repiten hasta «Converged».**

Resuelve que «terminado» no dependa de las marcas que puso el agente. El comando se describe así: «Assess the current codebase against the feature's spec, plan, and tasks, then append any remaining unbuilt work as new tasks to tasks.md so implement can complete it» (evaluar el código actual frente a la spec, el plan y las tareas, y agregar a `tasks.md`, como tareas nuevas, lo que quede sin construir, para que implement lo complete). Toma la spec, el plan y las tareas como «sole source of intent» (la única fuente de lo que se quiere), con la constitución como regla que manda. Tres reglas del comando ordenan todo lo demás:
- **Las marcas no son prueba.** Revisa cada tarea, esté marcada o no: «completion claims are not evidence» (lo que dice que algo está hecho no es evidencia).
- **Sólo agrega.** «The command's **only** write is appending a new `## Phase N: Convergence` section to `tasks.md`» (lo único que escribe es una sección nueva al final de `tasks.md`). No toca la spec, ni el plan, ni el código, ni las tareas que ya estaban. Si no falta nada, deja `tasks.md` «byte-for-byte unchanged» (igual byte a byte, sin siquiera un encabezado vacío).
- **La constitución manda.** Cada hallazgo se clasifica en uno de cuatro tipos: falta (`missing`), incompleto (`partial`), contradice (`contradicts`) o no pedido (`unrequested`). Lo que viola un principio obligatorio de la constitución es CRITICAL.

El `README.md` de Spec Kit cierra el ciclo mínimo con este paso: «Repeat implement and converge until convergence reports `Converged`» (repetí implement y converge hasta que converge informe «Converged»). La referencia agrega: «Each pass finds fewer items» (cada pasada encuentra menos). **Qué no es:**
- **Correr las pruebas.** El archivo del comando no trae la palabra «test» (`grep -ci test`: 0). Lee el código: el comando no le pide compilarlo ni ejecutarlo. En EJ-N8.9, además, la consigna le prohibía correr `dotnet`, y el informe lo dice: «Ninguna prueba se ejecutó en esta revisión». Las pruebas se corren en [T-N8.4.1](#t-n8-4-1).
- **La revisión de la persona.** Cuando informa «Converged», el comando recomienda el paso siguiente: «recommend proceeding to review / opening a PR» (pasar a la revisión o abrir el PR, el pedido de integrar la rama). La revisión viene después, y es de la persona ([T-N8.4.3](#t-n8-4-3)). «Converged» no dice que la funcionalidad esté terminada: eso lo dice la firma.
- **Analyze.** Analyze compara los documentos entre sí, antes de implementar ([T-N8.3.4](#t-n8-3-4)). Converge compara el código con los documentos, después. Comparar los documentos entre sí es de analyze: converge no vuelve tarea un texto viejo de `tasks.md` ni lo corrige, aunque puede mencionarlo, como en la vuelta 3 de EJ-N8.9 ([T-N8.4.2](#t-n8-4-2)).
- **Un diff.** «This is **not** a diff tool and does **not** track changes» (no compara versiones ni sigue cambios): mira el estado presente del código, sin git y sin historia.

**¿Qué queda afuera cuando el agente informa que no falta nada?**

**Respuesta: lo que ningún artefacto pide, lo que sólo se sabe corriendo el sistema, y lo que ya figura como tarea: «Converged» quiere decir que el agente, leyendo, no encontró brechas dentro del alcance que nombran la spec, el plan y las tareas.**

Resuelve leer bien el resultado. El comando acota su revisión a los archivos que nombran el plan y las tareas, y a lo que describe cada requisito: «Bound the assessment to these — do **not** infer scope beyond what the artifacts define» (limitá la revisión a eso; no amplíes el alcance más allá de lo que definen los artefactos). Lo que pide correr algo, como levantar el sistema, lo lee y no lo comprueba; y lo que ya es una tarea pendiente no lo agrega otra vez. **Qué no es:**
- **Que las pruebas pasen.** Lo dice la corrida, no converge.
- **Que cada criterio esté protegido.** El informe de la segunda vuelta dice que cada criterio «tiene al menos una prueba que lleva su nombre». Que esa prueba falle cuando el criterio se rompe lo dice la matriz ([T-N8.4.1](#t-n8-4-1)), y en EJ-N8.9 hay un criterio con la fila llena que no se protege en su capa.

El artefacto que deja esta sección es el resultado de converge: «Converged» con `tasks.md` sin cambios, o una fase `Convergence` con tareas nuevas, que vuelven a implement. La pregunta siguiente lo usa: con el código «Converged», cómo se sabe que hace lo que la spec pide ([T-N8.4.1](#t-n8-4-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Dos vueltas sobre el alta de tramo: la primera agrega T081 (el panel repetía una regla del dominio), implement la hace y la segunda informa «Converged» | C1: en B no hay este paso (abajo) |
| E2 | La tercera vuelta, después del cambio que pide E2 (consultar un tramo por su código): «Converged» sobre los 28 criterios ([T-N8.4.2](#t-n8-4-2)) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B) no hay un paso que contraste el código con un documento escrito antes: el cierre es la revisión del compañero contra la definición de terminado<!-- etapa 6: ART:L249; TR5 §3, «B no aplica» en los temas nuevos -->. La tabla B ↔ C de [T-N8.1.1](#t-n8-1-1) las pone lado a lado.

#### 4. Ejemplos concretos

**EJ-N8.9** (ver la apertura). Esta sección usa sus tres vueltas de converge (`SALIDA.md`, §5, §7 y §8.4) y la vuelta de implement que hay entre las dos primeras (§6). Precondiciones: el repositorio después de implement, con 78 de 80 tareas marcadas. Resultado esperado: una tarea nueva en la primera vuelta y «Converged» en la segunda. Versiones y entorno: los del capítulo (la apertura).

**SK-9, en el chat del agente, desde la raíz del repositorio.** La misma consigna en las tres vueltas:

```text
/speckit-converge Sin interfaz interactiva: no puedo contestarte en vivo. No levantes contenedores ni corras `docker` ni `dotnet`. No hagas commit.
```

La consigna le prohíbe `docker` y `dotnet` por el entorno de esta corrida; el comando, por su cuenta, no pide correr nada.

**Vuelta 1: una tarea nueva.** El informe empieza por la tabla de hallazgos (literal, `SALIDA.md` §5):

```markdown
| ID | Tipo | Severidad | Origen | Evidencia | Qué falta |
|----|------|-----------|--------|-----------|-----------|
| F1 | contradicts | CRITICAL | Constitución III | `src/EJ-N1.11.Tramos.Panel/Components/Pages/Tramo.razor`: el enlace «Ver los tramos de la ruta» saca la ruta con `tramo.Codigo[..6]`. Así el panel repite la regla de FR-004 (`CodigoDeTramo.Ruta`), que tiene que estar solo en el centro. Además, T075 no pide ese enlace. | Quitar el enlace (T081). La consulta por ruta sigue en el menú. |

Lo marqué CRITICAL porque la regla del skill pone así toda violación de un principio de la constitución. En la práctica pesa poco: es un enlace de navegación y no valida nada. No se puede arreglar agregando la ruta a `TramoRespuesta`, porque FR-019 limita la respuesta a cinco datos. Por eso la solución es quitar el enlace.
```

El principio III de la constitución dice: «Ni la API ni el panel duplican una regla: si la necesitan, la piden al centro». La tarea que agregó, al final de `tasks.md`:

```markdown
## Phase 7: Convergence

- [X] T081 CRITICAL: Quitar de `src/EJ-N1.11.Tramos.Panel/Components/Pages/Tramo.razor` el enlace «Ver los tramos de la ruta» que deriva la ruta en el panel con `tramo.Codigo[..6]` (repite la regla de FR-004 / `CodigoDeTramo.Ruta`, que es del centro, y T075 no lo pide); la página muestra sólo los cinco datos y «no encontrado», y la consulta por ruta sigue disponible desde el menú (`TramosDeRuta.razor`) per Constitution III (contradicts)
```

La `[X]` la puso después implement, en la vuelta 2; converge la escribió sin marcar. Las 102 pruebas estaban en verde: ninguna miraba el panel.

**Implement, otra vez.** Con la misma consigna de [T-N8.3.3](#t-n8-3-3), `/speckit.implement` hizo T081 y nada más: sacó el enlace, y las 102 pruebas siguieron en verde.

**Vuelta 2: «Converged».** Del informe (literal, `SALIDA.md` §7):

```markdown
## Resultado: no hay tareas nuevas (`converged`)

✅ **El código cumple lo que piden la spec, el plan y las tareas.** No encontré ninguna brecha nueva, así que `tasks.md` quedó sin tocar. Tampoco creé ni modifiqué código ni hice commit.
```

Y más abajo: «Todo lo que digo sale de leer el código y las pruebas, no de ejecutarlas. Ninguna prueba se ejecutó en esta revisión». `tasks.md` quedó igual byte a byte. Dos vueltas para E1.

**Vuelta 3, después del cambio de E2** (`SALIDA.md` §8.4): «Converged» otra vez, sobre los 28 criterios. El cambio y su recorrido están en [T-N8.4.2](#t-n8-4-2).

**Lo que converge no devolvió.** Antes de implementar, la segunda corrida de analyze había dejado cuatro hallazgos graves abiertos, y la persona decidió implementar con ellos, esperando que converge los devolviera si el código no los cumplía ([T-N8.3.4](#t-n8-3-4)). Ninguna de las tres vueltas los devolvió como tarea. Uno se puede mirar sin correr nada: los `GET` pueden responder 403 y el contrato no lo declara. En `specs/001-alta-tramo/contracts/openapi.yaml`, los dos `GET` de un tramo declaran 200, 401 y 404, el de los tramos de una ruta declara 200 y 401, y ninguno declara 403; y la prueba `Un_usuario_sin_rol_conocido_recibe_403`, en verde en la corrida de [T-N8.4.1](#t-n8-4-1), pide `GET /rutas/RN9999/tramos` y recibe 403. El código y el contrato no dicen lo mismo, y converge informó «Converged».

**Lo que se ve.**
- **Converge encontró lo que ninguna prueba miraba.** La regla repetida en el panel no rompía ninguna prueba: rompía un principio de la constitución.
- **Sólo escribió en `tasks.md`.** La corrección la hizo implement, en otra vuelta.
- **No repite lo pendiente.** T066 y T080 (levantar el sistema con `docker compose`) siguieron sin marcar, y el informe lo dice: «Como ya existen como tareas, no las dupliqué».
- **«Converged» no es «sin pendientes».** Lo que pide correr algo y lo que el agente no vio al leer quedan para la corrida, la matriz y la revisión.

#### 5. Preguntas guía

- Converge agregó tres tareas. ¿Qué hacés antes de volver a correrlo?
  *Pista:* la cita del `README.md` en el primer bloque de la parte 2, y «Implement, otra vez» en la parte 4.
- El informe dice «Converged». ¿Qué le falta a ese resultado para que la funcionalidad esté terminada?
  *Pista:* el segundo bloque de la parte 2, y «Lo que converge no devolvió» en la parte 4.
- El informe marca un hallazgo CRITICAL que, según el mismo agente, «pesa poco». ¿Cómo decidís si lo corregís?
  *Pista:* la tercera regla del primer bloque de la parte 2, y el principio III citado en la parte 4.
- Analyze te había dejado cuatro hallazgos abiertos. ¿Alcanza con que converge no los devuelva para darlos por resueltos?
  *Pista:* «Lo que converge no devolvió», en la parte 4.
- ¿Cuándo no aplica? Antes de implement (el comando no corre si implement no corrió sobre el `tasks.md` actual), y en un cambio chico que no tiene spec ni tareas ([T-N8.0.3](#t-n8-0-3)): sin artefactos no hay contra qué comparar.
  *Pista:* el «Qué se necesita» de la parte 1.

#### 6. Criterios de calidad

Los tres primeros pares salen de EJ-N8.9; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| Dar por terminada la funcionalidad porque implement marcó las tareas | Correr converge, que no se fía de las marcas |
| Corregir a mano lo que converge encontró, sin tarea | Dejar que converge agregue T081, que implement la haga y que las pruebas sigan en verde |
| Leer «Converged» como «las pruebas pasan» | «Converged» y, aparte, la corrida y la matriz ([T-N8.4.1](#t-n8-4-1)) |
| Correr converge una vez y seguir, aunque haya agregado tareas | Repetir implement y converge hasta «Converged» |
| Esperar que converge resuelva lo que dejó abierto analyze | Volver a mirar esos hallazgos en la revisión ([T-N8.4.3](#t-n8-4-3)) |

**Antipatrones.** Correr converge antes de implement; editar a mano la fase `Convergence` que agregó; borrar una tarea de convergencia porque «pesa poco», sin dejar escrito por qué; pedirle a converge que corrija la spec para que coincida con el código; tomar su informe como la revisión de la persona.

**Puntos clave.**
- Converge compara el código con la spec, el plan, las tareas y la constitución; no corre pruebas.
- Sólo escribe en `tasks.md`, al final; si no falta nada, no toca nada.
- Implement y converge se repiten hasta «Converged».
- «Converged» dice lo que el agente no encontró leyendo; lo demás lo dicen la corrida y la revisión.

#### 7. Anexo

Converge no tiene plantilla: su artefacto es la fase `Convergence` de `tasks.md` y su informe. El informe empieza por una tabla de hallazgos, con las columnas que fija el comando («Convergence Findings»). Esta es la tabla comentada (las preguntas son criterio de esta guía):

| Columna | Pregunta que la completa | En la vuelta 1 de EJ-N8.9 |
| --- | --- | --- |
| `ID` | ¿Cómo se nombra el hallazgo en el informe? | F1 |
| `Gap Type` | ¿Falta, está incompleto, contradice lo pedido o no fue pedido? | `contradicts` |
| `Severity` | ¿Viola la constitución, bloquea la historia P1, o es menor? | CRITICAL (constitución) |
| `Source` | ¿De qué requisito, criterio, decisión del plan o principio sale? | Constitución III |
| `Evidence` | ¿En qué archivo, y qué se ve ahí? | `Tramo.razor`, `tramo.Codigo[..6]` |
| `Remaining Work` | ¿Qué hay que hacer? Es la tarea que se agrega | Quitar el enlace (T081) |

Debajo, el comando pide un resumen: cuántos requisitos, decisiones del plan y principios revisó, y cuántos hallazgos de cada tipo y severidad. La tarea que agrega sigue la forma `- [ ] T0nn <qué hacer> per <origen> (<tipo>)`.

**Lista de verificación.**
- [ ] Implement corrió sobre el `tasks.md` actual antes de converge.
- [ ] Cada tarea que agregó converge la hizo implement, en otra vuelta.
- [ ] Se repitió hasta «Converged», y `tasks.md` quedó sin cambios en la última vuelta.
- [ ] Cada hallazgo CRITICAL está corregido, o queda escrito por qué no.
- [ ] Lo que dejó abierto analyze y converge no devolvió está anotado para la revisión.
- [ ] Nadie leyó «Converged» como «las pruebas pasan».

**Fuentes.** Consultadas el 9/12/2026.
- Spec Kit (GitHub), etiqueta `v1.4.9`, commit `37ab63b`: https://github.com/github/spec-kit/tree/v1.4.9. Licencia MIT, «Copyright GitHub, Inc.». En esta sección: `templates/commands/converge.md` (líneas 2, 59-69, 73-83, 142-143, 147-148, 156-163, 176 y 239), `docs/reference/agentic-sdd.md` (líneas 147-158) y `README.md` (línea 121).
- EJ-N8.9: `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/SALIDA.md`, §5 a §8.4; `specs/001-alta-tramo/tasks.md`, la fase 7; `specs/001-alta-tramo/contracts/openapi.yaml`; `.specify/memory/constitution.md`, principio III.

<!-- etapa 6: TR5 §3 (fila U-N8.4), §6 («Converge no corre pruebas»); RN8 §2 (T-N8.4.4; REF 2); TR5 §3, «B no aplica» en los temas nuevos; EJ-N8.8 SALIDA §8 (CO1 a CO4 de analyze 2); el 403 de los GET: lectura de openapi.yaml y de ConsultaTests.cs del 9/12, sin corrida propia -->

<a id="t-n8-4-1"></a>
### T-N8.4.1 Verificación de conformidad

Marca PPS: sin fuente en el Plan (ruta C: esencial; el contrato OpenAPI en el pipeline, opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.9 (ver la apertura: la corrida y la matriz)

#### 1. Resumen ejecutivo

**Qué se aprende.** A correr las pruebas que pidió la spec y a armar la matriz criterio → prueba: una fila por criterio, con la prueba que lo cubre, la clase de prueba que pide la spec, cómo terminó la corrida y si la prueba se vio en rojo con el criterio roto a propósito. Y a leer una fila llena que no protege nada.

**Qué se necesita.** Una spec que pida las pruebas ([T-N8.2.2](#t-n8-2-2)), el código después de converge ([T-N8.4.4](#t-n8-4-4)) y la base de pruebas levantada.

Converge dijo «Converged» leyendo. Esta sección corre. La spec del alta de tramo pidió sus pruebas: cada criterio, con su prueba, y cada prueba con el nombre del criterio que cubre. Eso permite armar una tabla que diga, para cada criterio, qué prueba lo cubre y cómo terminó. Pero una prueba con el nombre correcto puede no comprobar nada, así que la matriz de esta guía suma una columna: se rompe el criterio a propósito y se mira si la prueba se pone en rojo. En el alta de tramo, de 28 criterios, 21 se vieron en rojo, 7 no se probaron así, y uno tenía la fila llena y una prueba que no lo protegía en su capa.

#### 2. Definición

**¿Cómo sé que lo que produjo el agente hace lo que la spec pide?**

**Respuesta: corriendo las pruebas que la spec pidió y armando la matriz criterio → prueba: cada criterio de aceptación en una fila, con la prueba que lo cubre, la clase de prueba pedida, el resultado de la corrida y si se la vio en rojo; ninguna fila vacía.**

Resuelve que «hace lo que la spec pide» tenga una respuesta que se pueda mirar fila por fila. La matriz es **criterio de esta guía**. Su ancla en Spec Kit es la tabla de cobertura de analyze, «Coverage Summary Table», que cruza cada requisito con las tareas que lo cubren ([T-N8.3.4](#t-n8-3-4)); la matriz lleva esa idea de las tareas a las pruebas corridas. Para que haya pruebas, la spec las tiene que pedir: Spec Kit genera tareas de prueba sólo si la spec las pide o si se pide TDD ([T-N8.2.2](#t-n8-2-2)). La spec del alta de tramo las pidió así (`FR-013`):

> Cada criterio de aceptación de esta especificación (`CA-1.1` a `CA-3.10`) DEBE quedar cubierto por al menos una prueba automatizada que se pueda ejecutar con un único comando, y cada prueba DEBE nombrar el criterio que cubre para poder trazarla.

Cada criterio lleva, además, la clase de prueba que lo cubre: `[U]`, unitaria, sin base ni pantalla, y `[I]`, de integración contra PostGIS. Es la regla de la guía 2: la prueba depende de la capa ([T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->). **Qué no es:**
- **Juzgar si el código es bueno.** La matriz dice si el código hace lo que pide la spec. Si está bien escrito, si se lee o si conviene otro diseño son otras preguntas.
- **Converge.** Converge lee el código y no corre nada ([T-N8.4.4](#t-n8-4-4)). La matriz sale de una corrida.
- **Contar pruebas.** «118 de 118 en verde» dice que pasan. Que los 28 criterios aparezcan en algún nombre de prueba dice que están nombrados. Ninguna de las dos cosas dice que cada criterio esté cubierto: eso lo dice la fila.

**¿Qué le falta a una fila llena para que valga?**

**Respuesta: haber visto su prueba en rojo con el criterio roto a propósito, y otra vez en verde al reponerlo.**

Resuelve el falso verde fila por fila: una prueba que pasa aunque el criterio esté roto. `SALIDA.md` lo dice así: «Una fila con una prueba que se llama `CA_x_y` no dice que la prueba proteja el criterio: una prueba sin `Assert` también la llena». Es la regla de [T-N5.8.2](#t-n5-8-2)<!-- etapa 6 --> (toda prueba generada con IA se acepta después de verla en rojo), aplicada a cada fila de la matriz. En EJ-N8.9, cada criterio se rompió con un **mutante**: un cambio de una línea en el código, hecho a propósito para que el criterio deje de cumplirse. Un guion aplica uno por vez, corre la suite entera y anota qué pruebas quedan en rojo. **Qué no es:**
- **Probar todo.** Un mutante prueba un modo de romper el criterio, no todos.
- **Una regla de Spec Kit.** Spec Kit no pide ver las pruebas en rojo. Es la regla de la guía 2, que la guía 5 aplica.

El artefacto que deja esta sección es la matriz criterio → prueba, con su columna de rojo. La usan el bloque de la guía 2, que suma la prueba de punta a punta de la historia P1 ([Las pruebas de la guía 2](#g5-pruebas)), y la revisión, que la recorre antes de firmar ([T-N8.4.3](#t-n8-4-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La matriz del alta y la consulta de tramos: 24 criterios en E1, cada uno con su clase de prueba | C1: abajo |
| E2 | El cambio que pide E2 suma cuatro filas (CA-3.7 a CA-3.10), con sus pruebas y sus mutantes ([T-N8.4.2](#t-n8-4-2)) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2. La suite que corre la CI en la demostración desde cero (E4) es de la guía 2 ([U-N5.8](#u-n5-8)<!-- etapa 6 -->) | — |

En C1 hay diferencia. En la línea tradicional (B), los criterios de la historia se demuestran ante un compañero, y las pruebas salen de la historia y de la tarea 8 del Plan ([U-N5.6](#u-n5-6)<!-- etapa 6 -->). En C, los casos salen de la spec y se trazan en la matriz<!-- etapa 6: ART:L248, fila «Verificación»; ART §5.2.1, tabla «Las pruebas por línea» -->. En las dos se ve cada prueba en rojo antes de darla por buena; en C, además, toda prueba generada con IA, antes de aceptarla.

#### 4. Ejemplos concretos

**EJ-N8.9** (ver la apertura). Esta sección usa la corrida después de la tercera vuelta de converge y la matriz (`SALIDA.md`, §9 y §10), y la carpeta `matriz/`. Precondiciones: el repositorio después del cambio de E2, la base de pruebas levantada y Python 3. Resultado esperado: 118 pruebas en verde y 28 filas sin filas vacías. Versiones y entorno: los del capítulo (la apertura).

**La corrida, desde la raíz del repositorio**, con la base levantada (`docker compose up -d db`, como dice `quickstart.md`) y sin tocar nada. Guarda los resultados en archivos `.trx`, el formato de resultados de `dotnet test`:

```bash
export TRAMOS_PRUEBAS_DB="Host=localhost;Port=5432;Database=tramos_pruebas;Username=tramos;Password=tramos"
dotnet test EJ-N1.11-Esqueleto.slnx --logger trx --results-directory .trx
grep -rhoE 'CA_[0-9]_[0-9]+' tests | sort -u | wc -l
```

Los valores de la base son de desarrollo e ILUSTRATIVOS. La salida (sólo las cuatro líneas de resumen, como en `SALIDA.md` §9):

```text
Passed!  - Failed:     0, Passed:    26, Skipped:     0, Total:    26, Duration: 75 ms - Tramos.Domain.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    34, Skipped:     0, Total:    34, Duration: 80 ms - Tramos.Application.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    10, Skipped:     0, Total:    10, Duration: 3 s - Tramos.Infrastructure.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    48, Skipped:     0, Total:    48, Duration: 6 s - Tramos.WebAPI.Tests.dll (net10.0)

28
```

118 en verde, y los 28 criterios nombrados en alguna prueba.

**La matriz.** Tres órdenes, desde la raíz:

```bash
python3 matriz/trx-a-tsv.py .trx > pruebas.tsv
bash matriz/mutar.sh > mutantes.log
python3 matriz/matriz.py specs/001-alta-tramo/spec.md pruebas.tsv mutantes.log
```

Los tres guiones de apoyo, enteros. `trx-a-tsv.py` pasa los `.trx` a una lista:

```python
# trx-a-tsv.py <carpeta con .trx> > pruebas.tsv: una línea por caso corrido (clase, método, resultado), separada por tabuladores.
import glob,sys,xml.etree.ElementTree as ET
ns={'t':'http://microsoft.com/schemas/VisualStudio/TeamTest/2010'}
for f in sorted(glob.glob(sys.argv[1]+'/*.trx')):
    r=ET.parse(f).getroot()
    clase={d.get('id'):d.find('t:TestMethod',ns).get('className').split('.')[-1] for d in r.iterfind('.//t:UnitTest',ns)}
    for u in r.iterfind('.//t:UnitTestResult',ns):
        print(clase[u.get('testId')],u.get('testName'),u.get('outcome'),sep='\t')
```

`mutar.sh` aplica cada mutante sobre una copia del repositorio y corre la suite:

```bash
#!/bin/bash
# mutar.sh [mutantes.tsv]: desde la raíz del repositorio, con el SDK de .NET y TRAMOS_PRUEBAS_DB definida.
# Copia el repositorio a /tmp/m, aplica cada mutante (un cambio de una línea, con sed), corre la suite entera,
# anota qué pruebas quedan en rojo y deja el archivo como estaba. El repositorio no se toca.
set -u
LISTA=$(readlink -f "${1:-matriz/mutantes.tsv}")
rm -rf /tmp/m && mkdir -p /tmp/m && tar --exclude=bin --exclude=obj --exclude=.git -cf - . | tar -xf - -C /tmp/m
cd /tmp/m
dotnet build EJ-N1.11-Esqueleto.slnx -v q -nologo 2>&1 | tail -2
while IFS=$'\t' read -r id f expr crit; do
  cp "$f" /tmp/orig.cs; sed -i "$expr" "$f"
  if cmp -s "$f" /tmp/orig.cs; then echo "== $id NO APLICO ($crit)"; continue; fi
  echo "== $id $crit"; diff /tmp/orig.cs "$f" | grep '^[<>]' | sed 's/^/   /'
  dotnet test EJ-N1.11-Esqueleto.slnx -nologo 2>&1 | grep -E '^\s+Failed |^Failed!|^Passed!|error CS' | sed -E 's/ \[[0-9]+ m?s\]//; s/, Duration.*//'
  cp /tmp/orig.cs "$f"
done < "$LISTA"
echo "== fin $(date -Iseconds)"
```

`matriz.py` arma una fila por criterio de la spec:

```python
# matriz.py <spec.md> <pruebas.tsv> <mutantes.log>: una fila por criterio de la spec, con sus pruebas, cómo terminaron y con qué mutante se vieron en rojo.
import re,sys,collections
spec=open(sys.argv[1]).read()
crit=re.findall(r'\*\*(CA-\d+\.\d+)\*\* ((?:\[[UI]\])+)',spec)
tests=collections.defaultdict(list)
for l in open(sys.argv[2]):
    cls,name,out=l.rstrip('\n').split('\t')
    m=re.match(r'CA_(\d+)_(\d+)_',name)
    if m: tests['CA-%s.%s'%m.groups()].append((cls,re.sub(r'\(.*','',name),out))
rojo=collections.defaultdict(set); mut=None
for l in open(sys.argv[3]):
    m=re.match(r'== (M\d+) ',l)
    if m: mut=m.group(1); continue
    m=re.match(r'\s+Failed (CA_(\d+)_(\d+)_\S+)',l)
    if m and mut: rojo['CA-%s.%s'%(m.group(2),m.group(3))].add(mut)
capa={'CodigoDeRutaTests':'U','CodigoDeTramoTests':'U','ConsultarTramosTests':'U','DarDeAltaTramoTests':'U','ReferenciasDeApplicationTests':'U','ReferenciasDelDominioTests':'U','TramoTests':'U','ValidadorDeFormaDelAltaTests':'U',}
print('| Criterio | Clase pedida | Pruebas (clase · método) | Corrida | Vista en rojo |')
print('| --- | --- | --- | --- | --- |')
vacias=0
for c,tag in crit:
    ts=sorted(set(tests.get(c,[])))
    if not ts: vacias+=1
    nom='<br>'.join('%s · `%s` (%s)'%(cl,n,capa.get(cl,'I')) for cl,n,o in ts) or '**VACÍA**'
    res=collections.Counter(o for _,_,o in tests.get(c,[]))
    print('| %s | %s | %s | %s | %s |'%(c,tag,nom,', '.join('%d %s'%(v,k) for k,v in res.items()) or '—',', '.join(sorted(rojo[c])) or '—'))
print('\nfilas: %d; vacías: %d'%(len(crit),vacias),file=sys.stderr)
```

Los mutantes están en `matriz/mutantes.tsv`, uno por línea: id, archivo, el cambio en forma de `sed` y el criterio que rompe. Tres de los 18:

```text
M11	src/EJ-N1.11.Tramos.Application/Tramos/DarDeAltaTramo.cs	s#motivos.Add(RutaInexistente(codigo.Ruta));#{ }#	CA-2.9: no se mira si la ruta existe
M12	src/EJ-N1.11.Tramos.Application/Tramos/DarDeAltaTramo.cs	s#motivos.Add(CodigoExistente(codigo));#{ }#	CA-2.8: no se consulta si el código ya existe
M17	src/EJ-N1.11.Tramos.WebAPI/Tramos/TramosEndpoints.cs	35,36s#.RequireAuthorization(AutenticacionDeTramos.PuedeConsultar)#.AllowAnonymous()#	CA-3.10: se consulta por código sin usuario identificado
```

M11 y M12 borran la línea que agrega el motivo de rechazo; M17 deja entrar sin usuario a la consulta por código.

**El resultado.** 28 filas, ninguna vacía; cada criterio tiene las clases de prueba que pide la spec. Seis de las filas (la tabla entera, en `SALIDA.md` §10):

| Criterio | Clase pedida | Pruebas (clase · método) | Corrida | Vista en rojo |
| --- | --- | --- | --- | --- |
| CA-1.1 | [U][I] | AltaTests · `CA_1_1_Alta_valida_responde_201_y_guarda_el_tramo_de_la_ruta` (I)<br>DarDeAltaTramoTests · `CA_1_1_Pedido_valido_se_acepta_con_identificador_y_los_mismos_datos` (U) | 2 Passed | — |
| CA-2.7 | [U] | DarDeAltaTramoTests · `CA_2_7_Con_codigo_de_formato_invalido_no_se_consultan_los_repositorios` (U)<br>DarDeAltaTramoTests · `CA_2_7_Ruta_inexistente_codigo_repetido_y_progresivas_se_informan_todos_juntos` (U)<br>RechazoDelAltaTests · `CA_2_7_Varias_reglas_incumplidas_responden_422_con_todos_los_motivos` (I)<br>TramoTests · `CA_2_7_Varias_reglas_incumplidas_se_informan_todas_juntas` (U) | 4 Passed | M01, M03, M05, M11, M12 |
| CA-2.8 | [I] | RechazoDelAltaTests · `CA_2_8_Codigo_repetido_se_rechaza_con_422_y_el_existente_no_cambia` (I) | 2 Passed | M01 |
| CA-2.9 | [I] | RechazoDelAltaTests · `CA_2_9_Tramo_de_una_ruta_inexistente_se_rechaza_con_422` (I) | 1 Passed | M11 |
| CA-3.7 | [U][I] | ConsultaTests · `CA_3_7_Por_codigo_devuelve_exactamente_los_cinco_datos_publicos` (I)<br>ConsultarTramosTests · `CA_3_7_Por_codigo_normaliza_y_devuelve_el_tramo` (U) | 4 Passed | M01, M16, M18 |
| CA-3.10 | [I] | ConsultaTests · `CA_3_10_Sin_usuario_identificado_recibe_401_por_codigo` (I) | 1 Passed | M17 |

(U) = proyecto de pruebas de Domain o de Application; (I) = de Infrastructure o de WebAPI, contra la base. «Corrida» cuenta los casos que corrieron: un método con varios casos cuenta cada uno.

**Cómo se lee una fila.** CA-2.9 está bien: M11 deja de mirar si la ruta existe, y su prueba se pone en rojo. CA-1.1 tiene sus dos pruebas en verde y ningún mutante: nadie la vio fallar. Son 7 así: CA-1.1, CA-1.5, CA-2.12, CA-3.1, CA-3.2, CA-3.4 y CA-3.6.

**La fila llena que no protege: CA-2.8.** M12 hace que el caso de uso no consulte si el código ya existe. La prueba de CA-2.8 siguió en verde. El mutante lo encontró una prueba de CA-2.7, la que junta varios motivos de rechazo. Lo que lo explica, por lectura del código y sin medirlo (`SALIDA.md` §10): el índice único de la base rechaza igual el código repetido, y la API lo traduce al mismo 422. La fila está llena y la prueba pasa, pero no protege lo que el criterio pide en la capa de Application. La columna «vista en rojo» de CA-2.8 dice M01, que rompe otra cosa (la normalización del código).

**Lo que la corrida no explica.** Con M01 y con M14, la primera corrida de la solución entera dio 35 pruebas de WebAPI en rojo; corrido solo, con el mismo mutante, el proyecto dio 5 y 1, dos veces. La tabla usa esas. La causa de las 35 no se buscó: SIN VERIFICAR.

**El contrato en la suite.** Las pruebas de contrato de la API (`ContratoOpenApiTests`, en WebAPI.Tests) corren en la misma suite. Llevarlas al pipeline de la CI es opcional y se hace con la guía 2 y el complemento de Entorno ([U-N5.8](#u-n5-8)<!-- etapa 6 -->, [U-N6.6](#u-n6-6)<!-- etapa 6 -->).

**Lo que se ve.**
- **Ninguna fila vacía no alcanza.** Con 28 filas llenas, una no protege su criterio en su capa y siete no se vieron fallar.
- **La columna de rojo es la que trabaja.** Sin ella, la matriz es una lista de nombres.
- **Los SC no tienen fila.** La matriz del ejemplo trae una fila por criterio de aceptación. Los `SC-###` de la spec (los resultados medibles) no tienen la suya, y uno, SC-002, es una medida de uso que una prueba automática no mide. Criterio de esta guía: una fila por `SC-###` que se pueda probar, y la marca «demostración» en los que no.

#### 5. Preguntas guía

- Tu spec tiene 30 criterios y `grep` encuentra 30 nombres distintos en las pruebas. ¿Qué te falta para decir que la funcionalidad cumple la spec?
  *Pista:* el tercer «qué no es» del primer bloque de la parte 2, y el segundo bloque.
- ¿Cómo rompés a propósito un criterio sin tocar el repositorio de trabajo?
  *Pista:* el comentario de cabecera de `mutar.sh`, en la parte 4.
- La fila de CA-2.8 está llena y su prueba pasa. ¿Qué harías antes de firmar?
  *Pista:* «La fila llena que no protege», en la parte 4.
- Un criterio dice `[U][I]` y sólo tiene la prueba de integración. ¿Está cubierto?
  *Pista:* la clase pedida, en el primer bloque de la parte 2, y [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->.
- ¿Cuándo no aplica? Cuando la spec no pidió pruebas: no hay tareas de prueba que trazar, y la matriz sale vacía; hay que pedirlas en la spec ([T-N8.2.2](#t-n8-2-2)). Y en un cambio chico sin spec ([T-N8.0.3](#t-n8-0-3)).
  *Pista:* la cita de Spec Kit sobre las tareas de prueba, en el primer bloque de la parte 2.

#### 6. Criterios de calidad

Los cuatro primeros pares salen de EJ-N8.9; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| «118 de 118 en verde» como prueba de que se cumple la spec | Una fila por criterio, con su prueba y su resultado |
| Una fila llena con una prueba que nunca falló | La fila con el mutante que la puso en rojo |
| CA-2.8 dada por cubierta porque la fila está llena | CA-2.8 con una prueba de Application que se ponga en rojo con M12 |
| Una corrida rara (35 en rojo) usada sin decirlo | La corrida repetida, y la rara anotada SIN VERIFICAR |
| Una matriz que sólo nombra criterios de aceptación | Las filas de los `SC-###` que se pueden probar, y los demás marcados «demostración» |
| La matriz hecha a mano, sin la corrida que la sostiene | La matriz armada desde los `.trx` de una corrida con fecha |

**Antipatrones.** Pedir las pruebas después del código, cuando la spec ya no las pide; dejar que el agente arme la matriz sin correr nada; aceptar una fila porque la prueba tiene el nombre del criterio; contar los criterios nombrados y no los vistos en rojo; mezclar en una fila la prueba de otra capa que la que pide la spec.

**Puntos clave.**
- Verificar es correr las pruebas que pidió la spec y llenar la matriz, no leer el código.
- Una fila por criterio, ninguna vacía, con la clase de prueba que pide la spec.
- Una fila vale cuando su prueba se vio en rojo con el criterio roto a propósito.
- La matriz es criterio de esta guía; Spec Kit trae la idea en la cobertura de analyze.

#### 7. Anexo

La matriz no tiene archivo propio en la guía: se comenta aquí<!-- etapa 6: TR5 §5, «la matriz va comentada en la parte 7 de T-N8.4.1» -->. Es criterio de esta guía.

```markdown
| Criterio | Clase pedida | Pruebas (clase · método) | Corrida | Vista en rojo |
| --- | --- | --- | --- | --- |
| CA-x.y | [U][I] | <Clase> · `CA_x_y_…` (U)<br><Clase> · `CA_x_y_…` (I) | <n> Passed | <mutante> |
| SC-00n | prueba / demostración | <…> | <…> | <…> |
```

| Columna | Pregunta que la completa |
| --- | --- |
| Criterio | ¿Qué criterio de la spec es? Uno por fila, con su id: los de aceptación y los `SC-###` que se pueden probar |
| Clase pedida | ¿Qué clase de prueba pide la spec para este criterio, según la capa ([T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->)? |
| Pruebas | ¿Qué prueba lo cubre, en qué clase y de qué capa? Si no hay ninguna, la fila se marca **VACÍA** y no se borra |
| Corrida | ¿Cómo terminó en la corrida, y cuántos casos corrieron? |
| Vista en rojo | ¿Con qué cambio hecho a propósito se puso en rojo una prueba de este criterio? «—» si no se probó |

**Lista de verificación.**
- [ ] La spec pide las pruebas, y cada prueba nombra su criterio.
- [ ] La matriz sale de una corrida con fecha, no de leer el código.
- [ ] Ninguna fila está vacía, y cada una tiene las clases de prueba que pide la spec.
- [ ] Cada fila tiene un mutante que la puso en rojo, o un «—» que la revisión va a mirar.
- [ ] La «vista en rojo» de cada fila es de una prueba de ese criterio, en la capa que pide.
- [ ] Los `SC-###` que se pueden probar tienen su fila; los demás dicen «demostración».

**Fuentes.** Las de [T-N8.4.4](#t-n8-4-4), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `templates/commands/tasks.md` (línea 148) y `templates/commands/analyze.md` (líneas 187-190). EJ-N8.9: `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/SALIDA.md`, §9 y §10; `matriz/`; `specs/001-alta-tramo/spec.md` (`FR-013` a `FR-016`).

<!-- etapa 6: TR5 §3 (fila U-N8.4; «criterio de esta guía»: la matriz, ancla en la cobertura de analyze), §5 (la matriz en la parte 7); RN8 §2 (T-N8.4.1) y §3.4; ART §5.5, T-N8.4.1 (identificadora, «asistente» → «agente»; ruta C esencial, contrato OpenAPI opcional); ART §5.2.1, tabla B5; REF 1 -->

<a id="g5-pruebas"></a>
### Las pruebas de la guía 2, pedidas desde la spec

Bloque de aplicación, sin id: aplica temas de la guía 2 y no es dueño de ninguno · Escenarios: E1 · Ejemplos: EJ-N8.17 (AC, partes a y b)

**Resumen.** La matriz trae las pruebas unitarias y las de integración que pidió la spec. Falta la que recorre el sistema entero como lo usaría la persona: la de punta a punta, en un navegador (E2E). Spec Kit no tiene un paso propio para ella. Este bloque la pide desde la spec de dos maneras: (a) se toma el escenario de la historia P1 tal cual y el caso se escribe a mano, con la forma de la guía 2; (b) se especifica, como funcionalidad propia, la batería E2E de una pantalla que ya existe, y se corre el ciclo entero de Spec Kit. La forma del caso, las herramientas y cómo se estabiliza son de la guía 2: aquí se aplican al alta de tramo.

**Los temas dueños,** en la guía 2:
- [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->: la prueba depende de la capa. Es la clase `[U]` o `[I]` de cada criterio de la matriz.
- [U-N5.2](#u-n5-2)<!-- etapa 6 -->, [U-N5.3](#u-n5-3)<!-- etapa 6 --> y [U-N5.4](#u-n5-4)<!-- etapa 6 -->: unitarias, integración de la API en proceso e integración contra PostGIS. Son las 118 de la matriz ([T-N8.4.1](#t-n8-4-1)).
- [U-N5.5](#u-n5-5)<!-- etapa 6 -->, con [T-N5.5.4](#t-n5-5-4)<!-- etapa 6 -->: la prueba E2E con Playwright en Blazor Server, y cómo se espera al circuito antes de escribir. Da la forma del caso de la parte a, que parte del de EJ-N5.11 (AC, guía 2).
- [U-N5.8](#u-n5-8)<!-- etapa 6 -->, con [T-N5.8.2](#t-n5-8-2)<!-- etapa 6 -->: qué suites corre la CI, y ver en rojo toda prueba generada con IA.
- [U-N5.6](#u-n5-6)<!-- etapa 6 --> y [U-N5.7](#u-n5-7)<!-- etapa 6 -->: del criterio de la historia al caso, y el plan de pruebas. Es el camino de la línea B, como contraste.

**EJ-N8.17, la E2E desde la spec (AC).** Demuestra las dos maneras sobre el alta de tramo. Precondiciones: Docker con Compose; red para bajar las imágenes, los paquetes de NuGet y el servidor de Playwright; unos 8 GB de memoria libres; no hace falta .NET en el equipo. Resultado esperado: parte a, un caso en verde y, con la API apagada, en rojo; parte b, diez casos en verde. Dónde: `Ejemplos/05-SDD/EJ-N8.17-E2E-Desde-La-Spec/` del repositorio de guías: `a/` y `b/`, `compose.e2e.yaml`, `sesiones/` (las cinco sesiones de la parte b) y `SALIDA.md`. Versiones y entorno: los del capítulo (la apertura).

**Cómo se levanta y se corre,** desde la carpeta `b/` (el repositorio de EJ-N8.9 con la spec de la parte b). `compose.e2e.yaml` se suma al `compose.yaml` del sistema: quita los puertos publicados y agrega el navegador y un contenedor que corre las pruebas.

```bash
DC="docker compose -p guias-sdd-e1 -f compose.yaml -f ../compose.e2e.yaml"
export E2E_USUARIO="$(id -u):$(id -g)"
$DC up -d --build --wait db api panel navegador
$DC exec db psql -U tramos -d tramos -c "INSERT INTO rutas (codigo) VALUES ('RN9999');"
E2E_FUENTE=../a $DC run --rm pruebas dotnet test tests/EJ-N8.17.Tramos.E2E --logger "console;verbosity=normal"   # parte a
$DC run --rm pruebas dotnet test tests/EJ-N1.11.Tramos.E2E --logger "console;verbosity=normal"                   # parte b
$DC --profile pruebas down -v
```

La ruta `RN9999` la carga quien levanta el sistema, como dice el `quickstart.md` de la spec del alta.

**Parte a: el escenario de la historia P1, a mano.** La historia P1 es «Dar de alta un tramo válido», y su escenario es CA-1.1. El caso lo copia palabra por palabra en su comentario y lo recorre como la persona: llegar, actuar y verificar; cada control por su etiqueta y cada botón por su rol y su nombre. Es el archivo que se escribe a mano, entero (`a/tests/EJ-N8.17.Tramos.E2E/AltaDeUnTramoValidoTests.cs`):

```csharp
using System.Diagnostics;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using Microsoft.Playwright;

namespace Tramos.E2E;

/// <summary>
/// La historia P1 de la spec (`specs/001-alta-tramo/spec.md`, «User Story 1 - Dar de alta un tramo válido»), en un
/// navegador. El caso sale del escenario CA-1.1, palabra por palabra:
///   Dado que existe la ruta RN9999 y no existe en la red ningún tramo con el código RN99990040,
///   cuando la persona de carga da de alta el tramo RN99990040, con superficie Pavimentada, progresiva inicial
///   12,350 km y progresiva final 18,900 km,
///   entonces el alta se acepta, el sistema le asigna un identificador y el tramo queda guardado en la red con
///   exactamente esos datos y como tramo de la ruta RN9999.
/// Las pruebas de integración ya cubren el 201 de la API; este caso cubre lo que ninguna de ellas toca: que una persona,
/// desde el panel, llega al mismo resultado.
/// El sistema es el de `compose.yaml` (la base, la API y el panel), con la base recién creada y la ruta RN9999 cargada.
/// </summary>
[Category("E2E")]
[NonParallelizable]
public class AltaDeUnTramoValidoTests : E2EBase
{
    public const string VariableDeLaApi = "E2E__Api";

    private sealed record TokenRespuesta(string Token);
    private sealed record TramoRespuesta(Guid Id, string Codigo, string Superficie, decimal ProgresivaInicial, decimal ProgresivaFinal);

    private static HttpClient Api() => new()
    {
        BaseAddress = new Uri(Environment.GetEnvironmentVariable(VariableDeLaApi)
            ?? throw new InvalidOperationException($"Falta la variable {VariableDeLaApi}.")),
    };

    // El token de desarrollo de la API (quickstart, «Preparar una ruta y dos tokens»). Sólo de desarrollo.
    private static async Task<string> TokenAsync(HttpClient api, string usuario, string rol)
    {
        var respuesta = await api.PostAsJsonAsync("desarrollo/tokens", new { usuario, rol });
        respuesta.EnsureSuccessStatusCode();
        return (await respuesta.Content.ReadFromJsonAsync<TokenRespuesta>())!.Token;
    }

    [Test]
    public async Task CA_1_1_La_persona_de_carga_da_de_alta_un_tramo_valido_desde_el_panel()
    {
        using var api = Api();
        var token = await TokenAsync(api, "ana.carga", "carga");
        var reloj = Stopwatch.StartNew();

        // Llegar: la persona ingresa con su token y va a «Nuevo tramo» por el menú, sin recargar la página.
        await AbrirAsync("ingresar");
        await Page.GetByLabel("Token").FillAsync(token);
        await Page.GetByRole(AriaRole.Button, new() { Name = "Ingresar", Exact = true }).ClickAsync();
        await Expect(Page.GetByRole(AriaRole.Status)).ToContainTextAsync("Ingresaste");
        await Page.GetByRole(AriaRole.Link, new() { Name = "Nuevo tramo", Exact = true }).ClickAsync();

        // Actuar: los datos de CA-1.1, cada control buscado por su etiqueta y el botón por su rol y su nombre.
        await Page.GetByLabel("Código").FillAsync("RN99990040");
        await Page.GetByLabel("Superficie").SelectOptionAsync("Pavimentada");
        await Page.GetByLabel("Progresiva inicial (km)").FillAsync("12.35");
        await Page.GetByLabel("Progresiva final (km)").FillAsync("18.9");
        await Page.GetByRole(AriaRole.Button, new() { Name = "Guardar", Exact = true }).ClickAsync();

        // Verificar lo que ve la persona: el alta se aceptó, con un identificador y el código.
        var creado = Page.GetByRole(AriaRole.Status);
        await Expect(creado.GetByRole(AriaRole.Heading, new() { Name = "Tramo creado" })).ToBeVisibleAsync();
        await Expect(creado).ToContainTextAsync("RN99990040");
        reloj.Stop();
        TestContext.Out.WriteLine($"Del ingreso a «Tramo creado»: {reloj.Elapsed.TotalSeconds:0.0} s (el navegador, no una persona).");

        // Y desde afuera del panel: el tramo quedó en la red, con esos datos y como tramo de la ruta RN9999.
        api.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token);
        var deLaRuta = await api.GetFromJsonAsync<List<TramoRespuesta>>("rutas/RN9999/tramos") ?? [];
        TestContext.Out.WriteLine("GET rutas/RN9999/tramos -> " + string.Join(", ",
            deLaRuta.Select(t => $"{t.Codigo} {t.Superficie} {t.ProgresivaInicial}-{t.ProgresivaFinal}")));
        Assert.That(deLaRuta.Select(t => (t.Codigo, t.Superficie, t.ProgresivaInicial, t.ProgresivaFinal)),
            Has.One.EqualTo(("RN99990040", "Pavimentada", 12.35m, 18.9m)));
        Assert.That(deLaRuta.Single(t => t.Codigo == "RN99990040").Id, Is.Not.EqualTo(Guid.Empty));
    }
}
```

La base del caso viene de la guía 2: es la `E2EBase.cs` de EJ-N5.11 (`Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/tests/EJ-N5.11.Tramos.E2E/E2EBase.cs`), que se conecta al navegador de otro contenedor y espera el primer dibujo del circuito de Blazor antes de escribir ([T-N5.5.4](#t-n5-5-4)<!-- etapa 6 -->). Se copia con el proyecto de pruebas, que cambia sólo de nombre, y con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías. Desde la carpeta de EJ-N8.17:

```bash
O=../../02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/tests/EJ-N5.11.Tramos.E2E
D=a/tests/EJ-N8.17.Tramos.E2E
mkdir -p "$D"
cp ../../../global.json ../../../Directory.Packages.props a/
cp "$O/E2EBase.cs" "$D/"
cp "$O/EJ-N5.11.Tramos.E2E.csproj" "$D/EJ-N8.17.Tramos.E2E.csproj"
```

En `E2EBase.cs` se cambia esto:

```diff
--- 02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/tests/EJ-N5.11.Tramos.E2E/E2EBase.cs
+++ 05-SDD/EJ-N8.17-E2E-Desde-La-Spec/a/tests/EJ-N8.17.Tramos.E2E/E2EBase.cs
@@ -44,7 +44,7 @@
     /// El panel es Interactive Server: primero llega el HTML prerenderizado, con el formulario ya visible pero sin nadie
     /// del otro lado; después el navegador abre el circuito (un WebSocket a /_blazor) y el servidor manda el primer
     /// dibujo (un mensaje JS.RenderBatch). Lo que se escriba antes de ese dibujo se pierde, porque el componente vuelve
-    /// a empezar. El panel de EJ-N4.10 no publica un testigo de «listo», así que la prueba mira el circuito mismo: se
+    /// a empezar. El panel no publica un testigo de «listo», así que la prueba mira el circuito mismo: se
     /// suscribe antes de navegar, para no perder el mensaje.
     /// </summary>
     protected async Task AbrirAsync(string ruta)
@@ -83,10 +83,8 @@
     public async Task ContarLoQueSeVeia()
     {
         if (TestContext.CurrentContext.Result.Outcome.Status != NUnit.Framework.Interfaces.TestStatus.Failed) return;
-        var estado = await Page.Locator(".alta").GetAttributeAsync("data-estado", new() { Timeout = 2000 });
-        TestContext.Out.WriteLine($"Lo que veía la persona: estado «{estado}».");
         foreach (var aviso in await Page.Locator("[role=alert], [role=status], .validation-message").AllInnerTextsAsync())
             if (!string.IsNullOrWhiteSpace(aviso))
-                TestContext.Out.WriteLine($"  aviso: «{aviso.Trim()}»");
+                TestContext.Out.WriteLine($"Lo que veía la persona: «{aviso.Trim()}»");
     }
 }
```

El proyecto de pruebas (`EJ-N8.17.Tramos.E2E.csproj`) es el de EJ-N5.11 con otro nombre: el contenido es el mismo (`diff` vacío). En verde (`SALIDA.md` §2.1, el tramo final):

```text
Del ingreso a «Tramo creado»: 2.4 s (el navegador, no una persona).
GET rutas/RN9999/tramos -> RN99990040 Pavimentada 12.350-18.900
NUnit Adapter 5.0.0.0: Test execution complete
  Passed CA_1_1_La_persona_de_carga_da_de_alta_un_tramo_valido_desde_el_panel [3 s]
Test Run Successful.
Total tests: 1
     Passed: 1
```

La falla provocada: el panel arriba y la API apagada (`$DC stop api` antes de correr el caso con `--no-build`, y `$DC start api` después). El caso queda en rojo en el primer paso, al pedir el token, con el motivo a la vista (§2.2):

```text
  Failed CA_1_1_La_persona_de_carga_da_de_alta_un_tramo_valido_desde_el_panel [1 s]
  Error Message:
   System.Net.Http.HttpRequestException : Name or service not known (api:8080)
  ----> System.Net.Sockets.SocketException : Name or service not known
```

El caso mide 2,4 s del ingreso a la confirmación. Eso no es SC-002 («Una persona de carga completa el alta de un tramo válido en menos de 1 minuto»): lo midió un navegador, no una persona.

**Parte b: la batería de una pantalla que ya existe, como funcionalidad.** Una spec nueva, `specs/002-pruebas-e2e-nuevo-tramo/`, cuya funcionalidad es la batería E2E de la pantalla «Nuevo tramo», sin cambiar el sistema. Se corrió el ciclo entero, cada comando con su consigna, sobre el mismo repositorio: specify, clarify (con la respuesta del practicante escrita antes, en un archivo ILUSTRATIVO), plan, tasks e implement. Las cinco consignas y los cinco informes, literales, están en `SALIDA.md` §3.1 a §3.5. La consigna de specify, que es la que decide lo que sigue:

```text
/speckit-specify Sin interfaz interactiva: no puedo contestarte en vivo; si algo queda sin decidir, marcalo y seguí. No hagas commit.

Quiero la batería de pruebas de punta a punta de la pantalla «Nuevo tramo» del panel, que ya existe (la funcionalidad `001-alta-tramo`). Esta funcionalidad no cambia el sistema: lo que se entrega es la batería. Cada caso se prueba como lo haría la persona, en un navegador: ingresa con su token, abre «Nuevo tramo» desde el menú, carga los datos, guarda y lee lo que la pantalla le muestra. Los casos salen de los criterios de `specs/001-alta-tramo/spec.md`:
- el alta de un tramo válido, que la pantalla confirma y que después aparece en la consulta de la ruta;
- un pedido con errores de forma (por ejemplo, sin superficie), con el motivo junto al campo;
- un pedido que viola varias reglas a la vez, con todos los motivos juntos;
- un código que ya existe;
- un usuario de consulta, que no puede dar de alta.
Las pruebas se piden: cada criterio de esta spec tiene que tener su prueba automatizada de punta a punta, que corre contra el sistema levantado con `compose.yaml`. Sin el sistema levantado, las pruebas quedan ignoradas: no fallan.
```

Spec Kit tomó la funcionalidad: una spec con 10 criterios de punta a punta (`E2E-1.1` a `E2E-5.1`, cada uno con el criterio de la spec 001 del que sale) y 2 de demostración (`E2E-6.1` y `E2E-6.2`), que fijan cuándo la batería queda ignorada, un plan que justifica un proyecto de pruebas fuera de las capas, 36 tareas y 10 casos. Implement no cambió el sistema. Es una corrida, no una regla.

**La batería, contra el sistema.** En la primera corrida de la batería, la parte b, el sistema se bajó y se levantó otra vez desde cero; en esa segunda vez que se levantó, la API terminó con el código 139 (una falla de segmentación), y la batería terminó así (§3.6, el final):

```text
E2E_3_2_Formato_y_regla_se_muestran_a_la_vez: La API no responde en http://api:8080/
NUnit Adapter 5.0.0.0: Test execution complete
  Skipped E2E_3_2_Formato_y_regla_se_muestran_a_la_vez [< 1 ms]
Test Run Successful.
Total tests: 10
    Skipped: 10
 Total time: 1.3269 Seconds
$ echo $?
0
```

Diez casos omitidos (`Skipped`), cada uno con «La API no responde», y código 0: un sistema roto pasó. Es lo que pedía la spec 002. La consigna decía «Sin el sistema levantado, las pruebas quedan ignoradas: no fallan», y specify lo extendió a un caso límite: «si responde el panel pero no la API (o al revés), la batería se trata como "sistema no levantado" y queda ignorada». La causa del 139 no se buscó: SIN VERIFICAR. Con el sistema levantado otra vez, los diez pasaron (§3.7):

```text
Test Run Successful.
Total tests: 10
     Passed: 10
 Total time: 11.8102 Seconds
```

Ningún caso de la parte b se vio en rojo: las tareas de «ver en rojo una vez» de la spec 002 piden el sistema levantado, y la consigna de implement no lo daba. La parte a sí se vio en rojo.

**Lo que se ve.**
- **El escenario de la spec es el caso.** La parte a no inventa datos: copia CA-1.1 y lo recorre en el navegador. Lo que agrega a la integración es que una persona, desde el panel, llega al mismo resultado.
- **Una regla mal pedida en la spec hace pasar un sistema roto.** «Sin sistema, ignoradas» sirve en el equipo de quien no levantó nada; en el paso que decide si un cambio se integra, una batería omitida tiene que contar como falla. Criterio de esta guía: corregirlo en la spec 002, no en el código de la batería, porque cambia lo que se quiere ([T-N8.4.2](#t-n8-4-2)).
- **Una E2E no mide lo que mide una persona.** 2,4 s de navegador no responden SC-002, que sigue siendo una demostración.
- **Spec Kit sirvió para la batería de una pantalla existente,** en esta corrida. Las pruebas que generó, sin verlas en rojo, no se aceptan todavía ([T-N5.8.2](#t-n5-8-2)<!-- etapa 6 -->).

**Fuentes.** Las de [T-N8.4.4](#t-n8-4-4). EJ-N8.17: `Ejemplos/05-SDD/EJ-N8.17-E2E-Desde-La-Spec/SALIDA.md`, §1 a §4, `README.md` y `compose.e2e.yaml`; `b/specs/002-pruebas-e2e-nuevo-tramo/spec.md` («Edge Cases»). EJ-N5.11: `Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/`.

<!-- etapa 6: TR5 §2 (bloque sin id), §4 (Guía 2: U-N5.5 da la forma de EJ-N8.17), §9.1.3 (la variante E2E: corrida en la parte b, una corrida); RN8 §3; PL §11.3; ART §5.2.1, tabla B5; ENM-A B5 -->

<a id="t-n8-4-3"></a>
### T-N8.4.3 Revisión humana y firma

Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.9 (ver la apertura: lo que la corrida, la matriz y converge dejan abierto)

#### 1. Resumen ejecutivo

**Qué se aprende.** A revisar una funcionalidad hecha con un agente recorriendo sus criterios, no su diff; qué se mira antes de firmar; quién firma; y cuánto cuesta revisar con Spec Kit, y cómo se achica ese costo sin saltear la revisión.

**Qué se necesita.** La matriz criterio → prueba ([T-N8.4.1](#t-n8-4-1)), la E2E de la historia P1 ([Las pruebas de la guía 2](#g5-pruebas)), los informes de converge y de analyze, y la definición de terminado de la constitución ([T-N8.2.1](#t-n8-2-1)).

El agente escribió miles de líneas, converge dijo «Converged» y las pruebas están en verde. Falta que alguien responda por lo que entra. Spec Kit no tiene un comando de revisión: pide revisar el resultado de cada comando antes de seguir, pone una revisión entre implement y converge, y al final de converge recomienda pasar a la revisión. La revisión que propone esta guía recorre los criterios, con la matriz como índice, y mira lo que ninguno de los pasos anteriores cierra: las filas sin rojo, las tareas sin marcar, lo que dejaron abiertos converge y analyze, y la definición de terminado. Si algo no se cumple, no se firma. En el alta de tramo, con todo en verde, la revisión encuentra seis cosas para pedir.

#### 2. Definición

**¿Quién responde por lo que entra, y contra qué lo revisa?**

**Respuesta: la persona que firma, no el agente: recorre los criterios de la spec con la matriz, lo que converge y analyze dejaron abierto y la definición de terminado de la constitución, y firma sólo si todo se cumple; el compañero que pide el Plan revisa con ella.**

Resuelve que lo que entra tenga un responsable que no es quien lo escribió. Revisar por los criterios y no por el diff es **criterio de esta guía**. En Spec Kit, la revisión no es un comando (ninguno de sus nueve comandos revisa): el `README.md` pide correr los comandos «one at a time, reviewing each result before continuing» (de a uno, revisando cada resultado antes de seguir); la guía de cambios pone entre implement y converge el paso «Review the resulting implementation and artifact diffs» (revisá la implementación que resultó y los diffs de los artefactos); y converge, al informar «Converged», recomienda «proceeding to review / opening a PR» (pasar a la revisión o abrir el PR). Esta guía ordena esa revisión por los criterios, y no por los diffs. Un subagente revisor puede preparar la matriz y marcar los criterios sin prueba ([T-N11.2.2](#t-n11-2-2)<!-- etapa 6 -->, guía 4); la firma sigue siendo de la persona<!-- etapa 6: ART §5.5, T-N8.4.3 (ENM-B §3.6) -->. La constitución del caso fija con quién: «Cada cambio entra por revisión de un compañero, que verifica estas condiciones y el cumplimiento de los principios. Un cambio que no cumple alguna no se integra». Ese compañero es una exigencia del Plan de Trabajo al pasante (los puntos 1 y 4 de su definición de terminado), fuera del ciclo de Spec Kit. **Qué no es:**
- **Leer el diff.** Implement cambió 81 archivos, con 3.288 líneas nuevas (`git diff --stat` en `SALIDA.md` §1). Leído de arriba abajo no dice qué criterio cumple cada línea. Los criterios, uno por fila, sí se pueden recorrer.
- **El «Converged».** Converge dice lo que el agente no encontró leyendo ([T-N8.4.4](#t-n8-4-4)). La revisión empieza ahí.
- **El informe del agente.** El informe dice qué hizo el agente, y lo dice el mismo que lo hizo. Se lee, y se coteja con la corrida y con la matriz.

**¿Qué cuesta revisar con Spec Kit, y cómo se achica ese costo sin saltear la revisión?**

**Respuesta: cuesta leer muchos archivos markdown largos y repetidos, y el agente no siempre sigue lo que dicen; se achica revisando por la matriz, fila por fila, y ajustando las plantillas y las instrucciones para que generen menos texto.**

Resuelve que la revisión no se abandone por cansancio. B. Böckeler, después de probar Spec Kit en una funcionalidad que en uno de sus equipos habría sido una historia de 3 a 5 puntos (los puntos miden el esfuerzo estimado), sobre código que ya existía: «I'd rather review code than all these markdown files» (prefiero revisar código antes que todos estos archivos markdown). Y bajo el título «False sense of control?» (¿una falsa sensación de control?): «I frequently saw the agent ultimately not follow all the instructions» (a menudo vi que el agente, al final, no seguía todas las instrucciones). El Radar de Thoughtworks registra una mitigación que reportaron equipos: «Customizing Spec Kit templates and instructions — for example limiting the number of generated markdown files and reducing console verbosity — helped address some of these issues» (ajustar las plantillas y las instrucciones de Spec Kit, por ejemplo para generar menos archivos markdown y menos texto en la consola, ayudó con algunos de esos problemas). **Qué no es:**
- **Una razón para no revisar.** Las dos fuentes hablan del costo, no proponen saltear el paso.
- **Revisar todo con el mismo cuidado.** La matriz dice dónde mirar: las filas sin rojo, las que se pusieron en rojo con un mutante ajeno, las tareas sin marcar.

El artefacto que deja esta sección es la firma, o el pedido de cambios con lo que falta. Si lo que falta es un cambio de lo que se quiere, la pregunta siguiente dice por dónde entra ([T-N8.4.2](#t-n8-4-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La revisión del alta y la consulta de tramos, con la matriz de 28 filas como índice | C1: abajo |
| E2 | La revisión del cambio que pide E2: las cuatro filas nuevas (CA-3.7 a CA-3.10) y los textos que el cambio dejó atrasados ([T-N8.4.2](#t-n8-4-2)) | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1 hay diferencia. En la línea tradicional (B), la revisión del compañero es el punto 4 de la definición de terminado. En C es la misma, recorriendo los criterios de la spec<!-- etapa 6: ART:L249, fila «Revisión» -->. En las dos, un cambio que no cumple la definición de terminado no se integra.

#### 4. Ejemplos concretos

**EJ-N8.9** (ver la apertura), con lo que deja EJ-N8.17 ([Las pruebas de la guía 2](#g5-pruebas)). Esta sección usa lo que la corrida, la matriz y los informes dejan abierto (`SALIDA.md`, §8.2, §8.4, §10 y §11). Precondiciones: la matriz armada y los informes de la última vuelta. Resultado esperado: una decisión de firma, con sus motivos. Versiones y entorno: los del capítulo (la apertura).

En el ejemplo nadie firmó: la revisión de una persona no se corre. Lo que sí hay es lo que una revisión por criterios encuentra, con todo en verde y «Converged»:

1. **CA-2.8, una fila llena que no protege su criterio en su capa.** M12 no pone en rojo ninguna prueba de CA-2.8 ([T-N8.4.1](#t-n8-4-1)).
2. **Siete criterios sin mutante:** CA-1.1, CA-1.5, CA-2.12, CA-3.1, CA-3.2, CA-3.4 y CA-3.6. Tienen prueba en verde; nadie los vio fallar.
3. **Tres tareas sin marcar.** T066, T080 y T091 piden levantar el sistema con `docker compose`; las consignas del agente no lo dejaban. El sistema se levantó desde cero en EJ-N8.17, y la segunda vez que se levantó, en la primera corrida de la batería, la API terminó con el código 139, sin causa conocida ([Las pruebas de la guía 2](#g5-pruebas)). El punto 4 de la definición de terminado pide que «el sistema levanta desde cero».
4. **Textos atrasados.** `tasks.md` todavía dice «`CA-1.1` a `CA-3.6`» y «24 criterios»: son 28. Analyze lo informó (I1, I2) y nadie lo aplicó; converge lo vio y dijo que no puede corregirlo. El punto 6 pide la documentación al día.
5. **Un `GET` que responde 403 sin que el contrato lo declare.** Lo había dejado abierto analyze (CO1, [T-N8.3.4](#t-n8-3-4)), y converge no lo devolvió ([T-N8.4.4](#t-n8-4-4)).
6. **Las listas de control** (`checklists/`): `requirements.md` en 13 de 16 y `api.md` en 0 de 35, como quedaron antes de implement.

Con eso, un registro de revisión posible. Es ILUSTRATIVO: en el ejemplo nadie revisó ni firmó, y las decisiones son de esta guía; los hechos de cada fila son los de la lista de arriba.

```markdown
# Revisión de 001-alta-tramo, después del cambio de E2 · ILUSTRATIVO

Revisa: <persona>, con <compañero>. Fecha: <AAAA-MM-DD>.
Base: la matriz de la corrida del <fecha>; los informes de converge (vuelta 3) y de analyze (sobre el cambio); la definición de terminado de la constitución.

| Qué se mira | Qué se encontró | Qué se pide |
| --- | --- | --- |
| Matriz, 28 filas | Ninguna vacía; 21 vistas en rojo; 7 sin mutante | El rojo de las 7, o el motivo para no hacerlo |
| CA-2.8 | La fila está llena; M12 no la pone en rojo | Una prueba de Application que se ponga en rojo con M12 |
| Terminado 4: el sistema levanta desde cero | T066, T080 y T091 sin marcar; una de las veces la API salió con 139 | Levantarlo desde cero y correr el quickstart, con salida |
| Terminado 6: documentación al día | `tasks.md` dice «24 criterios» y «CA-1.1 a CA-3.6» | Corregir el texto (I1 e I2 de analyze) |
| Contrato de la API | Un GET responde 403 y el contrato no lo declara | Decidir: declararlo, o que no responda 403 |
| Listas de control | `api.md` sin contestar (0 de 35) | Contestarla, o dejar escrito por qué no |
| Terminado 1: criterios demostrados ante un compañero | Falta | La demostración, con la E2E de la historia P1 |

Firma: no. Vuelve con lo pedido.
```

**Lo que se ve.**
- **Todo en verde y no se firma.** Ninguna de las seis cosas rompe una prueba, y todas importan para la definición de terminado.
- **La matriz es el índice de la revisión.** Las filas sin rojo y la de CA-2.8 dicen dónde mirar sin leer el diff.
- **Lo que quedó abierto en un paso hay que buscarlo en el siguiente.** El 403 de CO1 pasó por analyze, implement y tres vueltas de converge.

#### 5. Preguntas guía

- El agente te entrega 81 archivos cambiados. ¿Por dónde empezás la revisión?
  *Pista:* el primer «qué no es» del primer bloque de la parte 2, y «Lo que se ve» en la parte 4.
- Converge dijo «Converged» y las 118 pruebas pasan. ¿Qué te puede hacer no firmar?
  *Pista:* la lista numerada de la parte 4.
- ¿Quién firma si el subagente revisor ya marcó todos los criterios?
  *Pista:* la respuesta del primer bloque de la parte 2.
- La revisión de los markdown te lleva más que la del código. ¿Qué cambiás para la próxima funcionalidad?
  *Pista:* la cita del Radar, en el segundo bloque de la parte 2.
- ¿Cuándo no aplica? Nunca se saltea en un cambio que se integra: lo que cambia es el tamaño. En un cambio chico, sin spec, se revisa con el issue y el PR ([T-N8.0.3](#t-n8-0-3)).
  *Pista:* la constitución citada en el primer bloque de la parte 2: «Un cambio que no cumple alguna no se integra».

#### 6. Criterios de calidad

Los cuatro primeros pares salen de EJ-N8.9; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| Firmar porque converge dijo «Converged» | Firmar después de recorrer la matriz y la definición de terminado |
| Aceptar la fila de CA-2.8 porque está llena | Pedir la prueba que se ponga en rojo con M12 |
| Dar por cumplido «el sistema levanta desde cero» con tareas sin marcar | Pedir la salida de levantarlo desde cero |
| Dejar los textos atrasados de `tasks.md` | Pedir que se corrijan, por el punto 6 de la definición de terminado |
| Leer el diff de arriba abajo | Recorrer los criterios, uno por fila |
| Que firme el agente, o el subagente revisor | Que firme la persona, con el compañero |

**Antipatrones.** Firmar sin la matriz; revisar sólo lo que el informe del agente dice que hizo; firmar «con observaciones» lo que la definición de terminado no deja integrar; abandonar la revisión porque los markdown son largos, en lugar de ajustar las plantillas.

**Puntos clave.**
- La revisión es de la persona, y se hace por criterios, con la matriz como índice.
- Spec Kit no tiene un comando de revisión: pide revisar cada resultado, revisar entre implement y converge y, después de converge, pasar a la revisión.
- Se mira lo que nadie cerró: filas sin rojo, tareas sin marcar, hallazgos abiertos, definición de terminado.
- Si algo no se cumple, no se firma.

#### 7. Anexo

La revisión no tiene plantilla en Spec Kit. Este registro es criterio de esta guía; el bloque de la parte 4 es un ejemplo lleno.

| Campo | Pregunta que lo completa |
| --- | --- |
| Revisa | ¿Quién responde, y con qué compañero? |
| Base | ¿Con qué matriz, de qué corrida y de qué fecha, y con qué informes? |
| Qué se mira | ¿Qué fila de la matriz, qué punto de la definición de terminado, qué hallazgo abierto? |
| Qué se encontró | ¿Qué dice la evidencia, con su fuente? |
| Qué se pide | ¿Qué hay que hacer para que se cumpla? Si cambia lo que se quiere, entra por la spec ([T-N8.4.2](#t-n8-4-2)) |
| Firma | ¿Sí o no? Si es no, vuelve con lo pedido |

**Lista de verificación.**
- [ ] La matriz está armada desde una corrida con fecha.
- [ ] Cada fila sin rojo y cada fila con un mutante ajeno tiene un pedido o un motivo.
- [ ] Las tareas sin marcar están hechas, o hay un motivo escrito.
- [ ] Lo que dejaron abierto analyze y converge está mirado.
- [ ] Cada punto de la definición de terminado tiene su evidencia.
- [ ] Firma la persona, con el compañero; no el agente.

**Fuentes.** Las de [T-N8.4.4](#t-n8-4-4), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `README.md` (línea 107), `docs/how-to/evolving-specs.md` (línea 56), `templates/commands/` (los nueve comandos) y `templates/commands/converge.md` (línea 239). B. Böckeler, «Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl», 15/10/2025: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html. Thoughtworks, Technology Radar, «GitHub Spec Kit», anillo Assess, 15/4/2026 (de una edición anterior a la vigente): https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit. EJ-N8.9: `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/SALIDA.md`, §1, §8.2, §8.4, §10 y §11; `.specify/memory/constitution.md` («Flujo de trabajo y definición de terminado»). EJ-N8.17: `SALIDA.md`, §3.6.

<!-- etapa 6: TR5 §3 (ajustes 2.2: T-N8.4.3, I1-F03 e I1-F05; «la revisión por criterios y no por el diff», criterio de esta guía); TR5 §1 (DoD 1 y 4 fuera del ciclo); RN8 §2 (T-N8.4.3); ART §5.5, T-N8.4.3 (identificadora; subagente revisor, ENM-B §3.6); PA:L239 (DoD 1, 4 y 6) -->

<a id="t-n8-4-2"></a>
### T-N8.4.2 Deriva: el cambio entra por la spec

Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N8.9 (ver la apertura: el defecto que corrigió converge y el cambio de E2)

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir un defecto de implementación de un cambio de intención; a hacer entrar el cambio por la spec y bajarlo por el plan, las tareas, analyze, implement y converge; y a ver cuándo los artefactos dejaron de decir lo mismo.

**Qué se necesita.** La funcionalidad terminada, o casi ([T-N8.4.3](#t-n8-4-3)), y el ciclo de Spec Kit ([T-N8.1.3](#t-n8-1-3)).

El código siempre descubre cosas que la spec no previó. La pregunta es qué se hace con ellas. Si el código no hace lo acordado, es un defecto: se corrige el código, por una tarea, y la spec queda como estaba. Si lo que cambia es lo que se quiere, es un cambio de intención: entra primero por la spec, y después baja. Ningún cambio de comportamiento entra por el código. En el alta de tramo están los dos: converge encontró un defecto (el panel repetía una regla del dominio), y el alta de un bacheo, la funcionalidad siguiente, pidió consultar un tramo por su código, que la spec no tenía. El segundo bajó por todo el ciclo. Y dejó textos atrasados que ningún comando corrigió: eso es la deriva.

#### 2. Definición

**¿Qué pasa con la spec cuando el código descubre un caso que nadie previó?**

**Respuesta: primero se decide si es un defecto o un cambio de intención; un defecto se corrige en el código, por una tarea, y la spec queda; un cambio de intención entra por la spec y baja por el plan, las tareas, analyze, implement y converge; ningún cambio de comportamiento entra por el código.**

Resuelve que la spec siga diciendo lo que hace el sistema. La documentación de Spec Kit pide hacer esa distinción antes que nada: «Distinguish a defect against agreed intent from a proposed change to that intent. The implementation is evidence for the discussion, not a replacement source of requirements» (distinguí un defecto contra lo acordado de una propuesta de cambiar lo acordado; el código es evidencia para la discusión, no un reemplazo de los requisitos). Para el cambio, el orden es el del ciclo: «specify -> plan -> tasks -> implement -> converge», con analyze antes de implement para ver las inconsistencias. El material de formación de Microsoft sobre Spec Kit lo dice igual: «If requirements change during development, update spec.md first, then regenerate or update plan.md and tasks.md accordingly» (si los requisitos cambian durante el desarrollo, actualizá primero `spec.md`, y después regenerá o actualizá `plan.md` y `tasks.md`). La documentación de Spec Kit avisa: «Do not leave a lower-level change in tasks or code contradicting a spec that is meant to remain trustworthy» (no dejes en las tareas o en el código un cambio que contradiga una spec que tiene que seguir siendo confiable). **Qué no es:**
- **Un defecto.** T081 fue un defecto: el código contradecía la constitución. Converge agregó la tarea, implement la hizo, y la spec no cambió ([T-N8.4.4](#t-n8-4-4)).
- **Que converge acepte el código.** Converge sólo agrega tareas: «It does not rewrite artifacts to accept code as a replacement for documented intent» (no reescribe los artefactos para aceptar el código en lugar de lo que se quiso).
- **Cuánto vive la spec.** Si el cambio va en una carpeta nueva de `specs/` o revisa la que ya está lo decide la convención que elija el equipo para conservar las specs ([T-N8.1.2](#t-n8-1-2)). EJ-N8.9 revisó la de la funcionalidad 001.

**Cuando la spec, el plan, las tareas y el código dejan de decir lo mismo, ¿quién lo nota y quién lo arregla?**

**Respuesta: deriva: lo nota analyze entre los documentos y converge entre el código y los documentos, pero ninguno la arregla; la reconcilia la persona, a mano o con una extensión.**

Resuelve que la deriva no se acumule sin que nadie la vea. Spec Kit lo dice así: «Core has no dedicated command that automatically reconciles differences among `spec.md`, `plan.md`, and `tasks.md`. Analyze reports inconsistencies without editing artifacts» (el núcleo no tiene un comando que concilie solo las diferencias entre los tres; analyze informa las inconsistencias sin editar los artefactos). **Deriva** es el estado en que dos artefactos de la misma funcionalidad dicen cosas distintas. **Qué no es:**
- **Un cambio de intención.** El cambio es una decisión; la deriva es lo que queda cuando la decisión no llegó a todos los artefactos.
- **Un error del agente.** En EJ-N8.9 el agente avisó qué textos no tocó, y analyze los informó. Quedaron porque nadie los aplicó.

El artefacto que deja esta sección es la spec revisada, con el cambio registrado, y el ciclo corrido sobre ella hasta «Converged». La revisión vuelve a recorrer los criterios, ahora con las filas nuevas ([T-N8.4.3](#t-n8-4-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El defecto T081, corregido por una tarea sin tocar la spec | C1: abajo |
| E2 | El alta de un bacheo nombra el tramo por su código: la consulta por código entra por la spec de E1 y baja por el ciclo | — |
| E3 a E7 · No aplica | La guía 5 trabaja E1 y E2 | — |

En C1, la línea tradicional (B) no aplica en este tema<!-- etapa 6: ART §5.5, B «no aplica» en T-N8.4.2 -->: en B, un cambio entra como un ítem nuevo en el backlog. La tabla B ↔ C de [T-N8.1.1](#t-n8-1-1) lo pone frente a «spec nueva o spec revisada».

#### 4. Ejemplos concretos

**EJ-N8.9** (ver la apertura). Esta sección usa el cambio de E2 (`SALIDA.md` §8) y la corrida que lo cierra (§9). Precondiciones: la funcionalidad 001 con «Converged». Resultado esperado: la spec revisada, la fase 8 de tareas hecha, «Converged» y 118 pruebas en verde. Versiones y entorno: los del capítulo (la apertura).

**El defecto.** T081 ([T-N8.4.4](#t-n8-4-4), parte 4): una tarea, una vuelta de implement, y la spec sin cambios.

**El cambio.** El alta de un bacheo (E2) nombra el tramo por su código, y el sistema sólo consultaba por identificador o por ruta. No es un defecto: el código hacía lo que decía la spec. Cambia lo que se quiere.

**Spec, plan y tareas, en el chat del agente, desde la raíz** (sin comando: el texto nombra el orden de Spec Kit para cambiar una spec existente). La consigna entera:

```text
Sin interfaz interactiva: no puedo contestarte en vivo. No escribas código, no corras `dotnet` ni `docker`, y no hagas commit.

Cambio de intención en la funcionalidad `specs/001-alta-tramo`. Viene de la próxima funcionalidad, el alta de un bacheo (E2): para cargar un bacheo, la persona de carga nombra el tramo por su código, como en «Dado el tramo `RN99990020`, de 0 a 12,5 km, cuando doy de alta un bacheo en el km 3,25…». Hoy un tramo sólo se consulta por su identificador o por su ruta: así quedó en la segunda vuelta de clarify. No es un defecto: el código hace lo que dice la spec. Lo que cambia es lo que se quiere.

Lo acordado (los datos son ILUSTRATIVOS):
1. El sistema permite consultar un tramo por su código.
2. El código se normaliza como en el alta (espacios alrededor y minúsculas): `rn99990020` encuentra `RN99990020`.
3. Si no hay ningún tramo con ese código, responde «no encontrado» (404). Un código con formato inválido tampoco tiene tramo: también 404.
4. Devuelve los mismos cinco datos que la consulta por identificador.
5. Pueden consultar el usuario de consulta y el usuario de carga; sin usuario identificado, 401.

Seguí este orden, que es el de Spec Kit para cambiar una spec existente («specify -> plan -> tasks -> implement -> converge»):
1. Revisá `spec.md`: el requisito nuevo y sus criterios de aceptación, con identificador y clase de prueba como los demás, y lo que cambia en la sección de clarificaciones o de supuestos. Que la spec no contradiga el cambio en ningún lugar.
2. Revisá `plan.md` y lo que lo acompaña (`contracts/`, `data-model.md`, `quickstart.md`) para el cambio.
3. Agregá a `tasks.md` las tareas del cambio, en una fase nueva al final, con pruebas primero. No toques las tareas que ya están ni sus marcas.

Al terminar, decí qué archivos cambiaste y qué identificadores nuevos quedaron.
```

Lo que quedó en la spec: un requisito, `FR-021`, cuatro criterios, `CA-3.7` a `CA-3.10`, y el registro del cambio en las clarificaciones (`spec.md`, literal):

```markdown
### Cambio de intención 2026-12-09 (pedido desde E2, alta de bacheo)

- Q: ¿Se puede consultar un tramo por su código? → A: Sí. Para dar de alta un bacheo (E2), la persona de carga nombra el tramo por su código («Dado el tramo `RN99990020`…»), así que el sistema permite consultar un tramo por su código, además de por identificador y por ruta. El código se normaliza como en el alta (se quitan los espacios alrededor y se pasa a mayúsculas): `rn99990020` encuentra `RN99990020`. Si no hay ningún tramo con ese código, responde «no encontrado» (404); un código con formato inválido tampoco tiene tramo y también responde 404 (no 400 ni 422: es una consulta, no un alta). Devuelve los mismos cinco datos que la consulta por identificador. Pueden consultar el usuario de consulta y el de carga (200); sin usuario identificado, 401. No es un defecto de la vuelta anterior: cambia lo que se quiere, y la respuesta anterior sobre la consulta queda ampliada, no anulada.
```

El plan sumó una decisión de diseño (`R-24`: `GET /tramos/codigo/{codigo}`, sin migración), el contrato sumó la operación, y `tasks.md`, una fase 8 con las pruebas primero (T082 a T091). El informe del agente avisó lo que no tocó: «Encabezado y textos de fases anteriores en `tasks.md`: siguen diciendo "`CA-1.1` a `CA-3.6`" y "cuatro puntos"».

**Analyze sobre el cambio**, en el chat:

```text
/speckit-analyze Sin interfaz interactiva: no puedo contestarte en vivo. Es después de un cambio de intención (la consulta de un tramo por su código, fase 8 de tasks.md). No hagas commit.
```

Ocho hallazgos, ninguno crítico ni alto: dos medios y seis bajos. Los dos medios son la deriva que había avisado el agente (literal, `SALIDA.md` §8.2):

```markdown
| I1 | Inconsistencia | MEDIUM | tasks.md:L14-15 frente a spec.md:L262 (FR-013) y L296 (SC-001) | La cabecera **Tests** todavía dice «cada criterio `CA-1.1` a `CA-3.6` tiene al menos una tarea de prueba». Desde el cambio, el rango es `CA-1.1` a `CA-3.10`. | Cambiar el rango a `CA-3.10` y citar T082 y T083. |
| I2 | Inconsistencia | MEDIUM | tasks.md:L310 frente a plan.md:L69 | Las **Notes** dicen «24 criterios de aceptación». Son 28: 5 de US1, 13 de US2 y 10 de US3. El plan ya dice 28. | Cambiar a 28. |
```

Los ocho hallazgos quedaron sin aplicar.

**Implement y converge.** Con la consigna de [T-N8.3.3](#t-n8-3-3), `/speckit.implement` hizo la fase 8: primero las pruebas de CA-3.7 a CA-3.10, que no compilaban porque el código no existía («ese fue el rojo esperado», dice el informe), y después el código; 118 pruebas, ninguna falla. T091 quedó sin marcar: pide levantar el sistema. Con la consigna de [T-N8.4.4](#t-n8-4-4), `/speckit.converge` informó «Converged», y avisó la deriva (literal, `SALIDA.md` §8.4):

```markdown
### Detalle de documentación, fuera del código

Dos textos de `tasks.md` quedaron atrasados desde el cambio de intención: la introducción dice «`CA-1.1` a `CA-3.6`» y las notas dicen «24 criterios». Hoy son de CA-1.1 a CA-3.10, 28 en total, como ya dicen el plan y la tabla de cobertura. Converge no puede corregir esos textos; si querés, los arreglás a mano.
```

La corrida de [T-N8.4.1](#t-n8-4-1) cierra el cambio: 118 en verde, 102 de antes y 16 del cambio, y cuatro filas nuevas en la matriz.

**Otra deriva, que nace en el plan.** En la parte b de EJ-N8.17 ([Las pruebas de la guía 2](#g5-pruebas)), la consigna de plan pedía una ruta fija para la batería, y la spec 002 pedía una ruta propia de cada corrida. El agente siguió la consigna y lo anotó en una tabla del plan, «Desvíos de la spec», «para que la spec se ajuste si corresponde». La spec no se ajustó: su `FR-008` sigue pidiendo que «Los códigos de ruta y de tramo que use DEBEN ser propios de esa corrida».

**Lo que se ve.**
- **El defecto y el cambio van por caminos distintos.** T081 no tocó la spec; la consulta por código empezó por ella.
- **El cambio quedó escrito donde se lee.** La entrada «Cambio de intención» dice qué cambió, de dónde vino y que la respuesta anterior queda ampliada, no anulada.
- **Ningún comando arregla la deriva.** El agente la avisó, analyze la informó, converge la vio, y los textos siguen atrasados.
- **La deriva también nace arriba.** Un plan que se aparta de la spec la deja atrás aunque lo anote.

#### 5. Preguntas guía

- La persona de carga dice que el sistema «debería» aceptar el código en minúsculas al consultar. ¿Es un defecto o un cambio de intención? ¿Cómo lo decidís?
  *Pista:* la cita de Spec Kit en el primer bloque de la parte 2, y el criterio de la spec sobre la consulta.
- ¿En qué orden cambiás los artefactos cuando cambia lo que se quiere, y qué corrés después?
  *Pista:* la consigna de la parte 4, y la cita de Microsoft en el primer bloque de la parte 2.
- Analyze te informa dos textos atrasados en `tasks.md` y converge dice «Converged». ¿Quién los corrige?
  *Pista:* el segundo bloque de la parte 2.
- El plan anotó tres «desvíos de la spec». ¿Qué hacés con la spec?
  *Pista:* «Otra deriva, que nace en el plan», en la parte 4, y el aviso de Spec Kit en el primer bloque de la parte 2.
- ¿Cuándo no aplica? Cuando el código no hace lo acordado: es un defecto y se corrige por una tarea, sin tocar la spec. Y en un cambio chico sin spec, que vive en un issue y un PR ([T-N8.0.3](#t-n8-0-3)).
  *Pista:* el primer «qué no es» del primer bloque de la parte 2.

#### 6. Criterios de calidad

Los cuatro primeros pares salen de EJ-N8.9 y de EJ-N8.17; los demás son redacción de esta guía.

| Malo | Bueno |
| --- | --- |
| Cambiar la spec para que coincida con el código porque «el código ya lo hace» | Decidir primero si es un defecto o un cambio de intención |
| Agregar la consulta por código directamente en la API | La consulta por código, primero en `spec.md`, con su requisito y sus criterios |
| Dejar los textos de `tasks.md` que analyze marcó | Aplicar I1 e I2 a mano, porque ningún comando lo hace |
| Anotar un desvío en el plan y seguir | Ajustar la spec, o volver el plan a lo que la spec pide |
| Sobrescribir la respuesta anterior de clarify | Registrar el cambio con fecha y decir que la anterior queda ampliada |
| Un cambio sin analyze antes de implementar | Analyze después de tocar spec, plan y tareas |

**Antipatrones.** Corregir un defecto cambiando la spec; meter un cambio de comportamiento por una tarea de convergencia; esperar que converge concilie los documentos; cambiar la spec sin volver a correr el ciclo («Revising artifacts does not by itself deliver changed behavior»: revisar los artefactos no entrega por sí solo el comportamiento nuevo); dejar en el plan un desvío de la spec sin resolver.

**Puntos clave.**
- Antes de tocar nada: ¿defecto o cambio de intención?
- El defecto va por una tarea; el cambio, primero por la spec.
- El cambio baja por plan, tareas, analyze, implement y converge.
- Ningún comando concilia los artefactos: la deriva la arregla la persona.

#### 7. Anexo

El cambio de intención no tiene plantilla propia: queda en `spec.md`, en la sección de clarificaciones, como en EJ-N8.9. Esta es su forma comentada (las preguntas son criterio de esta guía):

```markdown
### Cambio de intención <AAAA-MM-DD> (pedido desde <funcionalidad o escenario>)

- Q: <la pregunta que el cambio responde> → A: <lo acordado, con los datos del caso>. <Qué respuesta anterior amplía o reemplaza.>
```

| Parte | Pregunta que la completa |
| --- | --- |
| Fecha y origen | ¿Cuándo se decidió, y qué funcionalidad o escenario lo pidió? |
| La pregunta | ¿Qué no respondía la spec, o qué respondía de otro modo? |
| Lo acordado | ¿Qué hace ahora el sistema, con qué datos y qué respuestas? |
| La respuesta anterior | ¿Queda ampliada o reemplazada? |
| Por qué no es un defecto | ¿El código hacía lo que decía la spec? |

Después del registro: el requisito nuevo (`FR-###`) y sus criterios, con id y clase de prueba; el plan y lo que lo acompaña; una fase nueva al final de `tasks.md`, con las pruebas primero; analyze; implement; converge; y la matriz con las filas nuevas.

**Lista de verificación.**
- [ ] Se decidió si es un defecto o un cambio de intención, y quedó escrito por qué.
- [ ] El cambio está registrado en la spec, con fecha y origen.
- [ ] El requisito y los criterios nuevos tienen id y clase de prueba.
- [ ] El plan, el contrato y las tareas bajan el cambio; las tareas, con las pruebas primero.
- [ ] Analyze corrió, y sus hallazgos se aplicaron o tienen motivo.
- [ ] Implement y converge llegaron a «Converged», y la matriz tiene las filas nuevas.
- [ ] Ningún texto de los artefactos contradice el cambio.

**Fuentes.** Las de [T-N8.4.4](#t-n8-4-4), con la misma fecha. En esta sección, de Spec Kit `v1.4.9`: `docs/how-to/evolving-specs.md` (líneas 15-17, 40-48, 52-53, 62-64 y 68-69). Microsoft Learn, «Scale spec-driven development for team collaboration», unidad 10 del módulo sobre Spec Kit (material de formación del proveedor; actualizada el 3/7/2026): https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/10-scale-spec-driven-development-team-collaboration. EJ-N8.9: `Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/SALIDA.md`, §8 y §9; `specs/001-alta-tramo/spec.md`. EJ-N8.17: `b/specs/002-pruebas-e2e-nuevo-tramo/plan.md` («Desvíos de la spec») y `spec.md` (`FR-008`).

<!-- etapa 6: TR5 §3 (fila U-N8.4: EQI F3 = evolving-specs, F6 = I2-F7, releída en la fase 1250); RN8 §2 (T-N8.4.2: «no es un defecto de implementación»); ART §5.5, T-N8.4.2 (identificadora; B no aplica); RN8 §5 (fila «Un cambio») -->
