| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N4 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera (L11, «Versión: 3.3»), §3.2 (L265-L280) y §3.3 (L282-L295); `Rule-Escalas-De-Juicio` §3.3 y §3.4 (L105-L147) |
| Lo que cargué de ellas | Clase de ancla en cada hallazgo y `C` sólo como pregunta; la no colisión de un término, sólo con E1 (§3.4, regla 2); «comportamiento no es restricción»; P0–P3 de `002` §4 |

# Refutación N4 — Interfaz Blazor, diseño UI y flujo de usuario

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` (en adelante `N4`), leído entero. Siglas: las de `N4` §0. Raíz `/vm_ext/workspaces/workspace-dev`.

## Índice

1. [Hallazgos](#1-hallazgos)
2. [Anclas verificadas](#2-anclas-verificadas)
3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

## 1. Hallazgos

### H-N4.1 — U-N4.6: ningún ejemplo asignado demuestra el objetivo, y el que lo demuestra quedó afuera · P1

- **Ancla E1.** El objetivo es «invocar desde C# un módulo JavaScript aislado y liberar su referencia» (`N4:L200`). En `MU/`, `grep -rn 'IJSObjectReference\|DisposeAsync'` no da ninguna línea de interop. `ReconnectionNotice.razor` carga su `.js` con `<script … type="module">` (L5) y no lo invoca desde C#. `Dialog.razor.cs:L42` llama a `Js.InvokeVoidAsync("mqDialogo.abrir", …)`, una función global cargada en `App.razor:L24`, y no a un módulo aislado.
- **Ancla E1 + E2.** El caso exacto existe en la base documental (F4): `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor`. Allí están `@rendermode InteractiveServer` (L2), `IJSObjectReference? modulo` (L59), `InvokeAsync<IJSObjectReference>("import", "./js/tus-cliente.js")` (L76) y `DisposeAsync` (L199-L205). R2 §3 lo nombra como material de Blazor (`R2:L81`).
- **Impacto.** Un ejemplo mal asignado (P1 de `002` §4): la segunda instancia escribiría la guía de interop sobre ejemplos que enseñan lo contrario del objetivo.
- **Dirección.** Tomar TusDemo como ejemplo existente de U-N4.6 y dejar EJ-N4.4 y `Dialog` como contraste (script de módulo sin C#; función global).

### H-N4.2 — Temas sin ficha completa: falta la pregunta identificadora y el «qué no es» · P1

- **Ancla E2 + E4.** N10 §5.2 pide, por tema, contenidos con «qué no es» y «la identificadora de cada concepto y al menos dos guías». `N4` tiene 21 temas `T-N4.*` y 10 preguntas identificadoras (§3). Varios temas son sólo una cita a una lista de `IN/`, sin definición ni vecino: T-N4.3.2 «grillas, filtros y paginación (L242-L245)» (`N4:L168`), T-N4.4.4 CSS (`L180`), T-N4.2.3 microcopy (`L156`), T-N4.7.1 heurísticas (`L214`) y T-N4.8.2 MVVM (`L226`). U-N4.6 no numera temas y tiene una sola pregunta guía (`L203-L204`).
- **Impacto.** Un tema sin contenido delimitado (P1): los autores de la segunda instancia lo llenarían de formas distintas, y F7 queda sin cumplir para esos conceptos.
- **Dirección.** Completar la ficha de tema de N10 §5.2 en cada `T-N4.*`, o fundir los temas que no tengan concepto propio.

### H-N4.3 — Preguntas identificadoras que no discriminan · P2

- **Ancla E3** (contraejemplos contra N10 §3.2, condiciones 2 y 3):
  - **Pregunta 7.** «¿Qué ve y qué puede tocar cada nivel?» se responde con «autorización», que es justamente el vecino que su columna «qué no es» excluye.
  - **Pregunta 6.** Tiene dos respuestas, asistente y diálogo, así que no identifica un único concepto.
  - **Pregunta 9.** «¿Un usuario de carga completa el alta sin ayuda?» se contesta sí o no, y la respuesta no es un concepto.
  - **Pregunta 2.** `Localidades.razor` es componente y tiene ruta, así que una página también «dibuja una parte de la pantalla». El «qué no es» de §3 («no tiene ruta propia») vale sólo con la acotación de T-N4.1.2 (`L142`).
- **Impacto.** Preguntas guía débiles: G4, la prueba con el concepto oculto, fallaría.
- **Dirección.** Reformular las preguntas 2, 6, 7 y 9 para que nombren una sola necesidad; la 6 se parte en dos.

### H-N4.4 — Contradicción interna sobre el asistente · P2

- **Ancla E2.** «Por eso ningún ejemplo de §5 usa resultados ni el asistente» (`N4:L324`), pero EJ-N4.6 es `Encuesta.razor` con `Wizard` en L29 (`N4:L242`). El archivo existe y `grep -n Wizard` da L29.
- **Impacto.** Lecturas divergentes sobre si el asistente tiene ejemplo.
- **Dirección.** Corregir §10.2 para que diga sólo lo de `/resultados`.

### H-N4.5 — K14 tratada a medias: falta tus · P2

- **Ancla E1.** K14 dice «La idea prevé MAUI sin conexión y tus» (`00-Nucleos-Y-Cohesion.md` §4). `grep -c -i '\btus\b'` sobre `N4` da 0. La idea fija el depósito de evidencias con el protocolo tus (`IDEA:L198`, `L210`).
- **Impacto.** Una K asignada que no queda cerrada y llega a la integración sin resolución de N4.
- **Dirección.** Decir qué toma N4 de tus (la página cliente de TusDemo, ver H-N4.1) y elevar el servicio a N6 o NI.

### H-N4.6 — Niveles y agregados sin fuente dentro de lo esencial · P2

- **Ancla E2.**
  - U-N4.2 se declara esencial porque «sin flujo no hay prueba de usabilidad» (`N4:L152`), pero `PC:L344` sólo dice «usabilidad breve (alta de un tramo y un bacheo)». La inferencia es de la comisión y está anclada como si fuera del Plan.
  - U-N4.7, que es esencial, suma las heurísticas de Nielsen y el «tiempo» (`L211`, `L214`). Ninguno de los dos está en `PA:L309`. Además, DOC-UX asigna el tiempo en tarea a la «Comparación entre versiones» (`DOC-UX:L126`), que una prueba de una sola tarea no tiene.
- **Impacto.** Nivel inadecuado para noveles (F2): se agrega carga obligatoria sin marcarla.
- **Dirección.** Marcar esas inferencias como criterio de la comisión. Las heurísticas y el tiempo pasan a complementario; el flujo se justifica por F6 (`001:L36`), no por el Plan.

### H-N4.7 — Prerrequisitos sin ID, aunque las unidades ya existen · P2

- **Ancla E1 + E4.** N10 §5.1 pide los prerrequisitos «por ID». `N4` escribe «C# y DI (U-N1, a fijar por N1)» (`L138`) y «historia con criterios (N7)» (`L151`). Sin embargo, `grep -n '^### U-N1'` da `U-N1.0 El C# que el proyecto exige` (L121) y `U-N1.3 Inversión e inyección de dependencias` (L173), y en N7 existe `U-N7.3 — … historias con criterios de aceptación` (L202).
- **Impacto.** Un orden que la integración tiene que rehacer.
- **Dirección.** Citar U-N1.0, U-N1.3 y U-N7.3, y la unidad de N3 cuando exista.

