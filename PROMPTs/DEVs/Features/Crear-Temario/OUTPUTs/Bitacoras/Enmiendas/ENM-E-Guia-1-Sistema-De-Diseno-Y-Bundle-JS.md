| Campo | Valor |
| --- | --- |
| Tipo | enmienda (comisión constructora, versión 2.1) |
| Fecha | 2026-12-08 |
| Ítem | ENM-E |
| Autor | comisión constructora ENM-E (carta `EXP2/evidencia/002-carta-constructora-version-2-1.md`) |
| Corrige | `ART` 2.0: §4.1, §4.3.3, §4.5, §5.1.5 (N4), §5.7.2 (N9, U-N9.4, T-N9.4.7), §6 y §7 (I1, I6); `N9:L58`, L248 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 «Convenciones que no se rompen» y §3.3 «Filtros de juicio» (`KB/Knowledge-Mesa-De-Expertos-A-Pedido.md:L265-L295`); escala de anclas de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3 (L105) |
| Insumos leídos | los de la carta §1 y §4 (ENM-E), por sección; detalle en §7 |

**Siglas** (además de `ART` §0 y la carta). Los `KB-…` son **privados** (regla 9): esta bitácora los cita; las guías trasladan su contenido sin enlazarlos.
- `KB-BJS` = `IA/IA.Knowledge.Base/Knowledges/Knowledge-Bundle-JS.md` (2.0).
- `KB-HV2` = `…/Knowledges/Knowledge-Template-HTML-Sistema-De-Diseno-V2.md` (3.2); `KB-HPC` = `…/Knowledge-Template-HTML-Panel-De-Control.md` (4.0); `KB-HPR` = `…/Knowledge-Template-HTML-Panel-De-Control-Recorridos.md` (3.1).
- `KB-BSDD` = `…/Knowledge-Template-Blazor-Interactive-Server-SDD-Default.md` (2.0); `KB-BV2` = `…/Knowledge-Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2.md` (3.0); `KB-BV2C` = `…/Knowledge-Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2-Componentes.md` (3.1); `KB-PANEL` = el de `ART` §0 (4.0).
- `N4`, `N9` = `CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` y `…/09-Mapas-Y-GIS.md` (1.1).
- `MS-JS` = https://learn.microsoft.com/en-us/aspnet/core/blazor/javascript-interoperability/call-javascript-from-dotnet (vista `aspnetcore-10.0`, `updated_at: 2026-12-02`), abierta el 2026-12-08.
- `NODE-REL` = https://nodejs.org/en/about/previous-releases, abierta el 2026-12-08.
- `LF-INS` = https://leafletjs.com/install.html, abierta el 2026-12-08: «Leaflet 1.9.4 is the last 1.x release, and npm install leaflet installs it until 2.0.0 is out».

# ENM-E — Enmienda de la guía 1 (N4, con efecto en N9): el sistema de diseño V2 del panel y la integración de proyectos no .NET por bundle JS

## Índice

