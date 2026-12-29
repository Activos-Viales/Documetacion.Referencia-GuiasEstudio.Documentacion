<a id="u-n1-0"></a>
## U-N1.0 El C# que el proyecto exige

Marca PPS: esencial

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**Qué es.** El Plan de Trabajo de la PPS fija el lenguaje del proyecto: «C# sobre .NET 10, versión de soporte extendido (seguridad hasta el 14/11/2028), de código abierto» (Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma»). Fija el lenguaje, pero no dice cuánto C# hace falta. Esta unidad lo dice: lista el C# que aparece en los ejemplos de esta parte de la guía, en el orden en que se leen, con su línea en el código del alta del tramo, que la guía construye de [U-N1.1](#u-n1-1) a [U-N1.5](#u-n1-5), y enseña lo que no se enseña en otro lado. De interfaces, `record`, constructores privados y `async`/`await`, aquí va la pregunta y la línea; el desarrollo está en [T-N1.1.3](#t-n1-1-3), donde la arquitectura los usa.

**Para quién.** El practicante de cualquier perfil (A, B o C) que va a leer y escribir el código del alta del tramo (escenario E1, contexto C3; los escenarios E1 a E7 y los contextos C1 a C5 están en el [marco de referencia](#mr-escenarios)<!-- etapa 6 -->). Conviene leerla desde el inicio, en paralelo con la guía 3, porque el caso la ubica en I0 ([incrementos](#mr-incrementos)).

**Qué deja.** Una ficha propia con cada rasgo de C# del inventario marcado como «lo leo», «lo escribo» o «me falta», y dos pruebas escritas a mano sobre una copia del código del tramo. Se comprueba con la prueba de identificación de cada concepto: dada una línea del código del tramo, decir qué rasgo del lenguaje usa y qué problema resuelve (temario de las guías)<!-- etapa 6: ART §5.1.2, evaluación de U-N1.0: «identificación; resto A CONSTRUIR» -->.

**Qué hay que saber antes.** Ninguna unidad del temario. Se da por sabido el C# básico que supone la guía de arquitectura de Lab-Documentos: «qué es una clase, un método y una propiedad, y cómo se ejecuta un comando en una terminal» (en adelante, `ARQ`)<!-- etapa 6: ARQ:L55 -->. Ninguna unidad del temario enseña C# desde cero. Para quien empieza de cero, Microsoft propone empezar por sus tutoriales: «**New to developing software?** Start with the Get started tutorials» ([*Nullable reference types*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types), consultado el 2026-12-09; enlace a [*Get started*](https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/tutorials/)).

**Qué versión del lenguaje.** C# 14. El repositorio de guías no fija `LangVersion`, así que cada proyecto usa la versión que corresponde a su marco, `net10.0`: «the default version aligns with the project's target framework (`TFM`)» ([*Configure language version*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version), consultado el 2026-12-09), y «C# 14 is supported on **.NET 10**» ([*What's new in C# 14*](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14), consultado el 2026-12-09). Si un tutorial muestra algo que no compila aquí, mirá primero para qué versión está escrito.

**Temas.** [T-N1.0.1 Inventario](#t-n1-0-1) · [T-N1.0.2 Material](#t-n1-0-2)

<a id="t-n1-0-1"></a>
### T-N1.0.1 Inventario

Marca PPS: esencial · Escenarios: E1, E2, E3, E7 · Ejemplos: los de N1, como lectura, en el orden de la guía; las líneas del tramo, de EJ-N1.12 y EJ-N1.13 (AC, con `SALIDA.md`; ver [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5))

#### 1. Resumen ejecutivo

**Qué se aprende.** A saber, antes de empezar, qué C# vas a tener que leer y escribir en esta guía, dónde aparece cada rasgo por primera vez y qué sección lo enseña.

**Qué se necesita.** C# básico: clase, método y propiedad.

El temario de stack .NET que recibió el proyecto pide nueve rasgos del lenguaje: programación orientada a objetos; clases, interfaces, estructuras y enumeraciones; genéricos y colecciones; delegados, eventos y lambdas; LINQ; `Task`, `async` y `await`; excepciones; métodos de extensión; y records y patrones modernos. La lista no dice cuáles usa el caso, ni en qué orden. Esta sección los cruza con el código de los ejemplos de la guía, en el orden en que se leen, y con el código del alta del tramo, que ya está construido, compilado y probado en el repositorio de guías. Así cada rasgo deja de ser un ítem de programa y pasa a tener una línea concreta donde mirarlo. Con la tabla de la parte 4 armás tu ficha y ves qué te falta.

#### 2. Definición

**Pregunta: la de cada concepto, en [T-N1.0.2](#t-n1-0-2).** Este tema no tiene una pregunta propia: el temario lo marca «sin pregunta propia» y deja que el material la construya concepto por concepto (el temario de las guías)<!-- etapa 6: ART §5.1.2, fila T-N1.0.1 -->.

**Respuesta: el inventario es la lista de los rasgos de C# que usa el código del caso, cada uno con la línea donde aparece por primera vez y la sección que lo enseña.**

Resuelve no tener que estudiar todo C# antes de empezar: alcanza con lo que el código del caso usa, en el orden en que lo usa. **Qué no es:** un curso de C#. No enseña el lenguaje desde cero (ver «Qué hay que saber antes»), y tampoco es el temario de stack completo: un rasgo de esa lista que no aparece en el código del caso queda anotado como «no aparece», y no se estudia ahora. Tampoco es la arquitectura: que `Tramo` tenga un constructor privado es una decisión de diseño que enseña [T-N1.1.3](#t-n1-1-3), aunque use un rasgo del lenguaje.

**Cómo se midió.** Se buscó cada rasgo con `grep` (2026-12-09) en dos lugares:
- los archivos `.cs` de los ejemplos de N1 del repositorio de guías, en el orden de lectura de la guía: EJ-N1.17 (U-N1.9), EJ-N1.21 (U-N1.10), EJ-N1.11 (U-N1.2), EJ-N1.14 (U-N1.3), EJ-N1.22 (U-N1.10), EJ-N1.12 (U-N1.4), EJ-N1.13 (U-N1.5) y EJ-N1.15 (U-N1.7);
- el código de los ejemplos existentes que lo tienen: EJ-N1.2 y EJ-N1.3, de Lab-Documentos (revisión `19fa5b9`), y el `DependencyInjection.cs` de EJ-N1.7, de Lab-E2E.WebBlazor (revisión `59399ba`).

Los demás ejemplos existentes de N1 son capturas de una salida, sin código que buscar. EJ-N1.8 se usa como contraste de las dependencias entre proyectos, no se lee línea por línea, y no se midió. Para los rasgos que no aparecen en N1, la búsqueda siguió por la cadena del tramo (EJ-N2.7 y EJ-N3.3). Lo que cuenta la tabla es esa búsqueda, no una opinión.

```mermaid
flowchart LR
  A["Rasgos de C#<br/>(temario de stack)"] --> B["Ejemplos de N1<br/>en orden de lectura"]
  B --> F["Línea en el código<br/>del alta del tramo"]
  F --> C["T-N1.1.3<br/>interfaces, record,<br/>constructor privado, async,<br/>con sus preguntas"]
  F --> D["T-N1.0.2<br/>el resto, y un adelanto<br/>de los cuatro de T-N1.1.3"]
  A -.->|no aparece| E["se reconoce<br/>cuando aparezca"]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El inventario sale del código del alta del tramo: cada rasgo tiene su línea en `Tramo.cs`, `CodigoDeTramo.cs` o el caso de uso. En I0 se lee ese código; en I1 y en I2 se escribe ([incrementos](#mr-incrementos)) | — |
| E2 | El alta del bacheo usa el mismo lenguaje sobre otro objeto, y no suma rasgos a la tabla. Se midió con `grep` en EJ-N2.14 (`…Domain/Bacheo.cs` y `EstadoDeBacheo.cs`, revisión `883da15`): clase, método `static`, constructor privado (`Bacheo.cs:L30`), `throw` (`L36`), `enum` y `Tramo?` (`L19`), todos ya en la tabla | — |
| E3 | El tramo que llega desde QGIS no suma código C#: su huella en el lenguaje es el `CodigoDeTramo?`, que está en la tabla (fila «Tipos que admiten `null`») y que [T-N1.0.2](#t-n1-0-2) explica | — |
| E7 | Antes de escribir código, el equipo mira las fichas y estima cuánto C# le falta para la lista de tareas | C3: el tiempo de estudio entra en la estimación del compromiso |
| E4 a E6 · No aplica | E4 levanta en otra computadora el mismo código, y el lenguaje no cambia; E5 y E6 son extensiones fuera del compromiso | — |

En C1 hay una diferencia (C1 es el método; las [líneas](#mr-lineas) B y C, el tradicional y SDD). Con la línea B, el practicante escribe cada línea de código. Con la línea C, una parte del código la escribe un asistente a partir de la especificación, y el practicante tiene que leerla igual para revisarla: el inventario es el mismo, y cambia la proporción de «lo leo» frente a «lo escribo» (criterio de esta guía).

#### 4. Ejemplos concretos

Este tema no tiene un ejemplo propio. Usa como lectura el código de los ejemplos de N1 (ver «Cómo se midió»), y toma la línea de cada rasgo en el código del tramo de dos ejemplos de la cadena, que ya se construyeron y se corrieron con el SDK 10.0.403:

**EJ-N1.12 (AC, con `SALIDA.md`; ver [U-N1.4](#u-n1-4)).** El tramo con sus reglas. Su corrida dio 25 pruebas en verde.
**EJ-N1.13 (AC, con `SALIDA.md`; ver [U-N1.5](#u-n1-5)).** El caso de uso del alta. Su corrida dio 32 pruebas en verde y 0 avisos del compilador.

Dónde: `Ejemplos/01-Clean/` del repositorio de guías. EJ-N1.11, EJ-N1.12 y EJ-N1.13 están en la revisión `aa7a889`, cada uno con su `SALIDA.md`. Las líneas de EJ-N1.14, EJ-N1.17, EJ-N1.21 y EJ-N1.22 son de la revisión `264647b`. En la columna «En el código del tramo», las rutas son relativas a `EJ-N1.13-Alta-De-Tramo/`, salvo donde se indica.

EJ-N1.17 es el alta escrita al modo clásico, que [U-N1.9](#u-n1-9) usa como contraste. Ahí aparece primero casi todo el C# de la tabla, así que conviene armar la ficha antes de leerlo.

| Rasgo (temario de stack) | Dónde aparece primero, en orden de lectura | En el código del tramo | Qué unidad lo necesita | Dónde se enseña |
| --- | --- | --- | --- | --- |
| Clase y propiedad | U-N1.9, EJ-N1.17, `Models/Tramo.cs:L11`, `L13` | `src/…Domain/Tramo.cs:L7` (`public class Tramo`), `L18` | [U-N1.9](#u-n1-9) y todas las que siguen | se da por sabido |
| Herencia | U-N1.9, EJ-N1.17, `Data/TramosContext.cs:L9` (`: DbContext(options)`) | `src/…Domain/DomainException.cs:L4` (`: Exception`), `L6` | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| `override` y `sealed` | `override`: U-N1.9, EJ-N1.17, `TramosContext.cs:L14`; `sealed`: U-N1.3, EJ-N1.14, `…Domain/CodigoDeTramo.cs:L9` | `CodigoDeTramo.cs:L39`, `L9` | [U-N1.9](#u-n1-9), [U-N1.3](#u-n1-3) | [T-N1.0.2](#t-n1-0-2) |
| Constructor primario (fuera de la lista del temario) | U-N1.9, EJ-N1.17, `Services/TramoService.cs:L10` | no lo usa: `AltaDeTramoHandler.cs:L15` es un constructor común | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2), con la herencia |
| Miembros `static` y `const` | U-N1.9, EJ-N1.17, `tests/…/BaseDePrueba.cs:L14`; en la cadena, U-N1.2, EJ-N1.11, `…Domain/Capa.cs:L7`, `L9` | `Tramo.cs:L34`, `L46` | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| Interfaces | U-N1.10, EJ-N1.2, `Conceptos-DI/Paso1/Program.cs:L9`; en el código del tramo, U-N1.3, EJ-N1.14 (una copia de EJ-N1.13, fuera de la cadena), `…Domain/ITramoRepository.cs:L8` | `src/…Domain/ITramoRepository.cs:L8` | [U-N1.10](#u-n1-10) | pregunta en [T-N1.0.2](#t-n1-0-2); desarrollo en [T-N1.1.3](#t-n1-1-3) |
| Estructuras (`struct`) propias | no aparecen (0 archivos) | — | — | se reconocen cuando aparezcan |
| Enumeraciones | U-N1.3, EJ-N1.14, `…Domain/Superficie.cs:L7` | `src/…Domain/Superficie.cs:L7` | [U-N1.3](#u-n1-3) | [T-N1.0.2](#t-n1-0-2) |
| Genéricos y colecciones | U-N1.9, EJ-N1.17, `TramoService.cs:L38` (`Task<List<Tramo>>`) | `ITramoRepository.cs:L10` (`Task<Tramo?>`); `tests/…Application.Tests/FakeTramoRepository.cs:L11` (`List<Tramo>`) | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| Lambdas | U-N1.9, EJ-N1.17, `Program.cs:L8` (`o => o.UseNpgsql(…)`) | `FakeTramoRepository.cs:L14` (`t => t.Id == id`) | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| Delegados y eventos propios | no aparecen (0 archivos) | — | — | se reconocen cuando aparezcan |
| LINQ | U-N1.9, EJ-N1.17, `TramoService.cs:L38` (`OrderBy`) y `L22` (`AnyAsync`, la versión de EF Core) | `src/…Domain/CodigoDeTramo.cs:L29` (`All`); `FakeTramoRepository.cs:L14`, `L17` | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| `Task`, `async` y `await` | U-N1.9, EJ-N1.17, `TramoService.cs:L12`, `L22`; en la cadena, U-N1.2, EJ-N1.11, `…WebAPI.Tests/SuperficieTests.cs:L12`, `L14` | `src/…Application/AltaDeTramo/AltaDeTramoHandler.cs:L22`, `L28` | [U-N1.9](#u-n1-9) | pregunta en [T-N1.0.2](#t-n1-0-2); desarrollo en [T-N1.1.3](#t-n1-1-3) |
| Excepciones: lanzar | U-N1.9, EJ-N1.17, `TramoService.cs:L17` (`throw new InvalidOperationException(…)`) | `Tramo.cs:L53` (`throw new DomainException(…)`) | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2); cuándo conviene, [T-N1.4.4](#t-n1-4-4) |
| Excepciones: atrapar | U-N1.9, EJ-N1.17, `Pages/Tramos/Alta.cshtml.cs:L24-L28` | no aparece en N1; en la cadena, primero en EJ-N3.3, `TramosController.cs:L44` | [U-N1.9](#u-n1-9); en la cadena, [U-N3.1](#u-n3-1)<!-- etapa 6 --> | [T-N1.0.2](#t-n1-0-2) |
| Métodos de extensión: usarlos | U-N1.9, EJ-N1.17, `TramoService.cs:L38` (`OrderBy` es uno) | `FakeTramoRepository.cs:L14` (`FirstOrDefault` es uno) | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| Métodos de extensión: escribirlos | U-N1.3, EJ-N1.14, `…Infrastructure/DependencyInjection.cs:L14` | no aparece en N1; en la cadena, primero en EJ-N2.7, `src/…Infrastructure/DependencyInjection.cs:L17` | [U-N1.3](#u-n1-3); para qué sirve, [T-N1.10.4](#t-n1-10-4) | [T-N1.0.2](#t-n1-0-2) |
| `record` | U-N1.10, EJ-N1.21 (versión 1), `Tramos.cs:L5` | `CodigoDeTramo.cs:L9`; `AltaDeTramoCommand.cs:L6` | [U-N1.10](#u-n1-10) | pregunta en [T-N1.0.2](#t-n1-0-2); desarrollo en [T-N1.1.3](#t-n1-1-3) |
| Constructor privado | U-N1.3, EJ-N1.14, `…Domain/Tramo.cs:L40` | `Tramo.cs:L40` | [U-N1.3](#u-n1-3) | pregunta en [T-N1.0.2](#t-n1-0-2); desarrollo en [T-N1.1.3](#t-n1-1-3) |
| Tipos que admiten `null` y el patrón `is null` | U-N1.9, EJ-N1.17, `Models/Tramo.cs:L37` (`string?`) | `Tramo.cs:L16` (`CodigoDeTramo?`), `L28` | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |
| Rangos y expresiones de colección | U-N1.9, EJ-N1.17, `TramoService.cs:L19` (`[..6]`); `Pages/Tramos/Index.cshtml.cs:L13` (`= []`) | `CodigoDeTramo.cs:L16` (`Valor[..6]`), `L11` (`["RN", "RH", "RI"]`) | [U-N1.9](#u-n1-9) | [T-N1.0.2](#t-n1-0-2) |

Los «no aparece» son el resultado de la búsqueda, no un juicio: `struct`, `event` y `delegate` dieron 0 archivos en todo el código medido. En la cadena del tramo, `catch` y `this I…` (la marca de un método de extensión escrito a mano) tampoco aparecen en N1: llegan en EJ-N3.3 y EJ-N2.7. Fuera de la cadena, el lector los ve antes, en EJ-N1.17 y en EJ-N1.14.

#### 5. Preguntas guía

- ¿Qué concepto de C# necesita la unidad que sigue, y en qué línea del código del tramo lo vas a ver?
  - *Pista:* la tabla de [T-N1.0.1, parte 4](#t-n1-0-1), columnas «Qué unidad lo necesita» y «En el código del tramo».
- En `Tramo.cs`, ¿qué parte es del lenguaje y qué parte es de la arquitectura?
  - *Pista:* el «Qué no es» de [T-N1.0.1, parte 2](#t-n1-0-1); el constructor privado, en [T-N1.1.3, parte 2](#t-n1-1-3).
- Te pasan una línea con un rasgo que la tabla marca «no aparece». ¿Cómo decidís si lo estudiás ahora o cuando aparezca?
  - *Pista:* el párrafo que sigue a la tabla de [T-N1.0.1, parte 4](#t-n1-0-1) y el «Qué no es» de la parte 2.
- ¿Cuándo no aplica? Cuando ya escribís C# con todos estos rasgos. Entonces la tabla te sirve sólo como mapa de dónde está cada cosa en el código del caso.
  - *Pista:* la ficha de [T-N1.0.1, parte 7](#t-n1-0-1): un «lo escribo» en cada fila.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Antes de empezar estudio todo C#» | «Estudio los rasgos de la tabla, en el orden en que aparecen en el código del tramo» |
| La ficha dice «LINQ: lo sé» | La ficha dice «LINQ: leo `Guardados.Any(t => t.Codigo == codigo)` y sé qué devuelve» |
| Marcar un rasgo «no aparece» porque no lo conocés | Marcarlo «no aparece» porque la búsqueda en el código dio 0 |

**Antipatrones.** Confundir el lenguaje con la arquitectura y estudiar Clean como si fuera sintaxis. Copiar el temario de stack como lista de tareas sin mirar el código. Saltear la ficha y descubrir en [U-N1.9](#u-n1-9), con EJ-N1.17 abierto, que `async`, las lambdas y el `catch` eran nuevos.

**Puntos clave.**
- El inventario sale del código del caso, no de un índice de C#.
- Cada rasgo tiene la línea donde aparece primero, una línea en el código del tramo y una sección dueña.
- De interfaces, `record`, constructor privado y `async`, [T-N1.0.2](#t-n1-0-2) da la pregunta y [T-N1.1.3](#t-n1-1-3) el desarrollo; el resto se enseña entero en [T-N1.0.2](#t-n1-0-2).

#### 7. Anexo

Plantilla comentada de la ficha propia. Va en tus notas, no en el repositorio del caso:

| Rasgo | Lo leo / lo escribo / me falta | Línea donde lo comprobé | Pregunta que me hice |
| --- | --- | --- | --- |
| LINQ | lo leo | `FakeTramoRepository.cs:L17` | ¿Qué devuelve `Any` si la lista está vacía? |

| Campo | Pregunta que lo completa |
| --- | --- |
| Rasgo | ¿Qué fila de la tabla de la parte 4 estoy evaluando? |
| Lo leo / lo escribo / me falta | ¿Puedo explicar esa línea? ¿Podría escribir una parecida sin copiarla? |
| Línea donde lo comprobé | ¿En qué archivo y línea del código del tramo lo miré? |
| Pregunta que me hice | ¿Qué duda me quedó, para llevarla a [T-N1.0.2](#t-n1-0-2) o a la sección dueña? |

**Lista de verificación.**
- [ ] La ficha tiene una fila por cada rasgo de la tabla de la parte 4.
- [ ] Cada «lo leo» tiene la línea donde lo comprobaste.
- [ ] Cada «me falta» tiene la sección donde se enseña.

**Fuentes.**
- Repositorio de guías, revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/`, `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` y `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, con sus `SALIDA.md`; `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/` (revisión `aa7a889`), `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (revisión `883da15`) y `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/` (revisión `b2428a1`), para los rasgos que aparecen después.
- Repositorio de guías, revisión `264647b`: `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/`, `EJ-N1.15-ADR-Capas/`, `EJ-N1.17-Alta-Esquema-Clasico/`, `EJ-N1.21-Arranque-Tres-Versiones/` y `EJ-N1.22-Errores-De-Arranque/`.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (`ARQ`), §0.2; `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Conceptos-DI/` (EJ-N1.2) y `…/MyProject/src/Backend/MyProject.WebAPI/Program.cs` (EJ-N1.3).
- Lab-E2E.WebBlazor (repositorio público), revisión `59399ba`: `src/MovilidadUrbana.ApiWeb/Application/DependencyInjection.cs` y `src/MovilidadUrbana.MAUI/Application/DependencyInjection.cs` (EJ-N1.7).

<a id="t-n1-0-2"></a>
### T-N1.0.2 Material

Marca PPS: esencial · Escenarios: E1, E2, E3 · Ejemplos: ninguno propio; se lee EJ-N1.12 y EJ-N1.13 (ver [T-N1.0.1](#t-n1-0-1)), una línea de EJ-N1.17 para el constructor primario, y una regla del enum se apoya en la captura V08 de Lab-Documentos (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** Los rasgos de C# del inventario que ninguna otra sección enseña: excepciones, herencia, miembros `static`, enumeraciones, genéricos, lambdas, LINQ, tipos que admiten `null` y métodos de extensión. Cada uno se aprende sobre su línea en el código del tramo. De los cuatro que desarrolla [T-N1.1.3](#t-n1-1-3) (interfaz, `record`, constructor privado y `async`), aquí va la pregunta que responden y su línea.

**Qué se necesita.** La ficha de [T-N1.0.1](#t-n1-0-1) y una copia de `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/` para los ejercicios.

Cada rasgo responde una necesidad del código del tramo: rechazar un dato inválido, limitar un valor a unos pocos nombres, preguntarle algo a una lista o decir que un dato puede faltar. Por eso cada concepto abre con esa necesidad, en forma de pregunta, y no con la sintaxis. La sintaxis se ve en las líneas del código real, que compila y pasa sus pruebas. Al final, dos ejercicios cortos para escribir a mano.

#### 2. Definición

Las preguntas de esta parte son las que el temario dejó para que las construyera el material (el temario de las guías)<!-- etapa 6: ART §5.1.2, filas T-N1.0.1 y T-N1.0.2 -->. Para sus cuatro rasgos, [T-N1.1.3](#t-n1-1-3) arma las suyas, con otras palabras. Siguen el recorrido de un alta por el código del tramo: `Tramo.Crear` corta con una excepción, que es una clase heredada; usa un valor fijo y un método de la clase; rechaza una superficie que no existe; el repositorio falso guarda los tramos en una lista y les pregunta con lambdas y LINQ; el código del tramo puede faltar; y el arranque suma la infraestructura con un método de extensión. Al final van las cuatro preguntas cuyo desarrollo está en [T-N1.1.3](#t-n1-1-3).

**¿Cómo corta un método lo que está haciendo, en el medio, y obliga a quien lo llamó a enterarse de que no pudo cumplir, aunque no mire lo que el método devuelve?**

**Respuesta: lanza una excepción con `throw`; la del caso es `DomainException`.**

`Tramo.Crear` no puede devolver un tramo con el destino antes del origen, así que corta con `throw new DomainException("…")` (`Tramo.cs:L58-L59`). La excepción viaja hacia arriba hasta que alguien la atrapa con `try … catch`. En la cadena del tramo, eso pasa recién en la API, que la traduce a una respuesta HTTP (EJ-N3.3, `TramosController.cs:L44`; [U-N3.1](#u-n3-1)<!-- etapa 6 -->). La guía de arquitectura la define así: «Tipo de excepción propio (`DomainException`) que señala que una operación violaría una regla del negocio, para distinguirla de un error técnico» (`ARQ`<!-- etapa 6: ARQ:L549 -->). **Qué no es:** devolver un resultado que diga «no se pudo». Eso también avisa, pero no corta nada, y quien llama puede no mirarlo: EJ-N1.21 lo hace así, con `ResultadoDelAlta(Tramo? Tramo, string? Error)` (versión 1, `Tramos.cs:L9`). Cuándo conviene cada camino lo decide [T-N1.4.4](#t-n1-4-4). Tampoco es un error de compilación. El programa compila, y la excepción aparece al correr. Cuando en EJ-N1.13 se quitó la regla del código repetido, la prueba falló con `Expected: <Tramos.Domain.DomainException> But was: null` (`SALIDA.md`, paso 3): esperaba la excepción y no llegó.

**¿Cómo se escribe una clase que es otra ya existente, con nombre propio, sin copiar su código?**

**Respuesta: con herencia: `class Hija : Madre`. `override` cambia un método heredado, y `sealed` cierra la clase para que nadie herede de ella.**

`public class DomainException : Exception` (`DomainException.cs:L4`) dice que `DomainException` es una `Exception` con nombre propio, y `: base(message)` le pasa el mensaje al constructor de la clase de la que hereda (`L6`): «When you declare an instance constructor in a derived class, you can call a constructor of a base class. To do that, use the `base` keyword» ([*Instance constructors*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/instance-constructors)). `CodigoDeTramo` cambia el `ToString` que todo tipo hereda: `public override string ToString() => Valor;` (`CodigoDeTramo.cs:L39`). Microsoft: «Use the `override` modifier to extend or modify the abstract or virtual implementation of an inherited method» ([*override*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/override)). Y el mismo tipo se declara `sealed` (`L9`): «it prevents other classes from inheriting from that class» ([*sealed*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/sealed)). En [U-N1.9](#u-n1-9) vas a ver la herencia antes que en el tramo, junto con un **constructor primario**: `public class TramosContext(DbContextOptions<TramosContext> options) : DbContext(options)` (EJ-N1.17, `Data/TramosContext.cs:L9`). Los parámetros van entre paréntesis después del nombre de la clase («You place any parameters in parentheses following the type name»), y se pueden pasar a la clase madre («They can be passed to a base constructor», misma página de *Instance constructors*). El código del tramo usa el constructor común (`AltaDeTramoHandler.cs:L15`). **Qué no es:** implementar una interfaz. Se escribe con los mismos dos puntos, `class FakeTramoRepository : ITramoRepository` (`FakeTramoRepository.cs:L9`), pero no hereda código: sólo promete cumplir un contrato (pregunta más abajo; desarrollo en [T-N1.1.3](#t-n1-1-3)).

**¿Qué dato o qué método pertenece a la clase misma y no a cada tramo que se crea con ella?**

**Respuesta: el miembro `static`, o `const` si es un valor fijo que se conoce al compilar.**

`Tramo.ProgresivaMaximaKm` vale `999_999.999m` para todos los tramos (`Tramo.cs:L34`; el `_` separa miles para leer mejor, y la `m` dice que es `decimal`). `Tramo.Crear` es un método `static`: se llama sobre la clase, `Tramo.Crear(…)`, porque todavía no hay un tramo al que pedírselo (`L46`). **Qué no es:** un dato de cada objeto. `Codigo` y `Superficie` cambian de un tramo a otro y no son `static`.

**¿Cómo se limita un dato a unos pocos valores con nombre, para escribir `Superficie.Pavimentada` y no un número o un texto suelto?**

**Respuesta: con una enumeración, `enum`.**

`Superficie` tiene dos valores, `Pavimentada = 1` y `NoPavimentada = 2` (`Superficie.cs:L7-L12`). Con eso, un nombre mal escrito, como `Superficie.Pavimentda`, no compila: `error CS0117: 'Superficie' does not contain a definition for 'Pavimentda'` (`EJ-N1.13-Alta-De-Tramo/SALIDA-Ejercicios-CSharp.md`, paso 5). **Qué no es:** un conjunto cerrado. Un número cualquiera se convierte en `enum` sin error: en el laboratorio de Lab-Documentos, «`(EstadoProducto)99` compila y no lanza: ToString() = '99', IsDefined = False» (captura `V08-enum-y-valor.txt`, SDK 10.0.400; `ARQ`<!-- etapa 6: ARQ:L993 -->). Por eso `Tramo.Crear` pregunta `Enum.IsDefined(superficie)` antes de aceptar el valor (`Tramo.cs:L52`), y `Superficie` empieza en 1: el valor por omisión de un `enum` es 0, y así 0 quiere decir «nadie eligió» (`Superficie.cs:L9-L10`). La prueba `Crear_sin_elegir_la_superficie_se_rechaza` lo comprueba, y está entre las 21 de Domain que pasaron en EJ-N1.12 (`SALIDA.md`). Tampoco es el catálogo de la base, que guarda valores con código estable y se enseña en [U-N2.4](#u-n2-4)<!-- etapa 6 -->.

**¿Cómo se escribe una lista que sólo acepta tramos, o una tarea que al terminar entrega un `Guid`, sin inventar un tipo distinto para cada clase?**

**Respuesta: con un tipo genérico, que recibe entre `<` y `>` el tipo con que trabaja: `List<Tramo>`, `Task<Guid>`.**

`List<T>` es una colección que crece, y `T` es el lugar del tipo. `List<Tramo>` sólo acepta tramos (`FakeTramoRepository.cs:L11`), y el compilador lo controla: «The compiler enforces type safety. You can't accidentally add a `string` to a `List<int>`» ([*Generic types and methods*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics)). `Task<Tramo?>` es una tarea que entrega un tramo, o nada (`ITramoRepository.cs:L10`; el `?` se explica más abajo, y `Task` en [T-N1.1.3](#t-n1-1-3)). **Qué no es:** una clase nueva por cada tipo. `List<Tramo>` y `List<CodigoDeTramo>` son la misma `List<T>` con distinto argumento.

**¿Cómo se le pasa a un método una condición corta, para que la pruebe con cada elemento, sin escribir aparte un método con nombre?**

**Respuesta: con una expresión lambda, por ejemplo `t => t.Id == id`.**

Microsoft la define así: «Use a *lambda expression* to create an anonymous function. Use the lambda declaration operator `=>` to separate the lambda's parameter list from its body» ([*Lambda expressions*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions)). En `Guardados.FirstOrDefault(t => t.Id == id)`, `t` es cada tramo de la lista y lo que sigue a `=>` es la condición (`FakeTramoRepository.cs:L14`). La lambda se convierte en un **delegado**, un tipo que representa un método: «If it returns a value, convert it to one of the `Func` delegate types» (misma página). **Qué no es:** el nombre de un método que ya existe. `All(char.IsAsciiDigit)` (`CodigoDeTramo.cs:L29`) responde la misma pregunta sin lambda, porque la condición ya tiene nombre. Tampoco es el `=>` de `public decimal LongitudKm => ProgresivaDestinoKm - ProgresivaOrigenKm;` (`Tramo.cs:L26`). Esa flecha no recibe ningún elemento: es una propiedad que se calcula cada vez que se lee, escrita en una línea. Eventos y delegados propios no aparecen en el código de esta guía ([T-N1.0.1](#t-n1-0-1)).

**¿Cómo se le pregunta algo a una colección entera (si hay alguno así, cuál es el primero así, si todos cumplen) sin escribir el bucle?**

**Respuesta: con los operadores de consulta de LINQ, como `Any`, `FirstOrDefault` y `All`.**

`Guardados.Any(t => t.Codigo == codigo)` responde si ya hay un tramo con ese código (`FakeTramoRepository.cs:L17`). `limpio[2..].All(char.IsAsciiDigit)` responde si todos los caracteres después del prefijo son dígitos (`CodigoDeTramo.cs:L29`). Son métodos de extensión que se suman a toda colección: «The most common extension members are the LINQ standard query operators that add query functionality to the existing […] `IEnumerable<T>` types» ([*Extension members*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/extension-methods)). **Qué no es:** SQL, ni una consulta a la base. En el repositorio falso, `Any` recorre una lista en memoria. Con EF Core, la misma lambda puede llegar a la base como un árbol de expresión, que el proveedor traduce: cuando se llama a `Queryable.Select`, «the parameter type is an expression tree type» ([*Lambda expressions*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions)). Eso se ve en [U-N2.1](#u-n2-1)<!-- etapa 6 -->. Tampoco es LINQ todo lo que se llama igual. `Prefijos.Contains(limpio[..2])` (`CodigoDeTramo.cs:L28`) parece el `Contains` de LINQ, pero `Prefijos` es un arreglo (`L11`), y en C# 14 un arreglo puede tomar otro método: Microsoft muestra `array.Contains(num)` con el comentario «binds to MemoryExtensions.Contains», porque «span-based methods like the ones from the `System.MemoryExtensions` class bind in more scenarios» ([*Breaking change: C# 14 overload resolution with span parameters*](https://learn.microsoft.com/en-us/dotnet/core/compatibility/core-libraries/10.0/csharp-overload-resolution)). La línea 28 del caso toma ese método y no el de LINQ: en el `.dll` compilado, `CodigoDeTramo.Crear` llama a `System.MemoryExtensions::Contains<…>`, y la línea 29, a `System.Linq.Enumerable::All<…>` (`EJ-N1.13-Alta-De-Tramo/SALIDA-Ejercicios-CSharp.md`, paso 6). La misma página advierte que, dentro de un árbol de expresión, ese enlace puede causar «runtime exceptions when compiled with interpretation», y eso importa en [U-N2.1](#u-n2-1)<!-- etapa 6 -->, cuando EF Core traduce una consulta con un arreglo.

**¿Cómo dice el código que un dato puede faltar, y cómo se pregunta si falta?**

**Respuesta: con `?` después del tipo (`CodigoDeTramo?`) y con el patrón `is null`.**

Un tramo cargado desde QGIS puede no tener código, así que `Codigo` es `CodigoDeTramo?` (`Tramo.cs:L12-L16`), y `EstaIncompleto => Codigo is null` pregunta si falta (`L28`). Con `<Nullable>enable</Nullable>` en el proyecto (`EJ-N1.13.Tramos.Domain.csproj:L8`), el compilador avisa cuando el código usa sin preguntar un valor que puede faltar. El build de EJ-N1.13 dio 0 avisos (`SALIDA.md`, paso 1). **Qué no es:** una validación al correr. «The runtime behavior of your program is unchanged. Nullable reference types are entirely a compile-time feature» ([*Nullable reference types*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types)). Si venís de React con TypeScript, la misma página lo compara con `strictNullChecks`: «C# uses static analysis and warning diagnostics instead of a separate type». Tampoco es una cadena vacía: `""` no es `null`, y por eso `CodigoDeTramo.Crear` pregunta las dos cosas con `string.IsNullOrWhiteSpace` (`CodigoDeTramo.cs:L23`). Dos patrones más del mismo archivo: `Valor[..6]` toma los seis primeros caracteres, que son la ruta (`L16`), y `["RN", "RH", "RI"]` es una expresión de colección, «the `[1, 2, 3]` literal syntax» (misma página), que arma el arreglo de prefijos (`L11`).

**¿Cómo se le suma un método a un tipo que no escribiste, para llamarlo con un punto como si fuera suyo?**

**Respuesta: con un método de extensión, un método `static` cuyo primer parámetro lleva `this`.**

«Extension members enable you to "add" methods to existing types without creating a new derived type, recompiling, or otherwise modifying the original type», y antes de C# 14 se declaran agregando «the `this` modifier to the first parameter of a static method» ([*Extension members*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/extension-methods)). Desde C# 14 hay una segunda forma, que vas a ver en la documentación: «Beginning with C# 14, there are two syntaxes», y la nueva agrupa los miembros en un bloque `extension(…) { … }` (misma página; [*What's new in C# 14*](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14)). El código de esta guía usa la primera, con `this`. Ya los usás con LINQ. En la guía, el primero escrito a mano aparece en [U-N1.3](#u-n1-3): `public static IServiceCollection AddInfrastructure(this IServiceCollection services)` (EJ-N1.14, `…Infrastructure/DependencyInjection.cs:L14`). En la cadena del tramo llega con EJ-N2.7: `public static IServiceCollection AddInfrastructure(this IServiceCollection services, string? cadenaDeConexion)` (`DependencyInjection.cs:L17`). Gracias a él, `Program.cs` puede escribir `services.AddInfrastructure(…)`. Para qué sirve eso se ve en [T-N1.10.4](#t-n1-10-4). Para verlos hace falta el `using` de su espacio de nombres: «Extension methods are only in scope when you explicitly import the namespace into your source code with a `using` directive» (misma página). **Qué no es:** herencia, ni un cambio del tipo original. Tampoco reemplaza un método que el tipo ya tiene: «extension members always have lower priority than instance (or static) members defined in the type itself» (misma página).

Las cuatro preguntas que siguen son de los rasgos que desarrolla [T-N1.1.3](#t-n1-1-3), que allá las formula con sus palabras. Aquí van la pregunta y la línea del caso; la respuesta, el «qué no es», la definición con su fuente oficial y el desarrollo están allá.

**¿Cómo pide una parte del código algo que necesita (guardar un tramo, saber si un código ya existe) sin nombrar quién lo hace ni cómo?**

`public interface ITramoRepository` (`ITramoRepository.cs:L8`) declara tres métodos sin cuerpo, y `FakeTramoRepository` los escribe para las pruebas (`FakeTramoRepository.cs:L9`).

**¿Cómo se escribe un valor que vale por lo que dice y no por dónde está guardado, de modo que dos códigos `RN99990020` cuenten como el mismo?**

`public sealed record CodigoDeTramo` (`CodigoDeTramo.cs:L9`); también el pedido del alta, `AltaDeTramoCommand` (`AltaDeTramoCommand.cs:L6`).

**¿Cómo se impide que alguien arme un tramo con `new` y se saltee las reglas?**

`private Tramo() { }` (`Tramo.cs:L40`), y el único camino es `Tramo.Crear` (`L46`).

**¿Cómo espera un método una respuesta que tarda, como la de una base, sin dejar el programa parado mientras tanto?**

`public async Task<Guid> Handle(…)` (`AltaDeTramoHandler.cs:L22`) espera con `await` la respuesta del puerto de rutas (`L28`).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Cada concepto se aprende sobre una línea del alta del tramo: el `enum` de la superficie, la excepción del dato inválido, el `?` del código que falta | C4: la superficie es un `enum`, y su valor 0 «sin elegir» se rechaza en el dominio |
| E2 | El bacheo valida sus valores de catálogo con los mismos rasgos: excepción y conjunto de valores | Que el bacheo use un `enum` o una tabla de catálogo lo decide [U-N2.4](#u-n2-4)<!-- etapa 6 -->, no este tema |
| E3 | El tramo sin código que llega desde QGIS es la razón del `CodigoDeTramo?` | C5: el dato parcial no es un error del programa; `EstaIncompleto` lo dice |
| E4 a E7 · No aplica | El lenguaje no cambia al levantar en otra computadora (E4), en las extensiones fuera del compromiso (E5, E6) ni al armar la lista de tareas, que no tiene código (E7) | — |

En C1, con la línea C, el asistente puede escribir `(Superficie)0` o un `List<object>` sin que nada falle al compilar. Leer con las preguntas de la parte 2 es lo que permite rechazarlo en la revisión (criterio de esta guía).

#### 4. Ejemplos concretos

Este tema no tiene un ejemplo con id: el material de C# es A CONSTRUIR y no tiene carpeta propia en el repositorio de guías. Las líneas de la parte 2 son del código de EJ-N1.12 y EJ-N1.13 (ver [T-N1.0.1](#t-n1-0-1), parte 4), que se construyó y se corrió. Lo que sigue son dos ejercicios para escribir a mano sobre una copia de `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`. Las dos pruebas se corrieron tal como están, sobre esa copia, y pasan junto con las 21 que ya tenía el proyecto (`EJ-N1.13-Alta-De-Tramo/SALIDA-Ejercicios-CSharp.md`, paso 3). El criterio para darlas por buenas es tuyo: `dotnet test` tiene que quedar en verde con tu prueba nueva incluida. Cada prueba lleva `[Test]`, un **atributo**: una marca entre corchetes que NUnit, la biblioteca de pruebas del caso, usa para encontrarla. El caso fija NUnit 4.3.2 (`Directory.Packages.props`), publicada en nuget.org el 2024-12-28 ([NUnit 4.3.2](https://www.nuget.org/packages/NUnit/4.3.2); la estable vigente es la 5.0.0, un salto de versión mayor que el caso no adoptó).

La copia y las corridas, como las hizo la salida (pasos 0 y 3), desde la raíz del repositorio de guías y con el SDK de `global.json`. La copia lleva `global.json` y `Directory.Packages.props`, de donde salen la versión del SDK y las de los paquetes:

```bash
mkdir -p /tmp/w/Ejemplos/01-Clean && cp global.json Directory.Packages.props /tmp/w/ \
  && cp -r Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo /tmp/w/Ejemplos/01-Clean/
cd /tmp/w/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo
dotnet test tests/EJ-N1.13.Tramos.Domain.Tests          # antes de escribir: 21 en verde
# con los dos archivos escritos: 23 en verde, cada una con su nombre
dotnet test tests/EJ-N1.13.Tramos.Domain.Tests --logger "console;verbosity=normal"
```

**Ejercicio 1: excepción.** Escribí una prueba que pida un tramo con el destino igual al origen y lea el motivo de la excepción. Precondición: la copia compila y sus pruebas pasan.

```csharp
// tests/EJ-N1.13.Tramos.Domain.Tests/ExcepcionTests.cs
namespace Tramos.Domain.Tests;

public class ExcepcionTests
{
    [Test]
    public void La_excepcion_trae_el_motivo()
    {
        var error = Assert.Throws<DomainException>(
            () => Tramo.Crear(null, Superficie.Pavimentada, 5m, 5m));

        Assert.That(error!.Message, Does.Contain("mayor que la de origen"));
    }
}
```

El texto que busca la prueba sale de `Tramo.cs:L59`. El `!` le dice al compilador que `error` no es `null` en ese punto, y la página de Microsoft pide usarlo poco: «Use `!` sparingly» ([*Nullable reference types*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types)). `Assert.Throws` corre el código que le pasás para «verify that it throws a particular exception», y si la excepción llega, la devuelve: «returns an Exception, rather than void, if the Assert is successful»; además pide ese tipo exacto: «Assert.Throws requires that exact type to be thrown» ([NUnit, *Assert.Throws*](https://docs.nunit.org/articles/nunit/writing-tests/assertions/classic-assertions/Assert.Throws.html)). Qué pasa si la excepción no llega lo muestra una corrida del caso con su hermana para métodos `async`, `Assert.ThrowsAsync`: la prueba falló con `Expected: <Tramos.Domain.DomainException> But was: null` (EJ-N1.13, `SALIDA.md`, paso 3).

**Ejercicio 2: lambda, LINQ y `null`.** Escribí una prueba que arme una lista con un tramo sin código y otro con código, y cuente los incompletos.

```csharp
// tests/EJ-N1.13.Tramos.Domain.Tests/IncompletosTests.cs
namespace Tramos.Domain.Tests;

public class IncompletosTests
{
    [Test]
    public void Se_cuentan_los_tramos_sin_codigo()
    {
        var tramos = new List<Tramo>
        {
            Tramo.Crear(null, Superficie.Pavimentada, 0m, 3m),
            Tramo.Crear(CodigoDeTramo.Crear("RN99990020"), Superficie.NoPavimentada, 3m, 7.5m),
        };

        Assert.That(tramos.Count(t => t.EstaIncompleto), Is.EqualTo(1));
    }
}
```

El código `RN99990020` y las progresivas son ILUSTRATIVO: los datos de ejemplo del caso. Los dos archivos no llevan `using System.Linq;` ni `using NUnit.Framework;`: los da el proyecto, con `<ImplicitUsings>enable</ImplicitUsings>` y `<Using Include="NUnit.Framework" />` (`EJ-N1.13.Tramos.Domain.Tests.csproj`).

**Falla provocada, para leer el rojo.** En el ejercicio 2, cambiá `Is.EqualTo(1)` por `Is.EqualTo(2)` y corré `dotnet test tests/EJ-N1.13.Tramos.Domain.Tests --filter "FullyQualifiedName~IncompletosTests"`: la prueba tiene que fallar, y el mensaje dice qué esperaba y qué obtuvo (`EJ-N1.13-Alta-De-Tramo/SALIDA-Ejercicios-CSharp.md`, paso 4):

```text
  Failed Se_cuentan_los_tramos_sin_codigo [28 ms]
  Error Message:
     Assert.That(tramos.Count(t => t.EstaIncompleto), Is.EqualTo(2))
  Expected: 2
  But was:  1
```

Dónde: los ejercicios no tienen carpeta propia; su salida es `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA-Ejercicios-CSharp.md` del repositorio de guías. Las líneas citadas son de la revisión `aa7a889`, y la captura del `enum`, de Lab-Documentos `19fa5b9`: `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Variantes/capturas/V08-enum-y-valor.txt` (SDK 10.0.400, 2026-09-21).

#### 5. Preguntas guía

- En `CodigoDeTramo.Crear`, ¿qué línea rechaza un código mal formado, y qué rasgo del lenguaje usa para avisarlo?
  - *Pista:* el primer bloque de [T-N1.0.2, parte 2](#t-n1-0-2); el archivo entero está en [T-N1.1.3, parte 4](#t-n1-1-3).
- Te pasan un `Tramo.Crear(null, (Superficie)7, 0m, 3m)`. ¿Compila? ¿Qué línea de `Tramo.cs` lo frena, y por qué hace falta?
  - *Pista:* el bloque del `enum` en [T-N1.0.2, parte 2](#t-n1-0-2), con su «Qué no es».
- ¿Qué diferencia hay entre el `=>` de `LongitudKm` y el de `t => t.Id == id`?
  - *Pista:* el «Qué no es» del bloque de la lambda, en [T-N1.0.2, parte 2](#t-n1-0-2).
- ¿Cuándo no aplica? Cuando el rasgo no aparece en el código que vas a leer (eventos, delegados y estructuras propias, en esta guía). Se estudia cuando aparezca, con la plantilla del anexo.
  - *Pista:* las filas «no aparecen» de [T-N1.0.1, parte 4](#t-n1-0-1) y la plantilla de [T-N1.0.2, parte 7](#t-n1-0-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Superficie` empieza en 0 y nadie pregunta si el valor existe | Empieza en 1 y `Tramo.Crear` llama a `Enum.IsDefined` |
| `string Codigo` y un `""` para decir «falta» | `CodigoDeTramo? Codigo` y `is null` para preguntarlo |
| Un `foreach` con una bandera para saber si ya existe el código | `Guardados.Any(t => t.Codigo == codigo)` |
| Un `!` en cada línea para callar los avisos | Preguntar `is null` antes de usar el valor |

**Antipatrones.** Atrapar una excepción para no hacer nada con ella. Creer que un `enum` sólo admite sus nombres. Leer el `?` como si validara al correr. Escribir un método de extensión para cambiar un método que el tipo ya tiene, que nunca se va a llamar.

**Puntos clave.**
- Una excepción corta el método y viaja hasta quien la atrape; cuándo usarla lo decide [T-N1.4.4](#t-n1-4-4).
- Un `enum` le pone nombre a un número, pero no lo cierra: hace falta `Enum.IsDefined`.
- Lambda y LINQ le preguntan cosas a una colección sin escribir el bucle.
- El `?` hace que el compilador avise; no frena nada al correr.
- Un método de extensión se llama con un punto, pero es un `static` con `this`.

#### 7. Anexo

Plantilla comentada de la ficha de un concepto. Sirve para un rasgo que todavía no aparece, cuando aparezca:

```markdown
**<¿Qué necesidad del código resuelve, dicha sin el nombre del rasgo?>**

**Respuesta: <el rasgo, en una frase>.**

<La línea del código del caso donde aparece, con archivo y línea.>
**Qué no es:** <el rasgo vecino que se confunde, y por qué no responde la pregunta>.
<La fuente: la página oficial con fecha, o la salida de una corrida.>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Pregunta | ¿Qué problema tenía el código antes de usar el rasgo? ¿La pregunta se entiende sin conocer el nombre? |
| Respuesta | ¿Cómo lo nombra la documentación oficial? |
| Línea del caso | ¿Dónde lo veo en el código del tramo, y en qué revisión? |
| Qué no es | ¿Con qué otro rasgo lo confundiría alguien que recién lo ve? |
| Fuente | ¿Lo dice una página que abrí, con su fecha, o una salida capturada? |

**Lista de verificación.**
- [ ] La pregunta no contiene el nombre del rasgo.
- [ ] La línea citada existe en la revisión que nombrás.
- [ ] El «qué no es» nombra un rasgo vecino.
- [ ] Ninguna salida se escribió sin haberla corrido.

**Fuentes.**
- Microsoft Learn, consultadas el 2026-12-09: [*Lambda expressions*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions); [*Nullable reference types*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types); [*Extension members*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/extension-methods); [*Generic types and methods*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics); [*Instance constructors*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/instance-constructors); [*override*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/override); [*sealed*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/sealed); [*What's new in C# 14*](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14); [*Breaking change: C# 14 overload resolution with span parameters*](https://learn.microsoft.com/en-us/dotnet/core/compatibility/core-libraries/10.0/csharp-overload-resolution).
- NUnit, consultadas el 2026-12-09: [*Assert.Throws*](https://docs.nunit.org/articles/nunit/writing-tests/assertions/classic-assertions/Assert.Throws.html); [NUnit 4.3.2 en nuget.org](https://www.nuget.org/packages/NUnit/4.3.2).
- `ARQ` (Lab-Documentos, revisión `19fa5b9`), L549, L993, L2739 y L2782; del mismo repositorio, `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Variantes/capturas/V08-enum-y-valor.txt`.
- Repositorio de guías, revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/`, `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/` (con sus `SALIDA.md`) y `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`; revisión `b2428a1`: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/`; revisión `73a6603`: `Directory.Packages.props`; revisión `264647b`: `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/`, `EJ-N1.17-Alta-Esquema-Clasico/` y `EJ-N1.21-Arranque-Tres-Versiones/`; y la salida de los ejercicios, `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA-Ejercicios-CSharp.md`.
