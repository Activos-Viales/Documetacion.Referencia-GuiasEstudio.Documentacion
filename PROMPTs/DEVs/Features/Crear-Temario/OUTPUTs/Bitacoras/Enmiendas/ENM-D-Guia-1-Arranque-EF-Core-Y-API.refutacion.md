| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador ENM-D (carta `EXP2/evidencia/003-carta-refutador-version-2-1.md`) |
| Corrige | — |
| Secciones leídas | ENM-D entero (L1-L300); carta 002 §1-§4; `REV` entero; `ART` L208-L1204 por línea citada (tabla); `PLAN` L71-L545 por línea citada; N10 §5; N3 L90, L339 |

# Refutación de ENM-D

## Hallazgos

**H-ENM-D.1 · P1 · Lo que marcó V-NOV 2 no quedó corregido: «seguimiento» y `DbContext` se usan antes de definirse.** [E1: `sed -n 658,659p ART`: T-N2.1.3 «Confirmación y unidad de trabajo», T-N2.1.5 «`AsNoTracking()` · no es la consulta con seguimiento»]. D5 ordena U-N2.1 → U-N2.2 → U-N2.7 (ENM-D:L119), y U-N2.7 pide U-N2.1 como prerrequisito (L137). Así, el novel ve la unidad de trabajo y la consulta sin seguimiento dos unidades antes de saber qué es el contexto o el seguimiento (T-N2.7.1 y T-N2.7.2). ENM-D:L61 dice «Corregido», y la corrección sólo vale en T-N2.7.2. **Impacto:** la cadena de N2 no arranca de lo que sabe un desarrollador que recién empieza, y el capítulo hereda esa inversión. **Corrección:** hay dos salidas. O T-N2.7.1 y T-N2.7.2 pasan antes de T-N2.1.3 (U-N2.7 parte en núcleo y cierre, como U-N1.10), o se adopta la propuesta de `REV:L37`: ampliar U-N2.1 con esos dos temas al principio. En los dos casos, V-NOV 2 queda «Declarado» hasta que la cadena cierre.

**H-ENM-D.2 · P1 · El núcleo de U-N1.10, que va después de U-N1.1, pide lo que el novel todavía no tiene.** [E1: ENM-D:L77 y L83]. El objetivo «Escribir el `Program.cs` del alta del tramo» y EJ-N1.20 («la API levanta y responde el alta», L94) necesitan una interfaz de repositorio, `AddDbContext` (N2) y controladores (N3), y el único prerrequisito declarado es U-N1.1. T-N1.10.3, que es del núcleo, enseña `AddScoped<IMyDependency, MyDependency>()`: eso contradice la corrección de V-NOV 1 (L60: «el núcleo de U-N1.10 registra tipos concretos»). **Impacto:** V-NOV 1 figura «Corregido» y no lo está. **Corrección:** el objetivo y EJ-N1.20 van al cierre (después de U-N1.3, con N2 y N3 como prerrequisitos declarados). El núcleo usa un ejemplo de tipos concretos, como `LAB/Conceptos-DI/Paso2/Program.cs:L4`, adaptado al tramo, y el registro por interfaz se mueve a T-N1.10.4.

