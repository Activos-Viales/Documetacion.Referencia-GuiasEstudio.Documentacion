| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N4 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera (L11, «Versión: 3.3»), §3.2 «Convenciones que no se rompen» (L265-L280) y §3.3 «Filtros de juicio que el uso dejó» (L282-L295); `Rule-Escalas-De-Juicio` §3.3 (L105-L125). Base: IA.Knowledge.Base @ 4947314, 2026-11-27 (`git log -1`) |
| Lo que cargué de ellas | Clase de ancla en cada afirmación y `C` sólo como pregunta (§3.2); «comportamiento no es restricción»: lo que hace hoy Lab-E2E es variable, lo que fija el Plan es restricción (§3.3); «qué dice el sistema cuando no pudo» como eje del inventario de estados (§3.3); P0–P3 de `002` §4 |

# N4 — Interfaz Blazor, diseño UI y flujo de usuario

## Índice

0. [Siglas de anclas](#0-siglas-de-anclas)
1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas (K14, K20)](#7-contradicciones-asignadas-k14-k20)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Preguntas abiertas](#11-preguntas-abiertas)
12. [Control de cambios](#12-control-de-cambios)

## 0. Siglas de anclas

Raíz `/vm_ext/workspaces/workspace-dev`. Rige además la tabla de `00-Nucleos-Y-Cohesion.md` §0 (`CT/`, `IN/`, `LD/`, `LE/`, `IDEA/`, `P:`, `S:`, `KB/`).

| Sigla | Ruta |
| --- | --- |
| `MU/` | `LE/src/MovilidadUrbana.Web/` |
| `DOC-UX` | `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md` (519 líneas) |
| `UXG` | `LD/Guides/UX-UI-Design/UX-UI-Guide/UX-UI-Guide.md` (1.714 líneas) |
| `IDEA` | `IDEA/Idea-Inicial-Ejemplo-Integrador.md` |
| `E:NN` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/NN_*.md` |
| `RD` | `LE/README.md` |
| `N10` | `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md` |
| `PC`, `PA` | `P:indexes/01_PLAN-CUERPO.md` y `P:indexes/02_PLAN-ANEXOS.md` |
| `TUS` | `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor` |
| `KB-PANEL` | `KB/Knowledge-Template-Blazor-Interactive-Server-Panel-De-Control.md` (2.091 líneas) |

Estados de los árboles, con `git log -1` del 2026-12-06: `LE` en `59399ba` (2026-10-27), atrasado respecto del indexado `1f02f40` (R3 §0); `LD` en `19fa5b9` (2026-11-27). Las URL de Microsoft Learn se citan con `?view=aspnetcore-10.0`, porque el Plan fija .NET 10 (`PC:L229`) y la página abre por omisión en la 11.0 (K3, R6 H8).

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N4 es un **derivado** de F6: «diseño ui y flujo de usuario» (`001:L36`) [E2]. Trata la pieza que el usuario toca, el panel web, y el recorrido que hace en ella. Se apoya en los tres focos:
- **A (N1):** el panel es un adaptador de entrada. Las reglas viven «en el centro, probadas sin base ni pantalla, compartidas por panel y API» (`PC:L230`) [E2], y la pantalla no las establece.
- **B (N7):** las historias con criterios «dado, cuando, entonces» (R1 §3, ítem 12) son la entrada del flujo de usuario.
- **C (N8):** el flujo y el inventario de estados son la especificación que distingue «una generación útil de una que produce solo el camino feliz» (`DOC-UX:L363`) [E2].

### 1.2 Capacidades del proyecto que cubre

| Capacidad (R1 §3) | Ancla | Lo que toma N4 |
| --- | --- | --- |
| 2. Blazor Interactive Server | `PC:L231`: «C# ejecutado en el servidor, conectado al navegador; apto para oficina, no funciona sin conexión» | Todo |
| 3. «cada caso de uso se expone y se prueba antes de su pantalla» | `PC:L232` | El orden: la pantalla llega después |
| 4. Autorización en el servidor por niveles | `PA:L249-L253` | Sólo la vista por nivel; la autorización es de N3 |
| 10. Aceptación y usabilidad | `PC:L344`: «usabilidad breve (alta de un tramo y un bacheo)» | La prueba de usabilidad |

Dos capacidades tocan la pantalla y **N4 no las cubre**; quedan declaradas en §6:
- **13. Trazabilidad de escritura:** «fecha (servidor) y autor (persona, nombre de cuenta), por panel, API o QGIS» (`PA:L261`) [E2]; el compromiso dice «fecha y autor desde la aplicación» (`PC:L178`) [E2]. Las escrituras del panel pasan por el caso de uso, y la definición de terminado pide «fecha y autor en toda escritura» (`PA:L239`, punto 5) [E2]. El registro es de N2 (U-N2.5) y la identidad del autor, de N3 (U-N3.6). Si el panel debe además **mostrar** fecha y autor, ninguna fuente abierta lo dice: va a §11.
- **15. Documentación de usuario:** «guía de usuario por nivel» (`PC:L345`) [E2]. Ninguna unidad de N4 la trata, y el mapa no la asigna a ningún núcleo [E1: `grep -n -i 'usuario por nivel'` sobre `00-Nucleos-Y-Cohesion.md`, las fichas R1–R6 y `Nucleos/*.md` sólo la halla en N4 y en su refutación, 2026-12-06]. Se eleva a NI. N4 le ofrece como insumo los flujos `FLU-` y la vista por nivel (U-N4.2, U-N4.5).

### 1.3 Escenarios, contextos y actores

- **Escenarios:** E1 (alta de tramo con superficie y consulta de sólo lectura) y E2 (bacheo con valores de catálogo), que el Plan pide demostrar (`PA:L205-L207`) [E2]; E5 (un toque crea el hallazgo, `IDEA:L118`) sólo en la unidad opcional.
- **Contextos:** C1 (método B o C); C2 (cliente: web Blazor Server o captura sin conexión), que es el que parte este núcleo; C5 (estado de carga del dato), que la pantalla debe mostrar.
- **Actores:** usuarios de consulta (nivel 1) y de carga (nivel 2), que son los del compromiso (`PC:L178`, «niveles 1 y 2»); analista y administrador quedan para la ampliación (`PA:L251-L252`).

### 1.4 Qué queda fuera

- La autorización y el ingreso del lado del servidor (cookie, identidad, políticas): N3.
- El componente de mapa Leaflet y la edición de geometría: N9. N4 entrega la interoperabilidad con JavaScript que lo aloja.
- Las suites bUnit, Playwright y Appium: N5. N4 entrega el flujo y los estados de los que salen sus casos.
- Personas, mapas de empatía y journey maps: DOC-UX los ubica en «Investigación y comprensión» (`DOC-UX:L75-L81`) y el Plan no la pide. Quedan como opcionales.

## 2. Voces de la comisión

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-WEB | Componentes, layouts, tokens CSS y patrones del template propio de Lab-E2E (`RD:L16-L24`) | Enseñar Bootstrap (`IN/Temario-Stack-Dot-NET.md:L273`) sin que ningún ejemplo existente lo use |
| V-UX | Flujo `FLU-` con ramas de error, inventario de estados, microcopy y heurísticas, desde DOC-UX | Un temario que trate la UI como «decoración aplicada al final» (`DOC-UX:L55`) |
| V-NET | Modo de render, circuito, ciclo de vida y JavaScript interop, con Microsoft Learn | Mezclar en la misma unidad Blazor Server y MAUI, que corren en lugares distintos |
| V-ACA | Orden de lo concreto (una página) a lo abstracto (flujo, estados); nivel por el Plan | UXG declara audiencia «profesionales y estudiantes universitarios avanzados (UTN)» (`UXG:L8`) [E2]: no se toma entera para noveles |
| V-QA | Que cada estado y cada rama del flujo tenga un caso de prueba posible | Accesibilidad declarativa, «indistinguible de no haber escrito nada» (`DOC-UX:L409`) |

**Desacuerdos y resolución:**
1. **¿Dónde va la validación del catálogo del bacheo (E2)?** V-UX quería el rechazo en el formulario; V-NET, en el Core. Se resuelve por el Plan: la regla vive en el centro y la comparten panel y API (`PC:L230`) [E4]. DOC-UX dice lo mismo: el flujo «describe cómo se opera una regla; no la establece» (`DOC-UX:L57`) [E2]. La pantalla muestra el rechazo; no lo decide.
2. **¿Biblioteca de componentes de terceros?** V-WEB y V-ACA: los ejemplos existentes no usan «librería de componentes ni framework de CSS» (`RD:L16`) [E2]. Se enseña sobre lo existente y Bootstrap queda opcional. Es criterio de esta comisión.
3. **¿Cuánta UX?** V-UX pedía journey maps y personas; V-ACA, lo mínimo. Se toma lo que el Plan exige: usabilidad breve de una tarea con un usuario de carga (`PA:L309`) [E4]. El flujo y los estados son esenciales porque el pedido los nombra (F6, `001:L36`) [E4]; que la prueba de usabilidad los necesite es criterio de esta comisión, no texto del Plan. Las heurísticas de Nielsen y el tiempo en tarea, que `PA:L309` no nombra, quedan complementarios. El resto es opcional.
4. **¿Accesibilidad WCAG obligatoria?** V-QA la quería esencial. Busqué «accesib» y «wcag» en los índices del Plan: tres coincidencias, ninguna sobre interfaz («accesible desde cualquier máquina», «base accesible desde QGIS», «red inaccesible») [E1: `grep -n -i 'accesib\|wcag' PC PA`]. Queda **complementaria** con dos criterios verificables de nivel A: 2.1.1 Teclado y 3.3.1 Identificación de errores (T-N4.7.4). La pregunta de si el organismo la exige va a la integración.
5. **MAUI.** V-NET pidió separarla; el segmentador la propuso como subtema condicionado a C2. Se toma una unidad aparte y opcional (§7.1).

## 3. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  H[Historia con criterios · N7] --> F[Flujo de usuario FLU-]
  F --> S[Inventario de estados]
  F --> P[Página Razor]
  RM[Modo de render Interactive Server y circuito] --> P
  C[Componente Razor: parámetros, eventos, binding] --> P
  P --> FO[Formulario y validación]
  P --> AS[Asistente de pasos]
  P --> DI[Diálogo de confirmación]
  P --> V[Vista por nivel]
  CU[Caso de uso expuesto y probado · N1, N3] --> FO
  ING[Ingreso · N3] --> V
  P --> JS[JavaScript interop por módulo aislado] --> MAP[Componente de mapa · N9]
  S --> U[Usabilidad breve y accesibilidad]
  FO --> U
  U --> T[Casos de prueba · N5]
  C2{C2: ¿sin conexión?} -.->|sí, opcional| M[Captura MAUI y Blazor Hybrid]
```

**Cadena de preguntas** (forma de N10 §3.1: cada respuesta deja el artefacto que usa la siguiente; caso conducido E1 → E2, N10 §3.5):

| # | Pregunta que identifica | Concepto | Qué no es | Artefacto que pasa |
| --- | --- | --- | --- | --- |
| 1 | ¿Dónde se ejecuta el C# de la pantalla y qué la mantiene conectada al navegador? | Modo Interactive Server y circuito | No es WebAssembly: no corre en el navegador | `App.razor` con `@rendermode` |
| 2 | ¿Qué pieza reutilizable se coloca dentro de otra, recibe datos por parámetro y avisa por evento lo que pasó? | Componente Razor | No es la página: la página también es un componente, pero con `@page` y ruta propia; un componente sin `@page` no tiene ruta (T-N4.1.2) | Componente con parámetros |
| 3 | ¿Qué pasos, decisiones y errores atraviesa el usuario de carga para dar de alta un tramo? | Flujo de usuario `FLU-` | No es el catálogo de pantallas (`DOC-UX:L403`) | Diagrama mermaid |
| 4 | ¿Qué ve la persona mientras espera, si no hay datos o si algo falla? | Inventario de estados | No es el mockup, que muestra un estado por vez (`DOC-UX:L93`) | Tabla de estados por pantalla |
| 5 | ¿Cómo se carga y se corrige un dato sin que la pantalla decida la regla? | Formulario con validación | No es la regla de negocio (`DOC-UX:L415`) | Formulario del tramo |
| 6a | ¿Cómo se parte un acto divisible en pasos que comparten lo cargado? | Asistente de pasos | No es una página por paso sin estado común | `Wizard` |
| 6b | ¿Cómo se pide a la persona una decisión antes de un acto que no se deshace? | Diálogo de confirmación | No es el aviso de reconexión, que «No es un modal» y no pide decisión (`MU/Components/Shared/ReconnectionNotice.razor:L2`) | `ConfirmAsync` |
| 7 | ¿Cómo refleja la pantalla lo que el servidor ya permite a cada nivel, para que nadie vea una acción que va a ser rechazada? | Vista por nivel | No es la autorización, que decide en el servidor (`PC:L232`); la vista sólo la refleja | Página con vista de consulta |
| 8 | ¿Cómo uso desde C# una biblioteca escrita en JavaScript? | JavaScript interop | No es manipular el DOM a mano ni llamar a una función global | Módulo JS aislado |
| 9 | ¿Cómo se comprueba, observando a un usuario de carga real, si completa el alta sin ayuda? | Prueba de usabilidad breve | No es la opinión de quien revisa (`DOC-UX:L388`) | Registro de la sesión de prueba |
| 10 | ¿Cómo se registra un hallazgo sin señal y sin detenerse? | Captura sin conexión | No es el panel en el teléfono: el panel no funciona sin conexión (`PC:L231`) | Pantalla de un toque |

Las preguntas son criterio de esta comisión (N10 §3.2): nombran la necesidad, discriminan con el vecino y encadenan. La 9 sigue a DOC-UX, que define la prueba moderada como «observar a alguien intentando completar una tarea real sin ayuda» (`DOC-UX:L117`) [E2]. Cada tema de §4 tiene además su propia pregunta identificadora.

## 4. Plan de unidades

Fichas de unidad y de tema según N10 §5.1 y §5.2. **Nivel** según N10 §5.4: esencial si lo necesita el compromiso de 60 h (`PC:L178`: «tramo con superficie; bacheo…; niveles 1 y 2…; API y panel en contenedores»); complementario si lo necesitan los Bloques 1 y 2; opcional si no. El Plan no reparte horas por tema, así que **no hay fuente para horas por unidad**. **Evaluación** según N10 §5.5: el punto de la definición de terminado que ejercita (`PA:L239`; el 3 dice «integración contra PostGIS antes de construir la pantalla») más la prueba de identificación.

**Ficha de tema** (N10 §5.2). Cada unidad trae sus temas en una tabla con lo que la ficha pide por concepto: qué es y qué resuelve, con fuente; qué no es; la pregunta identificadora, y al menos dos preguntas guía. La metodología y los ejemplos van por unidad, y la tabla de §5 asigna cada ejemplo a su tema. Las preguntas identificadoras son criterio de esta comisión (N10 §3.2); las que repiten una de §3 lo dicen con su número.

### 4.1 U-N4.1 — La página Blazor Interactive Server: render, circuito y componentes

- **Foco y escenarios:** derivado; E1, E2; C2 (web).
- **Objetivo:** crear una página con ruta que muestre y actualice datos en modo Interactive Server, y explicar qué le pasa si el circuito se corta.
- **Prerrequisitos:** U-N1.0 (el C# que el proyecto exige) y U-N1.3 (inversión e inyección de dependencias).
- **Nivel:** esencial (capacidad 2, `PC:L231`).
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.1.1 Modo de render y circuito | Microsoft define Interactive Server como «Interactive server-side rendering (interactive SSR) using Blazor Server», y dice: «Interactive Server components handle web UI events using a real-time connection with the browser called a circuit» (learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0, 2026-12-06) [E2]. Resuelve: interactividad sin escribir JavaScript | No es WebAssembly ni funciona sin conexión (`PC:L231`) | §3, pregunta 1 | ¿Qué conserva el formulario si el circuito se repone? (`DOC-UX:L389`); ¿dónde se declara el modo para toda la aplicación? |
| T-N4.1.2 Componentes Razor | Pieza de interfaz con parámetros, eventos, *data binding*, ciclo de vida, layouts y enrutamiento (`IN/Temario-Stack-Dot-NET.md:L227-L238`). Ejemplo: `Dialog` recibe parámetros y devuelve la decisión por un `EventCallback<bool> OnClose` (`MU/Components/Shared/Dialog.razor.cs:L18-L19`) [E2] | No es la página: la página es un componente con `@page`; un componente sin `@page` no tiene ruta | §3, pregunta 2 | ¿Qué dato entra por parámetro y qué evento sale?; ¿qué layout envuelve a la página y dónde se declara su ruta? |

- **Metodología:** B, escribir la página desde la historia; C, generarla desde la especificación del flujo (§4.2) y revisar contra él. Actividad: leer `App.razor` y `Program.cs` de dos ejemplos y señalar dónde se fija el modo.
- **Ejemplos:** EJ-N4.1 (HolaMundo), EJ-N4.2 (modo en MU), EJ-N4.4 (aviso de reconexión).
- **Evaluación:** terminado, punto 4 («el sistema levanta desde cero»); identificación: dada la pregunta 1 de §3, nombrar el modo y su vecino WebAssembly.

### 4.2 U-N4.2 — Flujo de usuario e inventario de estados

- **Foco y escenarios:** derivado (F6, «flujo de usuario»); E1, E2; C5.
- **Objetivo:** escribir en mermaid el flujo `FLU-` del alta de un tramo con sus ramas de error y la tabla de estados de su pantalla.
- **Prerrequisitos:** U-N7.3 (épicas, descubrimiento e historias con criterios de aceptación); U-N4.1.
- **Nivel:** esencial. El flujo de usuario lo pide el pedido (F6, «diseño ui y flujo de usuario», `001:L36`) [E4]. Que la usabilidad breve del alta (`PC:L344`) lo necesite como prerrequisito es criterio de esta comisión, no texto del Plan.
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.2.1 Flujo de usuario | «la secuencia de pasos, decisiones y estados que atraviesa una persona para alcanzar un objetivo, incluidas las ramas de error, de abandono y de reanudación» (`DOC-UX:L38`) [E2]; versionable en mermaid con identificador `FLU-` (`DOC-UX:L87`). Resuelve: especificar qué pasa, no sólo qué pantallas existen | No es el camino feliz único (`DOC-UX:L405`) ni el catálogo de pantallas (`DOC-UX:L403`) | §3, pregunta 3 | «¿Qué pasa si el usuario abandona el flujo a la mitad y vuelve mañana?» (`DOC-UX:L382`); «¿Puede `ACT-05` escribir un caso de prueba a partir de este documento sin preguntar nada?» (L384) |
| T-N4.2.2 Inventario de estados | DOC-UX exige seis: «vacío, cargando, con datos, error recuperable, error no recuperable y sin permiso» (`DOC-UX:L103`) [E2]. Lab-E2E declara diez valores en `SurfaceState` (`MU/Components/Shared/SurfaceState.cs:L12-L42`) [E2], y ninguno es «sin permiso» [E1: `grep -rn 'SinPermiso' LE/src` da 0 líneas en código C#]. El temario enseña los dos y su correspondencia; el hueco va al ejemplo A CONSTRUIR de vista por nivel (§4.5) | No es el mockup, que muestra un estado por vez (`DOC-UX:L93`) | §3, pregunta 4 | «¿Cada pantalla relevante tiene documentados sus seis estados mínimos, o solo el camino feliz?» (`DOC-UX:L381`); ¿a qué valor de `SurfaceState` corresponde cada uno de los seis, y cuál falta? |
| T-N4.2.3 Microcopy de error | Reglas de redacción de la interfaz; en el error, «el lugar donde el microcopy deja de ser cosmético»: «Error 409» y un mensaje que dice qué pasó y qué hacer «describen el mismo evento y producen dos productos distintos» (`DOC-UX:L105`) [E2]. Ejemplo existente de texto de estado: «Ninguna localidad coincide con el filtro.» (`MU/Components/Pages/Localidades.razor.cs:L82`) [E2] | No es el código del error que devuelve el servidor, ni un adorno de la pantalla | ¿Qué le dice la pantalla a la persona cuando la operación falló, para que sepa qué pasó y qué hacer? | «¿La etiqueta que usa la interfaz coincide con el término del glosario, del SRS y del modelo de datos?» (`DOC-UX:L387`); ¿qué texto muestra el alta del bacheo cuando el Core rechaza un valor de catálogo? |

- **Preguntas guía de la unidad:** las de `DOC-UX:L381-L389`.
- **Contraste AS-IS:** SigmaVial no da URL propia a ninguna vista de detalle (`S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L279`) y su recorrido del inventario no permite saltar el tramo (`NAV-021`, L339) [E2]: es el AS-IS, no el modelo.
- **Metodología:** B, del criterio «dado, cuando, entonces» al flujo; C, el flujo y los estados son la entrada del agente (`DOC-UX:L363`). Actividad: escribir el `FLU` del alta de tramo y contrastarlo con `FLU-03` (`DOC-UX:L197-L232`, dominio de reservas: se copia el patrón, no el contenido, K13).
- **Ejemplos:** EJ-N4.3, EJ-N4.9; A CONSTRUIR EJ-N4.10.
- **Evaluación:** terminado, punto 1 (criterios demostrados ante un compañero); el flujo tiene al menos una rama de error por validación del Core.

### 4.3 U-N4.3 — Formularios, validación y ABM del panel

- **Foco y escenarios:** derivado sobre A; E1 (tramo con superficie), E2 (bacheo con catálogo, «rechazo de datos inválidos según el diccionario», `PA:L206`).
- **Objetivo:** construir el alta y la modificación de un tramo que invoca el caso de uso y muestra el rechazo que devuelve el Core.
- **Prerrequisitos:** U-N4.1, U-N4.2; U-N1.5 (Application: el caso de uso y su prueba); U-N2.1 (modelo relacional, mapeo, confirmación y repositorio); U-N3.1 (la API como adaptador de entrada). Los ID de N3 son los de su versión 1.0 [E1: `grep -n '^### U-N3'`], que se aplica en paralelo: la integración los confirma.
- **Nivel:** esencial (`PC:L178`).
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.3.1 Formularios y validaciones | Formulario que carga y corrige un dato y muestra la validación (`IN/Temario-Stack-Dot-NET.md:L236`); en Lab-E2E, `EditForm` (`MU/Components/Pages/Localidades.razor:L42`) [E2] | No es la regla de negocio: la regla escrita sólo en la pantalla «el día que aparezca una API» no existe en el servidor (`DOC-UX:L415`) [E2] | §3, pregunta 5 | ¿Qué estado muestra el formulario si el Core rechaza el valor de catálogo?; ¿qué conserva de lo cargado? |
| T-N4.3.2 Grilla y filtro | Grilla: «Presentación de una colección homogénea», donde «Los cuatro estados del ciclo de datos se resuelven acá» (`MU/Components/Shared/Grid.razor:L2`, `L6`) [E2]; filtro: `ApplyFilter` y el estado `FiltradoSinResultados` (`Localidades.razor.cs:L66`, `L82`) [E2]. Paginación (`IN/Temario-Stack-Dot-NET.md:L244`): ningún ejemplo de MU la tiene [E1: `grep -rli 'pagin' MU/` sin resultados en `.razor` y `.cs`]; KB-PANEL la trae como esqueleto, sin salida (`[SupplyParameterFromQuery(Name = "page")]`, L818; barra de paginación, L1190) [E2] | No es el formulario: muestra y filtra; no carga ni corrige | ¿Cómo muestra la pantalla muchos tramos a la vez y deja encontrar uno? | ¿Qué estado muestra la grilla cuando el filtro no encuentra nada? (`Localidades.razor.cs:L82`); ¿qué se pierde si el filtro no queda en la URL? (KB-PANEL:L265, «Sobrevive a un F5») |
| T-N4.3.3 Dónde vive la regla | En el centro, compartida por panel y API (`PC:L230`) [E4]: la pantalla muestra el rechazo y no lo decide | No es la validación del formulario, que sólo anticipa lo que el Core decide | ¿Dónde se escribe la regla del catálogo del bacheo para que la cumplan el panel y la API por igual? | ¿Qué pasa si alguien llama a la API sin pasar por el formulario?; ¿qué prueba demuestra la regla sin pantalla? (terminado, punto 2, `PA:L239`) |

- **Metodología:** B y C sobre la misma porción vertical (`PC:L255`, R1 §2). Actividad: leer el ABM de localidades (EJ-N4.5) y rehacerlo para el tramo.
- **Ejemplos:** EJ-N4.5; A CONSTRUIR EJ-N4.11 y EJ-N4.12.
- **Evaluación:** terminado, puntos 2 y 3 (regla con unitarias; API e integración antes de la pantalla).

### 4.4 U-N4.4 — Asistentes, diálogos, componentes reutilizables y estilos

- **Foco y escenarios:** derivado; E2 (alta en pasos, si la historia lo pide).
- **Objetivo:** usar un asistente de pasos y un diálogo de confirmación como componentes compartidos con tokens CSS, sin reimplementarlos en la página.
- **Prerrequisitos:** U-N4.1.
- **Nivel:** complementario. `IN/Unidades-Tematicas.md:L13` los pide («dialogos estandarizados, abms, asistentes, ventanas de login, modelaes… libreria de clases blazor»), pero el compromiso no exige asistentes [E2: `PC:L178` no los nombra].
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.4.1 Asistente de pasos | Lab-E2E lo reserva «para actos divisibles» (`MU/Components/Shared/Wizard.razor:L1`) [E2]; uso en `Encuesta.razor:L29` (EJ-N4.6) | No es una página por paso sin estado común | §3, pregunta 6a | ¿Cuándo no conviene un asistente?; ¿qué conserva el asistente si la persona vuelve un paso? |
| T-N4.4.2 Diálogo de confirmación | Pide una decisión antes de un acto: «Decisión de la persona: confirmó o canceló.» (`MU/Components/Shared/Dialog.razor.cs:L18`) [E2]; uso con `ConfirmAsync` (`MU/Components/Pages/Localidades.razor.cs:L176`) | No es el aviso de reconexión, que «No es un modal» (`MU/Components/Shared/ReconnectionNotice.razor:L2`) y no pide decisión | §3, pregunta 6b | ¿Qué acto sobre el tramo no se deshace y pide confirmación?; ¿qué queda igual si la persona cancela? |
| T-N4.4.3 Sistema de diseño frente a biblioteca de componentes | «La biblioteca es la implementación… el sistema de diseño es el cuerpo de decisiones» (`DOC-UX:L65`) [E2] | No es un catálogo de componentes «sin una línea sobre cuándo usar cada uno» (`DOC-UX:L413`) [E2] | ¿Dónde quedan escritas las decisiones de aspecto y de uso de cada componente, aparte de su código? | ¿Qué decisión del sistema de diseño materializa este componente?; ¿dice el catálogo cuándo usar cada componente? (`DOC-UX:L413`) |
| T-N4.4.4 CSS: aislamiento, variables y diseño adaptable | Lista de `IN/Temario-Stack-Dot-NET.md:L263-L274`. En Lab-E2E: estilo aislado de un componente en `ReconnectionNotice.razor.css`; variables en `Tokens.css`, «la fuente única de todo valor visual del producto» (`MU/wwwroot/css/Tokens.css:L4`) [E2]; diseño adaptable con `@media (max-width: 768px)` (`MU/wwwroot/css/Componentes.css:L879`) [E2] | No es escribir valores sueltos en el componente: «ningún `.razor`, `.razor.css` ni `.cs` escribe un color, una tipografía o un espaciado» (`Tokens.css:L4-L5`) [E2] | ¿Cómo se da estilo a un componente sin que se filtre a los demás y sin repetir valores? | ¿Qué token cambia si cambia el color de marca?; ¿qué cambia en la grilla por debajo del punto de quiebre? (`Grid.razor:L2-L3`) |
| T-N4.4.5 Biblioteca de clases Razor | Proyecto que comparte componentes entre aplicaciones. Ningún ejemplo existente la usa, porque los componentes de Lab-E2E están en `Components/Shared/` de cada web (`E:11`, L60) [E2]. KB-PANEL trae el esqueleto, sin salida: qué vive en el host y qué en la biblioteca (§2.1, L156-L161) [E2]. A CONSTRUIR (EJ-N4.13) | No es la carpeta `Components/Shared/` de una sola web | ¿Cómo usan el mismo `Dialog` y el mismo `Wizard` dos aplicaciones sin copiarlos? | ¿Qué queda en el host y qué en la biblioteca? (KB-PANEL:L156); ¿qué suma el host para encontrar las páginas de la biblioteca? (KB-PANEL:L161, `AdditionalAssemblies`) |

- **Metodología:** actividad: inventariar `MU/Components/Shared/` y asignar cada componente a un estado o a un paso del flujo.
- **Ejemplos:** EJ-N4.6, EJ-N4.7; A CONSTRUIR EJ-N4.13.
- **Evaluación:** terminado, punto 4: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero» (`PA:L239`) [E2].

### 4.5 U-N4.5 — Ingreso y vista por nivel

- **Foco y escenarios:** derivado sobre N3; E1 («Usuario de consulta ve todo y no modifica, ni por panel ni por API», `PA:L207`).
- **Objetivo:** mostrar u ocultar acciones según el nivel y explicar por qué eso no protege nada sin la autorización del servidor.
- **Prerrequisitos:** U-N3.3 (autenticación) y U-N3.4 (autorización por niveles en el servidor), con los ID de la versión 1.0 de N3 (ver U-N4.3); U-N4.3.
- **Nivel:** esencial (niveles 1 y 2, `PC:L178`).
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.5.1 Página de ingreso y ruta protegida | Login usa `AuthorizeRouteView` con `NotAuthorized` (`LE/src/WebBlazor.Login/Components/Routes.razor:L3-L13`) [E2]: la ruta protegida no se dibuja para quien no ingresó | No es la autenticación del servidor (cookie, identidad), que es de N3 | ¿Qué ve quien llega a una página protegida sin haber ingresado? | ¿Qué muestra `NotAuthorized`?; ¿adónde vuelve la persona después de ingresar? |
| T-N4.5.2 Vista por nivel y estado «sin permiso» | El estado «sin permiso» de los seis mínimos (`DOC-UX:L103`) [E2], y la vista que oculta lo que el nivel no puede hacer | No es la autorización, que el Plan pone «en el servidor» (`PC:L232`) | §3, pregunta 7 | ¿Qué ve un usuario de consulta en la pantalla del tramo?; ¿qué pasa si llama a la API directamente? |

- **Ejemplos:** EJ-N4.8; A CONSTRUIR EJ-N4.12.
- **Evaluación:** terminado, punto 1, con el criterio de `PA:L207`.

### 4.6 U-N4.6 — Interoperabilidad con JavaScript

- **Foco y escenarios:** derivado; puente a N9 (mapa web de sólo consulta, `PC:L161`).
- **Objetivo:** invocar desde C# un módulo JavaScript aislado y liberar su referencia.
- **Prerrequisitos:** U-N4.1.
- **Nivel:** complementario: el primer incremento es «sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2» (`PC:L340`) [E2], y el mapa es lo que lo pide.
- **Temas:** lista de origen `IN/Temario-Stack-Dot-NET.md:L252-L261`, con «Integración con mapas» (L260) entregada a N9; `IN/Unidades-Tematicas.md:L15`.

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.6.1 Módulo JavaScript aislado y liberación de su referencia | En TusDemo, una página `@rendermode InteractiveServer` (`TUS:L2`) guarda `IJSObjectReference? modulo` (L59), lo importa con `InvokeAsync<IJSObjectReference>("import", "./js/tus-cliente.js")` (L76) y lo libera en `DisposeAsync` (L199-L205) [E1 + E2]. KB-PANEL fija para el interop de biblioteca `IJSObjectReference` con `IAsyncDisposable`: «Vale, y es la única forma: no hay funciones globales por `IJSRuntime`» (L68) [E2], y trae el esqueleto «Componente con interop» (§5.8, L1705), sin salida | No es llamar a una función global: `Dialog.razor.cs:L42` hace `Js.InvokeVoidAsync("mqDialogo.abrir", …)` sobre un script cargado en `App.razor:L24`. Tampoco es un script de módulo que C# no invoca (`ReconnectionNotice.razor:L5`), ni manipular el DOM que Blazor administra | §3, pregunta 8 | ¿Quién libera la referencia JS cuando el componente se descarta?; ¿por qué se importa el módulo después del render? (KB-PANEL:L1712, «el prerender no tiene JS») |

- **Ejemplos:** EJ-N4.18 (TusDemo), el que demuestra el objetivo. Contraste: EJ-N4.4 (script de módulo sin C#) y `Dialog.razor.cs:L42` (función global). Esqueleto: KB-PANEL §5.8.
- **Evaluación:** terminado, punto 4.

### 4.7 U-N4.7 — Evaluar la interfaz: usabilidad breve y accesibilidad

- **Foco y escenarios:** derivado; E1 y E2; actor: un usuario de carga.
- **Objetivo:** conducir la prueba de usabilidad de una tarea (alta de tramo y bacheo) con un usuario de carga y registrar si la completa sin ayuda.
- **Prerrequisitos:** U-N4.2, U-N4.3.
- **Nivel:** la prueba de usabilidad y su tasa de éxito son **esenciales** (`PC:L344`; `PA:L309`: «Usabilidad de una sola tarea (alta de tramo y bacheo) con un usuario de carga») [E4]. Las heurísticas de Nielsen, el tiempo en tarea y la accesibilidad son **complementarios**: `PA:L309` no los nombra [E2], y la accesibilidad sigue el desacuerdo 4 de §2. El SUS es **opcional**.
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.7.1 Heurísticas de Nielsen (complementario) | Diez principios que son «el conjunto de referencia» de la evaluación heurística (`DOC-UX:L119`), que, «hecha por especialistas contra un conjunto de principios, encuentra problemas sin necesidad de reclutar usuarios» (L117) [E2] | No es la prueba con usuario: nadie intenta la tarea, y produce «falsos positivos» (L117) | ¿Con qué lista revisa un especialista una pantalla sin reclutar usuarios? | ¿Qué heurística falla si el alta no informa que espera al servidor?; ¿cuál, si un rechazo del Core se muestra sólo como «Error»? (L119) |
| T-N4.7.2 Tasa de éxito de tarea (esencial) | «Proporción de participantes que completan la tarea sin ayuda», de uso característico «Criterio de aceptación de un flujo» (`DOC-UX:L125`) [E2] | No es la opinión de quien revisa (`DOC-UX:L388`) | §3, pregunta 9 | ¿Qué cuenta como «sin ayuda»?; «¿Se midió algo antes de rediseñar?» (`DOC-UX:L388`) |
| T-N4.7.3 Tiempo en tarea y SUS (complementario y opcional) | Tiempo en tarea: eficiencia, con uso característico «Comparación entre versiones» (`DOC-UX:L126`) [E2], que una prueba de una sola tarea y una versión no tiene. SUS: satisfacción percibida (L127); compara mediciones, no da un valor absoluto (L129) [E2] | No es la tasa de éxito: mide eficiencia, no eficacia (L125-L126) | ¿Cómo se sabe si la versión nueva de una pantalla se usa más rápido que la anterior? | ¿Contra qué versión se compara?; ¿por qué el puntaje SUS no se lee como porcentaje? (L129) |
| T-N4.7.4 Accesibilidad verificable (complementario) | WCAG 2.2 define los niveles «A (lowest), AA, and AAA (highest)». Su criterio 2.1.1 pide que «All functionality of the content is operable through a keyboard interface», y el 3.3.1, de nivel A, que «If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text» (w3.org/TR/WCAG22/, Recommendation del 12/12/2024, consultada el 2026-12-06) [E2]. La forma de requisito con ID y prueba sale de `DOC-UX:L314-L325`, que ya trae 2.1.1 (L321) y 3.3.1 (L323) | No es la accesibilidad declarativa, «indistinguible de no haber escrito nada» (`DOC-UX:L409`) [E2] | ¿Cómo se escribe un requisito de accesibilidad que una prueba pueda hacer fallar? | «¿Los criterios de accesibilidad citan un criterio de éxito concreto de `WCAG 2.2` y un nivel?» (`DOC-UX:L383`); ¿se completa el alta del tramo sólo con teclado? |

- **Metodología:** la prueba la conduce un practicante y la observa otro (terminado, punto 1). El guion de N5 la toma como aceptación.
- **Ejemplos:** A CONSTRUIR EJ-N4.14.
- **Evaluación:** el registro de la sesión con tarea, resultado y hallazgos.

### 4.8 U-N4.8 — Captura sin conexión: MAUI y Blazor Hybrid (condicionada a C2)

- **Foco y escenarios:** derivado; E5; C2 (sin conexión).
- **Objetivo:** explicar por qué el panel no sirve sin señal y diseñar la pantalla de captura de un toque con deshacer.
- **Prerrequisitos:** U-N4.1, U-N4.2.
- **Nivel:** **opcional**. La carga móvil es la etapa 5, «última, por decisión del organismo» (`P:indexes/00_MASTER-INDEX.md:L95-L97`) [E2], fuera de la etapa base. El techo de «Hasta **200 h** por practicante» está en `P:indexes/00_MASTER-INDEX.md:L45` [E2].
- **Temas:**

| Tema | Qué es y qué resuelve | Qué no es | Pregunta identificadora | Preguntas guía |
| --- | --- | --- | --- | --- |
| T-N4.8.1 Blazor Hybrid | Componentes Razor dentro de una aplicación nativa: «Components don't run in the browser, and WebAssembly isn't involved» (learn.microsoft.com/en-us/aspnet/core/blazor/hybrid/?view=aspnetcore-10.0, 2026-12-06) [E2]; la idea lo prevé con SQLite local (`IDEA:L195`) | No es el panel en el teléfono: el panel no funciona sin conexión (`PC:L231`); tampoco es Blazor WebAssembly, como EJ-N4.16 | ¿Cómo corren componentes Razor dentro de una aplicación del teléfono, sin servidor ni navegador? | ¿Dónde queda lo capturado mientras no hay señal? (`IDEA:L195`); ¿por qué EJ-N4.16 no es Blazor Hybrid? |
| T-N4.8.2 MVVM en MAUI | Lista de `IN/Temario-Stack-Dot-NET.md:L177-L186`. En Lab-E2E la página XAML toma su ViewModel como contexto de enlace, `BindingContext = _vm = vm` (`LE/src/MovilidadUrbana.MAUI/Pages/LocalidadesPage.xaml.cs:L12`), y el ViewModel es `LocalidadesViewModel … : ObservableObject` (`LE/src/MovilidadUrbana.MAUI/Presentation/Localidades/LocalidadesViewModel.cs:L14`) [E2] | No es un componente Razor: la vista es XAML y el estado vive en el ViewModel | ¿Dónde vive el estado de una pantalla MAUI para que la vista XAML sólo lo muestre? | ¿Qué propiedad del ViewModel enlaza la lista de localidades?; ¿qué cambia si la pantalla se escribe en Razor con Blazor Hybrid? |
| T-N4.8.3 Captura de un toque | «una sola pantalla, sin mapa ni formulario» (`IDEA:L115`), «Un toque crea el hallazgo» (L118), deshacer «durante unos segundos» (L125), GPS que falla (L127) [E2] | No es un formulario de alta como el del panel (`IDEA:L115`) | §3, pregunta 10 | ¿Qué se pierde si el agente toca mal y no hay deshacer?; ¿qué estado muestra lo que falta subir? |

- **Ejemplos:** EJ-N4.15, EJ-N4.16; A CONSTRUIR EJ-N4.17.
- **Evaluación:** sin fuente en el Plan para esta etapa; prueba de identificación sólo.

## 5. Tabla consolidada de ejemplos

Rutas verificadas con `ls` el 2026-12-06. Los existentes de Lab-E2E y de LD no traen salida registrada que yo haya abierto: valen como existentes «sin salida registrada» y, para la segunda instancia, cuentan como A CONSTRUIR hasta pasar G2 (N10 §6.2). Tipo: P, puntual; I, de integración. Caso: Relevamiento-Tramos-Viales-V1.

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N4.1 | T-N4.1.1 | P | existente | `LE/src/WebBlazor.HolaMundo/` (formulario y estados, sin base) | E1 | Primer escalón del panel |
| EJ-N4.2 | T-N4.1.1 | P | existente | `MU/Components/App.razor:L15`, `L23` (`@rendermode="InteractiveServer"`) | E1 | Modo del panel |
| EJ-N4.3 | T-N4.2.2 | P | existente | `MU/Components/Shared/SurfaceState.cs`, `EmptyState.razor`, `Skeleton.razor`, `UnavailableState.razor` | E1 | Estados de cada superficie |
| EJ-N4.4 | T-N4.1.1; contraste en T-N4.6.1 | P | existente | `MU/Components/Shared/ReconnectionNotice.razor` (+ `.js`, `.css`); el `.js` se carga como `<script … type="module">` (L5) y C# no lo invoca | E1 | Qué ve el usuario si se corta el circuito |
| EJ-N4.5 | U-N4.3 | P | existente | `MU/Components/Pages/Localidades.razor` (`Grid`, L150; `EditForm`, L42) y `.razor.cs:L176` | E1 | Patrón del ABM del tramo |
| EJ-N4.6 | T-N4.4.1 | P | existente | `MU/Components/Pages/Encuesta.razor` (`/encuesta/{Paso:int}`, `Wizard` en L29) | E2 | Alta en pasos |
| EJ-N4.7 | T-N4.4.3 | P | existente | `MU/wwwroot/css/Tokens.css`, `Componentes.css`; `MU/Components/Shared/` | E1 | Sistema de diseño común |
| EJ-N4.8 | T-N4.5.1 | P | existente | `LE/src/WebBlazor.Login/Components/Pages/Account/Login.razor`; `Routes.razor:L3-L13` | E1 | Ingreso al panel |
| EJ-N4.9 | T-N4.2.1 | P | existente (documental, otro dominio) | `DOC-UX:L197-L232`, `FLU-03` con ramas de error | E1 | Modelo de flujo |
| EJ-N4.10 | U-N4.2 | I | A CONSTRUIR | `FLU` del alta de tramo con superficie, con ramas de rechazo del Core y su tabla de estados | E1 | Especificación de la primera pantalla |
| EJ-N4.11 | U-N4.3 | I | A CONSTRUIR | Alta de bacheo con valores de catálogo y rechazo de datos inválidos (`PA:L206`) | E2 | Segunda pantalla del caso |
| EJ-N4.12 | U-N4.3, U-N4.5 | I | A CONSTRUIR | Vista de consulta de sólo lectura del tramo, con estado «sin permiso» | E1 | Nivel 1 en el panel |
| EJ-N4.13 | T-N4.4.5 | P | A CONSTRUIR | Biblioteca de clases Razor con `Dialog` y `Wizard` compartidos, sobre el esqueleto de KB-PANEL §2.1 (host y biblioteca, L156-L161), que no es un ejemplo con salida | — | Reuso entre panel y captura |
| EJ-N4.14 | U-N4.7 | I | A CONSTRUIR | Guion y registro de usabilidad de una tarea con un usuario de carga (`PA:L309`) | E1, E2 | Aceptación de T8 |
| EJ-N4.15 | T-N4.8.2 | P | existente | `LE/src/MovilidadUrbana.MAUI/Pages/` (XAML, MVVM, sin servidor) | E5 | Contraste MVVM |
| EJ-N4.16 | T-N4.8.1 | P | existente | `LD/Concepts/Framework-Concept/Demo/` (cascarón MAUI, `UseMaui` en `src/FrameworkConcept.Shell/FrameworkConcept.Shell.csproj:L30`; contenido `Microsoft.NET.Sdk.BlazorWebAssembly`, `src/FrameworkConcept.Content/FrameworkConcept.Content.csproj:L1`) | E5 | Pantallas Razor en móvil. No es Blazor Hybrid: su contenido es WebAssembly |
| EJ-N4.17 | T-N4.8.3 | P | A CONSTRUIR | Pantalla de captura de un toque con deshacer y contador de pendientes (`IDEA:L115-L127`) | E5 | Captura del caso, si NI la incluye |
| EJ-N4.18 | T-N4.6.1 | P | existente (LD) | `TUS`: `@rendermode InteractiveServer` (L2), `IJSObjectReference? modulo` (L59), `import` de `./js/tus-cliente.js` (L76), `DisposeAsync` (L199-L205); R2 lo nombra como material de Blazor (`R2:L81`) | — | Interop por módulo aislado; página cliente del protocolo tus, el que la idea fija para el depósito de evidencias (`IDEA:L198`, K14) |

## 6. Dependencias

| Toma | De | Para |
| --- | --- | --- |
| C# e inyección de dependencias | N1 (U-N1.0, U-N1.3) | U-N4.1 |
| Casos de uso ya expuestos y probados; escritura en base | N1 (U-N1.5), N2 (U-N2.1), N3 (U-N3.1) | U-N4.3 (terminado, punto 3: «antes de construir la pantalla», `PA:L239`) |
| Ingreso y autorización por niveles | N3 (U-N3.3, U-N3.4) | U-N4.5 |
| Historias con criterios y recorridos | N7 (U-N7.3) | U-N4.2 |
| Forma del tema y marcas | N10 | todo el núcleo |

Los ID de N3 son los de su versión 1.0 y la integración los confirma (U-N4.3).

| No cubre | Lo toma |
| --- | --- |
| Capacidad 13, fecha y autor en toda escritura (`PA:L261`; `PC:L178`) | N2 (U-N2.5, registro) y N3 (U-N3.6, identidad del autor); si el panel los muestra, §11 |
| Capacidad 15, guía de usuario por nivel (`PC:L345`) | NI, con los flujos `FLU-` y la vista por nivel de N4 como insumo |
| Depósito de evidencias con el protocolo tus (`IDEA:L198`) | NI decide si el caso lo incluye; si lo incluye, su contenedor es de N6 (§7.1) |

| Entrega | A |
| --- | --- |
| Panel, componente anfitrión y JavaScript interop | N9 (mapa Leaflet) |
| Flujos `FLU-`, inventarios de estados y guion de usabilidad | N5 (bUnit, Playwright, aceptación) |
| Panel para levantar en contenedor | N6 |
| Pantallas E1 y E2 y, si se decide, la captura | NI |
| El flujo como especificación de entrada del agente | N8 |

**Diferencia declarada con el mapa §3.** El mapa dice que «las pantallas consumen N3». En Lab-E2E la web tiene sus propias carpetas `Application`, `Domain` e `Infrastructure` [E1: `ls MU/`] y la API es otro proyecto (R3 §1.1). El Knowledge del panel lo sirve «por el mismo host que su API» (`KB/Knowledge-Template-Blazor-Interactive-Server-Panel-De-Control.md:L5`) [E2]. Si el panel invoca los casos de uso en proceso o por HTTP es decisión de arquitectura: N4 no la toma y la eleva a la integración con N1 y N3. El orden sí está fijado: la pantalla va después de la API (`PC:L232`).

## 7. Contradicciones asignadas (K14, K20)

### 7.1 K14 — La idea prevé captura MAUI sin conexión y tus; el Plan deja lo móvil al final

- **Anclas:** la idea fija «.NET MAUI con Blazor Hybrid y SQLite local; funciona sin conexión» (`IDEA:L195`) [E2] y un depósito de evidencias: «Servicio .NET de subida de archivos con el protocolo tus (subidas reanudables), en contenedor» (`IDEA:L198`), con el conocimiento `Media-File-Service-TUS` (L210) [E2]; el Plan dice que el panel «no funciona sin conexión → la carga desde el celular (Etapa 5) necesitará otro cliente» (`PC:L231`) [E2] y pone la etapa 5 última (`P:indexes/00_MASTER-INDEX.md:L95-L97`) [E2].
- **Resolución para N4:** no hay contradicción sobre el panel: las dos fuentes lo hacen Blazor Interactive Server (`IDEA:L193`; `PC:L231`). La diferencia está en C2. El temario enseña la captura como U-N4.8, **opcional**, porque el Plan la deja fuera de la etapa base [E4: el objetivo es el temario del proyecto, `002` §2]. De tus, N4 toma sólo la página cliente de TusDemo como ejemplo de interop por módulo (EJ-N4.18, T-N4.6.1); el servicio no es interfaz.
- **Elevada a la integración:** si el caso de estudio incluye E5 es decisión de NI, porque la idea es la fuente temática del caso (`001:L40`) y el Plan, la del alcance. Lo mismo vale para el depósito de evidencias con tus; si NI lo incluye, levantarlo en contenedor es de N6.

### 7.2 K20 — UX, flujo de usuario y testing no tienen unidad en ningún temario

- **Ancla:** «En ningún lado: UX y flujo de usuario (sólo DS L94, L128)» (R4 §5) [E2]; el pedido los nombra (`001:L36`) [E4].
- **Resolución:** N4 crea U-N4.2 y U-N4.7 desde la base documental que el pedido da (F4): DOC-UX, que es tema vigente de LD con frontmatter (`DOC-UX:L1-L12`), más el requisito de usabilidad del Plan (`PA:L309`). UXG queda como lectura de profundización: su audiencia declarada no es novel (`UXG:L8`). Testing es de N5.

### 7.3 Tocada sin asignar: K3

El Plan fija .NET 10 y Microsoft Learn abre en la 11.0. Este núcleo cita con `?view=aspnetcore-10.0`. La página de modos de render lo confirma: «This isn't the latest version of this article» (URL de T-N4.1.1, 2026-12-06) [E2].

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Qué produce |
| --- | --- | --- |
| 1 | EJ-N4.10 y EJ-N4.11 | Flujo y pantallas del caso conducido E1 → E2 |
| 2 | Guía U-N4.1 + U-N4.2 | Capítulo de iniciación a Blazor, que LD no tiene (R2 §6) |
| 3 | EJ-N4.12 y EJ-N4.14 | Vista por nivel y protocolo de usabilidad de T8 |
| 4 | Guía U-N4.3 a U-N4.6 | Adaptación de los ejemplos de Lab-E2E al dominio vial |
| 5 | EJ-N4.13, EJ-N4.17 | Complementario y opcional |

Ninguno se construye en esta corrida (`002` §5).

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `PC:L178`, `L230-L232`, `L340`, `L344-L345`; `PA:L205-L207`, `L239`, `L249-L253`, `L261`, `L309` | Alcance, stack, orden API → pantalla, niveles, terminado, trazabilidad, usabilidad |
| `P:indexes/00_MASTER-INDEX.md:L45`, `L95-L97` | Techo de 200 h; etapa 5 móvil, última |
| `DOC-UX` (L38-L105, L117-L129, L197-L232, L314-L325, L363, L381-L415) | Definiciones, artefactos, métodos, preguntas y antipatrones de UX |
| `UXG:L8` | Audiencia no novel |
| `IN/Temario-Stack-Dot-NET.md:L177-L274`; `IN/Unidades-Tematicas.md:L13-L20` | Temas de Blazor, MAUI, JS y CSS |
| `S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L274-L279`, `L339` | Navegación AS-IS de SigmaVial |
| `IDEA:L115-L127`, `L193-L198`, `L204-L210` | Captura de un toque; piezas y tecnologías; depósito con tus y conocimientos que aplican |
| `LE/src/` (rutas de §5); `RD:L16-L24`; `E:11` L60 | Ejemplos existentes y su diseño propio |
| `LD/Concepts/Framework-Concept/Demo/` | MAUI con contenido Blazor WebAssembly |
| `TUS` (L2, L59, L76, L199-L205); `R2:L81` | Interop por módulo aislado, con liberación |
| KB-PANEL: L5, L68, L156-L161, L265, L818, L1190, L1705-L1712 | Panel servido por el host de la API; interop por módulo; host y biblioteca; estado en la URL y paginación; componente con interop. Esqueleto, sin salida |
| U-N1.0, U-N1.3, U-N1.5; U-N2.1, U-N2.5; U-N3.1, U-N3.3, U-N3.4, U-N3.6; U-N7.3 | Prerrequisitos y capacidades que toman otros núcleos [E1: `grep -n '^### .*U-N'`] |
| learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0 (2026-12-06) | Modos de render y circuito |
| learn.microsoft.com/en-us/aspnet/core/blazor/hybrid/?view=aspnetcore-10.0 (2026-12-06) | Blazor Hybrid sin WebAssembly |
| w3.org/TR/WCAG22/ (2026-12-06) | Niveles A–AAA y criterios 2.1.1 y 3.3.1 |
| R1 §2–§3, §5; R2 §3–§4, §6; R3 §1–§2, §4.4–§4.5; R4 §1.8, §5 | Relevamiento que el mapa cita |

## 10. Lo que revisé y está bien

1. El modo que fija el Plan es el que usan los ejemplos: `AddInteractiveServerComponents` y `AddInteractiveServerRenderMode` en `MU/Program.cs:L18`, `L52`, y en HolaMundo `L9`, `L32`; `@rendermode="InteractiveServer"` en `Routes` y `HeadOutlet` (`MU/Components/App.razor:L15`, `L23`). Es el patrón que Microsoft da para toda la aplicación (URL de T-N4.1.1) [E1: `grep -n`].
2. El clon local de Lab-E2E está atrasado, como dice R3 §8: E:04 lista `/resultados` en `Resultados.razor` (`E:04`, L55), y el árbol local no tiene ese archivo [E1: `grep -rln 'page "/resultados"' LE/src` sin resultados]. Por eso ningún ejemplo de §5 usa la página de resultados.
3. Los componentes del catálogo que nombra `RD:L16-L24` (grilla, asistente, diálogo, estado vacío) existen en `MU/Components/Shared/` [E1: `ls`].

## 11. Preguntas abiertas

1. **¿El panel debe mostrar la fecha y el autor de la última escritura?** El Plan pide registrarlos «por panel, API o QGIS» (`PA:L261`) y en toda escritura (`PA:L239`, punto 5), pero ninguna fuente abierta dice que el panel los muestre. Si la integración lo decide, es un tema de U-N4.3. Va a NI.
2. **¿Los ID de N3 que cita este documento se mantienen tras su aplicación?** Se citan los de su versión 1.0 (U-N3.1, U-N3.3, U-N3.4, U-N3.6). Lo confirma la integración.

## 12. Control de cambios

| Versión | Fecha | Autor | Cambios |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N4 | Versión de la comisión |
| 1.1 | 2026-12-06 | aplicador N4 | Hallazgos de la refutación aplicados: H-N4.1 (U-N4.6 con TusDemo, EJ-N4.18, y contrastes); H-N4.2 (ficha de tema completa en §4 y T-N4.6.1); H-N4.3 (preguntas 2, 6a, 6b, 7 y 9 de §3); H-N4.4 (§10.2); H-N4.5 (tus en §6 y §7.1); H-N4.6 (nivel de U-N4.2 y U-N4.7, desacuerdo 3); H-N4.7 (prerrequisitos por ID y §6); H-N4.8 (KB-PANEL en U-N4.6, T-N4.4.5 y EJ-N4.13); H-N4.9 (capacidades 13 y 15 en §1.2, §6 y §11); H-N4.10 (punto 4 literal en U-N4.4); H-N4.11 (200 h en `L45`; segundo criterio 3.3.1 en el desacuerdo 4 y T-N4.7.4). Detalle en `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.aplicacion.md` |

Sigue: integración (WF3) · presidencia
