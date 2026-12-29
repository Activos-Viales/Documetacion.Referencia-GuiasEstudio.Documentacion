| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | relevador de Lab-E2E.WebBlazor y Lab-Ideas.Iniciales (R3) |
| Corrige | — |

# R3 — Relevamiento de Lab-E2E.WebBlazor y Lab-Ideas.Iniciales

## Índice

1. Lab-E2E.WebBlazor
2. Mapeo a los temas candidatos
3. Lab-Ideas.Iniciales
4. Relevamiento-Tramos-Viales-V1, a fondo
5. Relación de la idea con SigmaVial y con el Plan de Trabajo
6. Observaciones
7. Lo que revisé y está bien
8. Huecos y contradicciones detectadas

## 0. Convención de anclas

Todas las rutas parten de `/vm_ext/workspaces/workspace-dev`. Para no repetir prefijos largos, cada ancla usa un código y `:L<n>`:

| Código | Ruta completa |
| --- | --- |
| `ER` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md` |
| `E:NN` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/NN_*.md` (índice NN de la ia-db; ver `ER:L14-L29`) |
| `RD` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/README.md` |
| `LI` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md` |
| `LR` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/README.md` |
| `IDEA` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md` |
| `CAT`, `PROP` | misma carpeta que `IDEA`: `Catalogo-Clasificaciones-Ejemplo.md`, `Propuestas-Para-Pendientes.md` |
| `ENC` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/EncuestaMovilidadUrbana-PoC-V1/Idea-Inicial.md` |

**Estado de Lab-E2E.** La ia-db indexa `1f02f40` y dice que el clon local estaba 18 commits atrás (`ER:L141`). El clon local está en `59399ba` y no tiene `docs/adr/` (`ls`, 2026-12-06). Los datos de código salen de los índices. Las rutas `src/...` son relativas a `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/`.

## 1. Lab-E2E.WebBlazor

### 1.1 Qué contiene

Laboratorio didáctico: pruebas E2E con Playwright sobre .NET Blazor interactive server, integradas en GitHub Actions (`RD:L3-L5`; `E:00:L11`). Ejemplo: movilidad urbana, con ABM de localidades, encuesta de tres pasos, resultados y asistente con IA (`E:00:L12`). Es una escalera de tres webs: Hola Mundo, Login y Movilidad Urbana (`E:00:L14`).

Son 13 proyectos: 5 aplicaciones y 8 de prueba (`E:00:L50`). Movilidad Urbana existe tres veces (web, API REST, app Android), con el código repetido a propósito (`RD:L29-L35`; `E:01:L12`).

| Aplicación | Qué es | Dirección | Ancla |
| --- | --- | --- | --- |
| `MovilidadUrbana.Web` | Web: localidades, encuesta, resultados, asistente | `http://localhost:5232` | `E:00:L56`; `ER:L60` |
| `MovilidadUrbana.ApiWeb` | API REST sin interfaz, dos controllers | `http://localhost:5250` | `E:00:L57`; `E:12:L13` |
| `MovilidadUrbana.MAUI` | App Android, MVVM, sin servidor | — | `E:00:L58` |
| `WebBlazor.HolaMundo` | Primer escalón: formulario y estados, sin base ni sesión | `http://localhost:5027` | `E:00:L59`; `E:10:L14` |
| `WebBlazor.Login` | Segundo escalón: lo mismo detrás de cookie `auth_token` | `http://localhost:5181` | `E:00:L60`; `E:10:L14` |

Suites (533 casos NUnit contados por grep, sin correrlos): UnitTests 443, E2ETests 42, ApiWeb.Tests 13, MAUI.Tests 18, MAUI.UITests 5, HolaMundo.E2ETests 1, Login.E2ETests 10, Asistente.Bateria 1 (`E:00:L70-L79`). Además: 6 workflows (`E:06:L12-L19`), ADR 0001 a 0008 (`E:00:L89`), 12 carpetas de `evidencia/` (`E:00:L90`).

