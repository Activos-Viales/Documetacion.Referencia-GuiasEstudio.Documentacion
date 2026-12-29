# Guía 2 · Pruebas: unitarias, de integración y E2E

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

## Cómo leer esta guía

**Qué trae esta versión.** El índice completo de la guía, la apertura de cada uno de sus ocho capítulos y un capítulo entero: U-N5.1, «Qué es una prueba y sus tipos». Es el que enseña «la prueba depende de la capa» (T-N5.1.4), la idea que aplican después las guías 3, 5, 6 y 7. Una sección que no está se nombra sin enlace: «T-N5.4.2 (en la guía completa)», o «(en la guía 1)» si es de otra pieza; dentro de un paréntesis, la nota va entre corchetes.

**Para quién es.** Para el practicante de la práctica profesional supervisada (PPS) que ya construyó las capas de la guía 1 y tiene que demostrar que lo construido cumple. En el Plan de Trabajo de la PPS, uno de los tres perfiles de practicante, el B, es el referente de pruebas. También sirve a quien lee las guías 3, 5, 6 y 7, cuyos capítulos de pruebas aplican temas de ésta.

**Qué deja.** Saber decidir qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo. En artefactos: una prueba unitaria por regla del tramo, vista fallar antes de pasar («en rojo»); una prueba de la API dentro del mismo proceso, sin red; una prueba contra la base real, PostgreSQL con PostGIS, con la cuenta de la aplicación; la matriz que une cada criterio de aceptación con su caso; un plan de pruebas de una página; el registro de defectos de una sesión de usabilidad; el informe de aceptación, y las pruebas separadas en la integración continua (CI). La prueba de punta a punta (E2E), que recorre la aplicación como un usuario, va completa y es opcional.

**Qué hay que saber antes.** La guía 1: las capas, la regla de dependencia, la API, la identidad y el panel. Para U-N5.1 alcanza con U-N1.2 y, en T-N5.1.4, con U-N1.3, U-N1.5 y T-N1.9.2. Del complemento de Entorno, U-N6.1 a U-N6.5, que no viene en esta versión. Las historias de usuario con sus criterios se enseñan en la guía 3 (U-N7.3); aquí se usan como dato, tal como están en `Caso-De-Estudio.md`, el anexo de esta versión.

**Las siglas.** U-… es un capítulo, T-… una sección y EJ-… un ejemplo. Los escenarios que usa esta guía son E1, E2, E4 y E7; ellos, los contextos (C1 a C5) y los demás términos del caso están en «Términos del caso», debajo.

**La ruta RL-1.** Es la del novato: empieza por el caso de estudio y sigue con las guías 1, 2 y 3, en ese orden. La guía 2 se lee entera, después de la 1 y antes de la 3, en el orden del índice.

**La marca PPS.** Cada capítulo y cada tema dicen «Marca PPS» con uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan. La marca dice qué usa la PPS según su Plan de Trabajo, no cuánto se desarrolla el tema: la guía va completa. Aquí, la prueba de punta a punta es opcional, y U-N5.8 tiene dos marcas, una por parte.

## Términos del caso

El marco de referencia, que define estos términos una sola vez, no viene en esta versión. Cuando un texto dice «(en el marco de referencia)», lo necesario para seguir está aquí.

- **Los escenarios** son situaciones típicas del caso. E1: el alta de un tramo con su superficie y su consulta de sólo lectura. E2: el alta de un bacheo con valores del catálogo. E3: la edición de la geometría desde QGIS con cuenta propia. E4: la demostración en otra computadora, con contenedores desde cero. E5: el relevamiento sin señal. E6: la revisión en oficina y las tareas correctivas. E7: del problema a las tareas del equipo. E5 y E6 son opcionales.
- **Los contextos** son variantes que cambian la respuesta dentro de un escenario. C1, el método: tradicional (línea B) o guiado por especificaciones, SDD (línea C). C2, el cliente: el panel web, que no funciona sin conexión, o la captura en el celular sin conexión. C3, el alcance: el compromiso, los Bloques 1 y 2, o el Bloque 3. C4, la superficie del tramo, el único contexto que cambia el cálculo. C5, el estado de carga del dato: que falte un dato no prueba que falte la función.
- **El compromiso** es el alcance de 60 horas de la PPS, sin datos espaciales: en el caso, los incrementos I2 a I5. **Los Bloques 1, 2 y 3** son sus ampliaciones en el Plan de Trabajo; el 3 es opcional.
- **Los incrementos I0 a I7** son las etapas del caso, cada una con algo que se puede ver funcionando. I0: del problema a la lista, sin código. I1: el esqueleto de punta a punta. I2, I3 e I4: las porciones A (el tramo), B (el bacheo) y C (los niveles y el autor). I5: el cierre desde cero. I6 e I7: los Bloques 1 y 2.
- **A, B y C tienen tres usos.** Los perfiles A, B y C son los practicantes del Plan: A, red, mapa y respaldo; B, inventario; C, acceso y trazabilidad. Las porciones A, B y C son las partes del compromiso, de I2 a I4. Las líneas A, B y C son la arquitectura Clean (guía 1), el desarrollo tradicional (guía 3) y el guiado por especificaciones (guía 5).
- **Los niveles de usuario.** 1, consulta: ve todo y no modifica. 2, carga: alta y modificación. 3, analista, sin funciones propias. 4, administrador, que se crea en el primer arranque. El compromiso construye los niveles 1 y 2.
- **HC-1 a HC-9** son las historias del caso, en `Caso-De-Estudio.md`. **RL-1 a RL-6** son las rutas de lectura: RL-1 es la del novato, y las demás pasan por guías que no vienen en esta versión.

## La lámina

![Guía 2 · Pruebas: ¿qué prueba lleva cada capa?](Images/LG-02-pantalla.png)

La lámina es una pizarra de la guía entera en una sola hoja alta (2.400 × 8.444 píxeles): conviene abrirla aparte y recorrerla con zoom. Arriba, el arco de la guía: «cómo se decide qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo: desde la pregunta de una prueba hasta las suites en verde en cada integración», y la pregunta que la abre: «¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?».

Debajo, la guía baja en ocho pasos, uno por capítulo. Cada paso tiene tres columnas:
- a la izquierda, el paso, su pregunta y sus temas; en el paso 1, las capas de la guía 1 en estratos, con la prueba que admite cada una;
- al centro, en una caja gris, el artefacto que deja el paso, con la flecha al siguiente;
- a la derecha, un ejemplo del caso vial, un par malo frente a bueno, notas de «qué no es» y remisiones.

Dos ciclos se ven dibujados: escribir la prueba, verla en rojo y corregir (paso 2), y la vuelta del paso 8 al paso 2 cuando la integración continua da rojo. Al pie, «Las pruebas por línea» compara la línea B, el desarrollo tradicional de la guía 3, con la línea C, el desarrollo guiado por especificaciones de la guía 5. «→ guía n» quiere decir que eso se estudia en otra guía.

## Índice de la guía

Un capítulo por línea, con la pregunta que responde y su marca PPS. **Entero** quiere decir que el capítulo va completo en esta versión; los demás van con su apertura.

1. U-N5.1 Qué es una prueba y sus tipos. ¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto, y cuánto de lo real tiene que participar? · esencial · **Entero**
2. U-N5.2 Unitarias y dobles. ¿Cómo verifico una regla del tramo sin base ni pantalla? · esencial
3. U-N5.3 Integración en proceso de la API. ¿Cómo entro como un cliente, pero sin red? · esencial
4. U-N5.4 Integración contra PostGIS real. ¿Cómo verifico lo que sólo la base sabe? · esencial con la cuenta de la aplicación; las demás cuentas, complementario; Testcontainers (una biblioteca que levanta la base en un contenedor durante la prueba), opcional
5. U-N5.5 E2E y componentes. ¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple? · opcional
6. U-N5.6 Del criterio al caso; terminado. ¿Cuándo puedo decir que una historia está hecha? · esencial; T-N5.6.2, complementario
7. U-N5.7 Plan, usabilidad y defectos. ¿Qué decidimos no probar, y quién lo firmó? · esencial
8. U-N5.8 Prueba en CI y como verificación de la spec. ¿Cómo sé que cada integración deja las pruebas en verde sin correrlas a mano? · la parte de CI, opcional; la de la spec (la especificación de la guía 5), sin fuente en el Plan

