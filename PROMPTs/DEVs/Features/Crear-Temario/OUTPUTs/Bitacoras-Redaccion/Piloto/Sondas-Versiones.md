Método: corrida en contenedor con turno (carta `EXP2/evidencia/017-carta-piloto.md` §1.1, pasos 2 y 3)
Fecha-hora: 2026-12-08T21:01:06-03:00 a 21:02:14-03:00
Quién: ejecutor de EJ-N1.1 y de las sondas (fase 1141)

# Sondas de versiones del piloto: P-ENM-D.1 y NU1605

## Índice

1. Cómo se corrió
2. Resultados
3. Lo que dice nuget.org
4. Recomendación
5. Lo que no se midió
6. Salida completa

## 1. Cómo se corrió

En el mismo contenedor que EJ-N1.1 (turno 880, i9dev, `mcr.microsoft.com/dotnet/sdk:10.0.403`, SDK 10.0.403; detalle, guion literal y orden en `PI/EJ-N1.1-SALIDA.md` §1 y §6). Cada sonda es una biblioteca `net10.0` en `/tmp/sondas/<id>`, **fuera de `RG/`**, con el `global.json` de `RG/` y los paquetes con versión explícita en el `.csproj` (sin `Directory.Packages.props`, salvo 3.c). Se corrió `dotnet restore`; si salía 0, también `dotnet list package --include-transitive` y `dotnet build --no-restore`. Las sondas 2.c y 3.c son variantes que la carta no pide; se agregaron porque cuestan lo mismo y sostienen la recomendación.

## 2. Resultados

| Sonda | Paquetes (versión pedida) | restore | build | Lo que resolvió o el error |
| --- | --- | --- | --- | --- |
| 2.a P-ENM-D.1, la de referencia | EF Core 10.0.12, EF Core Design 10.0.12, Npgsql.EFCore.PostgreSQL 10.0.3, …NetTopologySuite 10.0.3 | **0** | 0 (0 avisos) | todo en lo pedido; transitivos: EF Core Relational 10.0.12, Npgsql 10.0.3, Npgsql.NetTopologySuite 10.0.3, NetTopologySuite 2.6.0, NetTopologySuite.IO.PostGis 2.1.0 |
| 2.b P-ENM-D.1, la vigente | EF Core 10.0.16, Design 10.0.16, Npgsql.EFCore.PostgreSQL 10.0.4, …NetTopologySuite 10.0.4 | **0** | 0 (0 avisos) | todo en lo pedido; transitivos: Relational 10.0.16, Npgsql 10.0.4, Npgsql.NetTopologySuite 10.0.4, NetTopologySuite 2.6.0, IO.PostGis 2.1.0 |
| 2.c control (adicional) | EF Core 10.0.12 y Design 10.0.12, con Npgsql.EFCore.PostgreSQL 10.0.4 y …NetTopologySuite 10.0.4 | **1** | — | `error NU1605: Warning As Error: Detected package downgrade: Microsoft.EntityFrameworkCore from 10.0.15 to 10.0.12` (`Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4 -> Microsoft.EntityFrameworkCore (>= 10.0.15 && < 11.0.0)`) |
| 3.a NU1605 | bunit 2.15.2 con Microsoft.AspNetCore.Components.WebAssembly 10.0.11 | **1** | — | `error NU1605: Warning As Error: Detected package downgrade: Microsoft.AspNetCore.Components.WebAssembly from 10.0.13 to 10.0.11` (`bunit 2.15.2 -> Microsoft.AspNetCore.Components.WebAssembly (>= 10.0.13)`) |
| 3.b NU1605 | bunit 2.15.2 con WebAssembly 10.0.13 | **0** | 0 (0 avisos) | todo Components en 10.0.13 (Components, Web, Forms, Authorization, WebAssembly.Authentication, Analyzers) |
| 3.c (adicional) | el `Directory.Packages.props` de `RG/` (WebAssembly 10.0.11) y en el proyecto `bunit` sin versión y `WebAssembly` con `VersionOverride="10.0.13"` | **0** | no se corrió | restaura: el `VersionOverride` de un solo proyecto evita el NU1605 sin tocar la versión central de la guía 7 |

