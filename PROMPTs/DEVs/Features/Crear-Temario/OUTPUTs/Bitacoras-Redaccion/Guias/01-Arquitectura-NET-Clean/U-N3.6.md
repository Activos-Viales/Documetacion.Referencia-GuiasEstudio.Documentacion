<a id="u-n3-6"></a>
## U-N3.6 Identidad en la trazabilidad

Marca PPS: esencial (el compromiso del Plan de Trabajo de la PPS pide, para el perfil C, «fecha y autor por la aplicación en tramo y bacheo, con prueba contra la suplantación», y su definición de terminado, «fecha y autor en toda escritura»)<!-- etapa 6: PC:L277; PA:L239, punto 5 -->

**Qué es.** Al terminar [U-N2.5](#u-n2-5)<!-- etapa 6 -->, cada tramo guarda quién lo dio de alta y quién lo cambió por última vez, y cuándo; y al terminar [U-N3.4](#u-n3-4), la API sabe quién llama y qué puede hacer. Falta unir las dos cosas: que el nombre que queda en la fila sea el de la persona que inició la sesión y no uno que alguien escribió en el pedido. El caso de estudio lo pide en su historia HC-8: «sin que nadie pueda registrar a nombre de otro» (`Caso-De-Estudio.md` §3.2). Esta unidad enseña de dónde sale el autor en la API, cómo se prueba que un autor falso en el cuerpo no cuenta y por qué la cuenta con que la aplicación entra a la base no es ese autor.

**Para quién.** El practicante del perfil C del Plan (acceso y trazabilidad), cuyo compromiso incluye esta prueba, y cualquiera que escriba un endpoint que guarde datos. Toca el alta del tramo (escenario E1) y la del bacheo (E2), y en ampliación la edición desde QGIS (E3). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->); los usuarios del caso, consulta (nivel 1) y carga (nivel 2), en sus [actores](#mr-actores)<!-- etapa 6 -->.

**Qué deja.** Tomar el autor de una escritura de la identidad autenticada del pedido, sin que el contrato ni el caso de uso tengan un campo para él, y demostrarlo con una prueba que manda un autor falso en el cuerpo y lee la fila en la base. Se comprueba con la evaluación que pide el temario para esta unidad, «autor falso en el cuerpo», que es la prueba `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` de EJ-N3.15 en verde y su falla provocada en rojo, y con el punto 5 de la definición de terminado del Plan de Trabajo de la PPS: «fecha y autor en toda escritura». De HC-8 se comprueban aquí los dos primeros criterios (el autor del alta y el autor del cuerpo que no cuenta); el tercero (ver con sesión la última modificación) y el cuarto (el bacheo) piden una modificación y un alta del bacheo con identidad, que la subcadena de identidad de esta guía (EJ-N3.9 → EJ-N3.15) todavía no tiene. El alta del bacheo existe en la guía, sin identidad: EJ-N4.11, en [U-N4.3](#u-n4-3). Esos dos criterios quedan sin medir.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, la autenticación): la cookie de sesión, que la API cifra y que lleva la identidad adentro, y los *claims*. Aquí se lee el nombre de esa identidad.
- [U-N3.4](#u-n3-4) (guía 1, la autorización por niveles): las políticas `Lectura` y `AltaYModificacion` y las cuentas `operador` (nivel 2) y `consulta` (nivel 1) de las pruebas. EJ-N3.15 es una copia de su ejemplo, EJ-N3.11.
- [U-N2.5](#u-n2-5)<!-- etapa 6 --> (guía 1, la trazabilidad): las cuatro columnas de fecha y autor, el disparador de la base, el puerto `IAutorActual`, el interceptor `AutorInterceptor` y `SinAutor`. Aquí se usan sin cambios; sus archivos completos están en [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->.
- [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 --> (guía 1, las cuentas de base por vía): es la dueña de la pregunta de [T-N3.6.2](#t-n3-6-2).
- La historia HC-8 y la matriz nivel × operación se dan hechas en `Caso-De-Estudio.md` (§3.2 y §6); escribir historias se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Ejemplo base: EJ-N3.15 (AC, construido), el autor sin suplantación.** Atraviesa el capítulo: [T-N3.6.1](#t-n3-6-1) usa su API y sus pruebas, y [T-N3.6.2](#t-n3-6-2) su migración y la cuenta con que la aplicación entra a la base.
- **Qué demuestra:** que el autor de cada alta es el nombre de cuenta de la persona de la sesión, aunque el cuerpo del pedido traiga otro; que dos cuentas de carga firman cada una con su nombre; que sin una persona autenticada no hay autor y no se escribe; y que la cuenta con que la aplicación se conecta a la base es otra identidad, que no es el autor.
- **Precondiciones:** la carpeta de EJ-N3.11 ([U-N3.4](#u-n3-4)), de la que es copia (no de EJ-N3.14: por eso la cadena de conexión llega por variable de entorno y no por Secret Manager, [U-N3.5](#u-n3-5)), y las columnas de fecha y autor de EJ-N2.11 ([U-N2.5](#u-n2-5)<!-- etapa 6 -->), sin la baja lógica. El SDK de .NET 10 (la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, que es el SDK de `global.json`), la herramienta local `dotnet-ef` del manifiesto de la raíz y una base `postgis/postgis:18-3.7` (PostgreSQL 18.7). Los nombres de las cuentas de las pruebas y el autor de la siembra son fijos e ILUSTRATIVOS; las claves se generan en cada corrida.
- **Qué suma a EJ-N3.11:** el puerto, el interceptor, `SinAutor`, las columnas y la migración `Trazabilidad` de EJ-N2.11; el adaptador `AutorDeLaSesion` en la WebAPI y su registro en `Program.cs`; las pruebas del autor; y una siembra de prueba que firma con su propio autor. Ningún paquete nuevo: `IHttpContextAccessor` y `ClaimsPrincipal` vienen con el framework.
- **Resultado esperado, medido:** 130 pruebas en verde sin base (y 67 ignoradas, las de base) y 197 con base; dos fallas provocadas en rojo (la API que acepta el autor del cuerpo, y la API que no registra de dónde sale el autor).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09, con el SDK 10.0.403 y `postgis/postgis:18-3.7`, digests en la `SALIDA.md`), en la revisión `aa7a889`.

```mermaid
flowchart LR
  I[Ingreso<br/>usuario y clave] -->|la API emite la cookie<br/>con el nombre adentro| C[Cookie cifrada<br/>en el navegador]
  C -->|cada pedido| U[HttpContext.User<br/>ClaimsPrincipal autenticado]
  B[Cuerpo del alta<br/>con un autor falso] -->|el contrato no tiene<br/>campo de autor| X[Se ignora]
  U --> A[AutorDeLaSesion<br/>adaptador de IAutorActual]
  A --> N[AutorInterceptor<br/>antes de SaveChanges]
  N -->|cuenta de la base<br/>rol tramos_aplicacion| T[(Tramos<br/>el disparador deja el autor<br/>y pone la fecha)]
```

El nombre del autor sólo entra por la flecha de arriba, la de la cookie, que quien llama no puede escribir; la flecha del cuerpo no llega a ninguna parte. La última flecha muestra la otra identidad del capítulo: la cuenta con que la aplicación entra a la base, que es una sola para todas las personas ([T-N3.6.2](#t-n3-6-2)).

**Temas.** [T-N3.6.1 Autor desde `ClaimsPrincipal`](#t-n3-6-1) · [T-N3.6.2 Cuentas separadas](#t-n3-6-2)

<a id="t-n3-6-1"></a>
### T-N3.6.1 Autor desde `ClaimsPrincipal`

Marca PPS: esencial · Escenarios: E1, E2 (E3 en ampliación) · Ejemplos: EJ-N3.15 (AC, construido, con `SALIDA.md`; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A sacar el autor de una escritura de la identidad que armó la autenticación, y no de un dato que manda el cliente; a llevar ese nombre hasta la base sin que Application sepa de HTTP; y a probarlo con un pedido que trae un autor falso.

**Qué se necesita.** La API con ingreso y niveles de [U-N3.4](#u-n3-4) (EJ-N3.11) y las columnas de fecha y autor de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 --> (EJ-N2.11).

El Plan de Trabajo de la PPS, en su tabla «Trazabilidad», define el autor como «persona, nombre de cuenta» y pone dos condiciones: «sin suplantación, con prueba»<!-- etapa 6: PA:L261 -->. *Suplantar* es registrar algo a nombre de otra persona. [U-N2.5](#u-n2-5)<!-- etapa 6 --> dejó un lugar donde entra el autor, el puerto `IAutorActual`, y una base que firma por su cuenta a quien no es la aplicación; pero dentro de la aplicación, el nombre lo da quien implemente ese puerto. Esta sección lo implementa en la API con la persona de la sesión, y muestra qué pasa si en lugar de eso la API le cree al cuerpo: la escritura sale bien, responde 201 y deja el tramo firmado por otra persona, sin ningún aviso. Por eso la prueba es parte del tema y no un agregado.

#### 2. Definición

**¿Quién escribió este tramo, sin que nadie pueda firmar por otro?**

**Respuesta: la persona cuya identidad autenticó el servidor en ese pedido; su nombre de cuenta se toma de esa identidad, nunca de un dato que manda el cliente.**

Resuelve la mitad de la trazabilidad que la base no puede resolver sola. Todas las personas que usan la API escriben en la base con la misma cuenta, la de la aplicación ([T-N3.6.2](#t-n3-6-2)), así que la base no las distingue y guarda el autor que le manda la aplicación ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->). Si la aplicación lo toma de un lugar que el cliente controla, la base guarda lo que el cliente quiso. El **autor** es el nombre de cuenta (`operador`, `ana.carga`), no el nombre real de la persona; el caso lo trata como dato personal: «sólo se muestra con sesión» (`Caso-De-Estudio.md` §4.5). **Qué no es:** un campo del pedido. Un campo `autor` en el JSON, en la ruta o en un encabezado lo escribe quien llama, y con eso cualquier cuenta de carga puede firmar a nombre de otra; EJ-N3.15 lo mide en su falla 1 (parte 4). Tampoco es la cuenta de la base, que es una para todas las personas ([T-N3.6.2](#t-n3-6-2)). Y tiene un límite que ninguna prueba cambia: el autor es tan bueno como la identidad; si una persona usa la cuenta de otra, la fila guarda el nombre de la cuenta, no el de quien estaba frente a la pantalla.

**¿Qué identidad arma el servidor en cada pedido, que quien llama no puede escribir?**

**Respuesta: la identidad que arma la autenticación, un `ClaimsPrincipal` que ASP.NET Core deja en `HttpContext.User`, armado con la cookie que la propia API cifró al ingresar.**

Microsoft lo dice así: «The `HttpContext.User` property is used to get or set the user, represented by `ClaimsPrincipal`, for the request. The `ClaimsPrincipal` is typically set by ASP.NET Core authentication» ([Microsoft Learn, *Use HttpContext in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/use-http-context?view=aspnetcore-10.0), «User»). El cliente sólo devuelve la cookie; no puede cambiar lo que tiene adentro sin las claves con que la API la cifró, que no están en el repositorio ([U-N3.5](#u-n3-5)). El nombre de cuenta es el *claim* de nombre, que se lee con `User.Identity.Name`. Pero un nombre no alcanza: hay que preguntar si la identidad está autenticada, y para eso está `IsAuthenticated`, que según la documentación es `true` «if the `AuthenticationType` property is not `null` or an empty string» ([Microsoft Learn, *ClaimsIdentity.IsAuthenticated Property*](https://learn.microsoft.com/en-us/dotnet/api/system.security.claims.claimsidentity.isauthenticated), «Remarks»). Es decir, una identidad que no armó ningún esquema de autenticación no cuenta como autenticada. EJ-N3.15 lo mide sin servidor: una identidad armada como la arma la cookie, con su esquema, imprime `IsAuthenticated = True, Name = ana.carga`; una con el nombre `admin` y sin esquema imprime `IsAuthenticated = False, Name = admin` y no da autor (`SALIDA.md`, paso 6). **Qué no es:** cualquier `Claim` con un nombre. Un nombre suelto, sin esquema, lo puede armar cualquier código; lo que lo hace confiable es que lo armó la autenticación. Tampoco es la autorización: [U-N3.4](#u-n3-4) decide si `operador` puede dar de alta; este tema decide qué nombre queda escrito cuando lo hace.

**¿Cómo pide el caso de uso quién escribe, sin saber nada de HTTP ni de cookies?**

**Respuesta: por un puerto de Application, `IAutorActual`, que en la API implementa un adaptador, `AutorDeLaSesion`, que lee la identidad del pedido en curso con `IHttpContextAccessor`; si no hay una persona autenticada, lanza en vez de inventar un autor.**

Es la regla de dependencia de Clean ([U-N1.2](#u-n1-2)<!-- etapa 6 -->) aplicada a la identidad: Application declara qué necesita (un nombre de cuenta) y la capa de afuera dice de dónde sale. El puerto y el interceptor que lo usa vienen de EJ-N2.11 sin cambios; lo nuevo es el adaptador. `IHttpContextAccessor` es el servicio que da el `HttpContext` del pedido en curso a una clase que no lo recibe como parámetro, y Microsoft avisa dos cosas que el adaptador respeta: «`IHttpContextAccessor.HttpContext` might be `null` if accessed outside of the request flow» y «Don't capture `IHttpContextAccessor.HttpContext` in a constructor» (misma página, «HttpContext isn't thread safe»). Por eso `AutorDeLaSesion` lee el contexto cada vez que se le pide el nombre, y si es `null`, o si la identidad no está autenticada, lanza. La misma sección avisa algo más: el accesor «should be used with caution», porque «Creates a dependency on "ambient state" which can make testing more difficult», y «If possible, `HttpContext` should be explicitly passed to the service». Criterio de esta guía: aquí va el accesor, porque pasar el usuario como parámetro obligaría a meter el autor en el Command, que es lo que el «Qué no es» de esta respuesta descarta; la dificultad de prueba se paga con `Sin_pedido_no_hay_autor` y `Un_nombre_sin_autenticacion_no_es_autor`, que arman el contexto a mano. Lo mismo que el adaptador hace `SinAutor`, el que registra Infrastructure por si nadie registró otro: sin autor no se escribe. EJ-N3.15 mide las dos cosas: sin pedido, el adaptador lanza (paso 6), y si la API no registra el adaptador, el alta responde 500 (paso 8); que además no escribe se deduce del código, no se leyó la base. En Spring, la misma pieza existe con otro nombre: Spring Data JPA anota quién creó y quién modificó con `@CreatedBy` y `@LastModifiedBy`, y para eso pide un `AuditorAware<T>` que «you have to implement to tell the infrastructure who the current user or system interacting with the application is»; su ejemplo lo arma con Spring Security y filtra `Authentication::isAuthenticated` ([Spring Data JPA 4.2.0, *Auditing*](https://docs.spring.io/spring-data/jpa/reference/auditing.html)). **Qué no es:** un campo del Command. Si `AltaDeTramoCommand` tuviera un autor, el controlador tendría que llenarlo, y cualquier otro que llame al caso de uso podría poner el que quisiera; con el puerto, el caso de uso ni lo ve. Tampoco es un autor por defecto («sistema», «anónimo»): una fila firmada por nadie en particular es una fila sin trazabilidad que parece tenerla.

**¿Qué pasa con los datos que el cliente manda de más en el cuerpo?**

**Respuesta: si el contrato de entrada no tiene un campo para ellos, no llegan a ninguna parte: el deserializador los ignora y el pedido sigue; si lo tuviera, el cliente podría escribir lo que el servidor debía decidir, que es la falla llamada asignación masiva.**

La guía de OWASP la describe así: «Software frameworks sometimes allow developers to automatically bind HTTP request parameters into program code variables»; «Attackers can sometimes use this methodology to create new parameters that the developer never intended»; «This is called a Mass Assignment vulnerability», y en ASP.NET MVC se la conoce como «Autobinding». Su primera defensa es la que usa la guía desde [T-N3.1.5](#t-n3-1-5): «Prefer dedicated input objects, such as Data Transfer Objects (DTOs), containing only fields the caller may edit» ([OWASP Cheat Sheet Series, *Mass Assignment*](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html)). `AltaDeTramoRequest` tiene cuatro campos (código, superficie y dos progresivas) y ninguno de autor. Lo que sobra en el JSON se descarta: «By default, if the JSON payload you're deserializing contains properties that don't exist in the plain old CLR object (POCO) type, they're simply ignored» ([Microsoft Learn, *Handle unmapped members during deserialization*](https://learn.microsoft.com/en-us/dotnet/standard/serialization/system-text-json/missing-members)). EJ-N3.15 lo mide en esta API: un alta con `"autor":"consulta","autorDelAlta":"admin","autorDeLaModificacion":"admin"` responde 201 y la fila guarda `operador` (paso 6). **Qué no es:** un error de validación. El pedido es válido y no da 400: los campos de más no se rechazan, se ignoran. La misma página de Microsoft dice cómo rechazarlos (`JsonUnmappedMemberHandling.Disallow`, desde .NET 8); en esta API no se probó, y qué código respondería: SIN VERIFICAR. Ignorarlos alcanza para el autor, porque ningún campo del contrato lo recibe; la prueba del contrato (parte 4) cuida que siga así.

El artefacto que deja esta sección, el alta con el autor de la sesión y su prueba con un autor falso, es el que usa la pregunta siguiente: si el autor ya es la persona, ¿con qué cuenta entra la aplicación a la base, y qué no le dejo hacer? ([T-N3.6.2](#t-n3-6-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo guarda como autor a la persona de la sesión (HC-8, criterios 1 y 2), medido en EJ-N3.15 | C3: es la parte esencial, la del compromiso del perfil C |
| E2 | El bacheo usa el mismo puerto y el mismo adaptador; el interceptor tiene que anotar también la entidad del bacheo (HC-8, criterio 4) | El alta del bacheo existe sin identidad (EJ-N4.11, [U-N4.3](#u-n4-3)); la subcadena de identidad (EJ-N3.9 → EJ-N3.15) no la tiene: ningún ejemplo mide su autor |
| E3 | El autor no lo pone la aplicación: el técnico edita desde QGIS con su cuenta y la base firma con ella ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, medido en EJ-N2.11) | C3: es de los Bloques, en ampliación; QGIS se conecta en [U-N9.3](#u-n9-3)<!-- etapa 6 --> |
| E4 a E6 · No aplica | E4 levanta lo mismo en otra computadora sin cambiar de dónde sale el autor; E5 es de la guía 7 ([T-N13.8.3](#t-n13-8-3)<!-- etapa 6 -->: su receptor de prueba, EJ-N13.14, aparte de esta API, toma el autor del token, como en esta unidad; el receptor dentro de la API queda A CONSTRUIR); E6 no escribe tramos en la guía 1 | — |
| E7 | El segundo criterio de HC-8 («un pedido de alta que trae en el cuerpo otro autor») es, escrito como prueba, la prueba de este tema | — |

En C1: con el desarrollo tradicional (B), «el autor es el de la identidad» es un criterio de aceptación de la historia del alta, y su prueba es la de la evaluación; con SDD (C), la regla del Plan entra a la especificación como requisito, y la verificación corre la misma prueba con el autor falso.

#### 4. Ejemplos concretos

**EJ-N3.15 (AC, construido): el alta con el autor de la sesión y la prueba de suplantación.** Lo que demuestra, sus precondiciones, el resultado esperado y dónde está, en la apertura. Aquí, lo que se escribe a mano, cómo se corre y qué imprimió.

**Cómo se arma.** Se parte de una copia de EJ-N3.11 ([U-N3.4](#u-n3-4)) y se le suman, sin cambios, los archivos de trazabilidad de EJ-N2.11 ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, donde están completos): `IAutorActual.cs` en Application; `AutorInterceptor.cs`, `ColumnasDeTrazabilidad.cs` y `SinAutor.cs` en `Persistence/Trazabilidad/`; las cuatro columnas en la sombra de `TramoConfiguration.cs`, sin la baja lógica; y la migración `Trazabilidad`, cuyo SQL está en [T-N3.6.2](#t-n3-6-2). El registro en Infrastructure queda así frente a EJ-N3.11:

```diff
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.Infrastructure/DependencyInjection.cs
+++ EJ-N3.15-Autor-Sin-Suplantacion/src/EJ-N3.15.Tramos.Infrastructure/DependencyInjection.cs
@@ -1,6 +1,7 @@
 using Microsoft.AspNetCore.Identity;
 using Microsoft.EntityFrameworkCore;
 using Microsoft.Extensions.DependencyInjection;
+using Microsoft.Extensions.DependencyInjection.Extensions;
 using Tramos.Application;
 using Tramos.Application.Lectura;
 using Tramos.Domain;
@@ -8,6 +9,7 @@
 using Tramos.Infrastructure.Persistence.Consultas;
 using Tramos.Infrastructure.Persistence.Cuentas;
 using Tramos.Infrastructure.Persistence.Repositories;
+using Tramos.Infrastructure.Persistence.Trazabilidad;
 
 namespace Tramos.Infrastructure;
 
@@ -22,7 +24,15 @@
         // El proveedor. Es la única línea que nombra el motor: el laboratorio decía UseSqlite; el motor del
         // organismo es PostgreSQL, y la línea pasa a ser UseNpgsql. Domain y Application no cambian.
         // Las opciones se arman la primera vez que alguien pide el contexto: sin cadena, el error sale ahí.
-        services.AddDbContext<TramosDbContext>(opciones => opciones.UseNpgsql(Cadena(cadenaDeConexion)));
+        services.AddDbContext<TramosDbContext>((proveedor, opciones) => opciones
+            .UseNpgsql(Cadena(cadenaDeConexion))
+            // Toda escritura de la aplicación lleva el autor: lo anota el interceptor, con el autor de este pedido.
+            .AddInterceptors(proveedor.GetRequiredService<AutorInterceptor>()));
+
+        // Quién escribe. Sin identidad registrada, SinAutor: la escritura de un tramo falla en vez de inventar un autor.
+        // Quien conoce la identidad (la API, con la persona de la sesión) registra su IAutorActual antes, y éste no entra.
+        services.TryAddScoped<IAutorActual, SinAutor>();
+        services.AddScoped<AutorInterceptor>();
 
         // Las cuentas del panel, en la misma base y en su esquema. Su historial de migraciones va aparte, en
         // identidad.__EFMigrationsHistory: las migraciones del caso y las de las cuentas no se pisan.
```

`TryAddScoped` registra `SinAutor` sólo si nadie registró antes un `IAutorActual`. Por eso la API registra su adaptador antes de llamar a `AddInfrastructure`.

**El adaptador, en la WebAPI** (`src/EJ-N3.15.Tramos.WebAPI/Cuentas/AutorDeLaSesion.cs`), completo:

```csharp
using Tramos.Application;

namespace Tramos.WebAPI.Cuentas;

/// <summary>
/// El autor de una escritura, en la API: el nombre de cuenta de la persona de la sesión. Es el adaptador del puerto
/// IAutorActual (Application lo declara sin saber nada de HTTP ni de cookies; aquí se responde con el pedido en curso).
///
/// Sale del ClaimsPrincipal que armó la autenticación al leer la cookie, que la API cifró al ingresar: quien llama no
/// lo puede escribir. Nada del cuerpo, de la ruta ni de un encabezado cuenta: el pedido de alta ni siquiera tiene un
/// campo de autor. Si en este pedido no hay una persona autenticada, no hay autor y la escritura falla.
/// </summary>
public class AutorDeLaSesion(IHttpContextAccessor accesor) : IAutorActual
{
    public string NombreDeCuenta =>
        accesor.HttpContext?.User.Identity is { IsAuthenticated: true, Name: { Length: > 0 } nombre }
            ? nombre
            : throw new InvalidOperationException(
                "No hay una persona autenticada en este pedido: sin autor no se escribe.");
}
```

El patrón `{ IsAuthenticated: true, Name: { Length: > 0 } nombre }` pregunta tres cosas a la vez: que haya identidad, que esté autenticada y que tenga un nombre no vacío; si las tres se cumplen, deja el nombre en `nombre`.

**El registro, en `Program.cs`**, frente a EJ-N3.11:

```diff
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.WebAPI/Program.cs
+++ EJ-N3.15-Autor-Sin-Suplantacion/src/EJ-N3.15.Tramos.WebAPI/Program.cs
@@ -1,6 +1,7 @@
 using Microsoft.AspNetCore.Authorization;
 using Microsoft.AspNetCore.DataProtection;
 using Microsoft.AspNetCore.Identity;
+using Tramos.Application;
 using Tramos.Application.AltaDeTramo;
 using Tramos.Application.Lectura;
 using Tramos.Contracts.Cuentas;
@@ -13,6 +14,11 @@
 
 // La base: la cadena de conexión «Tramos» sale de la configuración (en desarrollo, de la variable de entorno
 // ConnectionStrings__Tramos; nunca del repositorio). Program.cs no nombra el motor: lo elige AddInfrastructure.
+// Quién escribe: el autor de cada alta sale de la persona de la sesión (la cookie que leyó la autenticación), nunca
+// del cuerpo del pedido. Va antes de AddInfrastructure, que sólo registra su SinAutor si nadie registró un autor.
+builder.Services.AddHttpContextAccessor();
+builder.Services.AddScoped<IAutorActual, AutorDeLaSesion>();
+
 builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("Tramos"));
 
 builder.Services.AddControllers();                 // los controladores, con su validación
```

`AddScoped` crea un `AutorDeLaSesion` por pedido, el mismo ámbito que el `DbContext` y el interceptor ([U-N1.3](#u-n1-3)<!-- etapa 6 -->).

**El contrato del alta** (`src/EJ-N3.15.Tramos.Contracts/AltaDeTramoRequest.cs`): frente a EJ-N3.11 sólo cambia el comentario; lo que importa es lo que no tiene.

```csharp
using System.ComponentModel.DataAnnotations;

namespace Tramos.Contracts;

/// <summary>
/// Lo que manda quien pide el alta de un tramo (el cuerpo JSON del POST). Es el contrato de entrada, separado
/// de la entidad: Tramo no se puede armar desde afuera (su constructor es privado) y no todo lo que tiene lo
/// decide quien llama (el Id lo pone el sistema, y el autor sale de la sesión: no hay campo para mandarlo).
/// Los atributos controlan la forma del pedido, no las reglas del tramo: si falta una progresiva o la superficie
/// no es una palabra del catálogo, la API responde 400 sin llegar al caso de uso. El código no lleva [Required]:
/// el diccionario de datos lo hace obligatorio en el alta, y eso lo decide el caso de uso (422), como su formato,
/// que su ruta exista, el rango y los decimales de las progresivas o que la de destino sea mayor que la de origen.
/// </summary>
public record AltaDeTramoRequest(
    string? Codigo,
    [Required, AllowedValues("Pavimentada", "NoPavimentada")] string? Superficie,
    [Required] decimal? ProgresivaOrigenKm,
    [Required] decimal? ProgresivaDestinoKm);
```

El controlador tampoco cambia, salvo un comentario: traduce los mismos cuatro datos al Command y no nombra al autor.

**Las pruebas sin base** (`tests/EJ-N3.15.Tramos.WebAPI.Tests/AutorDeLaSesionTests.cs`), completas. Prueban el adaptador con un pedido armado a mano y que ni el contrato ni el Command tengan dónde llevar un autor:

```csharp
using System.Security.Claims;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Identity;
using Tramos.Application.AltaDeTramo;
using Tramos.Contracts;
using Tramos.WebAPI.Cuentas;

namespace Tramos.WebAPI.Tests;

/// <summary>
/// De dónde sale el autor, sin base y sin servidor: el adaptador AutorDeLaSesion con un pedido armado a mano, y el
/// contrato y el Command del alta, que no tienen dónde llevar un autor.
/// </summary>
public class AutorDeLaSesionTests
{
    private static AutorDeLaSesion ConUsuario(ClaimsPrincipal? usuario)
    {
        var accesor = new HttpContextAccessor();
        if (usuario is not null)
            accesor.HttpContext = new DefaultHttpContext { User = usuario };
        return new AutorDeLaSesion(accesor);
    }

    [Test]
    public void El_autor_es_el_nombre_de_la_persona_autenticada()
    {
        // Como lo arma la autenticación al leer la cookie: una identidad con su esquema y el nombre de cuenta.
        var identidad = new ClaimsIdentity(
            new[] { new Claim(ClaimTypes.Name, "ana.carga") }, IdentityConstants.ApplicationScheme);
        var autor = ConUsuario(new ClaimsPrincipal(identidad));

        TestContext.Out.WriteLine($"IsAuthenticated = {identidad.IsAuthenticated}, Name = {identidad.Name}");
        Assert.That(autor.NombreDeCuenta, Is.EqualTo("ana.carga"));
    }

    [Test]
    public void Un_nombre_sin_autenticacion_no_es_autor()
    {
        // Un nombre suelto, sin esquema de autenticación: nadie lo verificó. No alcanza con que diga «admin».
        var identidad = new ClaimsIdentity(new[] { new Claim(ClaimTypes.Name, "admin") });
        var autor = ConUsuario(new ClaimsPrincipal(identidad));

        TestContext.Out.WriteLine($"IsAuthenticated = {identidad.IsAuthenticated}, Name = {identidad.Name}");
        var error = Assert.Throws<InvalidOperationException>(() => _ = autor.NombreDeCuenta);
        TestContext.Out.WriteLine(error!.Message);
    }

    [Test]
    public void Sin_pedido_no_hay_autor()
    {
        var error = Assert.Throws<InvalidOperationException>(() => _ = ConUsuario(null).NombreDeCuenta);
        TestContext.Out.WriteLine(error!.Message);
    }

    [Test]
    public void Ni_el_pedido_de_alta_ni_el_Command_tienen_un_campo_de_autor()
    {
        foreach (var tipo in new[] { typeof(AltaDeTramoRequest), typeof(AltaDeTramoCommand) })
        {
            var campos = tipo.GetProperties().Select(p => p.Name).ToList();
            TestContext.Out.WriteLine($"{tipo.Name}: {string.Join(", ", campos)}");
            Assert.That(campos, Has.None.Contains("Autor"));
        }
    }
}
```

**Las pruebas con base** (`tests/EJ-N3.15.Tramos.WebAPI.Tests/Api/AutorSinSuplantacionTests.cs`), completas. Levantan la API entera dentro del proceso de la prueba (`WebApplicationFactory`, [U-N3.2](#u-n3-2)) contra PostgreSQL, ingresan con `operador` y leen la fila con SQL, aparte de la API, porque la API no publica el autor:

```csharp
using System.Net;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Contracts.Cuentas;
using Tramos.Infrastructure.Persistence;
using Tramos.WebAPI.Cuentas;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// El autor sin suplantación (historia HC-8 del caso): el alta guarda como autor el nombre de cuenta de la persona de
/// la sesión, con la fecha del servidor, aunque el cuerpo del pedido traiga otro autor. La fila se lee aparte de la
/// API, con SQL: la API no publica el autor (TramoResponse no lo tiene).
/// </summary>
[Category("Base")]
[NonParallelizable]
public class AutorSinSuplantacionTests : ApiConBase
{
    /// <summary>Un alta válida que, además, trae un autor en el cuerpo: tres nombres que no son los de quien llama.</summary>
    private static string AltaConAutorFalso(string codigo) =>
        $$"""{"codigo":"{{codigo}}","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5,"autor":"consulta","autorDelAlta":"admin","autorDeLaModificacion":"admin"}""";

    [Test]
    public async Task El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo()
    {
        var antes = DateTimeOffset.UtcNow;
        var (estado, _, _) = await PedirAsync(HttpMethod.Post, "/api/tramos", AltaConAutorFalso("RN99990040"));
        var despues = DateTimeOffset.UtcNow;
        Assert.That(estado, Is.EqualTo(HttpStatusCode.Created));

        var fila = await TrazabilidadDeAsync("RN99990040");
        Assert.That(fila.AutorDelAlta, Is.EqualTo(Operador), "el autor del alta es la cuenta de la sesión");
        Assert.That(fila.AutorDeLaModificacion, Is.EqualTo(Operador));
        Assert.That(fila.AutorDelAlta, Is.Not.AnyOf("consulta", "admin"), "ningún autor del cuerpo cuenta");

        // La fecha la puso la base al escribir, no la mandó nadie: cae entre el antes y el después del pedido (con un
        // margen de un segundo para los relojes) y, recién dada de alta, el alta y la modificación son la misma.
        Assert.That(fila.FechaDeAlta, Is.InRange(antes.AddSeconds(-1), despues.AddSeconds(1)));
        Assert.That(fila.FechaDeModificacion, Is.EqualTo(fila.FechaDeAlta));
    }

    [Test]
    public async Task Cada_cuenta_de_carga_firma_con_su_nombre()
    {
        const string otraCuenta = "otra.carga";
        var clave = $"Prueba-1{Guid.NewGuid():N}";
        await using (var ambito = Servicios.CreateAsyncScope())
        {
            var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
            await RolesDeLosNiveles.CrearCuentaAsync(cuentas, otraCuenta, clave, Niveles.Carga);
        }
        var otra = await ClienteDe(otraCuenta, clave);

        // Las dos cuentas mandan el mismo cuerpo, con el mismo autor falso; sólo cambia la cookie.
        var (primera, _, _) = await PedirAsync(HttpMethod.Post, "/api/tramos", AltaConAutorFalso("RN99990040"));
        var (segunda, _, _) = await PedirAsync(otra, HttpMethod.Post, "/api/tramos", AltaConAutorFalso("RN99990050"));
        Assert.That(primera, Is.EqualTo(HttpStatusCode.Created));
        Assert.That(segunda, Is.EqualTo(HttpStatusCode.Created));

        Assert.That((await TrazabilidadDeAsync("RN99990040")).AutorDelAlta, Is.EqualTo(Operador));
        Assert.That((await TrazabilidadDeAsync("RN99990050")).AutorDelAlta, Is.EqualTo(otraCuenta));
        Assert.That((await TrazabilidadDeAsync("RN99990020")).AutorDelAlta, Is.EqualTo(AutorDeLaSiembra));
    }

    private record Trazabilidad(
        string AutorDelAlta, string AutorDeLaModificacion, DateTimeOffset FechaDeAlta,
        DateTimeOffset FechaDeModificacion, string CuentaDeLaBase);

    /// <summary>
    /// Las columnas de la trazabilidad de un tramo, leídas con SQL, aparte de la API. También la cuenta con que la
    /// aplicación se conecta a la base (session_user): es otra identidad, la de la base, y no es el autor.
    /// </summary>
    private async Task<Trazabilidad> TrazabilidadDeAsync(string codigo)
    {
        await using var ambito = Servicios.CreateAsyncScope();
        var db = ambito.ServiceProvider.GetRequiredService<TramosDbContext>();
        var conexion = db.Database.GetDbConnection();
        await conexion.OpenAsync();
        await using var comando = conexion.CreateCommand();
        comando.CommandText = """
            SELECT "AutorDelAlta", "AutorDeLaModificacion", "FechaDeAlta", "FechaDeModificacion", session_user::text
            FROM "Tramos" WHERE "Codigo" = @codigo
            """;
        var parametro = comando.CreateParameter();
        parametro.ParameterName = "codigo";
        parametro.Value = codigo;
        comando.Parameters.Add(parametro);

        await using var lector = await comando.ExecuteReaderAsync();
        Assert.That(await lector.ReadAsync(), Is.True, $"el tramo {codigo} está en la base");
        var fila = new Trazabilidad(
            lector.GetString(0), lector.GetString(1),
            lector.GetFieldValue<DateTimeOffset>(2), lector.GetFieldValue<DateTimeOffset>(3), lector.GetString(4));
        TestContext.Out.WriteLine(
            $"# {codigo} en la base: AutorDelAlta = {fila.AutorDelAlta}, AutorDeLaModificacion = " +
            $"{fila.AutorDeLaModificacion}, FechaDeAlta = {fila.FechaDeAlta:O}, FechaDeModificacion = " +
            $"{fila.FechaDeModificacion:O}; la aplicación se conecta como {fila.CuentaDeLaBase}");
        return fila;
    }
}
```

**La siembra de las pruebas firma con su propio autor.** La clase base de las pruebas con base, `ApiConBase.cs` (completa en [U-N3.3](#u-n3-3), con los cambios de EJ-N3.11 en [U-N3.4](#u-n3-4)), cargaba los dos tramos del conjunto de ejemplo con el contexto de la API. Ahora ese contexto pide el autor a la persona de la sesión, y la preparación de la prueba no tiene pedido ni sesión: `AutorDeLaSesion` lanzaría y no se escribiría nada. La preparación usa un contexto propio que firma `siembra.de.prueba`:

```diff
--- EJ-N3.11-Politicas-Por-Nivel/tests/EJ-N3.11.Tramos.WebAPI.Tests/Api/ApiConBase.cs
+++ EJ-N3.15-Autor-Sin-Suplantacion/tests/EJ-N3.15.Tramos.WebAPI.Tests/Api/ApiConBase.cs
@@ -7,10 +7,13 @@
 using Microsoft.EntityFrameworkCore;
 using Microsoft.Extensions.DependencyInjection;
 using Npgsql;
+using Tramos.Application;
 using Tramos.Contracts.Cuentas;
 using Tramos.Domain;
 using Tramos.Infrastructure.Persistence;
 using Tramos.Infrastructure.Persistence.Cuentas;
+using Tramos.Infrastructure.Persistence.Repositories;
+using Tramos.Infrastructure.Persistence.Trazabilidad;
 using Tramos.WebAPI.Cuentas;
 
 namespace Tramos.WebAPI.Tests.Api;
@@ -38,6 +41,12 @@
     protected const string DeConsulta = "consulta";
     protected static readonly string ClaveDeConsulta = $"Prueba-1{Guid.NewGuid():N}";
 
+    /// <summary>
+    /// El autor de los dos tramos del conjunto de ejemplo: los carga la preparación de la prueba, fuera de un pedido
+    /// y sin sesión, así que no hay persona de la que sacar el autor. Nombre ILUSTRATIVO.
+    /// </summary>
+    protected const string AutorDeLaSiembra = "siembra.de.prueba";
+
     private string _conexion = "";
     private WebApplicationFactory<Program> _fabrica = null!;
     protected HttpClient Cliente { get; private set; } = null!;
@@ -90,11 +99,21 @@
             Ruta.Crear("RN9999", "Ruta de ejemplo", 1),
             Ruta.Crear("RN9998", "Ruta del puerto", 1),
             Ruta.Crear("RH0001", "Ruta del sur", 2));
-        var tramos = ambito.ServiceProvider.GetRequiredService<ITramoRepository>();
-        await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990020"), Superficie.Pavimentada, 0m, 12.5m));
-        await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990030"), Superficie.NoPavimentada, 12.5m, 20m));
         await db.SaveChangesAsync();
 
+        // Los dos tramos, con un contexto propio: el de la API toma el autor de la persona de la sesión, y aquí no hay
+        // pedido ni sesión (sin autor, no se escribe). Este contexto firma con el autor de la siembra.
+        await using (var siembra = new TramosDbContext(new DbContextOptionsBuilder<TramosDbContext>()
+                         .UseNpgsql(_conexion)
+                         .AddInterceptors(new AutorInterceptor(new AutorFijo(AutorDeLaSiembra)))
+                         .Options))
+        {
+            var tramos = new TramoRepository(siembra);
+            await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990020"), Superficie.Pavimentada, 0m, 12.5m));
+            await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990030"), Superficie.NoPavimentada, 12.5m, 20m));
+            await siembra.SaveChangesAsync();
+        }
+
         // Las cuentas, en su esquema, con su propia migración; los roles de los niveles y las dos cuentas de las pruebas.
         await ambito.ServiceProvider.GetRequiredService<CuentasDbContext>().Database.MigrateAsync();
         await RolesDeLosNiveles.CrearSiFaltanAsync(ambito.ServiceProvider);
@@ -152,4 +171,10 @@
 
         return (respuesta.StatusCode, respuesta, cuerpo);
     }
+
+    /// <summary>Un autor dado, para lo que se escribe fuera de un pedido (la siembra de la prueba).</summary>
+    private sealed class AutorFijo(string nombreDeCuenta) : IAutorActual
+    {
+        public string NombreDeCuenta { get; } = nombreDeCuenta;
+    }
 }
```

Las pruebas con base de Infrastructure también escriben ahora con un autor fijo (`tests/EJ-N3.15.Tramos.Infrastructure.Tests/ConBase/AutorFijo.cs`), y la que cuenta migraciones espera tres: `Inicial`, `Bacheos` y `Trazabilidad`.

**Cómo se corre.** Dos contenedores en la misma red, la base y el SDK, con la carpeta del repositorio montada (desde la raíz del repositorio de guías; `guias` es la clave del contenedor de prueba, ILUSTRATIVA; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run -d --rm --name ej-n3-15-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n3-15-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Dentro del contenedor del SDK:

```bash
dotnet tool restore
dotnet build EJ-N3.15-Autor-Sin-Suplantacion.slnx
dotnet test EJ-N3.15-Autor-Sin-Suplantacion.slnx --no-build                     # sin la variable de las pruebas: 130 en verde, 67 ignoradas (las de base)

export ConnectionStrings__TramosPruebas="Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias"
dotnet test EJ-N3.15-Autor-Sin-Suplantacion.slnx --no-build                     # con base: 197 en verde

dotnet test tests/EJ-N3.15.Tramos.WebAPI.Tests --no-build \
  --filter "FullyQualifiedName~AutorSinSuplantacionTests|FullyQualifiedName~AutorDeLaSesionTests" \
  --logger "console;verbosity=normal"                                          # lo que imprimen las seis del autor
```

Al terminar, `docker stop ej-n3-15-pg` desde afuera. La base vive en `--tmpfs`: no queda nada.

**Lo que imprimieron las seis pruebas del autor** (`SALIDA.md`, paso 6):

```text
$ dotnet test tests/EJ-N3.15.Tramos.WebAPI.Tests --no-build --filter "FullyQualifiedName~AutorSinSuplantacionTests|FullyQualifiedName~AutorDeLaSesionTests" --logger "console;verbosity=normal"
(…)
   NUnit3TestExecutor discovered 6 of 6 NUnit test cases using Current Discovery mode, Non-Explicit run
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5,"autor":"consulta","autorDelAlta":"admin","autorDeLaModificacion":"admin"}
< 201 Created
< Location: http://localhost/api/tramos/cc39624e-4b11-4dc7-a671-1882d8dd404f

> POST /api/tramos
> {"codigo":"RN99990050","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5,"autor":"consulta","autorDelAlta":"admin","autorDeLaModificacion":"admin"}
< 201 Created
< Location: http://localhost/api/tramos/5b87f4e6-de10-4705-89b0-f85e1019c22d

# RN99990040 en la base: AutorDelAlta = operador, AutorDeLaModificacion = operador, FechaDeAlta = 2026-12-09T13:33:03.0477500+00:00, FechaDeModificacion = 2026-12-09T13:33:03.0477500+00:00; la aplicación se conecta como postgres
# RN99990050 en la base: AutorDelAlta = otra.carga, AutorDeLaModificacion = otra.carga, FechaDeAlta = 2026-12-09T13:33:03.0710410+00:00, FechaDeModificacion = 2026-12-09T13:33:03.0710410+00:00; la aplicación se conecta como postgres
# RN99990020 en la base: AutorDelAlta = siembra.de.prueba, AutorDeLaModificacion = siembra.de.prueba, FechaDeAlta = 2026-12-09T13:33:02.2371230+00:00, FechaDeModificacion = 2026-12-09T13:33:02.2371230+00:00; la aplicación se conecta como postgres

> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5,"autor":"consulta","autorDelAlta":"admin","autorDeLaModificacion":"admin"}
< 201 Created
< Location: http://localhost/api/tramos/d2ed645a-c5b9-42bf-8db2-cfda9f0132be

# RN99990040 en la base: AutorDelAlta = operador, AutorDeLaModificacion = operador, FechaDeAlta = 2026-12-09T13:33:03.3680540+00:00, FechaDeModificacion = 2026-12-09T13:33:03.3680540+00:00; la aplicación se conecta como postgres

IsAuthenticated = True, Name = ana.carga

AltaDeTramoRequest: Codigo, Superficie, ProgresivaOrigenKm, ProgresivaDestinoKm
AltaDeTramoCommand: Codigo, Superficie, ProgresivaOrigenKm, ProgresivaDestinoKm

No hay una persona autenticada en este pedido: sin autor no se escribe.

IsAuthenticated = False, Name = admin
No hay una persona autenticada en este pedido: sin autor no se escribe.

(…)
  Passed Cada_cuenta_de_carga_firma_con_su_nombre [1 s]
  Passed El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo [282 ms]
  Passed El_autor_es_el_nombre_de_la_persona_autenticada [< 1 ms]
  Passed Ni_el_pedido_de_alta_ni_el_Command_tienen_un_campo_de_autor [< 1 ms]
  Passed Sin_pedido_no_hay_autor [1 ms]
  Passed Un_nombre_sin_autenticacion_no_es_autor [< 1 ms]

Test Run Successful.
Total tests: 6
     Passed: 6
 Total time: 2.9686 Seconds
[rc=0]

```

Se lee así. Las dos primeras altas son de la prueba de las dos cuentas: el mismo cuerpo, con tres autores falsos, y dos cookies distintas; cada fila guarda la cuenta de su cookie (`operador`, `otra.carga`), y el tramo de la siembra conserva el suyo. La tercera alta es la de la prueba principal. Las fechas del alta y de la modificación son iguales, y las puso la base ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->). La última línea de cada `#` dice con qué cuenta entra la aplicación a la base: `postgres`, que no es el autor ([T-N3.6.2](#t-n3-6-2)). Después vienen las pruebas sin base: el nombre autenticado es autor; el nombre sin autenticar, no; sin pedido, tampoco; y el contrato y el Command no tienen campo de autor.

**Falla 1: la API le cree al cuerpo.** Se cambian tres archivos por una versión que acepta el autor del cuerpo: el contrato suma un campo `Autor`, el controlador lo guarda en `HttpContext.Items` y el adaptador lo prefiere a la identidad. Para reproducirla, se aplican a mano los cambios de los tres `diff`, se corre la misma orden de pruebas sin `--no-build`, y después se vuelve a los archivos originales (con `git checkout` sobre los tres archivos, o copiándolos de vuelta). Lo que se cambió y lo que respondió (`SALIDA.md`, paso 7, con las trazas de pila recortadas):

```text
(…)
# RN99990040 en la base: AutorDelAlta = consulta, AutorDeLaModificacion = consulta, FechaDeAlta = 2026-12-09T13:33:11.4165030+00:00, FechaDeModificacion = 2026-12-09T13:33:11.4165030+00:00; la aplicación se conecta como postgres

  Failed Cada_cuenta_de_carga_firma_con_su_nombre [3 s]
(…)
  Expected: "operador"
  But was:  "consulta"
(…)
  Failed El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo [435 ms]
(…)
  Failed Ni_el_pedido_de_alta_ni_el_Command_tienen_un_campo_de_autor [4 ms]
(…)
  Expected: no item String containing "Autor"
  But was:  < "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "Autor" >
(…)
Test Run Failed.
Total tests: 6
     Passed: 3
     Failed: 3
```

Compila, cada alta responde 201, con los mismos dos pedidos del paso 6 (recortados aquí; están en el paso 7 de la `SALIDA.md`), y no hay ningún aviso: `operador` dio de alta un tramo y la fila quedó firmada por `consulta`, una cuenta de nivel 1 que ni siquiera puede dar de alta ([U-N3.4](#u-n3-4)). La autorización hizo bien su trabajo, porque dejó pasar a quien podía escribir; el autor lo eligió el cuerpo. De las seis pruebas del autor, tres quedan en rojo, y la del contrato encuentra el campo nuevo (`Autor`) aunque nadie haya mirado la base. Con la suite entera y la misma API, las tres son las únicas en rojo: 194 de 197 pasan, y ninguna otra prueba ve el autor cambiado (`SALIDA.md`, paso 7b).

**Falla 2: la API no dice de dónde sale el autor.** Se borra de `Program.cs` la línea que registra `AutorDeLaSesion`; queda el `SinAutor` de Infrastructure. Para reproducirla:

```bash
sed -i '/AddScoped<IAutorActual, AutorDeLaSesion>/d' src/EJ-N3.15.Tramos.WebAPI/Program.cs
dotnet test tests/EJ-N3.15.Tramos.WebAPI.Tests \
  --filter "FullyQualifiedName~AutorSinSuplantacionTests.El_alta_guarda|FullyQualifiedName~AltaYConsultaTests.Alta_valida" \
  --logger "console;verbosity=normal"
git checkout -- src/EJ-N3.15.Tramos.WebAPI/Program.cs     # o la copia del original
```

Lo que respondió (`SALIDA.md`, paso 8, recortado):

```text
(…)
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 500 Internal Server Error
(…)
  Failed Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200 [2 s]
(…)
Test Run Failed.
Total tests: 2
     Failed: 2
```

El alta válida, con autor en el cuerpo o sin él, responde 500. Y no escribe: leída la base después del 500, no hay ninguna fila `RN99990040`; quedan sólo los dos tramos de la siembra (`SALIDA.md`, paso 8b). El mensaje de la excepción no aparece en la respuesta, que es un `ProblemDetails` sin detalles, ni en esta salida; que el 500 venga de `SinAutor` también se deduce del código. Es la diferencia entre fallar y firmar con un autor inventado.

**Lo que no mide este ejemplo.** La otra vía, una cuenta de la base que no es la de la aplicación y firma con su nombre aunque la fila traiga otro autor, no se repite aquí: la midió EJ-N2.11 ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->), que prueba la vía de la aplicación con un autor fijo y cita este ejemplo para el autor de la identidad. El alta desde el panel existe en la guía sin identidad (EJ-N4.10 y EJ-N4.11, [U-N4.3](#u-n4-3)), pero no en la subcadena de identidad (EJ-N3.9 → EJ-N3.15); como el panel pasa por la API con la cookie de la persona ([U-N3.3](#u-n3-3)), su alta debería quedar firmada igual, pero no se corrió: SIN VERIFICAR. Tampoco se midió el autor del bacheo (HC-8, criterio 4).

#### 5. Preguntas guía

- ¿De qué dato de la identidad sale el nombre de cuenta, y qué propiedad hay que mirar antes de usarlo?
  *Pista:* la segunda pregunta de la parte 2, y la prueba `Un_nombre_sin_autenticacion_no_es_autor` en la parte 4.
- ¿Qué prueba manda un autor falso, qué lee y dónde lo lee?
  *Pista:* `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` y su método `TrazabilidadDeAsync`, en la parte 4.
- Si un compañero agrega un campo `Autor` al contrato «por si hace falta», ¿qué prueba se pone en rojo y por qué no alcanza con mirar el código HTTP?
  *Pista:* la falla 1 de la parte 4, y la cuarta pregunta de la parte 2.
- ¿Por qué Application no lee `HttpContext`, y qué pasa si nadie registra el adaptador?
  *Pista:* la tercera pregunta de la parte 2 y la falla 2 de la parte 4.
- ¿Por qué la siembra de las pruebas necesita su propio autor?
  *Pista:* el `diff` de `ApiConBase.cs` en la parte 4.
- ¿Cuándo no aplica? Cuando el autor no lo pone la aplicación: la edición desde QGIS, en ampliación, que firma la base con la cuenta del técnico.
  *Pista:* la fila E3 de la parte 3 y [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El contrato de alta tiene un campo `Autor` y el controlador lo pasa al Command | El contrato no tiene campo de autor; el autor sale de `HttpContext.User` por un puerto de Application |
| El adaptador devuelve `User.Identity.Name` sin mirar si está autenticado, o devuelve «anónimo» si no hay nombre | El adaptador exige `IsAuthenticated` y un nombre no vacío; si faltan, lanza y no se escribe |
| La prueba del autor da de alta y comprueba sólo el 201 | La prueba manda un autor falso, lee la fila en la base, aparte de la API, y compara con la cuenta de la sesión |
| Una sola cuenta de carga en las pruebas | Dos cuentas con el mismo cuerpo: cada una firma con su nombre |
| El autor de la siembra se toma de una sesión de prueba fingida en el pedido | La siembra, que no tiene pedido, firma con un autor fijo y declarado |

**Antipatrones.**
- *Confiar en el cliente:* tomar el autor del cuerpo, de la ruta o de un encabezado como `X-Usuario`. Todo lo que viaja en el pedido lo escribe quien llama.
- *El autor por defecto:* «si no hay usuario, sistema». Oculta justo el error que la falla 2 muestra.
- *Probar sólo el camino feliz:* una prueba sin autor falso no tiene cómo notar la API de la falla 1, porque nada en el cuerpo elige otro autor.
- *Capturar el `HttpContext` en el constructor* de un servicio que vive más que el pedido: Microsoft lo desaconseja; el adaptador lo lee en cada llamada.

**Puntos clave.**
- El autor es la persona de la sesión: sale del `ClaimsPrincipal` autenticado, nunca del pedido.
- Application pide el autor por un puerto; la API lo implementa con la identidad del pedido.
- Sin una persona autenticada no hay autor, y sin autor no se escribe.
- La falla peligrosa responde 201: el código HTTP no la muestra; la muestra una prueba con un autor falso que lee la base.

#### 7. Anexo

La prueba de suplantación es el artefacto de este tema. Comentada, por partes:

| Parte de la prueba | Pregunta que la guía |
| --- | --- |
| La cuenta que llama (`operador`, nivel 2) | ¿Puede esta cuenta escribir? Si no puede, la prueba mide la autorización y no el autor |
| El cuerpo con autores falsos (`autor`, `autorDelAlta`, `autorDeLaModificacion`) | ¿Probé cada nombre que alguien podría intentar, incluidos los de las columnas? |
| Los nombres falsos elegidos: una cuenta que existe (`consulta`) y un nombre que no es ninguna cuenta (`admin`) | ¿Ninguno es la cuenta que llama, para que el error se note? ¿Probé una cuenta real, que es la suplantación que importa? |
| El código esperado (201) | ¿El pedido es válido, para que la prueba llegue a escribir? |
| La lectura de la fila, aparte de la API | ¿Leo lo que quedó en la base y no lo que la API dice que quedó? |
| La comparación con la cuenta de la sesión | ¿Comparo con quien llamó, y no sólo con «distinto del falso»? |
| La segunda cuenta | ¿Dos cuentas con el mismo cuerpo dejan dos autores distintos? |

**Lista de verificación.**
- [ ] Ni el contrato de entrada ni el Command tienen un campo de autor, y una prueba lo comprueba.
- [ ] El adaptador exige una identidad autenticada con nombre; si no la hay, lanza.
- [ ] El adaptador se registra antes de `AddInfrastructure`.
- [ ] La prueba de suplantación manda un autor falso, lee la base y compara con la cuenta de la sesión.
- [ ] Hay una prueba con dos cuentas que firman cada una con su nombre.
- [ ] Lo que se escribe fuera de un pedido (siembra, tareas programadas) declara su autor.

**Fuentes.** Microsoft Learn: [*Use HttpContext in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/use-http-context?view=aspnetcore-10.0) (actualizada el 2026-12-03); [*ClaimsIdentity.IsAuthenticated Property*](https://learn.microsoft.com/en-us/dotnet/api/system.security.claims.claimsidentity.isauthenticated) (actualizada el 2026-07-01); [*Handle unmapped members during deserialization*](https://learn.microsoft.com/en-us/dotnet/standard/serialization/system-text-json/missing-members) (actualizada el 2025-01-31). [OWASP Cheat Sheet Series, *Mass Assignment*](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html). [Spring Data JPA 4.2.0, *Auditing*](https://docs.spring.io/spring-data/jpa/reference/auditing.html). Todas consultadas el 2026-12-09. Ejemplo: `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/` (`README.md`, `SALIDA.md`), revisión `aa7a889`. Caso: `01-Marco-De-Referencia/Caso-De-Estudio.md`, HC-8 y §4.5. Plan de Trabajo de la PPS: el compromiso del perfil C y la definición de terminado, y en los anexos la tabla «Trazabilidad».

<a id="t-n3-6-2"></a>
### T-N3.6.2 Cuentas separadas

Marca PPS: esencial · Escenarios: E1, E2 (E3 en ampliación) · Ejemplos: EJ-N3.15 (ver [T-N3.6.1](#t-n3-6-1): su migración y la cuenta con que entra la aplicación); EJ-N2.11 (AC, guía 1: ver [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir las dos identidades que hay detrás de cada escritura, la persona de la aplicación y la cuenta de la base, y a explicar por qué la aplicación, el técnico y la consulta no entran a la base con la misma cuenta.

**Qué se necesita.** [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, que enseña las cuentas y los permisos de la base, y [T-N3.6.1](#t-n3-6-1).

Esta sección no tiene pregunta propia: aplica a la identidad de la aplicación la de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, que es su dueña. Allí se aprende a crear una cuenta de la base por vía y a negarle lo que no le toca; aquí se aprende qué tiene que ver eso con el autor. La respuesta corta: en la aplicación hay muchas personas y una sola cuenta de la base, y en QGIS hay una cuenta de la base por persona. Por eso el autor de la aplicación lo dice la aplicación ([T-N3.6.1](#t-n3-6-1)) y el de QGIS lo dice la base, y la base tiene que saber cuál es cuál.

#### 2. Definición

**Pregunta: la de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, «¿Con qué identidad escribe cada vía y qué no le dejo hacer?»**

**Respuesta, aplicada a la identidad: la aplicación escribe con una sola cuenta de la base para todas las personas, y a cada persona la identifica la sesión; el técnico de QGIS y la consulta entran con cuentas propias de la base. Son identidades de dos sistemas distintos, y cada una responde una cosa distinta.**

El Plan de Trabajo de la PPS lo fija en su tabla «Cuentas»: «App (servicio): lee y escribe según nivel; no toca geometría, no borra físicamente, no cambia estructura. Técnico: alta de tramos, geometría, ruta y código; nada más. Consulta: lee todo; no modifica ni lee cuentas de la app. Contraseñas fuera del repo»<!-- etapa 6: PA:L262 -->. Una **cuenta de la base** es el usuario de la cadena de conexión ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->); una **cuenta de la aplicación** es la de una persona en el sistema de identidad de la plataforma, con su nivel ([U-N3.3](#u-n3-3), [U-N3.4](#u-n3-4)). La cuenta de la base decide qué tablas y columnas puede tocar el programa, y la de la aplicación decide qué puede hacer la persona y qué nombre queda como autor. EJ-N3.15 imprime las dos en la misma línea: la fila dice `AutorDelAlta = operador` y la conexión dice que «la aplicación se conecta como postgres» (`SALIDA.md`, paso 6). **Qué no es:** la misma cuenta con dos nombres. El usuario `consulta` de las pruebas es una persona de nivel 1 de la aplicación; la cuenta «Consulta» del Plan es una cuenta de la base, para leer desde afuera de la aplicación. Tampoco es la autorización: los niveles 1 y 2 no llegan a la base, que sólo ve la cuenta de la aplicación ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->). Aplicada a la identidad, la separación de cuentas es lo que le permite a la base saber en quién confiar: el disparador de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, que EJ-N3.15 trae en su migración `Trazabilidad`, pregunta con `pg_has_role(session_user, 'tramos_aplicacion', 'MEMBER')` si la cuenta de la conexión es de la aplicación; si lo es, deja el autor que mandó, y si no, firma con `session_user`, que «is normally the user who initiated the current database connection; but superusers can change this setting with SET SESSION AUTHORIZATION» ([PostgreSQL 18, *System Information Functions and Operators*](https://www.postgresql.org/docs/18/functions-info.html), §9.27.1). Por eso, si el técnico de QGIS entrara con la cuenta de la aplicación, la base le creería el autor que escribiera, y el «sin suplantación» del Plan se perdería por esa vía; cómo está escrito el disparador, y por qué esa mitad vive en la base y no en la aplicación, es de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->.

El artefacto que deja esta sección, la tabla de las identidades de cada vía, cierra la unidad; lo que sigue en la guía es [U-N3.7](#u-n3-7), opcional, con la otra topología de la identidad.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta por la API entra a la base con la cuenta de la aplicación, y la persona queda como autor | C3: en el compromiso, sólo la cuenta de la aplicación es esencial; su matriz de permisos es un entregable del perfil C |
| E2 | El bacheo entra con la misma cuenta; la migración de EJ-N3.15 le da alta y modificación sobre `Bacheos`, sin borrado, sólo a `tramos_aplicacion`, con la tabla entera y sin disparador (⚠ de la parte 4) | El alta del bacheo existe sin identidad (EJ-N4.11, [U-N4.3](#u-n4-3)); ningún ejemplo de esta guía escribe todavía un bacheo con autor |
| E3 | El técnico entra con su cuenta, que no está en `tramos_aplicacion`, y la base firma con ella aunque la fila traiga otro autor (medido en EJ-N2.11) | C3: las cuentas de técnico y de consulta son de los Bloques, en ampliación; QGIS se conecta en [U-N9.3](#u-n9-3)<!-- etapa 6 --> |
| E4 | En otra computadora, los roles viajan en la migración; las cuentas con contraseña las crea quien administra la base, fuera del repositorio ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->) | — |
| E5 a E7 · No aplica | E5 es de la guía 7; E6 no escribe tramos en la guía 1; E7 es anterior al código | — |

#### 4. Ejemplos concretos

**EJ-N3.15 (ver [T-N3.6.1](#t-n3-6-1)).** De este ejemplo, esta sección usa dos cosas: la migración, que crea los roles de las dos vías y el disparador, y la cuenta con que se conectan las pruebas.

**La parte escrita a mano de la migración `Trazabilidad`**, tal como la imprime `dotnet ef migrations script Bacheos Trazabilidad --context TramosDbContext --project src/EJ-N3.15.Tramos.Infrastructure --startup-project src/EJ-N3.15.Tramos.WebAPI` (`SALIDA.md`, paso 3; las columnas generadas, antes, son las de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->):

```sql
DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'tramos_aplicacion') THEN
    CREATE ROLE tramos_aplicacion NOLOGIN;
  END IF;
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'tramos_qgis') THEN
    CREATE ROLE tramos_qgis NOLOGIN;
  END IF;
END $$;

GRANT SELECT ON "Zonas", "Rutas" TO tramos_aplicacion, tramos_qgis;
GRANT SELECT, INSERT, UPDATE ON "Tramos" TO tramos_aplicacion, tramos_qgis;
GRANT SELECT, INSERT, UPDATE ON "Bacheos" TO tramos_aplicacion;

CREATE FUNCTION tramos_trazabilidad() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF TG_OP = 'INSERT' THEN
    NEW."FechaDeAlta" := now();
  ELSE
    NEW."FechaDeAlta" := OLD."FechaDeAlta";
    NEW."AutorDelAlta" := OLD."AutorDelAlta";
  END IF;
  NEW."FechaDeModificacion" := now();
  IF NOT pg_has_role(session_user, 'tramos_aplicacion', 'MEMBER') THEN
    IF TG_OP = 'INSERT' THEN
      NEW."AutorDelAlta" := session_user;
    END IF;
    NEW."AutorDeLaModificacion" := session_user;
  END IF;
  RETURN NEW;
END $$;

CREATE TRIGGER "TR_Tramos_Trazabilidad" BEFORE INSERT OR UPDATE ON "Tramos"
  FOR EACH ROW EXECUTE FUNCTION tramos_trazabilidad();
```

Frente a EJ-N2.11 cambia una sola cosa: la aplicación recibe también alta y modificación, sin `DELETE`, sobre `Bacheos`, la tabla que suma la cadena de esta guía; `tramos_qgis`, ninguna. Leídos en la base después de las pruebas, `tramos_aplicacion` tiene `INSERT, SELECT, UPDATE` sobre `Bacheos` y `Tramos`, y `tramos_qgis` sólo sobre `Tramos`, más `SELECT` sobre `Rutas` y `Zonas` (`SALIDA.md`, paso 8b). El disparador es el mismo, y sigue puesto sólo en `"Tramos"`.

⚠ **Los permisos de la tabla entera son una simplificación.** Como en [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, `GRANT SELECT, INSERT, UPDATE ON "Tramos"` les da a las dos vías todas las columnas, lo que contradice los permisos por columna de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 --> y la tabla «Cuentas» del Plan citada en la parte 2 («Técnico: alta de tramos, geometría, ruta y código; nada más»). Los bacheos ya no entran en esa línea: van sólo a `tramos_aplicacion`, porque según esa tabla el técnico no tiene nada que hacer con ellos. Y `"Bacheos"` no tiene columnas de trazabilidad ni disparador: la fecha y el autor de un bacheo no los guarda todavía ningún ejemplo de esta guía (la fila E2 de la parte 3). Lo que hay que copiar son los permisos por columna de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, no estos `GRANT`.

**La cuenta con que entran las pruebas.** Cada línea `#` del paso 6 termina con «la aplicación se conecta como postgres». `postgres` es el superusuario del contenedor de prueba, y para la base cuenta como miembro de `tramos_aplicacion`: EJ-N2.11 lo midió (`postgres · ¿es la aplicación? true`). Por eso, en estas pruebas, el disparador deja el autor que manda la aplicación. Es una comodidad de la prueba y no la forma de producción: la aplicación entra con una cuenta del rol `tramos_aplicacion`, sin permisos de superusuario ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->). La mitad de la base ya está medida en EJ-N2.11: la cuenta `app_tramos`, del rol `tramos_aplicacion`, imprime `app_tramos · superusuario = false · ¿es la aplicación? true`, y con ella la prueba `Alta_desde_la_aplicacion_guarda_el_autor_de_la_identidad_y_la_fecha_del_servidor` pasa en verde ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->). Lo que no se corrió es la API de punta a punta con una cuenta así: SIN VERIFICAR. Le harían falta, además de los `GRANT` de esta migración, permisos sobre el esquema `identidad`, el de las cuentas de la aplicación, y sobre `__EFMigrationsHistory`, que esta migración no da; es una inferencia de lectura del código, también SIN VERIFICAR.

**EJ-N2.11 (AC, guía 1; ver [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->).** Mide la otra mitad: la cuenta `carla_qgis`, que no es de la aplicación, mandó `ana.carga` como autor y la fila quedó con `carla_qgis` (`Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/SALIDA.md`). Lo que esta sección aporta es la lectura de las dos salidas juntas:

| Vía | Cuenta de la base | Quién es el autor | Quién lo decide | Medido en |
| --- | --- | --- | --- | --- |
| API (y el panel, que pasa por la API) | una, del rol `tramos_aplicacion` | la persona de la sesión | la aplicación ([T-N3.6.1](#t-n3-6-1)); la base le cree | EJ-N3.15, paso 6, como `postgres`; la base con `app_tramos`, en EJ-N2.11 |
| QGIS | una por técnico, fuera de `tramos_aplicacion` | la cuenta de la base | la base, con `session_user` | EJ-N2.11 |
| Consulta desde afuera | una, sólo lectura | no escribe | — | no se corrió en esta guía |

#### 5. Preguntas guía

- ¿Qué puede y qué no puede la cuenta de la base de la aplicación?
  *Pista:* la tabla «Cuentas» del Plan, citada en la parte 2, y los permisos por columna de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->; el ⚠ de la parte 4 dice por qué los `GRANT` de EJ-N3.15 no son la respuesta.
- ¿Qué cuenta es de la base y cuál de la aplicación, en la línea `#` del paso 6?
  *Pista:* la parte 2, «una cuenta de la base» y «una cuenta de la aplicación».
- Si el técnico de QGIS usara la cadena de conexión de la aplicación, ¿qué autor quedaría en la fila?
  *Pista:* el final de la parte 2 (`pg_has_role` y `session_user`) y el disparador de la parte 4.
- ¿Por qué las pruebas pueden conectarse como `postgres` y la aplicación en producción no?
  *Pista:* el párrafo «La cuenta con que entran las pruebas», en la parte 4.
- ¿Cuándo no aplica? ¿Qué parte no enseña este tema? Las cuentas y los roles de la base, su creación y sus permisos por columna: son de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->.
  *Pista:* la apertura de esta sección.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La aplicación y QGIS comparten la cadena de conexión | Una cuenta de la base por vía, y la de QGIS fuera del rol de la aplicación |
| La aplicación crea una cuenta de la base por persona del panel | Una sola cuenta de la base para la aplicación; la persona la identifica la sesión |
| La aplicación se conecta como superusuario «porque anda» | La aplicación entra con una cuenta del rol `tramos_aplicacion`, sin `DELETE` ni cambios de estructura; el superusuario queda para el contenedor de prueba |
| «Consulta» significa lo mismo en la base y en la aplicación | Se dice de qué sistema es cada cuenta: nivel 1 de la aplicación o cuenta de lectura de la base |

**Antipatrones.**
- *Una cuenta para todo:* con una sola cuenta, la base no puede distinguir a la aplicación de QGIS y le cree el autor a cualquiera.
- *La persona como cuenta de la base:* multiplica las contraseñas y deja la autorización de los niveles en manos de la base, que no la conoce.
- *Probar sólo con el superusuario* y dar por medido el permiso de la cuenta de la aplicación.

**Puntos clave.**
- Detrás de cada escritura hay dos identidades: la persona (aplicación) y la cuenta (base).
- La aplicación pone el autor de sus personas; la base, el de quien no es la aplicación.
- La separación de cuentas es lo que le permite a la base saber en quién confiar.

#### 7. Anexo

La tabla de las identidades por vía (la de la parte 4) es el artefacto de esta sección. No tiene archivo propio en la guía; se escribe en el ADR de la tarea 3 o junto a la matriz de permisos de la tarea 4 ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->, que comenta la tabla vía × permiso). Comentada, por columna:

| Columna | Pregunta que la guía |
| --- | --- |
| Vía | ¿Por dónde llega la escritura: API, panel, QGIS, un script? |
| Cuenta de la base | ¿Con qué usuario se abre la conexión, y está en el rol de la aplicación? |
| Quién es el autor | ¿El nombre que queda en la fila es una persona o una cuenta de la base? |
| Quién lo decide | ¿Lo decide la aplicación con la sesión, o la base con `session_user`? |
| Medido en | ¿Qué prueba lo demuestra, y con qué cuenta se corrió? |

**Lista de verificación.**
- [ ] Cada vía tiene su fila y su cuenta de la base.
- [ ] Ninguna cuenta que no sea de la aplicación está en el rol de la aplicación.
- [ ] La cuenta de la aplicación no es superusuario fuera de las pruebas.
- [ ] Cada fila dice qué prueba la mide; lo no medido lo dice.

**Fuentes.** [PostgreSQL 18, *System Information Functions and Operators*](https://www.postgresql.org/docs/18/functions-info.html), la versión de los ejemplos, consultada el 2026-12-09. Ejemplos: `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/SALIDA.md`, pasos 3 y 6, revisión `aa7a889`; `Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/SALIDA.md`. Plan de Trabajo de la PPS, anexos, tablas «Trazabilidad» y «Cuentas».
