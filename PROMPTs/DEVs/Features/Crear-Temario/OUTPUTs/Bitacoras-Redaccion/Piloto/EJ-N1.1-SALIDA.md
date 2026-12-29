Método: corrida en contenedor con turno (carta `EXP2/evidencia/017-carta-piloto.md` §1.1, paso 1)
Fecha-hora: 2026-12-08T21:01:06-03:00 a 21:02:14-03:00
Quién: ejecutor de EJ-N1.1 y de las sondas (fase 1141)

# EJ-N1.1 con el SDK fijado — salida

## Índice

1. Qué se corrió
2. Resultado, paso por paso
3. BLOQUEO parcial: la falla provocada
4. Lo que sirve a la escritura
5. Salida completa
6. Cómo se reproduce

## 1. Qué se corrió

- **Turno:** 880, en i9dev, perfil `prioritario`, 2 CPU y 4 GB, tope 0,5 h; sesión `workspace-dev-9d`. Quedó activo al pedirlo (sin cola) y se cerró «terminado» (salida 0). Duración: 68 s.
- **Imagen:** `mcr.microsoft.com/dotnet/sdk:10.0.403`, digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`, con `--user $(id -u):$(id -g) -e HOME=/tmp`.
- **SDK:** `dotnet --version` da **10.0.403** con el `global.json` de `RG/` (`version 10.0.403`, `rollForward latestPatch`). En la imagen hay un solo SDK (`dotnet --list-sdks`).
- **`RG/`:** montado en `/src` sólo para lectura, rama `construccion/base-tecnica`, commit `79d501f` («Base técnica: aplica la revisión (etapa 0)»), sin cambios locales. De `RG/` sólo se copió `global.json` a `/tmp/ej`.
- **El ejemplo:** se armó en `/tmp/ej`, dentro del contenedor, y se borró con él (`--rm`). Es la solución de U-N1.1 / T-N1.1.2 («Crear una solución con dos proyectos y explicar por qué el `using` solo no alcanza», `ART:L630`, `ART:L645`): una biblioteca `Viales.Dominio` con la clase `Tramo` y una consola `Viales.Consola` que la usa. Los nombres y el dato (`RN-0001-A`, 12,5 km) son ILUSTRATIVO.
- **Contraste:** las capturas `LAB/capturas/L02-dos-proyectos.txt` y `L03-using-sin-referencia.txt` son de dos bibliotecas (`MyProject.Domain` y `MyProject.Infrastructure`) con el SDK 10.0.400; ésta es una biblioteca y una consola, como pide la carta (`dotnet new console`), con el SDK 10.0.403.

## 2. Resultado, paso por paso

| Paso | Orden | rc | Resultado |
| --- | --- | --- | --- |
| 1.2 | `dotnet --version` | 0 | `10.0.403` |
| 1.3 | `dotnet new sln -n Viales` | 0 | crea `Viales.slnx` (el SDK 10 crea `.slnx`, no `.sln`; igual que `LAB/capturas/L01-nueva-solucion.txt`) |
| 1.4 | `dotnet new classlib -n Viales.Dominio -o src/Viales.Dominio --framework net10.0` | 0 | biblioteca creada y restaurada |
| 1.5 | `dotnet new console -n Viales.Consola -o src/Viales.Consola --framework net10.0` | 0 | consola creada y restaurada |
| 1.6 | `dotnet sln add src/Viales.Dominio src/Viales.Consola` | 0 | los dos proyectos en la solución (`dotnet sln list`) |
| 1.7 | `dotnet add src/Viales.Consola reference src/Viales.Dominio` | 0 | `<ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />` en el `.csproj` de la consola |
| 1.8 | `dotnet build` | 0 | `Build succeeded.` 0 avisos, 0 errores |
| 1.9 | `dotnet run --project src/Viales.Consola --no-build` | 0 | `Tramo RN-0001-A: 12.5 km` |
| 1.10 | `dotnet remove src/Viales.Consola reference src/Viales.Dominio` | **0** | **no quitó nada:** «Project reference `../../Viales.Dominio/Viales.Dominio.csproj` could not be found.» La referencia siguió y el build siguiente compiló. Ver §3 |
| 1.11 | `dotnet add … reference …` y `dotnet build src/Viales.Consola` | 0 | «Project already has a reference»; compila |

## 3. BLOQUEO parcial: la falla provocada

BLOQUEO: paso 1.10 (la falla provocada, el `using` sin la referencia) — salida: `dotnet remove src/Viales.Consola reference src/Viales.Dominio` responde «Project reference `../../Viales.Dominio/Viales.Dominio.csproj` could not be found.» con código **0** y no toca el `.csproj`; por eso el build sin referencia compiló (rc 0) y la falla no se vio — prueba de una variable: la misma orden con la ruta del archivo, `dotnet remove src/Viales.Consola reference src/Viales.Dominio/Viales.Dominio.csproj`, que es la forma que quita la referencia en `LAB/capturas/L05-quitar-con-csproj.txt` (SDK 10.0.400).

- **La causa es del guion, no del SDK ni del ejemplo.** `dotnet add … reference` acepta la carpeta, y `dotnet remove … reference` con la carpeta no la encuentra y sale con 0. Es exactamente lo que ya registró `LAB/capturas/L05-quitar-con-carpeta.txt` con el SDK 10.0.400 («could not be found», «código: 0»). Esta corrida lo **repite con el SDK 10.0.403**.
- **No se rodeó:** la carta autoriza un solo contenedor, y no se lanzó otro ni se entró al que corría.
- **La falla misma sigue anclada en L03** (CS0234 y CS0246, rc 1, SDK 10.0.400): un `using` de un proyecto que no está referenciado no compila. Con el SDK 10.0.403 queda **sin medir**.
- **Para el piloto:** los pasos 1.2 a 1.9 salieron con el SDK fijado. Si esto alcanza para no caer a T-N7.3.3 (`ART` §3.3) lo decide la presidencia.

## 4. Lo que sirve a la escritura

- La parte 4 de la sección puede citar los pasos 1.2 a 1.9 de esta salida, y la falla provocada desde L03, con su SDK (10.0.400).
- **Trampa para el novato (V-NOV), medida dos veces:** `dotnet remove <proyecto> reference <carpeta>` no quita nada y sale con 0. Quitar una referencia se hace con la ruta del `.csproj` (L05). Conviene que la sección lo diga si enseña a quitar la referencia para provocar el error.
- `dotnet new sln` da `.slnx` con el SDK 10.0.403.

## 5. Salida completa

Las secciones 0 y 1 del guion, sin cortes. Lo único que no está es una línea que el contenedor escribió por la salida de error: «An issue was encountered verifying workloads. For more information, run "dotnet workload update".», el mismo aviso de L01, ajeno al ejemplo. La salida de las sondas (secciones 2 y 3) está en `PI/Sondas-Versiones.md`.

```text