### 1.2 Tecnologías que demuestran

| Tecnología | Detalle | Ancla |
| --- | --- | --- |
| Blazor interactive server | Las tres webs; sin librería de componentes ni CSS de terceros | `E:00:L133`; `RD:L16-L19` |
| API REST | ASP.NET Core, controllers, OpenAPI, Scalar | `E:00:L122`; `E:12:L18` |
| Android | .NET MAUI, XAML, MVVM | `E:00:L123`; `E:13:L11-L14` |
| Datos | SQLite con EF Core 10.0.11, sin migraciones | `E:00:L120`; `E:00:L214` |
| Autenticación | Login con cookie `auth_token`; en las otras, la sesión no autentica | `E:10:L16-L19`; `E:03:L20` |
| Pruebas | NUnit, Playwright 1.62.0, bunit, Appium | `E:00:L126-L130` |
| IA y CI | `Microsoft.Extensions.AI`/`OllamaSharp` en la web; CI en `ubuntu-latest`; imágenes oficiales para SDK y Playwright | `E:00:L121`; `E:00:L197`; `E:06:L351-L386` |

### 1.3 Catálogo con rutas

Árbol bajo `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/`: `src/` (`E:04:L48-L58`, `E:12:L32-L37`, `E:13:L26-L40`, `E:10:L9-L10`), `tests/`, `scripts/`, `.devcontainer/`, `.github/workflows/`, `docs/`, `evidencia/` (`ER:L102-L108`).

Rutas HTTP de la web de Movilidad Urbana: `/`, `/localidades`, `/encuesta`, `/encuesta/{Paso:int}`, `/resultados`, `/asistente/medicion`, `/no-encontrado`, `/Error` (`E:04:L52-L58`), y `/health/asistente` en JSON (`E:04:L61`).

API, bajo `/api/v1`, 8 operaciones (`E:12:L41-L52`): `/localidades` (GET, POST), `/localidades/{id}` (GET, PUT, DELETE), `/encuestas/contador`, `/encuestas/pasos/{paso}/validacion`, `/encuestas` (POST). Sin autenticación (`E:12:L30`).

Escalones: HolaMundo `/`, `/HolaMundo`; Login `/`, `/HolaMundo` (con `[Authorize]`), `/login`, más `POST /identidad/ingreso` y `/identidad/salida` (`E:10:L64-L72`; `E:10:L188-L189`). App Android: pestañas `localidades` y `encuesta` (`E:13:L72-L74`).

Guías de E2E: en Lab-Documentos, `Guides/Testing/Lab-E2E.WebBlazor-Guides/` (`E:07:L276`); no las leí.

## 2. Mapeo a los temas candidatos

