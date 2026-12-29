# Propuestas de prerrequisitos · lote A (filas 6, 10, 11 y 12)

Verificado con `ls`, `grep`, `docker image ls` y la base de INFRA. Horas: las de `inicio_plan`.

## Lo que cambia del barrido

- **Fila 10.** U-N5.8 no espera a la 1153. `TR-G2` §3 (L99): la matriz de EJ-N5.12 «se completa allí (U-N8.4)». `TR-G5` §9.3.1: «T-N5.8.2 no espera a U-N8.4». Sí espera a U-N6.6, y EJ-N5.13 a EJ-N9.5 (`TR-MAP` L124): los dos, de la 1150.
- **Filas 6 y 11.** `correr-con-turno.sh` lanza un solo `docker run`, e `infra-guarda` anota «compose up sin control de turno». Compose, la red entre contenedores y Testcontainers no tienen camino con turno.
- **Fila 11.** Analyzers, coverlet y Appium no están en el props; Playwright.NUnit está en 1.62.0 y la imagen es `playwright:v1.62.1-noble`, sin .NET. Testcontainers levanta `testcontainers/ryuk`, que i9dev no tiene.
- **Fila 12.** `PV/` es privado, pero el workflow de EJ-N6.2 tiene 54 líneas, `runs-on: ubuntu-latest` y ningún secreto. `RG/` es público y sin push hasta la 1165.

## Propuestas

| Fila | Tipo | Qué se hace | Costo | Frena |
|---|---|---|---|---|
| 6 | decisión en el despacho (1148) | EJ-N6.11 sigue siendo de la 1157 (`TR-ENT` §8; carta 019 §2.2). La 1148 construye sólo su primera parte: `compose.yaml` con el servicio `db` (PostGIS 18-3.7, volumen `guias-`, healthcheck, esquema y cuentas de la cadena), en `Ejemplos/Complementos/Entorno/EJ-N6.11/`, con `SALIDA.md`. `api` y `panel` entran si EJ-N6.10 deja sus imágenes (no hay `dotnet/aspnet` en i9dev). La 1157 la copia a `Integracion/ID-1…` con I4 e I5 | +25 a la 1148 | 1148 (U-N6.5, EJ-N6.12), 08:00; 1149 (EJ-N5.8), 09:15 |
| 6 y 11 | recurso a INFRA | Camino con turno para: `compose up`; una red `guias-*` con 2 a 4 contenedores (dotnet, PostGIS, navegador); el socket de Docker dentro del contenedor (Testcontainers); y si `dotnet/aspnet:10.0.x` y `playwright/dotnet` cuentan como imagen ya usada. Mientras no conteste, cada servicio va con su `docker run` con turno, como EJ-N6.6, y la corrida con Compose espera sin frenar a la 1149 | 0 | 1148, 08:00 |
| 10 | partir fase | **1149 = G2-a:** U-N5.1 a U-N5.7 (22 temas), con EJ-N5.7 a EJ-N5.11, EJ-N5.4 y EJ-N5.14; T-N5.4.2 anuncia EJ-N5.13 como hueco (`PL` 0.4). **G2-b, nueva:** U-N5.8 (T-N5.8.1 y T-N5.8.2), EJ-N5.12 en su parte de CI, EJ-N5.13 sobre el SQL de EJ-N9.5 y la parte 4 de T-N5.4.2. La 1153 no se parte: su tanda 3 completa la matriz de EJ-N5.12 con EJ-N8.9 | G2-b ≈ 200; la 1149 baja a ≈ 1.510 | 1149, 09:15; 1153, 13:00 |
| 11 | sonda en el despacho (1149) | (a) NuGet abierto para Analyzers, coverlet y Appium: al props sólo lo que use un AC; Appium va sólo a la tabla de versiones: EJ-N5.5 es existente y no se corre. (b) `dotnet restore` con Playwright.NUnit 1.62.1: si existe, el props sube a 1.62.1 y la imagen actual sirve el navegador; si no, EJ-N5.11 (opcional) pasa a G2-b | ≤ 0,3 h de turno | 1149 (U-N5.5), 09:15 |
| 11 | pregunta al PO | ¿Se trae `testcontainers/ryuk`, fijada por digest, para la variante opcional de T-N5.4.3? Recomendación: sí, sólo para esa corrida (G2-b). Vence el 9/12 a las 11:30. Sin respuesta, la variante queda compilada, sin corrida y declarada, y se vuelve a preguntar | 0 | nada (regla 12) |
| 12 | decisión en el despacho (1150) | EJ-N6.15 vive en `Ejemplos/Complementos/Entorno/EJ-N6.15/` (`ci.yml` y `ci.sh`). El ejecutor corre `ci.sh`, los mismos pasos, con dotnet/sdk, PostGIS y turno: un verde y un rojo provocado. La corrida en GitHub «se captura con la publicación», como EJ-N6.3 (carta 019 §4): la 1165 lo copia a `RG/.github/workflows/` con filtro de ruta y `ubuntu-latest`; quien pidió lo ve en la 1164. Sin `act`. EJ-N5.12 llama al mismo `ci.sh` (T-2). Contraste de T-N6.6.1: EJ-N6.2 vuelve transcripto y sin enlace (carta 019 §5); si no, `docs-guard.yml` de Lab-Documentos (público, `9865b23`), sin sus líneas de runner | +10 a la 1165 | 1150 (U-N6.6), 10:30 |

## G2-b

- **≈ 200 ktok:** 2 temas (55, prorrateo de 110 por 4), EJ-N5.12 (55), EJ-N5.13 (55), reaplicar T-N5.4.2 (15) y el hilo (8 %). 0,75 h de reloj; ~0,3 CPU-h con `dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`. Ninguna imagen nueva.
- **Dependencias:** G2-b ← 1149 y 1150; 1153 ← G2-b; 1161 ← G2-b (la preliminar lleva la guía 2 entera). Sin ciclo: 1149 → 1150 → G2-b → 1153. Va en paralelo con la 1151: no alarga la cadena.

## Fuentes abiertas el 9/12 (extracción automática; la mesa las reabre)

- Playwright: «When running tests remotely, ensure the Playwright version in your tests matches the version running in the Docker container.» https://playwright.dev/dotnet/docs/docker
- Testcontainers: «Whenever possible, do not disable the Resource Reaper.»; imagen `testcontainers/ryuk:0.14.0`. https://dotnet.testcontainers.org/api/resource_reaper/ · Su versión para la 4.17.0 y la variable que lo desactiva: [SIN VERIFICAR].
- GitHub: «The use of standard GitHub-hosted runners is free: In public repositories». https://docs.github.com/en/billing/concepts/product-billing/github-actions