### 0. Entorno

$ cat /src/global.json
{
  "sdk": {
    "version": "10.0.403",
    "rollForward": "latestPatch",
    "allowPrerelease": false
  }
}
[rc=0]
$ git -C /src rev-parse --abbrev-ref HEAD
construccion/base-tecnica
[rc=0]
$ dotnet --list-sdks
10.0.403 [/usr/share/dotnet/sdk]
[rc=0]

### 1.1 Carpeta de trabajo con el global.json de RG/

global.json
[rc=0]

### 1.2 dotnet --version (desde /tmp/ej, respeta global.json)

$ dotnet --version
10.0.403
[rc=0]

### 1.3 dotnet new sln

$ dotnet new sln -n Viales
The template "Solution File" was created successfully.

[rc=0]
Viales.slnx
global.json

### 1.4 dotnet new classlib

$ dotnet new classlib -n Viales.Dominio -o src/Viales.Dominio --framework net10.0
The template "Class Library" was created successfully.

Processing post-creation actions...
Restoring /tmp/ej/src/Viales.Dominio/Viales.Dominio.csproj:
  Determining projects to restore...
  Restored /tmp/ej/src/Viales.Dominio/Viales.Dominio.csproj (in 91 ms).
Restore succeeded.


[rc=0]
--- src/Viales.Dominio/Tramo.cs
namespace Viales.Dominio;

public class Tramo
{
    public string Codigo { get; }
    public double LongitudKm { get; }

    public Tramo(string codigo, double longitudKm)
    {
        Codigo = codigo;
        LongitudKm = longitudKm;
    }