<a id="u-n5-1"></a>
## U-N5.1 Qué es una prueba y sus tipos

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**De qué va.** El alta de un tramo tiene reglas, y cada una vive en un lugar distinto: el formato del código lo controla el dominio; el código repetido, el caso de uso; la superficie que no está en el catálogo, el contrato de la API, y la clave única, la base (la columna «Dónde se valida» del diccionario del tramo, [Caso de estudio, §4.3](Caso-De-Estudio.md#cde-tramo)). Este capítulo responde cómo se sabe, después de cada cambio y sin abrir el panel, que esas promesas se siguen cumpliendo, y cuánto del sistema hay que levantar para saberlo. El Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) lo pide así: «Unitarias de las reglas y de integración contra PostgreSQL con PostGIS real, con la cuenta de cada vía, porque parte de las reglas viven en la base». Aquí no se escribe ninguna prueba nueva: se aprende a decidir cuál corresponde. Cómo se escribe cada clase de prueba es de los capítulos que siguen, de [U-N5.2](#u-n5-2) a [U-N5.5](#u-n5-5).

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del Marco de referencia, §4) que ya armó las capas de la guía 1 y ahora tiene que demostrar que lo construido cumple. Al perfil B el Plan lo nombra «referente de pruebas» en la tarea 8. Sirve en dos escenarios del marco: E1, el alta del tramo con su superficie, y E2, el alta de un bacheo sobre ese tramo (Marco de referencia, §2). Vale igual con los dos métodos del contexto C1, el tradicional y SDD (Marco de referencia, §3).

**Palabras del marco que se usan aquí.** Los otros contextos son C2, el cliente (web, o la app de campo que captura sin conexión, hecha con .NET MAUI, el marco de Microsoft para apps de teléfono); C3, el alcance; C4, la superficie del tramo, y C5, el estado de carga del dato. En C3, *el compromiso* son los incrementos I2 a I5, lo que la práctica se compromete a entregar, y *los Bloques 1 y 2* son I6 e I7: la edición desde QGIS y el tramo incompleto (Marco de referencia, §3 y §5). «La cuenta de cada vía», en la cita del Plan, es la cuenta de la base con que escribe cada entrada: la API, con la cuenta de la aplicación, y QGIS, con la del técnico.

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**Qué deja.** Reescribir una afirmación del caso como la pregunta de una prueba y elegir su nivel, con el sistema más chico que pueda responderla. Se comprueba con el ejercicio de cierre de [T-N5.1.4](#t-n5-1-4): clasificar cinco afirmaciones del caso por nivel y por capa, y decir qué ve cada nivel que el otro no. Es la base del punto 2 de la definición de terminado (T-N5.6.3, en la guía completa) del Plan, «regla en la capa de aplicación con pruebas unitarias», que se ejercita en [U-N5.2](#u-n5-2).

**Qué hay que saber antes.**
- [U-N1.2](Guia-1-Preliminar.md#u-n1-2) (guía 1, «Regla de dependencia y Clean»): las capas y hacia dónde apuntan sus referencias.
- Sólo para [T-N5.1.1](#t-n5-1-1): [U-N1.4](Guia-1-Preliminar.md#u-n1-4) (guía 1, «Domain: lo que es verdad del tramo»), qué es una regla del dominio.
- Sólo para [T-N5.1.4](#t-n5-1-4): [U-N1.3](Guia-1-Preliminar.md#u-n1-3) (guía 1, «Inversión e inyección»), [U-N1.5](Guia-1-Preliminar.md#u-n1-5) (guía 1, «Application: caso de uso y prueba», donde se presenta EJ-N1.13) y T-N1.9.2 (en la guía 1) (guía 1, «Las cuatro problemáticas», donde se mide EJ-N1.17).
- Las historias del alta del tramo (HC-2) y del bacheo (HC-5) se dan hechas en el [Caso de estudio, §3](Caso-De-Estudio.md#cde-historias); se aprende a escribirlas en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Temas.** [T-N5.1.1 La pregunta de la prueba](#t-n5-1-1) · [T-N5.1.2 Los tres niveles](#t-n5-1-2) · [T-N5.1.3 Pirámide y trofeo](#t-n5-1-3) · [T-N5.1.4 La prueba depende de la capa](#t-n5-1-4)

<a id="t-n5-1-1"></a>
### T-N5.1.1 La pregunta de la prueba

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (AC, guía 1: ver T-N1.5.1 [en la guía 1]) · EJ-N5.1 (E; se presenta en T-N5.2.1 [en la guía completa]) · EJ-N5.7 (AC, con `SALIDA.md`; se presenta en T-N5.2.1 [en la guía completa])

#### 1. Resumen ejecutivo

**Qué se aprende.** A convertir una promesa del caso en la pregunta de una prueba automatizada: una sola pregunta, que una máquina contesta con sí o no cada vez que alguien cambia el código.

**Qué se necesita.** Haber leído las historias del alta del tramo (HC-2) en el caso de estudio, y saber qué es una regla del dominio ([U-N1.4](Guia-1-Preliminar.md#u-n1-4)).

Cada cambio en el código puede romper algo que ya andaba. Microsoft llama a esas fallas *regression defects*, «errors that are introduced when a change is made to the application», y recuerda que comprobarlas a mano, abriendo la aplicación, es un proceso que «must be repeated for every change that you make in the system» (Microsoft Learn, *Best practices for writing unit tests*). Una prueba automatizada hace esa comprobación sin una persona mirando. Pero sólo sirve si, cuando se pone en rojo, dice qué promesa se rompió, y para eso tiene que responder una sola pregunta. La pregunta escrita es el artefacto de esta sección, y es lo que necesita la siguiente para decidir cuánto del sistema hay que levantar ([T-N5.1.2](#t-n5-1-2)).

#### 2. Definición

Cuatro términos de apoyo. Una **prueba** es un método marcado con `[Test]` (en NUnit, el marco de pruebas que usan los ejemplos de la guía); «caso de prueba» queda para el caso con id `TC-`, que se presenta en T-N5.6.1 (en la guía completa). Una **aserción** es la línea que compara lo que pasó con lo esperado (`Assert.That(…)`). Una prueba está **en verde** cuando todas sus aserciones se cumplen y **en rojo** cuando alguna falla; la **suite** es el conjunto de pruebas que se corre junto.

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
| E4 | La pregunta no cambia en otra computadora; cambia dónde corre: HC-9 pide que, con el sistema recién levantado, «cada escritura» se pruebe contra la base real ([Caso de estudio, HC-9](Caso-De-Estudio.md#cde-historias)) | — |
| E5 | Fuera del compromiso: las preguntas de la app de campo las escribe la guía 7, en U-N13.7 (en la guía 7) | C2: cliente MAUI sin conexión |
| E6 | No aplica: la revisión en oficina no tiene una historia en el caso | — |
| E7 | El criterio «dado, cuando, entonces» se escribe en E7 (guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3)); este tema lo consume | — |

En C1 hay una diferencia de origen, no de forma. Con el método tradicional, la pregunta sale del criterio de la historia; con SDD, del criterio de la especificación, que la guía 5 traza a pruebas en su matriz (U-N8.4, en la guía 5). En los dos casos, el criterio se reescribe como pregunta antes de escribir la prueba.

#### 4. Ejemplos concretos

**EJ-N1.13 (AC, guía 1).** Demuestra que, con una pregunta por prueba, el rojo nombra la regla rota y deja en verde a las demás. Precondiciones: el repositorio de guías clonado y Docker; adentro del contenedor, el SDK de .NET 10.0.403 que fija `global.json`, con NUnit 4.3.2, Microsoft.NET.Test.Sdk 17.14.0 y NUnit3TestAdapter 5.0.0, las versiones de `Directory.Packages.props`. Resultado esperado: con el handler del alta sin la regla del código repetido, una sola prueba en rojo, la que lleva esa pregunta en su nombre. Dónde: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md`, paso 3, corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`. Los datos (el código `RN99990040`, la ruta `RN9999` y sus progresivas) son los del conjunto de ejemplo del caso: ILUSTRATIVO.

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

**EJ-N5.1 (E).** Las reglas de una localidad en el laboratorio público Lab-E2E.WebBlazor, `tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs`, revisión `59399ba`. Se anuncia aquí por sus preguntas, sin el código: cada `[TestCase]` es una pregunta de sí o no, como «¿`NombreValido("Ab")` da falso?» o «¿`CodigoPostalValido("34O0")` da falso?» (con una letra O donde va un cero). Sus casos se comentan en T-N5.2.1 (en la guía completa).

**EJ-N5.7 (AC, con `SALIDA.md`).** La prueba unitaria de la regla del tramo incompleto: un tramo sin código «está **incompleto**» y «sólo puede llegar desde QGIS» ([Caso de estudio, §4.3](Caso-De-Estudio.md#cde-tramo)). Se presenta, y se la ve en rojo, en T-N5.2.1 (en la guía completa).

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

El artefacto de esta sección es la pregunta escrita. Se anota en una tabla de tres columnas, que después alimenta el campo «título» de `Plantilla-Caso-De-Prueba.md`; esa plantilla se comenta entera en T-N5.6.1 (en la guía completa).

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
| E5 | Fuera del compromiso: en la app de campo el nivel E2E cambia de herramienta, porque no hay navegador (T-N5.5.3, en la guía completa) | C2: cliente MAUI |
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
- **`Tramos.Application.Tests`, unitarias con dobles.** El handler del alta necesita tres colaboradores (el repositorio, la consulta de rutas y la unidad de trabajo), y la prueba le da versiones en memoria escritas para la prueba, como `FakeConsultaDeRutas`. Siguen siendo unitarias, porque no tocan infraestructura. Qué es un doble y de qué clase es cada uno se enseña en T-N5.2.2 (en la guía completa).
- **`Tramos.WebAPI.Tests`, una de integración en proceso.** `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI` levanta la API dentro de la prueba con `WebApplicationFactory` y le pide `/capas` sin red. La otra prueba del proyecto lee las referencias de un ensamblado; las pruebas de referencias, una en cada proyecto, se cuentan aparte en [T-N5.1.3](#t-n5-1-3).

Las duraciones (14 ms el dominio, 328 ms el proyecto que levanta la API) son de una sola corrida y no se generalizan; lo que muestran es la dirección: levantar más cuesta más.

**EJ-N5.1 (ver [T-N5.1.1](#t-n5-1-1)).** Sus casos son unitarias puras: `LocalidadRules.NombreValido("Ab")` no necesita ni base ni pantalla. Sus casos se comentan en T-N5.2.1 (en la guía completa).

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
- ¿Cuándo no aplica? Cuando la pregunta no depende de cuánto participa: una prueba que lee las referencias de un ensamblado no ejercita ni reglas ni infraestructura, y su nivel no aporta nada a la decisión (es una prueba de arquitectura, de T-N5.7.3 [en la guía completa]).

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

El artefacto es el nivel elegido para cada pregunta. Completa el campo «nivel» de `Plantilla-Caso-De-Prueba.md`, que se comenta entera en T-N5.6.1 (en la guía completa). Su pregunta, y las tres que ayudan a contestarla:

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

La figura es de Kent C. Dodds, que nombra sus cuatro capas *Static*, *Unit*, *Integration* y *End to End* (Dodds, *The Testing Trophy and Testing Classifications*, 2021). El análisis estático es lo que se comprueba sin correr el programa: en C#, el compilador, que ya rechaza en la guía 1 una referencia que falta con el error `CS0234` (T-N1.2.1, en la guía 1). El argumento del trofeo es la confianza: «The more your tests resemble the way your software is used, the more confidence they can give you» (Dodds). **Qué no es:** un permiso para saltear las unitarias; el trofeo las conserva y mueve el peso hacia la integración.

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
| Pruebas de referencias entre capas | 4 | Una en cada proyecto de prueba; no ejercitan reglas: son pruebas de arquitectura (T-N5.7.3, en la guía completa) |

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

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)) · EJ-N1.17 (AC, guía 1: ver [U-N1.9](Guia-1-Preliminar.md#u-n1-9))

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir la prueba de una regla por la capa donde vive la regla, sin levantar más de lo que la pregunta pide, y a reconocer cuándo la arquitectura no deja elegir.

**Qué se necesita.** Los niveles de [T-N5.1.2](#t-n5-1-2); las capas y la regla de dependencia ([U-N1.2](Guia-1-Preliminar.md#u-n1-2)); el repositorio como puerto ([U-N1.5](Guia-1-Preliminar.md#u-n1-5)) y la inyección de lo que el caso de uso necesita ([U-N1.3](Guia-1-Preliminar.md#u-n1-3)); el esquema clásico y su segunda problemática, «comprobar la regla exige base» (T-N1.9.2, en la guía 1).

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

La columna «Qué vive ahí» sale de la columna «Dónde se valida» del diccionario del tramo ([Caso de estudio, §4.3](Caso-De-Estudio.md#cde-tramo)) y de la fecha y el autor de HC-8. **Qué no es:** una preferencia del equipo. Si la regla vive en otro lugar, la prueba posible cambia. En el esquema clásico de N capas, donde la lógica de negocio depende del acceso a datos concreto, «Hace falta un doble de la DAL, o una base de prueba» (`PAN` §4.3, L592; DAL es la capa de acceso a datos). Y si la regla vive en la vista, «Solo se alcanzan por la interfaz: E2E o refactor» (`PAN` §4.3, L594). La guía 1 nombra este problema en una línea (T-N1.9.2 [en la guía 1], P2); esta sección es dueña de la explicación.

**¿Por qué no subir siempre a la prueba que levanta todo, si ésa ve más?**

**Respuesta: porque cada dependencia real que se agrega compra realismo y paga velocidad y diagnóstico; se elige el sistema bajo prueba más chico que responda la pregunta (`PAN` §7.2, L739).**

Resuelve el costo. Subir a la API para preguntar por el formato del código pregunta lo mismo, más lento, y cuando falla deja varios sospechosos en lugar de uno (`PAN` §7.2). **Qué no es:** «siempre lo más barato». Una regla que vive en la base no se alcanza más abajo, y su pregunta sube hasta el motor real: por eso el Plan de Trabajo pide «integración contra PostgreSQL con PostGIS real […] porque parte de las reglas viven en la base». Cuando una regla tiene dos defensas, como el código que no se repite (el caso de uso lo pregunta por un puerto y la base lo impide con una clave única), son dos preguntas y van dos pruebas, una en cada capa.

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
| E5 | Fuera del compromiso: la guía 7 aplica esta tabla a la app de campo y remite aquí (T-N13.7.1, en la guía 7) | C2: el cliente MAUI suma la capa del ViewModel, que T-N5.5.3 (en la guía completa) define y prueba con dobles de la plataforma |
| E6 | No aplica: no tiene historia en el caso | — |
| E7 | Al partir una historia en tareas por capa (guía 3), cada tarea ya sabe qué prueba lleva | — |

En C1 la tabla es la misma con B y con C. Cambia cuándo se usa: con B, al partir la historia en tareas por capa; con C, al trazar cada criterio de la especificación a su prueba (U-N8.4, en la guía 5).

#### 4. Ejemplos concretos

Los dos ejemplos son de la guía 1, que los presenta y los mide; aquí se usan para lo que esta sección pregunta: qué hubo que levantar para probar la misma regla.

**EJ-N1.13 (ver [T-N5.1.1](#t-n5-1-1)).** Las siete reglas del alta, en el caso de uso de una solución Clean. Demuestra que, con la regla en Application y sus colaboradores detrás de puertos, la prueba no necesita la base aunque la conexión apunte a un puerto donde no escucha nadie.

**EJ-N1.17 (AC, guía 1).** Las mismas siete situaciones del alta en el esquema clásico (tres se comportan distinto que en EJ-N1.13: el código vacío falla en el servicio porque la regla está en la página, la progresiva con más de tres decimales se guarda redondeada sin aviso, y la que está fuera de rango la rechaza la base, no el servicio): un solo proyecto con la página, el servicio `TramoService` y el contexto de EF Core. Demuestra que, cuando el servicio recibe el contexto en su constructor, la única prueba posible de la regla necesita una base PostgreSQL. Precondiciones: Docker, la imagen `postgis/postgis:18-3.7` (PostgreSQL 18 con PostGIS 3.7; el ejemplo usa sólo PostgreSQL) y la del SDK de [T-N5.1.1](#t-n5-1-1). Resultado esperado: con la base, las ocho pruebas en verde; con la conexión apuntada a un puerto vacío, las siete del alta en rojo. Dónde: `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md`, corrida del 2026-12-09; digest de la base `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`. Los datos son los del conjunto de ejemplo del caso (las rutas `RN9999`, `RN9998` y `RH0001`, y la cuenta `carga.norte`): ILUSTRATIVO.

Las órdenes que levantan la base y el SDK, y las salidas de la comparación (pasos 5, 6 y 9 de su `SALIDA.md`), están en la guía 1, que la mide (T-N1.9.2, en la guía 1). Los tres resultados: con la conexión apuntada al puerto 5433, donde no hay base, las siete pruebas del alta de EJ-N1.17 caen (`Failed: 7`, por `Failed to connect to 127.0.0.1:5433`); con la misma conexión apagada, las siete de EJ-N1.13 pasan (`Passed: 7`); y con la base, las ocho de EJ-N1.17 pasan (`Passed: 8`).

Se lee así. En EJ-N1.17 cae también la prueba del destino antes del origen, una regla que no le pregunta nada a la base: la prueba no llega a llamar al servicio, porque antes tiene que preparar su base (la traza pasa por `BaseDePrueba.Preparar`). En EJ-N1.13, las siete pruebas de su alta pasan con la conexión apagada, porque sus dobles reemplazan a los puertos y la base no participa. La regla es la misma; lo que cambia es la capa donde vive, y con ella la prueba posible. La progresiva fuera de rango lo muestra al revés: en EJ-N1.17 la frena la columna de la base, con `22003: numeric field overflow` (paso 3), así que esa regla vive en la base y sólo una prueba contra la base la ve. Por qué el esquema clásico obliga a eso lo explica esta sección, en la parte 2; la guía 1 lo nombra y mide la corrida (T-N1.9.2, en la guía 1).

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

  *Pista:* la tabla de la parte 2; para la 2, la columna «Dónde se valida» del diccionario del tramo; para la 3 y la 5, la matriz nivel × operación ([Caso de estudio, §6](Caso-De-Estudio.md#cde-matriz)) y la diferencia de entrada de [T-N5.1.2](#t-n5-1-2); para la 4, la fila «Infraestructura y base» de la tabla de la parte 2, y la de la API para la identidad.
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

El artefacto es la tabla de pruebas por capa de una historia: completa el campo «capa» de `Plantilla-Caso-De-Prueba.md`, que esta guía suma a la plantilla y que se comenta entera en T-N5.6.1 (en la guía completa).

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

<a id="u-n5-2"></a>
## U-N5.2 Unitarias y dobles

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (punto 2 de la definición de terminado [T-N5.6.3, en la guía completa])

**De qué va.** El tramo tiene reglas que no pueden romperse sin que nadie se entere: un tramo sin código queda incompleto, la progresiva de destino va después de la de origen, el código tiene diez caracteres. Este capítulo enseña a comprobar cada una de esas reglas en milisegundos, sin base de datos ni pantalla, y a saber que la prueba sirve porque se la vio fallar. Cuando la regla necesita preguntar algo afuera, enseña qué se pone en lugar de ese «afuera» y cómo se elige. Responde: ¿cómo verifico una regla del tramo sin base ni pantalla?

**Para quién.** El practicante que construye el tramo con superficie (escenario E1 del marco de referencia, el alta del tramo) y después el bacheo (E2), y que en el Plan de Trabajo de la PPS tiene a cargo las «unitarias de reglas y autorización» de la tarea 8. Los escenarios E1 a E7 y los contextos C1 a C5, más CTX-EXISTENTE (la aplicación que ya existe, a la que la guía 6 le agrega la IA), están definidos en el marco de referencia (escenarios y contextos); aquí se usan por su id. Sirve también a quien lee las guías 5, 6 y 7, cuyos capítulos de pruebas piden este.

**Qué deja.** Escribir la prueba unitaria de una regla del tramo con preparar, actuar y verificar; verla en rojo al romper la regla a propósito y en verde al reponerla; y elegir, para cada colaborador que la regla necesita, qué clase de doble lo reemplaza. Se comprueba con un caso en verde y uno en rojo, con la falla registrada: reproducir los pasos 2 a 4 de la salida de EJ-N5.7. Es el punto 2 de la definición de terminado del Plan: «regla en la capa de aplicación con pruebas unitarias». Aquí ese punto se ejercita por dos lados: con la regla de la entidad, en el dominio (T-N5.2.1, en la guía completa), y con la del caso de uso, en la capa de aplicación (EJ-N1.13, en T-N5.2.2 [en la guía completa]).

**Qué hay que saber antes.**
- [U-N1.4](Guia-1-Preliminar.md#u-n1-4) (guía 1, «Domain»): `Tramo`, `CodigoDeTramo`, `Superficie` y `DomainException`, y por qué las reglas que valen siempre viven en la entidad.
- [U-N1.5](Guia-1-Preliminar.md#u-n1-5) (guía 1, «Application: caso de uso y prueba»): el caso de uso `AltaDeTramo`, sus puertos y las siete pruebas sin base de T-N1.5.3 (en la guía 1), que este capítulo clasifica.
- [U-N5.1](#u-n5-1) (esta guía): la pregunta de una prueba y los tres niveles (unitaria, integración y de punta a punta).
- Abrir un contenedor con el SDK de .NET y correr una orden adentro: complemento de Entorno, U-N6.2 (en el complemento de Entorno).
- Las reglas del tramo se dan hechas en el diccionario de datos v1 del [Caso de estudio, §4.3](Caso-De-Estudio.md#cde-tramo); cómo se lee un diccionario lo enseña la guía 1, [U-N2.1](Guia-1-Preliminar.md#u-n2-1).

**Temas.** T-N5.2.1 Unitaria pura (en la guía completa) · T-N5.2.2 Stub, fake y mock (en la guía completa) · T-N5.2.3 Unitarias de autorización (en la guía completa)

<a id="u-n5-3"></a>
## U-N5.3 Integración en proceso de la API

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (punto 3 de la definición de terminado [T-N5.6.3, en la guía completa] del Plan de Trabajo de la PPS: la regla, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»)

**De qué va.** En [U-N3.1](Guia-1-Preliminar.md#u-n3-1) la API del tramo ya responde 201 al alta válida, 400 al pedido mal formado y 422 a la regla del alta que no se cumple; falta comprobarlo en cada cambio, sin navegador, sin levantar el programa a mano y sin red. Esta unidad enseña a levantar la API entera dentro del proceso de la prueba y a hablarle como un cliente, con pedidos HTTP que viajan por memoria. Se recorre en dos pasos del caso de estudio: el alta, con su 201 y su 400 (incremento I2), y la matriz nivel × operación, con su 200 y su 403, cuando la API ya tiene niveles (incremento I4; los incrementos I0 a I7 están en la sección 5 [en el marco de referencia] del marco de referencia).

**Para quién.** Quien construye o revisa un endpoint de la API: el practicante de cualquiera de los tres perfiles del Plan, porque el punto 3 de la definición de terminado vale para toda historia que se expone en la API. Sirve al alta del tramo (escenario E1) y del bacheo (E2). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia (escenarios y contextos); las cuentas del caso, consulta (nivel 1) y carga (nivel 2), en su sección 4 (en el marco de referencia).

**Qué deja.** Escribir una prueba que levanta la API dentro del proceso, le manda el alta y comprueba el código, los encabezados y el cuerpo de la respuesta: 201 con `Location` para el alta válida y 400 para el pedido mal formado, cada una vista en rojo una vez con una falla provocada. Después, leer la matriz nivel × operación como un conjunto de pruebas en proceso, una por celda. Se comprueba con la evaluación que pide el temario para esta unidad, «201 y 400 con falla provocada», y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS.

**Qué hay que saber antes.**
- [U-N5.2](#u-n5-2) (esta guía): la prueba unitaria, el doble y por qué una prueba que nunca se vio en rojo no demostró nada.
- [T-N5.1.2](#t-n5-1-2) (esta guía): los tres niveles de prueba; esta unidad es el nivel del medio.
- [U-N3.1](Guia-1-Preliminar.md#u-n3-1) (guía 1, la API como adaptador de entrada): el controlador del alta, `Program.cs` y qué responde cada pedido. Allí está la tabla de códigos (201, 400, 422, 404, 405) de T-N3.1.3 (en la guía 1).
- [U-N3.4](Guia-1-Preliminar.md#u-n3-4) (guía 1, la autorización por niveles): las políticas y las pruebas de la matriz, que el segundo paso usa.
- La historia HC-2 (dar de alta un tramo) y la matriz nivel × operación se dan hechas en el [Caso de estudio, §3.2](Caso-De-Estudio.md#cde-historias) y [§6](Caso-De-Estudio.md#cde-matriz); escribir historias se aprende en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Se da por sabido: levantar un contenedor con `docker run` y abrir una terminal adentro; se enseña en el complemento de Entorno, U-N6.2 (en el complemento de Entorno).

**Temas.** T-N5.3.1 `WebApplicationFactory` (en la guía completa)

<a id="u-n5-4"></a>
## U-N5.4 Integración contra PostGIS real

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (con la cuenta de la aplicación) · complementario (las demás cuentas, en los Bloques 1 y 2) · opcional (Testcontainers)

**De qué va.** En la guía 1 la base ya pone la fecha de cada escritura del tramo y le cree el autor sólo a la cuenta de la aplicación (T-N2.5.1, en la guía 1), y la API saca ese autor de la sesión (T-N3.6.1, en la guía 1). La guía 1 midió las dos mitades por separado: EJ-N2.11 probó el disparador escribiendo con SQL, con una cuenta del rol de la aplicación y con la de QGIS; EJ-N3.15 probó el autor de la sesión por la API, entrando a la base como `postgres`, el superusuario del contenedor, con el que una parte de lo que la base decide no se ve (T-N3.6.2, en la guía 1). Esta unidad enseña a probar lo que sólo la base sabe (la fecha, el autor y lo que la cuenta no puede hacer) contra PostgreSQL con PostGIS de verdad, con la cuenta con que escribe la aplicación, sobre una base levantada desde cero para las pruebas. Es un paso del incremento I4 (la porción C del compromiso: niveles y autor sin suplantación) y vuelve en los Bloques 1 y 2 (I6 e I7) con las demás cuentas; los incrementos I0 a I7 están en la sección 5 (en el marco de referencia) del marco de referencia.

**Para quién.** Quien escribe o revisa una escritura que llega a la base, en cualquiera de los tres perfiles del Plan de Trabajo de la PPS, porque su definición de terminado (T-N5.6.3, en la guía completa) pide para cada historia que, «si escribe, integración contra PostGIS antes de construir la pantalla», y «fecha y autor en toda escritura» (puntos 3 y 5). Le toca en especial al perfil C, el de acceso y trazabilidad (Marco de referencia, §4). Sirve al alta del bacheo (escenario E2) y a la demostración desde cero (E4), y en los Bloques a la edición desde QGIS (E3). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia (escenarios y contextos).

**Qué deja.** Escribir pruebas que entran a la base con la cuenta de la aplicación y comprueban que la fecha la pone la base, que una modificación no reescribe el autor ni la fecha del alta, y que la cuenta no puede borrar, ni apagar el disparador de la fecha y del autor, ni actuar como la dueña de las tablas; y ver esas pruebas en rojo con dos fallas provocadas: otra cuenta, y la misma cuenta sin su rol. Se comprueba con la evaluación que pide el temario para esta unidad, «contra la base desde cero», y con los puntos 3 y 5 de la definición de terminado.

**Qué hay que saber antes.**
- [U-N5.3](#u-n5-3) (esta guía): la prueba de integración, la variable propia de las pruebas con base y por qué una prueba sin esa variable queda ignorada y no en verde.
- [U-N2.2](Guia-1-Preliminar.md#u-n2-2) (guía 1), con T-N2.2.2 (en la guía 1): qué es una cuenta de la base y un permiso sobre una tabla, y por qué cada vía entra con la suya.
- [U-N2.3](Guia-1-Preliminar.md#u-n2-3) (guía 1): las migraciones y el script de SQL que se genera con ellas.
- [U-N2.4](Guia-1-Preliminar.md#u-n2-4) (guía 1): la semilla y el conjunto de datos de ejemplo.
- [U-N2.5](Guia-1-Preliminar.md#u-n2-5) (guía 1), con T-N2.5.1 (en la guía 1): el disparador que pone la fecha y decide a quién le cree el autor.
- [U-N3.6](Guia-1-Preliminar.md#u-n3-6) (guía 1): el autor desde la sesión y las cuentas separadas.
- U-N6.5 (en el complemento de Entorno) (complemento de Entorno): el sistema desde cero con Compose, sus guiones de inicio y la espera hasta que la base está lista.
- Las historias HC-2 (alta de un tramo), HC-5 (alta de un bacheo) y HC-8 (fecha y autor sin suplantación) se dan hechas en el [Caso de estudio, §3.2](Caso-De-Estudio.md#cde-historias); escribir historias se aprende en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Ejemplo base: EJ-N5.8, las pruebas de escritura contra PostGIS real con la cuenta de la aplicación.** Atraviesa el capítulo: T-N5.4.1 (en la guía completa) usa sus cuentas y lo que la cuenta no puede hacer, T-N5.4.2 (en la guía completa) sus escrituras del tramo y del bacheo, y T-N5.4.3 (en la guía completa) su `compose.yaml` y la variante con Testcontainers.

**EJ-N5.8 (AC, construido, con `SALIDA.md`).** Demuestra lo que sólo la base sabe de la fecha y del autor, probado contra PostgreSQL con PostGIS y con la cuenta con que escribe la aplicación, `tramos_app`: la fecha la pone el reloj de la base aunque quien escribe mande otra; una modificación no reescribe el autor ni la fecha del alta; el bacheo se da de alta colgado de su tramo; la cuenta no puede borrar, ni apagar el disparador, ni actuar como la dueña de las tablas; y un límite: con esa cuenta, la base guarda el autor que le mandan. Las pruebas escriben como la API (con el caso de uso del alta, el interceptor del autor y el contexto de EF Core de EJ-N3.15, sin HTTP) y leen después la fila con SQL. En EJ-N2.11 la cuenta de la aplicación se llamaba `app_tramos`; aquí lleva el nombre del sistema del caso con Compose, `tramos_app` (T-N6.5.1, en el complemento de Entorno). Precondiciones: Docker con Compose; las imágenes `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`; la base dice PostgreSQL 18.7 y PostGIS 3.7.0) y `mcr.microsoft.com/dotnet/sdk:10.0.403` (digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`); el repositorio de guías entero, porque las pruebas usan por su ruta el código de EJ-N3.15 y el conjunto de datos de EJ-N2.12; y un archivo con las claves fuera del clon, copia de `.env.example`. Los paquetes salen del `Directory.Packages.props` de la raíz: NUnit 4.3.2, NUnit3TestAdapter 5.0.0, Microsoft.NET.Test.Sdk 17.14.0, EF Core 10.0.12 con Npgsql.EntityFrameworkCore.PostgreSQL 10.0.3 (por EJ-N3.15) y Testcontainers.PostgreSql 4.17.0 (sólo la variante opcional). Corrió con Docker 29.10.1 y Compose v5.8.1. Resultado esperado, medido: con `tramos_app`, 10 de 10 en verde y la variante opcional ignorada (`Skipped`) (paso 5 de su `SALIDA.md`); con la cuenta de administración, 5 de 10 en rojo (paso 7c); con `tramos_app` sin su rol, 5 de 10 en rojo (paso 8). Dónde: `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/`, con su `SALIDA.md` (corrida del 2026-12-09); el código de EJ-N3.15 y los datos de EJ-N2.12, en la revisión `aa7a889`.

No es una copia de la cadena de la guía 1. De dónde sale cada pieza:

| Pieza | De dónde |
| --- | --- |
| El código que escribe: dominio, caso de uso del alta, contexto, interceptor del autor | EJ-N3.15, referenciado por ruta relativa desde el proyecto de pruebas, sin copiarlo |
| El esquema: tablas, permisos del rol `tramos_aplicacion` sin `DELETE`, disparador `TR_Tramos_Trazabilidad` | `db/esquema.sql`, el script de las tres migraciones de EJ-N3.15 (Inicial, Bacheos y Trazabilidad), generado con `dotnet ef` sobre una copia (`db/generar-esquema.sh`, en T-N5.4.3 [en la guía completa]) |
| Las cuentas: `tramos_duenio`, dueña de las tablas, y `tramos_app`, la de la aplicación, dentro del rol `tramos_aplicacion` | `db/20-cuentas.sh` (T-N5.4.3, en la guía completa) |
| Las zonas y las rutas | El conjunto de datos de ejemplo, `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/sql/datos.sql`, montado por su ruta |
| La imagen de la base | `postgis/postgis:18-3.7`, la misma del sistema del caso con Compose (U-N6.5, en el complemento de Entorno) |

La integración ID-1, el sistema del caso desde cero, parte de un paso anterior de la cadena, que todavía no tiene las columnas de fecha y autor; las suma en su incremento de identidad, I4.

La carpeta:

```text
EJ-N5.8-PostGIS-Cuenta-App/
├── compose.yaml                  la base y el contenedor de las pruebas (T-N5.4.3)
├── .env.example                  las variables; la copia con las claves va fuera del clon
├── .gitignore
├── EJ-N5.8-PostGIS-Cuenta-App.slnx
├── db/
│   ├── 20-cuentas.sh             las cuentas y los roles (T-N5.4.3)
│   ├── 30-esquema.sh             el esquema, aplicado como la dueña (T-N5.4.3)
│   ├── esquema.sql               el script de las migraciones de EJ-N3.15
│   └── generar-esquema.sh        cómo se vuelve a generar (T-N5.4.3)
├── pruebas/
│   ├── cuentas-y-permisos.sql    lo que la base dice de sus cuentas (T-N5.4.1)
│   └── sin-el-rol.sql            la falla provocada 2 (T-N5.4.2)
└── tests/EJ-N5.8.Tramos.PostGIS.Tests/
    ├── EJ-N5.8.Tramos.PostGIS.Tests.csproj, AutorFijo.cs, BaseDeLaPrueba.cs (T-N5.4.1)
    ├── LoQueLaCuentaDeLaAppNoPuedeTests.cs (T-N5.4.1)
    ├── EscriturasConLaCuentaDeLaAppTests.cs (T-N5.4.2)
    └── ConTestcontainers/BaseDeUnSoloUsoTests.cs (T-N5.4.3)
```

**Cómo se corre**, desde la carpeta del ejemplo. Primero se copia `.env.example` fuera del clon, por ejemplo a `../../../../pruebas.env` (al lado de la carpeta del repositorio), y se completan las tres claves. Después:

```bash
docker compose --env-file ../../../../pruebas.env up -d --wait db     # la base: vacía, con cuentas, esquema y datos
docker compose --env-file ../../../../pruebas.env exec -T db psql -U postgres -d tramos < pruebas/cuentas-y-permisos.sql
docker compose --env-file ../../../../pruebas.env run --rm pruebas    # las pruebas, con la cuenta tramos_app
docker compose --env-file ../../../../pruebas.env down -v             # todo abajo, también el volumen
```

La cuenta de la aplicación no borra, así que las pruebas no limpian lo que escriben: cada corrida empieza con una base nueva y termina con `down -v` (T-N5.4.3, en la guía completa). Los contenedores y volúmenes de las salidas que siguen llevan el nombre del proyecto de Compose de esa corrida, `guias-g2a-n58-…`; en tu corrida llevan el tuyo. En los extractos, `[…]` marca líneas omitidas; la salida entera está en `SALIDA.md`.

**Temas.** T-N5.4.1 Por qué base real (en la guía completa) · T-N5.4.2 Casos del Plan por alcance (en la guía completa) · T-N5.4.3 Aislar la base (en la guía completa)

<a id="u-n5-5"></a>
## U-N5.5 E2E y componentes

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: opcional (el Plan de Trabajo de la PPS no nombra las pruebas de punta a punta; la unidad va completa en la guía)

**De qué va.** El alta de un tramo ya tiene una prueba de su regla ([U-N5.2](#u-n5-2)) y otra de su endpoint ([U-N5.3](#u-n5-3)), y la pantalla de alta de la guía 1 tiene pruebas que la dibujan sin navegador. Falta lo que sólo se ve con un navegador real contra la aplicación levantada: que la persona de carga, haciendo lo que hace, termine con el tramo registrado. Este capítulo enseña ese nivel, la prueba **de punta a punta** (E2E, del inglés *end to end*), cómo se vuelve estable en Blazor Server, y sus dos vecinos: la prueba de componente con bUnit, más barata, y la del cliente móvil, donde no hay navegador.

**Para quién.** El practicante (perfiles A, B y C) que construyó el panel de la guía 1 y tiene que demostrar que la pantalla cumple lo que promete, en el alta del tramo (escenario E1) y con los dos clientes del contexto C2: el web, Blazor Server, y el móvil, MAUI, que en el caso es la captura sin conexión (E5, extensión opcional). Los escenarios y contextos están definidos en el marco de referencia (MR §2 y §3). También sirve a quien lee la guía 7: su capítulo de pruebas aplica T-N5.5.3 (en la guía completa) a la app de campo.

**Qué deja.** Escribir un caso E2E de una promesa del alta del tramo, con localizadores que no dependen del diseño y esperas por condición, y decidir qué parte de una pantalla se prueba con bUnit y qué parte necesita el navegador. Se comprueba con la evaluación que el temario fija para la unidad: el caso falla si la promesa no se cumple, y se lo vio fallar una vez ([U-N5.2](#u-n5-2), la falla provocada). No ejercita un punto de la definición de terminado (T-N5.6.3, en la guía completa) del Plan, que no pide pruebas de punta a punta: por eso la marca es opcional.

**Qué hay que saber antes.**
- [U-N5.3](#u-n5-3) (esta guía, integración en proceso): la prueba que entra por el código; la E2E se define contra ella.
- [U-N4.1](Guia-1-Preliminar.md#u-n4-1) (guía 1, «Página Interactive Server»): el modo Interactive Server y el **circuito**, la conexión en tiempo real entre el navegador y el servidor. Aquí no se vuelve a explicar.
- [U-N4.2](Guia-1-Preliminar.md#u-n4-2) (guía 1, «Flujo e inventario de estados»): el flujo del alta del tramo (EJ-N4.10) y su tabla de estados, de donde salen las promesas que se prueban.
- T-N5.2.2 (en la guía completa) (esta guía): qué es un **doble** de prueba, el objeto que ocupa el lugar de uno real.
- La historia HC-2, «Dar de alta un tramo con su superficie», con sus criterios: se da hecha en el [Caso de estudio, §3.2](Caso-De-Estudio.md#cde-historias); se aprende a escribirla en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Correr un contenedor con Docker: U-N6.2 (en el complemento de Entorno) (complemento de Entorno).

**Versiones y entorno de todo el capítulo.** Se dan una vez; las secciones las nombran en forma corta. Las del laboratorio público Lab-E2E.WebBlazor, en su proyecto de pruebas; la fecha es la de publicación en nuget.org.

| Paquete o imagen | Versión | Publicada | Dónde se usa |
| --- | --- | --- | --- |
| Microsoft.Playwright.NUnit | 1.62.0 | 2026-08-11 | E2E web (T-N5.5.1 [en la guía completa], T-N5.5.4 [en la guía completa]) |
| bunit | 2.15.2 | 2026-11-10 | Componentes (T-N5.5.2, en la guía completa) |
| NUnit | 4.3.2 | 2024-12-28 | Todas |
| NUnit3TestAdapter | 5.0.0 | 2025-02-07 | Todas |
| NUnit.Analyzers | 4.7.0 | 2025-04-01 | Todas |
| Microsoft.NET.Test.Sdk | 17.14.0 | 2025-05-20 | Todas |
| coverlet.collector | 6.0.4 | 2025-01-19 | E2E web |
| Appium.WebDriver | 8.0.0 | 2025-05-31 | Móvil (T-N5.5.3, en la guía completa) |
| `mcr.microsoft.com/dotnet/sdk` | 10.0.403 | — | Corridas de este capítulo (EJ-N5.4, EJ-N5.11) |
| `mcr.microsoft.com/playwright` | `v1.62.1-noble` | — | El navegador del laboratorio, de la guía 1 y de EJ-N5.11 |
| `postgis/postgis` | `18-3.7` | — | La base de EJ-N5.11 |
| `playwright` (paquete de npm) | 1.62.0 | — | El servidor del navegador de EJ-N5.11 |

Hay versiones más nuevas (Microsoft.Playwright.NUnit 1.65.2, NUnit 5.0.0, Appium.WebDriver 9.1.0); el capítulo fija las del laboratorio porque son las que produjeron las salidas que cita, y una versión nueva entra sólo con una corrida que la pruebe.

**Fuentes que el capítulo nombra por sigla.** Todas son públicas. `LE` es el laboratorio Lab-E2E.WebBlazor, una aplicación Blazor Server con SQLite y sus pruebas; se cita en dos revisiones: `59399ba`, la del clon que usan las guías, y `1f02f40`, la de su rama principal, que suma las pruebas de componentes. `E2G` es la guía E2E de ese laboratorio, «Pruebas E2E en .NET con Playwright — guía para empezar» (`Beginner-Guide.md`), con su serie del método, de `E2E-00` a `E2E-04`; `PAN`, `TUA` y `PIP` son tres guías del mismo conjunto: el panorama de pruebas automatizadas, la de unitarias y arquitectura, y la de pruebas de interfaz por pantalla. Las cuatro viven en el repositorio Lab-Documentos, revisión `82b2fe1`. Las rutas completas están en la parte 7 de cada sección.

**Temas.** T-N5.5.1 E2E con Playwright (en la guía completa) · T-N5.5.4 Escribir y estabilizar un caso E2E en Blazor Server (en la guía completa) · T-N5.5.2 Componentes con bUnit (en la guía completa) · T-N5.5.3 Móvil (C2) (en la guía completa)

El orden no es el de los números: T-N5.5.4 (en la guía completa) va después de T-N5.5.1 (en la guía completa) porque profundiza el mismo caso, y bUnit y el móvil cierran como contraste.

<a id="u-n5-6"></a>
## U-N5.6 Del criterio al caso; terminado

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (T-N5.6.2, complementario)

**De qué va.** Las historias del caso llegan con sus criterios de aceptación escritos: el alta de un tramo (HC-2) trae seis y el alta de un bacheo (HC-5), cuatro ([Caso de estudio, §3.2](Caso-De-Estudio.md#cde-historias)). Las pruebas de la guía 1 que ejercitan esas dos altas pasan todas. ¿Alcanza con eso para decir que las dos historias están hechas? Este capítulo responde que no, y lo muestra con una corrida: pone cada criterio al lado de las pruebas que lo verifican, encuentra cuatro criterios que esas pruebas miraban sólo a medias, escribe los casos que faltaban, arma el informe de aceptación desde los resultados y recorre los seis puntos de la definición de terminado del Plan de Trabajo de la PPS. Al final, las dos historias quedan aceptadas y todavía no terminadas, y el capítulo dice por qué.

**Para quién.** El practicante que tiene que cerrar el compromiso, de cualquiera de los tres perfiles del Plan (A, B y C, los del Marco de referencia, §4). El Plan reparte las pruebas entre «los tres, cada uno sobre su porción», con el perfil B «como referente de pruebas». Sirve en dos escenarios del marco (Marco de referencia, §2): E2, el alta de un bacheo sobre un tramo que ya existe, y E7, el paso del problema a las tareas del equipo, que pregunta «con qué criterio de terminado» se construye. De los contextos del marco (§3), lo cambia sobre todo C1, el método: con el tradicional los criterios salen de la historia, y con SDD, de la especificación. C3, el alcance (el compromiso frente a los Bloques), y C4, la superficie del tramo, aparecen en filas puntuales de las tablas. Le sirve también a quien lee la guía 3, cuyo capítulo de pruebas aplica este capítulo sin repetirlo.

**Qué deja.** La matriz criterio → caso de una historia, con lo que cada prueba cubre del criterio y lo que le falta; los casos que faltaban, vistos en rojo; la lista de terminado con su evidencia, punto por punto; y el informe de aceptación generado desde una corrida, con cada prueba vinculada a su historia. Se comprueba con la matriz criterio → caso del alta del bacheo, demostrada ante un compañero, y con la parte de aceptación del «informe de pruebas de aceptación y de usabilidad» que pide el Plan. Ejercita el punto 1 de la definición de terminado y la aceptación del compromiso.

**Qué hay que saber antes.**
- [U-N5.1](#u-n5-1) (esta guía, «Qué es una prueba y sus tipos»): la pregunta de una prueba y su nivel. Aquí cada prueba declara su nivel.
- Para leer el código de la parte 4 de T-N5.6.1 (en la guía completa): T-N5.3.1 (en la guía completa) (esta guía), donde se presenta entero `ApiConBase.cs`, la clase de la que heredan las pruebas de la API.
- Las historias HC-2, HC-5 y HC-8 se dan hechas en `Caso-De-Estudio.md` ([§3.2](Caso-De-Estudio.md#cde-historias)); se aprende a escribirlas, con sus criterios «dado, cuando, entonces», en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3) ([T-N7.3.4](Guia-3-Preliminar.md#t-n7-3-4)).
- El código que se prueba es EJ-N4.11, el alta de un bacheo de la guía 1, que se presenta en T-N4.3.1 (en la guía 1). No hace falta haberlo escrito: alcanza con saber que trae la API del alta del tramo y la del bacheo, con sus pruebas.

**Temas.** T-N5.6.1 Criterio y caso (en la guía completa) · T-N5.6.2 Del requerimiento al caso (en la guía completa) · T-N5.6.3 Definición de terminado (en la guía completa) · T-N5.6.4 Aceptación del compromiso (en la guía completa)

<a id="u-n5-7"></a>
## U-N5.7 Plan, usabilidad y defectos

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**De qué va.** Los capítulos anteriores de esta guía enseñan a comprobar algo: una regla, un endpoint, una escritura en la base, un criterio de aceptación. Este capítulo trata lo que rodea a esas pruebas y que ninguna de ellas dice sola. Primero, qué se decidió no comprobar, quién aceptó ese riesgo y cuándo se puede decir que la prueba terminó: es el plan de pruebas. Después, si una persona de carga puede dar de alta un tramo y un bacheo sin ayuda, y dónde queda lo que se le trabó: la prueba de usabilidad breve y el registro de defectos. Por último, cómo se escriben las tres métricas de calidad que pide el Plan de Trabajo de la PPS de modo que una prueba o una medición pueda decir «no cumple», sin que la guía les invente el valor. La pregunta que abre el capítulo es la del plan: ¿qué decidimos no probar, y quién lo firmó? Un aviso de vocabulario: «el Plan de Trabajo», con mayúscula, es el de la PPS; «el plan de pruebas», con minúscula, es el documento de T-N5.7.1 (en la guía completa).

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan de Trabajo (A, B y C, los del Marco de referencia, §4). La tarea 8 del Plan reparte las pruebas entre «los tres, cada uno sobre su porción», con el perfil B «como referente de pruebas». Una porción es la parte del compromiso (el alcance de 60 horas de la PPS) que demuestra un incremento: la A es el tramo, la B el bacheo y la C los niveles de usuario con el autor (Marco de referencia, §5). La tarea 4 pide las métricas de calidad. Sirve en tres escenarios del marco (Marco de referencia, §2): E1, el alta de un tramo; E2, el alta de un bacheo sobre un tramo que existe, que son las dos partes de la tarea de la prueba de usabilidad; y E4, la demostración en otra computadora con contenedores desde cero, donde el plan dice qué se corre y las métricas piden «pruebas en verde en cada integración». De los contextos del marco (§3), lo cambia sólo C1, el método: con el tradicional el plan se escribe con la lista de historias y se ejecuta al cierre; con SDD, sale de la especificación. La sesión con una persona es igual en los dos.

**Qué deja.** Un plan de pruebas de una página para una porción del compromiso, con sus exclusiones firmadas y su criterio de salida escrito antes de probar; el guion de una sesión de usabilidad, el registro de defectos que deja y el apartado de usabilidad del informe; y las tres métricas de calidad escritas en forma verificable, con la dirección de dependencias vigilada por una prueba que se vio fallar. Se comprueba con lo que la unidad pide como evaluación, «plan de una página y registro», y con la parte de usabilidad del «informe de pruebas de aceptación y de usabilidad» que la tarea 8 entrega junto con el «registro de defectos». Ejercita el punto 1 de la definición de terminado (la aceptación demostrada) y la revisión cruzada de la tarea 8, cuyo rastro es el registro.

**Qué hay que saber antes.**
- [U-N5.6](#u-n5-6) (esta guía, «Del criterio al caso; terminado»): la matriz criterio → caso, el informe de aceptación y la definición de terminado. El plan usa ese informe como criterio de salida, y cada defecto se traza a un criterio de esa matriz (EJ-N5.9).
- [U-N4.7](Guia-1-Preliminar.md#u-n4-7) (guía 1, «Usabilidad breve y accesibilidad»): cómo se conduce la prueba de una tarea, qué cuenta como «sin ayuda», la tasa de éxito y la revisión heurística, con el ejemplo EJ-N4.14. Aquí no se vuelve a explicar.
- [T-N5.1.2](#t-n5-1-2) y [T-N5.1.4](#t-n5-1-4) (esta guía): los niveles de prueba y la capa donde se responde cada pregunta. El plan reparte el trabajo por nivel.
- Para T-N5.7.3 (en la guía completa): [U-N1.6](Guia-1-Preliminar.md#u-n1-6) (guía 1), la tabla de referencias entre capas y la prueba por capa de EJ-N1.11.
- Las historias HC-2 (alta del tramo) y HC-5 (alta del bacheo), con sus criterios «dado, cuando, entonces», se dan hechas en `Caso-De-Estudio.md` ([§3.2](Caso-De-Estudio.md#cde-historias)); se aprende a escribirlas en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Temas.** T-N5.7.1 Plan de pruebas (en la guía completa) · T-N5.7.2 Usabilidad breve (en la guía completa) · T-N5.7.3 Requisitos no funcionales (en la guía completa)

<a id="u-n5-8"></a>
## U-N5.8 Prueba en CI y como verificación de la spec

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: opcional (la parte de CI, condicionado: CI si se provee) · sin fuente en el Plan (la parte de la spec, que se aplica en la guía 5)

**De qué va.** Hasta aquí cada suite de pruebas se corrió por su lado (las unitarias del tramo con `dotnet test` en T-N5.2.1 [en la guía completa], las que piden base con su `compose.yaml` en [U-N5.4](#u-n5-4)), y el complemento de Entorno puso las pruebas con base en un guion, `ci.sh`, que una máquina corre en cada PR (pull request, el pedido de integrar una rama) y cuyo código de salida dice verde o rojo (U-N6.6, en el complemento de Entorno). Esta unidad decide para el caso **qué** corre ese paso de pruebas: cuáles suites entran, cuáles quedan afuera y cómo se separan sin tocar el guion. Y enseña a no aceptar una prueba, en especial una generada con IA, sin haberla visto en rojo.

**La spec, en una línea.** El título nombra una segunda parte, la prueba «como verificación de la spec»: una spec (especificación) es el documento con que el desarrollo guiado por especificaciones (SDD, la línea C) dice qué tiene que hacer una funcionalidad, con criterios que se pueden comprobar; trazar cada criterio a su prueba se hace en la guía 5, U-N8.4 (en la guía 5), y aquí queda sólo su anuncio.

**Para quién.** Quien integra cambios en la rama común y quiere que la CI (integración continua) diga lo mismo que diría correr todas las pruebas a mano. En el Plan de Trabajo de la PPS le toca al perfil B, el referente de pruebas, y a quien arma la CI, el perfil A. Sirve al escenario E4, la demostración en otra computadora con contenedores desde cero; los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia (escenarios y contextos). En la línea C (contexto C1), la segunda sección se aplica a cada prueba que genera el asistente.

**Qué deja.** Decidir qué suites corre el paso de pruebas de la CI y cuáles deja afuera; escribirlo en una solución de suites y en un archivo de Compose que se suma al guion de U-N6.6 (en el complemento de Entorno) sin cambiarlo; y ver ese paso en rojo por una regla rota a propósito, con el nombre de la prueba que la encontró. Se comprueba con la evaluación que pide el temario para esta unidad, «pipeline en rojo y en verde», reproduciendo las corridas de EJ-N5.12. Ejercita el punto 4 de la definición de terminado (T-N5.6.3, en la guía completa) del Plan, «revisada (…), integrada, y el sistema levanta desde cero», y lo que pide su tarea 4: «pruebas en verde en cada integración».

**Qué hay que saber antes.**
- [U-N5.4](#u-n5-4) (esta guía): EJ-N5.8, sus pruebas con `[Category("Base")]`, su `compose.yaml` y la variable propia de las pruebas con base, `ConnectionStrings__TramosPruebas`.
- T-N5.2.1 (en la guía completa) (esta guía): EJ-N5.7, la unitaria del tramo incompleto y la falla vista.
- [U-N5.3](#u-n5-3) (esta guía): por qué una prueba con base sin su variable queda ignorada (`Skipped`) y no en rojo.
- U-N6.6 (en el complemento de Entorno) (complemento de Entorno), con T-N6.6.1 (en el complemento de Entorno) (el guion `ci.sh`, su código de salida y la protección de la rama) y T-N6.6.2 (en el complemento de Entorno) (el workflow `ci.yml` y su filtro de rutas). El pipeline es de ese capítulo; éste decide qué corre en él.
- [T-N1.1.2](Guia-1-Preliminar.md#t-n1-1-2) (guía 1): qué es una solución y cómo nombra a sus proyectos.
- Para la parte de la spec, U-N8.4 (en la guía 5) (guía 5), que se lee después.

**Ejemplo base: EJ-N5.12, las suites que corre la CI.** Atraviesa el capítulo: T-N5.8.1 (en la guía completa) usa su solución de suites, su archivo de Compose y su corrida en verde; T-N5.8.2 (en la guía completa), su rojo provocado.
- **Estado:** AC. La parte de CI está construida y corrida en el equipo el 2026-12-09: un verde, un rojo provocado y una corrida de sólo unitarias. La corrida en GitHub se captura con la publicación del repositorio de guías. La parte de la matriz (criterio de la spec → prueba), compartida con EJ-N8.9: está en EJ-N8.9 (AC, guía 5), corrido el 2026-12-09, y se presenta en U-N8.4 (en la guía 5).
- **Qué demuestra:** que un solo paso de pruebas corre dos suites, las unitarias (sin base) y las que piden PostgreSQL con PostGIS; que las separa la categoría de NUnit, no el guion; y que una regla rota a propósito deja el paso en rojo con el nombre de la prueba que la encontró, mientras la otra suite sigue en verde.
- **Precondiciones:** Docker con Compose; no hace falta .NET en el equipo, porque compila y prueba el contenedor del SDK. Acceso a Docker Hub, a mcr.microsoft.com y a nuget.org la primera vez; unos 4 GB de memoria libres. El repositorio de guías entero: EJ-N5.12 no tiene código propio, nombra por su ruta los proyectos de pruebas de EJ-N5.7 y de EJ-N5.8 y usa el `ci.sh` de EJ-N6.15.
- **Resultado esperado:** sin cambios, 10 pruebas con base y 2 unitarias en verde, `CI: VERDE` y código 0; con la regla rota, `Un_tramo_sin_codigo_esta_incompleto` en rojo y la otra unitaria en verde, `CI: ROJO en el paso 4 (pruebas)` y código 4; sólo unitarias, 2 en verde y código 0.
- **Dónde:** `Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/` del repositorio de guías, con `README.md`, `EJ-N5.12-Suites-En-CI.slnx`, `compose.suites.yaml` y `SALIDA.md` (corridas del 2026-12-09 y del 2026-12-10).
- **Las corridas:** las que muestra este capítulo son las del 2026-12-10 (`SALIDA.md` §5), con EJ-N5.7 de dos pruebas (T-N5.2.1, en la guía completa). Las del 2026-12-09 (§1 a §3) quedan en `SALIDA.md` como lo que pasó: EJ-N5.7 tenía entonces una tercera prueba, `Un_tramo_sin_codigo_no_tiene_ruta`, que pasaba siempre, y T-N5.8.2 (en la guía completa) usa ese rojo para mostrar un falso verde.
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

**Temas.** T-N5.8.1 Suites en el pipeline (en la guía completa) · T-N5.8.2 Pruebas generadas con IA (en la guía completa)
