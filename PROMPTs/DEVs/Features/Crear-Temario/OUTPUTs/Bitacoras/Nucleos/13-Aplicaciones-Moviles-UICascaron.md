| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | comisión constructora N13 (carta `EXP2/evidencia/002`, ronda 2.1, fase 1133) |
| Corrige | — (núcleo nuevo) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice, §3.2 (a ciegas; toda afirmación con su clase de ancla; un C sólo funda pregunta) y §3.3 («descripción, control o decisión»; «comportamiento no es restricción») de `KB/Knowledge-Mesa-De-Expertos-A-Pedido.md`; `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md`, índice y §3.3 |
| Insumos leídos | carta 002 entera; `REV` entero; `EXP2/actuaciones/001` §3-§4; `PLAN` §2 bis, §4.1-§4.4, §5.3, §5.5, §8, §9; N10 §4-§6; carta 010 («temático») y 026 §3; `ART` §0, §2, §4.1-§4.3, §5.1.5, §5.7.2, §7; N4 §4.8 y §7.1; N12 §1-§4 (forma); `UIC/` por índice y sección |

# N13 — Aplicaciones móviles con UICascaron (guía 7)

## Índice

0. [Siglas](#0-siglas) · 1. [Propósito y alcance](#1-propósito-y-alcance) · 2. [Voces de la comisión](#2-voces-de-la-comisión) · 3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas) · 4. [Plan de unidades](#4-plan-de-unidades) · 5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos) · 6. [Dependencias](#6-dependencias) · 7. [Contradicciones asignadas](#7-contradicciones-asignadas) · 8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia) · 9. [Propuestas evaluadas](#9-propuestas-evaluadas) · 10. [Preguntas a UICascaron](#10-preguntas-a-uicascaron) · 11. [Fuentes](#11-fuentes) · 12. [Lo que revisé y está bien](#12-lo-que-revisé-y-está-bien) · 13. [Control de cambios](#13-control-de-cambios)

## 0. Siglas

Raíz: `/vm_ext/workspaces/workspace-dev`. Valen las de `ART` §0 (`CT/`, `PM`, `PC`, `PA`, `IDEA`, `NI`, `LD/`, `LE/`, `KB/`) y las de la carta 002.

| Sigla | Ruta o significado |
| --- | --- |
| `UIC/` | `UICascaron-Framework/UICascaron/UICascaron/` en **`e63fe48`** [E1: `git -C … log --oneline -1` → `e63fe48 Merge pull request #7`; `status -sb` → `## main...origin/main`, 2026-12-08]. El árbol es ese commit |
| `DG`, `MFG` | `UIC/Developer-Guide.md` (1.0.0, borrador, L5-L9); `UIC/MAUI-Framework-Developer-Guide.md` («1.0.0-borrador · 2026-11-01», L16) |
| `T00` … `T08`, `T99` | `UIC/00-Marco.md` … `UIC/99-Anexos.md`, todos borrador |
| `POC/`, `ADR1` | `UIC/Demo/`, la PoC mínima desde el corte del 2026-12-07 (`POC/README.md:L10`); `UIC/Decisiones/ADR-0001-Contenedor-Nativo.md` |
| `PERFIL` | `UICascaron-Framework/UICascaron/.github/profile/README.md` (repo `.github` @ `84f311b`) |
| `MS-HWV` | https://learn.microsoft.com/en-us/dotnet/maui/user-interface/controls/hybridwebview?view=net-maui-10.0, abierta el 2026-12-08 (vistas MAUI 9, 10 y 11) |
| `MS-HOST` | https://learn.microsoft.com/en-us/aspnet/core/blazor/hosting-models?view=aspnetcore-10.0, abierta el 2026-12-08 |
| `NUGET` | `https://api.nuget.org/v3-flatcontainer/<paquete>/index.json` [E1: `curl`, 2026-12-08] |

**BLOQUEO: leer `UIC/` con `git -C UICascaron-Framework/UICascaron show e63fe48:<ruta>` — «fatal: no es un repositorio git» — prueba de una variable: con `-C UICascaron-Framework/UICascaron/UICascaron`, `git cat-file -t e63fe48` → `commit`, y es HEAD.** El repo está un nivel más abajo. Se leyó en el árbol verificando el commit con `git log`, la segunda vía de la carta.

**Términos.** **Contenedor nativo**: la app MAUI que se instala por tienda; «cascarón» es su nombre de jerga (`ADR1:L35`; `MFG:L143`). **Contenido**: las pantallas de negocio, Razor compilado a Blazor WebAssembly, que se bajan firmadas (`MFG:L145`). **OTA**: actualización que llega por la red, «sin pasar por Google Play ni App Store» (`DG:L34`). **Outbox**: tabla local donde cada operación que necesita servidor espera, escrita en la misma transacción que el dato (`MFG:L359-L360`).

## 1. Propósito y alcance

### 1.1 Foco, guía y marca

**Lo que decide quien pidió** (AJ-2, `REV:L23`) [E4: asentado en `PLAN:L92`]: una guía «que se base en las anteriores para lo que se esta haciendo en UICascaron», porque los de la PPS, «por lo menos en una extensión», van a necesitar «una aplicación tipo como la de la PoC de relevamiento vial»; «explicando fundamentos de maui y blazor hibrido, pero siempre mediante el framework».

**Lo que rige sobre ese texto** (`REV:L56-L57`) [E4]: el contenido «**no es Blazor Hybrid** (`BlazorWebView`). Es Blazor WebAssembly publicado aparte y servido en un `HybridWebView`»; «Blazor Hybrid entra como contraste en una línea». Donde AJ-2 dice «blazor hibrido», N13 lee eso. Es una corrección técnica de la presidencia, «que se le avisa a quien pidió» (`REV:L58`): queda pendiente ese aviso.

**Foco:** derivado de A. La app es un **segundo cliente** de la aplicación Clean de la guía 1 y usa su API como servidor; el centro no cambia. **Guía:** la 7, última de la construcción (`PLAN:L451`); usa la 1, la 2 y el complemento de Mapas (`PLAN:L201`). **Ruta:** RL-6, «1, 2, el complemento de Mapas y 7» (`PLAN:L242`), adoptada (§9).

**Marca PPS: opcional, en todas las unidades.** El Plan nombra la captura móvil fuera de la etapa base: «5 inventario móvil (última, por decisión del organismo)» (`PM:L95-L97`); «P3 Inventariado móvil | Celular con GPS y foto, cola local, sincronización, validación» (`PA:L72`); el panel «no funciona sin conexión → la carga desde el celular (Etapa 5) necesitará otro cliente» (`PC:L231`) [E2]. Por N10 §5.4, es opcional. La guía va completa, porque la marca dice qué usa la PPS y no cuánto se desarrolla (`PLAN` §4.4). Fija lo que `PLAN:L257` dejó para la 2.1.

### 1.2 Temas dueños (`PLAN:L229`, «La app móvil con UICascaron»)

| Dueño N13 | Lo nombra y remite |
| --- | --- |
| Por qué otro cliente; contenedor nativo y contenido | Interactive Server y su circuito: U-N4.1 |
| `MauiProgram` y lo que registra | Host, `Program.cs` y contenedor de servicios: unidad de AJ-9 (guía 1, ENM-D) |
| Blazor WebAssembly en `HybridWebView`; Blazor Hybrid como contraste | Componentes: N4; interop JS: U-N4.6; bundle JS: N4 (ENM-E) |
| Puente, catálogo de capacidades y contrato versionado | — |
| OTA firmada con vuelta atrás; qué es firmar y verificar (T-N13.5.4) | CI: U-N6.6 (`ART:L1088`). N6 no trata la firma digital [E1: `grep -c -i 'firma digital\|ECDSA'` en `06-*.md` → 0]: N13 es su dueño |
| Base local, outbox, sincronizador | Persistencia y transacción del servidor: N2 |
| Estado de red y sesión del dispositivo | Identidad en el servidor: U-N3.3, U-N3.4; «auth en MAUI» de U-N3.7 (`ART:L691`) pasa a remitir aquí (K-N13.4) |
| Compuerta del framework y rojos provocados | Qué prueba lleva cada capa: T-N5.1.4 |
| La captura de un toque, con cámara, audio y GPS | Mapa sin conexión y proximidad: U-N9.5 |

### 1.3 Escenarios, contextos, actores y lo que queda fuera

- **Escenarios:** **E5**, «Relevamiento sin señal: un toque crea el hallazgo» (`ART:L145`), el propio; E2 (`ART:L142`), por el alta de un activo con catálogo; E1, por los tramos que la app baja. Prueba de concepto: **PdC-8**, captura sin conexión (`ART:L1256`; `NI:L407`).
- **Contextos:** C2 en su rama «captura MAUI sin conexión» (`ART:L154`); C1; C5, que suma «pendiente de subir».
- **Actores:** la cuadrilla, que en el caso sólo entra en `X` (`NI:L52`); quien maneja no toca la app (`IDEA:L114-L115`); planeamiento recibe la alerta (`IDEA:L123-L124`).
- **Fuera:** el compromiso de 60 h (E5 está en `X`, `NI:L104`); iOS como práctica, «Diseño sin ensayo, NO VERIFICADO» (`DG:L523`); la API del framework como estable, porque hoy se citan los conceptos (`REV:L53`); MAUI general (XAML, MVVM, navegación), salvo lo que usa el contenedor nativo; datos reales (carta 002, regla 8).

## 2. Voces de la comisión

| Voz | Aportó | Objetó |
| --- | --- | --- |
| V-MOV | Los ocho fundamentos de `REV:L59-L67` como esqueleto; la regla de frontera: «si algo necesita un permiso o un código nativo que el catálogo no tiene, va al contenedor nativo y viaja por tienda» (`MFG:L856`) | Enseñar XAML y MVVM «por las dudas» |
| .NET | Versiones que fija el framework (§4.0), de `POC/` | Citar `DG` §5.2 como está (§12, ítem 2) |
| Diseño web | El sistema V2 «donde aplique» (`PLAN:L345`) | Ponerlo en la pantalla de captura, que es «un botón grande por cada clasificación», sin menús (`IDEA:L115-L116`) |
| UX | «Qué dice el sistema cuando no pudo» (`KB-MESA` §3.3): cuatro estados de red con su aviso (`MFG:L1315-L1318`); el deshacer (`IDEA:L125`) | Una actualización que bloquee: el flujo que nunca bloquea es propuesta no implementada (`DG:L511`) |
| QA | Compuerta y rojos provocados como lo propio (`T04` §2) | Repetir los niveles de prueba de la guía 2 |
| Contenidos académicos | Abrir cada unidad con qué se aprende y qué se necesita (N10 §4); perfil de entrada de `DG:L63`: sabe C#, .NET básico y git; «no conoce MAUI, Blazor WebAssembly, firma digital ni integración continua» | Depender de una API en borrador: se enseña por concepto |
| V-NOV | Leyó §3 y los objetivos | Siete marcas (abajo) |

**Desacuerdos.** (1) V-MOV y .NET: .NET quería una unidad de MAUI «de base»; queda lo que usa el contenedor (U-N13.2), por el literal «siempre mediante el framework». (2) Diseño y UX: la captura sigue a `IDEA`; la lista del día y el mapa usan los tokens V2 de la guía 1 (N4, AJ-6); el estilo propio de UICascaron es la fase 594, pendiente (`REV:L77`), pregunta U-3. (3) QA y académica: U-N13.7 enseña lo del framework y remite a T-N5.1.4.

**V-NOV marcó, y quedó así:** «cascarón» → «contenedor nativo», con la jerga una vez; «OTA» y «outbox» → definidos en §0 y en su tema; «arranque en frío» → «la app se abre con su proceso cerrado» (`DG:L174`); «sobre JSON-RPC» → «un solo método que recibe un pedido con nombre y datos»; «staging» y «semilla» → glosados en T-N13.5.2; «idempotencia» → «mandar dos veces no crea dos hallazgos»; «predicado de compatibilidad» → «la regla que decide si una versión del contenido puede correr en este contenedor». **Declarado:** la guía 7 supone leídas la 1 (con AJ-9 y N3) y la 2.

## 3. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TB
  P["¿Por qué el panel no sirve en el camino? · U-N13.1"] --> A["Contenedor nativo · tienda · U-N13.2"]
  P --> C["Contenido Blazor WASM en HybridWebView · U-N13.3"]
  C <-->|un solo método, catálogo| B["Puente de capacidades · U-N13.4"]
  A --> B
  C --> O["OTA firmada y vuelta atrás · U-N13.5"]
  A --> L["Base local, outbox, red y sesión · U-N13.6"]
  L -->|con red y sesión| API["API de la guía 1 · N3"]
  O & B & L --> G["Compuerta · U-N13.7"]
  B & L & API --> I["Un toque crea el hallazgo · U-N13.8 · E5, PdC-8"]
  N9["U-N9.5 mapa sin conexión"] -.-> I
```

**Cadena de preguntas** (N10 §3.1): (1) ¿Por qué el panel no sirve sin señal? (`PC:L231`) → otro cliente. (2) ¿Qué tiene que hacer? GPS, foto, cola local, sincronización (`PA:L72`). (3) ¿Qué cambia seguido y qué casi nunca? → contenedor y contenido. (4) ¿Qué arranca primero y qué registra? → `MauiProgram`. (5) ¿Dónde corren las pantallas? → en un WebView, porque es lo que se puede actualizar sin tienda (`DG:L134-L136`). (6) ¿Cómo pide una pantalla la cámara? → por el puente, nunca con la API del navegador (`T02:L94`). (7) ¿Cómo llega una pantalla nueva? → OTA. (7 bis) ¿Cómo sabe el teléfono quién la publicó? → la firma: clave privada, clave pública y hash. (7 ter) ¿Y si viene rota? → vuelta atrás. (8) ¿Qué pasa con un hallazgo sin señal? → base local y outbox. (9) ¿Cuándo se envía y en nombre de quién? → estado de red y sesión. (10) ¿Cómo sé que no rompí lo que andaba? → la compuerta. (11) ¿Cómo llega a la API de la guía 1? → la integración.

## 4. Plan de unidades

### 4.0 Reglas comunes

- **Marca PPS: opcional** en las ocho (§1.1). Foco derivado de A; C2, con C1 y C5.
- **UICascaron se cita por commit y por concepto, no por API** (`REV:L55`; `PLAN:L346`). Toda firma de código de `UIC/` va «en `e63fe48`».
- **Dónde se practica:** RelevamientoVial «Todavía no existe» (`PERFIL:L28`) y «Empieza después de la encuesta» (`PERFIL:L38`). Mientras tanto, la PoC mínima de `POC/`, con dos pantallas y «una acción de cada clase» (`POC/README.md:L11-L12`), y la app de plantilla de UICascaron (paquetes 0.1.0; `REV:L72`, L76).
- **Datos:** lo vial es inventado, ILUSTRATIVO.
- **Versiones:** la que fija el framework en `e63fe48` (la regla de `ART:L1071`, aplicada aquí); nuget.org es la señal de obsolescencia.

| Pieza | Framework (`e63fe48`) | Oficial, 2026-12-08 |
| --- | --- | --- |
| .NET SDK | 10.0.400, `rollForward: latestPatch` (`POC/global.json:L3-L4`) | Si un solo `global.json` en `RG/` (`PLAN:L310`) sirve a la guía 6 (10.0.403) y a la 7: SIN VERIFICAR, etapa 0 |
| `Microsoft.Maui.Controls` | 10.0.20 (`POC/Directory.Build.props:L26`) | 10.0.130 en la línea 10.0; 11.0.20 la última (`NUGET`) |
| `Microsoft.AspNetCore.Components.WebAssembly` | 10.0.11 (L32) | 10.0.16; 11.0.1 la última (`NUGET`) |
| `Microsoft.EntityFrameworkCore.Sqlite` | 10.0.11 (L33) | 10.0.16; 11.0.1 la última (`NUGET`) |
| WebView de Android | ≥ 94 (`DG:L77`) | `HybridWebView`: páginas para MAUI 9, 10 y 11 (`MS-HWV`) |

### U-N13.1 ¿Por qué otro cliente? Del panel sin señal a la app que se actualiza sola

- **Escenarios:** E5 · C2. **Objetivo:** explicar por qué la captura no puede ser el panel y dibujar qué viaja por tienda y qué por el canal. **Prerrequisitos:** U-N4.1, U-N1.2. **Marca PPS:** opcional. **Evaluación:** sólo identificación (N10 §5.5), como U-N4.8 (`ART:L733`); no ejercita un punto de la definición de terminado (`PA:L239`).

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.1.1 El panel no anda sin red | Blazor Server: «There's no offline support. If the client connection fails, interactivity fails» (`MS-HOST`); «necesitará otro cliente» (`PC:L231`) · no es un problema de la red del organismo | ¿Qué deja de andar en el panel cuando se corta la señal? | ¿Qué pide la etapa 5? (`PA:L72`); ¿qué sigue haciendo el panel? |
| T-N13.1.2 Contenedor nativo y contenido | El contenedor no trae pantallas de negocio; el contenido sí, y lo baja el contenedor (`MFG:L143-L145`) · no es un sitio web dentro de la app: «Un sitio remoto en vivo no anda sin red» (`MFG:L219`) | ¿Qué parte de la app cambia sin pasar por la tienda? | ¿Dónde va algo que pide un permiso nuevo? (`MFG:L856`); ¿y una pregunta nueva del formulario? |
| T-N13.1.3 Lo que permiten las tiendas | Play excluye el código que corre en un intérprete, «such as JavaScript in a webview» (cita de `DG:L129-L131`, consultada por UICascaron); `.wasm`: «Ninguna política lo nombra» (`DG:L512`) · no es una autorización: la página de Play no la abrió esta comisión, SIN VERIFICAR | ¿Por qué las pantallas tienen que correr en un WebView para actualizarse solas? | ¿Qué riesgo queda abierto?; ¿qué cambio no podría llegar sin tienda? |

- **Metodología.** B: historia «como agente quiero registrar un bache sin señal» (ILUSTRATIVO) con su criterio. C: el criterio en la spec, con la frontera como restricción. Actividad: sobre `DG` §4.2 (L139-L169), marcar qué viaja por tienda y qué por el canal.
- **Ejemplos:** EJ-N13.1; EJ-N4.16 (lo usa). **Criterio:** ninguna pantalla de negocio en el contenedor nativo.

### U-N13.2 El contenedor nativo: `MauiProgram`, permisos y pantallas propias

- **Escenarios:** E5 · C2. **Objetivo:** leer el `MauiProgram` de la PoC, decir qué registra y con qué vida, y ubicar los permisos que declara. **Prerrequisitos:** la unidad de AJ-9 (guía 1), dueña del contenedor de servicios; U-N13.1. **Marca PPS:** opcional. **Evaluación:** identificación y lectura comentada; el ejercicio 1 ejercita en parte DoD 4, «el sistema levanta desde cero» (`PA:L239`).

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.2.1 `MauiProgram` | `UseMauiApp<App>()` y los servicios del contenedor como `AddSingleton` (`POC/src/UICascaron.Shell/MauiProgram.cs:L24-L52`) · no es `Program.cs` de ASP.NET Core, aunque aplica la idea de AJ-9 | ¿Dónde se arma el grafo de objetos del contenedor? | ¿Qué servicio vive toda la app, y por qué?; ¿qué se rompe si falta un registro? |
| T-N13.2.2 Permisos por tienda | La PoC declara `ACCESS_NETWORK_STATE`, `INTERNET` y `USE_BIOMETRIC` (`POC/src/UICascaron.Shell/Platforms/Android/AndroidManifest.xml:L12-L14`); cámara, micrófono y ubicación no · no lo pide el contenido: «Permisos, código nativo y SDK sólo cambian por tienda» (`MFG:L220`) | ¿Qué cambio obliga a publicar en la tienda? | ¿Qué permiso suma la foto?; ¿qué pasa con los teléfonos sin actualizar? |
| T-N13.2.3 Pantallas propias | XAML sólo para arranque, diagnóstico, «WebView viejo» y estado terminal (`DG:L145`; L189-L192) · no es MVVM de negocio; MVVM queda en T-N4.8.2 como contraste | ¿Qué muestra la app si el contenido no arranca? | ¿Qué ve el agente con un WebView menor a 94?; ¿por qué esa pantalla no puede ser del contenido? |
| T-N13.2.4 Ciclo de vida | La app se bloquea «en frío y al volver de segundo plano después de 5 min» (`DG:L243-L244`); en frío: la app se abre con su proceso cerrado (`DG:L174`) · no es el ciclo de un componente Razor | ¿Qué hace la app al volver de segundo plano? | ¿Qué se pierde si el sistema mata el proceso?; ¿qué cambia entre abrir en frío y volver? |

- **Metodología.** B y C iguales: se lee el framework. Actividad: ejercicio 1, «Compilar sin instalar nada» (`DG:L275-L284`), en un contenedor.
- **Ejemplos:** EJ-N13.1, EJ-N13.2. **Criterio:** distingue lo que registra el contenedor de lo que registra el contenido.

### U-N13.3 El contenido: Blazor WebAssembly en un `HybridWebView`

- **Escenarios:** E5 · C2. **Objetivo:** explicar dónde corre una página del contenido, cómo llega al WebView sin servidor HTTP y por qué no es Blazor Hybrid. **Prerrequisitos:** U-N13.1; U-N4.1, U-N4.6. **Marca PPS:** opcional. **Evaluación:** sólo identificación; el ejercicio 8 en verde es práctica, sin punto de la definición de terminado (`PA:L239`).

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.3.1 Tres modelos de hospedaje | WebAssembly corre «client-side in the browser on a WebAssembly-based .NET runtime»; en Blazor Hybrid, «Razor components run directly in the native app (not on WebAssembly)» (`MS-HOST`). UICascaron usa el primero en el WebView (`MFG:L207-L211`) · no es Blazor Hybrid, cuyo código «no se puede bajar sin reinstalar» (`MFG:L209`) | ¿Dónde corre el C# de una pantalla del contenido? | ¿Qué gana y qué pierde frente a Blazor Hybrid? (tabla de `MS-HOST`); ¿por qué la idea decía Hybrid? (K-N13.2) |
| T-N13.3.2 `HybridWebView` | Hospeda «arbitrary HTML/JS/CSS content in a web view» y lo comunica con C# (`MS-HWV`) · no es `BlazorWebView` | ¿Qué control muestra el contenido? | ¿Por qué no `HybridRoot`? (`T02:L109`); ¿qué cambia si fuera `BlazorWebView`? |
| T-N13.3.3 Servir sin servidor | `HybridWebView` «can intercept and respond to web requests … supplying local responses» (`WebResourceRequested`, `MS-HWV`); la PoC sirve así la versión activa (`POC/src/UICascaron.Shell/Pages/ContenidoPage.xaml.cs:L37-L43`) · no es un servidor local; Android no admite esquemas propios (`MS-HWV`) | ¿De dónde saca el WebView los archivos de la versión activa? | ¿Qué pedidos deja pasar, y por qué? (`T02:L112-L114`); ¿qué pasa sin versión activa? |
| T-N13.3.4 Componentes y publicación | Lo de Blazor que el contenido usa (`REV:L62`), publicado aparte y sin AOT (`DG:L134-L136`) · no es el panel: no hay circuito | ¿Qué se publica cuando se publica el contenido? | ¿Qué se prueba sin teléfono?; ¿qué componente de la guía 1 se reusa? |
| T-N13.3.5 El arranque del contenido: `Program.cs`, rutas e inyección | `WebAssemblyHostBuilder.CreateDefault`, los servicios del puente como `AddScoped`, que en WebAssembly «equivale a una instancia por arranque del contenido» (`POC/src/UICascaron.Content/Program.cs:L16-L28`); `Router` (`…/App.razor:L1`) y `@page` en `Pages/Inicio.razor:L1` y `Pages/Formulario.razor:L1`. El porqué del contenedor de servicios es de la unidad de AJ-9 · no es `MauiProgram` (T-N13.2.1) ni el host de ASP.NET Core | ¿Qué arranca primero dentro del WebView? | ¿Por qué `AddScoped` vale una vez por arranque?; ¿cómo llega el formulario a su ruta? |

- **Metodología.** B: el formulario de la PoC contra la historia. C: la spec declara las capacidades de la pantalla. Actividad: ejercicio 8, «El contenido en un navegador» (`DG:L401-L408`).
- **Ejemplos:** EJ-N13.3, EJ-N13.4; EJ-N4.16 (lo usa). **Criterio:** no confunde `HybridWebView` con `BlazorWebView`.

### U-N13.4 El puente de capacidades

- **Escenarios:** E5 · C2. **Objetivo:** escribir el pedido de una pantalla al contenedor y declarar sus capacidades con `requires` u `optional`. **Prerrequisitos:** U-N13.2, U-N13.3. **Marca PPS:** opcional. **Evaluación:** una declaración revisada contra el catálogo: DoD 4, «revisada» (`PA:L239`).

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.4.1 Un solo método | «El único canal por el que el contenido del WebView le pide algo al cascarón», `Call(sobre)` con `SetInvokeJavaScriptTarget` (`T02:L45-L47`; `MS-HWV`, «Invoke C# from JavaScript») · no es la API del navegador, «Prohibidas para el contenido» (`T02:L94`) | ¿Por dónde pide una pantalla la ubicación? | ¿Qué responde el contenedor si no la tiene?; ¿por qué no `navigator.geolocation`? |
| T-N13.4.2 Catálogo, `requires`, `optional` | Una entrada por capacidad, con versión (`T02:L55-L56`); la PoC tiene `device.info`, `network.status` y `auth.session` (`POC/src/UICascaron.Core/Contracts/Puente/CatalogoDeCapacidades.cs:L37-L49`) y declara `camera.capture` como opcional sin tenerla: la pantalla esconde la función (`T02:L63-L64`) · no es un permiso de Android | ¿Qué hace la pantalla si el teléfono no ofrece cámara? | ¿Cuándo `requires` y cuándo `optional`?; ¿qué pasa si falta una `requires`? |
| T-N13.4.3 El contrato | Métodos, catálogo y transporte, con versión; método nuevo es menor, quitar uno es mayor (`T02:L163-L168`). Antes de activar un contenido, el contenedor lee lo que declara (puente compatible, capacidades `requires`, motor mínimo) y, si no coincide, no lo activa y sigue con la anterior: el **predicado de compatibilidad**, la regla que decide si una versión del contenido puede correr en este contenedor (`T02:L120`, L131-L133) · no son interfaces C# compartidas (`T02:L93`) | ¿Qué cambio del puente pide un contenedor nuevo? | ¿Dónde aparece el error de un método faltante? (`T02:L85-L87`); ¿qué contenido no se activa en un contenedor viejo? |
| T-N13.4.4 Cámara, audio y GPS | Lo que pide el caso (`IDEA:L118-L122`; `PA:L72`). En `e63fe48` no están en el catálogo y son «foco» de RelevamientoVial (`PERFIL:L55`) · A CONSTRUIR; pregunta U-1 | ¿Qué capacidad nueva pide la captura? | ¿Qué pasa en un contenedor viejo?; ¿qué permiso de Android suma cada una? |

- **Metodología.** B: criterio «sin cámara, el botón no aparece» (ILUSTRATIVO). C: la capacidad como restricción de la spec. Actividad: sumar una pregunta al formulario y ver que el contrato no cambia.
- **Ejemplos:** EJ-N13.5; EJ-N13.13 (AC). **Criterio:** ninguna API del navegador para el dispositivo.

### U-N13.5 Actualizar sin tienda: OTA firmada con vuelta atrás

- **Escenarios:** E5 · C2. **Objetivo:** publicar y firmar una versión, verla activarse en el próximo arranque en frío (la app se abre con su proceso cerrado, `DG:L174`) y volver sola a la anterior si no confirma «Listo». **Prerrequisitos:** U-N13.3; U-N6.2 y U-N6.3, sólo para correr los ejercicios en un contenedor. La firma digital, que el lector no conoce (`DG:L63`), se enseña aquí (T-N13.5.4). **Marca PPS:** opcional. **Evaluación:** sólo identificación; el ejercicio 6, con el rojo de la firma visto, es práctica sin punto de la definición de terminado (`PA:L239`).

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.5.1 Bajar no es aplicar | Se baja en segundo plano y se activa en el próximo arranque en frío (`DG:L173-L174`) · no es actualizar mientras se captura | ¿Cuándo empieza a correr lo que se bajó? | ¿Qué ve el agente mientras baja?; ¿por qué no se activa enseguida? |
| T-N13.5.4 Firmar y verificar: clave privada, clave pública y hash (se lee antes de T-N13.5.2) | Quien publica firma con su clave privada, que «no sale de quien publica»; el teléfono verifica con la pública. Se firma con ECDSA P-256 y SHA-256 (ES256) sobre los bytes exactos del índice, que fija el `sha256` de cada paquete (`MFG:L606-L609`; `T01:L107`). Un servidor comprometido o un intermediario «no pueden fabricar una firma válida sin la clave privada» (`MFG:L623`) · no es TLS: la confianza «no depende del servidor ni de TLS» (`MFG:L623`) | ¿Qué tiene el teléfono para saber que el índice no lo armó otro? | ¿Por qué la privada no se versiona? (`MFG:L2159`); ¿qué pasa si se genera un par nuevo? (`MFG:L2171`) |
| T-N13.5.2 Nada sin firma | Índice verificado con ECDSA P-256 antes de leerlo, vence a los 30 días (`DG:L175`); lo bajado y verificado espera en *staging*, un directorio aparte, hasta activarse (`MFG:L284`); la app trae una **semilla**, la primera versión firmada (`MFG` §3.6, L752) · no es HTTPS | ¿Cómo sabe el teléfono quién publicó? | ¿Qué pasa si el índice venció?; ¿qué muestra la app recién instalada sin red? |
| T-N13.5.3 Hacia adelante y vuelta atrás | No hay «bajar de versión» (`DG:L176`); sin «Listo» en dos cargas, vuelve a la anterior (`MFG:L468`; `T02:L139`; `T01` §4.3) · no es *rollback* remoto (`MFG:L222`) | ¿Qué hace el teléfono si la versión nueva no arranca? | ¿Cómo se corrige una versión mala?; ¿se vuelve a activar una fallida? |

- **Metodología.** La publicación como tarea con su lista (`MFG` §3.10, L815). Actividad: ejercicios 6 y 9 (`DG:L350-L385`, L410-L430); el 9 pide WebView ≥ 94.
- **Ejemplos:** EJ-N13.6, EJ-N13.7. **Criterio:** el rojo de la firma se ve antes de dar por buena la publicación.

### U-N13.6 Sin red y con cuenta

- **Escenarios:** E5, E2 · C2, C5. **Objetivo:** guardar un hallazgo sin señal, verlo pendiente y explicar cuándo y en nombre de quién se envía sin duplicarse. **Prerrequisitos:** U-N13.4; U-N2.1, U-N3.3. **Marca PPS:** opcional. **Evaluación:** DoD 5, fecha y autor en toda escritura (`PA:L239`); ejercicio 10.

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.6.1 Base local | Se trabaja contra SQLite con EF Core; el contenido le pide al contenedor que guarde (`MFG:L350-L355`) · no es una caché de la API | ¿Contra qué base trabaja la pantalla sin señal? | ¿Qué datos de referencia se bajan antes?; ¿por qué el contenido no abre la base? |
| T-N13.6.2 Outbox | Fila pendiente en la misma transacción que el dato (`MFG:L359-L360`); pasada cada 30 s con espera exponencial (`MFG:L361-L362`) · no es «sincronizar antes de actualizar» (`T02:L97`) | ¿Dónde espera un hallazgo hasta que vuelve la señal? | ¿Qué pasa con lo pendiente si llega otra versión? (`DG:L179`); ¿por qué en la misma transacción? |
| T-N13.6.3 Idempotencia y carta muerta | Idempotencia: mandar dos veces no crea dos hallazgos, gracias a una clave por fila, con su dueño (`T02:L66-L67`); orden por entidad (`MFG` §5.4, L1209-L1262). Carta muerta: las filas que el servidor rechazó o que reintentar no arregla; «no se borran», se muestran al usuario y en Diagnóstico (`MFG:L1250`) · no es reintentar sin control | ¿Por qué el servidor no duplica un envío doble? | ¿Qué hace la API de la guía 1 con la clave? (N3); ¿qué ve el agente de una fila en carta muerta? |
| T-N13.6.4 Clases de acción y red | «SoloLocal», «Encolable», «SoloEnLinea» (`POC/README.md:L12`); cuatro estados de red con aviso (`MFG:L1315-L1318`), porque la conectividad «no garantiza que el servidor responda» (`MFG:L1309`) · no es `Connectivity` solo | ¿Qué acción se puede hacer sin señal? | ¿Qué dice la app si hay red y no servidor?; ¿de qué clase es guardar un hallazgo? |
| T-N13.6.5 Sesión | El contenido nunca ve tokens; sólo recibe `auth.session` (`DG:L241-L243`); se desbloquea con la seguridad del teléfono (`IDEA:L196`). ROPC sólo vale con el emisor de ensayo; en producción, OAuth 2.0 para aplicaciones propias o el navegador del sistema (`DG:L240-L241`) · no es el ingreso del panel (U-N3.3) | ¿En nombre de quién se envía un hallazgo de hace tres días? | ¿Qué pasa con lo pendiente al cerrar sesión? (`DG:L179`); ¿por qué el contenido no ve el token? |

- **Metodología.** B: criterios «sin señal queda pendiente» y «al volver se envía una vez» (ILUSTRATIVO). C: los mismos en la spec. Actividad: el paso 2 del recorrido, «Por enviar: 1» (`DG:L220`); ejercicio 10 (`DG:L431-L486`).
- **Ejemplos:** EJ-N13.8, EJ-N13.9; EJ-N13.14 (AC). **Criterio:** ningún hallazgo se pierde ni se duplica.

### U-N13.7 Probar la app y proteger lo que funciona

- **Escenarios:** E5, E4 · C1. **Objetivo:** correr la compuerta local, provocar un rojo con `etapas/`, verlo y deshacerlo. **Prerrequisitos:** U-N5.2; U-N6.1, U-N6.6. **Marca PPS:** opcional. **Evaluación:** DoD 2 como compuerta: el rojo visto antes del verde.

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.7.1 La compuerta | «El conjunto de pruebas que un PR tiene que pasar para poder fusionarse»; `ci-local.sh` corre lo mismo que el runner (`T04:L44-L46`) · no es la regla por capa, que es de T-N5.1.4 | ¿Qué pasa un cambio antes de llegar a un teléfono? | ¿Qué suite mira el contrato?; ¿por qué correrla antes del PR? |
| T-N13.7.2 Rojo provocado | «Un cambio mínimo que debe hacer fallar una suite» (`T04:L51-L52`); parches en `POC/etapas/` · no es una prueba que falla por azar | ¿Cómo sé que la prueba vería el error? | ¿Qué parche rompe el contenedor?; ¿cómo se deshace el parche? |
| T-N13.7.3 Contenido sin teléfono | Chromium sin ventana con el puente simulado (`DG:L401-L408`) · no prueba permisos ni red | ¿Qué se prueba sin dispositivo? | ¿Qué queda para el emulador?; ¿qué responde el puente simulado? |

- **Metodología.** B: el plan de la guía 2 con una fila para el puente. C: la verificación de la spec contra la compuerta. Actividad: ejercicios 2 a 4 (`DG:L286-L340`).
- **Ejemplos:** EJ-N13.10, EJ-N13.3. **Criterio:** ningún rojo sin su salida.

### U-N13.8 Integración: un toque crea el hallazgo y la API de la guía 1 lo recibe

- **Escenarios:** E5, E2 · C2, C5. **Objetivo:** construir sobre la app de plantilla de UICascaron (paquetes 0.1.0) la captura del caso y su envío a la API de la guía 1, y demostrar PdC-8. **Prerrequisitos:** U-N13.1 a U-N13.7; U-N3.1, U-N3.4, U-N3.6; U-N9.5. **Marca PPS:** opcional. **Evaluación:** DoD 1 (criterios demostrados ante un compañero, `PA:L239`) y DoD 5.

| Tema | Qué es · qué no es · fuente | Pregunta identificadora | Guías |
| --- | --- | --- | --- |
| T-N13.8.1 Un toque | «una sola pantalla, sin mapa ni formulario»; «Un toque crea el hallazgo ya clasificado, con su fecha, hora y ubicación»; un problema que ocupa un tramo, con «un botón que se prende al empezar y se apaga al terminar» (`IDEA:L119-L120`); deshacer; la lista del día; GPS que falla (`IDEA:L115-L127`) · no es el ABM del panel. Toma T-N4.8.3 (K-N13.1) | ¿Cómo se registra un hallazgo sin señal y sin detenerse? | ¿Qué muestra lo que falta subir? (`IDEA:L126`); ¿cómo se registra una banquina sin desmalezar de 2 km? |
| T-N13.8.2 La alerta | Crea el hallazgo «y avisa a planeamiento en cuanto se sube» (`IDEA:L123-L124`) · no es aviso en tiempo real sin red | ¿Qué hallazgo no espera al cierre? | ¿Qué clase de acción es? (T-N13.6.4); ¿qué pasa si se toca sin señal? |
| T-N13.8.3 La API como servidor | El receptor del outbox es un endpoint de la guía 1, con autor de la identidad (U-N3.6) y la clave de T-N13.6.3 · PROPUESTA: UICascaron no lo compromete; lo fija el normalizado de su Fase Previa (`REV:L73`) | ¿Qué endpoint recibe el hallazgo, y quién es el autor? | ¿Qué devuelve si llega dos veces?; ¿qué devuelve con la sesión vencida? |
| T-N13.8.4 Evidencias pesadas | «Evidencia grande con subida reanudable», foco de RelevamientoVial (`PERFIL:L57`); la idea fija tus (`IDEA:L198`), con su página cliente en EJ-N4.18 · A CONSTRUIR; pregunta U-2 | ¿Cómo sube un video con señal intermitente? | ¿Qué pasa si se corta a la mitad?; ¿se suma al hallazgo antes de subir? |

- **Metodología.** B: la porción E5 con historias, backlog y plan de pruebas (guía 3). C: spec, plan y tareas (guía 5). Actividad: PdC-8, «Una captura probada con red · la red simulada que nombra la idea» (`NI:L407`).
- **Ejemplos:** EJ-N13.11 a EJ-N13.14; EJ-N13.15 cuando exista. **Criterio:** sin señal, reconexión y envío único, con el autor correcto en la base de la guía 1.

## 5. Tabla consolidada de ejemplos

Rutas verificadas con `ls` el 2026-12-08, relativas a `UIC/` @ `e63fe48`. **E** sin asterisco: un archivo de `POC/` que se lee; es lectura de código y no requiere corrida. **E\***: un ejercicio de `DG` o una corrida sin salida registrada en esta comisión; cuenta como A CONSTRUIR hasta pasar G2 (N10 §6.2). Tipo: P puntual, I integración. Carpeta propuesta: `07-Aplicaciones-Moviles-UICascaron/` (`PLAN:L319`).

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N13.1 | T-N13.1.2, T-N13.2.1 | P | E\* | ejercicio 1, «Compilar sin instalar nada» (`DG:L275-L284`) | E5 | Entorno de la app |
| EJ-N13.2 | T-N13.2.1, T-N13.2.2 | P | E | `POC/src/UICascaron.Shell/MauiProgram.cs`; `…/Platforms/Android/AndroidManifest.xml` | E5 | Qué registra y qué permisos pide |
| EJ-N13.3 | T-N13.3.4, T-N13.7.3 | P | E\* | ejercicio 8, contenido en navegador (`DG:L401-L408`: «No se corrió en esta guía») | E5 | Pantallas sin teléfono |
| EJ-N13.4 | T-N13.3.3 | P | E | `POC/src/UICascaron.Shell/Hosting/ServidorDeContenido.cs`; `…/Pages/ContenidoPage.xaml.cs:L37-L43` | E5 | Servir la versión activa |
| EJ-N13.5 | T-N13.4.2 | P | E | `POC/src/UICascaron.Core/Contracts/Puente/CatalogoDeCapacidades.cs`; `POC/src/UICascaron.Content/declaracion-del-contenido.json` | E5 | Capacidad opcional faltante |
| EJ-N13.6 | T-N13.5.4, T-N13.5.2 | P | E\* | ejercicio 6, firmar y romper la firma (`DG:L350-L385`) | E5 | Publicación segura |
| EJ-N13.7 | T-N13.5.1, T-N13.5.3 | I | E\* | recorrido v1 → v2 (`DG:L215-L228`; ejercicio 9). Su salida la registró UICascaron sobre la demo anterior al corte | E5 | Actualizar sin tienda |
| EJ-N13.8 | T-N13.6.2, T-N13.6.3 | P | E | `POC/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs` | E5 | La cola de envío |
| EJ-N13.9 | T-N13.6.4, T-N13.6.5 | P | E\* | ejercicio 10, red y cuenta (`DG:L431-L486`) | E5 | Sin red, con sesión |
| EJ-N13.10 | T-N13.7.1, T-N13.7.2 | P | E\* | ejercicios 2 a 4; `POC/etapas/` (tres parches) | E4 | Compuerta |
| EJ-N13.11 | U-N13.8 | I | Ext, SIN VERIFICAR | la app de plantilla de UICascaron, paquetes 0.1.0 (`REV:L72`, L76), pendiente | E5 | Base de la práctica |
| EJ-N13.12 | T-N13.8.1, T-N13.8.2 | I | AC | pantalla de un toque con deshacer y alerta, datos ILUSTRATIVOS | E5 | El hallazgo del caso |
| EJ-N13.13 | T-N13.4.4 | P | AC | capacidad de ubicación y foto por el puente, con GPS que falla | E5 | Hallazgo con ubicación |
| EJ-N13.14 | T-N13.6.3, T-N13.8.3 | I | AC | envío del outbox al endpoint de la guía 1, idempotente, con autor | E5, E2 | PdC-8 |
| EJ-N13.15 | U-N13.8 | I | Ext, no existe | RelevamientoVial, citado por commit cuando exista (`PERFIL:L28`) | E5 | Ejemplo integrador |

**Existentes que N13 usa sin ser dueño:** EJ-N4.16 (`LD/Concepts/Framework-Concept/Demo/`, contenido WebAssembly en contenedor MAUI; verificado con `ls`), EJ-N4.15 (MVVM, contraste) y EJ-N4.18 (cliente tus).

## 6. Dependencias

**Toma:** de la guía 1, N1 (Clean y la unidad de AJ-9), N2 (transacción), N3 (endpoint, identidad, autor) y N4 (componentes, interop, tokens V2); de la guía 2, T-N5.1.4; del complemento N6, contenedores, ramas y CI; de N9, U-N9.5. **Entrega:** a N3, el contrato de un cliente que envía dos veces (idempotencia) y la remisión de «auth en MAUI»; a N4, la remisión de U-N4.8; a `NI`, PdC-8 con su unidad dueña. Flecha nueva en `ART` §4.2: `N1 & N3 & N4 & N5 & N9 --> N13`; N13 no alimenta a ningún núcleo. **Externa:** UICascaron, fases 537 y 594 y el cierre de RelevamientoVial (`REV:L75-L78`; `PLAN:L451`).

## 7. Contradicciones asignadas

- **K-N13.1 · U-N4.8 frente a la guía 7 [E2].** `ART:L733` da a N4 la «Captura sin conexión (C2)», con T-N4.8.1 «Blazor Hybrid» (`N4:L280`) y T-N4.8.3 «Captura de un toque»; `PLAN:L229` da la app móvil a N13. Dos dueños es P1 (`PLAN` §4.2). **Propuesta:** los ids no cambian (carta 002, regla 6); U-N4.8 queda en N4 como una línea que remite a la guía 7, y sus temas como alias: T-N4.8.1 → T-N13.3.1, T-N4.8.3 → T-N13.8.1; T-N4.8.2 sigue como contraste. Decide la aplicación de ENM-E o la integración: elevada.
- **K-N13.2 · `IDEA` dice Blazor Hybrid [E2].** «.NET MAUI con Blazor Hybrid y SQLite local» (`IDEA:L195`); el Plan no elige: «Blazor WebAssembly como PWA o Blazor Hybrid» (`PA:L191`). **Resolución:** rige UICascaron (`REV:L56`), por decisión del 3/12 según UICascaron; es descripción de la idea, no control (`KB-MESA` §3.3). La guía lo declara en T-N13.3.1; `IDEA` no se toca.
- **K-N13.3 · El mapa en el teléfono [C].** T-N9.5.2 elige Mapsui, control nativo (`ART:L1153`); en UICascaron sería capacidad del contenedor (viaja por tienda), y Leaflet correría en el contenido por bundle JS (N4, AJ-6). Funda la pregunta U-4; U-N9.5 no cambia hasta la respuesta.
- **K-N13.4 · «auth en MAUI» como «lo que no hace falta todavía» [E2].** U-N3.7 (`ART:L691`) la deja fuera de 60 h; T-N13.6.5 la enseña para la extensión. Sin contradicción de alcance: U-N3.7 suma «la enseña la guía 7 (T-N13.6.5)».
- **K-N13.5 · `DG` describe la demo anterior al corte [E1].** `DG:L206-L213` nombra `Localidades.razor` y `Encuesta.razor`; `ls POC/src/UICascaron.Content/Pages` → `Formulario.razor`, `Inicio.razor`, y `POC/README.md:L16` lo declara «historia medida». La guía cita el recorrido como historia y practica con la PoC mínima.

## 8. Insumos para la segunda instancia

1. **El trazado de la guía 7** (etapa 0): ocho capítulos, uno por unidad, contra los «~7» de `PLAN:L504`; la estimación se ajusta con el piloto. Plantillas (`PLAN:L297`): `Plantilla-Capacidad-Del-Puente.md` (pedido, `requires` u `optional`, versión) y `Plantilla-Publicacion-De-Contenido.md` (sobre la lista de `MFG` §3.10). PROPUESTA de esta comisión.
2. **Prioridad de ejemplos:** EJ-N13.2, .4, .5 y .8 (existentes, sin teléfono); EJ-N13.1, .3, .10 (en un contenedor); EJ-N13.6, .7, .9 (con emulador); EJ-N13.12 a .14 cuando exista la fase 537.
3. **La lámina** de la guía 7 parte del diagrama de §3 y de `DG` §4.2.
4. **Dependencias en INFRA**, cuando exista la fase de escritura: 537, 594 si cubre estilo, y RelevamientoVial (`REV:L75-L78`).
5. **Semilla de conocimientos:** «En IA.Knowledge.Base no hay ningún conocimiento de MAUI/XAML ni de Blazor WebAssembly» (`REV:L68`); si U-N13.2 y U-N13.3 sirven de semilla lo decide quien pidió.

## 9. Propuestas evaluadas

| Propuesta | Decisión | Motivo y ancla |
| --- | --- | --- |
| Guía 7 con núcleo nuevo N13 (`REV:L45`; `PLAN:L92`) | Adoptada | Decisión de AJ-2 |
| Los ocho fundamentos de UICascaron (`REV:L59-L67`) | Adaptada | Seis unidades para los ocho: el 1 en U-N13.2; el 2 (`HybridWebView`) y el 3 (Blazor) se funden en U-N13.3, porque el contenido es Blazor WebAssembly servido en ese control, y el ruteo y la inyección del 3 van en T-N13.3.5; el 4 en U-N13.4; el 5 en U-N13.5; el 6 (sin red) y el 7 (red y sesión) se funden en U-N13.6, porque comparten «¿cuándo y en nombre de quién se envía?»; el 8 en U-N13.7. U-N13.1 no es un fundamento: es el porqué. U-N13.8 es la integración |
| Blazor Hybrid como contraste en una línea (`REV:L57`) | Adoptada | T-N13.3.1, con `MS-HOST` |
| RL-6 (`PLAN:L242`) | Adoptada | Sale de AJ-2; el orden respeta los prerrequisitos de §6 |
| La API de la guía 1 como servidor (`REV:L73`) | Adaptada | Va como PROPUESTA en T-N13.8.3, no como hecho: UICascaron no la compromete |
| Reportes de fricción a `UICascaron.Documentacion/Reportes/` (`REV:L74`) | Sin decidir | Lo decide quien pidió (`REV:L74`); la guía lo nombra si se aprueba |
| Sistema de diseño V2 «donde aplique» (`PLAN:L345`) | Adaptada | Lista y mapa sí; la pantalla de captura sigue a `IDEA:L115-L116` |

## 10. Preguntas a UICascaron

Para la presidencia, por consulta registrada.

| Id | Pregunta | Qué frena |
| --- | --- | --- |
| U-1 | ¿Cómo y cuándo ofrece el catálogo cámara, audio y GPS continuo (ids, versiones, si son `requires` u `optional`)? | T-N13.4.4, EJ-N13.13 |
| U-2 | ¿La evidencia grande sube por el puente con tus, o por otra vía? | T-N13.8.4 |
| U-3 | ¿La guía de estilo de la fase 594 coincide con el sistema de diseño V2 del panel, o es propia? | La lista del día de T-N13.8.1 (el mapa espera a U-4) |
| U-4 | ¿El mapa sin conexión de RelevamientoVial va en el contenido (Leaflet por bundle JS) o como capacidad nativa (Mapsui)? | K-N13.3, U-N9.5 |
| U-5 | ¿La plantilla de la fase 537 trae un receptor que se pueda reemplazar por un endpoint ASP.NET Core? | EJ-N13.14 |

## 11. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `REV` (AJ-2, L23; §2 bis, L49-L78) | El pedido y la corrección de concepto |
| `PLAN` §2 bis, §4.1-§4.4, §5.3, §5.5, §8 | Guía 7, dueño, RL-6, marca, plantillas, cita por commit |
| `PM:L95-L97`; `PA:L72`, L94, L191; `PC:L231` | Marca PPS y el «otro cliente» |
| `IDEA:L113-L127`, L195-L198 | La captura de un toque; Blazor Hybrid en la idea; tus |
| `ART` §2, §5.1.5, §5.7.2, §7; `NI:L52`, L104, L407; N4 §4.8 | E5, PdC-8, U-N4.8, U-N9.5 |
| `UIC/` @ `e63fe48`: `DG`, `MFG`, `T02`, `T04`, `ADR1`, `POC/` | Conceptos, ejercicios, versiones que fija el framework |
| `PERFIL` @ `84f311b` | RelevamientoVial no existe; cobertura por ejemplo |
| `MS-HWV` (2026-12-08) | `HybridWebView`, `WebResourceRequested`, restricciones de Android |
| `MS-HOST` (2026-12-08) | Server, WebAssembly e Hybrid; sin soporte sin conexión en Server |
| `NUGET` (2026-12-08) | Versiones vigentes de MAUI, WebAssembly y EF Core Sqlite |

## 12. Lo que revisé y está bien

1. **El commit citado es el del árbol:** HEAD = `e63fe48`, sin atraso con `origin/main` [E1].
2. **La PoC mínima es la base correcta de la práctica:** `REV:L72` y `POC/README.md:L10-L12` coinciden; `DG` §5.2 está atrasada respecto del corte (K-N13.5), y el recorrido se cita como historia.
3. **Los ids `U-N13`, `T-N13` y `EJ-N13` no existen en `ART`** [E1: `grep -c 'N13' ART` → 0].

## 13. Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora N13 (fase 1133) | Núcleo nuevo |
| 1.1 | 2026-12-08 | aplicador N13 (carta `EXP2/evidencia/004`) | Refutación H-N13.1 a H-N13.10: temas nuevos T-N13.5.4 (firmar y verificar) y T-N13.3.5 (arranque del contenido); glosas de arranque en frío, idempotencia, carta muerta y predicado de compatibilidad; segunda pregunta guía en los 27 temas que tenían una; evaluación anclada a la definición de terminado o declarada como sólo identificación; sin jerga interna en el texto para la guía; anclas de vuelta atrás y *staging*; versión de EF Core Sqlite; ruta y estado E en §5; U-3 y la captura por tramo; aviso de `REV:L58`. Detalle en `13-Aplicaciones-Moviles-UICascaron.aplicacion.md` |

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
