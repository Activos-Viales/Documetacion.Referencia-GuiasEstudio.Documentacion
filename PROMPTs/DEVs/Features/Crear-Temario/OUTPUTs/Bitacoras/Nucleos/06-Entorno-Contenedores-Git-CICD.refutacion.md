| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N6 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §0 «Mapa de carga» (fila «Sos el refutador»: lo del presidente más `Excepcion-A-Un-Conocimiento` y `Cadena-De-Consecuencias`); §2.1 paso 6; §2.2 fila «Diseño de una norma»; §3.2 fila del refutador; §3.3; §7 anti-patrón del refutador. `Rule-Escalas-De-Juicio` §3.3. No cargué el resto de §1–§8 ni los dos Knowledge del «Además»: no hay ficha de excepción en N6. Base: IA.Knowledge.Base @ 4947314 |
| Lo que cargué | Refutar el objetivo y el costo de aplicar, no sólo la evidencia (§2.1 p. 6; §7). Un `C` sólo funda una pregunta. P0–P3 de `002` §4 |

# Refutación de N6 — Entorno reproducible, contenedores, Git y CI/CD

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/06-Entorno-Contenedores-Git-CICD.md` (en adelante `N6`). Siglas de anclas: las de `N6:L13-L19` y de `00-Nucleos-Y-Cohesion.md` §0. Las URL se consultaron el 2026-12-06.

## Índice

1. [Alcance](#1-alcance)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Alcance

Leí `N6` entero, el pedido (`001`), `002` §1–§5, el folio 003, el mapa (§0, §1, N6 en §2, §3, K19 en §4, §5), R1 §3 y `N10` §3.2, §4, §5 y §6. Para los cruces, `05-…` y `08-…` en las líneas que cruzan con N6.

## 2. Hallazgos

**H-N6.1 · P1 · E2.** La pregunta 6 y la tesis enseñan que una etiqueta con versión asegura que «la imagen no cambió por debajo» (`N6:L118`, `L45`). La fuente que el mismo N6 cita lo niega. `N5X/README.md:L12`: «la "fija" `sdk:8.0.425` apunta hoy a otro contenido». `GEN:L1537`: «No para el SO… "mismo SDK" (alcanza) o "misma imagen" (no)». `GEN:L1534`: «Digest en toda imagen que el repo nombra para construir lo publicado».
- *Impacto:* el novel aprende un concepto falso. E4, la demostración en el organismo, queda sin el criterio para elegir entre etiqueta y digest.
- *Dirección:* acotar la pregunta 6 y la tesis a «mismo SDK», o declarar que «misma imagen» exige digest. Tratar el caso de la imagen publicada que nombra `GEN:L1534`.

**H-N6.2 · P1 · E2 + E1.** Falta un tema que la tarea 5 exige: «licencia, autores y atribución desde el primer aporte» (`C:L341`). Falta también el registro de avisos de terceros: `A:L421` dice «Registrados en el archivo de avisos de terceros», y la tarea 9 asigna a A «instalación, contenedores, respaldo y avisos de terceros» (`C:L328`). Es la capacidad 15 de R1 §3. En `N6` sólo aparecen licencias de herramientas (`N6:L140`, `L160`). El comando `grep -l -i 'avisos de terceros\|atribución' Bitacoras/Nucleos/*.md` no devuelve nada: ningún núcleo cubre ese tema. El mapa tampoco lo asigna (`grep -n -i 'licencia\|terceros' 00-Nucleos-Y-Cohesion.md`: sin filas).
- *Impacto:* la segunda instancia llega sin tema para una exigencia del primer aporte.
- *Dirección:* agregar un tema en U-N6.1 (licencia del repositorio, autoría y archivo de avisos de terceros, incluidas las imágenes) y otro en U-N6.5 (documentar la instalación), o elevar la asignación a la integración.

**H-N6.3 · P1 · E2.** La actividad de U-N6.1, que es esencial, son «los ocho escenarios de GHF» (`N6:L144`). Esos escenarios incluyen:
- el 00, con «protección de la rama por defecto, pipeline»;
- el 03, que llama a la CI «el control que sostiene todo el modelo»;
- el 04, con feature flags;
- el 05, una reversión;
- el 06, una vista previa (`GHF:L187-L193`).

La CI es opcional condicionada (`N6:L222`). La unidad esencial depende así de una opcional y desborda el nivel novel (F2) sin la marca de opcional.
- *Impacto:* una lectura divergente del nivel y un orden que rompe una dependencia.
- *Dirección:* recortar la actividad esencial a los escenarios que no requieren pipeline ni producción. Los demás van como opcionales o se condicionan a U-N6.6.

**H-N6.4 · P1 · E2.** EJ-N6.2 presenta `PV/.github/workflows/verificar.yml` como la «CI mínima que el Plan ya usa» (`N6:L250`). En realidad es la verificación del repositorio documental del Plan: busca secretos, tokens y `.md` vacíos (`verificar.yml:L18-L45`), no el sistema. Además contradice el desacuerdo 1 del propio N6, según el cual la CI está «a confirmar» (`A:L466`; `N6:L73`). La fila 3 de §3.2 lo usa también como ancla de «variables de entorno» (`N6:L115`), y el archivo no dice nada de eso.
- *Impacto:* el temario afirma un hecho del proyecto que no existe (`002` §5.1, en el límite con P0).
- *Dirección:* rotularlo como ejemplo de control de secretos en un repositorio documental y buscar otra ancla para las variables de entorno.

**H-N6.5 · P2 · E2.** U-N6.3 usa «C2 (Windows y Linux)» (`N6:L169`), pero el marco define C2 como el cliente: «web Blazor Server… o captura MAUI» (`00-Nucleos-Y-Cohesion.md:L72`)..
- *Impacto:* dos lecturas de C2.
- *Dirección:* tratar el sistema operativo de la estación como una variación dentro de E4, o proponer un contexto nuevo a la integración.

**H-N6.6 · P2 · E4 (`N10` §5.2).** La ficha de tema pide la pregunta identificadora de cada concepto y al menos dos preguntas guía. De los 17 temas de U-N6.1 a U-N6.6, siete no tienen pregunta identificadora en §3.2: T-N6.2.2, T-N6.2.4, T-N6.3.1, T-N6.3.3, T-N6.4.2, T-N6.5.3 y T-N6.6.2. Las preguntas guía, la metodología y los ejemplos están a nivel de unidad, no de tema. Los temas de U-N6.7 no tienen ficha (`N6:L240`). La pregunta 6 junta dos conceptos, el toolchain y la etiqueta, y no identifica ninguno solo (F7).
- *Dirección:* completar la ficha por tema, o fundir los temas que no tienen identificadora propia.

**H-N6.7 · P2 · E1 + E2 (solución más chica).** Para el `global.json` de U-N6.3 hay un ejemplo existente, con salida y en .NET 10, que N6 no usa: E5-6, donde «un `global.json` en el repo rechaza la imagen de desarrollo desalineada» (`N5X/README.md:L16`; `ls N5X/salidas` muestra `E5-6-imagen-dev-vs-ci.txt`). Además, EJ-N6.4 y EJ-N6.16 usan el SDK 8.0: `e1-que-fija-el-contenedor/experimento.sh:L7` (`sdk:8.0@sha256…`) y `N5X/README.md:L12`. El Plan fija .NET 10 (`C:L229`), y `sdk_validado` es obligatorio (`N10` §5.3).
- *Dirección:* sumar E5-6 como ejemplo de T-N6.3.2 y declarar el SDK de cada ejemplo existente.

**H-N6.8 · P2 · E2.** El nivel de la CI no coincide entre núcleos. N5 hace complementaria su unidad de pipeline y le deja la decisión a N6 (`05-Testing-Variantes-Y-Criterios.md:L243-L244`); N6 la hace opcional condicionada (`N6:L222`). Por otra parte, N5 levanta la base de las pruebas con Testcontainers (`05-…:L74`), y N6 declara que la base real que le entrega a N5 «coincide» (`N6:L275`) sin nombrar esa vía.
- *Dirección:* elevar a la integración. Hay que alinear el nivel con el de su consumidor y decidir qué vía da la base de las pruebas: Compose o Testcontainers.

**H-N6.9 · P2 · E1 + E4 (agregados).** N6 da por fijas dos cosas que nadie pidió:
- La anatomía de GitHub Actions (`on`, `jobs`, `runs-on`; `N6:L226`), cuando el entorno de CI está «a confirmar» (`A:L466`) y el Plan no nombra Actions. `grep -n -i 'actions'` sobre `01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md` y `05_GLOSARIO-Y-REFERENCIAS.md` no da filas.
- `.editorconfig` como esencial dentro de «versiones fijadas» (`N6:L176`), cuando el Plan no lo nombra: `grep -ci editorconfig` da 0 en los seis índices.

*Dirección:* marcar la plataforma de CI como supuesto propio y pasar `.editorconfig` a opcional, o fundarlo.

**H-N6.10 · P2 · E2.** U-N6.5 se evalúa con la cláusula A del compromiso (`N6:L206`), que pide «consulta de zona y ruta; alta, modificación y consulta de un tramo con superficie» (`A:L205`). El objetivo y EJ-N6.11 sólo hacen el alta (`N6:L203`, `L259`).
- *Impacto:* el ejemplo de integración no demuestra la cláusula que dice cerrar.
- *Dirección:* llevar el objetivo y EJ-N6.11 a la cláusula completa, o declarar el recorte.

**H-N6.11 · P3 · E2 (solución más chica).** U-N6.7 repite como unidad lo que §1.4 ya declara fuera, con la misma ancla (`N6:L59`, `L230-L241`). Una lista en §1.4, más EJ-N6.16 como tema opcional de U-N6.3, cumple K19 con menos superficie.
- *Dirección:* evaluar si se retira la unidad.

**H-N6.12 · P3 · E2.** Dos problemas de cita en K-N6.a:
- «La propia GFE lo sostiene» (`N6:L283`), pero quien «sugiere» GitHub Flow es el autor del modelo que la GFE reseña, y lo sugiere bajo una condición: aplicaciones que «se entregan de forma continua» (`GFE:L626-L630`). N6 no verifica esa condición para el proyecto.
- `GFE:L152` es una fila de chequeo («¿Existe hoy una `release/x.y` viva?»), no la adopción del modelo.

*Dirección:* citar el sujeto y la condición, y anclar en el Plan (`A:L414`; `G:L214`).

## 3. Anclas verificadas

Abiertas con `sed -n`; rutas con `ls`.

| Ancla de N6 | Afirma | Resultado |
| --- | --- | --- |
| `C:L153`, `L178`, `L229`, `L233`, `L236`, `L237` | Objetivos 6, compromiso, stack | Coincide (E2) |
| `C:L341`, `L383`, `L385`; `A:L352` | Tarea 5, horas 17–24 y 33–36, 12 h | Coincide; omite la licencia y la atribución (H-N6.2) |
| `A:L205`, `L228`, `L133` | E4, restauración, respaldo | Coincide con los encabezados de las tablas (`A:L201`, `L213`); objetivo parcial (H-N6.10) |
| `A:L239`, `L280`, `L342`, `L388`, `L414`, `L422`-`L424`, `L466` | DoD, ramas, revisión, licencias, CI | Coincide |
| `G:L214` | GitHub flow [23] | Coincide |
| `GEN:L12`, `L290`, `L1356`, `L1359`, `L1531`, `L1540`, `L1550` | Capas, devcontainer, «mismo SDK» | Coincide; `L1534` y `L1537` contradicen la pregunta 6 (H-N6.1) |
| `GEN:L2530`, `L2578`, `L2605`, `L2872`, `L3096` | Anexos A.1–A.3, A.12, A.18 | Coincide |
| `N5X/README.md:L11-L14` | E5-1 a E5-4 | Coincide; `ls salidas` da 9 archivos |
| `LE/.devcontainer/devcontainer.json:L2-L6` | MAUI, `--privileged`, USB | Coincide |
| `LE/.github/workflows/ci.yml:L41`, `L51`, `L58-L59` en `origin/main` (1f02f40) | ubuntu-latest, 10.0.x, `-warnaserror` | Coincide; `git status -sb` da «detrás 18» |
| `PV/.github/workflows/verificar.yml:L18-L39` | CI que el Plan usa | Existe; está mal atribuida (H-N6.4) |
| `TUS/compose.yaml:L8`, `L10`; `TUS/Dockerfile` | Volumen y clave en claro; multi-stage | Coincide (`sdk:10.0.404`, `aspnet:10.0.15`); sin salida de Docker (`probar.sh:L2`) |
| `GHF:L73-L80`, `L130-L140`, `L183-L197` | Seis pasos, tres integrantes, ocho escenarios | Coincide; alcance (H-N6.3) |
| `GFE:L152`, `L629-L630`; `GHA:L105-L109`, `L463` | GitFlow, Fowler, anatomía | Coincide con matiz (H-N6.12) |
| `CONT:L17`, `L21`, `L32`, `L51`, `L70`, `L107`, `L114`, `L229`, `L250`, `L271`, `L297`, `L322` | Temario de referencia | Coincide |
| `08-…:L285`, `L313`, `L385` | Lo que N8 toma de N6 | Coincide |
| `grep -ci 'kubernetes\|helm'` en los seis índices | 0 | Reproducido: 0 en los seis (E1) |
| docs.docker.com, startup-order | «does not wait until a container is "ready"…» | Coincide (WebFetch) |
| hub.docker.com/r/postgis/postgis | «based on the official postgres image» | Coincide (WebFetch) |

Rutas de ejemplos «existentes» con `ls`: `N5X/e1-…`, `e2-…`, `e3-…`, `e4-…` y `N5X/salidas/E5-1` a `E5-4`; `LE/.devcontainer/`; `TUS/Dockerfile`, `compose.yaml` y `scripts/probar.sh`; `LE/.github/workflows/ci.yml`; `LD/…/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml`; `GHF`; `PV/.github/workflows/verificar.yml`. Todas existen. Anclas fallidas: ninguna en cuanto a existencia; dos dicen algo distinto de lo afirmado (H-N6.1, H-N6.4).

## 4. Lo que revisé y está bien

1. **K19 bien anclada.** Lo avanzado va como opcional, con el Plan contado en vez de supuesto: 0 menciones en los seis índices, y Compose como herramienta de desarrollo e instalación (`A:L422`).
2. **Niveles bien separados.** El arranque desde cero, esencial (`A:L205`), queda aparte de la restauración, complementaria (`A:L228`), con la responsabilidad leída del encabezado de cada tabla.
3. **Marcas honestas.** «Sin salida registrada» para TUS se sostiene, porque `probar.sh` mide sin Docker. Las horas por unidad, «sin fuente».

Sigue: aplicación · aplicador N6
