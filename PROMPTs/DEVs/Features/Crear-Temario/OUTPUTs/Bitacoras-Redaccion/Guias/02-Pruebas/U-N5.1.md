<a id="u-n5-1"></a>
## U-N5.1 Qué es una prueba y sus tipos

Marca PPS: esencial

**De qué va.** El alta de un tramo tiene reglas, y cada una vive en un lugar distinto: el formato del código lo controla el dominio; el código repetido, el caso de uso; la superficie que no está en el catálogo, el contrato de la API, y la clave única, la base (la columna «Dónde se valida» del diccionario del tramo, [Caso de estudio, §4.3](#cde-tramo)<!-- etapa 6 -->). Este capítulo responde cómo se sabe, después de cada cambio y sin abrir el panel, que esas promesas se siguen cumpliendo, y cuánto del sistema hay que levantar para saberlo. El Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) lo pide así: «Unitarias de las reglas y de integración contra PostgreSQL con PostGIS real, con la cuenta de cada vía, porque parte de las reglas viven en la base»<!-- etapa 6: PC:L237 -->. Aquí no se escribe ninguna prueba nueva: se aprende a decidir cuál corresponde. Cómo se escribe cada clase de prueba es de los capítulos que siguen, de [U-N5.2](#u-n5-2) a [U-N5.5](#u-n5-5).

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->) que ya armó las capas de la guía 1 y ahora tiene que demostrar que lo construido cumple. Al perfil B el Plan lo nombra «referente de pruebas» en la tarea 8<!-- etapa 6: PC:L326 -->. Sirve en dos escenarios del marco: E1, el alta del tramo con su superficie, y E2, el alta de un bacheo sobre ese tramo ([Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->). Vale igual con los dos métodos del contexto C1, el tradicional y SDD ([Marco de referencia, §3](#mr-contextos)<!-- etapa 6 -->).

**Palabras del marco que se usan aquí.** Los otros contextos son C2, el cliente (web, o la app de campo que captura sin conexión, hecha con .NET MAUI, el marco de Microsoft para apps de teléfono); C3, el alcance; C4, la superficie del tramo, y C5, el estado de carga del dato. En C3, *el compromiso* son los incrementos I2 a I5, lo que la práctica se compromete a entregar, y *los Bloques 1 y 2* son I6 e I7: la edición desde QGIS y el tramo incompleto ([Marco de referencia, §3 y §5](#mr-incrementos)<!-- etapa 6 -->). «La cuenta de cada vía», en la cita del Plan, es la cuenta de la base con que escribe cada entrada: la API, con la cuenta de la aplicación, y QGIS, con la del técnico.

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**Qué deja.** Reescribir una afirmación del caso como la pregunta de una prueba y elegir su nivel, con el sistema más chico que pueda responderla. Se comprueba con el ejercicio de cierre de [T-N5.1.4](#t-n5-1-4): clasificar cinco afirmaciones del caso por nivel y por capa, y decir qué ve cada nivel que el otro no. Es la base del punto 2 de la [definición de terminado](#t-n5-6-3) del Plan, «regla en la capa de aplicación con pruebas unitarias», que se ejercita en [U-N5.2](#u-n5-2)<!-- etapa 6: PA:L239 -->.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2)<!-- etapa 6 --> (guía 1, «Regla de dependencia y Clean»): las capas y hacia dónde apuntan sus referencias.
- Sólo para [T-N5.1.1](#t-n5-1-1): [U-N1.4](#u-n1-4)<!-- etapa 6 --> (guía 1, «Domain: lo que es verdad del tramo»), qué es una regla del dominio.
- Sólo para [T-N5.1.4](#t-n5-1-4): [U-N1.3](#u-n1-3)<!-- etapa 6 --> (guía 1, «Inversión e inyección»), [U-N1.5](#u-n1-5)<!-- etapa 6 --> (guía 1, «Application: caso de uso y prueba», donde se presenta EJ-N1.13) y [T-N1.9.2](#t-n1-9-2)<!-- etapa 6 --> (guía 1, «Las cuatro problemáticas», donde se mide EJ-N1.17).
- Las historias del alta del tramo (HC-2) y del bacheo (HC-5) se dan hechas en el [Caso de estudio, §3](#cde-historias)<!-- etapa 6 -->; se aprende a escribirlas en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Temas.** [T-N5.1.1 La pregunta de la prueba](#t-n5-1-1) · [T-N5.1.2 Los tres niveles](#t-n5-1-2) · [T-N5.1.3 Pirámide y trofeo](#t-n5-1-3) · [T-N5.1.4 La prueba depende de la capa](#t-n5-1-4)

<a id="t-n5-1-1"></a>
### T-N5.1.1 La pregunta de la prueba

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (AC, guía 1: ver [T-N1.5.1](#t-n1-5-1)<!-- etapa 6 -->) · EJ-N5.1 (E; se presenta en [T-N5.2.1](#t-n5-2-1)) · EJ-N5.7 (AC, con `SALIDA.md`; se presenta en [T-N5.2.1](#t-n5-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A convertir una promesa del caso en la pregunta de una prueba automatizada: una sola pregunta, que una máquina contesta con sí o no cada vez que alguien cambia el código.

**Qué se necesita.** Haber leído las historias del alta del tramo (HC-2) en el caso de estudio, y saber qué es una regla del dominio ([U-N1.4](#u-n1-4)<!-- etapa 6 -->).

Cada cambio en el código puede romper algo que ya andaba. Microsoft llama a esas fallas *regression defects*, «errors that are introduced when a change is made to the application», y recuerda que comprobarlas a mano, abriendo la aplicación, es un proceso que «must be repeated for every change that you make in the system» (Microsoft Learn, *Best practices for writing unit tests*). Una prueba automatizada hace esa comprobación sin una persona mirando. Pero sólo sirve si, cuando se pone en rojo, dice qué promesa se rompió, y para eso tiene que responder una sola pregunta. La pregunta escrita es el artefacto de esta sección, y es lo que necesita la siguiente para decidir cuánto del sistema hay que levantar ([T-N5.1.2](#t-n5-1-2)).

#### 2. Definición

Cuatro términos de apoyo. Una **prueba** es un método marcado con `[Test]` (en NUnit, el marco de pruebas que usan los ejemplos de la guía); «caso de prueba» queda para el caso con id `TC-`, que se presenta en [T-N5.6.1](#t-n5-6-1). Una **aserción** es la línea que compara lo que pasó con lo esperado (`Assert.That(…)`). Una prueba está **en verde** cuando todas sus aserciones se cumplen y **en rojo** cuando alguna falla; la **suite** es el conjunto de pruebas que se corre junto.

**¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?**

**Respuesta: con una prueba automatizada, un programa que ejercita otro programa y decide solo si el resultado es el esperado.**

Resuelve no tener que repetir a mano, después de cada cambio, lo que ya se comprobó una vez. Microsoft lo pide como una propiedad de toda buena prueba unitaria, *self-checking*: «The test should automatically detect if it passed or failed without any human interaction» (*Best practices for writing unit tests*). **Qué no es:** una demostración. Si para saber si salió bien hace falta alguien mirando la pantalla o leyendo lo que el programa imprimió, no es una prueba automatizada: «Lo que necesita a una persona mirando no es una prueba automatizada; es una demostración» (`PAN` §1, L54-L57; `PAN` es el *Panorama de pruebas automatizadas* de Lab-Documentos, una guía pública que se cita en todo el capítulo). Tampoco es la sesión de usabilidad de [U-N5.7](#u-n5-7), que sí necesita una persona, porque su pregunta es otra: si alguien puede usar la pantalla sin ayuda.

**¿Qué tiene que decir una prueba cuando se pone en rojo, para que nadie tenga que investigar qué se rompió?**

**Respuesta: una sola cosa, la promesa que dejó de cumplirse; por eso cada prueba responde una sola pregunta.**

Es el primer criterio de diseño de `PAN`: la pregunta que responde una prueba es «una sola» (`PAN` §7.1, L728). La pregunta se escribe de modo que se conteste con sí o no, y el nombre de la prueba la repite. `PAN` da tres formas de preguntar, que acá se pasan al tramo:

| | Pregunta | Qué pasa |
| --- | --- | --- |
| ✅ | «¿El alta con un código que ya existe se rechaza y no guarda nada?» | Una promesa; si falla, se sabe cuál |
| ⚠️ | «¿Funciona el alta?» | «cierto, pero abarca» varias cosas a la vez: hay que partirla (`PAN` §7.1, L734) |
| ❌ | «¿Está bien la aplicación?» | «no es una pregunta que una prueba pueda responder» (`PAN` §7.1, L735) |

**Qué no es:** la cantidad de aserciones. Una pregunta puede pedir varias: la del código repetido mira el error, que no se guardó el segundo tramo y que no se confirmó nada, y las tres juntas son una sola promesa, «se rechaza y no guarda nada». Lo que no tiene que haber es más de una acción bajo prueba; Microsoft lo dice de las unitarias: «try to include only one Act task per test» (*Act* es la acción, el paso que ejecuta lo que se prueba) (*Best practices for writing unit tests*, «Avoid multiple Act tasks»). Tampoco es el criterio de la historia: un criterio «dado, cuando, entonces» de HC-2 puede dar más de una pregunta, y una pregunta puede necesitar más de un caso (el destino igual al origen y el destino menor, en el mismo criterio).

```mermaid
flowchart LR
  C["Criterio de HC-2<br/>dado, cuando, entonces"] --> P["Una pregunta<br/>que se contesta sí o no"]
  P --> T["Una prueba<br/>con ese nombre"]
  T -->|verde| V["La promesa se cumple"]
  T -->|rojo| R["Se sabe cuál se rompió"]
  P -.->|siguiente pregunta| N["¿Cuánto de lo real tiene que participar?<br/>T-N5.1.2"]
```

Una prueba que responde bien su pregunta todavía tiene que demostrar que puede ponerse en rojo: «Una prueba que nunca se vio en rojo no demostró nada» (`PAN` §7.6, L924). Cómo se la hace fallar a propósito se enseña en [U-N5.2](#u-n5-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Cada criterio del alta del tramo (HC-2) se vuelve una o más preguntas: el formato del código, la ruta que no existe, el código repetido, las progresivas, la superficie fuera del catálogo | C4: la superficie es un dato del alta, y su pregunta es una más («¿una superficie que no está en el catálogo se rechaza sin guardar nada?») |
| E2 | Los criterios del bacheo (HC-5) dan las suyas: la progresiva fuera del tramo, el área de cero o negativa, el tramo que no existe | C5: un tramo incompleto (sin código) es un dato válido que sólo llega desde QGIS; su pregunta es de EJ-N5.7 |
| E3 | La pregunta con la cuenta del técnico de QGIS se escribe con la base real, en [U-N5.4](#u-n5-4) | C3: es de los Bloques 1 y 2, no del compromiso |
| E4 | La pregunta no cambia en otra computadora; cambia dónde corre: HC-9 pide que, con el sistema recién levantado, «cada escritura» se pruebe contra la base real ([Caso de estudio, HC-9](#cde-historias)<!-- etapa 6 -->) | — |
| E5 | Fuera del compromiso: las preguntas de la app de campo las escribe la guía 7, en [U-N13.7](#u-n13-7)<!-- etapa 6 --> | C2: cliente MAUI sin conexión |
| E6 | No aplica: la revisión en oficina no tiene una historia en el caso | — |
| E7 | El criterio «dado, cuando, entonces» se escribe en E7 (guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->); este tema lo consume | — |

En C1 hay una diferencia de origen, no de forma. Con el método tradicional, la pregunta sale del criterio de la historia; con SDD, del criterio de la especificación, que la guía 5 traza a pruebas en su matriz ([U-N8.4](#u-n8-4)<!-- etapa 6 -->). En los dos casos, el criterio se reescribe como pregunta antes de escribir la prueba.

#### 4. Ejemplos concretos

**EJ-N1.13 (AC, guía 1).** Demuestra que, con una pregunta por prueba, el rojo nombra la regla rota y deja en verde a las demás. Precondiciones: el repositorio de guías clonado y Docker; adentro del contenedor, el SDK de .NET 10.0.403 que fija `global.json`, con NUnit 4.3.2, Microsoft.NET.Test.Sdk 17.14.0 y NUnit3TestAdapter 5.0.0, las versiones de `Directory.Packages.props`. Resultado esperado: con el handler del alta sin la regla del código repetido, una sola prueba en rojo, la que lleva esa pregunta en su nombre. Dónde: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md`, paso 3, corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`<!-- etapa 6: sumar la revisión publicada del repositorio de guías (fase 1165) -->. Los datos (el código `RN99990040`, la ruta `RN9999` y sus progresivas) son los del conjunto de ejemplo del caso: ILUSTRATIVO.

La prueba que se va a poner en rojo es ésta (`tests/EJ-N1.13.Tramos.Application.Tests/AltaDeTramoHandlerTests.cs`). El nombre es la pregunta; la primera alta prepara el dato, la segunda es la acción bajo prueba, y las tres aserciones del final comprueban la misma promesa:

```csharp
[Test]
public async Task El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada()
{
    await _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.Pavimentada, 20m, 31.5m));

    var error = Assert.ThrowsAsync<DomainException>(
        () => _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.NoPavimentada, 31.5m, 40m)));

    Assert.That(error!.Message, Does.Contain("Ya existe"));
    Assert.That(_repository.Guardados, Has.Count.EqualTo(1));
    Assert.That(_unidadDeTrabajo.Confirmaciones, Is.EqualTo(1));
}
```

Para reproducirlo, desde la raíz del repositorio de guías se abre el contenedor del SDK, y las órdenes siguientes se escriben adentro:

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# se guarda el handler, se le borran las cuatro líneas de la regla y se corren las pruebas de Application
cp src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs /tmp/AltaDeTramoHandler.cs
sed -i '/Regla del alta: dos tramos no comparten código/,+3d' src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs
dotnet test tests/EJ-N1.13.Tramos.Application.Tests/EJ-N1.13.Tramos.Application.Tests.csproj

# se repone el handler y se corre la solución entera (paso 4)
cp /tmp/AltaDeTramoHandler.cs src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs
dotnet test EJ-N1.13-Alta-De-Tramo.slnx
```

El tramo de la salida que importa (paso 3; la traza completa, en `SALIDA.md`):

```text
  Failed El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada [73 ms]
  Error Message:
     Assert.That(caughtException, expression)
  Expected: <Tramos.Domain.DomainException>
  But was:  null
...
Failed!  - Failed:     1, Passed:     7, Skipped:     0, Total:     8, Duration: 94 ms - Tramos.Application.Tests.dll (net10.0)
```

Se lee así. La línea `Failed` trae el nombre de la prueba, y el nombre es la pregunta: no hace falta abrir el código para saber qué promesa se rompió. `Expected` y `But was` dicen la diferencia: se esperaba que la segunda alta lanzara `DomainException` y no lanzó nada (`null`). Las otras siete siguen en verde, porque cada una pregunta por otra regla. De las ocho, siete son las pruebas del alta y la octava comprueba las referencias del proyecto ([T-N5.1.3](#t-n5-1-3) las cuenta).

Con el handler repuesto, el paso 4 compila la solución entera y vuelve todo a verde, 32 pruebas en cuatro proyectos (de `SALIDA.md`, paso 4, sólo las líneas del resultado):

```text
Passed!  - Failed:     0, Passed:     1, Skipped:     0, Total:     1, Duration: 5 ms - Tramos.Infrastructure.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    21, Skipped:     0, Total:    21, Duration: 23 ms - Tramos.Domain.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:     8, Skipped:     0, Total:     8, Duration: 19 ms - Tramos.Application.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:     2, Skipped:     0, Total:     2, Duration: 294 ms - Tramos.WebAPI.Tests.dll (net10.0)
```

**EJ-N5.1 (E).** Las reglas de una localidad en el laboratorio público Lab-E2E.WebBlazor, `tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs`, revisión `59399ba`. Se anuncia aquí por sus preguntas, sin el código: cada `[TestCase]` es una pregunta de sí o no, como «¿`NombreValido("Ab")` da falso?» o «¿`CodigoPostalValido("34O0")` da falso?» (con una letra O donde va un cero). Sus casos se comentan en [T-N5.2.1](#t-n5-2-1).

**EJ-N5.7 (AC, con `SALIDA.md`).** La prueba unitaria de la regla del tramo incompleto: un tramo sin código «está **incompleto**» y «sólo puede llegar desde QGIS» ([Caso de estudio, §4.3](#cde-tramo)<!-- etapa 6 -->). Se presenta, y se la ve en rojo, en [T-N5.2.1](#t-n5-2-1).

#### 5. Preguntas guía

- Tomá el criterio de HC-2 «Dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza». ¿Qué pregunta de prueba escribís, y cuántos casos necesita para que la respuesta no dependa de un solo valor?
  *Pista:* parte 2, el segundo bloque («Tampoco es el criterio de la historia»), y la columna «Válido / inválido» del diccionario del tramo.
- Un compañero escribió una prueba llamada `AltaFunciona` que da de alta un tramo, pide la lista, cambia la superficie y mira el panel. Se pone en rojo. ¿Qué sabés y qué no sabés? ¿En qué preguntas la partís?
  *Pista:* parte 2, la tabla de ✅, ⚠️ y ❌, y la parte 6.
- En el paso 3 de EJ-N1.13, ¿qué te diría la salida si en lugar de `Failed: 1, Passed: 7` hubiera dicho `Failed: 8`?
  *Pista:* parte 4, el párrafo «Se lee así»; pensá qué tienen en común ocho pruebas que fallan juntas.
- ¿Qué diferencia hay entre una prueba que imprime el tramo guardado y una que compara el tramo guardado con lo esperado?
  *Pista:* parte 2, el primer bloque, y su «Qué no es».
- ¿Cuándo no aplica? Cuando la pregunta sólo la puede contestar una persona: si se entiende la pantalla, si alguien puede cargar un tramo sin ayuda (la usabilidad, [U-N5.7](#u-n5-7)). Y, como criterio de esta guía, cuando lo que se comprueba es un guion de una sola vez que se borra después: automatizarlo cuesta más que mirarlo.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Test1`, `AltaFunciona` | `El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada`: el nombre es la pregunta |
| Una prueba que imprime el resultado para que alguien lo lea | Una aserción que compara con lo esperado y decide sola |
| «¿Funciona el alta?», con el alta, la consulta y la modificación en el mismo método | Una prueba por promesa; el criterio de HC-2 partido en sus preguntas |
| Una pregunta que no se contesta con sí o no («¿anda bien el código?») | «¿Una progresiva de destino igual a la de origen se rechaza?» |

**Antipatrones.** La prueba que hay que mirar: corre sola, pero alguien tiene que leer lo que imprime para saber si salió bien. La prueba-historia, que recorre un criterio entero con varias acciones y, cuando falla, obliga a depurar para saber cuál. Las pruebas que dependen unas de otras: una prueba no tiene que necesitar el resultado ni los restos de otra (`PAN` §1, «Aislamiento»); cómo se aísla la base es de [U-N5.4](#u-n5-4).

**Puntos clave.**
- Una prueba automatizada decide sola si pasó; si hace falta una persona mirando, es una demostración.
- Cada prueba responde una sola pregunta, que se contesta con sí o no, y su nombre la repite.
- Una pregunta puede llevar varias aserciones si todas comprueban la misma promesa; lo que no lleva es más de una acción bajo prueba.
- El rojo tiene que decir qué se rompió sin abrir el código.

#### 7. Anexo

El artefacto de esta sección es la pregunta escrita. Se anota en una tabla de tres columnas, que después alimenta el campo «título» de `Plantilla-Caso-De-Prueba.md`; esa plantilla se comenta entera en [T-N5.6.1](#t-n5-6-1).

| Campo | Pregunta que lo completa |
| --- | --- |
| Criterio | ¿Qué criterio de la historia (o de la especificación, con SDD) estoy cubriendo, con su id? |
| Pregunta | ¿Qué promesa, una sola, se contesta con sí o no? |
| Nombre de la prueba | ¿El nombre dice la pregunta, de modo que la línea `Failed` alcance para saber qué se rompió? |

Ejemplo, con el criterio del código repetido de HC-2: criterio «Dado que `RN99990040` ya existe, cuando intento darlo de alta otra vez, entonces el sistema lo rechaza […]»; pregunta «¿El alta con un código que ya existe se rechaza y no guarda nada?»; nombre `El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada`.

**Lista de verificación.**
- [ ] Cada criterio de la historia tiene al menos una pregunta.
- [ ] Cada pregunta se contesta con sí o no, sin que una persona mire.
- [ ] Cada prueba tiene una sola acción bajo prueba, y su nombre dice la pregunta.
- [ ] Si la prueba se pone en rojo, la línea `Failed` alcanza para saber qué promesa se rompió.

**Fuentes.** Microsoft Learn, [*Best practices for writing unit tests*](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices), apartados «Benefits of unit testing», «Characteristics of good unit tests» y «Avoid multiple Act tasks», consultado el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09), revisión `82b2fe1`: [`Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`](https://github.com/hdcm-dev/Lab-Documentos/blob/82b2fe1/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md) (`PAN`), §1 (L54-L57), §7.1 (L728-L735) y §7.6 (L924). [Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor) (repositorio público), revisión `59399ba`: `tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs`. Repositorio de guías: `01-Marco-De-Referencia/Caso-De-Estudio.md` (§3.2 y §4.3); `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md`, pasos 3 y 4, corrida del 2026-12-09, SDK 10.0.403.

<a id="t-n5-1-2"></a>
### T-N5.1.2 Los tres niveles

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)) · EJ-N5.1 (ver [T-N5.1.1](#t-n5-1-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir cuánto del sistema tiene que participar para responder la pregunta de una prueba: sólo el código de una regla, varias piezas juntas, o la aplicación entera usada desde afuera.

**Qué se necesita.** Una pregunta escrita como en [T-N5.1.1](#t-n5-1-1).

Con la pregunta escrita queda decidir qué se pone en marcha para contestarla. La industria usa tres niveles, unitaria, integración y de punta a punta (E2E, de *end to end*), y cada uno es una respuesta distinta a la misma pregunta: cuánto de lo real participa. Ninguno es «mejor» que otro: cada nivel ve algo que los otros no ven, y deja de ver algo. Esta sección los define con las palabras de Microsoft y de `PAN`, y los ubica en las pruebas que ya existen en la guía 1. Lo que deja, el nivel elegido para cada pregunta, es lo que [T-N5.1.4](#t-n5-1-4) convierte en una regla por capa.

#### 2. Definición

Dos términos de apoyo. El **sistema bajo prueba** (en inglés *system under test*, SUT) es «Lo que la prueba ejercita, delimitado»: un método, una clase con sus colaboradores, un proceso entero (`PAN` §1, L59). La **infraestructura** es lo que está fuera del código propio y se toca por un protocolo; Microsoft la enumera: «interacting with databases, file systems, and network resources» (Microsoft Learn, *Testing in .NET*).

**¿Cuánto de lo real tiene que participar para responderla?**

**Respuesta: lo que fija el nivel de la prueba, y hay tres: unitaria, integración y de punta a punta (E2E), «las tres respuestas posibles a "¿cuánto de lo real participa?"» (`PAN` §3.1, L466).**

Resuelve elegir qué levantar antes de escribir la prueba. Microsoft define los dos primeros. La unitaria «is a test that exercises individual software components or methods», y «They don't test infrastructure concerns». La de integración «exercises two or more software components' ability to function together», y «Often, integration tests do include infrastructure concerns» (*Testing in .NET*). La E2E es la integración llevada al borde: todo real, incluida la interfaz (`PAN` §1, «Nivel de prueba»). **Qué no es:** una escalera de calidad, donde la E2E valdría más que la unitaria. «La tabla no es una escalera de calidad. Cada fila ve algo que las otras no ven, y cada fila deja de ver algo» (`PAN` §3.1, L474):

| Nivel | Qué se levanta | Qué ve que los otros no | Qué deja de ver |
| --- | --- | --- | --- |
| Unitaria | Un método o una clase; nada de infraestructura | Cuál regla, exactamente, falló | Si las piezas encajan; si la base acepta lo que el dominio aceptó |
| Integración | Dos o más piezas juntas; a veces la base o la API dentro del proceso | Un mapeo, una configuración, una restricción de la base | Qué regla produjo el error, si hay varias detrás |
| E2E | La aplicación entera, usada desde afuera como la usa una persona | Que la promesa hecha a la persona se cumple en la pantalla | Cuál de las reglas de abajo la rompió |

La tabla toma las columnas de `PAN` §3.1 y las aplica al tramo. Las dos últimas columnas son la razón de tener más de un nivel: una unitaria de la regla del formato no sabe si el formulario muestra el error, y una E2E que ve el error no sabe qué regla lo produjo (`PAN` §3.1, L475-L476, con las reglas de su laboratorio).

**¿Qué separa a dos pruebas que usan las dos la base real, si sólo una es de punta a punta?**

**Respuesta: desde dónde se entra: la integración entra por el código; la E2E entra por donde entra la persona (`PAN` §3.3, L514).**

Resuelve no confundir los dos niveles de arriba. Una prueba que levanta la API dentro de su propio proceso y le habla por memoria, sin red, ejercita controladores, servicios y base, y sigue siendo de integración: nadie la usa como la usaría un cliente por la red. Una E2E arranca la aplicación como proceso aparte y entra con un navegador por su dirección, el mismo camino que en producción (`PAN` §3.3). **Qué no es:** «usar la base real». `PAN` marca como error llamar E2E a una prueba en proceso porque usa la base: «la base es real, el camino de entrada no» (`PAN` §3.3, L529). En la guía, la integración en proceso es [U-N5.3](#u-n5-3); la integración contra la base, [U-N5.4](#u-n5-4); la E2E, [U-N5.5](#u-n5-5).

```mermaid
flowchart LR
  E["Prueba E2E"] -->|"entra por donde entra la persona"| N["Navegador y panel"]
  N --> A["API"]
  I["Prueba de integración"] -->|"entra por el código, sin red"| A
  A --> S["Caso de uso"]
  S --> R["Regla del dominio"]
  S --> B[("Base")]
  U["Prueba unitaria"] -->|"sin infraestructura"| R
```

Cuanto más a la izquierda entra la prueba, más piezas reales participan; la unitaria entra directo a la regla.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El formato del código y las progresivas se responden en unitaria; el 201 o el 400 de la API, en integración en proceso; la clave única del código, en integración contra la base; que el panel muestre el error, en E2E | C4: la superficie fuera del catálogo tiene tres respuestas, en tres niveles: el contrato de la API, el dominio y la base (diccionario, «Dónde se valida») |
| E2 | La progresiva del bacheo dentro del tramo y el área positiva son reglas del dominio: unitaria. Que el tramo exista lo garantiza la base (clave foránea): integración | C5: un tramo incompleto es un dato que el dominio admite; su pregunta es unitaria (EJ-N5.7) |
| E3 | Con la cuenta del técnico se escribe en la base desde QGIS, sin pasar por la API: sólo la integración contra la base lo ve ([U-N5.4](#u-n5-4)) | C3: Bloques 1 y 2 |
| E4 | En otra computadora corren los tres niveles; la integración contra la base es la que necesita los contenedores levantados (HC-9) | — |
| E5 | Fuera del compromiso: en la app de campo el nivel E2E cambia de herramienta, porque no hay navegador ([T-N5.5.3](#t-n5-5-3)) | C2: cliente MAUI |
| E6, E7 | No aplica: E6 no tiene historia en el caso, y E7 produce el criterio, no la prueba | — |

En C1 no hay diferencia: con B o con C, los niveles y lo que cada uno levanta son los mismos.

#### 4. Ejemplos concretos

**EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)).** Lo que se usa aquí son sus cuatro proyectos de prueba, que separan las pruebas por capa y, con eso, por nivel. Resultado: los pasos 1 y 2 de su `SALIDA.md`, el build y `dotnet test` sobre la solución entera, con las mismas versiones y el mismo contenedor de [T-N5.1.1](#t-n5-1-1) (el build compila los cuatro proyectos de prueba; sin él, `--no-build` no encuentra los que no se compilaron antes):

```bash
dotnet build EJ-N1.13-Alta-De-Tramo.slnx
dotnet test EJ-N1.13-Alta-De-Tramo.slnx --no-build
```

```text
Passed!  - Failed:     0, Passed:     8, Skipped:     0, Total:     8, Duration: 60 ms - Tramos.Application.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:    21, Skipped:     0, Total:    21, Duration: 14 ms - Tramos.Domain.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:     1, Skipped:     0, Total:     1, Duration: 3 ms - Tramos.Infrastructure.Tests.dll (net10.0)
Passed!  - Failed:     0, Passed:     2, Skipped:     0, Total:     2, Duration: 328 ms - Tramos.WebAPI.Tests.dll (net10.0)
```

Leídas por nivel:
- **`Tramos.Domain.Tests`, unitarias puras.** Llaman a `Tramo.Crear` y a `CodigoDeTramo.Crear` con una entrada y miran la salida. No hay base, ni red, ni otro objeto en lugar de nada.
- **`Tramos.Application.Tests`, unitarias con dobles.** El handler del alta necesita tres colaboradores (el repositorio, la consulta de rutas y la unidad de trabajo), y la prueba le da versiones en memoria escritas para la prueba, como `FakeConsultaDeRutas`. Siguen siendo unitarias, porque no tocan infraestructura. Qué es un doble y de qué clase es cada uno se enseña en [T-N5.2.2](#t-n5-2-2).
- **`Tramos.WebAPI.Tests`, una de integración en proceso.** `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI` levanta la API dentro de la prueba con `WebApplicationFactory` y le pide `/capas` sin red. La otra prueba del proyecto lee las referencias de un ensamblado; las pruebas de referencias, una en cada proyecto, se cuentan aparte en [T-N5.1.3](#t-n5-1-3).

Las duraciones (14 ms el dominio, 328 ms el proyecto que levanta la API) son de una sola corrida y no se generalizan; lo que muestran es la dirección: levantar más cuesta más.

**EJ-N5.1 (ver [T-N5.1.1](#t-n5-1-1)).** Sus casos son unitarias puras: `LocalidadRules.NombreValido("Ab")` no necesita ni base ni pantalla. Sus casos se comentan en [T-N5.2.1](#t-n5-2-1).

**Dos afirmaciones del caso, clasificadas** (el ejercicio de cierre, en [T-N5.1.4](#t-n5-1-4), pide cinco más):

| Afirmación (fuente) | Pregunta de la prueba | Nivel | Qué ve que el otro no |
| --- | --- | --- | --- |
| «Dado un código que no respeta el formato, como `RX12` […] el sistema lo rechaza […]» (HC-2) | ¿`CodigoDeTramo.Crear("RX12")` se rechaza? | Unitaria | Que la regla del formato, y sólo ella, decide |
| El código «No se repite» y lo controla también la base, con una clave única (diccionario del tramo, §4.3) | ¿La base rechaza un segundo tramo con el mismo código, aunque se saltee el caso de uso? | Integración contra la base | Que la segunda defensa existe en el motor real; la unitaria del handler no lo puede ver |

#### 5. Preguntas guía

- ¿Qué ve esta prueba que otra más barata no ve? Respondelo para la prueba en proceso de `Tramos.WebAPI.Tests` frente a las de `Tramos.Domain.Tests`.
  *Pista:* parte 2, la tabla de los tres niveles, columnas «Qué ve» y «Qué deja de ver», y la lista de la parte 4.
- Un compañero dice: «Mi prueba usa la base real y la API completa, así que es E2E». ¿Qué le preguntás para saber si tiene razón?
  *Pista:* parte 2, el segundo bloque y su «Qué no es».
- La superficie que no está en el catálogo se rechaza en tres lugares (diccionario del tramo, «Dónde se valida»). ¿Qué nivel de prueba responde por cada uno?
  *Pista:* parte 3, la fila E1, y la tabla de los tres niveles.
- ¿Por qué las pruebas del handler siguen siendo unitarias si el handler usa un repositorio?
  *Pista:* parte 4, la segunda viñeta, y la definición de infraestructura al comienzo de la parte 2.
- ¿Cuándo no aplica? Cuando la pregunta no depende de cuánto participa: una prueba que lee las referencias de un ensamblado no ejercita ni reglas ni infraestructura, y su nivel no aporta nada a la decisión (es una prueba de arquitectura, de [T-N5.7.3](#t-n5-7-3)).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La E2E es la prueba de verdad; las unitarias son de práctica» | Cada nivel ve algo que los otros no; se elige por la pregunta |
| Llamar E2E a una prueba con `WebApplicationFactory` porque usa la base | Integración en proceso: se entra por el código, no por donde entra la persona |
| «Es unitaria porque prueba una sola clase», con la base levantada detrás | Si toca infraestructura, es de integración, aunque el método sea uno |
| Elegir el nivel por la herramienta que ya se sabe usar | Elegir el nivel por lo que la pregunta necesita ver |

**Antipatrones.** Subir todas las preguntas a la E2E «para estar seguros», y quedarse sin saber qué regla falló. Llamar «unitaria» a cualquier prueba escrita con NUnit: el marco es el mismo en los tres niveles. Discutir el nombre del nivel en lugar de lo que la prueba levanta.

**Puntos clave.**
- Hay tres niveles: unitaria, integración y E2E; son tres respuestas a cuánto de lo real participa.
- La unitaria no toca infraestructura; la de integración junta piezas y suele tocarla; la E2E entra por donde entra la persona.
- No es una escalera: cada nivel ve algo y deja de ver algo.
- Lo que separa integración de E2E es el camino de entrada, no la base.

#### 7. Anexo

El artefacto es el nivel elegido para cada pregunta. Completa el campo «nivel» de `Plantilla-Caso-De-Prueba.md`, que se comenta entera en [T-N5.6.1](#t-n5-6-1). Su pregunta, y las tres que ayudan a contestarla:

| Campo | Pregunta que lo completa |
| --- | --- |
| Nivel | ¿Cuánto de lo real tiene que participar para responder la pregunta? |
| — infraestructura | ¿La pregunta necesita la base, un archivo o la red? Si no, unitaria |
| — entrada | ¿Se entra por el código o por donde entra la persona? |
| — qué no ve | ¿Qué deja de ver este nivel, y qué otra prueba lo cubre? |

**Lista de verificación.**
- [ ] Cada pregunta tiene su nivel, elegido por lo que necesita ver.
- [ ] Ninguna prueba que toca la base está anotada como unitaria.
- [ ] Ninguna prueba en proceso está anotada como E2E.
- [ ] Para cada nivel elegido está dicho qué deja de ver.

**Fuentes.** Microsoft Learn, [*Testing in .NET*](https://learn.microsoft.com/en-us/dotnet/core/testing/), apartados «Unit tests» e «Integration tests», consultado el 2026-12-09. `PAN` (ver [T-N5.1.1](#t-n5-1-1)), §1 (L59 y «Nivel de prueba»), §3.1 (L466, L474-L476) y §3.3 (L514, L529). Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md`, pasos 1 y 2, y `tests/`; `01-Marco-De-Referencia/Caso-De-Estudio.md` (§3.2 y §4.3).

<a id="t-n5-1-3"></a>
### T-N5.1.3 Pirámide y trofeo

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué dicen los dos dibujos más citados sobre cuántas pruebas de cada nivel conviene tener, en qué coinciden y por qué ninguno es una cuota.

**Qué se necesita.** Los tres niveles de [T-N5.1.2](#t-n5-1-2).

Elegido el nivel de cada pregunta, queda la suma: cuántas pruebas de cada nivel tiene el proyecto. Dos figuras discuten esa proporción. La pirámide pone muchas unitarias abajo y pocas de interfaz arriba; el trofeo engorda la integración y agrega abajo el análisis estático. Las dos coinciden en lo que importa: la prueba de interfaz es la más cara y no puede ser la única. Esta sección las presenta con sus fuentes y muestra la forma que ya tienen las pruebas de EJ-N1.13.

#### 2. Definición

**Pregunta: la de [T-N5.1.1](#t-n5-1-1) y la de [T-N5.1.2](#t-n5-1-2).** Este tema no tiene pregunta propia: mira la suma de las respuestas a «¿qué pregunta responde esta prueba?» y «¿cuánto de lo real tiene que participar?».

**¿Cuántas pruebas de cada nivel conviene tener, si la de interfaz es la más cara de escribir y de correr?**

**Respuesta: muchas unitarias en la base, menos de servicio en el medio y pocas de interfaz arriba, porque las de interfaz son las más caras.**

La figura es de Mike Cohn: «Most people know about the the Test Pyramid due to Mike Cohn, when he described it in his 2009 book Succeeding with Agile» (Fowler, *TestPyramid*, 2012; la palabra repetida está en el original). El argumento es el costo de la cúspide: «tests that run end-to-end through the UI are: brittle, expensive to write, and time consuming to run» (Fowler, *TestPyramid*). *Brittle* quiere decir que se rompen por cambios que no tienen que ver con lo que prueban. **Qué no es:** una cantidad fija por nivel ni una orden de no escribir pruebas de interfaz; dice dónde conviene que esté el grueso.

**¿Y si lo que se busca es la confianza de que el sistema anda como lo usa la gente?**

**Respuesta: el grueso en integración, con unitarias debajo, pocas E2E arriba y, en la base, el análisis estático.**

La figura es de Kent C. Dodds, que nombra sus cuatro capas *Static*, *Unit*, *Integration* y *End to End* (Dodds, *The Testing Trophy and Testing Classifications*, 2021). El análisis estático es lo que se comprueba sin correr el programa: en C#, el compilador, que ya rechaza en la guía 1 una referencia que falta con el error `CS0234` ([T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->). El argumento del trofeo es la confianza: «The more your tests resemble the way your software is used, the more confidence they can give you» (Dodds). **Qué no es:** un permiso para saltear las unitarias; el trofeo las conserva y mueve el peso hacia la integración.

**¿Qué dicen igual las dos figuras, aunque repartan distinto?**

**Respuesta: en que la prueba de interfaz es la más cara y no puede ser la única (`PAN` §3.2, L480).**

`PAN` lo muestra con tres suites posibles: ✅ «Una suite donde cada regla tiene su unitaria, cada caso de uso su prueba con base real, y cada promesa de superficie una E2E»; ⚠️ «Solo E2E: verde hasta que una regla cambia y hay que rastrear cuál […] falló y por qué»; ❌ «Solo unitarias con todo simulado: cada pieza funciona y el producto no» (`PAN` §3.2, L504-L506). **Qué no es:** una regla de proporción. En el laboratorio de `PAN`, «la distribución no se eligió por la figura sino por lo que había que verificar en cada capa» (`PAN` §3.2, L509-L510): primero la pregunta y su nivel, después la suma. Es el criterio que sigue esta guía.

```mermaid
flowchart LR
  subgraph P["Pirámide (Cohn, resumida por Fowler)"]
    direction TB
    P3["Interfaz: pocas"] --- P2["Servicio"] --- P1["Unitarias: muchas"]
  end
  subgraph T["Trofeo (Dodds)"]
    direction TB
    T4["E2E: pocas"] --- T3["Integración: el grueso"] --- T2["Unitarias"] --- T1["Estático: compilador"]
  end
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las reglas del tramo son muchas y baratas de probar abajo; la promesa de la pantalla del alta, una sola arriba | C3: en el compromiso, la E2E es opcional ([U-N5.5](#u-n5-5)); la suma cambia sin que cambie ninguna pregunta |
| E2 | El bacheo suma reglas del dominio (unitarias) y una clave foránea (integración); no suma pantallas nuevas que probar | — |
| E3, E5 | Fuera del compromiso: QGIS (E3) agrega integración contra la base; la app de campo (E5), pruebas de pantalla con otra herramienta | C2 y C3 |
| E4 | La suma decide cuánto tarda correr todo en otra computadora: lo que está arriba es lo más lento | — |
| E6, E7 | No aplica: no producen pruebas propias | — |

En C1 no hay diferencia: la forma de la suite sale de las preguntas, y las preguntas son las mismas con B y con C.

#### 4. Ejemplos concretos

**EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)).** Demuestra qué forma tienen las pruebas de la cadena en el punto en que la guía 1 deja el alta. Precondiciones: la salida del paso 2 ya leída en [T-N5.1.2](#t-n5-1-2). Las 32 pruebas, contadas por nivel con los nombres de `tests/`:

| Nivel | Pruebas | Dónde |
| --- | --- | --- |
| Unitarias puras de las reglas | 20 | `Tramos.Domain.Tests`: `TramoTests` y `CodigoDeTramoTests` |
| Unitarias con dobles | 7 | `Tramos.Application.Tests`: `AltaDeTramoHandlerTests` |
| Integración en proceso | 1 | `Tramos.WebAPI.Tests`: `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI` |
| Integración contra la base | 0 | Llega con [U-N5.4](#u-n5-4) |
| E2E | 0 | Llega con [U-N5.5](#u-n5-5) |
| Pruebas de referencias entre capas | 4 | Una en cada proyecto de prueba; no ejercitan reglas: son pruebas de arquitectura ([T-N5.7.3](#t-n5-7-3)) |

La forma es una base ancha sin cúspide, y es lo esperable en este punto de la cadena: la prueba contra la base y la de pantalla todavía no se escribieron. La tabla no dice que la proporción sea buena ni mala; dice qué preguntas faltan responder.

#### 5. Preguntas guía

- Si mañana las 20 unitarias de las reglas se reemplazaran por E2E que cargan cada valor inválido en el formulario, ¿qué perderías cuando una falle?
  *Pista:* parte 2, el ⚠️ del bloque «En qué coinciden», y la tabla de [T-N5.1.2](#t-n5-1-2), columna «Qué deja de ver».
- ¿Por qué la tabla de la parte 4 no prueba que EJ-N1.13 tenga «la proporción correcta»?
  *Pista:* parte 2, el «Qué no es» del bloque «En qué coinciden».
- ¿Qué figura describe mejor una suite con 20 unitarias, 7 con dobles y una sola prueba en proceso, y qué falta para que se parezca a la otra?
  *Pista:* parte 2, los dos primeros bloques, y la parte 4.
- ¿Cuándo no aplica? Cuando se usa la figura para decidir una prueba suelta: las figuras describen la suma, y una prueba se decide por su pregunta ([T-N5.1.4](#t-n5-1-4)).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Nos faltan E2E para que sea una pirámide» | «Falta responder la promesa de la pantalla del alta; va una E2E» |
| Una suite sólo de E2E | Cada regla con su unitaria, cada caso de uso con su prueba con base real, cada promesa de superficie con una E2E |
| Todo simulado, ninguna prueba con la base | Al menos una prueba contra el motor real por cada regla que vive en la base |

**Antipatrones.** Copiar la proporción de un dibujo como meta numérica. Leer la falta de E2E como un defecto cuando la E2E es opcional en el compromiso. La pirámide invertida, que Fowler llama *ice-cream cone* (cono de helado): casi todo por la interfaz, y probar así «is slow, increasing build times» (*TestPyramid*).

**Puntos clave.**
- Pirámide (Cohn, 2009): muchas unitarias, pocas de interfaz. Trofeo (Dodds, 2021): el grueso en integración, con el análisis estático abajo.
- Coinciden en que la de interfaz es la más cara y no puede ser la única.
- La forma de la suite sale de las preguntas; no es una cuota.

#### 7. Anexo

Este tema no tiene artefacto propio con plantilla: produce una cuenta. Se arma con una tabla como la de la parte 4.

| Campo | Pregunta que lo completa |
| --- | --- |
| Nivel | ¿Qué nivel le tocó a cada pregunta en [T-N5.1.2](#t-n5-1-2)? |
| Pruebas | ¿Cuántas hay, contadas por sus nombres en `tests/` o en la salida de `dotnet test`? |
| Lo que falta | ¿Qué pregunta de ese nivel todavía no tiene prueba, y en qué capítulo llega? |

**Lista de verificación.**
- [ ] La cuenta sale de los nombres de las pruebas o de la salida, no de memoria.
- [ ] Las pruebas que no ejercitan reglas (las de referencias) están aparte.
- [ ] Cada nivel en cero dice si es un hueco o algo que llega después.

**Fuentes.** Fowler, M., [*TestPyramid*](https://martinfowler.com/bliki/TestPyramid.html) (2012), consultado el 2026-12-09. Dodds, K. C., [*The Testing Trophy and Testing Classifications*](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications) (2021), consultado el 2026-12-09. `PAN` (ver [T-N5.1.1](#t-n5-1-1)), §3.2 (L480, L504-L510). Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/tests/` y `SALIDA.md`, paso 2.

<a id="t-n5-1-4"></a>
### T-N5.1.4 La prueba depende de la capa

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)) · EJ-N1.17 (AC, guía 1: ver [U-N1.9](#u-n1-9)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir la prueba de una regla por la capa donde vive la regla, sin levantar más de lo que la pregunta pide, y a reconocer cuándo la arquitectura no deja elegir.

**Qué se necesita.** Los niveles de [T-N5.1.2](#t-n5-1-2); las capas y la regla de dependencia ([U-N1.2](#u-n1-2)<!-- etapa 6 -->); el repositorio como puerto ([U-N1.5](#u-n1-5)<!-- etapa 6 -->) y la inyección de lo que el caso de uso necesita ([U-N1.3](#u-n1-3)<!-- etapa 6 -->); el esquema clásico y su segunda problemática, «comprobar la regla exige base» ([T-N1.9.2](#t-n1-9-2)<!-- etapa 6 -->).

La regla de dependencia de la guía 1 tiene una consecuencia que esta sección vuelve regla de trabajo: si el dominio no conoce nada de afuera, sus reglas se prueban sin nada de afuera. Cada capa admite una clase de prueba, y la pregunta de cada prueba se contesta en la capa más adentro donde vive lo que pregunta. No es una preferencia: con la misma regla escrita en el esquema clásico, la única prueba posible necesita la base. EJ-N1.13 y EJ-N1.17 lo miden con las mismas siete situaciones del alta. Lo que deja esta sección, la tabla que dice qué prueba lleva cada capa, la usan los capítulos de pruebas de las guías 3, 5 y 7, que la aplican sin repetirla.

#### 2. Definición

**¿Cuál es la capa más adentro donde puedo responder la pregunta de esta prueba?**

**Respuesta: la capa donde vive lo que la pregunta comprueba, y esa capa decide la prueba: dominio, unitaria pura sin dobles; aplicación, unitaria con dobles de sus puertos o integración; infraestructura, integración contra el motor real; superficie, E2E.**

Resuelve elegir la prueba sin levantar más de lo que su pregunta pide. La tabla de `PAN` lo dice capa por capa (`PAN` §4.2, L568-L577), y su criterio final lo resume: «Cada prueba responde una sola pregunta, con el sistema bajo prueba más chico que pueda responderla; la arquitectura decide qué tan chico puede ser» (`PAN` §11, L1030). La razón está en la regla de dependencia: «source code dependencies can only point inwards», y de ella sale que «The business rules can be tested without the UI, Database, Web Server, or any other external element» (Martin, *The Clean Architecture*, 2012). Aplicado al tramo:

| Capa | Qué vive ahí, en el caso | Prueba | Capítulo |
| --- | --- | --- | --- |
| Dominio | El formato del código, las progresivas, el tramo incompleto | Unitaria pura: entrada y salida, sin dobles | [U-N5.2](#u-n5-2) |
| Aplicación | La ruta que tiene que existir y el código que no se repite, preguntados por puertos | Unitaria con dobles de los puertos, o integración | [U-N5.2](#u-n5-2) |
| Superficie de la API | El contrato: 201, 400 y, con la identidad, 403 | Integración en proceso | [U-N5.3](#u-n5-3) |
| Infraestructura y base | La clave única, la clave foránea, la restricción de la superficie, la fecha y el autor con la cuenta de la aplicación | Integración contra PostgreSQL con PostGIS real | [U-N5.4](#u-n5-4) |
| Superficie de la pantalla | La promesa del panel a la persona | bUnit (el componente de la pantalla, sin navegador) o E2E | [U-N5.5](#u-n5-5) |

La columna «Qué vive ahí» sale de la columna «Dónde se valida» del diccionario del tramo ([Caso de estudio, §4.3](#cde-tramo)<!-- etapa 6 -->) y de la fecha y el autor de HC-8. **Qué no es:** una preferencia del equipo. Si la regla vive en otro lugar, la prueba posible cambia. En el esquema clásico de N capas, donde la lógica de negocio depende del acceso a datos concreto, «Hace falta un doble de la DAL, o una base de prueba» (`PAN` §4.3, L592; DAL es la capa de acceso a datos). Y si la regla vive en la vista, «Solo se alcanzan por la interfaz: E2E o refactor» (`PAN` §4.3, L594). La guía 1 nombra este problema en una línea ([T-N1.9.2](#t-n1-9-2)<!-- etapa 6 -->, P2); esta sección es dueña de la explicación.

**¿Por qué no subir siempre a la prueba que levanta todo, si ésa ve más?**

**Respuesta: porque cada dependencia real que se agrega compra realismo y paga velocidad y diagnóstico; se elige el sistema bajo prueba más chico que responda la pregunta (`PAN` §7.2, L739).**

Resuelve el costo. Subir a la API para preguntar por el formato del código pregunta lo mismo, más lento, y cuando falla deja varios sospechosos en lugar de uno (`PAN` §7.2). **Qué no es:** «siempre lo más barato». Una regla que vive en la base no se alcanza más abajo, y su pregunta sube hasta el motor real: por eso el Plan de Trabajo pide «integración contra PostgreSQL con PostGIS real […] porque parte de las reglas viven en la base»<!-- etapa 6: PC:L237 -->. Cuando una regla tiene dos defensas, como el código que no se repite (el caso de uso lo pregunta por un puerto y la base lo impide con una clave única), son dos preguntas y van dos pruebas, una en cada capa.

```mermaid
flowchart TD
  Q["La pregunta de la prueba"] --> D{"¿Dónde vive lo que pregunta?"}
  D -->|"en el dominio"| U["Unitaria pura, sin dobles"]
  D -->|"en el caso de uso, con puertos"| UD["Unitaria con dobles de los puertos"]
  D -->|"en el contrato de la API"| IP["Integración en proceso"]
  D -->|"en la base"| IB["Integración contra el motor real"]
  D -->|"en la pantalla"| E["bUnit o E2E"]
  D -->|"en un servicio atado a la base<br/>(esquema clásico)"| X["Sólo con base de prueba,<br/>o mover la regla"]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Cada regla del alta del tramo tiene su capa y, con ella, su prueba (tabla de la parte 2) | C4: la superficie se rechaza en el contrato (400), en el dominio y en la base (restricción de valores): tres capas, tres pruebas |
| E2 | La progresiva del bacheo dentro del tramo y el área positiva son del dominio; que el tramo exista lo garantiza la base: unitaria y prueba contra la base. El estado del bacheo se controla sólo en el dominio, porque «La base no restringe sus valores» (diccionario, §4.4): ahí no hay segunda defensa que probar | — |
| E3 | La escritura desde QGIS no pasa por ninguna capa de la aplicación: lo que deba cumplirse ahí sólo lo ve una prueba contra la base ([U-N5.4](#u-n5-4)) | C3: Bloques 1 y 2 |
| E4 | Las pruebas contra la base son las que necesitan los contenedores en otra computadora; las unitarias corren sin ellos | — |
| E5 | Fuera del compromiso: la guía 7 aplica esta tabla a la app de campo y remite aquí ([T-N13.7.1](#t-n13-7-1)<!-- etapa 6 -->) | C2: el cliente MAUI suma la capa del ViewModel, que [T-N5.5.3](#t-n5-5-3) define y prueba con dobles de la plataforma |
| E6 | No aplica: no tiene historia en el caso | — |
| E7 | Al partir una historia en tareas por capa (guía 3), cada tarea ya sabe qué prueba lleva | — |

En C1 la tabla es la misma con B y con C. Cambia cuándo se usa: con B, al partir la historia en tareas por capa; con C, al trazar cada criterio de la especificación a su prueba ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

Los dos ejemplos son de la guía 1, que los presenta y los mide; aquí se usan para lo que esta sección pregunta: qué hubo que levantar para probar la misma regla.

**EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)).** Las siete reglas del alta, en el caso de uso de una solución Clean. Demuestra que, con la regla en Application y sus colaboradores detrás de puertos, la prueba no necesita la base aunque la conexión apunte a un puerto donde no escucha nadie.

**EJ-N1.17 (AC, guía 1).** Las mismas siete situaciones del alta en el esquema clásico (tres se comportan distinto que en EJ-N1.13: el código vacío falla en el servicio porque la regla está en la página, la progresiva con más de tres decimales se guarda redondeada sin aviso, y la que está fuera de rango la rechaza la base, no el servicio): un solo proyecto con la página, el servicio `TramoService` y el contexto de EF Core. Demuestra que, cuando el servicio recibe el contexto en su constructor, la única prueba posible de la regla necesita una base PostgreSQL. Precondiciones: Docker, la imagen `postgis/postgis:18-3.7` (PostgreSQL 18 con PostGIS 3.7; el ejemplo usa sólo PostgreSQL) y la del SDK de [T-N5.1.1](#t-n5-1-1). Resultado esperado: con la base, las ocho pruebas en verde; con la conexión apuntada a un puerto vacío, las siete del alta en rojo. Dónde: `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md`, corrida del 2026-12-09; digest de la base `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`<!-- etapa 6: sumar la revisión publicada del repositorio de guías (fase 1165) -->. Los datos son los del conjunto de ejemplo del caso (las rutas `RN9999`, `RN9998` y `RH0001`, y la cuenta `carga.norte`): ILUSTRATIVO.

Las órdenes que levantan la base y el SDK, y las salidas de la comparación (pasos 5, 6 y 9 de su `SALIDA.md`), están en la guía 1, que la mide ([T-N1.9.2](#t-n1-9-2)<!-- etapa 6 -->). Los tres resultados: con la conexión apuntada al puerto 5433, donde no hay base, las siete pruebas del alta de EJ-N1.17 caen (`Failed: 7`, por `Failed to connect to 127.0.0.1:5433`); con la misma conexión apagada, las siete de EJ-N1.13 pasan (`Passed: 7`); y con la base, las ocho de EJ-N1.17 pasan (`Passed: 8`).

Se lee así. En EJ-N1.17 cae también la prueba del destino antes del origen, una regla que no le pregunta nada a la base: la prueba no llega a llamar al servicio, porque antes tiene que preparar su base (la traza pasa por `BaseDePrueba.Preparar`). En EJ-N1.13, las siete pruebas de su alta pasan con la conexión apagada, porque sus dobles reemplazan a los puertos y la base no participa. La regla es la misma; lo que cambia es la capa donde vive, y con ella la prueba posible. La progresiva fuera de rango lo muestra al revés: en EJ-N1.17 la frena la columna de la base, con `22003: numeric field overflow` (paso 3), así que esa regla vive en la base y sólo una prueba contra la base la ve. Por qué el esquema clásico obliga a eso lo explica esta sección, en la parte 2; la guía 1 lo nombra y mide la corrida ([T-N1.9.2](#t-n1-9-2)<!-- etapa 6 -->).

Una tercera salida de EJ-N1.17 sirve de advertencia (paso 8; la orden va adentro del contenedor del SDK, abierto como en la guía 1). Sin la variable de la conexión, sus pruebas no fallan: quedan ignoradas, y la orden termina con código 0.

```bash
ConnectionStrings__TramosPruebas= dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx
```

```text
Skipped! - Failed:     0, Passed:     0, Skipped:     8, Total:     8, Duration: 21 ms - AltaDeTramo.Tests.dll (net10.0)
[rc=0]
```

Un código 0 con todo en `Skipped` no respondió ninguna pregunta. Hay que leer el conteo, no sólo el código de salida.

**La actividad.** Clasificar las pruebas de los dos ejemplos por la capa que tocan y por lo que levantan. Resuelta para EJ-N1.13 en [T-N5.1.3](#t-n5-1-3); para EJ-N1.17, con lo que dice su `SALIDA.md`:

| Pruebas de EJ-N1.17 | Capa que tocan | Qué levantan | Si la regla estuviera en Clean |
| --- | --- | --- | --- |
| Las 7 de `ReglasDelAltaConBaseTests` | Servicio, contexto y base, juntos | PostgreSQL | El destino, unitaria pura del dominio (`TramoTests`); la ruta y el código, unitarias con dobles del caso de uso, como en EJ-N1.13; el código, además, contra la base, por su clave única |
| `El_listado_devuelve_todas_las_columnas_de_la_tabla` | Página, servicio y base | La aplicación dentro del proceso (`WebApplicationFactory`) y PostgreSQL | Integración en proceso del contrato de la API, con una respuesta elegida a propósito ([U-N5.3](#u-n5-3)) |

#### 5. Preguntas guía

- ¿Qué hay que levantar para correr esta prueba, y hace falta para lo que pregunta? Respondelo para la prueba del destino antes del origen en EJ-N1.17 y en EJ-N1.13.
  *Pista:* parte 4, el párrafo «Se lee así».
- Si la regla de la ruta que tiene que existir viviera en el `TramoService` de EJ-N1.17, ¿qué prueba la alcanzaría? ¿Y si viviera en el atributo de la página?
  *Pista:* parte 2, el «Qué no es» del primer bloque, y las dos filas de `PAN` §4.3 que cita.
- Si alguien rompiera la regla más importante del tramo, ¿qué prueba fallaría? Elegí la regla, decí por qué es la más importante y nombrá la prueba de EJ-N1.13 que se pondría en rojo.
  *Pista:* la tabla de la parte 2 y los nombres de las pruebas en `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/tests/`, en `TramoTests.cs` y `AltaDeTramoHandlerTests.cs` ([T-N5.1.3](#t-n5-1-3) da sus clases).
- Un compañero corre `dotnet test`, ve código 0 y dice «todo en verde». ¿Qué línea de la salida le pedís antes de creerle?
  *Pista:* parte 4, la salida del paso 8.
- **Ejercicio de cierre del capítulo.** Para cada afirmación del caso, escribí la pregunta de su prueba ([T-N5.1.1](#t-n5-1-1)), el nivel ([T-N5.1.2](#t-n5-1-2)), la capa más adentro donde se responde y qué ve ese nivel que otro no:
  1. «Dado un código que no respeta el formato, como `RX12`, cuando intento el alta, entonces el sistema lo rechaza […]» (HC-2).
  2. «Dado un pedido […] con una superficie que no está en el catálogo, cuando intento el alta, entonces el sistema lo rechaza sin guardar nada» (HC-2).
  3. «Dado un usuario de nivel 1, cuando intenta dar de alta un tramo o un bacheo por la API, entonces el sistema responde que no tiene permiso» (HC-7).
  4. «Dado un pedido de alta que trae en el cuerpo otro autor, cuando se guarda, entonces el autor que queda es el de la identidad, no el del cuerpo» (HC-8).
  5. «Dado un usuario de nivel 1 en el panel, cuando intenta la misma operación, entonces recibe la misma negativa, porque el panel pasa por la API» (HC-7).

  *Pista:* la tabla de la parte 2; para la 2, la columna «Dónde se valida» del diccionario del tramo; para la 3 y la 5, la matriz nivel × operación ([Caso de estudio, §6](#cde-matriz)<!-- etapa 6 -->) y la diferencia de entrada de [T-N5.1.2](#t-n5-1-2); para la 4, la fila «Infraestructura y base» de la tabla de la parte 2, y la de la API para la identidad.
- ¿Cuándo no aplica? Cuando la arquitectura no separa capas, como en EJ-N1.17: la tabla dice qué prueba sería posible, y la que hay es la que la arquitectura deja. Antes de discutir el nivel, se discute dónde vive la regla (`PAN` §4.3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Probamos todo contra la base, por las dudas» | La regla del dominio, unitaria; la de la base, contra la base; cada una con su capa |
| «Usamos bUnit porque es lo que el equipo conoce» | La prueba sale de la capa donde vive la regla |
| Una sola prueba para el código repetido, en el handler | Dos: el caso de uso con dobles y la clave única contra la base |
| «Pasó: dio código 0» | «Pasó: 7 de 7 en verde, ninguna ignorada» |

**Antipatrones.** Probar por la pantalla una regla del dominio, que va «Abajo, no acá» (*Mapa del conjunto*, de la serie de guías E2E de Lab-Documentos, L94). Escribir la regla en un servicio atado a la base y después pedir una unitaria. Dar por cubierta una regla que vive en la base porque su unitaria está en verde. Confiar en el código de salida sin mirar cuántas pruebas quedaron ignoradas.

**Puntos clave.**
- La regla de dependencia decide qué prueba es posible: dominio, unitaria pura; aplicación, unitaria con dobles o integración; infraestructura, contra el motor real; superficie, E2E.
- Se elige el sistema bajo prueba más chico que responda la pregunta, y nunca uno más chico que la capa donde vive la regla.
- Una regla con dos defensas lleva dos pruebas.
- En el esquema clásico, la misma regla necesita la base: no lo decide el equipo, lo decide la arquitectura.

#### 7. Anexo

El artefacto es la tabla de pruebas por capa de una historia: completa el campo «capa» de `Plantilla-Caso-De-Prueba.md`, que esta guía suma a la plantilla y que se comenta entera en [T-N5.6.1](#t-n5-6-1).

```markdown
| Regla (criterio y fuente) | Dónde vive | Prueba | Qué levanta | Nombre de la prueba |
| --- | --- | --- | --- | --- |
<!-- ¿Qué criterio de la historia cubre? Con su id (HC-2, HC-5…). -->
<!-- ¿En qué capa se decide? Mirá «Dónde se valida» en el diccionario; si dice dos, son dos filas. -->
<!-- ¿Qué prueba admite esa capa? La tabla de la parte 2. -->
<!-- ¿Qué hay que poner en marcha para correrla? Si es más que lo que la capa pide, revisá. -->
<!-- ¿El nombre dice la pregunta? (T-N5.1.1) -->
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Regla | ¿Qué criterio de la historia cubre, con su id? |
| Dónde vive | ¿En qué capa se decide esa regla? Si se decide en dos, ¿cuáles? |
| Prueba | ¿Qué clase de prueba admite esa capa? |
| Qué levanta | ¿Qué hay que poner en marcha para correrla, y hace falta para la pregunta? |
| Nombre | ¿El nombre de la prueba dice su pregunta? |

**Lista de verificación.**
- [ ] Cada regla de la historia tiene su fila, y las de dos defensas, dos filas.
- [ ] Ninguna prueba levanta más de lo que su capa pide.
- [ ] Cada regla que vive en la base tiene una prueba contra la base.
- [ ] La corrida muestra cuántas pasaron, fallaron y quedaron ignoradas.

**Fuentes.** Martin, R. C., [*The Clean Architecture*](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) (2012), consultado el 2026-12-09. `PAN` (ver [T-N5.1.1](#t-n5-1-1)), §4.2 (L568-L577), §4.3 (L592, L594), §7.2 (L739) y §11 (L1030). Lab-Documentos (ver [T-N5.1.1](#t-n5-1-1)), revisión `82b2fe1`: [`Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/Mapa-Del-Conjunto.md`](https://github.com/hdcm-dev/Lab-Documentos/blob/82b2fe1/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/Mapa-Del-Conjunto.md), L94. Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md` (pasos 3, 5, 6, 8 y 9, y la espera de `pg_isready`) y `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, corridas del 2026-12-09, SDK 10.0.403 y `postgis/postgis:18-3.7`; `01-Marco-De-Referencia/Caso-De-Estudio.md` (§3.2, §4.3, §4.4 y §6).