**H-ENM-D.3 · P2 · La documentación de EF Core que se cita ya es la de EF Core 11, y la casa queda en la 10.0.12.** [URL https://learn.microsoft.com/en-us/ef/core/modeling/complex-types, consultada el 2026-12-08: «Starting with EF Core 11, complex types and JSON columns can be used on entity types that use TPT (table-per-type) or TPC (table-per-concrete-type)»]. El patrón común lleva la progresiva (`PA:L260`: «patrón común: tramo, progresiva, lado…»). El anexo, por su lado, modela la progresiva con `ComplexProperty` (ENM-D:L201), y EJ-N2.15 arma las filas TPT y TPC «con la jerarquía del patrón común» (L212). En la 10.0.12, esa combinación no está soportada. Las páginas de ASP.NET sin `?view=` redirigen a la 11.0 [E1: `curl -w %{redirect_url}` en `…/middleware/` → `?view=aspnetcore-11.0`]. **Corrección:** citar con `?view=aspnetcore-10.0` y, para EF, verificar cada afirmación contra «What's new» de la 10. En T-N2.7.4 y en el anexo, declarar la restricción: con TPT o TPC en la 10, la progresiva va como columnas propias, o se elige TPH.

**H-ENM-D.4 · P2 · D16: la versión «de la casa» se atribuye a otro paquete, y Npgsql se aparta de la regla sin decirlo.** [E1: `MyProject.Infrastructure.csproj:L9` = `Microsoft.EntityFrameworkCore.Sqlite` 10.0.12; ni `.Design` ni el núcleo de EF están referenciados]. `ART:L208` dice: «Sin versión de la casa, se fija la vigente con su fecha». Para Npgsql no hay versión de la casa, y ENM-D fija la 10.0.3, no la vigente 10.0.4. Para `dotnet-ef` escribe «la de EF Core» y deja como vigente la 10.0.16. La decisión va a P-ENM-D.1 [NUGET, 2026-12-08: Npgsql 10.0.4 pide «[10.0.15, 11.0.0)» y la 10.0.3, «[10.0.4, 11.0.0)»; la cifra sostiene]. **Corrección:** decir que la casa es el proveedor SQLite y que su EF llega como dependencia transitiva. Declarar la 10.0.3 como excepción a `ART:L208`, con su motivo (no subir EF sin una corrida). Fijar `dotnet-ef` 10.0.12 en una sola cifra.

**H-ENM-D.5 · P2 · Dos temas con dueño doble.** El primero es el ciclo de vida. T-N1.10.7 y EJ-N1.22 provocan «Scoped dentro de Singleton» (ENM-D:L96), que es la dependencia cautiva de T-N1.3.3 [E1: `ART:L613`]. U-N1.3, además, conserva el objetivo «registro con su ciclo de vida» y la evaluación «corrige un lifetime equivocado» (`ART:L593`), y D2 sólo toca T-N1.3.2. El segundo es la transacción explícita: `BeginTransactionAsync` entra en T-N2.9.2 (L183), pero es de T-N2.1.3, «transacciones explícitas opcional» (`ART:L658`). **Corrección:** U-N1.3 pasa a «registro» → «elige el ciclo de vida (el cómo, en T-N1.10.3)». T-N1.10.7 detecta y remite la causa a T-N1.3.3. T-N2.9.2 remite la transacción explícita a T-N2.1.3.

**H-ENM-D.6 · P2 · La pregunta identificadora de T-N1.10.2 instala una idea errónea.** [E1: ENM-D:L82, «¿Qué líneas corren una vez y cuáles en cada pedido…?»]. Todas las líneas de `Program.cs` corren una vez, al arrancar. Las de la segunda mitad registran el middleware, y lo que corre en cada pedido es el middleware, no la línea [URL `MS-MW`: «The order that middleware appears in the app's Program file defines the order in which middleware are invoked on a request»]. **Corrección:** «¿Qué líneas preparan los servicios, cuáles arman la cadena que va a recorrer cada pedido, y por qué el orden importa en la segunda?».

**H-ENM-D.7 · P2 · Hay SIN VERIFICAR que se resuelven con las páginas que la propia bitácora cita, y el contraste de T-N1.10.8 queda vacío.** Para la fábrica y la instancia, `MS-DI` trae `AddSingleton<IService3>(sp => new Service3(key))` y `AddSingleton(new Service1())` (2026-12-08). Para `[FromServices]`: https://learn.microsoft.com/en-us/aspnet/core/mvc/controllers/dependency-injection, «Action injection with `FromServices`» (2026-12-08). Para `ValidateOnBuild`, `MS-HOST` dice que `CreateDefaultBuilder` «Enables scope validation and dependency validation when the environment is Development», con enlace a `ValidateOnBuild`. Para `Include`, `MS-CT` trae `context.Blogs.Include(e => e.Posts)`. T-N1.10.8 es esencial, `REV:L31` lo pide «con sus fuentes oficiales» y ENM-D:L88 no fija ni los entornos. **Corrección:** reemplazar cada SIN VERIFICAR por su cita. Para `WebApplication.CreateBuilder` sigue en pie la medición de EJ-N1.22. En T-N1.10.8, fijar dos o tres entornos de origen (A CONSTRUIR la fuente de cada uno), para que el redactor no vuelva a decidir.

**H-ENM-D.8 · P2 · Las fichas no tienen todos los campos de N10 §5.2.** [E1: N10 §5.2, «al menos dos guías de producción o evaluación» y «metodología»]. U-N1.10 (L90) y T-N2.7.4 (L156) los traen. U-N2.7, U-N2.8, U-N2.9 y T-N3.1.5 no traen guías, y la metodología de N2 (`ART:L675`) habla de migraciones, no de seguimiento ni de DAO. **Corrección:** dos guías y una actividad con B o con C por unidad nueva. Por ejemplo, en U-N2.9: «¿quién confirma si el servicio olvida pasar la transacción?».

**H-ENM-D.9 · P2 · §6 le pide al integrador cambiar un ancla que está bien.** [E1: `sed -n 2346p ARQ` contiene «cualquier campo nuevo de la tabla llega al cliente sin que nadie lo haya decidido», que es lo que cita `ART:L563` en `ARQ:L2346`]. ENM-D:L282 dice que en `374afe9` la frase está en L2175 «con otra redacción». L2175 es otra fila (la tabla ❌), con otra redacción, y la frase citada sigue en L2346. **Corrección:** borrar ese punto de §6. Si se quiere, sumar L2175 como segunda ancla.

**H-ENM-D.10 · P3 · «La guía, tal cual» recorta a Microsoft.** [URL `MS-INH`, 2026-12-08: «TPC is also a good mapping strategy to use when your code will mostly query for entities of a single leaf type **and your benchmarks show an improvement compared with TPH**»]. ENM-D:L154 corta antes de la condición de medir. U-N2.7, a su vez, da por hecho una «jerarquía del patrón común» (L137), y D7 (L156) dice que el Plan no la llama herencia. **Corrección:** citar la frase entera, y en el objetivo decir «decidir si el patrón común se guarda como jerarquía».

**H-ENM-D.11 · P3 · EJ-N1.21 rehace un ejemplo que ya existe.** [E1: `LAB/Conceptos-DI/Paso0..2/Program.cs`. Paso1:L1 compone a mano («composition root: el único que conoce las dos piezas»); Paso2:L3-L4 usa `ServiceCollection`]. La versión «por capa» ya es EJ-N1.3 (`DependencyInjection.cs:L11-L15`). U-N1.10 no cita EJ-N1.2. **Solución más chica:** citar EJ-N1.2 y EJ-N1.3, y construir sólo lo que falta (el mismo caso del tramo en las tres formas, si `REV:L31` lo sostiene). El catálogo bajaría en 1.

## Anclas verificadas

| # | Ancla | Clase | Resultado |
| --- | --- | --- | --- |
| 1 | `LAB/MyProject/…/Program.cs` L7, L9-L18, L22, L24-L31 | E1 `cat -n` | sostiene |
| 2 | `DependencyInjection.cs` L11-L15, L13, L18 | E1 | sostiene |
| 3 | `MyProject.Infrastructure.csproj:L9` | E1 | parcial (es `.Sqlite`; H4) |
| 4 | `LAB/Variantes/Pedidos/Application/Common/IUnitOfWork.cs` | E1 `ls` | sostiene |
| 5 | `ART:L416` (fila T3) y `L419` | E1 | sostiene |
| 6 | `ART:L335`, cuenta 31 (10/6/7/8) | E1 | sostiene |
| 7 | `ART:L593`, `L612`, `L613` | E1 | sostiene |
| 8 | `ART:L642`, «Orden: U-N2…» al final | E1 | sostiene |
| 9 | `ART:L655-L660`, `L665` | E1 | sostiene |
| 10 | `ART:L696`, `L697`, `L716` | E1 | sostiene |
| 11 | `ART:L777`, `L794`, `L834` | E1 | sostiene |
| 12 | `ART:L1186` (168 y 80) y `L1204` | E1 | sostiene |
| 13 | `ART:L208` (regla de versiones) | E1 | sostiene (y H4) |
| 14 | `PLAN:L71`, `L91-L99`, `L223-L225`, `L299`, `L503`, `L545` | E1 | sostiene |
| 15 | `REV:L22`, `L24`, `L30`, `L31`, literales | E1 | sostiene |
| 16 | `SER:L198`, `L200`, `L202`; `TMIN:L216` | E1 | sostiene |
| 17 | `ARQ:L408`, `L1036`, `L1155`, `L1256`, `L1613`, `L2157`, `L2175`, `L2525` | E1 | sostiene |
| 18 | Afirmación de §6 sobre `ARQ:L2346` | E1 | **no sostiene** (H9) |
| 19 | `KB-CADM:L149-L164`; `KB-DTN:L187`; `KB-DT:L255` | E1 | sostiene |
| 20 | N3:L90, L339; `AuthEndpoints.cs:L14-L17` | E1 | sostiene |
| 21 | `PC:L178`, `L187`, `L233`; `PA:L239` (DoD 3 y 4), `L260` | E1 | sostiene |
| 22 | Ids nuevos, `grep -c` sobre `ART` = 0 | E1 | sostiene |
| 23 | `MS-APIS` (las cuatro citas, vistas 10.0 y 11.0) | URL | sostiene |
| 24 | `MS-DI` (`AddScoped`, `Add{GROUP NAME}`, keyed, `@inject`/`[Inject]`, service locator) | URL | sostiene |
| 25 | `MS-HOST` (host, `WebApplicationBuilder`, `IHostedService`, appsettings) | URL | sostiene |
| 26 | `MS-DIN` (scope validation con `CreateApplicationBuilder`; `IServiceScopeFactory`) | URL (301 a `/overview`) | sostiene |
| 27 | `MS-INH` (TPH, TPT, TPC, FK y guía) | URL | sostiene; recorte (H10) |
| 28 | `MS-MIG` (bundle y SQL revisado) | URL | sostiene |
| 29 | `MS-TX` (SaveChanges en transacción; `BeginTransactionAsync`; «share both…») | URL | sostiene |
| 30 | `MS-CT` (frases, cinco estados, nivel de propiedad, short-lived) | URL | sostiene |
| 31 | `MS-CPLX` («natural way to model value objects») | URL | sostiene; contenido EF 11 (H3) |
| 32 | `NUGET`: EF 10.0.16 y 11.0.1; Npgsql 10.0.3 y 10.0.4 (dependencias); Mapperly 4.3.1 Apache-2.0 | URL | sostiene |
| 33 | Las URL de `MS-CLI`, `MS-SCAF`, `MS-LOG`, `MS-REL`, `MS-QF`, `MS-IDX`, `MS-CONV`, `MS-KEYS` y `NPG-NTS` | URL (`curl` 200) | responden; texto no abierto |

## Lo que revisé y está bien

1. **Lo privado:** ninguna mención a PushDispatch, MyAI, hosts, Ollama ni SigmaVial [E1: `grep -niE` sin resultados fuera de la cabecera]. Los conocimientos se citan sólo en la bitácora, con la regla de trasladarlos.
2. **AJ-8 (a):** se aplica como decidió quien pidió (`REV:L30`; `PLAN:L545`). T-N3.1.4 cita a Microsoft tal cual y sin recortes, y el texto coincide con la página en las vistas 10.0 y 11.0.
3. **Las cuentas cierran:** +4 unidades, 21 temas (8, 11 y 2) y +8 A CONSTRUIR (3, 4 y 1), coherentes con D4 y D15.

Sigue: aplicación · aplicador ENM-D
