<a id="u-n1-2"></a>
## U-N1.2 Regla de dependencia y Clean

Marca PPS: esencial<!-- etapa 6: PC:L230 -->; [T-N1.2.3](#t-n1-2-3), opcional

**Qué es.** En [U-N1.1](#u-n1-1) la referencia entre dos proyectos resultó ser una flecha con dirección. El caso de estudio reparte el alta de un tramo en varios proyectos: uno con lo que es verdad del tramo, otro con lo que quiere hacer el usuario de carga, otro que lo guarda en la base y otros que lo publican y lo muestran. Esta unidad responde hacia dónde puede apuntar cada flecha para que la regla del tramo no dependa de la base, y le pone nombre a esa respuesta: la regla de dependencia de la arquitectura Clean. Cómo guarda el dominio un tramo sin nombrar la base es la unidad siguiente, [U-N1.3](#u-n1-3); la prueba que vigila las flechas en cada compilación es de [U-N1.6](#u-n1-6).

**Para quién.** El practicante (perfiles A, B y C) que va a armar el esqueleto del alta del tramo (E1) y del bacheo (E2). Sirve igual con el método tradicional o con SDD (C1), y con el panel o con otro cliente (C2). E1 a E7 son los escenarios del caso; C1 a C5, sus contextos, y N1 a N4, los núcleos de esta guía: los define el [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->, [núcleos](#mr-lectura)<!-- etapa 6 -->); en C1, el método es el tradicional o SDD ([líneas](#mr-lineas)).

**Qué deja.** Dibujar las referencias de la solución del tramo, señalar la que viola la regla y decir de qué fuente sale la regla. Se comprueba con la evaluación de la unidad: dado un diagrama con una flecha hacia afuera, el lector la encuentra y explica qué se pierde. Es la condición del punto 2 de la definición de terminado del Plan de Trabajo, «regla en la capa de aplicación con pruebas unitarias»<!-- etapa 6: PA:L239 -->: sin la regla de dependencia, esa prueba necesita la base.

**Qué hay que saber antes.** [U-N1.1](#u-n1-1) (guía 1, «Solución, proyecto, referencia y paquete»): qué es una referencia de proyecto y qué pasa cuando dos proyectos se referencian entre sí ([T-N1.1.2](#t-n1-1-2)). Ayuda, sin ser condición, haber leído la apertura de [U-N1.9](#u-n1-9), que muestra qué duele cuando la lógica depende de la base.

**Temas.** [T-N1.2.1 Regla de dependencia](#t-n1-2-1) · [T-N1.2.2 El «estándar de Microsoft»](#t-n1-2-2) · [T-N1.2.3 Clean, Hexagonal, Onion](#t-n1-2-3) · [T-N1.2.4 Qué se gana y qué se paga](#t-n1-2-4)

<a id="t-n1-2-1"></a>
### T-N1.2.1 Regla de dependencia

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.11 (AC, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir hacia dónde puede apuntar cada referencia de la solución del tramo, a reconocer la que rompe la regla y a leer lo que dicen el compilador y el build cuando alguien la agrega.

**Qué se necesita.** [T-N1.1.2](#t-n1-1-2) (la referencia y el error `MSB4006`), una terminal, y el SDK que fija `global.json` (10.0.403) o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`.

Una solución de varios proyectos no ordena nada por sí sola: lo que la ordena es hacia dónde apuntan sus referencias. La regla de dependencia dice que apuntan siempre hacia el centro, donde está lo que es verdad del tramo, y nunca hacia afuera, donde están la base, la API y el panel. Así la regla del tramo se escribe una vez y se prueba sin levantar la base. Esta sección muestra la regla en el esqueleto del caso, EJ-N1.11, y las dos fallas que la hacen visible: el dominio que quiere usar algo de afuera y no puede, y la referencia prohibida que deja la solución sin compilar.

#### 2. Definición

**¿Hacia dónde puede apuntar la referencia entre dos proyectos sin que el negocio dependa de la base?**

**Respuesta: sólo hacia adentro, hacia el código que guarda las reglas del caso; nada de adentro puede nombrar algo de afuera.**

Esa es la regla de dependencia. Resuelve que la regla del tramo no cambie ni se rompa cuando cambia la base, la API o la pantalla, y que se pueda probar sin ellas. El Plan de Trabajo la pide en su fila de estructura: «Arquitectura limpia: reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla, compartidas por panel y API»<!-- etapa 6: PC:L230 -->. Robert C. Martin, que le dio el nombre, la formula así: «This rule says that source code dependencies can only point inwards», y «Nothing in an inner circle can know anything at all about something in an outer circle» (Martin, *The Clean Architecture*, 2012). La guía de Microsoft lo dice sobre su diagrama de círculos: «In this diagram, dependencies flow toward the innermost circle» (Microsoft Learn, *Common web application architectures*). En las dos fuentes, «dependencia» quiere decir lo que el código nombra: el tipo que usa y, en .NET, la referencia que lo deja usarlo (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §2.1)<!-- etapa 6: ARQ:L255 -->.

**Qué no es:** una ubicación en disco. Los círculos expresan «**dependencia, no ubicación**: los proyectos son hermanos en disco y en espacios de nombres; la cebolla existe solo en sus referencias» (guía de arquitectura de Lab-Documentos, `ARQ`<!-- etapa 6: ARQ:L260 -->). Una carpeta `Core/` con subcarpetas no hace cumplir nada: lo hacen las referencias entre proyectos, y por qué las carpetas no alcanzan es de [T-N1.6.2](#t-n1-6-2). Tampoco es una pila de capas, una encima de otra: lo que cuenta es hacia dónde apunta cada flecha, porque «no es una regla de orden sino de dirección» (`ARQ`<!-- etapa 6: ARQ:L255 -->). Y no es la inversión de dependencias, el vecino con el que más se confunde: la inversión es cómo se cumple la regla cuando el centro necesita algo de afuera, como guardar un tramo; el centro «declara una interfaz adentro y la implementación vive afuera» (`ARQ`<!-- etapa 6: ARQ:L256 -->), y eso es de [T-N1.3.1](#t-n1-3-1).

Términos de apoyo. Una **capa** es un grupo de código con una sola clase de responsabilidad; en esta guía, cada capa es un proyecto. Las del caso son seis:
- `Domain`: lo que es verdad del tramo, por cualquier vía ([U-N1.4](#u-n1-4));
- `Application`: lo que quiere hacer el usuario, el caso de uso ([U-N1.5](#u-n1-5));
- `Infrastructure`: cómo se guarda (la guía lo construye en N2);
- `WebAPI`: lo que se publica por HTTP (N3);
- `Contracts`: los tipos que la API comparte con sus clientes ([T-N1.6.3](#t-n1-6-3));
- `Panel`: lo que ve la persona (N4).

En el caso, el centro es `Domain`, alrededor va `Application`, y afuera quedan `Infrastructure`, `WebAPI` y `Panel`. Cada flecha de afuera termina en el centro:

```mermaid
flowchart LR
  subgraph nucleo["Centro: lo que es verdad del tramo y sus casos de uso"]
    Application["Tramos.Application"] --> Domain["Tramos.Domain"]
  end
  Infrastructure["Tramos.Infrastructure"] --> Application
  WebAPI["Tramos.WebAPI"] --> Application
  WebAPI -->|arranque| Infrastructure
  WebAPI --> Contracts["Tramos.Contracts"]
  Panel["Tramos.Panel"] --> Contracts
  Domain -.->|prohibida| Infrastructure
```

Las flechas llenas son las referencias de EJ-N1.11, tal como las lista `dotnet list … reference` (`SALIDA.md`, paso 2). La punteada es la que viola la regla: `Domain` nombraría algo de afuera. Dos flechas piden una palabra:
- **`WebAPI → Infrastructure`.** La API está afuera y referencia otro proyecto de afuera para el arranque: ahí se registra qué implementación recibe cada interfaz. Microsoft lo admite con un límite: «the UI layer project may need to reference the Infrastructure project», pero «developers should limit actual references to types in the Infrastructure project to the app's composition root». Por qué ese lugar es uno solo es de [T-N1.3.2](#t-n1-3-2). En EJ-N1.11 todavía no hay nada que registrar: la `WebAPI` usa `Infrastructure` sólo para la demostración de `/capas`, en su `Program.cs` ([T-N1.2.4](#t-n1-2-4)). El primer registro de la cadena aparece en EJ-N2.7, con `builder.Services.AddInfrastructure(…)` en el `Program.cs` de su `WebAPI`.
- **`Panel → Contracts`.** El panel es otra aplicación, que le va a hablar a la API por HTTP desde los ejemplos del panel de esta guía; en EJ-N1.11 es la plantilla vacía de Blazor y todavía no le pide nada (`SALIDA.md`, «Lo que sirve a quien escribe»). No referencia `Application` ni `Infrastructure`, sólo el contrato que comparte con la API ([T-N1.6.3](#t-n1-6-3)). `Contracts` no nombra ninguna capa.

La `WebAPI` llega a `Domain` sin referenciarlo, porque las referencias de proyecto son transitivas: lo alcanza a través de `Application`. No es una violación (la flecha sigue apuntando hacia adentro), y su porqué es de [T-N1.6.1](#t-n1-6-1).

El artefacto que deja esta sección, el mapa de referencias de la solución con su flecha prohibida, es el que usa la pregunta siguiente: si `Domain` no puede nombrar la base, ¿cómo guarda un tramo? ([T-N1.3.1](#t-n1-3-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La regla del código del tramo vive en `Domain`, el alta en `Application`; la base y la API quedan afuera y apuntan hacia ellos | C2: con el panel, la única flecha del cliente va a `Contracts` |
| E2 | El bacheo suma clases en las mismas capas; ninguna flecha nueva sale del centro | Ninguno |
| E3 | No aplica: QGIS escribe en la base sin pasar por el código, y la regla de dependencia no lo alcanza. Qué regla tiene que vivir en la base por eso es de [T-N1.4.3](#t-n1-4-3) | — |
| E4 | Las flechas viajan en los `.csproj`: en otra computadora, `dotnet build` rechaza la referencia prohibida igual que en la propia | Con el SDK de `global.json` ([T-N1.1.1](#t-n1-1-1)) |
| E5 | Fuera del compromiso: un cliente sin conexión respeta la misma regla, con una sola flecha a `Contracts` ([T-N1.6.3](#t-n1-6-3)) | C2: captura MAUI, en la guía 7 |
| E6 | No aplica: la revisión en oficina no agrega proyectos ni flechas | — |
| E7 | Antes de escribir código, la lista de flechas permitidas entra en las tareas por capa | C1, abajo |

En C1, la regla es la misma con los dos métodos. Con el tradicional (B), el equipo la comprueba compilando y corriendo las pruebas de arquitectura. Con SDD (C), la tabla de referencias entra en la especificación como restricción, y se verifica igual<!-- etapa 6: ART §5.1.2, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.11 (AC, con `SALIDA.md`).** Demuestra la regla de dependencia hecha cumplir en el esqueleto del caso: seis proyectos, uno por capa, con las referencias del diagrama de la parte 2, y cuatro proyectos de pruebas. Muestra también que el dominio no puede usar un tipo de `Infrastructure`, y que «arreglarlo» con la referencia prohibida deja la solución sin compilar. Es el primer paso de la cadena de código de la guía: los ejemplos siguientes (EJ-N1.12, EJ-N1.13 y otros) son copias de esta solución que crecen. Precondiciones: el SDK 10.0.403 o Docker con su imagen, y red para el primer `restore` (la descarga de paquetes). No pide base. Resultado esperado: el que muestra la tabla de abajo, sacado de la corrida. Dónde: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/` del repositorio de guías, con `README.md` y `SALIDA.md`, revisión `aa7a889`; corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`.

El ejemplo ya está armado: cómo se crea una solución y se agregan referencias es [T-N1.1.2](#t-n1-1-2), y el árbol completo de carpetas, [T-N1.6.1](#t-n1-6-1). Para correrlo sin instalar el SDK, desde la raíz del repositorio de guías (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.11-Esqueleto \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro del contenedor, o en la carpeta del ejemplo si se tiene el SDK:

```bash
dotnet build EJ-N1.11-Esqueleto.slnx
dotnet list src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference
dotnet list src/EJ-N1.11.Tramos.Application/EJ-N1.11.Tramos.Application.csproj reference
dotnet test EJ-N1.11-Esqueleto.slnx
```

Lo que salió (`SALIDA.md`, pasos 1 a 3): el build da `Build succeeded.` con 0 avisos y 0 errores; `Domain` responde «There are no Project to Project references in project …», y `Application` lista sólo `../EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj`. Las referencias de los seis proyectos:

| Proyecto | Referencia a (salida de `dotnet list … reference`) |
| --- | --- |
| `Tramos.Domain` | ninguno |
| `Tramos.Application` | `Domain` |
| `Tramos.Infrastructure` | `Application` |
| `Tramos.Contracts` | ninguno |
| `Tramos.WebAPI` | `Application`, `Infrastructure`, `Contracts` |
| `Tramos.Panel` | `Contracts` |

Cada proyecto de capa tiene una sola clase, `Capa`, que no es lógica del caso: sirve para ver qué alcanza cada uno. Es el único código de las bibliotecas de capa que se escribe a mano, y es igual en las cuatro capas salvo el espacio de nombres y el texto (`"Domain"`, `"Application"`, `"Infrastructure"`, `"Contracts"`):

```csharp
// src/EJ-N1.11.Tramos.Domain/Capa.cs
namespace Tramos.Domain;

/// <summary>
/// Marca de la capa. No es lógica del caso: sirve para ver, al compilar, qué capas alcanza
/// cada proyecto por sus referencias.
/// </summary>
public static class Capa
{
    public const string Nombre = "Domain";
}
```

Los `.csproj` los genera `dotnet new classlib`; a mano se cambian dos propiedades, para que el ensamblado y el espacio de nombres no lleven el id del ejemplo (`Tramos.Application`, y no `EJ-N1.11.Tramos.Application`). La `<ProjectReference>` la escribe `dotnet add … reference`. Así queda el de `Application`:

```xml
<!-- src/EJ-N1.11.Tramos.Application/EJ-N1.11.Tramos.Application.csproj -->
<Project Sdk="Microsoft.NET.Sdk">

  <ItemGroup>
    <ProjectReference Include="..\EJ-N1.11.Tramos.Domain\EJ-N1.11.Tramos.Domain.csproj" />
  </ItemGroup>

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Application</RootNamespace>
    <AssemblyName>Tramos.Application</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

</Project>
```

Los demás `.csproj` cambian sólo en el nombre y en sus `<ProjectReference>`, las de la tabla. El de `Domain` no tiene ninguna.

**Falla provocada 1: el dominio quiere usar algo de afuera** (`SALIDA.md`, paso 5). Se agrega a `Domain` este archivo, que nombra un tipo de `Infrastructure`:

```csharp
// src/EJ-N1.11.Tramos.Domain/Atajo.cs
namespace Tramos.Domain;

// Falla provocada: el dominio quiere usar algo de Infrastructure.
public static class Atajo
{
    public static readonly Type Destino = typeof(Tramos.Infrastructure.Capa);
}
```

`dotnet build EJ-N1.11-Esqueleto.slnx` sale con código 1:

```text
Atajo.cs(6,57): error CS0234: The type or namespace name 'Infrastructure' does not exist in the namespace 'Tramos' (are you missing an assembly reference?)
```

Es la regla haciéndose cumplir: sin referencia, el tipo de afuera no existe para el dominio. La guía de arquitectura de Lab-Documentos lo dice con su propio ejemplo: «el error CS0234 de L07 es la regla haciéndose cumplir» (`ARQ`<!-- etapa 6: ARQ:L255 -->).

**Falla provocada 2: «arreglarlo» con la flecha prohibida** (`SALIDA.md`, paso 6). Con `Atajo.cs` todavía en su lugar, se agrega la referencia que el error parece pedir:

```bash
dotnet add src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj
dotnet build EJ-N1.11-Esqueleto.slnx
```

`dotnet add` sale con código 0 y escribe «Reference `..\EJ-N1.11.Tramos.Infrastructure\EJ-N1.11.Tramos.Infrastructure.csproj` added to the project.». El build sale con 1:

```text
error MSB4006: There is a circular dependency in the target dependency graph involving target "_GenerateRestoreProjectPathWalk". [/repo/Ejemplos/01-Clean/EJ-N1.11-Esqueleto/src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj]
```

`Infrastructure` ya llegaba a `Domain` a través de `Application`; con la flecha nueva, `Domain` llega a `Infrastructure`, y el círculo se cierra. Es el mismo `MSB4006` de [T-N1.1.2](#t-n1-1-2), ahora con tres proyectos.

⚠ **Trampa:** `dotnet add … reference` acepta la referencia prohibida y sale con 0; el error aparece recién en el build, y señalado en `Infrastructure`, no en `Domain`, que es donde está la flecha nueva. Leé el `.csproj` que tocaste, no sólo el proyecto que nombra el error.

Para volver al estado inicial, se quita la referencia con la ruta del `.csproj` y se borra `Atajo.cs` (`SALIDA.md`, paso 6, últimas órdenes):

```bash
dotnet remove src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj
rm src/EJ-N1.11.Tramos.Domain/Atajo.cs
```

El esqueleto sólo frena la flecha prohibida cuando cierra un círculo: la que no lo cierra compila, y eso es parte de lo que se paga ([T-N1.2.4](#t-n1-2-4)).

#### 5. Preguntas guía

- ¿Qué flecha agregarías para que `Domain` guarde un tramo en la base, y por qué no se puede? (La respuesta que sí se puede es de [T-N1.3.1](#t-n1-3-1).)
  - *Pista:* la flecha punteada del diagrama de [T-N1.2.1, parte 2](#t-n1-2-1) y la «Falla provocada 2» de la parte 4.
- Te pasan el diagrama de referencias de una solución con seis proyectos. ¿Cómo encontrás la flecha que apunta hacia afuera, y qué se pierde con ella?
  - *Pista:* la regla y el diagrama de [T-N1.2.1, parte 2](#t-n1-2-1); lo que se pierde, en la tabla del balance de [T-N1.2.4, parte 2](#t-n1-2-4).
- El build falla con `MSB4006` y nombra `Infrastructure`. ¿Qué archivo abrís primero, y qué buscás en él?
  - *Pista:* la «Trampa» que sigue a la «Falla provocada 2», en [T-N1.2.1, parte 4](#t-n1-2-1).
- ¿Por qué la `WebAPI` puede referenciar `Infrastructure` y `Application` no?
  - *Pista:* las dos flechas «que piden una palabra», en [T-N1.2.1, parte 2](#t-n1-2-1), y el composition root de [T-N1.3.2, parte 2](#t-n1-3-2).
- ¿Cuándo no aplica? Cuando hay una sola aplicación con pocas reglas: ahí, «el esquema página → servicio → EF Core en un único proyecto es una arquitectura legítima», y la regla «empieza a pagar cuando aparecen reglas que proteger» o «una segunda forma de acceder a los mismos datos» (`ARQ`<!-- etapa 6: ARQ:L531 -->). El caso de estudio tiene las dos: las reglas del diccionario, y el panel y la API sobre los mismos datos.
  - *Pista:* lo que se paga, en la tabla del balance de [T-N1.2.4, parte 2](#t-n1-2-4).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «`Domain` referencia `Infrastructure` para poder guardar» | «`Domain` no referencia nada; quien guarda está afuera y apunta hacia adentro» ([T-N1.3.1](#t-n1-3-1)) |
| «Está bien: los proyectos están en la carpeta `Core/`» | «Está bien: `dotnet list … reference` muestra que ninguna flecha sale de `Domain`» |
| «`dotnet add` dio 0, la referencia es válida» | «`dotnet add` acepta cualquier referencia; el build y las pruebas dicen si respeta la regla» |
| Un diagrama con `Application` apilado sobre `Infrastructure` | Un diagrama con las capas de afuera alrededor del centro, cada una con su flecha hacia adentro |

**Antipatrones.** Agregar la referencia que pide el error sin preguntar hacia dónde apunta; confundir la carpeta con la capa; leer el diagrama en capas apiladas, que es la imagen de «la lógica depende de la base» ([T-N1.9.2](#t-n1-9-2)); creer que si compila, respeta la regla.

**Puntos clave.**
- Las referencias apuntan sólo hacia adentro, hacia `Domain`; nada de adentro nombra algo de afuera.
- La regla vive en los `.csproj`, no en las carpetas.
- `WebAPI → Infrastructure` es para el arranque, donde se registran los servicios; en EJ-N1.11 sólo sirve a la demostración de `/capas`.
- El compilador frena el uso sin referencia (`CS0234`); el build, ya en el restore, frena la flecha prohibida que cierra un círculo (`MSB4006`); la que no lo cierra pasa (ver [T-N1.2.4](#t-n1-2-4)).

#### 7. Anexo

Plantilla comentada del mapa de referencias, el artefacto de esta sección. Se completa una fila por proyecto, con la salida de `dotnet list <proyecto> reference`:

| Proyecto | Referencia a | ¿Adentro o afuera? | ¿Cada flecha apunta hacia adentro? |
| --- | --- | --- | --- |
| `Tramos.Domain` | ninguno | centro | — |
| `Tramos.Application` | `Domain` | alrededor del centro | sí |
| … | … | … | … |

| Columna | Pregunta que la completa |
| --- | --- |
| Proyecto | ¿Qué proyectos tiene la solución (`dotnet sln list`)? |
| Referencia a | ¿Qué dice `dotnet list <proyecto> reference`, y no lo que creo que tiene? |
| ¿Adentro o afuera? | ¿Este proyecto guarda reglas del caso, o habla con la base, con HTTP o con la persona? |
| ¿Cada flecha apunta hacia adentro? | ¿El proyecto al que apunta está más cerca del centro? Si no, ¿es la excepción del arranque (`WebAPI → Infrastructure`) o el contrato (`→ Contracts`)? |

**Lista de verificación.**
- [ ] `Domain` no referencia ningún proyecto.
- [ ] Ninguna flecha sale del centro hacia afuera.
- [ ] La única flecha entre dos proyectos de afuera es `WebAPI → Infrastructure`, y sus tipos se usan sólo en el arranque (`Program.cs`).
- [ ] El cliente (`Panel`) sólo referencia `Contracts`, y `Contracts` no referencia nada.
- [ ] `dotnet build` da 0 errores y las pruebas de arquitectura pasan; sé qué proyectos no tienen la suya (en EJ-N1.11, `WebAPI` y `Panel`).

**Fuentes.** Robert C. Martin, *The Clean Architecture*, https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html (consultada el 2026-12-09). Microsoft Learn, *Common web application architectures*, https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures (consultada el 2026-12-09; la página se actualizó el 2026-12-04). `ARQ`: `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` del repositorio público Lab-Documentos, revisión `19fa5b9` (§2.1, L255, L256 y L260; L531). Plan de Trabajo de la PPS, fila de estructura y definición de terminado<!-- etapa 6: PC:L230, PA:L239 -->. `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md`, revisión `aa7a889`. `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/src/EJ-N2.7.Tramos.WebAPI/Program.cs`, línea 7, revisión `aa7a889`.

<a id="t-n1-2-2"></a>
### T-N1.2.2 El «estándar de Microsoft»

Marca PPS: esencial · Escenarios: E1, E2, E7 · Ejemplos: EJ-N1.10 (Ext, sólo lectura); EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir qué toma esta guía de la arquitectura Clean que describe Microsoft y qué es adaptación propia, sin atribuirle a Microsoft lo que no dice.

**Qué se necesita.** [T-N1.2.1](#t-n1-2-1) y leer inglés técnico.

El pedido del proyecto habla de «Arquitecturas de dependencias clean en .NET del estandar de microsoft», y el Plan de Trabajo cita como fuente de su estructura una página de Microsoft Learn. Esa página describe una arquitectura con un solo núcleo, el *Application Core*; esta guía lo parte en dos proyectos, `Domain` y `Application`. Las dos cosas son ciertas a la vez, y conviene saber cuál es cuál antes de escribir un ADR, una especificación o una defensa: la regla de dependencia es la de Microsoft; la partición en capas, no. Esta sección arma esa correspondencia y la compara con la aplicación de referencia de Microsoft, eShopOnWeb, leída sin copiarla.

#### 2. Definición

**Pregunta: la de [T-N1.2.1](#t-n1-2-1)** (¿hacia dónde puede apuntar la referencia entre dos proyectos sin que el negocio dependa de la base?). Esta sección no responde una pregunta nueva: dice de qué fuente sale la respuesta y qué parte de ella es adaptación.

**Respuesta: la regla de la arquitectura Clean de la guía de Microsoft *Common web application architectures*, con la partición en capas de la guía de arquitectura de Lab-Documentos y de la tarea 3 del Plan.**

La fuente es la que cita el Plan de Trabajo como referencia [7], «Microsoft Learn, arquitecturas web comunes, "Arquitectura limpia"»<!-- etapa 6: PG:L198 -->, en su fila de estructura<!-- etapa 6: PC:L230 -->. La página pone en el centro las reglas del negocio y da vuelta la dependencia: «Clean architecture puts the business logic and application model at the center of the application. Instead of having business logic depend on data access or other infrastructure concerns, this dependency is inverted: infrastructure and implementation details depend on the Application Core». Ese centro es **uno solo**: «The Application Core holds the business model, which includes entities, services, and interfaces», y lista sus tipos, desde «Entities (business model classes that are persisted)» hasta «Domain Events and Handlers».

La guía separa ese centro en dos proyectos: `Domain`, con lo que es verdad del tramo, y `Application`, con los casos de uso. La separación sale de la tabla de referencias de la guía de arquitectura de Lab-Documentos (`ARQ` §8.3)<!-- etapa 6: ARQ L2413-L2421 --> y de la tarea 3 del Plan, que pide «Capas según [7] (dominio, aplicación, infraestructura, API, panel)»<!-- etapa 6: PC:L339 -->. La tarea 3 nombra «dominio» y «aplicación» como capas distintas y las atribuye a [7], que tiene un solo núcleo: la adaptación ya está en el Plan, y la guía la declara.

**Qué no es:** «la norma de Microsoft». La página es un capítulo de un libro electrónico que describe y recomienda: dice que el soporte de inyección de ASP.NET Core «makes this architecture the most appropriate way to structure non-trivial monolithic applications», sin fijar cuántos proyectos ni cómo se llaman. Tampoco es eShopOnWeb: la aplicación de referencia muestra una manera de aplicar la regla, no la única.

Por eso, en un ADR o en una especificación, se escribe «la arquitectura Clean de la guía de Microsoft *Common web application architectures*, con la partición en capas de la guía de arquitectura y del Plan», y nunca «la norma de Microsoft» ni «tal como la describe Microsoft» (criterio de esta guía).

La correspondencia entre las cuatro fuentes:

| Microsoft, la página | eShopOnWeb (`4da8212`) | `ARQ` §8.3 | Esta guía (EJ-N1.11) |
| --- | --- | --- | --- |
| Application Core: entidades, agregados, interfaces, servicios de dominio, especificaciones…; también DTO | `ApplicationCore` | `Domain` (entidades, objetos de valor, interfaces de repositorio) y `Application` (casos de uso, handlers) | `Tramos.Domain` y `Tramos.Application` |
| Infrastructure | `Infrastructure` | `Infrastructure` | `Tramos.Infrastructure` |
| UI layer: controladores, vistas, `Program.cs` | `Web`, `PublicApi`, `BlazorAdmin` | `WebAPI` y los clientes | `Tramos.WebAPI` y `Tramos.Panel` |
| No es una capa: los DTO pueden vivir en el Application Core | `BlazorShared` | `Contracts` | `Tramos.Contracts` |

Un DTO (*data transfer object*) es una clase que sólo lleva datos de un lado a otro, sin reglas; los de la API son de [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->. La fila de abajo es la menos segura: que `BlazorShared` cumpla en eShopOnWeb el papel de `Contracts` es lectura de esta guía, por su nombre y por sus carpetas (`Interfaces`, `Models`); no se midió qué tipos tiene. Lo que sí se ve en su `.csproj` está en la parte 4.

El artefacto de esta sección, la cita correcta de la fuente con su adaptación declarada, es el que necesita el ADR de la estructura ([T-N1.7.2](#t-n1-7-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Al defender el esqueleto del tramo, se sabe qué parte sale de Microsoft y qué parte es adaptación | C1, abajo |
| E2 | El bacheo no cambia la correspondencia: se suma a las mismas capas | Ninguno |
| E3, E4, E5, E6 · No aplica: no deciden ni citan la estructura de capas | — | — |
| E7 | La fuente de la estructura entra en el ADR antes de escribir código ([T-N1.7.2](#t-n1-7-2)) | C3: en el compromiso, el ADR de la tarea 3 |

En C1, con el método tradicional (B), la cita va en el ADR. Con SDD (C), va en la constitución, la regla que fija la arquitectura para todas las especificaciones ([T-N8.2.1](#t-n8-2-1)<!-- etapa 6 -->), y la partición en capas se escribe como decisión propia, no como requisito de Microsoft.

#### 4. Ejemplos concretos

**EJ-N1.10 (Ext, sólo lectura).** Demuestra cómo aplica la regla la aplicación de referencia que nombra la página de Microsoft: «The eShopOnWeb reference application uses the Clean Architecture approach in organizing its code into projects». Precondiciones: un navegador. No se clona, no se compila y no se copia código de ahí: el repositorio está archivado («This repository was archived by the owner on Jan 13, 2025. It is now read-only.») y su README dice «The `main` branch is currently running ASP.NET Core 8.0», una versión anterior a la de la guía. Su README remite a su sucesor, `dotnet/eShop`, que la guía no usa. Resultado esperado: la lista de referencias de abajo. Dónde: https://github.com/dotnet-architecture/eShopOnWeb, revisión `4da8212`; es público.

En la carpeta `src/` hay seis proyectos: `ApplicationCore`, `Infrastructure`, `Web`, `PublicApi`, `BlazorAdmin` y `BlazorShared`. Sus `<ProjectReference>`, leídas en cada `.csproj` en esa revisión:

| Proyecto | Referencia a |
| --- | --- |
| `ApplicationCore` | `BlazorShared` |
| `Infrastructure` | `ApplicationCore` |
| `PublicApi` | `ApplicationCore`, `Infrastructure` |
| `Web` | `ApplicationCore`, `BlazorAdmin`, `BlazorShared`, `Infrastructure` |
| `BlazorAdmin` | `BlazorShared` |
| `BlazorShared` | ninguno |

Tres cosas para leer ahí:
- **La regla se cumple:** `Infrastructure` apunta al núcleo, y no al revés.
- **El borde referencia `Infrastructure`:** `Web` y `PublicApi`, como la `WebAPI` del caso. Los dos la usan en el arranque: su `Program.cs` llama a `Microsoft.eShopWeb.Infrastructure.Dependencies.ConfigureServices(…)` para registrar los servicios. Si otros archivos de `Web` o de `PublicApi` usan tipos de `Infrastructure` no se midió: SIN VERIFICAR.
- **El núcleo referencia un proyecto compartido:** `ApplicationCore → BlazorShared`. En la tabla de esta guía, el centro no referencia nada: `Domain → Contracts` es justamente la flecha que EJ-N1.11 pone en rojo ([T-N1.2.4](#t-n1-2-4)). Para `Application`, la guía de arquitectura admite `Application → Contracts` como «Apartamiento válido» si la API es la única entrada a los casos de uso, con un costo: «un cambio de contrato obliga a tocar los Use Cases» (`ARQ`<!-- etapa 6: ARQ:L2423 -->). No es un error de Microsoft: es otra decisión sobre la misma regla, y muestra que la tabla de referencias es elección de cada solución.

**EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1)).** De él se usa sólo la última columna de la tabla de correspondencia: los seis proyectos del caso, con `Domain` y `Application` separados.

#### 5. Preguntas guía

- ¿Qué podés afirmar citando la página de Microsoft, y qué tenés que declarar como adaptación?
  - *Pista:* la respuesta y el «Qué no es» de [T-N1.2.2, parte 2](#t-n1-2-2).
- Un compañero escribe en el ADR: «Usamos el estándar de Microsoft: Domain, Application, Infrastructure y WebAPI». ¿Qué corregís, y con qué ancla?
  - *Pista:* el párrafo «Por eso, en un ADR…» de [T-N1.2.2, parte 2](#t-n1-2-2) y la frase comentada de la parte 7.
- ¿Qué fila de la tabla de correspondencia es la menos segura, y qué haría falta medir para afirmarla?
  - *Pista:* el párrafo que sigue a la tabla de correspondencia, en [T-N1.2.2, parte 2](#t-n1-2-2), y el `.csproj` de eShopOnWeb en la parte 4.
- ¿Cuándo no aplica? Cuando las reglas son pocas y no hay casos de uso que separar: entonces un solo núcleo, como el *Application Core* de Microsoft, alcanza, y partirlo en `Domain` y `Application` es un escalón que se sube cuando aparecen «reglas ricas» (`ARQ` §9.2, diagrama 9.1).
  - *Pista:* el centro único de Microsoft, en [T-N1.2.2, parte 2](#t-n1-2-2), y la escalera de [T-N1.7.1](#t-n1-7-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Microsoft manda separar `Domain` y `Application`» | «La regla es la de la arquitectura Clean de Microsoft; la partición en `Domain` y `Application` es de la guía de arquitectura y de la tarea 3 del Plan» |
| «Copiamos la estructura de eShopOnWeb» | «Leímos eShopOnWeb (archivado, ASP.NET Core 8.0) para ver la regla aplicada; la estructura es la de la guía» |
| La cita sin URL ni fecha | La cita con la URL de la página y la fecha en que se abrió |

**Antipatrones.** Citar a Microsoft para una decisión propia; copiar código de una aplicación archivada en otra versión de .NET; tomar la aplicación de referencia como la norma.

**Puntos clave.**
- La regla de dependencia sale de la guía de Microsoft que cita el Plan como [7].
- Microsoft tiene un solo núcleo; la partición en `Domain` y `Application` es adaptación, y se declara.
- eShopOnWeb se lee, no se copia: está archivado y en ASP.NET Core 8.0.

#### 7. Anexo

La sección no tiene plantilla propia: su artefacto es una frase que va en el ADR ([T-N1.7.2](#t-n1-7-2), con `Plantilla-ADR.md`). Se comenta aquí:

```markdown
**Fuente de la estructura.** La arquitectura Clean de la guía de Microsoft
*Common web application architectures* (<URL>, consultada el <fecha>), con
la partición en capas de <fuente de la partición>. Adaptación: <qué se separó
o se juntó respecto del Application Core, y por qué>.
```

| Campo | Pregunta que lo completa |
| --- | --- |
| La página y la fecha | ¿Qué página abrí, y cuándo? |
| La partición | ¿De dónde sale cada capa que no está en la página? |
| La adaptación | ¿Qué hace mi solución distinto de un solo núcleo, y qué lo justifica? |

**Lista de verificación.**
- [ ] La frase nombra la página, no «Microsoft» a secas.
- [ ] La partición en capas tiene su propia fuente.
- [ ] Ninguna frase dice «norma» ni «estándar» sin las comillas del pedido.

**Fuentes.** Microsoft Learn, *Common web application architectures* ([T-N1.2.1](#t-n1-2-1)). eShopOnWeb, https://github.com/dotnet-architecture/eShopOnWeb, revisión `4da8212`, consultado el 2026-12-09. `ARQ` (§8.3, L2413-L2423; §9.2). Plan de Trabajo de la PPS, fila de estructura, tarea 3 y referencia [7]<!-- etapa 6: PC:L230, PC:L339, PG:L198 -->.

<a id="t-n1-2-3"></a>
### T-N1.2.3 Clean, Hexagonal, Onion

Marca PPS: opcional · Escenarios: E1, E7 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer la regla de dependencia cuando la bibliografía la llama con otro nombre.

**Qué se necesita.** [T-N1.2.1](#t-n1-2-1).

Quien busca sobre la regla de dependencia encuentra varios nombres: arquitectura hexagonal, puertos y adaptadores, cebolla, Clean. Esta sección dice qué tienen en común, qué no se pudo comprobar que los distinga y con qué se confunden. Es opcional: el compromiso de la PPS no la necesita<!-- etapa 6: PC:L178 -->, pero ahorra tiempo al leer.

#### 2. Definición

**¿Con qué otros nombres aparece la regla de las dependencias hacia el centro?**

**Respuesta: arquitectura hexagonal, puertos y adaptadores (*Ports-and-Adapters*), cebolla (*Onion*) y Clean.**

Resuelve leer la bibliografía sin creer que son cuatro arquitecturas para elegir. Microsoft los da como nombres de la misma idea: «This architecture has gone by many names over the years. One of the first names was Hexagonal Architecture, followed by Ports-and-Adapters. More recently, it's been cited as the Onion Architecture or Clean Architecture. The latter name, Clean Architecture, is used as the name for this architecture in this e-book». Martin presenta la suya como una síntesis de ideas anteriores, entre ellas «Hexagonal Architecture» y «Onion Architecture» (Martin, 2012). La palabra «puerto» vuelve en la guía con el repositorio, la interfaz que el centro declara para que afuera la implemente ([T-N1.5.2](#t-n1-5-2)). Qué distingue a la hexagonal de la cebolla: **SIN VERIFICAR**, las fuentes de esta guía no lo dicen.

**Qué no es:** la arquitectura en N capas tradicional (interfaz, lógica de negocio y acceso a datos, en ese orden), donde «compile-time dependencies run from the top to the bottom» y la lógica depende de la base (Microsoft Learn, *Common web application architectures*). Ese esquema y sus problemas son de [T-N1.9.1](#t-n1-9-1) y [T-N1.9.2](#t-n1-9-2). Tampoco son cuatro círculos fijos: «No, the circles are schematic. You may find that you need more than just these four» (Martin, 2012).

El artefacto es el vocabulario para leer la bibliografía, y la pregunta siguiente lo usa para pesar la regla: ¿qué se gana y qué se paga con ella? ([T-N1.2.4](#t-n1-2-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Leer un artículo sobre «hexagonal» y reconocer el esqueleto del tramo | Ninguno |
| E2 a E6 · No aplica: los nombres no cambian ninguna decisión del bacheo, de QGIS, del arranque ni de los clientes | — | — |
| E7 | Al buscar fuentes para el ADR, saber que los cuatro nombres llevan a la misma regla | C1: igual con B y con C |

#### 4. Ejemplos concretos

Ejemplos: ninguno. Los cuatro nombres describen la misma regla, y EJ-N1.11 ([T-N1.2.1](#t-n1-2-1)) es un ejemplo de cualquiera de ellos: ningún ejemplo de la guía distingue uno de otro, porque la diferencia entre ellos quedó SIN VERIFICAR.

#### 5. Preguntas guía

- Un artículo dice «puertos y adaptadores». ¿Qué parte del esqueleto del tramo sería un puerto, y cuál un adaptador?
  - *Pista:* el final del primer párrafo de [T-N1.2.3, parte 2](#t-n1-2-3) y la primera respuesta de [T-N1.3.1, parte 2](#t-n1-3-1).
- ¿Qué tendrías que leer para afirmar en qué se diferencian la hexagonal y la cebolla?
  - *Pista:* la guía no lo responde: [T-N1.2.3, parte 4](#t-n1-2-3) dice por qué la diferencia quedó SIN VERIFICAR; se empieza por las fuentes que cita la parte 2.
- ¿Cuándo no aplica? Cuando no hace falta leer bibliografía externa: para construir el caso alcanza con la regla de [T-N1.2.1](#t-n1-2-1).
  - *Pista:* el párrafo de entrada de [T-N1.2.3](#t-n1-2-3), que dice por qué la sección es opcional.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Elegimos hexagonal en vez de Clean» | «Usamos la regla de dependencia; en la bibliografía también se la llama hexagonal o cebolla» |
| «La cebolla es la de cuatro capas» | «Los círculos son esquemáticos: pueden ser más o menos» |

**Antipatrones.** Tratar los nombres como arquitecturas rivales; afirmar una diferencia entre la hexagonal y la cebolla sin fuente.

**Puntos clave.**
- Hexagonal, puertos y adaptadores, cebolla y Clean nombran la misma regla.
- No es la de N capas tradicional.
- Lo que distingue a cada nombre está SIN VERIFICAR.

#### 7. Anexo

No aplica una plantilla: la sección no produce un artefacto con campos.

**Lista de verificación.**
- [ ] Cada nombre que uso tiene su fuente.
- [ ] No afirmo una diferencia entre nombres que mis fuentes no dicen.

**Fuentes.** Microsoft Learn, *Common web application architectures* ([T-N1.2.1](#t-n1-2-1)). Robert C. Martin, *The Clean Architecture* ([T-N1.2.1](#t-n1-2-1)). Plan de Trabajo de la PPS, alcance del compromiso<!-- etapa 6: PC:L178 -->.

<a id="t-n1-2-4"></a>
### T-N1.2.4 Qué se gana y qué se paga

Marca PPS: esencial · Escenarios: E1, E2, E7 · Ejemplos: EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A pesar la regla de dependencia: qué da, qué cuesta y qué no controla el compilador.

**Qué se necesita.** [T-N1.2.1](#t-n1-2-1).

La regla no es gratis. Da reglas que se prueban sin base y errores de diseño que aparecen al compilar; cuesta más proyectos, más clases que se parecen y más conceptos antes de ser productivo. Además, el build no frena toda flecha prohibida: sólo la que cierra un círculo. Esta sección arma ese balance con el esqueleto del tramo y muestra, con una corrida, la flecha prohibida que compila igual.

#### 2. Definición

**Pregunta: la de [T-N1.2.1](#t-n1-2-1)** (¿hacia dónde puede apuntar la referencia entre dos proyectos sin que el negocio dependa de la base?). Esta sección no abre una pregunta nueva: pesa la respuesta.

**Respuesta: «se gana poder cambiar y probar cada parte por separado; se paga con más proyectos y más traducciones entre objetos» (`ARQ` §2.6)<!-- etapa 6: ARQ L471 -->.**

Resuelve decidir si la regla conviene en un problema dado, en vez de aplicarla por costumbre. **Qué no es:** una mejora sin costo. «Si el problema no tiene reglas que proteger ni partes que vayan a cambiar, el costo supera al beneficio» (`ARQ`<!-- etapa 6: ARQ:L479 -->). Tampoco es una garantía del build: una flecha prohibida escrita en el `.csproj` la frena el build, en el restore, sólo cuando cierra un círculo.

El balance, con el caso:

| Se gana (`ARQ` §2.6) | En el caso | Se paga (`ARQ` §2.6) | En el caso |
| --- | --- | --- | --- |
| Reglas del negocio que se prueban sin base ni HTTP | La regla del código del tramo se prueba sin PostgreSQL ([T-N1.5.3](#t-n1-5-3)). Microsoft: «Because the Application Core doesn't depend on Infrastructure, it's very easy to write automated unit tests for this layer» | Varios proyectos donde antes había uno | EJ-N1.11: seis proyectos y cuatro de pruebas para un esqueleto sin lógica (`SALIDA.md`, paso 1) |
| Cambiar el almacenamiento sin tocar el dominio | `Domain` no cambia cuando N2 suma EF Core y PostgreSQL | Objetos que se parecen y se copian entre capas | El tramo del dominio, su fila en la base y el DTO de la API ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->) |
| Errores de diseño que detecta el compilador | `CS0234`, del compilador, y `MSB4006`, del build en el restore, en EJ-N1.11 ([T-N1.2.1](#t-n1-2-1)) | Más conceptos antes de ser productivo | Capa, referencia, transitividad, inversión, contenedor: esta unidad y las dos siguientes |

**Lo que el compilador no ve.** Una flecha prohibida que no cierra un círculo compila. En el caso, `Contracts` no referencia nada; si `Domain` lo referencia, no hay círculo y el build pasa, aunque el centro quede atado al contrato de la API. Para eso el esqueleto trae pruebas de arquitectura, que leen en lo compilado qué ensamblados nombra una capa y vigilan las flechas en cada corrida ([T-N1.6.1](#t-n1-6-1)). No hay una por proyecto: tienen la suya `Domain`, `Application`, `Infrastructure` y `Contracts` (la de `Contracts` vive en el proyecto de pruebas de la `WebAPI`); la `WebAPI` y el `Panel` no tienen prueba de referencias, y que el panel sólo nombre `Contracts` lo muestra `dotnet list` (`SALIDA.md`, paso 2). Estas pruebas tienen su propio límite: miran el metadato del ensamblado, la lista de ensamblados que el código compilado usa, y una referencia en el `.csproj` que ningún tipo usa no aparece ahí (`SALIDA.md`, «Lo que sirve a quien escribe»). La transitividad también tiene su precio: la `WebAPI` alcanza `Domain` sin pedirlo. La guía de arquitectura nombra la propiedad de MSBuild que la desactiva, `DisableTransitiveProjectReferences`, y advierte que «no se ejercitó en el laboratorio» (`ARQ`<!-- etapa 6: ARQ:L2407 -->): en esta guía queda SIN VERIFICAR.

El artefacto de esta sección, el balance de la regla para el caso, es el que va al ADR de la estructura ([T-N1.7.2](#t-n1-7-2)), y la escalera de opciones dice cuándo conviene subir un escalón ([T-N1.7.1](#t-n1-7-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo tiene reglas que proteger y dos consumidores (la API y el panel): la regla paga | C3: en el compromiso, con las reglas del diccionario |
| E2 | El bacheo suma reglas sin sumar proyectos: el costo ya está pagado | Ninguno |
| E3 | No aplica: lo que cambia QGIS en la base no lo protege la regla ([T-N1.4.3](#t-n1-4-3)) | — |
| E4 | La prueba de arquitectura corre en otra computadora igual que en la propia | Con el SDK de `global.json` |
| E5, E6 · No aplica: fuera del compromiso, y no cambian el balance del esqueleto | — | — |
| E7 | El balance entra en el ADR antes de escribir código | C1, abajo |

En C1, con el método tradicional (B), el balance se escribe en el ADR. Con SDD (C), la regla y su prueba van a la constitución como restricción, y el costo se declara una vez para todas las especificaciones.

#### 4. Ejemplos concretos

**EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1)).** De él se usan dos pasos: el 7, la flecha prohibida que compila, y el 4, la transitividad.

**Paso 7: lo que el compilador no ve** (`SALIDA.md`, paso 7). Se agrega la referencia `Domain → Contracts` y este archivo:

```bash
dotnet add src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj
```

```csharp
// src/EJ-N1.11.Tramos.Domain/Atajo.cs
namespace Tramos.Domain;

// Falla provocada: el dominio usa un tipo de Contracts. No hay ciclo: Contracts no referencia nada.
public static class Atajo
{
    public static readonly Type Destino = typeof(Tramos.Contracts.Capa);
}
```

`dotnet build EJ-N1.11-Esqueleto.slnx` da `Build succeeded.` con 0 errores. La prueba de `Domain` lo ve: `dotnet test tests/EJ-N1.11.Tramos.Domain.Tests/EJ-N1.11.Tramos.Domain.Tests.csproj --no-build` sale con 1:

```text
  Failed El_dominio_solo_usa_la_biblioteca_base_de_NET [21 ms]
  Error Message:
     Assert.That(referencias.Where(nombre => !nombre.StartsWith("System")), Is.Empty)
  Expected: <empty>
  But was:  < "Tramos.Contracts" >
```

La prueba, que se escribe a mano:

```csharp
// tests/EJ-N1.11.Tramos.Domain.Tests/ReferenciasDelDominioTests.cs
namespace Tramos.Domain.Tests;

/// <summary>
/// La regla de dependencia, comprobada sobre lo compilado. El compilador sólo frena una referencia prohibida
/// cuando forma un ciclo; esta prueba frena también las demás. Mira los ensamblados que Domain nombra en su
/// metadato: el compilador sólo nombra los que el código usa de verdad.
/// </summary>
public class ReferenciasDelDominioTests
{
    [Test]
    public void El_dominio_solo_usa_la_biblioteca_base_de_NET()
    {
        var referencias = typeof(Tramos.Domain.Capa).Assembly.GetReferencedAssemblies()
            .Select(r => r.Name!);

        // Ni otra capa (Tramos.*) ni un paquete (EF Core, ASP.NET Core): sólo System.*.
        Assert.That(referencias.Where(nombre => !nombre.StartsWith("System")), Is.Empty);
    }
}
```

Y su proyecto, con los paquetes sin versión: las versiones salen del `Directory.Packages.props` de la raíz del repositorio de guías (NUnit 4.3.2, NUnit3TestAdapter 5.0.0 y Microsoft.NET.Test.Sdk 17.14.0).

```xml
<!-- tests/EJ-N1.11.Tramos.Domain.Tests/EJ-N1.11.Tramos.Domain.Tests.csproj -->
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Domain.Tests</RootNamespace>
    <AssemblyName>Tramos.Domain.Tests</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
  </PropertyGroup>

  <!-- Las versiones salen del Directory.Packages.props de la raíz del repo. -->
  <ItemGroup>
    <PackageReference Include="Microsoft.NET.Test.Sdk" />
    <PackageReference Include="NUnit" />
    <PackageReference Include="NUnit3TestAdapter" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\..\src\EJ-N1.11.Tramos.Domain\EJ-N1.11.Tramos.Domain.csproj" />
  </ItemGroup>

</Project>
```

`GetReferencedAssemblies()` devuelve los ensamblados que el código compilado de `Domain` usa; la prueba acepta sólo los de la biblioteca base de .NET, cuyos nombres empiezan con `System`, así que frena otra capa y también un paquete. Las otras pruebas de referencias son más laxas: las de `Application` e `Infrastructure` miran sólo los nombres que empiezan con `Tramos.` y los comparan con su lista permitida (`ReferenciasDeApplicationTests.cs` y `ReferenciasDeInfrastructureTests.cs`), y la de `Contracts`, `Contracts_no_depende_de_ninguna_capa`, está en `tests/EJ-N1.11.Tramos.WebAPI.Tests/SuperficieTests.cs`. Esas tres frenan otra capa, pero no un paquete. Cómo se arma la lista permitida para toda la solución es de [T-N1.6.1](#t-n1-6-1). Al quitar la referencia y borrar `Atajo.cs`, las cinco pruebas de la solución vuelven a verde (`SALIDA.md`, paso 8).

**Paso 4: la transitividad** (`SALIDA.md`, paso 4). Después del build del paso 1, se levanta la `WebAPI` en segundo plano y se le pide `/capas`:

```bash
dotnet run --project src/EJ-N1.11.Tramos.WebAPI --no-build --urls http://127.0.0.1:5080 > /tmp/api.log 2>&1 &
curl -s -w '\nHTTP %{http_code}\n' http://127.0.0.1:5080/capas
kill %1
```

`curl` responde `["Domain","Application","Infrastructure","Contracts"]` y `HTTP 200`: la `WebAPI` nombra `Tramos.Domain.Capa` sin referenciar `Domain`. Su `Program.cs`, escrito a mano:

```csharp
// src/EJ-N1.11.Tramos.WebAPI/Program.cs
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

// Las capas que la WebAPI alcanza por sus referencias. Domain no está referenciado
// directamente: llega a través de Application, porque las referencias son transitivas.
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
});

app.Run();
```

`MapGet` publica una ruta HTTP que responde lo que devuelve la función; las dos mitades de `Program.cs` son de [T-N1.10.2](#t-n1-10-2).

#### 5. Preguntas guía

- ¿Qué flecha prohibida de tu solución compila igual, y qué la detecta?
  - *Pista:* «Lo que el compilador no ve», en [T-N1.2.4, parte 2](#t-n1-2-4), y el paso 7 de la parte 4.
- En el balance de tu solución, ¿qué fila de «se paga» pesa más hoy, y qué señal haría que valga la pena?
  - *Pista:* la tabla del balance de [T-N1.2.4, parte 2](#t-n1-2-4); la señal, en la escalera de [T-N1.7.1](#t-n1-7-1).
- Una referencia en el `.csproj` que ningún tipo usa, ¿la ve la prueba de arquitectura? ¿Qué harías para que la vea?
  - *Pista:* el final de «Lo que el compilador no ve», en [T-N1.2.4, parte 2](#t-n1-2-4), y el paso 9 de [T-N1.6.2, parte 4](#t-n1-6-2).
- ¿Cuándo no aplica? Cuando el problema no tiene reglas que proteger ni partes que vayan a cambiar: «el costo supera al beneficio» (`ARQ`<!-- etapa 6: ARQ:L479 -->). La señal para adoptarla la da la escalera de [T-N1.7.1](#t-n1-7-1).
  - *Pista:* el «Qué no es» de [T-N1.2.4, parte 2](#t-n1-2-4).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Compila, así que respeta la regla» | «Compila y las pruebas de arquitectura pasan; el build sólo frena los círculos» |
| «Clean siempre conviene» | «Conviene porque el caso tiene reglas del diccionario y dos consumidores; el costo es de seis proyectos más sus pruebas» |
| «La prueba de arquitectura lo ve todo» | «Ve lo que el código compilado usa; una referencia sin uso no aparece» |

**Antipatrones.** Adoptar la regla sin nombrar su costo; confiar sólo en el compilador; desactivar la transitividad sin haberlo probado.

**Puntos clave.**
- Se gana probar y cambiar cada parte por separado; se paga con proyectos, copias y conceptos.
- El build frena, en el restore, la flecha prohibida que cierra un círculo; las demás las ven las pruebas de arquitectura, en los proyectos que tienen la suya.
- La prueba de arquitectura ve lo que el código usa, no lo que el `.csproj` declara.

#### 7. Anexo

Plantilla comentada del balance de la regla, que va al ADR de la estructura ([T-N1.7.2](#t-n1-7-2)):

| Se gana | Evidencia | Se paga | Evidencia |
| --- | --- | --- | --- |
| <qué regla se prueba sin base> | <la prueba que lo muestra> | <cuántos proyectos más> | <la solución> |
| … | … | … | … |

**Qué no ve el compilador:** <la flecha prohibida que compila, y la prueba que la detecta>.

| Campo | Pregunta que lo completa |
| --- | --- |
| Se gana | ¿Qué regla del caso cambia o se prueba sin tocar la base, la API ni la pantalla? |
| Se paga | ¿Cuántos proyectos, clases parecidas y conceptos nuevos cuesta? |
| Evidencia | ¿Qué corrida o qué archivo lo muestra, y no sólo lo afirma? |
| Qué no ve el compilador | ¿Qué flecha prohibida no cierra un círculo en mi solución, y qué prueba la frena? |

**Lista de verificación.**
- [ ] Cada fila del balance tiene evidencia.
- [ ] El balance dice qué flecha prohibida compila igual.
- [ ] Cada proyecto que tiene que quedar limpio tiene una prueba que lee sus referencias, en verde, y el balance nombra los que no la tienen.
- [ ] Se sabe qué prueba frena también los paquetes y cuál sólo las otras capas.
- [ ] El ADR dice cuándo dejaría de convenir la regla.

**Fuentes.** `ARQ` (§2.6, L469-L479; §8.2, L2407). Microsoft Learn, *Common web application architectures* ([T-N1.2.1](#t-n1-2-1)). `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md`, revisión `aa7a889`. `Directory.Packages.props` de la raíz del repositorio de guías, revisión `73a6603`.
