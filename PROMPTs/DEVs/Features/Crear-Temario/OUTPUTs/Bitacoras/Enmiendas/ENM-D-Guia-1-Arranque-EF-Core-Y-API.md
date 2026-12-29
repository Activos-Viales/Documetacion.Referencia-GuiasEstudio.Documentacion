| Campo | Valor |
| --- | --- |
| Tipo | enmienda (comisión constructora de la versión 2.1) |
| Fecha | 2026-12-08 |
| Ítem | ENM-D |
| Autor | comisión constructora ENM-D (carta `EXP2/evidencia/002-carta-constructora-version-2-1.md`) |
| Corrige | `ART` 2.0: §4.1 (L305), §4.1.1 (L335 y los dueños), §4.3.3 (L416, L419), §5.1.2 (N1), §5.1.3 (N2), §5.1.4 (N3), §6 (L1186-L1204) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 y §3.3 (`KB/Knowledge-Mesa-De-Expertos-A-Pedido.md:L265-L295`); escala de anclas de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3 (E1 a E4 y C) |
| Insumos leídos | `REV` entero; providencia §3; `PLAN` §2 bis, §4.1, §4.2, §5.3, §5.5, §9; N10 §4, §5; `ART` §0, §2, §4.1 a §4.3, §5.1, §6; N1 a N3 y los cinco conocimientos, por sección; §7 |

**Siglas** (además de las de `ART` §0 y de la carta, L9-L15). Raíz: `/vm_ext/workspaces/workspace-dev`. Las URL se abrieron el **2026-12-08**.
- `MS-<x>` = `https://learn.microsoft.com/en-us/` + ruta: `MS-APIS` `aspnet/core/fundamentals/apis`; `MS-HOST` `aspnet/core/fundamentals/host/generic-host`; `MS-MW` `aspnet/core/fundamentals/middleware/`; `MS-DI` `aspnet/core/fundamentals/dependency-injection`; `MS-DIN` `dotnet/core/extensions/dependency-injection`; `MS-DIG` `…/dependency-injection-guidelines`; `MS-REG` `…/dependency-injection/service-registration`; `MS-CT` `ef/core/change-tracking/`; `MS-REL` `ef/core/modeling/relationships` y sus subpáginas; `MS-INH` `ef/core/modeling/inheritance`; `MS-CPLX` `ef/core/modeling/complex-types`; `MS-KEYS`, `MS-IDX`, `MS-CONV` `ef/core/modeling/keys`, `/indexes`, `/value-conversions`; `MS-QF` `ef/core/querying/filters`; `MS-CLI` `ef/core/cli/dotnet`; `MS-SCAF` `ef/core/managing-schemas/scaffolding/`; `MS-MIG` `ef/core/managing-schemas/migrations/`; `MS-LOG` `ef/core/logging-events-diagnostics/simple-logging`; `MS-TX` `ef/core/saving/transactions`; `MS-FS` `aspnet/core/mvc/controllers/dependency-injection`. Las de `aspnet/core` se citan con `?view=aspnetcore-10.0`, porque sin él redirigen a la 11.0. Las de EF no tienen vista por versión: lo que marcan «Starting with EF Core 11» no vale para la casa.
- `NPG-NTS` = https://www.npgsql.org/efcore/mapping/nts.html. `NUGET` = https://api.nuget.org/v3-flatcontainer/<paquete>/index.json y el `.nuspec` de cada versión.
- `SER` = `LAB/Lab-Documentos/Lab-Documentos/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Serializacion-y-Modelos.md`; `TMIN` = `…/80-Implementacion-en-NET/Minimal-APIs-y-Controllers.md`. `LAB/` y `ARQ`, los de `ART` §0.
- `KB-CADM`, `KB-DTN` (de `ART` §0) y `KB-DT` = `KB/Knowledge-DataTier-DataBase-Layer.md` son privados: esta bitácora los cita; **las guías trasladan su contenido con ejemplos propios, sin enlazarlos ni nombrarlos** (carta, regla 9).
- N1, N2 y N3 = `CT/OUTPUTs/Bitacoras/Nucleos/01-…`, `02-…` y `03-Web-API-Identidad-Y-Autorizacion.md`.

# ENM-D — Enmienda de la guía 1: el arranque de .NET, EF Core con sus prácticas, la herencia, el contraste con DAO, el anexo de mapeos y los controladores con DTO

## Índice