En la sonda de la etapa 0 (`RG/Ejemplos/SALIDA-base-tecnica.md`) el NU1605 de 3.a ya había salido; acá se repite aislado y se agrega el caso que pasa.

## 3. Lo que dice nuget.org

Los `.nuspec` oficiales, abiertos el 2026-12-08:

- https://api.nuget.org/v3-flatcontainer/npgsql.entityframeworkcore.postgresql/10.0.4/npgsql.entityframeworkcore.postgresql.nuspec — `<dependency id="Microsoft.EntityFrameworkCore" version="[10.0.15, 11.0.0)" include="All" />`.
- https://api.nuget.org/v3-flatcontainer/npgsql.entityframeworkcore.postgresql/10.0.3/npgsql.entityframeworkcore.postgresql.nuspec — `<dependency id="Microsoft.EntityFrameworkCore" version="[10.0.4, 11.0.0)" include="All" />`.
- https://api.nuget.org/v3-flatcontainer/bunit/2.15.2/bunit.nuspec — `<dependency id="Microsoft.AspNetCore.Components.WebAssembly" version="10.0.13" exclude="Build,Analyzers" />` (para `net10.0`; una versión sin corchetes es un mínimo).

Coinciden con lo medido: 2.c y 3.a fallan porque una referencia directa pide menos que el mínimo de una dependencia, y NuGet trata el NU1605 como error.

## 4. Recomendación

**P-ENM-D.1** (la decide quien pidió, `ART:L1642`; lo que sigue es la medida y la recomendación técnica):
- **Las dos combinaciones restauran y compilan limpias** con el SDK 10.0.403, con NetTopologySuite incluido. Ninguna de las dos queda descartada por NuGet.
- **Se recomienda dejar la de referencia, EF Core 10.0.12 con Npgsql 10.0.3,** como está en `RG/Directory.Packages.props`. Sigue la regla de `ART` §3.1 (`ART:L230`): se fija la versión de referencia, y la vigente entra sólo con una corrida que la pruebe. Esta corrida prueba el restore y el build, no el uso.
- **Si se decide la vigente,** EF Core, EF Core Design y los dos de Npgsql suben juntos, en el mismo cambio: 2.c muestra que Npgsql 10.0.4 con EF Core 10.0.12 no restaura.
- **Lo que falta para cerrarla del todo:** EJ-N2.15 con las dos combinaciones contra una base PostgreSQL (`ENM-D` D16), que este piloto no corrió (§5).

**NU1605** (bunit y WebAssembly):
- **El conflicto está en un solo caso:** un proyecto que referencia de forma directa bunit 2.15.2 y WebAssembly 10.0.11. Con 10.0.13 restaura y compila (3.b).
- **Se recomienda que los proyectos de pruebas de la guía 2 que necesiten WebAssembly directo lleven `VersionOverride="10.0.13"`** y que la versión central quede en 10.0.11 para la guía 7, que la fija UICascaron. Así se mantiene un solo `Directory.Packages.props`, y 3.c lo mide. La otra opción del props, un `Directory.Packages.props` anidado en `Ejemplos/07-Movil/`, no se midió.
- **La guía 2 tiene que declarar** que usa WebAssembly 10.0.13 por bunit, con su fuente (el `.nuspec` de §3). Hoy el temario no la nombra (comentario de `RG/Directory.Packages.props`).

## 5. Lo que no se midió

- El uso de EF Core contra PostgreSQL (migraciones, consultas, tipos espaciales) con cualquiera de las dos combinaciones: EJ-N2.15 queda A CONSTRUIR.
- El build de 3.c y el caso de un proyecto de la guía 2 que referencia sólo bunit (sin WebAssembly directo) con el `Directory.Packages.props` de `RG/`: por lo que dicen el `.nuspec` y el comentario del props, tomaría 10.0.13 de forma transitiva sin error (SIN VERIFICAR).
- El `Directory.Packages.props` anidado en `Ejemplos/07-Movil/`.
- Sqlite 10.0.11 contra EF Core 10.0.12 (la otra pregunta abierta del props): fuera de esta carta.

## 6. Salida completa

Las secciones 2 y 3 del guion, sin cortes (las secciones 0 y 1 están en `PI/EJ-N1.1-SALIDA.md`).

