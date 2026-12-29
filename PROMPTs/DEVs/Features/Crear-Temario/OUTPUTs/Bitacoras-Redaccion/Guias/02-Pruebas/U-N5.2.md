<a id="u-n5-2"></a>
## U-N5.2 Unitarias y dobles

Marca PPS: esencial (punto 2 de la [definición de terminado](#t-n5-6-3))

**De qué va.** El tramo tiene reglas que no pueden romperse sin que nadie se entere: un tramo sin código queda incompleto, la progresiva de destino va después de la de origen, el código tiene diez caracteres. Este capítulo enseña a comprobar cada una de esas reglas en milisegundos, sin base de datos ni pantalla, y a saber que la prueba sirve porque se la vio fallar. Cuando la regla necesita preguntar algo afuera, enseña qué se pone en lugar de ese «afuera» y cómo se elige. Responde: ¿cómo verifico una regla del tramo sin base ni pantalla?

**Para quién.** El practicante que construye el tramo con superficie (escenario E1 del marco de referencia, el alta del tramo) y después el bacheo (E2), y que en el Plan de Trabajo de la PPS tiene a cargo las «unitarias de reglas y autorización» de la tarea 8<!-- etapa 6: PC:L344 -->. Los escenarios E1 a E7 y los contextos C1 a C5, más CTX-EXISTENTE (la aplicación que ya existe, a la que la guía 6 le agrega la IA), están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->); aquí se usan por su id. Sirve también a quien lee las guías 5, 6 y 7, cuyos capítulos de pruebas piden este.

**Qué deja.** Escribir la prueba unitaria de una regla del tramo con preparar, actuar y verificar; verla en rojo al romper la regla a propósito y en verde al reponerla; y elegir, para cada colaborador que la regla necesita, qué clase de doble lo reemplaza. Se comprueba con un caso en verde y uno en rojo, con la falla registrada: reproducir los pasos 2 a 4 de la salida de EJ-N5.7. Es el punto 2 de la definición de terminado del Plan: «regla en la capa de aplicación con pruebas unitarias»<!-- etapa 6: PA:L239 -->. Aquí ese punto se ejercita por dos lados: con la regla de la entidad, en el dominio ([T-N5.2.1](#t-n5-2-1)), y con la del caso de uso, en la capa de aplicación (EJ-N1.13, en [T-N5.2.2](#t-n5-2-2)).

**Qué hay que saber antes.**
- [U-N1.4](#u-n1-4)<!-- etapa 6 --> (guía 1, «Domain»): `Tramo`, `CodigoDeTramo`, `Superficie` y `DomainException`, y por qué las reglas que valen siempre viven en la entidad.
- [U-N1.5](#u-n1-5)<!-- etapa 6 --> (guía 1, «Application: caso de uso y prueba»): el caso de uso `AltaDeTramo`, sus puertos y las siete pruebas sin base de [T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->, que este capítulo clasifica.
- [U-N5.1](#u-n5-1) (esta guía): la pregunta de una prueba y los tres niveles (unitaria, integración y de punta a punta).
- Abrir un contenedor con el SDK de .NET y correr una orden adentro: complemento de Entorno, [U-N6.2](#u-n6-2)<!-- etapa 6 -->.
- Las reglas del tramo se dan hechas en el diccionario de datos v1 del [Caso de estudio, §4.3](#cde-tramo)<!-- etapa 6 -->; cómo se lee un diccionario lo enseña la guía 1, [U-N2.1](#u-n2-1)<!-- etapa 6 -->.

**Temas.** [T-N5.2.1 Unitaria pura](#t-n5-2-1) · [T-N5.2.2 Stub, fake y mock](#t-n5-2-2) · [T-N5.2.3 Unitarias de autorización](#t-n5-2-3)

<a id="t-n5-2-1"></a>
### T-N5.2.1 Unitaria pura

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N5.7 (AC, con `SALIDA.md`) · EJ-N5.1 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la prueba de una sola regla del tramo dándole una entrada y mirando una salida, sin base, sin pantalla y sin nada que la reemplace; y a romper la regla a propósito para ver que la prueba se da cuenta.

**Qué se necesita.** C# básico, el `Tramo` de [U-N1.4](#u-n1-4)<!-- etapa 6 --> y un contenedor con el SDK de .NET 10.0.403, o ese SDK instalado.

La regla «un tramo sin código está incompleto» decide si un tramo cargado desde QGIS aparece en la lista de los que hay que completar. Si se rompe, nadie lo nota en la pantalla del alta, porque el alta desde la aplicación exige código. Esta sección muestra la prueba más chica que puede responder si la regla sigue en pie: crea un tramo, mira una propiedad, y nada más. La prueba vive en el dominio, la capa más adentro, donde la regla no conoce ni la base ni la pantalla. Por eso no hace falta reemplazar nada. La sección termina con la prueba en rojo: sin esa falla vista, una prueba en verde no demuestra que mire algo.

#### 2. Definición

Términos de apoyo, en una frase cada uno. El **sistema bajo prueba** ([T-N5.1.2](#t-n5-1-2)) es aquí el método `Tramo.Crear` y la propiedad `EstaIncompleto`. Un **colaborador** es un objeto del que el sistema bajo prueba depende para hacer su trabajo, como el repositorio de un caso de uso (*Pruebas unitarias y arquitectura*, la guía del laboratorio Lab-Documentos; en adelante, `TUA`, §1). **NUnit** es la biblioteca de pruebas de los ejemplos: marca cada prueba con `[Test]` y la verifica con `Assert.That`. La prueba unitaria y el proyecto de pruebas ya se presentaron en la guía 1, [T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->.

**¿Qué prueba ve fallar una sola regla del tramo con sólo darle una entrada y mirar la salida, sin dobles, base ni pantalla?**

**Respuesta: la unitaria pura, que llama a la regla con un dato y compara lo que devuelve con lo esperado.**

Resuelve dónde está el error cuando algo se rompe. `PAN`, el *Panorama de pruebas automatizadas* ([T-N5.1.1](#t-n5-1-1)), dice qué detecta la unitaria que los otros niveles no ven: «Un error en una regla, en el lugar exacto» (`PAN` §3.1). Para la capa de dominio, `PAN` fija la forma: «Unitaria pura: entrada → salida», y los dobles: «Ninguno; no hay colaboradores» (`PAN` §4.2, fila Dominio). `TUA` da el motivo: el dominio «es la capa más adentro, y la regla de dependencia le prohíbe conocer nada de afuera» (`TUA` §3.2). Si nada de afuera entra, nada hay que reemplazar. El Plan de Trabajo de la PPS pide lo mismo para el caso: reglas de negocio «probadas sin base ni pantalla»<!-- etapa 6: PC:L230 -->.

**Qué no es:** una prueba que necesita a otro objeto para responder. Si para probar la regla hay que pasarle un repositorio, aunque sea una lista en memoria, la prueba ya no es pura: es la de [T-N5.2.2](#t-n5-2-2), que elige ese reemplazo. Tampoco es una prueba con base, ni siquiera con SQLite (una base en un archivo) o una base en memoria: «si para probar una regla hace falta construir un `DbContext`, un `HttpClient` o un `ViewModel`, la regla no está en el dominio» (`TUA` §3.2). Y no es la prueba del repositorio falso de la guía 1 ([T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->): esa prueba el caso de uso, que sí tiene colaboradores.

**¿Cómo sé que mi prueba prueba algo?**

**Respuesta: viéndola en rojo una vez, con la regla rota a propósito, antes de creerle el verde.**

Resuelve la prueba que pasa siempre. Una prueba mal escrita (que compara la salida consigo misma, o que mira otra propiedad) pasa con la regla buena y con la rota, y la suite queda en verde sin cuidar nada. `PAN` lo dice así: «Una prueba que nunca se vio en rojo no demostró nada» (`PAN` §7.6). Se rompe la regla en el código de producción, se corre la prueba, se lee qué falló y por qué, y se repone. Ese cambio hecho a propósito para ver la prueba en rojo una vez es la **falla provocada**. **Qué no es:** una suite en verde. El verde dice que las pruebas pasan; no dice que alguna de ellas mire la regla. Tampoco es escribir la prueba antes que el código, el desarrollo guiado por pruebas: ese orden es otra práctica, que `TUA` deja fuera de su alcance (§9) y que esta guía no exige. Lo que se exige es la falla vista, escrita la prueba antes o después.

**La forma de la prueba: preparar, actuar, verificar.** Es el patrón «Arrange, Act, Assert», que Microsoft describe en tres pasos: «Arrange your objects, create, and configure them as necessary», «Act on an object» y «Assert that something is as expected» (Microsoft Learn, *Best practices for writing unit tests*; en adelante, *Best practices*). Una sola acción por prueba: con dos, «you can't guarantee that all Assert tasks execute» (*Best practices*, «Avoid multiple Act tasks»). Por eso EJ-N5.7 tiene dos pruebas y no una con dos afirmaciones.

**Qué valores se prueban.** Los bordes: «Un valor de cada lado de cada límite, y los valores que no son valores: vacío, blancos, nulo» (`TUA` §3.1). En la regla del tramo incompleto, el límite es tener código o no tenerlo, y el valor que no es valor es el nulo: por eso EJ-N5.7 prueba un tramo sin código y uno con código.

El artefacto que deja esta sección, una regla con su unitaria en verde y vista en rojo, es el que necesita la pregunta siguiente: cuando la regla no está sola, como el alta que pregunta si la ruta existe, ¿qué se pone en lugar de lo que pregunta? ([T-N5.2.2](#t-n5-2-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Cada regla del tramo del diccionario que vive en la entidad tiene su unitaria pura: el código incompleto, el formato del código, el orden y la precisión de las progresivas | C4: la superficie es una entrada de `Tramo.Crear`; un valor fuera del catálogo es otra unitaria de la misma creación |
| E2 | Las reglas del bacheo que viven en su entidad se prueban igual; la cadena de la guía 1 trae `BacheoTests` en el proyecto de pruebas del dominio | — |
| E3 | La regla de EJ-N5.7 es la del tramo que llega desde QGIS sin código. La unitaria prueba la regla de la entidad, pero QGIS escribe directo en la base y no pasa por ella: esa vía se prueba contra la base, en [U-N5.4](#u-n5-4) | C5, estado de carga del dato: el tramo incompleto es justamente un dato parcial |
| E4 | La unitaria corre en una computadora sin base, con el SDK o con el contenedor, y da lo mismo en cada corrida | — |
| E5, E6 | No aplica: son de la extensión opcional y el compromiso no tiene reglas propias para ellos | — |
| E7 | Al partir la historia en tareas, cada regla del diccionario que se va a escribir anota su unitaria y el caso que la rompe | Ver el párrafo de abajo |

En C1, el método, cambia de dónde sale la regla y cuándo se escribe la prueba. Con el método tradicional, la regla sale del diccionario y de la historia, y la prueba se escribe con el código. Con SDD, el desarrollo guiado por especificaciones, sale de la especificación, y la unitaria se escribe antes que el código, en la guía 5 ([U-N8.3](#u-n8-3)<!-- etapa 6 -->). En los dos: escribir, ver en rojo, corregir.

#### 4. Ejemplos concretos

**EJ-N5.7 (AC, con `SALIDA.md`).** Demuestra la unitaria pura de una sola regla del tramo, «un tramo sin código está incompleto», con la falla provocada. Precondiciones: Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, o el SDK 10.0.403 que fija `global.json`; el repositorio de guías clonado; red para el primer restore. Paquetes, del `Directory.Packages.props` de la raíz, las versiones del laboratorio de pruebas, con su fecha de publicación en nuget.org: NUnit 4.3.2 (2024-12-28; la vigente, 5.0.0, del 2026-09-27, es un salto de versión mayor que no se corrió), NUnit3TestAdapter 5.0.0 (2025-02-07) y Microsoft.NET.Test.Sdk 17.14.0 (2025-05-20). Resultado esperado: dos pruebas en verde; con la regla rota, una sola en rojo. Dónde: `Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/`, con `README.md` y `SALIDA.md` (corrida del 2026-12-09, 20:29)<!-- etapa 6: sumar la revisión publicada del repositorio de guías (fase 1165) -->. Los datos, `RN99990020` del km 0 al 12,5 y un tramo sin código del km 0 al 3, son ILUSTRATIVO, del conjunto de ejemplo del caso.

El ejemplo no copia el dominio: referencia por ruta relativa el `Domain` del último paso de la cadena del tramo de la guía 1, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/`. La regla que prueba es una línea de su `Tramo.cs`, que se escribió en [U-N1.4](#u-n1-4)<!-- etapa 6 -->:

```csharp
// Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs, línea 28
public bool EstaIncompleto => Codigo is null;
```

El código puede faltar a propósito: un tramo cargado desde QGIS sin código existe igual y queda incompleto; que el alta desde la aplicación lo exija es una regla del caso de uso, no de la entidad (el comentario de `Codigo` en ese mismo archivo). Por eso esta regla vive en el dominio y se prueba sin colaboradores.

Los tres archivos que se escriben a mano. El proyecto de pruebas:

```xml
<!-- tests/EJ-N5.7.Tramos.Domain.UnitTests/EJ-N5.7.Tramos.Domain.UnitTests.csproj -->
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Domain.UnitTests</RootNamespace>
    <AssemblyName>Tramos.Domain.UnitTests</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
  </PropertyGroup>

  <!-- Las versiones salen del Directory.Packages.props de la raíz del repo. -->
  <ItemGroup>
    <PackageReference Include="Microsoft.NET.Test.Sdk" />
    <PackageReference Include="NUnit" />
    <PackageReference Include="NUnit3TestAdapter" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

  <!-- El Domain del último paso de la cadena del tramo (guía 1), por ruta relativa: no se copia. -->
  <ItemGroup>
    <ProjectReference Include="..\..\..\..\01-Clean\EJ-N3.16-DTO-Y-Mapeo\src\EJ-N3.16.Tramos.Domain\EJ-N3.16.Tramos.Domain.csproj" />
  </ItemGroup>

</Project>
```

Las dos pruebas:

```csharp
// tests/EJ-N5.7.Tramos.Domain.UnitTests/TramoIncompletoTests.cs
namespace Tramos.Domain.UnitTests;

// La regla, del diccionario de datos v1 (campo «Código»): un tramo sin código está incompleto.
// Cada prueba da una entrada a Tramo.Crear y mira una salida, EstaIncompleto: una prueba por cada lado
// del límite (sin código y con código). Sin base, sin pantalla y sin dobles.
// Datos del conjunto de ejemplo del caso: RN99990020, del km 0 al 12,5 (ILUSTRATIVO).
public class TramoIncompletoTests
{
    [Test]
    public void Un_tramo_sin_codigo_esta_incompleto()
    {
        // Preparar: la entrada es un tramo sin código, como llega desde QGIS.
        CodigoDeTramo? sinCodigo = null;

        // Actuar
        var tramo = Tramo.Crear(sinCodigo, Superficie.NoPavimentada, 0m, 3m);

        // Verificar: una sola salida, la de la regla.
        Assert.That(tramo.EstaIncompleto, Is.True);
    }

    [Test]
    public void Un_tramo_con_codigo_no_esta_incompleto()
    {
        var codigo = CodigoDeTramo.Crear("RN99990020");

        var tramo = Tramo.Crear(codigo, Superficie.Pavimentada, 0m, 12.5m);

        Assert.That(tramo.EstaIncompleto, Is.False);
    }
}
```

La solución del ejemplo, que sólo lista el proyecto de pruebas:

```xml
<!-- EJ-N5.7-Tramo-Incompleto.slnx -->
<Solution>
  <Folder Name="/tests/">
    <Project Path="tests/EJ-N5.7.Tramos.Domain.UnitTests/EJ-N5.7.Tramos.Domain.UnitTests.csproj" />
  </Folder>
</Solution>
```

Los nombres dicen la regla y el resultado, y se leen en la salida sin abrir el código. Microsoft propone otra forma, con tres partes: el método, el escenario y el comportamiento esperado (*Best practices*, «Follow test naming standards»). Los ejemplos de la guía usan frases en español con guiones bajos: es criterio de esta guía, porque el lector ve la regla entera en la línea `Failed`.

**Paso 1: abrir el contenedor**, desde la raíz del repositorio de guías (las órdenes de los pasos siguientes se escriben adentro):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

**Paso 2: compilar y correr las pruebas.**

```bash
dotnet build EJ-N5.7-Tramo-Incompleto.slnx
dotnet test EJ-N5.7-Tramo-Incompleto.slnx --no-build --logger "console;verbosity=normal"
```

El build da `0 Warning(s)` y `0 Error(s)`, y compila también el `Domain` de EJ-N3.16 por la referencia. Las pruebas:

```text
  Passed Un_tramo_con_codigo_no_esta_incompleto [4 ms]
  Passed Un_tramo_sin_codigo_esta_incompleto [< 1 ms]

Test Run Successful.
Total tests: 2
     Passed: 2
```

**Paso 3: la falla provocada.** Se cambia una línea de `Tramo.cs` para que la regla diga siempre «completo», se corren las pruebas, y se guarda antes una copia para reponerla:

```bash
D=../../01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain
cp $D/Tramo.cs /tmp/Tramo.cs.orig
sed -i 's/public bool EstaIncompleto => Codigo is null;/public bool EstaIncompleto => false;/' $D/Tramo.cs
grep -n EstaIncompleto $D/Tramo.cs
dotnet test EJ-N5.7-Tramo-Incompleto.slnx --logger "console;verbosity=normal"
```

El cambio, visto como diferencia:

```diff
--- Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/Tramo.cs
+++ (la regla rota, sólo para ver el rojo)
-    public bool EstaIncompleto => Codigo is null;
+    public bool EstaIncompleto => false;
```

La salida:

```text
  Passed Un_tramo_con_codigo_no_esta_incompleto [3 ms]
  Failed Un_tramo_sin_codigo_esta_incompleto [20 ms]
  Error Message:
     Assert.That(tramo.EstaIncompleto, Is.True)
  Expected: True
  But was:  False

[…]
Test Run Failed.
Total tests: 2
     Passed: 1
     Failed: 1
```

La orden sale con código 1. Falla una sola prueba, la que mira la regla rota, y el mensaje dice qué esperaba y qué recibió. La prueba del tramo con código sigue en verde: con la regla rota, ese tramo sigue «completo», así que esa prueba sola no habría visto el daño. Es el motivo de probar los dos lados del límite.

**Paso 4: reponer la regla y volver al verde.**

```bash
cp /tmp/Tramo.cs.orig $D/Tramo.cs
grep -n EstaIncompleto $D/Tramo.cs
dotnet test EJ-N5.7-Tramo-Incompleto.slnx --logger "console;verbosity=normal"
```

El `grep` muestra `28:    public bool EstaIncompleto => Codigo is null;` y vuelven las dos en verde (`Passed: 2`). La copia de `/tmp` vive dentro del contenedor: si se sale antes del paso 4, `Tramo.cs` queda roto en el repositorio, y se repone desde git, porque es un archivo versionado. La salida completa de los cuatro pasos está en `SALIDA.md`.

La cadena de la guía 1 ya trae una prueba de la misma regla, `Crear_sin_codigo_da_un_tramo_incompleto`, entre las pruebas del dominio que acompañan a `Tramo` desde EJ-N1.12. EJ-N5.7 la toma aparte para mirarla con los ojos de esta guía: una sola regla, una entrada, una salida y el rojo provocado.

**EJ-N5.1 (E).** Demuestra cómo se eligen los casos de una regla: los bordes. Precondiciones: ninguna para leerlo. Resultado esperado, según `TUA` §3.1: seis casos para la regla del nombre de una localidad, que exige al menos tres caracteres después de recortar los espacios. Son el válido, el válido que parece inválido (con espacios), el corto, el corto disfrazado de largo (con espacios), el vacío y el nulo; cada uno «tiene un motivo» (`TUA` §3.1). Usa `[TestCase(..., ExpectedResult = ...)]` de NUnit: una línea por caso, y la prueba devuelve el valor que se compara. Dónde: Lab-E2E.WebBlazor (repositorio público), `tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs`, líneas 13 a 19, revisión `59399ba` (último cambio del archivo, `946d023`). Según el registro del laboratorio, 49 casos de reglas corrieron en 25 ms el 2026-09-12 (`TUA` §2.1), y el mensaje del commit `946d023` (2026-09-18) repite «49+13+18 unitarias/API/VM». Aquí no se volvió a correr, pero el recuento se puede contar en el código: en `59399ba`, los dos archivos de `tests/MovilidadUrbana.UnitTests/` declaran 49 casos, 46 `[TestCase]` y 3 `[Test]` sin argumentos (leídos con `git show 59399ba:<archivo>`), los mismos que en la revisión anterior a `946d023`.

#### 5. Preguntas guía

- En EJ-N5.7, si la regla rota fuera `EstaIncompleto => true`, ¿qué prueba se pondría en rojo, y cuántas seguirían en verde? Anotalo antes de correrlo. *Pista:* el paso 3 de la parte 4 y el comentario que sigue a la salida: cada prueba mira un lado del límite.
- Si alguien rompiera la regla más importante del tramo, ¿qué prueba fallaría? Elegí una regla del diccionario del tramo y nombrá la prueba. *Pista:* la tabla del tramo en `Caso-De-Estudio.md` §4.3, columna «Dónde se valida»: las que dicen «Dominio» son de esta sección.
- Te pasan una «unitaria» del tramo que necesita una cadena de conexión para correr: ¿qué es, y qué le falta para ser la de esta sección? *Pista:* el segundo «qué no es» de la parte 2 y la señal de alarma que cita de `TUA` §3.2.
- ¿Qué casos le faltan a una regla probada con un solo valor válido? *Pista:* «Qué valores se prueban», en la parte 2, y EJ-N5.1 en la parte 4.
- ¿Cuándo no aplica? Cuando la regla necesita preguntar algo afuera de la entidad, como si la ruta existe; cuando vive en la base, como el código único; o cuando la promesa es de la pantalla. *Pista:* la primera es [T-N5.2.2](#t-n5-2-2), la segunda [U-N5.4](#u-n5-4) y la tercera [U-N5.5](#u-n5-5); el criterio para elegir es el de [T-N5.1.4](#t-n5-1-4).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una prueba que crea un tramo con código y afirma que no está incompleto, y nada más | Las dos: con código, completo; sin código, incompleto. La primera sola pasa también con la regla rota a `false` |
| `Assert.That(tramo, Is.Not.Null)` | `Assert.That(tramo.EstaIncompleto, Is.True)`: afirma sobre la salida de la regla |
| Tres acciones y tres afirmaciones en una sola prueba | Una prueba por acción; el nombre de la que falla dice qué regla se rompió |
| «La suite está en verde, la regla está probada» | «Rompí la regla, falló `Un_tramo_sin_codigo_esta_incompleto` con `Expected: True But was: False`, y la repuse» |
| La «unitaria» del dominio abre SQLite «por las dudas» | Sin base: si la regla necesita algo de afuera, no está en el dominio |

**Antipatrones.** Probar sólo el caso feliz; afirmar que el objeto existe en lugar de afirmar la regla; meter un `if` o un bucle dentro de la prueba («avoid manual string concatenation, logical conditions, such as `if`, `while`, `for`, and `switch`», *Best practices*); dar por buena una prueba que nunca se vio en rojo; copiar el código de producción al proyecto de pruebas en lugar de referenciarlo; dejar la regla rota después de ver el rojo.

**Puntos clave.**
- Una regla del dominio se prueba con una entrada y una salida, sin base, sin pantalla y sin dobles.
- Se prueban los dos lados de cada límite, y el valor que no es valor.
- Una acción y una afirmación de la regla por prueba; el nombre dice la regla.
- Una prueba vale cuando se la vio fallar con la regla rota, y volver al verde al reponerla.

#### 7. Anexo

Plantilla comentada de una unitaria pura, con la pregunta de cada parte:

```csharp
// ¿Qué regla del diccionario prueba, y en qué entidad vive? (una sola por prueba)
[Test]
public void <La_regla_y_el_resultado_en_una_frase>()
{
    // Preparar: ¿cuál es la entrada más chica que pone a la regla en uno de sus lados?
    // Actuar: ¿qué método de la entidad se llama, una sola vez?
    // Verificar: ¿qué salida de la regla se compara, y con qué valor?
}
// ¿Qué línea del código de producción se rompe para verla en rojo, y qué mensaje se espera?
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre | ¿Qué regla y qué resultado se leen en la línea `Passed` o `Failed`, sin abrir el código? |
| Preparar | ¿Qué valor está en el borde: el de un lado, el del otro, o el que no es valor? |
| Actuar | ¿Cuál es la única llamada al sistema bajo prueba? |
| Verificar | ¿Qué salida de la regla mira, y no otra cosa del objeto? |
| Vista en rojo | ¿Qué cambio de una línea rompe la regla, y qué prueba tiene que fallar? |

La plantilla del caso de prueba de la guía, `Plantilla-Caso-De-Prueba.md`, trae un campo «vista en rojo» con la misma pregunta; se presenta en [T-N5.6.1](#t-n5-6-1).

**Lista de verificación.**
- [ ] La prueba no referencia Infrastructure, la API, el panel ni ningún paquete de base.
- [ ] Cada prueba tiene una sola acción y afirma sobre la salida de la regla.
- [ ] Están los dos lados del límite, y el nulo o vacío si la regla los admite.
- [ ] Se vio en rojo con la regla rota, con el mensaje anotado, y volvió al verde.
- [ ] El código de producción se referencia; no se copió.

**Fuentes.** [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), revisión `82b2fe1` (último cambio de `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/`): `Pruebas-Unitarias-Y-Arquitectura.md` (`TUA`), §1, §2.1, §3.1, §3.2 y §9; `Panorama-De-Pruebas-Automatizadas.md` (`PAN`), §3.1, §4.2 y §7.6; consultados el 2026-12-09. [Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor) (repositorio público), `tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs`, revisión `59399ba`, consultado el 2026-12-09. Microsoft Learn, [*Best practices for writing unit tests*](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices) (actualizada el 2026-12-04), consultada el 2026-12-09. nuget.org, [NUnit 4.3.2](https://www.nuget.org/packages/NUnit/4.3.2), [NUnit3TestAdapter 5.0.0](https://www.nuget.org/packages/NUnit3TestAdapter/5.0.0) y [Microsoft.NET.Test.Sdk 17.14.0](https://www.nuget.org/packages/Microsoft.NET.Test.Sdk/17.14.0), consultado el 2026-12-09. Repositorio de guías: `Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/SALIDA.md` (2026-12-09) y `01-Marco-De-Referencia/Caso-De-Estudio.md`, §4.3.

<a id="t-n5-2-2"></a>
### T-N5.2.2 Stub, fake y mock

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N5.5 (E) · EJ-N1.13 (AC, guía 1: ver [T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir qué se pone en lugar de un colaborador que la prueba no quiere ejercitar, a nombrar esa pieza por lo que hace (stub, fake, spy o mock), y a reconocer lo que no conviene reemplazar.

**Qué se necesita.** [T-N5.2.1](#t-n5-2-1), y el caso de uso `AltaDeTramo` con sus tres puertos y sus pruebas, de la guía 1 ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 --> y [T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->).

El alta de un tramo no puede decidir sola: pregunta si la ruta existe y si el código está libre, guarda y confirma. Para probar esas reglas sin base, la guía 1 le pasó al caso de uso tres clases escritas en el proyecto de pruebas, y dijo que elegir entre ellas era tarea de esta guía. Esta sección les pone nombre. Cada una hace un trabajo distinto: una contesta lo que se le pide, otra funciona de verdad pero atajando, y otra anota lo que le pasó para que la prueba lo pregunte después. El nombre no es un detalle: dice sobre qué afirma la prueba, y quien la lee sabe qué está verificando. La sección termina con lo que no se reemplaza nunca: lo que se está probando, y lo que vive en la base.

#### 2. Definición

**¿Qué pongo en lugar de un colaborador que no quiero ejercitar?**

**Respuesta: un doble de prueba, un objeto que lo reemplaza durante la prueba y que la prueba controla.**

Resuelve dos cosas. Deja probar la regla del caso de uso sin levantar lo que el colaborador real necesita, como la base. Y deja elegir qué responde el colaborador, para llevar la regla a cada uno de sus lados. El nombre viene de Gerard Meszaros: «Meszaros uses the term Test Double as the generic term for any kind of pretend object», como lo cuenta Martin Fowler en *Mocks Aren't Stubs* (en adelante, Fowler). Sin una costura no hay doble: el colaborador tiene que llegar desde afuera, por una interfaz recibida en el constructor (`TUA` §1, «Costura»), que es lo que la guía 1 armó con los puertos ([U-N1.3](#u-n1-3)<!-- etapa 6 -->). **Qué no es:** un sustituto de la base para lo que vive en la base. El código único o la clave foránea los hace cumplir PostgreSQL, y un doble del repositorio responde lo que la prueba le dice, no lo que la base haría: eso se prueba contra la base real, en [U-N5.4](#u-n5-4). Tampoco es un colaborador real configurado para la prueba, como una base SQLite en un archivo: eso es una integración chica (`TUA` §4.2).

Fowler resume las cinco clases de Meszaros. Cada una es un bloque de abajo; el dummy, el que «passed around but never actually used», sólo rellena un parámetro que el caso no toca, y no se trata aparte (Fowler).

**¿Qué reemplazo alcanza cuando la prueba sólo necesita que el colaborador conteste algo fijo?**

**Respuesta: un stub, que devuelve respuestas preparadas y no hace nada más.**

En palabras de Fowler, los stubs «provide canned answers to calls made during the test». Resuelve controlar lo que el colaborador responde: que la ruta `RN9999` exista y la `RN1234` no, sin una tabla de rutas. **Qué no es:** un fake. El stub no trabaja: no guarda, no busca, no recuerda; si se le agrega un dato, no lo ve después. Tampoco es un mock: la prueba no le pregunta nada al stub; afirma sobre el resultado del sistema bajo prueba (`TUA` §5.2).

**¿Qué reemplazo hace falta cuando el colaborador tiene que funcionar de verdad, pero sin lo caro?**

**Respuesta: un fake, una implementación que funciona pero ataja.**

Fowler: los fakes «actually have working implementations, but usually take some shortcut». El atajo típico es la lista en memoria en lugar de la tabla. Resuelve las reglas que dependen de lo que se hizo antes en la misma prueba: si se guardó un tramo con `RN99990020`, el segundo alta con el mismo código tiene que encontrarlo. **Qué no es:** una base en memoria. El fake no simula SQL ni transacciones: implementa sólo lo que el puerto promete. Y no es el proveedor *in-memory* de EF Core, que el equipo de EF Core desaconseja como doble de la base (`PAN` §5.1).

**¿Qué reemplazo deja preguntar, al final, qué le pidió el sistema bajo prueba?**

**Respuesta: un spy, que contesta como un stub y además anota cómo lo llamaron.**

Fowler: los spies son «stubs that also record some information based on how they were called». Resuelve las reglas cuya promesa es una llamada: «confirma una sola vez», «vuelve a la lista». La prueba actúa, y después le pregunta al spy cuántas veces lo llamaron. **Qué no es:** un mock. El spy no sabe de antemano qué tiene que pasar; anota, y la afirmación la escribe la prueba.

**¿Qué reemplazo trae escrito de antemano lo que el sistema bajo prueba tiene que pedirle, y falla si no lo pide?**

**Respuesta: un mock, un objeto programado con expectativas.**

Fowler: los mocks son «objects pre-programmed with expectations». Es el único que verifica el comportamiento y no el estado: «Of these kinds of doubles, only mocks insist upon behavior verification. The other doubles can, and usually do, use state verification» (Fowler). Resuelve las reglas donde importa el orden de las llamadas o que algo no se llame. Se arma casi siempre con una biblioteca; en .NET, Moq, NSubstitute y FakeItEasy son las más usadas (`TUA` §5.1). **Qué no es:** cualquier doble. «Mock» se usa en el habla para todos, y eso confunde: Microsoft llama *fake* a cualquier doble, *stub* al que no entra en el `Assert` y *mock* al que sí, y advierte que esa es la costumbre de .NET y que Fowler y Meszaros usan las palabras «more narrowly» (*Best practices*, «Unit testing terminology»). Esta guía usa las de Meszaros, en la versión de Fowler. Tampoco lo hace un mock la biblioteca con que se arma: «Un `Mock<T>` sobre el que no se hace `Verify` es un stub con otro nombre» (`PAN` §7.4).

**Cómo se elige.** Por lo que se va a afirmar: «Si se afirma sobre el SUT, alcanza un stub o un fake; si se afirma sobre el doble, es un spy o un mock» (`TUA` §5.2). `TUA` agrega cuándo conviene cada uno: el stub o el fake, «casi siempre», porque el estado «es lo que la persona vería»; el spy, «cuando la llamada *es* la promesa»; el mock, «cuando el orden o la ausencia importa» (`TUA` §5.2).

Una precisión que la regla necesita: «sobre el doble» quiere decir sobre cómo lo llamaron, no sobre lo que guarda. Fowler define la verificación de estado como la que decide «whether the exercised method worked correctly by examining the state of the SUT and its collaborators after the method was exercised» (Fowler, «Regular Tests»). Mirar qué quedó en la lista de un fake es mirar ese estado, y el fake sigue siendo un fake; contar cuántas veces se confirmó es mirar la llamada, y eso pide un spy.

```mermaid
flowchart TD
  A["¿Sobre qué afirma la prueba?"] -->|"sobre el estado que quedó: el del sistema bajo prueba o el que guarda el colaborador"| B{"¿El colaborador tiene que recordar lo que pasó en la prueba?"}
  B -->|"no: alcanzan respuestas fijas"| ST["stub"]
  B -->|"sí: funciona, pero en memoria"| FK["fake"]
  A -->|"sobre cómo se llamó al colaborador"| C{"¿La expectativa se escribe antes o se pregunta después?"}
  C -->|"se pregunta después"| SP["spy"]
  C -->|"antes, y falla solo si no se cumple"| MK["mock"]
  A -->|"el colaborador ni se usa"| DM["dummy"]
```

**Qué no se reemplaza.** «Lo que se está probando, y lo que se probaría mejor real» (`TUA` §5.3). Un doble del sistema bajo prueba deja una prueba que verifica el doble. Un doble del `DbSet` de EF Core para las consultas tampoco sirve: «properly mocking DbSet query functionality is not possible» (`TUA` §5.3, que cita a EF Core). Si la capa de datos se reemplaza, se reemplaza por la interfaz del repositorio, que EF Core llama «the only approach allowing the comprehensive and reliable stubbing/mocking of the data layer» (`PAN` §5.1).

El artefacto que deja esta sección, cada colaborador del alta con su doble nombrado y el motivo, es el que usa la pregunta siguiente: ¿se puede probar igual, sin host ni base, la regla de quién puede qué? ([T-N5.2.3](#t-n5-2-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El alta del tramo pregunta afuera si la ruta existe y si el código está libre: un stub y un fake de sus puertos dejan probar esas reglas sin base | C4: la superficie no pide doble; es un dato de la entrada |
| E2 | El alta del bacheo se prueba con un fake del repositorio que ya tiene el tramo guardado: EJ-N4.11, `AltaDeBacheoHandlerTests.cs`, con `FakeTramoRepository` y `FakeBacheoRepository` y su `SALIDA.md` (guía 1, [T-N4.3.1](#t-n4-3-1)<!-- etapa 6 -->) | — |
| E3 | No aplica: lo que escribe QGIS vive en la base, con la cuenta del técnico, y ningún doble lo reemplaza. Se prueba en [U-N5.4](#u-n5-4) | — |
| E4 | Las pruebas con dobles corren en cualquier computadora sin base; no reemplazan la prueba contra la base que levanta Docker Compose (la herramienta que arranca juntos, desde un archivo, los contenedores del caso) | — |
| E5 | No aplica en el compromiso: la app de campo se prueba en la guía 7 ([U-N13.7](#u-n13-7)<!-- etapa 6 -->). La técnica, reemplazar la plataforma (navegación, avisos) con dobles, se ve en EJ-N5.5, abajo, y se retoma en [T-N5.5.3](#t-n5-5-3) | C2: cliente MAUI (la app de teléfono), fuera del compromiso |
| E6 | No aplica: la extensión opcional no tiene casos de uso en el compromiso | — |
| E7 | El plan de pruebas decide qué colaboradores van reales en cada nivel ([T-N5.7.1](#t-n5-7-1)) | — |

#### 4. Ejemplos concretos

**EJ-N1.13 (AC, guía 1: ver [T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->).** Esta sección usa sus tres dobles para nombrarlos; el ejemplo completo, con sus seis campos, está en la guía 1. Dónde: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/tests/EJ-N1.13.Tramos.Application.Tests/`, con `SALIDA.md` (corrida del 2026-12-09, 03:27). Los tres archivos se escribieron en [T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->; aquí se clasifican:

| Clase del ejemplo | Qué hace | Qué es, según Meszaros | Por qué |
| --- | --- | --- | --- |
| `FakeConsultaDeRutas` | Contesta si una ruta existe mirando una lista fija que se le da al crearlo | **Stub** | Respuestas preparadas; la prueba nunca le pregunta nada |
| `FakeTramoRepository` | Guarda en una lista y busca en ella si un código ya existe | **Fake** | Funciona: el segundo alta con el mismo código encuentra el primero. El atajo es la lista |
| `FakeUnidadDeTrabajo` | Cuenta cuántas veces se confirmó | **Spy** | Anota cómo lo llamaron, y la prueba lo pregunta: `Assert.That(_unidadDeTrabajo.Confirmaciones, Is.EqualTo(1))` |

Los tres se llaman `Fake…`, como recomienda Microsoft para el nombre genérico (*Best practices*): el nombre de la clase no dice el papel, y el papel lo decide la prueba. Las pruebas también afirman sobre la lista del fake (`Assert.That(_repository.Guardados, Is.Empty)` en las de rechazo): eso es verificar el estado del colaborador, el de la definición de Fowler citada en «Cómo se elige», y por eso `FakeTramoRepository` sigue siendo un fake y no un spy. Ninguno es un mock en el sentido de Meszaros: ninguno trae escrito de antemano qué tiene que pasar. En el habla de Microsoft, en cambio, `FakeUnidadDeTrabajo` y `FakeTramoRepository` serían *mocks*, porque entran en un `Assert`.

Para verlos trabajar, desde la raíz del repositorio de guías:

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

y adentro, `dotnet build EJ-N1.13-Alta-De-Tramo.slnx` y después `dotnet test EJ-N1.13-Alta-De-Tramo.slnx --no-build`. La línea de las pruebas del caso de uso:

```text
Passed!  - Failed:     0, Passed:     8, Skipped:     0, Total:     8, Duration: 60 ms - Tramos.Application.Tests.dll (net10.0)
```

Las órdenes de su falla provocada (se quita del handler la regla del código repetido) están en el paso 3 de esa `SALIDA.md`. Con la regla quitada, el fake guarda el segundo tramo sin quejarse, y falla `El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada` con `Expected: <Tramos.Domain.DomainException> But was: null`; las otras siete siguen en verde. El fake no protege la regla: sólo le da al caso de uso algo que funciona, y la regla tiene que estar en el handler.

**EJ-N5.5 (E).** Demuestra dobles de la plataforma en un cliente móvil: `FakeNavigationService` y `FakeAlertService`, dos clases de pocas líneas escritas a mano, sin biblioteca. Precondiciones: ninguna para leerlo. Resultado esperado: el mismo `FakeNavigationService` hace de spy y el `FakeAlertService` hace de stub, según la prueba. Dónde: Lab-E2E.WebBlazor (repositorio público), `tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs`, líneas 55 a 71, revisión `59399ba` (último cambio del archivo, `946d023`); las pruebas que los usan, en `tests/MovilidadUrbana.MAUI.Tests/LocalidadEditorViewModelTests.cs`, misma revisión. Según el registro del laboratorio, sus 18 casos de ViewModel pasaron el 2026-09-12 (`PAN` §4.2; el mismo «18» está en el mensaje de `946d023`). No se volvió a correr, pero el recuento se puede contar en el código: en `59399ba`, los tres archivos de pruebas de `tests/MovilidadUrbana.MAUI.Tests/` declaran 18 `[Test]` (7 en `EncuestaViewModelTests.cs`, 6 en `LocalidadEditorViewModelTests.cs` y 5 en `LocalidadesViewModelTests.cs`; leídos con `git show`), los mismos que en la revisión anterior a `946d023`.

Cómo leerlo:
- **Spy.** `FakeNavigationService` anota cuántas veces se volvió atrás, en `GoBackCount`. La prueba del formulario inválido afirma `Assert.That(_entorno.Navegador.GoBackCount, Is.Zero)` (`LocalidadEditorViewModelTests.cs`, línea 27): la promesa es «no vuelve a la lista», y es una llamada que no ocurrió.
- **Stub.** `FakeAlertService` tiene `ConfirmResult`, que la prueba pone en `false` para que el diálogo de confirmación conteste «cancelar» (línea 83). La prueba afirma sobre la base, que sigue con dos localidades (línea 87), no sobre el aviso.
- **Lo que no se reemplaza.** `TestEnvironment` compone las capas reales sobre «un archivo SQLite propio del caso» (su comentario de clase): el servicio y el repositorio son los reales. Sólo se reemplaza la plataforma, que en la prueba no existe. Por eso esas pruebas no son unitarias en sentido estricto: «tocan un archivo» (`TUA` §4.2), y el laboratorio las llama por lo que son.

#### 5. Preguntas guía

- En EJ-N1.13, ¿qué pasaría con la prueba del código repetido si `FakeTramoRepository` fuera un stub que siempre contesta «el código no existe»? *Pista:* el bloque del fake en la parte 2 y el renglón de `FakeTramoRepository` en la tabla de la parte 4.
- ¿Qué doble usaste en tu prueba, y por qué no otro? Respondelo diciendo sobre qué afirma la prueba. *Pista:* «Cómo se elige», en la parte 2, y el diagrama.
- Te pasan una prueba donde cada colaborador es un mock de biblioteca con `Setup` para cada llamada, y la prueba sólo afirma el resultado del caso de uso. ¿Qué clase de doble hace falta en realidad, y qué se gana al cambiarlo? *Pista:* el bloque del stub en la parte 2 y la cita de `PAN` §7.4 en el «qué no es» del mock.
- Un compañero «prueba» el código único del tramo con un fake del repositorio. ¿Qué prueba, y qué no? *Pista:* el «qué no es» del doble, en la parte 2, y la fila E3 de la parte 3.
- ¿Cuándo no aplica? Cuando la regla no tiene colaboradores, y la prueba es la pura de [T-N5.2.1](#t-n5-2-1); cuando lo que se quiere saber es lo que hace la base o el host HTTP, y la prueba es de integración ([U-N5.3](#u-n5-3), [U-N5.4](#u-n5-4)). *Pista:* la fila Aplicación de la tabla de `PAN` §4.2, que da las dos salidas.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `MockTramoRepository`, que nunca entra en un `Assert` | El nombre y el papel coinciden con lo que la prueba afirma; si es un stub, se lo llama así o se lo llama `Fake…` y se dice su papel |
| Un mock de biblioteca con veinte `Setup` para una interfaz de la que la prueba usa un método | Un fake o un stub a mano de diez líneas, que se lee entero en la prueba (`TUA` §5.1) |
| El doble del repositorio «prueba» el código único | El código único se prueba contra la base real ([U-N5.4](#u-n5-4)); el doble sólo prueba que el caso de uso pregunta |
| Doblar el caso de uso en la prueba del caso de uso | Se doblan sus colaboradores; el sistema bajo prueba va real |
| La prueba afirma que se llamó a `AddAsync` y nada más | Afirma el resultado (qué quedó guardado, qué se devolvió) y, si la promesa es una llamada, cuántas veces |

**Antipatrones.** Llamar «mock» a todo; afirmar sobre las llamadas cuando lo que importa es el resultado, y atar la prueba a cómo está escrito el código; doblar `DbSet`; doblar todo «para que sea unitaria» y perder la única verificación de las consultas (`TUA` §4.2); un fake con lógica propia tan larga que necesita sus propias pruebas.

**Puntos clave.**
- Un doble reemplaza a un colaborador; se elige por lo que la prueba va a afirmar.
- Stub: respuestas fijas. Fake: funciona, atajando. Spy: anota y se le pregunta. Mock: trae la expectativa escrita.
- Lo que se prueba y lo que vive en la base no se doblan.
- El nombre de la clase no decide su papel: lo decide la prueba.

#### 7. Anexo

Plantilla comentada para elegir y declarar un doble, en el proyecto de pruebas:

```csharp
// ¿Qué puerto reemplaza? (la interfaz que el sistema bajo prueba recibe por constructor)
// ¿Sobre qué afirma la prueba: el resultado del sistema bajo prueba, o lo que se le pidió a este doble?
// ¿Qué clase es, entonces: stub, fake, spy o mock? Decilo en el comentario de la clase.
public class Fake<Puerto> : I<Puerto>
{
    // Stub: ¿qué respuestas fijas necesita el caso?
    // Fake: ¿qué guarda, y dónde (una lista)?
    // Spy: ¿qué anota de cada llamada, y qué propiedad lo expone?
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Puerto | ¿Qué interfaz del caso de uso reemplaza, y por qué no se usa la real en esta prueba? |
| Papel | ¿La prueba afirma sobre el sistema bajo prueba o sobre el doble? |
| Respuestas | ¿Qué contesta, y quién se lo fija: el constructor o la prueba? |
| Registro | Si es spy, ¿qué anota, y qué prueba lo pregunta? |
| Lo que no hace | ¿Qué regla de la base no simula, y en qué prueba de integración se cubre? |

**Lista de verificación.**
- [ ] Cada doble reemplaza un puerto recibido por constructor, no el sistema bajo prueba.
- [ ] El comentario de la clase dice su papel (stub, fake, spy o mock).
- [ ] Ninguna regla que vive en la base se da por probada con un doble.
- [ ] Si el doble es un spy o un mock, la llamada que verifica es la promesa de la regla.
- [ ] El doble se lee entero; si necesita pruebas propias, sobra.

**Fuentes.** Fowler, M., [*Mocks Aren't Stubs*](https://martinfowler.com/articles/mocksArentStubs.html), secciones «Regular Tests» y «The Difference Between Mocks and Stubs», consultado el 2026-12-09. Microsoft Learn, [*Best practices for writing unit tests*](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices), «Unit testing terminology», consultada el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), revisión `82b2fe1`: `TUA` §1, §4.2, §5.1, §5.2 y §5.3; `PAN` §4.2, §5.1 y §7.4; consultados el 2026-12-09. [Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor) (repositorio público), revisión `59399ba`: `tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs` y `LocalidadEditorViewModelTests.cs`, consultados el 2026-12-09. Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/tests/EJ-N4.11.Tramos.Application.Tests/AltaDeBacheoHandlerTests.cs`, con su `SALIDA.md` (2026-12-09).

<a id="t-n5-2-3"></a>
### T-N5.2.3 Unitarias de autorización

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: ninguno propio (A CONSTRUIR) · EJ-N3.12 (AC, guía 1: ver [T-N3.4.4](#t-n3-4-4)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A separar, en una regla de permisos, la decisión («esta cuenta puede, con este recurso») de todo lo que la rodea (el host HTTP, la sesión, la base), para probarla como una regla más.

**Qué se necesita.** [T-N5.2.1](#t-n5-2-1) y [T-N5.2.2](#t-n5-2-2); la matriz nivel × operación y las políticas por nivel de la guía 1 ([U-N3.4](#u-n3-4)<!-- etapa 6 -->).

El Plan de Trabajo de la PPS pide, en la tarea 8, «unitarias de reglas y autorización»<!-- etapa 6: PC:L344 -->. Las de reglas son las de las dos secciones anteriores. Las de autorización tienen un problema: en ASP.NET Core la decisión de permisos vive en el borde, junto al host y a la sesión, y la cadena de la guía 1 la prueba entera, con la aplicación levantada y la base. Esta sección muestra qué parte de esa decisión es una regla con entrada y salida, y por lo tanto se puede probar sin host ni base. El ejemplo de esta guía está A CONSTRUIR; la sección dice qué tiene que demostrar y con qué se compara.

#### 2. Definición

**Pregunta: la de [T-N5.2.1](#t-n5-2-1)**, aplicada a la regla de quién puede qué: ¿qué prueba ve fallar una sola regla de permisos con sólo darle una entrada y mirar la salida, sin base ni pantalla?

**Respuesta: la unitaria de autorización, que le da a la regla una cuenta y un recurso y mira si la deja pasar.**

Resuelve el lugar exacto del error de permisos. Si una cuenta de carga de la zona 1 puede dar de alta en una ruta de la zona 2, la prueba que entra por HTTP lo ve como un 201 que debió ser 403, pero no dice si falló la regla, la configuración de la política o la lectura del recurso. La unitaria mira sólo la regla. En ASP.NET Core la regla con lógica propia se escribe en un manejador de autorización, que recibe un `AuthorizationHandlerContext`: el objeto que «contains authorization information used by IAuthorizationHandler» (Microsoft Learn, API de ASP.NET Core 10.0). Se construye con los requisitos, el usuario (`ClaimsPrincipal`, la cuenta con sus reclamos, como el nivel y la zona) y el recurso; el manejador marca el requisito con `Succeed`, y la propiedad `HasSucceeded` es el «flag indicating whether the current authorization processing has succeeded» (misma página). Esa es la entrada y la salida: una cuenta y un recurso, y verdadero o falso.

**Qué no es:** la prueba de la matriz nivel × operación por HTTP. Esa prueba entra como un cliente, con la aplicación levantada en el proceso y la base, y responde si el endpoint devuelve 403; es de [U-N5.3](#u-n5-3). Tampoco es la prueba de las cuentas de la base, la de la aplicación, la del técnico y la de consulta, que la base hace cumplir y se prueban en [U-N5.4](#u-n5-4). Y no toda la autorización es una regla con lógica: las políticas por nivel de la guía 1 se declaran en la configuración ([T-N3.4.3](#t-n3-4-3)<!-- etapa 6 -->), y lo que hay que probar de ellas es que estén aplicadas al endpoint, que es una pregunta de integración. Es criterio de esta guía: la unitaria de autorización va donde hay una decisión escrita en código, como un manejador.

**Una regla con entrada y salida, como la del tramo.** La misma pregunta de [T-N5.2.1](#t-n5-2-1) vale aquí: ¿cuál es la entrada más chica que pone a la regla en cada lado? Para una regla de zona, la cuenta de la zona del recurso, la de otra zona, la cuenta sin zona y la que pasa por otra rama de la condición. En `MismaZonaHandler` esa rama es el administrador, que no tiene zona y pasa por su rol (`MismaZona.cs`): «sin zona» pasa siendo nivel 4 y queda afuera siendo nivel 2 (los niveles de cuenta del caso: 2, carga; 4, administrador; [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->) (EJ-N3.12, `SALIDA.md`, paso 5). Y la misma prueba vista en rojo: se rompe la condición del manejador y tiene que fallar la prueba del lado que cuida. La regla de dependencia ubica el manejador en la API, la capa de afuera ([T-N3.4.4](#t-n3-4-4)<!-- etapa 6 -->); que sea de afuera no le impide tener una unitaria, porque el manejador no pide base ni host: pide un contexto que la prueba arma.

El artefacto que deja esta sección es la lista de reglas de permisos del caso que tienen lógica propia, cada una con los casos de sus dos lados. Es lo que usa la pregunta del capítulo siguiente: ¿cómo se prueba el endpoint entero, con sus políticas y sus 403, sin red? ([U-N5.3](#u-n5-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | La consulta (nivel 1) no da de alta y la carga (nivel 2) sí: la regla está en la matriz del caso; si se escribe como manejador, tiene su unitaria | C3: el compromiso construye los niveles 1 y 2 |
| E2 | La misma matriz para el bacheo; cada operación nueva suma sus casos | — |
| E3 | No aplica: la cuenta del técnico es una cuenta de la base, y sus límites los prueba [U-N5.4](#u-n5-4) | — |
| E4 | La unitaria corre sin base ni host, en cualquier computadora | — |
| E5, E6 | No aplica: la extensión opcional no tiene reglas de permisos en el compromiso | — |
| E7 | La matriz nivel × operación da, desde el principio, la lista de casos de permisos: una fila por nivel y operación | — |

#### 4. Ejemplos concretos

**Ejemplo propio: A CONSTRUIR.** Lo que tiene que demostrar: la regla de un manejador de autorización, probada con un contexto armado en la prueba, en verde por sus dos lados y vista en rojo con la condición rota, sin host ni base. Ningún ejemplo de las fuentes leídas lo trae, y por eso esta sección no muestra código: su forma y su salida quedan SIN VERIFICAR hasta que se construya y se corra.

Qué se buscó para afirmarlo. En la guía de pruebas del laboratorio, `grep -rli 'autoriz'` sobre `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/` de Lab-Documentos, revisión `82b2fe1`, la última que cambia esa carpeta, no encuentra ningún archivo; tampoco `authoriz`, en esa carpeta ni en `tests/` de Lab-E2E.WebBlazor. En la cadena de la guía 1, los proyectos de prueba de EJ-N3.11, EJ-N3.12, EJ-N3.15 y EJ-N3.16 se listaron con `find -name '*Tests.cs'`, y se buscó `AuthorizationHandlerContext` en todo `Ejemplos/`. Las pruebas de autorización que aparecen levantan la aplicación en el proceso, con base (`MatrizNivelPorOperacionTests`, `AutorizacionPorRecursoTests`, marcadas `[Category("Base")]`) o sin base pero con el host (`SeguroPorDefectoTests`, con `WebApplicationFactory`). Ninguna construye un contexto de autorización a mano.

**EJ-N3.12 (AC, guía 1: ver [T-N3.4.4](#t-n3-4-4)<!-- etapa 6 -->).** Es el contraste: la regla de zona probada entera, por HTTP y con base. Demuestra que una cuenta de carga sólo da de alta tramos en las rutas de su zona; la regla es ILUSTRATIVA, porque el caso de estudio no la tiene. Precondiciones: las de su `README.md`, que remite a EJ-N3.9: el contenedor del SDK y la base PostGIS levantada, con la cadena de conexión de pruebas en una variable de entorno. Resultado esperado: seis pruebas en verde, entre ellas `Alta_en_una_ruta_de_otra_zona_403_sin_escribir`; con la falla provocada (la acción pregunta y no hace caso de la respuesta), 2 de 6 en rojo. Dónde: `Ejemplos/01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/`, con `SALIDA.md` (2026-12-09). El manejador está en `src/EJ-N3.12.Tramos.WebAPI/Autorizacion/MismaZona.cs`: `MismaZonaHandler` deja pasar al administrador o a la cuenta cuyo reclamo «zona» coincide con la zona del recurso. Es el candidato natural para la unitaria A CONSTRUIR: su entrada es una cuenta y una `ZonaDelRecurso`, y su salida, si el requisito quedó marcado.

La orden que corre sus pruebas de autorización, tomada de su `SALIDA.md` (paso 5; dentro del contenedor del SDK, con la base levantada y la solución ya compilada en el paso 1):

```bash
dotnet test tests/EJ-N3.12.Tramos.WebAPI.Tests --no-build --filter FullyQualifiedName~AutorizacionPorRecursoTests --logger "console;verbosity=normal"
```

Cuando se construya la unitaria, la comparación con esta salida es la lección: cada prueba ve en rojo una rotura distinta. La falla provocada de EJ-N3.12 quita de la acción el `return Forbid();` (su `SALIDA.md`, paso 6): el manejador sigue diciendo que no, y una unitaria de `MismaZonaHandler` quedaría en verde. Sólo la prueba por HTTP ve la acción que no hace caso. La unitaria ve la otra rotura, la condición del manejador, y dice cuál fue sin levantar nada.

#### 5. Preguntas guía

- De las reglas de permisos del caso, ¿cuáles son una decisión escrita en código y cuáles una configuración? *Pista:* el tercer «qué no es» de la parte 2 y la matriz de `Caso-De-Estudio.md` §6.
- Para `MismaZonaHandler`, ¿qué cuentas pondrías en la entrada, y qué salida esperás de cada una? *Pista:* «Una regla con entrada y salida», en la parte 2, y el comentario de clase de `MismaZona.cs`.
- Si la unitaria del manejador está en verde y la prueba por HTTP de EJ-N3.12 da 201 donde esperaba 403, ¿dónde buscás el error? *Pista:* el primer «qué no es» de la parte 2 (lo que la prueba por HTTP mira y la unitaria no) y el párrafo que sigue a la orden de EJ-N3.12 en la parte 4.
- ¿Cuándo no aplica? Cuando la autorización es sólo una política declarada sobre el endpoint, sin lógica propia: ahí la pregunta es si está aplicada, y se responde en proceso. *Pista:* [U-N5.3](#u-n5-3) y la matriz 200 y 403.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La autorización está probada» porque el endpoint da 403 a una cuenta | La regla con lógica tiene su unitaria por los dos lados, y el endpoint tiene su prueba en proceso: cada una dice algo distinto |
| Una unitaria que arma una política por nivel y prueba que la política existe | La configuración se prueba aplicada, en proceso; la unitaria va donde hay una decisión |
| Probar el manejador sólo con la cuenta que pasa | La que pasa, la que no, la que no tiene el dato (sin zona) y la que pasa por otra rama (el administrador) |

**Antipatrones.** Levantar la aplicación entera para probar una condición de una línea; probar los permisos sólo desde la pantalla, que esconde los botones pero no impide la llamada; dar por probada la regla de zona con un doble del servicio de autorización que siempre dice «sí».

**Puntos clave.**
- La decisión de permisos con lógica propia es una regla con entrada (cuenta y recurso) y salida (pasa o no), y se prueba como tal.
- La matriz por HTTP y las cuentas de la base son otras pruebas, en [U-N5.3](#u-n5-3) y [U-N5.4](#u-n5-4).
- El ejemplo propio está A CONSTRUIR: hasta entonces, la regla de zona se ve probada sólo por HTTP, en EJ-N3.12.

#### 7. Anexo

Lista de casos de una regla de permisos, para completar por regla (comentada; no tiene archivo propio):

| Campo | Pregunta que lo completa |
| --- | --- |
| Regla | ¿Qué decide, en una frase, y en qué manejador está escrita? |
| Entrada | ¿Qué reclamos de la cuenta y qué dato del recurso mira? |
| Lado que pasa | ¿Qué cuenta y qué recurso la dejan pasar? |
| Lado que no pasa | ¿Qué cuenta, con qué recurso, tiene que quedar afuera? |
| Dato que falta | ¿Qué pasa si la cuenta no trae el reclamo? |
| Vista en rojo | ¿Qué cambio de la condición pone en rojo el lado que no pasa? |
| Prueba en proceso | ¿Qué prueba de [U-N5.3](#u-n5-3) cubre el mismo permiso desde el endpoint? |

**Lista de verificación.**
- [ ] Cada regla de permisos con lógica propia tiene sus casos por los dos lados y el del dato que falta.
- [ ] La unitaria no levanta host ni base: arma el contexto con la cuenta y el recurso.
- [ ] Se vio en rojo con la condición rota.
- [ ] Las políticas declaradas tienen su prueba en proceso, no una unitaria.

**Fuentes.** Microsoft Learn, [*AuthorizationHandlerContext Class*](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.authorization.authorizationhandlercontext) (API de ASP.NET Core, actualizada el 2026-04-15), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/SALIDA.md` y `src/EJ-N3.12.Tramos.WebAPI/Autorizacion/MismaZona.cs` (2026-12-09); `01-Marco-De-Referencia/Caso-De-Estudio.md`, §6. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), revisión `82b2fe1`, `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/`, y [Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor) (repositorio público), `tests/`, revisión `59399ba`, consultados el 2026-12-09.
