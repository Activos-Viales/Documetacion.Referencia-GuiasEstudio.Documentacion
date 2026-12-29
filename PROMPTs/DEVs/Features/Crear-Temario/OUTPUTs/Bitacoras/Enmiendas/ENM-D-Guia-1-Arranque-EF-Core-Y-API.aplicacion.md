| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador ENM-D (carta `EXP2/evidencia/004-carta-aplicador-version-2-1.md`) |
| Documento | `ENM-D-Guia-1-Arranque-EF-Core-Y-API.md`: 1.0 (37.981 caracteres) → 1.1 (44.717 caracteres, `wc -m`) |

# Aplicación de la refutación de ENM-D

| Hallazgo | Verificación | Decisión | Cambio | Comprobación |
| --- | --- | --- | --- | --- |
| H1 · P1 · contexto y seguimiento después de su uso | `sed -n 655,660p ART`: T-N2.1.3 y T-N2.1.5 ya usan la unidad de trabajo y `AsNoTracking`; D5 ponía U-N2.7 después de U-N2.2. Se sostiene | Aplicado (salida 1) | U-N2.7 se parte: apertura (T-N2.7.1, .2) dentro de U-N2.1, antes de T-N2.1.3; cierre después de U-N2.2. D5 (texto y mermaid), D6 (motivo y prerrequisitos), T-N2.7.2, D15 (ruta). V-NOV 2 pasa a «Declarado» | El mermaid enlaza U-N1.10 → apertura → T-N2.1.3 |
| H2 · P1 · el núcleo de U-N1.10 pide N2 y N3 | ENM-D:L77, L83: objetivo «Escribir el `Program.cs` del alta» y `AddScoped<IMyDependency,…>` en el núcleo. Se sostiene. El ejemplo propuesto, `Paso2/Program.cs:L4`, registra una interfaz; el tipo concreto está en L5 | Aplicado, con el ancla corregida a L5 | Objetivo en tres tramos (núcleo, cierre y EJ-N1.20); prerrequisitos de EJ-N1.20, U-N2.7 y U-N3.1; EJ-N1.20 al cerrar U-N3.1 (D1, D3, D15). T-N1.10.3 registra tipo concreto e instancia; la interfaz y la fábrica pasan a T-N1.10.4 | `grep IMyDependency` = sólo en T-N1.10.4 |
| H3 · P2 · EF 11 en las páginas citadas | `MS-CPLX` (2026-12-08): «Starting with EF Core 11, complex types and JSON columns can be used on entity types that use TPT … or TPC». `curl` a `…/middleware/`: 301 a `?view=aspnetcore-11.0`. «What's new» de EF 10: sin mención de TPT ni TPC con tipos complejos. Se sostiene | Aplicado | Siglas: `aspnet/core` con `?view=aspnetcore-10.0`; las de EF, sin vista, con la advertencia. D7 suma la restricción; las filas TPT y TPC del anexo y EJ-N2.15, la progresiva como columnas propias | Citas de `MS-MW`, `MS-HOST`, `MS-DI` y `MS-APIS` revisadas en la vista 10.0: aparecen |
| H4 · P2 · D16 atribuye la versión a otro paquete | `csproj:L9` = `Microsoft.EntityFrameworkCore.Sqlite` 10.0.12, y su `.nuspec` depende de `.Sqlite.Core` 10.0.12. Npgsql 10.0.4 pide «[10.0.15, 11.0.0)» y la 10.0.3, «[10.0.4, 11.0.0)». `dotnet-ef` publica la 10.0.12. `ART:L208`, literal. Se sostiene | Aplicado | D16: EF llega de forma transitiva y `.Design` no está referenciado; Npgsql 10.0.3, declarada excepción a `ART:L208` con su motivo; `dotnet-ef` 10.0.12. Desacuerdo 4 reescrito | La tabla de D16 da una sola cifra por fila |
| H5 · P2 · dos dueños | `ART:L593` (objetivo y evaluación de U-N1.3), `L613` (cautiva), `L658` («transacciones explícitas opcional»). Se sostiene | Aplicado | D2: el objetivo de U-N1.3 pasa a «elige el ciclo de vida (el cómo del registro, en T-N1.10.3)». T-N1.10.7 detecta y remite a T-N1.3.3. T-N2.9.2 remite la explícita a T-N2.1.3. §5 dice qué cambia en U-N1.3 | `grep BeginTransactionAsync` = 0 |
| H6 · P2 · la pregunta de T-N1.10.2 | Todas las líneas de `Program.cs` corren al arrancar; `MS-MW` dice que el orden en `Program` fija el orden en el pedido. Se sostiene | Aplicado | La pregunta de la refutación, literal; el «qué no es» dice que lo que recorre el pedido es el middleware | — |
| H7 · P2 · SIN VERIFICAR con fuente a mano | `MS-DI` 10.0: `AddSingleton<IService3>(sp => new Service3(key))` y `AddSingleton(new Service1())`. `MS-FS` 10.0: «Action injection with FromServices». `MS-HOST` 10.0: `CreateDefaultBuilder` «Enables scope validation and dependency validation when the environment is Development», con enlace a `ValidateOnBuild`. `MS-CT`: `context.Blogs.Include(e => e.Posts)`. Para los entornos de origen no hay fuente: `grep -i` de Java, Spring, Node.js, NestJS, Django y Laravel en `PC`, `PA`, `ART` y N1 da 0 | En parte | Cuatro SIN VERIFICAR reemplazados por su cita (T-N1.10.3/.4, .5, .7 y T-N2.7.5); `MS-FS` va a las siglas. `WebApplication.CreateBuilder` sigue SIN VERIFICAR (EJ-N1.22). No se fijan entornos: sin fuente, elegirlos sería inventar, así que van a P-ENM-D.2 (§9), con recomendación | Quedan SIN VERIFICAR sólo los que tienen medición o corrida asignada |
| H8 · P2 · fichas sin guías ni metodología | N10 §5.2 (L195-L196): «al menos dos guías» y «metodología … con B y con C». Se sostiene | Aplicado | Metodología con B y C y dos guías en U-N2.7, U-N2.8, U-N2.9 y T-N3.1.5; en U-N2.9, la guía propuesta, literal | — |
| H9 · P2 · §6 cambia un ancla que está bien | `sed -n 2346p ARQ` contiene la frase citada por `ART:L563`; L2175 es la fila ❌. Se sostiene | Aplicado | El punto de §6 se reemplaza: L2346 sostiene, y L2175 queda como segunda ancla | — |
| H10 · P3 · cita recortada | `MS-INH`: «…single leaf type and your benchmarks show an improvement compared with TPH». Se sostiene | Aplicado | D7 trae la frase entera; objetivo de U-N2.7: «decidir si el patrón común se guarda como jerarquía»; «qué no es» de D7 | — |
| H11 · P3 · EJ-N1.21 rehace EJ-N1.2 | `Paso1:L1` compone a mano; `Paso2:L3-L5`, `ServiceCollection`; `ART:L1192`: EJ-N1.2 = `LAB/Conceptos-DI/`. Pero `REV:L31`, decidido por quien pidió, nombra «el mismo arranque en tres versiones (A CONSTRUIR)» | En parte | EJ-N1.2 citado en U-N1.10 y en Fuentes; EJ-N1.21 se queda (lo decide `REV:L31`) y se acota a lo que falta: el caso del tramo en las tres formas. El catálogo no baja | D15 sin cambios: +8 A CONSTRUIR |

**Resumen:** 9 aplicados (H1 a H6 y H8 a H10; en H2, el ancla corregida), 2 en parte (H7, H11) y 0 rechazados.

**Preguntas abiertas:** P-ENM-D.1, al piloto, sin cambios; P-ENM-D.2, a quien pidió: ¿de qué entornos vienen los pasantes? (T-N1.10.8).

**Largo:** el documento pasa el tope de la carta constructora (38.000) en 6.717 caracteres. Todo el aumento sale de lo que piden H1, H2, H3, H4, H7 y H8, y no se recortó texto que ningún hallazgo nombra. Lo decide la presidencia en la integración.

**Fuentes abiertas en la aplicación (2026-12-08):** `MS-CPLX`, `MS-INH`, «What's new in EF Core 10», `MS-DI`, `MS-FS`, `MS-HOST` y `MS-MW` (vista 10.0), `MS-APIS` (10.0); `NUGET`: los `.nuspec` de Npgsql 10.0.3 y 10.0.4 y de `Microsoft.EntityFrameworkCore.Sqlite` 10.0.12, y el índice de `dotnet-ef`. Búsquedas web: 0.

Sigue: integración de la versión 2.1 (fase 1134) · presidencia