    public string Describir() => $"Tramo {Codigo}: {LongitudKm} km";
}

### 1.5 dotnet new console

$ dotnet new console -n Viales.Consola -o src/Viales.Consola --framework net10.0
The template "Console App" was created successfully.

Processing post-creation actions...
Restoring /tmp/ej/src/Viales.Consola/Viales.Consola.csproj:
  Determining projects to restore...
  Restored /tmp/ej/src/Viales.Consola/Viales.Consola.csproj (in 68 ms).
Restore succeeded.


[rc=0]
--- src/Viales.Consola/Program.cs
using Viales.Dominio;

var tramo = new Tramo("RN-0001-A", 12.5);
Console.WriteLine(tramo.Describir());

### 1.6 dotnet sln add

$ dotnet sln add src/Viales.Dominio src/Viales.Consola
Project `src/Viales.Dominio/Viales.Dominio.csproj` added to the solution.
Project `src/Viales.Consola/Viales.Consola.csproj` added to the solution.
[rc=0]
$ dotnet sln list
Project(s)
----------
src/Viales.Consola/Viales.Consola.csproj
src/Viales.Dominio/Viales.Dominio.csproj
[rc=0]

### 1.7 dotnet add reference (la consola apunta al dominio)

$ dotnet add src/Viales.Consola reference src/Viales.Dominio
Reference `..\Viales.Dominio\Viales.Dominio.csproj` added to the project.
[rc=0]
$ dotnet list src/Viales.Consola reference
Project reference(s)
--------------------
../Viales.Dominio/Viales.Dominio.csproj
[rc=0]
--- src/Viales.Consola/Viales.Consola.csproj
﻿<Project Sdk="Microsoft.NET.Sdk">

  <ItemGroup>
    <ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />
  </ItemGroup>

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

</Project>

### 1.8 Build

$ dotnet build
  Determining projects to restore...
  Restored /tmp/ej/src/Viales.Consola/Viales.Consola.csproj (in 123 ms).
  1 of 2 projects are up-to-date for restore.
  Viales.Dominio -> /tmp/ej/src/Viales.Dominio/bin/Debug/net10.0/Viales.Dominio.dll
  Viales.Consola -> /tmp/ej/src/Viales.Consola/bin/Debug/net10.0/Viales.Consola.dll

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:06.99
[rc=0]

### 1.9 Corrida

$ dotnet run --project src/Viales.Consola --no-build
Tramo RN-0001-A: 12.5 km
[rc=0]

### 1.10 Falla provocada: el using sin la referencia

$ dotnet remove src/Viales.Consola reference src/Viales.Dominio
Project reference `../../Viales.Dominio/Viales.Dominio.csproj` could not be found.
[rc=0]
$ dotnet list src/Viales.Consola reference
Project reference(s)
--------------------
../Viales.Dominio/Viales.Dominio.csproj
[rc=0]
--- el using sigue en Program.cs:
using Viales.Dominio;
$ dotnet build src/Viales.Consola
  Determining projects to restore...
  All projects are up-to-date for restore.
  Viales.Dominio -> /tmp/ej/src/Viales.Dominio/bin/Debug/net10.0/Viales.Dominio.dll
  Viales.Consola -> /tmp/ej/src/Viales.Consola/bin/Debug/net10.0/Viales.Consola.dll

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:01.38
[rc=0]

### 1.11 Vuelta atras: se repone la referencia y compila de nuevo

$ dotnet add src/Viales.Consola reference src/Viales.Dominio
Project already has a reference to `..\Viales.Dominio\Viales.Dominio.csproj`.
[rc=0]
$ dotnet build src/Viales.Consola
  Determining projects to restore...
  All projects are up-to-date for restore.
  Viales.Dominio -> /tmp/ej/src/Viales.Dominio/bin/Debug/net10.0/Viales.Dominio.dll
  Viales.Consola -> /tmp/ej/src/Viales.Consola/bin/Debug/net10.0/Viales.Consola.dll

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:01.42
[rc=0]

