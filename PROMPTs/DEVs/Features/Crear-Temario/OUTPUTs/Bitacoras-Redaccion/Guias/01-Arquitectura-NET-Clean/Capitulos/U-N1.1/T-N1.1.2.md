<a id="t-n1-1-2"></a>
### T-N1.1.2 Solución, proyecto, referencia

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.1 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A unir dos proyectos de .NET para que uno use las clases del otro, y a leer el error cuando falta esa unión.

**Qué se necesita.** C# básico (clase, método, propiedad), una terminal y el SDK fijado en `global.json` ([T-N1.1.1](#t-n1-1-1)).

El código del caso no vive en un solo archivo: se reparte en proyectos, y un proyecto no ve las clases de otro por estar en la carpeta de al lado ni por llamarse parecido. Lo que lo deja verlas es una línea en su archivo de proyecto, y esa línea tiene dirección. Esta sección muestra esa línea, la falla que aparece sin ella y por qué escribir `using` no la reemplaza. Todo lo que viene después en la guía, empezando por la regla de dependencia ([T-N1.2.1](#t-n1-2-1)), se arma decidiendo hacia dónde apuntan esas líneas.

#### 2. Definición

El SDK (*software development kit*) es el conjunto de herramientas de .NET; se usa con una sola orden, `dotnet`, desde la terminal (`ARQ` §1.1).

**¿Qué conjunto de archivos compila .NET de una vez, y entrega como un único archivo de código compilado?**

**Respuesta: el proyecto, un archivo `.csproj` con el código de su carpeta.**

Resuelve qué se compila junto: `dotnet build` convierte cada proyecto en un ensamblado, un `.dll` (`ARQ` §1.1). **Qué no es:** una carpeta. Lo que hace un proyecto es su `.csproj`, que abarca «los archivos de código de su carpeta»; una carpeta vecina con su propio `.csproj` es otro proyecto, aunque esté en la misma solución (`ARQ` §1.1).

**¿Qué archivo junta varios proyectos para abrirlos, compilarlos y probarlos juntos?**

**Respuesta: la solución, que con el SDK 10 es un archivo `.slnx`.**

Resuelve trabajar con varios proyectos a la vez. **Qué no es:** un proyecto; «no compila nada por sí mismo» y no hace que un proyecto vea a otro (`ARQ` §1.1). `dotnet new sln` crea `.slnx` con el SDK 10.0.403 (salida de EJ-N1.1, paso 1.3).

**¿Qué le permite a un proyecto usar los tipos de otro?**

**Respuesta: una referencia de proyecto, la línea `<ProjectReference>` de su `.csproj`, que apunta en una sola dirección.**

Resuelve quién puede conocer a quién: el compilador deja usar los tipos públicos (las clases declaradas `public`, por ejemplo) del proyecto referenciado, «y nunca al revés» (`ARQ` §1.3, L166-L168). **Qué no es:** el `using`. El espacio de nombres (`namespace Viales.Dominio;`) es sólo un nombre que agrupa clases y no crea ninguna dependencia (`ARQ` §1.1). Un `using` «enables you to use types defined in a namespace without specifying the fully qualified namespace» ([Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive), consultado el 2026-12-08): acorta nombres que el proyecto ya ve, pero no agrega nada que no vea (`ARQ` §1.4). Tampoco es un paquete NuGet (`<PackageReference>`), que trae código de afuera de la solución y se evalúa en [T-N1.7.3](#t-n1-7-3).

```mermaid
flowchart LR
  C["Viales.Consola<br/>(console)"] -->|ProjectReference| D["Viales.Dominio<br/>(classlib)"]
```

La flecha dice que la consola puede usar `Tramo`; el dominio no sabe que la consola existe. Si se agrega también la flecha de vuelta, la orden que la agrega termina bien, pero `dotnet build` falla con `MSB4006`, un error de MSBuild, el motor que ordena la compilación, porque no puede decidir qué proyecto va primero (`LAB/capturas/L04-ciclo-compilar.txt`, medido entre dos bibliotecas). El artefacto que deja esta sección, una solución con una flecha, es el que usa la pregunta siguiente: ¿hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base? ([T-N1.2.1](#t-n1-2-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El esqueleto del alta del tramo es una solución con varios proyectos unidos por referencias | C3: en I0 se entiende sin código; en I1 se construye (`ART` §7) |
| E2 | El bacheo usa los mismos proyectos y las mismas flechas que E1 | Ninguno: no se agrega un proyecto |
| E3 | No aplica: la geometría se corrige desde QGIS, contra la base, sin tocar referencias | — |
| E4 | Las referencias viajan en los `.csproj` del repositorio: en otra computadora, `dotnet build` las sigue sin pasos a mano | Con el SDK de `global.json` ([T-N1.1.1](#t-n1-1-1)) |
| E5 | Fuera del compromiso: un cliente sin conexión que comparta tipos con la API se resuelve en [T-N1.6.3](#t-n1-6-3) | C2: cliente MAUI |
| E6 | No aplica: es revisión en oficina, sin una decisión de proyectos propia | — |
| E7 | Decidir si hace falta un segundo proyecto, antes de escribir código | Ver «¿Cuándo no aplica?» en la parte 5 |

En C1 no hay diferencia de contenido: con B o con C las referencias son las mismas. Con C, la tabla de referencias permitidas entra en la especificación como restricción (`ART` §5.1.2, «Metodología»).

#### 4. Ejemplos concretos

**EJ-N1.1 (E).** Demuestra que una consola usa una clase de una biblioteca sólo si tiene la referencia, y que sin ella el `using` no compila. Precondiciones: el SDK de `global.json` (10.0.403) y una carpeta vacía con ese `global.json`. Los nombres `Viales.Dominio`, `Viales.Consola` y el tramo `RN-0001-A` de 12,5 km son ILUSTRATIVO: inventados para el ejemplo.

```bash
dotnet --version                       # 10.0.403
dotnet new sln -n Viales               # crea Viales.slnx
dotnet new classlib -n Viales.Dominio -o src/Viales.Dominio --framework net10.0
dotnet new console  -n Viales.Consola -o src/Viales.Consola --framework net10.0
dotnet sln add src/Viales.Dominio src/Viales.Consola
dotnet add src/Viales.Consola reference src/Viales.Dominio
dotnet build
dotnet run --project src/Viales.Consola --no-build
```

`dotnet add … reference` tiene un alias con el sustantivo primero, `dotnet reference add`, que Microsoft recomienda para guiones y documentación (`ARQ` §1.2, L164). `classlib` y `console` son plantillas de `dotnet new`: una biblioteca de clases, que no se ejecuta sola, y una aplicación de consola, que sí. Los dos archivos que se escriben a mano:

```csharp
// src/Viales.Dominio/Tramo.cs — public: sin él, la consola no la ve aun con la referencia
namespace Viales.Dominio;

public class Tramo
{
    public string Codigo { get; }
    public double LongitudKm { get; }

    public Tramo(string codigo, double longitudKm)
    {
        Codigo = codigo;
        LongitudKm = longitudKm;
    }

    public string Describir() => $"Tramo {Codigo}: {LongitudKm} km";
}
```

```csharp
// src/Viales.Consola/Program.cs
using Viales.Dominio;

var tramo = new Tramo("RN-0001-A", 12.5);
Console.WriteLine(tramo.Describir());
```

`Program.cs` no tiene clase ni método `Main`: las plantillas de consola usan instrucciones de nivel superior, y `Console` se usa sin `using System;` porque el SDK agrega `using` globales implícitos ([Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive), 2026-12-08).

Resultado esperado: `dotnet add … reference` escribe `<ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />` en el `.csproj` de la consola; el build da `Build succeeded.` con 0 errores, `Viales.Dominio` se compila antes que `Viales.Consola`, y la corrida escribe `Tramo RN-0001-A: 12.5 km`. El separador decimal depende de la configuración regional: «By default, an interpolated string uses the current culture» ([Microsoft Learn, *String interpolation*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated), 2026-12-08), así que en una computadora en español puede verse `12,5`.

**La falla provocada.** Si se quita la referencia y el `using` queda, el build falla con un error `CS` y código de salida 1 (el número que devuelve cada orden al terminar: 0 dice que terminó bien; los códigos `CS` son del compilador de C#). En la captura L03, con dos bibliotecas, salieron `CS0234` (el espacio de nombres «does not exist», porque `MyProject` existía en el proyecto que fallaba) y `CS0246` (el tipo «could not be found»); con el SDK 10.0.403 y una sola biblioteca, el error es `CS0246`: «The type or namespace name 'Tramos' could not be found (are you missing a using directive or an assembly reference?)» (salida capturada, `Piloto/EJ-N1.1-SALIDA.md`, turno 884). El número entre paréntesis del mensaje es (línea, columna); la pista está al final: *assembly reference* (`ARQ` §1.4). Para quitarla, la orden lleva la ruta del `.csproj`:

```bash
dotnet remove src/Viales.Consola reference src/Viales.Dominio/Viales.Dominio.csproj
```

⚠ **Trampa:** con la ruta de la carpeta, `dotnet remove … reference src/Viales.Dominio` responde «could not be found», **sale con código 0 y no quita nada**; el build siguiente compila y la falla no aparece. Se midió dos veces: con el SDK 10.0.400 (`L05-quitar-con-carpeta.txt`) y con el 10.0.403 (EJ-N1.1, paso 1.10). Leé el mensaje, no sólo el código de salida.

Dónde: pasos con el SDK 10.0.403, `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` (A CONSTRUIR); falla y ciclo, `LAB/capturas/L03`, `L04` y `L05` (revisión `203ebd7`, SDK 10.0.400, dos bibliotecas).

#### 5. Preguntas guía

- ¿Qué proyecto se compila primero, y cómo lo ves en la salida de `dotnet build`?
- Te pasan una solución que no compila con `CS0246` en una línea que usa un tipo de otro proyecto: ¿qué archivo abrís primero, y qué buscás en él?
- ¿Por qué una orden que terminó con código 0 puede no haber hecho lo que pediste?
- ¿Cuándo no aplica? Cuando nada del código necesita estar protegido de otra parte: un prototipo o un guion con pocas reglas. Un segundo proyecto sólo impide lo que su referencia no permite; si no hay nada que impedir, no aporta (`ARQ` §1.6).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Agregué el `using` y no anda: falta instalar algo» | «Falta la referencia: el `.csproj` de la consola no tiene `<ProjectReference>` al dominio» |
| «`dotnet remove` dio 0, ya la quité» | «Dio 0 pero dijo *could not be found*: `dotnet list … reference` muestra que sigue» |
| Los dos proyectos se referencian entre sí «para que se vean» | Una sola flecha, elegida a propósito |

**Antipatrones.** Creer que la carpeta vecina o el nombre del espacio de nombres alcanzan; confiar en el código de salida sin leer el mensaje; agregar la flecha de vuelta para «arreglar» un error y caer en `MSB4006`.

**Puntos clave.**
- El proyecto es lo que se compila; la solución sólo los junta.
- Un proyecto usa los tipos de otro sólo con una `<ProjectReference>`, y esa flecha tiene dirección.
- `using` acorta nombres; no da acceso.
- Para quitar una referencia, la ruta del `.csproj`; y siempre se lee el mensaje.

#### 7. Anexo

Plantilla comentada de la referencia, en el `.csproj` del proyecto que usa al otro:

```xml
<ItemGroup>
  <!-- ¿Qué proyecto necesita usar los tipos de cuál? Esta línea va en el que usa. -->
  <!-- ¿La flecha va hacia el centro (T-N1.2.1)? Si va al revés, no se agrega. -->
  <ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />
</ItemGroup>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Include` | ¿Cuál es la ruta, relativa a este `.csproj`, del `.csproj` al que se apunta? |
| El archivo donde va | ¿Cuál de los dos proyectos es el que usa? |

**Lista de verificación.**
- [ ] La solución lista los dos proyectos (`dotnet sln list`).
- [ ] `dotnet list <proyecto> reference` muestra la flecha en el sentido elegido, y sólo en ése.
- [ ] `dotnet build` da 0 errores y compila primero el proyecto referenciado.
- [ ] Sin la referencia (quitada con la ruta del `.csproj`), el mismo `using` no compila: el build sale con 1 y un error `CS`.
