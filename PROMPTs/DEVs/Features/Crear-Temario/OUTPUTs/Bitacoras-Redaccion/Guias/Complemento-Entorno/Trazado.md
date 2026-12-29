| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | C-ENT · Complemento · Entorno, contenedores, Git y CI (N6, `ART` §5.8.1) |
| Fase | 1138, etapa 0; carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 |
| Autor | trazador C-ENT, con las voces V-OPS (técnica), V-EDM, V-ACA, UX (lámina) y V-NOV |
| Secciones de `ART` 2.1 leídas | cabecera; §0; §2; §3.1; §3.3; §4.1 a §4.3.3 y las filas de N6 en §4.5 y §4.6; §5 (introducción); §5.8.1 entera; las filas que citan U-N6 en §5.1 a §5.8.2; §6 (fila N6 y lista A CONSTRUIR); §7 (I0 a I6); §9 («Huecos»); §10 y §10.1 |
| Otros insumos | `PLAN` §4 a §6; `MR` y `PL` 0.2; `N6` 1.1 entero; `CT/ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md` (`DET`) §1.4 y §5 a §8; `ENM-A` B6 y `ENM-C` §6 por `grep`; `REV` por `grep` (sin ajuste propio de N6) |

# Trazado · Complemento · Entorno, contenedores, Git y CI

Siglas: las de `EXP2/evidencia/002` §1 y de la carta 012; `N6` = `CT/OUTPUTs/Bitacoras/Nucleos/06-Entorno-Contenedores-Git-CICD.md` 1.1; `GEN`, `N5X/`, `GHF`, `GFE`, `GHA`, `CONT`, `PV/`, `LE/`, `LD/`, `PA` y `PC` como en `N6` y `ART` §0; `TSD/` = `LD/Guides/Media-File/Tus-Service/Demos/`, sigla propia de este trazado, porque `ART:L65` no usa la sigla `TUS` sola. Releídas con `sed -n` el 2026-12-08 [E1]: `PA:L133`, L205, L228, L239, L280, L342, L352, L392, L414, L418 a L424, L466; `PC:L153`, L178, L236, L328, L341, L345.

## Índice