| Tema | Qué hay en Lab-E2E (con ruta) |
| --- | --- |
| .NET y DI | Sí. `AddApplication` y `AddInfrastructure` por capa; servicios Scoped, `AddDbContextFactory` (`E:01:L234-L245`). Archivos `src/*/Application/DependencyInjection.cs` e `Infrastructure/` (`E:01:L150`, `E:01:L157`). |
| Clean | Sí. Tres copias de Domain/Application/Infrastructure, dependencias hacia adentro (`RD:L29-L35`; `E:01:L172-L186`); puertos (`E:01:L195-L208`); siete pruebas de arquitectura (`E:01:L441-L453`). Las capas son carpetas de un ensamblado, no proyectos (`E:01:L443`). |
| EF y migraciones | EF sí; migraciones no. EF Core con SQLite, `IDbContextFactory` (`E:00:L215`), entidad `Localidad` (`E:02:L41-L54`). `EnsureCreated`, sin migraciones; un cambio de esquema exige borrar las bases (`E:00:L214`; `E:03:L23`). `Votos` se crea sin migración por ADR 0007 (`E:03:L219`). |
| API y autenticación | API: sí (`E:12:L39-L52`), sin autenticación (`E:12:L30`). Autenticación: sólo la web Login, por cookie (`E:10:L16-L19`; `E:10:L132`; `E:10:L188-L189`). Sin roles ni políticas (`E:10:L162`). |
| Blazor, MAUI y UI | Sí. Blazor en las tres webs (`E:04:L48-L58`; `E:10:L64-L72`); MAUI (`E:13:L7-L22`, `E:13:L68-L74`); tokens y `SurfaceState` (`E:11:L14-L22`). |
| Testing | Sí, tema central. Ocho suites (`E:05:L12-L23`); E2E Playwright (`E:05:L185-L195`); bUnit (`E:05:L373`); Appium (`E:13:L304`); batería del asistente (`E:15:L7-L14`); deuda de cobertura (`E:05:L438`). |
| Contenedores | Parcial: sólo para pruebas. `scripts/dotnet.sh` (`E:06:L351-L357`), `scripts/pruebas.sh` (`E:06:L378-L380`), devcontainer Android (`E:13:L353-L390`). Ningún job de CI usa `container:` (`E:00:L236`). Despliegue de la web en contenedor: la ia-db no lo menciona (SIN VERIFICAR en el código). |
| Mapas y GIS | No hay. `grep` de `leaflet`, `openstreetmap` y `mapsui` sin resultados en el árbol local (`src`, `tests`, README, CHANGELOG, `scripts`, `.github`, `.devcontainer`) y, con `gis` y `geolocal`, en los 16 índices (2026-12-06). |
| Metodologías | Parcial, como práctica documental: 8 ADR y expediente 0001 (`E:00:L89`; `E:00:L243`); guías de GitFlow en Lab-Documentos citadas (`ER:L142`). No hay documento de metodologías ágiles. |
| SDD | Parcial. El diseño de la interfaz es el template del Framework SDD (`RD:L16-L25`; `E:11:L14`; `E:00:L103`). No hay un ejemplo de flujo spec-driven de desarrollo en lo que leí. |

## 3. Lab-Ideas.Iniciales

Repositorio de documentos de partida de un proyecto: dice qué hace el sistema, no cómo (`LR:L3-L4`). Contiene 2 ideas (`LI:L28`; `LR:L8-L9`). Revisión indexada `96b74a8` (`LI:L33`).

| Idea | Producto | Una línea | Ruta |
| --- | --- | --- | --- |
| Relevamiento de tramos viales (V1) | RelevamientoVial | Cuadrillas relevan tramos de rutas y puentes, con captura sin conexión, mapa y revisión en oficina (`IDEA:L21-L30`) | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md` |
| Encuesta de movilidad urbana (PoC, V1) | EncuestaMovilidadUrbana | Encuesta de tres pasos tomada en la calle, a veces sin señal, y resultados públicos; prueba de concepto chica (`ENC:L9-L11`; `ENC:L25-L34`) | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/EncuestaMovilidadUrbana-PoC-V1/Idea-Inicial.md` |

Complementos de la idea vial, en su carpeta: `Catalogo-Clasificaciones-Ejemplo.md` (`LI:L52`) y `Propuestas-Para-Pendientes.md` (porqué de las 19 decisiones, `PROP:L1-L6`).

Encuesta: stack UICascaron (.NET MAUI con Blazor WebAssembly), el resto «por definir» (`ENC:L117-L120`); siete pendientes del PO (`ENC:L198-L211`). No la leí a fondo.

## 4. Relevamiento-Tramos-Viales-V1, a fondo

Todo lo de esta sección sale de `IDEA`, salvo indicación. Es una idea, no una especificación: «describe qué hace el sistema; el cómo lo decide el equipo» (`IDEA:L5-L7`; `LI:L69`).

### 4.1 Problema