### H-N4.8 — Hay una solución más chica para la biblioteca de clases y para el interop · P2

- **Ancla E2.** La idea nombra como aplicable `Template-Blazor-Interactive-Server-Panel-De-Control` (R3 §4, `IDEA:L204-L210`). Ese Knowledge separa el host de la RCL (§2.1, L156), trae «Componente con interop» (§5.8, L1705) y fija que el interop de biblioteca usa `IJSObjectReference` + `IAsyncDisposable` y que «no hay funciones globales por `IJSRuntime`» (L68). `N4` lo cita sólo por L5. Además, EJ-N4.13 (RCL) va como A CONSTRUIR desde cero (`N4:L249`).
- **Impacto.** Se construiría lo que ya tiene esqueleto, y el contraste con `Dialog` de Lab-E2E quedaría sin enseñar.
- **Dirección.** Citar el Knowledge como fuente de EJ-N4.13 y de U-N4.6, marcando que es un esqueleto, no un ejemplo con salida.

### H-N4.9 — Capacidades declaradas sin cobertura · P2

- **Ancla E2.**
  - §1.2 da por cubierta la capacidad 15, «guía de usuario por nivel», como «el flujo como insumo de la guía» (`N4:L60`). Ninguna unidad, tema ni ejemplo la trata.
  - La capacidad 13 (R1 §3) pide fecha y autor «por panel, API o QGIS» (`PA:L261`), y el compromiso dice «fecha y autor desde la aplicación» (`PC:L178`). `N4` no dice qué muestra el panel de eso ni a qué núcleo lo deja.
- **Impacto.** Un hueco que el proyecto necesita, o una cobertura declarada que no existe.
- **Dirección.** Asignar las dos capacidades a una unidad (o a un A CONSTRUIR), o declarar en §6 qué núcleo las toma.

### H-N4.10 — Cita desplazada de la definición de terminado · P3

- **Ancla E2.** U-N4.4 evalúa con el «punto 4 (revisada por un compañero)» (`N4:L184`), pero `PA:L239` dice «4) revisada (por los dos cuando corresponde, D.3)». «Ante un compañero» es el punto 1.
- **Dirección.** Citar el texto literal del punto 4.

### H-N4.11 — Cifra y recuento sin su ancla al lado · P3