0. Cabecera, título e índice
1. [Alcance](#1-alcance)
2. [Voces y desacuerdos](#2-voces-y-desacuerdos)
3. [Lo que cambia, punto por punto](#3-lo-que-cambia-punto-por-punto): D1 a D16
4. [Propuestas evaluadas](#4-propuestas-evaluadas)
5. [Lo que no cambia y por qué](#5-lo-que-no-cambia-y-por-qué)
6. [Efecto sobre los documentos de detalle y sobre el Plan](#6-efecto-sobre-los-documentos-de-detalle-y-sobre-el-plan)
7. [Fuentes](#7-fuentes)
8. [Lo que revisé y está bien](#8-lo-que-revisé-y-está-bien)
9. [Preguntas abiertas](#9-preguntas-abiertas)
10. [Control de cambios](#10-control-de-cambios)

## 1. Alcance

El texto literal de cada ajuste es decisión (carta §1.1). También lo es lo que `REV` marca «Decidido por quien pidió»: AJ-8 (a) y AJ-9. El resto de «Destino propuesto» y `REV` §2 son propuestas, y se evalúan en §4 [E4].

| Ajuste | Literal y estado | Destino |
| --- | --- | --- |
| AJ-9 | «analiza lo relacionado a la estructura el Program.cs» (`REV:L31`). Decidido por quien pidió: unidad, lugar, temas, marca y ejemplos | N1: U-N1.10 (D1 a D3) |
| AJ-1 | «dos secciones sobre entityframework , la segunda […] herramientas y practicas […] una tercera sección de constraste implementando dao tradicional con propaga transacciones […] tablas de consulta rapida para mapeos» (`REV:L22`; `PLAN:L91`) | N2 en tres secciones: U-N2.7 a U-N2.9 y el anexo (D5 a D11) |
| AJ-3 | «trata tambien herencia en el mapeo con entitframework - las tres estrategias que hay» (`REV:L24`; `PLAN:L93`) | T-N2.7.4 y sus filas del anexo (D7, D11) |
| AJ-8 | «usando controladores segun los standares .net con dto mapeo» (`REV:L30`). (a) decidido: «si me parece bien» (`REV:L30`; `PLAN:L545`, §9.12); (b) el tema de DTO, «Decidido» en `PLAN:L98` | N3: T-N3.1.2 cambia; T-N3.1.4 y T-N3.1.5 nuevos (D12 a D14) |

**Fuera:** AJ-6 (ENM-E); AJ-4, AJ-7 y AJ-10 (ENM-F); AJ-2 (N13); AJ-5, diferido (`REV:L26`).

**Ids nuevos** [E1: `grep -c` sobre `ART`, 2026-12-08: 0 para cada uno]: U-N1.10, T-N1.10.1 a .8, U-N2.7 a U-N2.9, T-N2.7.1 a T-N2.9.3, T-N3.1.4, T-N3.1.5, EJ-N1.20 a EJ-N1.22, EJ-N2.14 a EJ-N2.17 y EJ-N3.16. Ningún id existente cambia.

## 2. Voces y desacuerdos

**Voces.** V-NET (.NET: host, `Program.cs`, registro y `MS-APIS` tal cual); V-DAT (EF Core y PostgreSQL: seguimiento, relaciones, herencia, anexo y versiones); V-ACA (contenidos académicos: un dueño por tema y marcas PPS); V-EDI (editores: ids, cuentas, orden y forma de N10 §5); V-NOV (lector novato).

**Desacuerdo 1 (V-EDI frente a V-ACA): ¿EF Core amplía U-N2.1 o es una unidad nueva?** Ampliada, U-N2.1 pasaría de 5 a 10 temas y perdería un objetivo «con un verbo observable» (N10 §5.1). **Resolución:** la «sección» del pedido agrupa unidades y no tiene id. EF Core = U-N2.1, U-N2.2 y la nueva U-N2.7; herramientas y prácticas = U-N2.3, la nueva U-N2.8 y U-N2.4 a U-N2.6; contraste = U-N2.9. Se conservan los ids y un dueño por tema (`PLAN` §4.2).

**Desacuerdo 2 (V-NET frente a V-ACA): controladores frente a la recomendación de Microsoft.** N3 había elegido Minimal APIs salvo que se fijaran controladores (N3:L90), y quien pidió los fijó (`PLAN:L545`). V-NET objetó presentar las Minimal APIs como forma vieja. **Resolución:** T-N3.1.4 cita a Microsoft tal cual, y T-N3.1.2 se justifica con los criterios de la misma página y con los ejemplos existentes.

**Desacuerdo 3 (V-NET frente a V-DAT y V-ACA): ¿mapeo a mano o con generador?** Las fuentes de la casa recomiendan a mano o proyección (`SER:L202`; `ARQ:L2525`). **Resolución:** esas dos, principales; el generador, opción; AutoMapper, sólo por su licencia (T-N1.7.3).

**Desacuerdo 4 (V-DAT frente a V-ACA): versiones.** La casa fija el proveedor SQLite 10.0.12, que trae EF Core 10.0.12 como dependencia, y el proveedor de PostgreSQL vigente pide 10.0.15: D16.

**Lo que marcó V-NOV:**
1. «Me hacen registrar `IRepositorio` sin saber para qué sirve una interfaz.» **Corregido:** el núcleo de U-N1.10 registra tipos concretos; T-N1.10.4 y T-N1.10.7 van después de U-N1.3, como se parte U-N1.9 (`ART:L554`).
2. «¿Qué es "seguimiento"?» y «¿qué es "propagar una transacción"?» **Declarado** hasta que la cadena del capítulo lo confirme: U-N2.7 se parte, y su apertura (T-N2.7.1 y T-N2.7.2) va antes de T-N2.1.3, así el contexto y el seguimiento se definen antes de la unidad de trabajo y de la consulta sin seguimiento (D5, D6). T-N2.7.2 y T-N2.9.2 los definen en su primera frase, y van al glosario.
3. «Con tres estrategias no sé cuál elegir.» **Corregido:** T-N2.7.4 cierra con la guía de Microsoft y la pregunta del caso.
4. «¿Por qué el laboratorio usa `EnsureCreated`?» **Declarado:** EJ-N1.3 lo hace (`LAB/MyProject/src/Backend/MyProject.WebAPI/Program.cs:L22`) y su comentario dice «En un proyecto real se usan migraciones» (`…/MyProject.Infrastructure/DependencyInjection.cs:L18`). EJ-N1.20 lo marca «malo» (T-N2.3.3).

## 3. Lo que cambia, punto por punto

Fichas de N10 §5.1 y §5.2, condensadas como `ART:L540`. Ejemplos nuevos en `RG/Ejemplos/01-Clean/` (`PLAN` §5.4), con datos inventados e ILUSTRATIVOS.

### 3.1 N1: el arranque de .NET (AJ-9)

#### D1. Unidad nueva U-N1.10 (después de U-N1.1, `ART:L591`)

**Hoy:** T-N1.3.2 (`ART:L612`) da el porqué, no el cómo. **Decide quien pidió** (`REV:L31`). **Propósito:** quién arma la aplicación antes del primer pedido, qué hace cada mitad de `Program.cs` y cómo se pide al contenedor un objeto que nadie construye a mano. **Se parte, como U-N1.9** (`ART:L554`): el núcleo (T-N1.10.1 a .3, .5, .6 y .8) va después de U-N1.1, y el cierre (T-N1.10.4 y .7), después de U-N1.3. Escribir el `Program.cs` del alta (EJ-N1.20) pide el contexto de N2 y los controladores de N3: se hace al cerrar U-N3.1 (D15). «Host», «contenedor», «registrar», «resolver» y «pipeline» se definen en su primer uso.

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N1.10 El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios | A · E1, E4 · C2, C3 | Núcleo: en el `Program.cs` de EJ-N1.3, decir en qué mitad va cada línea y si su orden importa, y provocar y leer un error de registro. Cierre: registrar por capa y detectar un ciclo de vida equivocado. Al cerrar U-N3.1: escribir el `Program.cs` del alta del tramo | Núcleo: U-N1.1. Cierre: U-N1.3. EJ-N1.20: U-N2.7 y U-N3.1 | esencial (`REV:L31`) | DoD 4, «el sistema levanta desde cero» (`PA:L239`). Identificación: dada una línea, decir su mitad y qué pasa si se mueve | EJ-N1.2 (E\*), EJ-N1.3 (E), EJ-N1.7 (E\*); EJ-N1.20 a 1.22 (AC) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N1.10.1 El host y `WebApplication.CreateBuilder` | «A host is an object that encapsulates an application's resources»; `WebApplicationBuilder` y `WebApplication` «provide a streamlined way to configure and run web applications without a Startup class» (`MS-HOST`); `Program.cs:L7` de EJ-N1.3 · no es el servidor web: el host lo arranca como «one of the IHostedService implementations» (`MS-HOST`) | ¿Quién arma la configuración, los servicios y el servidor antes del primer pedido? | esencial |
| T-N1.10.2 Las dos mitades de `Program.cs` | Antes de `Build()`, servicios (`Program.cs:L9-L18`); después, el pipeline (`L24-L31`). «The order that middleware appears in the app's Program file defines the order in which middleware are invoked on a request», y ese orden «can be critical for security, performance, and functionality» (`MS-MW`) · no es un guion que corre en cada pedido: todas sus líneas corren una vez, al arrancar, y lo que recorre cada pedido es el middleware que la segunda mitad registra | ¿Qué líneas preparan los servicios, cuáles arman la cadena que va a recorrer cada pedido, y por qué el orden importa en la segunda? | esencial |
| T-N1.10.3 Registrar | En el núcleo, tipos concretos: por tipo (`services.AddTransient<AltaDeProducto>()`, `LAB/Conceptos-DI/Paso2/Program.cs:L5`, de EJ-N1.2; en la guía, adaptado al tramo) y por instancia (`AddSingleton(new Service1())`, `MS-DI`). `TryAdd{LIFETIME}` registra «only if there isn't already an implementation registered» (`MS-REG`). Los `Add…` del framework siguen «a single Add{GROUP NAME} extension method» (`MS-DI`). Servicios con clave: «registers and retrieves services using keys» (`MS-DI`) · no es crear el objeto: lo crea y lo libera el contenedor (`MS-DI`) | ¿Qué le digo al contenedor para que entregue un objeto que yo nunca construyo? | esencial; con clave, opcional |
| T-N1.10.4 Registrar por interfaz y organizar por capa (cierre) | Por interfaz, `AddScoped<IMyDependency, MyDependency>()`, y por fábrica, `AddSingleton<IService3>(sp => new Service3(key))` (`MS-DI`). Cada proyecto expone su `Add…`: `AddInfrastructure` (`LAB/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs:L11-L15`), `AddApplication` (EJ-N1.7) · no es esconder `Infrastructure`: `Program.cs` sigue siendo el único que lo nombra (T-N1.3.2) | ¿Dónde vive el registro de lo que aporta cada proyecto, para que `Program.cs` no sepa sus detalles? | esencial |
| T-N1.10.5 Resolver | Por constructor; en Razor, con `@inject` o `[Inject]` (`MS-DI`); en un endpoint, por parámetro. En segundo plano: «inject IServiceScopeFactory, create a scope, then resolve dependencies from the scope» (`MS-DIN`). Antipatrón: «Avoid using the service locator pattern. For example, don't invoke GetService to obtain a service instance when you can use DI instead» (`MS-DIG`). En la acción de un controlador, «Action injection with `FromServices`»: `About([FromServices] IDateTime dateTime)` (`MS-FS`) · no es salir a buscar la dependencia | ¿Cómo recibe una clase lo que necesita sin ir a buscarlo? | esencial |
| T-N1.10.6 Configuración y opciones | `appsettings.json` y `appsettings.{Environment}.json` (`MS-HOST`); `builder.Services.Configure<T>(…)` (`MS-DI`). Opciones tipadas y secretos: U-N3.5 (T-N3.5.2, T-N3.5.3) · no es el lugar de los secretos | ¿De dónde saca el arranque los valores que cambian entre mi máquina y el servidor? | esencial |
| T-N1.10.7 Diagnóstico (cierre) | En desarrollo, el proveedor verifica que «Scoped services aren't resolved from the root service provider» y que «Scoped services aren't injected into singletons» (`MS-DIN`). La página lo dice para `CreateApplicationBuilder`; `CreateDefaultBuilder` «Enables scope validation and dependency validation when the environment is Development», y la segunda enlaza a `ValidateOnBuild` (`MS-HOST`). Para `WebApplication.CreateBuilder`, SIN VERIFICAR (lo mide EJ-N1.22). Este tema detecta el error y remite su causa, la dependencia cautiva, a T-N1.3.3 · no es un error de compilación | ¿Cómo me entero antes de producción de que algo quedó con un ciclo de vida que no le corresponde? | esencial |
| T-N1.10.8 Para quien viene de otros entornos | «ASP.NET Core provides a built-in service container, IServiceProvider» (`MS-DI`). Tabla de equivalencias con dos o tres entornos de origen: A CONSTRUIR, con la fuente oficial de cada uno; cuáles, P-ENM-D.2 (§9) · no es «lo mismo con otro nombre» | ¿Qué pieza de mi entorno anterior hace lo que hace `Program.cs`, y qué no tiene equivalente? | esencial |

**Metodología.** Con B, de la tarea «el sistema levanta» al `Program.cs` comentado; con C, la constitución fija qué registra cada capa; se verifica igual, con EJ-N1.22. **Guías:** ¿qué línea moverías sin cambiar nada, y cuál no?; ¿qué pasa si dos `Add…` registran la misma interfaz?; cierre: ¿cuándo no hace falta un `Add…` por proyecto? (T-N1.7.1).

**Ejemplos.**
- **EJ-N1.2**, E\* (`ART:L1192`, `LAB/Conceptos-DI/`): `Paso1/Program.cs:L1` compone a mano («composition root: el único que conoce las dos piezas»), y `Paso2/Program.cs:L3-L5` usa `ServiceCollection`. **EJ-N1.3**, E (`ART:L1192`), registra por capa (`DependencyInjection.cs:L11-L15`), con la salvedad de `EnsureDatabaseCreated` (`Program.cs:L22`), que contradice T-N2.3.3. **EJ-N1.7**, E\*.
- **EJ-N1.20, AC**, `EJ-N1.20-Program-Comentado/`: el `Program.cs` del alta comentado línea por línea; E1; la API levanta y responde el alta (`SALIDA.md`). Se hace al cerrar U-N3.1.
- **EJ-N1.21, AC**, `EJ-N1.21-Arranque-Tres-Versiones/`: lo que falta a EJ-N1.2 y EJ-N1.3 es el mismo caso. Arma el arranque del tramo (1) a mano y sin contenedor (`ARQ:L408`), (2) con registros sueltos y (3) por capa, con la misma salida. `REV:L31` decide «el mismo arranque en tres versiones»; cuáles son, lo fija esta comisión siguiendo EJ-N1.2 y EJ-N1.3.
- **EJ-N1.22, AC**, `EJ-N1.22-Errores-De-Arranque/`: servicio sin registrar, Scoped dentro de Singleton y autorización antes de autenticación, con su salida (texto SIN VERIFICAR hasta capturarlo).

#### D2. T-N1.3.2 remite (`ART:L612`)

Suma: «El cómo de .NET es de U-N1.10; acá queda el porqué». En U-N1.3 (`ART:L593`), el objetivo «registro con su ciclo de vida» pasa a «elige el ciclo de vida (el cómo del registro, en T-N1.10.3)»; el resto de la ficha no cambia, y T-N1.3.3 sigue dueña de la dependencia cautiva.

#### D3. Orden (`ART:L416`, fila T3)

**Hoy:** «… → U-N1.1 → U-N1.2 → U-N1.3 → U-N1.4 …». **Para integrar:** «… → U-N1.1 → U-N1.10 (núcleo) → U-N1.2 → U-N1.3 → T-N1.10.4 y T-N1.10.7 → U-N1.4 …». EJ-N1.20 va en T6–T7 (D15). Si cabe en las 32 h de T3 queda SIN VERIFICAR, como P-ENM-A.4 (lo mide PP-1).

#### D4. La guía 1 y sus dueños (`ART:L335`; dueños de §4.1.1)

«31 (N1 10, N2 6, N3 7, N4 8)» pasa a «35 (N1 11, N2 9, N3 7, N4 8), más lo de ENM-E»; los dueños suman las filas de `PLAN:L223-L225`.

### 3.2 N2: EF Core, prácticas, herencia, contraste y anexo (AJ-1, AJ-3)

#### D5. Tres secciones (`ART:L642`, línea «Orden»)

**Hoy:** «Orden: U-N2.1 → U-N2.2 → U-N2.3 → {U-N2.4 → U-N2.5; U-N2.6}». **Para integrar:** «**Tres secciones** (`REV:L22`), sin id, como en el diagrama. La apertura de U-N2.7 (T-N2.7.1 y T-N2.7.2) va dentro de U-N2.1, antes de T-N2.1.3; su cierre, después de U-N2.2. Cierra el capítulo `Anexo-Mapeos-EF-Core.md` (`PLAN:L299`). Las pruebas contra PostGIS son de U-N5.4 (`ART:L777`)».

```mermaid
flowchart LR
  subgraph S1[1 · EF Core]
    U21a[U-N2.1: T-N2.1.4, .1, .2] --> A27[U-N2.7 apertura: T-N2.7.1, .2] --> U21b[U-N2.1: T-N2.1.3, .5] --> U22[U-N2.2] --> U27[U-N2.7 cierre]
  end
  subgraph S2[2 · Herramientas y prácticas]
    U23[U-N2.3] --> U28[U-N2.8] --> U24[U-N2.4] --> U25[U-N2.5]
    U28 --> U26[U-N2.6]
  end
  U27 --> U23
  U27 --> U29[3 · Contraste: U-N2.9]
  U110[U-N1.10] --> A27
  U27 -.filas.-> AX[Anexo de mapeos]
```

#### D6. Unidad nueva U-N2.7 (su ficha, después de U-N2.6, `ART:L651`)

**Hoy:** U-N2.1 (`ART:L656-L659`) no trata `DbContext`, seguimiento, relaciones ni herencia, y ya usa la unidad de trabajo y la consulta sin seguimiento (T-N2.1.3, T-N2.1.5). **Se adapta** `REV:L37` (§4, 1). **Se parte, como U-N1.10:** la apertura (T-N2.7.1 y T-N2.7.2) va dentro de U-N2.1, antes de T-N2.1.3, así el novel sabe qué es el contexto y qué es seguir antes de confirmar o de consultar sin seguimiento; el cierre (T-N2.7.3 a .5), después de U-N2.2.

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N2.7 EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta | A · E1, E2 · C1, C4 | Seguir el estado de un bacheo y de su tramo durante alta, edición y baja; mapear la relación tramo–bacheos; decidir si el patrón común se guarda como jerarquía; leer el SQL de cada paso | Apertura: U-N1.10 (núcleo), T-N2.1.1. Cierre: U-N2.1, U-N2.2 | esencial: realiza U-N2.1 y el patrón común («Seis tipos de elemento sobre un patrón común», `PC:L187`; `PC:L178`); TPT y TPC, opcional | DoD 3 (`PA:L239`). Identificación: dado un estado, decir qué SQL sale | EJ-N2.3 (E); EJ-N2.14, 2.15 (AC) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N2.7.1 El `DbContext` y su vida | «DbContext is designed to represent a short-lived unit-of-work» (`MS-CT`); `AddDbContext` en `DependencyInjection.cs:L13` de EJ-N1.3 · no es una conexión abierta ni un objeto para toda la aplicación: dentro de un Singleton es la dependencia cautiva (T-N1.3.3) | ¿Cuánto vive el objeto que sabe qué cambié, y por qué no uno solo para toda la aplicación? | esencial |
| T-N2.7.2 Seguimiento de cambios | Seguir es registrar qué entidades entregó el contexto y qué les pasó: «Each DbContext instance tracks changes made to entities. These tracked entities in turn drive the changes to the database when SaveChanges is called». Cinco estados: Detached, Added, Unchanged, Modified y Deleted; «EF Core tracks changes at the property level» (`MS-CT`) · no es la confirmación (T-N2.1.3) ni la consulta sin seguimiento (T-N2.1.5), que vienen después y se apoyan en él | ¿Cómo sabe EF qué `UPDATE` escribir si sólo cambié una propiedad del tramo? | esencial |
| T-N2.7.3 Relaciones | «EF Core relationship mapping is all about mapping the primary key/foreign key representation used in a relational database to the references between objects»; uno a muchos, uno a uno y muchos a muchos; navegaciones (`MS-REL`). Los elementos «cuelgan del tramo» (`PA:L260`) · no es una regla del dominio (T-N1.4.1) | ¿Cómo sabe un bacheo de qué tramo es, en la base y en el objeto? | esencial |
| T-N2.7.4 Herencia: TPH, TPT y TPC (AJ-3) | D7 | ¿Cómo guardo seis tipos de elemento que comparten un patrón común? | esencial, la decisión de cómo se guarda el patrón común, que fija el ADR de T3; TPT y TPC en detalle, opcional |
| T-N2.7.5 Consulta con relaciones y proyección | Traer el tramo con sus bacheos, o proyectar: un `Select` que arma el DTO «evita materializar la entidad» e «imposibilita el error de devolver la entidad» (`SER:L200`). Traer con `Include`: `context.Blogs.Include(e => e.Posts)` (`MS-CT`) · no es la consulta de sólo lectura (T-N2.1.5, dueña de `AsNoTracking`) | ¿Cómo traigo un tramo con sus bacheos sin traer la base entera ni pasar la entidad a la pantalla? | esencial (consulta de zonas y rutas, `PC:L178`) |

**Ejemplos.** **EJ-N2.3**, existente, `LAB/Variantes/Pedidos/` (con `Application/Common/IUnitOfWork.cs`). **EJ-N2.14, AC**, `EJ-N2.14-Seguimiento-Y-Relaciones/`: alta, edición y baja de un bacheo sobre un tramo, con el estado de cada entidad y el SQL de cada `SaveChangesAsync`; E2, contra la base del Compose. **EJ-N2.15, AC**: el anexo compilado (D11).

**Metodología.** Con B, el novel anota el estado de cada entidad antes de cada `SaveChangesAsync` y lo compara con el SQL de EJ-N2.14; con C, la tarea pide esa tabla como evidencia. **Guías:** ¿qué estado tiene el tramo si sólo cambié uno de sus bacheos?; ¿qué SQL sale si cambio dos veces la misma propiedad antes de guardar?; las de herencia, en D7.

#### D7. T-N2.7.4: las tres estrategias, de `MS-INH`

- **TPH** (por omisión): «TPH uses a single table […] and a discriminator column is used to identify which type each row represents». `HasDiscriminator`.
- **TPT:** las tablas derivadas «also store a foreign key that joins the derived table with the base table»; `UseTptMappingStrategy()`; «In many cases, TPT shows inferior performance when compared to TPH».
- **TPC:** «Each table contains columns for all properties on the corresponding entity type»; `UseTpcMappingStrategy()`. Una clave foránea hacia la jerarquía no se puede declarar, y eso no es problema si «all the data is inserted by EF Core».
- **La guía, tal cual:** «TPH is usually fine for most applications, and is a good default for a wide range of scenarios»; «TPC is also a good mapping strategy to use when your code will mostly query for entities of a single leaf type and your benchmarks show an improvement compared with TPH»; «Use TPT only if constrained to do so by external factors».
- **La restricción de la versión.** `MS-CPLX` dice: «Starting with EF Core 11, complex types and JSON columns can be used on entity types that use TPT (table-per-type) or TPC (table-per-concrete-type)». La casa está en la 10.0.12 (D16): con TPT o TPC, la progresiva del patrón común (`PA:L260`) va como columnas propias, o se elige TPH.

**La pregunta del caso.** QGIS escribe directo en la base (T-N1.4.3) y abre las tablas como capas (`PC:L233`): la condición con que se acepta TPC no se cumple. Que eso descarte TPC, o que una capa por tipo pida TPT, es [C]: funda la pregunta guía, y lo decide el ADR. **Qué no es:** no es el patrón común, que el Plan pide (`PA:L260`) sin decir que sea herencia: si se guarda como jerarquía lo decide el novel con esta pregunta, y no se da por hecho. **Guías:** ¿quién más escribe en esas tablas?; ¿qué consulta es la más frecuente?; cierre: ¿cuándo no conviene la herencia?

#### D8. Unidad nueva U-N2.8: herramientas (después de U-N2.7)

U-N2.3 sigue dueña de las migraciones (`ART:L648`).

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N2.8 Herramientas de EF Core: la CLI `dotnet ef`, el *scaffold* y el registro del SQL | A · E1, E4 · C1, C3 | Instalar la CLI con versión fija, generar una migración desde el proyecto correcto, reconstruir el modelo de una base existente y leer el SQL que manda EF | U-N2.3; U-N2.7 | T-N2.8.1 esencial (sin la CLI no hay migración, y U-N2.3 es esencial); T-N2.8.2 y .3, opcional | DoD 4 (`PA:L239`) | EJ-N2.16 (AC) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N2.8.1 La CLI `dotnet ef` | Las herramientas «perform design-time development tasks. For example, they create migrations, apply migrations, and generate code for a model based on an existing database»; se instalan como herramienta global o local; el proyecto necesita `Microsoft.EntityFrameworkCore.Design`; el proyecto de inicio «is the one that the tools build and run» (`MS-CLI`). Instalarla local, con su versión en el repositorio, es criterio de esta comisión (`ART:L208`) · no es lo que aplica en producción: «generate a migration bundle; use a reviewed SQL script when SQL approval or modification is required» (`MS-MIG`; T-N2.3.2) | ¿Qué programa genera la migración, y con qué proyecto arranca para leer el modelo? | esencial |
| T-N2.8.2 El *scaffold* | «Reverse engineering is the process of scaffolding entity type classes and a DbContext class based on a database schema»; regenerar «will overwrite any previously scaffolded code», y por eso se extiende con clases parciales (`MS-SCAF`) · no es el camino del proyecto: el esquema lo manda la migración. Sirve para leer una base que otro cambió, como QGIS | ¿Cómo sé qué tiene una base que no creé yo? | opcional |
| T-N2.8.3 El registro del SQL | `LogTo` al configurar el contexto; en producción, `Microsoft.Extensions.Logging` (`MS-LOG`). «By default, EF Core will not include the values of any data in exception messages. This is because such data may be confidential» (`MS-LOG`): `EnableSensitiveDataLogging`, sólo en desarrollo · no es la auditoría de fecha y autor (U-N2.5) | ¿Qué SQL mandó EF cuando guardé el bacheo? | opcional |

**EJ-N2.16, AC**, `EJ-N2.16-CLI-Scaffold-Y-Registro/`: CLI local con versión fija, una migración, el *scaffold* de la base de EJ-N2.15 comparado con su modelo, y el SQL del alta. E4.

**Metodología.** Con B, el novel instala la CLI desde el manifiesto del repositorio y genera la migración; con C, la tarea verifica la versión del manifiesto. **Guías:** ¿qué pasa si corro `dotnet ef` con otro proyecto de inicio?; ¿qué pierdo si edito una clase del *scaffold* y lo regenero?

#### D9. Unidad nueva U-N2.9: el contraste (al final del capítulo)

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N2.9 Contraste: un DAO tradicional que propaga la transacción, frente a la unidad de trabajo de EF Core | A con B · E2 · C1 | Escribir la misma alta de dos tablas con un DAO sobre Npgsql que recibe la transacción y con EF Core, provocar un fallo en la segunda escritura y explicar qué queda en la base | U-N2.7; T-N2.1.3; U-N1.5 | opcional: el Plan no lo necesita (N10 §5.4), como las transacciones explícitas de T-N2.1.3 (`ART:L658`) | DoD 3. Identificación: dada una firma con la transacción como parámetro, decir quién la abre y quién la confirma | EJ-N2.17 (AC) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N2.9.1 El DAO tradicional | Una clase por tabla, con el SQL escrito a mano sobre Npgsql. Su vecino, el micro-ORM, «recibe el SQL escrito a mano, ejecuta y materializa los objetos del resultado; no arma la consulta, no sigue nada y no confirma nada» (`ARQ:L1613`) · no es el repositorio de Clean (T-N1.5.2), aunque puede implementarlo | ¿Qué escribo yo cuando no hay un ORM que arme el SQL ni siga los cambios? | opcional |
| T-N2.9.2 La transacción propagada | Propagar es pasarle a cada método que escribe la misma conexión y la misma transacción. La abre el servicio, que así compone varias tablas; su tensión, que la fuente deja abierta: para abrirla necesita la conexión, que es de Infrastructure (`KB-CADM:L149-L164`, trasladado sin nombrarlo). En EF, «all changes in a single call to SaveChanges are applied in a transaction»; la explícita es de T-N2.1.3; y compartirla con ADO.NET pide que los contextos «share both a DbConnection and a DbTransaction» (`MS-TX`) · no es la unidad de trabajo, que junta los cambios y confirma una vez | Si guardo el bacheo y falla el cambio de estado del tramo, ¿qué queda en la base, y quién lo decidió? | opcional |
| T-N2.9.3 Tres lugares para la atomicidad | Tabla de tres filas: (1) la unidad de trabajo de EF; (2) el DAO con la transacción propagada; (3) el acto en la base: un procedimiento que valida, bloquea la fila, escribe y asienta en su propia transacción, con «0 transacciones en .NET» (`KB-DTN:L187`; «Atomicidad donde están los datos», `KB-DT:L255`). La fuente de la tercera es SQL Server: su forma en PostgreSQL es ILUSTRATIVA y SIN VERIFICAR · no es una recomendación: la guía enseña EF Core (decisión 4, `PLAN:L71`) | ¿Dónde vive la garantía de que el alta queda entera o no queda: en el contexto, en el servicio o en la base? | opcional |

**EJ-N2.17, AC**, `EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/`: alta de un bacheo y cambio de estado de su tramo, con fallo en la segunda escritura: DAO sin transacción (a medias), DAO con la transacción propagada y EF Core con un `SaveChangesAsync` (los dos revierten). Captura la base tras cada una. E2.

**Metodología.** Con B, el novel escribe el DAO y provoca el fallo; con C, la tarea pide la captura de la base tras cada variante. **Guías:** ¿quién confirma si el servicio olvida pasar la transacción?; ¿qué cambia en la firma de cada método cuando la transacción se propaga?

#### D10. Remisiones en N2

T-N2.1.3 (`ART:L658`) suma «el contraste es de U-N2.9»; T-N2.1.4 (`L655`) cambia «índices en EF Core 10: SIN VERIFICAR» por «`HasIndex(…).IsUnique()` (`MS-IDX`), confirmado por EJ-N2.15»; T-N2.2.1 (`L660`) suma la versión (D16); la metodología (`L675`) suma «el novel lee el SQL generado (T-N2.8.3) antes de aprobar la migración».

#### D11. El anexo `Anexo-Mapeos-EF-Core.md` (`PLAN:L299`)

**Para integrar** en `ART` §5.1.3: «Una fila por caso. El anexo no enseña: remite al dueño. Cada fila está compilada en EJ-N2.15, y una fila sin compilar no se publica. Los nombres son ILUSTRATIVOS». Fuentes por fila: `MS-REL` (las tres relaciones), `MS-CPLX`, `MS-INH`, `MS-KEYS`, `MS-IDX`, `MS-CONV`, `NPG-NTS`, `MS-QF` y `SER:L200`.

| Caso | En el caso vial | Configuración | Qué queda en la base | Dueño |
| --- | --- | --- | --- | --- |
| Uno a muchos | Tramo y sus bacheos | `HasMany(t => t.Bacheos).WithOne(b => b.Tramo)` | Clave foránea en el bacheo | T-N2.7.3 |
| Uno a uno | Tramo y su ficha de superficie | `HasOne(…).WithOne(…).HasForeignKey<FichaDeTramo>(f => f.TramoId)` | Clave foránea en la ficha; si lleva índice único: SIN VERIFICAR | T-N2.7.3 |
| Muchos a muchos | Tramos y campañas | `HasMany(t => t.Campanias).WithMany(c => c.Tramos)` | Tabla de unión, que EF puede ocultar («hide the join entity type») | T-N2.7.3 |
| Objeto de valor | Progresiva de inicio y fin | `ComplexProperty(t => t.Progresiva)`: «the natural way to model value objects» | Columnas en la tabla del dueño (nombres: SIN VERIFICAR) | T-N2.1.1 |
| Herencia TPH | Elementos en una tabla | Por omisión; `HasDiscriminator` | Una tabla con discriminador | T-N2.7.4 |
| Herencia TPT | Una tabla por tipo | `UseTptMappingStrategy()`; en la 10, sin `ComplexProperty` (la progresiva, en columnas propias) | Base y derivadas con clave foránea a la base | T-N2.7.4 |
| Herencia TPC | Una tabla por tipo concreto | `UseTpcMappingStrategy()`; en la 10, sin `ComplexProperty` (ídem) | Sin clave foránea posible hacia la jerarquía | T-N2.7.4 |
| Clave compuesta | Valor de catálogo por catálogo y código | `HasKey(v => new { v.Catalogo, v.Codigo })` | Clave primaria de dos columnas | T-N2.1.4 |
| Índice único | Código del tramo | `HasIndex(t => t.Codigo).IsUnique()` | Índice único | T-N2.1.4 |
| Conversión | Estado del bacheo como texto | `HasConversion(…)` | Columna de texto | T-N2.4.2 |
| Geometría | Línea del tramo | `UseNpgsql(…, o => o.UseNetTopologySuite())` y `HasColumnType(…)`; SRID ILUSTRATIVO (P-11) | Columna `geometry`, que sin tipo declarado «accepts any geometry type» | T-N2.2.3 |
| Filtro global | Baja lógica | `HasQueryFilter(b => !b.DadoDeBaja)` | Nada: filtra las consultas de EF, y QGIS queda fuera | T-N2.5.2 |
| Proyección a DTO | Tramo que devuelve la API | `Select(t => new TramoResponse(…))` | Nada: no es un mapeo de EF | T-N3.1.5 |

La última fila se suma a `PLAN:L299` por `REV:L30`. **EJ-N2.15, AC**, `EJ-N2.15-Anexo-Mapeos/`: un modelo por fila con su migración contra PostgreSQL (SQL en `SALIDA.md`); las filas de herencia usan una jerarquía con el patrón común, con la progresiva como columnas propias en TPT y TPC (D7), y compararlas es la actividad de T-N2.7.4. E2.

### 3.3 N3: controladores, Minimal APIs y DTO (AJ-8)

#### D12. T-N3.1.2 pasa a controladores (`ART:L696`)

**Hoy:** «Microsoft recomienda Minimal APIs para proyectos nuevos». **Decide quien pidió** (`REV:L30`; `PLAN:L545`). **Fila para integrar:** «T-N3.1.2 Endpoint con controladores | Una clase que deriva de `ControllerBase` (`MS-APIS`), con `AddControllers()` y `MapControllers()` (`Program.cs:L9`, `L31` de EJ-N1.3). Es la forma de esta guía (§9.12); Microsoft la admite «for: Large applications with complex business logic; Teams familiar with the MVC pattern» (`MS-APIS`), y la usan EJ-N3.1 y EJ-N3.2 · no es una decisión de capas: traduce y llama al caso de uso (U-N3.1); lo que Microsoft recomienda es T-N3.1.4 | ¿Cómo usa otro programa un caso de uso sin pasar por la pantalla? | esencial».

**Efecto.** Los A CONSTRUIR de N3 que exponen un endpoint del caso usan controladores; los existentes no cambian; K-N3.a (N3:L339) se cierra por §9.12. En U-N3.1 (`ART:L685`), el objetivo dice «como endpoint de un controlador», y suma EJ-N3.16.

#### D13. Tema nuevo T-N3.1.4 (en U-N3.1, después de T-N3.1.3)

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N3.1.4 Minimal APIs: lo que Microsoft recomienda para proyectos nuevos | **Tal cual** (`MS-APIS`): «For new projects, we recommend using Minimal APIs as they provide a simplified, high-performance approach for building APIs with minimal code and configuration»; «Consider controller-based APIs if you need: Model binding extensibility (IModelBinderProvider, IModelBinder); Advanced validation features (IModelValidator); Application parts or the application model; OData support»; «Most of these features can be implemented in Minimal APIs with custom solutions, but controllers provide them out of the box». El mismo endpoint en las dos formas: `TMIN:L216` (texto existente); la forma mínima en código: `AuthEndpoints.cs:L14-L17` de EJ-N3.7 (N3:L90) · no es «la forma vieja» ni un error: es otra, y la guía dice por qué elige la suya | ¿Qué recomienda Microsoft para una API nueva, y por qué esta guía elige otra forma? | opcional: alcanza con reconocerla para leer EJ-N3.7 |

**Metodología:** leer `TMIN:L216` y anotar qué cambia entre las dos formas. **Cierre:** ¿cuándo elegirías Minimal APIs aquí?

#### D14. Tema nuevo T-N3.1.5; T-N3.1.3 se acota (`ART:L697`)

T-N3.1.3 conserva su id y su pregunta, y pasa a «Validación, códigos y ProblemDetails», con «el contrato de entrada y salida es de T-N3.1.5». **Se adopta** `REV:L30` (b):

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N3.1.5 DTO y su mapeo | **Dónde vive cada modelo:** Request y Response en la WebAPI y `Contracts`; el de lectura en Application; la Entity en Domain; el de pantalla en el cliente (tabla de T-N1.9.3). El Request es «el único de los dos que es un DTO en el sentido de Fowler» (`ARQ:L1155`); `ARQ` llama `Dto` al modelo de lectura «en ese sentido amplio» (`ARQ:L1036`). **Tres formas** (`SER:L192-L202`): a mano, con `From` (`ARQ:L1256`); con un generador, donde «un campo no mapeado es un error de compilación» (`SER:L198`); y proyectando (T-N2.7.5). Se recomiendan la primera y la tercera (`SER:L202`); AutoMapper, sólo por su licencia (T-N1.7.3). **Errores típicos:** devolver la entidad: «cualquier campo nuevo de la tabla (un costo interno) llega al cliente sin que nadie lo decida» (`ARQ:L2175`; P3); pedir en la entrada lo que el usuario no decide (`ARQ:L2157`); un mapeador que «publica lo que la entidad tenga» (`SER:L202`); una regla en el mapeo · no es el modelo de persistencia (T-N2.1.1) ni el Command (T-N1.5.1) | ¿Qué campos publica la API del tramo, y quién decidió cada uno? | esencial: la API expone el caso de uso (`PA:L239`, punto 3) y P3 es esencial en U-N1.9 |

**EJ-N3.16, AC**, `EJ-N3.16-DTO-Y-Mapeo/`: `TramosController` con Request y Response, mapeo a mano y proyección, y una prueba que falla si un campo nuevo de la entidad llega a la respuesta (en rojo con la entidad, en verde con el DTO); el generador, variante opcional. E1. Metodología de N3 (`ART:L716`): «el novel anota qué historia pide cada campo del Response»; con B, desde la historia, y con C, la prueba de EJ-N3.16 es la compuerta. **Guías de T-N3.1.5:** ¿qué llega al cliente si agrego una columna a la tabla?; ¿qué campo del Request decide el usuario y cuál pone el sistema?

### 3.4 Cuentas y versiones

#### D15. Cuentas, ruta y catálogo

- **Cuentas** (`ART:L305`): +4 unidades y 21 temas (N1 8, N2 11, N3 2); en el diagrama de §4.1, N1 «11 u.» y N2 «9 u.».
- **Ruta de la PPS** (`ART:L419`, T6–T7): «U-N2.2 → U-N2.3 → U-N2.4» pasa a «U-N2.2 → cierre de U-N2.7 (sin TPT ni TPC) → U-N2.3 con T-N2.8.1 → U-N2.4»; la apertura de U-N2.7 va con U-N2.1, antes de T-N2.1.3 (D5); «U-N3.1 sobre el tramo» suma T-N3.1.5 y, al cerrarla, EJ-N1.20. U-N2.9, opcional, no entra.
- **Catálogo** (`ART:L1186`, `L1204`): +8 A CONSTRUIR; 168 → 176 ejemplos, y 80 → 88 A CONSTRUIR.

#### D16. Versiones (`ART:L208`; carta, regla 2)

**Hoy:** «EF Core 10: SIN VERIFICAR»; Npgsql, sin versión (`ART:L834`). Medido en `NUGET`, 2026-12-08 [E1]:

| Paquete | De la casa | Vigente | Se fija |
| --- | --- | --- | --- |
| `Microsoft.EntityFrameworkCore` (y `.Design`) | 10.0.12, como dependencia: la casa referencia el proveedor `Microsoft.EntityFrameworkCore.Sqlite` 10.0.12 (`LAB/MyProject/…/MyProject.Infrastructure.csproj:L9`), que trae EF Core de forma transitiva; `.Design` no está referenciado | 10.0.16 (2026-12-08); la 11.0.1 pide `net11.0` | 10.0.12 |
| `Npgsql.EntityFrameworkCore.PostgreSQL` (y `.NetTopologySuite`) | — | 10.0.4 (2026-11-20) pide EF Core «[10.0.15, 11.0.0)»; la 10.0.3, «[10.0.4, 11.0.0)» | 10.0.3. **Excepción declarada** a `ART:L208` («sin versión de la casa, se fija la vigente»): la vigente obliga a subir EF Core a 10.0.15 o más, y la casa no sube sin una corrida |
| `dotnet-ef` | — | 10.0.16 | 10.0.12, igual que EF Core, herramienta local |
| `Riok.Mapperly` | — | 4.3.1, Apache-2.0 (2025-12-22) | 4.3.1, opcional |

**P-ENM-D.1, al piloto:** ¿EF Core 10.0.16 con Npgsql 10.0.4, o la casa en 10.0.12 con Npgsql 10.0.3? Se corre EJ-N2.15 con las dos combinaciones en `Directory.Packages.props`, como P-ENM-A.3.

## 4. Propuestas evaluadas

| # | Propuesta | Decisión | Motivo y ancla |
| --- | --- | --- | --- |
| 1 | Ampliar U-N2.1 conservando sus ids (`REV:L37`) | **Adaptada** | Los ids se conservan y lo nuevo va a U-N2.7: con diez temas U-N2.1 pierde su objetivo (N10 §5.1). La sección EF Core reúne las dos (desacuerdo 1) |
| 2 | La tercera vía: el acto transaccional en el SP (`REV:L39`; `KB-DTN:L187`) | **Adaptada** | Fila 3 de T-N2.9.3, opcional, sin ejemplo ni nombre de la fuente. No es tema propio: la fuente es SQL Server, el Plan fija PostgreSQL (`PC:L233`) y la decisión 4 es EF Core (`PLAN:L71`). Se conserva porque responde la tensión que `KB-CADM:L149-L164` deja abierta |
| 3 | Las pruebas contra PostGIS (`REV:L38`) | **Rechazada en N2** | Su dueña es U-N5.4 (`ART:L777`; T-N5.4.3, `L794`); dos dueños serían un P1 (`PLAN` §4.2). N2 remite en una línea (D5) |
| 4 | El registro del SQL (`REV:L38`) | **Adoptada** | T-N2.8.3, opcional; sirve a leer lo generado antes de aprobar (`ART:L675`) |
| 5 | Anexo en la carpeta de la guía 1 (`REV:L40`) | **Adoptada, con una fila más** | La proyección a DTO (`REV:L30`) |

## 5. Lo que no cambia y por qué

- **U-N2.1 y U-N2.3 conservan su ficha, y U-N1.3 también, salvo el objetivo** (`ART:L646`, `L648`, `L593`; D2): lo nuevo se apoya en ellas, y U-N1.3 se queda con el porqué (`REV:L31`). U-N2.1 aloja la apertura de U-N2.7 sin cambiar sus temas.
- **La decisión 4 y P-6 siguen** (`PLAN:L71`; `ART:L635-L642`): EF Core es la realización y los esqueletos SQL, contraste.
- **T-N3.3.2 y K-N1.a no cambian:** AJ-8 decide la forma del endpoint, no el esquema de identidad.
- **Los ejemplos existentes no se reescriben:** se citan con ruta y revisión (`PLAN` §5.5).

## 6. Efecto sobre los documentos de detalle y sobre el Plan

- **Documentos de detalle** (`CT/ARTIFACTs/Temas/`, congelados, `ART:L542`). Su lista de secciones desactualizadas suma: **01**, §3, §4 y §7 (U-N1.10); **02**, §3, §4 y §7 (U-N2.7 a U-N2.9 y el anexo); **03**, §4 (T-N3.1.2, T-N3.1.4 y T-N3.1.5). Los aplica la mesa de la etapa 0.
- **`PLAN`.** §2 bis, §4.1 y §4.2 ya lo nombran (`PLAN:L91-L99`, `L195`, `L223-L225`). §5.3 (`L299`) suma la fila de proyección. §7 (`L503`) estima unos 12 ejemplos para seis ajustes: **ENM-D sola suma 8**, y la presidencia lo contrasta con ENM-E y ENM-F. §8 suma el riesgo de D16 (P-ENM-D.1).
- **Ancla de P3.** `ART:L563` cita P3 en `ARQ:L2346`, y la frase sigue ahí [E1: `sed -n 2346p ARQ`, 2026-12-08]: no se cambia. `ARQ:L2175`, la fila ❌ de la misma idea que cita T-N3.1.5, queda como segunda ancla.

## 7. Fuentes

- **Decisión y propuestas:** `REV:L22`, `L24`, `L26`, `L30`, `L31`, `L37-L40`; `PLAN:L71`, `L91-L99`, `L223-L225`, `L299`, `L503`, `L545`.
- **Lo que dice hoy:** `ART` 2.0 (líneas de §3); N10 §4, §5; N3 `L90`, `L339`.
- **Ejemplos y versión de la casa:** `LAB/MyProject/…/Program.cs`, `DependencyInjection.cs` y `MyProject.Infrastructure.csproj`; `LAB/Conceptos-DI/Paso0` a `Paso2`; `LAB/Variantes/Pedidos/` (Lab-Documentos en `19fa5b9`).
- **DTO, mapeo y endpoints:** `ARQ:L408`, `L1036`, `L1155`, `L1256`, `L1613`, `L2157`, `L2175`, `L2525`; `SER:L192-L202`; `TMIN:L216`.
- **Marcas y evaluación:** `PC:L178`, `L187`, `L233`; `PA:L239`, `L260`.
- **Privados, que se trasladan sin nombrarlos:** `KB-CADM:L149-L164`; `KB-DTN:L187`; `KB-DT:L255`.
- **Oficiales:** las `MS-*` y `NPG-NTS` de la cabecera, abiertas el 2026-12-08, las de ASP.NET Core en su vista 10.0; `NUGET`, 2026-12-08, para versiones, fechas, marcos de destino, licencia y dependencias (el `.nuspec` del proveedor SQLite 10.0.12 depende de `Microsoft.EntityFrameworkCore.Sqlite.Core` 10.0.12).

## 8. Lo que revisé y está bien

1. **`PLAN` §4.2 da un solo dueño a cada tema de ENM-D** (`PLAN:L223-L225`); ningún tema nuevo repite uno de U-N2.1, U-N2.3, U-N5.4 o T-N1.3.2 [E2].
2. **La condición de revisión de N3 estaba escrita** (N3:L90): los controladores la ejecutan [E2].
3. **El laboratorio de `ARQ` ya trae `Program.cs` en dos mitades y `AddInfrastructure`** (`Program.cs:L7-L31`; `DependencyInjection.cs:L11-L15`) [E1: `cat -n`, 2026-12-08].

## 9. Preguntas abiertas

- **P-ENM-D.1, al piloto** (D16): EF Core 10.0.16 con Npgsql 10.0.4, o la casa en 10.0.12 con Npgsql 10.0.3.
- **P-ENM-D.2, a quien pidió** (T-N1.10.8): ¿de qué entornos vienen los pasantes? `REV:L31` dice «alguien que viene desde otros entornos» sin nombrarlos, y ni el Plan ni el temario los nombran [E1: `grep -i` de Java, Spring, Node.js, NestJS, Django y Laravel en `PC`, `PA`, `ART` y N1, sin resultados]. **Recomendación:** fijar los dos o tres que quien pidió nombre. Sin respuesta, la mesa de la etapa 0 elige dos que tengan contenedor de inyección con documentación oficial, y cita esa documentación en cada fila.

## 10. Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora ENM-D | Enmienda D1 a D16 |
| 1.1 | 2026-12-08 | aplicador ENM-D | H-ENM-D.1 a H.11 (detalle en `.aplicacion.md`): U-N2.7 y U-N1.10 se parten de nuevo (apertura de U-N2.7 antes de T-N2.1.3; EJ-N1.20 al cerrar U-N3.1); restricción de EF 10 con TPT y TPC; D16 corregida; dueños únicos del ciclo de vida y de la transacción explícita; SIN VERIFICAR resueltos con su cita; guías y metodología en las fichas nuevas; EJ-N1.2 citado; §9 y §10 nuevas |

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