```

## 6. Cómo se reproduce

La orden, desde i9dev (`RG` es la ruta absoluta del repo de guías y `piloto.sh` el guion de abajo, guardado fuera del repo):

```bash
Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 2 4 0.5 \
  "fase 1141 piloto: EJ-N1.1 con SDK 10.0.403 y sondas P-ENM-D.1 y NU1605" -- \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -v "$RG":/src:ro -w /tmp mcr.microsoft.com/dotnet/sdk:10.0.403 \
  bash -c "$(cat piloto.sh)"
```

Para que el paso 1.10 provoque la falla, la orden de quitar lleva la ruta del `.csproj`: `dotnet remove src/Viales.Consola reference src/Viales.Dominio/Viales.Dominio.csproj` (§3).

El guion, literal (el mismo de las sondas):

```bash
set -u
paso(){ echo; echo "### $1"; echo; }
fin(){ echo "[rc=$1]"; }
corre(){ echo "\$ $*"; "$@"; r=$?; fin $r; return $r; }
export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1

paso "0. Entorno"
corre cat /src/global.json
corre git -C /src rev-parse --abbrev-ref HEAD 2>/dev/null || echo "(git no disponible en la imagen o repo sin acceso)"
corre dotnet --list-sdks

# ================================================================ 1. EJ-N1.1
paso "1.1 Carpeta de trabajo con el global.json de RG/"
mkdir -p /tmp/ej && cp /src/global.json /tmp/ej/ && cd /tmp/ej && ls -A; fin $?
paso "1.2 dotnet --version (desde /tmp/ej, respeta global.json)"
corre dotnet --version
paso "1.3 dotnet new sln"
corre dotnet new sln -n Viales
ls -A
paso "1.4 dotnet new classlib"
corre dotnet new classlib -n Viales.Dominio -o src/Viales.Dominio --framework net10.0
rm -f src/Viales.Dominio/Class1.cs
cat > src/Viales.Dominio/Tramo.cs <<'CS'
namespace Viales.Dominio;

public class Tramo
{
    public string Codigo { get; }
    public double LongitudKm { get; }

    public Tramo(string codigo, double longitudKm)
    {
        Codigo = codigo;
        LongitudKm = longitudKm;
    }

    public string Describir() => $"Tramo {Codigo}: {LongitudKm} km";
}
CS
echo "--- src/Viales.Dominio/Tramo.cs"; cat src/Viales.Dominio/Tramo.cs
paso "1.5 dotnet new console"
corre dotnet new console -n Viales.Consola -o src/Viales.Consola --framework net10.0
cat > src/Viales.Consola/Program.cs <<'CS'
using Viales.Dominio;

var tramo = new Tramo("RN-0001-A", 12.5);
Console.WriteLine(tramo.Describir());
CS
echo "--- src/Viales.Consola/Program.cs"; cat src/Viales.Consola/Program.cs
paso "1.6 dotnet sln add"
corre dotnet sln add src/Viales.Dominio src/Viales.Consola
corre dotnet sln list
paso "1.7 dotnet add reference (la consola apunta al dominio)"
corre dotnet add src/Viales.Consola reference src/Viales.Dominio
corre dotnet list src/Viales.Consola reference
echo "--- src/Viales.Consola/Viales.Consola.csproj"; cat src/Viales.Consola/Viales.Consola.csproj
paso "1.8 Build"
corre dotnet build
paso "1.9 Corrida"
corre dotnet run --project src/Viales.Consola --no-build
paso "1.10 Falla provocada: el using sin la referencia"
corre dotnet remove src/Viales.Consola reference src/Viales.Dominio
corre dotnet list src/Viales.Consola reference
echo "--- el using sigue en Program.cs:"; head -1 src/Viales.Consola/Program.cs
corre dotnet build src/Viales.Consola
paso "1.11 Vuelta atras: se repone la referencia y compila de nuevo"
corre dotnet add src/Viales.Consola reference src/Viales.Dominio
corre dotnet build src/Viales.Consola

