<a id="u-n5-4"></a>
## U-N5.4 Integración contra PostGIS real

Marca PPS: esencial (con la cuenta de la aplicación) · complementario (las demás cuentas, en los Bloques 1 y 2) · opcional (Testcontainers)<!-- etapa 6: ART §5.2.1, fila de U-N5.4; PA:L131; PC:L237; FPT:L754-L756 -->

**De qué va.** En la guía 1 la base ya pone la fecha de cada escritura del tramo y le cree el autor sólo a la cuenta de la aplicación ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->), y la API saca ese autor de la sesión ([T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->). La guía 1 midió las dos mitades por separado: EJ-N2.11 probó el disparador escribiendo con SQL, con una cuenta del rol de la aplicación y con la de QGIS; EJ-N3.15 probó el autor de la sesión por la API, entrando a la base como `postgres`, el superusuario del contenedor, con el que una parte de lo que la base decide no se ve ([T-N3.6.2](#t-n3-6-2)<!-- etapa 6 -->). Esta unidad enseña a probar lo que sólo la base sabe (la fecha, el autor y lo que la cuenta no puede hacer) contra PostgreSQL con PostGIS de verdad, con la cuenta con que escribe la aplicación, sobre una base levantada desde cero para las pruebas. Es un paso del incremento I4 (la porción C del compromiso: niveles y autor sin suplantación) y vuelve en los Bloques 1 y 2 (I6 e I7) con las demás cuentas; los incrementos I0 a I7 están en la [sección 5](#mr-incrementos)<!-- etapa 6 --> del marco de referencia.

**Para quién.** Quien escribe o revisa una escritura que llega a la base, en cualquiera de los tres perfiles del Plan de Trabajo de la PPS, porque su [definición de terminado](#t-n5-6-3) pide para cada historia que, «si escribe, integración contra PostGIS antes de construir la pantalla», y «fecha y autor en toda escritura» (puntos 3 y 5)<!-- etapa 6: PA:L239 -->. Le toca en especial al perfil C, el de acceso y trazabilidad ([Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->). Sirve al alta del bacheo (escenario E2) y a la demostración desde cero (E4), y en los Bloques a la edición desde QGIS (E3). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Escribir pruebas que entran a la base con la cuenta de la aplicación y comprueban que la fecha la pone la base, que una modificación no reescribe el autor ni la fecha del alta, y que la cuenta no puede borrar, ni apagar el disparador de la fecha y del autor, ni actuar como la dueña de las tablas; y ver esas pruebas en rojo con dos fallas provocadas: otra cuenta, y la misma cuenta sin su rol. Se comprueba con la evaluación que pide el temario para esta unidad, «contra la base desde cero», y con los puntos 3 y 5 de la definición de terminado.

**Qué hay que saber antes.**
- [U-N5.3](#u-n5-3) (esta guía): la prueba de integración, la variable propia de las pruebas con base y por qué una prueba sin esa variable queda ignorada y no en verde.
- [U-N2.2](#u-n2-2)<!-- etapa 6 --> (guía 1), con [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->: qué es una cuenta de la base y un permiso sobre una tabla, y por qué cada vía entra con la suya.
- [U-N2.3](#u-n2-3)<!-- etapa 6 --> (guía 1): las migraciones y el script de SQL que se genera con ellas.
- [U-N2.4](#u-n2-4)<!-- etapa 6 --> (guía 1): la semilla y el conjunto de datos de ejemplo.
- [U-N2.5](#u-n2-5)<!-- etapa 6 --> (guía 1), con [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->: el disparador que pone la fecha y decide a quién le cree el autor.
- [U-N3.6](#u-n3-6)<!-- etapa 6 --> (guía 1): el autor desde la sesión y las cuentas separadas.
- [U-N6.5](#u-n6-5)<!-- etapa 6 --> (complemento de Entorno): el sistema desde cero con Compose, sus guiones de inicio y la espera hasta que la base está lista.
- Las historias HC-2 (alta de un tramo), HC-5 (alta de un bacheo) y HC-8 (fecha y autor sin suplantación) se dan hechas en el [Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->; escribir historias se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Ejemplo base: EJ-N5.8, las pruebas de escritura contra PostGIS real con la cuenta de la aplicación.** Atraviesa el capítulo: [T-N5.4.1](#t-n5-4-1) usa sus cuentas y lo que la cuenta no puede hacer, [T-N5.4.2](#t-n5-4-2) sus escrituras del tramo y del bacheo, y [T-N5.4.3](#t-n5-4-3) su `compose.yaml` y la variante con Testcontainers.

**EJ-N5.8 (AC, construido, con `SALIDA.md`).** Demuestra lo que sólo la base sabe de la fecha y del autor, probado contra PostgreSQL con PostGIS y con la cuenta con que escribe la aplicación, `tramos_app`: la fecha la pone el reloj de la base aunque quien escribe mande otra; una modificación no reescribe el autor ni la fecha del alta; el bacheo se da de alta colgado de su tramo; la cuenta no puede borrar, ni apagar el disparador, ni actuar como la dueña de las tablas; y un límite: con esa cuenta, la base guarda el autor que le mandan. Las pruebas escriben como la API (con el caso de uso del alta, el interceptor del autor y el contexto de EF Core de EJ-N3.15, sin HTTP) y leen después la fila con SQL. En EJ-N2.11 la cuenta de la aplicación se llamaba `app_tramos`; aquí lleva el nombre del sistema del caso con Compose, `tramos_app` ([T-N6.5.1](#t-n6-5-1)<!-- etapa 6 -->). Precondiciones: Docker con Compose; las imágenes `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`; la base dice PostgreSQL 18.7 y PostGIS 3.7.0) y `mcr.microsoft.com/dotnet/sdk:10.0.403` (digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`); el repositorio de guías entero, porque las pruebas usan por su ruta el código de EJ-N3.15 y el conjunto de datos de EJ-N2.12; y un archivo con las claves fuera del clon, copia de `.env.example`. Los paquetes salen del `Directory.Packages.props` de la raíz: NUnit 4.3.2, NUnit3TestAdapter 5.0.0, Microsoft.NET.Test.Sdk 17.14.0, EF Core 10.0.12 con Npgsql.EntityFrameworkCore.PostgreSQL 10.0.3 (por EJ-N3.15) y Testcontainers.PostgreSql 4.17.0 (sólo la variante opcional). Corrió con Docker 29.10.1 y Compose v5.8.1. Resultado esperado, medido: con `tramos_app`, 10 de 10 en verde y la variante opcional ignorada (`Skipped`) (paso 5 de su `SALIDA.md`); con la cuenta de administración, 5 de 10 en rojo (paso 7c); con `tramos_app` sin su rol, 5 de 10 en rojo (paso 8). Dónde: `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`, con su `SALIDA.md` (corrida del 2026-12-09)<!-- etapa 6: revisión del commit de EJ-N5.8 -->; el código de EJ-N3.15 y los datos de EJ-N2.12, en la revisión `aa7a889`.

No es una copia de la cadena de la guía 1. De dónde sale cada pieza:

| Pieza | De dónde |
| --- | --- |
| El código que escribe: dominio, caso de uso del alta, contexto, interceptor del autor | EJ-N3.15, referenciado por ruta relativa desde el proyecto de pruebas, sin copiarlo |
| El esquema: tablas, permisos del rol `tramos_aplicacion` sin `DELETE`, disparador `TR_Tramos_Trazabilidad` | `db/esquema.sql`, el script de las tres migraciones de EJ-N3.15 (Inicial, Bacheos y Trazabilidad), generado con `dotnet ef` sobre una copia (`db/generar-esquema.sh`, en [T-N5.4.3](#t-n5-4-3)) |
| Las cuentas: `tramos_duenio`, dueña de las tablas, y `tramos_app`, la de la aplicación, dentro del rol `tramos_aplicacion` | `db/20-cuentas.sh` ([T-N5.4.3](#t-n5-4-3)) |
| Las zonas y las rutas | El conjunto de datos de ejemplo, `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/sql/datos.sql`, montado por su ruta |
| La imagen de la base | `postgis/postgis:18-3.7`, la misma del sistema del caso con Compose ([U-N6.5](#u-n6-5)<!-- etapa 6 -->) |

La integración ID-1, el sistema del caso desde cero, parte de un paso anterior de la cadena, que todavía no tiene las columnas de fecha y autor; las suma en su incremento de identidad, I4.

La carpeta:

```text
EJ-N5.8-PostGIS-Cuenta-App/
├── compose.yaml                  la base y el contenedor de las pruebas (T-N5.4.3)
├── .env.example                  las variables; la copia con las claves va fuera del clon
├── .gitignore
├── EJ-N5.8-PostGIS-Cuenta-App.slnx
├── db/
│   ├── 20-cuentas.sh             las cuentas y los roles (T-N5.4.3)
│   ├── 30-esquema.sh             el esquema, aplicado como la dueña (T-N5.4.3)
│   ├── esquema.sql               el script de las migraciones de EJ-N3.15
│   └── generar-esquema.sh        cómo se vuelve a generar (T-N5.4.3)
├── pruebas/
│   ├── cuentas-y-permisos.sql    lo que la base dice de sus cuentas (T-N5.4.1)
│   └── sin-el-rol.sql            la falla provocada 2 (T-N5.4.2)
└── tests/EJ-N5.8.Tramos.PostGIS.Tests/
    ├── EJ-N5.8.Tramos.PostGIS.Tests.csproj, AutorFijo.cs, BaseDeLaPrueba.cs (T-N5.4.1)
    ├── LoQueLaCuentaDeLaAppNoPuedeTests.cs (T-N5.4.1)
    ├── EscriturasConLaCuentaDeLaAppTests.cs (T-N5.4.2)
    └── ConTestcontainers/BaseDeUnSoloUsoTests.cs (T-N5.4.3)
```

**Cómo se corre**, desde la carpeta del ejemplo. Primero se copia `.env.example` fuera del clon, por ejemplo a `../../../../pruebas.env` (al lado de la carpeta del repositorio), y se completan las tres claves. Después:

```bash
docker compose --env-file ../../../../pruebas.env up -d --wait db     # la base: vacía, con cuentas, esquema y datos
docker compose --env-file ../../../../pruebas.env exec -T db psql -U postgres -d tramos < pruebas/cuentas-y-permisos.sql
docker compose --env-file ../../../../pruebas.env run --rm pruebas    # las pruebas, con la cuenta tramos_app
docker compose --env-file ../../../../pruebas.env down -v             # todo abajo, también el volumen
```

La cuenta de la aplicación no borra, así que las pruebas no limpian lo que escriben: cada corrida empieza con una base nueva y termina con `down -v` ([T-N5.4.3](#t-n5-4-3)). Los contenedores y volúmenes de las salidas que siguen llevan el nombre del proyecto de Compose de esa corrida, `guias-g2a-n58-…`; en tu corrida llevan el tuyo. En los extractos, `[…]` marca líneas omitidas; la salida entera está en `SALIDA.md`.

**Temas.** [T-N5.4.1 Por qué base real](#t-n5-4-1) · [T-N5.4.2 Casos del Plan por alcance](#t-n5-4-2) · [T-N5.4.3 Aislar la base](#t-n5-4-3)

<a id="t-n5-4-1"></a>
### T-N5.4.1 Por qué base real

Marca PPS: esencial (con la cuenta de la aplicación) · Escenarios: E2, E4 · Ejemplos: EJ-N5.8 (AC, construido, con `SALIDA.md`; ver la apertura); EJ-N3.15 (AC, guía 1: ver [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->); EJ-N2.11 (AC, guía 1: ver [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer una regla que vive en la base y no en el código, a probarla contra el mismo motor que usa el sistema y a elegir con qué cuenta entra la prueba, porque la cuenta cambia lo que la base hace.

**Qué se necesita.** EJ-N5.8 con lo que pide la apertura y [U-N5.3](#u-n5-3).

Una parte de las reglas del caso no está en C#: está en la base. El disparador de la trazabilidad pone la fecha con el reloj del servidor y decide a quién le cree el autor; los permisos dicen qué puede hacer cada cuenta; la clave foránea no deja un bacheo sin tramo (`Caso-De-Estudio.md` §4.4). Ninguna prueba unitaria ni ningún doble ve esas reglas, porque no corren en el proceso de la prueba. Para verlas hace falta una prueba de integración que escriba en PostgreSQL con PostGIS, el motor del sistema, y que lea después lo que quedó. Y hace falta que entre con la cuenta de la aplicación: con la de administración, la mitad de esas reglas no se aplica y la prueba pasa igual. Este tema arma esa prueba y la ve fallar cambiando sólo la cuenta.

#### 2. Definición

**¿Cómo verifico lo que sólo la base sabe?**

**Respuesta: con una prueba de integración contra el mismo motor del sistema, PostgreSQL con PostGIS en un contenedor, que escribe como lo hace la aplicación y después lee con SQL lo que la base guardó.**

Resuelve la pregunta que el código no puede responder: qué hace la base con lo que le llega. El Plan de Trabajo de la PPS lo pide así: «Unitarias de las reglas y de integración contra PostgreSQL con PostGIS real, con la cuenta de cada vía, porque parte de las reglas viven en la base»<!-- etapa 6: PC:L237 -->. La guía de pruebas del laboratorio Lab-Documentos (*Panorama de pruebas automatizadas*, `PAN` en adelante; citada completa en «Fuentes») da la misma respuesta: «base real, salvo que sea imposible o que se quiera simular una falla», con la recomendación literal del equipo de EF Core: «We recommend that developers have good test coverage of their application running against their actual production database system» (`PAN` §5.1), es decir, buena cobertura contra el motor de producción. **Qué no es:** cambiar de motor para la prueba. SQLite en lugar de PostgreSQL es un doble, un *fake*, y «testing against SQLite does not guarantee the same results as against SQL Server» (`PAN` §5.1, citando a EF Core): no garantiza los mismos resultados, y en el caso no tiene el disparador, ni las cuentas, ni PostGIS. Tampoco es el repositorio falso de [T-N5.2.2](#t-n5-2-2), que sirve para probar el caso de uso sin base y no sustituye la base para lo que vive en ella.

```mermaid
flowchart LR
  subgraph P[Contenedor de las pruebas]
    T[Prueba NUnit] --> H[Caso de uso del alta<br/>interceptor del autor<br/>contexto de EF Core]
    T -->|SQL| L[Lectura de la fila]
  end
  H -->|cuenta tramos_app| B[(PostgreSQL con PostGIS<br/>rol tramos_aplicacion<br/>disparador de la fecha y del autor<br/>sin DELETE)]
  L -->|cuenta tramos_app| B
```

**¿Con qué usuario de PostgreSQL tiene que conectarse esa prueba para que lo que mide sea lo que vive la API?**

**Respuesta: con la cuenta de la aplicación, la misma con que escribe la API, dentro de su rol y sin privilegios de administración; nunca con el superusuario.**

Resuelve que la base decide por la cuenta. El disparador de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 --> le cree el autor a una cuenta sólo si pertenece al rol `tramos_aplicacion`, y a cualquier otra le pone su propio nombre; los permisos de la tabla dicen qué puede hacer. Si la prueba entra con otra cuenta, mide otra base. El Plan lo fija en su tabla de cuentas: la de la aplicación «lee y escribe según nivel; no toca geometría, no borra físicamente, no cambia estructura»<!-- etapa 6: PA:L262 -->. **Qué no es:** el autor. El autor es la persona de la sesión (`ana.carga`), que la API saca de la identidad ([T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->); la cuenta de la aplicación es una sola para todas las personas y es el usuario de PostgreSQL con que la API abre la conexión (el glosario del marco, sección 9, la define: «la cuenta de la base de datos con que escribe la API»). Tampoco es la cuenta de administración, `postgres`, que la imagen crea y que puede todo.

Tres términos de apoyo. **Superusuario:** la cuenta de PostgreSQL que saltea todos los controles de permisos; en la imagen, `postgres`. Para la función `pg_has_role`, que pregunta si una cuenta pertenece a un rol, el superusuario cuenta como miembro ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->; la falla provocada 1 lo muestra con los dos roles del caso: `en tramos_aplicacion: True; en tramos_duenio: True`). **Rol:** un grupo de permisos de la base ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->); una cuenta que entra al rol recibe sus permisos (`GRANT tramos_aplicacion TO tramos_app`). **SQLSTATE:** el código de cinco caracteres con que PostgreSQL clasifica un error; `42501` es `insufficient_privilege`, falta de permiso (documentación de PostgreSQL, apéndice A).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El tramo de HC-2 es lo que escriben las pruebas: la base le pone la fecha y le cree el autor a la cuenta de la aplicación. La sostiene HC-8, que el caso asigna a E1 y E2 ([Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->) | Ningún contexto cambia lo que la base hace con la fila |
| E2 | El bacheo de HC-5 entra con la misma cuenta, y la base le niega borrarlo igual que al tramo | C3 (alcance): en el compromiso, sólo con la cuenta de la aplicación |
| E3 | En los Bloques, la cuenta de técnico de QGIS no está en el rol de la aplicación: la base firma con su nombre | C3: es del Bloque 1; su prueba es EJ-N5.13 ([T-N5.4.2](#t-n5-4-2)) |
| E4 | La base de las pruebas se levanta desde cero, con las mismas cuentas y el mismo esquema que la del sistema | Cómo se aísla es de [T-N5.4.3](#t-n5-4-3) |
| E5, E6 | No aplica: la captura sin conexión y la revisión en oficina son de la extensión opcional y no escriben en esta base | — |
| E7 | No aplica: va antes del código | Los criterios que se prueban salen de HC-8 |

En C1 (el método) la prueba es la misma; cambia de dónde sale el caso: de la tarea 8 del Plan y de los criterios de la historia en el desarrollo tradicional, o de la matriz criterio → prueba de la spec en SDD, el desarrollo guiado por especificaciones (la guía 5, [U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

El paso del caso conducido es la trazabilidad de HC-8 sobre el alta de HC-2. Entra la base del sistema con el esquema de EJ-N3.15; sale una suite que dice con qué cuenta entró y qué le niega la base a esa cuenta, y que [U-N5.8](#u-n5-8) corre en cada integración.

**EJ-N5.8 (ver la apertura).** Este tema usa el proyecto de pruebas, lo que la base dice de sus cuentas, las cuatro pruebas de lo que la cuenta no puede hacer y la falla provocada 1.

**El proyecto de pruebas.** `tests/EJ-N5.8.Tramos.PostGIS.Tests/EJ-N5.8.Tramos.PostGIS.Tests.csproj`, completo. No referencia la API: referencia Infrastructure de EJ-N3.15, y con él Application, Domain, EF Core y el proveedor de PostgreSQL.

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.PostGIS.Tests</RootNamespace>
    <AssemblyName>Tramos.PostGIS.Tests</AssemblyName>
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
    <!-- Sólo para la variante opcional (ConTestcontainers/): una base por corrida, levantada desde la prueba. -->
    <PackageReference Include="Testcontainers.PostgreSql" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

  <!--
    Infrastructure de EJ-N3.15 (y con él Application, Domain, EF Core y el proveedor de PostgreSQL), por ruta relativa:
    las pruebas escriben con el caso de uso, el interceptor del autor y el contexto de la aplicación. No se copia.
  -->
  <ItemGroup>
    <ProjectReference Include="..\..\..\..\01-Clean\EJ-N3.15-Autor-Sin-Suplantacion\src\EJ-N3.15.Tramos.Infrastructure\EJ-N3.15.Tramos.Infrastructure.csproj" />
  </ItemGroup>

</Project>
```

La solución del ejemplo, `EJ-N5.8-PostGIS-Cuenta-App.slnx`, tiene sólo ese proyecto:

```xml
<Solution>
  <Folder Name="/tests/">
    <Project Path="tests/EJ-N5.8.Tramos.PostGIS.Tests/EJ-N5.8.Tramos.PostGIS.Tests.csproj" />
  </Folder>
</Solution>
```

**El autor de las pruebas.** `AutorFijo.cs`, completo. En la API el autor lo da la sesión; aquí no hay pedido ni sesión, y la prueba dice quién escribe con la misma interfaz, `IAutorActual`.

```csharp
using Tramos.Application;

namespace Tramos.PostGIS.Tests;

/// <summary>
/// El autor de las pruebas: un nombre de cuenta dado. En la API lo da la persona de la sesión (EJ-N3.15,
/// AutorDeLaSesion); aquí no hay pedido ni sesión, y la prueba dice quién escribe. Nombres ILUSTRATIVOS.
/// </summary>
public class AutorFijo(string nombreDeCuenta) : IAutorActual
{
    public string NombreDeCuenta { get; } = nombreDeCuenta;
}
```

**El ayudante de las pruebas.** `BaseDeLaPrueba.cs`, completo. Lee la variable propia de las pruebas con base (sin ella, `Assert.Ignore` deja las pruebas ignoradas, como en [U-N5.3](#u-n5-3)), arma el contexto de la aplicación con el interceptor del autor, da de alta un tramo con el caso de uso y sus adaptadores reales, y lee la hora de la base y las cuatro columnas de la trazabilidad con SQL, porque la API no las publica.

```csharp
using Microsoft.EntityFrameworkCore;
using Npgsql;
using Tramos.Application.AltaDeTramo;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;
using Tramos.Infrastructure.Persistence.Consultas;
using Tramos.Infrastructure.Persistence.Repositories;
using Tramos.Infrastructure.Persistence.Trazabilidad;

namespace Tramos.PostGIS.Tests;

/// <summary>
/// La base de las pruebas y las piezas de la aplicación con que se escribe en ella.
///
/// La conexión sale de la variable propia de las pruebas con base, ConnectionStrings__TramosPruebas, nunca de la de la
/// API. En compose.yaml apunta a la cuenta de la aplicación, tramos_app: la prueba escribe con la misma cuenta y los
/// mismos permisos que la API. Sin la variable, las pruebas quedan ignoradas, no fallan.
/// </summary>
public static class BaseDeLaPrueba
{
    public const string Variable = "ConnectionStrings__TramosPruebas";

    public static string Conexion()
    {
        var conexion = Environment.GetEnvironmentVariable(Variable) ?? "";
        if (conexion == "")
            Assert.Ignore($"Sin base: falta la variable {Variable}.");
        return conexion;
    }

    /// <summary>El contexto de la aplicación, con el interceptor que anota el autor: el que registra AddInfrastructure.</summary>
    public static TramosDbContext Contexto(string conexion, string autor) =>
        new(new DbContextOptionsBuilder<TramosDbContext>()
            .UseNpgsql(conexion)
            .AddInterceptors(new AutorInterceptor(new AutorFijo(autor)))
            .Options);

    /// <summary>El alta de un tramo por el caso de uso, con los adaptadores reales, como la hace la API.</summary>
    public static async Task<Guid> DarDeAltaAsync(string conexion, string autor, string codigo,
        decimal origenKm, decimal destinoKm, Superficie superficie = Superficie.Pavimentada)
    {
        await using var db = Contexto(conexion, autor);
        var alta = new AltaDeTramoHandler(new TramoRepository(db), new ConsultaDeRutas(db), new UnidadDeTrabajo(db));
        return await alta.Handle(new AltaDeTramoCommand(codigo, superficie, origenKm, destinoKm));
    }

    public static async Task<NpgsqlConnection> AbrirAsync(string conexion)
    {
        var c = new NpgsqlConnection(conexion);
        await c.OpenAsync();
        return c;
    }

    /// <summary>La hora del servidor de la base, en el instante en que se pregunta (clock_timestamp, no now()).</summary>
    public static async Task<DateTimeOffset> RelojDeLaBaseAsync(string conexion)
    {
        await using var c = await AbrirAsync(conexion);
        await using var cmd = new NpgsqlCommand("SELECT clock_timestamp()", c);
        await using var fila = await cmd.ExecuteReaderAsync();
        await fila.ReadAsync();
        // Npgsql entrega timestamptz como DateTime en UTC; se lee como DateTimeOffset para compararla con las columnas.
        return fila.GetFieldValue<DateTimeOffset>(0);
    }

    /// <summary>Las cuatro columnas de la trazabilidad del tramo, leídas con SQL: la API no las publica.</summary>
    public static async Task<Trazabilidad> TrazabilidadAsync(string conexion, string codigo)
    {
        await using var c = await AbrirAsync(conexion);
        await using var cmd = new NpgsqlCommand("""
            SELECT "AutorDelAlta", "FechaDeAlta", "AutorDeLaModificacion", "FechaDeModificacion"
            FROM "Tramos" WHERE "Codigo" = @codigo
            """, c);
        cmd.Parameters.AddWithValue("codigo", codigo);
        await using var fila = await cmd.ExecuteReaderAsync();
        if (!await fila.ReadAsync())
            throw new InvalidOperationException($"No hay ningún tramo {codigo} en la base.");
        return new Trazabilidad(fila.GetString(0), fila.GetFieldValue<DateTimeOffset>(1),
            fila.GetString(2), fila.GetFieldValue<DateTimeOffset>(3));
    }

    public static void Linea(string texto) => TestContext.Out.WriteLine(texto);
}

public record Trazabilidad(string AutorDelAlta, DateTimeOffset FechaDeAlta,
    string AutorDeLaModificacion, DateTimeOffset FechaDeModificacion)
{
    public override string ToString() =>
        $"AutorDelAlta = {AutorDelAlta}, FechaDeAlta = {FechaDeAlta:O}, " +
        $"AutorDeLaModificacion = {AutorDeLaModificacion}, FechaDeModificacion = {FechaDeModificacion:O}";
}
```

`RelojDeLaBaseAsync` pregunta la hora al servidor de la base, no a la computadora de la prueba. La prueba la toma antes y después del alta, cada vez en su propia conexión, y exige que la fecha guardada caiga entre las dos ([T-N5.4.2](#t-n5-4-2)).

**Lo que la base dice de sus cuentas.** Antes de las pruebas, una consulta con la cuenta de administración muestra quién entra, quién es superusuario, en qué rol está cada cuenta, qué puede hacer `tramos_app` con cada tabla y de quién es la tabla del disparador. `pruebas/cuentas-y-permisos.sql`, completo:

```sql
-- cuentas-y-permisos.sql · lo que la base dice de sus cuentas: quién entra, quién es superusuario, en qué rol está cada
-- una, qué puede hacer la cuenta de la aplicación con cada tabla y de quién son las tablas con disparador.
-- Se corre con la cuenta de administración, sobre la base levantada (la orden está en el README.md).
SELECT r.rolname AS cuenta, r.rolcanlogin AS entra, r.rolsuper AS superusuario,
       coalesce((SELECT string_agg(g.rolname, ', ') FROM pg_auth_members m JOIN pg_roles g ON g.oid = m.roleid
                 WHERE m.member = r.oid), '') AS en_los_roles
FROM pg_roles r WHERE r.rolname LIKE 'tramos%' ORDER BY 1;

SELECT t AS tabla, p AS permiso, has_table_privilege('tramos_app', format('%I', t), p) AS tramos_app
FROM unnest(ARRAY['Tramos', 'Bacheos']) t, unnest(ARRAY['SELECT', 'INSERT', 'UPDATE', 'DELETE']) p
ORDER BY 1, 2;

SELECT t.tgname AS disparador, t.tgrelid::regclass AS tabla, pg_get_userbyid(c.relowner) AS duenia_de_la_tabla
FROM pg_trigger t JOIN pg_class c ON c.oid = t.tgrelid WHERE NOT t.tgisinternal;
```

Con la base levantada (paso 3 de `SALIDA.md`), el paso 4:

```text
$ docker compose --env-file ../../../../pruebas.env exec -T db psql -U postgres -d tramos < pruebas/cuentas-y-permisos.sql
      cuenta       | entra | superusuario |   en_los_roles    
-------------------+-------+--------------+-------------------
 tramos_aplicacion | f     | f            | 
 tramos_app        | t     | f            | tramos_aplicacion
 tramos_duenio     | t     | f            | 
 tramos_qgis       | f     | f            | 
(4 rows)

  tabla  | permiso | tramos_app 
---------+---------+------------
 Bacheos | DELETE  | f
 Bacheos | INSERT  | t
 Bacheos | SELECT  | t
 Bacheos | UPDATE  | t
 Tramos  | DELETE  | f
 Tramos  | INSERT  | t
 Tramos  | SELECT  | t
 Tramos  | UPDATE  | t
(8 rows)

       disparador       |  tabla   | duenia_de_la_tabla 
------------------------+----------+--------------------
 layer_integrity_checks | layer    | postgres
 TR_Tramos_Trazabilidad | "Tramos" | tramos_duenio
(2 rows)

[rc=0]
```

Se lee así. `tramos_app` entra, no es superusuario y está en `tramos_aplicacion`; `tramos_aplicacion` y `tramos_qgis` no entran: son roles, no personas ni programas. `tramos_app` puede leer, dar de alta y modificar en las dos tablas, y no borrar. El disparador cuelga de una tabla de `tramos_duenio`, y sólo la dueña puede apagarlo. El otro, `layer_integrity_checks`, cuelga de la tabla `layer`, de `postgres`, y ninguna prueba lo toca.

**El disparador que decide.** Es el de [T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->, explicado allí línea por línea. Este es su tramo en `db/esquema.sql` (líneas 91 a 110), del que dependen las salidas de este capítulo:

```sql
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

`session_user` es la cuenta con que se abrió la conexión. Si esa cuenta no está en el rol de la aplicación, el autor que manda no cuenta y queda su nombre. La fecha, en cambio, la pone siempre: no depende de la cuenta.

**Lo que la cuenta no puede hacer.** `LoQueLaCuentaDeLaAppNoPuedeTests.cs`, completo. Cuatro casos de una misma prueba (`[TestCase]` repite la prueba con cada orden y le da un nombre). Cada intento va en su propia transacción, que no se confirma ([T-N5.4.3](#t-n5-4-3) explica por qué y su límite).

```csharp
using Npgsql;
using static Tramos.PostGIS.Tests.BaseDeLaPrueba;

namespace Tramos.PostGIS.Tests;

/// <summary>
/// Lo que la cuenta de la aplicación no puede hacer en la base, aunque el código lo intente: borrar, apagar el
/// disparador de la fecha y del autor, o actuar como la dueña de las tablas. Cada intento va en su transacción, que se
/// deshace siempre: si la cuenta pudiera, la prueba falla y la base no queda cambiada.
/// </summary>
[Category("Base")]
[NonParallelizable]
public class LoQueLaCuentaDeLaAppNoPuedeTests
{
    private string _conexion = "";

    [OneTimeSetUp]
    public async Task LeerLaConexionYDarDeAltaUnTramo()
    {
        _conexion = Conexion();
        await DarDeAltaAsync(_conexion, "ana.carga", "RN99990070", 0m, 6m);
    }

    [TestCase("""DELETE FROM "Tramos" WHERE "Codigo" = 'RN99990070'""", TestName = "No_borra_un_tramo")]
    [TestCase("""DELETE FROM "Bacheos" """, TestName = "No_borra_bacheos")]
    [TestCase("""ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Trazabilidad" """, TestName = "No_apaga_el_disparador_de_la_fecha_y_del_autor")]
    [TestCase("""SET ROLE tramos_duenio""", TestName = "No_actua_como_la_duenia_de_las_tablas")]
    public async Task La_base_rechaza_con_42501(string orden)
    {
        await using var c = await AbrirAsync(_conexion);
        await using var transaccion = await c.BeginTransactionAsync();
        await using var cmd = new NpgsqlCommand(orden, c, transaccion);

        try
        {
            var error = Assert.ThrowsAsync<PostgresException>(async () =>
                Linea($"{orden.Trim()} → la base lo aceptó: {await cmd.ExecuteNonQueryAsync()} filas (se deshace)"));
            if (error is not null)
                Linea($"{orden.Trim()} → SqlState {error.SqlState}: {error.MessageText}");

            Assert.That(error?.SqlState, Is.EqualTo(PostgresErrorCodes.InsufficientPrivilege)); // 42501
        }
        finally
        {
            // También cuando la base acepta y la aserción falla: el intento no se confirma nunca.
            await transaccion.RollbackAsync();
        }
    }
}
```

La prueba no se conforma con «dio error»: exige el código `42501`. Una tabla mal escrita o una sintaxis rota dan otro código, y la prueba queda en rojo. `[Category("Base")]` marca las pruebas que piden base, para que una corrida pueda separarlas ([U-N5.8](#u-n5-8)); `[NonParallelizable]` evita que corran a la vez dos que escriben en la misma base.

La primera prueba de la clase de escrituras, `La_prueba_escribe_con_la_cuenta_de_la_aplicacion_no_con_la_de_administracion` (el archivo entero va en [T-N5.4.2](#t-n5-4-2)), le pregunta a la base con qué cuenta entró y falla si es superusuario, si no está en `tramos_aplicacion` o si puede actuar como `tramos_duenio`. Es la que dice qué pasó cuando las demás dan resultados raros.

**La corrida en verde.** El paso 12b de `SALIDA.md`, con lo que importa a este tema:

```text
$ docker compose --env-file ../../../../pruebas.env run --rm pruebas
[…]
   NUnit3TestExecutor discovered 10 of 11 NUnit test cases using Current Discovery mode, Non-Explicit run
La_base_de_un_solo_uso_tiene_la_cuenta_de_la_aplicacion_en_su_rol: OneTimeSetUp: Variante opcional: levanta su propio contenedor desde la prueba y pide acceso a Docker.
  Skipped La_base_de_un_solo_uso_tiene_la_cuenta_de_la_aplicacion_en_su_rol [7 ms]
[…]
  Passed La_prueba_escribe_con_la_cuenta_de_la_aplicacion_no_con_la_de_administracion [10 ms]
  Standard Output Messages:
 Cuenta: tramos_app; superusuario: False; en tramos_aplicacion: True; en tramos_duenio: False
 PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5), PostGIS 3.7.0
[…]
  Passed No_borra_un_tramo [22 ms]
  Standard Output Messages:
 DELETE FROM "Tramos" WHERE "Codigo" = 'RN99990070' → SqlState 42501: permission denied for table Tramos


  Passed No_borra_bacheos [1 ms]
  Standard Output Messages:
 DELETE FROM "Bacheos" → SqlState 42501: permission denied for table Bacheos


  Passed No_apaga_el_disparador_de_la_fecha_y_del_autor [< 1 ms]
  Standard Output Messages:
 ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Trazabilidad" → SqlState 42501: must be owner of table Tramos


  Passed No_actua_como_la_duenia_de_las_tablas [< 1 ms]
  Standard Output Messages:
 SET ROLE tramos_duenio → SqlState 42501: permission denied to set role "tramos_duenio"
[…]
Test Run Successful.
Total tests: 10
     Passed: 10
 Total time: 4.7751 Seconds
[rc=0]
```

El caso ignorado es la variante opcional ([T-N5.4.3](#t-n5-4-3)): lleva `[Explicit]` y no corre si nadie la pide. Las cuatro negativas pasan porque la base rechazó cada orden con `42501`, cada una con su mensaje: sin permiso sobre la tabla, sólo la dueña puede cambiarla, no puede tomar el rol de la dueña.

**La falla provocada 1: la cuenta de administración.** Las mismas pruebas, sin tocar ningún archivo, con la variable apuntando a `postgres`. Sobre una base nueva, con la clave de `postgres` en la variable `POSTGRES_PASSWORD` de la terminal:

```bash
docker compose --env-file ../../../../pruebas.env up -d --wait db
docker compose --env-file ../../../../pruebas.env run --rm -e "ConnectionStrings__TramosPruebas=Host=db;Port=5432;Database=tramos;Username=postgres;Password=$POSTGRES_PASSWORD" pruebas
docker compose --env-file ../../../../pruebas.env down -v
```

El paso 7c de `SALIDA.md`:

```text
$ docker compose --env-file ../../../../pruebas.env run --rm -e "ConnectionStrings__TramosPruebas=Host=db;Port=5432;Database=tramos;Username=postgres;Password=$POSTGRES_PASSWORD" pruebas
[…]
Cuenta: postgres; superusuario: True; en tramos_aplicacion: True; en tramos_duenio: True
[…]
DELETE FROM "Tramos" WHERE "Codigo" = 'RN99990070' → la base lo aceptó: 1 filas (se deshace)

DELETE FROM "Bacheos" → la base lo aceptó: 1 filas (se deshace)

ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Trazabilidad" → la base lo aceptó: -1 filas (se deshace)
[…]
  Failed La_prueba_escribe_con_la_cuenta_de_la_aplicacion_no_con_la_de_administracion [75 ms]
  Error Message:
     la prueba se conecta con una cuenta de administración
Assert.That(superusuario, Is.False)
  Expected: False
  But was:  True
[…]
  Failed No_borra_un_tramo [17 ms]
  Error Message:
     Assert.That(caughtException, expression)
  Expected: <Npgsql.PostgresException>
  But was:  null
[…]
SET ROLE tramos_duenio → la base lo aceptó: -1 filas (se deshace)
[…]
Test Run Failed.
Total tests: 10
     Passed: 5
     Failed: 5
 Total time: 3.5448 Seconds
[rc=1]
```

El «(se deshace)» de esas líneas no lo dice la base: es texto fijo de la prueba (`La_base_rechaza_con_42501`), que se imprime antes de que la transacción se cierre. Lo que la base dijo es «la aceptó» y cuántas filas; qué pasa después con el intento se ve en [T-N5.4.3](#t-n5-4-3).

| Prueba | Con `tramos_app` (paso 5) | Con `postgres` (paso 7c) |
| --- | --- | --- |
| La cuenta: no superusuario, en el rol, no la dueña | verde | **rojo**: superusuario |
| No borra un tramo · No borra bacheos | verde (`42501`) | **rojo**: la base aceptó el `DELETE` (1 fila) |
| No apaga el disparador | verde (`42501`) | **rojo**: la base aceptó el `ALTER TABLE` |
| No actúa como la dueña | verde (`42501`) | **rojo**: la base aceptó el `SET ROLE` |
| Alta con autor y fecha del servidor · La fecha que manda quien escribe no cuenta · La modificación no reescribe el alta · El bacheo · El límite | verde | verde: **pasan igual** |

Lo que enseña está en la última fila. Con la cuenta de administración, las cinco pruebas de fecha y autor siguen en verde, porque `postgres`, para `pg_has_role`, está en el rol de la aplicación y el disparador le cree. Una suite que entra como administrador da verde y no midió los permisos: la base deja borrar, apagar el disparador y actuar como la dueña, y nadie se entera. Sólo la prueba de la cuenta y las cuatro negativas lo ven. Por eso la variable de las pruebas apunta a `tramos_app`, y por eso las pruebas de la API de [U-N5.3](#u-n5-3), que entran como `postgres`, no alcanzan para este tema.

**La regla de la fecha en rojo.** La prueba de la fecha no se pone en rojo con ninguna de las dos fallas provocadas del capítulo: la fecha no depende de la cuenta. La regla se vio fallar en la guía 1, en EJ-N2.11, apagando el disparador dentro de la prueba ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->).

#### 5. Preguntas guía

- ¿Qué tres cosas de EJ-N5.8 sabe sólo la base, y qué parte del esquema o de las cuentas decide cada una?
  *Pista:* el tramo del disparador y la salida de `cuentas-y-permisos.sql`, en la parte 4.
- Una compañera corre la suite con la cadena de `postgres` porque no tiene la otra clave, y ve cinco pruebas en verde y cinco en rojo. ¿Qué puede concluir de las cinco en verde, y qué no?
  *Pista:* la tabla de la falla provocada 1 y el párrafo que la sigue, en la parte 4.
- Si `No_borra_un_tramo` recibiera un error de otra clase, por ejemplo porque la tabla se escribió mal, ¿la prueba quedaría en verde?
  *Pista:* la última aserción de `La_base_rechaza_con_42501` y el término SQLSTATE, en la parte 2.
- ¿Por qué SQLite no puede responder la pregunta de este tema en el caso, aunque sea más rápido?
  *Pista:* el «Qué no es» del primer bloque de la parte 2 y `PAN` §5.1.
- ¿Qué falla provocada pondría en rojo la prueba de la fecha, y por qué ninguna de las dos del capítulo lo hace?
  *Pista:* el tramo del disparador, en la parte 4, y «La regla de la fecha en rojo».
- ¿Cuándo no aplica? Cuando la regla se responde con entrada y salida en el código: va unitaria ([U-N5.2](#u-n5-2)); o cuando la pregunta es qué responde la API: va en proceso ([U-N5.3](#u-n5-3)).
  *Pista:* la regla de [T-N5.1.4](#t-n5-1-4), «la capa más adentro donde puedo responder la pregunta».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La prueba de la base corre sobre SQLite «porque es más rápido» y el proyecto usa PostgreSQL | La prueba corre sobre PostgreSQL con PostGIS, en un contenedor con la imagen fija del sistema |
| La cadena de las pruebas usa `postgres` «porque anda» | La cadena usa la cuenta de la aplicación, y una prueba comprueba con qué cuenta entró |
| La prueba negativa pasa con cualquier excepción | La prueba exige el código `42501`, y muestra el mensaje de la base |
| La prueba confía en que el autor quedó porque el código lo puso | La prueba lee la fila con SQL después de escribir |
| Una suite en verde se da por buena sin mirar con qué cuenta corrió | La salida dice la cuenta, si es superusuario y si está en el rol |

**Antipatrones.**
- *El verde del administrador:* con `postgres`, las pruebas de fecha y autor pasan y los permisos no se miden (falla provocada 1).
- *Probar el disparador con un doble:* el disparador no corre fuera de la base.
- *La negativa que acepta cualquier error:* un `catch` general convierte una tabla mal escrita en un verde.
- *Leer lo escrito con la entidad en memoria:* lo que muestra es lo que mandó la aplicación, no lo que guardó la base.
- *Una prueba que nunca se vio en rojo.*

**Puntos clave.**
- Lo que vive en la base (fecha, autor, permisos) sólo lo prueba una prueba contra el motor real.
- La prueba entra con la cuenta de la aplicación, en su rol; con el superusuario, mide otra base.
- La prueba escribe como la aplicación y lee con SQL lo que quedó.
- Cada negativa exige su código, `42501`, y cada prueba se vio en rojo una vez, o se dice por qué no.

#### 7. Anexo

La prueba contra la base real es el artefacto de este tema. Comentada, por partes:

| Parte de la prueba | Pregunta que la guía |
| --- | --- |
| El motor | ¿Es el del sistema, con su versión y su imagen fija? |
| La cuenta | ¿Con qué cuenta entra? ¿Es la de la aplicación, en su rol, sin privilegios de administración? ¿Alguna prueba lo comprueba? |
| La variable | ¿La cadena sale de una variable propia de las pruebas, y no de la de la aplicación? ¿Qué pasa si falta? |
| La escritura | ¿Escribe como la aplicación (caso de uso, interceptor, contexto) o con SQL, y por qué? |
| La lectura | ¿Lee con SQL lo que la base guardó, después de escribir? |
| La negativa | ¿Qué orden intenta, en qué transacción, y qué código exige? |
| La falla provocada | ¿Qué cambio la pone en rojo: otra cuenta, otro rol, otro esquema? ¿Se anotó? |

**Lista de verificación.**
- [ ] La base es PostgreSQL con PostGIS, con la imagen fija del sistema.
- [ ] La cadena de las pruebas es propia y entra con la cuenta de la aplicación.
- [ ] Una prueba comprueba la cuenta: no superusuario, en su rol, sin el rol de la dueña.
- [ ] Lo escrito se lee con SQL, no con la entidad en memoria.
- [ ] Cada prueba negativa exige `42501` y deshace su intento.
- [ ] Las pruebas que piden base llevan su categoría.
- [ ] La suite se vio en rojo con otra cuenta, y la salida lo muestra.

**Fuentes.**
- `PAN`: *Panorama de pruebas automatizadas*, del repositorio público `hdcm-dev/Lab-Documentos`, `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`, §5.1, en la revisión `82b2fe1` (2026-09-28). Su cita de EF Core sale de Microsoft Learn, [*Choosing a testing strategy*](https://learn.microsoft.com/en-us/ef/core/testing/choosing-a-testing-strategy), según la bibliografía de `PAN` (§10, fila 3); esta guía la toma de `PAN` y no la volvió a abrir.
- PostgreSQL, [*Appendix A. PostgreSQL Error Codes*](https://www.postgresql.org/docs/18/errcodes-appendix.html), documentación de la versión 18: «42501 insufficient_privilege».
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`, con su `SALIDA.md` (corrida del 2026-12-09); `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/` y `EJ-N2.12-Volcado-Y-Restauracion/`, en `aa7a889`; `01-Marco-De-Referencia/Marco-De-Referencia.md`, secciones 4 y 9.
- Consultadas el 2026-12-09.

<a id="t-n5-4-2"></a>
### T-N5.4.2 Casos del Plan por alcance

Marca PPS: esencial (las escrituras del tramo y del bacheo con la cuenta de la aplicación) · complementario (técnico, QGIS, provincia, código repetido, tramo incompleto y consulta, en los Bloques 1 y 2) · Escenarios: E2, E4; E3 en los Bloques · Ejemplos: EJ-N5.8 (ver la apertura); EJ-N3.15 (AC, guía 1: ver [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->); EJ-N5.13 (AC, construido, complementario, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A sacar de la tarea de pruebas del Plan los casos que van en el compromiso y los que van en los Bloques, a escribir los del compromiso contra la base con la cuenta de la aplicación y a ver en rojo las pruebas de autor con una falla que compila y no da ningún error.

**Qué se necesita.** [T-N5.4.1](#t-n5-4-1) y las historias HC-2, HC-5 y HC-8 del [Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->.

La tarea 8 del Plan de Trabajo de la PPS enumera las pruebas contra la base de todas las vías, y dice cuáles van primero. Al compromiso le tocan las escrituras del tramo y del bacheo con la cuenta de la aplicación, con la fecha, el autor y el rechazo de la suplantación por esa vía; el resto (las otras cuentas, QGIS, la geometría, el código repetido, el tramo incompleto, la consulta) va a los Bloques. Este tema escribe los casos del compromiso, dice cuál de los criterios de HC-8 todavía no se puede probar y muestra los casos de los Bloques en un ejemplo complementario, EJ-N5.13. La suplantación se reparte entre la API y la base, y el tema muestra qué parte le toca a cada una.

#### 2. Definición

**Pregunta: la de [T-N5.4.1](#t-n5-4-1).** ¿Cómo verifico lo que sólo la base sabe?

**Respuesta: en el compromiso, con las escrituras del tramo y del bacheo hechas con la cuenta de la aplicación, que comprueban la fecha, el autor y el rechazo de la suplantación por esa vía; los casos de las demás cuentas y de las reglas espaciales, en los Bloques 1 y 2.**

Resuelve el alcance: qué casos de base se escriben en el compromiso y cuáles después. El Plan los reparte en su tarea 8: «En el compromiso, las de las escrituras del tramo y del bacheo con la cuenta de la aplicación, incluidos la fecha, el autor y el rechazo de la suplantación por esa vía; las demás, en los Bloques 1 y 2»<!-- etapa 6: FPT:L754-L756 -->. Las demás son las de la misma lista: «lo que la cuenta de técnico no puede modificar ni borrar; que la aplicación no pisa una corrección hecha desde QGIS; el rechazo de una geometría fuera de la provincia y de un código repetido dentro de la ruta; el tramo incompleto; y la prueba de acceso de consulta sobre toda la base»<!-- etapa 6: FPT:L752-L754 -->. La geometría no entra antes porque el primer incremento es «sin datos espaciales»<!-- etapa 6: FPT:L616 -->. **Qué no es:** la lista entera de la tarea 8 en el compromiso, ni un caso por cada fila de la matriz nivel × operación, que se prueba en la API ([U-N5.3](#u-n5-3)). Es el contexto C3 del marco: el alcance cambia cuántos casos hay, no cómo se escribe cada uno.

**¿Qué parte de «nadie registra a nombre de otro» le toca a la base, y qué parte a la aplicación?**

**Respuesta: la aplicación pone el autor de la sesión y no el del pedido; la base le cree ese autor sólo a una cuenta del rol de la aplicación, firma con su propio nombre a cualquier otra, no deja reescribir el autor ni la fecha del alta, y no deja a la cuenta apagar esa regla.**

Resuelve dónde se prueba cada mitad. El criterio 2 de HC-8 («Dado un pedido de alta que trae en el cuerpo otro autor, cuando se guarda, entonces el autor que queda es el de la identidad, no el del cuerpo») es de la API: lo prueba EJ-N3.15, en proceso ([T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->). La base no sabe quién está frente a la pantalla: con la cuenta de la aplicación guarda el autor que le mandan (el límite de EJ-N5.8). Lo que sí cuida la base, y sólo la base lo prueba, es que la fecha sea la suya, que el alta no se reescriba y que la cuenta no pueda saltear esas reglas. **Qué no es:** una sola prueba que demuestre todo. Probar el autor sólo en la API deja sin medir lo que pasa si la cuenta pierde su rol (la falla provocada 2), y probarlo sólo en la base deja sin medir de dónde saca la API el autor.

```mermaid
flowchart LR
  S[Sesión: ana.carga] --> A[API: el autor sale<br/>de la identidad<br/>EJ-N3.15]
  C[Cuerpo del pedido:<br/>otro autor] -. no cuenta .-> A
  A -->|tramos_app, en el rol| B[(Base: cree el autor,<br/>pone la fecha,<br/>no deja reescribir el alta<br/>EJ-N5.8)]
  Q[Otra cuenta, fuera del rol] -->|firma con su nombre| B
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo de HC-2, con la fecha y el autor de HC-8 | C3 (alcance): en el compromiso, con la cuenta de la aplicación |
| E2 | El alta del bacheo de HC-5, con la misma cuenta | C3: la fecha y el autor del bacheo (criterio 4 de HC-8) todavía no tienen columnas en la cadena |
| E3 | Los casos de la cuenta de técnico y de QGIS (el técnico no borra; la aplicación no pisa su corrección) | C3: son del Bloque 1, en EJ-N5.13 |
| E4 | Los casos corren contra la base levantada desde cero | El aislamiento es de [T-N5.4.3](#t-n5-4-3) |
| E5, E6 | No aplica: extensión opcional; no escriben en esta base | — |
| E7 | No aplica: va antes del código; de ahí salen los criterios | — |

C5 (estado de carga del dato) entra con el tramo incompleto del Bloque 2 (I7): un tramo al que le falta un dato no prueba que falte la función, y su caso es de EJ-N5.13. En C1 los casos son los mismos; en SDD salen de la matriz de la spec ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

El paso del caso conducido es HC-8 sobre HC-2 y HC-5: la persona de carga da de alta un tramo y un bacheo, y el organismo quiere saber quién y cuándo, sin que nadie firme por otro. Entra la suite de [T-N5.4.1](#t-n5-4-1); sale la parte de base de la prueba de aceptación de HC-8, que [U-N5.6](#u-n5-6) traza criterio por criterio.

**EJ-N5.8 (ver la apertura).** Este tema usa sus escrituras y la falla provocada 2. Los casos, contra los criterios:

| Criterio | Prueba de EJ-N5.8 | Qué afirma | La pone en rojo |
| --- | --- | --- | --- |
| HC-8, 1: el alta guarda como autor el nombre de usuario de la persona (`ana.carga`) y la fecha del servidor | `El_alta_del_tramo_guarda_el_autor_de_la_identidad_y_la_fecha_del_servidor` | autor `ana.carga`; la fecha, entre dos lecturas del reloj de la base | falla 2 |
| HC-8, 1: la fecha la pone el servidor, «nunca quien carga» (diccionario, [Caso de estudio, §4.5](#cde-diccionario)<!-- etapa 6 -->) | `La_fecha_que_manda_quien_escribe_no_cuenta_la_pone_la_base` | un `INSERT` con 2000-01-01 guarda la hora de la base | ninguna de las dos ([T-N5.4.1](#t-n5-4-1)) |
| HC-8, 2: el autor del cuerpo no cuenta | en la API, EJ-N3.15; en la base, `Limite_con_la_cuenta_de_la_aplicacion_la_base_guarda_el_autor_que_le_mandan` | documenta el límite (la base le cree a la cuenta del rol); no verifica el criterio, que cubre EJ-N3.15 | falla 2 |
| HC-8, 3, en la base: la modificación deja su fecha y su autor, sin tocar los del alta | `Una_modificacion_no_reescribe_ni_el_autor_ni_la_fecha_del_alta` | un `UPDATE` que intenta firmar el alta deja el autor y la fecha del alta como estaban | falla 2 |
| HC-5, 1: el bacheo queda detectado y colgado de su tramo | `El_alta_de_un_bacheo_con_la_cuenta_de_la_aplicacion_queda_detectado_y_colgado_del_tramo` | estado 1 (Detectado), tramo `RN99990020` | falla 2 |
| HC-8, 4: el bacheo guarda su autor y su fecha | ninguna | la tabla `Bacheos` no tiene esas columnas en este paso de la cadena | — |
| Plan, cuenta de la aplicación: no borra, no cambia estructura | las cuatro de [T-N5.4.1](#t-n5-4-1) | `42501` | falla 1 |

**Las escrituras.** `EscriturasConLaCuentaDeLaAppTests.cs`, completo. Cada prueba escribe un tramo con su propio código (`RN99990020` a `RN99990060`, ILUSTRATIVOS): la cuenta no borra, y la base tiene que estar recién levantada. El alta del tramo pasa por el caso de uso (`DarDeAltaAsync`, en [T-N5.4.1](#t-n5-4-1)); la fecha y la modificación se escriben con SQL, como lo haría un error en el código o un programa que no pasa por EF Core.

```csharp
using Npgsql;
using Tramos.Domain;
using static Tramos.PostGIS.Tests.BaseDeLaPrueba;

namespace Tramos.PostGIS.Tests;

/// <summary>
/// Las escrituras del tramo y del bacheo contra PostGIS real, con la cuenta de la aplicación: lo que sólo la base sabe
/// de la fecha y del autor. Cada prueba escribe un tramo con su propio código; la cuenta de la aplicación no borra, así
/// que la base tiene que estar recién levantada (compose.yaml: down -v al terminar).
/// </summary>
[Category("Base")]
[NonParallelizable]
public class EscriturasConLaCuentaDeLaAppTests
{
    private string _conexion = "";

    [OneTimeSetUp]
    public void LeerLaConexion() => _conexion = Conexion();

    [Test]
    public async Task La_prueba_escribe_con_la_cuenta_de_la_aplicacion_no_con_la_de_administracion()
    {
        await using var c = await AbrirAsync(_conexion);
        await using var cmd = new NpgsqlCommand("""
            SELECT session_user, r.rolsuper,
                   pg_has_role(session_user, 'tramos_aplicacion', 'MEMBER'),
                   pg_has_role(session_user, 'tramos_duenio', 'MEMBER'),
                   current_setting('server_version'), postgis_lib_version()
            FROM pg_roles r WHERE r.rolname = session_user
            """, c);
        await using var fila = await cmd.ExecuteReaderAsync();
        await fila.ReadAsync();
        var cuenta = fila.GetString(0);
        var superusuario = fila.GetBoolean(1);
        var enElRolDeLaAplicacion = fila.GetBoolean(2);
        var enElRolDeLaDuenia = fila.GetBoolean(3);
        Linea($"Cuenta: {cuenta}; superusuario: {superusuario}; en tramos_aplicacion: {enElRolDeLaAplicacion}; " +
              $"en tramos_duenio: {enElRolDeLaDuenia}");
        Linea($"PostgreSQL {fila.GetString(4)}, PostGIS {fila.GetString(5)}");

        Assert.That(superusuario, Is.False, "la prueba se conecta con una cuenta de administración");
        Assert.That(enElRolDeLaAplicacion, Is.True, "la cuenta no está en el rol de la aplicación");
        Assert.That(enElRolDeLaDuenia, Is.False, "la cuenta puede actuar como la dueña de las tablas");
    }

    [Test]
    public async Task El_alta_del_tramo_guarda_el_autor_de_la_identidad_y_la_fecha_del_servidor()
    {
        var antes = await RelojDeLaBaseAsync(_conexion);
        await DarDeAltaAsync(_conexion, "ana.carga", "RN99990030", 0m, 12.5m);
        var despues = await RelojDeLaBaseAsync(_conexion);

        var t = await TrazabilidadAsync(_conexion, "RN99990030");
        Linea($"Reloj de la base antes del alta:   {antes:O}");
        Linea($"RN99990030 en la base: {t}");
        Linea($"Reloj de la base después del alta: {despues:O}");

        Assert.That(t.AutorDelAlta, Is.EqualTo("ana.carga"));
        Assert.That(t.AutorDeLaModificacion, Is.EqualTo("ana.carga"));
        Assert.That(t.FechaDeAlta, Is.InRange(antes, despues));
        Assert.That(t.FechaDeModificacion, Is.EqualTo(t.FechaDeAlta));
    }

    [Test]
    public async Task La_fecha_que_manda_quien_escribe_no_cuenta_la_pone_la_base()
    {
        // Una fila escrita con SQL por la cuenta de la aplicación, con las fechas en el INSERT: como lo haría un error en
        // el código, o un programa que no pasa por EF Core.
        var antes = await RelojDeLaBaseAsync(_conexion);
        await using (var c = await AbrirAsync(_conexion))
        await using (var cmd = new NpgsqlCommand("""
            INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo",
                                  "AutorDelAlta", "AutorDeLaModificacion", "FechaDeAlta", "FechaDeModificacion")
            VALUES (@id, 'RN99990040', 1, 0, 8, 'RN9999', 'ana.carga', 'ana.carga',
                    '2000-01-01T00:00:00Z', '2000-01-01T00:00:00Z')
            """, c))
        {
            cmd.Parameters.AddWithValue("id", Guid.NewGuid());
            Linea($"INSERT con FechaDeAlta = 2000-01-01: {await cmd.ExecuteNonQueryAsync()} fila");
        }
        var despues = await RelojDeLaBaseAsync(_conexion);

        var t = await TrazabilidadAsync(_conexion, "RN99990040");
        Linea($"RN99990040 en la base: {t}");

        Assert.That(t.FechaDeAlta, Is.InRange(antes, despues));
        Assert.That(t.FechaDeModificacion, Is.InRange(antes, despues));
    }

    [Test]
    public async Task Una_modificacion_no_reescribe_ni_el_autor_ni_la_fecha_del_alta()
    {
        await DarDeAltaAsync(_conexion, "ana.carga", "RN99990050", 0m, 10m);
        var alta = await TrazabilidadAsync(_conexion, "RN99990050");
        Linea($"Después del alta:         {alta}");

        // Otra persona de carga modifica el tramo y, en la misma orden, intenta firmar el alta y cambiar su fecha.
        await using (var c = await AbrirAsync(_conexion))
        await using (var cmd = new NpgsqlCommand("""
            UPDATE "Tramos"
            SET "ProgresivaDestinoKm" = 11, "AutorDeLaModificacion" = 'beto.carga',
                "AutorDelAlta" = 'beto.carga', "FechaDeAlta" = '2000-01-01T00:00:00Z'
            WHERE "Codigo" = 'RN99990050'
            """, c))
            Linea($"UPDATE que también trae AutorDelAlta y FechaDeAlta: {await cmd.ExecuteNonQueryAsync()} fila");

        var t = await TrazabilidadAsync(_conexion, "RN99990050");
        Linea($"Después de la modificación: {t}");

        Assert.That(t.AutorDelAlta, Is.EqualTo("ana.carga"));
        Assert.That(t.FechaDeAlta, Is.EqualTo(alta.FechaDeAlta));
        Assert.That(t.AutorDeLaModificacion, Is.EqualTo("beto.carga"));
        Assert.That(t.FechaDeModificacion, Is.GreaterThan(alta.FechaDeModificacion));
    }

    [Test]
    public async Task El_alta_de_un_bacheo_con_la_cuenta_de_la_aplicacion_queda_detectado_y_colgado_del_tramo()
    {
        // HC-5: el tramo RN99990020, de 0 a 12,5 km; un bacheo en el km 3,25 con 1,80 m².
        var tramoId = await DarDeAltaAsync(_conexion, "ana.carga", "RN99990020", 0m, 12.5m);
        Guid bacheoId;
        await using (var db = Contexto(_conexion, "ana.carga"))
        {
            var tramo = await db.Tramos.FindAsync(tramoId);
            var bacheo = Bacheo.Crear(tramo!, 3.25m, 1.80m);
            db.Bacheos.Add(bacheo);
            Linea($"SaveChangesAsync del bacheo: {await db.SaveChangesAsync()} fila");
            bacheoId = bacheo.Id;
        }

        await using var c = await AbrirAsync(_conexion);
        await using (var cmd = new NpgsqlCommand("""
            SELECT t."Codigo", b."ProgresivaKm", b."AreaM2", b."Estado"
            FROM "Bacheos" b JOIN "Tramos" t ON t."Id" = b."TramoId" WHERE b."Id" = @id
            """, c))
        {
            cmd.Parameters.AddWithValue("id", bacheoId);
            await using var fila = await cmd.ExecuteReaderAsync();
            Assert.That(await fila.ReadAsync(), Is.True);
            Linea($"En la base: tramo {fila.GetString(0)}, km {fila.GetDecimal(1)}, {fila.GetDecimal(2)} m², " +
                  $"estado {fila.GetInt32(3)} ({(EstadoDeBacheo)fila.GetInt32(3)})");
            Assert.That(fila.GetString(0), Is.EqualTo("RN99990020"));
            Assert.That(fila.GetInt32(3), Is.EqualTo((int)EstadoDeBacheo.Detectado));
        }

        // Lo que la tabla del bacheo guarda en este paso de la cadena: todavía sin fecha ni autor (HC-8, el bacheo).
        await using (var cmd = new NpgsqlCommand("""
            SELECT string_agg(column_name, ', ' ORDER BY ordinal_position)
            FROM information_schema.columns WHERE table_name = 'Bacheos'
            """, c))
            Linea($"Columnas de Bacheos: {await cmd.ExecuteScalarAsync()}");
    }

    [Test]
    public async Task Limite_con_la_cuenta_de_la_aplicacion_la_base_guarda_el_autor_que_le_mandan()
    {
        // La base cree el autor que manda una cuenta del rol de la aplicación: no puede saber quién está frente a la
        // pantalla. Que ese autor sea el de la sesión lo cuida la API (EJ-N3.15), no la base.
        await using (var c = await AbrirAsync(_conexion))
        await using (var cmd = new NpgsqlCommand("""
            INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo",
                                  "AutorDelAlta", "AutorDeLaModificacion")
            VALUES (@id, 'RN99990060', 2, 0, 4, 'RN9999', 'otra.persona', 'otra.persona')
            """, c))
        {
            cmd.Parameters.AddWithValue("id", Guid.NewGuid());
            await cmd.ExecuteNonQueryAsync();
        }

        var t = await TrazabilidadAsync(_conexion, "RN99990060");
        Linea($"RN99990060, escrito por tramos_app con el autor «otra.persona»: {t}");
        Assert.That(t.AutorDelAlta, Is.EqualTo("otra.persona"));
    }
}
```

`[OneTimeSetUp]` corre una vez antes de las pruebas de la clase; aquí lee la variable. `Is.InRange(antes, despues)` exige que la fecha guardada caiga entre las dos lecturas del reloj de la base: no compara con el reloj de la computadora de la prueba.

**La corrida en verde.** El paso 5 de `SALIDA.md`, con las escrituras:

```text
$ docker compose --env-file ../../../../pruebas.env run --rm pruebas
[…]
  Passed El_alta_de_un_bacheo_con_la_cuenta_de_la_aplicacion_queda_detectado_y_colgado_del_tramo [3 s]
  Standard Output Messages:
 SaveChangesAsync del bacheo: 1 fila
 En la base: tramo RN99990020, km 3.250, 1.80 m², estado 1 (Detectado)
 Columnas de Bacheos: Id, TramoId, ProgresivaKm, AreaM2, Estado
[…]
  Passed El_alta_del_tramo_guarda_el_autor_de_la_identidad_y_la_fecha_del_servidor [24 ms]
  Standard Output Messages:
 Reloj de la base antes del alta:   2026-12-09T14:30:31.6672480+00:00
 RN99990030 en la base: AutorDelAlta = ana.carga, FechaDeAlta = 2026-12-09T14:30:31.6797440+00:00, AutorDeLaModificacion = ana.carga, FechaDeModificacion = 2026-12-09T14:30:31.6797440+00:00
 Reloj de la base después del alta: 2026-12-09T14:30:31.6812590+00:00


  Passed La_fecha_que_manda_quien_escribe_no_cuenta_la_pone_la_base [6 ms]
  Standard Output Messages:
 INSERT con FechaDeAlta = 2000-01-01: 1 fila
 RN99990040 en la base: AutorDelAlta = ana.carga, FechaDeAlta = 2026-12-09T14:30:31.6928290+00:00, AutorDeLaModificacion = ana.carga, FechaDeModificacion = 2026-12-09T14:30:31.6928290+00:00
[…]
  Passed Limite_con_la_cuenta_de_la_aplicacion_la_base_guarda_el_autor_que_le_mandan [2 ms]
  Standard Output Messages:
 RN99990060, escrito por tramos_app con el autor «otra.persona»: AutorDelAlta = otra.persona, FechaDeAlta = 2026-12-09T14:30:31.7094620+00:00, AutorDeLaModificacion = otra.persona, FechaDeModificacion = 2026-12-09T14:30:31.7094620+00:00


  Passed Una_modificacion_no_reescribe_ni_el_autor_ni_la_fecha_del_alta [10 ms]
  Standard Output Messages:
 Después del alta:         AutorDelAlta = ana.carga, FechaDeAlta = 2026-12-09T14:30:31.7164890+00:00, AutorDeLaModificacion = ana.carga, FechaDeModificacion = 2026-12-09T14:30:31.7164890+00:00
 UPDATE que también trae AutorDelAlta y FechaDeAlta: 1 fila
 Después de la modificación: AutorDelAlta = ana.carga, FechaDeAlta = 2026-12-09T14:30:31.7164890+00:00, AutorDeLaModificacion = beto.carga, FechaDeModificacion = 2026-12-09T14:30:31.7192970+00:00
[…]
Test Run Successful.
Total tests: 10
     Passed: 10
 Total time: 4.9910 Seconds
[rc=0]
```

Se lee así. El alta de `RN99990030` guarda `ana.carga` y una fecha entre las dos lecturas del reloj. `RN99990040` se escribió con fecha del año 2000 y quedó con la hora de la base. Después del `UPDATE` que intentó firmar el alta como `beto.carga` y llevar su fecha al 2000, el alta de `RN99990050` sigue de `ana.carga` con su fecha, y sólo la modificación cambió: `beto.carga`, con una fecha posterior. El bacheo queda en el km 3,25, con 1,80 m², detectado. Y el límite: con la cuenta de la aplicación, `RN99990060` quedó a nombre de `otra.persona`, el autor que se mandó. La última línea del bacheo dice qué columnas tiene `Bacheos` en este paso: ninguna de fecha ni de autor.

**La falla provocada 2: la cuenta sin su rol.** Los mismos permisos de tabla, dados a la cuenta uno por uno en lugar de por el rol. Es el error de quien suma la fecha y el autor a una base que ya daba permisos tabla por tabla: compila, escribe y no da ningún error. `pruebas/sin-el-rol.sql`, completo:

```sql
-- sin-el-rol.sql · la falla provocada 2 (SALIDA.md): la cuenta de la aplicación con los permisos sueltos que le da
-- hoy la base del sistema (ID-1, db/30-esquema.sh) en lugar del rol tramos_aplicacion. Se corre con la cuenta de
-- administración, sobre la base ya levantada, y se deshace con «down -v».
REVOKE tramos_aplicacion FROM tramos_app;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO tramos_app;
GRANT INSERT, UPDATE ON "Tramos" TO tramos_app;
SELECT r.rolname AS cuenta,
       pg_has_role('tramos_app', 'tramos_aplicacion', 'MEMBER') AS en_el_rol_de_la_aplicacion,
       has_table_privilege('tramos_app', '"Tramos"', 'INSERT') AS inserta_tramos,
       has_table_privilege('tramos_app', '"Bacheos"', 'INSERT') AS inserta_bacheos
FROM pg_roles r WHERE r.rolname = 'tramos_app';
```

Sobre una base nueva, sin tocar ningún archivo del repositorio:

```bash
docker compose --env-file ../../../../pruebas.env up -d --wait db
docker compose --env-file ../../../../pruebas.env exec -T db psql -U postgres -d tramos -v ON_ERROR_STOP=1 < pruebas/sin-el-rol.sql
docker compose --env-file ../../../../pruebas.env run --rm pruebas
docker compose --env-file ../../../../pruebas.env down -v
```

El paso 8 de `SALIDA.md`:

```text
$ docker compose --env-file ../../../../pruebas.env exec -T db psql -U postgres -d tramos -v ON_ERROR_STOP=1 < pruebas/sin-el-rol.sql
REVOKE ROLE
GRANT
GRANT
   cuenta   | en_el_rol_de_la_aplicacion | inserta_tramos | inserta_bacheos 
------------+----------------------------+----------------+-----------------
 tramos_app | f                          | t              | f
(1 row)

[rc=0]
$ docker compose --env-file ../../../../pruebas.env run --rm pruebas
[…]
  Failed El_alta_de_un_bacheo_con_la_cuenta_de_la_aplicacion_queda_detectado_y_colgado_del_tramo [3 s]
  Error Message:
   Microsoft.EntityFrameworkCore.DbUpdateException : An error occurred while saving the entity changes. See the inner exception for details.
  ----> Npgsql.PostgresException : 42501: permission denied for table Bacheos
[…]
Reloj de la base antes del alta:   2026-12-09T14:38:30.6541650+00:00
RN99990030 en la base: AutorDelAlta = tramos_app, FechaDeAlta = 2026-12-09T14:38:30.7020560+00:00, AutorDeLaModificacion = tramos_app, FechaDeModificacion = 2026-12-09T14:38:30.7020560+00:00
Reloj de la base después del alta: 2026-12-09T14:38:30.7036960+00:00

INSERT con FechaDeAlta = 2000-01-01: 1 fila
RN99990040 en la base: AutorDelAlta = tramos_app, FechaDeAlta = 2026-12-09T14:38:30.7441300+00:00, AutorDeLaModificacion = tramos_app, FechaDeModificacion = 2026-12-09T14:38:30.7441300+00:00

Cuenta: tramos_app; superusuario: False; en tramos_aplicacion: False; en tramos_duenio: False
PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5), PostGIS 3.7.0

RN99990060, escrito por tramos_app con el autor «otra.persona»: AutorDelAlta = tramos_app, FechaDeAlta = 2026-12-09T14:38:30.7656380+00:00, AutorDeLaModificacion = tramos_app, FechaDeModificacion = 2026-12-09T14:38:30.7656380+00:00

Después del alta:         AutorDelAlta = tramos_app, FechaDeAlta = 2026-12-09T14:38:30.7752920+00:00, AutorDeLaModificacion = tramos_app, FechaDeModificacion = 2026-12-09T14:38:30.7752920+00:00
UPDATE que también trae AutorDelAlta y FechaDeAlta: 1 fila
Después de la modificación: AutorDelAlta = tramos_app, FechaDeAlta = 2026-12-09T14:38:30.7752920+00:00, AutorDeLaModificacion = tramos_app, FechaDeModificacion = 2026-12-09T14:38:30.7766550+00:00
[…]
  Failed El_alta_del_tramo_guarda_el_autor_de_la_identidad_y_la_fecha_del_servidor [91 ms]
  Error Message:
     Assert.That(t.AutorDelAlta, Is.EqualTo("ana.carga"))
  Expected string length 9 but was 10. Strings differ at index 0.
  Expected: "ana.carga"
  But was:  "tramos_app"
[…]
  Failed La_prueba_escribe_con_la_cuenta_de_la_aplicacion_no_con_la_de_administracion [15 ms]
  Error Message:
     la cuenta no está en el rol de la aplicación
Assert.That(enElRolDeLaAplicacion, Is.True)
  Expected: True
  But was:  False
[…]
  Failed Limite_con_la_cuenta_de_la_aplicacion_la_base_guarda_el_autor_que_le_mandan [7 ms]
  Error Message:
     Assert.That(t.AutorDelAlta, Is.EqualTo("otra.persona"))
  Expected string length 12 but was 10. Strings differ at index 0.
  Expected: "otra.persona"
  But was:  "tramos_app"
[…]
  Failed Una_modificacion_no_reescribe_ni_el_autor_ni_la_fecha_del_alta [8 ms]
  Error Message:
     Assert.That(t.AutorDelAlta, Is.EqualTo("ana.carga"))
  Expected string length 9 but was 10. Strings differ at index 0.
  Expected: "ana.carga"
  But was:  "tramos_app"
[…]
Test Run Failed.
Total tests: 10
     Passed: 5
     Failed: 5
 Total time: 5.5117 Seconds
[rc=1]
```

| Prueba | Con el rol (paso 5) | Sin el rol, con permisos sueltos (paso 8) |
| --- | --- | --- |
| La cuenta | verde | **rojo**: no está en el rol |
| Alta del tramo con autor y fecha del servidor | verde: `ana.carga` | **rojo**: `tramos_app` |
| La modificación no reescribe el alta | verde | **rojo**: el alta quedó a nombre de `tramos_app` |
| El límite | verde: `otra.persona` | **rojo**: `tramos_app` |
| El bacheo | verde | **rojo**: `42501` sobre `Bacheos` |
| La fecha que manda quien escribe no cuenta · las cuatro negativas | verde | verde |

Se lee así. Sin el rol, la base deja de creerle el autor a la aplicación y firma cada fila con el nombre de la cuenta: `tramos_app` donde tenía que decir `ana.carga`, y también como autor de la modificación. Nada avisa: el `INSERT` y el `UPDATE` dicen «1 fila». Sólo las pruebas de autor lo detectan. El bacheo, en cambio, se rompe a la vista: los permisos sueltos no incluían `Bacheos`, que el rol sí tenía. La fecha y las cuatro negativas siguen en verde: no dependen del rol.

**Lo que este ejemplo no prueba todavía.** La fecha y el autor del bacheo (criterio 4 de HC-8), porque `Bacheos` no tiene esas columnas en este paso de la cadena; la modificación de un tramo por la API con sesión (criterio 3 de HC-8), porque la API del caso todavía no tiene la operación de cambio (HC-4, `Caso-De-Estudio.md` §3.2); y la vía entera, por HTTP y con `tramos_app`, que juntan las pruebas de concepto del caso (PdC-3, autor sin suplantación; marco, sección 6).

**EJ-N5.13 (AC, construido, complementario, con `SALIDA.md`) · los casos de los Bloques.** Demuestra las pruebas de base de los Bloques 1 y 2, cada una con la cuenta con que entra su vía: la de consulta (`tramos_consulta`), la del técnico que edita desde QGIS (`tramos_tecnico`, en el rol `tramos_qgis`) y la de la aplicación (`tramos_app`). Son 19 pruebas en cinco clases, una por caso, con la misma forma que EJ-N5.8; la geometría entra en el Bloque 1 (incremento I6) y el tramo incompleto en el Bloque 2 (I7). Los criterios de la capa y de la regla son los que escribe el complemento de Mapas y GIS en [U-N9.3](#u-n9-3)<!-- etapa 6 -->: la capa publicada no muestra las bajas ([T-N9.3.3](#t-n9-3-3)<!-- etapa 6 -->), y la base rechaza la línea que sale de la provincia, venga de la cuenta que venga, y marca sola el tramo sin código o sin ruta ([T-N9.3.4](#t-n9-3-4)<!-- etapa 6 -->). Su ejemplo, EJ-N9.5, los comprueba con consultas y no repite estas pruebas. Precondiciones: las de EJ-N5.8 (ver la apertura), con las mismas imágenes; los paquetes, los de EJ-N5.8 sin Testcontainers, y el código de EJ-N3.15 por su ruta; el repositorio de guías entero, porque la base se arma con los archivos de EJ-N5.8, EJ-N9.4, EJ-N2.12 y EJ-N9.5, por su ruta y sin copiarlos, en el orden de EJ-N9.5 (pasos de inicio 20 a 70); y un archivo con cinco claves fuera del clon, copia de `.env.example`. Resultado esperado, medido: sobre la base sin las reglas, 19 de 19 en rojo (paso 3 de su `SALIDA.md`); sobre la base como la deja EJ-N9.5, 19 de 19 en verde (paso 6). Dónde: `Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/`, con su `SALIDA.md` (corrida del 2026-12-09)<!-- etapa 6: revisión del commit de EJ-N5.13 -->. El límite de la provincia (un rectángulo), las líneas, los tramos y las personas son ILUSTRATIVOS.

**Qué hay que saber antes.** [T-N5.4.1](#t-n5-4-1) y este tema; [T-N2.5.2](#t-n2-5-2)<!-- etapa 6 --> (la baja lógica), [T-N3.6.2](#t-n3-6-2)<!-- etapa 6 --> (las cuentas separadas) y [T-N9.3.2](#t-n9-3-2)<!-- etapa 6 --> (qué puede cada cuenta de QGIS).

**La escritura de QGIS se simula.** Las pruebas no abren QGIS: mandan por SQL, con la cuenta del técnico, la orden que QGIS manda al guardar. Lo que se prueba es la base, y la base no distingue quién arma la orden, sino con qué cuenta llega. QGIS frente a la misma base está en EJ-N9.5: la captura de la capa publicada, abierta con la cuenta de consulta ([T-N9.3.3](#t-n9-3-3)<!-- etapa 6 -->), y el guardado del técnico que la regla frena ([T-N9.3.4](#t-n9-3-4)<!-- etapa 6 -->, paso 6 de su `SALIDA.md`).

**Los casos, contra la lista del Plan.**

| Caso de la tarea 8 (Bloques) | Pruebas de EJ-N5.13 | Cuenta | Qué afirman (paso 6) | Sin las reglas (paso 3) |
| --- | --- | --- | --- | --- |
| La prueba de acceso de consulta | `LaCuentaDeConsultaTests`: `No_da_de_alta_un_tramo`, `No_deshace_una_baja`, `No_borra_un_tramo`, `No_cambia_un_bacheo` | `tramos_consulta` | `42501` sobre `Tramos` y `Bacheos` | la base lo acepta |
| La capa publicada sin bajas ([T-N9.3.3](#t-n9-3-3)<!-- etapa 6 -->) | `La_capa_publicada_no_muestra_la_baja_y_la_tabla_si` | `tramos_consulta` | la baja: 0 en la capa, 1 en la tabla | 1 en la capa |
| El tramo incompleto (C5) | `La_capa_marca_el_tramo_al_que_le_falta_un_dato` | `tramos_consulta` | `Incompleto` vale `True` para el tramo sin código ni ruta | `False` |
| Lo que la cuenta de técnico no puede modificar ni borrar | `LaCuentaDeTecnicoTests`: `No_borra_un_tramo`, `No_da_de_baja`, `No_cambia_la_superficie`, `No_firma_por_otro`, `No_carga_bacheos`, `No_apaga_la_regla_de_la_provincia` | `tramos_tecnico` | `42501`; el último, «must be owner of table Tramos» | la base lo acepta |
| La aplicación no pisa una corrección hecha desde QGIS | `QgisYLaAplicacionConvivenTests`: `La_correccion_de_QGIS_queda_firmada_con_la_cuenta_del_tecnico`, `La_aplicacion_no_pisa_la_linea_que_corrigio_QGIS` | `tramos_tecnico` y `tramos_app` | la corrección, firmada `tramos_tecnico`; la aplicación no cambia la línea: `42501` | firmada `ana.carga`; la base acepta la orden de la aplicación (se deshace) |
| La geometría fuera de la provincia ([T-N9.3.4](#t-n9-3-4)<!-- etapa 6 -->) | `LaReglaDeLaProvinciaTests`: `QGIS_no_mueve_una_linea_afuera`, `QGIS_no_dibuja_un_tramo_afuera`, `La_aplicacion_no_da_de_alta_un_tramo_afuera` | `tramos_tecnico` y `tramos_app` | `23514`: «el tramo … queda fuera de la provincia» | la base lo acepta |
| El código repetido | `ElCodigoRepetidoTests`: `QGIS_no_da_de_alta_un_codigo_que_ya_existe`, `QGIS_no_le_pone_a_un_tramo_el_codigo_de_otro` | `tramos_tecnico` | `23505`: «duplicate key value violates unique constraint "IX_Tramos_Codigo"» | la base lo acepta |

El código repetido tiene dos puertas. Desde la aplicación lo frena el caso de uso del alta antes de llegar a la base (EJ-N3.15); QGIS no pasa por la aplicación, y lo frena el índice único de la base, que no deja dos filas con el mismo código. El Plan dice «un código repetido dentro de la ruta»; la base declara el código único en toda la tabla, que es más estricto y lo cubre. Que el código empiece por su ruta no lo controla esta base: es la regla que [T-N9.3.4](#t-n9-3-4)<!-- etapa 6 --> propone sin correrla.

**El ayudante.** `BaseDeLaPrueba.cs`, en `tests/EJ-N5.13.Tramos.Bloques.Tests/` de EJ-N5.13: de él salen las líneas que se pegan más abajo (`→ 0`, `→ True`, «la base lo aceptó»). Lee una variable propia por cuenta (`ConnectionStrings__TramosPruebas`, la misma de EJ-N5.8, `…TramosPruebasTecnico` y `…TramosPruebasConsulta`; sin ella, la prueba queda ignorada), define las tres líneas ILUSTRATIVAS (dos adentro del límite, `LineaAdentro` y `OtraLineaAdentro`, y una que sale, `LineaQueSale`) y da de alta un tramo por el caso de uso, como en EJ-N5.8. Las órdenes que tienen que quedar hechas pasan por `EjecutarAsync`; las lecturas, por `LeerAsync`, que imprime cada consulta con su valor; los intentos negativos, por `IntentarAsync`. `ST_GeomFromText('LINESTRING(…)', 4326)` arma una línea a partir de su texto WKT, en longitud y latitud, en grados, del sistema EPSG:4326: los dos términos los explica el complemento de Mapas y GIS, en [T-N9.2.1](#t-n9-2-1)<!-- etapa 6 --> y [T-N9.2.3](#t-n9-2-3)<!-- etapa 6 -->.

Del archivo, aquí va sólo `IntentarAsync`; lo demás se lee en esa ruta.

```csharp
// BaseDeLaPrueba.cs (fragmento): los intentos negativos
    /// <summary>
    /// Un intento que la base tiene que rechazar. Va en una transacción que se deshace siempre: si la base lo acepta, la
    /// prueba falla y la base no queda cambiada. Devuelve el error de la base, o null si lo aceptó.
    /// </summary>
    public static async Task<PostgresException?> IntentarAsync(string conexion, string orden)
    {
        await using var c = await AbrirAsync(conexion);
        await using var transaccion = await c.BeginTransactionAsync();
        await using var cmd = new NpgsqlCommand(orden, c, transaccion);
        try
        {
            var filas = await cmd.ExecuteNonQueryAsync();
            Linea($"{orden.Trim()} → la base lo aceptó: {filas} filas (se deshace)");
            return null;
        }
        catch (PostgresException error)
        {
            Linea($"{orden.Trim()} → SqlState {error.SqlState}: {error.MessageText}");
            return error;
        }
        finally
        {
            await transaccion.RollbackAsync();
        }
    }
```

`IntentarAsync` es la transacción que se deshace de [T-N5.4.3](#t-n5-4-3), como en `LoQueLaCuentaDeLaAppNoPuedeTests`: el `RollbackAsync` va en el `finally`, así que se deshace también cuando la base acepta, que es lo que pasa en la corrida en rojo.

**Un caso entero: QGIS y la aplicación conviven.** `QgisYLaAplicacionConvivenTests.cs`, completo. El `[OneTimeSetUp]` arma la escena: la aplicación da de alta `RN99990310` a nombre de `ana.carga`, y el técnico le corrige la línea con su cuenta. Las dos pruebas miran qué firmó la base y si la aplicación puede pisar esa línea.

```csharp
using Npgsql;
using static Tramos.Bloques.Tests.BaseDeLaPrueba;

namespace Tramos.Bloques.Tests;

/// <summary>
/// QGIS y la aplicación escriben en la misma tabla. La escritura de QGIS se simula con la cuenta del técnico, por SQL:
/// es la misma cuenta y la misma orden que manda QGIS al guardar la línea (EJ-N9.4 y EJ-N9.5 lo muestran en QGIS).
/// La corrección del técnico queda firmada con su cuenta, y la aplicación no la puede pisar.
/// </summary>
[Category("Base")]
[NonParallelizable]
public class QgisYLaAplicacionConvivenTests
{
    private const string Codigo = "RN99990310";
    private string _app = "";
    private string _tecnico = "";

    [OneTimeSetUp]
    public async Task LaAplicacionDaDeAltaYElTecnicoCorrigeLaLinea()
    {
        _app = Conexion(App);
        _tecnico = Conexion(Tecnico);
        await DarDeAltaAsync(_app, "ana.carga", Codigo, 50m, 53m);
        await EjecutarAsync(_tecnico, $"""UPDATE "Tramos" SET "Geometria" = {LineaAdentro} WHERE "Codigo" = '{Codigo}'""");
    }

    [Test]
    public async Task La_correccion_de_QGIS_queda_firmada_con_la_cuenta_del_tecnico()
    {
        var alta = await LeerAsync<string>(_tecnico, $"""SELECT "AutorDelAlta" FROM "Tramos" WHERE "Codigo" = '{Codigo}'""");
        var modificacion = await LeerAsync<string>(_tecnico, $"""SELECT "AutorDeLaModificacion" FROM "Tramos" WHERE "Codigo" = '{Codigo}'""");

        Assert.Multiple(() =>
        {
            Assert.That(alta, Is.EqualTo("ana.carga"), "el alta sigue siendo de quien la hizo");
            Assert.That(modificacion, Is.EqualTo("tramos_tecnico"), "la base no firma la corrección con la cuenta del técnico");
        });
    }

    [Test]
    public async Task La_aplicacion_no_pisa_la_linea_que_corrigio_QGIS()
    {
        var error = await IntentarAsync(_app, $"""UPDATE "Tramos" SET "Geometria" = {OtraLineaAdentro} WHERE "Codigo" = '{Codigo}'""");
        var linea = await LeerAsync<string>(_tecnico, $"""SELECT ST_AsText("Geometria") FROM "Tramos" WHERE "Codigo" = '{Codigo}'""");

        Assert.Multiple(() =>
        {
            Assert.That(error?.SqlState, Is.EqualTo(PostgresErrorCodes.InsufficientPrivilege)); // 42501
            Assert.That(linea, Is.EqualTo("LINESTRING(-58.45 -34.5,-58.42 -34.55)"), "la línea no es la que guardó el técnico");
        });
    }
}
```

Las otras cuatro clases siguen la misma idea. Los intentos negativos van en un solo método con un `[TestCase]` por orden, y el nombre de cada prueba en `TestName`; las clases que necesitan datos propios los escriben en su `[OneTimeSetUp]` (la de consulta da de alta un tramo, le da la baja y hace dibujar al técnico un tramo sin código ni ruta). Cada orden se lee entera en la salida.

**La falla provocada: la base sin las reglas.** `pruebas/sin-las-reglas.sql`, completo. Se corre con la cuenta de administración, sobre una base nueva y antes de las pruebas; cada punto quita una regla que alguna prueba mira.

```sql
-- sin-las-reglas.sql · EJ-N5.13 · La falla provocada: la misma base, sin las reglas que prueban las pruebas de los Bloques.
-- Se corre con la cuenta de administración, sobre una base nueva, ANTES de las pruebas: cada prueba tiene que verse en
-- rojo. Después la base se tira (down -v). Nunca sobre una base que se use.
\set ON_ERROR_STOP 1
BEGIN;
-- 1 · Las cuentas de consulta y de QGIS y la aplicación, con todos los permisos sobre las tablas (también DELETE).
GRANT SELECT, INSERT, UPDATE, DELETE ON "Tramos", "Bacheos" TO tramos_consulta, tramos_qgis, tramos_aplicacion;
-- 2 · El técnico, dentro del rol de la dueña (puede apagar disparadores) y del de la aplicación (la base le cree el autor).
GRANT tramos_duenio TO tramos_tecnico;
GRANT tramos_aplicacion TO tramos_tecnico;
-- 3 · La regla de la provincia apagada (el disparador queda, sin efecto) y sin el índice único del código.
ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Provincia";
DROP INDEX "IX_Tramos_Codigo";
-- 4 · La capa publicada como la tabla tal cual: con las bajas y sin marcar los incompletos (mismas columnas).
CREATE OR REPLACE VIEW capa_tramos AS
SELECT t."Id", t."Codigo", t."RutaCodigo", r."Nombre" AS "Ruta", z."Nombre" AS "Zona",
       t."ProgresivaOrigenKm", t."ProgresivaDestinoKm",
       CASE t."Superficie" WHEN 1 THEN 'pavimentada' WHEN 2 THEN 'no pavimentada' END AS "Superficie",
       false AS "Incompleto",
       round(ST_Length(t."Geometria"::geography)::numeric, 1) AS "LargoDelDibujoM",
       t."Geometria"
FROM "Tramos" t
LEFT JOIN "Rutas" r ON r."Codigo" = t."RutaCodigo"
LEFT JOIN "Zonas" z ON z."Id" = r."ZonaId";
COMMIT;
\echo 'la base quedó sin las reglas: las pruebas tienen que dar rojo'
```

**Primero en rojo, después en verde.** Desde la carpeta del ejemplo, con las claves en `../../../../pruebas-bloques.env`; cada corrida, sobre una base nueva:

```bash
# en rojo: la base sin las reglas
docker compose --env-file ../../../../pruebas-bloques.env up -d --wait db
docker compose --env-file ../../../../pruebas-bloques.env exec -T db psql -U postgres -d tramos -f /pruebas/sin-las-reglas.sql
docker compose --env-file ../../../../pruebas-bloques.env run --rm pruebas
docker compose --env-file ../../../../pruebas-bloques.env down -v
# en verde: la base como la deja EJ-N9.5
docker compose --env-file ../../../../pruebas-bloques.env up -d --wait db
docker compose --env-file ../../../../pruebas-bloques.env run --rm pruebas
docker compose --env-file ../../../../pruebas-bloques.env down -v
```

El `compose.yaml` es el de EJ-N5.8 ([T-N5.4.3](#t-n5-4-3)) con lo que suma el caso: los pasos de inicio de EJ-N5.8, EJ-N9.4 y EJ-N9.5, montados de a uno por su ruta; la carpeta `pruebas/`, para la falla; las claves del técnico y de la consulta; una variable por cuenta en el servicio `pruebas`; la espera, que pregunta con la cuenta de consulta; y un `start_period` de 180 s en lugar de 60, porque la base hace siete pasos de inicio (el `10_postgis` de la imagen y del 20 al 70). Si en tu computadora tarda más, se amplía, como allí.

La corrida en rojo (paso 3 de `SALIDA.md`), dos de las 19:

```text
  Failed No_apaga_la_regla_de_la_provincia [1 ms]
  Error Message:
     Assert.That(error?.SqlState, Is.EqualTo(PostgresErrorCodes.InsufficientPrivilege))
  Expected: "42501"
  But was:  null
[…]
 ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Provincia" → la base lo aceptó: -1 filas (se deshace)
[…]
  Failed La_correccion_de_QGIS_queda_firmada_con_la_cuenta_del_tecnico [4 ms]
  Error Message:
     la base no firma la corrección con la cuenta del técnico
Assert.That(modificacion, Is.EqualTo("tramos_tecnico"))
  Expected string length 14 but was 9. Strings differ at index 0.
  Expected: "tramos_tecnico"
  But was:  "ana.carga"
[…]
Test Run Failed.
Total tests: 19
     Failed: 19
```

Se lee así. Ninguna prueba falla por un error de la base: fallan porque la base acepta lo que tenía que rechazar (`null` donde se esperaba un código) o porque la capa muestra lo que no debe. Ése es el rojo que cuenta, el que falla por lo que la prueba mira ([T-N5.2.1](#t-n5-2-1)); por eso se lee el mensaje y no sólo el recuento. Si una prueba cae por otra cosa (un error de la base que no es el que mira), ese rojo no cuenta: se corrige la prueba o la falla y se vuelve a correr desde una base nueva. Dos detalles: el `-1 filas` es lo que devolvió `ALTER TABLE`, que no toca filas; y `No_cambia_un_bacheo` da en rojo `0 filas`, porque `Bacheos` está vacía (la orden, sin `WHERE`, no tocó ninguna), y aun así es rojo: la prueba mira el permiso, no las filas.

La corrida en verde (paso 6), cuatro de las 19; los mensajes de `23514` y `23505` están en la tabla de arriba:

```text
   NUnit3TestExecutor discovered 19 of 19 NUnit test cases using Current Discovery mode, Non-Explicit run
[…]
  Passed La_capa_publicada_no_muestra_la_baja_y_la_tabla_si [6 ms]
  Standard Output Messages:
 SELECT count(*) FROM capa_tramos WHERE "Codigo" = 'RN99980510' → 0
 SELECT count(*) FROM "Tramos" WHERE "Codigo" = 'RN99980510' → 1
[…]
  Passed No_apaga_la_regla_de_la_provincia [< 1 ms]
  Standard Output Messages:
 ALTER TABLE "Tramos" DISABLE TRIGGER "TR_Tramos_Provincia" → SqlState 42501: must be owner of table Tramos
[…]
  Passed La_aplicacion_no_pisa_la_linea_que_corrigio_QGIS [4 ms]
  Standard Output Messages:
 UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.44 -34.5, -58.41 -34.56)', 4326) WHERE "Codigo" = 'RN99990310' → SqlState 42501: permission denied for table Tramos
 SELECT ST_AsText("Geometria") FROM "Tramos" WHERE "Codigo" = 'RN99990310' → LINESTRING(-58.45 -34.5,-58.42 -34.55)
[…]
  Passed La_correccion_de_QGIS_queda_firmada_con_la_cuenta_del_tecnico [1 ms]
  Standard Output Messages:
 SELECT "AutorDelAlta" FROM "Tramos" WHERE "Codigo" = 'RN99990310' → ana.carga
 SELECT "AutorDeLaModificacion" FROM "Tramos" WHERE "Codigo" = 'RN99990310' → tramos_tecnico
[…]
Test Run Successful.
Total tests: 19
     Passed: 19
```

Se lee así. La cuenta del técnico no apaga la regla: para eso habría que ser la dueña de las tablas (`must be owner`), y la falla lo muestra al meterla en ese rol. La corrección de QGIS queda firmada `tramos_tecnico` aunque el alta siga siendo de `ana.carga`, porque la cuenta del técnico no está en el rol de la aplicación y la base firma con su nombre (la fila E3 de [T-N5.4.1](#t-n5-4-1)). Sin las reglas, con el técnico dentro del rol, la corrección quedó a nombre de `ana.carga`: es la falla provocada 2 de EJ-N5.8 al revés; allí la aplicación salía del rol, aquí el técnico entra. La aplicación no pisa la línea porque su cuenta no tiene permiso sobre la columna `Geometria` (los permisos por columna de EJ-N9.4, [T-N9.3.2](#t-n9-3-2)<!-- etapa 6 -->). Ese permiso falta para todos los tramos, corregidos o no, y el alta de EJ-N3.15 no manda línea: lo que la prueba demuestra es que la cuenta de la aplicación no escribe la geometría, y por eso no puede pisar la línea que corrigió el técnico. La segunda aserción, la línea igual a la del técnico, no se pone en rojo: `IntentarAsync` deshace siempre, y en la corrida en rojo la base aceptó la orden y la línea siguió igual. Lo que muestra es otra cosa: un intento aceptado no deja rastro en la base. La regla de la provincia no mira quién escribe: rechaza igual al técnico y a la aplicación. Y la cuenta de consulta ve la baja en la tabla y no en la capa: lo que no aparece en el mapa no se borró.

**Lo que este ejemplo no prueba.** QGIS mismo, que está en EJ-N9.4 y EJ-N9.5; la edición simultánea de dos técnicos, que la base no frena: queda la última que guarda ([T-N9.3.4](#t-n9-3-4)<!-- etapa 6 -->); el tramo incompleto en el dominio de la aplicación, que es de EJ-N5.7 ([T-N5.2.1](#t-n5-2-1)); y el formato del código. De la convivencia con QGIS, prueba sólo la línea: la cuenta del técnico cambia también el código y la ruta de un tramo, y la base no le impide a la cuenta de la aplicación cambiar esas dos columnas (los permisos por columna de EJ-N9.4); ninguna prueba mira esa corrección, ni la de la aplicación que cambia otra columna, como la superficie, de un tramo que el técnico ya corrigió. Del tramo incompleto, la prueba usa un tramo sin código y sin ruta: una capa que marcara sólo los que no tienen ninguno de los dos también pasaría, y la falla, que pone `false` en todos, no lo distingue. La prueba de acceso de consulta cubre la escritura sobre `Tramos` y `Bacheos`. «Sobre toda la base», como la pide el Plan, le falta la escritura en las demás tablas (`Zonas`, `Rutas`, `limite_provincia` y la historia de las migraciones) y la lectura: que la cuenta de consulta no lea más de lo que se le dio. Tampoco lo comprueba EJ-N9.5.

#### 5. Preguntas guía

- De la lista de la tarea 8, ¿qué casos escribís en el compromiso y cuáles dejás para los Bloques? ¿Qué frase del Plan lo decide?
  *Pista:* el primer bloque de la parte 2.
- Para el criterio 2 de HC-8, ¿qué prueba la API y qué prueba la base? ¿Qué quedaría sin medir si sólo existiera una de las dos?
  *Pista:* el segundo bloque de la parte 2 y su diagrama.
- La falla provocada 2 no da ningún error al escribir. ¿Qué prueba la detecta, y qué tendría que pasar para que la detectara una persona?
  *Pista:* la tabla de la falla provocada 2 y el párrafo «Se lee así» que la sigue.
- ¿Por qué el bacheo falla de otra manera que el tramo en la falla 2?
  *Pista:* `sin-el-rol.sql` y la salida de su consulta (`inserta_bacheos`), en la parte 4.
- ¿Por qué la prueba del límite está en verde con la cuenta de la aplicación, y por qué eso no es un agujero?
  *Pista:* el segundo bloque de la parte 2 y la fila de HC-8, 2 en la tabla de criterios.
- ¿Qué criterio de HC-8 no tiene prueba en EJ-N5.8, y qué le falta a la cadena para tenerla?
  *Pista:* «Lo que este ejemplo no prueba todavía», en la parte 4.
- Sin las reglas, la corrección del técnico quedó a nombre de `ana.carga`. ¿Qué cambió en la base, y qué prueba lo vio?
  *Pista:* el último «Se lee así» de EJ-N5.13, en la parte 4.
- ¿Cuándo no aplica? Cuando el caso no escribe en la base (una consulta sin reglas propias va en [U-N5.3](#u-n5-3)), o cuando es de un Bloque que el compromiso no construye.
  *Pista:* el bloque de EJ-N5.13 en la parte 4 y el contexto C3 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una prueba «de trazabilidad» que da de alta y mira que no haya error | La prueba lee el autor y la fecha con SQL y los compara con la persona y con el reloj de la base |
| La fecha se compara con `DateTime.Now` de la computadora de la prueba | La fecha se compara con dos lecturas del reloj de la base, antes y después |
| La modificación se prueba sólo con lo que la aplicación manda | La modificación intenta, además, reescribir el autor y la fecha del alta, y la prueba comprueba que no cambiaron |
| El compromiso intenta todos los casos de la tarea 8 | El compromiso escribe los de su alcance y deja los demás en la lista de casos de los Bloques (EJ-N5.13) |
| El criterio que no se puede probar se omite | El criterio que no se puede probar se nombra, con lo que falta |

**Antipatrones.**
- *El autor por omisión:* una prueba que no fija el autor y acepta el que venga no ve la falla 2.
- *Dar por probada la suplantación en la base* porque la API la rechaza, o al revés.
- *Limpiar con la cuenta de la aplicación:* no puede borrar; si la prueba lo necesita, está entrando con otra cuenta.
- *Códigos que se repiten entre pruebas:* con una cuenta que no borra, la segunda escritura choca con la primera.

**Puntos clave.**
- En el compromiso: el tramo y el bacheo con la cuenta de la aplicación, con fecha, autor y rechazo de la suplantación; lo demás, en los Bloques.
- La API pone el autor de la sesión; la base le cree sólo a la cuenta del rol, pone la fecha y no deja reescribir el alta.
- Sin el rol, nada da error y todo queda firmado por la cuenta: sólo las pruebas de autor lo ven.
- El criterio que la cadena todavía no permite probar se nombra.

#### 7. Anexo

El caso de prueba de base usa la plantilla de la guía, `Plantilla-Caso-De-Prueba.md`: una tabla por caso, con la pregunta que completa cada campo, que se presenta entera en [T-N5.6.1](#t-n5-6-1). Aquí, su campo propio de este capítulo, «Cuenta con que escribe», en un caso completo:

| Campo | Pregunta que lo completa | TC-801 |
| --- | --- | --- |
| `TC-` | ¿Qué id estable lo nombra? | TC-801 |
| Título | ¿Qué verifica? | El alta guarda el autor de la persona y la fecha del reloj de la base |
| Traza | ¿Qué criterio, de qué historia? | HC-8, 1 |
| Nivel | ¿Cuánto de lo real participa? ([T-N5.1.2](#t-n5-1-2)) | integración: caso de uso, EF Core y PostGIS |
| Capa | ¿Cuál es la capa más adentro donde se responde? ([T-N5.1.4](#t-n5-1-4)) | la base: el disparador |
| Prioridad | ¿Qué tan grave es que falle? | alta (ILUSTRATIVO: el caso no fija prioridades) |
| Tipo | ¿Positivo, negativo o borde? | positivo |
| Automatizado | ¿Dónde está la prueba? | `EscriturasConLaCuentaDeLaAppTests.cs`, `El_alta_del_tramo_guarda_el_autor_de_la_identidad_y_la_fecha_del_servidor` |
| Cuenta con que escribe | ¿Con qué cuenta de la base escribe? | `tramos_app`, en el rol `tramos_aplicacion` |
| Precondiciones | ¿Qué estado hace falta? | base recién levantada, con el esquema de EJ-N3.15 y el conjunto de ejemplo; ningún tramo `RN99990030` |
| Datos | ¿Qué valores? Siempre inventados | autor `ana.carga`; tramo `RN99990030`, de 0 a 12,5 km |
| Pasos | ¿Qué acciones? | 1. leer el reloj de la base · 2. dar de alta por el caso de uso · 3. leer el reloj · 4. leer la fila con SQL |
| Resultado esperado | ¿Qué se observa? | autor del alta y de la modificación `ana.carga`; fecha del alta entre las dos lecturas, igual a la de la modificación |
| Vista en rojo | ¿Qué falla provocada la pone en rojo? | la cuenta sin su rol (falla provocada 2): autor `tramos_app` |
| Origen | ¿Quién la escribió: a mano, generada con IA o desde la spec? ([T-N5.8.2](#t-n5-8-2)) | a mano |
| Poscondiciones | ¿En qué estado queda, y quién lo restaura? | el tramo queda escrito; `down -v` tira la base |

**Lista de verificación.**
- [ ] Cada caso del compromiso escribe con la cuenta de la aplicación y lee con SQL.
- [ ] El autor esperado es una persona fija, y la fecha se compara con el reloj de la base.
- [ ] La modificación intenta reescribir el alta, y la prueba comprueba que no cambió.
- [ ] Cada prueba de autor se vio en rojo con la cuenta sin su rol.
- [ ] El criterio que no se puede probar todavía está nombrado, con lo que falta.
- [ ] Los casos de los Bloques están en su lista (EJ-N5.13), con sus criterios.

**Fuentes.**
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`, con su `SALIDA.md` (corrida del 2026-12-09); `Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/`, con su `SALIDA.md` (corrida del 2026-12-09); `Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/`, que EJ-N5.13 usa por su ruta; `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/`, en `aa7a889`; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2 y §4.5. Consultadas el 2026-12-09.

<a id="t-n5-4-3"></a>
### T-N5.4.3 Aislar la base

Marca PPS: esencial (la base del Compose) · opcional (Testcontainers) · Escenarios: E4 · Ejemplos: EJ-N5.8 (ver la apertura): su `compose.yaml`; su variante con Testcontainers (AC, opcional, con `SALIDA-Testcontainers.md`); EJ-N6.11 (AC, complemento de Entorno: ver [T-N6.5.1](#t-n6-5-1)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A darle a las pruebas una base propia, que empieza en un estado conocido en cada corrida y no toca la de nadie: la del Compose del sistema, levantada desde cero y tirada al terminar. A dejar cada intento negativo en una transacción que se deshace. Y a reconocer la variante con un contenedor por corrida, levantado desde la prueba.

**Qué se necesita.** [T-N5.4.1](#t-n5-4-1) y el `compose.yaml` del sistema ([U-N6.5](#u-n6-5)<!-- etapa 6 -->).

Una prueba que escribe en la base deja rastro, y la siguiente lo encuentra. `PAN` lo resuelve sobre SQLite con un archivo por prueba o una sesión por caso; en el caso, el motor es PostgreSQL con PostGIS y la cuenta de la aplicación no puede borrar, así que ninguna prueba puede limpiar lo que escribió. La salida es una base para las pruebas, desde cero en cada corrida: la misma del sistema, con las mismas cuentas, el mismo esquema y la misma imagen, levantada con Compose antes de las pruebas y tirada con su volumen después. El Plan ya pide esa base: «Docker: base, API y panel en contenedores levantados juntos»<!-- etapa 6: PC:L236 -->. La alternativa, un contenedor que la propia prueba levanta con Testcontainers, es opcional y corrió aparte, con su propia salida.

#### 2. Definición

**Pregunta: la de [T-N5.4.1](#t-n5-4-1).** ¿Cómo verifico lo que sólo la base sabe?

**Respuesta: sobre una base propia de las pruebas, que se levanta desde cero en cada corrida con el Compose del sistema (las mismas cuentas, el mismo esquema y la misma imagen) y se tira con su volumen al terminar.**

Resuelve que cada corrida parta del mismo estado y no dependa de la anterior ni de la base de nadie. `PAN` da el principio para una base compartida: «o un archivo por prueba, o un espacio de datos por prueba dentro del mismo archivo» (`PAN` §5.3), sobre SQLite. En PostgreSQL con PostGIS, un archivo por prueba no existe, y la cuenta de la aplicación no puede borrar para dejar un espacio limpio; lo que queda es una base nueva por corrida. Es, además, lo que el punto 4 de la definición de terminado pide del sistema: «el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->. **Qué no es:** limpiar al final con una cuenta que puede borrar, que obliga a entrar con otra cuenta y vuelve a la falla provocada 1; ni correr las pruebas contra la base de desarrollo de alguien, que tiene datos que la prueba no conoce.

**¿Cómo pruebo que la cuenta no puede hacer algo sin que la base quede cambiada si resulta que puede?**

**Respuesta: haciendo el intento dentro de una transacción que la prueba deshace siempre.**

Resuelve el aislamiento de las pruebas negativas, que son las que podrían romper la base para las demás. Así lo hace `LoQueLaCuentaDeLaAppNoPuedeTests` ([T-N5.4.1](#t-n5-4-1)): abre la transacción, intenta la orden y la deshace con `RollbackAsync` en el `finally`, así que la deshace también cuando la base la acepta y la aserción falla (la falla provocada 1). Sin el `finally`, en ese caso lo que descartaría el intento sería el cierre de la transacción sin confirmar al salir del `await using`; la documentación de Npgsql lo dice así de `NpgsqlTransaction`: «Disposes the transaction, rolling it back if it is still pending» (deshace la transacción si sigue pendiente). Lo que se observó, con el `finally`, es la segunda corrida de la falla 1: la base aceptó borrar el tramo y el bacheo y apagar el disparador, y después de la corrida el tramo y el bacheo seguían y el disparador seguía habilitado (`SALIDA.md`, paso 10c):

```text
$ docker compose --env-file ../../../../pruebas.env exec -T db psql -U postgres -d tramos -c "SELECT (SELECT count(*) FROM \"Tramos\" WHERE \"Codigo\" = 'RN99990070') AS tramo_rn99990070, (SELECT count(*) FROM \"Bacheos\") AS bacheos, (SELECT tgenabled FROM pg_trigger WHERE tgname = 'TR_Tramos_Trazabilidad') AS disparador;"
 tramo_rn99990070 | bacheos | disparador 
------------------+---------+------------
                1 |       1 | O
(1 row)
```

`O` es «trigger fires in "origin" and "local" modes» (el disparador funciona), y un disparador apagado diría `D`, «trigger is disabled» (documentación de PostgreSQL 18, catálogo `pg_trigger`, columna `tgenabled`). **Qué no es:** el aislamiento de las escrituras. Las pruebas de [T-N5.4.2](#t-n5-4-2) confirman lo que escriben, porque lo que comprueban es justamente lo que queda guardado; para ellas, el aislamiento es la base nueva.

Un término de apoyo. **Testcontainers:** una biblioteca que crea, desde el código de la prueba, los contenedores que la prueba necesita, y los borra al terminar; su paquete para PostgreSQL es `Testcontainers.PostgreSql`.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo corre cada vez sobre una base recién sembrada con el conjunto de ejemplo; la fecha y el autor que mira son los de HC-8, que el caso asigna a E1 y E2 | — |
| E2 | El alta del bacheo, igual, sobre el tramo que la misma prueba acaba de dar de alta | — |
| E3 | En los Bloques, la misma base sirve a las pruebas de las otras cuentas (EJ-N5.13) | C3: Bloque 1 |
| E4 | Es la demostración desde cero aplicada a las pruebas: la base se crea, se migra y se siembra sin pasos a mano, y se tira al terminar | El pipeline que la levanta en cada integración es del complemento de Entorno ([U-N6.6](#u-n6-6)<!-- etapa 6 -->); qué suites corren, de [U-N5.8](#u-n5-8) |
| E5, E6 | No aplica: extensión opcional | — |
| E7 | No aplica: va antes del código | — |

#### 4. Ejemplos concretos

El paso del caso conducido es la demostración desde cero de E4 (HC-9: «cuando corro las pruebas de integración, entonces cada escritura … se prueba contra PostgreSQL con PostGIS real, no contra una base simulada»), aplicada a la suite de este capítulo. Entra el Compose del sistema ([T-N6.5.1](#t-n6-5-1)<!-- etapa 6 -->); sale un `compose.yaml` de las pruebas, que [U-N5.8](#u-n5-8) puede correr en cada integración.

**EJ-N5.8 (ver la apertura).** Este tema usa su `compose.yaml`, sus guiones de inicio, el generador del esquema, la espera hasta que la base está lista y la variante con Testcontainers.

**La base y las pruebas, juntas.** `compose.yaml`, completo. El servicio `db` es el del sistema del caso ([T-N6.5.1](#t-n6-5-1)<!-- etapa 6 -->: la misma imagen, sus dos cuentas, los guiones de inicio montados de a uno y la misma espera; `20-cuentas.sh` suma los roles de la trazabilidad), con el esquema de EJ-N3.15 en lugar del de la integración. Lo que suma es el servicio `pruebas`.

```yaml
# EJ-N5.8 · Las pruebas de escritura contra PostGIS real, con la cuenta de la aplicación.
# La base es la del sistema (misma imagen y mismo arranque que ID-1, con sus dos cuentas) con el esquema de EJ-N3.15,
# que ya tiene la fecha y el autor del tramo. A las cuentas de ID-1 se suman los dos roles de la trazabilidad y
# tramos_app dentro de tramos_aplicacion (db/20-cuentas.sh). Se corre desde esta carpeta, con las claves en un archivo
# FUERA del repositorio (copia de .env.example):
#   docker compose --env-file ../../../../pruebas.env up -d --wait db     # la base, vacía, migrada y sembrada
#   docker compose --env-file ../../../../pruebas.env run --rm pruebas    # las pruebas, con la cuenta tramos_app
#   docker compose --env-file ../../../../pruebas.env down -v             # todo abajo, también el volumen
# La cuenta de la aplicación no borra: las pruebas no pueden limpiar lo que escriben. Cada corrida empieza con una
# base nueva (down -v al terminar).

name: ej-n5-8

services:
  db:
    image: postgis/postgis:18-3.7          # etiqueta fija, nunca latest; la misma de la base del sistema
    environment:
      POSTGRES_DB: tramos
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?falta POSTGRES_PASSWORD en el archivo de variables}
      TRAMOS_DUENIO_CLAVE: ${TRAMOS_DUENIO_CLAVE:?falta TRAMOS_DUENIO_CLAVE en el archivo de variables}
      TRAMOS_APP_CLAVE: ${TRAMOS_APP_CLAVE:?falta TRAMOS_APP_CLAVE en el archivo de variables}
    volumes:
      # Con PostgreSQL 18 el volumen va en /var/lib/postgresql, nunca en /var/lib/postgresql/data.
      - datos:/var/lib/postgresql
      # Lo que la imagen corre una sola vez, cuando el volumen está vacío, en orden alfabético.
      # Se montan de a uno: montar la carpeta entera taparía el 10_postgis.sh que trae la imagen.
      - ./db/20-cuentas.sh:/docker-entrypoint-initdb.d/20-cuentas.sh:ro
      - ./db/30-esquema.sh:/docker-entrypoint-initdb.d/30-esquema.sh:ro
      - ./db/esquema.sql:/esquema/esquema.sql:ro
      # Las zonas y las rutas del conjunto de datos de ejemplo, por su ruta en el repositorio, sin copiarlas.
      - ../../01-Clean/EJ-N2.12-Volcado-Y-Restauracion/sql/datos.sql:/docker-entrypoint-initdb.d/50-datos.sql:ro
    healthcheck:
      # «Lista», no «corriendo»: por TCP (-h 127.0.0.1) sólo contesta el servidor definitivo, no el temporal del inicio.
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "tramos_app", "-d", "tramos"]
      interval: 10s
      timeout: 3s
      retries: 5
      start_period: 60s
      start_interval: 1s
    # Sin «ports»: la base no se publica en el equipo; las pruebas la alcanzan por la red del proyecto, como «db».

  pruebas:
    image: mcr.microsoft.com/dotnet/sdk:10.0.403
    profiles: ["pruebas"]                   # «up» no lo levanta; corre con «run --rm pruebas»
    user: ${PRUEBAS_USUARIO:-1000:1000}
    working_dir: /repo/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App
    volumes:
      # El repositorio entero, sólo lectura: el proyecto de pruebas usa el código de EJ-N3.15 por su ruta.
      - ../../..:/repo:ro
    environment:
      HOME: /tmp
      DOTNET_NOLOGO: "1"
      DOTNET_CLI_TELEMETRY_OPTOUT: "1"
      # La variable propia de las pruebas con base (nunca la de la API), con la cuenta de la aplicación.
      ConnectionStrings__TramosPruebas: Host=db;Port=5432;Database=tramos;Username=tramos_app;Password=${TRAMOS_APP_CLAVE:?falta TRAMOS_APP_CLAVE en el archivo de variables}
    depends_on:
      db:
        condition: service_healthy
    # bin/ y obj/ van a /tmp (--artifacts-path): el repositorio queda como estaba.
    command: ["dotnet", "test", "EJ-N5.8-PostGIS-Cuenta-App.slnx", "--artifacts-path", "/tmp/artefactos",
              "--logger", "console;verbosity=detailed"]

volumes:
  datos:
```

Lo que decide el aislamiento, línea por línea:
- **`datos:/var/lib/postgresql`**, un volumen con nombre: la base vive ahí, y `down -v` lo borra. Con PostgreSQL 18, el volumen va en `/var/lib/postgresql`, nunca en `…/data` ([T-N6.5.1](#t-n6-5-1)<!-- etapa 6 -->); el registro de la base, en el paso 7b de `SALIDA.md`, muestra dónde quedan los datos: `/var/lib/postgresql/18/docker`.
- **Los guiones de `/docker-entrypoint-initdb.d`** corren una sola vez, cuando el volumen está vacío ([T-N6.5.1](#t-n6-5-1)<!-- etapa 6 -->). Por eso cada corrida con volumen nuevo crea las cuentas, aplica el esquema y siembra los datos, y una corrida sobre un volumen viejo no lo hace.
- **Sin `ports`:** la base no se publica en la computadora; el contenedor de las pruebas la alcanza por la red del proyecto, con el nombre `db`.
- **`ConnectionStrings__TramosPruebas`:** la variable propia de las pruebas, con `tramos_app`. Es la que la falla provocada 1 cambia con `-e`.
- **`profiles: ["pruebas"]`:** `up` no levanta el contenedor de las pruebas; corre sólo con `run --rm pruebas`, y se borra al terminar.
- **El repositorio en sólo lectura y `--artifacts-path /tmp/artefactos`:** la compilación deja `bin/` y `obj/` dentro del contenedor, y el repositorio queda como estaba.
- **`depends_on` con `service_healthy`:** las pruebas esperan a que la base esté lista, no sólo corriendo ([T-N6.5.2](#t-n6-5-2)<!-- etapa 6 -->).

**Las variables.** `.env.example`, completo. Las claves van en un `.env` que no se versiona; en este ejemplo, una copia fuera del clon, como dice el archivo. Los valores de ejemplo son ILUSTRATIVOS. Las líneas `${…:?falta …}` de `compose.yaml` llevan el mensaje para cuando una clave falta. Con un archivo de variables sin `TRAMOS_APP_CLAVE`, `up` sale con 1 antes de crear nada y dice `required variable TRAMOS_APP_CLAVE is missing a value: falta TRAMOS_APP_CLAVE en el archivo de variables`, una vez por la base y otra por la cadena de conexión de las pruebas (`SALIDA.md`, paso 12a).

```text
# Plantilla de las variables de EJ-N5.8. Copiala FUERA del repositorio (por ejemplo, a ../../../../pruebas.env,
# al lado de la carpeta del clon) y completá las claves. La copia con las claves nunca se versiona.
# Compose la lee con --env-file. Si una clave queda vacía, Compose se detiene y dice cuál falta.

# La cuenta de administración de PostgreSQL (postgres). Sólo la usan la imagen y quien administra.
POSTGRES_PASSWORD=
# La dueña de las tablas (tramos_duenio): con ella se aplica el esquema.
TRAMOS_DUENIO_CLAVE=
# La cuenta de la aplicación (tramos_app): con ella escriben la API y estas pruebas.
TRAMOS_APP_CLAVE=

# Con qué usuario corre el contenedor de las pruebas: el tuyo, el que dan «id -u» e «id -g».
PRUEBAS_USUARIO=1000:1000
```

Y `.gitignore`, para que una copia con claves que alguien deje en la carpeta no entre al repositorio:

```text
# Las claves no entran al repositorio: la copia de .env.example va fuera de la carpeta del clon.
# Por si alguien la deja aquí, tampoco entra.
.env
*.env
```

**Las cuentas.** `db/20-cuentas.sh`, completo. Crea las cuentas como la base del sistema y suma los dos roles de la trazabilidad, con la cuenta de administración, porque la dueña no puede crear roles. La línea que la falla provocada 2 deshace es `GRANT tramos_aplicacion TO tramos_app`.

```bash
#!/bin/bash
# 20-cuentas.sh · lo corre la imagen de PostGIS una sola vez: cuando el volumen está vacío y crea la base.
# Las cuentas, como en la base del sistema (ID-1): la dueña de las tablas y la de la aplicación. Las claves llegan
# del entorno del servicio (compose.yaml las toma del archivo de variables, que no está en el repositorio).
#
# Lo que se suma a ID-1: los dos roles de la trazabilidad, que la migración Trazabilidad de EJ-N3.15 usa
# (tramos_aplicacion y tramos_qgis), se crean aquí, con la cuenta de administración, porque la dueña no puede crear
# roles; la migración los encuentra y no los vuelve a crear. Y la cuenta de la aplicación entra en el rol
# tramos_aplicacion: de ese rol saca sus permisos, y por ese rol la base le cree el autor que manda.
psql -v ON_ERROR_STOP=1 --no-psqlrc --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
  -v clave_duenio="$TRAMOS_DUENIO_CLAVE" -v clave_app="$TRAMOS_APP_CLAVE" <<'SQL'
CREATE ROLE tramos_duenio LOGIN PASSWORD :'clave_duenio';  -- dueña de las tablas: aplica el esquema
CREATE ROLE tramos_app    LOGIN PASSWORD :'clave_app';     -- la API: lee, da de alta y modifica; no borra
CREATE ROLE tramos_aplicacion NOLOGIN;                     -- los permisos de la vía de la aplicación
CREATE ROLE tramos_qgis       NOLOGIN;                     -- los de la vía de QGIS (aquí no escribe nadie con él)
GRANT tramos_aplicacion TO tramos_app;
-- La base pasa a ser de la dueña; con PostgreSQL 15 o más, el esquema public es de quien es dueño de la base.
ALTER DATABASE tramos OWNER TO tramos_duenio;
SQL
```

**El esquema, como la dueña.** `db/30-esquema.sh`, completo. Aplica `esquema.sql` con `SET ROLE tramos_duenio`, así las tablas quedan de la dueña y no de `postgres`; por eso la cuenta de la aplicación no puede apagar el disparador («must be owner of table Tramos»).

```bash
#!/bin/bash
# 30-esquema.sh · lo corre la imagen de PostGIS una sola vez, después de 20-cuentas.sh.
# Aplica el esquema como la dueña (SET ROLE). esquema.sql es el script de las tres migraciones del caso de EJ-N3.15
# (Inicial, Bacheos y Trazabilidad), generado con dotnet ef (generar-esquema.sh): trae las tablas, los permisos de
# tramos_aplicacion sin DELETE y el disparador de la fecha y del autor. La cuenta de la aplicación no recibe ningún
# permiso suelto: los tiene por el rol (20-cuentas.sh).
psql -v ON_ERROR_STOP=1 --no-psqlrc --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'SQL'
SET ROLE tramos_duenio;
\i /esquema/esquema.sql
SQL
```

**De dónde sale el esquema.** `db/esquema.sql` no se escribe a mano: es el script de las migraciones de EJ-N3.15, generado con `dotnet ef migrations script` ([U-N2.3](#u-n2-3)<!-- etapa 6 -->) sobre una copia de la carpeta, sin tocar el repositorio. `db/generar-esquema.sh`, completo:

```bash
#!/bin/bash
# generar-esquema.sh · vuelve a generar db/esquema.sql desde las migraciones de EJ-N3.15 (el paso de la cadena que ya
# tiene la fecha y el autor del tramo). Corre dentro del contenedor del SDK, con el repositorio en /repo (sólo lectura)
# y la carpeta db/ en /salida (la orden está en el README.md). Copia lo que necesita a /tmp, sin bin/ ni obj/, y
# compila ahí: el repositorio no se toca.
set -euo pipefail
EJ=Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion
mkdir -p /tmp/repo
cd /repo
cp -r global.json Directory.Packages.props .config /tmp/repo/
tar -cf - --exclude=bin --exclude=obj "$EJ" | tar -C /tmp/repo -xf -
cd "/tmp/repo/$EJ"
# dotnet ef arma el contexto con la configuración de la API, que pide la cadena aunque no se conecte.
export ConnectionStrings__Tramos="Host=localhost;Database=sin_conexion"
echo "\$ dotnet --version"; dotnet --version
echo "\$ dotnet tool restore"; dotnet tool restore
echo "\$ dotnet build src/EJ-N3.15.Tramos.WebAPI"; dotnet build src/EJ-N3.15.Tramos.WebAPI -v q -nologo
echo "\$ dotnet ef migrations script --context TramosDbContext ..."
dotnet ef migrations script --context TramosDbContext --project src/EJ-N3.15.Tramos.Infrastructure \
  --startup-project src/EJ-N3.15.Tramos.WebAPI --no-build -o /salida/esquema.sql
wc -l /salida/esquema.sql
```

Desde la raíz del repositorio:

```bash
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/repo:ro \
  -v "$PWD/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db":/salida \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash /repo/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/generar-esquema.sh
```

El paso 1 de `SALIDA.md`:

```text
$ docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/repo:ro -v "$PWD/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db":/salida mcr.microsoft.com/dotnet/sdk:10.0.403 bash /repo/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/generar-esquema.sh   # desde la raíz del repositorio
$ dotnet --version
10.0.403
$ dotnet tool restore
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
Tool 'dotnet-ef' (version '10.0.12') was restored. Available commands: dotnet-ef

A newer version of tool 'dotnet-ef' is available (version '11.0.1'). Consider updating your manifest file.

Restore was successful.
$ dotnet build src/EJ-N3.15.Tramos.WebAPI

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:16.91
$ dotnet ef migrations script --context TramosDbContext ...
116 /salida/esquema.sql
[rc=0]
```

El script sale sin `--idempotent`, porque la imagen lo aplica una sola vez, sobre una base vacía. Si la migración de EJ-N3.15 cambia, el esquema de las pruebas se vuelve a generar con la misma orden.

**Una base que no llegó a estar lista no es una prueba en rojo.** En la computadora donde corrió, un segundo archivo de Compose, que no está en el repositorio, limitó la CPU de la base. Con media CPU, la base estuvo lista a tiempo en los pasos 3 y 8, y no en dos intentos de la falla provocada 1, con la computadora cargada (pasos 7a y 7b de `SALIDA.md`; la prueba que pasa una vez y falla otra es de [T-N5.5.4](#t-n5-5-4)):

```text
2026-12-09T11:40:19-03:00
$ docker compose --env-file ../../../../pruebas.env up -d --wait db
 Volume guias-g2a-n58_datos Creating 
 Network guias-g2a-n58_default Creating 
 Volume guias-g2a-n58_datos Created 
 Network guias-g2a-n58_default Created 
 Container guias-g2a-n58-db-1 Creating 
 Container guias-g2a-n58-db-1 Created 
 Container guias-g2a-n58-db-1 Starting 
 Container guias-g2a-n58-db-1 Started 
 Container guias-g2a-n58-db-1 Waiting 
container guias-g2a-n58-db-1 is unhealthy
[rc=1]
2026-12-09T11:42:40-03:00
$ docker compose --env-file ../../../../pruebas.env logs db
[…]
db-1  | running bootstrap script ... ok
db-1  | performing post-bootstrap initialization ... ok
[rc=0]
[…]
$ docker compose --env-file ../../../../pruebas.env run --rm -e "ConnectionStrings__TramosPruebas=Host=db;Port=5432;Database=tramos;Username=postgres;Password=$POSTGRES_PASSWORD" pruebas
 Container guias-g2a-n58-db-1 Running 
 Container guias-g2a-n58-db-1 Waiting 
 Container guias-g2a-n58-db-1 Error dependency db failed to start
dependency failed to start: container guias-g2a-n58-db-1 is unhealthy
[rc=1]
```

La base seguía inicializándose (el registro termina en `performing post-bootstrap initialization ... ok`) y `pg_isready` respondía `no response` cinco veces seguidas. Compose la dio por no sana y no corrió las pruebas: `dependency failed to start`, código de salida 1. Con una CPU, la base llegó a lista en 107 segundos (paso 7c):

```text
2026-12-09T11:44:04-03:00
$ docker compose --env-file ../../../../pruebas.env up -d --wait db
 Network guias-g2a-n58_default Creating 
 Volume guias-g2a-n58_datos Creating 
 Volume guias-g2a-n58_datos Created 
 Network guias-g2a-n58_default Created 
 Container guias-g2a-n58-db-1 Creating 
 Container guias-g2a-n58-db-1 Created 
 Container guias-g2a-n58-db-1 Starting 
 Container guias-g2a-n58-db-1 Started 
 Container guias-g2a-n58-db-1 Waiting 
 Container guias-g2a-n58-db-1 Healthy 
[rc=0]
2026-12-09T11:45:51-03:00
```

Dos lecturas. La primera: el código 1 de esa corrida no es una prueba en rojo, porque las pruebas no corrieron; quien mira sólo el código de salida confunde las dos cosas, y la salida de `dotnet test` («Total tests») es la que dice si hubo pruebas. La segunda: la espera hasta `service_healthy` es la que impidió que las pruebas corrieran sobre una base a medio crear, sin cuentas ni esquema; los parámetros de esa espera (`start_period`, `interval`, `retries`) se explican en [T-N6.5.2](#t-n6-5-2)<!-- etapa 6 -->.

Si te pasa, se sigue como en `SALIDA.md` (pasos 7a a 7c): se mira el registro de la base, se la tira con su volumen (a medio crear, la imagen no vuelve a correr sus guiones sobre un volumen que ya tiene datos) y se la levanta de nuevo:

```bash
docker compose --env-file ../../../../pruebas.env logs db
docker compose --env-file ../../../../pruebas.env down -v
docker compose --env-file ../../../../pruebas.env up -d --wait db
```

Si en tu computadora la base tarda más que la espera, se amplía `start_period` en `compose.yaml`, como explica [T-N6.5.2](#t-n6-5-2)<!-- etapa 6 -->.

**Lo que quedó encendido.** Nada: el paso 9 de `SALIDA.md` busca contenedores y volúmenes con el nombre del proyecto y no encuentra ninguno. Comprobarlo es parte de aislar: un volumen viejo hace que la siguiente corrida no cree las cuentas ni el esquema.

**La variante opcional: un contenedor por corrida, desde la prueba.** `ConTestcontainers/BaseDeUnSoloUsoTests.cs`, en la carpeta de pruebas de EJ-N5.8; aquí va el armado de la base y lo demás se lee en esa ruta. Levanta su propia base con `Testcontainers.PostgreSql` 4.17.0, con la imagen del proyecto y los mismos guiones de `db/`, y entra con la cuenta de la aplicación.

```csharp
// ConTestcontainers/BaseDeUnSoloUsoTests.cs (fragmento)
[Explicit("Variante opcional: levanta su propio contenedor desde la prueba y pide acceso a Docker.")]
[Category("Testcontainers")]
public class BaseDeUnSoloUsoTests
{
    private const string Imagen = "postgis/postgis:18-3.7";
    // …
        _base = new PostgreSqlBuilder(Imagen)
            .WithDatabase("tramos")
            .WithEnvironment("TRAMOS_DUENIO_CLAVE", _claveDeLaDuenia)
            .WithEnvironment("TRAMOS_APP_CLAVE", _claveDeLaApp)
            // Los mismos guiones que monta compose.yaml, copiados al contenedor antes de arrancar.
            .WithResourceMapping(File.ReadAllBytes(Path.Combine(ejemplo, "db", "20-cuentas.sh")),
                FilePath.Of("/docker-entrypoint-initdb.d/20-cuentas.sh"))
            .WithResourceMapping(File.ReadAllBytes(Path.Combine(ejemplo, "db", "30-esquema.sh")),
                FilePath.Of("/docker-entrypoint-initdb.d/30-esquema.sh"))
            .WithResourceMapping(File.ReadAllBytes(Path.Combine(ejemplo, "db", "esquema.sql")),
                FilePath.Of("/esquema/esquema.sql"))
            .WithResourceMapping(File.ReadAllBytes(datos), FilePath.Of("/docker-entrypoint-initdb.d/50-datos.sql"))
            .Build();
```

Compila con el resto, y `dotnet test` sin filtro no la corre: `[Explicit]` la deja afuera. En la corrida del paso 12b, con el motivo de hoy:

```text
   NUnit3TestExecutor discovered 10 of 11 NUnit test cases using Current Discovery mode, Non-Explicit run
La_base_de_un_solo_uso_tiene_la_cuenta_de_la_aplicacion_en_su_rol: OneTimeSetUp: Variante opcional: levanta su propio contenedor desde la prueba y pide acceso a Docker.
  Skipped La_base_de_un_solo_uso_tiene_la_cuenta_de_la_aplicacion_en_su_rol [7 ms]
```

**La variante, corrida.** Se pide por su categoría, y la prueba tiene que poder manejar Docker. En el servicio `pruebas` no correría, porque ese contenedor no tiene acceso a Docker. La corrida usó el contenedor del SDK con el socket de Docker de la computadora montado (`/var/run/docker.sock`, la entrada por la que se le dan órdenes a Docker), sólo para esa orden: el contenedor sale con `--rm` y el socket se desmonta con él. Quien recibe el socket manda sobre el Docker de la computadora, que corre como `root` salvo en su modo sin root: puede, por ejemplo, levantar otro contenedor con la carpeta raíz de la computadora montada. La documentación de Docker lo resume así: «only trusted users should be allowed to control your Docker daemon» (sólo usuarios de confianza deberían poder manejar Docker). Por eso el socket se monta sólo con una imagen de confianza, con su etiqueta fija, y sólo en la orden que lo necesita. Desde la raíz del repositorio:

```bash
docker run --rm --user "$(id -u):$(id -g)" --group-add "$(getent group docker | cut -d: -f3)" -e HOME=/tmp \
  -v /var/run/docker.sock:/var/run/docker.sock -v "$PWD":/repo:ro \
  -w /repo/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App mcr.microsoft.com/dotnet/sdk:10.0.403 \
  dotnet test EJ-N5.8-PostGIS-Cuenta-App.slnx --artifacts-path /tmp/artefactos \
  --filter "Category=Testcontainers" --logger "console;verbosity=detailed"
```

Con Docker en tu computadora y sin contenedor, la orden equivalente es `dotnet test EJ-N5.8-PostGIS-Cuenta-App.slnx --filter "Category=Testcontainers"`, desde la carpeta del ejemplo; así no se corrió (SIN VERIFICAR). Lo que pasa sin acceso a Docker sí se corrió: la misma orden, sin el socket ni el grupo `docker`, termina en rojo (`[rc=1]`, `Failed: 1`) con `OneTimeSetUp: DotNet.Testcontainers.Builders.DockerUnavailableException : Docker is either not running or misconfigured.` y `Failed to connect to Docker endpoint at 'unix:///var/run/docker.sock'` (`SALIDA-Testcontainers.md`, «Falla provocada»). No se saltea: falla, y por eso la CI la deja afuera con su categoría ([U-N5.8](#u-n5-8)). La salida, de `SALIDA-Testcontainers.md`, con los contenedores de Testcontainers antes, al terminar y diez segundos después (`[fin]` cierra cada lista):

```text
$ docker ps -a --filter label=org.testcontainers (antes)
[fin]
[…]
   NUnit3TestExecutor discovered 1 of 1 NUnit test cases using Current Discovery mode, Explicit run
Cuenta: tramos_app; en tramos_aplicacion: True

  Passed La_base_de_un_solo_uso_tiene_la_cuenta_de_la_aplicacion_en_su_rol [165 ms]
[…]
Test Run Successful.
Total tests: 1
     Passed: 1
 Total time: 50.1655 Seconds
[rc=0]
[…]
$ docker ps -a --filter label=org.testcontainers (al terminar)
testcontainers-ryuk-dcf801b8-7c64-4524-929c-9c0f1414dce5 testcontainers/ryuk:0.14.0 Up About a minute
[fin]
[…]
$ docker ps -a --filter label=org.testcontainers (segunda mirada)
[fin]
```

Se lee así. El filtro por categoría elige la prueba aunque lleve `[Explicit]` («Explicit run»). La base que levantó la prueba, con `postgis/postgis:18-3.7`, corrió los guiones de `db/`, y la cuenta de la aplicación entró en su rol. La página del módulo de PostgreSQL de Testcontainers muestra la imagen `postgres:15.1` («`new PostgreSqlBuilder("postgres:15.1").Build()`») y no nombra PostGIS (se buscó «postgis» en la página entera); la corrida muestra que la imagen de PostGIS del proyecto también sirve. Al terminar, la base ya no estaba y quedaba Ryuk, el contenedor auxiliar de Testcontainers, que según su documentación borra lo que quedó: «After the tests are finished — whether they are successful or not — Moby Ryuk will take care of the remaining Docker resources and removes them». Diez segundos después se había ido solo. Su imagen es la que pide `Testcontainers` 4.17.0, `testcontainers/ryuk:0.14.0` (digest `sha256:7c1a8a9a47c780ed0f983770a662f80deb115d95cce3e2daa3d12115b8cd28f0`): una imagen más que la del proyecto. El motivo de `[Explicit]` y el comentario del archivo dicen que la variante pide acceso a Docker, y el comentario remite a esta corrida, en `SALIDA-Testcontainers.md`.

| | Base del Compose (esencial) | Testcontainers (opcional) |
| --- | --- | --- |
| Quién levanta la base | Compose, antes de las pruebas | la prueba, en su `OneTimeSetUp` |
| Cuándo se tira | `down -v`, al terminar | al terminar la clase; y Ryuk, si queda algo |
| Qué base es | la del sistema: mismas cuentas, esquema, imagen y espera | la misma imagen y los mismos guiones, copiados al contenedor |
| Qué pide | Docker con Compose | que la prueba maneje Docker; la imagen de Ryuk |
| Estado en esta guía | corrida: 10 de 10 y dos fallas provocadas | corrida: 1 de 1; falla provocada: sin acceso a Docker, en rojo |

Las versiones: PostgreSQL 18.7 con PostGIS 3.7.0, de la imagen fija `postgis/postgis:18-3.7`. La versión 19 de PostgreSQL salió el 2026-11-19, según el sitio de PostgreSQL; esta guía no la corrió, y que Npgsql 10.0.3 la soporte está SIN VERIFICAR. La etiqueta fija evita que una corrida reciba otra versión sin que nadie lo decida.

#### 5. Preguntas guía

- ¿Por qué las pruebas de EJ-N5.8 no pueden limpiar la base, y qué hace el ejemplo en su lugar?
  *Pista:* el primer bloque de la parte 2 y la línea `datos:/var/lib/postgresql` del `compose.yaml`, en la parte 4.
- Corrés las pruebas dos veces seguidas sin `down -v`. ¿Qué pasa con los guiones de inicio en la segunda corrida, y por qué las escrituras se van a encontrar con lo que dejó la primera?
  *Pista:* «Los guiones de `/docker-entrypoint-initdb.d`», en la parte 4, y los códigos fijos de [T-N5.4.2](#t-n5-4-2).
- ¿Por qué las pruebas negativas deshacen su transacción y las de escritura confirman la suya?
  *Pista:* el segundo bloque de la parte 2.
- Una corrida termina con código 1 y no hay ninguna línea `Failed`. ¿Qué pasó, y dónde lo mirás?
  *Pista:* «Una base que no llegó a estar lista no es una prueba en rojo», en la parte 4.
- ¿Qué necesita la variante con Testcontainers que la base del Compose no necesita, y cómo comprobás que no dejó nada encendido?
  *Pista:* «La variante, corrida», en la parte 4, su salida y la tabla que la sigue.
- ¿Por qué el esquema de las pruebas se genera desde las migraciones y no se escribe a mano?
  *Pista:* «De dónde sale el esquema», en la parte 4, y [U-N2.3](#u-n2-3)<!-- etapa 6 -->.
- ¿Cuándo no aplica? Cuando la prueba no toca la base ([U-N5.2](#u-n5-2)), o cuando el motor del sistema es un archivo que la prueba puede crear y borrar, como el SQLite del laboratorio (`PAN` §5.2 y §5.3).
  *Pista:* el primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Las pruebas usan la base de desarrollo de quien las corre | Las pruebas tienen su base, levantada desde cero y tirada con su volumen |
| La base de las pruebas tiene su propio esquema, escrito a mano | El esquema sale de las migraciones del sistema, con un script que lo vuelve a generar |
| La base se publica en un puerto de la computadora «para probar» | La base no se publica; las pruebas la alcanzan por la red del proyecto |
| Las pruebas arrancan apenas el contenedor está corriendo | Las pruebas esperan a que la base esté lista (`service_healthy`) |
| Las claves van en `compose.yaml` | Las claves van en un archivo fuera del clon, con `.env.example` en el repositorio |
| La imagen va con `latest` | La imagen va con su etiqueta fija, y la salida anota su digest |

**Antipatrones.**
- *Limpiar con el superusuario* para que la cuenta de la aplicación pueda volver a escribir: vuelve la falla provocada 1.
- *El volumen que sobrevive:* sin `down -v`, la segunda corrida no crea cuentas ni esquema y encuentra los datos de la primera.
- *Leer el código de salida como resultado de las pruebas:* una base que no llegó a estar lista también da 1.
- *Dar por corrida una variante compilada.*

**Puntos clave.**
- La base de las pruebas es la del sistema, desde cero en cada corrida, y se tira con su volumen.
- Los intentos negativos van en una transacción que se deshace; las escrituras confirman y el aislamiento es la base nueva.
- Las pruebas esperan a la base lista; un código 1 sin `Total tests` no es un rojo.
- Testcontainers es opcional: corrió con la imagen de PostGIS, pide que la prueba maneje Docker y suma la imagen de Ryuk.

#### 7. Anexo

El servicio de las pruebas en `compose.yaml` es el artefacto de este tema. Comentado, por partes:

| Parte | Pregunta que la guía |
| --- | --- |
| `image` de la base | ¿Es la del sistema, con su etiqueta fija? ¿La salida anota su digest? |
| `volumes` de la base | ¿El volumen es con nombre, en la ruta que pide la versión, y se tira con `down -v`? ¿Los guiones se montan de a uno? |
| Los guiones de inicio | ¿Crean las mismas cuentas que el sistema, y la de la aplicación entra en su rol? ¿El esquema se aplica como la dueña? |
| `healthcheck` | ¿Pregunta si la base está lista, no sólo si corre? |
| `ports` | ¿Hace falta publicar la base? |
| El servicio `pruebas` | ¿Usa la imagen del SDK fijada? ¿Monta el repositorio en sólo lectura? ¿Deja `bin/` y `obj/` fuera? |
| La variable | ¿Es la propia de las pruebas, con la cuenta de la aplicación? |
| `depends_on` | ¿Espera a `service_healthy`? |
| Las claves | ¿Salen de un archivo fuera del clon? ¿Compose se detiene si falta una? |

**Lista de verificación.**
- [ ] Cada corrida empieza con un volumen nuevo y termina con `down -v`.
- [ ] Al terminar, no queda ningún contenedor ni volumen del proyecto.
- [ ] El esquema sale de las migraciones, con su script de generación.
- [ ] La base no se publica en la computadora.
- [ ] Las pruebas esperan a la base lista, y la salida muestra `Total tests`.
- [ ] Las claves no están en el repositorio.
- [ ] La variante con Testcontainers, si se usa, tiene su propia `SALIDA.md`.

**Fuentes.**
- `PAN`, §5.2 y §5.3 (ver [T-N5.4.1](#t-n5-4-1)).
- Testcontainers for .NET, [*PostgreSQL*](https://dotnet.testcontainers.org/modules/postgres/) y [*Resource Reaper*](https://dotnet.testcontainers.org/api/resource_reaper/).
- NuGet: [`Testcontainers.PostgreSql` 4.17.0](https://www.nuget.org/packages/Testcontainers.PostgreSql/4.17.0), publicada el 2026-11-16, la vigente; [`NUnit` 4.3.2](https://www.nuget.org/packages/NUnit/4.3.2), publicada el 2024-12-28; [`NUnit3TestAdapter` 5.0.0](https://www.nuget.org/packages/NUnit3TestAdapter/5.0.0), publicada el 2025-02-07; [`Microsoft.NET.Test.Sdk` 17.14.0](https://www.nuget.org/packages/Microsoft.NET.Test.Sdk/17.14.0), publicada el 2025-05-20; [`Microsoft.EntityFrameworkCore` 10.0.12](https://www.nuget.org/packages/Microsoft.EntityFrameworkCore/10.0.12), publicada el 2026-09-08; [`Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3](https://www.nuget.org/packages/Npgsql.EntityFrameworkCore.PostgreSQL/10.0.3), publicada el 2026-07-10.
- Npgsql, [*NpgsqlTransaction*](https://www.npgsql.org/doc/api/Npgsql.NpgsqlTransaction.html), referencia de la API (la página no indica versión).
- PostgreSQL 18, [*pg_trigger*](https://www.postgresql.org/docs/18/catalog-pg-trigger.html), documentación oficial: la columna `tgenabled` (consultada el 2026-12-09).
- Docker, [*Docker Engine security*](https://docs.docker.com/engine/security/): «only trusted users should be allowed to control your Docker daemon» y «This daemon requires `root` privileges unless you opt-in to Rootless mode».
- PostgreSQL, [*Appendix A. PostgreSQL Error Codes*](https://www.postgresql.org/docs/18/errcodes-appendix.html), donde la página anuncia «November 19, 2026: PostgreSQL 19 Released!».
- En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`, con su `SALIDA.md` y su `SALIDA-Testcontainers.md` (corridas del 2026-12-09 y del 2026-12-10); `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/`, en `aa7a889`.
- Consultadas el 2026-12-09.
