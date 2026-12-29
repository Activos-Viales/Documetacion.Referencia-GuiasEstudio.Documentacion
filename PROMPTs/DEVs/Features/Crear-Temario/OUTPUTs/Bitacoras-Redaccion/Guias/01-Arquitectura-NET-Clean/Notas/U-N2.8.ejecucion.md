# U-N2.8 · Ejecución (fase 1145, ejecutor)

**EJ-N2.16 AC · corrido.** `RG/Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/` (README, `SALIDA.md`, 13 pasos). Sin commit.
- Base: copia de EJ-N2.7 completo (paso de U-N2.3, la carpeta de la cadena sin editar), prefijo `EJ-N2.16.`; se suman sólo `tests/…Infrastructure.Tests/Registro/` (3 pruebas `[Category("Base")]` y 2 sin base). Ningún paquete nuevo.
- Turnos: 999 SDK (06:50–06:58) y 1013 base (06:57–06:58), salida 0. Antes, 975 base (05:48–06:07, 19 min sin uso: el SDK 982 quedó en cola y lo cancelé). Unos 29 min de contenedor en total, menos de 1 h.
- SDK 10.0.403; `postgis/postgis:18-3.7` (PostgreSQL 18.7). Digest no leído: SIN VERIFICAR (sólo `docker version` está autorizado).

**Medido, para la escritura:**
- T-N2.8.1: manifiesto con `dotnet-ef` 10.0.12 (restore avisa de la 11.0.1 y no la toma). Falla sin `--project` («No project was found»), falla con Infrastructure como inicio (falta `Design`). Migración vacía con el modelo sin cambios, y `remove`. `database update` hace `CREATE DATABASE`.
- T-N2.8.2: el *scaffold* pierde el conversor de `Codigo` (string), el enum (int), la restricción `CK_Tramos_Superficie` (no aparece, aunque la base la tiene) y la FK en la sombra (aparece `RutaCodigoNavigation`; en Zona, colección `Ruta` en singular). Sin `--force` se niega; con `--force` pisa lo editado; la parte parcial propia queda.
- T-N2.8.3: alta `RN99990030` con `LogTo` (parámetros `'?'`), con `EnableSensitiveDataLogging` (valores) y con `AddLogging` + `AddInfrastructure` sin `LogTo` (categoría `…Database.Command`, evento 20101). Error de clave duplicada sin y con datos sensibles (`{'Id'}` frente a `{Id: 1}`).
- Pruebas: sin base 62 (36, 8, 16, 2); con base 72 (36, 8, 26, 2).
- El ejemplo da el SQL del alta del **tramo**; ART T-N2.8.3 pregunta por el **bacheo**. EJ-N2.7 no tiene bacheo, y EJ-N3.3, que lo tiene, es un paso posterior con la API. Decisión técnica (se avisa): el registro se enseña con el alta del tramo, y el SQL del bacheo se remite a EJ-N2.14 (ya capturado).

**Para la presidencia y el revisor:**
- `migrations remove` reescribió 3 líneas de la instantánea de forma equivalente (`(string)null`); lo medí con `diff` después de la corrida y repuse la de EJ-N2.7. Está en `SALIDA.md`.
- El filtro `FullyQualifiedName~Registro` no achicó el paso 12 (corrieron las 26); causa SIN VERIFICAR. No volví a correr.
- No toqué `Ejemplos.sln` ni el catálogo `Ejemplos/README.md`: la fila y los 6 proyectos de EJ-N2.16 quedan para la presidencia.
- Del host: `docker version`, `docker image ls` filtrado por las dos imágenes permitidas (una lectura que la carta no lista: falta mía) y `docker run` con turno. Sin volúmenes; corrida sobre una copia de `RG/` en el scratch.
