<a id="u-n4-4"></a>
## U-N4.4 Asistentes, diálogos, estilos

Marca PPS: complementario. El Plan de Trabajo de la PPS no nombra asistentes ni diálogos en lo que se entrega con 60 h<!-- etapa 6: PC:L178, fila «Compromiso» -->; esta unidad entra en el Bloque 1 (I6) y la biblioteca de componentes, en los opcionales (`X`), como dice el marco de referencia ([`MR` §5](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-incrementos)).

**Qué es.** Cuando el panel crece, la misma pieza aparece en muchas pantallas: el alta de un tramo y la de un bacheo se cargan en pasos, y la baja de un tramo y el descarte de una carga piden la misma pregunta antes de actuar. Si cada pantalla escribe su propio asistente y su propio diálogo, cada una termina con un aspecto y un comportamiento distintos. Esta unidad enseña a escribir esas piezas una sola vez, con las decisiones de aspecto y de uso escritas aparte (el sistema de diseño del panel, V2), con estilos que no se filtran ni repiten valores, y a compartirlas entre dos aplicaciones sin copiarlas.

**Para quién.** El practicante (perfiles A, B y C) que ya armó una página Interactive Server y va a sumar al panel cargas en pasos y confirmaciones; en el caso, el alta de un bacheo (E2) y la baja de un tramo, en el panel web Blazor Interactive Server (C2). Quien construya la consola conversacional de la guía 6 usa de aquí los diálogos y la escala de capas ([U-N12.9](#u-n12-9)<!-- etapa 6 -->). Las siglas del caso son las del marco: los escenarios E1 a E7 ([§2](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-escenarios)) y los contextos C1 a C5 ([§3](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-contextos)); C1 es el método, tradicional o SDD.

**Qué deja.** Una biblioteca de clases Razor con un diálogo de confirmación y un asistente de pasos, su hoja de tokens con tema oscuro y su catálogo de uso, que dos aplicaciones usan sin copiarla. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->: la solución de EJ-N4.13 compila, pasan sus 9 pruebas y las dos aplicaciones sirven el mismo asistente; y el lector explica cada una de sus cuatro fallas provocadas.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): el circuito ([T-N4.1.1](#t-n4-1-1)) y los componentes Razor con parámetros y eventos ([T-N4.1.2](#t-n4-1-2)).
- C#: `async`, `await` y `Task`, en [U-N1.0](#u-n1-0)<!-- etapa 6 -->.
- CSS básico: selector, propiedad y valor. Se da por sabido: ninguna unidad del temario lo enseña.

**Ejemplo base.** EJ-N4.13 atraviesa el capítulo: cinco de sus seis temas lo usan. Se presenta aquí una vez, y cada sección muestra sólo los archivos que usa.

**EJ-N4.13 (AC, construido y corrido; `SALIDA.md` del 2026-12-09).**
- **Qué demuestra.** Dos aplicaciones Blazor Interactive Server, el panel de tramos y la captura de bacheos, usan el mismo `Dialog` y el mismo `Wizard` desde una biblioteca de clases Razor, `Componentes`, que trae también su hoja de tokens con tema oscuro y su página de catálogo. Cuatro fallas provocadas: la captura sin `@using`, la captura sin la referencia, la biblioteca con una referencia de más y el panel sin una de las dos líneas que publican las páginas de la biblioteca.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; red para el primer restore. Sin base y sin API: los datos son ILUSTRATIVOS. El panel y su contrato son una copia del esqueleto de la cadena de código (EJ-N1.11, [U-N1.2](#u-n1-2)<!-- etapa 6 -->): `Tramos.Panel` referencia `Tramos.Contracts`.
- **Resultado esperado.** El de la corrida: build con 0 avisos y 0 errores; 9 pruebas en verde (4 del diálogo, 3 del asistente y 2 del criterio de admisión); las dos aplicaciones responden 200 con el mismo marcado del asistente; `/componentes` da 200 en el panel y 404 en la captura.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/` del repositorio de guías, con `README.md` y `SALIDA.md`; la revisión es la del commit que versione la carpeta, todavía pendiente.
- **Los proyectos.**

| Proyecto | Qué es | Referencia a |
| --- | --- | --- |
| `Componentes` | La biblioteca: `Dialog`, `ConfirmationRequest`, `Wizard`, `WizardStep`, la página `/componentes` y `wwwroot/componentes.css` | nada |
| `Tramos.Contracts` | El contrato de la cadena (copia de EJ-N1.11) | nada |
| `Tramos.Panel` | El panel: `/tramos/nuevo` (alta en pasos) y `/tramos` (baja confirmada) | `Contracts`, `Componentes` |
| `Tramos.Captura` | Otra aplicación: la captura de un bacheo en pasos, con «Descartar» confirmado, en tema oscuro | `Componentes` |
| `Componentes.Tests` | Las pruebas de la biblioteca, con bUnit y NUnit, sin navegador | `Componentes` |

La orden con que se corrió, desde la raíz del repositorio de guías (las demás, dentro del contenedor, en `SALIDA.md`; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Lo que no muestra: los clics (siguiente, anterior, confirmar, cancelar) corren en el circuito y los prueba bUnit; en las aplicaciones no se recorrieron con un navegador, porque la imagen del SDK no trae ninguno (`SALIDA.md`, «Lo que sirve a quien escribe»).

**Temas.** [T-N4.4.1 Asistente de pasos](#t-n4-4-1) · [T-N4.4.2 Diálogo de confirmación](#t-n4-4-2) · [T-N4.4.3 Sistema de diseño](#t-n4-4-3) · [T-N4.4.4 CSS aislado, variables, adaptable](#t-n4-4-4) · [T-N4.4.5 Biblioteca de clases Razor](#t-n4-4-5) · [T-N4.4.6 Botones y acciones: jerarquía, orden y estado en curso](#t-n4-4-6)

<a id="t-n4-4-1"></a>
### T-N4.4.1 Asistente de pasos

Marca PPS: complementario (heredada de la unidad) · Escenarios: E2, E1 · Ejemplos: EJ-N4.6 (E\*: la encuesta de Lab-E2E.WebBlazor en `1f02f40`, corrida sin copiar el 2026-12-09, con `SALIDA.md`); EJ-N4.13 (AC, el ejemplo base: el asistente de la biblioteca y sus pruebas)

#### 1. Resumen ejecutivo

**Qué se aprende.** A partir un acto largo en pasos que comparten lo cargado: un componente que muestra un paso por vez, lleva la cuenta del paso y deja los datos en un solo modelo de la página, de modo que volver un paso no borra nada.

**Qué se necesita.** [U-N4.1](#u-n4-1) y el SDK 10.0.403 (o la imagen del SDK).

Algunos actos no entran cómodos en una pantalla: el alta de un tramo pide el código, después las progresivas y después la superficie, y cada parte conviene revisarla antes de seguir. Un asistente de pasos los ordena. La sección muestra dos asistentes corridos: el de una encuesta de un laboratorio público, que además no deja saltar pasos por la dirección, y el de la biblioteca del capítulo, que usan el alta de un tramo y la captura de un bacheo. Sirve a quien arma cualquier carga en pasos del panel, y la página del bacheo (E2) es la primera que lo necesita.

#### 2. Definición

Dos términos de apoyo. Un **acto divisible** es una operación que se puede partir en partes con sentido propio, cada una revisable antes de la siguiente (el alta de un tramo: código, progresivas, superficie). Un **paso** es cada una de esas partes en pantalla.

**¿Cómo se parte una carga larga en partes que se muestran de a una, que no dejan seguir hasta completar la vigente, sin que la persona pierda lo que ya cargó al ir y volver entre ellas?**

**Respuesta: con un asistente de pasos: un componente que dibuja sólo el paso vigente, lleva su número y la navegación, y deja todo lo cargado en un único modelo de la página que comparten los pasos.**

Resuelve la carga larga sin perder datos: como los pasos no guardan nada propio, volver al paso 1 vuelve a mostrar lo que se escribió ahí. En EJ-N4.13 lo prueba `Lo_cargado_se_conserva_al_volver_un_paso`: se escribe `RN99990020` en el paso 1, se avanza, se vuelve, y el campo conserva el valor (`SALIDA.md`, paso 3). El laboratorio de Lab-E2E.WebBlazor lo reserva así: «Solo para actos divisibles» (`src/MovilidadUrbana.Web/Components/Shared/Wizard.razor:L1`, revisión `1f02f40`). **Qué no es:**
- Una página por paso sin estado común: con `/alta/1`, `/alta/2` y `/alta/3` como páginas separadas, cada una con su propio modelo, lo cargado en la primera no existe en la segunda.
- Un formulario largo partido sólo a la vista, con secciones plegables: ahí todo está en pantalla a la vez, y no hay un «paso vigente» que valide antes de seguir.
- Un formulario con pestañas: también muestra una parte por vez y guarda todo en un modelo, pero deja saltar a cualquier pestaña sin completar la vigente.

**¿Quién decide si la persona puede pasar al paso siguiente, y qué pasa si la dirección pide un paso al que todavía no llegó?**

**Respuesta: la página, no el asistente: el asistente sólo avisa que la persona pidió otro paso, y la página concede el cambio o lo niega según lo que ya validó.**

Resuelve el salto de pasos. En EJ-N4.13 el asistente llama a `OnStepChange` con el número pedido, y `AltaDeTramo` no deja avanzar del paso 1 sin código. En la encuesta del laboratorio el paso está en la dirección (`/encuesta/{Paso:int}`), pero no manda: la página lo recorta al «paso máximo alcanzado» (`src/MovilidadUrbana.Web/Components/Pages/Encuesta.razor.cs:L71-L76`, `1f02f40`). Medido en EJ-N4.6: `/encuesta/3` y `/encuesta/2`, pedidos sin pasar por el 1, responden 200 y muestran el paso 1 (`SALIDA.md` de EJ-N4.6, pasos 4 y 5). **Qué no es:** una validación de negocio. Que el código del tramo tenga 10 caracteres lo decide el dominio y lo devuelve la API ([U-N4.3](#u-n4-3)); el asistente sólo impide avanzar con el paso vigente incompleto.

**¿Qué indicador de avance conviene mostrar, y de qué depende la elección?**

**Respuesta: depende de cuántos pasos hay y de si la persona tiene que poder volver a uno anterior; el sistema de diseño del panel (V2) prevé dos.**

Criterio de esta guía, tomado del sistema de diseño del panel:
- **Una línea de pasos, no navegable,** cuando son pocos pasos y cada uno deja un dato que conviene tener a la vista: cada nodo muestra el valor ya cargado, no un rótulo fijo, y no se salta con un clic.
- **Una barra de botones,** cuando son muchos pasos y conviene volver: cada paso alcanzado es un `<button>` (enfocable y activable con el teclado), y el que todavía no se alcanzó va `disabled`, inoperable de verdad.

Los dos llevan un contador «Paso n de N» y el atributo `aria-current="step"` en el paso vigente, para quien usa un lector de pantalla. EJ-N4.13 trae la primera forma en su versión mínima: la línea muestra el rótulo de cada paso, no el valor cargado; mostrar el valor es una mejora A CONSTRUIR. **Qué no es:** una barra de progreso en porcentaje, que dice cuánto falta pero no qué se cargó ni dónde está la persona.

**¿Dónde vive lo cargado mientras la persona avanza, y qué pasa si recarga la página?**

**Respuesta: en un panel Interactive Server vive en la memoria del servidor, dentro del circuito; al recargar se abre otro circuito y lo cargado en pasos se pierde, salvo que se haya guardado del lado del servidor.**

Por eso el sistema de diseño del panel elige la forma del asistente según dónde vive el estado (criterio de esta guía): una **pantalla de origen**, que sólo elige de dónde se parte; un **editor por secciones** en una sola página; o un asistente **lineal**, sólo cuando lo cargado queda guardado del lado del servidor, porque un lineal con el estado en memoria pierde lo hecho al recargar. El alta de EJ-N4.13 es lineal y guarda en la memoria de la página: sirve para enseñar la forma, y un alta real de varios pasos tendría que guardar un borrador. Que la recarga pierda lo cargado no se capturó: pide un navegador (SIN VERIFICAR). **Qué no es:** «el estado está en la dirección». La dirección de la encuesta dice qué paso se pidió; lo cargado no viaja en ella.

```mermaid
flowchart LR
  P["Página: un modelo<br/>(_alta)"] -->|CurrentStep| W["Wizard"]
  W -->|dibuja sólo el vigente| S1["WizardStep 1"]
  W -.-> S2["WizardStep 2"]
  W -.-> S3["WizardStep 3"]
  W -->|"OnStepChange(n)"| P
  P -->|"¿concede?"| W
  S1 -->|"@bind"| P
```

El artefacto de esta sección es una página con un asistente cuyos pasos se enlazan a un solo modelo. La pregunta siguiente es qué se le pregunta a la persona antes de un acto que no se deshace: [T-N4.4.2](#t-n4-4-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta de un tramo en tres pasos (código, progresivas, superficie) de EJ-N4.13, con datos ILUSTRATIVOS y sin API | C4: la superficie se elige en el último paso. C2: sólo el panel web |
| E2 | La captura de un bacheo en tres pasos (tramo, ubicación, medida) con el mismo asistente: es el escenario de la unidad | C2: en la web, con el circuito; la captura sin conexión es de la guía 7 |
| E3 | Fuera del asistente: la geometría se corrige desde QGIS | No aplica: el tema no cambia por el Bloque 1 |
| E4 | El asistente viaja dentro de la solución, como referencia de proyecto: levantar desde cero no suma pasos | Con el SDK de `global.json` |
| E5 | No aplica: «un toque crea el hallazgo» es lo contrario de un acto en pasos (guía 7) | C2: captura MAUI sin conexión |
| E6, E7 | No aplica: la revisión en oficina y el paso del problema a la lista no deciden cómo se parte una carga | — |

En C1 no cambia la forma: con B, la historia dice qué se carga y el flujo de [U-N4.2](#u-n4-2) muestra los pasos; con C, criterio de esta guía, la especificación nombra los pasos, qué valida cada uno y el comportamiento al volver, y el agente no da la tarea por cumplida sin la prueba de «lo cargado se conserva».

#### 4. Ejemplos concretos

**EJ-N4.6 (E\*: Lab-E2E.WebBlazor en `1f02f40`, corrida sin copiar, con `SALIDA.md`).**
- **Qué demuestra.** Una encuesta de tres pasos con un `Wizard` y un `WizardStep` por paso; lo cargado vive en un modelo de la página, y la dirección no deja saltar pasos.
- **Precondiciones.** El clon del repositorio público en la revisión fijada y la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`. El proyecto fija sus propios paquetes y crea un archivo SQLite al arrancar; la encuesta no usa su capa de IA.
- **Resultado esperado.** El de la corrida del 2026-12-09: build 0 avisos y 0 errores; `/encuesta`, `/encuesta/3` y `/encuesta/2` responden 200 y las tres muestran el paso 1, con «Anterior» deshabilitado.
- **Dónde.** El uso, en `src/MovilidadUrbana.Web/Components/Pages/Encuesta.razor` (el `<Wizard>` en la L29) y la regla en `Encuesta.razor.cs` (L71-L76), del repositorio https://github.com/hdcm-dev/Lab-E2E.WebBlazor, revisión `1f02f402054f8b256489e875e10879852dcfc16d`; la salida, en `Ejemplos/01-Clean/EJ-N4.6-Asistente-Encuesta/SALIDA.md` del repositorio de guías.
- **Estilo.** El del laboratorio (clases `mq-…`), no el del panel: es ejemplo del concepto.

Cómo se corrió, desde el clon (la orden de `SALIDA.md`):

```bash
git checkout 1f02f402054f8b256489e875e10879852dcfc16d
docker run --rm -it -v "$PWD":/lab -w /lab/src/MovilidadUrbana.Web \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# dentro del contenedor:
dotnet build
ASPNETCORE_ENVIRONMENT=Development dotnet bin/Debug/net10.0/MovilidadUrbana.Web.dll --urls http://127.0.0.1:5090 &
curl -s http://127.0.0.1:5090/encuesta    # y /encuesta/3, /encuesta/2
```

Para verlo en el navegador del host hay que publicar el puerto (`-p 5090:5090` en `docker run`) y escuchar en todas las interfaces (`--urls http://0.0.0.0:5090`). Las órdenes, desde el clon (`SALIDA.md` de EJ-N4.6, paso 6, con una sola copia de la aplicación):

```bash
docker run --rm -it -p 5090:5090 -v "$PWD":/lab -w /lab/src/MovilidadUrbana.Web \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# dentro del contenedor, ya compilado:
ASPNETCORE_ENVIRONMENT=Development dotnet bin/Debug/net10.0/MovilidadUrbana.Web.dll --urls http://0.0.0.0:5090 &
```

Después, en el navegador del host, `http://localhost:5090/encuesta`. La corrida lo midió desde el host, con una segunda copia publicada en el 5091 pero escuchando sólo en `127.0.0.1` (`SALIDA.md` de EJ-N4.6, paso 6):

```text
$ curl -s -o /dev/null -w 'HTTP %{http_code}\n' http://localhost:5090/encuesta
HTTP 200
$ curl -s -o /dev/null -w 'HTTP %{http_code}\n' http://localhost:5091/encuesta
HTTP 000
```

Con `127.0.0.1`, el pedido que entra por el puerto publicado no encuentra a nadie escuchando, y la conexión se corta.

Lo que devolvió `/encuesta/3` en la corrida (`SALIDA.md` de EJ-N4.6, paso 4):

```text
$ curl -s -o /tmp/e3.html -w 'HTTP %{http_code}\n' http://127.0.0.1:5090/encuesta/3
HTTP 200
$ grep -oE '<li class="mq-paso[^>]*>|Paso [0-9] de [0-9]|data-testid="paso-[0-9]"' /tmp/e3.html
Paso 1 de 3
<li class="mq-paso mq-paso--actual" data-paso="1" aria-current="step">
<li class="mq-paso mq-paso--pendiente" data-paso="2">
<li class="mq-paso mq-paso--pendiente" data-paso="3">
Paso 1 de 3
data-testid="paso-1"
```

«Paso 1 de 3» aparece dos veces: una en el anuncio para lectores de pantalla y otra en el contador visible. Que lo cargado se conserva al volver un paso no se ve en el HTML del servidor (pide clics en el circuito): lo prueba la prueba de punta a punta del laboratorio `PermiteVolverAtrasConservandoLoCargado` (`tests/MovilidadUrbana.E2ETests/EncuestaTests.cs:L87-L88`, `1f02f40`), que este ejemplo no corrió porque pide un navegador.

**EJ-N4.13 (AC, el ejemplo base).** Usa de él el asistente de la biblioteca y las dos páginas que lo montan. Los dos archivos del componente, que se escriben a mano:

```razor
@* src/EJ-N4.13.Componentes/Wizard.razor
   Asistente de pasos, para un acto divisible. El asistente sólo lleva la cuenta del paso y dibuja
   la navegación: lo cargado vive en la página, en un único modelo que comparten todos los pasos,
   así que volver un paso no borra nada. La página decide si concede el cambio (OnStepChange): por
   ejemplo, no deja avanzar con el paso vigente inválido. *@

<CascadingValue Value="this" IsFixed="true">
    <section class="wizard" aria-labelledby="asistente-titulo">
        <header class="wizard__cabecera">
            <h2 class="wizard__titulo" id="asistente-titulo">@Title</h2>
            <ol class="wizard__pasos">
                @for (var numero = 1; numero <= Total; numero++)
                {
                    var paso = numero;
                    <li class="wizard__paso @StepClass(paso)" aria-current="@(paso == CurrentStep ? "step" : null)">
                        <span class="wizard__marca" aria-hidden="true">@paso</span>
                        <span class="wizard__rotulo">@Labels[paso - 1]</span>
                    </li>
                }
            </ol>
            <p class="wizard__contador" role="status">Paso @CurrentStep de @Total</p>
        </header>

        <div class="wizard__cuerpo">@ChildContent</div>

        <footer class="wizard__pie">
            <button type="button" class="btn btn--secundario" data-accion="anterior"
                    disabled="@(CurrentStep == 1 || Busy)" @onclick="PreviousAsync">Anterior</button>
            @if (CurrentStep < Total)
            {
                <button type="button" class="btn btn--primario" data-accion="siguiente"
                        disabled="@Busy" @onclick="NextAsync">Siguiente</button>
            }
            else
            {
                @* En curso: el mismo botón, deshabilitado y con el rótulo del acto que corre; sin
                   spinner. La persona no puede mandarlo dos veces. *@
                <button type="button" class="btn btn--primario" data-accion="confirmar"
                        disabled="@Busy" aria-busy="@(Busy ? "true" : null)"
                        @onclick="OnConfirm">@(Busy ? BusyLabel : ConfirmLabel)</button>
            }
        </footer>
    </section>
</CascadingValue>

@code {
    /// <summary>El nombre del acto completo; lo pone la aplicación.</summary>
    [Parameter, EditorRequired] public string Title { get; set; } = string.Empty;

    /// <summary>Un rótulo por paso, en orden. Su cantidad es el total de pasos.</summary>
    [Parameter, EditorRequired] public IReadOnlyList<string> Labels { get; set; } = [];

    /// <summary>El paso vigente, contado desde 1.</summary>
    [Parameter, EditorRequired] public int CurrentStep { get; set; } = 1;

    /// <summary>Los pasos, cada uno con <see cref="WizardStep" />.</summary>
    [Parameter, EditorRequired] public RenderFragment? ChildContent { get; set; }

    /// <summary>Pedido de cambio de paso: la página decide si lo concede.</summary>
    [Parameter] public EventCallback<int> OnStepChange { get; set; }

    /// <summary>El acto del último paso.</summary>
    [Parameter] public EventCallback OnConfirm { get; set; }

    [Parameter] public string ConfirmLabel { get; set; } = "Confirmar";

    [Parameter] public string BusyLabel { get; set; } = "Confirmando…";

    /// <summary>El acto del último paso está corriendo.</summary>
    [Parameter] public bool Busy { get; set; }

    public int Total => Labels.Count;

    private string StepClass(int paso) =>
        paso < CurrentStep ? "wizard__paso--hecho" : paso == CurrentStep ? "is-active" : string.Empty;

    private Task PreviousAsync() => OnStepChange.InvokeAsync(CurrentStep - 1);

    private Task NextAsync() => OnStepChange.InvokeAsync(CurrentStep + 1);
}
```

```razor
@* src/EJ-N4.13.Componentes/WizardStep.razor
   Un paso del asistente: se dibuja sólo cuando es el vigente. Lo que el paso muestra se enlaza al
   modelo de la página, no a un estado propio del paso. *@

@if (Wizard.CurrentStep == Number)
{
    <div class="wizard__contenido" data-paso="@Number">@ChildContent</div>
}

@code {
    [CascadingParameter] private Wizard Wizard { get; set; } = default!;

    /// <summary>El número del paso, contado desde 1.</summary>
    [Parameter, EditorRequired] public int Number { get; set; }

    [Parameter, EditorRequired] public RenderFragment? ChildContent { get; set; }
}
```

`CascadingValue` le pasa el asistente a todos los componentes de adentro sin declararlo en cada uno, y `WizardStep` lo recibe con `[CascadingParameter]`: así cada paso sabe cuál es el vigente. `ChildContent`, de tipo `RenderFragment`, es el marcado que la página escribe entre `<Wizard>` y `</Wizard>`. `IsFixed="true"` le avisa a Blazor que el valor pasado no va a cambiar, así que no sigue sus cambios. `[EditorRequired]` marca un parámetro como obligatorio: si la página no lo pasa, el compilador avisa. Un `EventCallback` es un parámetro por el que el componente le avisa algo a la página que lo contiene: con `OnStepChange` le pide pasar a otro paso, y la página decide.

La página del alta, en el panel, que concede o niega el cambio de paso:

```razor
@* src/EJ-N4.13.Tramos.Panel/Components/Pages/AltaDeTramo.razor *@
@page "/tramos/nuevo"
@rendermode InteractiveServer
@* El alta de un tramo en tres pasos, con el asistente de la biblioteca. Lo cargado vive en un solo
   modelo de la página (_alta): volver un paso no lo borra. Datos ILUSTRATIVOS: no hay API. *@

<PageTitle>Alta de un tramo</PageTitle>

@if (_resumen is null)
{
    <Wizard Title="Alta de un tramo" Labels="Pasos" CurrentStep="_paso" OnStepChange="CambiarDePaso"
            OnConfirm="ConfirmarAsync" ConfirmLabel="Dar de alta" BusyLabel="Dando de alta…" Busy="_enCurso">
        <WizardStep Number="1">
            <label for="codigo">Código del tramo</label>
            <input id="codigo" @bind="_alta.Codigo" placeholder="RN99990020" />
            @if (_error is not null)
            {
                <p class="error" role="alert">@_error</p>
            }
        </WizardStep>
        <WizardStep Number="2">
            <label for="origen">Progresiva de origen (km)</label>
            <input id="origen" type="number" step="0.001" @bind="_alta.ProgresivaOrigenKm" />
            <label for="destino">Progresiva de destino (km)</label>
            <input id="destino" type="number" step="0.001" @bind="_alta.ProgresivaDestinoKm" />
        </WizardStep>
        <WizardStep Number="3">
            <label for="superficie">Superficie</label>
            <select id="superficie" @bind="_alta.Superficie">
                <option value="Pavimentada">Pavimentada</option>
                <option value="NoPavimentada">No pavimentada</option>
            </select>
        </WizardStep>
    </Wizard>
}
else
{
    <p role="status">@_resumen</p>
}

@code {
    private static readonly string[] Pasos = ["Código", "Progresivas", "Superficie"];

    private readonly AltaEnPasos _alta = new();
    private int _paso = 1;
    private bool _enCurso;
    private string? _error;
    private string? _resumen;

    private void CambiarDePaso(int pedido)
    {
        // Hacia atrás, siempre; hacia adelante, sólo con el paso vigente completo.
        if (pedido > _paso && _paso == 1 && string.IsNullOrWhiteSpace(_alta.Codigo))
        {
            _error = "Escribí el código del tramo para seguir.";
            return;
        }
        _error = null;
        _paso = pedido;
    }

    private async Task ConfirmarAsync()
    {
        _enCurso = true;
        await Task.Delay(500); // ILUSTRATIVO: aquí iría la llamada a la API.
        _enCurso = false;
        _resumen = $"Datos listos para enviar: {_alta.Codigo}, km {_alta.ProgresivaOrigenKm} a {_alta.ProgresivaDestinoKm}, {_alta.Superficie}. Este ejemplo no llama a la API.";
    }

    private sealed class AltaEnPasos
    {
        public string Codigo { get; set; } = string.Empty;
        public decimal ProgresivaOrigenKm { get; set; }
        public decimal ProgresivaDestinoKm { get; set; }
        public string Superficie { get; set; } = "Pavimentada";
    }
}
```

**El paso 3 ofrece el catálogo del caso.** La superficie tiene dos valores, `Pavimentada` y `NoPavimentada` ([`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md), §5.2), y el `<select>` ofrece esos dos, con el texto «No pavimentada» para el segundo, como las otras páginas del alta de la cadena; el diccionario da «Ripio» como ejemplo de valor inválido (§4.3). En un alta real las opciones salen del catálogo, no se escriben en la página. Con este cambio, el ejemplo compila sin avisos, sus 9 pruebas siguen en verde y el paso 5 da lo mismo (paso 17 de `SALIDA.md`): la página recién abierta muestra el paso 1, y las opciones del paso 3 todavía no están en el HTML.

La captura de bacheos usa el mismo asistente con otros tres pasos (Tramo, Ubicación, Medida) y concede cualquier cambio (`OnStepChange="p => _paso = p"`); su página completa está en [T-N4.4.5](#t-n4-4-5). Lo que devolvió el panel en `/tramos/nuevo` (`SALIDA.md` de EJ-N4.13, paso 5):

```text
<section class="wizard" aria-labelledby="asistente-titulo" b-67zqie3w61>
<li class="wizard__paso is-active" aria-current="step" b-67zqie3w61>
<li class="wizard__paso " b-67zqie3w61>
<li class="wizard__paso " b-67zqie3w61>
Paso 1 de 3
<button type="button" class="btn btn--secundario" data-accion="anterior" disabled b-67zqie3w61>
<button type="button" class="btn btn--primario" data-accion="siguiente" b-67zqie3w61>
```

Las tres pruebas del asistente pasaron (`SALIDA.md`, paso 3): `Lo_cargado_se_conserva_al_volver_un_paso`, `En_el_primer_paso_Anterior_esta_deshabilitado` y `En_curso_el_boton_queda_deshabilitado_sin_spinner`. Usan una página mínima de prueba, `tests/EJ-N4.13.Componentes.Tests/AltaDePrueba.razor`, y se escriben con bUnit, que es tema de la guía 2 ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->): no se transcriben aquí.

#### 5. Preguntas guía

- ¿Qué partes del alta de un bacheo tienen sentido propio y se pueden revisar antes de la siguiente? Si no encontrás al menos dos, ¿hace falta un asistente?
  *Pista:* los dos términos de apoyo y el primer bloque de [T-N4.4.1, parte 2](#t-n4-4-1), con su «Qué no es»; los pasos de la captura de EJ-N4.13 están en la parte 4.
- Te pasan un asistente donde cada `WizardStep` tiene su propio campo privado para lo cargado: ¿qué pasa al volver un paso, y qué cambiás?
  *Pista:* el primer bloque de [T-N4.4.1, parte 2](#t-n4-4-1) dice dónde queda lo cargado; la prueba del asistente que vuelve un paso está en la parte 4.
- ¿Quién impide en tu página avanzar con el paso vigente incompleto, y qué ve la persona cuando no puede?
  *Pista:* el segundo bloque de [T-N4.4.1, parte 2](#t-n4-4-1) y la página del alta de EJ-N4.13, en la parte 4.
- Si alguien pega en el navegador la dirección del paso 3 sin haber pasado por el 1, ¿qué tiene que mostrar tu página, y cómo lo comprobás sin navegador?
  *Pista:* el segundo bloque de [T-N4.4.1, parte 2](#t-n4-4-1); la comprobación de EJ-N4.6 con `/encuesta/3` está en la parte 4.
- ¿Cuándo no aplica? Cuando el acto entra cómodo en una pantalla (un formulario corto); cuando los datos no dependen unos de otros y conviene verlos juntos (un editor por secciones); y cuando el asistente sería lineal con lo cargado sólo en memoria y la persona puede tardar o recargar: ahí, o se guarda un borrador del lado del servidor, o se elige otra forma.
  *Pista:* el cuarto bloque de [T-N4.4.1, parte 2](#t-n4-4-1) (dónde vive lo cargado y qué pasa al recargar) y los antipatrones de la parte 6.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Tres páginas `/alta/1`, `/alta/2`, `/alta/3`, cada una con su modelo | Una página con un modelo y un `Wizard` con tres `WizardStep` enlazados a él |
| El asistente decide solo si se avanza | El asistente avisa con `OnStepChange` y la página concede o niega |
| «Paso 2» sin contador ni `aria-current` | Contador «Paso n de N» con `role="status"` y `aria-current="step"` en el vigente |
| `/alta/3` muestra el paso 3 a quien nunca pasó por el 1 | La página recorta al paso máximo alcanzado, como la encuesta de EJ-N4.6 |

**Antipatrones.** Un asistente para dos campos; guardar lo cargado dentro de cada paso; validar en el asistente reglas que son del dominio; un lineal largo con el estado en memoria y sin borrador; puntos de avance que parecen botones y no se pueden activar con el teclado. Una limitación del ejemplo, que no hay que copiar a ciegas: `Wizard` usa un `id` fijo (`asistente-titulo`), así que admite un solo asistente por página.

**Puntos clave.**
- Un asistente sirve para un acto divisible: partes con sentido propio, revisables antes de la siguiente.
- Lo cargado vive en un solo modelo de la página; los pasos sólo lo muestran.
- La página decide si se avanza; la dirección dice qué paso se pidió, no cuál se muestra.
- La forma (origen, editor por secciones, lineal) depende de dónde vive el estado.

#### 7. Anexo

Plantilla comentada de una página con asistente:

```razor
@page "/<ruta>"
@rendermode InteractiveServer

<Wizard Title="<el acto>" Labels="Pasos" CurrentStep="_paso"   @* ¿Cuántos pasos, y con qué rótulo? *@
        OnStepChange="CambiarDePaso"                           @* ¿Quién concede el cambio? *@
        OnConfirm="ConfirmarAsync" ConfirmLabel="<verbo>"      @* ¿Qué verbo dice el último botón? *@
        BusyLabel="<verbo>ndo…" Busy="_enCurso">
    <WizardStep Number="1"> @* ¿Qué campos, enlazados a _modelo? *@ </WizardStep>
    <WizardStep Number="2"> … </WizardStep>
</Wizard>

@code {
    private static readonly string[] Pasos = ["<rótulo 1>", "<rótulo 2>"];
    private readonly Modelo _modelo = new();   // ¿Un solo modelo para todos los pasos?
    private int _paso = 1;
    private bool _enCurso;

    private void CambiarDePaso(int pedido) { /* ¿Qué falta para dejar avanzar? */ }
    private async Task ConfirmarAsync() { /* ¿Dónde se guarda, y qué ve la persona después? */ }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Labels` | ¿Qué parte del acto es cada paso, en palabras de la persona? |
| Modelo | ¿Es uno solo, y vive en la página? |
| `OnStepChange` | ¿Qué condición del paso vigente impide avanzar, y qué mensaje ve la persona? |
| `ConfirmLabel` y `BusyLabel` | ¿Qué verbo exacto, y cómo se dice mientras corre? |
| Forma | ¿Origen, editor por secciones o lineal? ¿Dónde vive el estado si la persona recarga? |

**Lista de verificación.**
- [ ] El acto es divisible: cada paso tiene sentido propio.
- [ ] Todos los pasos se enlazan a un solo modelo de la página.
- [ ] Volver un paso conserva lo cargado, y hay una prueba que lo muestra.
- [ ] La página no deja avanzar con el paso vigente incompleto ni saltar pasos por la dirección.
- [ ] El paso vigente lleva `aria-current="step"` y el contador se anuncia.
- [ ] La recarga está decidida: borrador del lado del servidor, o declarada SIN VERIFICAR.
- [ ] Las opciones de un catálogo salen del catálogo, no de la página.

**Fuentes.**
- Lab-E2E.WebBlazor (repositorio público), https://github.com/hdcm-dev/Lab-E2E.WebBlazor, revisión `1f02f40` (consultado el 2026-12-09): `src/MovilidadUrbana.Web/Components/Shared/Wizard.razor` (L1), `Components/Pages/Encuesta.razor` (L29) y `Encuesta.razor.cs` (L71-L76).
- `Ejemplos/01-Clean/EJ-N4.6-Asistente-Encuesta/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md` del repositorio de guías (corridas del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).
- `01-Marco-De-Referencia/Caso-De-Estudio.md` del repositorio de guías, §4.3 y §5.2.

<a id="t-n4-4-2"></a>
### T-N4.4.2 Diálogo de confirmación

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · Ejemplos: EJ-N4.13 (AC, el ejemplo base: `Dialog`, sus pruebas y la baja de un tramo); el diálogo de Lab-E2E.WebBlazor en `1f02f40`, citado por su revisión como contraste, sin corrida

#### 1. Resumen ejecutivo

**Qué se aprende.** A pedirle a la persona una decisión antes de un acto que no se deshace, con un diálogo que nombra lo que se pierde, dice la consecuencia y usa el verbo exacto, y que la página llama donde ocurre el acto y del que recibe la respuesta.

**Qué se necesita.** [U-N4.1](#u-n4-1), `async` y `await` ([U-N1.0](#u-n1-0)<!-- etapa 6 -->), y el SDK 10.0.403.

Dar de baja un tramo o descartar un bacheo cargado son actos que no se deshacen con un clic. Antes de hacerlos, el panel pregunta. La sección enseña un diálogo que es estado del componente, sin JavaScript, y cuánta fricción poner según el daño. Le sirve a quien arma cualquier baja del panel, y a la guía 6, cuya consola conversacional usa estos diálogos ([U-N12.9](#u-n12-9)<!-- etapa 6 -->).

#### 2. Definición

Tres términos de apoyo. Un **modal** es una ventana que se pone por encima de la página y no deja usar lo de abajo hasta que se cierra. Un **velo** es la capa semitransparente que tapa la página detrás del modal. `TaskCompletionSource<bool>` es una clase de .NET que da una tarea (`Task<bool>`) que alguien completa más tarde, a mano: aquí la completa el botón que toca la persona.

**¿Cómo se le pide a la persona que decida, antes de un acto que no se deshace, sabiendo exactamente qué va a perder?**

**Respuesta: con un diálogo de confirmación: un modal que nombra lo que se afecta, dice la consecuencia en una oración y ofrece dos botones, «Cancelar» primero y el verbo exacto después, y que le devuelve a la página la decisión.**

Resuelve el acto por error: la persona ve el nombre del tramo y la consecuencia antes de confirmar. En EJ-N4.13 la página escribe `await _dialogo.ConfirmAsync(…)` donde ocurre el acto y recibe `true` si la persona confirmó o `false` si canceló; las pruebas lo muestran con un clic en cada botón (`Confirmar_devuelve_true_y_cierra`, `Cancelar_devuelve_false_y_cierra`, `SALIDA.md`, paso 3). El laboratorio lo define igual: «Decisión de la persona: confirmó o canceló.» (`src/MovilidadUrbana.Web/Components/Shared/Dialog.razor.cs:L18`, `1f02f40`). **Qué no es:**
- El aviso de reconexión, que aparece cuando se corta el circuito y no pide ninguna decisión. El laboratorio lo dice en su propio aviso: «No es un modal: cortar la interacción con un velo mientras el circuito vuelve no agrega nada» (`src/MovilidadUrbana.Web/Components/Shared/ReconnectionNotice.razor:L2`, `1f02f40`).
- `confirm()` del navegador: una ventana del sistema, con el aspecto del navegador y sin la forma del panel, que el sistema de diseño del panel no usa.
- Un aviso que no pide decisión: si no hay nada que elegir, no hace falta un modal.

**¿Cuánta resistencia conviene poner antes de un acto, y de qué depende?**

**Respuesta: la proporcional al daño y a la reversibilidad: cuanto más se pierde y menos se puede deshacer, más pasos y más atención pide la guarda.**

Resuelve el «aceptar sin leer»: un mismo modal para todo enseña a confirmar por reflejo. Criterio de esta guía, tomado del sistema de diseño del panel, en seis peldaños:

| Peldaño | Guarda | En el caso (ILUSTRATIVO) |
| --- | --- | --- |
| 1 | Ninguna: el acto es reversible y barato | Cambiar el orden de la lista de tramos |
| 2 | Un aviso que no bloquea | «Hay cambios sin guardar» |
| 3 | Una confirmación en línea, dentro de lo que la persona ya está mirando | Quitar un valor cargado en un paso |
| 4 | Un modal con el nombre de lo que se afecta | Dar de baja el tramo `RN99990020` (EJ-N4.13) |
| 5 | Un modal con el alcance contado | Dar de baja un tramo que tiene bacheos, con su número a la vista: «el tramo tiene 3 bacheos» (fuera del caso, ILUSTRATIVO: el caso no fija si la baja lógica alcanza a los bacheos; la baja que construye EJ-N4.20 borra la fila, [T-N4.4.6](#t-n4-4-6)) |
| 6 | Una confirmación escalonada: la persona escribe el nombre para habilitar el botón | Una baja en masa, como todos los tramos de una ruta (fuera del caso, ILUSTRATIVO: el caso no tiene bajas en masa, y la baja de una ruta no existe en la API) |

El sexto peldaño existe en el laboratorio: su diálogo no habilita el botón hasta que lo escrito coincide con el valor esperado (`src/MovilidadUrbana.Web/Components/Shared/Dialog.razor.cs:L35-L36`, `1f02f40`). EJ-N4.13 implementa el cuarto. **Qué no es:** «confirmar todo». Una guarda en un acto reversible es ruido, y la persona aprende a saltarla.

**¿Dónde vive el diálogo y cómo lo abre la página, sin que el componente dependa de una función de JavaScript?**

**Respuesta: el diálogo es estado del componente: la página lo monta una vez, guarda su referencia con `@ref` y llama a `ConfirmAsync`; mientras hay un pedido el componente se dibuja, y al responder se borra y completa la tarea.**

Resuelve dos cosas. No hay una función global que abrir ni cerrar, y por eso el diálogo se prueba sin navegador: las cuatro pruebas de `DialogTests` corren con bUnit, que no tiene JavaScript, y pasan (`SALIDA.md`, paso 3). Y el diálogo se dibuja sólo cuando hace falta: en `/tramos` hay 0 diálogos abiertos hasta que la persona toca «Dar de baja» (`SALIDA.md`, paso 6). Un segundo pedido con el diálogo abierto se rechaza con una excepción (`Un_segundo_pedido_con_el_dialogo_abierto_se_rechaza`): el sistema de diseño del panel no apila modales, porque dos preguntas a la vez no se pueden responder. **Qué no es:** el diálogo del laboratorio, que se abre y se cierra llamando a funciones globales de JavaScript, `mqDialogo.abrir` y `mqDialogo.cerrar` (`src/MovilidadUrbana.Web/Components/Shared/Dialog.razor.cs:L42`, L48, `1f02f40`), sobre el elemento `<dialog>` del navegador. Es lo que [T-N4.6.1](#t-n4-6-1) llama función global, y lo que el panel no hace.

```mermaid
sequenceDiagram
  participant P as Página (ListaDeTramos)
  participant D as Dialog
  participant U as Persona
  P->>D: ConfirmAsync(pedido)
  D->>D: guarda el pedido y crea la tarea
  D-->>U: modal con el nombre del tramo
  U->>D: «Cancelar» o «Dar de baja»
  D->>D: borra el pedido
  D-->>P: la tarea termina: false o true
  P->>P: si es true, da de baja
```

**Lo que este diálogo todavía no hace.** No lleva el foco al modal al abrirse, no lo atrapa adentro mientras está abierto y no se cierra con la tecla Escape: no se implementó ni se midió (`SALIDA.md`, «Lo que sirve a quien escribe»). Un modal accesible lo necesita; queda A CONSTRUIR y se verifica con [T-N4.7.4](#t-n4-7-4).

El artefacto de esta sección es un diálogo que devuelve una decisión. Pregunta siguiente: ¿dónde quedan escritas las decisiones que hacen que el diálogo y el asistente se vean y se usen igual en todo el panel? ([T-N4.4.3](#t-n4-4-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La baja de un tramo, con el código en el título del diálogo (EJ-N4.13, `/tramos`; datos ILUSTRATIVOS, sin API) | C3: la baja lógica de un tramo es del Bloque 1 ([U-N2.5](#u-n2-5)<!-- etapa 6 -->). Si alcanza a sus bacheos el caso no lo fija (SIN VERIFICAR); si los alcanzara, pediría el peldaño 5 |
| E2 | Descartar un bacheo cargado en la captura, con el mismo diálogo | C2: en la web; sin conexión, la guía 7 |
| E3 | La geometría se corrige desde QGIS: el diálogo no participa | No aplica |
| E4 | El diálogo viaja en la biblioteca y no pide nada al levantar desde cero | Con el SDK de `global.json` |
| E5 | No aplica: la captura de un toque no pregunta | C2: captura MAUI sin conexión |
| E6, E7 | No aplica: no deciden cómo se confirma un acto | — |

En C1, con B, el criterio de aceptación de la baja dice qué se nombra y qué pasa si la persona cancela; con C, criterio de esta guía, la especificación lleva el peldaño de cada acto destructivo y la prueba de «cancelar no cambia nada».

#### 4. Ejemplos concretos

**EJ-N4.13 (AC, el ejemplo base).** Usa el diálogo, su pedido y la baja de un tramo. Los archivos que se escriben a mano:

```csharp
// src/EJ-N4.13.Componentes/ConfirmationRequest.cs
namespace Componentes;

/// <summary>
/// Lo que la página le pide al diálogo. El título nombra lo que se va a perder (la aplicación pone
/// el nombre de su objeto); el aviso dice qué pasa después; el rótulo de la acción es el verbo exacto.
/// </summary>
/// <param name="Title">La pregunta, con el nombre de lo que se afecta.</param>
/// <param name="Notice">La consecuencia, en una oración.</param>
/// <param name="ActionLabel">El verbo del botón que confirma; nunca «Aceptar».</param>
/// <param name="Destructive">Si el acto no se deshace: el botón usa la variante de peligro.</param>
public sealed record ConfirmationRequest(string Title, string Notice, string ActionLabel, bool Destructive = true);
```

```razor
@* src/EJ-N4.13.Componentes/Dialog.razor
   Diálogo de confirmación. Es estado del componente, no una función global de JavaScript: la
   página lo monta una vez, guarda su referencia con @ref y llama a ConfirmAsync donde ocurre el
   acto. ConfirmAsync devuelve la decisión de la persona: true si confirmó, false si canceló. *@

@if (_request is { } request)
{
    <div class="modal-overlay is-open">
        <div class="modal" role="dialog" aria-modal="true" aria-labelledby="dialogo-titulo"
             aria-describedby="dialogo-aviso">
            <h2 class="modal__titulo" id="dialogo-titulo">@request.Title</h2>
            <p class="modal__aviso" id="dialogo-aviso">@request.Notice</p>
            <div class="modal__pie">
                @* Cancelar va primero y es la acción segura. *@
                <button type="button" class="btn btn--secundario" data-accion="cancelar"
                        @onclick="() => Close(false)">Cancelar</button>
                <button type="button" class="btn @ActionClass" data-accion="confirmar"
                        @onclick="() => Close(true)">@request.ActionLabel</button>
            </div>
        </div>
    </div>
}

@code {
    private ConfirmationRequest? _request;
    private TaskCompletionSource<bool>? _decision;

    private string ActionClass => _request?.Destructive == true ? "btn--danger" : "btn--primario";

    /// <summary>Si el diálogo está abierto.</summary>
    public bool IsOpen => _request is not null;

    /// <summary>
    /// Abre el diálogo y espera la decisión. Un segundo pedido mientras hay uno abierto se rechaza:
    /// dos preguntas a la vez no se pueden responder.
    /// </summary>
    public Task<bool> ConfirmAsync(ConfirmationRequest request)
    {
        if (_request is not null)
            throw new InvalidOperationException("Ya hay una confirmación abierta.");

        _request = request;
        _decision = new TaskCompletionSource<bool>(TaskCreationOptions.RunContinuationsAsynchronously);
        StateHasChanged();
        return _decision.Task;
    }

    private void Close(bool confirmed)
    {
        var decision = _decision;
        _request = null;
        _decision = null;
        decision?.SetResult(confirmed);
    }
}
```

`ConfirmationRequest` es un `record` posicional: con los parámetros entre paréntesis declara, en una línea, un tipo de datos con una propiedad por parámetro, que se fija al crearlo. `StateHasChanged()` le pide a Blazor que vuelva a dibujar el componente: sin esa línea, el modal no aparecería hasta el próximo evento. `RunContinuationsAsynchronously` hace que el código que espera la decisión siga después de que el botón terminó de cerrar el diálogo, y no en medio. Su estilo aislado, `Dialog.razor.css`, está en [T-N4.4.4](#t-n4-4-4).

La página que lo usa:

```razor
@* src/EJ-N4.13.Tramos.Panel/Components/Pages/ListaDeTramos.razor *@
@page "/tramos"
@rendermode InteractiveServer
@* La lista de tramos y la baja de uno, confirmada con el diálogo de la biblioteca. El diálogo se monta una vez y la
   página lo llama donde ocurre el acto. Datos ILUSTRATIVOS en memoria: no hay API. *@

<PageTitle>Tramos</PageTitle>

<h1>Tramos</h1>

<ul>
    @foreach (var codigo in _tramos)
    {
        <li>
            @codigo
            <button type="button" class="btn btn--danger" @onclick="() => DarDeBajaAsync(codigo)">Dar de baja</button>
        </li>
    }
</ul>

@if (_ultimo is not null)
{
    <p role="status">@_ultimo</p>
}

<Dialog @ref="_dialogo" />

@code {
    private readonly List<string> _tramos = ["RN99990020", "RN99990030"];
    private Dialog _dialogo = default!;
    private string? _ultimo;

    private async Task DarDeBajaAsync(string codigo)
    {
        var confirmo = await _dialogo.ConfirmAsync(new ConfirmationRequest(
            Title: $"¿Dar de baja el tramo {codigo}?",
            Notice: "El tramo deja de aparecer en el listado y en el mapa.",
            ActionLabel: "Dar de baja"));

        if (!confirmo)
        {
            _ultimo = $"Cancelado: {codigo} sigue en el listado.";
            return;
        }

        _tramos.Remove(codigo);
        _ultimo = $"{codigo} salió del listado de este ejemplo (sin API).";
    }
}
```

Los dos códigos son los tramos del conjunto de ejemplo del caso (`Caso-De-Estudio.md`, §3.1), ILUSTRATIVOS. Lo que devolvió `/tramos` (`SALIDA.md`, paso 6):

```text
$ curl -s -o /tmp/t.html -w 'HTTP %{http_code}\n' http://127.0.0.1:5081/tramos
HTTP 200
$ grep -oE '<li>[^<]*RN[0-9]+|role="dialog"' /tmp/t.html; echo "diálogos abiertos: $(grep -c 'role="dialog"' /tmp/t.html)"
<li>RN99990020
<li>RN99990030
diálogos abiertos: 0
```

Las cuatro pruebas de `DialogTests` (`SALIDA.md`, paso 3) cubren lo que el HTML del servidor no muestra: que no dibuja nada hasta el pedido, que confirmar devuelve `true` y cierra, que cancelar devuelve `false` y cierra, y que un segundo pedido se rechaza. Se escriben con bUnit ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->).

**El diálogo del laboratorio, como contraste** (Lab-E2E.WebBlazor, `1f02f40`, sin corrida): `src/MovilidadUrbana.Web/Components/Shared/Dialog.razor` y `Dialog.razor.cs`. Lo monta una sola vez un anfitrión del layout (`<DialogHost />`, `Components/Layout/MainLayout.razor:L15`) y lo gobierna un servicio de diálogos (`AddScoped<IDialogService, DialogService>`, `Program.cs:L41`); la página de localidades lo llama con `Dialogs.ConfirmAsync(…)` (`Components/Pages/Localidades.razor.cs:L263`). Trae la confirmación escrita (peldaño 6), y se abre con funciones globales de JavaScript (L42, L48).

#### 5. Preguntas guía

- ¿Qué acto sobre un tramo no se deshace y pide confirmación, y en qué peldaño va? ¿Y la baja de un tramo que tiene bacheos?
  *Pista:* la tabla de peldaños del segundo bloque de [T-N4.4.2, parte 2](#t-n4-4-2); la baja que el servidor rechaza, en [T-N4.4.6, parte 4](#t-n4-4-6) (EJ-N4.20).
- ¿Qué queda igual si la persona cancela? Escribí la prueba que lo muestra.
  *Pista:* el primer bloque de [T-N4.4.2, parte 2](#t-n4-4-2) y el párrafo de `DialogTests` en la parte 4, que dice qué cubre cada prueba. El código no está en la guía: está en `tests/EJ-N4.13.Componentes.Tests/` del ejemplo, y bUnit se enseña en la guía 2 ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->).
- Te pasan un diálogo que dice «¿Está seguro?» con «Aceptar» y «Cancelar»: ¿qué tres cosas le faltan?
  *Pista:* la respuesta del primer bloque de [T-N4.4.2, parte 2](#t-n4-4-2) y el par malo y bueno de la parte 6.
- ¿Por qué el diálogo de EJ-N4.13 se puede probar sin navegador y el del laboratorio no?
  *Pista:* el tercer bloque de [T-N4.4.2, parte 2](#t-n4-4-2) y el diálogo del laboratorio, como contraste, al final de la parte 4.
- ¿Cuándo no aplica? Cuando el acto se deshace en un clic (peldaño 1: sin guarda); cuando no hay decisión que tomar (un aviso, o el aviso de reconexión); y cuando ya hay un diálogo abierto: no se apila otro, se transforma el que está (criterio de esta guía: EJ-N4.13 no lo implementa, rechaza el segundo pedido).
  *Pista:* el peldaño 1 de la tabla y el «Qué no es» del primer bloque de [T-N4.4.2, parte 2](#t-n4-4-2); el segundo pedido, en las pruebas de la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «¿Está seguro?» · «Aceptar» | «¿Dar de baja el tramo RN99990020?» · «El tramo deja de aparecer en el listado y en el mapa.» · «Dar de baja» |
| `confirm("¿Borrar?")` del navegador | `Dialog` del sistema de diseño, con el nombre y la consecuencia |
| El mismo modal para todo | La guarda según el peldaño: ninguna para lo reversible, el nombre escrito para lo que borra mucho |
| El diálogo se abre con una función global de JavaScript | El diálogo es estado del componente; la página llama a `ConfirmAsync` |
| La acción de peligro va primero | «Cancelar» primero; el verbo, con la variante de peligro, después |

**Antipatrones.** Dos modales apilados; un diálogo por página, cada uno escrito de nuevo; el botón que confirma rotulado «Aceptar» o «Sí»; una guarda en lo reversible; un modal sin foco ni Escape presentado como accesible. Una limitación del ejemplo: los `id` del título y del aviso son fijos (`dialogo-titulo`, `dialogo-aviso`), así que admite un diálogo por página, que es lo que pide «no apilar».

**Puntos clave.**
- El diálogo nombra lo que se pierde, dice la consecuencia y usa el verbo exacto; «Cancelar» va primero.
- La fricción es proporcional al daño y a la reversibilidad.
- Es estado del componente: la página llama a `ConfirmAsync` y recibe la decisión; no hay funciones globales.
- No se apilan modales.
- Foco y Escape: A CONSTRUIR en este ejemplo.

#### 7. Anexo

El artefacto es el pedido de confirmación (`ConfirmationRequest`), que no tiene archivo de plantilla: se comenta aquí.

| Campo | Pregunta que lo completa |
| --- | --- |
| `Title` | ¿Qué se pierde, con su nombre propio? |
| `Notice` | ¿Qué pasa después, en una oración? ¿Se puede deshacer? |
| `ActionLabel` | ¿Cuál es el verbo exacto del acto? (nunca «Aceptar») |
| `Destructive` | ¿El acto no se deshace? Entonces el botón va con la variante de peligro |
| Peldaño | ¿Cuánto daño hace y cuán reversible es? (1 a 6) |

**Lista de verificación.**
- [ ] El título nombra lo que se afecta; el aviso dice la consecuencia; el botón dice el verbo.
- [ ] «Cancelar» va primero, y cancelar no cambia nada (hay una prueba).
- [ ] El peldaño está elegido por daño y reversibilidad, no por costumbre.
- [ ] El diálogo no usa funciones globales de JavaScript y se prueba sin navegador.
- [ ] Un segundo pedido con el diálogo abierto no apila otro modal.
- [ ] El foco entra al modal, queda adentro y vuelve al cerrar; Escape cancela: capturado, o declarado SIN VERIFICAR.

**Fuentes.**
- Lab-E2E.WebBlazor, revisión `1f02f40` (cita completa en [T-N4.4.1](#t-n4-4-1)): `src/MovilidadUrbana.Web/Components/Shared/Dialog.razor.cs` (L18, L35-L36, L42, L48), `Dialog.razor`, `ReconnectionNotice.razor` (L2) y `Components/Pages/Localidades.razor.cs` (L263).
- `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).

<a id="t-n4-4-3"></a>
### T-N4.4.3 Sistema de diseño

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · Ejemplos: EJ-N4.7 (E\*: `Tokens.css` de Lab-E2E.WebBlazor en `1f02f40`, corrido sin copiar el 2026-12-09, con `SALIDA.md`); EJ-N4.13 (AC, el ejemplo base: el catálogo `/componentes` y la hoja de la biblioteca); EJ-N4.19 (AC, guía 1: la hoja del cascarón, ver [U-N4.9](#u-n4-9))

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir el sistema de diseño (las decisiones de aspecto y de uso) de la biblioteca de componentes que las implementa, y a dejar esas decisiones escritas, aparte del código: qué valores hay, qué componente se usa cuándo y qué no se escribe en una pantalla.

**Qué se necesita.** [U-N4.1](#u-n4-1); CSS básico (se da por sabido).

Veinte componentes que funcionan no alcanzan si nadie dice cuál usar cuándo: la interfaz diverge igual. El panel usa el sistema de diseño del panel (V2), que la guía describe con ejemplos propios. La sección muestra dónde vive cada decisión (la hoja de tokens, el catálogo de uso, el host y la página) y por qué una segunda hoja de estilos es deuda. Le sirve a quien agrega una pantalla y a quien revisa una ajena.

#### 2. Definición

Un término de apoyo. Un **token** es un valor visual con nombre (un color, un espaciado, un radio) que se define una vez y se usa por su nombre: `var(--ink)` en vez de `#0d2622`.

**¿Dónde quedan escritas las decisiones de aspecto y de uso de cada componente, aparte de su código?**

**Respuesta: en el sistema de diseño: el cuerpo de decisiones (paleta con su contraste, espaciado, tipografía, estados y criterio de uso de cada componente) que la biblioteca de componentes materializa.**

Resuelve la divergencia: con las decisiones escritas, dos pantallas usan el mismo componente por la misma razón. La guía de UX de Lab-Documentos lo dice así: «La biblioteca es la implementación —los componentes Razor, los controles MAUI, el paquete de estilos—; el sistema de diseño es el cuerpo de decisiones que la biblioteca materializa: escala tipográfica, paleta con sus ratios de contraste, unidad de espaciado, criterios de uso de cada componente, comportamiento de estados» (guía de UX de Lab-Documentos, en adelante `DOC-UX`<!-- etapa 6: DOC-UX:L65 -->, `19fa5b9`). En EJ-N4.13 las decisiones viven en dos lugares: los valores, en `componentes.css` ([T-N4.4.4](#t-n4-4-4)), y el criterio de uso, en la página `/componentes`, que el panel sirve con 200 (`SALIDA.md`, paso 8). **Qué no es:**
- La biblioteca de componentes: «Se puede tener biblioteca sin sistema, y es la situación habitual» (`DOC-UX`<!-- etapa 6: DOC-UX:L65 -->).
- Un catálogo con el aspecto de cada componente «y sin una línea sobre cuándo usar cada uno. La interfaz diverge igual, ahora con componentes consistentes mal aplicados» (`DOC-UX`<!-- etapa 6: DOC-UX:L413 -->). Por eso el catálogo de EJ-N4.13 tiene las columnas «Cuándo usarlo» y «Cuándo no».

**¿Qué capas tiene un sistema de diseño en una aplicación, y cuál puede tocar quien arma una pantalla nueva?**

**Respuesta: cuatro: el paquete (tokens, clases y comportamiento), la hoja de la aplicación, el host (el `App.razor`, que fija el orden de carga) y la página; una pantalla nueva sólo compone clases que ya existen y no escribe CSS.**

Resuelve la erosión: si cada pantalla escribe sus colores, el tema oscuro y el cambio de marca dejan de funcionar. Criterio de esta guía, tomado del sistema de diseño del panel:
- **El paquete** no se toca desde una aplicación.
- **El host** se toca al crear la aplicación (qué hoja va primero) y después casi nunca.
- **La página** sólo compone clases; un `style=` en línea queda para un valor puntual (un ancho de columna), nunca para color, borde ni sombra.
- **La segunda hoja es deuda, no un punto de extensión:** una hoja propia de la aplicación que repite y cambia la del paquete termina siendo otra versión que diverge. Un proyecto nuevo no la crea.

**Qué no es:** un *framework* de CSS (Bootstrap, por ejemplo), que trae clases genéricas pero no las decisiones del producto. Los ejemplos de esta guía no lo usan.

**La regla vale también para los ejemplos de esta guía.** EJ-N4.13 y EJ-N4.19 se construyeron en paralelo y cada uno trae su hoja: `componentes.css` de la biblioteca y `tokens.css` del cascarón. Los dos definen los mismos nombres con valores distintos: `--danger` es `#a3262f` en una y `#d63a4a` en la otra, y `--radius`, `13px` y `20px`. Es exactamente la segunda hoja: la unificación queda A CONSTRUIR, con una corrida de los dos ejemplos.

**¿Cómo se replica un sistema de diseño que se admira sin copiar también sus errores?**

**Respuesta: se replica su forma (tokens, convención de nombres, cascarón, diálogos, recorridos) y se miden sus valores antes de adoptarlos; lo que el sistema hace hoy no es un requisito.**

Resuelve la herencia de defectos. EJ-N4.7 lo muestra en un sistema público: `Tokens.css` del laboratorio cumple su regla («ningún `.razor`, `.razor.css` ni `.cs` escribe un color, una tipografía o un espaciado», `src/MovilidadUrbana.Web/wwwroot/css/Tokens.css:L4-L5`, `1f02f40`), y aun así uno de sus tokens de texto no llega al contraste mínimo ([T-N4.4.4](#t-n4-4-4)). **Qué no es:** «el mismo estilo», copiado tal cual. El sistema de diseño del panel (V2) se replica en las guías con una hoja mínima propia y valores neutros de ejemplo, no medidos como marca.

El artefacto de esta sección es la decisión escrita: el catálogo con su criterio de uso y una sola hoja de tokens. La pregunta siguiente es cómo se escribe el estilo de cada componente sin que se filtre ni repita valores ([T-N4.4.4](#t-n4-4-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las pantallas del tramo (lista, alta) componen clases del sistema y no escriben CSS | C2: el panel web |
| E2 | La captura del bacheo usa los mismos componentes y el mismo catálogo | C2: en la web; la app de la guía 7 usa V2 donde aplique |
| E3 | No aplica: QGIS no usa el sistema de diseño del panel | — |
| E4 | La hoja y el catálogo viajan con el repositorio; sin CDN de terceros | Con el SDK de `global.json` |
| E5 | No aplica en esta guía (guía 7) | C2: captura MAUI |
| E6, E7 | No aplica: no deciden el aspecto | — |

En C1 la diferencia es de entrada: con B, el criterio de aceptación de una pantalla nombra los componentes del catálogo que usa; con C, criterio de esta guía, el catálogo y la hoja de tokens entran a la especificación, y el agente no escribe un color.

#### 4. Ejemplos concretos

**EJ-N4.7 (E\*: Lab-E2E.WebBlazor en `1f02f40`, corrido sin copiar, con `SALIDA.md`).**
- **Qué demuestra.** Un sistema de diseño con una sola hoja de tokens, enlazada antes que la de componentes, cuya regla «ningún color fuera de los tokens» se puede verificar con una búsqueda; y que tokens no es lo mismo que accesible.
- **Precondiciones.** El clon del repositorio público en la revisión fijada y la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; la aplicación se compila y arranca como en EJ-N4.6 ([T-N4.4.1](#t-n4-4-1)). El programa `contraste.cs`, de la carpeta del ejemplo.
- **Resultado esperado.** El de la corrida del 2026-12-09: `/encuesta` enlaza primero `css/Tokens.…css` y después `css/Componentes.…css`; 61 tokens definidos; ningún token usado sin definir; ningún color literal fuera de `Tokens.css`; `--color-text-tertiary` da 3,48:1.
- **Dónde.** `src/MovilidadUrbana.Web/wwwroot/css/Tokens.css` y `Componentes.css` de Lab-E2E.WebBlazor (cita completa en [T-N4.4.1](#t-n4-4-1)), revisión `1f02f402054f8b256489e875e10879852dcfc16d`; la salida y `contraste.cs`, en `Ejemplos/01-Clean/EJ-N4.7-Tokens-CSS/` del repositorio de guías.
- **Estilo.** El del laboratorio (`--color-…`, `--space-…`), no el del panel: es ejemplo del concepto.

Lo que midió la corrida (`SALIDA.md` de EJ-N4.7, pasos 6 a 9):

```text
$ grep -oE '<link rel="stylesheet" href="[^"]*css/[^"]*"' /tmp/e1.html
<link rel="stylesheet" href="css/Tokens.6kljhbj10y.css"
<link rel="stylesheet" href="css/Componentes.d4s9dw80fq.css"
$ grep -cE '^\s*--[a-z0-9-]+:' wwwroot/css/Tokens.css
61
$ comm -13 /tmp/definidos /tmp/usados
[rc=0]
$ grep -rnE '#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b|rgba?\(' --include=*.css --include=*.razor --include=*.cs --exclude-dir=bin --exclude-dir=obj . | grep -v '^./wwwroot/css/Tokens.css:'
[rc=1]
```

`comm` no imprime nada: ningún token usado falta en `Tokens.css`. El último `grep` no encuentra nada y por eso sale con 1: no hay colores literales fuera de la hoja de tokens. El patrón no ve un color con nombre (`red`), `hsl(…)` ni un valor armado en C#.

**EJ-N4.13 (AC, el ejemplo base).** Usa el catálogo de la biblioteca, que se escribe a mano:

```razor
@* src/EJ-N4.13.Componentes/Pages/Catalogo.razor *@
@page "/componentes"
@* El catálogo de la biblioteca: qué componente hay y cuándo se usa cada uno. Es una página de la
   biblioteca, así que la aplicación que la quiera mostrar tiene que sumar este ensamblado a su
   enrutador y a sus endpoints (AdditionalAssemblies). *@

<PageTitle>Componentes compartidos</PageTitle>

<h1>Componentes compartidos</h1>

<table class="catalogo">
    <thead>
        <tr><th>Componente</th><th>Cuándo usarlo</th><th>Cuándo no</th></tr>
    </thead>
    <tbody>
        <tr>
            <td><code>Dialog</code> con <code>ConfirmAsync</code></td>
            <td>Antes de un acto que no se deshace: el título nombra lo que se pierde y el botón dice el verbo.</td>
            <td>Para un acto que se deshace en un clic, ni para avisar algo que no pide decisión.</td>
        </tr>
        <tr>
            <td><code>Wizard</code> y <code>WizardStep</code></td>
            <td>Para un acto divisible, cuando cada paso necesita lo cargado en los anteriores.</td>
            <td>Para un formulario corto que entra en una pantalla.</td>
        </tr>
    </tbody>
</table>
```

En el panel, `/componentes` respondió 200 con `<h1>Componentes compartidos</h1>` (`SALIDA.md`, paso 8). Cómo llega a la aplicación una página de la biblioteca es de [T-N4.4.5](#t-n4-4-5). La hoja `componentes.css`, completa, está en [T-N4.4.4](#t-n4-4-4).

**EJ-N4.19 (AC, ver [U-N4.9](#u-n4-9)).** De él, esta sección usa sólo su hoja de tokens (`src/EJ-N4.19.Tramos.Panel/wwwroot/css/tokens.css`), para la comparación de la «segunda hoja» de la parte 2.

#### 5. Preguntas guía

- ¿Qué decisión del sistema de diseño materializa el diálogo de confirmación? ¿Y el asistente?
  *Pista:* el catálogo de EJ-N4.13 en [T-N4.4.3, parte 4](#t-n4-4-3); las decisiones del sistema de diseño del panel están en la parte 2 de [T-N4.4.1](#t-n4-4-1) (el indicador de avance) y de [T-N4.4.2](#t-n4-4-2) (los peldaños).
- ¿Dice tu catálogo cuándo usar cada componente, y cuándo no?
  *Pista:* el «Qué no es» del primer bloque de [T-N4.4.3, parte 2](#t-n4-4-3) y las columnas del catálogo de EJ-N4.13 en la parte 4.
- ¿Qué token cambia si cambia el color de marca, y cuántos archivos tenés que tocar?
  *Pista:* el bloque de los tokens en [T-N4.4.4, parte 2](#t-n4-4-4) y el párrafo «La regla vale también para los ejemplos de esta guía» de [T-N4.4.3, parte 2](#t-n4-4-3).
- Te pasan una pantalla nueva con su propio `<style>` y tres colores: ¿qué le pedís, y cómo lo verificás sin abrir el navegador?
  *Pista:* las cuatro capas del segundo bloque de [T-N4.4.3, parte 2](#t-n4-4-3); la verificación sin navegador, en EJ-N4.7 (parte 4), y su límite, en los antipatrones de la parte 6.
- ¿Cuándo no aplica? En un prototipo de una sola pantalla que se va a tirar; ahí el costo de escribir decisiones no se recupera. En el panel aplica siempre: hay más de una pantalla y más de una aplicación.
  *Pista:* qué resuelve el sistema de diseño, en el primer bloque de [T-N4.4.3, parte 2](#t-n4-4-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un catálogo con el aspecto de cada componente y nada más | Un catálogo con «Cuándo usarlo» y «Cuándo no» por componente |
| Cada aplicación con su hoja que repite y cambia la del paquete | Una sola hoja de tokens; la marca cambia valores en un lugar |
| «El mismo estilo que el sistema X», copiado tal cual | La forma replicada y los valores medidos antes de adoptarlos |
| La regla «sin colores fuera de los tokens» escrita y nunca verificada | La regla con su búsqueda: 0 colores literales fuera de la hoja |

**Antipatrones.** Biblioteca sin sistema; catálogo sin criterio de uso; la segunda hoja de la aplicación; pantallas que escriben CSS; un criterio que sólo cuenta `<style` (lo pasa una página con `style="color:#c00"`).

**Puntos clave.**
- El sistema de diseño son decisiones; la biblioteca, su implementación.
- El catálogo dice cuándo usar cada componente, y cuándo no.
- Una pantalla nueva compone clases; no escribe CSS.
- La segunda hoja es deuda, también en los ejemplos de esta guía.

#### 7. Anexo

El artefacto es la ficha de un componente en el catálogo, que no tiene archivo de plantilla: se comenta aquí.

| Campo | Pregunta que lo completa |
| --- | --- |
| Componente | ¿Cómo se llama en el código, y qué parámetros obligatorios tiene? |
| Cuándo usarlo | ¿Qué situación del usuario lo pide? |
| Cuándo no | ¿Qué situación parecida no lo pide, y qué se usa en cambio? |
| Tokens que usa | ¿Qué valores toma de la hoja, y ninguno suelto? |
| Estados | ¿Qué estados tiene (`is-active`, en curso, deshabilitado), y cómo se ven? |

**Lista de verificación.**
- [ ] Cada componente de la biblioteca tiene su fila en el catálogo, con «Cuándo usarlo» y «Cuándo no».
- [ ] Hay una sola hoja de tokens por producto; ninguna aplicación tiene una segunda.
- [ ] Una búsqueda da 0 colores literales fuera de la hoja de tokens.
- [ ] Los valores de un sistema ajeno se midieron antes de adoptarlos.

**Fuentes.**
- Lab-Documentos (repositorio público; `DOC-UX`), https://github.com/hdcm-dev/Lab-Documentos, revisión `19fa5b9` (consultado el 2026-12-09): `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md` (L65, L413).
- Lab-E2E.WebBlazor, revisión `1f02f40` (cita completa en [T-N4.4.1](#t-n4-4-1)): `src/MovilidadUrbana.Web/wwwroot/css/Tokens.css` (L4-L5) y `Componentes.css`.
- `Ejemplos/01-Clean/EJ-N4.7-Tokens-CSS/SALIDA.md`, `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/` del repositorio de guías (corridas del 2026-12-09).

<a id="t-n4-4-4"></a>
### T-N4.4.4 CSS aislado, variables, adaptable

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · Ejemplos: EJ-N4.13 (AC, el ejemplo base: `componentes.css`, los `.razor.css` y el contraste de sus tokens); EJ-N4.7 (E\*, ver [T-N4.4.3](#t-n4-4-3): `contraste.cs` y el contraste de un token del laboratorio)

#### 1. Resumen ejecutivo

**Qué se aprende.** A darle estilo a un componente con un archivo que sólo lo alcanza a él, con valores que salen de tokens, con un tema oscuro que redefine tokens sin tocar componentes, con una escala de capas también como tokens, y a medir que ningún token de texto quede bajo el contraste mínimo.

**Qué se necesita.** [T-N4.4.3](#t-n4-4-3); CSS básico (se da por sabido); el SDK 10.0.403.

Un `.modal` de la biblioteca no tiene que pisar un `.modal` de la aplicación, el tema oscuro no tiene que reescribir cada componente y el texto tiene que leerse. Blazor aísla el estilo de cada componente en la compilación; las variables de CSS ponen los valores en un solo lugar; y una medida simple dice qué token no sirve como texto. Le sirve a quien escribe un componente y a quien revisa una hoja.

#### 2. Definición

Cuatro términos de apoyo. Una **variable de CSS** (o propiedad personalizada) se declara con dos guiones (`--ink: #0d2622;`) y se usa con `var(--ink)`; es la forma que toman los tokens. **BEM** (bloque, elemento, modificador) es una convención de nombres de clases: `.wizard` es el bloque, `.wizard__paso` un elemento suyo y `.btn--primario` una variante; los estados transitorios van aparte, con `is-` (`is-active`, `is-open`). Un **punto de quiebre** es el ancho de pantalla en el que cambia la disposición. La **relación de contraste** mide cuánto se distingue un color de texto de su fondo, de 1:1 (iguales) a 21:1 (negro sobre blanco).

**¿Cómo se le da estilo a un componente sin que esas reglas alcancen a otro elemento con la misma clase en otra parte de la aplicación?**

**Respuesta: con CSS aislado: un archivo `Componente.razor.css` junto al componente, cuyas reglas Blazor reescribe al compilar con un atributo propio del componente, `b-` más diez caracteres.**

Resuelve el choque de nombres entre componentes y aplicaciones. Microsoft lo dice así: «The styles defined in `Example.razor.css` are only applied to the rendered output of the `Example` component» (`MS-CSS`). Medido en EJ-N4.13: el asistente sale con el atributo `b-67zqie3w61` en las dos aplicaciones, y la hoja empaquetada trae `.wizard[b-67zqie3w61]` y `.modal-overlay[b-fho31t0ati]` (`SALIDA.md`, pasos 5 y 7). De qué depende ese atributo, y si cambia cuando cambia el archivo, no se midió (SIN VERIFICAR). **Qué no es:**
- Una hoja global con nombres «cuidadosos»: el aislamiento no depende de que nadie repita un nombre.
- Un estilo para los componentes hijos: «Scoped CSS only applies to ***HTML elements*** and not to Razor components» (`MS-CSS`); para alcanzar lo de adentro de un hijo existe `::deep`, que este ejemplo no usa.

**¿Cómo se escribe un valor visual una sola vez, de modo que cambiar la marca o pasar al tema oscuro no obligue a tocar cada componente?**

**Respuesta: con tokens: variables de CSS declaradas en `:root` en una sola hoja; los componentes sólo piden `var(--…)`, y el tema oscuro redefine los tokens bajo `html[data-theme="dark"]`.**

Resuelve la repetición y el tema. En EJ-N4.13 la captura pone `data-theme="dark"` en `<html>` y usa los mismos componentes sin tocarlos (`SALIDA.md`, paso 5). La búsqueda de colores literales en los `.razor`, `.razor.css` y `.cs` de la biblioteca da 0 (`SALIDA.md`, paso 9). En el sistema de diseño del panel la ausencia del atributo es el tema claro, y el tema oscuro redefine texto, superficie y tintes, no la marca ni los estados (criterio de esta guía; [T-N4.9.1](#t-n4-9-1) pone el atributo desde la barra superior). **Qué no es:** valores sueltos en cada componente, ni un `<style>` en la página. Un criterio que sólo contara `<style` no lo vería: un `style="color:#c00"` lo pasaría, y la búsqueda de literales lo atrapa (EJ-N4.7, [T-N4.4.3](#t-n4-4-3)).

**¿Cómo se sabe si un token de color sirve para escribir texto encima de un fondo?**

**Respuesta: midiendo la relación de contraste del par; para texto normal, el piso es 4,5:1.**

Resuelve el texto que no se lee. WCAG 2.2, criterio 1.4.3 (nivel AA): «The visual presentation of text and images of text has a contrast ratio of at least 4.5:1», con una excepción: «Large-scale text and images of large-scale text have a contrast ratio of at least 3:1», donde grande es «at least 18 point or 14 point bold» (`WCAG22`). Medido con `contraste.cs` en EJ-N4.7: en el laboratorio, `--color-text-tertiary` (`#8A8A82`) da 3,48:1 sobre blanco y 3,08:1 sobre su fondo secundario, y en `Componentes.css` se usa en 5 reglas como color de texto y en 1 como relleno de una serie de gráfico, `.mq-serie-6` (`SALIDA.md` de EJ-N4.7, pasos 10 y 11). Para ese relleno no rige el 1.4.3 sino el 1.4.11, el de lo que no es texto: «at least 3:1 against adjacent color(s)» (`WCAG22`). En EJ-N4.13 los 7 pares medidos pasan en los dos temas; el menor, 6,61:1, el de `--ink-soft` sobre `--primario-tint` en el tema oscuro (`SALIDA.md`, pasos 9 y 20: «--ink-soft #B5C4BF sobre --primario-tint #1F3A48: 6.61:1, pasa 4,5:1»). Qué texto pinta cada regla del laboratorio, y de qué tamaño, no se midió. **Qué no es:** «está en los tokens, entonces está bien». Tener tokens ordena los valores; no los vuelve legibles.

**¿Cómo se decide qué queda arriba cuando dos piezas se superponen (la barra, un menú, la consola, un modal)?**

**Respuesta: con una escala de capas como tokens: un token por capa, de abajo hacia arriba, que cada componente usa en su `z-index`.**

Resuelve el modal que queda debajo de un menú. El sistema de diseño del panel usa una escala de hecho (barra superior 50, paneles de menú 200, velo del modal 900), y la guía la vuelve tokens, con un lugar para la consola conversacional de la guía 6 entre la barra y los menús ([T-N12.9.3](#t-n12-9-3)<!-- etapa 6 -->). En EJ-N4.13: `--capa-barra: 50`, `--capa-consola: 100`, `--capa-menu: 200` y `--capa-modal: 900`; el 100 es ILUSTRATIVO, y el modal es el único componente del ejemplo que la usa, así que el orden de las capas no se vio en pantalla (SIN VERIFICAR). EJ-N4.19 escribe todavía sus capas como números sueltos en `panel.css`: `50` la barra superior, `200` los dos menús desplegables, `1000` la franja de error de Blazor (`#blazor-error-ui`), y, por debajo de 992 px, `1041` el cajón del menú lateral y `1040` su velo (líneas 35, 73, 95, 217, 233 y 240). Las tres últimas quedan por encima de `--capa-modal: 900`: si las dos hojas se juntaran como están, el cajón abierto taparía el diálogo de la biblioteca. Es el caso vivo del «modal que queda debajo», no visto en pantalla (SIN VERIFICAR), y otra parte de la unificación de [T-N4.4.3](#t-n4-4-3), A CONSTRUIR. **Qué no es:** un `z-index: 9999` puesto a ojo en el componente que «no se veía».

**Adaptable.** Un componente se adapta al ancho con `@media`. En EJ-N4.13, por debajo de 560 px el asistente esconde los rótulos y deja el contador; no se midió en un navegador (SIN VERIFICAR). El laboratorio usa el mismo recurso a 768 px (`src/MovilidadUrbana.Web/wwwroot/css/Componentes.css:L973`, `1f02f40`), y el menú del panel cambia a 992 px ([T-N4.9.2](#t-n4-9-2)).

El artefacto de esta sección es una hoja de tokens con su tema y su escala de capas, y componentes que sólo la usan. La pregunta siguiente es cómo se comparten esos componentes, con su estilo, entre dos aplicaciones ([T-N4.4.5](#t-n4-4-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El panel de tramos con la hoja de la biblioteca, en tema claro | C2: el panel web |
| E2 | La captura de bacheos con los mismos componentes en tema oscuro, sin tocarlos | C2: en la web |
| E3 | La capa del mapa del Bloque 1 se ubica en la misma escala ([U-N4.10](#u-n4-10)) | C3: Bloque 1 |
| E4 | La hoja y los estilos aislados se generan al compilar: levantar desde cero no suma pasos | Con el SDK de `global.json` |
| E5 | No aplica en esta guía (guía 7) | C2: captura MAUI |
| E6, E7 | No aplica: no deciden el estilo | — |

En C1 no cambia la técnica. Con C, criterio de esta guía, la especificación incluye las dos verificaciones (0 colores literales y el contraste de los pares de texto) y el agente las corre antes de entregar.

#### 4. Ejemplos concretos

**EJ-N4.13 (AC, el ejemplo base).** Usa la hoja de la biblioteca y los dos estilos aislados. La hoja, que se escribe a mano:

```css
/* src/EJ-N4.13.Componentes/wwwroot/componentes.css
   =============================================================================================
   La hoja de la biblioteca de componentes: los tokens, el tema oscuro y los botones.

   Es la fuente única de los valores visuales que usan los componentes: ningún .razor ni .razor.css
   de la biblioteca escribe un color, un tamaño o una capa; todos piden un token con var(--…).
   Los valores son neutros de ejemplo (ILUSTRATIVOS): la marca de cada producto los cambia acá.
   Las aplicaciones la enlazan una vez: _content/Componentes/componentes.css.
   ============================================================================================= */

:root {
    /* Texto */
    --ink: #0d2622;
    --ink-soft: #3b524e;
    /* Superficies */
    --bg: #eef3f1;
    --surface: #ffffff;
    --line: #c9d4d0;
    /* Marca (neutra de ejemplo) */
    --primario: #1d5c7a;
    --primario-tint: #dcebf2;
    --sobre-primario: #ffffff;
    /* Estado */
    --danger: #a3262f;
    --sobre-danger: #ffffff;
    /* Forma, sombra y velo */
    --radius: 13px;
    --shadow: 0 8px 24px rgba(13, 38, 34, 0.18);
    --velo: rgba(13, 38, 34, 0.45);
    /* Espaciado */
    --espacio-1: 4px;
    --espacio-2: 8px;
    --espacio-4: 16px;
    --espacio-6: 28px;
    /* Tipografía */
    --texto-titulo: 1.25rem;
    /* Capas: un token por capa, de abajo hacia arriba. La consola conversacional tiene su lugar
       entre la barra superior y los paneles de menú; el modal tapa todo lo demás. */
    --capa-barra: 50;
    --capa-consola: 100;
    --capa-menu: 200;
    --capa-modal: 900;
}

/* El tema oscuro redefine los tokens de texto, superficie y tinte; la marca y el estado no cambian.
   Se activa con el atributo en <html>; su ausencia es el tema claro. */
html[data-theme="dark"] {
    --ink: #e6efec;
    --ink-soft: #b5c4bf;
    --bg: #0d1715;
    --surface: #16221f;
    --line: #34463f;
    --primario-tint: #1f3a48;
}

body {
    background: var(--bg);
    color: var(--ink);
}

/* Botones: un bloque y sus variantes por modificador. Lo que cambia estado es un botón, no un enlace. */
.btn {
    padding: var(--espacio-2) var(--espacio-4);
    border: 1px solid transparent;
    border-radius: var(--radius);
    font: inherit;
    cursor: pointer;
}

.btn--primario {
    background: var(--primario);
    color: var(--sobre-primario);
}

.btn--secundario {
    border-color: var(--ink-soft);
    background: transparent;
    color: var(--ink);
}

.btn--danger {
    background: var(--danger);
    color: var(--sobre-danger);
}

.btn:disabled {
    cursor: not-allowed;
    opacity: 0.6;
}

.btn:focus-visible {
    outline: 3px solid var(--primario);
    outline-offset: 2px;
}
```

Los colores literales viven sólo aquí, que es la hoja de tokens: la búsqueda del paso 9 mira los `.razor`, `.razor.css` y `.cs`, no este archivo. `:focus-visible` dibuja el contorno cuando se llega al botón con el teclado; que se vea no se capturó (SIN VERIFICAR). En el tema oscuro la marca no cambia, y eso deja `--primario` (`#1D5C7A`) como contorno de foco sobre `--bg` (`#0D1715`) y como marca del paso activo del asistente sobre `--surface` (`#16221F`). Medidos con `contraste.cs` (`SALIDA.md`, paso 15, abajo), dan 2,49:1 y 2,23:1: debajo del 3:1 que el criterio 1.4.11 pide para lo que no es texto (`WCAG22`). En el tema claro, los mismos pares dan 6,54:1 y 7,33:1. Por eso el tema oscuro necesita un token de foco propio, o la regla «la marca no cambia en oscuro» tiene que tener una excepción. Los dos estilos aislados:

```css
/* src/EJ-N4.13.Componentes/Dialog.razor.css
   Estilo aislado: Blazor le agrega a cada regla el atributo propio del componente, así que estas
   clases no alcanzan a ningún otro .modal de la aplicación. Ningún valor suelto: todo es token. */
.modal-overlay {
    position: fixed;
    inset: 0;
    z-index: var(--capa-modal);
    display: grid;
    place-items: center;
    background: var(--velo);
}

.modal {
    width: min(32rem, calc(100vw - 2 * var(--espacio-4)));
    padding: var(--espacio-4);
    border-radius: var(--radius);
    background: var(--surface);
    color: var(--ink);
    box-shadow: var(--shadow);
}

.modal__titulo {
    margin: 0 0 var(--espacio-2);
    font-size: var(--texto-titulo);
}

.modal__aviso {
    margin: 0 0 var(--espacio-4);
    color: var(--ink-soft);
}

.modal__pie {
    display: flex;
    justify-content: flex-end;
    gap: var(--espacio-2);
}
```

```css
/* src/EJ-N4.13.Componentes/Wizard.razor.css
   Estilo aislado del asistente. Ningún valor suelto: todo es token de componentes.css. */
.wizard {
    border: 1px solid var(--line);
    border-radius: var(--radius);
    background: var(--surface);
    color: var(--ink);
}

.wizard__cabecera,
.wizard__cuerpo,
.wizard__pie {
    padding: var(--espacio-4);
}

.wizard__titulo {
    margin: 0 0 var(--espacio-2);
    font-size: var(--texto-titulo);
}

.wizard__pasos {
    display: flex;
    gap: var(--espacio-4);
    margin: 0;
    padding: 0;
    list-style: none;
}

.wizard__paso {
    display: flex;
    align-items: center;
    gap: var(--espacio-2);
    color: var(--ink-soft);
}

.wizard__marca {
    display: inline-grid;
    place-items: center;
    width: var(--espacio-6);
    height: var(--espacio-6);
    border: 1px solid var(--ink-soft);
    border-radius: 50%;
}

.wizard__paso.is-active {
    color: var(--ink);
    font-weight: 600;
}

.wizard__paso.is-active .wizard__marca {
    border-color: var(--primario);
    background: var(--primario);
    color: var(--sobre-primario);
}

.wizard__paso--hecho .wizard__marca {
    background: var(--primario-tint);
}

.wizard__contador {
    margin: var(--espacio-2) 0 0;
    color: var(--ink-soft);
}

.wizard__pie {
    display: flex;
    justify-content: space-between;
    border-top: 1px solid var(--line);
}

/* Adaptable: por debajo de 560 px los rótulos de los pasos se esconden y queda el contador. */
@media (max-width: 560px) {
    .wizard__rotulo {
        display: none;
    }
}
```

Quedan tres valores sueltos que no son color: `1px` de los bordes, `50%` del círculo y el peso `600`. La hoja no tiene tokens de borde ni de peso; sumarlos es una decisión del sistema, no del componente.

Lo que midió la corrida sobre la hoja y el estilo aislado (`SALIDA.md`, pasos 7 y 9; el contraste del tema oscuro, en el paso 15):

```text
$ curl -s http://127.0.0.1:5081/_content/Componentes/Componentes.bundle.scp.css | grep -E '^\.(modal-overlay|wizard)\[' | head -n 4
.modal-overlay[b-fho31t0ati] {
.wizard[b-67zqie3w61] {
$ grep -rnE '#[0-9A-Fa-f]{3,6}\b|rgba?\(' --include=*.razor --include=*.razor.css --include=*.cs src/EJ-N4.13.Componentes | grep -v '/bin/\|/obj/' ; echo "colores literales fuera de componentes.css: $(grep -rlE '#[0-9A-Fa-f]{3,6}\b|rgba?\(' --include=*.razor --include=*.razor.css --include=*.cs src/EJ-N4.13.Componentes | grep -vc '/bin/\|/obj/')"
colores literales fuera de componentes.css: 0
$ dotnet run ../EJ-N4.7-Tokens-CSS/contraste.cs -- src/EJ-N4.13.Componentes/wwwroot/componentes.css :root --ink:--surface --ink-soft:--surface --ink:--bg --ink-soft:--bg --ink-soft:--primario-tint --sobre-primario:--primario --sobre-danger:--danger
componentes.css, :root
  --ink #0D2622 sobre --surface #FFFFFF: 15.94:1, pasa 4,5:1
  --ink-soft #3B524E sobre --surface #FFFFFF: 8.39:1, pasa 4,5:1
  --ink #0D2622 sobre --bg #EEF3F1: 14.21:1, pasa 4,5:1
  --ink-soft #3B524E sobre --bg #EEF3F1: 7.48:1, pasa 4,5:1
  --ink-soft #3B524E sobre --primario-tint #DCEBF2: 6.88:1, pasa 4,5:1
  --sobre-primario #FFFFFF sobre --primario #1D5C7A: 7.33:1, pasa 4,5:1
  --sobre-danger #FFFFFF sobre --danger #A3262F: 7.30:1, pasa 4,5:1
```

Y `--primario` como marca no textual en el tema oscuro (paso 15; el script compara con 4,5:1, y la relación es la que se lee contra 3:1):

```text
$ dotnet run ../EJ-N4.7-Tokens-CSS/contraste.cs -- src/EJ-N4.13.Componentes/wwwroot/componentes.css 'html[data-theme="dark"]' --primario:--bg --primario:--surface
componentes.css, html[data-theme="dark"]
  --primario #1D5C7A sobre --bg #0D1715: 2.49:1, NO pasa 4,5:1 (no apto para texto)
  --primario #1D5C7A sobre --surface #16221F: 2.23:1, NO pasa 4,5:1 (no apto para texto)
```

**EJ-N4.7 (E\*, ver [T-N4.4.3](#t-n4-4-3)).** Usa de él `contraste.cs`, un programa de un solo archivo que se corre con `dotnet run contraste.cs -- <hoja> <selector> <texto>:<fondo> …` y sale con 1 si algún par queda bajo 4,5:1, así que sirve de compuerta en una integración continua. Se escribe a mano:

```csharp
// Ejemplos/01-Clean/EJ-N4.7-Tokens-CSS/contraste.cs
// contraste.cs — la relación de contraste entre pares de tokens de color de una hoja CSS.
//
// Uso (.NET 10, programa de un solo archivo):
//   dotnet run contraste.cs -- <hoja.css> <selector> <texto>:<fondo> [<texto>:<fondo> ...]
//
// Lee los tokens con color hexadecimal de seis cifras del bloque :root y, si el selector es otro
// (por ejemplo html[data-theme="dark"]), los de ese bloque encima. Para cada par imprime la relación
// de contraste de WCAG 2.2 (luminancia relativa de sRGB) y si llega a 4,5:1, el piso del texto normal.
// Sale con 1 si algún par queda por debajo de 4,5:1; con 0 si todos pasan; con 2 si falta un token.

using System.Globalization;
using System.Text.RegularExpressions;

if (args.Length < 3)
{
    Console.Error.WriteLine("uso: dotnet run contraste.cs -- <hoja.css> <selector> <texto>:<fondo> ...");
    return 2;
}

var css = File.ReadAllText(args[0]);
var selector = args[1];
var tokens = Leer(css, ":root");
if (selector != ":root")
    foreach (var (nombre, valor) in Leer(css, selector))
        tokens[nombre] = valor;

var rc = 0;
Console.WriteLine($"{Path.GetFileName(args[0])}, {selector}");
foreach (var par in args.Skip(2))
{
    var separador = par.IndexOf(":--", StringComparison.Ordinal);
    var (texto, fondo) = (par[..separador], par[(separador + 1)..]);
    if (!tokens.TryGetValue(texto, out var colorTexto) || !tokens.TryGetValue(fondo, out var colorFondo))
    {
        Console.WriteLine($"  {par}: falta un token con color hexadecimal");
        return 2;
    }

    var relacion = Relacion(colorTexto, colorFondo);
    var veredicto = relacion >= 4.5 ? "pasa 4,5:1"
        : relacion >= 3 ? "NO pasa 4,5:1 (sólo texto grande, 3:1)"
        : "NO pasa 4,5:1 (no apto para texto)";
    if (relacion < 4.5) rc = 1;
    Console.WriteLine(string.Create(CultureInfo.InvariantCulture,
        $"  {texto} {colorTexto} sobre {fondo} {colorFondo}: {relacion:0.00}:1, {veredicto}"));
}
return rc;

static Dictionary<string, string> Leer(string css, string selector)
{
    var inicio = css.IndexOf(selector + " {", StringComparison.Ordinal);
    if (inicio < 0) throw new ArgumentException($"no hay un bloque «{selector} {{»");
    var fin = css.IndexOf('}', inicio);
    var bloque = css[inicio..fin];
    return Regex.Matches(bloque, @"(--[\w-]+)\s*:\s*(#[0-9A-Fa-f]{6})\b")
        .ToDictionary(m => m.Groups[1].Value, m => m.Groups[2].Value.ToUpperInvariant());
}

static double Luminancia(string hex)
{
    double Canal(int i)
    {
        var c = int.Parse(hex.AsSpan(1 + 2 * i, 2), NumberStyles.HexNumber) / 255.0;
        return c <= 0.04045 ? c / 12.92 : Math.Pow((c + 0.055) / 1.055, 2.4);
    }
    return 0.2126 * Canal(0) + 0.7152 * Canal(1) + 0.0722 * Canal(2);
}

static double Relacion(string a, string b)
{
    var (la, lb) = (Luminancia(a), Luminancia(b));
    return (Math.Max(la, lb) + 0.05) / (Math.Min(la, lb) + 0.05);
}
```

La fórmula es la de WCAG 2.2: luminancia relativa de cada color y relación «(L1 + 0.05) / (L2 + 0.05)» (`WCAG22`, glosario, consultado el 2026-12-09). Sólo lee colores hexadecimales de seis cifras. Lo que devolvió para el laboratorio (`SALIDA.md` de EJ-N4.7, paso 11, dos de sus diez líneas):

```text
  --color-text-tertiary #8A8A82 sobre --color-background-primary #FFFFFF: 3.48:1, NO pasa 4,5:1 (sólo texto grande, 3:1)
  --color-text-tertiary #8A8A82 sobre --color-background-secondary #F1F1EF: 3.08:1, NO pasa 4,5:1 (sólo texto grande, 3:1)
[rc=1]
```

#### 5. Preguntas guía

- ¿Qué token cambia si cambia el color de marca? ¿Y qué cambia en el tema oscuro?
  *Pista:* el segundo bloque de [T-N4.4.4, parte 2](#t-n4-4-4) y la hoja de EJ-N4.13 en la parte 4, con su tema oscuro.
- Te pasan un componente con `color: #3b524e` en su `.razor.css`: ¿qué búsqueda lo encuentra, y qué lo reemplaza?
  *Pista:* la búsqueda de colores literales de EJ-N4.13 en [T-N4.4.4, parte 4](#t-n4-4-4) (`SALIDA.md`, paso 9) y el segundo bloque de la parte 2.
- ¿Qué pares de tokens usa tu interfaz como texto sobre fondo, y cuál es el menor? ¿Lo mediste en los dos temas?
  *Pista:* el tercer bloque de [T-N4.4.4, parte 2](#t-n4-4-4) y las corridas de `contraste.cs` de la parte 4, una por tema.
- ¿En qué capa va la consola conversacional, y qué pasa si un menú se abre mientras hay un modal?
  *Pista:* el cuarto bloque de [T-N4.4.4, parte 2](#t-n4-4-4), la escala de capas, y sus tokens en la hoja de la parte 4.
- ¿Qué cambia en el asistente por debajo del punto de quiebre, y cómo lo comprobás?
  *Pista:* el párrafo «Adaptable» de [T-N4.4.4, parte 2](#t-n4-4-4) y la regla `@media` de la hoja de la parte 4. La comprobación en un navegador no está en la guía: no se corrió (SIN VERIFICAR).
- ¿Cuándo no aplica? El aislamiento no sirve para dar estilo a un componente hijo ni a un componente Razor (sólo a elementos HTML); para eso, `::deep` o las clases del sistema. Y un token de color no se usa como texto si su par no llega a 4,5:1, aunque esté en la hoja.
  *Pista:* el «Qué no es» del primer bloque y el tercer bloque de [T-N4.4.4, parte 2](#t-n4-4-4).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `.modal { … }` en una hoja global | `.modal` en `Dialog.razor.css`, reescrito con `b-…` al compilar |
| `color: #0d2622` en el componente | `color: var(--ink)` y el valor sólo en la hoja de tokens |
| Un tema oscuro que reescribe cada componente | `html[data-theme="dark"]` que redefine tokens |
| `z-index: 9999` | `z-index: var(--capa-modal)`, de una escala de tokens |
| «Los tokens garantizan la accesibilidad» | `contraste.cs` en los dos temas, con salida 0 |
| Medir sólo los pares de texto | Medir también lo que no es texto (contorno de foco, marca activa, series de gráfico) contra su color vecino, con el piso de 3:1 |

**Antipatrones.** Colores con nombre o `hsl(…)` que esquivan la búsqueda; `!important` para ganarle a otra hoja; un token de texto bajo 4,5:1 «porque es gris claro y queda lindo»; `z-index` a ojo; medir el contraste sólo en el tema claro; un punto de quiebre por componente, cada uno con otro número.

**Puntos clave.**
- `Componente.razor.css` alcanza sólo al componente: Blazor agrega `b-…` en la compilación.
- Los valores viven como tokens en una hoja; el tema oscuro los redefine.
- El contraste del texto se mide: 4,5:1 para texto normal; lo que no es texto, 3:1 contra su vecino.
- Las capas también son tokens, con un lugar para la consola de la guía 6.

#### 7. Anexo

La plantilla es la hoja de tokens; se comenta su forma.

```css
:root {
    /* ¿Qué colores de texto hay, y cuál es su par de fondo medido? */
    --ink: <color>;
    /* ¿Qué superficies? */
    --surface: <color>;
    /* ¿Qué color de marca, y qué color va encima? */
    --primario: <color>;
    --sobre-primario: <color>;
    /* ¿Qué espaciados, en una escala? */
    --espacio-2: <medida>;
    /* ¿Qué capas, de abajo hacia arriba, y dónde va la consola? */
    --capa-modal: <número>;
}
html[data-theme="dark"] {
    /* ¿Qué tokens cambian en oscuro? (texto, superficie, tintes; no marca ni estado) */
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Token de texto | ¿Sobre qué fondos se usa, y qué relación da en cada tema? |
| Token de marca | ¿Qué color va encima, y pasa 4,5:1? |
| Escala de espaciado | ¿Cuántos pasos, y alcanza sin inventar valores? |
| Escala de capas | ¿Qué piezas se superponen y en qué orden? |
| Tema oscuro | ¿Qué tokens redefine y cuáles no cambia? |

**Lista de verificación.**
- [ ] Cada componente tiene su `.razor.css`; ninguno escribe un `<style>` ni un `style=` de color.
- [ ] La búsqueda de colores literales fuera de la hoja de tokens da 0.
- [ ] `contraste.cs` da 0 en el tema claro y en el oscuro, con todos los pares de texto.
- [ ] Los `z-index` usan la escala de capas.
- [ ] El comportamiento bajo cada punto de quiebre está capturado, o declarado SIN VERIFICAR.

**Fuentes.**
- Microsoft Learn, *ASP.NET Core Blazor CSS isolation* (`MS-CSS`), https://learn.microsoft.com/en-us/aspnet/core/blazor/components/css-isolation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Enable CSS isolation», «Child component support» y «Razor class library (RCL) support».
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2* (`WCAG22`), W3C Recommendation del 12 de diciembre de 2024, https://www.w3.org/TR/WCAG22/ (consultada el 2026-12-09): criterios 1.4.3 y 1.4.11, y glosario.
- Lab-E2E.WebBlazor, revisión `1f02f40` (cita completa en [T-N4.4.1](#t-n4-4-1)): `src/MovilidadUrbana.Web/wwwroot/css/Componentes.css` (L973).
- `Ejemplos/01-Clean/EJ-N4.7-Tokens-CSS/` (con `contraste.cs` y `SALIDA.md`), `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/src/EJ-N4.19.Tramos.Panel/wwwroot/css/panel.css` del repositorio de guías (corridas del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).

<a id="t-n4-4-5"></a>
### T-N4.4.5 Biblioteca de clases Razor

Marca PPS: complementario (heredada de la unidad) · Escenarios: E2, E1 · Ejemplos: EJ-N4.13 (AC, el ejemplo base: la biblioteca, las dos aplicaciones, el criterio de admisión y las cuatro fallas provocadas)

#### 1. Resumen ejecutivo

**Qué se aprende.** A poner componentes en un proyecto propio, una biblioteca de clases Razor, que dos aplicaciones referencian sin copiarlos; qué suma cada aplicación para usarlos y para mostrar las páginas de la biblioteca; y qué regla decide qué entra en la biblioteca, comprobada con una prueba.

**Qué se necesita.** [T-N4.4.1](#t-n4-4-1), [T-N4.4.2](#t-n4-4-2) y [T-N4.4.4](#t-n4-4-4); referencias entre proyectos ([U-N1.1](#u-n1-1)<!-- etapa 6 -->); el SDK 10.0.403.

Con un solo panel, los componentes pueden vivir en una carpeta de la aplicación. Con dos aplicaciones (el panel y la captura), copiarlos lleva a dos versiones que divergen. Una biblioteca de clases Razor los pone en un proyecto que las dos referencian. La sección muestra las tres cosas que suma cada aplicación, las dos líneas que hacen falta para las páginas de la biblioteca, y una prueba que vigila que la biblioteca no se llene de cosas del dominio. Es el ejemplo de los opcionales del caso (`X`, `MR` §5).

#### 2. Definición

Un término de apoyo. El **host** (anfitrión) es la aplicación que arranca y sirve las páginas: aquí, el panel o la captura. La biblioteca no arranca sola.

**¿Cómo usan el mismo `Dialog` y el mismo `Wizard` dos aplicaciones sin copiarlos?**

**Respuesta: con una biblioteca de clases Razor (RCL): un proyecto con el SDK `Microsoft.NET.Sdk.Razor` que contiene los componentes, su estilo aislado y sus archivos de `wwwroot`, y que cada aplicación referencia como un proyecto más.**

Resuelve la copia: hay un solo `Dialog`, y un cambio llega a las dos aplicaciones en la próxima compilación. Microsoft lo dice así: «Components can be shared in a Razor class library (RCL) across projects», y «Just as components are regular .NET types, components provided by an RCL are normal .NET assemblies» (`MS-RCL`). Medido en EJ-N4.13: el panel y la captura sirven el mismo marcado del asistente, con el mismo atributo de estilo aislado, `b-67zqie3w61` (`SALIDA.md`, paso 5). Si venís de React, se parece a un paquete de componentes que varias aplicaciones instalan (comparación de esta guía, sin fuente abierta). **Qué no es:**
- La carpeta `Components/Shared/` de una sola aplicación: así los tiene el laboratorio de EJ-N4.6, y otra aplicación tendría que copiarlos.
- Una biblioteca de clases común (`Microsoft.NET.Sdk`): «An RCL uses the `Microsoft.NET.Sdk.Razor` SDK, while an ordinary class library project uses the `Microsoft.NET.Sdk` SDK» (`MS-RCL`); la común no compila archivos `.razor`.

**¿Qué tiene que sumar una aplicación para usar los componentes de la biblioteca, y qué más para mostrar una página que la biblioteca trae?**

**Respuesta: para los componentes, tres cosas: la referencia al proyecto, `@using` del espacio de nombres en `_Imports.razor` y el enlace a la hoja de `wwwroot` de la biblioteca; para sus páginas, dos líneas más: `AdditionalAssemblies` en el `Router` y `AddAdditionalAssemblies` en `MapRazorComponents`.**

Resuelve la pieza que «no aparece». Lo midieron las fallas provocadas de EJ-N4.13 (`SALIDA.md`, pasos 10, 11 y 13):
- **Sin `@using`** la etiqueta no es un error: para el compilador de Razor, `<Wizard>` es un elemento HTML desconocido, y avisa con RZ10012 («Found markup element with unexpected name 'Wizard'»). El ejemplo lo vuelve error con `<WarningsAsErrors>`; sin esa línea quedan 5 avisos y un solo error, CS0246, porque el tipo `Dialog` se usa en el `@code`. Qué dibuja una página que sólo tiene etiquetas sin resolver no se midió.
- **Sin la referencia** se suma CS0246 en `_Imports.razor`: «The type or namespace name 'Componentes' could not be found».
- **Sin `AddAdditionalAssemblies`,** `/componentes` da 404 aunque el `Router` conserve `AdditionalAssemblies`. La página de Microsoft sobre bibliotecas muestra sólo la línea del `Router`: «the RCL's assembly must be disclosed to the app's router» (`MS-RCL`); la segunda línea hace falta igual, y la captura, que no suma ninguna de las dos, da 404 en `/componentes` (paso 8).

El estilo aislado llega solo: la hoja `<Aplicación>.styles.css` de cada aplicación empieza con `@import '_content/Componentes/Componentes.….bundle.scp.css'` (paso 7), como dice `MS-CSS`: «Isolated styles for components in a NuGet package or Razor class library (RCL) are automatically bundled». Los archivos de `wwwroot` no: se enlazan con la ruta `_content/{PACKAGE ID}/…`, donde el identificador es el nombre del ensamblado si no se fija otro (`MS-RCL`). **Qué no es:** «registrar la biblioteca» en `Program.cs` para usar sus componentes. Los componentes no necesitan ninguna de las dos líneas: la captura usa `Dialog` y `Wizard` sin ellas (paso 5).

**¿Qué puede entrar en una biblioteca de componentes de interfaz, y cómo se comprueba sin preguntarle a nadie?**

**Respuesta: sólo lo que no conoce el dominio: cero referencias a otros proyectos y ninguna palabra del dominio en sus fuentes; las dos cosas las comprueba una prueba, porque el compilador no las ve.**

Resuelve la biblioteca que se vuelve un segundo dominio. Criterio de esta guía, tomado del sistema de diseño del panel, que distingue tres bibliotecas con su regla de admisión comprobable por referencias de proyecto:

| Biblioteca | Qué contiene | Criterio de admisión |
| --- | --- | --- |
| Componentes de interfaz | Diálogos, asistente, paginador, tabla | Cero referencias a proyectos; ninguna palabra del dominio |
| Componentes de dominio | El editor de un tramo, el alta de un bacheo | Puede referenciar el contrato; no la biblioteca de flujo |
| Dominio con interfaz incluida | Un flujo entero (pasos, buscadores, servicios), para usarlo completo | Ninguna de las otras dos la referencia |

EJ-N4.13 construye la primera. Medido: con una referencia de `Componentes` a `Tramos.Contracts`, la solución compila sin avisos, y la prueba `La_biblioteca_no_referencia_ningun_proyecto` falla con la ruta de la referencia (`SALIDA.md`, paso 12). Es la misma idea que la regla de dependencia de [T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->: las flechas van hacia la biblioteca (Panel → Componentes, Captura → Componentes), nunca desde ella. **Qué no es:** «lo que se usa en más de un lugar». Un editor de tramos que usan dos pantallas es de dominio, aunque se repita, y no entra en la biblioteca de interfaz.

```mermaid
flowchart LR
  Panel["Tramos.Panel"] --> Contracts["Tramos.Contracts"]
  Panel --> Comp["Componentes (RCL)"]
  Captura["Tramos.Captura"] --> Comp
  Tests["Componentes.Tests"] --> Comp
  Comp -.->|prohibido: lo detecta AdmisionTests| Contracts
```

El artefacto de esta sección es una biblioteca con su criterio de admisión en una prueba. La pregunta siguiente es la de los botones que la biblioteca ya trae: cómo se distingue lo que consulta de lo que borra y qué se ve mientras corre ([T-N4.4.6](#t-n4-4-6)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El panel usa la biblioteca y además muestra su catálogo `/componentes` | C2: el panel web |
| E2 | La captura de bacheos usa los mismos componentes sin copiarlos y sin conocer el contrato del panel | C2: en la web |
| E3 | No aplica: QGIS no usa la biblioteca | — |
| E4 | La biblioteca es una referencia de proyecto: `dotnet build` de la solución la compila con las aplicaciones, sin pasos a mano | Con el SDK de `global.json`; si se publicara como paquete, su versión entraría en `Directory.Packages.props` |
| E5 | La guía 7 trata el contenido Blazor en el teléfono ([T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->); que esta biblioteca corra allí no se probó (SIN VERIFICAR) | C2: captura MAUI |
| E6, E7 | No aplica: no deciden dónde viven los componentes | — |

En C1 no cambia la técnica. Con C, criterio de esta guía, la especificación de la biblioteca lleva su criterio de admisión, y la prueba que lo vigila es parte de lo que el agente entrega.

#### 4. Ejemplos concretos

**EJ-N4.13 (AC, el ejemplo base).** Usa los cinco proyectos. Lo que se escribe a mano, empezando por la biblioteca:

```xml
<!-- src/EJ-N4.13.Componentes/EJ-N4.13.Componentes.csproj -->
<Project Sdk="Microsoft.NET.Sdk.Razor">

  <!-- Biblioteca de clases Razor: los componentes de interfaz que comparten las dos aplicaciones.
       Criterio de admisión, comprobable: cero ProjectReference (sólo el marco de ASP.NET Core) y
       ninguna palabra del dominio en sus fuentes. Lo vigila tests/EJ-N4.13.Componentes.Tests. -->
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Componentes</RootNamespace>
    <AssemblyName>Componentes</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>

  <ItemGroup>
    <SupportedPlatform Include="browser" />
  </ItemGroup>

  <ItemGroup>
    <FrameworkReference Include="Microsoft.AspNetCore.App" />
  </ItemGroup>

</Project>
```

```razor
@* src/EJ-N4.13.Componentes/_Imports.razor *@
@using Microsoft.AspNetCore.Components.Web
@using Componentes
```

`AssemblyName` vale `Componentes`, y por eso la ruta de su hoja es `_content/Componentes/componentes.css`. Los componentes (`Dialog`, `ConfirmationRequest`, `Wizard`, `WizardStep`), sus estilos, la hoja y el catálogo están en [T-N4.4.1](#t-n4-4-1) a [T-N4.4.4](#t-n4-4-4).

Lo que suma el panel. En su proyecto, las referencias y la línea que vuelve error a RZ10012:

```xml
<!-- src/EJ-N4.13.Tramos.Panel/EJ-N4.13.Tramos.Panel.csproj -->
<Project Sdk="Microsoft.NET.Sdk.Web">

  <!-- El panel: la aplicación de la cadena (Panel → Contracts) más la biblioteca de componentes. -->
  <ItemGroup>
    <ProjectReference Include="..\EJ-N4.13.Tramos.Contracts\EJ-N4.13.Tramos.Contracts.csproj" />
    <ProjectReference Include="..\EJ-N4.13.Componentes\EJ-N4.13.Componentes.csproj" />
  </ItemGroup>

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Panel</RootNamespace>
    <AssemblyName>Tramos.Panel</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <BlazorDisableThrowNavigationException>true</BlazorDisableThrowNavigationException>
    <!-- Una etiqueta de componente que el compilador no encuentra es sólo un aviso (RZ10012) y se
         dibuja como HTML vacío. Aquí es un error. -->
    <WarningsAsErrors>$(WarningsAsErrors);RZ10012</WarningsAsErrors>
  </PropertyGroup>

</Project>
```

El comentario dice «se dibuja como HTML vacío»: eso no se midió, y vale como SIN VERIFICAR. `BlazorDisableThrowNavigationException` viene de la plantilla del panel en la cadena, y no hace falta para este tema. Las tres líneas que se suman a archivos de la plantilla (`dotnet new blazor`), que no se copian enteros:

```razor
@* src/EJ-N4.13.Tramos.Panel/Components/_Imports.razor, al final *@
@using Componentes

@* src/EJ-N4.13.Tramos.Panel/Components/App.razor, en <head>, antes de app.css *@
<link rel="stylesheet" href="@Assets["_content/Componentes/componentes.css"]" />
```

```csharp
// src/EJ-N4.13.Tramos.Panel/Program.cs, al mapear los componentes
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode()
    // Las páginas de la biblioteca (/componentes) existen sólo si el host suma su ensamblado.
    .AddAdditionalAssemblies(typeof(Componentes.Dialog).Assembly);
```

`@Assets[…]` también viene de la plantilla: arma la dirección del archivo estático, y no hace falta entenderlo para este tema. Y el enrutador, completo:

```razor
@* src/EJ-N4.13.Tramos.Panel/Components/Routes.razor *@
<Router AppAssembly="typeof(Program).Assembly" AdditionalAssemblies="new[] { typeof(Componentes.Dialog).Assembly }" NotFoundPage="typeof(Pages.NotFound)">
    <Found Context="routeData">
        <RouteView RouteData="routeData" DefaultLayout="typeof(Layout.MainLayout)" />
        <FocusOnNavigate RouteData="routeData" Selector="h1" />
    </Found>
</Router>
```

La captura suma lo mismo salvo las dos líneas de las páginas: su `Routes.razor` no tiene `AdditionalAssemblies` y su `Program.cs` es el de la plantilla. Su proyecto referencia sólo la biblioteca:

```xml
<!-- src/EJ-N4.13.Tramos.Captura/EJ-N4.13.Tramos.Captura.csproj -->
<Project Sdk="Microsoft.NET.Sdk.Web">

  <!-- La captura de bacheos: otra aplicación, que usa los mismos componentes sin copiarlos. No
       referencia Contracts ni el panel: sólo la biblioteca. -->
  <ItemGroup>
    <ProjectReference Include="..\EJ-N4.13.Componentes\EJ-N4.13.Componentes.csproj" />
  </ItemGroup>

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Captura</RootNamespace>
    <AssemblyName>Tramos.Captura</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <BlazorDisableThrowNavigationException>true</BlazorDisableThrowNavigationException>
    <WarningsAsErrors>$(WarningsAsErrors);RZ10012</WarningsAsErrors>
  </PropertyGroup>

</Project>
```

En su `App.razor` la etiqueta `<html>` lleva el tema oscuro: `<html lang="es" data-theme="dark">`. Su página, con el mismo asistente y el mismo diálogo:

```razor
@* src/EJ-N4.13.Tramos.Captura/Components/Pages/Home.razor *@
@page "/"
@rendermode InteractiveServer
@* La captura de un bacheo en tres pasos, con el mismo asistente y el mismo diálogo que el panel.
   Datos ILUSTRATIVOS: no hay API. *@

<PageTitle>Captura de bacheos</PageTitle>

<h1>Captura de bacheos</h1>

@if (_resumen is null)
{
    <Wizard Title="Bacheo nuevo" Labels="Pasos" CurrentStep="_paso" OnStepChange="p => _paso = p"
            OnConfirm="Guardar" ConfirmLabel="Guardar el bacheo">
        <WizardStep Number="1">
            <label for="tramo">Tramo</label>
            <input id="tramo" @bind="_bacheo.Tramo" placeholder="RN99990020" />
        </WizardStep>
        <WizardStep Number="2">
            <label for="progresiva">Progresiva (km)</label>
            <input id="progresiva" type="number" step="0.001" @bind="_bacheo.Progresiva" />
        </WizardStep>
        <WizardStep Number="3">
            <label for="area">Área (m²)</label>
            <input id="area" type="number" step="0.1" @bind="_bacheo.Area" />
        </WizardStep>
    </Wizard>

    <button type="button" class="btn btn--secundario" @onclick="DescartarAsync">Descartar lo cargado</button>
}
else
{
    <p role="status">@_resumen</p>
}

<Dialog @ref="_dialogo" />

@code {
    private static readonly string[] Pasos = ["Tramo", "Ubicación", "Medida"];

    private Bacheo _bacheo = new();
    private int _paso = 1;
    private string? _resumen;
    private Dialog _dialogo = default!;

    private void Guardar() =>
        _resumen = $"Bacheo listo para enviar: {_bacheo.Tramo}, km {_bacheo.Progresiva}, {_bacheo.Area} m². Este ejemplo no llama a la API.";

    private async Task DescartarAsync()
    {
        if (await _dialogo.ConfirmAsync(new ConfirmationRequest(
                Title: "¿Descartar el bacheo cargado?",
                Notice: "Se borra lo cargado en los tres pasos; no queda guardado en ningún lado.",
                ActionLabel: "Descartar")))
        {
            _bacheo = new();
            _paso = 1;
        }
    }

    private sealed class Bacheo
    {
        public string Tramo { get; set; } = string.Empty;
        public decimal Progresiva { get; set; }
        public decimal Area { get; set; }
    }
}
```

El diccionario fija el área con dos decimales (`1.80` m², `Caso-De-Estudio.md` §4.4); con el `step="0.1"` del campo, el navegador marca `1.85` como inválido, y con `0.01` lo acepta. La marca no frena nada: el campo no está dentro de un `<form>` que valide, y la página guarda el valor igual (`SALIDA.md`, paso 16, en Chromium):

```text
step="0.1" con 1.85: {"step":"0.1","value":"1.85","stepMismatch":true,"valid":false,"mensaje":"Please enter a valid value. The two nearest valid values are 1.8 and 1.9."}
step="0.01" con 1.85 (un input suelto, fuera de la página): {"step":"0.01","value":"1.85","stepMismatch":false,"valid":true}
Tras «Guardar el bacheo» con 1.85: «Bacheo listo para enviar: RN99990020, km 3.25, 1.85 m². Este ejemplo no llama a la API.»
```

Conviene `0.01`, el paso del diccionario.

Las pruebas del criterio de admisión, que se escriben a mano:

```csharp
// tests/EJ-N4.13.Componentes.Tests/AdmisionTests.cs
using System.Text.RegularExpressions;
using System.Xml.Linq;

namespace Componentes.Tests;

/// <summary>
/// El criterio de admisión de la biblioteca de componentes, comprobable: cero ProjectReference y
/// ninguna palabra del dominio en sus fuentes. El compilador no lo ve: una referencia que no forma
/// ciclo compila igual. Se mira el .csproj, no lo compilado, porque el compilador sólo nombra en el
/// ensamblado lo que el código usa: una referencia sin uso pasaría.
/// </summary>
public class AdmisionTests
{
    private static readonly Regex VocabularioDelDominio =
        new(@"\b(tramos?|bacheos?|rutas?|zonas?|progresivas?)\b", RegexOptions.IgnoreCase);

    private static string CarpetaDeLaBiblioteca()
    {
        var carpeta = new DirectoryInfo(NUnit.Framework.TestContext.CurrentContext.TestDirectory);
        while (carpeta is not null && !File.Exists(Path.Combine(carpeta.FullName, "EJ-N4.13-Biblioteca-Razor.slnx")))
            carpeta = carpeta.Parent;
        Assert.That(carpeta, Is.Not.Null, "no se encontró la carpeta del ejemplo");
        return Path.Combine(carpeta!.FullName, "src", "EJ-N4.13.Componentes");
    }

    [Test]
    public void La_biblioteca_no_referencia_ningun_proyecto()
    {
        var csproj = XDocument.Load(Path.Combine(CarpetaDeLaBiblioteca(), "EJ-N4.13.Componentes.csproj"));
        var referencias = csproj.Descendants("ProjectReference")
            .Select(r => (string?)r.Attribute("Include"));

        Assert.That(referencias, Is.Empty);
    }

    [Test]
    public void La_biblioteca_no_nombra_el_dominio()
    {
        var carpeta = CarpetaDeLaBiblioteca();
        var hallazgos = Directory.EnumerateFiles(carpeta, "*.*", SearchOption.AllDirectories)
            .Where(f => !f.Contains($"{Path.DirectorySeparatorChar}bin{Path.DirectorySeparatorChar}")
                     && !f.Contains($"{Path.DirectorySeparatorChar}obj{Path.DirectorySeparatorChar}"))
            .Where(f => f.EndsWith(".razor") || f.EndsWith(".cs") || f.EndsWith(".css"))
            .SelectMany(f => File.ReadLines(f).Select((linea, i) => (f, i, linea)))
            .Where(x => VocabularioDelDominio.IsMatch(x.linea))
            .Select(x => $"{Path.GetRelativePath(carpeta, x.f)}:{x.i + 1}: {x.linea.Trim()}");

        Assert.That(hallazgos, Is.Empty);
    }
}
```

La prueba lee el `.csproj` y no el ensamblado compilado: según el comentario del ejemplo, una referencia sin uso no queda nombrada en el ensamblado y pasaría una prueba sobre `GetReferencedAssemblies`; esa variante no se corrió (SIN VERIFICAR). El proyecto de pruebas toma bUnit 2.15.2, NUnit 4.3.2, NUnit3TestAdapter 5.0.0 y Microsoft.NET.Test.Sdk 17.14.0 del `Directory.Packages.props` de la raíz.

Las referencias y la falla 3, como salieron (`SALIDA.md`, pasos 2 y 12):

```text
$ dotnet list src/EJ-N4.13.Tramos.Captura reference
Project reference(s)
--------------------
../EJ-N4.13.Componentes/EJ-N4.13.Componentes.csproj
$ dotnet add src/EJ-N4.13.Componentes reference src/EJ-N4.13.Tramos.Contracts
Reference `..\EJ-N4.13.Tramos.Contracts\EJ-N4.13.Tramos.Contracts.csproj` added to the project.
$ dotnet build EJ-N4.13-Biblioteca-Razor.slnx 2>&1 | tail -n 3
    0 Error(s)

Time Elapsed 00:00:03.11
$ timeout 300 dotnet test EJ-N4.13-Biblioteca-Razor.slnx --no-build 2>&1 | grep -vE '^\s*$|^Test run for|^VSTest|^A total|^Starting|^Iniciando' | sed 's|/repo/[^ ]*/EJ-N4.13-Biblioteca-Razor/||' | head -n 20
  Failed La_biblioteca_no_referencia_ningun_proyecto [16 ms]
  Error Message:
     Assert.That(referencias, Is.Empty)
  Expected: <empty>
  But was:  < "..\EJ-N4.13.Tramos.Contracts\EJ-N4.13.Tramos.Contracts.csproj" >
  …
Failed!  - Failed:     1, Passed:     8, Skipped:     0, Total:     9, Duration: 740 ms - Componentes.Tests.dll (net10.0)
```

La falla 1, la captura sin `@using Componentes` (paso 10; las rutas, acortadas):

```text
    0 Warning(s)
    6 Error(s)
src/EJ-N4.13.Tramos.Captura/Components/Pages/Home.razor(12,5): error RZ10012: Found markup element with unexpected name 'Wizard'. If this is intended to be a component, add a @using directive for its namespace.
src/EJ-N4.13.Tramos.Captura/Components/Pages/Home.razor(43,13): error CS0246: The type or namespace name 'Dialog' could not be found (are you missing a using directive or an assembly reference?)
```

Aquí van dos de las seis líneas; las otras cuatro son RZ10012 por `WizardStep` (tres) y por `Dialog`. La falla 4, el panel sin `AddAdditionalAssemblies` (paso 13):

```text
$ curl -s -o /tmp/k2.html -w 'panel /componentes HTTP %{http_code}\n' http://127.0.0.1:5081/componentes
panel /componentes HTTP 404
```

La salida completa de las cuatro fallas, con el `diff` de cada cambio y la orden que lo deshace, está en `SALIDA.md`, pasos 10 a 14. En la falla 2 el resumen de MSBuild dice «14 Error(s)» y las líneas distintas son 7: la cuenta doble no se investigó.

#### 5. Preguntas guía

- ¿Qué queda en el host y qué en la biblioteca? Tomá `AltaDeTramo.razor`: ¿por qué no va en la biblioteca?
  *Pista:* el término «host» y el tercer bloque de [T-N4.4.5, parte 2](#t-n4-4-5), con la tabla de las tres bibliotecas.
- ¿Qué suma el host para encontrar las páginas de la biblioteca, y qué ves si falta una de las dos líneas?
  *Pista:* el segundo bloque de [T-N4.4.5, parte 2](#t-n4-4-5) y la falla 4 de EJ-N4.13 en la parte 4.
- Te pasan una biblioteca de interfaz que referencia el contrato del panel «para usar un enum»: ¿compila?, ¿qué prueba lo detecta?, ¿qué hacés con el enum?
  *Pista:* lo medido al final del tercer bloque de [T-N4.4.5, parte 2](#t-n4-4-5) y la falla 3 en la parte 4 (`SALIDA.md`, paso 12).
- ¿Por qué la captura no referencia `Tramos.Contracts`, y qué perdería si lo hiciera?
  *Pista:* la tabla de proyectos de la [apertura](#u-n4-4) y el diagrama de [T-N4.4.5, parte 2](#t-n4-4-5).
- ¿Cuándo no aplica? Con una sola aplicación, una carpeta de componentes alcanza: la biblioteca se justifica cuando hay dos consumidores, como aquí. Tampoco es lugar para lo que conoce el dominio: eso va en una biblioteca de componentes de dominio, con su propia regla.
  *Pista:* el «Qué no es» del primer bloque y la tabla del tercero, en [T-N4.4.5, parte 2](#t-n4-4-5).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Dialog.razor` copiado en el panel y en la captura | `Dialog` en `Componentes`, referenciado por las dos |
| La biblioteca referencia `Tramos.Contracts` | Cero `ProjectReference`, vigilado por `AdmisionTests` |
| `<Wizard>` sin `@using`, y un aviso RZ10012 que nadie lee | `@using` en `_Imports.razor` y RZ10012 como error |
| Una página de la biblioteca que da 404 «sin motivo» | `AdditionalAssemblies` en el `Router` y `AddAdditionalAssemblies` en `MapRazorComponents` |
| Un `<link>` a cada `.razor.css` de la biblioteca | Nada: el estilo aislado llega solo por `@import`; sólo se enlaza la hoja de `wwwroot` |

**Antipatrones.** Una biblioteca «común» que junta interfaz, dominio y utilidades; una referencia de la biblioteca a la aplicación; confiar en el compilador para el criterio de admisión; ignorar los avisos RZ10012; una página de la biblioteca que sólo una de las aplicaciones necesita, sumada a las dos.

**Puntos clave.**
- Una RCL (`Microsoft.NET.Sdk.Razor`) comparte componentes, su estilo aislado y su `wwwroot`.
- Cada aplicación suma la referencia, `@using` y el enlace a la hoja; para las páginas, dos líneas más.
- Sin `@using`, RZ10012 es un aviso: conviene volverlo error.
- El criterio de admisión lo vigila una prueba, no el compilador.

#### 7. Anexo

La plantilla comentada es la del proyecto de la biblioteca:

```xml
<Project Sdk="Microsoft.NET.Sdk.Razor">            <!-- ¿Es Razor, y no Microsoft.NET.Sdk? -->
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <AssemblyName><Nombre></AssemblyName>         <!-- ¿Qué ruta resulta: _content/<Nombre>/…? -->
  </PropertyGroup>
  <ItemGroup>
    <FrameworkReference Include="Microsoft.AspNetCore.App" />
    <!-- ¿Hay algún ProjectReference? En una biblioteca de interfaz, ninguno. -->
  </ItemGroup>
</Project>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| SDK | ¿Compila archivos `.razor`? |
| `AssemblyName` | ¿Qué ruta usan las aplicaciones para la hoja de `wwwroot`? |
| Referencias | ¿Qué conoce la biblioteca? En una de interfaz, sólo el marco |
| Criterio de admisión | ¿Qué prueba lo vigila, y qué palabras del dominio barre? |
| Consumidores | ¿Qué suma cada aplicación, y cuál muestra las páginas de la biblioteca? |

**Lista de verificación.**
- [ ] La biblioteca usa `Microsoft.NET.Sdk.Razor` y no tiene `ProjectReference`.
- [ ] Hay una prueba del criterio de admisión, y falla con una referencia de más.
- [ ] Cada aplicación tiene la referencia, `@using` y el enlace a la hoja; RZ10012 es error.
- [ ] La aplicación que muestra páginas de la biblioteca tiene las dos líneas, y la otra no.
- [ ] `dotnet build` de la solución compila todo sin pasos a mano.

**Fuentes.**
- Microsoft Learn, *Consume ASP.NET Core Razor components from a Razor class library (RCL)* (`MS-RCL`), https://learn.microsoft.com/en-us/aspnet/core/blazor/components/class-libraries?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): introducción, «How an RCL is different from an ASP.NET Core class library», «Consume a Razor component from an RCL», «Make routable components available from the RCL» y «Create an RCL with static assets in the `wwwroot` folder».
- `MS-CSS` (cita completa en [T-N4.4.4](#t-n4-4-4)): «Razor class library (RCL) support».
- `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/` del repositorio de guías, con `README.md` y `SALIDA.md` (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).
- `01-Marco-De-Referencia/Caso-De-Estudio.md` del repositorio de guías, §4.4.

<a id="t-n4-4-6"></a>
### T-N4.4.6 Botones y acciones: jerarquía, orden y estado en curso

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · Ejemplos: EJ-N4.13 (AC, el ejemplo base: las variantes de botón y el botón en curso); EJ-N4.20 (AC, ver la apertura de [U-N4.3](#u-n4-3); aquí, las acciones de la fila, la baja en «⋮» y el alta en curso)

#### 1. Resumen ejecutivo

**Qué se aprende.** A dar a cada acción el peso que le corresponde (una primaria por zona, las demás secundarias y las destructivas con su propia variante), a ordenar las acciones de una fila para que lo que borra no quede al lado de lo que consulta, y a mostrar una acción en curso sin que se pueda mandar dos veces.

**Qué se necesita.** [T-N4.4.2](#t-n4-4-2) y [T-N4.4.4](#t-n4-4-4).

En la fila de un tramo conviven «ver», «editar» y «dar de baja». Si los tres botones pesan lo mismo, la persona tiene que leer cada uno antes de tocar, y un clic de más da de baja un tramo. Y si la acción tarda, un segundo clic la repite. La sección muestra las variantes de botón de la hoja, el botón en curso que prueba EJ-N4.13 y el orden de las acciones de una fila, que se construye con el ABM de [U-N4.3](#u-n4-3). Le sirve a quien arma cualquier lista o formulario del panel.

#### 2. Definición

**¿Cómo distingue la persona, en la fila de un tramo, lo que consulta de lo que borra, sin leer cada rótulo?**

**Respuesta: por la jerarquía visual de los botones: una sola acción primaria por zona, las demás secundarias, y la destructiva con su variante propia, separada de las frecuentes.**

Resuelve la acción equivocada. En la hoja de EJ-N4.13 la jerarquía va por modificador sobre un mismo bloque: `.btn` más `.btn--primario`, `.btn--secundario` o `.btn--danger` ([T-N4.4.4](#t-n4-4-4)). El asistente usa `btn--secundario` para «Anterior» y `btn--primario` para «Siguiente» (`SALIDA.md`, paso 5), y el diálogo, `btn--danger` para el verbo de un acto que no se deshace ([T-N4.4.2](#t-n4-4-2)). **Qué no es:** un enlace. Lo que cambia estado es un botón; un enlace lleva a otra dirección. Un «Dar de baja» hecho con `<a href>` se puede abrir en otra pestaña, queda en el historial y no se deshabilita.

**¿En qué orden van las acciones de una fila y de un editor largo?**

**Respuesta: en la fila, íconos para lo frecuente y no destructivo, y un menú «⋮» que agrupa lo destructivo, con los huecos de una acción que no aplica dejados inertes; en un editor largo, la acción primaria arriba y abajo.**

Criterio de esta guía, tomado del sistema de diseño del panel. Los huecos inertes mantienen las columnas en su lugar aunque una fila no tenga cierta acción: la persona aprende dónde está cada una y no la busca. En un editor largo, la primaria («Guardar») va en la cabecera y en el pie, y las dos llaman al mismo método, para que nunca quede fuera de la vista. La lista de EJ-N4.13 no sirve de muestra: pone un botón de texto «Dar de baja» en cada fila, porque su objeto es el diálogo y no la fila. El ABM de tramos, EJ-N4.20, muestra el orden: «ver» y «editar» como íconos y la baja aparte, en el menú «⋮», oculto hasta abrirlo (parte 4). Los huecos inertes y la primaria arriba y abajo no los muestra ningún ejemplo, y quedan como criterio del material, SIN VERIFICAR: en EJ-N4.20 todas las filas tienen sus cuatro acciones, y el modal de la modificación, corto, lleva «Guardar cambios» sólo en el pie (`AbmDeTramos.razor:L242`). **Qué no es:** una fila con cinco botones de texto del mismo peso, ni lo destructivo como primer ícono.

**¿Qué ve la persona mientras la acción corre, y qué impide que la mande dos veces?**

**Respuesta: el mismo botón, deshabilitado, con el rótulo del acto en curso («Dando de alta…») y marcado como ocupado para los lectores de pantalla; sus hermanos también se deshabilitan; no se cambia por un indicador giratorio.**

Resuelve el doble envío y la duda. El sistema de diseño del panel elige el botón deshabilitado con su rótulo y sin *spinner* (un ícono que gira): el botón ya dice qué está pasando, en el mismo lugar donde la persona tocó (criterio de esta guía). Medido en EJ-N4.13 con la prueba `En_curso_el_boton_queda_deshabilitado_sin_spinner`: con `Busy` en verdadero, el botón de confirmar tiene `disabled`, `aria-busy="true"` y el texto «Confirmando…»; «Anterior» también queda deshabilitado; y no hay ningún elemento con `spinner` en la clase (`SALIDA.md`, paso 3). `aria-busy` le dice a un lector de pantalla que el elemento se está actualizando. **Qué no es:** el asistente del laboratorio, que en curso pone otro botón con un *spinner* (`src/MovilidadUrbana.Web/Components/Shared/Wizard.razor:L57`, `1f02f40`). Tampoco es un botón que sigue habilitado «porque la llamada es rápida».

El artefacto de esta sección es la jerarquía y el estado en curso de las acciones de una pantalla. Con él cierra el capítulo: las piezas compartidas del panel tienen sus decisiones escritas ([T-N4.4.3](#t-n4-4-3)), su estilo ([T-N4.4.4](#t-n4-4-4)) y su lugar ([T-N4.4.5](#t-n4-4-5)). La consola conversacional de la guía 6 las usa ([U-N12.9](#u-n12-9)<!-- etapa 6 -->).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La fila de un tramo: ver y editar como íconos, la baja en «⋮» (EJ-N4.20); el alta en pasos con «Dar de alta» en curso (EJ-N4.13) | C2: el panel web |
| E2 | «Guardar el bacheo» en la captura y «Descartar lo cargado» como secundario, confirmado | C2: en la web |
| E3 | No aplica: la edición de geometría ocurre en QGIS | — |
| E4 | No aplica: no cambia al levantar desde cero | — |
| E5 | No aplica en esta guía: el toque único de la guía 7 no tiene fila ni editor | C2: captura MAUI |
| E6, E7 | No aplica | — |

En C1, con B, el criterio de aceptación dice qué acción es la primaria de cada pantalla; con C, criterio de esta guía, la especificación de cada lista nombra las acciones de la fila con su lugar, y la prueba del botón en curso es parte de la entrega.

#### 4. Ejemplos concretos

**EJ-N4.13 (AC, el ejemplo base).** Usa las variantes de `componentes.css` ([T-N4.4.4](#t-n4-4-4)) y el pie del asistente ([T-N4.4.1](#t-n4-4-1)): «Anterior» deshabilitado en el primer paso o en curso, y en el último paso el botón de confirmar con `disabled`, `aria-busy` y el rótulo de curso. Lo que devolvió el panel en el primer paso (`SALIDA.md`, paso 5). La salida es la misma que se leyó en [T-N4.4.1](#t-n4-4-1), parte 4.

El estado en curso no se ve en el HTML del servidor (pide clics en el circuito); lo muestra la prueba, que pasó (`SALIDA.md`, paso 3):

```text
  Passed En_curso_el_boton_queda_deshabilitado_sin_spinner [15 ms]
```

La prueba está en `tests/EJ-N4.13.Componentes.Tests/WizardTests.cs` y se escribe con bUnit ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->). En `AltaDeTramo` el acto en curso es una espera de medio segundo, ILUSTRATIVA: no hay API.

**EJ-N4.20 (AC, ver la apertura de [U-N4.3](#u-n4-3)).** El ABM de tramos sobre la API. Aquí se usa lo que toca a las acciones: el orden de la fila, la baja aparte con su guarda, la baja que el servidor rechaza y el alta en curso. El componente `AbmDeTramos.razor` va entero en la parte 4 de [T-N4.3.2](#t-n4-3-2); de la fila importa esto (`AbmDeTramos.razor:L97-L112`): «ver» es un enlace (`<a href="tramos/{id}">`), porque lleva a otra dirección; «editar» y «⋮» son botones de ícono, cada uno con su rótulo accesible, escrito en el marcado como `aria-label="Editar el tramo @nombre"` y `aria-label="Más acciones del tramo @nombre"`, donde `@nombre` es el código del tramo (L89); y «Dar de baja» es un botón con `role="menuitem"` dentro del panel del menú, que lleva `hidden` mientras está cerrado. La corrida mide sólo el rótulo de «ver» («Ver el tramo RN99990020», en la prueba de abajo). Dónde: `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/` del repositorio de guías, revisión `73a6603`, `SALIDA.md`, pasos 4, 8 y 10.

El orden lo mide una prueba del panel escrita con bUnit, que dibuja el ABM sin navegador contra una API falsa (un doble de prueba, [T-N5.2.2](#t-n5-2-2)) y lee, en la primera fila, cada elemento que tiene `data-accion`, un atributo `data-` que el ejemplo pone en cada acción para que la prueba la encuentre sin depender del texto ni del estilo (fragmento de `tests/EJ-N4.20.Tramos.Panel.Tests/AbmDeTramosTests.cs`; `Dibujar()` es el ayudante del mismo archivo que dibuja el componente):

```csharp
[Test]
public void La_fila_ver_y_editar_con_iconos_y_la_baja_aparte_en_el_menu()
{
    var cut = Dibujar();
    var acciones = cut.FindAll("tbody tr")[0].QuerySelectorAll("[data-accion]").Select(e => $"{e.LocalName}:{e.GetAttribute("data-accion")}").ToArray();
    TestContext.Out.WriteLine("  acciones de la fila: " + string.Join(", ", acciones));

    Assert.That(acciones, Is.EqualTo(new[] { "a:ver", "button:editar", "button:mas", "button:baja" }));
    Assert.That(cut.FindAll("tbody tr")[0].QuerySelector(".row-menu__panel")!.HasAttribute("hidden"), "la baja no está a la vista");
    Assert.That(cut.FindAll("tbody tr")[0].QuerySelector("[data-accion=ver]")!.GetAttribute("aria-label"), Is.EqualTo("Ver el tramo RN99990020"));
}
```

Cada acción sale como `elemento:acción`: el primero es un enlace (`a`) y los otros tres, botones, en el orden del marcado. Lo que devolvió (`SALIDA.md`, paso 4):

```text
  Passed La_fila_ver_y_editar_con_iconos_y_la_baja_aparte_en_el_menu [2 ms]
  Standard Output Messages:
   acciones de la fila: a:ver, button:editar, button:mas, button:baja
```

Para correrlo, dentro del contenedor del SDK (las pruebas del panel no leen la base: el contenedor de la base se abre porque el del SDK se une a su red, con `--network container:ej-pg`), desde la raíz del repositorio de guías (`SALIDA.md`, «Cómo se abren los contenedores» y pasos 1 y 4):

```bash
docker run -d --name ej-pg -e POSTGRES_PASSWORD=guias -v ej-pg:/var/lib/postgresql postgis/postgis:18-3.7
docker run --rm -it --network container:ej-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# dentro del contenedor:
dotnet build EJ-N4.20-ABM-Tramos.slnx
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --no-build --filter Category\!=Api --logger console\;verbosity=detailed
```

El panel manda la baja en el HTML, pero oculta. La corrida pidió cada página con `curl` y resumió sus filas (`SALIDA.md`, paso 10):

```text
pagina_tramos_page_3_size_10_orden_codigo.html
  cuenta: 23 tramos · página 3 de 3
  título: Tramos de la red
  fila: Código | Superficie | Desde | Hasta | Acciones
  fila: RN99990020 | Pavimentada | 0 km | 12,5 km | (menú «⋮»: Dar de baja, oculto)
```

El «⋮» es lo que las prácticas de ARIA del W3C llaman *menu button* (botón de menú), el término para buscarlo: «A menu button is a button that opens a menu as described in the Menu and Menubar Pattern» (`APG-BOTON-MENU`). Con el teclado, el patrón pide más que `aria-haspopup`: «Enter: opens the menu and places focus on the first menu item», y dentro del menú, Escape tiene que «Close the menu that contains focus and return focus to the element or context» desde el que se abrió (`APG-MENU`). El menú de la fila de EJ-N4.20 no atiende teclas, y medido con el teclado en Chromium (`SALIDA.md` de EJ-N4.20, paso 20) cumple sólo la primera mitad. Enter lo abre, porque «⋮» es un `<button>` y la tecla vale como clic (`aria-expanded="true"`), pero el foco se queda en «⋮» y no pasa a «Dar de baja». Escape no lo cierra; se cierra con otro Enter:

```text
  antes, con el foco en «⋮»: aria-expanded=false; menú oculto; foco en button[data-accion=mas]
  después de Enter: aria-expanded=true; menú visible; foco en button[data-accion=mas]
  después de Escape: aria-expanded=true; menú visible; foco en button[data-accion=mas]
  después de otro Enter: aria-expanded=false; menú oculto; foco en button[data-accion=mas]
```

Al elegir «Dar de baja», la guarda nombra el tramo: «¿Dar de baja el tramo RN99990030?», con «Cancelar» en `btn--secundario` y «Dar de baja» en `btn--danger` (paso 4; el diálogo es el de [T-N4.4.2](#t-n4-4-2)). Contra la API de verdad (paso 8):

```text
  Passed La_baja_de_un_tramo_con_bacheos_la_rechaza_la_API_y_la_de_uno_sin_bacheos_da_acuse [1 s]
  Standard Output Messages:
   1 tramo · página 1 de 1: RN99990020
   No se dio de baja: El tramo RN99990020 tiene bacheos: no se puede dar de baja.
   1 tramo · página 1 de 1: RN99980210
   Tramo RN99980210 dado de baja.
```

Una aclaración antes de leerla: la «baja» de EJ-N4.20 borra la fila (`src/EJ-N4.20.Tramos.Application/BajaDeTramo/DarDeBajaTramo.cs`, en su comentario), y eso es lo que el caso prohíbe para un tramo con bacheos: «Un tramo con bacheos no se puede borrar» (`Caso-De-Estudio.md` §4.4). La baja lógica de [U-N2.5](#u-n2-5)<!-- etapa 6 --> es otra cosa: deja el tramo en la base, fuera de las consultas, y el caso no fija si alcanza a sus bacheos. Esta salida dice algo sobre el hueco de la baja. RN99990020 tiene un bacheo y su fila conserva «Dar de baja»: lo que la API publica de un tramo (`src/EJ-N4.20.Tramos.Contracts/TramoResponse.cs`) no dice si tiene bacheos, así que el panel no sabe que la baja no aplica. La regla la hace cumplir el centro ([T-N4.3.3](#t-n4-3-3)), y la pantalla da el motivo, sin acuse. Para dejar ese hueco inerte, la API tendría que publicar el dato (criterio de esta guía).

En curso, el alta usa el mismo `Wizard` de EJ-N4.13, ahora con una llamada de verdad: la prueba retiene la respuesta de la API falsa hasta que ella decide soltarla, y mientras tanto mira el botón (paso 4):

```text
  Passed Mientras_el_alta_corre_el_boton_queda_deshabilitado_con_su_rotulo [14 ms]
  Standard Output Messages:
   <button type="button" class="btn btn--primario" data-accion="confirmar" disabled="" aria-busy="true" blazor:onclick="41" b-67zqie3w61="">Dando de alta…</button>
```

La misma prueba afirma que «Cancelar» también queda deshabilitado (`AbmDeTramosTests.cs:L187`). En la fila, «editar» y «⋮» llevan `disabled="@enCurso"` (`AbmDeTramos.razor:L101` y `L106`), pero ninguna prueba lo mide: SIN VERIFICAR.

#### 5. Preguntas guía

- ¿Cuál es la acción primaria de la pantalla de alta de un tramo? ¿Y la de la lista?
  *Pista:* los dos primeros bloques de [T-N4.4.6, parte 2](#t-n4-4-6) y la fila E1 de la parte 3.
- En la fila de un tramo con bacheos, que no se puede borrar, ¿qué hacés con el hueco de la baja, y por qué?
  *Pista:* el segundo bloque de la parte 2 y lo que dice la baja rechazada de EJ-N4.20 en la parte 4.
- Te pasan un alta donde el botón muestra un ícono que gira y sigue habilitado: ¿qué pasa si la persona toca dos veces, y qué cambiás?
  *Pista:* el tercer bloque de [T-N4.4.6, parte 2](#t-n4-4-6), con su «Qué no es».
- ¿Qué prueba muestra que «Anterior» no se puede tocar mientras el alta corre?
  *Pista:* lo que midió el tercer bloque de [T-N4.4.6, parte 2](#t-n4-4-6); la prueba y su archivo están en la parte 4.
- ¿Cuándo no aplica? El estado en curso no hace falta si la acción no sale del navegador ni tarda (abrir un menú); y el «⋮» no hace falta en una fila sin acciones destructivas.
  *Pista:* el segundo y el tercer bloque de [T-N4.4.6, parte 2](#t-n4-4-6).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Tres botones primarios en la misma zona | Una primaria; las demás, secundarias |
| «Dar de baja» con `<a href="/tramos/RN99990020/baja">` | Un botón que abre la confirmación |
| «Ver», «Editar» y «Dar de baja» como texto, en ese orden, con el mismo peso | Íconos para ver y editar, la baja en «⋮», huecos inertes donde no aplica |
| En curso: el botón se cambia por un ícono que gira y sigue activo | En curso: el mismo botón, `disabled`, `aria-busy="true"` y «Dando de alta…» |

**Antipatrones.** Un botón que sólo cambia de color en curso pero sigue activo; deshabilitar sólo el botón que se tocó y dejar sus hermanos activos; columnas de acciones que «bailan» de fila en fila; un «Guardar» que en un editor largo queda fuera de la vista; un botón sin rótulo accesible cuando es sólo un ícono.

**Puntos clave.**
- La jerarquía va por modificador: primaria, secundaria, de peligro.
- Lo que cambia estado es un botón, no un enlace.
- En la fila, lo frecuente con íconos y lo destructivo en «⋮» (EJ-N4.20); los huecos inertes son criterio de esta guía.
- En curso: deshabilitado, con el rótulo del acto y sin *spinner*; los hermanos también.

#### 7. Anexo

El artefacto es la tabla de acciones de una pantalla, que no tiene archivo de plantilla: se comenta aquí.

| Campo | Pregunta que lo completa |
| --- | --- |
| Acción | ¿Qué verbo exacto? |
| Jerarquía | ¿Primaria, secundaria o de peligro? ¿Hay una sola primaria en la zona? |
| Lugar | ¿Cabecera, pie, fila (ícono o «⋮»)? En un editor largo, ¿arriba y abajo? |
| Guarda | ¿Qué peldaño de [T-N4.4.2](#t-n4-4-2)? |
| En curso | ¿Qué rótulo muestra, y qué otros botones se deshabilitan? |
| Elemento | ¿Botón (cambia estado) o enlace (navega)? |

**Lista de verificación.**
- [ ] Cada zona tiene una sola acción primaria.
- [ ] Ninguna acción que cambia estado es un enlace.
- [ ] Lo destructivo está separado de lo frecuente; los huecos de una acción que no aplica quedan inertes.
- [ ] En curso, el botón y sus hermanos quedan deshabilitados, con `aria-busy` y el rótulo del acto, y hay una prueba.
- [ ] Un botón que es sólo un ícono tiene rótulo accesible.

**Fuentes.**
- Lab-E2E.WebBlazor, revisión `1f02f40` (cita completa en [T-N4.4.1](#t-n4-4-1)): `src/MovilidadUrbana.Web/Components/Shared/Wizard.razor` (L57).
- `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).
- W3C WAI, *ARIA Authoring Practices Guide: Menu Button Pattern* (`APG-BOTON-MENU`), https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/ (consultada el 2026-12-09): «About This Pattern», «Keyboard Interaction».
- W3C WAI, *ARIA Authoring Practices Guide: Menu and Menubar Pattern* (`APG-MENU`), https://www.w3.org/WAI/ARIA/apg/patterns/menubar/ (consultada el 2026-12-09): «Keyboard Interaction», Escape.
- `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md` del repositorio de guías, revisión `73a6603` (corrida del 2026-12-09; las imágenes, las de la apertura de [U-N4.3](#u-n4-3)).
