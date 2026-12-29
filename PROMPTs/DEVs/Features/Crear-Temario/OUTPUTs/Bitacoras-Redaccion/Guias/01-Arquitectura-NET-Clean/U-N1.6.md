<a id="u-n1-6"></a>
## U-N1.6 Estructura física

Marca PPS: esencial; la prueba de arquitectura, esencial (decisión del temario de las guías)<!-- etapa 6: ART §4.4 -->; [T-N1.6.3](#t-n1-6-3), esencial en la variante de los ejemplos (el panel consume la API)

**Qué es.** El caso de estudio ya tiene sus capas en el papel ([U-N1.2](#u-n1-2)) y sus primeras clases ([U-N1.4](#u-n1-4), [U-N1.5](#u-n1-5)). Esta unidad las lleva al disco: un proyecto por capa, las referencias que cada uno puede tener y lo que pasa cuando alguien agrega una que no debe. El ejemplo vivo es el esqueleto de la guía, EJ-N1.11, el primer paso de la cadena de código que crece de capítulo en capítulo. Que el esqueleto «levanta desde cero» en otra computadora (punto 4 de la definición de terminado) no se evalúa aquí: llega con [U-N6.5](#u-n6-5)<!-- etapa 6 -->, en el complemento de Entorno, después de esta guía.

**Para quién.** El practicante que arma el esqueleto del caso en el incremento I1 (E1, el alta del tramo; C2, el cliente web), y quien revisa un cambio ajeno y tiene que decidir si una referencia nueva se acepta.

**Qué deja.** Leer el árbol de una solución y su tabla de referencias permitidas, decir qué proyecto alcanza a cuál (también por transitividad) y provocar y reconocer una referencia prohibida: la que el compilador frena y la que sólo frena una prueba. Se comprueba reproduciendo los pasos 2, 5, 6 y 7 de la salida de EJ-N1.11 y explicando cada código de salida; es la parte de la arquitectura del punto 4 de la definición de terminado: «revisada (…), integrada, y el sistema levanta desde cero» (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L239 -->.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): hacia dónde apuntan las referencias.
- [U-N1.3](#u-n1-3) (guía 1, «Inversión e inyección»): por qué la WebAPI referencia a Infrastructure sólo para registrar servicios.
- [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5) (guía 1): qué clases van en `Domain` y en `Application`.
- [T-N1.1.2](#t-n1-1-2) (guía 1): proyecto, solución y referencia de proyecto.

**Temas.** [T-N1.6.1 Árbol y referencias permitidas](#t-n1-6-1) · [T-N1.6.2 Carpetas frente a proyectos](#t-n1-6-2) · [T-N1.6.3 `Contracts` y cliente remoto](#t-n1-6-3)

<a id="t-n1-6-1"></a>
### T-N1.6.1 Árbol y referencias permitidas

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.6 (E, SDK 10.0.400) · EJ-N1.11 (AC, con su salida; ver [T-N1.2.1](#t-n1-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer el árbol de carpetas de una solución, a escribir la tabla de qué proyecto puede referenciar a cuál y a explicar por qué un proyecto alcanza los tipos de otro que no referencia.

**Qué se necesita.** La referencia de proyecto ([T-N1.1.2](#t-n1-1-2)) y la regla de dependencia ([T-N1.2.1](#t-n1-2-1)); una terminal con el SDK de `global.json`, o Docker.

En [U-N1.2](#u-n1-2) la regla de dependencia era un dibujo de flechas. Aquí pasa a ser archivos: una carpeta por proyecto, un `.csproj` por carpeta y, en cada `.csproj`, las líneas `<ProjectReference>` que la tabla permite. La tabla es la que se consulta cada vez que alguien quiere sumar una referencia, y por eso vive en un solo lugar. Hay un matiz que sorprende al principio: un proyecto puede usar tipos de otro que no referencia, si los alcanza a través de una referencia que sí tiene. Saberlo evita tomar por violación lo que no lo es.

#### 2. Definición

**¿Qué dice la carpeta de primer nivel de una solución?**

**Respuesta: qué se despliega junto; el árbol de la solución agrupa los proyectos por unidad de despliegue.**

Resuelve dónde buscar cada pieza: en el laboratorio de referencia, `src/Backend/` es lo que se despliega como una unidad, la API; `src/Clients/`, cada cliente, que se despliega por su cuenta; y `src/Contracts/`, el acuerdo entre los dos, que no pertenece a ninguno (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §8.1)<!-- etapa 6: ARQ L2371 y L2395 -->. **Qué no es:** la regla de dependencia. «La regla de dependencia no la dicen las carpetas sino las referencias» (`ARQ`<!-- etapa 6: ARQ:L2371 -->); anidar carpetas por círculos (`src/Backend/Core/Domain/…`) «vuelve a leer la cebolla como contención» (`ARQ` §8.1).

**¿Dónde queda escrito, en un solo lugar, qué proyecto puede apuntar a cuál?**

**Respuesta: en la tabla de referencias permitidas, que da para cada proyecto lo que puede referenciar y lo que no.**

Resuelve la discusión de cada referencia nueva: se mira la tabla, no se opina. En la guía de referencia, «Esta tabla es la única fuente de la regla en la guía; los demás capítulos remiten a ella» (`ARQ`<!-- etapa 6: ARQ:L2411 -->). La de esta guía, con los nombres del caso:

| Proyecto | Puede referenciar | No puede referenciar |
| --- | --- | --- |
| `Tramos.Domain` | nada | todo lo demás |
| `Tramos.Application` | `Domain` | `Infrastructure`, `WebAPI`, `Contracts`, `Panel` |
| `Tramos.Infrastructure` | `Application` (y `Domain`, por transitividad) | `WebAPI`, `Contracts`, `Panel` |
| `Tramos.WebAPI` | `Application`, `Infrastructure` (sólo para registrar servicios), `Contracts` | `Panel` |
| `Tramos.Contracts` | nada | todo lo demás |
| `Tramos.Panel` (cliente remoto) | `Contracts` | `Domain`, `Application`, `Infrastructure`, `WebAPI` |

Sale de `ARQ` §8.3 (L2413-L2421), adaptada al caso en cinco puntos: los proyectos llevan el prefijo `Tramos.`; el cliente remoto es el panel del caso, que consume la API ([T-N1.6.3](#t-n1-6-3)); `Infrastructure` referencia sólo `Application` y alcanza `Domain` por transitividad, como en el código de EJ-N1.11 (`ARQ` admite las dos referencias directas); la WebAPI referencia `Infrastructure` «solo para el contenedor», que aquí se dice «sólo para registrar servicios» ([U-N1.3](#u-n1-3)); y no está la fila del cliente en el mismo proceso, que trata [T-N1.6.3](#t-n1-6-3). **Qué no es:** la lista de `<ProjectReference>` de un proyecto. Esa lista dice lo que el proyecto *tiene*; la tabla dice lo que *puede tener*. Se comparan: lo que aparece en la lista y no en la columna «Puede referenciar» sobra.

**¿Por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo?**

**Respuesta: porque las referencias de proyecto son transitivas: la WebAPI alcanza `Domain` a través de `Application`.**

Resuelve una confusión frecuente: en la tabla, `WebAPI` no tiene a `Domain` en su columna y aun así lo usa. La guía de referencia lo dice así: «las referencias de proyecto son **transitivas**, así que la WebAPI puede usar tipos de `Domain` porque los alcanza a través de `Application`»; en el laboratorio «eso es deseado» (`ARQ`<!-- etapa 6: ARQ:L2407 -->). En EJ-N1.11 se ve medido: la WebAPI no tiene referencia a `Domain` y su ruta `/capas` responde `Domain` igual (parte 4). **Qué no es:** una violación de la regla. La flecha sigue apuntando hacia adentro: lo que llega por transitividad está más adentro que quien lo usa. Si un proyecto no debe ver lo que ven sus referencias, MSBuild permite apagar la transitividad con la propiedad `DisableTransitiveProjectReferences`. La documentación de Microsoft lo dice así: «Set this property to `true` to disable implicit `ProjectReference` items» ([*MSBuild reference for .NET SDK projects*](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/msbuild-props#disabletransitiveprojectreferences), actualizada el 2026-11-19). La guía de referencia aclara que «no se ejercitó en el laboratorio» (`ARQ`<!-- etapa 6: ARQ:L2407 -->), y en esta guía tampoco se corrió.

```mermaid
flowchart LR
  P["Tramos.Panel"] --> K["Tramos.Contracts"]
  W["Tramos.WebAPI"] --> A["Tramos.Application"]
  W --> I["Tramos.Infrastructure"]
  W --> K
  I --> A
  A --> D["Tramos.Domain"]
  W -.->|transitiva| D
```

Las flechas llenas son las `<ProjectReference>` del esqueleto; la punteada es la que la WebAPI recibe sin escribirla. El artefacto que deja esta sección, el esqueleto con su tabla, es el que usa la pregunta siguiente: ¿quién hace cumplir esa tabla, las carpetas o las referencias? ([T-N1.6.2](#t-n1-6-2)).

#### 3. Aplicación por escenario

Los escenarios (E1 a E7) y los contextos (C1 a C5) de estas tablas son los del marco de referencia: [escenarios](#mr-escenarios) y [contextos](#mr-contextos).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo se reparte en el esqueleto: la entidad en `Domain`, el caso de uso en `Application`, el repositorio en `Infrastructure`, el endpoint en `WebAPI` y la pantalla en el panel | C2: el panel es Blazor Interactive Server y es un cliente remoto de la API (C3: en I1 con una entidad de ejemplo; en I2, con el tramo) |
| E2 | El bacheo suma clases a los mismos proyectos; la tabla no cambia | Ninguno: no se agrega un proyecto |
| E4 | El árbol y las referencias viajan en el repositorio: en otra computadora `dotnet build` los sigue sin pasos a mano. La evaluación desde cero es de [U-N6.5](#u-n6-5)<!-- etapa 6 --> | C3: cierre del compromiso (I5) |
| E5 | Fuera del compromiso: una app de captura sin conexión sería otro cliente remoto, en `src/Clients/`, con la misma fila de la tabla que el panel | C2: cliente MAUI |
| E7 | Decidir cuántos proyectos hacen falta antes de crearlos: la escalera de [T-N1.7.1](#t-n1-7-1) | C1: con C, la tabla entra en la especificación como restricción |
| E3, E6 | No aplica: la geometría se corrige desde QGIS contra la base, y la revisión en oficina no agrega proyectos | — |

En C1 no hay diferencia de contenido: con B o con C el árbol y la tabla son los mismos; con C, la tabla se escribe antes del código, en la especificación (el temario de las guías)<!-- etapa 6: ART §5.1.2, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.6 (E).** Demuestra el árbol de una solución con proyectos por unidad de despliegue: lo que lista `dotnet sln list`, las carpetas reales y el archivo `.slnx` con sus *solution folders* (carpetas de la solución, que agrupan proyectos en la vista del editor). Precondiciones: ninguna para leerlo; es una captura del laboratorio de referencia, no se vuelve a correr. Resultado registrado: ocho proyectos (`src/Backend/` con Domain, Application, Infrastructure y WebAPI; `src/Clients/` con ConsoleClient; `src/Contracts/`; `tests/Backend/` con dos de pruebas), el mismo orden en las carpetas del disco y en los `<Folder>` del `.slnx`, código de salida 0. Dónde: en el repositorio público Lab-Documentos, la captura `L23-estructura.txt` del laboratorio de la guía de arquitectura, [`Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L23-estructura.txt`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L23-estructura.txt) (revisión `19fa5b9`; el archivo cambió por última vez en `203ebd7`; SDK 10.0.400, 2026-09-18; consultada el 2026-12-09).

**EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1)).** De este ejemplo, esta sección usa dos pasos: las referencias de cada proyecto y la transitividad. Dónde: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` del repositorio de guías, revisión `aa7a889`, pasos 2 y 4 (SDK 10.0.403, 2026-12-09). El árbol es más simple que el de EJ-N1.6: todo en `src/` y `tests/`, porque el esqueleto todavía no despliega nada por separado; la regla no cambia, porque no la dicen las carpetas.

Las referencias, tal como las lista el paso 2 de la salida (se muestra la línea de cada proyecto; la salida completa está en `SALIDA.md`):

```text
$ dotnet list src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference
There are no Project to Project references in project src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj.
$ dotnet list src/EJ-N1.11.Tramos.Application/EJ-N1.11.Tramos.Application.csproj reference
../EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj
$ dotnet list src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj reference
../EJ-N1.11.Tramos.Application/EJ-N1.11.Tramos.Application.csproj
$ dotnet list src/EJ-N1.11.Tramos.WebAPI/EJ-N1.11.Tramos.WebAPI.csproj reference
../EJ-N1.11.Tramos.Application/EJ-N1.11.Tramos.Application.csproj
../EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj
../EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj
$ dotnet list src/EJ-N1.11.Tramos.Panel/EJ-N1.11.Tramos.Panel.csproj reference
../EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj
```

`Contracts` tampoco tiene referencias. Cada línea coincide con la columna «Puede referenciar» de la tabla de la parte 2.

La transitividad, en el archivo que se escribe a mano. Cada capa tiene una sola clase, `Capa`, con una constante `Nombre` («Domain», «Application»…): no es lógica del caso, sirve para ver qué alcanza cada proyecto. El `Program.cs` de la WebAPI:

```csharp
// src/EJ-N1.11.Tramos.WebAPI/Program.cs
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

// Las capas que la WebAPI alcanza por sus referencias. Domain no está referenciado
// directamente: llega a través de Application, porque las referencias son transitivas.
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
});

app.Run();
```

Resultado registrado (paso 4, con la WebAPI corriendo en `http://127.0.0.1:5080`):

```text
$ curl -s -w '\nHTTP %{http_code}\n' http://127.0.0.1:5080/capas
["Domain","Application","Infrastructure","Contracts"]
HTTP 200
```

`Domain` está en la lista aunque el `.csproj` de la WebAPI no lo nombra. La prueba `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI` comprueba lo mismo con la API corriendo dentro de la prueba (paso 3: 5 pruebas en verde).

#### 5. Preguntas guía

- Te piden sumar la referencia `Application → Contracts` para devolver directamente el tipo de respuesta: ¿qué fila de la tabla mirás, y qué cuesta aceptarla?
  - *Pista:* la fila de `Tramos.Application` en la tabla de [T-N1.6.1, parte 2](#t-n1-6-1), y el campo «Nota» de la plantilla de la parte 7.
- En la salida de `dotnet list … reference` de la WebAPI no aparece `Domain`: ¿es un error? ¿Cómo lo comprobás sin leer el código?
  - *Pista:* [T-N1.6.1, parte 2](#t-n1-6-1), el bloque «¿Por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo?», y el resultado del paso 4 en la parte 4.
- ¿Sobra alguna referencia en el esqueleto? Compará cada lista con la tabla.
  - *Pista:* la salida del paso 2 en [T-N1.6.1, parte 4](#t-n1-6-1), contra la tabla de la parte 2.
- ¿Cuándo no aplica? Cuando la solución tiene un solo proyecto: no hay nada que se despliegue por separado ni un contrato compartido, y el árbol completo no hace falta (`ARQ` §8.6). La tabla vuelve a servir en cuanto se suma el segundo proyecto.
  - *Pista:* [T-N1.6.1, parte 2](#t-n1-6-1), el bloque «¿Qué dice la carpeta de primer nivel de una solución?».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una tabla de referencias en cada documento, con diferencias | Una sola tabla; los demás remiten a ella |
| «La WebAPI usa `Domain` sin referencia: hay que agregarla» | «La alcanza por `Application`; agregarla no cambia nada y ensucia la lista» |
| Carpetas `Core/Domain/…` anidadas por círculos | Carpetas por unidad de despliegue; la regla, en las referencias |

**Antipatrones.** Copiar la tabla en cada capítulo; agregar referencias «por las dudas»; leer la transitividad como una violación; organizar el disco para que «se vea» la cebolla.

**Puntos clave.**
- La carpeta de primer nivel dice qué se despliega junto; la regla la dicen las referencias.
- La tabla de referencias permitidas vive en un solo lugar y se compara con lo que lista `dotnet list … reference`.
- Las referencias de proyecto son transitivas: alcanzar una capa interior a través de otra no viola la regla.

#### 7. Anexo

Plantilla comentada de la tabla de referencias permitidas (el artefacto de esta sección; no tiene archivo propio en la guía):

| Campo | Pregunta que lo completa |
| --- | --- |
| Proyecto | ¿Qué unidad compila por separado, y en qué capa está? |
| Puede referenciar | ¿Qué capas más adentro necesita usar, y alguna llega ya por transitividad? |
| No puede referenciar | ¿Qué capas están más afuera, o son clientes? |
| Nota | ¿Hay un apartamiento aceptado (como `Application → Contracts`), y qué cuesta? |

**Lista de verificación.**
- [ ] La tabla nombra todos los proyectos que lista `dotnet sln list`.
- [ ] Cada `dotnet list <proyecto> reference` muestra sólo lo que su fila permite.
- [ ] Ninguna referencia repite lo que ya llega por transitividad, salvo que esté anotado por qué.
- [ ] Ningún cliente referencia `Infrastructure` (`ARQ` §8.3, nota 2).

**Fuentes.**
- `ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §8.1 a §8.3 (L2369-L2425) y §8.6 (L2452). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09.
- Lab-Documentos, revisión `19fa5b9`: la captura `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L23-estructura.txt` (último cambio en `203ebd7`).
- Microsoft Learn, *MSBuild reference for .NET SDK projects*, `DisableTransitiveProjectReferences`: https://learn.microsoft.com/en-us/dotnet/core/project-sdk/msbuild-props#disabletransitiveprojectreferences (actualizada el 2026-11-19, consultada el 2026-12-09).
- Repositorio de guías, revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` (2026-12-09).

<a id="t-n1-6-2"></a>
### T-N1.6.2 Carpetas frente a proyectos

Marca PPS: esencial; la prueba de arquitectura, esencial (el temario de las guías)<!-- etapa 6: ART §4.4 --> · Escenarios: E1 · Ejemplos: EJ-N1.11 (AC, con su salida; ver [T-N1.2.1](#t-n1-2-1)) · EJ-N1.8 (Er, contraste: Lab-E2E.WebBlazor en `1f02f40`)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué hace cumplir la tabla de referencias y qué no: las carpetas no la hacen cumplir, los proyectos sí, y ni siquiera ellos frenan toda referencia prohibida.

**Qué se necesita.** [T-N1.6.1](#t-n1-6-1) y la salida de EJ-N1.11.

Poner las capas en carpetas da orden a la vista, pero no impide nada: dentro de un mismo proyecto todo ve a todo. Con un proyecto por capa, el compilador sólo deja usar lo que la referencia permite, y por eso esta guía elige proyectos. Pero el compilador tiene un límite que conviene ver con los propios ojos: acepta una referencia prohibida si no forma un ciclo. Esa la detecta una prueba de arquitectura, que el Plan de Trabajo pide como métrica: «dirección de dependencias entre capas (…) con pruebas en verde en cada integración»<!-- etapa 6: FPT:L623-L625 -->. Cómo se diseña esa prueba es tema de la guía 2 ([T-N5.7.3](#t-n5-7-3)<!-- etapa 6 -->); aquí se ve por qué hace falta.

#### 2. Definición

**Pregunta: la de [T-N1.6.1](#t-n1-6-1)** (¿por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo?). La respuesta de allá, «porque la alcanza por una referencia», deja a la vista lo que esta sección trata: lo que ve cada proyecto lo deciden sus referencias, y no sus carpetas.

**Respuesta: sólo las referencias entre proyectos hacen cumplir la regla al compilar; las carpetas, no, y una referencia prohibida que no forma ciclo la detecta una prueba de arquitectura.**

Resuelve con qué se vigila la tabla. La guía de referencia lo contesta así: «Solo las referencias entre proyectos la hacen cumplir; las carpetas y las *solution folders* ordenan la vista» (`ARQ`<!-- etapa 6: ARQ:L2405 -->); «Mover un proyecto de carpeta no cambia qué puede usar» (`ARQ`<!-- etapa 6: ARQ:L2407 -->). **Qué no es:** una garantía completa. Las referencias entre proyectos hacen cumplir la regla al compilar, pero no impiden que alguien agregue una referencia prohibida: eso lo detecta la prueba de arquitectura (el temario de las guías)<!-- etapa 6: ART §4.4 y §5.1.2, fila de T-N1.6.2 -->. Tampoco es lo mismo que las carpetas dentro de un proyecto: con carpetas, nada falla al compilar, y la única defensa es la prueba.

Un **ensamblado** es el archivo `.dll` en el que el compilador convierte cada proyecto ([T-N1.1.2](#t-n1-1-2)). Una **prueba de arquitectura** es una prueba automática que mira el código o el ensamblado y falla si una capa usa a otra que la tabla no le permite. Lo que el compilador frena y lo que no, medido en EJ-N1.11:

| Qué hizo alguien | Qué lo frena | Por qué |
| --- | --- | --- |
| Usa en `Domain` un tipo de `Infrastructure` sin referencia | el compilador (`CS0234`) | sin referencia, el tipo no existe para el compilador |
| «Lo arregla» agregando `Domain → Infrastructure` | MSBuild (`MSB4006`), en el build | forma un ciclo: `Infrastructure` ya llega a `Domain` |
| Agrega `Domain → Contracts` y lo usa | sólo la prueba de la capa | no hay ciclo: `Contracts` no referencia nada |

```mermaid
flowchart LR
  R["referencia nueva"] --> Q{"¿forma ciclo?"}
  Q -- sí --> M["MSB4006: no compila"]
  Q -- no --> C["compila"]
  C --> T{"¿la prueba de la capa<br/>la mira?"}
  T -- sí --> F["la prueba falla"]
  T -- no --> N["pasa sin que nadie la vea"]
```

El artefacto que deja esta sección, el esqueleto con una prueba por capa, es el que usa la pregunta siguiente: si el panel no puede referenciar el backend, ¿cómo comparte tipos con la API? ([T-N1.6.3](#t-n1-6-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El esqueleto del alta del tramo se arma con un proyecto por capa y una prueba por capa; la prueba en verde es la métrica de mantenibilidad del Plan | C3: la prueba entra en I1 («prueba de dirección de dependencias en verde»)<!-- etapa 6: ART §7 --> |
| E2 | Las mismas pruebas cuidan las clases del bacheo: la de `Domain` sólo admite ensamblados `System.*`, así que un `Bacheo` que use Entity Framework desde `Domain` no debería pasarla (lectura del código de la prueba; SIN VERIFICAR: no se corrió). Las pruebas de `Application` e `Infrastructure` sólo miran los ensamblados `Tramos.*`: Entity Framework usado desde `Application` no lo vería su prueba | Ninguno |
| E4 | En otra computadora, `dotnet test` corre las mismas pruebas | Con el SDK de `global.json` |
| E7 | La elección entre carpetas y proyectos se registra en un ADR ([T-N1.7.2](#t-n1-7-2)) | C1: con C, la prueba sale de la especificación |
| E3, E5, E6 | No aplica: no agregan capas ni referencias en el compromiso | — |

En C1, la diferencia está en el momento: con B, la prueba se escribe al armar el esqueleto; con C, la tabla de referencias está en la especificación antes del código y la prueba la traduce.

#### 4. Ejemplos concretos

**EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1)).** De este ejemplo, esta sección usa las tres fallas provocadas y la prueba de `Domain`. Precondiciones: la carpeta del ejemplo y el SDK 10.0.403, o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; las órdenes de cada falla van con ella, y el contenedor se abre como abajo. Dónde: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` del repositorio de guías, revisión `aa7a889`, pasos 5 a 8 (SDK 10.0.403, 2026-12-09).

Sin el SDK instalado, el contenedor se abre desde la raíz del repositorio de guías, y las órdenes de cada falla se escriben adentro (`SALIDA.md`, «Qué se corrió»; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.11-Esqueleto \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

La prueba de `Domain`, que se escribe a mano en `tests/EJ-N1.11.Tramos.Domain.Tests/` (el proyecto de pruebas usa NUnit 4.3.2, con las versiones de `Directory.Packages.props` de la raíz del repositorio):

```csharp
// tests/EJ-N1.11.Tramos.Domain.Tests/ReferenciasDelDominioTests.cs
namespace Tramos.Domain.Tests;

/// <summary>
/// La regla de dependencia, comprobada sobre lo compilado. El compilador sólo frena una referencia prohibida
/// cuando forma un ciclo; esta prueba frena también las demás. Mira los ensamblados que Domain nombra en su
/// metadato: el compilador sólo nombra los que el código usa de verdad.
/// </summary>
public class ReferenciasDelDominioTests
{
    [Test]
    public void El_dominio_solo_usa_la_biblioteca_base_de_NET()
    {
        var referencias = typeof(Tramos.Domain.Capa).Assembly.GetReferencedAssemblies()
            .Select(r => r.Name!);

        // Ni otra capa (Tramos.*) ni un paquete (EF Core, ASP.NET Core): sólo System.*.
        Assert.That(referencias.Where(nombre => !nombre.StartsWith("System")), Is.Empty);
    }
}
```

`GetReferencedAssemblies()` devuelve los ensamblados que el `.dll` de `Domain` nombra en su metadato, los datos que el compilador guarda junto al código. Las pruebas de `Application` e `Infrastructure` no son iguales: sólo miran los ensamblados que empiezan con `Tramos.` y comprueban que estén en su lista (`Is.SubsetOf`): `Application` sólo puede nombrar `Tramos.Domain`; `Infrastructure`, `Tramos.Application` y `Tramos.Domain` (`ReferenciasDeApplicationTests.cs` y `ReferenciasDeInfrastructureTests.cs`; README del ejemplo). Un paquete como Entity Framework no lo rechazan, y en `Infrastructure` está bien que aparezca; la de `Domain`, en cambio, rechaza todo lo que no sea `System.*`.

**Falla 1, sin referencia** (paso 5). Un archivo `Atajo.cs` en `Domain` con `typeof(Tramos.Infrastructure.Capa)` (`typeof` pide el tipo sin crear ningún objeto: alcanza para que el compilador tenga que encontrarlo). El archivo, `src/EJ-N1.11.Tramos.Domain/Atajo.cs`, tal como lo muestra `SALIDA.md`, y la orden:

```csharp
namespace Tramos.Domain;

// Falla provocada: el dominio quiere usar algo de Infrastructure.
public static class Atajo
{
    public static readonly Type Destino = typeof(Tramos.Infrastructure.Capa);
}
```

```bash
dotnet build EJ-N1.11-Esqueleto.slnx
```

Resultado registrado: código de salida 1 y (con las rutas acortadas en `…`)

```text
/repo/…/src/EJ-N1.11.Tramos.Domain/Atajo.cs(6,57): error CS0234: The type or namespace name 'Infrastructure' does not exist in the namespace 'Tramos' (are you missing an assembly reference?) […/EJ-N1.11.Tramos.Domain.csproj]
```

**Falla 2, la referencia prohibida con ciclo** (paso 6). Se «arregla» con la referencia, y se vuelve a compilar:

```bash
dotnet add src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj
dotnet build EJ-N1.11-Esqueleto.slnx
```

`dotnet add` responde `Reference … added to the project.` y sale con **0**; el build siguiente sale con 1 (el prefijo `/usr/share/dotnet/sdk/10.0.403/NuGet.targets(1298,5):` y la ruta, acortados en `…`):

```text
…: error MSB4006: There is a circular dependency in the target dependency graph involving target "_GenerateRestoreProjectPathWalk". [/repo/…/src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj]
```

⚠ **Trampa:** `dotnet add … reference` no conoce la tabla; acepta cualquier referencia. Y el error no señala el proyecto que se tocó (`Domain`) sino otro del ciclo (`Infrastructure` en esta corrida; en otra forma del ejemplo, con otros proyectos, señalaba `Application`; por qué cambia no se midió). Se busca la referencia nueva, no el proyecto que nombra el mensaje.

Antes de la falla 3 se deshace la 2 (`SALIDA.md`, paso 6):

```bash
dotnet remove src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Infrastructure/EJ-N1.11.Tramos.Infrastructure.csproj
rm src/EJ-N1.11.Tramos.Domain/Atajo.cs
```

**Falla 3, la que el compilador no ve** (paso 7). Se agrega `Domain → Contracts` y `Atajo.cs` usa `typeof(Tramos.Contracts.Capa)`. El archivo, tal como lo muestra `SALIDA.md`, y las órdenes:

```csharp
namespace Tramos.Domain;

// Falla provocada: el dominio usa un tipo de Contracts. No hay ciclo: Contracts no referencia nada.
public static class Atajo
{
    public static readonly Type Destino = typeof(Tramos.Contracts.Capa);
}
```

```bash
dotnet add src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj
dotnet build EJ-N1.11-Esqueleto.slnx
dotnet test tests/EJ-N1.11.Tramos.Domain.Tests/EJ-N1.11.Tramos.Domain.Tests.csproj --no-build
```

Resultado registrado: el build sale con **0** (`Build succeeded.`, 0 errores) y la prueba de `Domain` sale con 1:

```text
  Failed El_dominio_solo_usa_la_biblioteca_base_de_NET [21 ms]
  Error Message:
     Assert.That(referencias.Where(nombre => !nombre.StartsWith("System")), Is.Empty)
  Expected: <empty>
  But was:  < "Tramos.Contracts" >
```

Al deshacer los cambios, las 5 pruebas vuelven a verde (pasos 7 y 8):

```bash
dotnet remove src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference src/EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj
rm src/EJ-N1.11.Tramos.Domain/Atajo.cs
dotnet test EJ-N1.11-Esqueleto.slnx
```

**El límite de esta prueba:** mira el metadato, y el compilador sólo nombra allí los ensamblados que el código usa; por eso, una `<ProjectReference>` que nadie usa no aparece. El paso 9 lo mide: con `Domain → Contracts` y sin `Atajo.cs`, el build sale con **0** y la prueba de `Domain` también (`Passed: 1`). Esa referencia sí la muestra `dotnet list … reference` ([T-N1.6.1](#t-n1-6-1)):

```text
$ dotnet list src/EJ-N1.11.Tramos.Domain/EJ-N1.11.Tramos.Domain.csproj reference
Project reference(s)
--------------------
../EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj
```

Al quitarla con `dotnet remove … reference`, las 5 pruebas siguen en verde.

**EJ-N1.8 (Er, contraste).** Demuestra la otra opción: capas como carpetas de un solo proyecto, vigiladas por una prueba. Precondiciones: el repositorio público Lab-E2E.WebBlazor en el commit `1f02f40` (los archivos no están en versiones anteriores). Resultado esperado: no se corrió; es lectura, y esta guía no da ningún resultado de esas pruebas. Dónde: `docs/adr/0003-capas.md` y `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs`, en `1f02f40`.

Lo que dicen los archivos:
- El ADR se titula «Capas como carpetas de un ensamblado, vigiladas por una prueba», con estado «propuesta» (`0003-capas.md:L4`, `L8`). Su decisión: «El asistente vive entero en `src/MovilidadUrbana.Web`», un solo proyecto, con carpetas `Domain/`, `Application/`, `Infrastructure/` y `Components/`, y «Lo que el compilador no impide lo impide `ArquitecturaTests`» (L12). La alternativa descartada, proyectos por capa, «rompería la regla del repositorio (un proyecto por aplicación, tres aplicaciones independientes)» (L16).
- La prueba `Application_SinInfrastructure` (L42-L44) busca, en los archivos de código de la carpeta `Application`, el texto `MovilidadUrbana.Web.Infrastructure` y `Microsoft.EntityFrameworkCore`, y falla si lo encuentra. No mira el ensamblado: mira el texto, saltando las líneas de comentario.

El contraste: allá la única defensa es la prueba, porque dentro de un proyecto el compilador deja que todo vea a todo; aquí la primera defensa es el compilador y la prueba cubre lo que él no ve. El motivo de Lab-E2E es una regla de su propio repositorio, que no rige en el caso.

#### 5. Preguntas guía

- Un compañero agrega `Domain → Contracts` «porque el dominio necesita el tipo de respuesta». Compila. ¿Qué te avisa, y qué le respondés con la tabla?
  - *Pista:* la falla 3 de [T-N1.6.2, parte 4](#t-n1-6-2), y la fila de `Tramos.Domain` en la tabla de [T-N1.6.1](#t-n1-6-1).
- `dotnet add … reference` terminó con 0: ¿qué orden corrés después para saber si la referencia es aceptable?
  - *Pista:* la «Trampa» de [T-N1.6.2, parte 4](#t-n1-6-2) y la lista de verificación de la parte 7.
- El `.csproj` de `Domain` tiene una `<ProjectReference>` a `Contracts` que ningún archivo usa, y el build termina bien: ¿la vería la prueba de `Domain`, que mira el metadato? ¿Qué orden la vería seguro?
  - *Pista:* «El límite de esta prueba», al final de [T-N1.6.2, parte 4](#t-n1-6-2).
- Y si esa referencia sin uso fuera a `Infrastructure`, ¿llegaría a correr la prueba?
  - *Pista:* la falla 2 de [T-N1.6.2, parte 4](#t-n1-6-2), y la tabla de lo que frena cada cosa en la parte 2.
- ¿Cuándo no aplica? Con un solo proyecto (escalón 1 de [T-N1.7.1](#t-n1-7-1)) no hay referencias entre capas: si hay capas, son carpetas y la prueba es la única defensa, como en EJ-N1.8.
  - *Pista:* EJ-N1.8 y «El contraste», en [T-N1.6.2, parte 4](#t-n1-6-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Puse cada capa en su carpeta, así no se mezclan» | «Cada capa es un proyecto; la carpeta sólo ordena la vista» |
| «Compiló, entonces la referencia está permitida» | «Compiló; la tabla dice que no, y la prueba de la capa lo confirma» |
| Una prueba que lista los ensamblados permitidos «de memoria» | Una prueba por capa con la misma lista que la tabla |

**Antipatrones.** Confiar en el código de salida de `dotnet add`; buscar el error en el proyecto que nombra `MSB4006`; dar por cumplida la regla porque compila; borrar la prueba de arquitectura porque «el compilador ya controla».

**Puntos clave.**
- Las carpetas ordenan; las referencias entre proyectos hacen cumplir la regla.
- El compilador frena el tipo sin referencia y el ciclo; no frena una referencia prohibida sin ciclo.
- Esa la detecta una prueba de arquitectura, que el Plan pide en verde en cada integración; su diseño es de la guía 2.

#### 7. Anexo

Plantilla comentada de la prueba de una capa (el artefacto; su forma general es de [T-N5.7.3](#t-n5-7-3)<!-- etapa 6 -->):

```csharp
[Test]
public void <Capa>_solo_depende_de_<lista>()          // ¿Qué capa vigila esta prueba? Una por proyecto de capa.
{
    var capas = typeof(<Capa>.Capa).Assembly          // ¿Qué tipo de la capa sirve de ancla? Uno estable.
        .GetReferencedAssemblies()
        .Select(r => r.Name!)
        .Where(nombre => nombre.StartsWith("Tramos.")); // ¿Qué ensamblados son capas del caso?

    Assert.That(capas, Is.SubsetOf(new[] { /* ¿Qué permite su fila de la tabla? Copiar de T-N1.6.1. */ }));
}
```

**Lista de verificación.**
- [ ] Hay una prueba por proyecto de capa, y su lista es la de su fila en la tabla.
- [ ] La falla 3 (`Domain → Contracts`) pone en rojo la prueba de `Domain`.
- [ ] `dotnet list … reference` se revisa además de la prueba: una referencia sin uso no está en el metadato, y la prueba no la ve (EJ-N1.11, `SALIDA.md`, paso 9).
- [ ] Si se eligen carpetas en lugar de proyectos, está el ADR que lo justifica y la prueba es obligatoria.

**Fuentes.** `ARQ`, revisión `19fa5b9`: §8.2 (L2403-L2408); repositorio de guías, revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` (2026-12-09) y sus pruebas en `tests/`; Lab-E2E.WebBlazor, `docs/adr/0003-capas.md` y `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` en `1f02f40` (https://github.com/hdcm-dev/Lab-E2E.WebBlazor, consultado el 2026-12-09); Plan de Trabajo de la PPS<!-- etapa 6: FPT:L623-L625 -->.

<a id="t-n1-6-3"></a>
### T-N1.6.3 `Contracts` y cliente remoto

Marca PPS: esencial en la variante de los ejemplos, en la que el panel consume la API (el temario de las guías)<!-- etapa 6: ART §4.4 -->; en el proyecto, la fija su ADR ([T-N1.7.2](#t-n1-7-2)) · Escenarios: E1 · Ejemplos: EJ-N1.11 (AC, con su salida; ver [T-N1.2.1](#t-n1-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Para qué existe un proyecto `Contracts`, cuándo aparece y por qué el panel del caso referencia sólo a él.

**Qué se necesita.** [T-N1.6.1](#t-n1-6-1) y [T-N1.6.2](#t-n1-6-2).

La API y el panel tienen que ponerse de acuerdo en la forma de lo que se mandan: qué campos tiene un pedido de alta de tramo y qué campos tiene la respuesta. Si el panel referenciara el backend para tomar esos tipos, arrastraría consigo el dominio y la persistencia, y la tabla se rompería. `Contracts` es el proyecto chico que los dos comparten: sólo tipos de pedido y respuesta, sin referencias a nada. En los ejemplos de esta guía el panel es otra aplicación que le pide los datos a la API, así que `Contracts` está desde el esqueleto.

#### 2. Definición

**¿Cómo comparten tipos la API y un cliente .NET sin que el cliente referencie el backend?**

**Respuesta: con `Contracts`, un proyecto que sólo tiene los tipos de pedido y de respuesta, y que referencian la API y sus clientes .NET.**

Resuelve el acuerdo sin dependencia: «`Contracts` existe para que la API y sus clientes .NET compartan los mismos tipos de petición y respuesta sin que el cliente referencie el backend» (`ARQ`<!-- etapa 6: ARQ:L2450 -->). Aparece «cuando aparece el primer cliente .NET que consume la API» (`ARQ`<!-- etapa 6: ARQ:L2448 -->). **Qué no es:** el documento OpenAPI, que describe la API (sus rutas, sus pedidos y sus respuestas) en un formato que no depende del lenguaje: la especificación lo define como «a standard, language-agnostic interface to HTTP APIs» ([OpenAPI Specification](https://spec.openapis.org/oas/latest.html), versión 3.2.1). Si los consumidores están escritos en otro lenguaje, un proyecto .NET no les sirve, y su contrato es el documento que publica la API (`ARQ`<!-- etapa 6: ARQ:L2450 -->); eso es [T-N3.2.1](#t-n3-2-1)<!-- etapa 6 -->. Tampoco es el lugar de las entidades: `Tramo` sigue en `Domain`, y lo que la API publica de él es otro tipo, en `Contracts` ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->).

Un **cliente remoto** es una aplicación que usa la API por la red (HTTP), aunque corra en la misma computadora; uno **en el mismo proceso** llama a `Application` directamente, sin HTTP.

**¿Qué decide si el panel usa los casos de uso directamente o pasa por la API?**

**Respuesta: si el panel es el único cliente y corre en el mismo proceso; si hay o habrá otro, el panel es un cliente remoto y comparte con la API sólo `Contracts`.**

Resuelve qué fila de la tabla le toca al panel. La guía de referencia admite el cliente en el mismo proceso con `Application` «Solo si el cliente corre en el mismo proceso que el backend (Blazor en el servidor) y es el único. La señal para dejar de hacerlo es la aparición de un cliente remoto» (`ARQ`<!-- etapa 6: ARQ:L2424 -->). El caso tiene una API desde el principio, porque el Plan de Trabajo pide que «cada caso de uso se expone y se prueba antes de su pantalla»<!-- etapa 6: PC:L232 -->; por eso los ejemplos de esta guía toman la variante en que el panel consume la API (el temario de las guías)<!-- etapa 6: ART §4.4 -->. Es una decisión de los ejemplos, no del proyecto: el proyecto la registra en su ADR, con las dos variantes, en [T-N1.7.2](#t-n1-7-2). **Qué no es:** una regla de Blazor. Blazor Interactive Server puede llamar a `Application` en el mismo proceso; lo que lo impide en los ejemplos es la tabla, no la tecnología.

El artefacto que deja esta sección, el panel con su única referencia a `Contracts`, es el que usa la pregunta siguiente de la guía: ¿cuánta estructura necesita el problema, y dónde queda la decisión? ([U-N1.7](#u-n1-7)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo viaja del panel a la API con un tipo de `Contracts`, y la respuesta vuelve con otro | C2: panel web Blazor Interactive Server, cliente remoto por loopback (la misma computadora) |
| E2 | El alta del bacheo suma sus tipos de pedido y respuesta a `Contracts` | Ninguno |
| E5 | Fuera del compromiso: la app de captura sin conexión sería un segundo cliente .NET que reusa `Contracts` sin cambios | C2: cliente MAUI |
| E7 | La variante del panel (mismo proceso o API) es la pregunta del ADR de la estructura ([T-N1.7.2](#t-n1-7-2)) | C3: el ADR es del proyecto |
| E3, E4, E6 | No aplica: QGIS va contra la base, no contra `Contracts`; levantar desde cero no cambia el contrato; la revisión en oficina está fuera del compromiso | — |

En C1, con C el contrato puede escribirse en la especificación antes que el código ([T-N3.2.3](#t-n3-2-3)<!-- etapa 6 -->); con B sale del código. `Contracts` es el mismo en los dos.

#### 4. Ejemplos concretos

**EJ-N1.11 (ver [T-N1.2.1](#t-n1-2-1)).** De este ejemplo, esta sección usa el panel y `Contracts`. Precondiciones: las de [T-N1.6.2](#t-n1-6-2). Dónde: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` del repositorio de guías, revisión `aa7a889`, pasos 2 y 4 (SDK 10.0.403, 2026-12-09).

- **El panel referencia sólo `Contracts`** (paso 2): `dotnet list src/EJ-N1.11.Tramos.Panel/… reference` responde `../EJ-N1.11.Tramos.Contracts/EJ-N1.11.Tramos.Contracts.csproj`, y nada más.
- **`Contracts` no referencia nada** (paso 2), y la prueba `Contracts_no_depende_de_ninguna_capa` lo vigila (paso 3, en verde): si nombrara una capa, cada cliente la arrastraría.
- **El panel es otra aplicación** (paso 4): corre en su propio puerto, `http://127.0.0.1:5081`, y responde su página de inicio (`<title>Home</title>`, HTTP 200). En el esqueleto es la plantilla vacía de Blazor (`dotnet new blazor --empty --interactivity Server`) y todavía no le pide nada a la API; en el esqueleto, `Contracts` sólo tiene su clase `Capa`.

El `.csproj` del panel, que se escribe con `dotnet new` y una sola referencia:

```xml
<!-- src/EJ-N1.11.Tramos.Panel/EJ-N1.11.Tramos.Panel.csproj (fragmento) -->
<ItemGroup>
  <ProjectReference Include="..\EJ-N1.11.Tramos.Contracts\EJ-N1.11.Tramos.Contracts.csproj" />
</ItemGroup>
```

**Cómo crece en la cadena.** `Contracts` recibe sus primeros tipos del caso en EJ-N3.3 (`AltaDeTramoRequest`, el cuerpo del alta) y en EJ-N3.16 (`TramoResponse`, lo que la API publica de un tramo); los dos se enseñan en [U-N3.1](#u-n3-1)<!-- etapa 6 --> ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->). El panel conserva su única referencia a `Contracts` en los siete pasos de la cadena, de EJ-N1.11 a EJ-N3.16 (cada `.csproj` del panel en `Ejemplos/01-Clean/`).

#### 5. Preguntas guía

- Mañana se suma una app de captura sin conexión (C2): ¿qué proyectos cambian, y cuál no debería cambiar?
  - *Pista:* la fila E5 de [T-N1.6.3, parte 3](#t-n1-6-3) y la plantilla de la fila de un cliente, en la parte 7.
- El panel necesita mostrar la superficie de un tramo: ¿la toma de `Tramo` (en `Domain`) o de un tipo de `Contracts`? ¿Qué referencia le faltaría en el primer caso, y qué fila de la tabla la prohíbe?
  - *Pista:* la fila de `Tramos.Panel` en la tabla de [T-N1.6.1, parte 2](#t-n1-6-1), y la parte 6 de [T-N1.6.3](#t-n1-6-3).
- Un cliente escrito en otro lenguaje quiere usar la API: ¿le sirve `Contracts`? ¿Qué le sirve?
  - *Pista:* [T-N1.6.3, parte 2](#t-n1-6-3), el «Qué no es» del primer bloque.
- ¿Cuándo no aplica? Cuando no hay ningún cliente .NET que consuma la API: el contrato es el documento OpenAPI (`ARQ`<!-- etapa 6: ARQ:L2448 -->). Y cuando el ADR del proyecto elige el panel en el mismo proceso como único cliente: el panel referencia `Application` y `Contracts` espera al primer cliente remoto.
  - *Pista:* [T-N1.6.3, parte 2](#t-n1-6-3), el bloque «¿Qué decide si el panel usa los casos de uso directamente o pasa por la API?».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El panel referencia `Application` «para no duplicar tipos», teniendo una API | El panel referencia `Contracts` y pide los datos a la API |
| `Contracts` con una referencia a `Domain` «para reusar la entidad» | `Contracts` sin referencias; la respuesta es un tipo propio |
| La entidad `Tramo` como respuesta de la API | `TramoResponse` con los campos que pide la historia |

**Antipatrones.** Poner entidades o lógica en `Contracts`; crear `Contracts` vacío «por si acaso» cuando no hay cliente .NET ni lo habrá; que un cliente referencie `Infrastructure`.

**Puntos clave.**
- `Contracts` es el acuerdo entre la API y sus clientes .NET: sólo tipos de pedido y respuesta, sin referencias.
- Aparece con el primer cliente .NET remoto; en los ejemplos, el panel lo es desde el esqueleto.
- Para clientes en otro lenguaje, el contrato es el documento OpenAPI.
- La variante del panel (mismo proceso o API) se decide en el ADR del proyecto.

#### 7. Anexo

Plantilla comentada de la fila de un cliente en la tabla de [T-N1.6.1](#t-n1-6-1):

| Campo | Pregunta que lo completa |
| --- | --- |
| Cliente | ¿Está escrito en .NET? Si no, su contrato es el documento OpenAPI y no va en esta tabla |
| Proceso | ¿Corre en el mismo proceso que el backend, o pide por HTTP? |
| ¿Único? | ¿Hay o habrá otro cliente? Si sí, es remoto ([T-N1.7.2](#t-n1-7-2)) |
| Puede referenciar | Remoto: sólo `Contracts`. Mismo proceso y único: `Application` |
| Nunca | `Infrastructure` |

**Lista de verificación.**
- [ ] `dotnet list` del cliente muestra sólo `Contracts` (o sólo `Application`, si el ADR eligió el mismo proceso).
- [ ] `Contracts` no tiene referencias, y una prueba lo vigila.
- [ ] Ningún tipo de `Contracts` es una entidad de `Domain`.
- [ ] El ADR del proyecto nombra la variante elegida.

**Fuentes.** `ARQ`, revisión `19fa5b9`: §8.3, nota 2 (L2424), y §8.5 (L2446-L2450); OpenAPI Specification 3.2.1, https://spec.openapis.org/oas/latest.html, consultada el 2026-12-09; repositorio de guías, revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N1.11-Esqueleto/SALIDA.md` (2026-12-09) y los `.csproj` del panel en `Ejemplos/01-Clean/`; Plan de Trabajo de la PPS<!-- etapa 6: PC:L232 -->.
