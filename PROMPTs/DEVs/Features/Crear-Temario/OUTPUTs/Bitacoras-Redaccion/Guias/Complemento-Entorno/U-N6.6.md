<a id="u-n6-6"></a>
## U-N6.6 Integración continua

Marca PPS: opcional (condicionado: CI si se provee); sube a complementario si el organismo la provee<!-- etapa 6: ART §5.8.1, fila de U-N6.6; PA:L352; PA:L466 -->

**Qué es.** Hasta aquí, las pruebas de la guía 2 corren cuando alguien se acuerda de correrlas: con la base en su contenedor, las órdenes justas y el tiempo de mirar el resultado. Un cambio que parece inocente puede entrar a `main` sin que nadie lo haya probado. Este capítulo pone esas pruebas en un guion con pasos fijos (restaurar, compilar, probar contra una base nueva), cuyo código de salida dice verde o rojo, y en un archivo que le pide a una máquina de GitHub que corra ese guion en cada PR (pull request, el pedido de integrar una rama, [T-N6.1.2](#t-n6-1-2)). El Plan de Trabajo de la PPS (la práctica profesional supervisada) lo pone entre los resultados del esqueleto «CI si se provee», y deja el entorno de CI «a confirmar», con «pruebas locales» mientras tanto<!-- etapa 6: PA:L352; PA:L466 -->: por eso el mismo guion corre en tu equipo y en GitHub.

**Para quién.** El practicante que integra cambios a la rama común con la rutina de ramas y revisión (E7, del problema a las tareas del equipo; [escenarios](#mr-escenarios)<!-- etapa 6 -->), y en primer lugar el perfil A del Plan, el referente de contenedores y base<!-- etapa 6: PA:L352 -->, que es quien arma el guion y el workflow. También el lector de la guía 7 que llega por la compuerta de la app ([U-N13.7](#u-n13-7)<!-- etapa 6 -->). El alcance es el del compromiso, las 60 horas mínimas de la práctica (contexto C3), donde la CI es opcional. El método (contexto C1: desarrollo tradicional, línea B, o SDD, línea C) no cambia el capítulo; en C se puede sumar al mismo workflow la verificación del contrato de la API ([contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Leer y modificar un workflow que compila y prueba en cada PR, y el guion que lo hace correr igual en tu equipo; provocar un rojo con un cambio que compila y ver qué prueba lo detecta. Se comprueba reproduciendo las dos corridas de EJ-N6.15, la verde y la roja, y con la evaluación que pide el temario para esta unidad, «PR en rojo antes del merge»<!-- etapa 6: ART §5.8.1 -->, que se hace en GitHub cuando el repositorio de guías se publique. Ejercita el punto 4 de la definición de terminado del Plan: «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->.

**Qué hay que saber antes.**
- [U-N6.1](#u-n6-1) (este complemento, «Git y ramas cortas»), con [T-N6.1.2](#t-n6-1-2): la rama corta y el PR revisado.
- [U-N6.5](#u-n6-5) (este complemento, «El sistema desde cero con Compose»): `up -d --wait`, `run --rm`, `down -v` y el archivo de variables fuera del repositorio.
- [U-N5.4](#u-n5-4)<!-- etapa 6 --> (guía 2, «Integración contra PostGIS real»): las pruebas de EJ-N5.8, que son las que corre la CI de este capítulo. Qué suites corren en cada integración y cómo se separan es de [U-N5.8](#u-n5-8)<!-- etapa 6 -->, que se lee después: «la guía 2 decide qué corre; esta guía, dónde está escrito y cuándo corre».
- Leer un guion corto de `bash` (variables, funciones, `$?`, `trap`): se da por sabido; ninguna unidad del temario lo enseña.

**Ejemplo base: EJ-N6.15, la integración continua de las pruebas con base.** Atraviesa el capítulo: [T-N6.6.1](#t-n6-6-1) usa su guion `ci.sh` y sus dos corridas, la verde y la roja; [T-N6.6.2](#t-n6-6-2), su workflow `ci.yml`.
- **Estado:** AC, construido y corrido en el equipo el 2026-12-09: un verde y un rojo provocado. La corrida en GitHub (la pestaña Actions y el PR en rojo y en verde) se captura con la publicación del repositorio de guías.
- **Qué demuestra:** que la CI es un guion de pasos fijos que una máquina corre sola, y cuyo código de salida decide verde o rojo; que esos pasos son los mismos en tu equipo y en GitHub (`ci.yml` llama a `ci.sh`); y que un cambio que compila sin avisos queda en rojo cuando rompe lo que la base exige.
- **Precondiciones:** Docker con Compose; no hace falta .NET en el equipo, porque compila y prueba el contenedor del SDK. Acceso a Docker Hub, a mcr.microsoft.com y a nuget.org la primera vez; unos 4 GB de memoria libres. Las pruebas son las de EJ-N5.8 sobre el código de EJ-N3.15, tomadas por su ruta en el repositorio, sin copiarlas.
- **Resultado esperado:** sin cambios, `CI: VERDE` y código 0; con la falla provocada, `CI: ROJO en el paso 4 (pruebas)` y código 4. Al final no queda ningún contenedor ni volumen del proyecto `guias-ci`.
- **Dónde:** `Ejemplos/Complementos/Entorno/EJ-N6.15/` del repositorio de guías, con `README.md`, `ci.sh`, `ci.yml` y `SALIDA.md`; lo que se prueba está en la revisión `8c097dc`.
- **Entorno de las salidas de este capítulo:** Docker Engine 29.10.1 y Docker Compose v5.8.1; `postgis/postgis:18-3.7`, digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (el mismo de EJ-N6.11), con PostgreSQL 18.7 y PostGIS 3.7.0; `mcr.microsoft.com/dotnet/sdk:10.0.403`, digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`. Desde aquí se dice «las de EJ-N6.15».

```mermaid
flowchart LR
  PR["PR o push a main<br/>que toca lo que se prueba"] --> W["ci.yml<br/>(.github/workflows/)"]
  W --> R["runner ubuntu-latest<br/>máquina nueva"]
  R --> S["ci.sh"]
  YO["tu equipo:<br/>bash …/ci.sh"] --> S
  S --> P0["0 versiones"] --> P1["1 base nueva<br/>up -d --wait db"] --> P2["2 restore"] --> P3["3 build"] --> P4["4 test"]
  P4 --> X{"código de salida"}
  X -->|"0"| V["verde"]
  X -->|"otro"| RO["rojo"]
  S -. "siempre, al salir" .-> P5["5 down -v"]
```

**Temas.** [T-N6.6.1 Qué es CI](#t-n6-6-1) · [T-N6.6.2 Anatomía de un workflow](#t-n6-6-2)

<a id="t-n6-6-1"></a>
### T-N6.6.1 Qué es CI

Marca PPS: opcional (condicionado: CI si se provee) · Escenarios: E7, E4 · Ejemplos: EJ-N6.15 (AC, construido: verde y rojo en el equipo; la corrida en GitHub, con la publicación; ver la apertura); `docs-guard.yml` de Lab-Documentos (E, contraste: la compuerta de un repositorio de documentos, no la CI del sistema)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es la integración continua, qué la distingue de «tener pruebas» o de «tener un servidor que compila», y cómo decide una máquina, sin que nadie mire, si un cambio queda en verde o en rojo. También, a correr en tu equipo, antes de abrir el PR, exactamente lo que va a correr la máquina.

**Qué se necesita.** Las pruebas de EJ-N5.8 ([U-N5.4](#u-n5-4)<!-- etapa 6 -->) y el sistema desde cero de [U-N6.5](#u-n6-5).

La integración continua (CI, por *continuous integration*) es una práctica de equipo, no una herramienta: integrar seguido a la línea común y que cada integración la verifique una construcción automática con pruebas. Lo automático, en el fondo, es un guion: una lista de pasos que termina con un número, 0 si todo salió bien y otro si algo falló. Esta sección arma ese guion para las pruebas con base de la guía 2, `ci.sh`, lo corre en verde y lo pone en rojo con un cambio que compila. Dónde se escribe que una máquina de GitHub lo corra en cada PR es de [T-N6.6.2](#t-n6-6-2).

#### 2. Definición

**¿Quién comprueba cada cambio sin depender de que alguien corra las pruebas?**

**Respuesta: la integración continua: cada integrante integra su trabajo a la línea principal seguido, al menos a diario, y cada integración se verifica con una construcción automatizada que incluye pruebas.**

Martin Fowler, en su artículo de referencia, lo dice así: «Continuous Integration is a software development practice where each member of a team merges their changes into a codebase together with their colleagues changes at least daily», y «Each of these integrations is verified by an automated build (including test) to detect integration errors» (*Continuous Integration*). La guía de GitHub Actions de Lab-Documentos la parte en tres, «y las tres son necesarias»: integrar seguido, construir automáticamente «desde cero, en un entorno reproducible, con un solo comando», y probar en esa construcción, porque «una compilación exitosa no dice nada sobre el comportamiento» (`GitHub-Action-Guide.md:L105-L116`). Resuelve que verificar no dependa de la memoria ni de la computadora de nadie. **Qué no es:** entrega ni despliegue continuo (CD), que es lo que sigue después: «Continuous Delivery is the rest of the deployment pipeline heading to a production release» (*Continuous Integration*). En el compromiso nada se despliega solo. Tampoco es «tener un servidor de builds» ni «tener pruebas»: «un repositorio con mil pruebas que nadie corre automáticamente no tiene CI» (`GitHub-Action-Guide.md:L118-L121`). Y no es cualquier control automático en un PR: `docs-guard.yml` de Lab-Documentos corre en cada PR del propio repositorio, pero verifica enlaces, esquemas y diagramas de documentos; no construye ni prueba ningún sistema (parte 4).

**¿Qué decide, sin que nadie lea el registro, si el cambio queda en verde o en rojo?**

**Respuesta: el código de salida del guion: 0 es verde; cualquier otro número es rojo.**

El código de salida es el número que deja un programa al terminar; en `bash` se lee con `$?`. `ci.sh` corre sus pasos en orden y sale con el código del primero que falla. Los pasos 2 a 4 dicen el suyo (2, restaurar; 3, compilar; 4, probar); los pasos 0 y 1 salen con el código que devolvió Docker; y si el guion no encuentra la carpeta de las pruebas sale con 66, un número propio que no se confunde con el de ningún paso (en `sysexits.h`, el de la entrada que falta). El número dice verde o rojo; qué paso falló lo dice el último encabezado `==>` de la salida y, desde el paso 1, la línea `CI: ROJO en el paso …`. Resuelve que el veredicto no dependa de que alguien interprete cientos de líneas: medido en EJ-N6.15, la corrida sin cambios termina con `CI: VERDE` y `0`, y la que tiene la falla provocada, con `CI: ROJO en el paso 4 (pruebas)` y `4`. **Qué no es:** «compiló». En la corrida roja el paso 3 dice `Build succeeded.`, `0 Warning(s)`, `0 Error(s)`, y el cambio igual rompe el alta del tramo: lo detecta el paso 4, contra la base. Tampoco es un guion que sigue de largo cuando un paso falla: si el paso 3 fallara y el 4 no corriera, el último número sería el de otra cosa. Por eso `ci.sh` sale en cuanto un paso falla (`|| { …; exit 3; }`), y dentro del contenedor corre con `sh -e`, que corta ante el primer error.

**¿Cómo sé, antes de abrir el PR, lo que va a decir la máquina de mi cambio?**

**Respuesta: corriendo en tu equipo el mismo guion que corre la máquina; el workflow no repite los pasos, llama al guion.**

`ci.yml` tiene un solo paso propio, que es `bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh` ([T-N6.6.2](#t-n6-6-2)). El contraste de esta sección hace lo mismo con otra herramienta: su encabezado dice «Su equivalente local, con los mismos pasos en el mismo orden: scripts/ci-local.sh» (`docs-guard.yml:L16`), y cada paso de verificación del workflow es una llamada a ese guion. Resuelve dos cosas: el practicante ve el rojo antes que el revisor, y lo que el Plan pide mientras el organismo no provea CI, las «pruebas locales»<!-- etapa 6: PA:L466 -->, es el mismo guion, sin una segunda versión. **Qué no es:** copiar los pasos al YAML del workflow y tener, además, un `README` con «para probar en tu equipo, corré…». Son dos listas que se separan con el primer cambio, y entonces el verde de tu equipo deja de predecir el de GitHub (criterio de esta guía). Tampoco es correr `dotnet test` contra la base que tenés levantada desde hace una semana: la máquina empieza de cero, y `ci.sh` también (paso 1, base nueva; paso 5, `down -v`).

**¿Qué impide integrar un cambio que dejó la verificación en rojo?**

**Respuesta: la protección de la rama `main`, con la verificación de la CI como requisito obligatorio para integrar.**

La CI sola informa; la protección es la que bloquea. La guía práctica de GitHub flow de Lab-Documentos la configura antes de empezar, en *Settings → Branches*: «Require a pull request before merging», «Require status checks to pass» con un check obligatorio, y «Do not allow bypassing», «incluidos administradores» (`Guia-Practica-GitHubFlow.md:L298-L301`); y señala que la diferencia «entre "el pipeline informa" y "el pipeline bloquea"» es la de su escenario 03 (`L313-L314`), el de un PR que rompe una prueba de otra pantalla: «Que el rojo aparece antes del merge, no después» (`L622`). Un check es el resultado que la corrida deja pegado al PR. Resuelve la evaluación de esta unidad, el «PR en rojo antes del merge». **Qué no es:** la revisión humana. El revisor lee el cambio; la CI lo construye y lo prueba contra la base. En EJ-N6.15, el cambio provocado es una línea comentada con una explicación razonable; un revisor puede aprobarlo, y siete pruebas no. El check que se exige tiene que correr en todo PR: con un filtro de rutas, ver [T-N6.6.2](#t-n6-6-2), parte 2. En el repositorio de guías, la protección y el check se configuran con la publicación: hasta entonces, su efecto sobre un PR real queda SIN VERIFICAR. La comprobación que exige un ruleset de la rama, y cómo se configura, está en [T-N14.6.4](#t-n14-6-4)<!-- etapa 6 --> (guía 8).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Cada PR de la rutina de ramas trae su verificación: el revisor recibe el cambio ya construido y probado | C1: en la línea C, el mismo guion puede sumar la verificación del contrato de la API ([T-N8.4.1](#t-n8-4-1)<!-- etapa 6 -->, opcional); el resto es igual. C3: en el compromiso, la CI es opcional y condicionada; sin ella, rige `ci.sh` en el equipo antes de cada PR |
| E4 | Cada corrida es una pequeña demostración desde cero: base nueva, compilación y pruebas sin pasos a mano, y todo abajo al terminar | C3: la demostración en otra computadora sigue siendo la de [U-N6.5](#u-n6-5); la CI no la reemplaza |
| E1, E2 | Lo que la CI protege: el alta del tramo y la del bacheo, con su fecha y su autor, probados contra la base | — |
| E3, E5, E6 | No aplica: la edición desde QGIS es de los Bloques 1 y 2, y la captura sin conexión y la revisión en oficina, de la extensión opcional; sus pruebas, si las hay, se suman al mismo guion cuando existan | — |

#### 4. Ejemplos concretos

**EJ-N6.15 (ver la apertura).** Aquí, el guion y sus dos corridas: las secciones 1 y 2 de su `SALIDA.md`. Las órdenes se corren desde la raíz del repositorio de guías.

`ci.sh`, completo:

```bash
#!/usr/bin/env bash
# EJ-N6.15 · ci.sh — los pasos de la integración continua, los mismos en tu equipo y en GitHub Actions (ci.yml).
#
# Qué hace, en orden:
#   0. muestra las versiones de Docker y de Compose;
#   1. levanta una base nueva: PostgreSQL con PostGIS, con cuentas, esquema y datos (el Compose de EJ-N5.8);
#   2. restaura los paquetes  (dotnet restore);
#   3. compila                (dotnet build --no-restore);
#   4. corre las pruebas      (dotnet test --no-build), con la cuenta de la aplicación, contra esa base;
#   5. baja todo, también el volumen (down -v), salga bien o mal.
# Los pasos 2 a 4 corren en el contenedor del SDK (mcr.microsoft.com/dotnet/sdk:10.0.403): no hace falta .NET en el equipo,
# sólo Docker con Compose.
#
# Termina con 0 si todo salió en verde y con otro número si algún paso falló: eso es lo que la CI mira para poner el
# cambio en verde o en rojo.
#
# Uso, desde cualquier carpeta:   bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh
#
# Las claves de la base son de un solo uso: se generan al empezar, en un archivo temporal FUERA del repositorio, y se
# borran al terminar. No se imprimen. La base no se publica en el equipo (sin «ports»).
#
# Variables opcionales:
#   COMPOSE_PROJECT_NAME  nombre del proyecto de Compose (por defecto, guias-ci).
#   COMPOSE_FILE          archivos de Compose separados por «:», relativos a la carpeta de EJ-N5.8 (por defecto,
#                         compose.yaml). Sirve para sumar un archivo propio, por ejemplo con límites de CPU y memoria.
set -uo pipefail

AQUI=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
RAIZ=$(cd "$AQUI/../../../.." && pwd)
PRUEBAS="$RAIZ/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App"
SOLUCION=EJ-N5.8-PostGIS-Cuenta-App.slnx
ARTEFACTOS=/tmp/artefactos   # dentro del contenedor: bin/ y obj/ no tocan el repositorio, que se monta en sólo lectura

export COMPOSE_PROJECT_NAME=${COMPOSE_PROJECT_NAME:-guias-ci}
export COMPOSE_FILE=${COMPOSE_FILE:-compose.yaml}

paso() { printf '\n==> %s\n' "$*"; }

# Claves de un solo uso, en un archivo que sólo puede leer quien corre el guion.
clave() { head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'; }
VARIABLES=$(umask 077; mktemp "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/ci-variables.XXXXXX")
{
  echo "POSTGRES_PASSWORD=$(clave)"
  echo "TRAMOS_DUENIO_CLAVE=$(clave)"
  echo "TRAMOS_APP_CLAVE=$(clave)"
  echo "PRUEBAS_USUARIO=$(id -u):$(id -g)"
} > "$VARIABLES"

dc() { docker compose --env-file "$VARIABLES" "$@"; }

abajo() {
  paso "5. Bajar todo, también el volumen"
  dc down -v --remove-orphans
  rm -f "$VARIABLES"
}

cd "$PRUEBAS" || { echo "ci.sh: no encuentro $PRUEBAS" >&2; rm -f "$VARIABLES"; exit 66; }   # 66: falta la entrada (sysexits.h)
trap abajo EXIT

paso "0. Versiones"
docker version --format 'Docker Engine {{.Server.Version}}' || exit $?
docker compose version || exit $?

paso "1. Base nueva: PostgreSQL con PostGIS, cuentas, esquema y datos"
dc up -d --wait db
rc=$?
if [ $rc -ne 0 ]; then
  dc logs --no-color --tail 40 db
  echo "CI: ROJO en el paso 1 (la base no quedó lista), código $rc"
  exit $rc
fi

# Los pasos 2 a 4 van en un solo contenedor del SDK, para que la compilación del paso 3 llegue al paso 4.
# El contenedor sale con el código del primer paso que falle (set -e) y dice cuál fue.
dc run --rm -T pruebas sh -ec "
  echo; echo '==> 2. Restaurar los paquetes'
  dotnet restore $SOLUCION -p:ArtifactsPath=$ARTEFACTOS || { echo 'CI: ROJO en el paso 2 (restaurar)'; exit 2; }
  echo; echo '==> 3. Compilar'
  dotnet build $SOLUCION --no-restore -p:ArtifactsPath=$ARTEFACTOS || { echo 'CI: ROJO en el paso 3 (compilar)'; exit 3; }
  echo; echo '==> 4. Correr las pruebas contra la base'
  dotnet test $SOLUCION --no-build -p:ArtifactsPath=$ARTEFACTOS --logger 'console;verbosity=normal' \
    || { echo 'CI: ROJO en el paso 4 (pruebas)'; exit 4; }
"
rc=$?
[ $rc -eq 0 ] && echo "CI: VERDE"
exit $rc
```

El guion no trae su propia base: usa el `compose.yaml` de EJ-N5.8 por su ruta (`Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`), con su servicio `db` y su servicio `pruebas`, el contenedor del SDK con el repositorio montado en sólo lectura ([T-N5.4.3](#t-n5-4-3)<!-- etapa 6 -->). Lo que suma es el orden, el número de cada paso, las claves de un solo uso y el `trap abajo EXIT`, que baja todo salga como salga.

**La corrida verde.** Sin cambios:

```bash
bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh
echo $?
```

El final de la salida (la completa, en `SALIDA.md` §1):

```text
Test Run Successful.
Total tests: 10
     Passed: 10
 Total time: 2.4533 Seconds
CI: VERDE

==> 5. Bajar todo, también el volumen
 …
 Volume guias-ci_datos Removed 
 Network guias-ci_default Removed 
0
```

Las 10 pruebas en verde son las de EJ-N5.8; la variante opcional con Testcontainers queda `Skipped`, como en EJ-N5.8. Restaurar, compilar y probar tardaron menos de un minuto con la imagen del SDK ya bajada; cuánto tarda depende de la carga del equipo.

**La falla provocada.** En una rama, alguien convencido de que «el alta ya la firma la base» comenta la línea 42 del interceptor del autor de EJ-N3.15 ([T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->). Para reproducirlo, desde la raíz del repositorio de guías, en una rama de prueba:

```bash
git switch -c prueba/rojo
```

y en el editor se cambia la línea 42 de `AutorInterceptor.cs` como muestra el `diff`:

```diff
--- Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/src/EJ-N3.15.Tramos.Infrastructure/Persistence/Trazabilidad/AutorInterceptor.cs
+++ Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/src/EJ-N3.15.Tramos.Infrastructure/Persistence/Trazabilidad/AutorInterceptor.cs
@@ -39,7 +39,8 @@
         {
             if (entrada.State == EntityState.Added)
             {
-                entrada.Property(ColumnasDeTrazabilidad.AutorDelAlta).CurrentValue = _autor.NombreDeCuenta;
+                // el alta ya la firma la base: no hace falta anotarla
+                // entrada.Property(ColumnasDeTrazabilidad.AutorDelAlta).CurrentValue = _autor.NombreDeCuenta;
                 entrada.Property(ColumnasDeTrazabilidad.AutorDeLaModificacion).CurrentValue = _autor.NombreDeCuenta;
             }
             else if (entrada.State == EntityState.Modified)
```

Las mismas dos órdenes. Del paso 3, del primer fallo y del final de la salida (la completa, en `SALIDA.md` §2):

```text
Build succeeded.
    0 Warning(s)
    0 Error(s)
…
  Failed El_alta_de_un_bacheo_con_la_cuenta_de_la_aplicacion_queda_detectado_y_colgado_del_tramo [1 s]
  Error Message:
   Microsoft.EntityFrameworkCore.DbUpdateException : An error occurred while saving the entity changes. See the inner exception for details.
  ----> Npgsql.PostgresException : 23502: null value in column "AutorDelAlta" of relation "Tramos" violates not-null constraint
…
Total tests: 10
     Passed: 3
     Failed: 7
Test Run Failed.
 Total time: 2.7459 Seconds
CI: ROJO en el paso 4 (pruebas)
…
4
```

Compila sin errores ni avisos, y fallan 7 de 10 pruebas, todas por la misma causa: la columna `AutorDelAlta` en nulo, que la base no acepta (`23502`). Fallan las tres que empiezan con un alta por el caso de uso (el tramo, la modificación y el bacheo) y las cuatro de lo que la cuenta de la aplicación no puede, en su preparación, que también da de alta un tramo por el caso de uso. Pasan la que sólo lee la cuenta y las dos que escriben con SQL directo, sin pasar por el interceptor. Para volver al verde y dejar la rama de prueba:

```bash
git restore Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/src/EJ-N3.15.Tramos.Infrastructure/Persistence/Trazabilidad/AutorInterceptor.cs
git switch main
git branch -d prueba/rojo
```

Al terminar las dos corridas, `docker ps -a --filter name=guias-ci` y `docker volume ls --filter name=guias-ci` no devuelven nada (`SALIDA.md` §3).

**Contraste: `docs-guard.yml` de Lab-Documentos (E).** Demuestra cómo se ve una compuerta automática de PR que no es la CI de un sistema: verifica la documentación del repositorio (enlaces, esquema del encabezado de cada documento, estructura, diagramas mermaid que se puedan leer, trazas) en un solo trabajo, con un paso por grupo que corre aunque otro haya fallado y un «agregador estricto» al final, que da rojo si cualquier grupo dio rojo (`L4-L5`, `L130-L148`). Lo que se toma de él para este tema es la idea de `ci.sh`: «Su equivalente local, con los mismos pasos en el mismo orden: scripts/ci-local.sh» (`L16`), y cada paso de verificación del workflow es `run: bash "$GUARD/scripts/ci-local.sh" <grupo> "$RUTA"` (`L84-L128`); los otros son dos `actions/checkout` y el agregador. Corre en los PR del propio repositorio: su `if` deja afuera los que llegan desde un fork (`L59`). También declara `permissions: contents: read` (`L50-L51`), como EJ-N6.15. Precondiciones: ninguna; se lee, no se corre. Resultado esperado: esta guía no lo corrió y no trae salida suya. Su línea `runs-on` apunta a una máquina propia del laboratorio y no se copia aquí ([T-N6.6.2](#t-n6-6-2) explica `runs-on` con `ubuntu-latest`). Dónde: `.github/workflows/docs-guard.yml` del repositorio público Lab-Documentos, revisión `19fa5b9` (último cambio del archivo, `9865b23`).

#### 5. Preguntas guía

- Comentaste la línea 42 del interceptor y el paso 3 dijo `Build succeeded.` ¿Por qué igual el guion terminó en rojo, y qué paso lo detectó?
  *Pista:* parte 2, el segundo bloque, y la salida roja de la parte 4.
- De las 10 pruebas, pasaron 3 con la falla provocada. ¿Qué tienen en común esas tres, y qué te dice eso de dónde hay que probar el autor del alta?
  *Pista:* parte 4, el párrafo después de la salida roja, y [T-N5.4.2](#t-n5-4-2)<!-- etapa 6 -->.
- Un compañero cambia el final de `ci.sh` por `echo "CI: listo"` sin el `exit $rc`. ¿Con qué código sale ahora el guion cuando las pruebas fallan, y qué ve la máquina?
  *Pista:* parte 2, el segundo bloque, y las tres últimas líneas de `ci.sh`.
- ¿Para qué sirve `trap abajo EXIT`, y qué quedaría encendido en tu equipo, después de una corrida roja, si no estuviera?
  *Pista:* parte 4, el comentario del paso 5 en `ci.sh`, y `SALIDA.md` §3.
- ¿Qué verifica la CI que el revisor humano del PR no ve, y qué ve el revisor que la CI no puede ver?
  *Pista:* parte 2, el cuarto bloque, su «qué no es».
- Alguien propone sumar `docs-guard` «para tener CI». ¿Qué te daría y qué no?
  *Pista:* parte 2, el primer bloque, su «qué no es», y el contraste de la parte 4.
- ¿Cuándo no aplica? Cuando el organismo no provee CI: entonces rige la verificación local, `ci.sh` en tu equipo antes de abrir cada PR. Y no reemplaza la demostración en otra computadora de [U-N6.5](#u-n6-5).
  *Pista:* la marca de la apertura y la parte 3, fila E7.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Para probar, levantá la base y corré `dotnet test`» en el `README` | Un guion, `ci.sh`, que levanta su base, compila, prueba y baja todo, con un número por paso |
| El guion termina con `echo "listo"` | Termina con el código del paso que falló, o 0 |
| Las pruebas contra una base levantada a mano hace días | Una base nueva en cada corrida (`up -d --wait db`) y `down -v` al salir |
| Claves de prueba escritas en el guion o en el repositorio | Claves de un solo uso, generadas en un temporal fuera del repositorio y borradas al salir |
| Los pasos copiados en el workflow y otros en el `README` | El workflow llama al mismo guion que se corre en el equipo |
| «La CI está en verde» sin haberla visto en rojo nunca | Una falla provocada que compila y queda en rojo, con la prueba que la detecta |

**Antipatrones.**
- **La CI que sólo compila.** El rojo de EJ-N6.15 compila sin avisos: sin el paso 4, habría quedado en verde.
- **El guion que sigue de largo.** Si un paso falla y el guion igual termina con 0, la máquina pone verde un cambio roto.
- **El verde que nadie exige.** Sin la protección de la rama, el rojo es un aviso que se puede ignorar.
- **Dejar la base encendida.** Un guion que no baja lo que levanta ensucia la siguiente corrida; la máquina de GitHub se tira, tu equipo no.

**Puntos clave.**
- La CI es integrar seguido y que cada integración la verifique una construcción automática con pruebas; no es desplegar.
- El veredicto es el código de salida: 0 es verde.
- El mismo guion corre en tu equipo y en la máquina; el rojo se ve antes del PR.
- La protección de la rama convierte el rojo en un bloqueo.

#### 7. Anexo

**El guion de la CI, comentado.** `ci.sh` es la plantilla; cada parte, con la pregunta que la decide:

| Parte | Pregunta que la completa | En EJ-N6.15 |
| --- | --- | --- |
| Encabezado | ¿Qué pasos hace, en qué orden, y cómo se corre? | pasos 0 a 5; `bash Ejemplos/…/ci.sh` |
| `set -uo pipefail` | ¿Qué hace el guion ante una variable sin definir o una tubería que falla? | `-u` corta ante una variable sin definir; `pipefail` hace que una tubería falle si falla cualquier tramo, pero sin `-e` no corta: por eso cada paso se mira a mano (`exit $?`, `rc=$?`) |
| Rutas | ¿Dónde están las pruebas, sin copiarlas? | `RAIZ` y `PRUEBAS`, relativas a la carpeta del guion |
| Claves | ¿De dónde salen las claves de la base, y dónde quedan? | de `/dev/urandom`, en un temporal con `umask 077`, fuera del repositorio |
| Paso 0 | ¿Con qué versiones corrió, para poder compararlas después? | Docker Engine y Compose |
| Paso 1 | ¿La base está lista, y no sólo corriendo? | `up -d --wait db`, con el `healthcheck` de EJ-N5.8 |
| Pasos 2 a 4 | ¿Qué se restaura, se compila y se prueba, y con qué número sale cada uno? | `restore`, `build --no-restore`, `test --no-build`; 2, 3 y 4 |
| Paso 5 | ¿Qué se baja al terminar, salga bien o mal? | `down -v --remove-orphans` y el temporal, con `trap … EXIT` |
| Final | ¿Qué número deja el guion? | el del paso que falló, o 0 con `CI: VERDE` |

**Lista de verificación.**
- [ ] El guion corre desde cualquier carpeta y no copia código de otros ejemplos.
- [ ] Cada paso que falla corta el guion con un código distinto de 0; los de restaurar, compilar y probar, con su propio número.
- [ ] La base es nueva en cada corrida y se baja con el volumen al salir, también en rojo.
- [ ] Ninguna clave queda en el repositorio ni en la salida.
- [ ] Hay una falla provocada que compila y deja el guion en rojo en el paso de pruebas.
- [ ] El workflow llama a este guion y no repite sus pasos ([T-N6.6.2](#t-n6-6-2)).

**Fuentes.** EJ-N6.15, `Ejemplos/Complementos/Entorno/EJ-N6.15/` del repositorio de guías (`ci.sh`, `README.md` y `SALIDA.md` §1 a §3); EJ-N5.8, `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/compose.yaml`; EJ-N3.15, `AutorInterceptor.cs`. Lab-Documentos, repositorio público ([github.com/hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos)), revisión `19fa5b9`: `Guides/Despliegue/GitHub-Action-Guide/GitHub-Action-Guide.md`, `Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md` y `.github/workflows/docs-guard.yml`. Consultada el 2026-12-09: [Martin Fowler, *Continuous Integration*](https://martinfowler.com/articles/continuousIntegration.html).

<a id="t-n6-6-2"></a>
### T-N6.6.2 Anatomía de un workflow

Marca PPS: opcional (condicionado: CI si se provee) · Escenarios: E7 · Ejemplos: EJ-N6.15 (ver [T-N6.6.1](#t-n6-6-1); aquí, su `ci.yml`); EJ-N6.13 (E, `ci.yml` de Lab-E2E.WebBlazor, revisión `1f02f40`); EJ-N6.14 (E, `ci.yml` del anexo de modelo de ramas de Lab-Documentos, revisión `19fa5b9`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer y modificar el archivo que le dice a GitHub cuándo correr la CI, en qué máquina y con qué pasos: sus claves `on`, `permissions`, `jobs`, `runs-on` y `steps`. También, a reconocer en dos workflows reales lo que conviene copiar y lo que no.

**Qué se necesita.** El guion `ci.sh` de [T-N6.6.1](#t-n6-6-1) y el YAML que ya leíste en el `compose.yaml` de [T-N6.5.1](#t-n6-5-1).

GitHub Actions es el servicio de GitHub que corre workflows: archivos que describen una automatización, qué hecho del repositorio la dispara y qué pasos hace. Es la plataforma que usan los laboratorios públicos que cita esta guía; el Plan de Trabajo no nombra ninguna, y la del organismo, si la provee, está «a confirmar»<!-- etapa 6: PA:L466 -->: elegir GitHub Actions es criterio de esta guía. Esta sección lee el `ci.yml` de EJ-N6.15 clave por clave y lo compara con los de EJ-N6.13 y EJ-N6.14.

#### 2. Definición

**¿Dónde está escrito qué corre la CI y cuándo?**

**Respuesta: en un archivo YAML del repositorio, en la carpeta `.github/workflows/`: un workflow.**

La documentación de GitHub es tajante: «You must store workflow files in the `.github/workflows` directory of your repository» (*Workflow syntax for GitHub Actions*). La guía de Lab-Documentos describe la ejecución con cinco piezas: el evento que lo dispara (`on`), el workflow mismo (el archivo), los trabajos (`jobs`), los pasos (`steps`) y las acciones, piezas ya hechas que un paso usa (`uses`); y, «transversal a todo», el runner, la máquina que corre cada trabajo (`runs-on`) (`GitHub-Action-Guide.md:L255-L268`). Resuelve que la verificación sea un archivo más del repositorio: se revisa en un PR, tiene historia y viaja con el clon. **Qué no es:** un `ci.yml` en otra carpeta. El de EJ-N6.15 está en la carpeta del ejemplo para leerlo y no corre: para activarlo se copia a `.github/workflows/ci.yml` en la raíz del repositorio (parte 4). Tampoco es la configuración de la protección de la rama, que está en los ajustes del repositorio y no en un archivo ([T-N6.6.1](#t-n6-6-1)).

**¿Qué hechos del repositorio disparan la corrida, y cómo se evita correrla por un cambio que no toca lo que se prueba?**

**Respuesta: la clave `on`, con sus eventos (`pull_request`, `push`) y, en cada uno, un filtro de ramas o de rutas.**

`pull_request` corre en cada PR y en cada push a la rama del PR; `push` con `branches: [main]` corre al integrar en `main`. El filtro de rutas, `paths`, acota qué archivos cuentan: «If at least one path matches a pattern in the `paths` filter, the workflow runs» (*Workflow syntax for GitHub Actions*). EJ-N6.15 lista las carpetas de las que dependen sus pruebas: EJ-N5.8, EJ-N3.15, los datos de EJ-N2.12, su propia carpeta, `Directory.Packages.props`, `global.json` y el propio `ci.yml`. Resuelve no gastar una corrida de varios minutos por un cambio en una guía. **Qué no es:** `branches`, que filtra ramas y no archivos; en `pull_request`, filtra la rama de destino (`GitHub-Action-Guide.md:L521`). Y el filtro de rutas tiene un riesgo propio: «Un filtro de rutas incompleto no produce una corrida en rojo: produce una corrida que no existe» (`GitHub-Action-Guide.md:L530-L531`). Si mañana las pruebas leen otra carpeta y nadie la suma a `paths`, un cambio en esa carpeta entra sin verificar. Y el filtro choca con la protección de la rama ([T-N6.6.1](#t-n6-6-1), parte 2): «If a workflow is skipped due to path filtering, branch filtering, or a commit message, then checks associated with that workflow will remain in a "Pending" state. A pull request that requires those checks to be successful will be blocked from merging» (*Workflow syntax for GitHub Actions*, «Example: Including paths»). Qué es un check obligatorio y cómo lo exige un ruleset es de [T-N14.6.4](#t-n14-6-4)<!-- etapa 6 --> (guía 8). Hay dos salidas: el filtro sólo en `push`, o un trabajo de resumen sin filtro, que es el único check obligatorio. EJ-N6.13 hace las dos: `paths-ignore` sólo en `push` y un trabajo `ci-ok` con `if: always()` (parte 4). EJ-N6.15 toma la primera: su `ci.yml` no lleva `paths` en `pull_request`, así que corre en todo PR, y un PR que sólo cambia una guía también da el check; el filtro queda en `push`, al integrar en `main`. Que GitHub se comporte así con este archivo está SIN VERIFICAR hasta la publicación del repositorio de guías: `ci.sh` no lee `ci.yml`, y correrlo en el equipo no prueba el filtro.

**¿En qué máquina corren los pasos, y qué hay en ella cuando empiezan?**

**Respuesta: en el runner que nombra `runs-on`; con `ubuntu-latest`, una máquina virtual nueva de GitHub, sin el repositorio hasta que un paso lo trae.**

Un trabajo (`job`) es un conjunto de pasos que corren en la misma máquina. La documentación de GitHub dice que, salvo los de una sola CPU, «each GitHub-hosted runner is a new virtual machine (VM) hosted by GitHub» (*GitHub-hosted runners*). La guía de Lab-Documentos saca dos consecuencias: «Cada job arranca en una máquina limpia», y «El repositorio no está descargado hasta que un step lo descarga. Por eso casi todos los workflows empiezan con `actions/checkout`» (`GitHub-Action-Guide.md:L284`, `L288-L289`). El 2026-12-09, la lista de imágenes pone `ubuntu-latest` en Ubuntu 26.04 («`ubuntu-latest` or `ubuntu-26.04`»), con la imagen 20261129.15.1, que trae Docker Server 29.4.2 y Docker Compose 5.1.3; pero el cambio de etiqueta «is gradual and happens over 1-2 months», y el aviso lo fijó en noviembre de 2026, así que un trabajo todavía puede caer en Ubuntu 24.04 (imagen 20261129.29.1: Docker Server 28.0.4, Docker Compose 2.38.2) (*actions/runner-images*). El registro de la corrida dice cuál fue. Resuelve que `ci.sh` encuentre Docker y Compose sin instalarlos. **Qué no es:** el Compose de tu equipo. Las salidas de este capítulo son con Docker Engine 29.10.1 y Compose v5.8.1; que `ci.sh` dé lo mismo con Compose 5.1.3 o con 2.38.2 queda SIN VERIFICAR hasta la corrida en GitHub. Tampoco es un runner propio, una máquina de alguien registrada en el repositorio, que se nombra con `runs-on: [self-hosted, <etiqueta>]`: en un PR, GitHub corre el workflow de la rama del PR, todavía sin revisar, y por eso la guía práctica pide para el suyo un repositorio «privado y sin colaboradores externos» (`Guia-Practica-GitHubFlow.md:L223-L225`). El repositorio de guías es público: sus workflows van en `ubuntu-latest` (criterio de esta guía).

**¿Qué hace la máquina, en orden, y qué pasa cuando algo falla?**

**Respuesta: los `steps`, en orden: cada uno usa una acción (`uses`) o corre órdenes (`run`); el primero que falla hace fallar el trabajo.**

`uses: actions/checkout@v7` trae el commit que se está probando; `run:` corre órdenes de la terminal de la máquina. El shell de un `run` «corre con `-e`, así que un comando suelto del medio que devuelve distinto de cero sí corta el paso» (`GitHub-Action-Guide.md:L725-L726`), y un paso que falla hace fallar el trabajo, salvo que se marque `continue-on-error`, que «Prevents a job from failing when a step fails» (*Workflow syntax for GitHub Actions*). Por eso EJ-N6.15 no necesita más que un paso propio: el código de salida de `ci.sh` es el del paso, el del trabajo y el check del PR. `permissions: contents: read` limita lo que puede hacer el token del trabajo (la credencial que GitHub le da para tocar el repositorio) a leer el código (`GitHub-Action-Guide.md:L597-L604`), y `timeout-minutes: 20` corta un trabajo colgado. **Qué no es:** un paso con `continue-on-error: true` en las pruebas, que deja el trabajo en verde con las pruebas en rojo; `docs-guard.yml` lo usa a propósito y lo compensa con su agregador final ([T-N6.6.1](#t-n6-6-1), parte 4). Tampoco es `@v7` una versión inmutable: fija la versión mayor, y quien publica la acción puede moverla; fijarla por el SHA del commit (su identificador completo, de 40 caracteres) es más estricto, como hace `docs-guard.yml`: `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2` (`docs-guard.yml:L68`, `L73`).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El archivo que pone la verificación en cada PR de la rutina de ramas; se revisa en un PR como cualquier otro | C1: en la línea C, un paso más para el contrato de la API ([T-N8.4.1](#t-n8-4-1)<!-- etapa 6 -->, opcional); el resto es igual. C3: sólo si el organismo provee CI; si la provee con otra plataforma, cambia el archivo y no `ci.sh` |
| E1 a E6 | No aplica: el workflow no cambia ninguna de esas operaciones; las protege a través de las pruebas que corre `ci.sh` ([T-N6.6.1](#t-n6-6-1), parte 3) | — |

#### 4. Ejemplos concretos

**EJ-N6.15 (ver la apertura).** Aquí, su workflow. `ci.yml`, completo:

```yaml
# EJ-N6.15 · El workflow de integración continua de las pruebas con base (las de EJ-N5.8).
#
# Este archivo está aquí para leerlo: GitHub Actions sólo corre los workflows que están en .github/workflows/ de la raíz
# del repositorio. Para que corra, se copia a .github/workflows/ci.yml.
#
# No repite los pasos: llama a ci.sh, el mismo guion que corrés en tu equipo. Lo que la CI comprueba es exactamente lo
# que podés comprobar vos antes de abrir el PR.

name: CI · pruebas con base                   # el nombre que se ve en la pestaña Actions y en el PR

on:                                           # cuándo corre
  pull_request:                               # en cada PR (y en cada push a la rama del PR), sin filtro de rutas:
                                              # si la protección de main exige este check, todo PR tiene que darlo
  push:                                       # y al integrar en main...
    branches: [main]
    paths:                                    # ...sólo si el cambio toca algo de lo que se prueba
      - "Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/**"
      - "Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/**"
      - "Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/sql/**"
      - "Ejemplos/Complementos/Entorno/EJ-N6.15/**"
      - "Directory.Packages.props"
      - "global.json"
      - ".github/workflows/ci.yml"

permissions:
  contents: read                              # sólo lee el código: no escribe en el repositorio

jobs:
  pruebas:                                    # un trabajo, con un nombre propio
    runs-on: ubuntu-latest                    # una máquina nueva de GitHub, con Docker y Compose; se borra al terminar
    timeout-minutes: 20
    steps:                                    # los pasos, en orden; si uno falla, los siguientes no corren
      - name: Traer el código del cambio
        uses: actions/checkout@v7             # una acción ya hecha: baja el commit que se está probando

      - name: Restaurar, compilar y probar contra PostGIS (ci.sh)
        run: bash Ejemplos/Complementos/Entorno/EJ-N6.15/ci.sh   # su código de salida decide verde o rojo
```

Para activarlo, desde la raíz del repositorio, en una rama:

```bash
mkdir -p .github/workflows
cp Ejemplos/Complementos/Entorno/EJ-N6.15/ci.yml .github/workflows/ci.yml
```

y se integra por PR. Ese PR es el primero que corre el workflow. La corrida en GitHub (la pestaña Actions, el check del PR en verde y, con la falla provocada de [T-N6.6.1](#t-n6-6-1), en rojo) se captura con la publicación del repositorio de guías; hasta entonces, el resultado en GitHub queda SIN VERIFICAR, y lo corrido es `ci.sh` en el equipo. `actions/checkout@v7` es la misma versión mayor que usan EJ-N6.13 y EJ-N6.14.

**EJ-N6.13 (E).** Demuestra un workflow de CI completo de un laboratorio .NET: compila con los avisos como error y corre tres proyectos de pruebas en un trabajo barato, y las pruebas de punta a punta en otro que depende del primero (`needs`). Precondiciones: ninguna; se lee. Resultado esperado: no se corrió en esta guía. Dónde: `.github/workflows/ci.yml` del repositorio público Lab-E2E.WebBlazor, revisión `1f02f40` (último cambio del archivo, `cda969d`). Los disparadores (`L12-L22`):

```yaml
on:
  push:
    branches: [main]
    paths-ignore:
      - '**/*.md'
      - 'docs/**'
      - '.gitignore'
  pull_request:
    branches: [main, develop]
    types: [opened, synchronize, reopened, ready_for_review]
  merge_group:
```

El primer trabajo, sin las tres líneas de comentario que muestran cómo apuntarlo a un runner propio del laboratorio (`L35-L37`, `L41-L59`):

```yaml
  compilacion:
    name: Compilación y unitarias
    if: ${{ github.event.pull_request.draft != true }}
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v7

      - name: Preparar el SDK de .NET
        # En el runner autoalojado el SDK ya estaba instalado; en los runners de GitHub hay que
        # pedirlo, porque la imagen no garantiza la versión que necesita el proyecto.
        uses: actions/setup-dotnet@v6
        with:
          dotnet-version: '10.0.x'

      - name: Restaurar
        # El filtro deja afuera la aplicación Android: compilarla pide el workload de MAUI, y de eso
        # se ocupa android.yml. Las pruebas de sus ViewModels sí están en el filtro.
        run: dotnet restore Lab-E2E.WebBlazor.SinMaui.slnf

      - name: Compilar con los avisos tratados como error
        run: dotnet build Lab-E2E.WebBlazor.SinMaui.slnf --configuration Release --no-restore -warnaserror
```

Qué mirar: usa `paths-ignore` (excluye la documentación) donde EJ-N6.15 usa `paths` (incluye lo que se prueba); prepara el SDK con `actions/setup-dotnet` y escribe los pasos en el YAML, mientras que EJ-N6.15 corre todo dentro del contenedor del SDK de `ci.sh`; y cierra con un trabajo `ci-ok`, «CI aprobada», que resume a los demás y es el único que la protección de la rama exige (`L160-L181`).

**EJ-N6.14 (E).** Demuestra el mismo esqueleto para un modelo de ramas con ramas de versión (`release/**`), que es GitFlow y no el GitHub flow del proyecto ([T-N6.1.2](#t-n6-1-2)): `branches: [main, 'release/**']` en `push` y en `pull_request` (`L11-L21`). Se lee por su trabajo de resumen, que decide distinto que el de EJ-N6.13. Precondiciones: ninguna; se lee. Resultado esperado: no se corrió en esta guía. Dónde: `Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml` del repositorio público Lab-Documentos, revisión `19fa5b9` (último cambio del archivo, `82b2fe1`). Sus dos trabajos con máquina apuntan a un runner propio del laboratorio (`L39`, `L77`), y esas líneas no se copian. El cuerpo del resumen (`L79-L92`):

```yaml
      - name: Comprobar que todos los jobs previos terminaron en éxito
        shell: bash
        run: |
          set -euo pipefail
          echo "verificacion-rapida: ${{ needs.verificacion-rapida.result }}"
          echo "e2e: ${{ needs.e2e.result }}"
          for resultado in "${{ needs.verificacion-rapida.result }}" "${{ needs.e2e.result }}"; do
            case "$resultado" in
              success) ;;
              # `skipped` NO es aprobación: significa que la verificación no corrió sobre este
              # commit. El check obligatorio solo da verde con evidencia positiva de ejecución.
              *) echo "::error::La CI no está en verde (resultado: $resultado)."; exit 1 ;;
            esac
          done
```

EJ-N6.13 acepta `success|skipped` (`L178`); EJ-N6.14 sólo `success`. En EJ-N6.13 un trabajo salteado cuenta como verde; en EJ-N6.14, como rojo.

#### 5. Preguntas guía

- Activaste el `ci.yml` de EJ-N6.15 y abriste un PR que sólo cambia una guía en `Guias/`. ¿Corre el workflow? ¿Y si el PR cambia `Directory.Packages.props`? Si la protección de `main` exige su check, ¿qué pasa con el primer PR?
  *Pista:* parte 2, el segundo bloque y su «qué no es», y la lista `paths` de la parte 4.
- Las pruebas de EJ-N5.8 empiezan a leer un archivo de `Ejemplos/01-Clean/EJ-N2.11-…/`. ¿Qué tenés que cambiar en `ci.yml`, y qué pasa si nadie lo cambia?
  *Pista:* parte 2, el segundo bloque, su «qué no es».
- ¿Por qué el `ci.yml` de EJ-N6.15 no tiene un paso `actions/setup-dotnet`, y el de EJ-N6.13 sí?
  *Pista:* parte 4, el «Qué mirar» de EJ-N6.13, y el comentario de los pasos 2 a 4 de `ci.sh` ([T-N6.6.1](#t-n6-6-1)).
- Un compañero cambia `runs-on: ubuntu-latest` por la etiqueta de una máquina propia «porque es más rápida». ¿Qué riesgo trae en un repositorio público?
  *Pista:* parte 2, el tercer bloque, su «qué no es».
- Para «no frenar a nadie», alguien agrega `continue-on-error: true` al paso que llama a `ci.sh`. ¿Qué muestra el PR cuando las pruebas fallan?
  *Pista:* parte 2, el cuarto bloque, y su «qué no es».
- La protección de la rama exige el check «CI aprobada». El trabajo de pruebas se salteó por una condición mal escrita. ¿Qué ve el PR con el resumen de EJ-N6.13 y qué con el de EJ-N6.14? ¿Cuál preferís, y por qué?
  *Pista:* parte 4, el resumen de EJ-N6.14 y la última línea de la parte.
- ¿Cuándo no aplica? Cuando el organismo no provee CI o provee otra plataforma: entonces este archivo no corre o se reescribe para esa plataforma, y `ci.sh` sigue igual.
  *Pista:* parte 1, el último párrafo, y la parte 3, fila E7.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `ci.yml` en la carpeta del ejemplo «y ya corre» | En `.github/workflows/`, en la raíz del repositorio |
| `on: [push]`, en todas las ramas y por cualquier archivo | `pull_request` y `push` a `main`, con un filtro `paths` que nombra lo que se prueba; si el check es obligatorio, el filtro sólo en `push` o un resumen sin filtro |
| `runs-on: [self-hosted, …]` en un repositorio público | `runs-on: ubuntu-latest` |
| Sin `permissions` | `permissions: contents: read` |
| Los pasos de compilar y probar copiados en el YAML y en el `README` | Un paso que llama a `ci.sh` |
| `continue-on-error: true` en el paso de pruebas | Sin `continue-on-error`; si se usa, con un agregador que da rojo |
| Un resumen que acepta `skipped` como verde | Un resumen que exige `success` |
| Sin `timeout-minutes` | `timeout-minutes` con un valor holgado para lo que se corre |

**Antipatrones.**
- **El filtro de rutas que se queda atrás.** Las pruebas leen una carpeta nueva y `paths` no la nombra: el cambio entra sin corrida y sin rojo.
- **El workflow que sólo funciona en una máquina.** Pasos que suponen un SDK o una herramienta instalada en un runner propio; en `ubuntu-latest`, fallan.
- **La acción sin versión** (`actions/checkout@main`): cambia sin aviso.
- **El verde por omisión.** Un trabajo salteado, o un paso que no corrió, contado como aprobación.

**Puntos clave.**
- El workflow es un archivo de `.github/workflows/`: `on` dice cuándo, `jobs` y `runs-on` dónde, `steps` qué.
- `paths` ahorra corridas, y un filtro incompleto deja cambios sin verificar.
- `ubuntu-latest` es una máquina nueva, sin el repositorio hasta `actions/checkout`; un runner propio no va en un repositorio público.
- Un paso que falla hace fallar el trabajo; el check del PR es ese resultado.

#### 7. Anexo

**El workflow, comentado.** El `ci.yml` de EJ-N6.15 es la plantilla (el modelo de la guía de Lab-Documentos es su §5, `GitHub-Action-Guide.md:L463` en adelante). Lleva `paths` sólo en `push`: en `pull_request` corre en todo PR, para que un PR que sólo cambia una guía no quede bloqueado si la protección de `main` exige su check ([T-N6.6.2](#t-n6-6-2), parte 2; el check obligatorio, en [T-N14.6.4](#t-n14-6-4)<!-- etapa 6 -->). En GitHub, SIN VERIFICAR hasta la publicación. Cada clave, con la pregunta que la decide:

| Clave | Pregunta que la completa | En EJ-N6.15 |
| --- | --- | --- |
| `name` | ¿Cómo se reconoce la corrida en la pestaña Actions y en el PR? | `CI · pruebas con base` |
| `on.pull_request` | ¿Se verifica cada PR? | sí, todos, sin filtro de rutas |
| `on.push.branches` | ¿Se verifica también lo integrado, y en qué ramas? | `main` |
| `on.push.paths` | ¿Qué archivos, si cambian, piden una corrida al integrar en `main`? | EJ-N5.8, EJ-N3.15, los datos de EJ-N2.12, EJ-N6.15, `Directory.Packages.props`, `global.json`, el propio workflow |
| `permissions` | ¿Qué puede hacer el token del trabajo en el repositorio? | `contents: read` |
| `jobs.<id>` | ¿Cuántos trabajos, y con qué nombre? | uno, `pruebas` |
| `runs-on` | ¿En qué máquina? | `ubuntu-latest` |
| `timeout-minutes` | ¿Cuándo se corta un trabajo colgado? | 20 |
| `steps[].uses` | ¿Qué acción ya hecha se usa, y con qué versión? | `actions/checkout@v7` |
| `steps[].run` | ¿Qué órdenes corre, y qué código de salida decide? | `bash …/ci.sh` |

**Lista de verificación.**
- [ ] El archivo está en `.github/workflows/` de la raíz.
- [ ] Corre en `pull_request` y en `push` a `main`.
- [ ] `paths` nombra todo lo que leen las pruebas, y el propio workflow.
- [ ] `permissions` es `contents: read`, salvo que un trabajo necesite más.
- [ ] `runs-on` es un runner de GitHub; ningún runner propio.
- [ ] Toda acción lleva versión; ninguna `@main`.
- [ ] Ningún paso de pruebas lleva `continue-on-error` sin un agregador que dé rojo.
- [ ] El paso que prueba llama a `ci.sh` y no repite sus órdenes.
- [ ] La protección de `main` exige un check que corre en todo PR: el de un trabajo de resumen sin filtro, o el de un workflow sin `paths` en `pull_request` ([T-N6.6.1](#t-n6-6-1)).

**Fuentes.** EJ-N6.15, `Ejemplos/Complementos/Entorno/EJ-N6.15/` del repositorio de guías (`ci.yml`, `README.md`, `SALIDA.md`). Lab-E2E.WebBlazor, repositorio público ([github.com/hdcm-dev/Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor)), revisión `1f02f40`: `.github/workflows/ci.yml`. Lab-Documentos, repositorio público ([github.com/hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos)), revisión `19fa5b9`: `Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml`, `Guides/Despliegue/GitHub-Action-Guide/GitHub-Action-Guide.md`, `Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md` y `.github/workflows/docs-guard.yml`. Consultadas el 2026-12-09: [GitHub Docs, *Workflow syntax for GitHub Actions*](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax); [GitHub Docs, *GitHub-hosted runners*](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners); [actions/runner-images](https://github.com/actions/runner-images), su [`Ubuntu2604-Readme.md`](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md) y su [`Ubuntu2404-Readme.md`](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md); [actions/checkout, *Releases*](https://github.com/actions/checkout/releases) (v7.0.0, 18 de junio; la última, v7.0.1, 20 de julio).