```text
### 2.a Sonda P-ENM-D.1, combinacion de la casa: EF Core 10.0.12 + Npgsql 10.0.3 (+ NetTopologySuite)

--- /tmp/sondas/enmd1-a/Sonda.csproj
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.EntityFrameworkCore" Version="10.0.12" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Design" Version="10.0.12" />
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL" Version="10.0.3" />
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite" Version="10.0.3" />
  </ItemGroup>
</Project>
$ dotnet restore Sonda.csproj
  Determining projects to restore...
  Restored /tmp/sondas/enmd1-a/Sonda.csproj (in 9.67 sec).
[rc=0]
$ dotnet list Sonda.csproj package --include-transitive
  Determining projects to restore...
  All projects are up-to-date for restore.
Project 'Sonda' has the following package references
   Top-level Package                                             Requested   Resolved
   > Microsoft.EntityFrameworkCore                               10.0.12     10.0.12 
   > Microsoft.EntityFrameworkCore.Design                        10.0.12     10.0.12 
   > Npgsql.EntityFrameworkCore.PostgreSQL                       10.0.3      10.0.3  
   > Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite      10.0.3      10.0.3  
   Transitive Package                                           Resolved
   > Microsoft.EntityFrameworkCore.Abstractions                 10.0.12 
   > Microsoft.EntityFrameworkCore.Analyzers                    10.0.12 
   > Microsoft.EntityFrameworkCore.Relational                   10.0.12 
   > NetTopologySuite                                           2.6.0   
   > NetTopologySuite.IO.PostGis                                2.1.0   
   > Npgsql                                                     10.0.3  
   > Npgsql.NetTopologySuite                                    10.0.3  
$ dotnet build Sonda.csproj --no-restore -nologo -v q

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:01.74
[rc=0]
RESTORE /tmp/sondas/enmd1-a rc=0

### 2.b Sonda P-ENM-D.1, combinacion vigente: EF Core 10.0.16 + Npgsql 10.0.4 (+ NetTopologySuite)

--- /tmp/sondas/enmd1-b/Sonda.csproj
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.EntityFrameworkCore" Version="10.0.16" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Design" Version="10.0.16" />
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL" Version="10.0.4" />
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite" Version="10.0.4" />
  </ItemGroup>
</Project>
$ dotnet restore Sonda.csproj
  Determining projects to restore...
  Restored /tmp/sondas/enmd1-b/Sonda.csproj (in 2.54 sec).
[rc=0]
$ dotnet list Sonda.csproj package --include-transitive
  Determining projects to restore...
  All projects are up-to-date for restore.
Project 'Sonda' has the following package references
   Top-level Package                                             Requested   Resolved
   > Microsoft.EntityFrameworkCore                               10.0.16     10.0.16 
   > Microsoft.EntityFrameworkCore.Design                        10.0.16     10.0.16 
   > Npgsql.EntityFrameworkCore.PostgreSQL                       10.0.4      10.0.4  
   > Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite      10.0.4      10.0.4  
   Transitive Package                                           Resolved
   > Microsoft.EntityFrameworkCore.Abstractions                 10.0.16 
   > Microsoft.EntityFrameworkCore.Analyzers                    10.0.16 
   > Microsoft.EntityFrameworkCore.Relational                   10.0.16 
   > NetTopologySuite                                           2.6.0   
   > NetTopologySuite.IO.PostGis                                2.1.0   
   > Npgsql                                                     10.0.4  
   > Npgsql.NetTopologySuite                                    10.0.4  
$ dotnet build Sonda.csproj --no-restore -nologo -v q

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:01.36
[rc=0]
RESTORE /tmp/sondas/enmd1-b rc=0

### 2.c Control (variante adicional): EF Core 10.0.12 + Npgsql 10.0.4, la mezcla que la nota del props da por incompatible

--- /tmp/sondas/enmd1-c/Sonda.csproj
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.EntityFrameworkCore" Version="10.0.12" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Design" Version="10.0.12" />
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL" Version="10.0.4" />
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite" Version="10.0.4" />
  </ItemGroup>
</Project>
$ dotnet restore Sonda.csproj
  Determining projects to restore...
/tmp/sondas/enmd1-c/Sonda.csproj : error NU1605: Warning As Error: Detected package downgrade: Microsoft.EntityFrameworkCore from 10.0.15 to 10.0.12. Reference the package directly from the project to select a different version. 
/tmp/sondas/enmd1-c/Sonda.csproj : error NU1605:  Sonda -> Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4 -> Microsoft.EntityFrameworkCore (>= 10.0.15 && < 11.0.0) 
/tmp/sondas/enmd1-c/Sonda.csproj : error NU1605:  Sonda -> Microsoft.EntityFrameworkCore (>= 10.0.12)
  Failed to restore /tmp/sondas/enmd1-c/Sonda.csproj (in 1.78 sec).
[rc=1]
RESTORE /tmp/sondas/enmd1-c rc=1

### 3.a Sonda NU1605: bunit 2.15.2 + Microsoft.AspNetCore.Components.WebAssembly 10.0.11

--- /tmp/sondas/nu1605-a/Sonda.csproj
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="bunit" Version="2.15.2" />
    <PackageReference Include="Microsoft.AspNetCore.Components.WebAssembly" Version="10.0.11" />
  </ItemGroup>
</Project>
$ dotnet restore Sonda.csproj
  Determining projects to restore...
/tmp/sondas/nu1605-a/Sonda.csproj : error NU1605: Warning As Error: Detected package downgrade: Microsoft.AspNetCore.Components.WebAssembly from 10.0.13 to 10.0.11. Reference the package directly from the project to select a different version. 
/tmp/sondas/nu1605-a/Sonda.csproj : error NU1605:  Sonda -> bunit 2.15.2 -> Microsoft.AspNetCore.Components.WebAssembly (>= 10.0.13) 
/tmp/sondas/nu1605-a/Sonda.csproj : error NU1605:  Sonda -> Microsoft.AspNetCore.Components.WebAssembly (>= 10.0.11)
  Failed to restore /tmp/sondas/nu1605-a/Sonda.csproj (in 4.32 sec).
[rc=1]
RESTORE /tmp/sondas/nu1605-a rc=1

### 3.b Sonda NU1605: bunit 2.15.2 + Microsoft.AspNetCore.Components.WebAssembly 10.0.13

--- /tmp/sondas/nu1605-b/Sonda.csproj
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="bunit" Version="2.15.2" />
    <PackageReference Include="Microsoft.AspNetCore.Components.WebAssembly" Version="10.0.13" />
  </ItemGroup>
</Project>
$ dotnet restore Sonda.csproj
  Determining projects to restore...
  Restored /tmp/sondas/nu1605-b/Sonda.csproj (in 2.22 sec).
[rc=0]
$ dotnet list Sonda.csproj package --include-transitive
  Determining projects to restore...
  All projects are up-to-date for restore.
Project 'Sonda' has the following package references
   Top-level Package                                  Requested   Resolved
   > bunit                                            2.15.2      2.15.2  
   > Microsoft.AspNetCore.Components.WebAssembly      10.0.13     10.0.13 
   Transitive Package                                                Resolved
   > Microsoft.AspNetCore.Components                                 10.0.13 
   > Microsoft.AspNetCore.Components.Analyzers                       10.0.13 
   > Microsoft.AspNetCore.Components.Authorization                   10.0.13 
   > Microsoft.AspNetCore.Components.Forms                           10.0.13 
   > Microsoft.AspNetCore.Components.Web                             10.0.13 
   > Microsoft.AspNetCore.Components.WebAssembly.Authentication      10.0.13 
$ dotnet build Sonda.csproj --no-restore -nologo -v q

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:00.80
[rc=0]
RESTORE /tmp/sondas/nu1605-b rc=0

### 3.c Variante adicional: con el Directory.Packages.props de RG/ (WebAssembly 10.0.11) y VersionOverride 10.0.13 en el proyecto

--- /tmp/sondas/nu1605-c/Sonda.csproj
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="bunit" />
    <PackageReference Include="Microsoft.AspNetCore.Components.WebAssembly" VersionOverride="10.0.13" />
  </ItemGroup>
</Project>
$ dotnet restore Sonda.csproj
  Determining projects to restore...
  Restored /tmp/sondas/nu1605-c/Sonda.csproj (in 252 ms).
[rc=0]
RESTORE /tmp/sondas/nu1605-c rc=0

### Fin

```
