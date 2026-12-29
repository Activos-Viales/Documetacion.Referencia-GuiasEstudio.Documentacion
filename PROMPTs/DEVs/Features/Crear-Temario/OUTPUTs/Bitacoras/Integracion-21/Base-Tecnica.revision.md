# Base técnica — revisión (fase 1137, etapa 0)

Carta `013` §2. Leído: rama `construccion/base-tecnica` (`e822ddf`, 16 archivos), el informe, `ART` 2.1 (§3.1 L229; §5.1.3 L779-L786; §5.2.1 L958-L967; §5.4.1 L1061; §5.6.1 L1226; §5.7.1 L1288; T-N6.3.2 L1319) y `PLAN` §5.4 y §5.5. Sin cómputo.

**Lo que pasa sin hallazgo:**
- **Versiones:** las 22 `PackageVersion` coinciden una por una con la columna «se fija» o la referencia de `ART`; las preguntas abiertas (P-ENM-D.1, P-ENM-A.3, P-NODE.1) van comentadas.
- **Carpetas:** las 9 de la solución y del disco son las de `PLAN:L341-L344` y `DEV:L362-L380`; `00-Comun` anidada en `04-Agentes`.
- **Autoría:** autor y committer `Claude <noreply@anthropic.com>`, con `Co-Authored-By`.
- **Privado:** `git grep` sin hosts, rutas del workspace, PushDispatch, MyAI ni SigmaVial.
- **`.gitattributes` y Windows:** `git ls-files --eol` da `Ejemplos.sln i/lf w/crlf`, `*.sh` en LF y `*.cmd`/`*.bat`/`*.ps1` en CRLF. Nada rompe Windows.

## Hallazgos

**H-1 (media) · `rollForward: latestFeature` no fija un SDK para todos.** Microsoft Learn: `latestFeature` «Uses the highest installed feature band and patch level that matches the requested major and minor» y `latestPatch` «Uses the latest installed patch level that matches the requested major, minor, and feature band» (https://learn.microsoft.com/en-us/dotnet/core/tools/global-json, consultada el 2026-12-08). Una máquina con 10.0.403 y 10.0.5xx compila con la 5xx. Eso contradice «un SDK para todos» (`PLAN:L328`) y T-N6.3.2, «mismo SDK» (`ART:L1319`). También se aparta de la política de la PoC de la guía 7, `latestPatch` (`ART:L1288`). La sonda no discrimina, porque la imagen trae un solo SDK y cualquier política da 10.0.403. Por eso, «queda medido» (informe §1) sobra para la política. `ART` no fija `rollForward` para 10.0.403, y `latestFeature` es el valor de reserva de la carta. **Propuesta:** `latestPatch`, declarado. Se verifica en el piloto, en una máquina con dos bandas.

**H-2 (media) · La condición E-1 sigue abierta.** `ART:L229` dice que «la mesa de la etapa 0» fija Scalar, NetTopologySuite, Docker Engine y Compose, GitHub Actions y QGIS «con su fuente oficial y su fecha». La rama los deja SIN VERIFICAR. La carta no lo pedía y el constructor no falló, pero la etapa 0 no puede cerrar E-1 así. Dos de ellos son NuGet (`Scalar.AspNetCore`, `NetTopologySuite`) y faltan en `Directory.Packages.props`. **Propuesta:** el aplicador lo asienta como deuda de la etapa 0 para la presidencia, sin versiones inventadas.

**H-3 (media) · La evidencia no se puede reproducir.** `SALIDA-base-tecnica.md` no trae el guion que la produjo. Tampoco muestra cómo se comprobó la tabla «En la caché». La carta pedía «la salida completa». **Propuesta:** agregar el guion literal, con la imagen y su etiqueta, en una sección «Cómo se reproduce». Así lo repite un clon ajeno (G2; `PLAN:L360`).

**H-4 (baja) · Proceso interno en un repo público.** «fase 1137» aparece en `.gitattributes:L1`, en `Directory.Packages.props:L3` y `:L67`, y en el commit. `SALIDA-base-tecnica.md:L10` dice que las líneas omitidas «nombran infraestructura propia», y la regla 9 de `002` no deja nombrar infraestructura propia. No filtra datos, pero anuncia algo oculto. **Propuesta:** «etapa 0» en lugar de «fase 1137», y «se omitieron las líneas del lanzador, ajenas a la verificación». El commit ya hecho queda: sin push, se corrige en el siguiente.

**H-5 (baja) · Dos versiones de un paquete en un solo `Directory.Packages.props`.** `EntityFrameworkCore.Sqlite` va en 10.0.11 (guía 7). Un ejemplo de la guía 1 que copie el laboratorio (Sqlite 10.0.12, `ART:L783`) toma EF Core 10.0.11 de forma transitiva, no la 10.0.12 fijada, si no referencia EF Core directamente. Pasa lo mismo con WebAssembly: la guía 2 la recibe en 10.0.13 por bunit (informe §4), una versión que `ART` no nombra. **Propuesta:** comentarlo en el props y ofrecer al piloto un `Directory.Packages.props` anidado en `Ejemplos/07-Movil/` (o `VersionOverride`) para las versiones de UICascaron. Se verifica en el piloto.

**H-6 (nit) · Binarios explícitos que el plan va a traer.** `* text=auto` detecta la mayoría, pero conviene declarar `*.ttf`, `*.otf`, `*.woff`, `*.woff2` (fuentes de MAUI, guía 7), `*.webp`, `*.qgz`, `*.gpkg`, `*.mbtiles` y `*.sqlite`/`*.db` (complemento de mapas y GIS) como `binary`. Para guiones sin extensión que se copian a contenedores (por ejemplo `Dockerfile`), `eol=lf`.

## Resumen

| Id | Severidad | Archivo | ¿Toca versiones? |
| --- | --- | --- | --- |
| H-1 | media | `global.json` | sí: se verifica en el piloto |
| H-2 | media | `Directory.Packages.props` / deuda | sí: no se fija sin fuente |
| H-3 | media | `SALIDA-base-tecnica.md` | no |
| H-4 | baja | `.gitattributes`, props, SALIDA | no |
| H-5 | baja | `Directory.Packages.props` | sí: se verifica en el piloto |
| H-6 | nit | `.gitattributes` | no |

Sigue: aplicación · aplicador de la base técnica