0. Cabecera e índice
1. [Alcance](#1-alcance)
2. [Voces y desacuerdos](#2-voces-y-desacuerdos)
3. [Lo que cambia, punto por punto](#3-lo-que-cambia-punto-por-punto) — E1 a E9
4. [Propuestas evaluadas](#4-propuestas-evaluadas)
5. [Lo que no cambia y por qué](#5-lo-que-no-cambia-y-por-qué)
6. [Efecto sobre los documentos de detalle y sobre el Plan](#6-efecto-sobre-los-documentos-de-detalle-y-sobre-el-plan)
7. [Fuentes](#7-fuentes)
8. [Lo que revisé y está bien](#8-lo-que-revisé-y-está-bien)
9. [Control de cambios](#9-control-de-cambios)

## 1. Alcance

| Ajuste | Texto literal que decide (`REV`) | Qué cubre esta enmienda |
| --- | --- | --- |
| AJ-6 (a) | «el estilo que uses de diseño sea el mismo que el de pushdispatch […] estilos, botones, grillas, abms, asistentes, filtros, ordenamiento, paginados, menu laterales, menu o barra superior» (`REV:L28`) | U-N4.9 nueva (cascarón); U-N4.3 y U-N4.4 ampliadas |
| AJ-6 (b) | «blazor interactive server» (`REV:L28`) | Sin cambio: N4 ya lo es (`ART:L726`; `PC:L231`) |
| AJ-6 (c) | «un apartado sobre la integración de proyectos no .net con el uso de bundles js , que eso puede ser muy util para armar los mapas» (`REV:L28`) | U-N4.10 nueva, desde U-N4.6 y hacia U-N9.4 |
| AJ-7 (sólo la remisión) | «la experiencia de integración conversacional en el diseño de interfaz usuario» (`REV:L29`) | Una línea en N4 que remite a N12 (ENM-F) |

**Fuera:** AJ-5 (`REV:L26`), la consola (ENM-F) y la captura móvil (N13). Por la regla 9, en las guías el sistema se llama «el sistema de diseño del panel (V2)», sin nombrar su origen.

## 2. Voces y desacuerdos

Voces: **V-WEB** (diseño web), **V-UX** (UX y flujo de usuario), **V-NET** (.NET), **V-GIS** (mapa) y **V-NOV** (lector novato).

| # | Desacuerdo | Posiciones | Resolución y ancla |
| --- | --- | --- | --- |
| D1 | Menú lateral: ¿cajón siempre o anclado? | V-WEB: cajón «siempre, en todos los anchos» (`KB-HV2:L390`). V-UX: el panel lo corrigió porque «la navegación no se veía nunca», y eso «contradice al padre §4» (`KB-HPC:L548`) | **Anclado ≥ 992 px; cajón debajo** (`KB-HPR:L133`). El documento hijo corrige al padre con motivo medido [E2] |
| D2 | Modales y diálogos: ¿funciones globales o estado del componente? | V-WEB: los modales se abren con funciones globales (`openModal`, `KB-BV2:L337-L339`, L358). V-NET: el panel lo prohíbe, «no hay funciones globales por `IJSRuntime`» (`KB-PANEL:L68`, L357), con un modal con estado (L359-L375); N4 ya dice que la función global «no es» el módulo aislado (`ART:L753`) | **Modal con estado del componente**, sin funciones globales. Coherente con T-N4.6.1 y con `MS-JS`: «Imported JS no longer pollutes the global namespace» [E2] |
| D3 | ¿El bundle del mapa puede tener dependencias y tocar la red? | V-NET: la costura se verificó «sin dependencias de ejecución» (`KB-BJS:L99`), sin red (criterio 7, L765) y sin «carga remota» (L58). V-GIS: Leaflet es dependencia de ejecución y OSM sirve teselas de un tercero | La fuente lo excluye: la URL del anfitrión es para «la API **del propio host** […]; nunca contra un tercero (§0.3) ni con una URL escrita en el bundle» (L215), y §0.3 deja afuera «Un bundle que integra una API de terceros con clave y carga remota» (L58). Leaflet con OSM se ancla en `PC:L234`. **Leaflet 1.9.4 entra empaquetado** en EJ-N4.21, sin fondo: dependencia de ejecución **fuera del caso medido** (L99, L880), A MEDIR en el piloto. El fondo OSM, de terceros, va en EJ-N9.6, también A MEDIR. **R2:** el criterio 7 cuenta `fetch(`, y Leaflet pide teselas por `<img>`; «ninguna URL `http` en `src/`» la pasa `//tile…` o una URL concatenada. Compuerta (A CONSTRUIR): la URL del fondo entra sólo por la opción de montaje, y la batería verifica que el bundle sin esa opción no pide nada |
| D4 | El componente de mapa de la biblioteca genérica | V-WEB: la biblioteca trae `GoogleMaps` con `Token` (`KB-BV2C:L217`; `KB-BV2:L147`). V-GIS: sus condiciones «prohíben usar sus servicios junto a un mapa que no sea de Google» (`N9:L235`) y el Plan fija Leaflet con OSM (`PC:L234`) | **No se traslada `GoogleMaps`**. Se traslada sólo la forma del contrato (centro, zoom, evento al activar), realizada con Leaflet por la costura de U-N4.10 |
| D5 | «El mismo estilo» y los defectos medidos del sistema | V-WEB: replicarlo tal cual. V-UX: la fuente marca defectos **[artefacto]**: «Foco anulado en todos los botones» (`KB-HV2:L1529`), contraste bajo el piso (L1534) | Se replica **la forma** (tokens, BEM, cascarón, diálogos, recorridos), **no los defectos [artefacto]**. Filtro «Comportamiento no es restricción» (`KB/Knowledge-Mesa-De-Expertos-A-Pedido.md:L293`): lo que el producto hace hoy no es requisito |
| D6 | Ejemplos existentes con otro estilo | V-UX: EJ-N4.5 y EJ-N4.7 (`MU`) no son V2 (`ART:L1195`). Contenidos: son el mejor ejemplo existente del concepto | **Se quedan** como ejemplos del concepto; los nuevos van en V2 (`PLAN:L345`) |

**V-NOV, la cadena de preguntas y dónde se pierde.**
1. ¿Qué ve siempre la persona y por dónde se mueve? → U-N4.9. *Se pierde en* «token», «BEM», «offcanvas»: se definen en el primer uso y van al glosario (N10 §4).
2. ¿Cómo encuentra un tramo entre muchos, y qué pasa si recarga? → T-N4.3.4. ¿Cuándo puede decir «guardado»? → T-N4.3.5. Sin pérdida.
3. ¿Escribo yo el JS, o viene de otro proyecto que se construye aparte? → T-N4.6.1 o U-N4.10. *Se pierde en* «npm», «TypeScript», «bundle», «biblioteca Razor (RCL)», «prerenderizado», «circuito SignalR», `DotNetObjectReference`, «target de MSBuild», «insumo de construcción», «único generador», «manifiesto de estáticos» y «fixture» («la captura guardada del viaje, que las pruebas vuelven a usar»): se definen en el primer uso, van al glosario (N10 §4) y T-N4.10.3 abre con el diagrama. **Declarado:** el detalle de los targets de MSBuild va al Anexo del tema.

```mermaid
flowchart LR
  TS["Proyecto TypeScript<br/>contrato.ts · mapa.ts · main.ts"] -->|npm ci + build| B["bundle mapa.js"]
  TS --> M["capa de interop main.js"]
  B --> M
  RCL["Biblioteca Razor<br/>Contrato.cs · MapaTramo.razor"] -->|insumo de construcción:<br/>dotnet build corre el build JS| W["wwwroot/js de la biblioteca<br/>(_content/…)"]
  M --> W
  W --> P["Panel vial"]
  W --> PB["Anfitrión Blazor mínimo"] -->|captura el viaje| F["fixture/viaje.json"]
  M --> PH["Anfitrión HTML sin .NET<br/>(doble de la referencia)"]
  F --> PH
  F --> T["Batería sin navegador"]
```

Fuente: `KB-BJS:L131-L139`, L271-L277 [E2]; nombres ILUSTRATIVOS.

## 3. Lo que cambia, punto por punto

IDs nuevos verificados contra `ART` [E1: `grep -c` = 0 para `U-N4.9`, `U-N4.10`, `T-N4.9`, `T-N4.10`, `T-N4.3.4`, `T-N4.3.5`, `T-N4.4.6`, `EJ-N4.19` a `EJ-N4.21`, 2026-12-08]. El último ejemplo de N4 es EJ-N4.18 (`ART:L731`). Ningún ID existente cambia. **Aviso a editores:** `grep 'U-N4.1'` también encuentra `U-N4.10`; buscar con límite de palabra.

### E1. Unidad nueva U-N4.9 (forma de N10 §5.1 y §5.2)

**Errata 2.1.3** (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §2). En T-N4.9.1, el menú horizontal no abre «por clic y por foco»: abre por activación y se cierra con Escape y al salir el foco, nunca sólo por hover. Rige la fuente oficial pública, el patrón de menú del W3C («Submenus should not open when using the tab key»; se cierra «when the focus leaves the submenu»), sobre `KB-HV2:L649-L653` (`BR/Guias/01-Arquitectura-NET-Clean/Notas/U-N4.9.revision.md`, hallazgo 2). El texto de abajo queda como se aprobó; rige `ART` 2.1.3.

Hoy N4 no tiene layout: ni barra superior ni menú lateral (`ART:L724-L734`). Se adopta el destino de `REV:L28` y `PLAN:L96`. Va **después de U-N4.1** en la ruta.

| Unidad | Esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N4.9 El cascarón del panel con el sistema de diseño V2: barra superior, menú lateral y patrón de página | E1, E2 · C2 | Armar el layout del panel vial (barra superior con menú de usuario y menú horizontal, menú lateral de dos niveles con el ítem activo calculado por la ruta, página en cuatro zonas) componiendo clases del sistema, sin escribir CSS de pantalla | U-N4.1 | esencial: el compromiso incluye el panel (`PC:L178`), que es Blazor Interactive Server (`PC:L231`); sin navegación no se llega a zonas, rutas, tramo y bacheo. El tema oscuro de T-N4.9.1: «Marca PPS: sin fuente en el Plan» | DoD 4 (`PA:L239`) y prueba de identificación | EJ-N4.19 (AC) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N4.9.1 Barra superior, menú horizontal, menú de usuario y tema | Franja fija con la marca, el menú de usuario (con un usuario ILUSTRATIVO: el ingreso llega en U-N3.3) y el tema, un atributo `data-theme` en `<html>` (`KB-HV2:L257-L258`); el menú horizontal abre por clic y por foco, nunca sólo por hover (`KB-HV2:L649-L653`, §5.5); el cierre de sesión se muestra como lugar en el menú y su forma real, «un `form` POST con el botón adentro» (`KB-BSDD:L192`), se arma en U-N3.3 y U-N4.5 · no es `prefers-color-scheme` (`KB-HV2:L258`) ni un enlace que cierra sesión | ¿Qué queda a la vista en todas las pantallas del panel, y desde dónde cambia la persona de sección o de tema? |
| T-N4.9.2 Menú lateral: niveles, ítem activo y cajón | Anclado desde 992 px y cajón debajo (`KB-HPC:L548`; `KB-HPR:L133`); el ítem activo se calcula por la ruta (`KB-HV2:L1543`); dos niveles (`KB-HPC:L675`) · no es la miga: «la miga dice DÓNDE ESTÁS» (`KB-HPC:L559`), el menú dice adónde ir | ¿Cómo sabe la persona, sin leer la URL, en qué sección está y cómo llega a otra? |
| T-N4.9.3 Patrón de página | Cuatro zonas dentro de `<main class="wrap">`: miga, cabecera con título y acciones, rótulo de sección y contenido (`KB-HV2:L706-L730`); «una pantalla nueva no escribe CSS» (L164) · no es el layout, que es común a todas: la página sólo compone (L162) | ¿Qué cuatro piezas tiene toda pantalla de trabajo del panel, y en qué orden? |

- **Metodología:** con B, el criterio «se llega a Tramos en dos clics» (ILUSTRATIVO); con C, el mapa de navegación entra a la spec. Actividad: el mapa de navegación del panel con sus rótulos (la forma de `KB-HPR` §3.7).
- **Preguntas guía:** ¿qué ítem queda marcado en `/tramos/12`?; ¿y a 800 px?; cierre: ¿cuándo no conviene un menú lateral?
- **Criterios (R2):** «`grep -c '<style'` = 0» lo pasa una página con `style="color:#c00"`; se suman ningún color literal (`KB-HV2:L1547`) y foco visible (L1529).
- **Hoja de estilos del caso, A CONSTRUIR.** El artefacto de origen está «en un repositorio de código privado; no viaja» (`KB-HV2:L1614`): la guía arma una **hoja mínima propia** con el mismo contrato (tokens en `:root`, tema por atributo, BEM, estados `is-*`; L195-L296), con las clases de todo ejemplo A CONSTRUIR de N4 en V2: EJ-N4.19, EJ-N4.20, EJ-N4.11, EJ-N4.12 y EJ-N4.13 (`Dialog` y `Wizard`, `N4:L303-L305`). Los valores son los neutros de ejemplo de la fuente, «neutros y no medidos» (`KB-HV2:L88-L89`), con la marca en un archivo de tokens (L172-L189) y fuentes locales, sin CDN (`KB-HPC:L544`).

### E2. U-N4.3 ampliada: dos temas nuevos y T-N4.3.2 completado

Hoy (`ART:L728`, L744): la paginación es «sin ejemplo en `MU`» y no hay orden ni acuse. El objetivo de U-N4.3 no cambia; suma **EJ-N4.20** a sus ejemplos.

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N4.3.2 Grilla y filtro (completado) | Se suma la barra de herramientas y la tabla con desplazamiento (`KB-HPC:L315-L324`), y **los dos vacíos**, que «no son el mismo estado» (L346-L351); el paginado lo trae EJ-N4.20 | sin cambio | sin cambio |
| T-N4.3.4 Orden y paginado con el estado en la URL | `page`, `size`, `q` y `orden` viajan en la URL; cambiar orden, filtro o tamaño «vuelve a página 1» (`KB-HPC:L357`); cada parámetro se lee como `string?` y se convierte a mano (`KB-PANEL:L266`); el paginador usa enlaces, no eventos (L275) · no es estado escondido en el navegador: «Nada en `localStorage` ni cookie» (`KB-HPC:L358`), ni filtrar en memoria la página recibida (`KB-HPR:L170`) | ¿Qué hace que el listado de tramos, ordenado por nombre y en la página 3, sobreviva a F5 y se pueda pasar por chat? | Marca PPS: sin fuente en el Plan (el compromiso pide la consulta, `PC:L178`, no el orden ni el paginado); la decide la integración |
| T-N4.3.5 El acuse: el resultado, no la intención | «El acuse se emite sobre el resultado, no sobre la intención»; «Si el servidor no dijo que sí, no hay acuse verde» y la lista se vuelve a leer después de la acción (`KB-HPR:L165-L170`); el error de validación del servidor va dentro del modal, con lo tipeado «Intacto» (L140) · no es un toast («nunca toasts», `KB-HPC:L540`) ni la validación del formulario (T-N4.3.1) | ¿Cuándo puede decir el panel «Tramo guardado.», y qué lista muestra al lado? | esencial, como U-N4.3 (alta del tramo, `PC:L178`) |

### E3. U-N4.4 ampliada: el sistema de diseño V2 en sus temas, y uno nuevo

Hoy (`ART:L729`, L746-L750) citan el sistema de Lab-E2E. El objetivo suma «**del sistema de diseño V2**, con sus tokens y su tema»; la marca no cambia.

| Tema | Lo que se suma al contenido (la pregunta no cambia) |
| --- | --- |
| T-N4.4.1 Asistente de pasos | Los dos indicadores de progreso y su criterio (`KB-HV2:L1021-L1024`); la tipología: pantalla de origen, editor por secciones, o lineal «sólo cuando el estado vive en el servidor» (`KB-HPC:L569`) |
| T-N4.4.2 Diálogo de confirmación | «Fricción proporcional al daño y a la reversibilidad» (`KB-HPC:L561`); nunca `confirm()` (L540); modal con estado (D2); la guarda nombra lo que se borra (`KB-HPR:L179`) |
| T-N4.4.3 Sistema de diseño | El V2 como caso: paquete, hoja de la app, host y página, y «La segunda hoja es deuda» (`KB-HV2:L157-L170`) |
| T-N4.4.4 CSS, variables, adaptable | Tokens, tema oscuro que los redefine, BEM, y ningún token como texto bajo 4,5:1 (`KB-HV2:L197-L253`, L278-L296) |
| T-N4.4.5 Biblioteca de clases Razor | El criterio de admisión «verificable por referencias de proyecto» de las tres bibliotecas (`KB-BV2:L141-L149`) |

| Tema nuevo | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N4.4.6 Botones y acciones: jerarquía, orden y estado en curso | Variantes por modificador (`.btn--primario`, `KB-HV2:L286`); íconos para lo frecuente y ⋮ para lo destructivo, con los huecos inertes (`KB-HPC:L552`); la primaria en la cabecera y en el pie de un editor largo (L566); en curso, `disabled`, «sin spinner» (`KB-HPR:L142`) · no es un enlace: lo que cambia estado es botón | ¿Cómo distingue la persona, en la fila de un tramo, lo que consulta de lo que borra, y qué ve mientras la acción corre? |

### E4. Unidad nueva U-N4.10 (forma de N10 §5.1 y §5.2)

Hoy U-N4.6 enseña un módulo JS escrito a mano (`ART:L731`, L753) y N9 recibe de N4 «la interoperabilidad con JavaScript que lo aloja» (`N9:L58`). Nada enseña a integrar un proyecto de otro ecosistema con su propia construcción. Va **después de U-N4.6 y antes de U-N9.4**.

| Unidad | Esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N4.10 Integrar un proyecto no .NET por bundle JS: la costura con el mapa del tramo | E1, E2 · C2; puente a N9 | Construir con un solo comando un proyecto TypeScript que emite el bundle del mapa y su capa de interop, servirlo desde una biblioteca Razor y verificar el viaje de ida y vuelta (clic en el tramo → acuse en C#) con los dos anfitriones de prueba | U-N4.6; T-N4.4.5 (sólo el concepto) | complementario: el mapa entra con el 2.º incremento, «2.º y 3.º = Bloques 1 y 2» (`PC:L340`), «aislado en un componente» (`PC:L234`); igual que U-N4.6 y que la construcción de U-N9.4 (`ART:L1127`) | DoD 4 (`PA:L239`) y el viaje capturado (`KB-BJS:L776`) | EJ-N4.21 (AC); lo usa EJ-N9.6 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N4.10.1 Bundle y capa de interop | Dos artefactos de una construcción: el bundle, «Agnóstico del anfitrión», que dibuja sobre el DOM, y `main.js`, «el único archivo que conoce `invokeMethodAsync`» (`KB-BJS:L107-L108`) · no es el módulo escrito a mano de T-N4.6.1: acá el JS viene de otro proyecto, con su propia construcción | Si el JS no lo escribo yo sino que viene de otro proyecto que se construye aparte, ¿cómo llega a la app Blazor? |
| T-N4.10.2 El contrato entre los dos lenguajes | Una declaración de cada lado (`contrato.ts`, `Contrato.cs`), `version` comparada y callback con nombre literal (`KB-BJS:L193-L199`); «La costura se verifica sólo en ejecución» (L201). Es dueña de **cómo cruza** un dato mínimo (un tramo como línea, sin fondo); la capa GeoJSON, el fondo y la atribución son de N9 (T-N9.4.6, T-N9.4.7) · no es un tipo generado de un lado al otro (L193) | ¿Qué tiene que coincidir entre C# y TypeScript para que el clic sobre un tramo llegue a la página, si ningún compilador lo comprueba? |
| T-N4.10.3 La cadena de construcción | `dotnet build` construye también el bundle (la biblioteca es el único generador), con `npm ci`, Node declarado en un solo lugar y el artefacto declarado dentro de un target (`KB-BJS:L259-L266`, L352-L363) · no es un paso previo: «Un paso previo que alguien tiene que recordar se olvida» (L259); no es versionar `dist/` (L266) | ¿Qué hace que un clon limpio construya el panel con el mapa adentro sin un paso a mano? |
| T-N4.10.4 Verificar la costura | Anfitrión HTML con un doble de la referencia, anfitrión Blazor que captura el viaje, batería sobre el fixture y la matriz que ubica la falla (`KB-BJS:L271-L277`, L780-L789; procedimiento, L244-L251) · no es «compila, entonces anda» (L815) | Si el clic deja de llegar sin error, ¿qué instrumento dice si la falla está en el bundle, en `main.js` o en la costura .NET? |

- **El ciclo del envoltorio**, con la fuente oficial: «During prerendering, calling into JavaScript (JS) isn't possible» (`MS-JS`): el `import` va en `OnAfterRenderAsync`; «JS interop calls can't be issued after Blazor's SignalR circuit is disconnected» (`MS-JS`): `DisposeAsync` atrapa `JSDisconnectedException` (`KB-BJS:L221-L225`). Ruta: `./_content/{PACKAGE ID}/{SCRIPT PATH AND FILE NAME (.js)}` (`MS-JS`).
- **Metodología:** con B, la historia «como analista quiero tocar un tramo y ver su ficha» (ILUSTRATIVO); con C, el contrato de T-N4.10.2 va a la spec y no se da por bueno sin el viaje capturado. Actividad: provocar las fallas de EJ-N4.21 y ubicarlas con la matriz (L251).
- **Preguntas guía:** ¿qué se versiona y qué no? (L156-L166); ¿qué ve la persona si falta el bundle?; cierre: ¿cuándo no conviene? (un script corto sin dependencias: T-N4.6.1).
- **Marca de los temas:** complementario.

### E5. U-N4.6 y T-N4.6.1 remiten a U-N4.10

`ART:L731`: U-N4.6 suma «lo continúa U-N4.10». `ART:L753`: el «qué no es» de T-N4.6.1 suma «ni un proyecto con su propia construcción (U-N4.10)», y su pregunta pasa a «¿Cómo uso desde C# un JS que escribo yo, dentro del proyecto?»; hoy dice «una biblioteca escrita en JavaScript», que también lleva a U-N4.10.

### E6. N9: U-N9.4, T-N9.4.7 y EJ-N9.6

Se modifica el reparto de `N9:L58`, que hoy dice «el paso de la capa de C# a la librería de mapa es de N9 (T-N9.4.7)». Pasa a: **N4 (U-N4.10) es dueña de cómo cruza** (contrato, cadena y verificación, con un dato mínimo y sin fondo); **N9 es dueña de qué capa cruza** (la capa GeoJSON, el fondo y la atribución).
- `ART:L1127`, U-N9.4, prerrequisitos de la construcción: «U-N4.6» pasa a «U-N4.6, U-N4.10».
- `ART:L1151`, T-N9.4.7: el contenido «Por la interop de N4» pasa a «Sobre la costura de U-N4.10: qué capa se entrega y qué hace el mapa con ella»; la pregunta pasa a «¿Qué capa entrega la API al mapa, y qué hace la librería con sus tipos y su estilo?». En `N9:L248`, la guía «¿Qué parte del paso es de N4 y cuál es del mapa?» se reemplaza por «¿Qué capa necesita el mapa y qué no debe tocar el componente?».
- EJ-N9.6 (`N9:L294`) se construye **sobre** EJ-N4.21: suma la capa GeoJSON, el control de dos tipos, el fondo OSM y la atribución visible; no vuelve a armar la costura (un solo generador del bundle, `KB-BJS:L819`). El fondo entra con la compuerta de D3 y queda A MEDIR en el piloto.

### E7. Remisión a la consola conversacional (AJ-7)

En la «Metodología» de N4 (`ART:L762`) se suma: «**La consola conversacional dentro del panel** es de la guía 6 (N12, sección que fija ENM-F). Usa el cascarón de U-N4.9 y los diálogos de U-N4.4; esta guía no la desarrolla.» Regla de dueño único (`ART:L345`).

### E8. Ejemplos nuevos (A CONSTRUIR)

| Id | Tema | Tipo | Estado | Qué demuestra | Esc. | Carpeta propuesta |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N4.19 | T-N4.9.1 a T-N4.9.3 | P | AC | El cascarón con la hoja mínima propia: barra superior, menú (Zonas, Rutas, Tramos, Bacheos), miga y la página «Tramos»; datos ILUSTRATIVOS | E1 | `RG/Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/` |
| EJ-N4.20 | T-N4.3.2, T-N4.3.4, T-N4.3.5, T-N4.4.2, T-N4.4.6 | I | AC | ABM de tramos en V2: orden y paginado en la URL, los dos vacíos, alta con acuse, baja con guarda que nombra el tramo; API por loopback (K-I.1) | E1 | `RG/Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/` |
| EJ-N4.21 | T-N4.10.1 a T-N4.10.4 | P | AC | La costura del mapa: proyecto TypeScript con Leaflet empaquetado, biblioteca con `Contrato.cs` y `MapaTramo.razor`, los dos anfitriones y `fixture/viaje.json`; un tramo como línea, sin fondo, y acuse «tramo-activado». Costura con dependencia de ejecución: fuera del caso medido (D3), A MEDIR en el piloto. **Sección «Fallas provocadas»:** callback distinto (`KB-BJS:L796`), artefacto fuera de un target (L794) e `import` en `OnInitializedAsync` (L793), cada una con su salida y su fila de la matriz; los mensajes se capturan al correr, no se copian (R4) | E1, E2 | `RG/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/` |

### E9. Tablas de `ART` que cambian por arrastre

- **§4.1** (`ART:L305`, L322, L335): +2 unidades; N4 pasa de 8 a 10.
- **§4.3.3**: en T5 (`ART:L418`), «U-N4.1 → U-N4.9 → U-N3.3»; en la lista complementaria (L459) se suma U-N4.10.
- **§4.5**: capacidad 2 (`ART:L483`) suma U-N4.9; capacidad 8 (L489) suma U-N4.10.
- **§4.2** (`ART:L366`): sin flecha nueva; N4 → N9 dice «panel, interop, costura».
- **§6** (`ART:L1186`, L1204): +3 AC (EJ-N4.19 a 4.21).
- **§7**: I1 (`ART:L1229`) suma U-N4.9 con la entidad de ejemplo; I6 (L1235), el orden pasa a «U-N9.3 → U-N4.6 → U-N4.10 → U-N9.4».

**Versiones** (regla 2 de la carta):

| Pieza | Versión | Fuente y fecha |
| --- | --- | --- |
| .NET | 10 LTS | `ART:L472` (K-I.5); `PC:L229` |
| Leaflet | 1.9.4 | `LF-INS`, 2026-12-08; coincide con `ART:L472` (K-I.5), cuyo ancla `LF-REF` hoy documenta la 2.0.0-beta.6 |
| Node.js | 22.x («Jod», «LTS») | `NODE-REL`, 2026-12-08; fin de soporte: SIN VERIFICAR. La costura se midió con Node 22 (`KB-BJS:L880`); pasar a 24 (también LTS) exige volver a medir (R4): lo decide el piloto |
| TypeScript, esbuild, `@types/node` | 5.9.3, 0.25.12, 22.20.1 | `KB-BJS:L396-L398`, fuente privada medida: versión: SIN VERIFICAR contra la fuente oficial |
| Bootstrap (cajón y grilla) | 5.3.8, servida localmente | `KB-HPC:L544`, fuente privada: versión: SIN VERIFICAR |

## 4. Propuestas evaluadas

| # | Propuesta (origen) | Decisión | Motivo y ancla |
| --- | --- | --- | --- |
| P-E.1 | El destino N4 para el sistema de diseño V2 y el ABM del panel (`REV:L28`, «Destino propuesto»; `PLAN:L96`, L226) | **Adoptada** | N4 es dueño del panel y sus estilos (`ART:L722`, L728-L729). Lo que faltaba entra como U-N4.9 y temas de U-N4.3 y U-N4.4, sin mover temas de otro núcleo |
| P-E.2 | «Una unidad de integración con proyectos no .NET por bundle JS […] que amplía U-N4.6 y sirve al mapa de N9 (U-N9.4, Leaflet)» (`REV:L28`; `PLAN:L96`, L227) | **Adoptada con adaptación** | No se agranda U-N4.6: su objetivo («Invocar un módulo JS aislado desde C# y liberar su referencia», `ART:L731`) queda chico y entero. La costura es **otra unidad**, U-N4.10, que la tiene de prerrequisito. N4 queda dueña de **cómo cruza** la capa y N9 de **qué capa cruza**: se modifica el reparto de `N9:L58`, que daba el paso a N9 (E6); EJ-N9.6 se monta sobre EJ-N4.21. No se adopta un bundle sin dependencias en SVG: AJ-6 liga el bundle a «armar los mapas» (`REV:L28`) y el Plan fija Leaflet (`PC:L234`); queda A MEDIR (D3) |
| P-E.3 | «La guía 1 (N4) remite a esa sección, que es la dueña» (`REV:L29`; `PLAN:L97`, L228) | **Adoptada** | Una línea de remisión en N4 (E7). El cascarón y los diálogos que la consola usa siguen siendo de N4: N12 los usa sin repetirlos (`ART:L345`, regla de dueño único) |
| P-E.4 | La cautela de fuentes: «las guías públicas trasladan el contenido con ejemplos propios, sin enlazar los conocimientos», que «ya vienen ofuscados» (`REV:L28`; `PLAN:L108`) | **Adoptada, con una medida más** | Verificado (§8). Pero el artefacto de estilos está en un repositorio privado y «no viaja» (`KB-HV2:L1614`): la guía no puede apuntar a él. Por eso la hoja mínima propia (E1), con los valores neutros de la fuente |

## 5. Lo que no cambia y por qué

- **U-N4.1, U-N4.2, U-N4.5, U-N4.7 y U-N4.8**, sus temas y sus marcas no cambian: AJ-6 no los toca. T-N4.2.2 tampoco: la línea «No disponible» no sale de AJ-6.
- **La marca de U-N4.4 y de U-N4.6** sigue complementaria (`ART:L459`): AJ-6 cambia el estilo, no lo que el Plan pide.
- **EJ-N4.1 a EJ-N4.18** conservan id, estado y ruta (D6).
- **El dueño de la consola conversacional** es N12 (P-E.3); N4 no suma temas de conversación.
- **La plataforma**: Blazor Interactive Server en el servidor, sin WebAssembly ni Auto (`PC:L231`; `KB-PANEL:L146`). La costura sólo se verificó en Interactive Server (`KB-BJS:L100`).
- **El render mode**: la fuente lo declara una vez en el host (`KB-PANEL:L147`); EJ-N4.2 lo muestra en `App.razor`. No es materia de AJ-6: pregunta para el trazado.
- **U-N4.8 y T-N4.8.1 (Blazor Hybrid)** no se tocan, aunque `REV:L56` corrige ese concepto para la guía 7: riesgo declarado de dos dueños de la captura móvil; lo resuelve la integración con N13.

## 6. Efecto sobre los documentos de detalle y sobre el Plan

**Documentos de detalle** (`CT/ARTIFACTs/Temas/`, congelados como insumo, `ART:L542`):
- `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`: no se reescribe. El trazado de la guía 1 le aplica esta enmienda junto con la lista de `ENM-C` §6: U-N4.9 y U-N4.10 nuevas; T-N4.3.4, T-N4.3.5 y T-N4.4.6 nuevos; contenido sumado en T-N4.3.2, T-N4.4.1 a T-N4.4.5 y T-N4.6.1 (con su pregunta nueva); EJ-N4.19 a EJ-N4.21; los términos nuevos al glosario.
- `09-Mapas-Y-GIS.md`: se le aplica E6 (reparto de L58, prerrequisito de U-N9.4, T-N9.4.7 con la guía de L248, y EJ-N9.6).
- **Aviso a la integración:** `ART:L472` (K-I.5) ancla la 1.9.4 en `LF-REF`, que hoy documenta la 2.0.0-beta.6; el ancla vigente es `LF-INS`.

**Sobre `PLAN`** (no lo edito: regla 3 de la carta; lo aplica la integración):
- §4.1 (`PLAN:L195`): ya nombra lo de AJ-6; la guía 1 suma 2 unidades de esta enmienda.
- §4.2 (`PLAN:L226-L228`): coincide con lo decidido. Se propone precisar la fila de L227: «dueño de la costura: guía 1, U-N4.10; lo usa el complemento de Mapas (EJ-N9.6)».
- §5.3 y §5.5 (`PLAN:L345`): sin cambio.
- §8, riesgo nuevo: **Node pasa a ser requisito de construcción** de todo lo que referencie la biblioteca del mapa, pruebas incluidas (`KB-BJS:L354-L359`). Cobertura: la versión en un archivo que leen la imagen y la CI de N6 (L360-L363).
- §7: +2 unidades y +3 ejemplos A CONSTRUIR en la guía 1; los mide el trazado.

## 7. Fuentes

**Del temario y del pedido** [E2]: `REV` (L25-L32, L56); `PLAN` §2 bis, §4.1, §4.2, §5.3-§5.5, §9; providencia `EXP2/actuaciones/001` §3; `ART` §0, §2, §4.1-§4.5, §5.1.5, §5.7.2, §6, §7; `N4` §4.3-§4.6 y §5; `N9` §1.4, §4.4, §5; N10 §4-§5.

**Plan de Trabajo** [E2]: `PC:L161`, L178, L179, L229, L231, L232, L234, L340, L341; `PA:L239`.

**Conocimientos privados** (regla 9) [E2]: `KB-BJS` §0-§7, §9; `KB-HV2` §0-§4, §5.3-§5.9, §7; `KB-HPC` §0, §3.13, §4; `KB-HPR` §3.6-§3.10; `KB-BSDD` §3.1, §4; `KB-BV2` §1-§4; `KB-BV2C` §3.5; `KB-PANEL` §0-§3.7, §5.8; Mesa-De-Expertos §3.2-§3.3.

**Oficiales, abiertas el 2026-12-08** [E2]:
- `MS-JS` (Microsoft Learn, ASP.NET Core 10.0): las citas de D2 y E4.
- `NODE-REL` (nodejs.org): fila «v22 | Jod | Apr 24, 2024 | Nov 11, 2026 | LTS».
- `LF-INS` (leafletjs.com): la cita de la cabecera; `download.html` redirige ahí y `reference.html` documenta la 2.0.0-beta.6.

**Búsquedas y páginas (R1):** 0 búsquedas; 3 páginas en la comisión y 3 en la aplicación (`LF-INS`, `download.html`, `reference.html`).

## 8. Lo que revisé y está bien

1. **El destino del bundle coincide con el Plan:** `PLAN:L227` pone la integración por bundle JS en la guía 1 (N4) y la usa el complemento de Mapas; es el reparto de E6.
2. **K-I.1 (`ART:L468`)**, el panel que consume la API por loopback, coincide con la fuente: «así atraviesa el pipeline» (`KB-PANEL:L149`).
3. **La ofuscación que afirma `REV:L28` se verificó**: «Verificación de ofuscación» (`KB-BJS:L65`), versión 2.0 (L11).

## 9. Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora ENM-E | Enmienda E1 a E10 |
| 1.1 | 2026-12-08 | aplicador ENM-E | H-ENM-E.1 a H.8 aplicados (detalle en `.aplicacion.md`): E6 «No disponible» retirada, E7-E10 pasan a E6-E9 y EJ-N4.22 pasa a sección de EJ-N4.21 |

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
