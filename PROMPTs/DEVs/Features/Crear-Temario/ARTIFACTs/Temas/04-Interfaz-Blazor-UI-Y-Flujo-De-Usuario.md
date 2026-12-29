# Interfaz Blazor, diseño UI y flujo de usuario

**Foco del temario:** derivado del pedido «diseño ui y flujo de usuario» (`001:L36`), apoyado en los focos A, B y C.
**Versión:** 1.0 · **Fecha:** 2026-12-06
**Origen:** núcleo N4 (`CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`, v1.1), expediente `0001-Temario-Activo-Viales`, §5.4.1 del temario. **Lectores:** autores de la segunda instancia, docentes y avanzados.

## Índice

1. Propósito, alcance y lugar · 2. Mapa y cadena de preguntas · 3. Unidades y temas (3.1 a 3.8: U-N4.1 a U-N4.8; 3.9: H-1) · 4. Ejemplos · 5. Evaluación y nivel · 6. Relación con otros temas · 7. Insumos para la segunda instancia · 8. Fuentes y diferencias

**Marcas.** Existente (ruta verificada con `ls`), A CONSTRUIR, ILUSTRATIVO, SIN VERIFICAR. Anclas: [E1] comando con su salida; [E2] cita con archivo y línea; [E4] regla del encargo. «Criterio de esta comisión» marca una recomendación sin fuente. Siglas: §8.1.

## 1. Propósito, alcance y lugar en el temario

### 1.1 Foco

Trata el panel web y el recorrido del usuario en él (`001:L36`) [E2]. **A:** el panel es un adaptador de entrada; las reglas viven «en el centro, probadas sin base ni pantalla, compartidas por panel y API» (`PC:L230`) [E2]. **B:** las historias con criterios «dado, cuando, entonces» son la entrada del flujo. **C:** el flujo y el inventario de estados son la especificación que distingue «una generación útil de una que produce solo el camino feliz» (`DOC-UX:L363`) [E2].

En los ejemplos del temario el panel **consume la API**, en el mismo host y por loopback, con su cookie (decisión K-I.1; `PC:L232`; `ARQ:L2424`; `KB-PANEL:L149`); es decisión del temario para sus ejemplos, y el ADR de la T3 sigue siendo del proyecto.

### 1.2 Capacidades que cubre

| Capacidad | Ancla | Lo que toma este tema |
| --- | --- | --- |
| 2. Blazor Interactive Server | `PC:L231`: «C# ejecutado en el servidor, conectado al navegador; apto para oficina, no funciona sin conexión» | Todo |
| 3. «cada caso de uso se expone y se prueba antes de su pantalla» | `PC:L232` | El orden: la pantalla llega después |
| 4. Autorización en el servidor por niveles | `PA:L249-L253` | Sólo la vista por nivel; la autorización es del tema 03 |
| 10. Aceptación y usabilidad | `PC:L344`: «usabilidad breve (alta de un tramo y un bacheo)» | La prueba de usabilidad |
| 15. «guía de usuario por nivel» | `PC:L345` | Ficha de hueco H-1 (§3.9) |

**No cubre** la capacidad 13, trazabilidad de escritura: «fecha (servidor) y autor (persona, nombre de cuenta), por panel, API o QGIS» (`PA:L261`) [E2]; el compromiso dice «fecha y autor desde la aplicación» (`PC:L178`) [E2]. Las escrituras del panel pasan por el caso de uso, y la definición de terminado pide «fecha y autor en toda escritura» (`PA:L239`, punto 5) [E2]. El registro es del tema 02 (U-N2.5) y la identidad del autor, del tema 03 (U-N3.6). El panel no muestra fecha y autor: `PA:L261` los pide registrados, no mostrados, y ninguna fuente pide mostrarlos.

### 1.3 Escenarios, contextos y actores

**Escenarios:** E1 (alta de tramo con superficie y consulta de sólo lectura) y E2 (bacheo con valores de catálogo) (`PA:L205-L207`) [E2]; E5 (un toque crea el hallazgo, `IDEA:L118`) sólo en U-N4.8. **Contextos:** C1 (método B o C); C2 (cliente: web Blazor Server o captura sin conexión), el que parte este tema; C5 (estado de carga del dato). **Actores:** usuarios de consulta (nivel 1) y de carga (nivel 2), los del compromiso (`PC:L178`, «niveles 1 y 2»); analista y administrador quedan para la ampliación (`PA:L251-L252`).

### 1.4 Qué queda fuera

Autorización e ingreso del lado del servidor (cookie, identidad, políticas): tema 03. Componente de mapa Leaflet y edición de geometría: tema 09, al que este tema entrega el interop con JavaScript que lo aloja. Suites bUnit, Playwright y Appium: tema 05, que recibe el flujo y los estados de los que salen sus casos. Personas, mapas de empatía y journey maps: `DOC-UX` los ubica en «Investigación y comprensión» (`DOC-UX:L75-L81`) y el Plan no la pide; quedan como opcionales. Captura sin conexión y depósito con tus (`IDEA:L198`): el caso esencial va sin E5; E5 y tus son extensión opcional (`PM:L95-L97`; la idea es fuente temática y no de alcance, `001:L40`).

## 2. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  H[Historia con criterios · tema 07] --> F[Flujo de usuario FLU-]
  F --> S[Inventario de estados]
  F --> P[Página Razor]
  RM[Modo de render Interactive Server y circuito] --> P
  C[Componente Razor: parámetros, eventos, binding] --> P
  P --> FO[Formulario y validación]
  P --> AS[Asistente de pasos]
  P --> DI[Diálogo de confirmación]
  P --> V[Vista por nivel]
  CU[Caso de uso expuesto y probado · temas 01 y 03] --> FO
  ING[Ingreso · tema 03] --> V
  P --> JS[JavaScript interop por módulo aislado] --> MAP[Componente de mapa · tema 09]
  S --> U[Usabilidad breve y accesibilidad]
  FO --> U
  U --> T[Casos de prueba · tema 05]
  C2{C2: ¿sin conexión?} -.->|sí, opcional| M[Captura MAUI y Blazor Hybrid]