1. [La ficha de la guía](#1-la-ficha-de-la-guía)
2. [El índice de la guía](#2-el-índice-de-la-guía)
3. [La tabla de capítulos](#3-la-tabla-de-capítulos)
4. [Las remisiones](#4-las-remisiones)
5. [Plantillas y anexos](#5-plantillas-y-anexos)
6. [El concepto de la lámina](#6-el-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [El orden de escritura](#8-el-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [Ajustes al marco y a la plantilla](#10-ajustes-al-marco-y-a-la-plantilla)

## 1. La ficha de la guía

**Para quién.** El practicante de los perfiles A, B y C (`ART` §2.3); en primer lugar el referente de «contenedores y base» de la tarea 5, el practicante A (`PA:L352`). También el lector de las guías 1, 2, 3, 5, 6 y 7 que llega mandado por una remisión (§4). Es un complemento: no tiene número de guía (`ART` §4.1.1).

**Qué deja.** La tesis de N6, en palabras para el novato: «el mismo repositorio, en otra computadora, da el mismo sistema», entendido como el mismo SDK y las mismas etiquetas de imagen, no la misma imagen byte a byte (`ART` §5.8.1; `N6` §1.1). Al terminar, el lector tiene:
- el repositorio del caso con licencia, autores, avisos de terceros, `.gitignore` y `.env.example`, y un cambio integrado por un PR revisado (EJ-N6.3);
- PostGIS en un contenedor con volumen nombrado, que sobrevive a borrar y recrear (EJ-N6.6);
- el entorno fijado: `global.json`, etiquetas con versión y `.gitattributes` (EJ-N6.7, EJ-N6.17);
- las imágenes de la API y del panel (EJ-N6.10);
- `compose.yaml` con arranque ordenado y la guía de instalación, con las que otra persona levanta el sistema desde cero (EJ-N6.11);
- si el organismo la provee, la CI que deja en rojo un PR roto (EJ-N6.15).

Se comprueba con la cláusula E4 del cierre del compromiso: «Desde otra computadora, sistema levantado con contenedores desde cero» (`PA:L205`), y con el punto 4 de la definición de terminado (`PA:L239`), sujeto a L-4.

**Qué hay que saber antes.**

| Para | Qué | Dónde se aprende |
| --- | --- | --- |
| La guía entera | Usar una terminal y un editor | Fuera de las guías; es el piso de `GEN:L12` |
| U-N6.1 a U-N6.3 | Nada de otra guía: van antes de la guía 1 | — |
| U-N6.4 | El esqueleto, la API y el panel | Guía 1: U-N1.6, U-N3.1, U-N4.1. `ART:L1303` pide «N1, N3, N4»; se acota a esas tres porque son las de T5 y U-N6.4 va en T6–T7 (`ART` §4.3.3, `ART:L454`) |
| U-N6.5 | El esquema y la semilla; el procedimiento de respaldo (sólo T-N6.5.3) | Guía 1: U-N2.2 a U-N2.4; U-N2.6. El «N6» que pide U-N2.6 (`ART:L717`) se lee como U-N6.2 (el contenedor limpio), con el orden U-N6.2 → U-N2.6 → T-N6.5.3; así no hay ciclo con T-N6.5.3. Propuesta al coordinador, con G1 |
| U-N6.6 | Las pruebas que la CI corre | Guía 2: N5, con U-N5.4. `ART:L1305` pide «N5» entero y `ART:L914` hace que U-N5.8 pida «N6 (CI)»: ciclo heredado, declarado en §8 y §9 |

**Rutas de lectura que la usan** (`ART` §4.3.2: «Los complementos se leen en el paso de cada ruta que los usa»):
- **RL-1** (1, 2, 3, después 4 y 5): U-N6.1 a U-N6.3 antes de la guía 1; U-N6.4 y U-N6.5 entre la 1 y la 2; U-N6.6 dentro de la guía 2, entre U-N5.4 y U-N5.8 (§8).
- **RL-2** (1, 2, 4 y 5): igual que RL-1; la guía 5 pide U-N6.1 en U-N8.3.
- **RL-3** (1, 2, 4 y 6): igual, más U-N6.2 antes de U-N12.3 (T-N12.3.5) y la lectura de U-N6.5 en U-N12.7.
- **RL-4** (la PPS, corte T-22): U-N6.1 desde el inicio; U-N6.2 → U-N6.3 en T5; U-N6.4 → U-N6.5 → U-N5.4 en T6–T7; T-N6.5.4 y H-2 en T9–T10; la restauración, complementaria; U-N6.6, opcional condicionada (`ART` §4.3.3).
- **RL-5:** por pregunta, a la sección dueña.
- **RL-6** (la app de captura): U-N6.1 a U-N6.6 enteras, porque U-N13.5 y U-N13.7 las piden (`ART` §4.3.2).

**Escenarios que toca.** E4 es el propio; E1 y E2 son lo que se demuestra encima del sistema levantado; E7 entra por la rutina de ramas y revisión (`ART` §5.8.1; `N6` §1.3). No toca E3, E5 ni E6: su parte 3 los conserva con «No aplica» y el motivo (`PL` §5.2). Contextos: C1 (qué se versiona en B y en C) y C3 (nivel). C2 no aplica, porque MAUI queda fuera (`N6` §1.3); el sistema operativo de la estación es una variación dentro de E4, no un contexto (`N6` §4, U-N6.3).

**Lo que no tiene unidad** (`ART:L1296`): CD, SBOM, Kubernetes y GitFlow con ramas de versión exceden al proyecto. La guía los nombra sólo como «qué no es» (T-N6.1.2, T-N6.5.1, T-N6.6.1) y no los enseña.

## 2. El índice de la guía

Como lo ve el lector. Un capítulo por unidad, una sección por tema, en orden de lectura. El orden respeta los prerrequisitos de `ART` §5.8.1 (cada unidad pide sólo las anteriores) y parte la guía en los tres tramos de `ART` §3.3 y `PLAN` §6.3. Los títulos de sección son los de `ART`.

**Parte 1 · Antes de la guía 1: el repositorio, la base y el entorno**
- **U-N6.1 Git y ramas cortas** — ¿Cómo trabajamos tres personas sobre el mismo código sin pisarnos y sabiendo quién cambió qué?
  - T-N6.1.1 Repositorio, commit, historia
  - T-N6.1.2 GitHub flow
  - T-N6.1.3 Secretos y `.gitignore`
  - T-N6.1.4 Licencia, autoría, avisos
- **U-N6.2 Contenedores, imágenes, volúmenes** — ¿Cómo tengo la base de datos del caso en mi equipo, igual que en el de mis compañeros, sin instalarla?
  - T-N6.2.1 Contenedor frente a VM
  - T-N6.2.2 Imagen de PostGIS
  - T-N6.2.3 Volumen y bind mount
  - T-N6.2.4 El motor
- **U-N6.3 Entorno fijado** — ¿Qué tiene que declarar el repositorio para que un clon ajeno compile igual?
  - T-N6.3.1 Capas del entorno
  - T-N6.3.2 `global.json`, `.gitattributes`
  - T-N6.3.3 Devcontainer (opcional)
  - T-N6.3.4 Etiqueta y digest (opcional)

**Parte 2 · Después de la guía 1: el sistema en contenedores**
- **U-N6.4 Imagen de la aplicación** — ¿Cómo empaqueto la API y el panel para que corran donde no hay SDK?
  - T-N6.4.1 Dockerfile multi-stage
  - T-N6.4.2 Configuración por variables
- **U-N6.5 El sistema desde cero con Compose** — ¿Cómo levanta otra persona, en otra computadora, la base, la API y el panel con un solo comando?
  - T-N6.5.1 `compose.yaml`
  - T-N6.5.2 Arranque ordenado
  - T-N6.5.3 Respaldo y restauración
  - T-N6.5.4 Guía de instalación
  - H-2 El manual técnico: entregable de la tarea 9

**Parte 3 · Con la guía 2: la integración continua (después de U-N5.4)**
- **U-N6.6 Integración continua** — ¿Quién comprueba cada cambio antes de integrarlo sin depender de que alguien corra las pruebas a mano?
  - T-N6.6.1 Qué es CI
  - T-N6.6.2 Anatomía de un workflow

Cuenta [E1: recuento sobre `ART` §5.8.1]: 6 unidades, 20 temas, 1 ficha de hueco, 17 ejemplos (EJ-N6.1 a EJ-N6.17). Ningún alias: N6 no tiene temas que remitan a otro dueño dentro de `ART`.

**V-NOV marcó:** «bind mount», «digest», «multi-stage», «workflow», «devcontainer» y «VM» no le dicen nada. Los títulos son los de `ART` y no cambian; cada término se define en su primer uso y entra al glosario (`PL` §7). La línea de cada capítulo, arriba, no los usa.

## 3. La tabla de capítulos

Estados de `ART` §0. Puntuales A CONSTRUIR en `RG/Ejemplos/Complementos/Entorno/EJ-N6.k/`, con `README.md`, los archivos, `tests/` si corresponde y `SALIDA.md` (`ART` §6; `PLAN` §5.4; la subcarpeta `Entorno/` es propuesta de este trazado, nombre corto por `PLAN` §5.5). Los existentes se citan con revisión: `LD@19fa5b9` (al día con `origin/main`, `git status -sb` [E1]) y `LE@1f02f40`. Largo: 6.000 caracteres por sección (4.000 a 8.000) y 1.500 por apertura, SIN MEDIR.

| Capítulo | Secciones | Marca PPS | Esc. | Ejemplos (id · estado · dónde) | Fuentes para quien escriba | Largo estimado |
| --- | --- | --- | --- | --- | --- | --- |
| U-N6.1 Git y ramas cortas | T-N6.1.1; T-N6.1.2; T-N6.1.3; T-N6.1.4 | esencial (`PC:L341`), las cuatro | E7, E4 · C1 | T-N6.1.1 y T-N6.1.4: EJ-N6.3 · AC · `Entorno/EJ-N6.3/`. T-N6.1.2: EJ-N6.1 · E · `GHF` (escenario 01) en `LD@19fa5b9`. T-N6.1.3: EJ-N6.2 · E · `PV/.github/workflows/verificar.yml:L18-L45` (control de secretos de un repositorio documental; no es la CI del sistema); EJ-N6.3 por su `.gitignore` y `.env.example` | `ART` §5.8.1; `N6` §3.2 filas 1 a 3, §3.3, §4 U-N6.1, §7 K-N6.a y K-N6.d; `DET` §3.1; `GHF:L73-L80` (seis pasos), `L130-L140` (rotación de tres), `L187-L194` (escenarios); docs.github.com «github-flow»; `GEN` A.18 (`L3096`, `.gitignore`); `PA:L280`, `L342`, `L414`, `L418`, `L419`, `L421`, `L424`; `PC:L153`, `L341`; lectura opcional: `GFE:L152`, `L618-L630` (GitFlow) | 24.000 + 1.500 |
| U-N6.2 Contenedores, imágenes, volúmenes | T-N6.2.1; T-N6.2.2; T-N6.2.3; T-N6.2.4 | esencial, las cuatro | E4, E1 · C3 | T-N6.2.1: EJ-N6.4 · E · `N5X/e1-que-fija-el-contenedor/` y `N5X/salidas/E5-1-…txt`. T-N6.2.2: EJ-N6.6 · AC · `Entorno/EJ-N6.6/`. T-N6.2.3: EJ-N6.5 · E · `N5X/e4-uid-en-bind-mount/` y `salidas/E5-4-…txt`; EJ-N6.6 por el volumen. T-N6.2.4: ninguno (los ejemplos son neutrales al motor, L-3) | `ART` §5.8.1; `N6` §3.2 filas 4 y 5, §4 U-N6.2, §7 K-N6.b y K-N6.c; `DET` §3.2; docs.docker.com «what-is-a-container» y «what-is-an-image»; hub.docker.com/r/postgis/postgis; `GEN:L1352-L1355`; `N5X/README.md:L11`, `L14`; `TSD/compose.yaml:L8`; `PA:L422`, `L423`; `CONT:L17-L21` (sólo como contraste: enseña Docker Desktop) | 24.000 + 1.500 |
| U-N6.3 Entorno fijado | T-N6.3.1; T-N6.3.2; T-N6.3.3; T-N6.3.4 | esencial T-N6.3.1 y T-N6.3.2 (`global.json`, etiquetas, `.gitattributes`); opcional T-N6.3.3, T-N6.3.4 y `.editorconfig` | E4 | T-N6.3.1: ninguno (remite a EJ-N6.4, que ya muestra qué fija y qué no). T-N6.3.2: EJ-N6.7 · E · `N5X/e3-clon-windows-en-linux/`; EJ-N6.17 · E · `N5X/e6-imagen-dev-vs-ci/`. T-N6.3.3: EJ-N6.8 · E, contraejemplo · `LE/.devcontainer/` en `LE@1f02f40`. T-N6.3.4: EJ-N6.16 · E · `N5X/e2-etiqueta-vs-digest/` | `ART` §5.8.1, §3.1 «Versiones»; `N6` §3.2 fila 6, §4 U-N6.3, §2 desacuerdos 2 y 3; `DET` §3.3; `GEN:L288-L300` (seis capas), `L1356`, `L1530-L1549`, A.1 a A.3 (`L2530`, `L2578`, `L2605`); `N5X/README.md:L12`, `L13`, `L16`; `PC:L341` | 24.000 + 1.500 |
| U-N6.4 Imagen de la aplicación | T-N6.4.1; T-N6.4.2 | esencial, las dos | E1, E2, E4 | T-N6.4.1: EJ-N6.9 · E\* · `TSD/Dockerfile` (`sdk:10.0.404`, `aspnet:10.0.15`); EJ-N6.10 · AC · `Entorno/EJ-N6.10/`. T-N6.4.2: EJ-N6.9 como contraejemplo (`TSD/compose.yaml:L10`, clave en claro); EJ-N6.10 | `ART` §5.8.1; `N6` §3.2 fila 7, §4 U-N6.4; `DET` §3.4; `GEN:L1359`; `CONT:L32-L58`, `L77`; `PC:L178`, `L236` | 12.000 + 1.500 |
| U-N6.5 El sistema desde cero con Compose (con H-2) | T-N6.5.1; T-N6.5.2; T-N6.5.3; T-N6.5.4; ficha H-2 | esencial T-N6.5.1, T-N6.5.2, T-N6.5.4 y H-2 (`PC:L345`; `PA:L392`, según `ART` §5.8.1); complementario T-N6.5.3 | E4 (nota: E1 y E2 se demuestran sobre el sistema levantado; `ART` §5.8.1 sólo da E4) | T-N6.5.1: EJ-N6.11 · AC, integración · `RG/Integracion/ID-1-Compromiso-Desde-Cero/` (`compose.yaml`, etiqueta I4; desde cero, etiqueta I5); EJ-N6.9 por `TSD/compose.yaml:L1-L15`. T-N6.5.2: EJ-N6.11 (healthcheck). T-N6.5.3: EJ-N6.12 · AC · `Entorno/EJ-N6.12/`, acotado a lo que suma Compose: restaurar sobre el servicio y el volumen de EJ-N6.11; la evidencia de `PA:L228` (contenedor limpio, permisos intactos) es de EJ-N2.12 (`ART:L717`), y EJ-N6.12 la remite sin duplicarla (`PLAN` §5.1). T-N6.5.4: EJ-N6.11 (su guía de instalación). H-2 (ficha de hueco: no es tema ni unidad; en el índice del lector, «El manual técnico: entregable de la tarea 9»): A CONSTRUIR, en I5 | `ART` §5.8.1, §7 (I4, I5, I6), §9 «Huecos»; `N6` §3.2 filas 8 y 9, §4 U-N6.5; `DET` §3.5; docs.docker.com «compose/how-tos/startup-order»; `CONT:L70-L79`, `L107-L115`; `PA:L133`, `L205`, `L228`; `PC:L178`, `L328`; guía 1, T-N2.6.1 y T-N2.6.2 | 24.000 + 1.500 + 1.000 (H-2) |
| U-N6.6 Integración continua | T-N6.6.1; T-N6.6.2 | opcional, condicionado («CI si se provee», `PA:L352`); sube a complementario si el organismo la provee | E7 · C1 | T-N6.6.1: EJ-N6.2 como contraste (control de un repositorio documental, no CI del sistema). T-N6.6.2: EJ-N6.13 · E · `LE/.github/workflows/ci.yml` en `LE@1f02f40`; EJ-N6.14 · E · `LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml`; EJ-N6.15 · AC, integración · ver §9 | `ART` §5.8.1, §4.3.3 («U-N5.8, partida»); `N6` §3.2 fila 10, §4 U-N6.6, §7 K-N6.e; `DET` §3.6; `GHA:L105-L109` (definición de Fowler), §5 desde `L463`; `GHF:L183-L197` (escenario 03); `PA:L352`, `L466` | 12.000 + 1.500 |

**Metodología por capítulo** (`ART:L1331`, de `N6` §4; la etapa 2 no vuelve a decidirla):

| Capítulo | Preguntas guía y cierre | B frente a C |
| --- | --- | --- |
| U-N6.1 | «¿Qué archivo no debería estar en el repositorio?» (T-N6.1.3). Cierre: la prueba exploratoria vive en una rama sin integrar (`ART` no le da capítulo; va aquí por ser de ramas, criterio de este trazado) | Distintos: en B, la historia se vuelve rama y PR; en C, además, se versionan la spec, el plan y las tareas (remite a la guía 5, U-N8.3) |
| U-N6.2 | — | Iguales |
| U-N6.3 | — | Distintos: en C, el asistente corre dentro del entorno fijado (`ART:L1331`, `COH` §7, P-10) |
| U-N6.4 | — | Iguales |
| U-N6.5 | «¿Cómo sé que la base está lista y no sólo corriendo?» (T-N6.5.2). Ensayo de E4 entre pares: otro practicante levanta el sistema con la guía de instalación | Iguales |
| U-N6.6 | — | Iguales |

**Cobertura** [E1: `grep -o 'U-N6\.[0-9]\|T-N6\.[0-9]\.[0-9]\|EJ-N6\.[0-9]*'` sobre `ART` §5.8.1 y §6 frente a esta tabla]: U-N6.1 a U-N6.6, los 20 temas y EJ-N6.1 a EJ-N6.17, cada uno una vez como dueño. Tres ejemplos sirven a dos secciones (EJ-N6.2, EJ-N6.9, EJ-N6.11): se describen enteros en la primera y la segunda remite (ajuste 4 a `PL` en el §10 de este trazado).

**Versiones que fija esta etapa** (`ART` §3.1, «Versiones»: Docker Engine y Compose y GitHub Actions «van con versión: SIN VERIFICAR; […] la mesa de la etapa 0 las fija con esta regla»). Regla: la de referencia, si los laboratorios la tienen; si no, la vigente con su fecha, que confirma la corrida del piloto.

| Herramienta | Versión | Fuente y fecha | Estado |
| --- | --- | --- | --- |
| Docker Engine | 29.10.1 | https://docs.docker.com/engine/release-notes/: encabezado «29.10.1», fecha «2026-11-24» (abierta el 2026-12-08) | vigente; ningún laboratorio declara la suya [E1: `grep` en `N5X/salidas/`]; la confirma el piloto |
| Docker Compose | v5.8.1 | https://github.com/docker/compose/releases/tag/v5.8.1, `published_at` 2026-11-27 (API de GitHub, 2026-12-08) [E1] | vigente; la confirma el piloto |
| Acciones de GitHub | `actions/checkout@v7`, `actions/setup-dotnet@v6`, `actions/upload-artifact@v7` | `LE/.github/workflows/ci.yml:L44`, `L49`, `L86` en `LE@1f02f40` [E1: `git show`] | de referencia (laboratorio) |
| Imagen de PostGIS | candidata `postgis/postgis:18-3.7` | Docker Hub, API de etiquetas, 2026-12-08 [E1]: existen `18-3.7` y `19-3.7`, las dos actualizadas el 2026-12-07; el Plan no fija versión de PostgreSQL [E1: `grep` en `FPT`] | SIN VERIFICAR: la decide la mesa de escritura con N2 y N9 (`N6` §4, T-N6.2.2); que Npgsql 10.0.3 soporte PostgreSQL 19 queda SIN VERIFICAR, por eso la candidata es la 18 (criterio de este trazado) |
| SDK de .NET | el de `global.json` del repo | lo fija la base técnica (carta 013) | `N5X/salidas/E5-6` pide `10.0.400` y `TSD/Dockerfile` usa `sdk:10.0.404`: los ejemplos existentes muestran el mecanismo, no fijan el SDK del repo |

La etiqueta `18-3.7` se republicó el 2026-12-07: es una prueba viva, para T-N6.3.4, de que una etiqueta «fija» cambia de contenido (ILUSTRATIVO como ejemplo de la guía hasta que la mesa lo capture).

## 4. Las remisiones

**Lo que esta guía toma de otras** (se resume en una o dos líneas y se remite, `PLAN` §5.1):

| Sección de esta guía | Toma | De | Línea de remisión |
| --- | --- | --- | --- |
| T-N6.1.3, T-N6.4.2 | Dónde vive un secreto y cómo lo lee el código (variables de entorno, separador `__`, Secret Manager, opciones tipadas) | Guía 1, U-N3.5 (T-N3.5.1, T-N3.5.2) | «Esta sección dice qué no entra al repositorio y cómo le llega el valor al contenedor; dónde vive y cómo lo lee la API está en T-N3.5.2» |
| T-N6.3.2 | Versiones fijas de los paquetes NuGet | Guía 1, T-N1.7.3 | «Aquí se fijan el SDK, las imágenes y el fin de línea; los paquetes, en T-N1.7.3» |
| U-N6.4 | El esqueleto, la API y el panel que se empaquetan | Guía 1, U-N1.6, U-N3.1, U-N4.1 | Prerrequisito, una línea cada uno |
| U-N6.4 (evaluación) | La prueba de humo de la imagen (A CONSTRUIR, la define N5) | Guía 2, N5 | «La imagen arranca y responde: la prueba la escribe la guía 2» |
| U-N6.5 | Esquema, migraciones y semilla que corren en el arranque | Guía 1, U-N2.2 a U-N2.4 | Prerrequisito |
| T-N6.5.3 | El volcado, la restauración en un contenedor limpio con permisos intactos y su evidencia (`PA:L228`, ejemplo dueño EJ-N2.12) | Guía 1, U-N2.6 (T-N2.6.1, T-N2.6.2) | «Aquí sólo se suma lo que pone Compose: restaurar sobre el servicio y el volumen de EJ-N6.11; el procedimiento y la prueba en contenedor limpio son de T-N2.6.1, T-N2.6.2 y EJ-N2.12» |
| U-N6.6 | Qué suites corren en cada integración y cómo se separan | Guía 2, U-N5.8 (T-N5.8.1) | «La guía 2 decide qué corre; esta guía, dónde está escrito y cuándo corre» (`ART` §4.1.1; `ENM-A` B6) |
| U-N6.1 (metodología) | La historia y sus criterios que se vuelven rama y PR; spec, plan y tareas que se versionan | Guía 3 (U-N7.3, U-N7.4); guía 5 (U-N8.3) | Una línea en la metodología, sin enseñar historias ni specs |

**Lo que otras guías toman de esta:**

| Guía | Sección que la pide | Toma |
| --- | --- | --- |
| 1 | U-N2.2 (pide U-N6.2); U-N2.3 (U-N6.1); U-N2.6 («N6», leído como U-N6.2: E-CENT.2); U-N1.6, evaluación DoD 4 (U-N6.5) | Base en contenedor, Git, prueba en contenedor limpio, arranque desde cero |
| 2 | U-N5.4 (U-N6.5); T-N5.4.3 (la base del Compose, esencial); U-N5.8 (el pipeline, de N6; la marca de su parte de CI es la de U-N6.6; U-N6.6 va antes, E-CENT.1) | Sistema desde cero; CI |
| 3 | Su metodología: ramas y PR por historia (U-N6.1) | Rutina de ramas |
| 4 | La apertura de U-N11.4, para ejecutar los ejemplos (U-N6.2; G4 §4 y §8; Coordinación R2) | Levantar una imagen con etiqueta fija |
| 5 | U-N8.3 (U-N6.1); la CI del contrato OpenAPI, opcional (U-N6.6, C1) | Ramas cortas; CI |
| 6 | U-N12.3 (U-N6.2, para T-N12.3.5, dueña del contenedor del servidor Ollama local); U-N12.7, lectura de U-N6.5 | Contenedores; Compose |
| 7 | U-N13.5 (U-N6.2, U-N6.3, sólo para los ejercicios); U-N13.7 (U-N6.1, U-N6.6) | Contenedores, entorno fijado, ramas, CI |
| Complemento de Mapas | U-N9.3, práctica (U-N6.2) | PostGIS en contenedor |

La reciprocidad la comprueba el coordinador (carta 012 §3.4). El servidor Ollama local no se explica aquí: T-N12.3.5 es dueña (`ART` §4.1.1).

## 5. Plantillas y anexos

`PLAN` §5.3 no le asigna plantillas al complemento. Este trazado no suma archivos: los artefactos se comentan dentro de la parte 7 de su sección (`PL` §5.2):

| Artefacto | Sección (parte 7) | Campos que comenta | Modelo citado |
| --- | --- | --- | --- |
| `.gitignore` y `.env.example` | T-N6.1.3 | qué patrón excluye qué; qué variable, sin valor | `GEN` A.18 |
| Archivo de avisos de terceros y `LICENSE` | T-N6.1.4 | componente, versión, licencia, URL de la licencia, condición (`PA:L418-L421`) | ninguno: A CONSTRUIR en EJ-N6.3 |
| `global.json`, `.gitattributes`, `.editorconfig` | T-N6.3.2 | versión y `rollForward`; regla de fin de línea por extensión | `GEN` A.1 a A.3 |
| `Dockerfile` multi-stage | T-N6.4.1 | etapa de compilación, etapa de ejecución, usuario, puerto | `TSD/Dockerfile` |
| `compose.yaml` | T-N6.5.1, T-N6.5.2 | servicio, imagen con etiqueta, volumen, variables por `.env`, `healthcheck`, `depends_on` con `condition: service_healthy` | `TSD/compose.yaml` (con su contraejemplo) |
| Guía de instalación | T-N6.5.4 | qué tiene que existir antes, pasos, comprobación de E4, respaldo, avisos (`PC:L328`) | ninguno: A CONSTRUIR en EJ-N6.11 |
| Workflow de CI | T-N6.6.2 | `on`, `jobs`, `runs-on`, `steps` | `GEN` A.12 (`L2872`); EJ-N6.13 |

Un archivo `Plantilla-Guia-De-Instalacion.md` no está en `PLAN` §5.3: queda para quien pidió (§9, P-CENT.4).

## 6. El concepto de la lámina

**La pregunta que abre:** «¿Cómo hago que el sistema que construimos tres personas levante igual en una computadora que nunca lo tuvo?» (E4, `PA:L205`).

**Las preguntas, en orden, con su artefacto** (como el mapa-simple: pregunta, artefacto, flecha):
1. ¿Quién cambió qué, y cómo vuelvo atrás? → el repositorio con su historia.
2. ¿Cómo entra mi cambio sin romper lo común? → un PR revisado, rama de 8 h o menos.
3. ¿Qué no puede viajar con el clon? → `.gitignore` y `.env.example`.
4. ¿De quién es cada parte? → licencia y avisos de terceros.
5. ¿Cómo corre la base igual sin instalarla? → el contenedor de PostGIS.
6. ¿Qué pasa con los datos si lo borro? → el volumen nombrado.
7. ¿Compilamos todos con lo mismo? → `global.json`, etiquetas, `.gitattributes`.
8. ¿Cómo corre la API donde no hay SDK? → la imagen multi-stage.
9. ¿Cómo levanto todo con un comando y en orden? → `compose.yaml` con healthcheck.
10. ¿Qué lee quien instala sin nosotros? → la guía de instalación.
11. (opcional, punteada) ¿Quién comprueba cada cambio? → el workflow de CI.

**Qué se ve primero:** a la derecha, la caja «Otra computadora: sistema desde cero (E4)», la más grande; a la izquierda, el repositorio. El recorrido va en tres franjas, una por parte de la guía.

**Hermanas.** Ninguna: `PLAN` §5.2 no le asigna. La propuesta de UX (reusar el dibujo del stack de las láminas 1 y 2) pasa a §9 como P-CENT.5, para quien pidió; mientras no la decida, el coordinador no la cuenta como hermana.

**Elementos, con su texto exacto** (16; cada caja lleva su pregunta corta y su artefacto, como el mapa-simple):

| # | Elemento | Texto |
| --- | --- | --- |
| 1 | Título | «Entorno, contenedores, Git y CI: el mismo repositorio, el mismo sistema» |
| 2 | Pregunta de apertura | «¿Cómo levanta el sistema en una computadora que nunca lo tuvo?» |
| 3 | Caja (preguntas 1 y 2) | «¿Quién cambió qué y cómo entra mi cambio? → Repositorio, rama corta y PR (pedido de integración) revisado» |
| 4 | Caja (pregunta 3) | «¿Qué no viaja con el clon? → `.gitignore` y `.env.example`» |
| 5 | Caja (pregunta 4) | «¿De quién es cada parte? → Licencia y avisos de terceros» |
| 6 | Caja (pregunta 5) | «¿Cómo corre la base sin instalarla? → PostGIS en un contenedor» |
| 7 | Caja (pregunta 6) | «¿Y si lo borro? → Volumen: los datos sobreviven» |
| 8 | Caja (pregunta 7) | «¿Compilamos todos con lo mismo? → `global.json`, etiquetas, `.gitattributes`» |
| 9 | Caja (pregunta 8) | «¿Cómo corre donde no hay SDK? → Imagen de la API y del panel» |
| 10 | Caja (pregunta 9) | «¿Todo con un comando y en orden? → `compose.yaml`: base → API → panel» |
| 11 | Caja (pregunta 10) | «¿Qué lee quien instala sin nosotros? → Guía de instalación» |
| 12 | Caja destino | «Otra computadora: sistema desde cero (E4)» |
| 13 | Caja punteada (pregunta 11) | «¿Quién comprueba cada cambio? → CI (integración continua): cada PR, en verde o en rojo (opcional)» |
| 14 | Flechas | sin texto; van de cada artefacto al siguiente y de la guía de instalación al destino |
| 15 | Leyenda de franjas | «Antes de la guía 1 · Después de la guía 1 · Con la guía 2» |
| 16 | Nota al pie | «Mismo SDK no es misma imagen: eso pide digest (opcional)» |

**Boceto:**

```text
 ¿Cómo levanta el sistema en una computadora que nunca lo tuvo?
 ┌──────── antes de la guía 1 ────────────┬── después de la guía 1 ───────┬─── con la 2 ─────┐
 [¿Quién cambió qué? → Repo, rama, PR]     [¿Sin SDK? → Imagen API/panel]   [¿Quién comprueba?
      │  ├→[¿Qué no viaja? → .gitignore]          │                           → CI]·········
      │  └→[¿De quién es? → Licencia]             ▼                               ┆
      ▼                                    [¿Un comando? → compose.yaml]──────────┐
 [¿Sin instalar? → PostGIS]→[¿Y si borro? → Volumen]  │                          ▼
      │                                           ▼                 ╔═══════════════════════╗
 [¿Lo mismo? → global.json, etiquetas]     [¿Sin nosotros? → Guía] ─▶ ║ OTRA COMPUTADORA (E4) ║
                                                                    ╚═══════════════════════╝
 Nota: mismo SDK no es misma imagen (digest, opcional)
```

V-NOV: la entiende si «PR» y «CI» se expanden; el texto exacto ya lo fija (elementos 3 y 13: «PR (pedido de integración)», «CI (integración continua)»). El boceto abrevia las preguntas; los textos que valen son los de la tabla.

## 7. El documento

**Dónde.** `RG/Guias/Complemento-Entorno-Contenedores-Git-CI/Complemento-Entorno-Contenedores-Git-CI.md` (`PLAN` §5.4). Archivos de trabajo: `BR/Guias/Complemento-Entorno/U-N6.k.md` y `00-Frontmatter.md` (`PL` §2, con el ajuste de §10).

**Frontmatter** (campos de `PL` §3):

```yaml
---
doc_id: complemento-entorno-contenedores-git-ci
doc_type: study-guide
title: "Complemento · Entorno, contenedores, Git y CI"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado con salida; media en lo rotulado como criterio de esta guía y en la plataforma de CI, que es supuesto"
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: [practicantes que trabajan en equipo y tienen que levantar el sistema en otra computadora]
prerequisites: ["terminal y editor", "guía 1 (U-N1.6, U-N2.2 a U-N2.4, U-N3.1, U-N4.1) para la parte 2", "guía 2 (N5) para la parte 3"]
sdk_validado: "<SDK de global.json>; Docker Engine 29.10.1 y Docker Compose v5.8.1, a confirmar por la corrida"
traces: [U-N6.1, U-N6.2, U-N6.3, U-N6.4, U-N6.5, U-N6.6,
         T-N6.1.1, T-N6.1.2, T-N6.1.3, T-N6.1.4, T-N6.2.1, T-N6.2.2, T-N6.2.3, T-N6.2.4,
         T-N6.3.1, T-N6.3.2, T-N6.3.3, T-N6.3.4, T-N6.4.1, T-N6.4.2,
         T-N6.5.1, T-N6.5.2, T-N6.5.3, T-N6.5.4, T-N6.6.1, T-N6.6.2,
         EJ-N6.1, EJ-N6.2, EJ-N6.3, EJ-N6.4, EJ-N6.5, EJ-N6.6, EJ-N6.7, EJ-N6.8, EJ-N6.9,
         EJ-N6.10, EJ-N6.11, EJ-N6.12, EJ-N6.13, EJ-N6.14, EJ-N6.15, EJ-N6.16, EJ-N6.17,
         H-2]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Ejemplos/Complementos/Entorno/, Integracion/ID-1-Compromiso-Desde-Cero/]
guia: complemento-entorno
nucleos: [N6]
escenarios: [E1, E2, E4, E7]
---
```

**¿Partirlo?** No: un documento con tres partes, cada una legible desde la ruta que la pide (`PLAN` §5.1).

**Largo total estimado:** 20 secciones × 6.000 = 120.000; aperturas, 9.000; H-2, 1.000; frontmatter, presentación y explicación de la lámina, 5.000. Unos 135.000 caracteres, con rango de 95.000 (20 × 4.000 + 9.000 + 1.000 + 5.000) a 175.000 (20 × 8.000 + 15.000). SIN MEDIR.

## 8. El orden de escritura

```mermaid
flowchart LR
  P1[Parte 1: U-N6.1, U-N6.2, U-N6.3 en paralelo] --> G1[Guía 1: U-N1.6, U-N2.2 a U-N2.4, U-N2.6, U-N3.1, U-N4.1 escritas]
  P1 -. EJ-N6.3 y EJ-N6.6 primero .-> G1
  G1 --> P2[Parte 2: U-N6.4 y U-N6.5 con H-2]
  P2 --> U54[Guía 2: U-N5.4]
  U54 --> P3[Parte 3: U-N6.6]
  P3 -. dependencia hacia adelante, ver §9 .-> U58[Guía 2: U-N5.8, parte de CI]
  P3 --> U137[Guía 7: U-N13.7]
  P2 -. EJ-N6.11 en la etapa 4 .-> ID1[ID-1, I4 e I5]
```

- **Parte 1, antes de la guía 1** (`ART` §3.3; `PLAN` §6.3). Los tres capítulos en paralelo: no esperan texto de otro. EJ-N6.3 y EJ-N6.6 primero: la guía 1 los usa (U-N2.2, U-N2.3) y el repositorio del caso es la base de ID-1.
- **Parte 2, después de la guía 1 y antes de U-N5.4.** Espera U-N1.6, U-N2.2 a U-N2.4, U-N2.6, U-N3.1 y U-N4.1 escritos, y los puntuales de API y panel que EJ-N6.10 empaqueta. U-N6.4 y U-N6.5 en paralelo. EJ-N6.11 se cierra en la etapa 4, con ID-1 (I4 e I5); G2 la verifica allí (`PL` §5.2, parte 4).
- **Parte 3, después de U-N5.4 escrita** y antes de la parte de CI de U-N5.8 y de la guía 7 (U-N13.7). Dependencia hacia adelante, heredada de `ART`: U-N6.6 pide «N5» (`ART:L1305`) y U-N5.8 pide «N6 (CI)» (`ART:L914`). Se resuelve como `ART` §4.3.3 resuelve las suyas (fila de U-N1.7): U-N6.6 se escribe y se lee entre U-N5.4 y U-N5.8, porque la parte de CI de U-N5.8 usa el workflow de U-N6.6 («la guía 2 decide qué corre; esta guía, dónde está escrito y cuándo corre», §4). Como `ART` está fijo, va como errata al coordinador (§9).
- Cumple la actualización de `PLAN` §6.3 (18:1x): orden por prerrequisitos, no por número de guía.

## 9. Lo pendiente

**SIN VERIFICAR:**
- Docker Engine 29.10.1 y Compose v5.8.1: vigentes, sin corrida (§3). La imagen de PostGIS: candidata `18-3.7`, sin decidir (§3).
- La licencia de Podman y el motor de una estación Windows (L-3): los ejemplos son neutrales al motor; T-N6.2.4 lo dice y no elige.
- GitHub Actions es supuesto de la comisión: el Plan no nombra plataforma (`N6` §4, T-N6.6.2).
- Si `PV/` (Documentacion.Institucional-PlanDeTrabajo.Documentacion) y `LE/` (Lab-E2E.WebBlazor) son públicos. No se midió. Si alguno es privado, la guía no lo enlaza ni lo nombra y traslada el contenido con un ejemplo propio: EJ-N6.2 → EJ-N6.3; EJ-N6.8 y EJ-N6.13 → EJ-N6.15 y EJ-N6.14 (`PLAN` §5.7). **Precondición de la aprobación (1140):** lo mide la presidencia con la API anónima, como pide `PLAN` §5.7, y lo deja asentado. Si alguno resulta privado, las filas de §3 cambian así, sin otra decisión: en U-N6.1, T-N6.1.3 usa sólo EJ-N6.3 (AC); en U-N6.3, EJ-N6.8 sale y T-N6.3.3 explica el contraejemplo con texto ILUSTRATIVO (EJ-N6.15 es un workflow de CI y no sirve de devcontainer: la equivalencia de arriba vale para EJ-N6.13, no para EJ-N6.8); en U-N6.6, T-N6.6.2 usa EJ-N6.14 y EJ-N6.15 (AC), y EJ-N6.15 pasa a escribirse antes que la parte 3.
- **Lo privado en ejemplos existentes:** `LD/…/Anexos/workflows/ci.yml:L39`, `L77` dicen `runs-on: [self-hosted, <nombre de un host propio>]` y `LE/.github/workflows/ci.yml:L40`, `L119` lo traen comentado [E1: `grep`]. La guía no transcribe esas líneas y explica `runs-on` con `ubuntu-latest`. Si quien pidió prefiere no enlazar EJ-N6.14, EJ-N6.15 lo reemplaza.
- EJ-N6.9 no tiene salida registrada: cuenta como A CONSTRUIR hasta G2.
- Líneas de `GEN`, `GHF` y `GHA`: de `N6` (2026-12-06); `GEN:L1537` coincide en `LD@19fa5b9` [E1]; las demás se re-miden al escribir.

**Preguntas abiertas de `ART` §10 que tocan la pieza:** L-3 (motor en Windows; el organismo); L-4 (si los tutores evalúan con la definición de terminado; toda evaluación de esta guía se ancla en `PA:L239`); P-13, el digest, resuelto como opcional, con la pregunta de `N6` §11.2 de si la instalación en el organismo es «lo publicado» todavía sin respuesta (depende de `PA:L466`, «a confirmar»).

**Preguntas de este trazado** (técnicas; las decide la mesa de escritura y se avisan):
- P-CENT.1 · EJ-N6.3 pide «un PR revisado» y vive en una carpeta de `RG/`. Propuesta: `SALIDA.md` captura un PR real con su enlace y su revisión.
- P-CENT.2 · EJ-N6.10 empaqueta la API y el panel. Propuesta: el esqueleto de los puntuales de la guía 1, por ruta relativa, sin copiar código.
- P-CENT.3 · EJ-N6.15: si corre de verdad, va en `RG/.github/workflows/` con filtro de ruta y en un runner hospedado por GitHub, nunca propio (`PLAN` §5.7); lo decide la base técnica. Mientras tanto, en `Entorno/EJ-N6.15/`.
- P-CENT.4 · Si la guía de instalación lleva un archivo de plantilla propio (§5). Es para quien pidió.
- P-CENT.5 · Lámina hermana: `PLAN` §5.2 no le asigna. Propuesta de UX: reusar el dibujo del stack de las láminas 1 y 2 para «PostGIS», «API» y «Panel» dentro del Compose. Es para quien pidió; sin su respuesta, no hay hermana (§6).

**Erratas de `ART` para el coordinador** (`ART` está fijo; no se edita):
- E-CENT.1 · Ciclo U-N5.8 ↔ U-N6.6: U-N5.8 pide «N6 (CI)» (`ART:L914`) y U-N6.6 pide «N5» (`ART:L1305`). Propuesta: U-N6.6 pide U-N5.4, no N5 entero, y se lee entre U-N5.4 y U-N5.8, como dependencia hacia adelante con la forma de `ART` §4.3.3. Este trazado ya ordena así (§8). Cruza con G2.
- E-CENT.2 · «N6» de U-N2.6 (`ART:L717`) sin unidad: si se leyera U-N6.5, habría ciclo con T-N6.5.3, que se apoya en U-N2.6. Propuesta: U-N6.2, con el orden U-N6.2 → U-N2.6 → T-N6.5.3 (§1). Cruza con G1.
- E-CENT.3 · Dueño de la evidencia de `PA:L228`: EJ-N2.12 (U-N2.6); EJ-N6.12 se acota a lo que suma Compose y remite (§3, §4). Cruza con G1.

**Lo que el piloto tiene que medir:**
- cuántas de las 12 h de la tarea 5 consume cada unidad de la parte 1 (`N6` §8);
- si 6.000 caracteres por sección alcanzan para temas con mucho comando (T-N6.5.1, T-N6.6.2);
- con qué cómputo se demuestra «otra computadora» en EJ-N6.11: un contenedor limpio o una máquina distinta (PdC-1: «no se cumple con una imagen o un volumen ya cargados», `MR` §6);
- la corrida que confirma Engine, Compose y la imagen de PostGIS;
- los umbrales de G4 para los temas de comando, donde el término (por ejemplo, «volumen») es difícil de ocultar.

## 10. Ajustes al marco y a la plantilla

Lo que esta pieza necesita que cambie, sin editarlos:

**En `MR`:**
1. §8, tabla de guías, fila del complemento de Entorno: dice «Guías 1, 2, 3 y 5». Según `ART` §4.1.1 lo usan también la 7 y, por T-N12.3.5 y U-N12.7, la 6.
2. §8, rutas: RL-6 dice «1, 2, el complemento de Mapas y 7 (propuesta para la versión 2.1)». La 2.1 la adoptó con el complemento de Entorno (U-N6.1 a U-N6.6) (`ART` §4.3.2).
3. §10 y cabecera: `ART` es la 2.1, no la 2.0.
4. §10: las anclas `PA`/`PC` son notas de trazado. En la guía, la cláusula E4 se cita como «el Plan de Trabajo de la PPS» con su texto, sin la ruta interna, hasta que se mida si ese repositorio es público (§9).

**En `PL`:**
1. §3, campo `guia`: «número de la guía, de 1 a 7». Los complementos no tienen número. Propuesta: `guia: complemento-entorno` y `guia: complemento-mapas`.
2. §3, `sdk_validado`: en esta guía, las salidas dependen también del motor y de Compose. Propuesta: el campo nombra todo entorno que produjo una salida capturada, no sólo el SDK.
3. §2, archivos de trabajo `<nn>-<Guia>/U-…`: los complementos no tienen `nn`. Propuesta: `Complemento-Entorno/U-N6.k.md`.
4. §5.1, «Ejemplos»: falta la regla para un ejemplo que sirve a dos secciones. Propuesta: se describe entero en la primera y la segunda escribe «EJ-… (ver T-…)».
5. §4 y §5.1, Marca PPS: `ART` usa «opcional condicionado» para U-N6.6. Propuesta: uno de los cuatro valores, más la condición entre paréntesis: «opcional (condicionado: CI si se provee)».
6. Falta la forma de una **ficha de hueco** (H-2): no es unidad ni tema y no lleva las siete partes. Propuesta: un bloque al final del capítulo dueño, con título «H-2 Manual técnico (ficha de hueco)», marca, prerrequisitos y «A CONSTRUIR», y sin `<a id>` de tema.

## Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | Trazador C-ENT (fase 1138) | Trazado inicial |
| 1.1 | 2026-12-08 | Aplicador C-ENT (fase 1138) | Aplica la refutación (`Trazado.refutacion.md`): R1 a R5 y R7 a R12 aplicados; R6, aplicado como precondición de 1140 a cargo de la presidencia. Detalle en `Trazado.aplicacion.md` |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Aplica los cruces de `Coordinacion-Trazados.md` §2: R2 (§4: la guía 4 toma U-N6.2). Detalle en `../Aplicacion-Cruces.md` |

Sigue: refutación · refutador C-ENT