# ================================================================ sondas
sonda(){ # $1 carpeta, resto: "Id Version" por paquete
  d=/tmp/sondas/$1; shift; mkdir -p "$d"; cp /src/global.json "$d/"
  { echo '<Project Sdk="Microsoft.NET.Sdk">'
    echo '  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>'
    echo '  <ItemGroup>'
    for p in "$@"; do set -- $p; echo "    <PackageReference Include=\"$1\" Version=\"$2\" />"; done
    echo '  </ItemGroup>'
    echo '</Project>'; } > "$d/Sonda.csproj"
  echo "--- $d/Sonda.csproj"; cat "$d/Sonda.csproj"
  (cd "$d" && corre dotnet restore Sonda.csproj); r=$?
  if [ $r = 0 ]; then
    (cd "$d" && corre dotnet list Sonda.csproj package --include-transitive | grep -Ei 'Project|Top-level|Transitive|EntityFramework|Npgsql|Topology|bunit|AspNetCore.Components|Requested' )
    (cd "$d" && corre dotnet build Sonda.csproj --no-restore -nologo -v q)
  fi
  echo "RESTORE $d rc=$r"
}
paso "2.a Sonda P-ENM-D.1, combinacion de la casa: EF Core 10.0.12 + Npgsql 10.0.3 (+ NetTopologySuite)"
sonda enmd1-a "Microsoft.EntityFrameworkCore 10.0.12" "Microsoft.EntityFrameworkCore.Design 10.0.12" "Npgsql.EntityFrameworkCore.PostgreSQL 10.0.3" "Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite 10.0.3"
paso "2.b Sonda P-ENM-D.1, combinacion vigente: EF Core 10.0.16 + Npgsql 10.0.4 (+ NetTopologySuite)"
sonda enmd1-b "Microsoft.EntityFrameworkCore 10.0.16" "Microsoft.EntityFrameworkCore.Design 10.0.16" "Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4" "Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite 10.0.4"
paso "2.c Control (variante adicional): EF Core 10.0.12 + Npgsql 10.0.4, la mezcla que la nota del props da por incompatible"
sonda enmd1-c "Microsoft.EntityFrameworkCore 10.0.12" "Microsoft.EntityFrameworkCore.Design 10.0.12" "Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4" "Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite 10.0.4"

paso "3.a Sonda NU1605: bunit 2.15.2 + Microsoft.AspNetCore.Components.WebAssembly 10.0.11"
sonda nu1605-a "bunit 2.15.2" "Microsoft.AspNetCore.Components.WebAssembly 10.0.11"
paso "3.b Sonda NU1605: bunit 2.15.2 + Microsoft.AspNetCore.Components.WebAssembly 10.0.13"
sonda nu1605-b "bunit 2.15.2" "Microsoft.AspNetCore.Components.WebAssembly 10.0.13"
paso "3.c Variante adicional: con el Directory.Packages.props de RG/ (WebAssembly 10.0.11) y VersionOverride 10.0.13 en el proyecto"
d=/tmp/sondas/nu1605-c; mkdir -p "$d"; cp /src/global.json /src/Directory.Packages.props "$d/"
cat > "$d/Sonda.csproj" <<'XML'
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable></PropertyGroup>
  <ItemGroup>
    <PackageReference Include="bunit" />
    <PackageReference Include="Microsoft.AspNetCore.Components.WebAssembly" VersionOverride="10.0.13" />
  </ItemGroup>
</Project>
XML
echo "--- $d/Sonda.csproj"; cat "$d/Sonda.csproj"
(cd "$d" && corre dotnet restore Sonda.csproj); echo "RESTORE $d rc=$?"

paso "Fin"
```

## Falla provocada, repetida por la presidencia (turno 884, 2026-12-08 21:2x)

El guion del ejecutor no quitó la referencia, porque `dotnet remove … reference <carpeta>` salió con 0. La presidencia repitió la falla de otra forma: el `using` y la referencia nunca se agregan. Se corrió en un solo contenedor con turno, con el SDK de `global.json` de `RG/`:

```text
dotnet --version                      → 10.0.403
dotnet build Tramos.App (sin referencia):
Tramos.App/Program.cs(1,7): error CS0246: The type or namespace name 'Tramos' could not be found (are you missing a using directive or an assembly reference?)
    1 Error(s)
dotnet add Tramos.App reference Tramos.Dominio/Tramos.Dominio.csproj
Reference `..\Tramos.Dominio\Tramos.Dominio.csproj` added to the project.
dotnet build Tramos.App               → 0 Error(s)
dotnet run --project Tramos.App       → Tramo RN99990020   (dato ILUSTRATIVO)
```

Con el SDK fijado, el código es **CS0246**, no CS0234. Esto cierra el hallazgo H1 de la revisión.