- **Ancla E2.**
  - «fuera … de las 200 h» (`N4:L225`) se ancla en `00_MASTER-INDEX.md:L95-L97`, que no tiene esa cifra. La cifra está en L45.
  - El desacuerdo 4 anuncia «dos criterios verificables» (`L89`), y T-N4.7.3 nombra uno solo, el 2.1.1 (`L214`).
- **Dirección.** Anclar la cifra en L45 y nombrar el segundo criterio (por ejemplo, de `DOC-UX:L319-L325`) o corregir el recuento.

## 2. Anclas verificadas

| # | Ancla en `N4` | Comando o fuente | Resultado |
| --- | --- | --- | --- |
| 1 | `PC:L229-L232` (.NET 10, Clean, panel, API) | `sed -n` | Coincide |
| 2 | `PC:L178`, `L340`, `L344`, `L345` | `sed -n` | Coincide |
| 3 | `PA:L205-L207`, `L249-L253`, `L309` | `sed -n` | Coincide |
| 4 | `PA:L239`, punto 4 | `sed -n` | **Desplazada** (H-N4.10) |
| 5 | `DOC-UX:L38`, `L55`, `L57`, `L65`, `L87`, `L93`, `L103`, `L105`, `L363`, `L383-L389`, `L403-L415`; `FLU-03` en L197 | `sed -n`; `grep -n FLU-03` | Coincide |
| 6 | `UXG:L8`, audiencia; 1.714 y 519 líneas | `sed -n`; `wc -l` | Coincide |
| 7 | `SurfaceState.cs:L12-L42`, diez valores, ninguno «sin permiso» | `sed -n`; `grep -rn SinPermiso src` → 0 | Coincide |
| 8 | `App.razor:L15`, `L23`; `Program.cs` MU L18 y L52, HolaMundo L9 y L32 | `sed -n` | Coincide |
| 9 | `Wizard.razor:L1`; `Localidades.razor:L42`, `L150`; `.razor.cs:L176`; `Dialog.razor.cs:L21` | `sed -n` | Coincide |
| 10 | `Routes.razor:L3-L13` (Login), `AuthorizeRouteView` y `NotAuthorized` | `sed -n` | Coincide |
| 11 | `RD:L16-L24`, «no usa librería de componentes ni framework de CSS» | `sed -n` | Coincide |
| 12 | `IDEA:L115`, `L118`, `L125`, `L127`, `L193`, `L195` | `sed -n` | Coincide |
| 13 | `00_MASTER-INDEX.md:L95-L97`, etapa 5 última | `sed -n` | Coincide; **no** tiene «200 h» (H-N4.11) |
| 14 | `S:…02_INVENTARIO-Y-NAVEGACION.md:L279`, `L339` | `sed -n` | Coincide |
| 15 | `IN/Temario-Stack-Dot-NET.md:L175-L274`; `IN/Unidades-Tematicas.md:L13` | `sed -n` | Coincide |
| 16 | `Shell.csproj:L30` `UseMaui`; `Content.csproj:L1` `BlazorWebAssembly`; `KB/…Panel-De-Control.md:L5` | `sed -n` | Coincide |
| 17 | Render modes, `?view=aspnetcore-10.0` (definición, «called a circuit», «This isn't the latest version») | WebFetch, 2026-12-06 | Coincide, literal |
| 18 | Blazor Hybrid, «Components don't run in the browser, and WebAssembly isn't involved» | WebFetch, 2026-12-06 | Coincide, literal |
| 19 | WCAG 2.2: «A (lowest), AA, and AAA (highest)», 2.1.1, Recommendation del 12/12/2024 | WebFetch, 2026-12-06 | Coincide, literal |
| 20 | Desacuerdo 4: tres coincidencias de «accesib\|wcag» en PC y PA | `grep -c -i` → PC 1, PA 2 | Coincide |
| 21 | `git log -1`: LE `59399ba` (2026-10-27), LD `19fa5b9` (2026-11-27) | `git log -1` | Coincide |
| 22 | `ls` de todas las rutas «existentes» de §5 (EJ-N4.1 a EJ-N4.9, EJ-N4.15 y EJ-N4.16) | `ls -d` | Las 20 rutas existen |

## 3. Lo que revisé y está bien

1. **Sin horas inventadas.** `N4` declara que «no hay fuente para horas por unidad» (`L132`), y las cifras que usa (60 h, .NET 10, diez estados) tienen ancla.
2. **La diferencia declarada con el mapa es exacta.** `ls MU/` muestra `Application`, `Domain` e `Infrastructure`, y la decisión de en proceso o por HTTP se eleva sin tomarla (`L271`).
3. **MAUI y WCAG quedan bien contenidos.** MAUI va como opcional con ancla (`L225`), y EJ-N4.16 se rotula «No es Blazor Hybrid», con los `.csproj` que lo prueban.

Sigue: aplicación · aplicador N4
