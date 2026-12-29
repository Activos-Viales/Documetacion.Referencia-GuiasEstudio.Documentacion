Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T17:46-03:00
Quién: presidencia de la mesa

# Carta — la base técnica del repo de guías (fase 1137, etapa 0)

**Qué es.** Son los archivos que fijan el entorno de todos los ejemplos antes de que se escriba el primero (`PLAN` §5.4 y §5.5):
- `global.json`, con un SDK para todos;
- `Directory.Packages.props`, con las versiones fijas de los paquetes;
- `Ejemplos/Ejemplos.sln`, con sus carpetas;
- `.gitattributes`;
- la carpeta `tools/laminas/`.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3, **salvo la regla 5** (sin cómputo): esta fase tiene cómputo con turno de INFRA. `RG/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`, un repo **público**, hoy con `README.md` y `.gitignore` del commit `b54d991`.

## 1. Constructor

**Autorización.** Para esta fase tenés autorización para:
- crear en `RG/` la rama local `construccion/base-tecnica`, desde `main`, y hacer commits ahí. **Sin push**;
- correr **un** contenedor con `Gestion/herramientas/infra-db/correr-con-turno.sh`, como se indica abajo.

No tenés autorización para nada más fuera de `RG/` y de tu informe.

**Qué escribís en `RG/`:**
1. **`global.json`,** con la versión del SDK de .NET 10 que fija `ART` (§3.1, «Versiones», y las «Versiones» de §5). Si `ART` no fija una versión del SDK, usás la de la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, que está en i9dev, con `rollForward` `latestFeature`, y lo declarás.
2. **`Directory.Packages.props`,** con `ManagePackageVersionsCentrally` y un `PackageVersion` por cada paquete NuGet que nombran las «Versiones» de `ART`, en su versión fija. Cada grupo lleva un comentario con la sección de `ART` que lo fija y la fecha. Lo que `ART` deja como pregunta abierta (P-ENM-D.1, EF Core con Npgsql; P-NODE.1) va con la versión de referencia y un comentario «pregunta abierta, la resuelve el piloto».
3. **`Ejemplos/Ejemplos.sln`,** sin proyectos, con las carpetas de solución de `PLAN` §5.4: `01-Clean` … `07-Movil`, `04-Agentes` con `00-Comun`, y `Complementos`. Las carpetas de la solución son iguales a las del disco (`PLAN` §5.5), y las de disco llevan un `.gitkeep`. Más `Ejemplos/README.md`, con un esqueleto del catálogo: título, cómo se abre y cómo se corre, y la tabla vacía.
4. **`.gitattributes`,** con los finales de línea para Windows y Linux (`*.sln` y `*.cs`, con su regla) y los binarios (`*.png`).
5. **`tools/laminas/.gitkeep`.**
6. **Un commit,** con:
   `git -C RG -c user.name=Claude -c user.email=noreply@anthropic.com commit`
   y un mensaje en español que termine con la línea `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

**La verificación con cómputo.** Es un solo contenedor, con turno:
```
Gestion/herramientas/infra-db/correr-con-turno.sh workspace-dev-9d prioritario 2 4 0.5 "1137 base técnica: restore y build de Ejemplos.sln y sonda de versiones" -- --user $(id -u):$(id -g) -e HOME=/tmp -e DOTNET_CLI_TELEMETRY_OPTOUT=1 -v <RG absoluto>:/src:ro -w /tmp mcr.microsoft.com/dotnet/sdk:10.0.403 bash -lc '<guion>'
```
El guion:
- copia `/src` a `/tmp/rg`;
- muestra `dotnet --version` desde `/tmp/rg`, que respeta `global.json`;
- corre `dotnet sln Ejemplos/Ejemplos.sln list` y `dotnet build Ejemplos/Ejemplos.sln`;
- crea en `/tmp/sonda` un proyecto `classlib` que referencia, sin versión, cada paquete de `Directory.Packages.props` (copiado ahí), y corre `dotnet restore`. Así se comprueba que cada versión fijada existe.

La salida completa va a `RG/Ejemplos/SALIDA-base-tecnica.md`. Ese archivo sí se commitea: es la evidencia (G2).
- Si el turno queda en cola más de 20 minutos, o el contenedor falla, escribís «BLOQUEO: paso — salida — prueba de una variable» y seguís.
- No corrés ningún otro contenedor, no instalás nada y no reintentás más de una vez.

**El informe.** Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Base-Tecnica.informe.md`, de 2.000 a 5.000 caracteres:
- los archivos, con su fuente en `ART`;
- el commit, con su hash;
- el turno, con su id y su duración;
- el resultado de la sonda.

Tu texto final tiene 3 líneas como máximo.

## 2. Revisor

Leés la rama (`git -C RG show construccion/base-tecnica --stat` y los archivos) y su informe, contra `ART` y `PLAN`. Buscás:
- versiones que no son las de `ART`;
- carpetas que no son las de `PLAN` §5.4;
- reglas de `.gitattributes` que rompen Windows;
- autoría personal en el commit;
- algo privado.

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Base-Tecnica.revision.md`, de 5.000 caracteres como máximo, con hasta 8 hallazgos. Sin cómputo. Tu texto final tiene 3 líneas como máximo.

## 3. Aplicador

Aplicás o rechazás cada hallazgo, con motivo, en la rama, con un commit con la misma identidad. **No corrés contenedores:** si un cambio toca versiones, lo marcás «se verifica en el piloto». Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Base-Tecnica.aplicacion.md`, de 4.000 caracteres como máximo. Tu texto final tiene 3 líneas como máximo.
