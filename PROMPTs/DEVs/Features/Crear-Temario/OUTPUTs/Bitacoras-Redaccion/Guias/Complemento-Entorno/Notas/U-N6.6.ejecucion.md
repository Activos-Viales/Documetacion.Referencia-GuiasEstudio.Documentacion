Método: ejecutor del capítulo (carta 019 §2.2; despacho 1150)
Fecha-hora: 2026-12-09T12:3x-03:00
Quién: ejecutor de U-N6.6 (fase 1150)

# U-N6.6 · Ejecución

| Ejemplo | Estado | Ruta y revisión (`git rev-parse`) |
|---|---|---|
| Contraste T-N6.6.1 (E) | sin corrida | `LD/.github/workflows/docs-guard.yml`, `LD@19fa5b9` (= origin/main); último cambio `9865b23`. Runner propio en L60: no se transcribe. Trae `actions/checkout` fijado por SHA (L68, L73, «v4.2.2») |
| EJ-N6.13 (E) | sin corrida | `LE/.github/workflows/ci.yml` en `LE@1f02f40` (= origin/main; el clon local está en `59399ba`, atrás); último cambio `cda969d`. Runner comentado en L40, L119 **y L167** (el trazado §9 nombra sólo las dos primeras) |
| EJ-N6.14 (E) | sin corrida | `LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml`, `LD@19fa5b9`; último cambio `82b2fe1`. `self-hosted` en L39 y L77 |
| EJ-N6.15 (AC) | **corrido**: verde (10 de 10, rc 0) y rojo provocado (7 de 10 en rojo, rc 4) | `RG/Ejemplos/Complementos/Entorno/EJ-N6.15/` (`ci.sh`, `ci.yml`, `README.md`, `SALIDA.md`) |

**Turno:** 1255, `prioritario` 2/4, compose con `pedir_turno_perfil` y un override fuera de `RG/` (etiquetas, db 1 CPU/1 GB, pruebas 1 CPU/3 GB). Activo 12:23:23, cerrado 12:24:57 (`terminado`). Sin cola.

**Para la escritura:**
1. Verde: `CI: VERDE`, 10 en verde, Testcontainers `Skipped`; PostgreSQL 18.7, PostGIS 3.7.0. Digests en `SALIDA.md`.
2. Rojo: se comenta la línea 42 de `AutorInterceptor.cs` (EJ-N3.15) — compila sin avisos y el paso 4 cae: `23502` en `AutorDelAlta`. Fallan las 3 que dan de alta por el caso de uso y las 4 de `LoQueLaCuentaDeLaAppNoPuedeTests` en `OneTimeSetUp`; pasan la de la cuenta y las 2 de SQL directo. Corrido sobre una copia fuera de `RG/`.
3. `ci.yml` llama a `ci.sh` (los mismos pasos en el equipo y en GitHub); `on` con `pull_request` y `push` a main, filtro de ruta, `permissions: contents: read`, `runs-on: ubuntu-latest`, `actions/checkout@v7`.
4. Fuentes abiertas hoy: github.com/actions/checkout/releases (v7.0.0, 18 jun; v7.0.1, 20 jul). github.com/actions/runner-images, `Ubuntu2404-Readme.md` (imagen 20261129.29.1: Docker Server 28.0.4, Docker Compose 2.38.2) anuncia que `ubuntu-latest` pasa a Ubuntu 26.04 en noviembre de 2026; la lista de 26.04 no se abrió: que traiga Compose está SIN VERIFICAR.

**Decisiones técnicas (se avisan):** restaurar, compilar y probar en un solo contenedor del SDK (la compilación tiene que llegar a la prueba); `-p:ArtifactsPath=/tmp/artefactos` (`dotnet restore` no tiene `--artifacts-path`); claves de un solo uso generadas por `ci.sh` en un temporal fuera del repo y borradas al salir; `COMPOSE_PROJECT_NAME` (por defecto `guias-ci`) y `COMPOSE_FILE` se respetan si vienen; `ci.yml` queda en la carpeta del ejemplo y no en `.github/workflows/` (P-CENT.3 sigue para la base técnica).

**Encendido:** `docker ps -a` y `docker volume ls` con `name=guias-ci` dan 0. El volumen `guias-ia-modelos` no es mío: no se tocó. `RG/` sin commit.