```

**Cadena de preguntas** (forma de N10 §3.1: cada respuesta deja el artefacto que usa la siguiente; caso conducido E1 → E2, N10 §3.5):

| # | Pregunta que identifica | Concepto | Qué no es | Artefacto que pasa |
| --- | --- | --- | --- | --- |
| 1 | ¿Dónde se ejecuta el C# de la pantalla y qué la mantiene conectada al navegador? | Modo Interactive Server y circuito | WebAssembly: no corre en el navegador | `App.razor` con `@rendermode` |
| 2 | ¿Qué pieza reutilizable se coloca dentro de otra, recibe datos por parámetro y avisa por evento lo que pasó? | Componente Razor | La página: también es un componente, pero con `@page` y ruta propia | Componente con parámetros |
| 3 | ¿Qué pasos, decisiones y errores atraviesa el usuario de carga para dar de alta un tramo? | Flujo de usuario `FLU-` | El catálogo de pantallas (`DOC-UX:L403`) | Diagrama mermaid |
| 4 | ¿Qué ve la persona mientras espera, si no hay datos o si algo falla? | Inventario de estados | El mockup, un estado por vez (`DOC-UX:L93`) | Tabla de estados por pantalla |
| 5 | ¿Cómo se carga y se corrige un dato sin que la pantalla decida la regla? | Formulario con validación | La regla de negocio (`DOC-UX:L415`) | Formulario del tramo |
| 6a | ¿Cómo se parte un acto divisible en pasos que comparten lo cargado? | Asistente de pasos | Una página por paso sin estado común | `Wizard` |
| 6b | ¿Cómo se pide a la persona una decisión antes de un acto que no se deshace? | Diálogo de confirmación | El aviso de reconexión, que no pide decisión | `ConfirmAsync` |
| 7 | ¿Cómo refleja la pantalla lo que el servidor ya permite a cada nivel, para que nadie vea una acción que va a ser rechazada? | Vista por nivel | La autorización, que decide en el servidor (`PC:L232`) | Página con vista de consulta |
| 8 | ¿Cómo uso desde C# una biblioteca escrita en JavaScript? | JavaScript interop | Manipular el DOM a mano o llamar a una función global | Módulo JS aislado |
| 9 | ¿Cómo se comprueba, observando a un usuario de carga real, si completa el alta sin ayuda? | Prueba de usabilidad breve | La opinión de quien revisa (`DOC-UX:L388`) | Registro de la sesión de prueba |
| 10 | ¿Cómo se registra un hallazgo sin señal y sin detenerse? | Captura sin conexión | El panel en el teléfono, que no funciona sin conexión (`PC:L231`) | Pantalla de un toque |

Las preguntas son criterio de esta comisión (N10 §3.2): nombran la necesidad, discriminan con el vecino y encadenan. La 9 sigue a `DOC-UX`, que define la prueba moderada como «observar a alguien intentando completar una tarea real sin ayuda» (`DOC-UX:L117`) [E2]. Cada tema de §3 tiene además su pregunta identificadora (PI).

## 3. Unidades y temas

Fichas de unidad y de tema según N10 §5.1 y §5.2. Cada tema lleva qué es y qué resuelve, qué no es, PI y al menos dos preguntas guía (PG). **Nivel** (N10 §5.4): esencial si lo necesita el compromiso de 60 h (`PC:L178`: «tramo con superficie; bacheo…; niveles 1 y 2…; API y panel en contenedores»); complementario si lo necesitan los Bloques 1 y 2; opcional si no. El Plan no reparte horas por tema: no hay fuente para horas por unidad. **Evaluación** (N10 §5.5): el punto de la definición de terminado que la unidad ejercita (`PA:L239`; el 3 dice «integración contra PostGIS antes de construir la pantalla») más la prueba de identificación.

### 3.1 U-N4.1 — La página Blazor Interactive Server: render, circuito y componentes

- **Foco y escenarios:** derivado; E1, E2; C2 (web). **Prerrequisitos:** U-N1.0 (el C# que el proyecto exige) y U-N1.3 (inversión e inyección de dependencias). **Nivel:** esencial (capacidad 2, `PC:L231`).
- **Objetivo:** crear una página con ruta que muestre y actualice datos en modo Interactive Server, y explicar qué le pasa si el circuito se corta. **Evaluación:** terminado, punto 4 («el sistema levanta desde cero»); identificación: nombrar el modo y su vecino WebAssembly.

**T-N4.1.1 Modo de render y circuito.** *Qué es:* Microsoft define Interactive Server como «Interactive server-side rendering (interactive SSR) using Blazor Server», y dice: «Interactive Server components handle web UI events using a real-time connection with the browser called a circuit» (learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0, 2026-12-06) [E2]; versión 10, porque el Plan fija .NET 10 (`PC:L229`) y la página abre por omisión en la 11.0: «This isn't the latest version of this article» (misma URL) [E2]. Resuelve: interactividad sin escribir JavaScript. *Qué no es:* WebAssembly, ni algo que funcione sin conexión (`PC:L231`).
- *PI:* ¿dónde se ejecuta el C# de la pantalla y qué la mantiene conectada al navegador?
- *PG:* ¿qué conserva el formulario si el circuito se repone? (`DOC-UX:L389`); ¿dónde se declara el modo para toda la aplicación?

**T-N4.1.2 Componentes Razor.** *Qué es:* pieza de interfaz con parámetros, eventos, *data binding*, ciclo de vida, layouts y enrutamiento (`IN/Temario-Stack-Dot-NET.md:L227-L238`); `Dialog` devuelve la decisión por `EventCallback<bool> OnClose` (`MU/Components/Shared/Dialog.razor.cs:L18-L19`) [E2]. *Qué no es:* la página, que es un componente con `@page` y ruta propia; sin `@page` no hay ruta.
- *PI:* ¿qué pieza reutilizable se coloca dentro de otra, recibe datos por parámetro y avisa por evento lo que pasó?
- *PG:* ¿qué dato entra por parámetro y qué evento sale?; ¿qué layout envuelve a la página y dónde se declara su ruta?

**Metodología.** Con B, la página sale de la historia; con C, de la especificación del flujo (§3.2), revisada contra ella. Actividad: señalar en `App.razor` y `Program.cs` de dos ejemplos dónde se fija el modo: `AddInteractiveServerComponents` y `AddInteractiveServerRenderMode` en `MU/Program.cs:L18`, `L52`, y en HolaMundo `L9`, `L32`; `@rendermode="InteractiveServer"` en `Routes` y `HeadOutlet` (`MU/Components/App.razor:L15`, `L23`), el patrón que Microsoft da para toda la aplicación [E1: `grep -n`]. **Ejemplos:** EJ-N4.1, EJ-N4.2, EJ-N4.4.

### 3.2 U-N4.2 — Flujo de usuario e inventario de estados

- **Foco y escenarios:** derivado (F6, «flujo de usuario»); E1, E2; C5. **Prerrequisitos:** U-N7.3 (épicas, descubrimiento e historias con criterios de aceptación); U-N4.1.
- **Nivel:** esencial. El flujo de usuario lo pide el pedido («diseño ui y flujo de usuario», `001:L36`) [E4]; que la usabilidad breve del alta (`PC:L344`) lo necesite como prerrequisito es criterio de esta comisión, no texto del Plan.
- **Objetivo:** escribir en mermaid el flujo `FLU-` del alta de un tramo, con ramas de error, y la tabla de estados de su pantalla. **Evaluación:** terminado, punto 1 (criterios demostrados ante un compañero); el flujo tiene al menos una rama de error por validación del Core.

**T-N4.2.1 Flujo de usuario.** *Qué es:* «la secuencia de pasos, decisiones y estados que atraviesa una persona para alcanzar un objetivo, incluidas las ramas de error, de abandono y de reanudación» (`DOC-UX:L38`) [E2]; versionable en mermaid con identificador `FLU-` (`DOC-UX:L87`). Resuelve: especificar qué pasa, no sólo qué pantallas existen. *Qué no es:* el camino feliz único (`DOC-UX:L405`) ni el catálogo de pantallas (L403).
- *PI:* ¿qué pasos, decisiones y errores atraviesa el usuario de carga para dar de alta un tramo?
- *PG:* «¿Qué pasa si el usuario abandona el flujo a la mitad y vuelve mañana?» (`DOC-UX:L382`); «¿Puede `ACT-05` escribir un caso de prueba a partir de este documento sin preguntar nada?» (L384).

**T-N4.2.2 Inventario de estados.** *Qué es:* `DOC-UX` exige seis: «vacío, cargando, con datos, error recuperable, error no recuperable y sin permiso» (`DOC-UX:L103`) [E2]. Lab-E2E declara diez valores en `SurfaceState` (`MU/Components/Shared/SurfaceState.cs:L12-L42`), y ninguno es «sin permiso» [E1: `grep -rn 'SinPermiso' LE/src` da 0 líneas en C#]. El temario enseña los dos y su correspondencia; el hueco va al ejemplo A CONSTRUIR de vista por nivel (§3.5). *Qué no es:* el mockup, que muestra un estado por vez (`DOC-UX:L93`).
- *PI:* ¿qué ve la persona mientras espera, si no hay datos o si algo falla?
- *PG:* «¿Cada pantalla relevante tiene documentados sus seis estados mínimos, o solo el camino feliz?» (`DOC-UX:L381`); ¿a qué valor de `SurfaceState` corresponde cada uno, y cuál falta?

**T-N4.2.3 Microcopy de error.** *Qué es:* reglas de redacción de la interfaz; en el error, «el lugar donde el microcopy deja de ser cosmético»: «Error 409» y un mensaje que dice qué pasó y qué hacer «describen el mismo evento y producen dos productos distintos» (`DOC-UX:L105`) [E2]. Ejemplo existente de texto de estado: «Ninguna localidad coincide con el filtro.» (`MU/Components/Pages/Localidades.razor.cs:L82`) [E2]. *Qué no es:* el código del error que devuelve el servidor, ni un adorno de la pantalla.
- *PI:* ¿qué le dice la pantalla a la persona cuando la operación falló, para que sepa qué pasó y qué hacer?
- *PG:* «¿La etiqueta que usa la interfaz coincide con el término del glosario, del SRS y del modelo de datos?» (`DOC-UX:L387`); ¿qué texto muestra el alta del bacheo cuando el Core rechaza un valor de catálogo?

**Preguntas guía de la unidad:** las de `DOC-UX:L381-L389`. **Contraste AS-IS:** SigmaVial no da URL propia a ninguna vista de detalle (`S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L279`) y su recorrido del inventario no permite saltar el tramo (`NAV-021`, L339) [E2]: es el AS-IS, no el modelo.

**Metodología.** Con B, del criterio «dado, cuando, entonces» al flujo; con C, el flujo y los estados son la entrada del agente (`DOC-UX:L363`). Actividad: escribir el `FLU` del alta de tramo y contrastarlo con `FLU-03` (`DOC-UX:L197-L232`, dominio de reservas: se copia el patrón, no el contenido). **Ejemplos:** EJ-N4.3, EJ-N4.9; A CONSTRUIR EJ-N4.10.

### 3.3 U-N4.3 — Formularios, validación y ABM del panel

- **Foco y escenarios:** derivado sobre A; E1, E2 («rechazo de datos inválidos según el diccionario», `PA:L206`). **Nivel:** esencial (`PC:L178`). **Prerrequisitos:** U-N4.1, U-N4.2; U-N1.5 (Application: el caso de uso y su prueba); U-N2.1 (modelo relacional, mapeo, confirmación y repositorio); U-N3.1 (la API como adaptador de entrada). Los ID del tema 03 están confirmados contra su versión 1.1.
- **Objetivo:** construir el alta y la modificación de un tramo que invoca el caso de uso y muestra el rechazo que devuelve el Core. **Evaluación:** terminado, puntos 2 y 3 (regla con unitarias; API e integración antes de la pantalla).

**T-N4.3.1 Formularios y validaciones.** *Qué es:* formulario que carga y corrige un dato y muestra la validación (`IN/Temario-Stack-Dot-NET.md:L236`); en Lab-E2E, `EditForm` (`MU/Components/Pages/Localidades.razor:L42`) [E2]. *Qué no es:* la regla de negocio: la regla escrita sólo en la pantalla, «el día que aparezca una API», no existe en el servidor (`DOC-UX:L415`) [E2].
- *PI:* ¿cómo se carga y se corrige un dato sin que la pantalla decida la regla?
- *PG:* ¿qué estado muestra el formulario si el Core rechaza el valor de catálogo?; ¿qué conserva de lo cargado?

**T-N4.3.2 Grilla y filtro.** *Qué es:* la grilla es la «Presentación de una colección homogénea», donde «Los cuatro estados del ciclo de datos se resuelven acá» (`MU/Components/Shared/Grid.razor:L2`, `L6`) [E2]; el filtro usa `ApplyFilter` y el estado `FiltradoSinResultados` (`Localidades.razor.cs:L66`, `L82`) [E2]. Paginación (`IN/Temario-Stack-Dot-NET.md:L245`): ningún ejemplo de `MU` la tiene [E1: `grep -rli 'pagin' MU/` sin resultados en `.razor` y `.cs`]; `KB-PANEL` la trae como esqueleto, sin salida (`[SupplyParameterFromQuery(Name = "page")]`, L818; barra de paginación, L1190) [E2]. *Qué no es:* el formulario: muestra y filtra; no carga ni corrige.
- *PI:* ¿cómo muestra la pantalla muchos tramos a la vez y deja encontrar uno?
- *PG:* ¿qué estado muestra la grilla cuando el filtro no encuentra nada?; ¿qué se pierde si el filtro no queda en la URL? (`KB-PANEL:L265`, «Sobrevive a un F5»).

**T-N4.3.3 Dónde vive la regla.** *Qué es:* la regla vive en el centro, compartida por panel y API (`PC:L230`) [E4]; `DOC-UX` dice lo mismo: el flujo «describe cómo se opera una regla; no la establece» (`DOC-UX:L57`) [E2]. La pantalla muestra el rechazo y no lo decide. *Qué no es:* la validación del formulario, que sólo anticipa lo que el Core decide.
- *PI:* ¿dónde se escribe la regla del catálogo del bacheo para que la cumplan el panel y la API por igual?
- *PG:* ¿qué pasa si alguien llama a la API sin pasar por el formulario?; ¿qué prueba demuestra la regla sin pantalla? (terminado, punto 2, `PA:L239`).

**Metodología.** B y C sobre la misma porción vertical (`PC:L255`, R1 §2). Actividad: leer el ABM de localidades (EJ-N4.5) y rehacerlo para el tramo. **Ejemplos:** EJ-N4.5; A CONSTRUIR EJ-N4.11 y EJ-N4.12.

### 3.4 U-N4.4 — Asistentes, diálogos, componentes reutilizables y estilos

- **Foco y escenarios:** derivado; E2 (alta en pasos, si la historia lo pide). **Prerrequisitos:** U-N4.1. **Nivel:** complementario: `IN/Unidades-Tematicas.md:L13` los pide («dialogos estandarizados, abms, asistentes, ventanas de login, modelaes… libreria de clases blazor»), pero el compromiso no exige asistentes [E2: `PC:L178` no los nombra].
- **Objetivo:** usar un asistente de pasos y un diálogo de confirmación como componentes compartidos con tokens CSS, sin reimplementarlos en la página. **Evaluación:** terminado, punto 4: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero» (`PA:L239`) [E2].

**T-N4.4.1 Asistente de pasos.** *Qué es:* Lab-E2E lo reserva «para actos divisibles» (`MU/Components/Shared/Wizard.razor:L1`) [E2]; uso en `Encuesta.razor:L29`. *Qué no es:* una página por paso sin estado común.
- *PI:* ¿cómo se parte un acto divisible en pasos que comparten lo cargado?
- *PG:* ¿cuándo no conviene un asistente?; ¿qué conserva si la persona vuelve un paso?

**T-N4.4.2 Diálogo de confirmación.** *Qué es:* pide una decisión antes de un acto: «Decisión de la persona: confirmó o canceló.» (`MU/Components/Shared/Dialog.razor.cs:L18`) [E2]; uso con `ConfirmAsync` (`MU/Components/Pages/Localidades.razor.cs:L176`). *Qué no es:* el aviso de reconexión, que «No es un modal» y no pide decisión (`MU/Components/Shared/ReconnectionNotice.razor:L2`).
- *PI:* ¿cómo se pide a la persona una decisión antes de un acto que no se deshace?
- *PG:* ¿qué acto sobre el tramo no se deshace y pide confirmación?; ¿qué queda igual si la persona cancela?

**T-N4.4.3 Sistema de diseño frente a biblioteca de componentes.** *Qué es:* «La biblioteca es la implementación… el sistema de diseño es el cuerpo de decisiones» (`DOC-UX:L65`) [E2]; los ejemplos no usan framework de CSS (`RD:L16`), así que Bootstrap (`IN/Temario-Stack-Dot-NET.md:L273`) queda opcional (criterio de esta comisión). *Qué no es:* un catálogo de componentes «sin una línea sobre cuándo usar cada uno» (`DOC-UX:L413`).
- *PI:* ¿dónde quedan escritas las decisiones de aspecto y de uso de cada componente, aparte de su código?
- *PG:* ¿qué decisión del sistema de diseño materializa este componente?; ¿dice el catálogo cuándo usarlo?

**T-N4.4.4 CSS: aislamiento, variables y diseño adaptable.** *Qué es:* temas de `IN/Temario-Stack-Dot-NET.md:L263-L274`; en Lab-E2E, estilo aislado en `ReconnectionNotice.razor.css`; variables en `Tokens.css`, «la fuente única de todo valor visual del producto» (L4); `@media (max-width: 768px)` (`Componentes.css:L879`) [E2]. *Qué no es:* escribir valores sueltos en el componente: «ningún `.razor`, `.razor.css` ni `.cs` escribe un color, una tipografía o un espaciado» (`Tokens.css:L4-L5`) [E2].
- *PI:* ¿cómo se da estilo a un componente sin que se filtre a los demás y sin repetir valores?
- *PG:* ¿qué token cambia si cambia el color de marca?; ¿qué cambia en la grilla por debajo del punto de quiebre? (`Grid.razor:L2-L3`).

**T-N4.4.5 Biblioteca de clases Razor** (A CONSTRUIR, EJ-N4.13). *Qué es:* proyecto que comparte componentes entre aplicaciones; ningún ejemplo existente la usa, porque los de Lab-E2E están en `Components/Shared/` de cada web (`E:11`, L60) [E2]. `KB-PANEL` trae el esqueleto, sin salida: qué vive en el host y qué en la biblioteca (§2.1, L156-L161) [E2]. *Qué no es:* la carpeta `Components/Shared/` de una sola web.
- *PI:* ¿cómo usan el mismo `Dialog` y el mismo `Wizard` dos aplicaciones sin copiarlos?
- *PG:* ¿qué queda en el host y qué en la biblioteca?; ¿qué suma el host para encontrar las páginas de la biblioteca? (`KB-PANEL:L161`, `AdditionalAssemblies`).

**Metodología.** Inventariar `MU/Components/Shared/` y asignar cada componente a un estado o a un paso del flujo. Los componentes del catálogo que nombra `RD:L16-L24` (grilla, asistente, diálogo, estado vacío) existen allí [E1: `ls`]. **Ejemplos:** EJ-N4.6, EJ-N4.7; A CONSTRUIR EJ-N4.13.

### 3.5 U-N4.5 — Ingreso y vista por nivel

- **Foco y escenarios:** derivado sobre el tema 03; E1 («Usuario de consulta ve todo y no modifica, ni por panel ni por API», `PA:L207`). **Prerrequisitos:** U-N3.3 (autenticación) y U-N3.4 (autorización por niveles en el servidor); U-N4.3. **Nivel:** esencial (niveles 1 y 2, `PC:L178`).
- **Objetivo:** mostrar u ocultar acciones según el nivel y explicar por qué eso no protege nada sin la autorización del servidor. **Evaluación:** terminado, punto 1, con `PA:L207`.

**T-N4.5.1 Página de ingreso y ruta protegida.** *Qué es:* Login usa `AuthorizeRouteView` con `NotAuthorized` (`LE/src/WebBlazor.Login/Components/Routes.razor:L3-L13`) [E2]: la ruta protegida no se dibuja para quien no ingresó. *Qué no es:* la autenticación del servidor (cookie, identidad), que es del tema 03.
- *PI:* ¿qué ve quien llega a una página protegida sin haber ingresado?
- *PG:* ¿qué muestra `NotAuthorized`?; ¿adónde vuelve después de ingresar?

**T-N4.5.2 Vista por nivel y estado «sin permiso».** *Qué es:* el estado «sin permiso» de los seis mínimos (`DOC-UX:L103`) [E2], y la vista que oculta lo que el nivel no puede hacer. *Qué no es:* la autorización, que el Plan pone «en el servidor» (`PC:L232`); la vista sólo la refleja.
- *PI:* ¿cómo refleja la pantalla lo que el servidor ya permite a cada nivel, para que nadie vea una acción que va a ser rechazada?
- *PG:* ¿qué ve un usuario de consulta en la pantalla del tramo?; ¿qué pasa si llama a la API directamente?

**Ejemplos:** EJ-N4.8; A CONSTRUIR EJ-N4.12.

### 3.6 U-N4.6 — Interoperabilidad con JavaScript

- **Foco y escenarios:** derivado; puente al tema 09 (mapa web de sólo consulta, `PC:L161`). **Prerrequisitos:** U-N4.1.
- **Nivel:** complementario: el primer incremento es «sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2» (`PC:L340`) [E2], y el mapa es lo que lo pide.
- **Objetivo:** invocar desde C# un módulo JavaScript aislado y liberar su referencia. **Evaluación:** terminado, punto 4.
- **Lista de origen de los temas:** `IN/Temario-Stack-Dot-NET.md:L252-L261`, con «Integración con mapas» (L260) entregada al tema 09; `IN/Unidades-Tematicas.md:L15`.

**T-N4.6.1 Módulo JavaScript aislado y liberación de su referencia.** *Qué es:* en TusDemo, una página `@rendermode InteractiveServer` (`TUS:L2`) guarda `IJSObjectReference? modulo` (L59), lo importa con `InvokeAsync<IJSObjectReference>("import", "./js/tus-cliente.js")` (L76) y lo libera en `DisposeAsync` (L199-L205) [E1 + E2]. `KB-PANEL` fija para el interop de biblioteca `IJSObjectReference` con `IAsyncDisposable`: «**Vale, y es la única forma**: no hay funciones globales por `IJSRuntime`» (L68) [E2], y trae el esqueleto «Componente con interop» (§5.8, L1705), sin salida. *Qué no es:* llamar a una función global: `Dialog.razor.cs:L42` hace `Js.InvokeVoidAsync("mqDialogo.abrir", …)` sobre un script cargado en `App.razor:L24`. Tampoco es un script de módulo que C# no invoca (`ReconnectionNotice.razor:L5`), ni manipular el DOM que Blazor administra.
- *PI:* ¿cómo uso desde C# una biblioteca escrita en JavaScript?
- *PG:* ¿quién libera la referencia JS cuando el componente se descarta?; ¿por qué se importa el módulo después del render? (`KB-PANEL:L1712`, «el prerender no tiene JS»).

**Ejemplos:** EJ-N4.18 (TusDemo), el que demuestra el objetivo. Contraste: EJ-N4.4 (script de módulo sin C#) y `Dialog.razor.cs:L42` (función global). Esqueleto: `KB-PANEL` §5.8.

### 3.7 U-N4.7 — Evaluar la interfaz: usabilidad breve y accesibilidad

- **Foco y escenarios:** derivado; E1, E2; actor: un usuario de carga. **Prerrequisitos:** U-N4.2, U-N4.3.
- **Nivel:** la prueba y su tasa de éxito son **esenciales** (`PC:L344`; `PA:L309`: «Usabilidad de una sola tarea (alta de tramo y bacheo) con un usuario de carga») [E4]. Heurísticas, tiempo en tarea y accesibilidad son **complementarios**, porque `PA:L309` no los nombra; el SUS es **opcional**. WCAG no es obligatoria: en los índices del Plan «accesib» y «wcag» dan tres coincidencias, ninguna sobre interfaz («accesible desde cualquier máquina», «base accesible desde QGIS», «red inaccesible») [E1: `grep -n -i 'accesib\|wcag' PC PA`]. Queda complementaria, con dos criterios verificables de nivel A (T-N4.7.4). Si el organismo la exige no lo dice ninguna fuente abierta.
- **Objetivo:** conducir la prueba de una tarea (alta de tramo y bacheo) con un usuario de carga y registrar si la completa sin ayuda. **Evaluación:** el registro de la sesión con tarea, resultado y hallazgos.

**T-N4.7.1 Heurísticas de Nielsen** (complementario). *Qué es:* diez principios que son «el conjunto de referencia» de la evaluación heurística (`DOC-UX:L119`), que, «hecha por especialistas contra un conjunto de principios, encuentra problemas sin necesidad de reclutar usuarios» (L117) [E2]. *Qué no es:* la prueba con usuario: nadie intenta la tarea, y produce «falsos positivos» (L117).
- *PI:* ¿con qué lista revisa un especialista una pantalla sin reclutar usuarios?
- *PG:* ¿qué heurística falla si el alta no informa que espera al servidor?; ¿cuál, si un rechazo del Core se muestra sólo como «Error»? (L119).

**T-N4.7.2 Tasa de éxito de tarea** (esencial). *Qué es:* «Proporción de participantes que completan la tarea sin ayuda», de uso característico «Criterio de aceptación de un flujo» (`DOC-UX:L125`) [E2]. *Qué no es:* la opinión de quien revisa (`DOC-UX:L388`).
- *PI:* ¿cómo se comprueba, observando a un usuario de carga real, si completa el alta sin ayuda?
- *PG:* ¿qué cuenta como «sin ayuda»?; «¿Se midió algo antes de rediseñar?» (`DOC-UX:L388`).

**T-N4.7.3 Tiempo en tarea y SUS** (complementario y opcional). *Qué es:* el tiempo en tarea mide eficiencia, de uso característico «Comparación entre versiones» (`DOC-UX:L126`) [E2], que una prueba de una sola tarea y una versión no tiene; el SUS mide satisfacción percibida (L127): compara mediciones, no da un valor absoluto (L129) [E2]. *Qué no es:* la tasa de éxito: mide eficiencia, no eficacia (L125-L126).
- *PI:* ¿cómo se sabe si la versión nueva de una pantalla se usa más rápido que la anterior?
- *PG:* ¿contra qué versión se compara?; ¿por qué el puntaje SUS no se lee como porcentaje? (L129).

**T-N4.7.4 Accesibilidad verificable** (complementario, con dos criterios de nivel A). *Qué es:* WCAG 2.2 define los niveles «A (lowest), AA, and AAA (highest)». Su criterio 2.1.1 pide que «All functionality of the content is operable through a keyboard interface», y el 3.3.1, de nivel A, que «If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text» (w3.org/TR/WCAG22/, Recommendation del 12/12/2024, consultada el 2026-12-06) [E2]. La forma de requisito con ID y prueba sale de `DOC-UX:L314-L325`, que ya trae 2.1.1 (L321) y 3.3.1 (L323). *Qué no es:* la accesibilidad declarativa, «indistinguible de no haber escrito nada» (`DOC-UX:L409`) [E2].
- *PI:* ¿cómo se escribe un requisito de accesibilidad que una prueba pueda hacer fallar?
- *PG:* «¿Los criterios de accesibilidad citan un criterio de éxito concreto de `WCAG 2.2` y un nivel?» (`DOC-UX:L383`); ¿se completa el alta del tramo sólo con teclado?

**Metodología.** La prueba la conduce un practicante y la observa otro (terminado, punto 1); el guion del tema 05 la toma como aceptación. **Ejemplos:** A CONSTRUIR EJ-N4.14.

### 3.8 U-N4.8 — Captura sin conexión: MAUI y Blazor Hybrid (condicionada a C2)

- **Foco y escenarios:** derivado; E5; C2 (sin conexión). **Prerrequisitos:** U-N4.1, U-N4.2.
- **Nivel:** **opcional**: la carga móvil es la etapa 5, «última, por decisión del organismo» (`PM:L95-L97`) [E2], fuera de la etapa base; el techo de «Hasta **200 h** por practicante» está en `PM:L45` [E2]. La idea prevé «funciona sin conexión» (`IDEA:L195`); el Plan dice que la carga desde el celular «necesitará otro cliente» (`PC:L231`). Ambas hacen al panel Blazor Interactive Server (`IDEA:L193`): la diferencia está en C2.
- **Objetivo:** explicar por qué el panel no sirve sin señal y diseñar la pantalla de captura de un toque con deshacer. **Evaluación:** sin fuente en el Plan para esta etapa; sólo identificación.

**T-N4.8.1 Blazor Hybrid.** *Qué es:* componentes Razor dentro de una aplicación nativa: «Components don't run in the browser, and WebAssembly isn't involved» (learn.microsoft.com/en-us/aspnet/core/blazor/hybrid/?view=aspnetcore-10.0, 2026-12-06) [E2]; la idea lo prevé con SQLite local (`IDEA:L195`). *Qué no es:* el panel en el teléfono: el panel no funciona sin conexión (`PC:L231`); tampoco es Blazor WebAssembly, como EJ-N4.16.
- *PI:* ¿cómo corren componentes Razor dentro de una aplicación del teléfono, sin servidor ni navegador?
- *PG:* ¿dónde queda lo capturado mientras no hay señal? (`IDEA:L195`); ¿por qué EJ-N4.16 no es Blazor Hybrid?

**T-N4.8.2 MVVM en MAUI.** *Qué es:* temas de `IN/Temario-Stack-Dot-NET.md:L177-L186`; en Lab-E2E la página XAML toma su ViewModel como contexto de enlace, `BindingContext = _vm = vm` (`LE/src/MovilidadUrbana.MAUI/Pages/LocalidadesPage.xaml.cs:L12`), y el ViewModel es `LocalidadesViewModel … : ObservableObject` (`LE/src/MovilidadUrbana.MAUI/Presentation/Localidades/LocalidadesViewModel.cs:L14`) [E2]. *Qué no es:* un componente Razor: la vista es XAML y el estado vive en el ViewModel.
- *PI:* ¿dónde vive el estado de una pantalla MAUI para que la vista XAML sólo lo muestre?
- *PG:* ¿qué propiedad del ViewModel enlaza la lista de localidades?; ¿qué cambia si la pantalla se escribe en Razor con Blazor Hybrid?

**T-N4.8.3 Captura de un toque.** *Qué es:* «una sola pantalla, sin mapa ni formulario» (`IDEA:L115`), «Un toque crea el hallazgo» (L118), deshacer «durante unos segundos» (L125), GPS que falla (L127) [E2]. *Qué no es:* un formulario de alta como el del panel (`IDEA:L115`).
- *PI:* ¿cómo se registra un hallazgo sin señal y sin detenerse?
- *PG:* ¿qué se pierde si el agente toca mal y no hay deshacer?; ¿qué estado muestra lo que falta subir?

**Ejemplos:** EJ-N4.15, EJ-N4.16; A CONSTRUIR EJ-N4.17.

### 3.9 Hueco H-1: guía de usuario por nivel

Ficha de hueco asignada a este tema; no cuenta como unidad. Entregable «guía de usuario por nivel» (`PC:L345`) [E2], capacidad 15; ninguna unidad la trata y ningún núcleo trae su contenido [E1: `grep -n -i 'usuario por nivel'` sobre `00-Nucleos-Y-Cohesion.md`, las fichas R1–R6 y `Nucleos/*.md` sólo la halla en N4 y en su refutación, 2026-12-06]. El temario la asigna a este tema porque sus insumos son los flujos `FLU-` y la vista por nivel. **Escenarios:** E1, E2. **Prerrequisitos:** U-N4.2 (flujos `FLU-`), U-N4.5 (vista por nivel). **Nivel:** esencial (`PC:L345`). **Evaluación y ejemplos:** A CONSTRUIR, en I5 (T9–T10).

## 4. Ejemplos

Rutas verificadas con `ls` el 2026-12-06. Los existentes no traen salida registrada: cuentan como A CONSTRUIR hasta pasar G2.

### 4.1 Existentes

`EJ-N4.1` (T-N4.1.1; E1) `LE/src/WebBlazor.HolaMundo/`. `EJ-N4.2` (T-N4.1.1; E1) `MU/Components/App.razor:L15`, `L23`. `EJ-N4.3` (T-N4.2.2; E1) `MU/Components/Shared/SurfaceState.cs`, `EmptyState.razor`, `Skeleton.razor`, `UnavailableState.razor`. `EJ-N4.4` (T-N4.1.1, contraste T-N4.6.1; E1) `MU/Components/Shared/ReconnectionNotice.razor` (+ `.js`, `.css`): el `.js` es `<script … type="module">` (L5) y C# no lo invoca. `EJ-N4.5` (U-N4.3; E1) `MU/Components/Pages/Localidades.razor` (`Grid`, L150; `EditForm`, L42) y `.razor.cs:L176`. `EJ-N4.6` (T-N4.4.1; E2) `MU/Components/Pages/Encuesta.razor` (`/encuesta/{Paso:int}`, `Wizard` en L29). `EJ-N4.7` (T-N4.4.3; E1) `MU/wwwroot/css/Tokens.css`, `Componentes.css`. `EJ-N4.8` (T-N4.5.1; E1) `LE/src/WebBlazor.Login/Components/Pages/Account/Login.razor`, `Routes.razor:L3-L13`. `EJ-N4.9` (T-N4.2.1; E1) `DOC-UX:L197-L232`, `FLU-03`, documental y de otro dominio. `EJ-N4.15` (T-N4.8.2; E5) `LE/src/MovilidadUrbana.MAUI/Pages/`. `EJ-N4.16` (T-N4.8.1; E5) `LD/Concepts/Framework-Concept/Demo/`: cascarón MAUI (`UseMaui`, `…Shell.csproj:L30`) con contenido `Microsoft.NET.Sdk.BlazorWebAssembly` (`…Content.csproj:L1`); no es Blazor Hybrid. `EJ-N4.18` (T-N4.6.1) `TUS` (L2, L59, L76, L199-L205); página cliente del protocolo tus, el que la idea fija para el depósito de evidencias (`IDEA:L198`); R2 la nombra como material de Blazor (`R2:L81`).

El clon local de Lab-E2E no tiene `Resultados.razor`, que `E:04` lista (L55) [E1: `grep -rln 'page "/resultados"' LE/src`]; ningún ejemplo la usa.

### 4.2 A CONSTRUIR

- **EJ-N4.10** (U-N4.2; E1; incremento I2): `FLU` del alta de tramo con superficie, con ramas de rechazo del Core y su tabla de estados.
- **EJ-N4.11** (U-N4.3; E2; I3): alta de bacheo con valores de catálogo y rechazo de datos inválidos (`PA:L206`).
- **EJ-N4.12** (U-N4.3, U-N4.5; E1; I4): vista de consulta de sólo lectura del tramo, con estado «sin permiso».
- **EJ-N4.13** (T-N4.4.5; bloque X, opcional): biblioteca de clases Razor con `Dialog` y `Wizard`, sobre el esqueleto de `KB-PANEL` §2.1.
- **EJ-N4.14** (U-N4.7; E1, E2; I5): guion y registro de usabilidad de una tarea con un usuario de carga (`PA:L309`); la aceptación de T8.
- **EJ-N4.17** (T-N4.8.3; E5; X, opcional): captura de un toque con deshacer y contador de pendientes (`IDEA:L115-L127`).

Las unidades entran al caso (§7 del temario) así: U-N4.1 en I1 sobre la entidad de ejemplo, antes de U-N3.3, que configura el ingreso del panel, y en I2 sobre el tramo; U-N4.2 y U-N4.3 en I2; U-N4.3 otra vez en I3 (bacheo); U-N4.5 en I4; U-N4.7 → U-N5.7 y la ficha H-1 en I5; U-N4.4 y U-N4.6 en I6, con el orden U-N9.3 → U-N4.6 → U-N9.4; U-N4.8, EJ-N4.13 y EJ-N4.17 en X. Queda abierto en el temario: I2 lleva pantallas, pero el hito dice «39 h: A integra el tramo en modelo y base, sin pantalla» (`PC:L386`); lo resuelve el coordinador antes de integrar I1 e I2.

## 5. Evaluación y nivel

La evaluación se ancla a la definición de terminado (`PA:L239`: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …»), que no dice que los tutores evalúen con ella; el punto de cada unidad está en §3. **Esenciales:** U-N4.1, U-N4.2, U-N4.3, U-N4.5, la prueba y la tasa de éxito de U-N4.7, y H-1. **Complementarios:** U-N4.4, U-N4.6 y, de U-N4.7, heurísticas, tiempo y accesibilidad. **Opcionales:** U-N4.8 y el SUS. Se suma la **prueba de identificación**: dada la pregunta identificadora, nombrar el concepto y su vecino (criterio de esta comisión).

## 6. Relación con otros temas

Los documentos hermanos están en `CT/ARTIFACTs/Temas/`. **Toma de:** `01-Arquitectura-Clean-NET-Y-Dependencias.md` (U-N1.0, U-N1.3, U-N1.5); `02-Persistencia-Y-Esquema-Versionado.md` (U-N2.1); `03-Web-API-Identidad-Y-Autorizacion.md` (U-N3.1, U-N3.3, U-N3.4; terminado, punto 3: la API «antes de construir la pantalla»); `07-Desarrollo-Tradicional-Scrum.md` (U-N7.3); `10-Metodo-Preguntas-Forma-Y-Produccion.md` (forma y marcas). **Entrega a:** `09-Mapas-Y-GIS.md` (panel e interop, para U-N9.4); `05-Testing-Variantes-Y-Criterios.md` (flujos, estados y guion de usabilidad, para U-N5.7); `06-Entorno-Contenedores-Git-CICD.md` (el panel, para U-N6.4 y U-N6.5); `08-Desarrollo-Asistido-IA-SDD.md` (el flujo como especificación del agente); `CT/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md` (pantallas E1 y E2).

**Solapamientos resueltos por la integración** (`COH`, S-3, S-12, S-13): la usabilidad breve del alta, este tema escribe el guion y el tema 05 lo planifica y registra los defectos; el interop con JavaScript, este tema enseña el general y el tema 09 el componente de mapa; la captura sin conexión, este tema enseña el cliente y el tema 09 el mapa en el campo. **No cubre** el depósito de evidencias con tus (`IDEA:L198`): es extensión opcional del caso y, si se incluye, su contenedor es del tema 06.

## 7. Insumos para la segunda instancia

Por prioridad: EJ-N4.10 y EJ-N4.11 (flujo y pantallas del caso E1 → E2); la guía de U-N4.1 y U-N4.2, iniciación a Blazor que LD no tiene (`R2` §6); EJ-N4.12 y EJ-N4.14 (vista por nivel y usabilidad de T8); la guía de U-N4.3 a U-N4.6, adaptando los ejemplos de Lab-E2E al dominio vial; EJ-N4.13, EJ-N4.17 y H-1 (T9).

U-N4.2 y U-N4.7 se crean desde la base documental que da el pedido: `DOC-UX`, tema vigente de LD con frontmatter (`DOC-UX:L1-L12`), y el requisito de usabilidad del Plan (`PA:L309`). `UXG` queda como lectura de profundización: su audiencia declarada, «profesionales y estudiantes universitarios avanzados (UTN)» (`UXG:L8`) [E2], no es novel.

Ninguno se construye en esta corrida (`002` §5).

## 8. Fuentes y diferencias entre el núcleo y el artefacto

### 8.1 Siglas de las rutas

Raíz `/vm_ext/workspaces/workspace-dev`; `CT/` es `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. Las siglas `PC`, `PA`, `PM`, `S:`, `LE/`, `MU/`, `LD/`, `DOC-UX`, `ARQ`, `IDEA`, `IN/` y `KB-PANEL` están en el §0 de `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`; `MU/` es `LE/src/MovilidadUrbana.Web/`; `001` y `002`, pedido y contrato del expediente. Propias de este tema (núcleo N4 §0): `UXG` = `LD/Guides/UX-UI-Design/UX-UI-Guide/UX-UI-Guide.md`; `E:NN` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/NN_*.md`; `RD` = `LE/README.md`; `TUS` = `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor`; `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`; R1 a R6, las fichas de relevamiento que cita el mapa de núcleos. Árboles (2026-12-06): `LE` en `59399ba`, atrasado respecto del indexado `1f02f40`; `LD` en `19fa5b9`.

**Fuentes** (núcleo N4 §9): `PC:L178`, `L230-L232`, `L340`, `L344-L345` y `PA:L205-L207`, `L239`, `L249-L253`, `L261`, `L309` (alcance, stack, orden API → pantalla, niveles, terminado, trazabilidad, usabilidad); `PM:L45`, `L95-L97` (techo de 200 h; etapa 5, última); `DOC-UX` (L38-L105, L117-L129, L197-L232, L314-L325, L363, L381-L415); `UXG:L8`; `IN/Temario-Stack-Dot-NET.md:L177-L274` e `IN/Unidades-Tematicas.md:L13-L20`; `S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L274-L279`, `L339`; `IDEA:L115-L127`, `L193-L198`, `L204-L210`; `LE/src/` (rutas de §4), `RD:L16-L24`, `E:11` L60; `LD/Concepts/Framework-Concept/Demo/`; `TUS` y `R2:L81`; `KB-PANEL` L5, L68, L156-L161, L265, L818, L1190, L1705-L1712 (esqueleto, sin salida); las tres páginas web de §3, consultadas el 2026-12-06; R1 §2–§3, §5; R2 §3–§4, §6; R3 §1–§2, §4.4–§4.5; R4 §1.8, §5.

### 8.2 Diferencias entre el núcleo y el artefacto

Cuando difieren, manda el artefacto, posterior y verificado; en los seis casos se adopta.

1. **Consumo de la API:** el núcleo lo elevaba; el artefacto lo resuelve (K-I.1): el panel usa la API en loopback (§1.1).
2. **Guía de usuario por nivel:** el núcleo la elevaba sin dueño; el artefacto la asigna como H-1 (§3.9).
3. **Fecha y autor en el panel:** el núcleo lo dejaba abierto; el artefacto decide no agregarlo (§1.2).
4. **Captura sin conexión y tus:** el núcleo lo elevaba; el artefacto las deja como extensión opcional (§1.4).
5. **Biblioteca de clases Razor:** el núcleo la deja en U-N4.4; el artefacto, en el bloque X de opcionales (§4.2).
6. **ID del tema 03:** el núcleo citaba su versión 1.0; el artefacto los confirma contra la 1.1 (§3.3, §3.5).