Método: ejecutor del capítulo (carta 019 §2.2), fase 1143
Fecha-hora: 2026-12-09T00:10-03:00
Quién: ejecutor de U-N6.1

# U-N6.1 · Ejecución

| Ejemplo | Tema | Estado | Dónde | Salida y turno |
| --- | --- | --- | --- | --- |
| EJ-N6.3 | T-N6.1.1, T-N6.1.3, T-N6.1.4 (y la rama de T-N6.1.2) | AC: construido y corrido | `RG/Ejemplos/Complementos/Entorno/EJ-N6.3/` | `SALIDA.md`; turno 895 (20 s, terminado) y sonda de licencias, turno 892 (terminado); `sdk:10.0.403`, `sha256:212fe4cb…e61e`, SDK 10.0.403, git 2.43.0 |
| EJ-N6.1 | T-N6.1.2 | E, sin corrida (es una guía) | `GHF`, escenario 01 (`GHF:L188`) | `LD@19fa5b9` = `HEAD` = `origin/main`; último cambio del archivo `82b2fe1`, 2026-09-28 |
| EJ-N6.2 | — | sale (carta §4: `PV/` privado) | — | — |

Cómputo usado: menos de 1 min de la hora del capítulo. Sin volúmenes.

## Lo que la escritura tiene que saber

- **Forma del ejemplo:** `repo/` es el commit inicial; `cambios/0001-acceso-postgresql.patch` es la rama; `demostrar.sh` arma el repo en `/tmp/caso-ej-n6-3` y le da la historia: commit de Ana → rama `feature/2-acceso-postgresql` (convención de `GHF:L587`) con commit de Bruno → `merge --no-ff` de Carla → `branch -d`. Personas y correos ILUSTRATIVO.
- **Falla provocada (T-N6.1.3):** `git add .env` → rc 1, «The following paths are ignored by one of your .gitignore files». `git check-ignore -v` muestra la línea que ignora `.env`, `bin/` y `obj/`. La consola dice si `POSTGRES_PASSWORD` está definida sin mostrarla.
- **T-N6.1.4:** el aviso entra en la misma rama que la dependencia; `git blame` lo atribuye a Bruno. Licencias verificadas en la corrida: .NET `LICENSE.txt` (MIT, runtime 10.0.14); `<license>` de los `.nuspec`: Npgsql y su proveedor, PostgreSQL; 12 `Microsoft.*` 10.0.4, MIT.
- **El PR:** `SALIDA.md` §3 dice «se captura con la publicación». Los hashes cambian en cada corrida.
- **`.env.example`** usa `POSTGRES_USER`, `POSTGRES_PASSWORD` y `POSTGRES_DB`, los nombres de la imagen de PostGIS, para que EJ-N6.6 pueda tomar el mismo `.env` si su ejecutor los usa.

## Decisiones técnicas (se avisan)

- Licencia MIT en `LICENSE`: texto del `LICENSE.txt` de .NET, con la línea de copyright de opensource.org/license/mit (sin «All rights reserved»).
- Repo de ejemplo con parche, no repo anidado: un `.git` dentro de `RG/` no se puede versionar.
- `EJ-N6.3/.gitattributes` con `* text eol=lf`, para que el parche aplique también en un clon de Windows.
- `Viales.Consola.csproj` no se sumó a `Ejemplos.sln`: lo decide la presidencia.

## Hallazgo para la presidencia

- Con `Directory.Packages.props`, el proveedor `Npgsql.EntityFrameworkCore.PostgreSQL 10.0.3` resuelve EF Core **10.0.4** de forma transitiva, no la 10.0.12 que fija el archivo: el pin central sólo vale para referencias directas (no hay `CentralPackageTransitivePinningEnabled`). Toca P-ENM-D.1 y la guía 1. Evidencia: `SALIDA.md` §4, `dotnet list … --include-transitive`.
