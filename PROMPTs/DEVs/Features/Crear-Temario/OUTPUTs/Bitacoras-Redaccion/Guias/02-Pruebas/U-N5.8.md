<a id="u-n5-8"></a>
## U-N5.8 Prueba en CI y como verificación de la spec

Marca PPS: opcional (la parte de CI, condicionado: CI si se provee) · sin fuente en el Plan (la parte de la spec, que se aplica en la guía 5)<!-- etapa 6: ART §4.3, «U-N5.8, partida» (K-I.4); ART §5.2.1, fila de U-N5.8; PA:L352; PA:L466 -->

**De qué va.** Hasta aquí cada suite de pruebas se corrió por su lado (las unitarias del tramo con `dotnet test` en [T-N5.2.1](#t-n5-2-1), las que piden base con su `compose.yaml` en [U-N5.4](#u-n5-4)), y el complemento de Entorno puso las pruebas con base en un guion, `ci.sh`, que una máquina corre en cada PR (pull request, el pedido de integrar una rama) y cuyo código de salida dice verde o rojo ([U-N6.6](#u-n6-6)<!-- etapa 6 -->). Esta unidad decide para el caso **qué** corre ese paso de pruebas: cuáles suites entran, cuáles quedan afuera y cómo se separan sin tocar el guion. Y enseña a no aceptar una prueba, en especial una generada con IA, sin haberla visto en rojo.

**La spec, en una línea.** El título nombra una segunda parte, la prueba «como verificación de la spec»: una spec (especificación) es el documento con que el desarrollo guiado por especificaciones (SDD, la línea C) dice qué tiene que hacer una funcionalidad, con criterios que se pueden comprobar; trazar cada criterio a su prueba se hace en la guía 5, [U-N8.4](#u-n8-4)<!-- etapa 6 -->, y aquí queda sólo su anuncio.

**Para quién.** Quien integra cambios en la rama común y quiere que la CI (integración continua) diga lo mismo que diría correr todas las pruebas a mano. En el Plan de Trabajo de la PPS le toca al perfil B, el referente de pruebas<!-- etapa 6: PC:L326 -->, y a quien arma la CI, el perfil A<!-- etapa 6: PA:L352 -->. Sirve al escenario E4, la demostración en otra computadora con contenedores desde cero; los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->). En la línea C (contexto C1), la segunda sección se aplica a cada prueba que genera el asistente.

**Qué deja.** Decidir qué suites corre el paso de pruebas de la CI y cuáles deja afuera; escribirlo en una solución de suites y en un archivo de Compose que se suma al guion de [U-N6.6](#u-n6-6)<!-- etapa 6 --> sin cambiarlo; y ver ese paso en rojo por una regla rota a propósito, con el nombre de la prueba que la encontró. Se comprueba con la evaluación que pide el temario para esta unidad, «pipeline en rojo y en verde»<!-- etapa 6: ART §5.2.1, fila de U-N5.8 -->, reproduciendo las corridas de EJ-N5.12. Ejercita el punto 4 de la [definición de terminado](#t-n5-6-3) del Plan, «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->, y lo que pide su tarea 4: «pruebas en verde en cada integración»<!-- etapa 6: FPT:L625 -->.

**Qué hay que saber antes.**
- [U-N5.4](#u-n5-4) (esta guía): EJ-N5.8, sus pruebas con `[Category("Base")]`, su `compose.yaml` y la variable propia de las pruebas con base, `ConnectionStrings__TramosPruebas`.
- [T-N5.2.1](#t-n5-2-1) (esta guía): EJ-N5.7, la unitaria del tramo incompleto y la falla vista.
- [U-N5.3](#u-n5-3) (esta guía): por qué una prueba con base sin su variable queda ignorada (`Skipped`) y no en rojo.
- [U-N6.6](#u-n6-6)<!-- etapa 6 --> (complemento de Entorno), con [T-N6.6.1](#t-n6-6-1)<!-- etapa 6 --> (el guion `ci.sh`, su código de salida y la protección de la rama) y [T-N6.6.2](#t-n6-6-2)<!-- etapa 6 --> (el workflow `ci.yml` y su filtro de rutas). El pipeline es de ese capítulo; éste decide qué corre en él.
- [T-N1.1.2](#t-n1-1-2)<!-- etapa 6 --> (guía 1): qué es una solución y cómo nombra a sus proyectos.
- Para la parte de la spec, [U-N8.4](#u-n8-4)<!-- etapa 6 --> (guía 5), que se lee después.

**Ejemplo base: EJ-N5.12, las suites que corre la CI.** Atraviesa el capítulo: [T-N5.8.1](#t-n5-8-1) usa su solución de suites, su archivo de Compose y su corrida en verde; [T-N5.8.2](#t-n5-8-2), su rojo provocado.
- **Estado:** AC. La parte de CI está construida y corrida en el equipo el 2026-12-09: un verde, un rojo provocado y una corrida de sólo unitarias. La corrida en GitHub se captura con la publicación del repositorio de guías. La parte de la matriz (criterio de la spec → prueba), compartida con EJ-N8.9: está en EJ-N8.9 (AC, guía 5), corrido el 2026-12-09, y se presenta en [U-N8.4](#u-n8-4)<!-- etapa 6 -->.
- **Qué demuestra:** que un solo paso de pruebas corre dos suites, las unitarias (sin base) y las que piden PostgreSQL con PostGIS; que las separa la categoría de NUnit, no el guion; y que una regla rota a propósito deja el paso en rojo con el nombre de la prueba que la encontró, mientras la otra suite sigue en verde.
- **Precondiciones:** Docker con Compose; no hace falta .NET en el equipo, porque compila y prueba el contenedor del SDK. Acceso a Docker Hub, a mcr.microsoft.com y a nuget.org la primera vez; unos 4 GB de memoria libres. El repositorio de guías entero: EJ-N5.12 no tiene código propio, nombra por su ruta los proyectos de pruebas de EJ-N5.7 y de EJ-N5.8 y usa el `ci.sh` de EJ-N6.15.
- **Resultado esperado:** sin cambios, 10 pruebas con base y 2 unitarias en verde, `CI: VERDE` y código 0; con la regla rota, `Un_tramo_sin_codigo_esta_incompleto` en rojo y la otra unitaria en verde, `CI: ROJO en el paso 4 (pruebas)` y código 4; sólo unitarias, 2 en verde y código 0.
- **Dónde:** `Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/` del repositorio de guías, con `README.md`, `EJ-N5.12-Suites-En-CI.slnx`, `compose.suites.yaml` y `SALIDA.md` (corridas del 2026-12-09 y del 2026-12-10)<!-- etapa 6: revisión del commit de EJ-N5.12 -->.
- **Las corridas:** las que muestra este capítulo son las del 2026-12-10 (`SALIDA.md` §5), con EJ-N5.7 de dos pruebas ([T-N5.2.1](#t-n5-2-1)). Las del 2026-12-09 (§1 a §3) quedan en `SALIDA.md` como lo que pasó: EJ-N5.7 tenía entonces una tercera prueba, `Un_tramo_sin_codigo_no_tiene_ruta`, que pasaba siempre, y [T-N5.8.2](#t-n5-8-2) usa ese rojo para mostrar un falso verde.
- **Entorno de las salidas de este capítulo:** el de EJ-N6.15. Docker Engine 29.10.1 y Docker Compose v5.8.1; `postgis/postgis:18-3.7`, digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, que dice PostgreSQL 18.7 y PostGIS 3.7.0; `mcr.microsoft.com/dotnet/sdk:10.0.403`, digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`; paquetes del `Directory.Packages.props` de la raíz: NUnit 4.3.2, NUnit3TestAdapter 5.0.0 y Microsoft.NET.Test.Sdk 17.14.0. Desde aquí se dice «el entorno de EJ-N5.12».

```mermaid
flowchart LR
  subgraph SOL["EJ-N5.12-Suites-En-CI.slnx"]
    U["unitarias<br/>EJ-N5.7<br/>sin categoría"]
    B["con base<br/>EJ-N5.8<br/>Category Base"]
  end
  E["E2E<br/>EJ-N5.11<br/>Category E2E"]
  T["variante Testcontainers<br/>Category Testcontainers"]
  F{"filtro del paso 4<br/>Category!=E2E y Category!=Testcontainers"}
  U --> F
  B --> F
  T -. "afuera" .-> F
  E -. "no está en la solución;<br/>el filtro la dejaría afuera" .-> F
  F --> P4["ci.sh, paso 4<br/>dotnet test"]
  P4 --> X{"código de salida"}
  X -->|"0"| V["verde"]
  X -->|"4"| R["rojo, con el nombre<br/>de la prueba"]
```

**Temas.** [T-N5.8.1 Suites en el pipeline](#t-n5-8-1) · [T-N5.8.2 Pruebas generadas con IA](#t-n5-8-2)

<a id="t-n5-8-1"></a>
### T-N5.8.1 Suites en el pipeline

Marca PPS: opcional (condicionado: CI si se provee) · Escenarios: E4 · Ejemplos: EJ-N5.12 (AC, parte de CI corrida; ver la apertura); EJ-N6.15 (AC, complemento de Entorno: ver [T-N6.6.1](#t-n6-6-1)<!-- etapa 6 -->); EJ-N6.13 (E, complemento de Entorno: ver [T-N6.6.2](#t-n6-6-2)<!-- etapa 6 -->), de contraste

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir qué suites de pruebas corre la CI en cada integración y cuáles deja afuera, a separarlas por categoría sin tocar el código de las pruebas ni el guion de la CI, y a leer en la salida que cada suite corrió de verdad y no se salteó.

**Qué se necesita.** Las pruebas de EJ-N5.7 ([T-N5.2.1](#t-n5-2-1)) y de EJ-N5.8 ([U-N5.4](#u-n5-4)), y el guion `ci.sh` de EJ-N6.15 ([T-N6.6.1](#t-n6-6-1)<!-- etapa 6 -->).

La CI de [U-N6.6](#u-n6-6)<!-- etapa 6 --> corre, en cada PR, las pruebas de una sola solución: la de EJ-N5.8. Las unitarias del tramo, que son las más baratas, no estaban. Esta sección suma las dos suites en un solo paso de pruebas y deja escrito, con un filtro de categorías, qué no corre ahí y por qué: las de navegador y la variante que levanta su propia base. No escribe otro pipeline: usa el mismo guion, con un archivo de Compose más. Lo que gana el lector es una regla para decidir, con cada prueba nueva, si entra al paso de la CI, y una forma de comprobar en la salida que entró.

#### 2. Definición

**¿Cómo sé que cada integración deja las pruebas en verde sin correrlas a mano?**

**Respuesta: porque el paso de pruebas de la CI corre, en cada integración, todas las suites que pueden correr ahí, y su código de salida pone el cambio en verde o en rojo.**

Una **suite** es un conjunto de pruebas que se corre junto porque necesita lo mismo: las unitarias no necesitan nada; las de base, PostgreSQL con PostGIS levantado; las de punta a punta (E2E), un navegador y el sistema entero. La guía 2 es dueña de qué suites corren en cada integración y de cómo se separan; dónde está escrito el pipeline y cuándo corre es del complemento de Entorno<!-- etapa 6: ART §5.2.1, «U-N5.8 en la guía 2»; ART §4.3, «qué suites corren en cada integración» -->. Resuelve el «verde» que no dice nada: si la CI corre una sola suite, un cambio que rompe una regla de otra suite entra a `main` en verde. **Qué no es:** no es el pipeline ni el workflow, que dicen cuándo corre y en qué máquina ([U-N6.6](#u-n6-6)<!-- etapa 6 -->); tampoco es correr «todo lo que haya»: una suite que pide lo que la máquina de la CI no tiene (un navegador, el socket de Docker) falla por el entorno, no por el código, o se saltea sin avisar. Y no es la protección de la rama, que es lo que convierte el rojo en un bloqueo del merge ([T-N6.6.1](#t-n6-6-1)<!-- etapa 6 -->): la guía E2E de Lab-Documentos lo dice así: «Que la CI corra no impide nada por sí solo» (`Beginner-Guide.md` §8.4).

**¿Cómo le digo al paso de pruebas qué dejar afuera, sin borrar pruebas ni cambiar el guion?**

**Respuesta: con una categoría en cada prueba que pide algo especial, y un filtro por categoría en el paso.**

En NUnit, `[Category("…")]` le pone un rótulo a una prueba o a una clase entera: «`CategoryAttribute` provides a way to group tests into categories», y las categorías sirven «to include or exclude specific groups of tests when running from the command line» (documentación de NUnit, *Category*). `dotnet test --filter` elige por ese rótulo: para NUnit admite la propiedad `Category`, los operadores `=` y `!=`, y `&` para «y» (Microsoft Learn, *Run selected unit tests*). El criterio de esta guía: **la prueba que no pide nada no lleva categoría; la que pide algo, sí**, una por lo que pide (`Base`, `E2E`, `Testcontainers`). Así una unitaria nueva entra sola al paso de la CI, y lo que hay que acordarse de rotular es lo caro. El filtro de EJ-N5.12 es `Category!=E2E&Category!=Testcontainers`: corre las que no tienen categoría y las de `Base`, y deja afuera las otras dos. Resuelve que la decisión de qué corre quede escrita en un solo lugar, y que el código de las pruebas no cambie según dónde se corre. **Qué no es:** no es ignorar una prueba (`[Ignore]`, `Assert.Ignore`): la prueba ignorada se cuenta como `Skipped` en cada corrida, y la que el filtro deja afuera ni siquiera se descubre. Tampoco es la única forma de separar: el laboratorio Lab-E2E separa por **proyecto**, un `dotnet test` por proyecto de pruebas en su `ci.yml` (EJ-N6.13, parte 4). Las dos sirven; la categoría permite que un mismo proyecto tenga pruebas de dos suites, como EJ-N5.8 con su variante de Testcontainers.

Tres términos de apoyo. **Suite:** el conjunto de pruebas que se corre junto porque necesita lo mismo. **Categoría:** el rótulo de NUnit que agrupa pruebas para elegirlas o dejarlas afuera. **Filtro de pruebas:** la expresión que recibe `dotnet test --filter` (o su propiedad de MSBuild, `VSTestTestCaseFilter`) para correr sólo las pruebas que cumplen la condición. **MSBuild**, que aparece en la parte 4, es el motor que compila y prueba los proyectos detrás de `dotnet build` y `dotnet test`.

El artefacto de esta sección, un paso de pruebas que corre las suites del caso y deja afuera lo que no puede correr ahí, es el que necesita la sección siguiente: antes de sumar a esa suite una prueba que no escribiste vos, ¿cómo sabés que protege algo? ([T-N5.8.2](#t-n5-8-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | La demostración desde cero, aplicada a cada integración: el paso de pruebas levanta una base nueva y corre las dos suites, sin pasos a mano, en una máquina que nunca tuvo el sistema | C3: en el compromiso (las 60 horas mínimas) la CI es opcional y el Plan pide «pruebas locales» mientras el entorno de CI esté «a confirmar»<!-- etapa 6: PA:L466 -->; el mismo guion, con las mismas variables, corre en el equipo antes de integrar. En los Bloques 1 y 2, las pruebas de las demás cuentas (EJ-N5.13, [T-N5.4.2](#t-n5-4-2)) también llevan `Base`, pero piden otra base: las cuentas de técnico y de consulta, la capa y la regla de EJ-N9.5, y dos variables más (`ConnectionStrings__TramosPruebasTecnico` y `ConnectionStrings__TramosPruebasConsulta`). No entran al paso de EJ-N5.12 con sólo sumar su proyecto a la solución: sin esas variables quedan `Skipped`, y contra la base de EJ-N5.8, que no tiene la regla de la provincia, el rojo sería del entorno. Para la CI piden un paso propio con su `compose.yaml`, o una base que ya traiga lo de los Bloques |
| E1, E2 | No aplica como escenario propio: la suite corre las pruebas del alta del tramo y del bacheo, que son de [T-N5.2.1](#t-n5-2-1) y de [U-N5.4](#u-n5-4) | — |
| E3 | No aplica: la edición desde QGIS se prueba por SQL en [T-N5.4.2](#t-n5-4-2); aquí sólo corre, con `Base` | — |
| E5, E6 | No aplica: la app de campo es de la guía 7 | C2 (criterio de esta guía): las pruebas de los ViewModel del cliente móvil son unitarias y entrarían sin categoría; las de Appium, la herramienta que maneja la app desde afuera, como una persona, piden un emulador y llevarían la suya ([T-N5.5.3](#t-n5-5-3)) |
| E7 | No aplica como escenario del tema: la rutina de ramas y PR, con el check obligatorio, es de [U-N6.6](#u-n6-6)<!-- etapa 6 --> | — |

En C1 hay diferencia. En la línea B, las suites corren las pruebas que salen de la historia y de la tarea 8 del Plan ([U-N5.6](#u-n5-6)). En la línea C, el mismo paso corre además las pruebas trazadas a los criterios de la spec, y cada prueba generada entra después de verla en rojo ([T-N5.8.2](#t-n5-8-2)); la matriz que dice qué criterio cubre cada prueba es de [U-N8.4](#u-n8-4)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

El paso del caso conducido es el cierre del compromiso (incremento I5, E4) aplicado a cada integración. Entran las dos suites que ya existen, la de EJ-N5.7 y la de EJ-N5.8, y el guion de EJ-N6.15; sale un paso de pruebas que corre las dos en cada cambio y una salida donde se lee qué corrió.

**EJ-N5.12 (ver la apertura).** Esta sección usa sus dos archivos y sus corridas 1 y 3.

**Los dos archivos que se escriben a mano.** No hay código de pruebas nuevo. La solución de las suites nombra los dos proyectos de pruebas por su ruta, sin copiarlos:

`Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/EJ-N5.12-Suites-En-CI.slnx`

```xml
<!--
  EJ-N5.12 · Las suites que corre la CI. Sólo nombra proyectos de pruebas de otros ejemplos, por ruta relativa: no hay
  código aquí. Las rutas valen desde esta carpeta y desde la de EJ-N5.8, que está al lado (ver compose.suites.yaml).
-->
<Solution>
  <Folder Name="/unitarias/">
    <!-- Sin categoría: no piden base ni navegador. -->
    <Project Path="../EJ-N5.7-Tramo-Incompleto/tests/EJ-N5.7.Tramos.Domain.UnitTests/EJ-N5.7.Tramos.Domain.UnitTests.csproj" />
  </Folder>
  <Folder Name="/con-base/">
    <!-- [Category("Base")]: piden PostgreSQL con PostGIS y leen ConnectionStrings__TramosPruebas. -->
    <Project Path="../EJ-N5.8-PostGIS-Cuenta-App/tests/EJ-N5.8.Tramos.PostGIS.Tests/EJ-N5.8.Tramos.PostGIS.Tests.csproj" />
  </Folder>
</Solution>
```

El guion de [T-N6.6.1](#t-n6-6-1)<!-- etapa 6 --> prueba una solución con nombre fijo, la de EJ-N5.8, y acepta la variable `COMPOSE_FILE`: los archivos de Compose que usa, separados por «:», relativos a la carpeta de EJ-N5.8. EJ-N5.12 no cambia el guion: le suma un archivo de Compose que modifica sólo el servicio `pruebas`.

`Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/compose.suites.yaml`

```yaml
# EJ-N5.12 · Qué suites corre la CI y cuáles deja afuera. Es un archivo de Compose que se suma al de EJ-N5.8: no es un
# pipeline propio. Los pasos (base nueva, restaurar, compilar, probar, bajar todo) son los de
# Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh, que se corre así, desde la raíz del repositorio:
#
#   COMPOSE_FILE=compose.yaml:../EJ-N5.12-Suites-En-CI/compose.suites.yaml bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh
#
# (COMPOSE_FILE lleva las rutas relativas a la carpeta de EJ-N5.8, como dice ci.sh.)
# Este archivo cambia sólo dos cosas del servicio «pruebas»; lo demás queda como en el compose.yaml de EJ-N5.8.

services:
  pruebas:
    volumes:
      # 1. Qué proyectos: ci.sh prueba la solución de EJ-N5.8 por su nombre. En ese lugar, y sólo dentro del contenedor,
      #    se pone la solución de las suites (unitarias + con base). En el disco no cambia nada.
      - ../EJ-N5.12-Suites-En-CI/EJ-N5.12-Suites-En-CI.slnx:/repo/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/EJ-N5.8-PostGIS-Cuenta-App.slnx:ro
    environment:
      # 2. Qué categorías NO corren en este paso. Es el filtro de «dotnet test --filter», como propiedad de MSBuild
      #    (MSBuild lee las variables de entorno como propiedades).
      #    - E2E: piden un navegador; van en otro paso.
      #    - Testcontainers: la variante que levanta su propia base desde la prueba; pide el socket de Docker.
      #    Las unitarias (sin categoría) y las de [Category("Base")] corren.
      VSTestTestCaseFilter: "Category!=E2E&Category!=Testcontainers"
```

Dos cosas de este archivo necesitan una línea cada una. La primera: Compose puede montar un archivo del equipo en el lugar de otro, sólo dentro del contenedor; así el guion encuentra, con el nombre que busca, la solución de las suites. La segunda: el guion corre `dotnet test` sin `--filter`, y el filtro le llega como variable de entorno. `VSTestTestCaseFilter` es la propiedad de MSBuild que el paso de pruebas usa como su filtro (en el repositorio de la plataforma de pruebas, `Microsoft.TestPlatform.targets` la pasa como `VSTestTestCaseFilter="$(VSTestTestCaseFilter)"`), y MSBuild toma las variables de entorno como propiedades: «All environment variables that are valid MSBuild property names are available to the MSBuild project file as properties» (Microsoft Learn, *Use environment variables in a build*). Que el filtro llegó se ve en la salida, más abajo.

**La corrida en verde.** Desde la raíz del repositorio:

```bash
COMPOSE_FILE=compose.yaml:../EJ-N5.12-Suites-En-CI/compose.suites.yaml \
  bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh
echo $?
```

El tramo del paso 4 (la salida completa, con los pasos 0 a 5, está en `SALIDA.md` §5a):

```text
==> 4. Correr las pruebas contra la base
Test run for /tmp/artefactos/bin/EJ-N5.8.Tramos.PostGIS.Tests/debug/Tramos.PostGIS.Tests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.
NUnit Adapter 5.0.0.0: Test execution started
Running selected tests in /tmp/artefactos/bin/EJ-N5.8.Tramos.PostGIS.Tests/debug/Tramos.PostGIS.Tests.dll
   NUnit3TestExecutor discovered 10 of 10 NUnit test cases using Current Discovery mode, Non-Explicit run
…
Test Run Successful.
Total tests: 10
     Passed: 10
 Total time: 5.1718 Seconds
Test run for /tmp/artefactos/bin/EJ-N5.7.Tramos.Domain.UnitTests/debug/Tramos.Domain.UnitTests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.
NUnit Adapter 5.0.0.0: Test execution started
Running selected tests in /tmp/artefactos/bin/EJ-N5.7.Tramos.Domain.UnitTests/debug/Tramos.Domain.UnitTests.dll
   NUnit3TestExecutor discovered 2 of 2 NUnit test cases using Current Discovery mode, Non-Explicit run
NUnit Adapter 5.0.0.0: Test execution complete
  Passed Un_tramo_con_codigo_no_esta_incompleto [172 ms]
  Passed Un_tramo_sin_codigo_esta_incompleto [< 1 ms]

Test Run Successful.
Total tests: 2
     Passed: 2
 Total time: 0.7635 Seconds
CI: VERDE
```

Y el último renglón, después del paso 5, es `0`. Qué leer en esta salida:
- **Dos suites, dos `Test run for`.** Corrió el proyecto con base (`Total tests: 10`) y el unitario (`Total tests: 2`). En el paso 3, la compilación muestra los seis proyectos: los dos de pruebas y los cuatro que referencian.
- **El filtro llegó.** `Running selected tests` y `discovered 10 of 10`. La misma suite, en la salida de EJ-N6.15, sin el filtro, dice `Running all tests in …`, `discovered 10 of 11` y muestra la variante de Testcontainers como `Skipped`. Con el filtro, esa variante no se descubre: no aparece ni como salteada.
- **Nada salteado.** Ninguna línea `Skipped`. Si la variable `ConnectionStrings__TramosPruebas` no llegara, las 10 de base quedarían `Skipped` y el paso podría terminar sin rojo ([U-N5.3](#u-n5-3)): por eso se leen los totales, no sólo `CI: VERDE`.

**Sólo las unitarias, sin base.** La misma solución sirve para la corrida más barata, la que un integrante hace antes de cada commit. Desde la raíz del repositorio, en el contenedor del SDK:

```bash
docker run --rm -v "$PWD":/repo:ro -w /repo/Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 \
  dotnet test EJ-N5.12-Suites-En-CI.slnx --filter "Category!=Base&Category!=E2E&Category!=Testcontainers" \
    --artifacts-path /tmp/artefactos
echo $?
```

El tramo que importa (la salida completa está en `SALIDA.md` §5c):

```text
Passed!  - Failed:     0, Passed:     2, Skipped:     0, Total:     2, Duration: 4 ms - Tramos.Domain.UnitTests.dll (net10.0)
…
No test matches the given testcase filter `Category!=Base&Category!=E2E&Category!=Testcontainers` in /tmp/artefactos/bin/EJ-N5.8.Tramos.PostGIS.Tests/debug/Tramos.PostGIS.Tests.dll

0
```

En el proyecto con base ninguna prueba coincide con el filtro; en el unitario, 2 en verde. Los dos proyectos se prueban en paralelo, y el orden de sus líneas cambia de una corrida a otra. El filtro con `Base` agregado es el de la CI más una exclusión: las suites son las mismas, y lo que cambia es cuántas corren.

**La suite E2E.** EJ-N5.11 ([T-N5.5.1](#t-n5-5-1)) tiene su prueba de navegador con `[Category("E2E")]`, pero su proyecto no está en la solución de las suites: necesita el sistema levantado y el navegador, que este paso no tiene. Si se sumara, el filtro la dejaría afuera, y una corrida lo muestra: con una solución que suma el proyecto de EJ-N5.11, sin base ni navegador y con el filtro de arriba, `dotnet test` dice `No test matches the given testcase filter `Category!=Base&Category!=E2E&Category!=Testcontainers` in /tmp/artefactos/bin/EJ-N5.11.Tramos.E2E/debug/Tramos.E2E.dll` y sale con 0, aunque el proyecto tiene una prueba, `ElTramoGuardadoSigueEnLaConsulta` (`SALIDA.md` §6). Su lugar es otro paso, o un trabajo aparte, como en EJ-N6.13.

**EJ-N6.13 (E, contraste).** El `ci.yml` de Lab-E2E.WebBlazor, repositorio público, en la revisión `1f02f40` (el paso de abajo es igual en `59399ba`), separa las suites por proyecto y por paso: un paso «Pruebas unitarias», otro «Pruebas de la API», otro para los ViewModel de Android, y las E2E en un trabajo que depende del primero. El paso de las unitarias:

```yaml
      - name: Pruebas unitarias
        # Las reglas de dominio se verifican acá, en milisegundos y sin navegador. Si una regla
        # está rota, la corrida termina antes de gastar un runner con las E2E.
        run: >-
          dotnet test tests/MovilidadUrbana.UnitTests
          --configuration Release --no-build
          --logger "trx;LogFileName=unitarias.trx" --results-directory resultados
```

Qué se buscó para decir que no separa por categoría en la CI: en las revisiones `59399ba` y `1f02f40`, `git grep 'filter'` en `.github/workflows/ci.yml` no devuelve nada, y sus cuatro `dotnet test` nombran un proyecto cada uno (líneas 65, 73, 80 y 97; el de la 97 sólo lista las E2E, con `--list-tests`). Las E2E corren en otro workflow, `e2e.yml`, que `ci.yml` llama con `uses:` (línea 104). En la revisión `1f02f40`, `git grep -n -iE 'filter|Category|LLM|Capturas'` sobre los seis workflows de `.github/workflows/` da una sola línea, la 297 de `e2e.yml`: un `.filter(` de JavaScript sobre los archivos `.trx`, no un filtro de pruebas. Las pruebas de ese repositorio usan categorías en dos casos, `LLM` y `Capturas` (`git grep -nE 'Category|TestCategory|Trait\('` sobre `*.cs`, revisión `1f02f40`), para correrlas a mano con `--filter`, no en la CI. Qué mirar: allí agregar una prueba a un proyecto existente la mete en el paso de ese proyecto; aquí, agregar una prueba sin categoría la mete en el paso de la CI, y una con `Base`, también.

#### 5. Preguntas guía

- Sumás al repositorio una unitaria nueva del bacheo, en un proyecto de pruebas nuevo, sin categoría. ¿Corre en la CI de EJ-N5.12? ¿Qué archivo tenés que tocar para que corra, y cuál no hace falta tocar?
  *Pista:* qué decide cada uno de los dos archivos de EJ-N5.12, en la parte 4.
- La CI de un compañero dice `CI: VERDE` y código 0, pero en el paso 4 aparece `Skipped: 10`. ¿Qué no se probó, y qué faltó en el entorno?
  *Pista:* «Nada salteado», en la parte 4, y el «verde que no corrió» de [U-N5.3](#u-n5-3).
- ¿Cómo comprobás, sólo con la salida, que el filtro de categorías llegó al paso de pruebas?
  *Pista:* las dos líneas que cambian entre la salida de EJ-N5.12 y la de EJ-N6.15, en «El filtro llegó».
- El guion de EJ-N6.15 prueba una solución con nombre fijo, y EJ-N5.12 pone la suya en ese lugar. Si pudieras cambiar el guion, ¿qué dos variables le agregarías para no necesitar ese montaje?
  *Pista:* las dos cosas que cambia `compose.suites.yaml` y las variables opcionales que el guion ya acepta ([T-N6.6.1](#t-n6-6-1)<!-- etapa 6 -->).
- En GitHub, el `ci.yml` de EJ-N6.15 corre sólo si el cambio toca alguna de las rutas de su filtro `paths`. ¿Correría con un cambio sólo en el `Tramo.cs` de EJ-N3.16, que es el que rompe la unitaria de EJ-N5.7? ¿Qué rutas habría que sumar?
  *Pista:* la lista de `paths` y la regla «If at least one path matches…» de [T-N6.6.2](#t-n6-6-2)<!-- etapa 6 -->, y la tabla «De dónde sale cada pieza» del `README.md` de EJ-N5.12.
- ¿Cuándo no aplica? Cuando no hay CI: en el compromiso, con «pruebas locales», el mismo guion con las mismas variables se corre en el equipo antes de integrar. Y no aplica a una suite que pide lo que la máquina no tiene: va en su propio paso.
  *Pista:* la fila E4 de la parte 3 y el segundo bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La CI corre sólo las pruebas con base; las unitarias se corren «cuando alguien se acuerda» | Un paso corre las dos suites; las unitarias entran solas porque no llevan categoría |
| Para dejar afuera las E2E, se les pone `[Ignore]` o se borran de la solución | Llevan `[Category("E2E")]` y el paso las filtra; siguen compilando y se corren en su propio paso |
| El filtro está escrito a mano en cada lugar donde se corren las pruebas, cada vez distinto | El filtro está en un solo archivo, con un comentario que dice por qué queda afuera cada categoría |
| Se lee `CI: VERDE` y nada más | Se leen los totales de cada `Test run for`: cuántas corrieron, cuántas pasaron y ninguna `Skipped` |
| La suite que corre y el filtro de rutas del workflow no coinciden: un cambio en una dependencia de las pruebas no dispara la CI | Cada carpeta de la que dependen las suites está en `paths` |

**Antipatrones.**
- *La categoría al revés.* Rotular las unitarias (`Category=Unit`) y correr «sólo `Unit`»: la prueba nueva que alguien olvida rotular queda afuera sin aviso. Lo que se rotula es lo caro.
- *El verde por omisión.* Una suite que se saltea entera (falta la variable, falta el servicio) deja el paso sin rojo. Si una suite tiene que correr, su ausencia se tiene que ver.
- *Todo en un paso, aunque no se pueda.* Sumar las E2E al paso sin navegador: el rojo dice «no encuentro el navegador», no «se rompió la regla».
- *Una categoría para dos bases distintas.* `Base` dice que la prueba pide una base, no cuál. Las de EJ-N5.13 llevan `Base` y piden las cuentas y la regla de los Bloques: sumadas al paso de EJ-N5.12, sin sus variables quedarían `Skipped`, el verde por omisión de arriba. La categoría separa lo que el paso puede correr; la solución y el Compose dicen contra qué base.

**Puntos clave.**
- La guía 2 decide qué corre; el complemento de Entorno, dónde está escrito y cuándo corre.
- La prueba que no pide nada no lleva categoría; la que pide base, navegador o Docker, sí.
- El filtro deja afuera lo que el paso no puede correr, y se ve en la salida: `Running selected tests`.
- Un verde se lee con sus totales.

#### 7. Anexo

**El archivo de las suites, comentado.** El artefacto de esta sección es `compose.suites.yaml` con su solución de suites. Cada campo, con la pregunta que lo completa:

| Campo | Pregunta que lo completa | En EJ-N5.12 |
| --- | --- | --- |
| La solución de las suites (`.slnx`) | ¿Qué proyectos de pruebas corren en este paso? | El de EJ-N5.7 (unitarias) y el de EJ-N5.8 (con base), por ruta relativa |
| Las carpetas de la solución | ¿A qué suite pertenece cada proyecto, para quien lo lee? | `/unitarias/` y `/con-base/` |
| `services.pruebas.volumes` | ¿Dónde busca la solución el guion, y cómo se la doy sin cambiarlo? | En el lugar de la solución de EJ-N5.8, sólo dentro del contenedor |
| `VSTestTestCaseFilter` | ¿Qué categorías no corren en este paso, y por qué? | `Category!=E2E&Category!=Testcontainers`: piden un navegador y el socket de Docker |
| `COMPOSE_FILE` (al correr) | ¿Qué archivos de Compose usa el guion, en qué orden? | `compose.yaml` de EJ-N5.8 y, después, `compose.suites.yaml` |

**Lista de verificación.**
- [ ] Cada proyecto de pruebas que tiene que correr en la CI está en la solución de las suites.
- [ ] Toda prueba que pide algo más que el SDK lleva su categoría; las unitarias, ninguna.
- [ ] El filtro deja afuera sólo lo que el paso no puede correr, y cada exclusión tiene su motivo escrito.
- [ ] La salida dice `Running selected tests`, y cada `Test run for` tiene sus totales sin `Skipped`.
- [ ] La corrida en rojo provocado nombra la prueba que falla ([T-N5.8.2](#t-n5-8-2)).
- [ ] El filtro `paths` del workflow incluye las carpetas de las que dependen las suites.

**Fuentes.** EJ-N5.12, `Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/` del repositorio de guías (`README.md`, `EJ-N5.12-Suites-En-CI.slnx`, `compose.suites.yaml` y `SALIDA.md` §1, §3, §5 y §6); EJ-N6.15, `Ejemplos/Complementos/Entorno/EJ-N6.15/` (`ci.sh`, `ci.yml` y `SALIDA.md` §1); EJ-N5.8, `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/` (`compose.yaml` y `tests/…/BaseDeLaPrueba.cs`); EJ-N5.11, `Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/tests/EJ-N5.11.Tramos.E2E/AltaDelTramoTests.cs`. Lab-E2E.WebBlazor, repositorio público ([github.com/hdcm-dev/Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor)), revisiones `59399ba` y `1f02f40`: `.github/workflows/ci.yml`. Lab-Documentos, repositorio público ([github.com/hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos)), revisión `82b2fe1`: `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/Beginner-Guide.md` §8.3 y §8.4. Consultadas el 2026-12-09: [Microsoft Learn, *Run selected unit tests*](https://learn.microsoft.com/en-us/dotnet/core/testing/selective-unit-tests) (actualizada el 2026-11-06); [NUnit, *Category*](https://docs.nunit.org/articles/nunit/writing-tests/attributes/category.html); [Microsoft Learn, *Use environment variables in a build*](https://learn.microsoft.com/visualstudio/msbuild/how-to-use-environment-variables-in-a-build); [microsoft/vstest, `src/Microsoft.TestPlatform.Build/Microsoft.TestPlatform.targets`, revisión `7ab575f`](https://github.com/microsoft/vstest/blob/7ab575f499a19faa2b96fcaa2610c7e38cd29eca/src/Microsoft.TestPlatform.Build/Microsoft.TestPlatform.targets#L54) (líneas 54 y 91).

<a id="t-n5-8-2"></a>
### T-N5.8.2 Pruebas generadas con IA

Marca PPS: opcional (condicionado: CI si se provee) · sin fuente en el Plan (en la línea C, donde se aplica a cada prueba generada) · Escenarios: E4 · Ejemplos: EJ-N5.12 (ver la apertura; aquí, su rojo provocado)

#### 1. Resumen ejecutivo

**Qué se aprende.** A no aceptar una prueba que no escribiste vos, en especial una generada con un asistente de IA, sin haberla visto en rojo por la razón que dice su nombre; y a hacerlo con un procedimiento corto: romper a propósito la regla que la prueba dice proteger, correr la suite, leer el rojo, volver al verde.

**Qué se necesita.** La suite en el paso de la CI ([T-N5.8.1](#t-n5-8-1)) y la falla vista de [T-N5.2.1](#t-n5-2-1).

Un asistente de IA escribe pruebas rápido, y una prueba en verde se ve igual venga de donde venga. Lo que no se ve en el verde es si la prueba protege algo: una prueba que nunca falla, por ejemplo porque compara el resultado con lo que el código ya devuelve, o porque no comprueba nada, pasa en cada corrida y no detiene ningún error. Esta sección toma la regla de la guía, «escribir, ver en rojo, corregir», y la vuelve condición de entrada para toda prueba generada. El ejemplo es el rojo provocado de EJ-N5.12: una línea cambiada en la regla del tramo, una prueba en rojo con su nombre, y el resto de la suite en verde.

#### 2. Definición

**Pregunta: la de [T-N5.8.1](#t-n5-8-1)**, ¿cómo sé que cada integración deja las pruebas en verde sin correrlas a mano?, ahora sobre una prueba que no escribiste vos: ¿ese verde dice algo?

**Respuesta: una prueba generada con IA entra a la suite sólo después de haberla visto fallar cuando se rompe, a propósito, la regla que dice proteger, y volver al verde cuando se repone.**

Es **criterio de esta guía**, el mismo que la guía aplica a toda prueba ([T-N5.2.1](#t-n5-2-1): se le cree al verde «viéndola en rojo una vez»), con una diferencia de origen: la prueba que se escribe antes que el código, como en la línea C ([U-N8.3](#u-n8-3)<!-- etapa 6 -->), nace en rojo; la que se escribe con el código, como en la línea B, o la que genera un asistente sobre código que ya funciona, si pasa, nace en verde, y el rojo hay que provocarlo. El temario de SDD que la guía 5 sigue pone la generación de pruebas dentro de «Testing asistido por IA»<!-- etapa 6: ISDD L434-L442; ART §5.2.1, tabla «Las pruebas por línea», fila «Ver la prueba en rojo» -->; esta sección dice con qué condición se acepta lo que se genera. Resuelve el falso verde: la prueba que pasa porque no puede fallar. **Qué no es:** no es desconfiar de la IA para escribir pruebas, ni prohibirla: la condición es la misma para cualquier prueba ajena. No es revisar el código de la prueba a ojo, que no muestra si la aserción mira lo que el nombre dice. Tampoco es medir cobertura: una prueba que recorre la regla sin comprobar su salida suma cobertura y no falla nunca. Y no es la matriz criterio → prueba de la spec, que dice **qué** criterio cubre cada prueba ([U-N8.4](#u-n8-4)<!-- etapa 6 -->); esta sección dice si la prueba, una vez trazada, lo comprueba.

Dos términos de apoyo. **Rojo provocado:** la falla que se causa a propósito, con un cambio chico en el código bajo prueba, para ver que la prueba la detecta. **Falso verde:** una prueba que pasa aunque la regla que dice proteger esté rota.

El artefacto de esta sección es la prueba aceptada con su rojo registrado: el cambio que la puso en rojo y el mensaje que dio. En la línea C, la guía 5 lo usa para cada fila de la matriz.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | Lo que corre la CI en la demostración desde cero son pruebas que se vieron fallar: un verde en otra computadora significa algo | C1: en B, la prueba se escribe con el código y el rojo se provoca ([T-N5.2.1](#t-n5-2-1)); en C, la prueba escrita antes que el código nace en rojo ([U-N8.3](#u-n8-3)<!-- etapa 6 -->), y la que genera el asistente sobre código que ya anda nace en verde: el rojo se provoca antes de aceptarla. C3: igual en el compromiso y en los Bloques |
| E1 a E3, E5 a E7 | No aplica como escenario propio: el procedimiento vale para la prueba de cualquier escenario, y cada escenario tiene su sección de pruebas en esta guía | — |

#### 4. Ejemplos concretos

El paso del caso conducido es el de [T-N5.8.1](#t-n5-8-1), con una pregunta más: antes de aceptar una prueba en la suite, ¿la vimos en rojo? Entra la suite en verde; sale la misma suite con el rojo de cada prueba registrado.

**EJ-N5.12, el rojo provocado (corrida 5b; ver la apertura).** Demuestra el procedimiento sobre la unitaria `Un_tramo_sin_codigo_esta_incompleto` de EJ-N5.7. No corre ningún modelo de IA: el procedimiento es el mismo venga la prueba de donde venga, y lo que cambia con una prueba generada es que no se puede saltear.

**Paso 1: romper la regla que la prueba dice proteger.** La prueba dice «un tramo sin código está incompleto». La regla vive en el `Tramo` del dominio (EJ-N3.16), que es el que usan las unitarias de EJ-N5.7. Se cambia una línea en el árbol de trabajo, sin commit (el paso 4 la repone):

```diff
--- a/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs
+++ b/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs
@@ -25,7 +25,7 @@
 
     public decimal LongitudKm => ProgresivaDestinoKm - ProgresivaOrigenKm;
 
-    public bool EstaIncompleto => Codigo is null;
+    public bool EstaIncompleto => false;
 
     /// <summary>
     /// La progresiva más grande que admite el diccionario de datos v1: precisión 9,3, es decir, hasta
```

Desde la raíz del repositorio, la orden que hace ese cambio es la que usó [T-N5.2.1](#t-n5-2-1):

```bash
sed -i 's/public bool EstaIncompleto => Codigo is null;/public bool EstaIncompleto => false;/' \
  Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs
```

El cambio compila: el rojo, si aparece, no lo pone el compilador.

**Paso 2: correr la misma suite, con la misma orden.**

```bash
COMPOSE_FILE=compose.yaml:../EJ-N5.12-Suites-En-CI/compose.suites.yaml \
  bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh
echo $?
```

El tramo de la suite unitaria (la salida completa está en `SALIDA.md` §5b; la corrida se hizo sobre una copia del repositorio, con las mismas rutas y órdenes):

```text
   NUnit3TestExecutor discovered 2 of 2 NUnit test cases using Current Discovery mode, Non-Explicit run
NUnit Adapter 5.0.0.0: Test execution complete
  Passed Un_tramo_con_codigo_no_esta_incompleto [4 ms]
  Failed Un_tramo_sin_codigo_esta_incompleto [18 ms]
  Error Message:
     Assert.That(tramo.EstaIncompleto, Is.True)
  Expected: True
  But was:  False

  Stack Trace:
     at Tramos.Domain.UnitTests.TramoIncompletoTests.Un_tramo_sin_codigo_esta_incompleto() in /repo/Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/tests/EJ-N5.7.Tramos.Domain.UnitTests/TramoIncompletoTests.cs:line 19
…
Total tests: 2
     Passed: 1
     Failed: 1
Test Run Failed.
 Total time: 0.5247 Seconds
CI: ROJO en el paso 4 (pruebas)
```

Y el último renglón, después del paso 5, es `4`.

**Paso 3: leer el rojo.** Tres preguntas, y las tres tienen respuesta en la salida:
- *¿Falla la prueba que dice proteger esa regla?* Sí: `Un_tramo_sin_codigo_esta_incompleto`, y sólo ésa.
- *¿Falla por la razón de su nombre?* Sí: `Expected: True` y `But was: False` sobre `tramo.EstaIncompleto`. No es una excepción ni un error de compilación.
- *¿El resto de la suite sigue en verde?* Sí, y cada verde se lee. Las 10 con base (`Total tests: 10`, `Passed: 10`) no usan el `Domain` de EJ-N3.16. `Un_tramo_con_codigo_no_esta_incompleto` mira el otro lado de la regla: con código, la regla rota da lo mismo que la buena. En la primera corrida (`SALIDA.md` §2), EJ-N5.7 tenía una tercera prueba, `Un_tramo_sin_codigo_no_tiene_ruta`, y siguió en verde con la regla rota por otra razón: no miraba la regla, nunca se la había visto en rojo y pasaba siempre. Era un falso verde real, en la misma suite, y por eso salió de EJ-N5.7 ([T-N5.2.1](#t-n5-2-1)). La falla dice qué suite la encontró.

El paso 4 terminó en rojo, `ci.sh` dijo `CI: ROJO en el paso 4 (pruebas)` y salió con 4: con la protección de la rama de [T-N6.6.1](#t-n6-6-1)<!-- etapa 6 -->, ese código bloquearía el merge. En GitHub, SIN VERIFICAR: se captura con la publicación del repositorio.

**Paso 4: volver al verde.**

```bash
git restore Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs
```

El árbol queda como en la corrida 5a (`SALIDA.md` §5a), la del verde de [T-N5.8.1](#t-n5-8-1): 10 con base, 2 unitarias, `CI: VERDE` y `0`. La orden del paso 2 es la que lo comprueba; después del `git restore` no se hizo una corrida aparte.

**Qué se registra al aceptar la prueba.** El cambio que la puso en rojo (el `diff` del paso 1), el mensaje (`Expected: True`, `But was: False`) y la fecha. Si la prueba la generó un asistente, también la herramienta, el modelo y su versión, porque la generación no es determinista: la misma pregunta puede dar otra prueba mañana. El cambio, el mensaje y la fecha van en la celda «Vista en rojo» de la plantilla del caso de prueba de esta guía ([T-N5.6.1](#t-n5-6-1)); quién la escribió y, si fue un asistente, la herramienta, el modelo y la versión, en la celda «Origen».

#### 5. Preguntas guía

- En la primera corrida con la regla rota (`SALIDA.md` §2), `Un_tramo_sin_codigo_no_tiene_ruta` siguió en verde. Si un asistente te la hubiera propuesto para la regla del tramo incompleto, ¿la aceptarías? ¿Qué regla protege, si protege alguna?
  *Pista:* la tercera pregunta del paso 3, y la parte 2 de [T-N5.2.1](#t-n5-2-1): «¿Cómo sé que mi prueba prueba algo?».
- Un asistente te propone esta prueba para la regla del tramo incompleto: `Assert.That(tramo.EstaIncompleto, Is.EqualTo(tramo.EstaIncompleto))`. (ILUSTRATIVO: no se corrió; es un caso para pensar). Si pasara en verde, ¿qué cambio de la regla la pondría en rojo?
  *Pista:* el segundo bloque de la parte 2, «falso verde», y el paso 3 de la parte 4.
- Rompiste la regla y la prueba quedó en rojo, pero el mensaje es una `NullReferenceException` en el constructor. ¿Podés aceptarla?
  *Pista:* la segunda pregunta del paso 3, «¿falla por la razón de su nombre?».
- Con la regla rota, ¿por qué las 10 pruebas con base siguen en verde? ¿Eso es un problema de la suite?
  *Pista:* la tercera pregunta del paso 3 y la solución de las suites de [T-N5.8.1](#t-n5-8-1).
- Si la prueba generada es de base (`[Category("Base")]`), ¿qué rompés para verla en rojo, si la regla vive en el disparador y no en el código?
  *Pista:* las fallas provocadas de [U-N5.4](#u-n5-4): otra cuenta, o la misma cuenta sin su rol.
- ¿Cuándo no aplica? Una prueba que no se puede poner en rojo con un cambio chico del código bajo prueba no está lista para entrar; lo que no aplica es la generación, no la condición.
  *Pista:* la respuesta del primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La generó el asistente y pasa: la subo» | La prueba se vio en rojo con la regla rota y en verde con la regla repuesta, y el cambio está registrado |
| El rojo se provoca borrando la clase entera o cambiando la firma: falla la compilación | El rojo se provoca con un cambio chico que compila, en la regla que la prueba nombra |
| Se acepta cualquier rojo | El rojo es el de la aserción, con el valor esperado y el obtenido de la regla |
| Se rompe la regla y no se mira el resto | Se comprueba que fallan sólo las pruebas de esa regla |

**Antipatrones.**
- *La prueba espejo.* La aserción compara el resultado con el mismo código que lo produce, o con lo que el código devuelve hoy: pasa siempre.
- *El rojo que no se revierte.* La regla rota queda en la rama y entra con el PR. Siempre `git restore` y una corrida en verde después.
- *Aceptar en lote.* Veinte pruebas generadas y un solo rojo provocado para todas: cada prueba se ve fallar por su regla.

**Puntos clave.**
- Una prueba generada sobre código que ya anda, si pasa, nace en verde: el rojo hay que provocarlo.
- El rojo vale si falla la prueba que nombra la regla, por la razón de su nombre, y nada más.
- Se registra el cambio, el mensaje y, si la generó un asistente, la herramienta, el modelo y la versión.

#### 7. Anexo

**El registro de la prueba aceptada, comentado.** No tiene archivo propio: las respuestas de la tabla se escriben en la plantilla del caso de prueba, que se presenta en [T-N5.6.1](#t-n5-6-1): la fila «Origen», en su celda «Origen», y las demás, en la celda «Vista en rojo». Aquí se completa así:

| Campo | Pregunta que lo completa | En EJ-N5.12 |
| --- | --- | --- |
| Prueba | ¿Qué prueba se aceptó? | `Un_tramo_sin_codigo_esta_incompleto` (EJ-N5.7) |
| Regla que protege | ¿Qué regla dice su nombre? | Un tramo sin código está incompleto |
| Cambio que la pone en rojo | ¿Qué línea cambiaste, y compila? | `EstaIncompleto => false;` en `Tramo.cs` de EJ-N3.16; compila |
| Rojo visto | ¿Qué dijo la salida? | `Expected: True`, `But was: False`; `CI: ROJO en el paso 4 (pruebas)`, código 4 |
| Lo demás de la suite | ¿Qué siguió en verde? | La otra unitaria, `Un_tramo_con_codigo_no_esta_incompleto`, que mira el otro lado de la regla, y las 10 con base (`SALIDA.md` §5b). En la primera corrida (§2), también `Un_tramo_sin_codigo_no_tiene_ruta`, que pasaba porque no miraba la regla y salió de EJ-N5.7 ([T-N5.2.1](#t-n5-2-1)) |
| Origen | ¿Quién la escribió: una persona, o qué herramienta, modelo y versión, y cuándo? | La de EJ-N5.7 ([T-N5.2.1](#t-n5-2-1)); en esta guía no se generó ninguna prueba con un modelo |
| Vuelta al verde | ¿Se repuso la regla y se corrió otra vez? | `git restore` y la corrida 5a de EJ-N5.12 |

**Lista de verificación.**
- [ ] La prueba se vio en rojo con un cambio chico, que compila, en la regla que nombra.
- [ ] El rojo es el de su aserción, con el valor esperado y el obtenido.
- [ ] Con ese cambio falla sólo esa prueba, o las de esa regla.
- [ ] La regla se repuso y la suite volvió al verde.
- [ ] Si la generó un asistente, quedaron la herramienta, el modelo, la versión y la fecha.

**Fuentes.** EJ-N5.12, `Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/SALIDA.md` §2 (corrida del 2026-12-09) y §5b (2026-12-10); EJ-N5.7, `Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/tests/EJ-N5.7.Tramos.Domain.UnitTests/TramoIncompletoTests.cs`; EJ-N3.16, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs`, del repositorio de guías.