Un organismo vial (departamento de vialidad o concesionaria) debe conocer el estado de caminos y puentes para planificar mantenimiento; su oficina de planeamiento envía cuadrillas a anotar problemas (`IDEA:L21-L26`). El problema declarado: lo relevado debe llegar completo, ubicado en el mapa y con su evidencia, para valorarlo y convertirlo en tareas; el sistema admite papel y teléfono (`IDEA:L28-L30`). Hoy se anota en papel y la carga demora días (`IDEA:L46-L51`, «supuesto del escenario»). Magnitud supuesta: un distrito de 1.700 km, 4 cuadrillas, unas 10.000 observaciones y 100 GB al año (`IDEA:L36-L44`).

### 4.2 Actores

Planeamiento, responsable de revisión, cuadrilla de inspección, consulta, administración; fuera de versión: cuadrilla de mantenimiento y relevador automático (`IDEA:L61-L67`).

### 4.3 Entidades (la idea las llama «Cosas»)

Catálogo de rutas y tramos (con progresiva kilométrica; un puente es un tramo corto marcado), tramo, proyecto de relevamiento, observación (punto o tramo, con origen y severidad), evidencia (fotos, videos hasta 20 s, audios, notas), catálogo de clasificaciones (cerrado, con código estable), conversación (una por proyecto), zona de interés, tarea correctiva; el plan de mantenimiento queda fuera (`IDEA:L73-L82`). Piezas: panel de control, aplicación de captura (modos captura y mapa), depósito de evidencias (`IDEA:L88-L90`). Futuro que no debe cerrarse: IA, app conversacional, análisis de trazas, relevador automático (`IDEA:L92-L95`).

### 4.4 Funcionalidades y flujos

Ocho procesos (`IDEA:L101-L176`): planificar, recibir, relevar, completar, seguir, comunicar, cerrar, revisar.
- Recibir: ingreso con conexión, luego bloqueo del teléfono; sesión de hasta 7 días; descarga del mapa del tramo (`IDEA:L107-L112`).
- Relevar: una pantalla con un botón por clasificación; un toque crea el hallazgo con fecha, hora y ubicación; botón de inicio/fin para tramos; «Alerta»; deshacer (`IDEA:L113-L129`). Mapa sin señal (`IDEA:L130-L141`) y avisos por cercanía a zonas (`IDEA:L143-L153`).
- Revisar: agrupamiento por radio (50 m), tareas correctivas exportadas en planilla, proyecto vinculado (`IDEA:L168-L176`).
-
- Requerimientos funcionales como historias «Quiero…» por rol (`IDEA:L220-L283`); ejemplo ilustrativo «Ruta 99, km 100 al 110» (`IDEA:L285-L305`).

### 4.5 Tecnologías previstas

| Pieza | Tecnología | Ancla |
| --- | --- | --- |
| Panel de control | .NET 10 con Blazor Interactive Server | `IDEA:L193` |
| Base del servidor | PostgreSQL | `IDEA:L194` |
| App de captura | .NET MAUI con Blazor Hybrid y SQLite local, sin conexión; ingreso luego con PIN, patrón, huella o rostro | `IDEA:L195-L196` |
| Mapas | OpenStreetMap con Leaflet; alternativa evaluada Mapsui; descartado ArcGIS Maps SDK for .NET; mapa móvil sin conexión | `IDEA:L197` |
| Evidencias | Servicio .NET con protocolo tus, en contenedor | `IDEA:L198` |
| Despliegue | Docker, devcontainer e IIS; el panel pide crear el administrador | `IDEA:L199-L200` |

Conocimientos de IA.Knowledge.Base que la idea dice aplicables: `Red-Movil-Problematica`, `Bundle-JS`, `Template-Blazor-Interactive-Server-Panel-De-Control`, `Conformacion-Pull-Request-Automatico`, `Media-File-Service-TUS` (`IDEA:L204-L210`). Huecos que la idea declara en ese índice: MAUI, mapas, trabajo sin conexión y PostgreSQL (`IDEA:L212-L214`).

### 4.6 Alcance y estado

