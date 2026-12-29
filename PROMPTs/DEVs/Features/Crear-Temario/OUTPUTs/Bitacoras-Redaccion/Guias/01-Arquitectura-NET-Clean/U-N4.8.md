<a id="u-n4-8"></a>
## U-N4.8 Captura sin conexión (C2)

Marca PPS: opcional (la carga desde el celular es la etapa 5 del Plan de Trabajo de la PPS, «última, por decisión del organismo») <!-- etapa 6: ART:L851; PM:L95-L97 -->

**Qué es.** El panel del caso no sirve sin señal, y la razón está en cómo corre. Con Interactive Server, el modo de render del panel ([T-N4.1.1](#t-n4-1-1)), el C# de cada página corre en el servidor y el navegador sólo muestra lo que el servidor le manda por una conexión abierta, el circuito. Microsoft lo dice entre las limitaciones de ese modelo: «There's no offline support. If the client connection fails, interactivity fails» (Microsoft Learn, *ASP.NET Core Blazor hosting models*, `MS-HOST`). En la tabla de esa página que compara los tres modelos, la fila «Run apps offline once downloaded» marca *Not supported* para Blazor Server y *Supported* para Blazor WebAssembly y Blazor Hybrid, y la página concluye: «If an app must run offline, standalone Blazor WebAssembly and Blazor Hybrid are the best choices» (`MS-HOST`). El Plan de Trabajo de la PPS saca la misma consecuencia: el panel «no funciona sin conexión → la carga desde el celular (Etapa 5) necesitará otro cliente» <!-- etapa 6: PC:L231 -->. Ese otro cliente, la app que registra un hallazgo en el camino con un toque y sin señal, se enseña en la guía 7, [U-N13.1](#u-n13-1)<!-- etapa 6 --> a [U-N13.8](#u-n13-8)<!-- etapa 6 -->. Esta unidad deja dos de sus temas como remisiones a esa guía y enseña uno solo, como contraste con el panel: cómo organiza una pantalla una app nativa con .NET MAUI y el patrón MVVM ([T-N4.8.2](#t-n4-8-2)).

E5 y C2 son ids del [marco de referencia](#mr-escenarios)<!-- etapa 6 -->: E5 es el escenario «Relevamiento sin señal: un toque crea el hallazgo», fuera del compromiso de la PPS; C2 es el contexto del cliente, el panel web o la captura en el teléfono ([contextos](#mr-contextos)<!-- etapa 6 -->).

**Para quién.** El practicante que va a pasar a la extensión móvil de la PPS (la ruta de lectura RL-6 del marco, que sigue con la guía 7) y el que quiere saber, antes de prometer una carga «desde el celular», por qué el panel no la resuelve. La persona que usaría la app es la de la cuadrilla, que en el caso sólo aparece en E5.

**Qué deja.** Explicar, con la tabla de modelos de hospedaje de Microsoft, por qué el panel no corre sin conexión y qué modelos sí (WebAssembly autónomo y Hybrid); y señalar, en una pantalla MAUI existente, dónde vive su estado, qué línea lo une con la vista y por dónde llega un toque a una acción. Se comprueba con la pregunta identificadora de [T-N4.8.2](#t-n4-8-2) y con sus preguntas guía: la unidad es de identificación y no ejercita ningún punto de la definición de terminado del Plan de Trabajo.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): Interactive Server, el circuito y el componente Razor, que aquí es el término de comparación.
- [U-N4.2](#u-n4-2) (guía 1, «Flujo e inventario de estados»): el inventario de estados de una pantalla (vacío, cargando, con datos…) y la enumeración con un valor por estado ([T-N4.2.2](#t-n4-2-2)). El ejemplo de esta unidad hace lo mismo con su lista.
- El contenedor de servicios y el registro con su vida ([U-N1.10](#u-n1-10) y [T-N1.3.3](#t-n1-3-3)): la app del ejemplo arma sus pantallas con él.
- Leer XML: se da por sabido; ninguna unidad del temario lo enseña. Lo que hace falta de XAML se dice en la parte 2 de [T-N4.8.2](#t-n4-8-2).

**Temas.** [T-N4.8.1 Blazor Hybrid](#t-n4-8-1) · [T-N4.8.2 MVVM en MAUI](#t-n4-8-2) · [T-N4.8.3 Captura de un toque](#t-n4-8-3)

<a id="t-n4-8-1"></a>
### T-N4.8.1 Blazor Hybrid

Marca PPS: opcional (heredada) · Escenarios: E5 · C2 · Ejemplos: EJ-N4.16 (E\*, descrito en la parte 4 de [T-N4.8.2](#t-n4-8-2))

Este tema es de la guía 7: lo trata [T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->, «Tres modelos de hospedaje», donde Blazor Hybrid entra como contraste del modelo que usa la app de captura, Blazor WebAssembly servido dentro de un `HybridWebView`. Allí se responde la pregunta «¿cómo corren componentes Razor en el teléfono, sin servidor ni navegador?», y por qué la app de la guía 7 no es Blazor Hybrid.

<a id="t-n4-8-2"></a>
### T-N4.8.2 MVVM en MAUI

Marca PPS: opcional (heredada) · Escenarios: E5 · C2 · Ejemplos: EJ-N4.15 (E\*), EJ-N4.16 (E\*, contraste)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer una pantalla de una app .NET MAUI armada con el patrón MVVM: encontrar la clase donde vive su estado, la línea que la une con la vista y el camino por el que un toque llega a una acción; y a distinguirla de un componente Razor, que es como está hecho el panel.

**Qué se necesita.** C# básico, el componente Razor de [T-N4.1.2](#t-n4-1-2) y los estados de pantalla de [T-N4.2.2](#t-n4-2-2). No hace falta compilar nada: el tema se aprende leyendo dos ejemplos existentes.

El panel no es el único modo de escribir pantallas en .NET. Una app instalada en el teléfono con .NET MAUI (*Multi-platform App UI*, el marco de Microsoft para apps nativas de teléfono y escritorio) dibuja sus pantallas con controles del sistema y las describe en XAML. Si la pantalla mezcla lo que se ve con lo que recuerda (el texto buscado, la lista filtrada, si está cargando), cada cambio obliga a tocar las dos cosas juntas. MVVM las separa en dos clases: la vista sólo muestra, y otra clase, el ViewModel, guarda el estado y las acciones. La guía 7 deja MVVM fuera de la app de captura y lo nombra sólo como contraste ([T-N13.2.3](#t-n13-2-3)<!-- etapa 6 -->); por eso aquí se lee, no se construye. Sirve al practicante que se encuentre una app MAUI hecha así, y al que tenga que explicar por qué la pantalla de captura de la guía 7 no se parece a ella.

#### 2. Definición

XAML es un lenguaje de marcas basado en XML con que MAUI describe una pantalla: cada etiqueta es un control (una lista, un botón, un campo) y sus atributos, las propiedades del control. El archivo `.xaml.cs` que lo acompaña, el *code-behind*, es la clase C# de esa misma pantalla.

**¿Dónde vive el estado de una pantalla MAUI para que la vista XAML sólo lo muestre?**

**Respuesta: en el ViewModel, una clase C# aparte que la página toma como su contexto de enlace, el `BindingContext`.**

Resuelve que la vista y lo que la pantalla recuerda cambien por separado. Microsoft describe el patrón como una separación en tres capas: «the XAML user interface, called the view, the underlying data, called the model, and an intermediary between the view and the model, called the viewmodel», y agrega: «The `BindingContext` for the view is usually an instance of the viewmodel» (Microsoft Learn, *Data binding and MVVM*, `MS-MVVM`). La dirección del conocimiento es una sola: «a model is ignorant of the viewmodel, and a viewmodel is ignorant of the view» (`MS-MVVM`). En EJ-N4.15 la página recibe su ViewModel en el constructor y lo pone como contexto: `BindingContext = _vm = vm;` (`LocalidadesPage.xaml.cs`, L12). **Qué no es:**
- **Un componente Razor.** En el panel, la vista y el estado están en el mismo archivo: el marcado arriba y los campos en el bloque `@code` de abajo ([T-N4.1.2](#t-n4-1-2)). En EJ-N4.16, la misma pantalla de localidades escrita en Razor guarda su estado en campos como `_localidades`, `_modelo` y `_cargando`, dentro de su `@code` (`Localidades.razor`, L108-L114). No hay una segunda clase ni un contexto de enlace.
- **El code-behind.** Es parte de la vista. En EJ-N4.15 sólo hace dos cosas: asigna el contexto y, cuando la página aparece, le pide al ViewModel que cargue (`LocalidadesPage.xaml.cs`, L9-L20). Ningún dato de la pantalla se guarda ahí.

**¿Cómo se entera la vista de que un dato del ViewModel cambió, si el ViewModel no conoce a la vista?**

**Respuesta: por la notificación de cambio: el ViewModel avisa con el evento `PropertyChanged`, y el enlace de datos que declaró el XAML lo escucha y actualiza el control.**

Resuelve que el ViewModel pueda cambiar un valor sin llamar a la vista. «Viewmodels typically implement the `INotifyPropertyChanged` interface, which provides the ability for a class to raise the `PropertyChanged` event whenever one of its properties changes. The data binding mechanism in .NET MAUI attaches a handler to this `PropertyChanged` event» (`MS-MVVM`). El enlace se escribe en el XAML con `{Binding …}`: en EJ-N4.15, el buscador enlaza `Text="{Binding SearchText}"` (`LocalidadesPage.xaml`, L14) y la lista, `ItemsSource="{Binding Visible}"` (L32). La lista se entera de otro modo. `Visible` es una propiedad de sólo lectura que nunca cambia de valor: es siempre la misma `ObservableCollection<T>` (`LocalidadesViewModel.cs`, L20), «a dynamic data collection that provides notifications when items get added or removed, or when the whole list is refreshed» (Microsoft Learn, *ObservableCollection<T> Class*, `MS-OC`). Esa notificación es otro evento, `CollectionChanged`. Para refiltrar, el ViewModel vacía la colección y la vuelve a llenar (L90-L91), y la lista recibe cada cambio por ese evento, no por `PropertyChanged`. El ejemplo no escribe el evento `PropertyChanged` a mano: hereda de `ObservableObject` y marca sus campos con `[ObservableProperty]`, de la biblioteca CommunityToolkit.Mvvm, que «allows generating observable properties from annotated fields» (Microsoft Learn, *ObservableProperty attribute*, `MS-OBS`): del campo `_searchText` sale la propiedad `SearchText` (`LocalidadesViewModel.cs`, L24-L25). Para eso la clase se declara `partial`, partida en dos: una parte la escribe uno y la otra la genera la biblioteca al compilar («annotated fields need to be in a partial class», `MS-OBS`). La biblioteca genera también un método parcial que corre cuando el valor cambia, y el ejemplo lo usa para refiltrar: `partial void OnSearchTextChanged(string value) => ApplyFilter();` (L47). **Qué no es:** que el ViewModel redibuje la pantalla. El ViewModel sólo cambia sus propiedades y avisa; quien toca el control es el enlace. Tampoco es una lectura única: un enlace sin notificación muestra el valor del momento en que se creó la página, y Microsoft lo muestra con una fecha que «never change» (`MS-MVVM`, «Simple MVVM»).

**¿Cómo llega un toque de la persona a una acción del ViewModel sin un manejador en el code-behind?**

**Respuesta: por un comando: una propiedad del ViewModel de tipo `ICommand`, enlazada a la propiedad `Command` del control.**

Resuelve que la acción viva con el estado que modifica. «The viewmodel can contain commands, which are methods that are executed in reaction to a specific activity in the view such as a Button click» (`MS-MVVM`, «Commanding»). En EJ-N4.15, el botón flotante enlaza `Command="{Binding AddCommand}"` (`LocalidadesPage.xaml`, L84) y el gesto de arrastrar hacia abajo de la lista, `Command="{Binding LoadCommand}"` (L30). Del lado del ViewModel, los comandos salen de métodos marcados con `[RelayCommand]`: `LoadAsync` (`LocalidadesViewModel.cs`, L51-L66) es el que la página y el XAML usan como `LoadCommand`. El nombre sale de una regla fija: «The generator will use the method name and append "Command" at the end», y «for asynchronous methods, the "Async" suffix is also stripped before "Command" is appeneded» (Microsoft Learn, *RelayCommand attribute*, `MS-RC`; la errata «appeneded» es de la página). **Qué no es:** el manejador de evento. Microsoft lo nombra como la forma tradicional: los toques «traditionally they are processed in the code-behind file in a handler for the `Clicked` event» (`MS-MVVM`), y el comando es la alternativa «much better suited to the MVVM architecture».

```mermaid
flowchart LR
  V["Vista<br/>LocalidadesPage.xaml"] -->|"{Binding} y Command"| VM["ViewModel<br/>LocalidadesViewModel"]
  VM -->|"PropertyChanged"| V
  VM --> S["LocalidadService<br/>(Application)"]
  S --> R["Repositorio<br/>SQLite en el teléfono"]
```

La flecha de vuelta no es una referencia: el ViewModel no nombra a la vista, sólo dispara un evento que el enlace escucha. El artefacto de esta sección, la lectura de una pantalla con sus tres piezas (contexto, enlaces y comandos), es lo que usa la guía 7 para explicar por qué su pantalla de captura no tiene ViewModel: el contenido es Razor y corre en un WebView ([T-N13.2.3](#t-n13-2-3)<!-- etapa 6 -->).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1, E2 | No aplica: el alta del tramo y la del bacheo se hacen en el panel, con componentes Razor y sin ViewModel ([T-N4.1.2](#t-n4-1-2)) | C2: el panel web es el único cliente del compromiso |
| E3 | No aplica: la geometría se corrige desde QGIS, que no tiene pantallas propias del caso | — |
| E4 | No aplica: la demostración desde cero levanta la API y el panel con contenedores; una app de teléfono no entra en ella | — |
| E5 | Es el escenario del contraste: una app instalada que trabaja sin señal. EJ-N4.15 guarda sus datos en una base SQLite dentro del teléfono (`MauiProgram.cs`, L40-L41) y no habla con ningún servidor (`MovilidadUrbana.MAUI.csproj`, L3-L6); la app de captura de la guía 7 deja MVVM fuera de sus pantallas de negocio ([T-N13.2.3](#t-n13-2-3)<!-- etapa 6 -->) | C2: la captura en el teléfono. C5 (estado de carga del dato; [contextos](#mr-contextos)<!-- etapa 6 -->): lo que «falta subir» es de la guía 7 ([T-N13.6.2](#t-n13-6-2)<!-- etapa 6 -->) |
| E6, E7 | No aplica: la revisión en oficina y el paso del problema a las tareas no deciden cómo se organiza una pantalla | — |

#### 4. Ejemplos concretos

Los dos ejemplos son la misma pantalla, el ABM de localidades de un caso de movilidad urbana (no es el caso vial), escrita de dos maneras. Esta guía no los compiló ni los corrió: los dos son E\*, y lo que tienen registrado es una lectura del código con `git`, en `Ejemplos/01-Clean/EJ-N4.15-MVVM-En-MAUI/` y `Ejemplos/01-Clean/EJ-N4.16-Razor-En-Contenedor-MAUI/` del repositorio de guías, cada una con su `SALIDA.md`. Ninguna línea sale de una app corriendo.

**EJ-N4.15 (E\*).** Demuestra una pantalla MAUI con MVVM: la página XAML toma su ViewModel por inyección y lo pone como contexto; el ViewModel guarda el texto buscado, la provincia elegida, la lista visible y el estado de la lista, y expone los comandos. Precondiciones para leerlo: un clon del repositorio en la revisión citada. Para compilarlo hace falta, además, el workload de .NET MAUI con el SDK de Android: el proyecto apunta a `net10.0-android` con `<UseMaui>true</UseMaui>` (`MovilidadUrbana.MAUI.csproj`, L9 y L12) y usa CommunityToolkit.Mvvm 8.4.2 y Microsoft.EntityFrameworkCore.Sqlite 10.0.11 (L36-L37); la versión de MAUI la pone el workload (`$(MauiVersion)`, L34): SIN VERIFICAR. Resultado esperado, al leer:

| Qué buscar | Dónde está |
| --- | --- |
| El tipo de datos que la vista espera, declarado para que el compilador revise los enlaces («At XAML compile time, any invalid binding expressions will be reported as build errors», Microsoft Learn, *Compiled bindings*, `MS-CB`) | `Pages/LocalidadesPage.xaml`, L6: `x:DataType="vm:LocalidadesViewModel"` |
| El contexto de enlace | `Pages/LocalidadesPage.xaml.cs`, L12 |
| Los enlaces de la búsqueda, el filtro y la lista | `Pages/LocalidadesPage.xaml`, L14, L20 y L32 |
| Los estados de la lista (los de [T-N4.2.2](#t-n4-2-2)) | `Presentation/ListState.cs`: `Cargando`, `ConDatos`, `Vacio`, `FiltradoSinResultados`; el ViewModel los traduce en `IsLoading`, `IsEmpty` e `IsFilteredEmpty` (`LocalidadesViewModel.cs`, L37-L41), y el XAML muestra la lista con datos (`LocalidadesPage.xaml`, L32) o, cuando está vacía, el indicador de carga, el estado vacío o el de sin resultados (L62-L73) |
| Las propiedades observables y su reacción | `Presentation/Localidades/LocalidadesViewModel.cs`, L24-L35 y L47-L49 |
| Los comandos | `LocalidadesViewModel.cs`, L51-L79; enlazados en `LocalidadesPage.xaml`, L30 y L84 |
| Quién crea la página y el ViewModel | `MauiProgram.cs`, L49 y L53: los dos se registran con vida *transient* en el contenedor de servicios ([T-N1.3.3](#t-n1-3-3)) |

Las órdenes para tenerlo a mano y leer las líneas de la tabla (las de la `SALIDA.md` de EJ-N4.15, que trae también lo que imprimen):

```bash
git clone https://github.com/hdcm-dev/Lab-E2E.WebBlazor.git
cd Lab-E2E.WebBlazor
git checkout -q 1f02f40
cd src/MovilidadUrbana.MAUI
ls Pages Presentation Presentation/Localidades
cat -n Pages/LocalidadesPage.xaml | sed -n '6p;14p;20p;30p;32p;62,64p;69p;84p'
cat -n Pages/LocalidadesPage.xaml.cs | sed -n '9,13p'
cat -n Presentation/Localidades/LocalidadesViewModel.cs | sed -n '24,41p;47,49p'
cat -n MauiProgram.cs | sed -n '40,41p;49p;53p'
```

Un tramo de lo que imprimen (`SALIDA.md` de EJ-N4.15):

```text
$ cat -n Pages/LocalidadesPage.xaml.cs | sed -n '9,13p'
     9	    public LocalidadesPage(LocalidadesViewModel vm)
    10	    {
    11	        InitializeComponent();
    12	        BindingContext = _vm = vm;
    13	    }
```

Dónde: repositorio público Lab-E2E.WebBlazor, `src/MovilidadUrbana.MAUI/` (las tres páginas en `Pages/`, sus ViewModels en `Presentation/Localidades/` y `Presentation/Encuestas/`), revisión `1f02f40`. Las capturas de `evidencia/` son de una revisión anterior y no muestran este código.

**EJ-N4.16 (E\*, contraste).** Demuestra pantallas Razor dentro de una app MAUI sin MVVM: un contenedor nativo MAUI (`src/FrameworkConcept.Shell/FrameworkConcept.Shell.csproj`, `<UseMaui>true</UseMaui>` en L30) muestra en un único `HybridWebView` (lo dice el comentario de `src/FrameworkConcept.Shell/Pages/ContenidoPage.xaml`, L2, y se crea en el código, `ContenidoPage.xaml.cs`, L41) un contenido compilado a Blazor WebAssembly (`src/FrameworkConcept.Content/FrameworkConcept.Content.csproj`, L1: `Sdk="Microsoft.NET.Sdk.BlazorWebAssembly"`). Su pantalla de localidades, `src/FrameworkConcept.Content/Pages/Localidades.razor`, es la contracara de la de EJ-N4.15: el marcado y el estado en el mismo archivo (`@code`, L108). Precondiciones para correrlo: las que lista su `README.md`, «Qué hace falta» (Docker, la imagen de compilación con el workload de Android que arma el propio ejemplo, y un dispositivo Android con WebView 94 o mayor). Resultado esperado, al leer: los tres archivos citados, y que ninguna clase del contenido hereda de `ObservableObject` ni asigna un `BindingContext`. Por qué no es Blazor Hybrid, aunque corra Razor dentro de MAUI, es de [T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->. Dónde: repositorio público Lab-Documentos, `Concepts/Framework-Concept/Demo/`, revisión `19fa5b9`.

Las órdenes para leerlo (las de la `SALIDA.md` de EJ-N4.16):

```bash
git clone https://github.com/hdcm-dev/Lab-Documentos.git
cd Lab-Documentos
git checkout -q 19fa5b9
cd Concepts/Framework-Concept/Demo
grep -n 'UseMaui' src/FrameworkConcept.Shell/FrameworkConcept.Shell.csproj
grep -n 'new HybridWebView' src/FrameworkConcept.Shell/Pages/ContenidoPage.xaml.cs
sed -n '1p' src/FrameworkConcept.Content/FrameworkConcept.Content.csproj
grep -n '@code' src/FrameworkConcept.Content/Pages/Localidades.razor
git grep -n -E 'ObservableObject|BindingContext' -- .
```

La última no imprime nada y sale con 1: en toda la carpeta, ninguna línea nombra `ObservableObject` ni `BindingContext` (`SALIDA.md` de EJ-N4.16).

#### 5. Preguntas guía

- ¿Qué propiedad del ViewModel enlaza la lista de localidades, y qué pasa en la pantalla cuando esa colección cambia?
  *Pista:* [T-N4.8.2](#t-n4-8-2): la tabla de EJ-N4.15 en la parte 4, fila de los enlaces, y en el segundo concepto de la parte 2, el párrafo de la colección.
- La persona escribe en el buscador: ¿qué método del ViewModel corre, y por qué el code-behind no se entera?
  *Pista:* [T-N4.8.2](#t-n4-8-2): `LocalidadesViewModel.cs`, L47, y el segundo concepto de la parte 2.
- ¿Qué cambia si la misma pantalla se escribe en Razor, como en el panel?
  *Pista:* [T-N4.8.2](#t-n4-8-2): el «Qué no es» del primer concepto y EJ-N4.16 en la parte 4.
- Te pasan una pantalla MAUI y no encontrás su ViewModel: ¿qué línea buscás primero, y en qué archivo?
  *Pista:* [T-N4.8.2](#t-n4-8-2): la tabla de EJ-N4.15, filas del contexto de enlace y de quién crea la página.
- En EJ-N4.15, ¿de dónde salen los datos de la lista?
  *Pista:* [T-N4.8.2](#t-n4-8-2): la fila E5 de la parte 3 y la fila «Datos» de la ficha del anexo.
- ¿Cuándo no aplica?
  *Pista:* [T-N4.8.2](#t-n4-8-2): la parte 3, filas E1 y E2, y lo que dice la guía 7 de sus pantallas en [T-N13.2.3](#t-n13-2-3)<!-- etapa 6 -->.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El estado está en la página» | «El estado está en `LocalidadesViewModel`; la página lo toma como `BindingContext` en `LocalidadesPage.xaml.cs`, L12» |
| «Al buscar, la página filtra la lista» | «Al cambiar `SearchText`, el ViewModel corre `ApplyFilter` (L47), que vacía y vuelve a llenar `Visible`; la colección avisa con `CollectionChanged` y el enlace actualiza la lista» |
| «El panel también podría usar MVVM, es lo mismo» | «El panel es Razor: estado y marcado en el mismo componente, en el servidor; MVVM es la forma de una app MAUI con XAML» |
| «La app de la guía 7 es MAUI, así que sus pantallas son XAML con MVVM» | «Su contenedor es MAUI, pero las pantallas de negocio son Razor en un WebView ([U-N13.3](#u-n13-3)<!-- etapa 6 -->)» |

**Antipatrones (criterio de esta guía).** Guardar datos de la pantalla en el code-behind; que el ViewModel nombre controles de la vista; manejar un toque con un evento `Clicked` y además con un comando.

**Puntos clave.**
- En MVVM la vista sólo muestra; el estado y las acciones están en el ViewModel, que la página toma como `BindingContext`.
- El ViewModel no conoce a la vista: avisa con `PropertyChanged` y el enlace hace el resto.
- Un toque llega al ViewModel por un comando, no por un manejador del code-behind.
- El panel no usa MVVM: es Razor, con estado y marcado en el mismo componente.

#### 7. Anexo

Ficha de lectura de una pantalla MVVM, para llenar al abrir una app MAUI ajena:

| Campo | Pregunta que lo completa |
| --- | --- |
| Página | ¿Qué archivo `.xaml` dibuja la pantalla, y cuál es su code-behind? |
| Tipo de datos de la vista | ¿Qué clase declara `x:DataType`? |
| Contexto de enlace | ¿Dónde se asigna el `BindingContext`, y quién crea esa instancia? |
| Enlaces | ¿Qué propiedades del ViewModel lee la vista, y cuáles escribe (la búsqueda, un selector)? |
| Notificación | ¿Cómo avisa el ViewModel de un cambio: `INotifyPropertyChanged` a mano o un atributo que lo genera? |
| Comandos | ¿Qué acciones expone, y qué control dispara cada una? |
| Estados | ¿Qué estados de pantalla tiene, y qué bloque de la vista muestra cada uno ([T-N4.2.2](#t-n4-2-2))? |
| Datos | ¿De dónde salen los datos: una base en el teléfono o un servidor? |

**Lista de verificación.**
- [ ] Ningún dato de la pantalla se guarda en el code-behind.
- [ ] El ViewModel no nombra ningún control de la vista.
- [ ] Cada control que cambia un valor tiene su enlace, y cada acción su comando.
- [ ] Cada estado de la lista tiene un bloque visible en la vista.
- [ ] La revisión del repositorio leído está anotada.

**Fuentes.**
- Microsoft Learn, *ASP.NET Core Blazor hosting models* (`MS-HOST`), https://learn.microsoft.com/en-us/aspnet/core/blazor/hosting-models?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Blazor Server» (limitaciones) y la tabla «Which Blazor hosting model should I choose?», fila «Run apps offline once downloaded».
- Microsoft Learn, *Data binding and MVVM - .NET MAUI* (`MS-MVVM`), https://learn.microsoft.com/en-us/dotnet/maui/xaml/fundamentals/mvvm?view=net-maui-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): introducción, «Simple MVVM» y «Commanding».
- Microsoft Learn, *ObservableProperty attribute* (`MS-OBS`), https://learn.microsoft.com/en-us/dotnet/communitytoolkit/mvvm/generators/observableproperty (consultada el 2026-12-09).
- Microsoft Learn, *ObservableCollection<T> Class* (`MS-OC`), https://learn.microsoft.com/en-us/dotnet/api/system.collections.objectmodel.observablecollection-1?view=net-10.0 (actualizada el 2026-07-01; consultada el 2026-12-09): resumen de la clase.
- Microsoft Learn, *RelayCommand attribute* (`MS-RC`), https://learn.microsoft.com/en-us/dotnet/communitytoolkit/mvvm/generators/relaycommand (actualizada el 2024-01-10; consultada el 2026-12-09): «How it works».
- Microsoft Learn, *Compiled bindings - .NET MAUI* (`MS-CB`), https://learn.microsoft.com/en-us/dotnet/maui/fundamentals/data-binding/compiled-bindings?view=net-maui-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Compiled bindings in XAML».
- Lab-E2E.WebBlazor (repositorio público), https://github.com/hdcm-dev/Lab-E2E.WebBlazor, revisión `1f02f40`: `src/MovilidadUrbana.MAUI/`.
- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos, revisión `19fa5b9`: `Concepts/Framework-Concept/Demo/`.

<a id="t-n4-8-3"></a>
### T-N4.8.3 Captura de un toque

Marca PPS: opcional (heredada) · Escenarios: E5 · C2 · Ejemplos: EJ-N13.12 (AC, guía 7: ver [T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->)

Este tema es de la guía 7: lo trata [T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->, «Un toque», que responde «¿cómo se registra un hallazgo sin señal y sin detenerse?» con una sola pantalla, sin mapa ni formulario, y con deshacer. No es un formulario de alta como el del panel ([U-N4.3](#u-n4-3)).
