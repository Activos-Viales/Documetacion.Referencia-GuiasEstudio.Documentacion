Método: sonda de versiones (despacho 1149, «Sonda, antes de la ola A»; decisión 6 de la presidencia)
Fecha-hora: 2026-12-09T11:11–11:15-03:00
Quién: ejecutor de U-N5.1 (fase 1149)

# Sonda de versiones de la guía 2

## 1. Versiones y fechas en nuget.org (para la tabla de versiones de la guía)

Fuente: la API oficial de nuget.org, consultada el 2026-12-09 a las 11:1x: `https://api.nuget.org/v3/registration5-gz-semver2/<id>/index.json` (fecha `published` de cada versión) y `https://api.nuget.org/v3-flatcontainer/<id>/index.json` (lista de versiones). La página de cada una es `https://www.nuget.org/packages/<id>/<versión>`. «Laboratorio» = la versión de `LE/tests` en `59399ba` (TR §9, E1).

| Paquete | Laboratorio | Publicada | Vigente estable | Publicada | Salto |
|---|---|---|---|---|---|
| NUnit.Analyzers | 4.7.0 | 2025-04-01 | 4.15.0 | 2026-09-12 | menor (misma 4.x) |
| coverlet.collector | 6.0.4 | 2025-01-19 | 10.1.1 | 2026-11-15 | mayor (6.0.4 es la última 6.x) |
| Appium.WebDriver | 8.0.0 | 2025-05-31 | 9.1.0 | 2026-12-01 | mayor (la última 8.x es 8.4.0, 2026-09-09) |

Las tres versiones del laboratorio existen, están listadas y no tienen aviso de obsolescencia en el registro. Con la regla de `ART` §3.1, la tabla de la guía fija la del laboratorio con esta fecha y su enlace; la vigente queda como dato, sin corrida que la pruebe. **No entran al props:** ningún AC de la fase 1149 los usa (despacho, «Quién construye qué»).

Control de lo que queda (despacho: «NUnit 4.3.2 y Mvc.Testing 10.0.11 quedan»): NUnit 4.3.2 (2024-12-28) y 5.0.0 (2026-09-27, vigente); Mvc.Testing 10.0.11 (2026-08-11), 11.0.0 (2026-11-10) y 11.0.1 (2026-12-08, vigente). Sin cambios.

## 2. Microsoft.Playwright.NUnit 1.62.1: no está en nuget.org

Se buscó desde tres ángulos:
1. **Lista de versiones** (flatcontainer, 104 versiones): `… 1.61.0, 1.62.0, 1.63.0, 1.64.0, 1.64.1, 1.65.0, 1.65.1, 1.65.2`. No hay 1.62.1. La vigente es 1.65.2 (2026-12-01); la del props, 1.62.0 (2026-08-11).
2. **Registro** (catálogo con fecha de cada versión, listadas o no): trae 1.62.0 y no trae 1.62.1.
3. **`dotnet restore`** en una copia de prueba fuera de `RG/` (un proyecto con `PackageReference Include="Microsoft.Playwright.NUnit"`, el `global.json` de `RG/` y su `Directory.Packages.props`), dos veces en el mismo contenedor:
   - control, con 1.62.0: `Restored /w/control/Sonda.csproj (in 19.6 sec).`, rc=0;
   - sonda, con 1.62.1: `warning NU1603: Sonda depends on Microsoft.Playwright.NUnit (>= 1.62.1) but Microsoft.Playwright.NUnit 1.62.1 was not found. Microsoft.Playwright.NUnit 1.63.0 was resolved instead.`, rc=0.

   Imagen: `mcr.microsoft.com/dotnet/sdk:10.0.403` (`sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`), `dotnet --version` 10.0.403. Turno 1227 (prioritario, i9dev, 2 CPU / 4 GB): pedido 11:11:55, en cola por carga de i9dev, terminado 11:15:19 (≈ 0,06 h).

**Resultado, con la regla del despacho:** 1.62.1 no existe → **el props no cambia** (sigue 1.62.0) y **EJ-N5.11 pasa a la 1221**. La presidencia avisa a INFRA (decisión 4). Nota: el restore no falla con 1.62.1, sube solo a 1.63.0 con un aviso; por eso no alcanza «compila» como prueba de la versión.

## 3. Para la presidencia (sin decidir nada)

- `v1.62.1` es la etiqueta de la imagen del navegador (`mcr.microsoft.com/playwright:v1.62.1-noble`), no la del paquete .NET. EJ-N3.9 ya corrió esa imagen con el cliente `Microsoft.Playwright` 1.62.0 del props (su `SALIDA.md`, línea 455, 2026-12-09 13:03 UTC). Si la condición de la sonda buscaba que cliente y servidor sean compatibles, esa corrida es evidencia de que 1.62.0 con `v1.62.1-noble` funciona, y EJ-N5.11 podría quedarse en la 1149 sin tocar el props. La regla escrita manda pasarlo a la 1221; lo aplico así.
- No quedó nada encendido: `docker ps -a --filter name=guias-g2a` vacío, sin volúmenes `guias-g2a-*`.
