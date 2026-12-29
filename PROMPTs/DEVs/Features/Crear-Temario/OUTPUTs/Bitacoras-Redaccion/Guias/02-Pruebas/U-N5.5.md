<a id="u-n5-5"></a>
## U-N5.5 E2E y componentes

Marca PPS: opcional (el Plan de Trabajo de la PPS no nombra las pruebas de punta a punta; la unidad va completa en la guía)

**De qué va.** El alta de un tramo ya tiene una prueba de su regla ([U-N5.2](#u-n5-2)) y otra de su endpoint ([U-N5.3](#u-n5-3)), y la pantalla de alta de la guía 1 tiene pruebas que la dibujan sin navegador. Falta lo que sólo se ve con un navegador real contra la aplicación levantada: que la persona de carga, haciendo lo que hace, termine con el tramo registrado. Este capítulo enseña ese nivel, la prueba **de punta a punta** (E2E, del inglés *end to end*), cómo se vuelve estable en Blazor Server, y sus dos vecinos: la prueba de componente con bUnit, más barata, y la del cliente móvil, donde no hay navegador.

**Para quién.** El practicante (perfiles A, B y C) que construyó el panel de la guía 1 y tiene que demostrar que la pantalla cumple lo que promete, en el alta del tramo (escenario E1) y con los dos clientes del contexto C2: el web, Blazor Server, y el móvil, MAUI, que en el caso es la captura sin conexión (E5, extensión opcional). Los escenarios y contextos están definidos en el marco de referencia ([MR §2 y §3](#mr-escenarios)<!-- etapa 6 -->). También sirve a quien lee la guía 7: su capítulo de pruebas aplica [T-N5.5.3](#t-n5-5-3) a la app de campo.

**Qué deja.** Escribir un caso E2E de una promesa del alta del tramo, con localizadores que no dependen del diseño y esperas por condición, y decidir qué parte de una pantalla se prueba con bUnit y qué parte necesita el navegador. Se comprueba con la evaluación que el temario fija para la unidad: el caso falla si la promesa no se cumple, y se lo vio fallar una vez ([U-N5.2](#u-n5-2), la falla provocada). No ejercita un punto de la [definición de terminado](#t-n5-6-3) del Plan, que no pide pruebas de punta a punta: por eso la marca es opcional.

**Qué hay que saber antes.**
- [U-N5.3](#u-n5-3) (esta guía, integración en proceso): la prueba que entra por el código; la E2E se define contra ella.
- [U-N4.1](#u-n4-1)<!-- etapa 6 --> (guía 1, «Página Interactive Server»): el modo Interactive Server y el **circuito**, la conexión en tiempo real entre el navegador y el servidor. Aquí no se vuelve a explicar.
- [U-N4.2](#u-n4-2)<!-- etapa 6 --> (guía 1, «Flujo e inventario de estados»): el flujo del alta del tramo (EJ-N4.10) y su tabla de estados, de donde salen las promesas que se prueban.
- [T-N5.2.2](#t-n5-2-2) (esta guía): qué es un **doble** de prueba, el objeto que ocupa el lugar de uno real.
- La historia HC-2, «Dar de alta un tramo con su superficie», con sus criterios: se da hecha en el [Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->; se aprende a escribirla en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Correr un contenedor con Docker: [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno).

**Versiones y entorno de todo el capítulo.** Se dan una vez; las secciones las nombran en forma corta. Las del laboratorio público Lab-E2E.WebBlazor, en su proyecto de pruebas; la fecha es la de publicación en nuget.org.

| Paquete o imagen | Versión | Publicada | Dónde se usa |
| --- | --- | --- | --- |
| Microsoft.Playwright.NUnit | 1.62.0 | 2026-08-11 | E2E web ([T-N5.5.1](#t-n5-5-1), [T-N5.5.4](#t-n5-5-4)) |
| bunit | 2.15.2 | 2026-11-10 | Componentes ([T-N5.5.2](#t-n5-5-2)) |
| NUnit | 4.3.2 | 2024-12-28 | Todas |
| NUnit3TestAdapter | 5.0.0 | 2025-02-07 | Todas |
| NUnit.Analyzers | 4.7.0 | 2025-04-01 | Todas |
| Microsoft.NET.Test.Sdk | 17.14.0 | 2025-05-20 | Todas |
| coverlet.collector | 6.0.4 | 2025-01-19 | E2E web |
| Appium.WebDriver | 8.0.0 | 2025-05-31 | Móvil ([T-N5.5.3](#t-n5-5-3)) |
| `mcr.microsoft.com/dotnet/sdk` | 10.0.403 | — | Corridas de este capítulo (EJ-N5.4, EJ-N5.11) |
| `mcr.microsoft.com/playwright` | `v1.62.1-noble` | — | El navegador del laboratorio, de la guía 1 y de EJ-N5.11 |
| `postgis/postgis` | `18-3.7` | — | La base de EJ-N5.11 |
| `playwright` (paquete de npm) | 1.62.0 | — | El servidor del navegador de EJ-N5.11 |

Hay versiones más nuevas (Microsoft.Playwright.NUnit 1.65.2, NUnit 5.0.0, Appium.WebDriver 9.1.0); el capítulo fija las del laboratorio porque son las que produjeron las salidas que cita, y una versión nueva entra sólo con una corrida que la pruebe.

**Fuentes que el capítulo nombra por sigla.** Todas son públicas. `LE` es el laboratorio Lab-E2E.WebBlazor, una aplicación Blazor Server con SQLite y sus pruebas; se cita en dos revisiones: `59399ba`, la del clon que usan las guías, y `1f02f40`, la de su rama principal, que suma las pruebas de componentes. `E2G` es la guía E2E de ese laboratorio, «Pruebas E2E en .NET con Playwright — guía para empezar» (`Beginner-Guide.md`), con su serie del método, de `E2E-00` a `E2E-04`; `PAN`, `TUA` y `PIP` son tres guías del mismo conjunto: el panorama de pruebas automatizadas, la de unitarias y arquitectura, y la de pruebas de interfaz por pantalla. Las cuatro viven en el repositorio Lab-Documentos, revisión `82b2fe1`. Las rutas completas están en la parte 7 de cada sección.

**Temas.** [T-N5.5.1 E2E con Playwright](#t-n5-5-1) · [T-N5.5.4 Escribir y estabilizar un caso E2E en Blazor Server](#t-n5-5-4) · [T-N5.5.2 Componentes con bUnit](#t-n5-5-2) · [T-N5.5.3 Móvil (C2)](#t-n5-5-3)

El orden no es el de los números: [T-N5.5.4](#t-n5-5-4) va después de [T-N5.5.1](#t-n5-5-1) porque profundiza el mismo caso, y bUnit y el móvil cierran como contraste.

<a id="t-n5-5-1"></a>
### T-N5.5.1 E2E con Playwright

Marca PPS: opcional (heredada de la unidad) · Escenarios: E1, E2, E4, E7 · C2 · Ejemplos: EJ-N5.3 (Er, `LE@59399ba`; corrido el 2026-12-09); EJ-N5.11 (AC, opcional, con `SALIDA.md`); EJ-N4.10 (AC, guía 1: ver [U-N4.2](#u-n4-2)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir qué agrega una prueba de punta a punta que no dan la unitaria, la integración en proceso ni la prueba de componente; a escribir la promesa que el caso comprueba, tomada de la historia; y a leer un caso E2E de Playwright para .NET: dónde se llega, qué se hace y qué se verifica.

**Qué se necesita.** [U-N5.3](#u-n5-3), el circuito de [U-N4.1](#u-n4-1)<!-- etapa 6 --> y el flujo del alta de [U-N4.2](#u-n4-2)<!-- etapa 6 -->; Docker, para correr el ejemplo sin instalar nada.

Una prueba E2E abre un navegador de verdad contra la aplicación de verdad y hace lo que haría la persona: escribe en los campos, aprieta el botón y mira lo que aparece. Es la única que responde, sin que nadie abra la pantalla, si el recorrido entero sigue funcionando después de un cambio. Es también la más lenta y la que menos dice cuando falla: avisa que el recorrido se rompió, no qué pieza. Por eso se escribe poco y sobre lo que no se puede perder: en el caso, que la persona de carga dé de alta un tramo y lo encuentre registrado.

#### 2. Definición

**¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple?**

**Respuesta: con una prueba de punta a punta (E2E), que entra por donde entra la persona: un navegador real, manejado por un programa, contra la aplicación publicada y levantada.**

Resuelve lo que ninguna prueba de más abajo ve: que el campo, el botón, el circuito, el caso de uso y la base estén conectados como la persona los usa. `E2G` lo define así: la E2E «ejercita un recorrido completo de usuario sobre el sistema desplegado y ensamblado, a través de la misma interfaz que usa una persona», y si cualquier eslabón está roto, la prueba falla (`E2G`, §1.1). **Qué no es:**
- **La integración en proceso** de [U-N5.3](#u-n5-3): «La integración entra por el código; la E2E entra por donde entra la persona» (`PAN`, §3.3). Las dos usan piezas reales; cambia la puerta.
- **La prueba de usabilidad** de [T-N5.7.2](#t-n5-7-2): ésa necesita una persona real que intente la tarea; la E2E repite sin persona un recorrido que ya se sabe hacer. Descubrir lo desconocido «sigue siendo trabajo humano» (`E2G`, §1.2).
- **La prueba de componente** de [T-N5.5.2](#t-n5-5-2): dibuja una pieza de la pantalla en memoria, sin navegador.

**¿Qué pieza abre el navegador, lo maneja desde C# y espera por mí a que la página responda?**

**Respuesta: Playwright, una biblioteca de Microsoft que automatiza Chromium, Firefox y WebKit; en .NET se usa con el paquete Microsoft.Playwright.NUnit, cuya clase `PageTest` le da a cada prueba una página nueva en su propio contexto.**

Resuelve tres cosas que una prueba escrita a mano con pausas no resuelve: antes de hacer clic espera a que el elemento exista, sea visible y esté habilitado; sus aserciones reintentan hasta que se cumplen o vence el tiempo; y cada prueba recibe un **contexto de navegador** propio (cookies, los datos chicos que el sitio guarda en el navegador, y almacenamiento nuevos) sin arrancar otro navegador (`E2G`, §1.4). El paquete trae una jerarquía de clases base: `PageTest` es la del caso normal y la que hereda el laboratorio (`E2G`, §4.2). **Qué no es:** no es el navegador, que se descarga aparte (el laboratorio lo instala desde la prueba, o lo trae la imagen `mcr.microsoft.com/playwright`); ni el ejecutor de pruebas, que sigue siendo NUnit con `dotnet test`.

**¿Qué afirma un caso de pantalla, si no es una regla del dominio?**

**Respuesta: una promesa: lo que la persona va a poder hacer y ver, dicho con un verbo y su desenlace («cargo el tramo y queda registrado»); el caso la ejercita y verifica lo que la persona vería.**

Resuelve qué escribir en el `[Test]`. El método de `E2G` separa la **promesa del acto**, que sale del acto mismo («cargo mis datos y queda registrada») y sobrevive si la pantalla cambia de forma, de las **promesas del recurso**, que agrega el diálogo elegido («vuelvo atrás y no pierdo nada») y cambian con él (`E2G`, `Del-Requerimiento-Al-Caso.md`, §6.1). En el caso, la promesa del acto sale del primer criterio de HC-2: «queda registrado y puedo consultarlo». **Qué no es:**
- **Un estado**, como «Enviando» o «ErrorDeEntrada»: un estado no lleva caso propio, se observa con una aserción dentro de un caso (`Del-Requerimiento-Al-Caso.md`, §6.3).
- **Una regla del dominio**, como «la progresiva de destino tiene que ser mayor que la de origen»: va «Abajo, no acá», en una unitaria (`E2G`, `Mapa-Del-Conjunto.md`, tabla de §2.1, fila «Regla de dominio»). La E2E comprueba que el rechazo llega a la pantalla, no los bordes de la regla.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto |
| --- | --- | --- |
| E1 | La promesa del alta del tramo: la persona de carga completa el formulario, guarda, ve el aviso de éxito y, al recargar, el tramo sigue ahí | C2: sólo en el cliente web; el móvil no tiene navegador y va a [T-N5.5.3](#t-n5-5-3). C5: un tramo con datos que faltan es una promesa de rechazo, no un caso aparte por cada dato |
| E2 | La misma forma sirve para el alta del bacheo, que usa la fila que dejó E1 | El catálogo vive en la base: el caso verifica que el rechazo llega a la pantalla, no la lista de valores |
| E4 | La corrida desde cero: la imagen oficial de Playwright trae las bibliotecas que el navegador necesita, y la suite corre en un contenedor sin instalar nada | C3: en el compromiso hay un solo servidor; la suite se puede apuntar a un entorno ya desplegado (variable `URL_BASE` del laboratorio) |
| E7 | Las promesas se escriben desde los criterios de la historia, antes de que exista la pantalla (`Del-Requerimiento-Al-Caso.md`) | — |
| E3, E5, E6 | No aplica: E3 se trabaja en QGIS, fuera del panel; E5 y E6 son de la extensión opcional, y la app de campo se prueba en la guía 7 | — |

En C1 la diferencia está en de dónde sale la promesa: con el método tradicional, de los criterios de la historia; con SDD, de los criterios verificables de la especificación de interfaz, como la tabla «Criterios de aceptación, verificados» de `E2G` (`Template-SDD-Aplicado.md`, §3). El caso se escribe igual.

#### 4. Ejemplos concretos

**EJ-N5.3 (Er, `LE@59399ba`).** Demuestra una suite E2E completa en Blazor Server con Playwright para .NET: 22 casos en tres clases (9 del ABM de localidades, 4 de navegación y 9 de una encuesta en tres pasos). Precondiciones: Docker; el script del laboratorio usa la imagen `mcr.microsoft.com/playwright:v1.62.1-noble` y descarga el SDK y el navegador la primera vez. El SDK no queda fijo: el script pide el canal 10.0 y baja la última versión de ese canal (en la corrida, la 10.0.405). Resultado esperado: 22 de 22 en verde; con el alta de la localidad sin guardar, 2 en rojo. Dónde: https://github.com/hdcm-dev/Lab-E2E.WebBlazor, `tests/MovilidadUrbana.E2ETests/`, en `59399ba`; la salida, en `Ejemplos/02-Pruebas/EJ-N5.3-E2E-Laboratorio/SALIDA.md` (2026-12-09). Las salidas que registró el laboratorio están en el mismo repositorio, `evidencia/2026-09-12-capas-y-api/movilidad-e2e-tras-extraer-capas.log` y `evidencia/2026-09-12-unificacion/movilidad-script-por-defecto.log`, las dos con «Passed: 22» (2026-09-12).

Las salidas del laboratorio son anteriores al último cambio de la carpeta de pruebas (`946d023`, 2026-09-18, que renombró clases); la de esta guía es de la revisión `59399ba` exacta: 22 de 22 en verde. La falla provocada borra, en una copia, el guardado del alta (`SaveChangesAsync`, en `LocalidadRepository.cs`): el aviso igual dice «Se agregó la localidad Goya.» y su aserción pasa, y el caso cae en la línea siguiente, la de las filas (`SALIDA.md`, paso 2):

```text
  Failed DaDeAltaUnaLocalidadYLaPersisteTrasRecargar [5 s]
  Error Message:
   Microsoft.Playwright.PlaywrightException : Locator expected to have count '3'
But was: '2' 
[…]
   at MovilidadUrbana.E2ETests.LocalidadesTests.DaDeAltaUnaLocalidadYLaPersisteTrasRecargar() in /trabajo/tests/MovilidadUrbana.E2ETests/LocalidadesTests.cs:line 59
[…]
Failed!  - Failed:     2, Passed:    20, Skipped:     0, Total:    22, Duration: 27 s - MovilidadUrbana.E2ETests.dll (net10.0)
```

La orden del laboratorio, desde un clon, con sólo Docker (`E2G`, §7.9):

```bash
git clone https://github.com/hdcm-dev/Lab-E2E.WebBlazor.git
cd Lab-E2E.WebBlazor && git checkout 59399ba
scripts/pruebas.sh chromium
```

La promesa del acto, en el laboratorio: dar de alta una localidad y que persista. Es el caso que más enseña de la suite (`LocalidadesTests.cs`, líneas 48-75, en `59399ba`):

```csharp
[Test]
[Description("Da de alta una localidad y la persiste tras recargar")]
public async Task DaDeAltaUnaLocalidadYLaPersisteTrasRecargar()
{
    await Page.GetByTestId("campo-nombre").FillAsync("Goya");
    await Page.GetByTestId("campo-provincia").SelectOptionAsync("Corrientes");
    await Page.GetByTestId("campo-codigo-postal").FillAsync("3450");
    await Page.GetByTestId("campo-habitantes").FillAsync("89000");
    await Page.GetByTestId("boton-guardar").ClickAsync();

    await Expect(Page.GetByTestId("aviso")).ToHaveTextAsync("Se agregó la localidad Goya.");
    await Expect(Page.GetByTestId("fila")).ToHaveCountAsync(3);
    await Expect(Page.GetByTestId("contador")).ToHaveTextAsync("3");

    var fila = Page.GetByTestId("fila").Filter(new() { HasText = "Goya" });
    await Expect(fila.GetByTestId("celda-codigo-postal")).ToHaveTextAsync("3450");
    // El número se formatea en el servidor con la cultura es-AR.
    await Expect(fila.GetByTestId("celda-habitantes")).ToHaveTextAsync("89.000");

    // El formulario vuelve a modo alta.
    await Expect(Page.GetByTestId("titulo-formulario")).ToHaveTextAsync("Alta de localidad");
    await Expect(Page.GetByTestId("campo-nombre")).ToHaveValueAsync("");

    // Recargar prueba que el dato quedó en la base y no en el estado del circuito anterior.
    await Page.ReloadAsync();
    await Expect(Page.GetByTestId("fila")).ToHaveCountAsync(3);
    await Expect(Page.GetByTestId("cuerpo-tabla")).ToContainTextAsync("Goya");
}
```

Se lee en las tres partes de todo caso (`E2G`, §6.1): **llegar** a un estado conocido (el `[SetUp]` de la clase abre `/localidades` y espera a que la página responda), **actuar** (`FillAsync`, `SelectOptionAsync`, `ClickAsync`) y **verificar** lo que la persona vería (`Expect(…)`). Dos líneas valen el caso entero. La recarga: sin ella pasaría igual un dato que vive sólo en la memoria del circuito y nunca llegó a la base. Y `"89.000"`: el formato de la cultura argentina lo pone el servidor, y ninguna unitaria de la regla se entera si se rompe. La clase base, `E2ETestBase`, y por qué el caso no falla al azar son de [T-N5.5.4](#t-n5-5-4).

**Lo que la pantalla del caso ya tiene probado sin navegador.** La pantalla de alta del tramo de la guía 1, EJ-N4.10, tiene 15 pruebas del flujo que la dibujan con bUnit y una API falsa, y 7 contra la API real; todas pasaron, y una falla provocada (borrar la rama del 422) puso en rojo las cuatro que la miran (`Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md`, pasos 4, 9 y 11; cómo se escriben, en [T-N5.5.2](#t-n5-5-2)). Esa misma salida declara lo que no ve, SIN VERIFICAR: «el foco, el anuncio del aviso por un lector de pantalla y el aspecto de los avisos, que piden navegador; el circuito cortado durante `Enviando`». Eso es lo que una E2E del alta agrega.

**EJ-N5.11 (AC, opcional, con `SALIDA.md`).** Demuestra la promesa del acto del alta del tramo en un navegador: en el panel de EJ-N4.10, la persona carga el tramo `RN99990040`, pavimentado, de 20 a 31,5 km; aprieta «Guardar»; lee «Tramo RN99990040 guardado.»; y, al volver a consultar, el tramo sigue ahí. El mismo caso se ve en rojo cuando la promesa no se cumple. Precondiciones: Docker con Compose; red en cada `up`, porque ningún contenedor guarda su caché en un volumen: el restore de NuGet vuelve a bajar los paquetes, y `npx` (la orden de Node que baja un paquete de npm y lo ejecuta) vuelve a bajar el servidor de Playwright; la clave de la base en un archivo fuera del repositorio, copia de `.env.example`. Imágenes: `postgis/postgis:18-3.7`, `mcr.microsoft.com/dotnet/sdk:10.0.403` y `mcr.microsoft.com/playwright:v1.62.1-noble`; el servidor de Playwright es el paquete de npm `playwright@1.62.0`. Resultado esperado: el caso en verde con la base recién sembrada, y en rojo con el código ya usado y con la API apagada (la falla provocada). Dónde: `Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/`, corrido el 2026-12-09 (su `SALIDA.md`, con el digest de cada imagen: la huella `sha256:…` que identifica el contenido exacto, aunque la etiqueta se vuelva a publicar).

El sistema es el de EJ-N4.10 sin cambios: la base, la API y el panel se compilan desde su carpeta, por su ruta en el repositorio (`EJ-N5.11-E2E-Alta-Tramo.slnx`), sin copiar su código. El ejemplo suma la prueba y dos archivos de apoyo para levantarlo todo junto, `compose.yaml` y `sistema.sh`, que van enteros después del caso:

| Servicio | Imagen | Qué hace |
| --- | --- | --- |
| `base` | `postgis/postgis:18-3.7` | PostgreSQL con PostGIS, vacía en cada `up` |
| `sistema` | `mcr.microsoft.com/dotnet/sdk:10.0.403` | Compila, siembra la base con la semilla de EJ-N4.10, levanta la API y el panel, y corre la prueba |
| `navegador` | `mcr.microsoft.com/playwright:v1.62.1-noble` | Chromium, con el servidor de Playwright escuchando en el puerto 3000 |

Ningún puerto se publica en el equipo: los tres se hablan por la red del proyecto.

El navegador corre en otro contenedor, así que la prueba no lo lanza: se conecta a él. La documentación de Playwright lo pide con una condición: «When running tests remotely, ensure the Playwright version in your tests matches the version running in the Docker container» (Playwright para .NET, «Docker», «Remote Connection»). Por eso el servidor es el 1.62.0 (`SALIDA.md`, paso 1, muestra `"version": "1.62.0"`). El cliente es el paquete Microsoft.Playwright, que llega con Microsoft.Playwright.NUnit 1.62.0: su ficha de nuget.org declara «Microsoft.Playwright (>= 1.62.0)», y NuGet elige, de un rango así, la versión más baja que lo cumple (regla «Lowest applicable version», documentación de NuGet). La restauración lo resuelve así: `dotnet list package --include-transitive` muestra `Microsoft.Playwright` 1.62.0 entre los paquetes transitivos (`SALIDA.md`, paso 7). La imagen es la de la 1.62.1, y trae la revisión 1234 de Chromium, la que pide la 1.62.0 (`SALIDA.md`, paso 1).

La promesa dice «al recargar la consulta», pero la lista de tramos del panel de EJ-N4.10 todavía muestra datos de ejemplo: la pantalla lo anuncia con la marca «datos de ejemplo». Por eso la última verificación le pregunta a la API (`GET api/tramos?ruta=RN9999`). Es una concesión, y conviene verla como tal: esa línea comprueba que el tramo llegó a la base, no que la persona lo vea en su lista. Criterio de esta guía: cuando la lista lea de la API, la verificación vuelve a la pantalla.

Los tres archivos que se escriben a mano. El proyecto de pruebas:

```xml
<!-- tests/EJ-N5.11.Tramos.E2E/EJ-N5.11.Tramos.E2E.csproj -->
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.E2E</RootNamespace>
    <AssemblyName>Tramos.E2E</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
  </PropertyGroup>

  <!--
    Las versiones salen del Directory.Packages.props de la raíz del repo. Microsoft.Playwright.NUnit trae el cliente,
    Microsoft.Playwright, en la misma versión. La prueba no referencia ningún proyecto del sistema: le habla al panel
    por el navegador y a la API por HTTP, como lo harían una persona y otro programa.
  -->
  <ItemGroup>
    <PackageReference Include="Microsoft.NET.Test.Sdk" />
    <PackageReference Include="NUnit" />
    <PackageReference Include="NUnit3TestAdapter" />
    <PackageReference Include="Microsoft.Playwright.NUnit" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

</Project>
```

El caso, en sus tres partes (su clase base, `E2EBase.cs`, se lee en [T-N5.5.4](#t-n5-5-4), parte 4):

```csharp
// tests/EJ-N5.11.Tramos.E2E/AltaDelTramoTests.cs
using System.Net.Http.Json;
using Microsoft.Playwright;

namespace Tramos.E2E;

/// <summary>
/// La promesa del alta del tramo (HC-2), en un navegador: «cargo un tramo pavimentado, lo guardo, leo que se guardó, y
/// cuando vuelvo a consultar, el tramo sigue ahí». El sistema es el de EJ-N4.10 (la base, la API y el panel), levantado
/// con compose sobre una base recién sembrada: el código RN99990040 no existe todavía.
/// La consulta se le pide a la API (E2E__Api): la lista de tramos del panel todavía muestra datos de ejemplo.
/// </summary>
[Category("E2E")]
[NonParallelizable]
public class AltaDelTramoTests : E2EBase
{
    public const string VariableDeLaApi = "E2E__Api";

    private sealed record TramoPublicado(string Codigo, string Superficie, decimal ProgresivaOrigenKm, decimal ProgresivaDestinoKm);

    [Test]
    public async Task ElTramoGuardadoSigueEnLaConsulta()
    {
        // Llegar: la pantalla de alta, con el circuito ya dibujado.
        await AbrirAsync("tramos/nuevo");

        // Actuar: lo que haría la persona, buscando cada control por su etiqueta y el botón por su rol y su nombre.
        await Page.GetByLabel("Código").FillAsync("RN99990040");
        await Page.GetByLabel("Superficie").SelectOptionAsync("Pavimentada");
        await Page.GetByLabel("Progresiva de origen (km)").FillAsync("20");
        await Page.GetByLabel("Progresiva de destino (km)").FillAsync("31.5");
        await Page.GetByRole(AriaRole.Button, new() { Name = "Guardar", Exact = true }).ClickAsync();

        // Verificar lo que ve la persona: la pantalla pasó a «Exito» y el aviso lo dice con el código.
        await Expect(Page.Locator(".alta")).ToHaveAttributeAsync("data-estado", "Exito");
        await Expect(Page.GetByRole(AriaRole.Status)).ToHaveTextAsync("Tramo RN99990040 guardado.");

        // Y la recarga: se vuelve a consultar, desde afuera del panel. Un tramo que vivió sólo en la memoria del
        // circuito no aparecería aquí.
        using var api = new HttpClient { BaseAddress = new Uri(Environment.GetEnvironmentVariable(VariableDeLaApi)
            ?? throw new InvalidOperationException($"Falta la variable {VariableDeLaApi}.")) };
        var tramos = await api.GetFromJsonAsync<List<TramoPublicado>>("api/tramos?ruta=RN9999") ?? [];
        TestContext.Out.WriteLine("GET api/tramos?ruta=RN9999 -> " +
            string.Join(", ", tramos.Select(t => $"{t.Codigo} {t.Superficie} {t.ProgresivaOrigenKm}-{t.ProgresivaDestinoKm}")));

        Assert.That(tramos, Has.One.EqualTo(new TramoPublicado("RN99990040", "Pavimentada", 20m, 31.5m)));
    }
}
```

Se lee en las mismas tres partes que el caso del laboratorio. **Llegar:** `AbrirAsync`, de la clase base, espera el primer dibujo del circuito; por qué y cómo, en [T-N5.5.4](#t-n5-5-4), parte 4. **Actuar:** los campos se buscan por su etiqueta y el botón, por su rol y su nombre; por defecto, Playwright busca el nombre como parte del texto y sin distinguir mayúsculas, y `Exact = true` pide el nombre entero, tal cual (Playwright para .NET, `Page.GetByRole`, opciones `Name` y `Exact`). **Verificar:** el estado que la pantalla publica en `data-estado`, el mismo que miran las pruebas sin navegador de EJ-N4.10 (`tests/EJ-N4.10.Tramos.Panel.Tests/Alta/Pantalla.cs`, línea 27), y el texto del aviso, buscado por su rol de estado. `data-estado` es un testigo de la vista: un atributo que la persona no ve y que la pantalla publica para las pruebas. Es otra concesión, como la consulta a la API: la primera aserción mira el testigo, y lo que la persona ve llega recién con el aviso. El contenedor del estado se encuentra por su clase, `.alta`, porque el panel no le da un `data-testid`; un `data-testid` escrito con la vista sería el contrato ([T-N5.5.4](#t-n5-5-4), parte 2). Sin las variables `E2E__Panel` y `E2E__Navegador`, el caso queda ignorado y no falla, y un paso que filtra `Category!=E2E` no lo corre (`SALIDA.md`, paso 5).

Los dos archivos de apoyo están en la carpeta del ejemplo y se leen allí: `compose.yaml` declara los tres servicios, la espera de cada uno hasta que está listo (`healthcheck`) y el volumen de la base; `sistema.sh` compila, siembra, levanta y corre la prueba, y tiene la orden `apagar-api` de la falla provocada.

Las órdenes, desde la carpeta del ejemplo. La `SALIDA.md` las escribe sin `--env-file`; el archivo con la clave es el que se copió de `.env.example`. Las claves van en un `.env` que no se versiona (aquí, `e2e.env`, fuera del clon); los valores de ejemplo son ILUSTRATIVOS:

```bash
cp .env.example ../../../../e2e.env        # y completá POSTGRES_PASSWORD y E2E_USUARIO: los números que dan id -u e id -g, por ejemplo 1000:1000
docker compose --env-file ../../../../e2e.env up -d --wait
docker compose --env-file ../../../../e2e.env exec sistema bash sistema.sh probar
docker compose --env-file ../../../../e2e.env exec sistema bash sistema.sh probar        # otra vez, sin bajar nada
docker compose --env-file ../../../../e2e.env exec sistema bash sistema.sh apagar-api   # la falla provocada
docker compose --env-file ../../../../e2e.env exec sistema bash sistema.sh probar
docker compose --env-file ../../../../e2e.env down -v
```

Lo que dio cada `probar`, en orden (`SALIDA.md`, pasos 2 a 4). El verde, con la base recién sembrada:

```text
GET api/tramos?ruta=RN9999 -> RN99990020 Pavimentada 0.000-12.500, RN99990030 NoPavimentada 12.500-20.000, RN99990040 Pavimentada 20.000-31.500
  Passed ElTramoGuardadoSigueEnLaConsulta [4 s]
```

El mismo caso, sin bajar el sistema. El tramo ya existe, y la pantalla lo rechaza:

```text
Lo que veía la persona: estado «ErrorDeEntrada».
  aviso: «No se guardó el tramo: revisá los datos marcados y volvé a guardar.»
  aviso: «Ya existe un tramo con el código RN99990040.»
  Failed ElTramoGuardadoSigueEnLaConsulta [7 s]
  Error Message:
   Microsoft.Playwright.PlaywrightException : Locator expected to have attribute 'data-estado' 'Exito'
But was: 'ErrorDeEntrada'
```

Y la falla provocada, con la API apagada (`la API responde: 000`):

```text
Lo que veía la persona: estado «Indisponible».
  aviso: «No se pudo guardar: el servicio de tramos no responde. Lo que cargaste sigue en el formulario; probá guardar de nuevo en unos minutos.»
  Failed ElTramoGuardadoSigueEnLaConsulta [7 s]
  Error Message:
   Microsoft.Playwright.PlaywrightException : Locator expected to have attribute 'data-estado' 'Exito'
But was: 'Indisponible'
```

Los dos rojos dicen cosas distintas. El de la API apagada es el que la evaluación de la unidad pide: el caso que daba verde se vio fallar cuando la promesa no se cumplió. El mensaje dice qué esperaba y qué encontró, y la `SALIDA.md` muestra además el árbol accesible de la página en ese momento (la página como la recibe un lector de pantalla: cada elemento con su rol y su nombre), con el aviso bajo el rol `alert`. Los dos rojos caen en la misma línea, la del testigo `data-estado`. La consulta a la API, la última verificación, se vio fallar en otra corrida: con el caso de uso de EJ-N4.10 sin `ConfirmarAsync` (en una copia), la pantalla quedó en `Exito` con «Tramo RN99990040 guardado.», y el caso cayó en la consulta, «Expected: exactly one item equal to …RN99990040… But was: 0 matching items», con 0 filas de ese código en la base (`SALIDA.md`, corrida del 2026-12-10, paso 3). Todo lo que veía la persona decía que se guardó; sólo la consulta lo desmintió. El rojo del código repetido no es un defecto del sistema. El caso usa siempre el mismo código, y la base no se volvió a sembrar entre una corrida y otra: es estado compartido entre corridas, la segunda causa del catálogo de [T-N5.5.4](#t-n5-5-4), y desaparece con `down -v` y otro `up`. De lo que EJ-N4.10 no veía sin navegador, este caso tampoco comprueba el foco ni lo que anuncia un lector de pantalla: mira el estado, el texto y el rol del aviso.

Frente a la lista de verificación de la parte 7, el caso cumple tres casillas: la promesa sale del primer criterio de HC-2; ningún borde de la regla se prueba por la pantalla; y se lo vio fallar. Dos quedan a medias, y conviene saber por qué. «Tiene llegar, actuar y verificar, y verifica lo que la persona ve»: tiene las tres partes, pero de lo que ve la persona verifica sólo el aviso; el testigo y la consulta a la API son las dos concesiones de arriba. «Si la promesa es "queda registrado", el caso recarga»: no recarga la pantalla, porque la lista muestra datos de ejemplo; consulta a la API. Y una no la cumple: ninguna aserción mira en la pantalla lo que no tenía que pasar, como que no aparezca un aviso de error.

#### 5. Preguntas guía

- **¿Qué promesa le hago a la persona en esta pantalla?** Escribila con un verbo en primera persona y su desenlace. *Pista:* parte 2, tercer bloque; los criterios de HC-2 en el [Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->; `Del-Requerimiento-Al-Caso.md`, §6.1.
- **¿Qué ve la persona cuando no pudo?** Nombrá el estado y su texto exacto antes de escribir la aserción. *Pista:* la tabla de estados de `FLU-ALTA-TRAMO.md` (EJ-N4.10) y [T-N4.2.2](#t-n4-2-2)<!-- etapa 6 -->.
- **Si borro este caso, ¿qué defecto deja de detectarse?** *Pista:* parte 4, la recarga y el `"89.000"`; `E2G`, §5, primera pregunta guía y su reparo.
- **¿Qué de este caso estaría mejor en una prueba de más abajo?** *Pista:* parte 2, tercer bloque, «Qué no es»; [T-N5.1.4](#t-n5-1-4).
- **¿Cuándo no aplica?** Cuando lo que se quiere verificar es una regla del dominio o un borde de validación, cuando una unitaria o una prueba de componente lo cubre igual, y cuando la pantalla no existe todavía. *Pista:* `E2G`, §5.1, el tercer filtro; `Mapa-Del-Conjunto.md`, fila «Regla de dominio».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El caso guarda y verifica que apareció el aviso | El caso guarda, verifica el aviso, la fila y su contenido, **y recarga** para ver que el dato no vivía sólo en el circuito |
| Un caso por cada borde de la regla («código de 9 letras», «progresiva negativa»…) | Un caso que confirma que un rechazo llega a la pantalla y no guarda nada; los bordes, en unitarias |
| «Prueba el alta» como descripción | `[Description("Da de alta una localidad y la persiste tras recargar")]`: la frase que se le diría a alguien del negocio, porque es la que aparece en el informe |
| Un caso que recorre toda la aplicación | Un caso por promesa, con un solo objetivo |

**Antipatrones** (`E2G`, §5.4). Cubrir cada combinación de validación por E2E; una prueba larguísima que, cuando falla, no dice dónde; casos que dependen del orden de ejecución; verificar en la base o en el almacenamiento del navegador en lugar de lo que la persona ve, con lo que la prueba deja de ser de punta a punta.

**Puntos clave.**
- La E2E entra por donde entra la persona; la integración en proceso, por el código.
- Un caso por promesa, escrita con verbo y desenlace; los estados se observan dentro del caso.
- Verificar también lo que no tenía que pasar, y recargar cuando la promesa es «queda registrado».
- Pocas y sobre lo que no se puede perder: el resto va abajo.

#### 7. Anexo

**Plantilla comentada de un caso E2E.** El esqueleto es ILUSTRATIVO: sale de la forma de `E2G`, Anexo B, y de la clase del laboratorio, sin corrida propia. Cada parte lleva la pregunta que la completa.

```csharp
[TestFixture]
public class AltaDeTramoTests : E2ETestBase        // ¿Qué superficie prueba esta clase? Una por pantalla con promesa propia.
{
    [SetUp]
    public async Task AbrirAsync() =>
        await IrAAsync("/tramos/nuevo");           // ¿Desde qué estado de partida? Siempre el mismo, y ya interactivo.

    [Test]
    [Description("Da de alta un tramo y queda registrado")]   // ¿Qué le diría a alguien del negocio?
    public async Task DaDeAltaUnTramoYQuedaRegistrado()
    {
        // Actuar: ¿qué hace la persona, con qué datos del caso (ILUSTRATIVOS)?
        // Verificar: ¿qué ve si cumplió? ¿Qué no tenía que pasar? ¿Sigue ahí al recargar?
    }
}
```

| Parte | Pregunta que la completa |
| --- | --- |
| Clase | ¿Qué superficie, con qué promesa propia? |
| `[SetUp]` | ¿Desde qué estado conocido arranca cada caso? |
| `[Description]` | ¿Cómo se lo explicaría a alguien del negocio? |
| Actuar | ¿Qué hace la persona, en el orden en que lo hace? |
| Verificar | ¿Qué ve si se cumplió, qué no tenía que pasar y qué queda al recargar? |

**Lista de verificación.**
- [ ] La promesa está escrita con verbo y desenlace, y sale de un criterio de la historia.
- [ ] El caso tiene llegar, actuar y verificar, y verifica lo que la persona ve.
- [ ] Hay al menos una aserción positiva y una sobre lo que no tenía que pasar.
- [ ] Si la promesa es «queda registrado», el caso recarga.
- [ ] Ningún borde de una regla del dominio se prueba por la pantalla.
- [ ] Se lo vio fallar una vez.

**Fuentes.** `E2G`: https://github.com/hdcm-dev/Lab-Documentos, `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/` (`Beginner-Guide.md`, `Del-Requerimiento-Al-Caso.md`, `Mapa-Del-Conjunto.md`, `Template-SDD-Aplicado.md`), en `82b2fe1`. `PAN`: el mismo repositorio, `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`. `LE`: https://github.com/hdcm-dev/Lab-E2E.WebBlazor, en `59399ba`. EJ-N4.10: `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/`. EJ-N5.11: `Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/`. Playwright para .NET, «Docker», «Remote Connection»: https://playwright.dev/dotnet/docs/docker; y `Page.GetByRole`: https://playwright.dev/dotnet/docs/api/class-page. ASP.NET Core, `RemoteRenderer.cs`: https://github.com/dotnet/aspnetcore/blob/release/10.0/src/Components/Server/src/Circuits/RemoteRenderer.cs. NuGet, «Dependency resolution»: https://learn.microsoft.com/en-us/nuget/concepts/dependency-resolution; la dependencia de Microsoft.Playwright.NUnit 1.62.0: https://www.nuget.org/packages/Microsoft.Playwright.NUnit/1.62.0. Versiones, en nuget.org: https://www.nuget.org/packages/Microsoft.Playwright.NUnit, https://www.nuget.org/packages/NUnit/4.3.2, https://www.nuget.org/packages/NUnit3TestAdapter/5.0.0, https://www.nuget.org/packages/NUnit.Analyzers/4.7.0, https://www.nuget.org/packages/Microsoft.NET.Test.Sdk/17.14.0 y https://www.nuget.org/packages/coverlet.collector/6.0.4. Consultados el 2026-12-09.

<a id="t-n5-5-4"></a>
### T-N5.5.4 Escribir y estabilizar un caso E2E en Blazor Server

Marca PPS: opcional · Escenarios: E1, E2, E4 · C2 · Ejemplos: EJ-N5.3 (ver [T-N5.5.1](#t-n5-5-1)); EJ-N5.11 (ver [T-N5.5.1](#t-n5-5-1)); EJ-N4.4 (E\*, guía 1: ver [U-N4.1](#u-n4-1)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer una prueba intermitente y sus causas en una aplicación Blazor Server; a elegir localizadores que funcionan como contrato con la interfaz; a esperar por una condición, nunca por un tiempo; y a aislar los datos de cada caso cuando viven en el servidor.

**Qué se necesita.** [T-N5.5.1](#t-n5-5-1) y el circuito de [U-N4.1](#u-n4-1)<!-- etapa 6 -->.

Un caso E2E que pasa en la máquina propia puede fallar en otra sin que nadie haya tocado el código. En Blazor Server hay dos razones de fondo: la página se ve antes de responder, y su estado vive en el servidor. Esta sección muestra las cuatro técnicas con que el laboratorio las resuelve, cada una con su código, y el orden para diagnosticar un caso en rojo. Lo que hace el circuito y qué pasa cuando se corta no se vuelve a explicar: es de [U-N4.1](#u-n4-1)<!-- etapa 6 -->.

#### 2. Definición

**¿Por qué esta prueba pasa una vez y falla otra sin que nadie haya tocado el código?**

**Respuesta: porque es intermitente: depende de algo que la prueba no controla, como el tiempo, el orden, los datos de otra prueba o la máquina; se corrige quitando esa dependencia, no reintentando.**

Resuelve el costo más alto de una suite E2E: una prueba intermitente (*flaky*, en inglés) «entrena al equipo a reintentar la corrida en lugar de leerla» (`E2G`, §7.6). El catálogo de causas de `E2G` está en la parte 7. **Qué no es:**
- **Una prueba que falla siempre:** ésa encontró un defecto, o está mal escrita; se lee el mensaje y se corrige.
- **Algo que se arregla reintentando hasta que pase:** el reintento esconde la causa; la próxima vez falla otra prueba por lo mismo.

**¿Cómo le digo a la prueba qué control tocar, de modo que un cambio de diseño no la rompa?**

**Respuesta: con un localizador, la descripción de cómo encontrar el elemento, que se resuelve recién al usarlo; los buenos se apoyan en lo que la persona percibe (el rol y el nombre accesible del control) o en un identificador de prueba declarado en la vista.**

Resuelve dos cosas. Como se resuelve al usarlo, sobrevive a que Blazor vuelva a pintar un fragmento de la página (`E2G`, §6.2). Y como apunta a un contrato, no a la forma, un cambio de diseño no lo rompe. Playwright lo recomienda así: «To make tests resilient, we recommend prioritizing user-facing attributes and explicit contracts such as Page.GetByRole()», y para el contrato explícito, «define explicit test ids and query them with Page.GetByTestId()», que por defecto busca el atributo `data-testid` (documentación de Playwright para .NET, «Locators»). Los localizadores de Playwright son estrictos: si encuentran más de un elemento, la acción falla en vez de elegir uno. El laboratorio usa `data-testid` en todos sus casos, y la regla de `E2G` es que «el `data-testid` se escribe junto con la vista, por quien escribe la vista» (§5.3). **Qué no es:**
- **Un selector por clase de CSS o por texto de diseño:** un retoque visual rompe la suite (`E2G`, §5.4).
- **El elemento ya encontrado:** guardar el elemento y usarlo después de que la página se volvió a pintar es justamente lo que el localizador evita.

Un **localizador accesible** busca el control como lo encuentra un lector de pantalla: por su rol («botón», «campo») y su nombre visible («Guardar», la etiqueta «Código»). Si la prueba lo encuentra así, la persona que usa un lector de pantalla también; qué hace accesible un control es de [T-N4.7.4](#t-n4-7-4)<!-- etapa 6 -->. El laboratorio no lo usa en `59399ba`; `E2G` lo admite «cuando el rol es parte del contrato» (§5.4). Criterio de esta guía: el rol y el nombre primero, para los controles que la persona nombra; `data-testid` para lo que no tiene nombre visible, como una fila o un contador.

**¿Cómo espero a que la pantalla esté lista sin adivinar cuánto tarda?**

**Respuesta: por una condición observable: antes de tocar, que la página sea interactiva (un testigo que la aplicación publica); después de actuar, una aserción que reintenta hasta que la pantalla muestra lo esperado o vence el tiempo.**

Resuelve las dos ventanas de Blazor Server. La primera: la página llega como HTML ya pintado por el servidor y recién después abre el circuito, así que hay un momento en que se ve y no responde; «un click que llega antes de que el circuito esté conectado se pierde sin dejar rastro» (`E2G`, §7.2). La segunda: después de un clic, el servidor recalcula y manda el cambio, y la tabla se repinta un instante más tarde. Para la primera, la vista publica un **testigo de interactividad**, un elemento oculto cuyo atributo cambia cuando el circuito queda establecido, y la clase base lo espera al navegar. Para la segunda, `Expect(…)` reintenta hasta el `ExpectTimeout` (5 segundos en el laboratorio). La regla de `E2G`: «en una prueba E2E, verificar siempre con `Expect`, nunca con un `Assert` sobre un valor leído» (§6.3). **Qué no es:**
- **Una pausa fija** (`Thread.Sleep(2000)`): lenta cuando anda e intermitente cuando la máquina está cargada.
- **Esperar el evento `load` de la página:** la página cargó, pero el circuito puede no estar abierto todavía.
- **Una aserción negada sola** (`Not.ToBeVisibleAsync()`): se cumple también si el elemento nunca apareció; va con al menos una positiva (`E2G`, §6.3).

**¿Cómo evito que dos pruebas se pisen si los datos viven en el servidor?**

**Respuesta: dándole a cada prueba su propio conjunto de datos: el laboratorio reparte los datos por sesión, con una cookie nueva por prueba, y la aplicación siembra el mismo juego inicial la primera vez que esa sesión los pide.**

Resuelve el paralelismo: con una sola instancia de la aplicación y una sola base, cada prueba ve sólo lo suyo y todas pueden correr a la vez (`E2G`, §7.3). La prueba no crea los datos ni los borra: recibe un espacio limpio por construcción, siempre con las mismas dos localidades (`E2G`, §6.4). **Qué no es:**
- **Limpiar en el `[TearDown]`:** si el caso falla a mitad, la limpieza también puede fallar y contamina al siguiente; `E2G` lo deja como último recurso.
- **Depender del orden de las pruebas:** rompe el paralelismo y esconde acoplamientos.

Esta técnica pide un cambio en la aplicación, no sólo en las pruebas: un middleware (una pieza que atiende cada pedido antes de que llegue a la página; en Spring, un filtro) emite la cookie y los repositorios filtran por ella. En el panel del caso no existe, y EJ-N5.11 no la agrega: tiene un solo caso, que no corre en paralelo, sobre una base que se siembra de nuevo en cada `up`, con un código fijo. Su `SALIDA.md` muestra lo que cuesta: corrido dos veces sin volver a sembrar, el mismo caso da rojo con «Ya existe un tramo con el código RN99990040.» ([T-N5.5.1](#t-n5-5-1), parte 4).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto |
| --- | --- | --- |
| E1 | El caso del alta deja de fallar al azar: espera el testigo, verifica con `Expect`, y cada corrida tiene su tramo sin chocar con «el código ya existe» | C2: es propio de Blazor Server. En la app móvil no hay circuito: el testigo es que el elemento exista en el árbol y el teclado esté cerrado ([T-N5.5.3](#t-n5-5-3)) |
| E2 | El bacheo cuelga de un tramo sembrado: el estado de partida lo deja la siembra, no otra prueba | — |
| E4 | En una máquina nueva o en un contenedor, las causas por cultura, zona horaria y memoria compartida aparecen por primera vez | Fijar cultura y zona horaria en el contexto del navegador |
| E3, E5, E6, E7 | No aplica: no hay pantalla del panel que estabilizar (QGIS, la extensión opcional y el trabajo previo al código) | — |

En C1 no hay diferencia: un caso intermitente lo es igual con B o con C.

#### 4. Ejemplos concretos

**EJ-N5.3 (ver [T-N5.5.1](#t-n5-5-1)).** De él, aquí se usa la clase base `E2ETestBase` y una prueba de la infraestructura misma. Todo en `tests/MovilidadUrbana.E2ETests/`, en `59399ba`.

**El testigo y su espera.** La vista lo publica en el layout, que envuelve a todas las páginas (`src/MovilidadUrbana.Web/Components/Layout/MainLayout.razor`, líneas 22-23):

```razor
<div hidden data-testid="estado-app"
     data-interactivo="@RendererInfo.IsInteractive.ToString().ToLowerInvariant()"></div>
```

`RendererInfo.IsInteractive` vale `false` mientras la página es el HTML del servidor y `true` cuando el circuito quedó establecido. La clase base lo espera dentro de la navegación, para que ningún caso tenga que acordarse (`Infrastructure/E2ETestBase.cs`, líneas 142-157, sin los comentarios):

```csharp
protected async Task IrAAsync(string ruta)
{
    await Page.GotoAsync(ruta);
    await WaitForInteractiveAsync();
}

protected async Task WaitForInteractiveAsync() =>
    await Expect(Page.GetByTestId("estado-app")).ToHaveAttributeAsync("data-interactivo", "true");
```

**El estado aislado.** Cada prueba estrena su cookie de sesión antes de navegar (líneas 68-85, sin las líneas de la traza):

```csharp
[SetUp]
public async Task StartFreshSessionAsync()
{
    await Context.AddCookiesAsync(
    [
        new Cookie
        {
            Name = CookieDeSesion,
            Value = Guid.NewGuid().ToString("n"),
            Url = TestAppServer.UrlBase
        }
    ]);
}
```

Y el supuesto se prueba: `CadaPruebaTrabajaSobreSuPropioConjuntoDeDatos` (`LocalidadesTests.cs`, líneas 157-174) agrega una localidad, abre otra página con otra sesión y verifica que ésa ve las dos sembradas y no la nueva. No detecta un defecto del producto: protege el supuesto del que depende el paralelismo (`E2G`, §5, reparo de la primera pregunta guía).

**Cultura, zona horaria y móvil sin trampa.** El contexto del navegador fija `Locale = "es-AR"` y `TimezoneId = "America/Argentina/Buenos_Aires"` (líneas 57-58), porque los separadores de miles son parte de lo que se verifica. Y si se pide emular un teléfono y Playwright no conoce el dispositivo, la prueba lanza una excepción en lugar de seguir en escritorio (líneas 42-46): la peor prueba es la que pasa sin haber probado lo que decía (`E2G`, §7.6).

**La traza del caso fallido.** La clase graba la traza de Playwright en cada caso y la guarda sólo si el caso falló (líneas 87-127): un `.zip` con el DOM (el árbol de elementos de la página que arma el navegador) paso a paso, la red y la consola. Que esa traza se abre con el visor de Playwright, el propio `E2G` lo declara no verificado (§9.2).

**EJ-N5.11 (ver [T-N5.5.1](#t-n5-5-1)): la clase base de sus casos y la espera del circuito.** `E2EBase.cs` hereda de `PageTest`, se conecta al navegador del otro contenedor, fija la dirección del panel y la cultura argentina, y cuenta lo que veía la persona cuando un caso falla:

```csharp
// tests/EJ-N5.11.Tramos.E2E/E2EBase.cs
using System.Text;
using Microsoft.Playwright;
using Microsoft.Playwright.NUnit;

namespace Tramos.E2E;

/// <summary>
/// La base de los casos E2E. Hereda de <see cref="PageTest"/>, que le da a cada caso una página nueva en su propio
/// contexto de navegador. Agrega tres cosas:
/// - el navegador no se lanza aquí: se conecta al servidor de Playwright que corre en otro contenedor
///   (la variable E2E__Navegador, por ejemplo ws://navegador:3000/);
/// - la dirección del panel (E2E__Panel) es la base de cada GotoAsync, con la cultura argentina;
/// - <see cref="AbrirAsync"/> devuelve el control recién cuando el circuito de Blazor dibujó la página.
/// Sin las dos variables, los casos quedan ignorados: no fallan.
/// </summary>
public abstract class E2EBase : PageTest
{
    public const string VariableDelPanel = "E2E__Panel";
    public const string VariableDelNavegador = "E2E__Navegador";

    private static string Variable(string nombre)
    {
        var valor = Environment.GetEnvironmentVariable(nombre) ?? "";
        if (valor == "")
            Assert.Ignore($"Sin sistema: falta la variable {nombre}.");
        return valor;
    }

    /// <summary>El navegador está en otro contenedor: Playwright se conecta a su servidor en vez de lanzarlo.</summary>
    public override Task<(string, BrowserTypeConnectOptions?)?> ConnectOptionsAsync() =>
        Task.FromResult<(string, BrowserTypeConnectOptions?)?>((Variable(VariableDelNavegador), null));

    public override BrowserNewContextOptions ContextOptions() => new()
    {
        BaseURL = Variable(VariableDelPanel),
        // Los números se muestran con la cultura del panel; el navegador habla como una persona de aquí.
        Locale = "es-AR",
        TimezoneId = "America/Argentina/Buenos_Aires",
    };

    /// <summary>
    /// Abre una ruta del panel y espera a que el circuito de Blazor haya dibujado la página.
    ///
    /// El panel es Interactive Server: primero llega el HTML prerenderizado, con el formulario ya visible pero sin nadie
    /// del otro lado; después el navegador abre el circuito (un WebSocket a /_blazor) y el servidor manda el primer
    /// dibujo (un mensaje JS.RenderBatch). Lo que se escriba antes de ese dibujo se pierde, porque el componente vuelve
    /// a empezar. El panel de EJ-N4.10 no publica un testigo de «listo», así que la prueba mira el circuito mismo: se
    /// suscribe antes de navegar, para no perder el mensaje.
    /// </summary>
    protected async Task AbrirAsync(string ruta)
    {
        var dibujado = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        void AlAbrirUnWebSocket(object? _, IWebSocket ws)
        {
            if (!ws.Url.Contains("/_blazor")) return;
            ws.FrameReceived += (_, mensaje) =>
            {
                if (Texto(mensaje).Contains("JS.RenderBatch")) dibujado.TrySetResult();
            };
        }

        Page.WebSocket += AlAbrirUnWebSocket;
        try
        {
            await Page.GotoAsync(ruta);
            await dibujado.Task.WaitAsync(TimeSpan.FromSeconds(15));
        }
        finally
        {
            Page.WebSocket -= AlAbrirUnWebSocket;
        }
    }

    // El circuito habla en binario (MessagePack): el nombre del mensaje viaja como texto dentro de los bytes.
    private static string Texto(IWebSocketFrame mensaje) =>
        mensaje.Text ?? Encoding.UTF8.GetString(mensaje.Binary ?? []);

    /// <summary>
    /// Si el caso falló, deja en la salida lo que veía la persona en ese momento: el estado de la pantalla y los avisos.
    /// Es lo primero que se mira para saber si falló el sistema o la prueba.
    /// </summary>
    [TearDown]
    public async Task ContarLoQueSeVeia()
    {
        if (TestContext.CurrentContext.Result.Outcome.Status != NUnit.Framework.Interfaces.TestStatus.Failed) return;
        var estado = await Page.Locator(".alta").GetAttributeAsync("data-estado", new() { Timeout = 2000 });
        TestContext.Out.WriteLine($"Lo que veía la persona: estado «{estado}».");
        foreach (var aviso in await Page.Locator("[role=alert], [role=status], .validation-message").AllInnerTextsAsync())
            if (!string.IsNullOrWhiteSpace(aviso))
                TestContext.Out.WriteLine($"  aviso: «{aviso.Trim()}»");
    }
}
```

`AbrirAsync` espera el primer dibujo del circuito. El panel de EJ-N4.10 no publica un testigo como el del laboratorio, así que la base mira el circuito mismo; por qué hace falta esperarlo es de la parte 2 de esta sección. Tres piezas del código, para quien no las vio: el circuito viaja por un **WebSocket**, una conexión que queda abierta entre el navegador y el servidor ([U-N4.1](#u-n4-1)<!-- etapa 6 -->); sus mensajes van en **MessagePack**, un formato binario, por eso `Texto` busca el nombre dentro de los bytes; y un **`TaskCompletionSource`** es una tarea que el código completa a mano, aquí cuando llega el mensaje, y que `WaitAsync` espera con un tiempo máximo. Esa espera es un recurso de este ejemplo, no el camino de la guía. Se apoya en un nombre interno de ASP.NET Core: «JS.RenderBatch» lo envía la clase `RemoteRenderer`, declarada `internal` (dotnet/aspnetcore, rama `release/10.0`, `src/Components/Server/src/Circuits/RemoteRenderer.cs`), sin contrato público, así que una versión nueva puede cambiarlo sin aviso. Además espera que el mensaje llegue, no que el navegador lo haya aplicado. El camino de la guía es el testigo que publica la vista, el de EJ-N5.3, arriba. Sin esa espera (la línea de `WaitAsync` borrada en una copia), el caso falló 4 de 5 veces: la pantalla quedó en `ErrorDeEntrada` porque se perdió un dato ya escrito, el código («El código de tramo es obligatorio.») o la superficie; la quinta pasó (`SALIDA.md` de EJ-N5.11, corrida del 2026-12-10, paso 2). Una corrida en verde sin la espera no prueba que sobre.

**Lo que ya se vio en un navegador en la cadena.** En la guía 1, EJ-N4.4 (el aviso de reconexión) se corrió en Chromium con la imagen `mcr.microsoft.com/playwright:v1.62.1-noble`: con el servidor detenido, un clic en «Sumar» no cambió nada, y al volver otro proceso la página se recargó con los datos de antes («Hay 3 tramos»), porque lo que vivía en la memoria del circuito se perdió (`Ejemplos/01-Clean/EJ-N4.4-Aviso-De-Reconexion/SALIDA.md`, «En un navegador», bloque 3). Es la misma ventana que el testigo cubre: un clic sin circuito no deja rastro.

**Buscar una intermitencia.** El script del laboratorio repite la suite: `REPETIR=8 PROYECTO=login scripts/pruebas.sh` la corre ocho veces seguidas, porque «una prueba que pasó una vez no probó nada» (comentario de `scripts/pruebas.sh`). Lo que registró el laboratorio con sus dos superficies chicas, Hola Mundo y Login, al sumar el testigo: «0 de 8 en rojo» en cada una (`evidencia/2026-09-03-testigo-de-hidratacion/corrida.log`). En la lista de archivos de `evidencia/` en `59399ba`, las únicas corridas repetidas son de esas dos superficies (`2026-09-03-testigo-de-hidratacion/corrida.log` y `2026-09-12-unificacion/holamundo-script-3-corridas.log` y `login-script-3-corridas.log`); de la suite de EJ-N5.3 repetida no hay ninguna.

**Diagnosticar un caso en rojo,** del paso más barato al más caro (`E2G`, §7.10):
1. Leer el mensaje: Playwright dice qué localizador esperaba, qué encontró y cuánto esperó.
2. Correr sólo ese caso. Si pasa solo y falla en grupo, es estado compartido o paralelismo. `E2G` (§7.10) da la orden así, para una máquina con el SDK 10. En `59399ba` un caso de `MovilidadUrbana.ApiWeb.Tests` tiene el mismo nombre, así que conviene correrla desde la carpeta del proyecto E2E, `tests/MovilidadUrbana.E2ETests/`. Corrida así, con el SDK 10.0.403, eligió ese caso solo y lo dio en verde: «Total tests: 1», «Passed: 1», en 29,6 s con la publicación de la aplicación (`Ejemplos/02-Pruebas/EJ-N5.3-E2E-Laboratorio/SALIDA.md`, corrida del 2026-12-10):

```bash
dotnet test --filter "FullyQualifiedName~RechazaElAltaConCamposInvalidos"
```

3. Ver el navegador: `<Headless>false</Headless>` en `pruebas.runsettings`, en la máquina propia.
4. Abrir la traza del caso fallido, en `resultados/trazas/`.

#### 5. Preguntas guía

- **¿De qué depende este caso que el caso no controla?** Revisá tiempo, orden, datos, cultura y máquina. *Pista:* la tabla de causas de la parte 7.
- **¿Qué localizador elegirías para el botón «Guardar» del alta del tramo, y cuál para la fila del tramo en la consulta?** *Pista:* parte 2, segundo bloque y el párrafo del localizador accesible.
- **¿Por qué la espera del testigo va en `IrAAsync` y no en cada caso?** *Pista:* parte 4, «El testigo y su espera»; `E2G`, §7.2, último párrafo.
- **Un caso verifica sólo que un aviso desapareció. ¿Qué le falta?** *Pista:* parte 2, tercer bloque, la aserción negada.
- **¿Qué prueba protege el aislamiento, y qué defecto del producto detecta?** *Pista:* parte 4, «El estado aislado».
- **¿Cuándo no aplica?** Cuando el caso falla siempre (es un defecto, no una intermitencia) y cuando no hay servidor con estado: en una página estática o en la app móvil, las causas son otras. *Pista:* parte 2, primer bloque, «Qué no es»; [T-N5.5.3](#t-n5-5-3).

#### 6. Criterios de calidad

El código de la tabla es ILUSTRATIVO: muestra la forma, sin corrida propia.

| Malo | Bueno |
| --- | --- |
| `await Task.Delay(2000);` antes del clic | `IrAAsync` espera el testigo; después, `Expect(…)` con reintento |
| `Assert.That(await filas.CountAsync(), Is.EqualTo(3))` | `await Expect(filas).ToHaveCountAsync(3)` |
| `Page.Locator(".btn-primary")` | `Page.GetByRole(AriaRole.Button, new() { Name = "Guardar" })`, o `GetByTestId` declarado en la vista |
| Reintentar la corrida hasta que pase | Correr el caso solo, leer el mensaje y la traza, y quitar la dependencia |
| Las pruebas comparten la base y se limpian en el `[TearDown]` | Cada prueba con su conjunto de datos, por sesión o con datos únicos |

**Antipatrones.** Esperas fijas; selectores de diseño; aserciones sobre valores leídos; pruebas que dependen del orden; una configuración que cae en silencio a otra (escritorio en lugar de móvil); declarar el mismo parámetro en dos lugares (`E2G`, §9.3, «una configuración duplicada no es redundancia, es una contradicción esperando fecha»).

**Puntos clave.**
- En Blazor Server la página se ve antes de responder: se espera el testigo antes de tocar.
- Se verifica con `Expect`, que reintenta; nunca con una pausa.
- El localizador es un contrato: rol y nombre, o `data-testid` escrito con la vista.
- Cada prueba tiene sus datos; el aislamiento también se prueba.
- Una intermitencia se diagnostica, no se reintenta.

#### 7. Anexo

**Catálogo de intermitencias** (de `E2G`, §7.6, con la corrección que aplica el laboratorio). Se usa como lista de diagnóstico: se recorre de arriba abajo con el caso en rojo. CI es la integración continua, el servidor que compila y corre las pruebas en cada cambio; un runner es la máquina que ejecuta esa corrida.

| Causa | Cómo se manifiesta | Corrección |
| --- | --- | --- |
| Interacción antes de la interactividad | Falla en CI, pasa localmente | Testigo de interactividad |
| Estado compartido entre pruebas | Falla sólo en paralelo | Aislamiento por sesión |
| Espera fija demasiado corta | Falla en máquinas cargadas | Aserción con reintento |
| Clic durante una animación | Falla al azar en modales y desplegables | Estado del componente en vez de JavaScript de terceros |
| Cultura o zona horaria de la máquina | Falla en un runner y pasa en otro | `Locale` y `TimezoneId` en el contexto |
| Emulación móvil que cae a escritorio | Pasa, pero no probó lo que decía | Fallar si falta el descriptor |
| Causa desconocida, sólo en CI | Falla una vez cada tantas | Abrir la traza del caso |
| Memoria compartida chica en un contenedor | Chromium muere a mitad de la corrida | `--disable-dev-shm-usage` o más `--shm-size`; medido innecesario a esta escala |

**Lista de verificación** (frente a una prueba intermitente; sobre `E2G`, Anexo C.3).
- [ ] El caso navega con el ayudante que espera el testigo.
- [ ] Ninguna pausa fija; toda verificación es `Expect(…)`.
- [ ] Los localizadores son rol y nombre, o `data-testid`; ninguno por clase de CSS.
- [ ] El caso no depende de datos ni del orden de otro.
- [ ] Cultura y zona horaria fijadas.
- [ ] Se lo corrió solo y repetido, y se leyó la traza del fallo.

**Fuentes.** `E2G` (§5.3, §5.4, §6.2 a §6.4, §7.1 a §7.3, §7.6, §7.10, §9.2, §9.3, Anexo C). `LE`, en `59399ba`: `tests/MovilidadUrbana.E2ETests/Infrastructure/E2ETestBase.cs`, `LocalidadesTests.cs`, `src/MovilidadUrbana.Web/Components/Layout/MainLayout.razor`, `scripts/pruebas.sh`, `evidencia/2026-09-03-testigo-de-hidratacion/`. Playwright para .NET, «Locators»: https://playwright.dev/dotnet/docs/locators. EJ-N4.4: `Ejemplos/01-Clean/EJ-N4.4-Aviso-De-Reconexion/SALIDA.md`. Consultados el 2026-12-09.

<a id="t-n5-5-2"></a>
### T-N5.5.2 Componentes con bUnit

Marca PPS: opcional (heredada de la unidad) · Escenarios: E1, E2 · Ejemplos: EJ-N5.4 (Er, `LE@1f02f40`; corrido el 2026-12-09); EJ-N4.10 (AC, guía 1: ver [U-N4.2](#u-n4-2)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir y leer una prueba de componente con bUnit: dibujar el componente con sus parámetros y servicios, buscar elementos, actuar sobre ellos, esperar lo asíncrono y verificar el marcado; y a saber qué queda fuera de su alcance y necesita el navegador.

**Qué se necesita.** [T-N5.5.1](#t-n5-5-1); qué es un componente Razor y un parámetro ([T-N4.1.2](#t-n4-1-2)<!-- etapa 6 -->); qué es un doble ([T-N5.2.2](#t-n5-2-2)).

Las pruebas de las pantallas de la guía 1 se escriben con bUnit, y aquí se enseña cómo. bUnit dibuja un componente Razor en la memoria del proceso de la prueba, sin navegador ni circuito, y le da a la prueba el marcado resultante para buscar, tocar y verificar. Corre en milisegundos y no necesita levantar la aplicación, por eso conviene para todo lo que una pantalla promete y se puede leer en su marcado: qué se muestra en cada estado, qué texto aparece, qué pide a sus servicios. Lo que depende del navegador real (el foco, el estilo, el circuito) se queda para la E2E.

#### 2. Definición

**Pregunta: la de [T-N5.5.1](#t-n5-5-1)**, «¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple?», para la parte de la pantalla que se puede comprobar sin navegador.

**Respuesta: con una prueba de componente: bUnit dibuja el componente en memoria, con los parámetros y los servicios que la prueba le da, y la prueba actúa sobre su marcado y verifica lo que quedó.**

Resuelve el costo de la E2E para lo que no necesita navegador. La página oficial lo dice así: «bUnit is a testing library for Blazor Components», que se apoya en marcos de prueba existentes, «such as xUnit, NUnit, MSTest and TUnit», y «runs a test in milliseconds, compared to browser-based UI tests which usually take seconds to run» (https://bunit.dev/). Para buscar elementos y leer el marcado usa AngleSharp, una biblioteca que interpreta HTML en .NET: los tipos `AngleSharp.Html.Dom.…` aparecen en los mensajes de la falla provocada de EJ-N5.4. **Qué no es:**
- **Una E2E:** no abre un navegador ni pasa por el circuito; no ve el CSS, el foco ni lo que anuncia un lector de pantalla. `PAN`, escrito sobre una revisión anterior del laboratorio, la nombra como «un nivel intermedio —componentes Razor renderizados en proceso, sin navegador—» que el laboratorio todavía no usaba (§9, «Lo que este documento no cubre»); en `1f02f40` ya la usa.
- **Una unitaria pura:** si la prueba llama a una función sin dibujar nada, es una unitaria aunque viva en la carpeta de componentes, como `TextoConMarcasTests` en EJ-N5.4.

Tres términos de apoyo. **Marcado** es el HTML que produce el componente. **Contexto de bUnit** (`BunitContext`) es el objeto que dibuja los componentes y guarda los servicios que reciben; una clase de prueba puede heredar de él o crearlo en el `[SetUp]`. **Componente bajo prueba** es el que se dibuja; bUnit devuelve un `IRenderedComponent<T>` para buscar en él.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto |
| --- | --- | --- |
| E1 | Cada estado del alta del tramo (vacío, enviando, rechazo por campo, éxito, sin permiso, sin servicio) se prueba sin navegador, con una API falsa que contesta lo que cada caso necesita | C2: sólo Blazor; los componentes de una app MAUI con XAML no se dibujan con bUnit. C5: un 422 por un dato que falta se prueba como un estado más |
| E2 | La pantalla del bacheo, con el catálogo: los valores llegan de un servicio que la prueba reemplaza | — |
| E3, E4, E5, E6, E7 | No aplica: no hay un componente del panel que probar (QGIS, la corrida desde cero, la extensión opcional y el trabajo previo al código) | — |

En C1 no hay diferencia: con B o con C, la pantalla tiene los mismos estados y se prueba igual.

#### 4. Ejemplos concretos

**EJ-N5.4 (Er, `LE@1f02f40`).** Demuestra las pruebas de componentes del laboratorio: 22 pruebas en cinco clases (el panel del asistente, el alta y la baja de localidades que llegan por la dirección, la página de resultados y el texto con negrita), con una falla provocada. Precondiciones: Git y Docker; no hace falta base, navegador ni modelo. Resultado esperado: 22 de 22 en verde; con la negrita sin escapar, las 3 de `TextoMarcadoTests` en rojo; de vuelta al original, en verde. Dónde: https://github.com/hdcm-dev/Lab-E2E.WebBlazor, `tests/MovilidadUrbana.UnitTests/Componentes/`, en `1f02f40`; la salida, en `Ejemplos/02-Pruebas/EJ-N5.4-Componentes-bUnit/SALIDA.md` (2026-12-09, SDK 10.0.403).

La orden, como la registra su `SALIDA.md`:

```bash
git clone https://github.com/hdcm-dev/Lab-E2E.WebBlazor.git
mkdir lab && git -C Lab-E2E.WebBlazor archive 1f02f40 | tar -x -C lab
cd lab
docker run --rm -it -v "$PWD":/w/lab -w /w/lab --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# dentro del contenedor:
dotnet test tests/MovilidadUrbana.UnitTests/MovilidadUrbana.UnitTests.csproj \
  --filter "FullyQualifiedName~MovilidadUrbana.UnitTests.Componentes" --logger "console;verbosity=normal"
```

El archivo `Componentes/TextoConMarcasTests.cs` tiene dos clases: `TextoConMarcasTests`, la unitaria de la función que no pinta nada, y `TextoMarcadoTests`, que pinta el componente con bUnit (`SALIDA.md` de EJ-N5.4, paso 1). El caso más chico muestra la forma entera (líneas 27-46): el componente `TextoMarcado` pinta en negrita lo que va entre `**…**`, y la prueba comprueba que lo que llega ahí se escribe como texto, nunca como marcado.

```csharp
[FixtureLifeCycle(LifeCycle.InstancePerTestCase)]
public class TextoMarcadoTests : BunitContext
{
    [TestCase("Tocá **<script>alert(1)</script>** ahora.", "<script>alert(1)</script>")]
    [TestCase("Tocá **<b>Guardar</b>** [1].", "<b>Guardar</b>")]
    [TestCase("**<img src=x onerror=alert(1)>**", "<img src=x onerror=alert(1)>")]
    public void DentroDeLaNegrita_SeEscapa(string texto, string crudo)
    {
        var c = Render<TextoMarcado>(p => p.Add(x => x.Texto, texto));
        var strong = c.Find("strong");
        Assert.Multiple(() =>
        {
            Assert.That(strong.TextContent, Is.EqualTo(crudo), "el contenido llega como texto");
            Assert.That(strong.Children, Is.Empty, "ningún elemento dentro de la negrita");
            Assert.That(c.FindAll("script, b, img"), Is.Empty);
            Assert.That(c.Markup, Does.Contain("&lt;"));
        });
    }
}
```

Se lee así. La clase hereda de `BunitContext`, y `InstancePerTestCase` le da un contexto nuevo a cada caso. `Render<TextoMarcado>(p => p.Add(x => x.Texto, texto))` dibuja el componente con su parámetro. `Find("strong")` busca con un selector CSS sobre el marcado y falla si no hay ninguno; `FindAll` devuelve todos. `c.Markup` es el HTML entero. La falla provocada cambia una línea del componente para que la negrita deje de escapar, y las tres pruebas quedan en rojo con el motivo a la vista (`SALIDA.md`, paso 2):

```text
  1)   el contenido llega como texto
Assert.That(strong.TextContent, Is.EqualTo(crudo))
  Expected string length 25 but was 8. Strings differ at index 0.
  Expected: "<script>alert(1)</script>"
  But was:  "alert(1)"
...
  4)   Assert.That(c.Markup, Does.Contain("&lt;"))
  Expected: String containing "&lt;"
  But was:  "Tocá <strong><script>alert(1)</script></strong> ahora."
...
Failed!  - Failed:     3, Passed:     0, Skipped:     0, Total:     3, Duration: 654 ms - MovilidadUrbana.UnitTests.dll (net10.0)
```

Las órdenes de la falla y de la vuelta al original están en el mismo `SALIDA.md`. Las demás clases suman tres piezas que una pantalla real necesita (`Componentes/ContextoDeComponentes.cs`, líneas 24-38; `PanelTests.cs`, líneas 27-29 y 62):
- **Servicios.** `Services.AddSingleton(…)` registra lo que el componente recibe con `@inject`; ahí se ponen los dobles.
- **Interacción.** `Find(…).Input("…")` escribe en un campo, `Click()` aprieta, `Submit()` envía el formulario; cada acción vuelve a dibujar el componente.
- **Lo asíncrono.** `WaitForAssertion(() => …)` reintenta la aserción hasta que se cumple o vence el tiempo, como `Expect` en Playwright. Dos detalles del contexto: `JSInterop.Mode = JSRuntimeMode.Loose` deja que el componente llame a JavaScript sin que la prueba lo prepare, y `SetRendererInfo(new RendererInfo("Server", isInteractive: true))` le dice al componente que es interactivo, porque en bUnit no hay circuito que lo diga.

**EJ-N4.10 (AC, guía 1: ver [U-N4.2](#u-n4-2)<!-- etapa 6 -->).** De él, aquí se usan las pruebas de la pantalla de alta del tramo, que la guía 1 deja para esta sección: el flujo del alta probado estado por estado con bUnit y una API falsa. Las pruebas están en `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/tests/EJ-N4.10.Tramos.Panel.Tests/Alta/`. Un ayudante, `Pantalla.cs`, nombra lo que hace la persona (líneas 10-25):

```csharp
public static void Cargar(IRenderedComponent<AltaDeTramo> cut, string codigo, string superficie, string origen, string destino)
{
    cut.Find("#codigo").Change(codigo);
    cut.Find("#superficie").Change(superficie);
    cut.Find("#origen").Change(origen);
    cut.Find("#destino").Change(destino);
}

public static void Guardar(IRenderedComponent<AltaDeTramo> cut) => cut.Find("form").Submit();

public static void Esperar(IRenderedComponent<AltaDeTramo> cut) =>
    cut.WaitForState(() => Estado(cut) != "Enviando", TimeSpan.FromSeconds(15));
```

Y la prueba del éxito dibuja la pantalla con un `HttpClient` cuyo manejador es falso, carga el tramo y verifica el aviso con el código como lo guardó la API, no como se tipeó (`Alta/FlujoDelAltaTests.cs`, líneas 31-36 y 87-99; fragmento, el caso sigue con más aserciones):

```csharp
private IRenderedComponent<AltaDeTramo> Dibujar(Func<HttpRequestMessage, Task<HttpResponseMessage>> responder)
{
    manejador = new ManejadorFalso(responder);
    ctx.Services.AddSingleton(new ClienteDeTramos(new HttpClient(manejador) { BaseAddress = ManejadorFalso.Base }));
    return ctx.Render<AltaDeTramo>();
}

[Test]
public void Exito_201_dice_Tramo_guardado_y_muestra_el_tramo_que_publica_la_API()
{
    var cut = Dibujar(ManejadorFalso.Creado(TramoNuevo));
    Cargar(cut, "rn99990040", "Pavimentada", "20", "31.5");

    Guardar(cut);
    Esperar(cut);
    Assert.That(Estado(cut), Is.EqualTo("Exito"));
    Ver(cut, "después del 201:");

    Assert.That(cut.Find("[role=status]").TextContent.Trim(), Is.EqualTo("Tramo RN99990040 guardado."),
        "el código como lo guardó la API, no como se tipeó");
```

Dos diferencias con el laboratorio: busca los campos por su `id` y los avisos por su rol (`[role=status]`, `[role=alert]`), que es lo que usa un lector de pantalla; y espera por el estado que la pantalla publica en `data-estado`, no por un tiempo. Los 15 casos del flujo pasaron, y al borrar la rama del 422 en el cliente los cuatro que la miran quedaron en rojo (`SALIDA.md`, paso 11):

```text
  Failed Un_422_va_debajo_del_campo_que_nombra_y_lo_cargado_queda("Codigo","codigo","RN12340010","La ruta RN1234 no existe.") [359 ms]
  Error Message:
     Assert.That(Estado(cut), Is.EqualTo("ErrorDeEntrada"))
  Expected: "ErrorDeEntrada"
  But was:  "ErrorInesperado"
...
Total tests: 4
     Failed: 4
```

La orden para correr sólo el flujo, dentro del contenedor del SDK que abre su `SALIDA.md` y desde la carpeta del ejemplo:

```bash
dotnet test tests/EJ-N4.10.Tramos.Panel.Tests/EJ-N4.10.Tramos.Panel.Tests.csproj \
  --filter "FullyQualifiedName~FlujoDelAlta" --logger "console;verbosity=detailed"
```

#### 5. Preguntas guía

- **¿Qué servicios recibe el componente, y cuáles reemplazás por un doble?** *Pista:* parte 4, `Services.AddSingleton` y el `HttpClient` con manejador falso de EJ-N4.10; [T-N5.2.2](#t-n5-2-2).
- **¿Cómo esperás a que la pantalla termine de responder?** *Pista:* parte 4, `WaitForAssertion` y `WaitForState`; compará con `Expect` en [T-N5.5.4](#t-n5-5-4).
- **¿Esta prueba dibuja algo, o es una unitaria en la carpeta equivocada?** *Pista:* parte 2, «Qué no es»; `TextoConMarcasTests`.
- **¿Qué promesa de la pantalla de alta no puede comprobar bUnit?** *Pista:* el párrafo «Lo que la pantalla del caso ya tiene probado sin navegador», en [T-N5.5.1](#t-n5-5-1), parte 4.
- **¿Cuándo no aplica?** Cuando la promesa depende del navegador real (foco, estilo, lector de pantalla, circuito cortado), cuando la pantalla no es Blazor (MAUI con XAML) y cuando lo que se prueba es una función sin marcado. *Pista:* parte 2 y parte 3, fila E1.

#### 6. Criterios de calidad

El código de la tabla es ILUSTRATIVO: muestra la forma, sin corrida propia.

| Malo | Bueno |
| --- | --- |
| `Assert.That(c.Markup, Does.Contain("guardado"))` sobre todo el HTML | `c.Find("[role=status]").TextContent` con el texto exacto |
| `await Task.Delay(100);` para dar tiempo al componente | `WaitForAssertion(…)` o `WaitForState(…)`, que esperan por la condición |
| La prueba dibuja la pantalla contra la API real para probar un 422 | Un manejador falso que contesta el 422; contra la API, una prueba aparte que lo confirma |
| Afirmar que se llamó un método privado del componente | Afirmar lo que la persona vería en el marcado |

**Antipatrones.** Esperas fijas también en bUnit: el laboratorio todavía tiene una, `await Task.Delay(100)` en `LocalidadesDeeplinkTests.cs`, línea 50, en `1f02f40` (criterio de esta guía: cambiarla por `WaitForAssertion`); verificar contra el marcado entero en vez del elemento; selectores por clase de diseño; probar con bUnit lo que sólo el navegador puede mostrar.

**Puntos clave.**
- bUnit dibuja el componente en memoria: rápido, sin navegador ni circuito.
- Render, buscar, actuar, esperar por condición, verificar el marcado.
- Los servicios se reemplazan por dobles en el contexto; la API, con un manejador falso.
- Lo que depende del navegador real queda para la E2E.

#### 7. Anexo

**Plantilla comentada de una prueba de componente.** Es ILUSTRATIVA: junta la forma de EJ-N5.4 y EJ-N4.10, sin corrida propia.

```csharp
public class AltaDeTramoComponenteTests
{
    private BunitContext ctx = null!;

    [SetUp] public void Preparar() => ctx = new BunitContext();   // ¿Un contexto nuevo por caso?
    [TearDown] public void Limpiar() => ctx.Dispose();

    [Test]
    public void Nombre_que_dice_la_promesa()                       // ¿Qué promesa de la pantalla?
    {
        // ¿Qué servicios recibe el componente, y qué doble va en cada uno?
        // var cut = ctx.Render<AltaDeTramo>();                      ¿Con qué parámetros?
        // Actuar: Find(...).Change / Input / Click / Submit         ¿Qué hace la persona?
        // Esperar: WaitForState / WaitForAssertion                  ¿Por qué condición?
        // Verificar: Find(...).TextContent, FindAll(...)            ¿Qué vería la persona?
    }
}
```

| Parte | Pregunta que la completa |
| --- | --- |
| Contexto | ¿Comparte estado con otro caso? |
| Servicios | ¿Qué recibe el componente y qué doble lo reemplaza? |
| Render | ¿Con qué parámetros se dibuja? |
| Actuar | ¿Qué hace la persona? |
| Esperar | ¿Qué condición dice que terminó? |
| Verificar | ¿Qué texto o elemento vería la persona, y qué no tenía que aparecer? |

**Lista de verificación.**
- [ ] La prueba dibuja el componente; si no, es una unitaria.
- [ ] Los servicios externos son dobles declarados.
- [ ] Ninguna espera fija.
- [ ] Busca por rol, `id` o `data-testid`, no por clase de diseño.
- [ ] Verifica el elemento, no el marcado entero.
- [ ] Se la vio fallar una vez.
- [ ] Lo que pide navegador está anotado para la E2E.

**Fuentes.** bUnit: https://bunit.dev/ y https://www.nuget.org/packages/bunit/2.15.2. `LE`, en `1f02f40`: `tests/MovilidadUrbana.UnitTests/Componentes/`, `src/MovilidadUrbana.Web/Components/Shared/Asistente/TextoMarcado.razor`. EJ-N5.4: `Ejemplos/02-Pruebas/EJ-N5.4-Componentes-bUnit/`. EJ-N4.10: `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/`. `PAN`, §9. Consultados el 2026-12-09.

<a id="t-n5-5-3"></a>
### T-N5.5.3 Móvil (C2)

Marca PPS: opcional (heredada de la unidad) · Escenarios: E1 · C2 · Ejemplos: EJ-N5.5 (E: ViewModel, ver [T-N5.2.2](#t-n5-2-2); E: suite Appium, `LE@59399ba`, `tests/MovilidadUrbana.MAUI.UITests/`, corrida el 2026-09-13)

#### 1. Resumen ejecutivo

**Qué se aprende.** A probar la pantalla de una app MAUI en dos niveles: su lógica en el ViewModel, con dobles de la plataforma y sin dispositivo; y lo que sólo se ve en el teléfono, con Appium. Y a decidir qué va a cada nivel.

**Qué se necesita.** [T-N5.5.1](#t-n5-5-1) y [T-N5.2.2](#t-n5-2-2). MAUI y el patrón MVVM (*Model-View-ViewModel*) se enseñan en la guía 1, [U-N4.8](#u-n4-8)<!-- etapa 6 -->.

En una app móvil no hay navegador ni documento HTML: hay un árbol de controles nativos, una pantalla y un dispositivo. Playwright no sirve. La pantalla se prueba en dos niveles. El **ViewModel** es la clase que guarda lo que la pantalla muestra y los comandos que ejecuta; no conoce la pantalla, así que se prueba con NUnit como una clase común, reemplazando la navegación y los diálogos de la plataforma por dobles. Lo demás (el enlace con la vista, el teclado, el diálogo real) sólo se ve en el dispositivo, y para eso está Appium. La guía 7 aplica este tema a su app de campo con UICascaron y remite aquí.

#### 2. Definición

**Pregunta: la de [T-N5.5.1](#t-n5-5-1)**, «¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple?», sobre la superficie móvil.

**Respuesta: en dos niveles: el ViewModel con dobles de la plataforma, para toda la lógica, y una prueba en el dispositivo con Appium, que localiza los controles por su `AutomationId`, para lo que depende de la pantalla y de la plataforma.**

Resuelve que, sin DOM, la mayor parte de la pantalla se pueda probar igual en segundos y sin teléfono. La regla para repartir es de `PIP`: «si la pregunta se puede formular sin la palabra "se ve", "toca", "teclado" o "dispositivo", va al ViewModel» (§7.1). Para el dispositivo, Microsoft recomienda Appium, y pide que todo control que la prueba toque tenga la propiedad `AutomationId` con un valor único, que Appium usa para encontrarlo (`PIP`, §4.1, con la cita de la guía oficial de MAUI). **Qué no es:**
- **Playwright con otro nombre:** Appium no ve un DOM; ve el **árbol de accesibilidad**, la lista de controles que la plataforma expone con su identificador, y lo maneja con un **driver** por plataforma (UIAutomator2 en Android).
- **La prueba de un componente Blazor:** bUnit no dibuja XAML.
- **La prueba de la app de campo de la guía 7:** ésa aplica este tema a UICascaron, con su puente; este tema es dueño de la prueba genérica del cliente MAUI.

Un término de apoyo: **`AutomationId`**, la propiedad de un control MAUI que se traduce al identificador de accesibilidad de cada plataforma; cumple el papel del `data-testid` de la web.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto |
| --- | --- | --- |
| E1 | En el caso, el alta del tramo es sólo web. El ABM móvil del laboratorio ilustra la técnica: la validación y la navegación, en el ViewModel; que el error se vea junto al campo y que «Guardar» no quede bajo el teclado, en el dispositivo | C2: el cliente web va a [T-N5.5.1](#t-n5-5-1) |
| E2 | En el caso, el bacheo también es web; en un cliente móvil valdría la misma división | — |
| E5 | La pantalla de un toque de [U-N4.8](#u-n4-8)<!-- etapa 6 -->: su lógica, en el ViewModel con dobles; el toque, el teclado y la falta de señal, en el dispositivo. La guía 7 lo aplica a UICascaron ([U-N13.7](#u-n13-7)<!-- etapa 6 -->) | C2: es el contexto del tema, la captura MAUI sin conexión |
| E3, E4, E6, E7 | No aplica: QGIS, la corrida desde cero de la aplicación web, la revisión en oficina y el trabajo previo al código no tienen pantalla móvil | — |

En C1 no hay diferencia: el reparto entre ViewModel y dispositivo es el mismo con B o con C.

#### 4. Ejemplos concretos

**EJ-N5.5 (ver [T-N5.2.2](#t-n5-2-2)).** De él, aquí se usa cómo se prueba el ViewModel sin dispositivo. `TestEnvironment.cs` compone las capas reales de la app sobre una base SQLite propia de cada caso y pone dos dobles en lugar de la plataforma: `FakeNavigationService`, que anota las navegaciones, y `FakeAlertService`, que anota los avisos y contesta las confirmaciones (`tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs`, en `59399ba`). La prueba del editor con datos inválidos verifica un error por campo y que no volvió a la lista (`LocalidadEditorViewModelTests.cs`, líneas 11-28):

```csharp
[Test]
[Description("Con campos inválidos muestra un error por campo y no vuelve a la lista")]
public async Task GuardarInvalidoMuestraErrores()
{
    var vm = _entorno.Editor();
    vm.Initialize(null);
    vm.Nombre = "Go";
    vm.CodigoPostal = "12";

    await vm.SaveCommand.ExecuteAsync(null);

    Assert.That(vm.NombreError, Is.Not.Null);
    Assert.That(vm.ProvinciaError, Is.Not.Null);
    Assert.That(vm.CodigoPostalError, Is.Not.Null);
    Assert.That(vm.HabitantesError, Is.Not.Null);
    Assert.That(vm.Notice, Is.Not.Null);
    Assert.That(_entorno.Navegador.GoBackCount, Is.Zero);
}
```

La última línea es la promesa negativa: con datos inválidos no se vuelve. El proyecto de pruebas apunta a `net10.0` y no referencia el proyecto MAUI, cuyo único destino es Android: un proyecto `net10.0` no puede referenciar un ensamblado de Android sin su *workload* (el componente del SDK que agrega una plataforma, aquí Android) y sin dispositivo (`TUA`, §7.1). Por eso la lógica que se prueba vive en capas que no dependen de MAUI, y el proyecto de pruebas compila sus archivos directamente, como archivos enlazados: una línea por carpeta, para `Domain/`, `Application/`, `Infrastructure/` y `Presentation/` de la app (`MovilidadUrbana.MAUI.Tests.csproj`, líneas 27-30, en `59399ba`). La primera:

```xml
<Compile Include="..\..\src\MovilidadUrbana.MAUI\Domain\**\*.cs" LinkBase="MAUI\Domain" />
```

**EJ-N5.5, la suite Appium (E, `LE@59399ba`).** Demuestra cinco casos en un teléfono Android físico: el filtro sin coincidencias, el alta inválida con su aviso, el alta, edición y baja, el paso 1 vacío que no avanza, y la encuesta completa. Precondiciones: un teléfono conectado por USB, Appium con el driver UIAutomator2 y el entorno de desarrollo del laboratorio; no corre en CI, porque los servidores de integración no traen emulador ni dispositivo. Resultado registrado: dos corridas seguidas 5 de 5 en verde (3 min 21 s y 3 min 5 s, 2026-09-13), y una falsificación que puso en rojo exactamente la prueba cambiada (`PIP`, §5.5). Dónde: https://github.com/hdcm-dev/Lab-E2E.WebBlazor, `tests/MovilidadUrbana.MAUI.UITests/`; las salidas, en `evidencia/2026-09-13-uitests/` (`corrida-a-5-de-5.log`, `corrida-b-5-de-5.log`, `falsificacion.log` y una captura por prueba). Appium.WebDriver 8.0.0.

La falsificación esperó «Paso 2 de 3» donde la app dice «Paso 1 de 3» (`falsificacion.log`, en el idioma del sistema en que corrió):

```text
  Con error NoAvanzaConElPaso1Vacio [5 s]
  Mensaje de error:
     Assert.That(Texto("etiqueta-paso"), Is.EqualTo("Paso 2 de 3"))
  Expected: "Paso 2 de 3"
  But was:  "Paso 1 de 3"
...
Con error! - Con error:     1, Superado:     4, Omitido:     0, Total:     5, Duración: 3 m 3 s - MovilidadUrbana.MAUI.UITests.dll (net10.0)
```

Lo que la suite tuvo que agregar respecto de la web dice qué cambia en un dispositivo (`PIP`, §5.5 y §6.2): esperas por condición de hasta 60 segundos, porque guardar y volver a la lista puede tardar más de 30 en un teléfono modesto; cerrar el teclado **y esperar a que se cierre** antes de tocar, porque un toque durante la animación aterriza en otro lugar; desplazar hasta que el control esté en pantalla; volver a la barra de pestañas en cada `[SetUp]`; y un nombre único por corrida en el alta, porque el dispositivo conserva los datos entre corridas. Sin paralelismo: hay una sola pantalla. Reproducir la corrida pide el teléfono y el entorno del laboratorio; esta guía no la volvió a correr.

#### 5. Preguntas guía

- **Para esta verificación, ¿ViewModel o dispositivo?** Formulala en una frase y buscá las palabras «se ve», «toca», «teclado» o «dispositivo». *Pista:* parte 2, la regla de `PIP` §7.1, y su tabla de ejemplos.
- **¿Qué queda sin probar acá, y dónde se prueba?** *Pista:* `TUA`, §6.3: el enlace, el diseño y la plataforma, en el dispositivo.
- **¿Por qué no se puede referenciar el proyecto MAUI desde una prueba?** *Pista:* parte 4, el párrafo después del código; `TUA`, §7.1.
- **¿Qué identificadores declarás en el XAML de la pantalla de alta?** *Pista:* parte 2, `AutomationId`; `PIP`, §7.2.
- **¿Cuándo no aplica?** Cuando el cliente es web (va a [T-N5.5.1](#t-n5-5-1) y [T-N5.5.2](#t-n5-5-2)), y la parte de dispositivo, cuando no hay teléfono ni emulador disponible en la integración continua: queda local y declarada. *Pista:* parte 4, precondiciones de la suite Appium.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una prueba en el teléfono para cada borde de validación | Los bordes en el ViewModel (segundos, sin dispositivo); en el teléfono, una prueba por estado visible |
| Tocar por coordenadas o por texto visible | Tocar por `AutomationId`, que no cambia con el idioma ni el tamaño de letra |
| `Task.Delay` fijo antes del toque | Esperar una condición: que el control exista en el árbol y el teclado esté cerrado |
| La evidencia dice «pasó en el teléfono» | La evidencia nombra el dispositivo y adjunta la captura de cada prueba |

**Antipatrones.** Referenciar el proyecto MAUI desde las pruebas; afirmar sobre el mecanismo de enlace («se disparó `PropertyChanged` tres veces») en vez de la promesa (`TUA`, §6.2); una prueba que deja el editor abierto y tumba a las siguientes; confiar en una suite de dispositivo que nunca se vio fallar.

**Puntos clave.**
- Sin DOM, la lógica va al ViewModel con dobles; al dispositivo, lo que se ve y se toca.
- Appium localiza por `AutomationId` en el árbol de accesibilidad.
- En el dispositivo: esperas por condición, teclado cerrado, una sola pantalla, datos únicos.
- La guía 7 aplica este tema a su app y remite aquí.

#### 7. Anexo

**Tabla de reparto** (de `PIP`, §7.1), para completar con cada pantalla: una fila por verificación.

| Verificación | ¿ViewModel o dispositivo? | ¿Por qué? |
| --- | --- | --- |
| Con un nombre de dos letras, ¿aparece el error en el nombre? | ViewModel | Es lógica |
| ¿El error se ve junto al campo, en rojo? | Dispositivo | Es enlace y estilo |
| ¿«12,5» llega como 12,5? | Dispositivo | Es el teclado del sistema |
| ¿Cancelar la confirmación no borra? | ViewModel, con el doble de avisos | Es lógica; el diálogo real es de la plataforma |
| ¿«Guardar» queda visible con el teclado abierto? | Dispositivo | Es la plataforma |

**Lista de verificación.**
- [ ] Cada verificación está en la tabla de reparto, con su motivo.
- [ ] El ViewModel se prueba sin referenciar el proyecto MAUI, con dobles de navegación y de avisos.
- [ ] Todo control que toca la prueba de dispositivo tiene `AutomationId` único.
- [ ] Las esperas son por condición; el teclado se cierra antes de tocar.
- [ ] La evidencia nombra el dispositivo y trae una captura por prueba.
- [ ] La suite de dispositivo se vio fallar una vez.

**Fuentes.** `PIP`: https://github.com/hdcm-dev/Lab-Documentos, `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Pruebas-De-Interfaz-Por-Pantalla.md`; `TUA`: el mismo repositorio, `…/Test-Guide/Pruebas-Unitarias-Y-Arquitectura.md`, en `82b2fe1`. `LE`, en `59399ba`: `tests/MovilidadUrbana.MAUI.Tests/`, `tests/MovilidadUrbana.MAUI.UITests/`, `evidencia/2026-09-13-uitests/`. Appium.WebDriver: https://www.nuget.org/packages/Appium.WebDriver/8.0.0. Consultados el 2026-12-09.