Fuera de esta versión: cuadrilla de mantenimiento, relevador automático, IA, app conversacional, análisis de trazas, plan de mantenimiento (`IDEA:L66-L67`; `IDEA:L82`; `IDEA:L92-L95`); para después: importar el catálogo de rutas (`IDEA:L73`) y el aviso con la app cerrada (`IDEA:L152-L153`). Estado: el PO aceptó las propuestas 1 a 16 el 29/11/2026 y decidió las 17 a 19 el 3/12; «No quedan pendientes del PO»; quedan los supuestos a calibrar en la primera prueba: 50 m, 7 días, 20 s y 300 m (`IDEA:L311-L324`; `IDEA:L181-L182`). Los valores del anexo se deben verificar en el original (`IDEA:L328-L329`).

### 4.7 Ejemplos puntuales e integración demostrativa

La idea **no declara** qué ejemplos puntuales sugiere ni qué integración demostrativa. Esa función la fija el pedido: la idea «se piensa usar como referencia» para ambos (`GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/001-pedido-tool-prompt.md:L40`). El nombre del archivo, `Idea-Inicial-Ejemplo-Integrador` (`LR:L8`), no se desarrolla en el texto. Sí describe piezas con tecnología (4.5) y procesos (4.4). El mapeo a ejemplos corresponde a la mesa.

Clasificaciones de ejemplo (24, `LI:L52`): calzada CAL-01 a 13 desde el manual FHWA-HRT-13-092 (`CAT:L30-L48`); banquina y seguridad, «propuesta» sin norma verificada (`CAT:L56-L70`); puentes PUE-01 a 04 (`CAT:L74-L82`); `OTR-01` siempre presente (`CAT:L88`). El catálogo «no es el definitivo» (`CAT:L3-L4`).

## 5. Relación de la idea con SigmaVial y con el Plan de Trabajo

La idea **no declara** ninguna relación con SigmaVial ni con el Plan de Trabajo. Busqué `sigma`, `plan de trabajo` y `activos viales` en los `.md` de Lab-Ideas.Iniciales (ideas e ia-db, sin `PROMPTs/`). Sólo hay «SIGMA-P», sistema de puentes de la DNV (`IDEA:L339`), antecedente externo y no SigmaVial, y «plan de trabajo» como definición de «Proyecto de relevamiento» (`IDEA:L75`). No infiero más. Si hay relación, la declara el pedido (`001-pedido-tool-prompt.md:L19-L21`, `L40`), no la idea.

## 6. Observaciones

- CONOCIMIENTO GENERAL, sin ancla: Clean Architecture suele separar capas en proyectos; Lab-E2E usa carpetas (`E:01:L443`).
- Rutas HTTP y de API salen de los índices, no del código.

## 7. Lo que revisé y está bien

- Los conteos de proyectos y suites coinciden entre `E:00:L50`, `E:00:L70-L79` y `E:05:L12-L23` (533 casos).
- Login existe en el árbol local: `src/WebBlazor.Login/Components/Routes.razor` usa `AuthorizeRouteView` (L3 y L13).
- Los tres `.md` de la idea vial existen en la ruta pedida (`find`); el HEAD local es `96b74a8`, el indexado (`LI:L33`).

## 8. Huecos y contradicciones detectadas

- **Atraso del clon local de Lab-E2E:** `59399ba` contra `1f02f40` (`ER:L141`); `docs/adr/` no existe local. ADR, asistente y resultados: SIN VERIFICAR contra el código.
- **Ejemplos puntuales e integración:** la idea no los declara (4.7).
- **Mapas y GIS:** Lab-E2E no tiene material; la única fuente es la idea vial (4.5). Su anexo cita fuentes externas que la idea marca como secundarias (`IDEA:L328-L329`).
- **Metodologías y SDD:** sin material de metodología ágil ni de spec-driven en estas fuentes; SDD sólo como template de diseño.
- **Encuesta:** sus siete pendientes son del PO (`ENC:L198-L211`); no dar por decidido su stack (`LI:L72`).

Sigue: segmentación en núcleos · segmentador
