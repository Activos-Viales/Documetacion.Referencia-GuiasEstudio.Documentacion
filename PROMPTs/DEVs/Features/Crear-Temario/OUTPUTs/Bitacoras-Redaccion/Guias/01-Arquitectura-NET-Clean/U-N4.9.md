<a id="u-n4-9"></a>
## U-N4.9 El cascarón del panel con el sistema de diseño V2: barra superior, menú lateral y patrón de página

Marca PPS: esencial (Plan de Trabajo de la PPS, §2.3, «Compromiso», y §2.4, «Panel web»)<!-- etapa 6: PC:L178; PC:L231 --> · el tema oscuro de [T-N4.9.1](#t-n4-9-1): sin fuente en el Plan

**Qué es.** Quien entra al panel a consultar un tramo o a cargar un bacheo tiene que saber, antes de buscar el dato, en qué sección está y cómo se llega a las demás. Esta unidad arma lo que queda a la vista en todas las pantallas: la barra superior, el menú lateral y la forma común de toda página. A ese conjunto se lo llama el **cascarón** del panel. Se arma componiendo las clases de una hoja de estilos propia, con la forma del sistema de diseño del panel (V2), y ninguna pantalla escribe CSS. El Plan de Trabajo de la PPS pone el panel dentro del compromiso («API y panel en contenedores con pruebas contra base real», §2.3<!-- etapa 6: PC:L178 -->) y lo define como «Blazor en modo Interactive Server: C# ejecutado en el servidor, conectado al navegador» (§2.4)<!-- etapa 6: PC:L231 -->: sin navegación no se llega a zonas, rutas, tramos y bacheos. El título nombra el sistema de diseño: qué es uno, y cómo se escriben sus tokens, su tema y sus nombres de clase, se enseña en [T-N4.4.3](#t-n4-4-3) y [T-N4.4.4](#t-n4-4-4). Esta unidad usa lo mínimo de él y remite allá.

**Para quién.** El practicante, perfiles A, B y C, que va a construir el panel web Blazor Interactive Server (C2) y necesita un lugar donde poner cada pantalla nueva antes de escribirla. Los escenarios (E1 a E7) y los contextos (C1 a C5; C1 es el método, tradicional o SDD) son los del [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->). Sirve a la columna conducida: en E1 la persona de consulta (nivel 1) llega a «Tramos», y en E2 la de carga (nivel 2) llega a «Bacheos». En esta unidad la persona es todavía un usuario de ejemplo, ILUSTRATIVO: el ingreso real llega con [U-N3.3](#u-n3-3)<!-- etapa 6 -->, que se lee después.

**Qué deja.** El cascarón del panel vial: una barra superior con la marca, un menú horizontal y un menú de usuario con el tema; un menú lateral de dos niveles, con el ítem activo calculado por la ruta y un cajón en pantallas angostas; y la página en cuatro zonas. Todo compuesto con clases de la hoja, sin CSS en ninguna pantalla, y probado sin navegador. Se comprueba con el punto 4 de la definición de terminado del Plan: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero» (Anexo B)<!-- etapa 6: PA:L239 -->. EJ-N4.19 ejercita la parte «integrada»: compila sin avisos, pasan sus 35 pruebas del panel, cada sección responde 200 y las seis fallas provocadas fallan donde deben. Lo corre un `dotnet run` dentro de la imagen del SDK, que no es el arranque desde cero: ese llega con [U-N6.5](#u-n6-5)<!-- etapa 6 -->, cuando el panel entra a los contenedores del caso. Se comprueba también con la prueba de identificación: frente a una pantalla del panel, el lector señala la barra, el menú, la miga, la cabecera y el rótulo, y dice qué pregunta responde cada uno (criterio de esta guía para esta unidad).

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): dónde corre el C# de la pantalla y qué es el circuito ([T-N4.1.1](#t-n4-1-1)); los componentes Razor, con sus parámetros y eventos ([T-N4.1.2](#t-n4-1-2)).
- HTML y CSS básicos: una etiqueta con sus atributos, una clase y una regla de CSS con su selector. Se dan por sabidos: ninguna unidad del temario los enseña.
- Para leer las pruebas: bUnit dibuja un componente sin navegador y le hace clic. Se aprende en [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 --> (guía 2); aquí alcanza con esa frase.

**Ejemplo base: EJ-N4.19 (AC, con `SALIDA.md`: compilación, pruebas, el panel corriendo, seis fallas provocadas y un recorrido en un navegador, corridos el 2026-12-09).** Atraviesa las tres secciones del capítulo. Cada una lo nombra por su id y muestra en su parte 4 los archivos que enseña.
- **Qué demuestra.** Lo que queda a la vista en todas las pantallas del panel y cómo se llega a cada sección, sin que ninguna pantalla escriba CSS: la barra superior con la marca, el menú horizontal y el menú de usuario, con el tema; el menú lateral de dos niveles, con el ítem activo calculado por la ruta y el cajón; la página en cuatro zonas; y una hoja mínima propia en tres archivos.
- **Precondiciones.** El SDK 10.0.403 (o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`), con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; red para el primer restore. No pide base ni navegador. Es una copia del último paso de la cadena de código de la guía 1, EJ-N3.16 (cierre de [U-N3.1](#u-n3-1)<!-- etapa 6 -->), con el prefijo cambiado: las seis capas y sus pruebas vienen iguales, y sólo crecen el panel (`src/EJ-N4.19.Tramos.Panel`) y su proyecto de pruebas (`tests/EJ-N4.19.Tramos.Panel.Tests`). El panel sigue referenciando sólo `Contracts`, como en el esqueleto de punta a punta del incremento I1 ([incrementos](#mr-incrementos)<!-- etapa 6 -->).
- **Resultado esperado.** El de la corrida del 2026-12-09: la solución compila con 0 avisos y 0 errores (en la del 2026-12-10, con 2 avisos `NU1903` de `Microsoft.Extensions.Validation` 10.0.13 en el proyecto de pruebas del panel: una vulnerabilidad publicada del paquete fijado en `Directory.Packages.props`, no un cambio de este ejemplo, y esta guía no cambia la versión fijada); pasan 109 pruebas sin base (45 del dominio, 10 de aplicación, 17 de infraestructura, 2 de la API y 35 del panel); el panel responde 200 en sus siete rutas y 404 en `/no-existe`; las seis fallas provocadas dan código de salida 1, cada una con la prueba que la ataja.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `aa7a889`.
- **Datos.** Los del conjunto de ejemplo de [`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md) §3.1, escritos a mano en `Datos/DatosDeEjemplo.cs`: dos zonas, tres rutas, los tramos `RN99990020` y `RN99990030` y un bacheo. Son ILUSTRATIVOS. El cascarón todavía no llama a la API, pero los tramos ya tienen la forma de `TramoResponse`, el contrato que publica ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->).
- **En un navegador.** La imagen del SDK no trae navegador; el recorrido se hizo aparte, con Chromium (imagen `mcr.microsoft.com/playwright:v1.62.1-noble`), sobre el panel publicado (`SALIDA.md`, «En un navegador», con capturas en `capturas/`). Se comprobó el menú anclado a 992 px y el cajón a 991 px, el menú horizontal oculto desde 1024 px, el tema elegido después de una recarga y de la navegación mejorada, el foco visible al recorrer con Tab y el menú horizontal con el teclado. También se comprobó lo que pasa al seguir un enlace con la navegación mejorada: la barra cierra sus menús y el menú lateral mueve el ítem activo. La fuente oficial no lo garantiza: los manejadores de `LocationChanged` «are typically invoked», y pide que la lógica de la aplicación «not rely on invoking a location changing handler, as there's no guarantee of the handler executing» ([Microsoft Learn, *ASP.NET Core Blazor navigation*](https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0), «Enhanced navigation and form handling»); en la corrida, corrieron. La misma corrida mostró un defecto: el botón del cajón se veía también con el menú anclado, a 1280 y a 992 px, porque en `panel.css` la regla `.icon-btn` anulaba a `.topbar__menu { display: none; }`. En la corrida del 2026-12-10, con esa regla después de `.icon-btn`, el botón se oculta a 1280 y a 992 px y aparece a 991 px ([T-N4.9.2](#t-n4-9-2)); esa corrida también cambió el modal de reconexión de la plantilla por el aviso de EJ-N4.4 y lo vio aparecer con el servidor congelado (`SALIDA.md`, «Corrida del 2026-12-10», bloque 9). Quedan SIN VERIFICAR el parpadeo del tema, que no se filmó, y lo que anuncia un lector de pantalla.

Así se reparte el trabajo entre los archivos del panel:

```mermaid
flowchart TB
  App["App.razor<br/>el documento: tema.js y las hojas en el head"] --> R["Routes.razor<br/>(de la plantilla)"]
  R --> L["MainLayout.razor<br/>estático"]
  L --> N["Navegacion.razor<br/>@rendermode InteractiveServer<br/>barra superior y menú lateral"]
  L --> W["main class=wrap<br/>@Body: la página"]
  W --> P["cada página, estática<br/>miga · cabecera · rótulo · contenido"]
  M["MapaDeNavegacion.cs<br/>grupos, secciones y rótulos"] --> N
  M --> H["Home.razor"]
  T["tokens.css · marca.css · panel.css"] -.-> N
  T -.-> P
```

**Temas.** [T-N4.9.1 Barra superior, menú horizontal, menú de usuario y tema](#t-n4-9-1) · [T-N4.9.2 Menú lateral: niveles, ítem activo y cajón](#t-n4-9-2) · [T-N4.9.3 Patrón de página](#t-n4-9-3)

<a id="t-n4-9-1"></a>
### T-N4.9.1 Barra superior, menú horizontal, menú de usuario y tema

Marca PPS: esencial (la barra y los menús, heredada de la unidad) · sin fuente en el Plan (el tema oscuro) · Escenarios: E1, E2, E4 · Ejemplos: EJ-N4.19 (AC, ver la [apertura](#u-n4-9): la barra, sus dos menús y el tema, con `SALIDA.md`; el tema guardado y el foco, comprobados en un navegador)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir una sola vez la franja que queda arriba en todas las pantallas del panel, con la marca, un menú que abre cuando la persona lo activa, con un clic, Enter o espacio (nunca sólo al pasar el mouse), y el menú de la persona, con el cambio de tema. Y a decidir qué parte del cascarón es interactiva y qué parte no.

**Qué se necesita.** [U-N4.1](#u-n4-1), HTML y CSS básicos, y el SDK o la imagen de las precondiciones de EJ-N4.19 ([apertura](#u-n4-9)).

La barra superior es lo primero que ve la persona y lo único que no cambia cuando pasa de «Tramos» a «Bacheos». Si cada página la escribiera por su cuenta, bastaría que una se olvidara del menú de usuario para que la persona quedara sin salida. Por eso la barra es un componente que usa el layout, y las páginas no la conocen. Esta sección muestra sus tres piezas y el tema, que la persona elige desde su menú y que cambia el panel entero sin que ninguna pantalla se entere. Le sirve a quien arma el panel y a quien lo revisa: cada pieza tiene una prueba que la sostiene sin abrir un navegador.

#### 2. Definición

Cuatro términos de apoyo. **Layout** (en esta guía, el cascarón) es el componente que envuelve a todas las páginas: dibuja lo común y deja un hueco, `@Body`, donde Blazor pone la página de la ruta. **Token** es una variable de CSS con nombre (`--ink`, `--primario`) que guarda un valor de diseño; las reglas usan `var(--ink)` y nunca el color escrito. **BEM** (*Block, Element, Modifier*) es una forma de nombrar clases: el bloque (`user-menu`), el elemento con dos guiones bajos (`user-menu__panel`) y la variante con dos guiones (`user-menu__item--danger`); los estados van aparte, con `is-` (`is-open`). Tokens y BEM se enseñan en [T-N4.4.4](#t-n4-4-4). **Prerenderizado** es la primera pasada de una página interactiva: el servidor la arma como HTML y la manda antes de que exista el circuito ([T-N4.1.1](#t-n4-1-1)).

**¿Qué queda a la vista en todas las pantallas del panel, y desde dónde cambia la persona de sección o de tema?**

**Respuesta: la barra superior, una franja fija arriba con la marca, el menú horizontal para cambiar de sección y el menú de usuario, donde está el tema, escrita una vez en un componente que dibuja el layout.**

Resuelve la repetición y el olvido: la marca, los menús y el lugar del cierre de sesión están en un solo archivo, `Navegacion.razor`, y `MainLayout.razor` lo pone sobre todas las páginas. En EJ-N4.19, una prueba pide seis rutas (el inicio, las cuatro secciones y el detalle de un tramo) y comprueba en cada una que llegan `header.topbar`, `aside#menu-lateral` y `main.wrap` (`CascaronTests`, seis casos en verde en `SALIDA.md`, paso 4). **Qué no es:** el menú lateral, que también queda a la vista y vive en el mismo archivo, pero no tiene el tema: ordena las secciones en grupos y marca dónde está la persona ([T-N4.9.2](#t-n4-9-2)). Tampoco es el layout, que pone la barra sobre cada página pero no la dibuja. Ni la cabecera de la página, la segunda zona del patrón de [T-N4.9.3](#t-n4-9-3), que lleva el título de cada pantalla y cambia en cada una.

**¿Cómo llega a la lista de secciones de arriba una persona que usa sólo el teclado, o un teléfono sin mouse?**

**Respuesta: con un menú horizontal que abre cuando la persona activa su botón (un clic, un toque, Enter o espacio), nunca sólo al pasar el mouse, y que cierra con otro clic, con Escape, cuando el foco sale de la lista y al navegar.**

Resuelve que una rama del menú quede inalcanzable. El temario lo pide así: «el menú horizontal abre por clic y por foco, nunca sólo por hover»<!-- etapa 6: ART §5.1.5, T-N4.9.1 -->. Lo que no se negocia es la última parte, «nunca sólo por hover». La apertura por foco, en cambio, choca con la guía de menús desplegables del W3C, que es la fuente pública de accesibilidad: «Submenus should not open when using the tab key to navigate through the menu», porque quien usa el teclado tendría que pasar por todos los ítems del submenú para llegar al siguiente, y el submenú se cierra «when the focus leaves the submenu» ([W3C WAI, *Fly-out Menus*](https://www.w3.org/WAI/tutorials/menus/flyout/), «Keyboard Users», actualizada el 13 de abril de 2026). Criterio de esta guía: prevalece el W3C. El menú abre por activación, cierra con Escape y al salir el foco, y nunca abre sólo por hover.

En EJ-N4.19 el disparador es un `<button>` con `aria-expanded`, que dice si la lista está abierta, y `aria-controls`, que dice qué lista abre. La activación por teclado no pide código aparte: la misma página del W3C aclara que «click events are activated regardless of the input method», así que el manejador del clic sirve también para el teclado: en Chromium, Enter y Espacio abrieron la lista (`SALIDA.md`, «En un navegador», bloque 2). La prueba `El_menu_horizontal_abre_por_clic_y_no_por_foco` comprueba que el foco solo no abre la lista, que un clic la abre y otro la cierra, y que Escape la cierra; `El_menu_horizontal_cierra_cuando_el_foco_sale_de_la_lista`, que sigue abierta cuando el foco pasa del botón a uno de sus enlaces y se cierra cuando sale (`SALIDA.md`, paso 4). Si el foco vuelve a abrir la lista, la primera falla: «el foco solo no lo abre» (paso 11). El cierre espera 100 ms porque, al pasar del botón a un enlace, el navegador avisa primero que el foco salió (`focusout`) y enseguida que entró (`focusin`), y los dos avisos viajan por el circuito. En Chromium, con Tab el foco llega a «Secciones» y la lista sigue cerrada; se recorren sus cuatro enlaces sin que se cierre; el Tab siguiente la cierra; y abrir el menú de usuario también la cierra, así que las dos listas no quedan abiertas a la vez (bloques 2 y 3). **Qué no es:** un menú que se despliega con `:hover` en CSS o con un evento de mouse, que el teclado y la pantalla táctil no alcanzan. Tampoco es un menú que se abre solo al pasar con Tab.

**¿Dónde encuentra la persona, en cualquier pantalla, lo que es suyo y no de la sección que está mirando?**

**Respuesta: en el menú de usuario, un botón con su nombre que abre un panel con sus datos, el cambio de tema y el lugar del cierre de sesión.**

Resuelve que lo personal quede siempre en el mismo lugar, arriba a la derecha, separado de la navegación. En EJ-N4.19 la persona es «Usuario de ejemplo», con un correo `usuario@ejemplo.test`: ILUSTRATIVO, porque el ingreso real llega con [U-N3.3](#u-n3-3)<!-- etapa 6 -->. El cierre de sesión aparece como lugar, con su rótulo, pero deshabilitado (`El_cierre_de_sesion_es_un_lugar_todavia_deshabilitado`, paso 4). Su forma real es un formulario que se envía con POST, con el botón adentro, y se arma con el ingreso, en [U-N3.3](#u-n3-3)<!-- etapa 6 --> y [U-N4.5](#u-n4-5). **Qué no es:** un enlace `<a href>` que cierra la sesión al seguirlo. Tampoco es el control de acceso: mostrar u ocultar opciones según el nivel no protege nada, y eso se trata en [U-N4.5](#u-n4-5).

**¿Cómo pasa la persona todo el panel a colores oscuros, sin que ninguna pantalla tenga que saberlo?**

**Respuesta: con un tema por atributo: `data-theme="dark"` en `<html>` redefine los tokens, y sin el atributo rige el claro; la elección se guarda en el navegador y se aplica antes de pintar.**

Resuelve que el cambio toque un solo lugar. En EJ-N4.19, `tokens.css` declara los tokens en `:root` y los redefine bajo `html[data-theme="dark"]`; `panel.css` sólo usa `var(--…)`, así que no cambia una línea.

Un archivo `tema.js` pone o saca el atributo y guarda la elección en `localStorage`, el almacén del navegador para cada sitio ([U-N4.6](#u-n4-6)). Se carga en el `<head>`, antes de las hojas, para que la página se pinte de una vez con el tema elegido: en la corrida, `tema.js` está en la línea 5 del HTML y las hojas en las líneas 7 a 10 (paso 5). En Chromium, al recargar con el tema oscuro guardado, `<html>` ya tenía `data-theme="dark"` cuando entró la primera hoja (`SALIDA.md`, «En un navegador», bloque 5). El parpadeo en sí, un cuadro claro antes del oscuro, no se filmó: SIN VERIFICAR.

Falta una pieza, la navegación mejorada de Blazor. Al seguir un enlace, Blazor pide la página nueva y la aplica sobre el documento sin recargarlo, y la fuente oficial advierte que eso «may undo dynamic changes to the DOM if the updated content isn't part of the server rendering». El atributo del tema es uno de esos cambios: el servidor manda `<html>` sin él (lo comprueba `El_tema_se_aplica_antes_que_las_hojas_y_nada_viene_de_otro_sitio`). Por eso `tema.js` lo vuelve a aplicar en el evento que la misma fuente indica: «you can use the `enhancedload` event to listen for enhanced page updates. This allows for re-applying changes to the DOM that may have been undone by an enhanced page update» ([Microsoft Learn, *ASP.NET Core Blazor navigation*](https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0), «Enhanced navigation and form handling»). En Chromium funciona: después de seguir un enlace con la navegación mejorada, el tema siguió oscuro (bloque 5). **Qué no es:** `prefers-color-scheme`, una consulta de CSS (*media feature*). MDN la describe así: «is used to detect if a user has requested light or dark color themes» ([MDN, *prefers-color-scheme*](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme), actualizada el 10 de noviembre de 2026). Esa preferencia la decide el equipo de la persona, no un botón del panel. Tampoco es una segunda hoja de estilos oscura, que habría que mantener a la par de la primera.

**¿Qué parte del cascarón necesita el circuito, y qué parte puede ir como HTML fijo?**

**Respuesta: sólo `Navegacion`, porque abre y cierra menús y cambia el tema; el layout y las páginas quedan estáticos, y el layout declara la barra interactiva donde la usa: `<Navegacion @rendermode="InteractiveServer" />`.**

Resuelve dos cosas. La primera es que el layout no puede ser interactivo en una aplicación con un modo por página. La fuente oficial lo explica: a un componente interactivo no se le puede pasar un fragmento de contenido desde un padre estático, y agrega: «The same thing happens if you attempt to adopt interactive rendering in a layout that inherits from LayoutComponentBase, such as the app's MainLayout component, in an app that adopts per-page/component rendering». La solución es la que propone la misma página: aplicar el modo a una instancia, «use the `@rendermode` Razor directive attribute where the component is used» ([Microsoft Learn, *ASP.NET Core Blazor render modes*](https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0), «Apply a render mode to a component instance» y «Child component with a serializable parameter»). `Navegacion` no recibe parámetros, así que nada tiene que viajar. La segunda es que las páginas sólo muestran, y el modo por omisión es el estático ([T-N4.1.1](#t-n4-1-1)). Además, la identidad del panel ([U-N3.3](#u-n3-3)<!-- etapa 6 -->) va a necesitar páginas estáticas. Aunque la barra sea interactiva, el servidor la manda ya armada, porque el prerenderizado viene activado ([T-N4.1.1](#t-n4-1-1)): por eso `curl` y las pruebas ven el menú completo sin circuito. **Qué no es:** el modo para toda la aplicación, con `<Routes @rendermode="InteractiveServer" />`, que haría interactivas también las páginas ([U-N4.1](#u-n4-1)).

El artefacto que deja esta sección es la barra de `Navegacion.razor`, con sus dos menús y el tema. La pregunta siguiente es qué hay debajo de la barra, a la izquierda: [T-N4.9.2](#t-n4-9-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La persona de consulta llega a «Tramos» desde el menú «Secciones» de la barra, en cualquier pantalla. El menú de usuario muestra quién está; en esta unidad, un usuario ILUSTRATIVO | C2: sólo el panel web Blazor Interactive Server; abrir los menús pide el circuito, y sin conexión no abren |
| E2 | La persona de carga llega a «Bacheos» por el mismo menú; la barra no cambia | C5: no aplica a la barra, que no muestra datos del caso |
| E3, E5 | No aplica: la edición desde QGIS y la captura sin señal no pasan por el panel web | — |
| E4 | La hoja, el tema y el JavaScript se sirven desde el propio panel, sin CDN (un servidor de terceros que reparte archivos comunes a muchos sitios): la demostración en otra computadora no depende de un sitio de terceros (comprobado en el HTML, paso 4) | Con el SDK de `global.json` |
| E6, E7 | No aplica: la revisión en oficina y el paso del problema a la lista no deciden la barra | — |

En C1, la barra es la misma con B o con C. Cambia por dónde entra su forma. Con B, el criterio de aceptación lo escribe el equipo, por ejemplo «se llega a Tramos en dos clics desde cualquier pantalla» (ILUSTRATIVO). Con C, el mapa de navegación de [T-N4.9.2](#t-n4-9-2) entra a la especificación, y el agente no da la barra por hecha sin las pruebas de la parte 4.

#### 4. Ejemplos concretos

**EJ-N4.19 (AC, ver la [apertura](#u-n4-9)).** De este ejemplo, la sección usa la barra, los dos menús y el tema. Se escriben a mano ocho archivos: el proyecto del panel y sus `using` comunes; el documento, `App.razor`, que viene de la plantilla y cambia el `<head>`; el JavaScript del tema; los dos archivos de tokens; el componente de la barra y el menú; y sus pruebas con bUnit, con su proyecto. `Program.cs` y `Routes.razor` son los de la plantilla, sin cambios (README del ejemplo); el aviso de reconexión es el de EJ-N4.4, en lugar del modal de la plantilla (más abajo, con los tokens). Los demás archivos escritos a mano están en la carpeta del ejemplo y se muestran en la sección que los usa, o se nombran con su ruta: `src/EJ-N4.19.Tramos.Panel/Datos/DatosDeEjemplo.cs`, los datos ILUSTRATIVOS de la apertura, y `…/Datos/Formato.cs`, que da formato a las progresivas.

El proyecto del panel, `src/EJ-N4.19.Tramos.Panel/EJ-N4.19.Tramos.Panel.csproj`. Referencia sólo a `Contracts`, como en el esqueleto de punta a punta. `RootNamespace` y `AssemblyName` le sacan el prefijo del ejemplo al espacio de nombres (`Tramos.Panel`). `BlazorDisableThrowNavigationException` cambia la forma en que Blazor informa una navegación pedida desde el servidor; este ejemplo no la ejercita, y su efecto queda SIN VERIFICAR aquí. No trae paquetes: todo lo que usa viene con el SDK web.

```xml
<Project Sdk="Microsoft.NET.Sdk.Web">

  <ItemGroup>
    <ProjectReference Include="..\EJ-N4.19.Tramos.Contracts\EJ-N4.19.Tramos.Contracts.csproj" />
  </ItemGroup>

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Panel</RootNamespace>
    <AssemblyName>Tramos.Panel</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <BlazorDisableThrowNavigationException>true</BlazorDisableThrowNavigationException>
  </PropertyGroup>

</Project>
```

Los `using` comunes a todos los componentes, `src/EJ-N4.19.Tramos.Panel/Components/_Imports.razor`. Las dos últimas líneas, `Tramos.Contracts` y `Tramos.Panel.Datos`, son las que dejan a las páginas usar `TramoResponse` y los datos de ejemplo sin nombrar el espacio de nombres.

```razor
@using System.Net.Http
@using System.Net.Http.Json
@using Microsoft.AspNetCore.Components.Forms
@using Microsoft.AspNetCore.Components.Routing
@using Microsoft.AspNetCore.Components.Web
@using static Microsoft.AspNetCore.Components.Web.RenderMode
@using Microsoft.AspNetCore.Components.Web.Virtualization
@using Microsoft.JSInterop
@using Tramos.Panel
@using Tramos.Panel.Components
@using Tramos.Panel.Components.Layout
@using Tramos.Contracts
@using Tramos.Panel.Datos
```

El documento, `src/EJ-N4.19.Tramos.Panel/Components/App.razor`. Lo que cambia respecto de la plantilla es el `<head>`: `tema.js` primero y después las hojas, en orden.

```razor
<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <base href="/" />
    @* El tema va antes que las hojas: así la página se pinta una sola vez, con el tema elegido. *@
    <script src="@Assets["js/tema.js"]"></script>
    <ResourcePreloader />
    <link rel="stylesheet" href="@Assets["css/tokens.css"]" />
    <link rel="stylesheet" href="@Assets["css/marca.css"]" />
    <link rel="stylesheet" href="@Assets["css/panel.css"]" />
    <link rel="stylesheet" href="@Assets["Tramos.Panel.styles.css"]" />
    <ImportMap />
    <HeadOutlet />
</head>

<body>
    <Routes />
    @* El aviso de reconexión de EJ-N4.4 en lugar del modal de la plantilla. *@
    <AvisoDeReconexion />
    <script src="@Assets["_framework/blazor.web.js"]"></script>
</body>

</html>
```

El tema, `src/EJ-N4.19.Tramos.Panel/wwwroot/js/tema.js`. Es un script clásico y no un módulo, porque tiene que correr antes de que se pinte la página, y deja tres funciones en `window.tema` para que el componente las llame. Es la excepción a [U-N4.6](#u-n4-6), que pide módulos: un módulo se importa después del primer render, y eso es tarde para el tema.

```javascript
// El tema del panel. Claro: <html> sin atributo. Oscuro: <html data-theme="dark">.
// La elección se guarda en el navegador (localStorage) y se aplica antes de pintar:
// por eso este archivo se carga en el <head>, antes de las hojas de estilo, y no es un módulo.
window.tema = (function () {
    var CLAVE = 'tema';

    function aplicar() {
        var guardado = null;
        try { guardado = localStorage.getItem(CLAVE); } catch (e) { /* sin almacenamiento: queda el claro */ }
        if (guardado === 'oscuro') {
            document.documentElement.setAttribute('data-theme', 'dark');
        } else {
            document.documentElement.removeAttribute('data-theme');
        }
    }

    function actual() {
        return document.documentElement.getAttribute('data-theme') === 'dark' ? 'oscuro' : 'claro';
    }

    function alternar() {
        var nuevo = actual() === 'oscuro' ? 'claro' : 'oscuro';
        try { localStorage.setItem(CLAVE, nuevo); } catch (e) { /* se aplica igual, sin recordarlo */ }
        if (nuevo === 'oscuro') {
            document.documentElement.setAttribute('data-theme', 'dark');
        } else {
            document.documentElement.removeAttribute('data-theme');
        }
        return nuevo;
    }

    return { aplicar: aplicar, actual: actual, alternar: alternar };
})();

window.tema.aplicar();

// La navegación mejorada de Blazor actualiza el documento sin recargarlo y puede dejar <html> como lo
// mandó el servidor, sin el atributo. Se vuelve a aplicar después de cada navegación.
document.addEventListener('DOMContentLoaded', function () {
    if (window.Blazor && window.Blazor.addEventListener) {
        window.Blazor.addEventListener('enhancedload', window.tema.aplicar);
    }
});
```

Los tokens, `src/EJ-N4.19.Tramos.Panel/wwwroot/css/tokens.css`, y la marca, `…/css/marca.css`. Son los dos únicos archivos del panel con colores. El aviso de reconexión es el de EJ-N4.4 que pide [T-N4.1.1](#t-n4-1-1), en lugar del modal de la plantilla: `Components/Layout/AvisoDeReconexion.razor` y su JavaScript, iguales a los de EJ-N4.4, y su hoja aislada, que toma los colores de estos tokens (`--warning`, `--warning-tint` y `--ink`). En Chromium, con el servidor congelado, el aviso aparece abajo con un solo texto, «La reconexión falló. Volvemos a intentar en 0 segundos.», en una región `status`, y se oculta al volver el circuito (`SALIDA.md`, «Corrida del 2026-12-10», bloque 9, y la captura `capturas/n4.19-10-aviso-reconectando.png`). Los valores son neutros, de ejemplo, no medidos.

```css
/* Los tokens del panel: la única fuente de color, forma, sombra y movimiento.
   Una pantalla no escribe un color: usa var(--…). El tema oscuro sólo redefine tokens.
   Valores neutros de ejemplo, no medidos. La familia de la marca está en marca.css. */
:root {
    --ink: #0d2622;   --ink-soft: #3b524e;  --muted: #71857f;
    --line: #e3eae7;  --bg: #eef3f1;        --surface: #ffffff;
    --danger: #d63a4a;  --danger-tint: #fcebed;
    --success: #16a34a; --success-tint: #dcfce7;
    --warning: #e08a16; --warning-tint: #fbf1dd;
    --radius: 20px; --radius-sm: 13px;
    --shadow-sm: 0 1px 2px rgba(13, 38, 34, .05);
    --shadow: 0 10px 30px -12px rgba(13, 38, 34, .16);
    --ease: cubic-bezier(.22, .61, .36, 1);
    --font: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

/* Tema oscuro: un atributo en <html>. Sin el atributo, el claro. */
html[data-theme="dark"] {
    --ink: #e4efec;   --ink-soft: #9ab8b3;  --muted: #5a7a75;
    --line: #1a3430;  --bg: #0d1f1d;        --surface: #112320;
    --danger-tint: #2e0f13; --success-tint: #0a2014; --warning-tint: #2a1d05;
    --shadow-sm: 0 1px 3px rgba(0, 0, 0, .4);
    --shadow: 0 10px 30px -12px rgba(0, 0, 0, .65);
}
```

```css
/* La marca de la organización: el único archivo que cambia de un producto a otro.
   Valores neutros de ejemplo, no medidos. */
:root {
    --primario: #3a5a78;       --primario-deep: #2b4560;
    --primario-tint: #e6edf3;  --primario-tint-2: #f3f6f9;
}

html[data-theme="dark"] {
    --primario-tint: #162330;  --primario-tint-2: #101b26;
}
```

La barra superior y el menú lateral, `src/EJ-N4.19.Tramos.Panel/Components/Layout/Navegacion.razor`. Va entero aquí; [T-N4.9.2](#t-n4-9-2) explica su segunda mitad, el `<aside>`.

```razor
@* La barra superior y el menú lateral: lo que queda a la vista en todas las pantallas.
   Es interactivo (el layout lo declara así) porque abre y cierra menús y cambia el tema. *@
@implements IDisposable
@inject NavigationManager Nav
@inject IJSRuntime JS

<header class="topbar">
    <div class="topbar__inner">
        <button type="button" class="icon-btn topbar__menu" aria-controls="menu-lateral"
                aria-expanded="@Si(cajonAbierto)" aria-label="@(cajonAbierto ? "Cerrar menú" : "Abrir menú")"
                @onclick="AlternarCajon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
        </button>

        <a class="brand" href="">
            <span class="brand__crest" aria-hidden="true">PV</span>
            <span>
                <span class="brand__name">Panel vial</span>
                <span class="brand__sub">Tramos y bacheos</span>
            </span>
        </a>

        <nav class="horizontal-nav" aria-label="Principal">
            <div class="@(seccionesAbierto ? "horizontal-nav__item is-open" : "horizontal-nav__item")" @onkeydown="TeclaEnSecciones"
                 @onfocusin="FocoEntraEnSecciones" @onfocusout="FocoSaleDeSecciones">
                <button type="button" class="horizontal-nav__trigger" aria-expanded="@Si(seccionesAbierto)" aria-controls="menu-secciones"
                        @onclick="AlternarSecciones">
                    Secciones
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
                </button>
                <div class="horizontal-nav__dropdown" id="menu-secciones" hidden="@(!seccionesAbierto)">
                    @foreach (var grupo in MapaDeNavegacion.Grupos)
                    {
                        @foreach (var seccion in grupo.Secciones)
                        {
                            <a class="horizontal-nav__link" href="@seccion.Ruta">@seccion.Titulo</a>
                        }
                    }
                </div>
            </div>
        </nav>

        <div class="topbar__spacer"></div>

        @* El usuario es ILUSTRATIVO: el ingreso real llega con la autenticación. *@
        <div class="@(usuarioAbierto ? "user-menu is-open" : "user-menu")" @onkeydown="TeclaEnUsuario">
            <button type="button" class="user" aria-expanded="@Si(usuarioAbierto)" aria-controls="menu-usuario"
                    @onclick="AlternarUsuario">
                <span class="avatar" aria-hidden="true">UE</span>
                <span>Usuario de ejemplo</span>
            </button>
            <div class="user-menu__panel" id="menu-usuario" hidden="@(!usuarioAbierto)">
                <div class="user-menu__header">
                    <span class="avatar" aria-hidden="true">UE</span>
                    <div>
                        <div class="user-menu__name">Usuario de ejemplo</div>
                        <div class="user-menu__email">usuario@ejemplo.test</div>
                    </div>
                </div>
                <div class="user-menu__divider"></div>
                <button type="button" id="tema" class="user-menu__item" @onclick="AlternarTema">
                    @(temaOscuro ? "Modo claro" : "Modo oscuro")
                </button>
                <div class="user-menu__divider"></div>
                @* El lugar del cierre de sesión. Su forma real es un formulario POST con el botón adentro,
                   y se arma con el ingreso; mientras tanto, el botón está deshabilitado. *@
                <button type="button" class="user-menu__item user-menu__item--danger" disabled>Cerrar sesión</button>
            </div>
        </div>
    </div>
</header>

<aside class="@(cajonAbierto ? "sidebar is-open" : "sidebar")" id="menu-lateral">
    <nav class="sidebar__body" aria-label="Secciones">
        <NavLink class="sidebar__link" ActiveClass="is-active" href="" Match="NavLinkMatch.All">Inicio</NavLink>
        @foreach (var grupo in MapaDeNavegacion.Grupos)
        {
            var abierto = grupoAbierto == grupo.Id;
            <div class="sidebar__group">
                <button type="button" class="sidebar__toggle" aria-expanded="@Si(abierto)" aria-controls="grupo-@grupo.Id"
                        @onclick="() => AlternarGrupo(grupo.Id)">
                    <span>@grupo.Titulo</span>
                    <svg class="sidebar__caret" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="9 18 15 12 9 6"></polyline></svg>
                </button>
                <div class="sidebar__submenu" id="grupo-@grupo.Id" hidden="@(!abierto)">
                    @foreach (var seccion in grupo.Secciones)
                    {
                        <NavLink class="sidebar__link" ActiveClass="is-active" href="@seccion.Ruta">@seccion.Titulo</NavLink>
                    }
                </div>
            </div>
        }
    </nav>
</aside>

@if (cajonAbierto)
{
    <div class="sidebar__backdrop" @onclick="CerrarTodo"></div>
}

@code {
    private bool cajonAbierto;
    private bool seccionesAbierto;
    private bool focoEnSecciones;
    private bool usuarioAbierto;
    private bool temaOscuro;
    private string? grupoAbierto;

    private static readonly TimeSpan EsperaAlSalirElFoco = TimeSpan.FromMilliseconds(100);

    protected override void OnInitialized()
    {
        // El grupo de la sección actual empieza abierto: el ítem activo queda a la vista.
        grupoAbierto = MapaDeNavegacion.GrupoDe(Nav.ToBaseRelativePath(Nav.Uri));
        Nav.LocationChanged += AlNavegar;
    }

    protected override async Task OnAfterRenderAsync(bool firstRender)
    {
        if (firstRender)
        {
            // El tema lo aplicó tema.js antes de pintar; aquí sólo se lee para el rótulo del botón.
            temaOscuro = await JS.InvokeAsync<string>("tema.actual") == "oscuro";
            StateHasChanged();
        }
    }

    private void AlNavegar(object? sender, LocationChangedEventArgs e)
    {
        // Al llegar a otra sección se cierra todo lo que estaba abierto, y se abre el grupo del ítem activo.
        CerrarTodo();
        grupoAbierto = MapaDeNavegacion.GrupoDe(Nav.ToBaseRelativePath(e.Location)) ?? grupoAbierto;
        InvokeAsync(StateHasChanged);
    }

    private void AlternarCajon() => cajonAbierto = !cajonAbierto;

    // Menú horizontal: abre y cierra con su botón (clic, toque, Enter o espacio), nunca por foco ni por hover.
    // También cierra con Escape, al navegar y cuando el foco sale de la lista (W3C, Fly-out Menus).
    private void AlternarSecciones() => seccionesAbierto = !seccionesAbierto;

    // Al pasar con Tab del botón a un enlace de la misma lista, el navegador avisa primero que el foco
    // salió (focusout) y enseguida que entró (focusin). Por eso el cierre espera un momento: si el foco
    // volvió a entrar, la lista sigue abierta.
    private void FocoEntraEnSecciones() => focoEnSecciones = true;

    private async Task FocoSaleDeSecciones()
    {
        focoEnSecciones = false;
        await Task.Delay(EsperaAlSalirElFoco);
        if (!focoEnSecciones)
        {
            seccionesAbierto = false;
        }
    }

    private void TeclaEnSecciones(KeyboardEventArgs e)
    {
        if (e.Key == "Escape") seccionesAbierto = false;
    }

    private void AlternarUsuario() => usuarioAbierto = !usuarioAbierto;

    private void TeclaEnUsuario(KeyboardEventArgs e)
    {
        if (e.Key == "Escape") usuarioAbierto = false;
    }

    // Acordeón: abrir un grupo cierra el otro.
    private void AlternarGrupo(string id) => grupoAbierto = grupoAbierto == id ? null : id;

    private async Task AlternarTema()
    {
        temaOscuro = await JS.InvokeAsync<string>("tema.alternar") == "oscuro";
    }

    private void CerrarTodo()
    {
        cajonAbierto = false;
        seccionesAbierto = false;
        usuarioAbierto = false;
    }

    private static string Si(bool valor) => valor ? "true" : "false";

    public void Dispose() => Nav.LocationChanged -= AlNavegar;
}
```

El proyecto de pruebas del panel, `tests/EJ-N4.19.Tramos.Panel.Tests/EJ-N4.19.Tramos.Panel.Tests.csproj`. Referencia cinco paquetes sin versión: las versiones salen del `Directory.Packages.props` de la raíz (bUnit 2.15.2, Mvc.Testing 10.0.11, NUnit 4.3.2, Test.Sdk 17.14.0 y NUnit3TestAdapter 5.0.0). Las dos últimas llevan en ese archivo su página de nuget.org; las tres primeras son las versiones de referencia del laboratorio de pruebas del temario, sin una página oficial abierta: su fuente pública queda SIN VERIFICAR.

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Panel.Tests</RootNamespace>
    <AssemblyName>Tramos.Panel.Tests</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
  </PropertyGroup>

  <!-- Las versiones salen del Directory.Packages.props de la raíz del repo. -->
  <ItemGroup>
    <!-- Mvc.Testing levanta el panel dentro de la prueba y pide páginas, como el navegador antes de conectarse. -->
    <PackageReference Include="Microsoft.AspNetCore.Mvc.Testing" />
    <!-- bUnit dibuja un componente sin navegador y le hace clic: la guía 2 lo enseña. Trae AngleSharp, que lee el HTML. -->
    <PackageReference Include="bunit" />
    <PackageReference Include="Microsoft.NET.Test.Sdk" />
    <PackageReference Include="NUnit" />
    <PackageReference Include="NUnit3TestAdapter" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\..\src\EJ-N4.19.Tramos.Panel\EJ-N4.19.Tramos.Panel.csproj" />
  </ItemGroup>

</Project>
```

Las pruebas de la barra y del menú, `tests/EJ-N4.19.Tramos.Panel.Tests/NavegacionTests.cs`.

```csharp
using Bunit;
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Web;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Panel.Components.Layout;

namespace Tramos.Panel.Tests;

/// <summary>
/// La barra y el menú, dibujados sin navegador (bUnit). Se hace clic, se mueve el foco y se navega,
/// y se mira el HTML que resulta. El JavaScript del tema no corre aquí: se comprueba que se lo llama.
/// </summary>
public class NavegacionTests
{
    private BunitContext ctx = null!;

    [SetUp]
    public void Preparar()
    {
        ctx = new BunitContext();
        ctx.JSInterop.Setup<string>("tema.actual").SetResult("claro");
    }

    [TearDown]
    public void Limpiar() => ctx.Dispose();

    private IRenderedComponent<Navegacion> Dibujar(string ruta = "/")
    {
        ctx.Services.GetRequiredService<NavigationManager>().NavigateTo(ruta);
        return ctx.Render<Navegacion>();
    }

    private static bool Oculto(IRenderedComponent<Navegacion> cut, string selector) =>
        cut.Find(selector).HasAttribute("hidden");

    [Test]
    public void El_cajon_abre_con_el_boton_y_cierra_con_el_fondo()
    {
        var cut = Dibujar();
        Assert.That(cut.Find("#menu-lateral").ClassList, Does.Not.Contain("is-open"));
        Assert.That(cut.Find(".topbar__menu").GetAttribute("aria-expanded"), Is.EqualTo("false"));

        cut.Find(".topbar__menu").Click();
        Assert.That(cut.Find("#menu-lateral").ClassList, Does.Contain("is-open"));
        Assert.That(cut.Find(".topbar__menu").GetAttribute("aria-expanded"), Is.EqualTo("true"));

        cut.Find(".sidebar__backdrop").Click();
        Assert.That(cut.Find("#menu-lateral").ClassList, Does.Not.Contain("is-open"));
        Assert.That(cut.FindAll(".sidebar__backdrop"), Is.Empty);
    }

    [Test]
    public void Al_navegar_se_cierra_el_cajon_y_se_abre_el_grupo_de_la_seccion()
    {
        var cut = Dibujar("/tramos");
        Assert.That(Oculto(cut, "#grupo-red-vial"), Is.False);
        Assert.That(Oculto(cut, "#grupo-activos"), Is.True);
        cut.Find(".topbar__menu").Click();

        ctx.Services.GetRequiredService<NavigationManager>().NavigateTo("/bacheos");

        cut.WaitForAssertion(() =>
        {
            Assert.That(cut.Find("#menu-lateral").ClassList, Does.Not.Contain("is-open"));
            Assert.That(Oculto(cut, "#grupo-activos"), Is.False);
            Assert.That(Oculto(cut, "#grupo-red-vial"), Is.True);
            Assert.That(cut.Find("#menu-lateral a.is-active").TextContent.Trim(), Is.EqualTo("Bacheos"));
        });
    }

    [Test]
    public void Los_grupos_son_un_acordeon()
    {
        var cut = Dibujar("/tramos");

        cut.Find("button[aria-controls='grupo-activos']").Click();

        Assert.That(Oculto(cut, "#grupo-activos"), Is.False);
        Assert.That(Oculto(cut, "#grupo-red-vial"), Is.True, "abrir uno cierra el otro");
    }

    [Test]
    public void El_menu_horizontal_abre_por_clic_y_no_por_foco()
    {
        var cut = Dibujar();
        Assert.That(Oculto(cut, "#menu-secciones"), Is.True);

        cut.Find(".horizontal-nav__item").FocusIn(new FocusEventArgs());   // llegar con Tab
        Assert.That(Oculto(cut, "#menu-secciones"), Is.True, "el foco solo no lo abre");

        cut.Find(".horizontal-nav__trigger").Click();          // clic, toque, Enter o espacio
        Assert.That(Oculto(cut, "#menu-secciones"), Is.False, "abre por clic");
        Assert.That(cut.Find(".horizontal-nav__trigger").GetAttribute("aria-expanded"), Is.EqualTo("true"));

        cut.Find(".horizontal-nav__trigger").Click();
        Assert.That(Oculto(cut, "#menu-secciones"), Is.True, "otro clic lo cierra");

        cut.Find(".horizontal-nav__trigger").Click();
        cut.Find(".horizontal-nav__item").KeyDown(new KeyboardEventArgs { Key = "Escape" });
        Assert.That(Oculto(cut, "#menu-secciones"), Is.True, "Escape lo cierra");
    }

    [Test]
    public async Task El_menu_horizontal_cierra_cuando_el_foco_sale_de_la_lista()
    {
        var cut = Dibujar();
        cut.Find(".horizontal-nav__trigger").Click();

        // Tab del botón al primer enlace: el foco sale de uno y entra en otro de la misma lista.
        // Los dos eventos suben hasta la lista, que es la que los escucha.
        var salida = cut.Find(".horizontal-nav__item").FocusOutAsync(new FocusEventArgs());
        cut.Find(".horizontal-nav__item").FocusIn(new FocusEventArgs());
        await salida;
        Assert.That(Oculto(cut, "#menu-secciones"), Is.False, "el foco sigue en la lista: queda abierta");

        // Tab desde el último enlace hacia afuera: el foco sale y no vuelve a entrar.
        await cut.Find(".horizontal-nav__item").FocusOutAsync(new FocusEventArgs());
        cut.WaitForAssertion(() => Assert.That(Oculto(cut, "#menu-secciones"), Is.True, "el foco salió: se cierra"));
        Assert.That(cut.Find(".horizontal-nav__trigger").GetAttribute("aria-expanded"), Is.EqualTo("false"));
    }

    [Test]
    public void El_menu_de_usuario_abre_por_clic_y_cierra_con_Escape()
    {
        var cut = Dibujar();
        Assert.That(Oculto(cut, "#menu-usuario"), Is.True);

        cut.Find("button.user").Click();
        Assert.That(Oculto(cut, "#menu-usuario"), Is.False);
        Assert.That(cut.Find("button.user").GetAttribute("aria-expanded"), Is.EqualTo("true"));

        cut.Find(".user-menu").KeyDown(new KeyboardEventArgs { Key = "Escape" });
        Assert.That(Oculto(cut, "#menu-usuario"), Is.True);
    }

    [Test]
    public void El_boton_de_tema_llama_a_tema_alternar_y_cambia_su_rotulo()
    {
        ctx.JSInterop.Setup<string>("tema.alternar").SetResult("oscuro");
        var cut = Dibujar();
        Assert.That(cut.Find("#tema").TextContent.Trim(), Is.EqualTo("Modo oscuro"));

        cut.Find("button.user").Click();
        cut.Find("#tema").Click();

        ctx.JSInterop.VerifyInvoke("tema.alternar");
        Assert.That(cut.Find("#tema").TextContent.Trim(), Is.EqualTo("Modo claro"));
    }

    [Test]
    public void El_cierre_de_sesion_es_un_lugar_todavia_deshabilitado()
    {
        var cut = Dibujar();

        var cerrar = cut.Find(".user-menu__item--danger");

        Assert.That(cerrar.TextContent.Trim(), Is.EqualTo("Cerrar sesión"));
        Assert.That(cerrar.HasAttribute("disabled"), Is.True);
    }
}
```

Las ocho pruebas, como salieron en la corrida (`SALIDA.md`, paso 4):

```text
  Passed Al_navegar_se_cierra_el_cajon_y_se_abre_el_grupo_de_la_seccion [212 ms]
  Passed El_boton_de_tema_llama_a_tema_alternar_y_cambia_su_rotulo [45 ms]
  Passed El_cajon_abre_con_el_boton_y_cierra_con_el_fondo [10 ms]
  Passed El_cierre_de_sesion_es_un_lugar_todavia_deshabilitado [3 ms]
  Passed El_menu_de_usuario_abre_por_clic_y_cierra_con_Escape [6 ms]
  Passed El_menu_horizontal_abre_por_clic_y_no_por_foco [18 ms]
  Passed El_menu_horizontal_cierra_cuando_el_foco_sale_de_la_lista [210 ms]
  Passed Los_grupos_son_un_acordeon [5 ms]
```

**Falla provocada: `tema.js` después de las hojas.** Se movió la línea del script debajo de la última hoja y se corrió la prueba del `<head>`. Falla y dice en qué posición quedó cada cosa (`SALIDA.md`, paso 8):

```text
 3: css/tokens.clf0n12ese.css
 4: css/marca.cj2jnv2vzc.css
 5: css/panel.pb6jlimoue.css
 6: Tramos.Panel.cyw6yd9i8u.styles.css
 tema.js en la posición 7
  Failed El_tema_se_aplica_antes_que_las_hojas_y_nada_viene_de_otro_sitio [340 ms]
  Error Message:
     tema.js antes de toda hoja
Assert.That(hojas.All(h => h.Indice > tema), Is.True)
  Expected: True
  But was:  False
```

La prueba ve el orden. En Chromium, al recargar, el tema ya estaba puesto cuando entró la primera hoja; el parpadeo que ese orden evita no se filmó.

#### 5. Preguntas guía

- ¿Qué tiene que estar en la barra de todas las pantallas, y qué tiene que quedarse en la cabecera de cada página? Si una acción sólo sirve en «Tramos», ¿dónde va?
  *Pista:* [T-N4.9.1, parte 2](#t-n4-9-1), la primera pregunta y su «qué no es»; la cabecera, en [T-N4.9.3, parte 2](#t-n4-9-3).
- Recorré la barra de EJ-N4.19 sólo con el teclado: ¿llegás a «Bacheos»?, ¿cuántas veces apretás Tab hasta el menú de usuario?, ¿qué pasa con la lista de secciones cuando salís de ella con Tab? Con la recomendación del W3C de la parte 2, decí qué parte de `Navegacion.razor` lo hace y qué prueba lo sostiene.
  *Pista:* [T-N4.9.1, parte 2](#t-n4-9-1), la segunda pregunta, y las pruebas `El_menu_horizontal_…` de `NavegacionTests.cs` (parte 4). El recorrido con Tab se responde con la corrida de EJ-N4.19 en un navegador (`SALIDA.md`, «En un navegador», bloque 2).
- Te pasan una barra cuyo menú abre con `:hover` en CSS. ¿Qué cambiás, y qué prueba muestra que el cambio alcanza?
  *Pista:* [T-N4.9.1, parte 2](#t-n4-9-1), la segunda pregunta y su «qué no es»; la prueba, en `NavegacionTests.cs` (parte 4).
- ¿Por qué `tema.js` no es un módulo, si [U-N4.6](#u-n4-6) pide módulos? ¿Qué pasaría con el tema si se cargara en `OnAfterRenderAsync`?
  *Pista:* [T-N4.9.1, parte 4](#t-n4-9-1), el párrafo de `tema.js` y la falla provocada; el orden del `<head>`, en la cuarta pregunta de la parte 2.
- ¿Cuándo no aplica? En una aplicación de una sola pantalla, o en una pantalla sin navegación, como la de ingreso, que no lleva el cascarón. El tema oscuro no aplica si el producto no lo pide: el Plan no lo nombra, y es opcional para el compromiso.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Cada página copia su propia barra | Una sola barra, en un componente que dibuja el layout |
| La lista de secciones abre con `:hover`, o se abre sola al pasar con Tab | Abre por activación (clic, toque, Enter o espacio), como recomienda el W3C, con `aria-expanded`, y cierra con Escape y al salir el foco |
| El layout entero con `@rendermode`, o la app entera interactiva «para que ande el menú» | Sólo el componente de la barra es interactivo; las páginas quedan estáticas |
| `<html class="dark">` puesto por cada página, o una segunda hoja oscura | `data-theme="dark"` en `<html>`, que sólo redefine tokens, aplicado antes de pintar y otra vez en `enhancedload` |
| El cierre de sesión como enlace | Un botón en el menú de usuario, que se vuelve un formulario POST con el ingreso |

**Antipatrones.** Escribir un color en la barra en lugar de un token; un script del tema al final del `<body>`, que deja pintar el claro y después cambia; un menú que sólo cierra con otro clic; un usuario escrito a mano que llega al ingreso sin la marca ILUSTRATIVO; fuentes o íconos desde un CDN, que dejan sin estilo la demostración en una computadora sin red.

**Puntos clave.**
- La barra se escribe una vez y la dibuja el layout: las páginas no la conocen.
- El menú de la barra abre por activación y nunca sólo por hover; con Tab no se abre solo, y cierra al salir el foco (W3C). EJ-N4.19 lo cumple: lo miden bUnit y Chromium.
- El tema es un atributo en `<html>` que redefine tokens: ninguna pantalla cambia.
- Sólo la barra es interactiva, y el prerenderizado la manda armada.
- Lo que hace un navegador (el tema guardado, el foco, los puntos de corte) se prueba en un navegador: en EJ-N4.19, con Chromium. El parpadeo no se filmó.

#### 7. Anexo

Plantilla comentada de la barra. Cada comentario es la pregunta que completa el campo.

```razor
<header class="topbar">
    <div class="topbar__inner">
        <button type="button" class="icon-btn topbar__menu" aria-controls="menu-lateral" aria-expanded="…">
            @* ¿Con qué se abre el menú lateral cuando no hay lugar para él? (T-N4.9.2) *@
        </button>
        <a class="brand" href="">@* ¿Qué marca se ve, y adónde lleva? *@</a>
        <nav class="horizontal-nav" aria-label="Principal">
            @* ¿Qué secciones se alcanzan desde aquí, y salen del mismo mapa que el menú lateral? *@
            @* ¿Abre por clic y con el teclado? ¿Cierra con Escape y al navegar? *@
        </nav>
        <div class="topbar__spacer"></div>
        <div class="user-menu">
            @* ¿Quién es la persona? (ILUSTRATIVO hasta U-N3.3) *@
            @* ¿Dónde cambia el tema? ¿Dónde está el cierre de sesión, y con qué forma? *@
        </div>
    </div>
</header>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Marca | ¿Qué nombre ve la persona, y desde qué archivo cambia de un producto a otro (`marca.css`)? |
| Menú horizontal | ¿Qué secciones lista, y salen del mapa de navegación? ¿Cómo se abre sin mouse? |
| Menú de usuario | ¿Qué datos de la persona muestra, y de dónde salen cuando haya ingreso? |
| Tema | ¿Qué atributo cambia, quién lo guarda y cuándo se vuelve a aplicar? |
| Cierre de sesión | ¿Está a la vista? ¿Qué forma tiene hoy, y cuál cuando llegue el ingreso? |
| Modo de render | ¿Qué componente es interactivo, y dónde se le pone el modo? |

**Lista de verificación.**
- [ ] La barra está en un componente y el layout la dibuja; ninguna página la repite.
- [ ] El menú horizontal abre por activación (no por foco ni sólo por hover), cierra con Escape, al salir el foco y al navegar, y lleva `aria-expanded` y `aria-controls`.
- [ ] El tema es `data-theme="dark"` en `<html>`, `tema.js` va antes de las hojas y se vuelve a aplicar en `enhancedload`.
- [ ] Sólo `Navegacion` declara `InteractiveServer`, en el layout.
- [ ] El usuario de ejemplo y el cierre de sesión están marcados como provisorios hasta [U-N3.3](#u-n3-3)<!-- etapa 6 -->.
- [ ] Lo que pide un navegador está capturado o declarado SIN VERIFICAR.

**Fuentes.**
- Microsoft Learn, *ASP.NET Core Blazor navigation* (`MS-NAV`), https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Enhanced navigation and form handling».
- Microsoft Learn, *ASP.NET Core Blazor render modes*, https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Render modes», «Apply a render mode to a component instance» y «Render mode propagation».
- W3C WAI, *Fly-out Menus*, https://www.w3.org/WAI/tutorials/menus/flyout/ (actualizada el 13 de abril de 2026; consultada el 2026-12-09): «Keyboard Users».
- MDN Web Docs, *prefers-color-scheme*, https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme (actualizada el 10 de noviembre de 2026; consultada el 2026-12-09): el primer párrafo.
- `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/README.md` y `SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).

<a id="t-n4-9-2"></a>
### T-N4.9.2 Menú lateral: niveles, ítem activo y cajón

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · Ejemplos: EJ-N4.19 (AC, ver la [apertura](#u-n4-9): el menú lateral, el mapa de navegación y el ítem activo, con `SALIDA.md`; el cajón a 991 px y el anclado a 992 px, comprobados en un navegador)

#### 1. Resumen ejecutivo

**Qué se aprende.** A armar el menú lateral del panel en dos niveles, desde un único mapa de navegación; a dejar que el framework marque el ítem de la sección donde está la persona, a partir de la ruta; y a convertir el menú en un cajón cuando la pantalla es angosta.

**Qué se necesita.** [T-N4.9.1](#t-n4-9-1) (el menú lateral vive en el mismo componente que la barra) y [U-N4.1](#u-n4-1).

El menú lateral responde dos preguntas a la vez: adónde puede ir la persona y en qué sección está ahora. La segunda es la que más se rompe. Si el ítem marcado se escribe a mano en el layout, el menú marca siempre el mismo, y deja de decir dónde está la persona. En Blazor lo calcula el componente `NavLink`, que compara su enlace con la URL. Esta sección muestra cómo se arma el menú desde un mapa, cómo se elige la comparación correcta (la falla provocada muestra la incorrecta) y qué pasa debajo de los 992 px de ancho.

#### 2. Definición

Dos términos de apoyo. **Ruta** es la parte de la URL que elige la página (`/tramos/RN99990020`); la ruta relativa es la misma sin la barra inicial (`tramos/RN99990020`). **Punto de corte** es el ancho de pantalla a partir del cual una regla de CSS cambia la disposición; se escribe con `@media (max-width: …)`.

**¿Cómo sabe la persona, sin leer la URL, en qué sección está?**

**Respuesta: por el ítem activo del menú lateral, el que el framework marca al comparar el enlace de cada ítem con la ruta actual.**

Resuelve que el menú diga dónde está la persona en cada página, también en las que no tienen ítem propio, como el detalle de un tramo. La fuente oficial describe el componente que lo hace: «A NavLink component behaves like an `<a>` element, except it toggles an `active` CSS class based on whether its `href` matches the current URL», y con `ActiveClass` se elige otra clase ([Microsoft Learn, *ASP.NET Core Blazor navigation*](https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0), «NavLink component»). En EJ-N4.19 la clase es `is-active`, la de los estados de la hoja. La comparación tiene dos opciones, y la que trae por defecto es la de prefijo: «NavLinkMatch.Prefix (*default*): The NavLink is active when it matches any prefix of the current URL»; con la otra, «NavLinkMatch.All: The NavLink is active when it matches the current URL, ignoring the query string and fragment» (misma página). Medido en EJ-N4.19, con la comparación por prefijo: en `/tramos/12` queda marcado un solo ítem, «Tramos», con `is-active` y `aria-current="page"` (`SALIDA.md`, paso 5). Ese «12» no es un código del diccionario: la página responde «No hay un tramo «12» en los datos de ejemplo.», y aun así el menú marca la sección. El atributo `aria-current="page"`, que le dice a un lector de pantalla cuál es la página actual, lo pone `NavLink` sin pedírselo. Está medido en el HTML; la página de Microsoft consultada no lo menciona. «Inicio» sí lleva `NavLinkMatch.All`, porque su enlace es `""`, y toda ruta comienza con la cadena vacía: con prefijo marcaría todas. Así lo explica `SALIDA.md`, sin una corrida que lo muestre: SIN VERIFICAR. **Qué no es:** una clase `is-active` escrita a mano sobre un ítem del layout, que marca siempre el mismo. Tampoco es la miga de pan de [T-N4.9.3](#t-n4-9-3): la miga dice el camino hasta la pantalla (Inicio / Tramos / RN99990020); el menú dice a qué sección pertenece y adónde más se puede ir.

**¿Cómo se ordenan las secciones para que la persona encuentre la suya sin leer una lista larga, y dónde se escriben una sola vez?**

**Respuesta: en dos niveles, grupo y sección, escritos en un único mapa de navegación que leen los dos menús y la página de inicio.**

Resuelve dos cosas. La agrupación: «Red vial» junta Zonas, Rutas y Tramos, y «Activos» junta Bacheos, y cada grupo se abre y se cierra como un acordeón, en el que abrir uno cierra el otro (`Los_grupos_son_un_acordeon`, paso 4). Y el lugar único: `MapaDeNavegacion.cs` tiene los grupos, las secciones, sus rutas y sus rótulos, así que una sección nueva se agrega en un archivo y aparece en el menú lateral, en el menú de la barra y en las tarjetas de inicio. El grupo del ítem activo llega abierto desde el servidor: en `/tramos/12`, `grupo-red-vial` abierto y `grupo-activos` oculto (`El_grupo_del_item_activo_llega_abierto`, paso 4). Si el grupo llegara cerrado, el ítem marcado estaría escondido. **Qué no es:** un menú de tres niveles, que esconde secciones dos clics más adentro. Tampoco son dos listas escritas a mano, una por menú, que con el tiempo dejan de coincidir.

**¿Qué hace el menú cuando la pantalla no tiene lugar para él y para la página a la vez?**

**Respuesta: se vuelve un cajón: debajo de 992 px de ancho se oculta, lo abre un botón de la barra y lo cierran el fondo oscuro o la navegación; desde 992 px queda anclado a la izquierda.**

Resuelve que en una pantalla angosta la página no quede apretada contra el menú, sin perder la navegación. En EJ-N4.19 la regla está en `panel.css`, con el punto de corte `@media (max-width: 991.98px)`. Debajo de los 1024 px se oculta además el menú horizontal de la barra, y el cajón queda como único camino. El número 992 es criterio del material: lo toma de la forma del sistema de diseño del panel, que dejó el menú anclado porque, como cajón en todos los anchos, la navegación no se veía nunca. En Chromium, a 992 px el menú está anclado y a 991 px es un cajón cerrado; a 1025 px el menú horizontal se ve y a 1024 px no (`SALIDA.md`, «En un navegador», bloque 6). El botón del cajón se oculta a 992 y a 1280 px, con el menú anclado, y aparece a 991 px: en `panel.css`, `.topbar__menu { display: none; }` va después de `.icon-btn`, que tiene la misma especificidad (`SALIDA.md`, «Corrida del 2026-12-10»; en la corrida anterior iba antes, y el botón se veía). Lo que sí está medido es el estado: el botón abre el cajón y cambia su `aria-expanded`, el fondo lo cierra, y al navegar se cierra y se abre el grupo de la sección nueva (`El_cajon_abre_con_el_boton_y_cierra_con_el_fondo` y `Al_navegar_se_cierra_el_cajon_y_se_abre_el_grupo_de_la_seccion`, paso 4). Lo de «al navegar» lo midió bUnit, que avisa el cambio de ruta con un `NavigationManager` de prueba. En un navegador, con la navegación mejorada, la fuente oficial dice que los manejadores de `LocationChanged` «are typically invoked» y que no hay garantía de que corran ([Microsoft Learn, *ASP.NET Core Blazor navigation*](https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0), «Enhanced navigation and form handling»). De ese aviso dependen `AlNavegar` y el ítem activo del `NavLink`, que está dentro del componente interactivo, después de seguir un enlace. En Chromium corrieron: al seguir un enlace desde el cajón, el cajón se cerró y el ítem activo pasó a la sección nueva (bloques 4 y 7). Que corran siempre, la fuente no lo garantiza. Lo medido es el estado con que cada página llega del servidor. Sin Bootstrap (una biblioteca de CSS y JavaScript muy usada) ni JavaScript de menús: el cajón es un campo `bool` del componente y una clase `is-open`. **Qué no es:** un cajón en todos los anchos, que obliga a abrir el menú para saber dónde se está. Tampoco es un menú que se encoge hasta dejar sólo íconos sin rótulo.

```mermaid
sequenceDiagram
  participant P as Persona
  participant N as NavLink (en el servidor)
  participant H as HTML del menú
  P->>N: pide /tramos/12
  N->>N: ¿"tramos" es prefijo de "tramos/12"? sí
  N->>H: class="sidebar__link is-active" aria-current="page"
  Note over N,H: «Zonas» y «Rutas» no son prefijo: sin clase
  Note over N,H: con NavLinkMatch.All, "tramos" ≠ "tramos/12": ningún ítem activo
```

El artefacto que deja esta sección es el menú lateral, con su mapa. Lo que falta es la parte derecha, la página: [T-N4.9.3](#t-n4-9-3).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | En el detalle de un tramo (`/tramos/RN99990020`) el menú sigue marcando «Tramos», y la persona de consulta sabe dónde está | C2: sólo el panel web. C5: el menú no cambia con los datos; una sección sin datos se marca igual |
| E2 | «Bacheos» está en otro grupo, «Activos», que se abre solo al llegar | Ninguno |
| E3, E5 | No aplica: no pasan por el panel web | — |
| E4 | No aplica: el menú no cambia nada en la demostración desde cero; lo comprueban las mismas pruebas | — |
| E6, E7 | No aplica: no deciden la navegación del panel | — |

En C1 el menú es el mismo con B o con C. Con B, el criterio de aceptación nombra adónde se llega y en cuántos pasos («se llega a Tramos en dos clics», ILUSTRATIVO). Con C, el mapa de navegación del anexo entra a la especificación, y cada fila es una comprobación.

#### 4. Ejemplos concretos

**EJ-N4.19 (AC, ver la [apertura](#u-n4-9)).** De este ejemplo, la sección usa el menú lateral (la segunda mitad de `Navegacion.razor`, que está entera en la parte 4 de [T-N4.9.1](#t-n4-9-1)), el mapa de navegación, el layout y las pruebas que piden páginas al panel.

El layout, `src/EJ-N4.19.Tramos.Panel/Components/Layout/MainLayout.razor`. Es estático; sólo la barra lleva el modo interactivo.

```razor
@inherits LayoutComponentBase

<div class="shell">
    <Navegacion @rendermode="InteractiveServer" />

    <main class="wrap">
        @Body
    </main>
</div>

<div id="blazor-error-ui" data-nosnippet>
    Ocurrió un error que la aplicación no manejó.
    <a href="." class="reload">Recargar</a>
    <span class="dismiss">🗙</span>
</div>
```

El mapa de navegación, `src/EJ-N4.19.Tramos.Panel/Components/Layout/MapaDeNavegacion.cs`:

```csharp
namespace Tramos.Panel.Components.Layout;

/// <summary>
/// El mapa de navegación del panel: un solo lugar para las secciones y sus rótulos.
/// Lo leen el menú lateral, el menú horizontal y la página de inicio, así que una sección nueva
/// se agrega aquí y aparece en los tres.
/// </summary>
public static class MapaDeNavegacion
{
    public sealed record Seccion(string Titulo, string Ruta, string Descripcion);

    public sealed record Grupo(string Id, string Titulo, IReadOnlyList<Seccion> Secciones);

    public static readonly IReadOnlyList<Grupo> Grupos =
    [
        new("red-vial", "Red vial",
        [
            new("Zonas", "zonas", "Las zonas en que el organismo divide la red."),
            new("Rutas", "rutas", "Cada ruta, con su código y su zona."),
            new("Tramos", "tramos", "Las partes de cada ruta, entre dos progresivas."),
        ]),
        new("activos", "Activos",
        [
            new("Bacheos", "bacheos", "Los baches detectados y reparados en cada tramo."),
        ]),
    ];

    /// <summary>
    /// El grupo de la sección en la que está la persona, según la ruta relativa (por ejemplo «tramos/12»),
    /// o null si no está en ninguna (la página de inicio).
    /// </summary>
    public static string? GrupoDe(string rutaRelativa)
    {
        var primerSegmento = rutaRelativa.Split('/', '?', '#')[0];
        return Grupos.FirstOrDefault(g => g.Secciones.Any(s => string.Equals(s.Ruta, primerSegmento, StringComparison.OrdinalIgnoreCase)))?.Id;
    }
}
```

Las pruebas que piden páginas al panel, `tests/EJ-N4.19.Tramos.Panel.Tests/CascaronTests.cs`. Usan dos piezas nuevas. `WebApplicationFactory`, del paquete Mvc.Testing, es una clase que arranca el panel entero dentro de la prueba y le da un cliente HTTP para pedirle páginas. AngleSharp, una biblioteca que llega con bUnit, convierte el HTML recibido en un árbol de elementos donde se busca con selectores de CSS, como `header.topbar`. Miran lo mismo que recibe el navegador antes de conectar el circuito. Este archivo también prueba la página y el `<head>`, que son de [T-N4.9.3](#t-n4-9-3) y [T-N4.9.1](#t-n4-9-1).

```csharp
using AngleSharp.Dom;
using AngleSharp.Html.Parser;
using Microsoft.AspNetCore.Mvc.Testing;

namespace Tramos.Panel.Tests;

/// <summary>
/// El panel corre dentro de la prueba y se le piden páginas por HTTP. Lo que se mira es el HTML que manda
/// el servidor: el mismo que recibe el navegador antes de conectar el circuito.
/// </summary>
public class CascaronTests
{
    private WebApplicationFactory<Program> fabrica = null!;
    private HttpClient cliente = null!;

    [OneTimeSetUp]
    public void Levantar()
    {
        fabrica = new WebApplicationFactory<Program>();
        cliente = fabrica.CreateClient();
    }

    [OneTimeTearDown]
    public void Bajar()
    {
        cliente.Dispose();
        fabrica.Dispose();
    }

    private async Task<IDocument> Pedir(string ruta)
    {
        var respuesta = await cliente.GetAsync(ruta);
        Assert.That((int)respuesta.StatusCode, Is.EqualTo(200), $"GET {ruta}");
        return new HtmlParser().ParseDocument(await respuesta.Content.ReadAsStringAsync());
    }

    [TestCase("/")]
    [TestCase("/zonas")]
    [TestCase("/rutas")]
    [TestCase("/tramos")]
    [TestCase("/tramos/RN99990020")]
    [TestCase("/bacheos")]
    public async Task Cada_seccion_trae_la_barra_el_menu_y_la_pagina(string ruta)
    {
        var doc = await Pedir(ruta);

        Assert.That(doc.QuerySelector("header.topbar"), Is.Not.Null, "barra superior");
        Assert.That(doc.QuerySelector("aside#menu-lateral"), Is.Not.Null, "menú lateral");
        Assert.That(doc.QuerySelector("main.wrap"), Is.Not.Null, "la página");
    }

    [TestCase("/", "Inicio")]
    [TestCase("/zonas", "Zonas")]
    [TestCase("/rutas", "Rutas")]
    [TestCase("/tramos", "Tramos")]
    [TestCase("/tramos/RN99990020", "Tramos")]
    [TestCase("/tramos/12", "Tramos")]
    [TestCase("/bacheos", "Bacheos")]
    public async Task El_item_activo_sale_de_la_ruta(string ruta, string esperado)
    {
        var doc = await Pedir(ruta);

        var activos = doc.QuerySelectorAll("#menu-lateral a.is-active")
            .Select(a => $"{a.TextContent.Trim()} (aria-current={a.GetAttribute("aria-current") ?? "no"})")
            .ToArray();
        TestContext.Out.WriteLine($"{ruta} -> {string.Join(", ", activos)}");

        Assert.That(activos, Is.EqualTo(new[] { $"{esperado} (aria-current=page)" }));
    }

    [TestCase("/tramos/12", "red-vial")]
    [TestCase("/bacheos", "activos")]
    public async Task El_grupo_del_item_activo_llega_abierto(string ruta, string grupo)
    {
        var doc = await Pedir(ruta);

        var abiertos = doc.QuerySelectorAll("#menu-lateral .sidebar__submenu")
            .Where(s => !s.HasAttribute("hidden"))
            .Select(s => s.Id)
            .ToArray();
        TestContext.Out.WriteLine($"{ruta} -> abiertos: {string.Join(", ", abiertos)}");

        Assert.That(abiertos, Is.EqualTo(new[] { $"grupo-{grupo}" }));
    }

    [TestCase("/")]
    [TestCase("/zonas")]
    [TestCase("/rutas")]
    [TestCase("/tramos")]
    [TestCase("/tramos/RN99990020")]
    [TestCase("/tramos/12")]
    [TestCase("/bacheos")]
    public async Task La_pagina_tiene_cuatro_zonas_en_orden(string ruta)
    {
        var doc = await Pedir(ruta);

        var zonas = doc.QuerySelector("main.wrap")!.Children
            .Select(e => $"{e.LocalName}.{e.ClassList.FirstOrDefault()}")
            .ToArray();
        TestContext.Out.WriteLine($"{ruta} -> {string.Join(" | ", zonas)}");

        Assert.That(zonas, Has.Length.EqualTo(4));
        Assert.That(zonas.Take(3), Is.EqualTo(new[] { "nav.crumb", "div.head", "div.section-label" }));
        Assert.That(doc.QuerySelector("main.wrap .head h1"), Is.Not.Null, "la cabecera lleva el título");
    }

    [Test]
    public async Task El_tema_se_aplica_antes_que_las_hojas_y_nada_viene_de_otro_sitio()
    {
        var doc = await Pedir("/");

        var cabecera = doc.Head!.Children.ToList();
        var tema = cabecera.FindIndex(e => e.LocalName == "script" && (e.GetAttribute("src") ?? "").Contains("js/tema"));
        var hojas = cabecera
            .Where(e => e.LocalName == "link" && e.GetAttribute("rel") == "stylesheet")
            .Select(e => (Indice: cabecera.IndexOf(e), Href: e.GetAttribute("href")!))
            .ToList();
        foreach (var (indice, href) in hojas) TestContext.Out.WriteLine($"{indice}: {href}");
        TestContext.Out.WriteLine($"tema.js en la posición {tema}");

        Assert.That(tema, Is.GreaterThanOrEqualTo(0), "tema.js en el <head>");
        Assert.That(hojas.All(h => h.Indice > tema), "tema.js antes de toda hoja");
        Assert.That(hojas, Has.Count.GreaterThanOrEqualTo(3));
        Assert.That(hojas[0].Href, Does.Contain("css/tokens"), "primero los tokens");
        Assert.That(hojas[1].Href, Does.Contain("css/marca"), "después la marca, que pisa los de la marca");
        Assert.That(hojas[2].Href, Does.Contain("css/panel"), "al final los bloques, que sólo usan tokens");

        var externos = doc.QuerySelectorAll("[src], link[href]")
            .Select(e => e.GetAttribute("src") ?? e.GetAttribute("href")!)
            .Where(u => u.StartsWith("http:") || u.StartsWith("https:") || u.StartsWith("//"))
            .ToArray();
        Assert.That(externos, Is.Empty, "sin CDN: todo sale del panel");

        Assert.That(doc.DocumentElement.HasAttribute("data-theme"), Is.False, "el servidor manda el claro");
    }
}
```

Lo que mostró la corrida (`SALIDA.md`, pasos 4 y 5). El ítem activo de cada ruta, y el menú de `/tramos/12` tal como lo manda el servidor:

```text
/ -> Inicio (aria-current=page)
/zonas -> Zonas (aria-current=page)
/rutas -> Rutas (aria-current=page)
/tramos -> Tramos (aria-current=page)
/tramos/RN99990020 -> Tramos (aria-current=page)
/tramos/12 -> Tramos (aria-current=page)
/bacheos -> Bacheos (aria-current=page)
```

```text
$ curl -s http://127.0.0.1:5081/tramos/12 | grep -E 'sidebar__link|sidebar__submenu|crumb__here|msg-state'
<aside class="sidebar" id="menu-lateral"><nav class="sidebar__body" aria-label="Secciones"><a href="" class="sidebar__link">Inicio</a><div class="sidebar__group"><button type="button" class="sidebar__toggle" aria-expanded="true" aria-controls="grupo-red-vial">
                <div class="sidebar__submenu" id="grupo-red-vial"><a href="zonas" class="sidebar__link">Zonas</a><a href="rutas" class="sidebar__link">Rutas</a><a href="tramos" class="sidebar__link is-active" aria-current="page">Tramos</a></div></div><div clas
                <div class="sidebar__submenu" id="grupo-activos" hidden><a href="bacheos" class="sidebar__link">Bacheos</a></div></div></nav></aside><!--Blazor:{"prerenderId":"ab339666d8fa474db205a240c61c5310"}-->
    <span class="crumb__here" aria-current="page">12</span></nav>
    <span class="section-label__count"><span class="badge">datos de ejemplo</span></span></div><p class="msg-state">No hay un tramo «12» en los datos de ejemplo.</p></main></div>
[código de salida: 0]
```

La salida está recortada aquí; entera, en `SALIDA.md`, paso 5; el comentario `<!--Blazor:{"prerenderId":…}-->` muestra que el menú llegó prerenderizado.

**Falla provocada: la sección compara la ruta entera.** Se agregó `Match="NavLinkMatch.All"` a los enlaces de sección y se corrió la prueba del ítem activo (`SALIDA.md`, paso 7). `/tramos` sigue marcando «Tramos», pero en el detalle de un tramo el menú ya no dice dónde se está:

```text
/tramos -> Tramos (aria-current=page)
/tramos/RN99990020 -> 
/tramos/12 -> 
  Failed El_item_activo_sale_de_la_ruta("/tramos/RN99990020","Tramos") [19 ms]
  Error Message:
     Assert.That(activos, Is.EqualTo(new[] { $"{esperado} (aria-current=page)" }))
  Expected is <System.String[1]>, actual is <System.String[0]>
  Values differ at index [0]
  Missing:  < "Tramos (aria-current=page)" >
```

Las reglas de `panel.css` del menú lateral y del cajón (el archivo completo está en la parte 4 de [T-N4.9.3](#t-n4-9-3)):

```css
.sidebar__link.is-active { background: var(--primario-tint); font-weight: 700; }
.sidebar__backdrop { display: none; }

@media (max-width: 991.98px) {
    .shell { grid-template-columns: minmax(0, 1fr); }
    .wrap { grid-column: 1; }
    .topbar__menu { display: inline-flex; }
    .sidebar {
        position: fixed; top: 0; bottom: 0; left: 0; z-index: 1041;
        width: min(300px, 85vw); overflow-y: auto;
        transform: translateX(-100%); visibility: hidden;
        transition: transform .25s var(--ease), visibility .25s;
    }
    .sidebar.is-open { transform: none; visibility: visible; box-shadow: var(--shadow); }
    .sidebar__backdrop {
        display: block; position: fixed; inset: 0; z-index: 1040;
        background: var(--ink); opacity: .35;
    }
}
```

#### 5. Preguntas guía

- ¿Qué ítem queda marcado en `/tramos/12`? ¿Y en `/tramos/RN99990020`? ¿Qué cambia si los enlaces de sección llevan `NavLinkMatch.All`, y por qué «Inicio» sí lo lleva?
  *Pista:* [T-N4.9.2, parte 2](#t-n4-9-2), la primera pregunta (las dos comparaciones de `NavLink`), y la falla provocada de la parte 4; «Inicio», en `Navegacion.razor` ([T-N4.9.1, parte 4](#t-n4-9-1)).
- ¿Y a 800 px de ancho? ¿Dónde está el menú, cómo se abre y qué lo cierra? ¿Qué parte de tu respuesta sale de una regla de CSS y qué parte comprobaste en una pantalla?
  *Pista:* [T-N4.9.2, parte 2](#t-n4-9-2), la tercera pregunta, y las reglas de `panel.css` al final de la parte 4. Lo que se ve en pantalla se responde con la corrida de EJ-N4.19 en un navegador (`SALIDA.md`, «En un navegador», bloques 6 y 7).
- Vas a sumar la sección «Señales» al grupo «Activos» (ILUSTRATIVO): ¿qué archivo tocás, y en qué tres lugares del panel aparece?
  *Pista:* [T-N4.9.2, parte 2](#t-n4-9-2), la segunda pregunta, y `MapaDeNavegacion.cs` en la parte 4.
- Te dan un layout con `class="sidebar__link is-active"` fijo sobre «Inicio». ¿Qué prueba de EJ-N4.19 lo atrapa?
  *Pista:* [T-N4.9.2, parte 4](#t-n4-9-2), `CascaronTests.cs` y la falla provocada; la primera fila de la parte 6.
- ¿Cuándo no conviene un menú lateral? Cuando la aplicación tiene tres o cuatro secciones, que entran en la barra; en un asistente de pasos, donde el camino es lineal y un menú invita a salir a mitad ([T-N4.4.1](#t-n4-4-1)); y en la pantalla de ingreso, que no tiene adónde ir.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El ítem activo escrito a mano en el layout | `NavLink` con `ActiveClass="is-active"`, que lo calcula por la ruta y pone `aria-current="page"` |
| Las secciones con `NavLinkMatch.All`: el detalle de un tramo no marca nada | Las secciones por prefijo (lo que trae por defecto); sólo «Inicio» con `NavLinkMatch.All` |
| Dos listas de secciones, una por menú | Un `MapaDeNavegacion` que leen los dos menús y la página de inicio |
| El grupo del ítem activo llega cerrado | El grupo de la ruta actual llega abierto desde el servidor |
| Un cajón en todos los anchos | Anclado desde 992 px y cajón debajo, que se cierra al navegar |

**Antipatrones.** Un tercer nivel de menú; rótulos que el menú acorta y la miga no («Tramos» en un lado, «Trm.» en el otro); un cajón que queda abierto después de elegir una sección; un menú que depende de JavaScript de terceros para abrir y cerrar; dar por comprobado el punto de corte porque la regla de CSS existe.

**Puntos clave.**
- El ítem activo lo calcula `NavLink` por la ruta; la comparación por prefijo es la que marca la sección en sus páginas de detalle.
- Dos niveles, un solo mapa: una sección nueva se agrega en un lugar.
- El grupo del ítem activo llega abierto.
- Anclado desde 992 px, cajón debajo; medido en Chromium. El botón del cajón se oculta con el menú anclado (1280 y 992 px) y aparece a 991 px, porque en `panel.css` la regla `.topbar__menu { display: none; }` va después de `.icon-btn`.

#### 7. Anexo

Plantilla comentada del mapa de navegación. Es la actividad de la unidad y lo que entra a la especificación con C. Una fila por destino, aunque no esté en el menú. Las filas son las de EJ-N4.19.

| Destino | Rótulo del ítem | ¿En el menú? | Grupo | Si no está en el menú, cómo se llega | Miga |
| --- | --- | --- | --- | --- | --- |
| `/` | Inicio | Sí (comparación exacta) | — | también la marca de la barra | Inicio |
| `/zonas` | Zonas | Sí | Red vial | tarjeta de inicio | Inicio / Zonas |
| `/rutas` | Rutas | Sí | Red vial | tarjeta de inicio | Inicio / Rutas |
| `/tramos` | Tramos | Sí | Red vial | tarjeta de inicio | Inicio / Tramos |
| `/tramos/{Codigo}` | — | No | Red vial (marca «Tramos») | el código en la tabla de tramos | Inicio / Tramos / {Codigo} |
| `/bacheos` | Bacheos | Sí | Activos | tarjeta de inicio | Inicio / Bacheos |

| Columna | Pregunta que la completa |
| --- | --- |
| Destino | ¿Qué ruta abre la pantalla, con sus parámetros? |
| Rótulo del ítem | ¿Con qué palabra la busca la persona? ¿Es la misma en el menú, en la miga y en el título? |
| ¿En el menú? | ¿Es una sección o una pantalla dentro de una sección? Si es lo primero, ¿con qué comparación? |
| Grupo | ¿Con qué secciones la junta la persona en su cabeza? |
| Cómo se llega | Si no está en el menú, ¿desde qué pantalla y con qué control se llega? |
| Miga | ¿Qué camino ve la persona hasta ella? |

**Lista de verificación.**
- [ ] Cada destino del panel tiene su fila, también los que no están en el menú.
- [ ] El menú, la barra y la página de inicio leen el mismo mapa.
- [ ] Las secciones usan la comparación por prefijo; «Inicio», la exacta; una prueba lo comprueba en una página de detalle.
- [ ] El grupo del ítem activo llega abierto.
- [ ] El cajón abre con el botón de la barra y cierra con el fondo y al navegar (medido con bUnit y en Chromium, con la navegación mejorada).
- [ ] El punto de corte está comprobado en un navegador o declarado SIN VERIFICAR.

**Fuentes.**
- `MS-NAV` (cita completa en [T-N4.9.1](#t-n4-9-1), «Fuentes»): «NavLink component».
- `README.md` y `SALIDA.md` de EJ-N4.19 (ver [T-N4.9.1](#t-n4-9-1), «Fuentes»).

<a id="t-n4-9-3"></a>
### T-N4.9.3 Patrón de página

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2, E4 · Ejemplos: EJ-N4.19 (AC, ver la [apertura](#u-n4-9): las cuatro zonas en las siete rutas, la hoja mínima y sus cuatro pruebas, con `SALIDA.md`; el foco visible, comprobado en un navegador)

#### 1. Resumen ejecutivo

**Qué se aprende.** A armar cualquier pantalla de trabajo del panel con las mismas cuatro zonas, en el mismo orden, componiendo clases que ya existen en la hoja, y a comprobar con pruebas que ninguna pantalla escribe CSS.

**Qué se necesita.** [T-N4.9.1](#t-n4-9-1) y [T-N4.9.2](#t-n4-9-2): la página va dentro del cascarón.

El cascarón resuelve lo común a todas las pantallas; lo que queda es lo que cambia en cada una. Si cada pantalla decidiera su propia forma, la persona tendría que aprender de nuevo dónde está el título, dónde el botón y dónde los datos. El patrón de página fija cuatro zonas: la miga, la cabecera con el título y las acciones, el rótulo de la sección y el contenido. Y fija una regla del sistema de diseño del panel: una pantalla nueva no escribe CSS, compone clases. Esta sección muestra el patrón en las páginas de EJ-N4.19, la hoja que lo sostiene y las cuatro pruebas que hacen falta para que la regla se cumpla de verdad, porque una sola no alcanza.

#### 2. Definición

Dos términos de apoyo. **Miga de pan** (en inglés, *breadcrumb*) es la línea de enlaces que muestra el camino desde el inicio hasta la pantalla actual. **Hoja de estilos** es un archivo `.css` con las reglas que dan forma a las clases.

**¿Qué piezas tiene toda pantalla de trabajo del panel, y en qué orden, para que la persona sepa dónde mirar en cualquiera?**

**Respuesta: el patrón de página: cuatro zonas dentro de `<main class="wrap">`, en este orden: la miga, la cabecera con el título y las acciones, el rótulo de la sección y el contenido.**

Resuelve que cada pantalla se lea igual. La miga dice el camino (Inicio / Tramos / RN99990020) y marca el último tramo con `aria-current="page"`. La cabecera (`div.head`) lleva el título, en un `<h1>`, una bajada de una línea y las acciones de la pantalla, como «Nuevo tramo». El rótulo de la sección (`div.section-label`) nombra lo que sigue y cuenta cuántos hay. El contenido cambia de forma según la pantalla: una tabla, una ficha o un mensaje. Medido en EJ-N4.19, las siete rutas traen las cuatro zonas en orden, y sólo cambia la cuarta: `section.grid` en el inicio, `div.table-wrap` en las listas, `div.panel` en el detalle de un tramo y `p.msg-state` cuando el tramo no existe (`La_pagina_tiene_cuatro_zonas_en_orden`, `SALIDA.md`, paso 4). Las acciones van en la cabecera, deshabilitadas mientras no existe el alta: el alta de tramos llega con el ABM (alta, baja y modificación) de [U-N4.3](#u-n4-3), y la jerarquía y el estado de los botones, con [T-N4.4.6](#t-n4-4-6). **Qué no es:** el layout, que es común a todas las pantallas y dibuja la barra y el menú: la página sólo compone dentro del hueco que el layout le deja. Tampoco es la barra superior de [T-N4.9.1](#t-n4-9-1), que no cambia.

**¿Qué escribe quien arma una pantalla nueva, y qué no escribe nunca?**

**Respuesta: escribe el marcado con clases que ya están en la hoja; no escribe CSS: ni `<style>`, ni `style=`, ni un color, ni una clase que la hoja no defina, ni una regla que anule el foco visible.**

Resuelve que el panel se vea igual en todas sus pantallas y que el tema oscuro funcione en todas sin tocarlas. Un color escrito en una página no cambia con el tema, y una clase inventada es CSS que alguien va a escribir. Las reglas viven en tres archivos: los tokens, la marca y `panel.css`, con los bloques del cascarón y del patrón, que sólo usa `var(--…)`. El criterio parece fácil de comprobar, pero no lo es, y por eso vale la pena el par malo y bueno. El temario ya lo advierte: el criterio «`grep -c '<style'` = 0» «lo pasa una página con `style="color:#c00"`»<!-- etapa 6: ART §5.1.5, U-N4.9 -->. EJ-N4.19 lo midió con una falla provocada: con `<h2 style="color:#c00">` en la lista de tramos, `grep -c '<style'` sigue dando 0, y lo atajan dos pruebas, la que busca `style=` y la que busca colores literales fuera de los tokens (paso 6). Una tercera prueba busca clases sin definir: en la corrida, 68 clases usadas y 75 definidas, ninguna sin definir (paso 4). La cuarta condición la pone el temario junto al color: el foco visible<!-- etapa 6: ART §5.1.5, U-N4.9, R2 -->. Son cuatro condiciones, y en EJ-N4.19 cada una tiene su prueba (parte 4). **Qué no es:** «una página sin `<style>`», que sólo es una de las cuatro condiciones. Tampoco es la hoja aislada de un componente (`Componente.razor.css`), que Blazor permite y que la plantilla trae para el aviso de reconexión ([U-N4.1](#u-n4-1)): en este panel una pantalla no la crea, y si la crea, la prueba de colores también la lee (parte 4).

El foco visible es parte de la misma hoja: `panel.css` dibuja un contorno con `:focus-visible` en enlaces, botones y `.btn`, y ninguna regla del panel lo anula (lo sostiene `El_foco_visible_esta_en_la_hoja_y_nadie_lo_anula`, que ataja un `outline: none` en la falla provocada 5). En Chromium, al recorrer con Tab, el botón «Secciones» y los enlaces del menú lateral muestran un contorno sólido de 2 px (`SALIDA.md`, «En un navegador», bloques 2 y 8).

```mermaid
flowchart TB
  subgraph main["main class=wrap"]
    A["1 · nav.crumb<br/>Inicio / Tramos"] --> B["2 · div.head<br/>h1 · bajada · acciones"]
    B --> C["3 · div.section-label<br/>h2 · regla · cuenta"]
    C --> D["4 · contenido<br/>tabla · ficha · mensaje · tarjetas"]
  end
```

El artefacto que deja esta sección es una pantalla que compone las cuatro zonas sin CSS propio. Con el cascarón completo, la pantalla siguiente ya puede tener datos y acciones: el flujo del alta, en [U-N4.2](#u-n4-2), y el ABM, en [U-N4.3](#u-n4-3). Antes, la guía sigue con el ingreso, en [U-N3.3](#u-n3-3)<!-- etapa 6 -->, que cambia el usuario de ejemplo de la barra por uno real.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La lista de tramos y el detalle de un tramo tienen la misma forma; la persona de consulta encuentra el código en la misma zona en las dos | C5: si el tramo no existe, la cuarta zona es un mensaje, y las otras tres no cambian |
| E2 | La lista de bacheos sigue el mismo patrón; el alta, cuando llegue, va como acción en la cabecera | C4: no aplica al patrón; la superficie es un dato de la cuarta zona |
| E3, E5 | No aplica: no pasan por el panel web | — |
| E4 | La hoja se sirve desde el panel y las pruebas de la hoja corren sin navegador ni base: la demostración desde cero las repite | Con el SDK de `global.json` |
| E6, E7 | No aplica: no deciden la forma de la pantalla | — |

En C1 la pantalla es la misma con B o con C. Con C, criterio de esta guía: la especificación de cada pantalla nombra sus cuatro zonas y su contenido, y la tarea no se cierra sin las cuatro pruebas de la hoja en verde.

#### 4. Ejemplos concretos

**EJ-N4.19 (AC, ver la [apertura](#u-n4-9)).** De este ejemplo, la sección usa dos páginas, la hoja mínima y las pruebas de la hoja. Las otras páginas (`Home`, `ListaDeZonas`, `ListaDeRutas` y `ListaDeBacheos`) siguen la misma forma que `ListaDeTramos` y están en la carpeta del ejemplo. Ninguna se llama `Tramos.razor`, y el motivo está en el README del ejemplo: una página con ese nombre tapa el espacio de nombres `Tramos` del panel y el proyecto no compila (CS0426). La corrida que lo mostró no está en `SALIDA.md`, así que el mensaje queda SIN VERIFICAR aquí.

La lista de tramos, `src/EJ-N4.19.Tramos.Panel/Components/Pages/ListaDeTramos.razor`:

```razor
@page "/tramos"

<PageTitle>Tramos · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">Tramos</span>
</nav>

<div class="head">
    <div>
        <h1>Tramos <em>de la red</em></h1>
        <p>Cada tramo es una parte de una ruta, entre dos progresivas.</p>
    </div>
    <div class="head__actions">
        @* La acción de la pantalla va en la cabecera. El alta llega con el ABM de tramos. *@
        <button type="button" class="btn btn--primario" disabled>Nuevo tramo</button>
    </div>
</div>

<div class="section-label">
    <h2>Todos los tramos</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
    <span class="section-label__count">@DatosDeEjemplo.Tramos.Count tramos · <span class="badge">datos de ejemplo</span></span>
</div>

<div class="table-wrap">
    <table class="dtable">
        <thead>
            <tr><th scope="col">Código</th><th scope="col">Superficie</th><th scope="col">Desde</th><th scope="col">Hasta</th></tr>
        </thead>
        <tbody>
            @foreach (var tramo in DatosDeEjemplo.Tramos)
            {
                <tr>
                    <td><a href="tramos/@tramo.Codigo">@tramo.Codigo</a></td>
                    <td>@tramo.Superficie</td>
                    <td>@Formato.Km(tramo.ProgresivaOrigenKm)</td>
                    <td>@Formato.Km(tramo.ProgresivaDestinoKm)</td>
                </tr>
            }
        </tbody>
    </table>
</div>
```

El detalle de un tramo, `src/EJ-N4.19.Tramos.Panel/Components/Pages/TramoDetalle.razor`. Busca el código con la regla del diccionario (sin espacios y en mayúsculas), en los datos de ejemplo:

```razor
@page "/tramos/{Codigo}"

<PageTitle>Tramo @Codigo · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <a href="tramos">Tramos</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">@Codigo</span>
</nav>

<div class="head">
    <div>
        <h1>Tramo <em>@Codigo</em></h1>
        <p>Los datos del tramo, como los publica la API.</p>
    </div>
</div>

<div class="section-label">
    <h2>Datos</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
    <span class="section-label__count"><span class="badge">datos de ejemplo</span></span>
</div>

@if (tramo is null)
{
    <p class="msg-state">No hay un tramo «@Codigo» en los datos de ejemplo.</p>
}
else
{
    <div class="panel">
        <div class="panel__body">
            <div class="field"><div class="field__label">Código</div><div class="field__value">@tramo.Codigo</div></div>
            <div class="field"><div class="field__label">Superficie</div><div class="field__value">@tramo.Superficie</div></div>
            <div class="field"><div class="field__label">Desde</div><div class="field__value">@Formato.Km(tramo.ProgresivaOrigenKm)</div></div>
            <div class="field"><div class="field__label">Hasta</div><div class="field__value">@Formato.Km(tramo.ProgresivaDestinoKm)</div></div>
        </div>
    </div>
}

@code {
    [Parameter]
    public string Codigo { get; set; } = "";

    private TramoResponse? tramo;

    protected override void OnParametersSet() => tramo = DatosDeEjemplo.TramoPorCodigo(Codigo);
}
```

La hoja mínima, `src/EJ-N4.19.Tramos.Panel/wwwroot/css/panel.css` (entera, en el repositorio de guías; aquí, sus reglas de escritura). Es la hoja del sistema de diseño que componen todas las pantallas, y la cita también [U-N4.4](#u-n4-4). Se escribe una vez, y quien arma una pantalla no la toca.

```css
/* La hoja mínima del panel: los bloques del cascarón y del patrón de página.
   Reglas: sólo var(--…) para el color (ningún literal); nombres BEM (bloque__elemento--modificador);
   los estados con is-* (is-open, is-active). Una pantalla nueva no agrega CSS: compone estas clases. */
/* … (el resto, en el archivo) */
```

Las pruebas de la hoja leen los archivos del panel con un ayudante, `tests/EJ-N4.19.Tramos.Panel.Tests/Fuentes.cs`, que busca la carpeta `src/*.Tramos.Panel` subiendo desde la de la prueba y saltea `bin` y `obj`:

```csharp
// …
/// <summary>Dónde está el código del panel, para las pruebas que leen sus archivos.</summary>
internal static class Fuentes
{
    public static DirectoryInfo Panel()
// … (el resto, en el archivo)
```

Las cuatro pruebas de la hoja, `tests/EJ-N4.19.Tramos.Panel.Tests/HojaTests.cs`.

```csharp
using System.Drawing;
using System.Text.RegularExpressions;

namespace Tramos.Panel.Tests;

/// <summary>
/// «Una pantalla nueva no escribe CSS», medido sobre los archivos del panel. Son cuatro pruebas porque
/// cada una sola deja pasar algo: sin etiqueta style puede haber un atributo style con un color;
/// sin color literal puede haber una clase inventada que no está en la hoja; y con todo eso en orden,
/// una regla puede borrar el contorno del foco.
/// </summary>
public partial class HojaTests
{
    [GeneratedRegex(@"<style|\sstyle=", RegexOptions.IgnoreCase)]
    private static partial Regex Estilo();

    [GeneratedRegex(@"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?)\(")]
    private static partial Regex ColorLiteral();

    // El valor de una declaración de CSS («propiedad: valor»), donde puede haber un color con nombre.
    [GeneratedRegex(@"(?<![\w-])[a-z-]+\s*:\s*([^;{}]+)")]
    private static partial Regex Declaracion();

    // En un componente, un color con nombre va en un atributo de SVG: fill, stroke o color.
    [GeneratedRegex(@"\b(?:fill|stroke|color)=""([a-zA-Z]+)""")]
    private static partial Regex AtributoDeColor();

    [GeneratedRegex(@"/\*.*?\*/")]
    private static partial Regex Comentario();

    [GeneratedRegex(@"[a-zA-Z]+")]
    private static partial Regex Palabra();

    [GeneratedRegex(@"\boutline(?:-style|-width)?\s*:\s*(?:none|0)\b")]
    private static partial Regex ContornoAnulado();

    [GeneratedRegex(@"\b(?:class|ActiveClass)=""([^""@]*)""")]
    private static partial Regex ClaseFija();

    [GeneratedRegex(@"\bclass=""@\((.*?)\)""")]
    private static partial Regex ClaseCalculada();

    [GeneratedRegex(@"""([a-z][a-z0-9_ -]*)""")]
    private static partial Regex Literal();

    [GeneratedRegex(@"\.(-?[_a-zA-Z][\w-]*)")]
    private static partial Regex ClaseDefinida();

    private static IEnumerable<string> Hallazgos(IEnumerable<(string Ruta, string[] Lineas)> archivos, Regex regla) =>
        archivos.SelectMany(a => a.Lineas
            .Select((linea, i) => (linea, i))
            .Where(x => regla.IsMatch(x.linea))
            .Select(x => $"{a.Ruta}:{x.i + 1}: {x.linea.Trim()}"));

    [Test]
    public void Ningun_componente_escribe_estilos()
    {
        var hallazgos = Hallazgos(Fuentes.Archivos("*.razor"), Estilo()).ToArray();
        foreach (var h in hallazgos) TestContext.Out.WriteLine(h);

        Assert.That(hallazgos, Is.Empty, "ni <style> ni style= en un componente");
    }

    // Las hojas que no son de la pantalla: los dos archivos de tokens, donde viven los colores. La hoja aislada del
    // aviso de reconexión (AvisoDeReconexion.razor.css) no está en la lista: usa var(--…), como panel.css.
    private static readonly string[] HojasConColores = ["tokens.css", "marca.css"];

    private static IEnumerable<(string Ruta, string[] Lineas)> HojasDelPanel() =>
        Fuentes.Archivos("*.css").Where(a => !HojasConColores.Contains(Path.GetFileName(a.Ruta)));

    // Un color con nombre de CSS (white, red, teal…): los mismos nombres que conoce System.Drawing.Color.
    // Quedan afuera transparent y los colores del sistema operativo (Window, Menu…).
    private static bool EsColorConNombre(string palabra)
    {
        var color = Color.FromName(palabra);
        return color.IsKnownColor && !color.IsSystemColor && color != Color.Transparent;
    }

    private static IEnumerable<string> ColoresConNombre(string ruta, string[] lineas, Regex donde) =>
        lineas.SelectMany((linea, i) => donde.Matches(Comentario().Replace(linea, ""))
            .SelectMany(m => Palabra().Matches(m.Groups[1].Value).Select(p => p.Value))
            .Where(EsColorConNombre)
            .Select(color => $"{ruta}:{i + 1}: {color}"));

    [Test]
    public void Ningun_color_literal_fuera_de_los_tokens()
    {
        // Los colores sólo están en css/tokens.css y css/marca.css. Las demás hojas (panel.css y las aisladas
        // *.razor.css) y los componentes usan var(--…): ni hexadecimal, ni rgb/hsl, ni un color con nombre.
        var hojas = HojasDelPanel().ToArray();
        var componentes = Fuentes.Archivos("*.razor").ToArray();
        TestContext.Out.WriteLine($"hojas revisadas: {string.Join(", ", hojas.Select(h => h.Ruta))}");

        var hallazgos = Hallazgos(hojas.Concat(componentes), ColorLiteral())
            .Concat(hojas.SelectMany(h => ColoresConNombre(h.Ruta, h.Lineas, Declaracion())))
            .Concat(componentes.SelectMany(c => ColoresConNombre(c.Ruta, c.Lineas, AtributoDeColor())))
            .ToArray();
        foreach (var h in hallazgos) TestContext.Out.WriteLine(h);

        Assert.That(hallazgos, Is.Empty, "un color literal no cambia con el tema");
    }

    [Test]
    public void El_foco_visible_esta_en_la_hoja_y_nadie_lo_anula()
    {
        // panel.css dibuja el contorno del foco en enlaces y botones; ninguna hoja del panel lo borra.
        var hojas = HojasDelPanel().ToArray();
        var reglasDelFoco = hojas.SelectMany(h => h.Lineas).Where(l => l.Contains(":focus-visible")).ToArray();
        var anulados = Hallazgos(hojas, ContornoAnulado()).ToArray();
        foreach (var r in reglasDelFoco) TestContext.Out.WriteLine($"foco: {r.Trim()}");
        foreach (var a in anulados) TestContext.Out.WriteLine($"anulado: {a}");

        Assert.Multiple(() =>
        {
            Assert.That(reglasDelFoco, Has.Some.Contains("a:focus-visible"), "los enlaces muestran el foco");
            Assert.That(reglasDelFoco, Has.Some.Contains("button:focus-visible"), "los botones muestran el foco");
            Assert.That(anulados, Is.Empty, "outline: none o 0 deja a quien usa el teclado sin saber dónde está");
        });
    }

    [Test]
    public void Cada_clase_de_un_componente_esta_en_la_hoja()
    {
        var definidas = Fuentes.Archivos("*.css")
            .SelectMany(a => a.Lineas)
            .SelectMany(l => ClaseDefinida().Matches(l).Select(m => m.Groups[1].Value))
            .ToHashSet();

        var usadas = Fuentes.Archivos("*.razor")
            .SelectMany(a => a.Lineas.SelectMany(l =>
                ClaseFija().Matches(l).Select(m => m.Groups[1].Value)
                    .Concat(ClaseCalculada().Matches(l).SelectMany(m =>
                        Literal().Matches(m.Groups[1].Value).Select(x => x.Groups[1].Value)))
                    .SelectMany(v => v.Split(' ', StringSplitOptions.RemoveEmptyEntries))
                    .Select(clase => (a.Ruta, clase))))
            .ToArray();

        var faltan = usadas.Where(u => !definidas.Contains(u.clase))
            .Select(u => $"{u.Ruta}: .{u.clase}")
            .Distinct()
            .ToArray();
        TestContext.Out.WriteLine($"{usadas.Select(u => u.clase).Distinct().Count()} clases usadas; {definidas.Count} definidas en las hojas");
        foreach (var f in faltan) TestContext.Out.WriteLine($"falta: {f}");

        Assert.That(faltan, Is.Empty, "una clase que no está en la hoja es CSS que alguien va a escribir");
    }
}
```

La primera versión de estas pruebas tenía dos huecos. La de colores miraba sólo los `.razor` y `panel.css`, y buscaba colores en hexadecimal y con `rgb`/`hsl`, no los que tienen nombre, como `white` o `red`: una hoja aislada nueva con un color pasaba. Y ninguna prueba miraba el foco visible. Las de arriba los cierran. La prueba de colores lee todas las hojas del panel salvo los tokens y la marca, también la del aviso de reconexión, y reconoce los colores con nombre con la lista de `System.Drawing.Color`. La cuarta prueba pide `:focus-visible` en enlaces y botones, y ningún `outline: none` ni `outline: 0`. Dos fallas provocadas lo muestran (`SALIDA.md`, pasos 9 y 10): una hoja aislada nueva, `ListaDeTramos.razor.css`, con `h2 { color: teal; }`, y una regla que borra el contorno del foco:

```text
$ grep -rn -E '#[0-9a-fA-F]{3,8}|rgb|hsl' src/EJ-N4.19.Tramos.Panel/Components/Pages/ListaDeTramos.razor.css
[código de salida: 1]
  Failed Ningun_color_literal_fuera_de_los_tokens [75 ms]
  Error Message:
     un color literal no cambia con el tema
Assert.That(hallazgos, Is.Empty)
  Expected: <empty>
  But was:  < "Components/Pages/ListaDeTramos.razor.css:1: teal" >
```

```text
  Expected: <empty>
  But was:  < "wwwroot/css/panel.css:244: .sidebar__link:focus-visible { outline: none; }" >
```

Las cuatro zonas de cada ruta (`SALIDA.md`, paso 4):

```text
/ -> nav.crumb | div.head | div.section-label | section.grid
/zonas -> nav.crumb | div.head | div.section-label | div.table-wrap
/rutas -> nav.crumb | div.head | div.section-label | div.table-wrap
/tramos -> nav.crumb | div.head | div.section-label | div.table-wrap
/tramos/RN99990020 -> nav.crumb | div.head | div.section-label | div.panel
/tramos/12 -> nav.crumb | div.head | div.section-label | p.msg-state
/bacheos -> nav.crumb | div.head | div.section-label | div.table-wrap
68 clases usadas; 75 definidas en las hojas
```

**Falla provocada: un color en un atributo `style`.** Se cambió `<h2>Todos los tramos</h2>` por `<h2 style="color:#c00">Todos los tramos</h2>` y se corrieron el `grep` y las pruebas de la hoja (`SALIDA.md`, paso 6). El `grep` no lo ve; dos pruebas sí:

```text
$ grep -c '<style' src/EJ-N4.19.Tramos.Panel/Components/Pages/ListaDeTramos.razor
0
[código de salida: 1]
  Passed Cada_clase_de_un_componente_esta_en_la_hoja [27 ms]
  Passed El_foco_visible_esta_en_la_hoja_y_nadie_lo_anula [6 ms]
  Failed Ningun_color_literal_fuera_de_los_tokens [76 ms]
  Error Message:
     un color literal no cambia con el tema
Assert.That(hallazgos, Is.Empty)
  Expected: <empty>
  But was:  < "Components/Pages/ListaDeTramos.razor:22: <h2 style="color:#c00">Todos los tramos</h2>" >
  Failed Ningun_componente_escribe_estilos [2 ms]
  Error Message:
     ni <style> ni style= en un componente
Assert.That(hallazgos, Is.Empty)
  Expected: <empty>
  But was:  < "Components/Pages/ListaDeTramos.razor:22: <h2 style="color:#c00">Todos los tramos</h2>" >
Test Run Failed.
Total tests: 4
     Passed: 2
     Failed: 2
```

El código de salida 1 del `grep` no es un error: `grep -c` devuelve 1 cuando cuenta cero coincidencias.

**Cómo se corre** (desde la carpeta del ejemplo; las órdenes y la forma de abrir el contenedor están en `SALIDA.md`):

```bash
dotnet test EJ-N4.19-Cascaron-Panel.slnx --filter "Category!=Base"
dotnet run --project src/EJ-N4.19.Tramos.Panel --urls http://127.0.0.1:5081
# en otra terminal:
curl -s http://127.0.0.1:5081/tramos/12 | grep sidebar__link
```

#### 5. Preguntas guía

- Armá la pantalla «Señales» (ILUSTRATIVO) con las cuatro zonas: ¿qué clases usás en cada una, y cuántas reglas de CSS nuevas escribiste? Si la respuesta no es cero, ¿qué faltaba en la hoja, y a quién se lo pedís?
  *Pista:* [T-N4.9.3, parte 2](#t-n4-9-3), las dos preguntas; `ListaDeTramos.razor` (parte 4) es el modelo, y `HojaTests.cs` lo mide con las órdenes de «Cómo se corre».
- Te dan una página que pasa `grep -c '<style'` = 0. ¿Qué dos cosas más mirás antes de aceptarla, y con qué prueba?
  *Pista:* [T-N4.9.3, parte 2](#t-n4-9-3), la segunda pregunta, y la falla provocada del atributo `style` en la parte 4.
- ¿Qué va en la cabecera y qué en el rótulo de la sección? ¿Dónde va el botón «Nuevo tramo», y por qué está deshabilitado en EJ-N4.19?
  *Pista:* [T-N4.9.3, parte 2](#t-n4-9-3), la primera pregunta.
- En el detalle de un tramo que no existe, ¿qué cambia del patrón, y qué no?
  *Pista:* `TramoDetalle.razor` y las cuatro zonas de cada ruta, en [T-N4.9.3, parte 4](#t-n4-9-3); la fila E1 de la parte 3.
- ¿Cuándo no aplica? En la pantalla de ingreso, que no lleva el cascarón (las de error de EJ-N4.19 sí lo llevan: `NotFound.razor` usa el layout y las cuatro zonas, y `Error.razor` también arma las cuatro); en un diálogo, que vive encima de la página ([T-N4.4.2](#t-n4-4-2)); y en un componente compartido, que no es una pantalla y no lleva miga.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `<h2 style="color:#c00">` «porque es un solo título» | `<h2>` dentro de `div.section-label`, con el color que da la hoja |
| La regla «sin `<style>`», comprobada con un `grep` | Cuatro condiciones, cada una con su prueba: ningún `<style>` ni `style=`, ningún color literal fuera de los tokens (también en las hojas aisladas y con nombre), ninguna clase sin definir y el foco visible sin anular (en EJ-N4.19, las cuatro, cada una con su falla provocada) |
| Cada pantalla con su orden: el título abajo de la tabla, las acciones al pie | Las cuatro zonas en orden en todas, comprobadas en cada ruta |
| Una clase nueva en la página que nadie define (`class="titulo-rojo"`) | Una clase de la hoja; si falta, se agrega a la hoja, con su token |

**Antipatrones.** Un `<style>` en la página «para un caso puntual»; colores escritos en `panel.css` en lugar de tokens; una miga que no coincide con el menú; acciones repartidas entre la cabecera y la tabla; una pantalla que anula el foco con `outline: none`; dar la regla por cumplida porque una sola prueba pasa.

**Puntos clave.**
- Toda pantalla de trabajo tiene cuatro zonas, en orden: miga, cabecera, rótulo de la sección y contenido.
- La página compone clases; el layout pone el resto.
- «Sin CSS en la pantalla» son cuatro condiciones, y cada una necesita su prueba: una sola deja pasar algo. En EJ-N4.19, las cuatro tienen prueba.
- La hoja se escribe una vez, con tokens; el foco visible es parte de ella.

#### 7. Anexo

Plantilla comentada de una pantalla del panel. Cada comentario es la pregunta que completa la zona.

```razor
@page "/<ruta>"

<PageTitle><Sección> · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    @* 1 · ¿Qué camino hay desde el inicio? ¿Coincide con el mapa de navegación? *@
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page"><Sección></span>
</nav>

<div class="head">
    <div>
        <h1><Título> <em><resalte></em></h1>     @* 2 · ¿Cómo se llama la pantalla, con la palabra del menú? *@
        <p><Bajada de una línea></p>            @* ¿Qué hace la persona aquí? *@
    </div>
    <div class="head__actions">
        @* ¿Qué acción principal tiene la pantalla? ¿Está disponible ya, o llega con otro tema? *@
    </div>
</div>

<div class="section-label">
    <h2><Qué se lista></h2>                      @* 3 · ¿Qué nombra lo que sigue? *@
    <span class="section-label__rule" aria-hidden="true"></span>
    <span class="section-label__count"><cuántos></span>
</div>

@* 4 · ¿Tabla, ficha, tarjetas o mensaje? ¿Qué se ve si no hay datos? *@
```

| Zona | Clase | Pregunta que la completa |
| --- | --- | --- |
| Miga | `nav.crumb` | ¿Cuál es el camino, y qué lleva `aria-current="page"`? |
| Cabecera | `div.head` | ¿Qué título, qué bajada y qué acciones? |
| Rótulo de sección | `div.section-label` | ¿Qué nombra el contenido, y cuántos hay? |
| Contenido | `div.table-wrap`, `div.panel`, `section.grid` o `p.msg-state` | ¿Qué forma tiene el dato, y qué se muestra si falta? |

**Lista de verificación.**
- [ ] La pantalla tiene las cuatro zonas, en orden, dentro de `<main class="wrap">`.
- [ ] El título usa la palabra del menú y de la miga.
- [ ] Ningún `<style>`, ningún `style=`, ningún color literal (tampoco en un `*.razor.css` ni con nombre), ninguna clase sin definir y ningún `outline: none`: cada condición con su prueba en verde.
- [ ] Las acciones están en la cabecera; las que todavía no existen, deshabilitadas y explicadas.
- [ ] Si el dato no existe, la cuarta zona lo dice y las otras tres no cambian.
- [ ] El foco visible está comprobado en un navegador o declarado SIN VERIFICAR.

**Fuentes.**
- `README.md` y `SALIDA.md` de EJ-N4.19 (ver [T-N4.9.1](#t-n4-9-1), «Fuentes»).
- `Directory.Packages.props` del repositorio de guías, con las versiones de bUnit, Mvc.Testing, NUnit y Test.Sdk y sus fuentes.
