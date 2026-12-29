# Base técnica — aplicación de la revisión (fase 1137, etapa 0)

Carta `013` §3. Rama local `construccion/base-tecnica` en `RG/`: commit **`79d501f`** sobre `e822ddf`, autor y committer `Claude <noreply@anthropic.com>`, con `Co-Authored-By`. Sin push y sin contenedores. 4 archivos, +75/−6.

## Decisión por hallazgo

| Id | Decisión | Qué se hizo | Verificación |
| --- | --- | --- | --- |
| H-1 | **Aplicado** | `global.json`: `rollForward` `latestFeature` → `latestPatch`. | Se verifica en el piloto, en una máquina con dos bandas |
| H-2 | **Aplicado como deuda** | Sin versión inventada; comentario en el props y deuda para la presidencia (abajo) | — |
| H-3 | **Aplicado** | `SALIDA-base-tecnica.md`: sección «Cómo se reproduce», con el guion literal que corrió el turno 858, la orden `docker run` y la imagen `sdk:10.0.403`, y cómo se marca la tabla «En la cache» | La orden no se volvió a correr (§3 de la carta) |
| H-4 | **Aplicado** | «fase 1137» → «etapa 0» en `.gitattributes:L1` y `Directory.Packages.props:L3` y `:L67`; lo omitido: «las líneas del lanzador, ajenas a la verificación». El mensaje de `e822ddf` queda (sin push) | `git grep 1137` vacío |
| H-5 | **Aplicado en parte** | Comentario en el grupo de la guía 7: Sqlite 10.0.11 contra 10.0.12, EF Core transitivo y WebAssembly 10.0.13 por bunit; opciones para el piloto: props anidado en `Ejemplos/07-Movil/` o `VersionOverride`. **No** se crea el props anidado: es una decisión de estructura que pide una corrida | Se verifica en el piloto |
| H-6 | **Aplicado** | `.gitattributes`: `Dockerfile text eol=lf`; `binary` para `*.ttf`, `*.otf`, `*.woff`, `*.woff2`, `*.webp`, `*.qgz`, `*.gpkg`, `*.mbtiles`, `*.sqlite` y `*.db` | `git check-attr`: `Dockerfile` da `eol: lf` en la raíz y en subcarpetas; `*.woff2` da `binary` |

## Motivos

- **H-1.** Abrí la fuente: Microsoft Learn, «global.json overview» (https://learn.microsoft.com/en-us/dotnet/core/tools/global-json, consultada el 2026-12-08). `latestPatch`: «Uses the latest installed patch level that matches the requested major, minor, and feature band with a patch level that's greater than or equal to the specified value». `latestFeature`: «Uses the highest installed feature band and patch level that matches the requested major and minor». Con `latestFeature`, una máquina con 10.0.5xx compila con esa banda, y eso contradice «un SDK para todos» (`PLAN:L328`) y «mismo SDK» (T-N6.3.2, `ART:L1319`). Es también la política de la PoC de la guía 7 (`ART:L1288`). En la imagen de la corrida hay un solo SDK (`dotnet --list-sdks`: `10.0.403`), así que la documentación indica que las dos políticas eligen el mismo. `SALIDA` lo declara como cambio posterior a la corrida.
- **H-2.** `ART:L229` manda que la etapa 0 fije las versiones con fuente oficial y fecha. La carta 013 no autoriza fijarlas: queda como deuda.
- **H-3.** El guion literal estaba en el área temporal del constructor, con el mismo contenido que produjo la salida. Se copió sin cambios y no tiene nada privado.
- **H-5.** Sólo se agrega un comentario, porque cambiar la estructura toca versiones efectivas y la carta prohíbe correr contenedores.

## Deuda para la presidencia (E-1, `ART:L229`)

Siguen **SIN VERIFICAR**: Scalar (`Scalar.AspNetCore`, NuGet), NetTopologySuite directo (NuGet), QGIS, Docker Engine y Compose, y GitHub Actions. La etapa 0 no cierra E-1 hasta fijarlos con fuente oficial y fecha. Los dos NuGet entran al `Directory.Packages.props`, y conviene medirlos en la sonda del piloto.

## Para el piloto

1. `latestPatch` en una máquina con dos bandas de 10.0.
2. NU1605 entre bunit 2.15.2 y WebAssembly 10.0.11.
3. Sqlite 10.0.11 contra 10.0.12, y la opción de props anidado o `VersionOverride`.
4. P-ENM-D.1, P-ENM-A.3 y P-NODE.1, sin cambios.

## Lo privado

`git grep` sin hosts, rutas propias, PushDispatch, MyAI, SigmaVial ni el número de fase («workspace» sólo en el `.gitignore` original).

Sigue: presidencia · cierre de la fase 1137
