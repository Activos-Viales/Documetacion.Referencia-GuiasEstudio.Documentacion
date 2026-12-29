<a id="u-n4-3"></a>
## U-N4.3 Formularios, validación y ABM

Marca PPS: esencial<!-- etapa 6: ART:L845 -->. El compromiso de la PPS pide la «alta, modificación y consulta de un tramo con superficie» y el «Bacheo con valores de catálogo, modificación; rechazo de datos inválidos según el diccionario»<!-- etapa 6: PA:L205-L206 -->. [T-N4.3.4](#t-n4-3-4), el orden y el paginado, va «sin fuente en el Plan»: el compromiso pide la consulta, no su orden ni su paginado<!-- etapa 6: ART:L867 -->.

**Qué es.** La persona de carga necesita dar de alta un tramo, encontrarlo entre muchos, corregirlo y, si se cargó por error, darlo de baja; y registrar un bacheo sobre un tramo que ya existe. A ese conjunto de pantallas se lo llama **ABM**: alta, baja y modificación. Esta unidad enseña a construirlo de modo que **la pantalla no decida ninguna regla**: el formulario manda lo escrito a la API, la API llega al caso de uso y al dominio, y el rechazo vuelve y queda escrito debajo del campo que lo causó. También enseña a mostrar muchos tramos a la vez, a dejar el orden y la página en la dirección, y a avisar que algo se guardó sólo cuando el servidor lo confirmó.

Dos límites, para no buscar lo que no está. **La modificación del bacheo** (HC-6: corregir el área y marcarlo reparado) no tiene pantalla en esta unidad: la API de los ejemplos de esta guía no la publica todavía (el contrato de [T-N3.2.3](#t-n3-2-3)<!-- etapa 6 --> no cubre HC-6), y cuando la publique, su formulario es el de la modificación del tramo ([T-N4.3.1](#t-n4-3-1)) con los campos del bacheo. **La baja física del tramo** es del ejemplo: el temario pide una «baja con guarda que nombra el tramo»<!-- etapa 6: ART:L896 -->, pero la matriz del caso (`Caso-De-Estudio.md` §6) no tiene una fila de baja ni dice quién puede hacerla.<!-- para la presidencia (revisión U-N4.3, hallazgos 3 y 4): HC-6 no tiene lugar en ningún U-N4.x; la baja física pide una fila en la matriz, versión 0.3 del caso -->

**Para quién.** El practicante (perfiles A, B y C) que arma el panel del caso, en el alta y la modificación del tramo (E1) y en el alta del bacheo con valores del catálogo (E2), cuando un dato llega fuera del diccionario o la superficie no es una del catálogo (C4). El panel es web, Blazor Interactive Server (C2). E1 a E7 son los escenarios y C1 a C5 los contextos del [marco de referencia](#mr-escenarios)<!-- etapa 6 -->: además de los de arriba, E3 es la edición de la geometría desde QGIS; E4, la demostración en otra computadora; E5, el relevamiento sin señal; E6, la revisión en oficina, y E7, el paso del problema a las tareas del equipo. C1 es el método, tradicional o SDD, y C3, el alcance ([contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** El ABM de tramos y el alta de un bacheo en el panel, que llaman a la API por HTTP y muestran el rechazo del centro debajo del campo, con la lista paginada en la dirección y el acuse sólo con el sí del servidor. Se comprueba con los puntos 2 y 3 de la definición de terminado del Plan de Trabajo de la PPS, «regla en la capa de aplicación con pruebas unitarias» y «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239; la fila de la unidad pide «DoD 2 y 3», ART:L845 -->: en EJ-N4.20 y EJ-N4.11, las reglas se prueban en el dominio y en el caso de uso sin base, la API se prueba contra PostgreSQL con PostGIS, y el panel se prueba aparte, primero con una API falsa y después contra la API de verdad. Y el lector explica, sin mirar la salida, por qué falla cada una de las cinco fallas provocadas de los dos ejemplos.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): una página con ruta, un componente con parámetros y eventos, y el circuito.
- [U-N4.2](#u-n4-2) (guía 1, «Flujo e inventario de estados»): el flujo del alta, sus estados y el texto de cada error. Esta unidad construye las pantallas que ese flujo especifica.
- [U-N4.9](#u-n4-9) (guía 1, el cascarón del panel): los dos ejemplos de este capítulo son copias del cascarón con el ABM sumado; las clases de la hoja (`btn`, `dtable`, `msg-state`…) vienen de ahí.
- [U-N1.5](#u-n1-5)<!-- etapa 6 --> (guía 1, «Application»): el caso de uso, su command y su handler, y la prueba sin base.
- [U-N2.1](#u-n2-1)<!-- etapa 6 --> (guía 1, «Modelo relacional»): el repositorio, la confirmación con la unidad de trabajo y la consulta de sólo lectura.
- [U-N3.1](#u-n3-1)<!-- etapa 6 --> (guía 1, la API): el controlador, el contrato (`…Request`, `…Response`) y qué quieren decir 201, 204, 400, 404 y 422, con el cuerpo de error estándar, en [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->.
- El asistente de pasos (`Wizard`) y el diálogo de confirmación (`Dialog`): EJ-N4.20 los usa hechos, desde la biblioteca de componentes; se aprenden en el capítulo siguiente, [U-N4.4](#u-n4-4) ([T-N4.4.1](#t-n4-4-1) y [T-N4.4.2](#t-n4-4-2)). Aquí basta saber que `Wizard` muestra un paso por vez y que `Dialog` pregunta antes de actuar.
- Las historias HC-2 a HC-5, el diccionario v1 y el catálogo v1: se dan hechos en `Caso-De-Estudio.md`; las historias se aprenden en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Leer una prueba con bUnit: se da hecho en las pruebas de los ejemplos; se aprende en la guía 2, [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->.
- Correr un contenedor: [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno).

**Ejemplo base: EJ-N4.20 (AC), el ABM de tramos.** Lo usan las cinco secciones; cada una muestra los archivos que le tocan.
- **Qué demuestra.** La lista, el alta, la modificación y la baja de tramos en el panel, sobre la API por loopback (la dirección `127.0.0.1`, que apunta al mismo equipo): el orden, el filtro, la página y su tamaño viven en la dirección y la base corta la página; los dos vacíos («todavía no hay tramos» y «ningún tramo coincide con el filtro») son estados distintos; el alta va en dos pasos con el `Wizard`; el rechazo del servidor queda en el modal, debajo de su campo, con lo escrito intacto; el acuse sale del resultado y la lista se vuelve a leer; la baja pasa por la guarda del `Dialog`, que nombra el tramo. Tres fallas provocadas: el acuse puesto antes de llamar a la API, cambiar el orden sin volver a la página 1 y el filtro escrito en LINQ sobre el código.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, y PostgreSQL con PostGIS en la imagen `postgis/postgis:18-3.7`, con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías. Es la solución completa en este paso: una copia del último eslabón de la cadena de código de la guía 1 (EJ-N3.16, [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->) con el panel de EJ-N4.19 ([U-N4.9](#u-n4-9)) y la biblioteca de EJ-N4.13 ([T-N4.4.5](#t-n4-4-5)), con el prefijo `EJ-N4.20.` en cada proyecto. El panel referencia sólo `Contracts` y la biblioteca: no ve Application ni Domain. Las pruebas usan NUnit 4.3.2 y bUnit 2.15.2, las versiones de `Directory.Packages.props`.
- **Resultado esperado.** El de la corrida del 2026-12-10 (`SALIDA.md`, tercera corrida): build con 0 errores y 2 avisos `NU1903` de `Microsoft.Extensions.Validation` 10.0.13, que llega a los proyectos de pruebas por bUnit: una vulnerabilidad publicada del paquete fijado, no del ejemplo, y esta guía no cambia la versión fijada (en la corrida del 2026-12-09, 0 avisos); 191 pruebas en verde sin la API en marcha (50 del dominio, 15 de Application, 39 de Infrastructure, 33 de la API y 54 del panel); las 5 del panel contra la API de verdad, en verde en la tanda, dos veces, cada una sobre la base vaciada y sembrada otra vez (paso 8, más abajo; `SALIDA.md`, cuarta corrida); cada falla provocada deja en rojo las pruebas que la miran (partes 4 de [T-N4.3.2](#t-n4-3-2), [T-N4.3.4](#t-n4-3-4) y [T-N4.3.5](#t-n4-3-5)).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/` del repositorio de guías, con `README.md`, `sembrar.sql` y `SALIDA.md` (corrida del 2026-12-09, PostgreSQL 18.7 y PostGIS 3.7.0); revisión `aa7a889`.
- **Lo que no se comprobó** (SIN VERIFICAR): la pantalla en un navegador (el foco al abrir el modal, el anuncio del acuse por un lector de pantalla, F5 apretado por una persona); las pruebas miran el HTML que manda el servidor (`curl`) y el que dibuja bUnit.
- **La imagen de PostGIS, por su digest:** `postgis/postgis:18-3.7` es `postgis/postgis@sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (creada el 2026-12-07), leído con `docker image inspect` el 2026-12-09 sobre la imagen local con esa etiqueta, la que usó la segunda corrida de EJ-N4.11 y EJ-N4.20 (sus `SALIDA.md`, pasos 14 y 15).
- **Los datos.** Los del conjunto de ejemplo del caso (las rutas `RN9999` y `RN9998`, los tramos `RN99990020` y `RN99990030`, el bacheo del km 3,25), más 21 tramos de `RN9998` (`RN99980010` a `RN99980210`, de 5 en 5 km) para tener tres páginas: ILUSTRATIVO.
- **Cómo se corre** (`SALIDA.md` de EJ-N4.20, «Qué se corrió»). Desde la raíz del repositorio de guías se abren dos contenedores, la base y el SDK; las órdenes del capítulo se escriben dentro del SDK, desde la carpeta del ejemplo. Para EJ-N4.11, la carpeta de `-w` es `/repo/Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo` (su `SALIDA.md`).

Las opciones de `docker run` (`--rm`, `-e`, `--tmpfs`, `--network`, `-v`) se explican en [U-N6.2](#u-n6-2), la unidad dueña; aquí van sólo las órdenes de este ejemplo.

```bash
docker run -d --name ej-pg -e POSTGRES_PASSWORD=guias -v ej-pg:/var/lib/postgresql postgis/postgis:18-3.7
docker run --rm -it --network container:ej-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# la semilla, desde otra terminal, en la raíz del ejemplo:
docker exec -i ej-pg psql -U postgres -d tramos < sembrar.sql
```

Dentro del SDK, la compilación y las 191 pruebas sin la API en marcha (pasos 1 y 14):

```bash
dotnet build EJ-N4.20-ABM-Tramos.slnx
dotnet test EJ-N4.20-ABM-Tramos.slnx --filter Category\!=Api
```

Las 5 pruebas de la categoría `Api` (paso 8) piden la base migrada y sembrada, y la API en marcha; las páginas del paso 10, el panel. Dentro del SDK (`SALIDA.md`, pasos 16 y 17):

```bash
dotnet ef database update --project src/EJ-N4.20.Tramos.Infrastructure --startup-project src/EJ-N4.20.Tramos.WebAPI
# la semilla (arriba), y después:
dotnet run --project src/EJ-N4.20.Tramos.WebAPI --urls http://127.0.0.1:5080 &
Api__BaseUrl=http://127.0.0.1:5080/ dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --no-build --filter Category=Api --logger "console;verbosity=detailed"
dotnet run --project src/EJ-N4.20.Tramos.Panel --urls http://127.0.0.1:5081 &
curl -s -o /tmp/p.html -w '%{http_code} /tramos?page=3&size=10&orden=codigo\n' 'http://127.0.0.1:5081/tramos?page=3&size=10&orden=codigo'
```

Las otras cuatro direcciones del paso 10 se piden igual: `/tramos?page=1&size=10&orden=-codigo&q=rn9999`, `/tramos?q=zz`, `/tramos?page=abc&size=7&orden=nombre` y `/tramos/8f1c2a3e-0000-4000-8000-000000000020`. Las pruebas escriben en la base: para repetirlas, la base se vacía y se siembra otra vez. En la corrida del 2026-12-10, con la base vaciada y sembrada antes de cada tanda, pasaron las 5, dos veces (`SALIDA.md`, paso 21). En la corrida anterior pasaban 3: `El_alta_valida_da_acuse_con_el_codigo_guardado_y_el_total_sube` no encontraba `#alta-codigo` en la tanda y sola pasaba. La espera de `Lista()` termina adentro del dibujo de la lista, mientras el renderer todavía cierra esa vuelta; el clic en «Nuevo tramo» quedaba en cola, y `Click()` de bUnit no espera a que se atienda. Ahora `Lista()` espera a que el renderer quede libre (`cut.InvokeAsync(() => { })`), y las afirmaciones son las mismas (`SALIDA.md`, cuarta corrida).

El segundo ejemplo del capítulo, **EJ-N4.11 (AC), el alta de un bacheo**, se presenta en [T-N4.3.1](#t-n4-3-1) y lo usan también [T-N4.3.3](#t-n4-3-3) y [T-N4.3.5](#t-n4-3-5). **EJ-N4.12 (AC)**, la vista de consulta de sólo lectura del tramo con el estado «sin permiso», es de este capítulo en el temario, pero pide el ingreso: se construye con [U-N4.5](#u-n4-5) y se presenta allí.

**Temas.** [T-N4.3.1 Formularios y validaciones](#t-n4-3-1) · [T-N4.3.2 Grilla y filtro](#t-n4-3-2) · [T-N4.3.3 Dónde vive la regla](#t-n4-3-3) · [T-N4.3.4 Orden y paginado con el estado en la URL](#t-n4-3-4) · [T-N4.3.5 El acuse: el resultado, no la intención](#t-n4-3-5)

<a id="t-n4-3-1"></a>
### T-N4.3.1 Formularios y validaciones

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C5 · Ejemplos: EJ-N4.5 (E\*: `Localidades.razor` de Lab-E2E.WebBlazor, medido y corrido el 2026-12-09 en `1f02f40`); EJ-N4.11 (AC); EJ-N4.20 (AC, ver la [apertura](#u-n4-3); aquí, el modal de la modificación)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el formulario del alta de un bacheo con `EditForm` de Blazor, que sólo anticipa que no falte nada, manda lo escrito a la API y pone cada rechazo del servidor debajo del campo que nombra, sin borrar lo escrito.

**Qué se necesita.** Una página Interactive Server ([U-N4.1](#u-n4-1)), el flujo y los textos del alta ([U-N4.2](#u-n4-2)) y el contrato de la API con su 400 y su 422 ([T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->).

Un formulario es la parte de la pantalla donde la persona escribe datos y los manda. Lo tentador es poner en él todas las reglas del diccionario: que la progresiva caiga dentro del tramo, que el área sea mayor que cero. Pero el formulario no puede saber si la progresiva cae dentro del tramo sin preguntarle al servidor, y si repite la regla del área, hay dos copias que alguien va a olvidar cambiar juntas. Esta sección muestra un formulario que decide una sola cosa, que no falte ningún dato, y que deja todo lo demás al centro. El rechazo que vuelve de la API no se muestra como un error general: va al campo, porque la persona tiene que saber qué corregir. Dónde vive cada regla lo trata [T-N4.3.3](#t-n4-3-3).

#### 2. Definición

Un término de apoyo. **ABM** son las siglas de alta, baja y modificación: el conjunto de pantallas con que se mantiene un tipo de dato (en inglés se dice CRUD, por *create, read, update, delete*, que suma la consulta).

**¿Cómo se carga y se corrige un dato sin que la pantalla decida la regla?**

**Respuesta: con un formulario que valida sólo la forma de lo que se manda (que no falte nada) y muestra, al lado de cada campo, el rechazo que devuelve el centro.**

Resuelve que la persona cargue y corrija sin que la regla quede escrita en la pantalla. **Qué no es:** la regla de negocio. La guía de UX de Lab-Documentos lo pone como antipatrón: «"El selector no permite más de cuatro horas" escrito solo en el documento de UX. El día que aparezca una API, la regla no existirá del lado del servidor» (guía de UX de Lab-Documentos, en adelante `DOC-UX`<!-- etapa 6: DOC-UX:L415 -->, en `19fa5b9`). En el caso, la API ya existe, y quien la llama sin pasar por el panel no ve ningún formulario: la regla tiene que estar del otro lado ([T-N4.3.3](#t-n4-3-3)).

**¿Qué pieza de Blazor junta lo que la persona va escribiendo, sabe qué campo cambió y qué mensajes tiene cada uno?**

**Respuesta: el componente `EditForm` con su `EditContext`, el objeto que guarda el modelo, el estado de cada campo y sus mensajes de validación.**

Resuelve no llevar a mano, campo por campo, qué se tocó y qué está mal. `EditForm` dibuja un `<form>`; cada campo es un componente de entrada (`InputText`, `InputNumber`) atado a una propiedad del modelo con `@bind-Value`, y `ValidationMessage` muestra los mensajes de un campo. Microsoft lo resume así: «add data annotations validation attributes to the model and place a `DataAnnotationsValidator` component in the `EditForm`», y el envío válido corre sólo si la validación pasa: «The `OnValidSubmit` callback is invoked only when validation succeeds» (`MS-FV`). Una **anotación de datos** es un atributo de C# sobre una propiedad (`[Required]`, obligatorio) que una validación lee. **Qué no es:**
- **Un `<form>` HTML escrito a mano.** También sirve, y EJ-N4.20 lo usa en el modal de la modificación (parte 4), pero entonces la pantalla lleva sus propios mensajes por campo; `EditForm` los lleva en el `EditContext` y marca el campo con las clases `invalid` y `modified`.
- **El validador.** Sin él, las anotaciones no hacen nada: «Without a `DataAnnotationsValidator` component, validation attributes on the model don't participate in the form's validation» (`MS-FV`).

**¿Cómo llega a un campo un mensaje que no escribió la pantalla sino el servidor?**

**Respuesta: con un almacén de mensajes propio, `ValidationMessageStore`, atado al `EditContext`, donde la pantalla agrega el texto del rechazo bajo el campo que el rechazo nombra.**

Resuelve que el 422 del centro se lea al lado del dato. Microsoft lo nombra entre las piezas de la validación a medida: «`ValidationMessageStore` to add and clear messages», y `NotifyValidationStateChanged` «to notify the UI after messages change» (`MS-FV`, «Add validation through `EditContext`»). Y fija adónde va cada mensaje: «Validation results that identify a member are associated with that field. Results without a member name are associated with the model and appear in a validation summary rather than a field's `ValidationMessage` component» (`MS-FV`, «When validation runs»). Que el servidor diga qué campo rompió la regla es de [T-N4.2.3](#t-n4-2-3); aquí se usa. **Qué no es:** un mensaje general arriba del formulario. Dice que algo falló, pero no qué corregir: la falla provocada 2 de EJ-N4.11 lo mide (parte 4).

El artefacto que deja la sección, un formulario que manda y muestra el rechazo en su campo, es el que usa la pregunta siguiente: cuando hay muchos tramos cargados, ¿cómo encuentra la persona el que quiere corregir? ([T-N4.3.2](#t-n4-3-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta y la modificación del tramo (HC-2, HC-4) son formularios: el código, la superficie y las dos progresivas (EJ-N4.20) | C4: la superficie se elige de una lista del catálogo; que el valor sea del catálogo lo decide la API (400). Fuera del diccionario: un dato vuelve como 422 a su campo |
| E2 | El alta del bacheo (HC-5) es el formulario de EJ-N4.11: tramo, progresiva y área; el estado no se carga, porque todo bacheo nace detectado | Fuera del diccionario: la progresiva fuera del tramo y el tramo que no existe vuelven como 422, cada uno a su campo |
| E3 | No aplica: la geometría se corrige desde QGIS, sin formulario del panel | — |
| E4 | Lo mismo que E1 y E2, en otra computadora: el formulario no cambia; cambia la dirección de la API, que sale de la configuración (`Api:BaseUrl`) | — |
| E5 | Fuera del compromiso: la captura sin señal no usa un formulario sino un toque, de la guía 7 ([T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->; en esta guía, como contexto, [U-N4.8](#u-n4-8)) | C2: cliente MAUI |
| E6, E7 | No aplica: E6 es revisión en oficina, sin alta propia; E7 es anterior al código | — |

En C1 no hay diferencia de contenido: con B o con C el formulario es el mismo. Con C, la frase «el formulario anticipa sólo lo que falta; la regla la decide el centro» entra a la especificación como restricción, y el agente no la da por cumplida sin la prueba del 422 en su campo (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N4.5 (E\*): el ABM de localidades de Lab-E2E.WebBlazor.** Demuestra un formulario de alta y edición con `EditForm` en otro dominio (localidades) y con otro estilo. Precondiciones: el clon del repositorio público `hdcm-dev/Lab-E2E.WebBlazor`. Resultado esperado: el de la corrida del 2026-12-09, sin copiar el código: compila con 0 avisos y 0 errores, las 48 pruebas de localidades del laboratorio en verde, y `/localidades` responde 200 con el formulario ya dibujado (sus cuatro campos, «Guardar» y «Cancelar»). Lo que pasa al enviar no se ve sin navegador: SIN VERIFICAR. Dónde: `src/MovilidadUrbana.Web/Components/Pages/Localidades.razor`, en `1f02f40` (2026-11-22): `EditForm Model="_model" OnSubmit="SaveAsync"` en L49, y `Localidades.razor.cs`, `SaveAsync` en L199; el `README.md` y la `SALIDA.md` están en `Ejemplos/01-Clean/EJ-N4.5-ABM-Localidades/` del repositorio de guías. Usa `OnSubmit`, no `OnValidSubmit`: con `OnSubmit` el método toma el control de la validación (`MS-FV`, «Control form submission»), y `SaveAsync` le pide al servicio de la aplicación que guarde y muestra su respuesta. La actividad que propone el núcleo es leerlo y rehacerlo para el tramo; EJ-N4.11 y EJ-N4.20 son ese rehacer, en el sistema de diseño del panel.

**EJ-N4.11 (AC): el alta de un bacheo.** Demuestra que las reglas del bacheo viven en el centro y valen igual para el panel y para la API: el formulario sólo marca que no falte nada, manda lo escrito y muestra el rechazo de la API debajo del campo que lo causó, con lo escrito intacto. Precondiciones: las de EJ-N4.20 (ver la [apertura](#u-n4-3)); es la misma copia del último eslabón de la cadena con el panel, con el prefijo `EJ-N4.11.` y, en vez del ABM, el alta del bacheo (`POST /api/bacheos`, `GET /api/bacheos` y `GET /api/bacheos/{id}`). Resultado esperado: el de la corrida del 2026-12-09: build con 0 avisos y 0 errores; 179 pruebas en verde sin la API en marcha (52, 17, 34, 30 y 46; la segunda corrida, con la región viva y el aviso) y 3 del panel contra la API de verdad (primera corrida); dos fallas provocadas, la primera en [T-N4.3.3](#t-n4-3-3) y la segunda aquí. Dónde: `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/`, con `README.md`, `sembrar.sql` y `SALIDA.md`; revisión `aa7a889`. Los datos (el tramo `RN99990020`, de 0 a 12,5 km) son los del conjunto de ejemplo: ILUSTRATIVO.

El contrato del pedido, en `Contracts`, que comparten la API y el panel, completo (se escribe a mano):

```csharp
// src/EJ-N4.11.Tramos.Contracts/AltaDeBacheoRequest.cs
using System.ComponentModel.DataAnnotations;

namespace Tramos.Contracts;

/// <summary>
/// Lo que manda quien pide el alta de un bacheo (el cuerpo JSON del POST /api/bacheos), historia HC-5.
/// Los atributos controlan la forma del pedido: si falta un dato, la API responde 400 sin llegar al caso de uso.
/// Las reglas del bacheo (que el tramo exista, que la progresiva caiga dentro del tramo, que el área sea mayor
/// que cero, las precisiones del diccionario) no están aquí: las decide el centro y responden 422.
/// El estado no se manda: todo bacheo nace detectado.
/// </summary>
public record AltaDeBacheoRequest(
    [Required] string? Tramo,
    [Required] decimal? ProgresivaKm,
    [Required] decimal? AreaM2);
```

El formulario, completo (se escribe a mano). Las tres anotaciones `[Required]` del modelo `Formulario` son lo único que decide; el resto es mandar y mostrar:

```razor
@* src/EJ-N4.11.Tramos.Panel/Components/Formularios/FormularioDeBacheo.razor *@
@using System.ComponentModel.DataAnnotations
@inject ClienteDeBacheos Api
@inject NavigationManager Navegacion

@* El formulario del alta de un bacheo. Anticipa sólo que no falte nada; las reglas del bacheo las decide el centro,
   del otro lado de la API, y lo que responde se muestra al lado del campo que nombra. *@
<EditForm EditContext="contexto" OnValidSubmit="GuardarAsync" class="form panel">
    @* El formulario sólo anticipa que no falte nada. Las reglas del bacheo las decide el centro, del otro lado de la API. *@
    <DataAnnotationsValidator />

    <div class="form__row">
        <label class="form__label" for="tramo">Tramo</label>
        <InputText id="tramo" class="form__input" @bind-Value="formulario.Tramo" placeholder="RN99990020" />
        <span class="form__hint">El código del tramo: diez caracteres, como RN99990020.</span>
        <ValidationMessage For="() => formulario.Tramo" />
    </div>

    <div class="form__row">
        <label class="form__label" for="progresiva">Progresiva (km)</label>
        <InputNumber id="progresiva" class="form__input" @bind-Value="formulario.ProgresivaKm" />
        <span class="form__hint">Dentro del tramo, con hasta tres decimales.</span>
        <ValidationMessage For="() => formulario.ProgresivaKm" />
    </div>

    <div class="form__row">
        <label class="form__label" for="area">Área (m²)</label>
        <InputNumber id="area" class="form__input" @bind-Value="formulario.AreaM2" />
        <span class="form__hint">Mayor que cero, con hasta dos decimales.</span>
        <ValidationMessage For="() => formulario.AreaM2" />
    </div>

    @* La región viva está siempre, vacía cuando no hay aviso: así el lector de pantalla ya la conoce cuando cambia. *@
    <div role="alert">
        @if (general is not null)
        {
            <p class="msg-state msg-state--error" data-aviso>@general</p>
        }
    </div>

    <div class="form__actions">
        <a class="btn btn--secundario" href="bacheos">Cancelar</a>
        @* En curso: el mismo botón, deshabilitado y con el rótulo del acto que corre. *@
        <button type="submit" class="btn btn--primario" disabled="@enCurso" aria-busy="@(enCurso ? "true" : null)">
            @(enCurso ? "Guardando…" : "Guardar bacheo")
        </button>
    </div>
</EditForm>

@code {
    /// <summary>Lo que la persona escribe. Las tres marcas [Required] son lo único que el formulario decide.</summary>
    public sealed class Formulario
    {
        [Required(ErrorMessage = "Escriba el código del tramo.")]
        public string? Tramo { get; set; }

        [Required(ErrorMessage = "Escriba la progresiva, en km.")]
        public decimal? ProgresivaKm { get; set; }

        [Required(ErrorMessage = "Escriba el área, en m².")]
        public decimal? AreaM2 { get; set; }
    }

    private readonly Formulario formulario = new();
    private EditContext contexto = null!;
    private ValidationMessageStore delServidor = null!;
    private string? general;
    private bool enCurso;

    protected override void OnInitialized()
    {
        contexto = new EditContext(formulario);
        delServidor = new ValidationMessageStore(contexto);
        // Lo que dijo el servidor sobre un campo vale hasta que la persona cambia ese campo; después se avisa a la pantalla.
        contexto.OnFieldChanged += (_, e) =>
        {
            delServidor.Clear(e.FieldIdentifier);
            contexto.NotifyValidationStateChanged();
        };
    }

    private async Task GuardarAsync()
    {
        delServidor.Clear();
        general = null;
        enCurso = true;

        var resultado = await Api.AltaAsync(new AltaDeBacheoRequest(formulario.Tramo, formulario.ProgresivaKm, formulario.AreaM2));
        enCurso = false;

        switch (resultado)
        {
            case ResultadoDelAlta.Guardado guardado:
                // El servidor dijo que sí: la lista se vuelve a leer y da el acuse.
                Navegacion.NavigateTo($"bacheos?nuevo={guardado.Id}");
                return;

            case ResultadoDelAlta.Rechazado { Rechazo: var rechazo }:
                // Cada mensaje va al campo que nombra el servidor; lo escrito queda como estaba.
                foreach (var (campo, mensajes) in rechazo.PorCampo)
                {
                    var propiedad = typeof(Formulario).GetProperties()
                        .FirstOrDefault(p => string.Equals(p.Name, campo, StringComparison.OrdinalIgnoreCase));
                    if (propiedad is null)
                        general = rechazo.Mensaje;
                    else
                        delServidor.Add(contexto.Field(propiedad.Name), mensajes);
                }
                if (rechazo.PorCampo.Count == 0)
                    general = rechazo.Mensaje;
                contexto.NotifyValidationStateChanged();
                return;

            default:
                general = "No se pudo guardar: el servidor no respondió. Lo escrito sigue aquí; pruebe de nuevo.";
                return;
        }
    }
}
```

Tres decisiones se leen en el código. El `EditContext` se crea a mano, en `OnInitialized`, para poder atarle el almacén `delServidor`; por eso `EditForm` recibe `EditContext` y no `Model` (Microsoft pide no asignar los dos: «Don't assign both `Model` and `EditContext` to the same form», `MS-FV`). El mensaje del servidor sobre un campo se borra cuando la persona cambia ese campo (`OnFieldChanged`), y no antes: la séptima prueba del formulario lo mide (el 422 queda al lado de la progresiva, se cambia la progresiva y el mensaje se va). Después de limpiar, el código avisa a la pantalla, como pide Microsoft: «Clear or replace the affected messages and call `NotifyValidationStateChanged`» (`MS-FV`, «Add validation through `EditContext`»). Esa prueba no alcanza para probar el aviso: sin la línea, y aun sin `DataAnnotationsValidator`, el mensaje también se va (`SALIDA.md`, paso 14, fallas A y B). La línea queda porque es la forma que pide Microsoft; por qué la pantalla se vuelve a dibujar sin ella no se midió (SIN VERIFICAR). Y el nombre del campo que manda la API (`progresivaKm`) se busca entre las propiedades del modelo sin importar mayúsculas (`ProgresivaKm`); si no hay ninguna con ese nombre, el mensaje va abajo, como general.

La página que lo contiene es estática, como las demás del panel; sólo el formulario es interactivo, porque necesita el circuito para validar y mandar (completa, se escribe a mano):

```razor
@* src/EJ-N4.11.Tramos.Panel/Components/Pages/AltaDeBacheo.razor *@
@page "/bacheos/nuevo"

<PageTitle>Nuevo bacheo · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <a href="bacheos">Bacheos</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">Nuevo</span>
</nav>

<div class="head">
    <div>
        <h1>Nuevo <em>bacheo</em></h1>
        <p>Un daño del pavimento sobre un tramo que ya existe. Nace detectado.</p>
    </div>
</div>

<div class="section-label">
    <h2>Datos del bacheo</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
</div>

@* La página es estática, como las demás; sólo el formulario es interactivo (necesita el circuito para validar y enviar). *@
<FormularioDeBacheo @rendermode="InteractiveServer" />
```

El formulario no lee el JSON de la API: se lo pide a dos clases del panel. `ClienteDeBacheos` habla con la API por HTTP y devuelve qué pasó (completo, se escribe a mano):

```csharp
// src/EJ-N4.11.Tramos.Panel/Api/ClienteDeBacheos.cs
using System.Net;
using System.Net.Http.Json;
using Tramos.Contracts;

namespace Tramos.Panel.Api;

/// <summary>
/// El panel habla con la API por HTTP, como cualquier otro cliente: no referencia Application ni Domain (sólo
/// Contracts). Por eso las reglas del bacheo las decide la API, y el panel muestra lo que ella responde.
/// La dirección de la API sale de la configuración («Api:BaseUrl»); en desarrollo, la del equipo (loopback).
/// </summary>
public class ClienteDeBacheos
{
    private readonly HttpClient _http;

    public ClienteDeBacheos(HttpClient http) => _http = http;

    /// <summary>La lista de bacheos, o null si la API no respondió.</summary>
    public async Task<IReadOnlyList<BacheoResponse>?> TodosAsync(CancellationToken ct = default)
    {
        try
        {
            return await _http.GetFromJsonAsync<List<BacheoResponse>>("api/bacheos", ct);
        }
        catch (HttpRequestException)
        {
            return null;
        }
    }

    /// <summary>El alta: Guardado con el Id del bacheo, Rechazado con lo que dijo la API, o SinRespuesta.</summary>
    public async Task<ResultadoDelAlta> AltaAsync(AltaDeBacheoRequest pedido, CancellationToken ct = default)
    {
        HttpResponseMessage respuesta;
        try
        {
            respuesta = await _http.PostAsJsonAsync("api/bacheos", pedido, ct);
        }
        catch (HttpRequestException)
        {
            return new ResultadoDelAlta.SinRespuesta();
        }

        using (respuesta)
        {
            if (respuesta.StatusCode == HttpStatusCode.Created && respuesta.Headers.Location is { } ubicacion)
                return new ResultadoDelAlta.Guardado(Guid.Parse(ubicacion.Segments[^1]));

            return new ResultadoDelAlta.Rechazado(await Rechazo.LeerAsync(respuesta, ct));
        }
    }
}

/// <summary>Lo que pasó con un alta. El acuse sólo se da con Guardado: es el resultado, no la intención.</summary>
public abstract record ResultadoDelAlta
{
    public sealed record Guardado(Guid Id) : ResultadoDelAlta;

    public sealed record Rechazado(Rechazo Rechazo) : ResultadoDelAlta;

    public sealed record SinRespuesta : ResultadoDelAlta;
}
```

Y `Rechazo` lee el cuerpo de error de la API, el ProblemDetails de [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->, y lo parte en un mensaje general y mensajes por campo. Es el mismo archivo en EJ-N4.11 y en EJ-N4.20 (comparados con `diff`, 2026-12-09); completo, se escribe a mano:

```csharp
// src/EJ-N4.11.Tramos.Panel/Api/Rechazo.cs (igual en EJ-N4.20)
using System.Text.Json;

namespace Tramos.Panel.Api;

/// <summary>
/// Un «no» del servidor, leído del ProblemDetails que manda la API. Tiene dos partes: el mensaje general (el
/// título y el detalle) y los mensajes por campo, con el nombre del dato tal como lo usa el contrato.
/// - Un 422 del centro trae «detail» y, si la regla es de un solo dato, «dato»: el mensaje va a ese campo.
/// - Un 400 del contrato trae «errors», un diccionario campo → mensajes.
/// El panel no inventa ni traduce el mensaje: muestra el que decidió el centro.
/// </summary>
public sealed record Rechazo(int Estado, string Mensaje, IReadOnlyDictionary<string, string[]> PorCampo)
{
    public static async Task<Rechazo> LeerAsync(HttpResponseMessage respuesta, CancellationToken ct = default)
    {
        var estado = (int)respuesta.StatusCode;
        var porCampo = new Dictionary<string, string[]>(StringComparer.OrdinalIgnoreCase);
        string? titulo = null, detalle = null;

        try
        {
            using var json = JsonDocument.Parse(await respuesta.Content.ReadAsStringAsync(ct));
            var raiz = json.RootElement;
            if (raiz.TryGetProperty("title", out var t)) titulo = t.GetString();
            if (raiz.TryGetProperty("detail", out var d)) detalle = d.GetString();

            if (raiz.TryGetProperty("dato", out var dato) && dato.GetString() is { } campo && detalle is not null)
                porCampo[campo] = [detalle];

            if (raiz.TryGetProperty("errors", out var errores) && errores.ValueKind == JsonValueKind.Object)
                foreach (var error in errores.EnumerateObject())
                    porCampo[Campo(error.Name)] = error.Value.EnumerateArray().Select(m => m.GetString() ?? "").ToArray();
        }
        catch (JsonException)
        {
            // Sin cuerpo legible: queda el mensaje general.
        }

        return new Rechazo(estado, detalle ?? titulo ?? $"El servidor respondió {estado}.", porCampo);
    }

    /// <summary>«$.areaM2» o «AreaM2» → «areaM2»: el nombre del campo en el JSON, sin el prefijo de ruta.</summary>
    private static string Campo(string clave)
    {
        var nombre = clave.StartsWith("$.", StringComparison.Ordinal) ? clave[2..] : clave;
        return nombre.Length == 0 ? nombre : char.ToLowerInvariant(nombre[0]) + nombre[1..];
    }
}
```

El cliente se registra en el `Program.cs` del panel con la dirección de la configuración; el resto de ese archivo es el de EJ-N4.19 ([U-N4.9](#u-n4-9)). Las líneas que se suman:

```csharp
// src/EJ-N4.11.Tramos.Panel/Program.cs (las líneas del cliente)
builder.Services.AddHttpClient<ClienteDeBacheos>(http =>
    http.BaseAddress = new Uri(builder.Configuration["Api:BaseUrl"]
        ?? throw new InvalidOperationException("Falta la dirección de la API («Api:BaseUrl»).")));
```

Resultado esperado, de la corrida. Con una API falsa (bUnit), sin datos, el formulario no llama a la API y cada campo dice lo que falta: «Escriba el código del tramo. | Escriba la progresiva, en km. | Escriba el área, en m².» (`SALIDA.md`, paso 4). Con un 422 de la progresiva, el mensaje del centro queda debajo de su campo, el campo queda marcado y lo escrito sigue (paso 4):

```text
 POST /api/bacheos {"tramo":"RN99990020","progresivaKm":13,"areaM2":1.80}
 <div class="form__row"><label class="form__label" for="progresiva">Progresiva (km)</label>
         <input step="any" type="number" id="progresiva" aria-invalid="true" name="formulario.ProgresivaKm" class="form__input modified invalid" value="13" blazor:onchange="27" blazor:elementreference="">
         <span class="form__hint">Dentro del tramo, con hasta tres decimales.</span>
         <div class="validation-message">El bacheo tiene que estar dentro del tramo: entre 0.000 y 12.500 km.</div></div>
```

Contra la API de verdad, por loopback (paso 8): «Mensaje al lado de la progresiva: El bacheo tiene que estar dentro del tramo: entre 0.000 y 12.500 km.» y «Mensaje al lado del tramo: No existe el tramo RN99990099.». Los números salen con tres decimales porque el tramo se leyó de la base, donde la columna es `numeric(9,3)`; sin base, el mismo mensaje dice «entre 0 y 12.5» (paso 4, notas de la salida). Las pruebas del panel están en `tests/EJ-N4.11.Tramos.Panel.Tests/FormularioDeBacheoTests.cs` y `PanelConApiTests.cs`; cómo se escribe una prueba con bUnit es de [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->. Esperan con `WaitForState` y afirman después (`Espera.cs`): con NUnit 4, una espera con `WaitForAssertion` dejaba la prueba en rojo aunque el último intento pasara, porque NUnit anota cada `Assert.That` fallido aunque se lo atrape (notas de `SALIDA.md`).

**La falla provocada 2 de EJ-N4.11: el rechazo con dato, mostrado como mensaje general.** En `GuardarAsync`, la línea que agrega el mensaje al campo se cambia por la del mensaje general:

```diff
                     if (propiedad is null)
                         general = rechazo.Mensaje;
                     else
-                        delServidor.Add(contexto.Field(propiedad.Name), mensajes);
+                        general = rechazo.Mensaje;
```

Con el cambio hecho, dentro del SDK (ver «Cómo se corre» en la [apertura](#u-n4-3)):

```bash
dotnet test tests/EJ-N4.11.Tramos.Panel.Tests/EJ-N4.11.Tramos.Panel.Tests.csproj --filter FullyQualifiedName~FormularioDeBacheoTests --logger console\;verbosity=detailed
```

La pantalla sigue diciendo que algo falló, pero ningún campo dice qué. Las dos pruebas que miran el mensaje en el campo quedan en rojo (paso 12, `rc=1`):

```text
  Failed Un_400_del_contrato_tambien_va_a_su_campo [10 s]
  Error Message:
     Assert.That(actual(), restriccion)
  Expected: property Count equal to 1
  But was:  0
  Failed Un_422_del_centro_va_al_campo_que_nombra_y_lo_escrito_queda [10 s]
  …
Total tests: 6
Passed: 4
Failed: 2
```

Los 10 segundos son la espera de la prueba: el mensaje en el campo no aparece nunca.

**EJ-N4.20 (AC, ver la [apertura](#u-n4-3)): el modal de la modificación.** El mismo problema resuelto sin `EditForm`: un `<form>` con `@onsubmit`, campos con `@bind` y un diccionario `mensajes` de campo a texto, que la pantalla llena con lo que devuelve la API. El componente completo está en la parte 4 de [T-N4.3.2](#t-n4-3-2); el modal y el método que lo manda son estos fragmentos:

```razor
@* src/EJ-N4.20.Tramos.Panel/Components/Abm/AbmDeTramos.razor (fragmento: el modal de la modificación) *@
<form class="modal-form__caja" role="dialog" aria-modal="true" aria-labelledby="edicion-titulo" @onsubmit="GuardarCambiosAsync">
    <h2 class="modal-form__titulo" id="edicion-titulo">Editar el tramo @edicion.Codigo</h2>
    …
    <div class="form__row">
        <label class="form__label" for="edicion-destino">Progresiva de destino (km)</label>
        <input class="form__input" id="edicion-destino" type="number" step="0.001" @bind="edicion.Destino"
               aria-invalid="@Invalido("progresivaDestinoKm")" aria-describedby="edicion-destino-error" />
        <p class="form__error" id="edicion-destino-error">@Mensaje("progresivaDestinoKm")</p>
    </div>
    …
</form>
```

Aquí la pantalla hace a mano lo que `EditForm` hace solo: marca el campo con `aria-invalid="true"` y escribe el mensaje en un párrafo que el campo nombra con `aria-describedby`, para que un lector de pantalla lo lea con el campo. Contra la API de verdad, una modificación con el destino menor que el origen deja «Mensaje al lado del destino: La progresiva de destino tiene que ser mayor que la de origen.» y, corregida, «Acuse: Tramo RN99990030 actualizado.» (`EJ-N4.20/SALIDA.md`, paso 8). Las dos formas sirven; la de `EditForm` trae además las clases de estado y la validación de las anotaciones (criterio de esta guía).

#### 5. Preguntas guía

- ¿Qué decide la pantalla de carga, y qué tiene que mostrar cuando el que decide es otro?
  - *Pista:* [T-N4.3.1, parte 2](#t-n4-3-1), el primer bloque y su «Qué no es».
- ¿Qué muestra el formulario si el centro rechaza la progresiva, y qué conserva de lo cargado?
  - *Pista:* [T-N4.3.1, parte 4](#t-n4-3-1), el «Resultado esperado» de EJ-N4.11 (pasos 4 y 8 de su `SALIDA.md`).
- Te pasan un formulario con `[Range(0.01, 99999.99)]` sobre el área: ¿qué regla está repetida, dónde vive la original y qué pasa el día que el diccionario cambie el tope?
  - *Pista:* la primera fila de la [parte 6](#t-n4-3-1); dónde vive la regla, en [T-N4.3.3, parte 2](#t-n4-3-3), primer bloque, y la primera fila de su parte 6.
- ¿Qué tiene que traer el rechazo de la API para que el formulario lo ponga en un campo, y qué hace el formulario si el campo que nombra no está en la pantalla?
  - *Pista:* [T-N4.3.1, parte 4](#t-n4-3-1): el archivo `Rechazo` y la última de las «Tres decisiones»; el 400 frente al 422, en [T-N4.3.3, parte 4](#t-n4-3-3).
- ¿Cuándo un mensaje del servidor deja de valer en la pantalla?
  - *Pista:* [T-N4.3.1, parte 4](#t-n4-3-1), la segunda de las «Tres decisiones», y la fila de `OnFieldChanged` en la parte 6.
- ¿Cuándo no aplica? Cuando no hay nada que cargar: una consulta de sólo lectura no lleva formulario (EJ-N4.12, [U-N4.5](#u-n4-5)). Y el `EditForm` no hace falta si la pantalla lleva sus propios mensajes por campo, como el modal de EJ-N4.20; lo que no se negocia es que el rechazo llegue a su campo.
  - *Pista:* [T-N4.3.1, parte 2](#t-n4-3-1), el `<form>` escrito a mano del segundo bloque, y el modal de EJ-N4.20 al final de la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El formulario rechaza un área de 0 antes de mandar, con su propio `[Range]` | El formulario marca sólo que falte el área; el 0 lo rechaza el dominio y el mensaje vuelve a su campo |
| «No se pudo guardar.» arriba del formulario, con un 422 que nombra la progresiva | «El bacheo tiene que estar dentro del tramo: entre 0.000 y 12.500 km.» debajo de la progresiva |
| Después del rechazo, el formulario queda vacío | Lo escrito sigue; la persona corrige un dato y vuelve a mandar |
| El panel traduce o reescribe el mensaje del centro | El panel muestra el texto que escribió quien decide la regla ([T-N4.2.3](#t-n4-2-3)) |
| `OnFieldChanged` limpia el almacén y no avisa | Limpia y llama a `NotifyValidationStateChanged` (`MS-FV`); así lo hace EJ-N4.11; la prueba del borrado pasa también sin el aviso, así que no lo prueba (`SALIDA.md`, paso 14) |
| El aviso general con `role="alert"` aparece dentro de un `@if` | El contenedor con `role="alert"` está siempre, vacío cuando no hay aviso: «Keep the wrapper rendered even when there are no errors, so the live region exists before its content changes» (`MS-FV`, «Display validation messages»); así lo hace EJ-N4.11: con el formulario de antes, la prueba que mira la región vacía falla (`SALIDA.md`, paso 14, C) |

**Antipatrones.** Copiar las reglas del diccionario en anotaciones del formulario «para avisar antes»; poner todos los rechazos en un mensaje general; borrar el mensaje del servidor apenas llega otro evento, antes de que la persona cambie el campo; `EditForm` con `Model` y `EditContext` a la vez.

**Puntos clave.**
- El formulario anticipa la forma (que no falte nada); la regla la decide el centro.
- El rechazo vuelve con su campo y va debajo de ese campo, con lo escrito intacto.
- `EditForm` lleva el estado y los mensajes en el `EditContext`; los del servidor entran por un `ValidationMessageStore`.
- Un mensaje general dice que falló, no qué corregir.

#### 7. Anexo

Plantilla comentada del formulario de un alta en el panel:

| Parte | Pregunta que la completa |
| --- | --- |
| El modelo del formulario (`Formulario`) | ¿Qué escribe la persona, y qué falta para mandarlo? Sólo `[Required]`: ¿hay alguna otra anotación que repita una regla del diccionario? |
| `EditForm` con `EditContext` | ¿Necesito agregar mensajes del servidor? Si sí, `EditContext` creado a mano, sin `Model` |
| Cada campo | ¿Qué propiedad ata (`@bind-Value`), con qué rótulo y qué ayuda? ¿Tiene su `ValidationMessage`? |
| El almacén del servidor | ¿Dónde se agrega el mensaje del rechazo, y cuándo se borra? |
| El mensaje general | ¿Qué rechazos no nombran un campo de esta pantalla, y qué dice la falta de respuesta? |
| El botón de envío | ¿Qué rótulo tiene mientras corre, y está deshabilitado? ([T-N4.4.6](#t-n4-4-6)) |
| Después del sí | ¿Adónde va la persona, y quién le da el acuse? ([T-N4.3.5](#t-n4-3-5)) |

**Lista de verificación.**
- [ ] El modelo del formulario sólo tiene `[Required]`; ninguna regla del diccionario está copiada.
- [ ] Un 422 con dato queda debajo de su campo, con el campo marcado y lo escrito intacto (prueba del panel).
- [ ] Un 400 del contrato también va a su campo.
- [ ] Sin respuesta de la API, el formulario lo dice y no borra nada.
- [ ] La prueba que muestra el 422 en su campo queda en rojo si el rechazo se pone como mensaje general.

**Fuentes.** Microsoft Learn, *ASP.NET Core Blazor forms validation* (`MS-FV`), versión 10.0, actualizada el 2026-12-02: https://learn.microsoft.com/en-us/aspnet/core/blazor/forms/validation?view=aspnetcore-10.0 (consultada el 2026-12-09). Lab-Documentos (público, `hdcm-dev/Lab-Documentos`), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md` (`DOC-UX`), L415, en `19fa5b9`. Lab-E2E.WebBlazor (público, `hdcm-dev/Lab-E2E.WebBlazor`), `src/MovilidadUrbana.Web/Components/Pages/Localidades.razor` y `.razor.cs`, en `1f02f40` (2026-11-22). Repositorio de guías: `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md`, corridas del 2026-12-09.

<a id="t-n4-3-2"></a>
### T-N4.3.2 Grilla y filtro

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1 · Ejemplos: EJ-N4.5 (E\*, ver [T-N4.3.1](#t-n4-3-1); aquí, `Grid` y `ApplyFilter`); EJ-N4.20 (AC, ver la [apertura](#u-n4-3); aquí, la tabla, la barra, los dos vacíos y el filtro en la base, con la falla provocada 3)

#### 1. Resumen ejecutivo

**Qué se aprende.** A mostrar muchos tramos en una tabla con una barra de herramientas, a buscar uno por su código con un filtro que resuelve la base, y a distinguir en pantalla «todavía no hay tramos» de «ningún tramo coincide con el filtro».

**Qué se necesita.** El formulario de [T-N4.3.1](#t-n4-3-1), la consulta de sólo lectura de [T-N2.1.5](#t-n2-1-5)<!-- etapa 6 --> y el inventario de estados de [T-N4.2.2](#t-n4-2-2).

El ABM empieza por la lista: antes de corregir un tramo hay que encontrarlo. Con dos tramos, cualquier pantalla alcanza; con veintitrés, la persona necesita ver una parte, buscar por el código y saber, cuando no ve nada, si es porque no hay tramos o porque su búsqueda no encontró ninguno. Esta sección arma esa lista en el sistema de diseño del panel: una tabla con las acciones de cada fila, una barra con el buscador y el tamaño de página, y los dos vacíos. La búsqueda no la hace la pantalla sobre lo que ya recibió: la hace la base, y la sección muestra por qué en este caso hubo que escribirla en SQL. Cómo viajan el orden y la página en la dirección es de [T-N4.3.4](#t-n4-3-4).

#### 2. Definición

**¿Cómo muestra la pantalla muchos tramos a la vez y deja encontrar uno?**

**Respuesta: con una grilla, una tabla de filas homogéneas con una barra de herramientas encima, donde un filtro reduce lo que se ve a los tramos cuyo código contiene lo buscado.**

Resuelve encontrar un tramo sin recorrerlos todos. Lab-E2E lo dice de su componente de grilla: «Presentación de una colección homogénea», y «Los cuatro estados del ciclo de datos se resuelven acá, con un bloque por estado» (`src/MovilidadUrbana.Web/Components/Shared/Grid.razor:L2`, `L6`, en `1f02f40`). **Qué no es:** el formulario. La grilla muestra y filtra; no carga ni corrige. Las acciones de cada fila llevan a cargar o corregir, en un modal o en otra página, pero la grilla no tiene campos de entrada.

**¿Qué ve la persona cuando la lista no muestra ningún tramo?**

**Respuesta: uno de dos estados distintos, cada uno con su acción: «todavía no hay tramos», que invita a dar de alta el primero, o «ningún tramo coincide con el filtro», que ofrece quitar el filtro.**

Resuelve que la persona sepa qué hacer. El código de Lab-E2E lo explica en el lugar donde los separa: «Vacío de colección y vacío de filtrado son estados distintos, con acciones distintas: confundirlos le ofrece a la persona la acción equivocada» (`Localidades.razor.cs:L148-L149`, en `1f02f40`). **Qué no es:** el error de lectura. Si la API no respondió, la lista no está vacía: no se sabe qué tiene, y la pantalla lo dice con un aviso de error y un «Reintentar» ([T-N4.2.2](#t-n4-2-2)).

**¿Quién busca el texto dentro de los códigos: la pantalla, sobre los tramos que ya recibió, o la base?**

**Respuesta: la base, con el texto como parámetro de la consulta; la pantalla recibe sólo los tramos que coinciden.**

Resuelve que la búsqueda vea todos los tramos y no sólo los de la página que se está mirando. EJ-N4.5 filtra en memoria: recibe la lista entera en `_all` y deja en `_visible` los que coinciden (`ApplyFilter`, `Localidades.razor.cs:L151-L153`, en `1f02f40`). Sirve mientras la lista entera llegue a la pantalla; cuando la lista viene cortada en páginas, filtrar lo recibido busca sólo en esa página. **Qué no es:** una búsqueda armada pegando el texto de la persona en el SQL. El filtro de EJ-N4.20 va en SQL porque EF Core no traduce la búsqueda dentro del código (falla provocada 3), y lo escribe con `FromSql`, que pasa el texto como parámetro: «The `FromSql` and `FromSqlInterpolated` methods are safe against SQL injection, and always integrate parameter data as a separate SQL parameter» (`EF-SQL`, «Passing parameters»). La **inyección de SQL** es el ataque en que el texto que escribe una persona termina ejecutándose como parte de la consulta.

Un término de apoyo: el **objeto de valor**, de [T-N1.4.1](#t-n1-4-1)<!-- etapa 6 -->; en el caso, `CodigoDeTramo`. EF Core lo guarda como texto con una conversión, y por eso no sabe traducir a SQL una búsqueda dentro de su propiedad `Valor`.

El artefacto que deja la sección, la lista con su buscador, es el que usa la pregunta siguiente: si el panel y la API llegan los dos al mismo tramo, ¿dónde se escribe la regla que los dos tienen que cumplir? ([T-N4.3.3](#t-n4-3-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La lista de tramos del ABM, con la búsqueda por código: lo que la persona de carga recorre antes de corregir (HC-4) y lo que la de consulta ve (HC-3) | C4: la superficie se muestra con la palabra del catálogo para la persona («No pavimentada»), no con la de la API (`NoPavimentada`). C5: un tramo sin código, cargado desde QGIS, se muestra «sin código» (`AbmDeTramos.razor:L89`; ninguna corrida trae un tramo así: SIN VERIFICAR) |
| E2 | La lista de bacheos de EJ-N4.11 es la misma forma, sin filtro ni páginas: con pocos bacheos, la lista entera alcanza (criterio de esta guía) | — |
| E3 | Fuera del compromiso: el tramo que se corrige desde QGIS vuelve a aparecer en la lista con sus datos nuevos, porque la lista se lee de la base | Bloques 1 y 2 |
| E4 | La misma lista en otra computadora: `sembrar.sql` carga el conjunto de ejemplo y las tres páginas | — |
| E5 a E7 | No aplica: E5 captura sin pantalla de lista, E6 es revisión en oficina y E7 es anterior al código | — |

En C1 no hay diferencia de contenido. Con C, los dos vacíos y «el filtro lo resuelve la base» entran a la especificación como criterios, con la prueba que los mide.

#### 4. Ejemplos concretos

**EJ-N4.5 (E\*, ver [T-N4.3.1](#t-n4-3-1)): la grilla y el filtro de localidades.** De él, aquí se leen el componente `Grid` (`Components/Shared/Grid.razor`, con un bloque por estado), su uso en la página (`<Grid TItem="Localidad" Items="_visible" State="_state"`, `Localidades.razor:L157`) y el filtro en memoria con sus dos vacíos (`Localidades.razor.cs:L151-L167`), todo en `1f02f40`. Su `SALIDA.md` (2026-12-09) los muestra y mide la primera respuesta de `/localidades`: 200, «Se muestran 2 localidades de 2.»; el filtro escrito por una persona queda SIN VERIFICAR.

**EJ-N4.20 (AC, ver la [apertura](#u-n4-3)): la lista del ABM.** La página `/tramos` le pasa al componente del ABM el estado de la dirección ([T-N4.3.4](#t-n4-3-4)); el componente lee la página a la API, dibuja la barra, la tabla, el paginador y los vacíos, y abre los modales del alta y de la modificación y la guarda de la baja. Es el archivo central del ejemplo; aquí va completo (se escribe a mano), y las secciones siguientes lo citan por fragmentos:

```razor
@* src/EJ-N4.20.Tramos.Panel/Components/Abm/AbmDeTramos.razor *@
@inject ClienteDeTramos Api
@inject NavigationManager Navegacion

@* El ABM de tramos: la cabecera con «Nuevo tramo», el rótulo con la cuenta y el contenido (barra, tabla, paginador).
   Es interactivo (abre el alta, la edición y la guarda de la baja). La página le pasa el estado de la dirección tal
   como llegó, en texto; la conversión es de EstadoDeLaLista. La pantalla no decide ninguna regla del tramo: lo que
   rechaza la API se muestra al lado del campo que nombra. *@

<div class="head">
    <div>
        <h1>Tramos <em>de la red</em></h1>
        <p>Cada tramo es una parte de una ruta, entre dos progresivas.</p>
    </div>
    <div class="head__actions">
        <button type="button" class="btn btn--primario" data-accion="nuevo" @onclick="AbrirAlta">Nuevo tramo</button>
    </div>
</div>

<div class="section-label">
    <h2>@(estado.Q is null ? "Todos los tramos" : $"Tramos con «{estado.Q}»")</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
    @if (pagina is not null)
    {
        <span class="section-label__count">@pagina.Total @(pagina.Total == 1 ? "tramo" : "tramos") · página @estado.Page de @Paginas</span>
    }
</div>

<div class="contenido">
    @* La región viva del acuse está siempre, vacía hasta el sí: así el lector de pantalla ya la conoce cuando cambia. *@
    <div role="status">
        @if (acuse is not null) { <p class="msg-state msg-state--ok" data-acuse>@acuse</p> }
    </div>
    @if (errorDeBaja is not null)
    {
        <p class="msg-state msg-state--error" role="alert">@errorDeBaja</p>
    }

    @* La barra: el filtro es un formulario GET, así que buscar es cambiar la dirección (y volver a la página 1). *@
    <div class="toolbar">
        <form class="toolbar__buscar" method="get" action="tramos" role="search">
            <label class="sr-only" for="buscar">Buscar en el código</label>
            <input class="form__input" id="buscar" name="q" value="@estado.Q" placeholder="Buscar en el código (RN9998, 0050…)" />
            <input type="hidden" name="size" value="@estado.Size" />
            <input type="hidden" name="orden" value="@estado.Orden" />
            <button type="submit" class="btn btn--secundario">Buscar</button>
        </form>
        <nav class="toolbar__tamanos" aria-label="Tramos por página">
            <span>Por página:</span>
            @foreach (var tamano in EstadoDeLaLista.Tamanos)
            {
                <a class="pager__link @(tamano == estado.Size ? "is-active" : null)" href="@estado.ConTamano(tamano).Href"
                   aria-current="@(tamano == estado.Size ? "true" : null)">@tamano</a>
            }
        </nav>
    </div>

    @if (pagina is null)
    {
        <p class="msg-state msg-state--error" role="alert">No se pudo leer la lista de tramos: el servidor no respondió. <a href="@estado.Href">Reintentar</a></p>
    }
    else if (pagina.Total == 0 && estado.Q is null)
    {
        <p class="msg-state" data-vacio="sin-datos">Todavía no hay tramos. Dé de alta el primero con «Nuevo tramo».</p>
    }
    else if (pagina.Total == 0)
    {
        <p class="msg-state" data-vacio="sin-coincidencias">Ningún tramo tiene «@estado.Q» en el código. <a href="@estado.SinFiltro().Href">Quitar el filtro</a></p>
    }
    else if (pagina.Tramos.Count == 0)
    {
        <p class="msg-state">La página @estado.Page no existe: hay @Paginas. <a href="@estado.ConPagina(Paginas).Href">Ir a la última</a></p>
    }
    else
    {
        <div class="table-wrap">
            <table class="dtable">
                <thead>
                    <tr>
                        <th scope="col" aria-sort="@Sentido("codigo")"><a href="@estado.ConOrden(Siguiente("codigo")).Href">Código</a></th>
                        <th scope="col">Superficie</th>
                        <th scope="col" aria-sort="@Sentido("origen")"><a href="@estado.ConOrden(Siguiente("origen")).Href">Desde</a></th>
                        <th scope="col">Hasta</th>
                        <th scope="col"><span class="sr-only">Acciones</span></th>
                    </tr>
                </thead>
                <tbody>
                    @foreach (var tramo in pagina.Tramos)
                    {
                        var nombre = tramo.Codigo ?? "sin código";
                        <tr>
                            <td>@nombre</td>
                            <td>@Superficies.Rotulo(tramo.Superficie)</td>
                            <td>@Formato.Km(tramo.ProgresivaOrigenKm)</td>
                            <td>@Formato.Km(tramo.ProgresivaDestinoKm)</td>
                            <td class="dtable__acciones">
                                @* Lo frecuente con íconos; lo destructivo, aparte, en «⋮». Ver es ir a otra dirección: un enlace. *@
                                <a class="icon-btn" href="tramos/@tramo.Id" aria-label="Ver el tramo @nombre" data-accion="ver">
                                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
                                </a>
                                <button type="button" class="icon-btn" aria-label="Editar el tramo @nombre" data-accion="editar"
                                        disabled="@enCurso" @onclick="() => AbrirEdicion(tramo)">
                                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 20h9"></path><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"></path></svg>
                                </button>
                                <div class="row-menu @(menuAbierto == tramo.Id ? "is-open" : null)">
                                    <button type="button" class="icon-btn" aria-haspopup="menu" aria-expanded="@(menuAbierto == tramo.Id ? "true" : "false")"
                                            aria-label="Más acciones del tramo @nombre" data-accion="mas" disabled="@enCurso"
                                            @onclick="() => AlternarMenu(tramo.Id)">
                                        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5" r="2"></circle><circle cx="12" cy="12" r="2"></circle><circle cx="12" cy="19" r="2"></circle></svg>
                                    </button>
                                    <div class="row-menu__panel" role="menu" hidden="@(menuAbierto != tramo.Id)">
                                        <button type="button" role="menuitem" class="row-menu__item row-menu__item--danger" data-accion="baja"
                                                @onclick="() => DarDeBajaAsync(tramo)">Dar de baja</button>
                                    </div>
                                </div>
                            </td>
                        </tr>
                    }
                </tbody>
            </table>
        </div>

        @* El paginador usa enlaces, no eventos: cada página es una dirección. *@
        <nav class="pager" aria-label="Páginas">
            @if (estado.Page > 1)
            {
                <a class="pager__link" href="@estado.ConPagina(estado.Page - 1).Href" rel="prev">Anterior</a>
            }
            else
            {
                <span class="pager__link is-disabled" aria-disabled="true">Anterior</span>
            }
            @for (var numero = 1; numero <= Paginas; numero++)
            {
                if (numero == estado.Page)
                {
                    <span class="pager__link is-active" aria-current="page">@numero</span>
                }
                else
                {
                    <a class="pager__link" href="@estado.ConPagina(numero).Href">@numero</a>
                }
            }
            @if (estado.Page < Paginas)
            {
                <a class="pager__link" href="@estado.ConPagina(estado.Page + 1).Href" rel="next">Siguiente</a>
            }
            else
            {
                <span class="pager__link is-disabled" aria-disabled="true">Siguiente</span>
            }
        </nav>
    }
</div>

@* El alta, en un modal con el asistente de la biblioteca: código y superficie, después las progresivas. *@
@if (alta is not null)
{
    <div class="modal-form" data-modal="alta">
        <div class="modal-form__caja" role="dialog" aria-modal="true" aria-labelledby="asistente-titulo">
            <Wizard Title="Nuevo tramo" Labels="PasosDelAlta" CurrentStep="alta.Paso" OnStepChange="CambiarPaso"
                    OnConfirm="DarDeAltaAsync" ConfirmLabel="Dar de alta" BusyLabel="Dando de alta…" Busy="enCurso">
                <WizardStep Number="1">
                    <div class="form__row">
                        <label class="form__label" for="alta-codigo">Código</label>
                        <input class="form__input" id="alta-codigo" @bind="alta.Codigo" placeholder="RN99990040"
                               aria-invalid="@Invalido("codigo")" aria-describedby="alta-codigo-error" />
                        <p class="form__error" id="alta-codigo-error">@Mensaje("codigo")</p>
                    </div>
                    <div class="form__row">
                        <label class="form__label" for="alta-superficie">Superficie</label>
                        <select class="form__input" id="alta-superficie" @bind="alta.Superficie"
                                aria-invalid="@Invalido("superficie")" aria-describedby="alta-superficie-error">
                            @foreach (var (valor, rotulo) in Superficies.Catalogo)
                            {
                                <option value="@valor">@rotulo</option>
                            }
                        </select>
                        <p class="form__error" id="alta-superficie-error">@Mensaje("superficie")</p>
                    </div>
                </WizardStep>
                <WizardStep Number="2">
                    <div class="form__row">
                        <label class="form__label" for="alta-origen">Progresiva de origen (km)</label>
                        <input class="form__input" id="alta-origen" type="number" step="0.001" @bind="alta.Origen"
                               aria-invalid="@Invalido("progresivaOrigenKm")" aria-describedby="alta-origen-error" />
                        <p class="form__error" id="alta-origen-error">@Mensaje("progresivaOrigenKm")</p>
                    </div>
                    <div class="form__row">
                        <label class="form__label" for="alta-destino">Progresiva de destino (km)</label>
                        <input class="form__input" id="alta-destino" type="number" step="0.001" @bind="alta.Destino"
                               aria-invalid="@Invalido("progresivaDestinoKm")" aria-describedby="alta-destino-error" />
                        <p class="form__error" id="alta-destino-error">@Mensaje("progresivaDestinoKm")</p>
                    </div>
                </WizardStep>
            </Wizard>
            @if (general is not null)
            {
                <p class="msg-state msg-state--error" role="alert">@general</p>
            }
            <div class="modal-form__pie">
                <button type="button" class="btn btn--secundario" data-accion="cerrar" disabled="@enCurso" @onclick="Cerrar">Cancelar</button>
            </div>
        </div>
    </div>
}

@* La modificación (historia HC-4): la superficie y las progresivas. El código no se corrige aquí. *@
@if (edicion is not null)
{
    <div class="modal-form" data-modal="edicion">
        <form class="modal-form__caja" role="dialog" aria-modal="true" aria-labelledby="edicion-titulo" @onsubmit="GuardarCambiosAsync">
            <h2 class="modal-form__titulo" id="edicion-titulo">Editar el tramo @edicion.Codigo</h2>
            <div class="form__row">
                <label class="form__label" for="edicion-superficie">Superficie</label>
                <select class="form__input" id="edicion-superficie" @bind="edicion.Superficie"
                        aria-invalid="@Invalido("superficie")" aria-describedby="edicion-superficie-error">
                    @foreach (var (valor, rotulo) in Superficies.Catalogo)
                    {
                        <option value="@valor">@rotulo</option>
                    }
                </select>
                <p class="form__error" id="edicion-superficie-error">@Mensaje("superficie")</p>
            </div>
            <div class="form__row">
                <label class="form__label" for="edicion-origen">Progresiva de origen (km)</label>
                <input class="form__input" id="edicion-origen" type="number" step="0.001" @bind="edicion.Origen"
                       aria-invalid="@Invalido("progresivaOrigenKm")" aria-describedby="edicion-origen-error" />
                <p class="form__error" id="edicion-origen-error">@Mensaje("progresivaOrigenKm")</p>
            </div>
            <div class="form__row">
                <label class="form__label" for="edicion-destino">Progresiva de destino (km)</label>
                <input class="form__input" id="edicion-destino" type="number" step="0.001" @bind="edicion.Destino"
                       aria-invalid="@Invalido("progresivaDestinoKm")" aria-describedby="edicion-destino-error" />
                <p class="form__error" id="edicion-destino-error">@Mensaje("progresivaDestinoKm")</p>
            </div>
            @if (general is not null)
            {
                <p class="msg-state msg-state--error" role="alert">@general</p>
            }
            <div class="modal-form__pie">
                <button type="button" class="btn btn--secundario" data-accion="cerrar" disabled="@enCurso" @onclick="Cerrar">Cancelar</button>
                <button type="submit" class="btn btn--primario" data-accion="guardar" disabled="@enCurso"
                        aria-busy="@(enCurso ? "true" : null)">@(enCurso ? "Guardando…" : "Guardar cambios")</button>
            </div>
        </form>
    </div>
}

<Dialog @ref="dialogo" />

@code {
    /// <summary>Los cuatro parámetros de la dirección, como llegaron (texto o nada).</summary>
    [Parameter] public string? Page { get; set; }
    [Parameter] public string? Size { get; set; }
    [Parameter] public string? Q { get; set; }
    [Parameter] public string? Orden { get; set; }

    private static readonly IReadOnlyList<string> PasosDelAlta = ["Código y superficie", "Progresivas"];

    /// <summary>Los datos que tienen campo en esta pantalla, con su nombre en el JSON de la API.</summary>
    private static readonly string[] Campos = ["codigo", "superficie", "progresivaOrigenKm", "progresivaDestinoKm"];

    /// <summary>Lo que la persona carga en el alta. Vive en la página, así que volver un paso no borra nada.</summary>
    private sealed class DatosDelAlta
    {
        public int Paso { get; set; } = 1;
        public string? Codigo { get; set; }
        public string Superficie { get; set; } = "";
        public decimal? Origen { get; set; }
        public decimal? Destino { get; set; }
    }

    private sealed class DatosDeLaEdicion
    {
        public Guid Id { get; init; }
        public string Codigo { get; init; } = "";
        public string Superficie { get; set; } = "";
        public decimal? Origen { get; set; }
        public decimal? Destino { get; set; }
    }

    private EstadoDeLaLista estado = EstadoDeLaLista.PorOmision;
    private PaginaDeTramosResponse? pagina;
    private DatosDelAlta? alta;
    private DatosDeLaEdicion? edicion;
    private Dialog dialogo = null!;
    private Guid? menuAbierto;
    private bool enCurso;
    private string? acuse;
    private string? errorDeBaja;
    private string? general;
    private Dictionary<string, string> mensajes = new(StringComparer.OrdinalIgnoreCase);

    private int Paginas => pagina is null || pagina.Total == 0 ? 1 : (pagina.Total + estado.Size - 1) / estado.Size;

    protected override async Task OnParametersSetAsync()
    {
        estado = EstadoDeLaLista.Desde(Page, Size, Q, Orden);
        await LeerAsync();
    }

    /// <summary>La lista se lee del servidor: al llegar y después de cada acción. Nunca se filtra la página recibida.</summary>
    private async Task LeerAsync() => pagina = await Api.PaginaAsync(estado);

    private string? Sentido(string columna) =>
        estado.Orden == columna ? "ascending" : estado.Orden == "-" + columna ? "descending" : null;

    private string Siguiente(string columna) => estado.Orden == columna ? "-" + columna : columna;

    private string? Mensaje(string campo) => mensajes.GetValueOrDefault(campo);

    private string? Invalido(string campo) => mensajes.ContainsKey(campo) ? "true" : null;

    private void Limpiar()
    {
        mensajes = new(StringComparer.OrdinalIgnoreCase);
        general = null;
        acuse = null;
        errorDeBaja = null;
        menuAbierto = null;
    }

    private void AbrirAlta()
    {
        Limpiar();
        alta = new DatosDelAlta();
    }

    private void AbrirEdicion(TramoResponse tramo)
    {
        Limpiar();
        edicion = new DatosDeLaEdicion
        {
            Id = tramo.Id,
            Codigo = tramo.Codigo ?? "sin código",
            Superficie = tramo.Superficie,
            Origen = tramo.ProgresivaOrigenKm,
            Destino = tramo.ProgresivaDestinoKm,
        };
    }

    private void Cerrar()
    {
        alta = null;
        edicion = null;
        mensajes = new(StringComparer.OrdinalIgnoreCase);
        general = null;
    }

    private void AlternarMenu(Guid id) => menuAbierto = menuAbierto == id ? null : id;

    /// <summary>El asistente pide cambiar de paso. Sin código no se avanza: es lo único que anticipa la pantalla.</summary>
    private void CambiarPaso(int paso)
    {
        if (alta is null)
            return;
        if (paso > alta.Paso && string.IsNullOrWhiteSpace(alta.Codigo))
        {
            mensajes["codigo"] = "Escriba el código del tramo.";
            return;
        }
        mensajes.Remove("codigo");
        alta.Paso = Math.Clamp(paso, 1, PasosDelAlta.Count);
    }

    private async Task DarDeAltaAsync()
    {
        if (alta is null)
            return;
        mensajes = new(StringComparer.OrdinalIgnoreCase);
        general = null;
        enCurso = true;

        var pedido = new AltaDeTramoRequest(alta.Codigo, Vacio(alta.Superficie), alta.Origen, alta.Destino);
        var resultado = await Api.AltaAsync(pedido);
        enCurso = false;

        if (resultado is ResultadoDelEnvio.Hecho hecho)
        {
            // El servidor dijo que sí: recién ahora hay acuse. El código del acuse es el que guardó el servidor
            // (se lee en la ubicación que devolvió), y la lista se vuelve a leer.
            alta = null;
            var guardado = hecho.Ubicacion is { } ubicacion && Guid.TryParse(ubicacion.Segments[^1], out var id)
                ? (await Api.ObtenerAsync(id)).Tramo
                : null;
            acuse = guardado?.Codigo is { } codigo ? $"Tramo {codigo} guardado." : "Tramo guardado.";
            await LeerAsync();
            return;
        }

        MostrarRechazo(resultado);
        // El mensaje queda en el paso de su campo: el asistente vuelve a ese paso, con todo lo escrito.
        if (mensajes.ContainsKey("codigo") || mensajes.ContainsKey("superficie"))
            alta.Paso = 1;
        else if (mensajes.Count > 0)
            alta.Paso = 2;
    }

    private async Task GuardarCambiosAsync()
    {
        if (edicion is null)
            return;
        mensajes = new(StringComparer.OrdinalIgnoreCase);
        general = null;
        enCurso = true;

        var pedido = new ModificacionDeTramoRequest(Vacio(edicion.Superficie), edicion.Origen, edicion.Destino);
        var resultado = await Api.ModificarAsync(edicion.Id, pedido);
        enCurso = false;

        if (resultado is ResultadoDelEnvio.Hecho)
        {
            acuse = $"Tramo {edicion.Codigo} actualizado.";
            edicion = null;
            await LeerAsync();
            return;
        }

        MostrarRechazo(resultado);
    }

    private async Task DarDeBajaAsync(TramoResponse tramo)
    {
        Limpiar();
        var nombre = tramo.Codigo ?? "sin código";

        // La guarda nombra lo que se borra, y el verbo del botón es el del acto.
        var confirmo = await dialogo.ConfirmAsync(new ConfirmationRequest(
            $"¿Dar de baja el tramo {nombre}?",
            "El tramo deja de estar en la red. No se puede deshacer.",
            "Dar de baja"));
        if (!confirmo)
            return;

        enCurso = true;
        var resultado = await Api.DarDeBajaAsync(tramo.Id);
        enCurso = false;

        switch (resultado)
        {
            case ResultadoDelEnvio.Hecho:
                acuse = $"Tramo {nombre} dado de baja.";
                break;
            case ResultadoDelEnvio.Rechazado { Rechazo: var rechazo }:
                errorDeBaja = $"No se dio de baja: {rechazo.Mensaje}";
                break;
            default:
                errorDeBaja = "No se dio de baja: el servidor no respondió. El tramo sigue en la lista.";
                break;
        }
        await LeerAsync();
    }

    /// <summary>Cada mensaje del servidor va al campo que nombra; si no nombra ninguno, va abajo, en el modal.</summary>
    private void MostrarRechazo(ResultadoDelEnvio resultado)
    {
        if (resultado is ResultadoDelEnvio.Rechazado { Rechazo: var rechazo })
        {
            foreach (var (campo, textos) in rechazo.PorCampo)
            {
                if (Campos.Contains(campo, StringComparer.OrdinalIgnoreCase))
                    mensajes[campo] = string.Join(" ", textos);
                else
                    general = rechazo.Mensaje;   // un dato que esta pantalla no tiene: el mensaje va abajo
            }
            if (rechazo.PorCampo.Count == 0)
                general = rechazo.Mensaje;
        }
        else
        {
            general = "No se pudo guardar: el servidor no respondió. Lo escrito sigue aquí; pruebe de nuevo.";
        }
    }

    private static string? Vacio(string texto) => string.IsNullOrEmpty(texto) ? null : texto;
}
```

Tres cosas de la grilla se leen en el marcado. La barra de herramientas tiene un buscador que es un formulario `GET`: buscar es ir a otra dirección (`tramos?q=…`), así que el filtro queda en la dirección y vuelve a la página 1 ([T-N4.3.4](#t-n4-3-4)). La tabla dibuja una fila por tramo con «ver» y «editar» como íconos y la baja aparte, en el menú «⋮»; por qué así es de [T-N4.4.6](#t-n4-4-6). La tabla va dentro de un `div class="table-wrap"`, que la hoja del panel declara con `overflow-x: auto` (`src/EJ-N4.20.Tramos.Panel/wwwroot/css/panel.css:L172`): en una pantalla angosta, la que se desplaza de costado es la tabla, no la página entera. Cómo se ve en una pantalla angosta no se probó (SIN VERIFICAR). Y antes de la tabla hay cuatro salidas distintas: sin respuesta, sin tramos, sin coincidencias y una página que no existe.

La lista se pide a la API, que se la pide al caso de lectura. El puerto, en Application, y el pedido de una página, completos (se escriben a mano):

```csharp
// src/EJ-N4.20.Tramos.Application/Lectura/IConsultaDeTramos.cs
namespace Tramos.Application.Lectura;

/// <summary>
/// El puerto de la consulta de los tramos de una ruta. Devuelve ya el modelo de lectura: quien lo implementa
/// puede armarlo en la consulta misma (proyección), sin cargar entidades.
/// </summary>
public interface IConsultaDeTramos
{
    Task<IReadOnlyList<TramoDto>> DeLaRutaAsync(string ruta, CancellationToken ct = default);

    /// <summary>
    /// Una página de la lista de todos los tramos, filtrada, ordenada y cortada en la base: la pantalla recibe
    /// sólo los tramos de esa página y el total, nunca la lista entera para filtrarla ella.
    /// </summary>
    Task<PaginaDeTramos> PaginaAsync(ConsultaDeLaLista consulta, CancellationToken ct = default);
}
```

```csharp
// src/EJ-N4.20.Tramos.Application/Lectura/ListaDeTramos.cs
namespace Tramos.Application.Lectura;

/// <summary>Por qué columna se ordena la lista de tramos, y en qué sentido.</summary>
public enum OrdenDeTramos
{
    CodigoAscendente,
    CodigoDescendente,
    OrigenAscendente,
    OrigenDescendente,
}

/// <summary>
/// El pedido de una página de la lista: el texto que se busca en el código (o nada), el orden, el número de página
/// (desde 1) y su tamaño. Quien lo arma ya convirtió y acotó los valores.
/// </summary>
public record ConsultaDeLaLista(string? Texto, OrdenDeTramos Orden, int Pagina, int Tamano);

/// <summary>Una página de la lista: sus tramos y cuántos hay en total con ese filtro (para el paginador).</summary>
public record PaginaDeTramos(IReadOnlyList<TramoDto> Tramos, int Total);
```

La implementación, en Infrastructure, completa (se escribe a mano). `DeLaRutaAsync` viene de EJ-N3.16; lo nuevo es `PaginaAsync`:

```csharp
// src/EJ-N4.20.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeTramos.cs
using Microsoft.EntityFrameworkCore;
using Tramos.Application.Lectura;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence.Configurations;

namespace Tramos.Infrastructure.Persistence.Consultas;

/// <summary>
/// Los tramos de una ruta, proyectados: el Select arma el modelo de lectura en la consulta, así que la base
/// devuelve sólo esas columnas y ninguna entidad llega a existir (no hay nada que seguir ni que devolver por error).
/// </summary>
public class ConsultaDeTramos : IConsultaDeTramos
{
    private readonly TramosDbContext _context;

    public ConsultaDeTramos(TramosDbContext context) => _context = context;

    public async Task<IReadOnlyList<TramoDto>> DeLaRutaAsync(string ruta, CancellationToken ct = default)
    {
        // El diccionario de datos: los códigos se guardan sin espacios y en mayúsculas, así que se buscan igual.
        // Sin esta línea, «rn9999» da una lista vacía aunque el alta lo haya aceptado y guardado como RN9999.
        var codigo = ruta.Trim().ToUpperInvariant();

        return await _context.Tramos
            .Where(t => EF.Property<string?>(t, TramoConfiguration.RutaCodigo) == codigo)
            .OrderBy(t => t.ProgresivaOrigenKm)
            .Select(t => new TramoDto(
                t.Id,
                t.Codigo == null ? null : t.Codigo.Valor,
                t.Superficie,
                t.ProgresivaOrigenKm,
                t.ProgresivaDestinoKm))
            .ToListAsync(ct);
    }

    public async Task<PaginaDeTramos> PaginaAsync(ConsultaDeLaLista consulta, CancellationToken ct = default)
    {
        IQueryable<Tramo> tramos = _context.Tramos;

        // El filtro: el texto dentro del código, sin espacios y en mayúsculas, como se guardan los códigos.
        // El código es un objeto de valor con conversión (se guarda su texto), y EF Core no traduce a SQL una búsqueda
        // dentro de él (t.Codigo.Valor.Contains): esa única condición va escrita en SQL, con el texto como parámetro.
        if (!string.IsNullOrWhiteSpace(consulta.Texto))
        {
            var patron = "%" + Escapar(consulta.Texto.Trim().ToUpperInvariant()) + "%";
            tramos = _context.Tramos.FromSql($"""SELECT * FROM "Tramos" WHERE "Codigo" LIKE {patron}""");
        }

        var total = await tramos.CountAsync(ct);

        // El orden, con el Id al final para que dos tramos iguales en la columna elegida no cambien de página.
        var ordenados = consulta.Orden switch
        {
            OrdenDeTramos.CodigoDescendente => tramos.OrderByDescending(t => t.Codigo),
            OrdenDeTramos.OrigenAscendente => tramos.OrderBy(t => t.ProgresivaOrigenKm),
            OrdenDeTramos.OrigenDescendente => tramos.OrderByDescending(t => t.ProgresivaOrigenKm),
            _ => tramos.OrderBy(t => t.Codigo),
        };

        var pagina = await ordenados
            .ThenBy(t => t.Id)
            .Skip((consulta.Pagina - 1) * consulta.Tamano)
            .Take(consulta.Tamano)
            .Select(t => new TramoDto(
                t.Id,
                t.Codigo == null ? null : t.Codigo.Valor,
                t.Superficie,
                t.ProgresivaOrigenKm,
                t.ProgresivaDestinoKm))
            .ToListAsync(ct);

        return new PaginaDeTramos(pagina, total);
    }

    /// <summary>En LIKE, «%» y «_» son comodines y «\» los escapa: el texto de la persona se busca tal cual.</summary>
    private static string Escapar(string texto) =>
        texto.Replace(@"\", @"\\").Replace("%", @"\%").Replace("_", @"\_");
}
```

El filtro, en el SQL que mandó EF Core a PostgreSQL. La consulta escrita con `FromSql` queda como subconsulta, y el resto (el orden, el corte) se compone encima, como describe Microsoft: «EF Core will treat your SQL as a subquery and compose over it in the database» (`EF-SQL`, «Composing with LINQ»). El texto viaja como parámetro (`SALIDA.md`, paso 5):

```text
 SQL> SELECT t."Id", t."Codigo", t."Superficie", t."ProgresivaOrigenKm", t."ProgresivaDestinoKm"
      FROM (
          SELECT * FROM "Tramos" WHERE "Codigo" LIKE @p0
      ) AS t
      ORDER BY t."Codigo", t."Id"
      LIMIT @p2 OFFSET @p1
      p0 = '%RN9998002%'
      @p2 = 10
      @p1 = 0
 Total 1; en la página: RN99980020
```

En `LIKE`, el operador de SQL que compara un texto con un patrón, `%` y `_` son comodines; `Escapar` los convierte en texto, y buscar `%` da 0 tramos (`p0 = '%\%%'`, mismo paso). Los dos vacíos, como los dibuja bUnit con una API falsa (paso 4):

```text
  Passed Los_dos_vacios_no_son_el_mismo_estado [2 ms]
  Standard Output Messages:
   <p class="msg-state" data-vacio="sin-datos">Todavía no hay tramos. Dé de alta el primero con «Nuevo tramo».</p>
   <p class="msg-state" data-vacio="sin-coincidencias">Ningún tramo tiene «ZZ» en el código. <a href="tramos?page=1&amp;size=10&amp;orden=codigo">Quitar el filtro</a></p>
```

Contra la API de verdad (paso 8), el filtro lo aplica la API: con `rn9998001` en la dirección (`q`), «1 tramo · página 1 de 1: RN99980010» (`PanelConApiTests.cs`). Y el panel, pedido con `curl` (paso 10), manda la página ya dibujada: con `/tramos?q=zz`, «0 tramos · página 1 de 1» y «Ningún tramo tiene «zz» en el código. Quitar el filtro». Las pruebas están en `tests/EJ-N4.20.Tramos.Panel.Tests/AbmDeTramosTests.cs` y, con base, en `tests/EJ-N4.20.Tramos.Infrastructure.Tests/ConBase/PaginaDeTramosTests.cs`.

**La falla provocada 3 de EJ-N4.20: el filtro escrito en LINQ sobre el objeto de valor.** La línea de `FromSql` se cambia por la que parece natural:

```diff
-            tramos = _context.Tramos.FromSql($"""SELECT * FROM "Tramos" WHERE "Codigo" LIKE {patron}""");
+            tramos = _context.Tramos.Where(t => t.Codigo!.Valor.Contains(consulta.Texto.Trim().ToUpperInvariant()));
```

Con el cambio hecho, dentro del SDK (ver «Cómo se corre» en la [apertura](#u-n4-3)):

```bash
dotnet test tests/EJ-N4.20.Tramos.Infrastructure.Tests/EJ-N4.20.Tramos.Infrastructure.Tests.csproj --filter FullyQualifiedName~PaginaDeTramosTests --logger console\;verbosity=detailed
```

Compila. Al correr contra la base, EF Core no puede traducirla, y fallan las tres pruebas que filtran (paso 13, `rc=1`):

```text
  Failed El_filtro_busca_dentro_del_codigo_en_la_base_y_sin_importar_mayusculas [2 s]
  Error Message:
   System.InvalidOperationException : The LINQ expression 'DbSet<Tramo>()
    .Where(t => t.Codigo.Valor.Contains(@ToUpperInvariant))' could not be translated. Either rewrite the query in a form that can be translated, or switch to client evaluation explicitly by inserting a call to 'AsEnumerable', 'AsAsyncEnumerable', 'ToList', or 'ToListAsync'. See https://go.microsoft.com/fwlink/?linkid=2101038 for more information.
  …
Total tests: 5
Passed: 2
Failed: 3
```

El mensaje sugiere traer los tramos a la memoria (`ToList`) y filtrar ahí. Sería volver al filtro de EJ-N4.5: con la lista paginada, la base mandaría todos los tramos para quedarse con diez. La salida que eligió el ejemplo es la otra que el mensaje ofrece, «rewrite the query»: una sola condición en SQL, con parámetro, y el resto en LINQ.

Cómo se provoca y cómo se deshace (`SALIDA.md`, paso 18): `cp` guarda el archivo antes del cambio y lo devuelve después; el `diff` sin salida y las 5 pruebas en verde lo confirman.

```bash
cp src/EJ-N4.20.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeTramos.cs /tmp/ConsultaDeTramos.cs.orig
sed -i 's#_context.Tramos.FromSql(.*LIKE {patron}""");#_context.Tramos.Where(t => t.Codigo!.Valor.Contains(consulta.Texto.Trim().ToUpperInvariant()));#' src/EJ-N4.20.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeTramos.cs
dotnet test tests/EJ-N4.20.Tramos.Infrastructure.Tests/EJ-N4.20.Tramos.Infrastructure.Tests.csproj --filter FullyQualifiedName~PaginaDeTramosTests   # rc 1: 3 de 5 en rojo
cp /tmp/ConsultaDeTramos.cs.orig src/EJ-N4.20.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeTramos.cs
diff -u /tmp/ConsultaDeTramos.cs.orig src/EJ-N4.20.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeTramos.cs   # rc 0
dotnet test tests/EJ-N4.20.Tramos.Infrastructure.Tests/EJ-N4.20.Tramos.Infrastructure.Tests.csproj --filter FullyQualifiedName~PaginaDeTramosTests   # rc 0: 5 de 5
```

#### 5. Preguntas guía

- ¿Qué estado muestra la grilla cuando el filtro no encuentra nada, y qué acción ofrece? ¿Y cuando no hay ningún tramo cargado?
  - *Pista:* [T-N4.3.2, parte 2](#t-n4-3-2), segundo bloque; los dos vacíos dibujados, en la parte 4 (paso 4).
- ¿Qué se pierde si el filtro corre en la pantalla sobre la página recibida? Probalo con 23 tramos, páginas de 10 y un código que está en la página 3.
  - *Pista:* [T-N4.3.2, parte 2](#t-n4-3-2), tercer bloque; los 23 tramos son los de `sembrar.sql` y su página 3, la del paso 10 en [T-N4.3.4, parte 4](#t-n4-3-4) (sus filas no son las que deja `sembrar.sql` en el paso 5: en medio están el alta y la baja del paso 8). Ningún ejemplo corre el filtro en memoria sobre una página: se responde con esas dos corridas.
- Un compañero filtra con `FromSqlRaw($"… LIKE '%{texto}%'")`: ¿qué escribe una persona en el buscador para romperlo, y qué cambia `FromSql`?
  - *Pista:* el «Qué no es» del tercer bloque de la [parte 2](#t-n4-3-2) y la cita de `EF-SQL`; en la parte 4, el SQL del paso 5.
- ¿Por qué la consulta ordena también por `Id`?
  - *Pista:* el comentario que precede a `.ThenBy(t => t.Id)` en `ConsultaDeTramos.cs`, [T-N4.3.2, parte 4](#t-n4-3-2).
- ¿Cuándo no aplica? Cuando la colección es corta y llega entera: la lista de bacheos de EJ-N4.11 no tiene filtro ni páginas, y un filtro en memoria como el de EJ-N4.5 alcanza mientras la lista entera llegue a la pantalla.
  - *Pista:* la fila E2 de la [parte 3](#t-n4-3-2) y el tercer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «No hay datos» tanto si no hay tramos como si la búsqueda no encontró ninguno | «Todavía no hay tramos. Dé de alta el primero…» frente a «Ningún tramo tiene «ZZ» en el código. Quitar el filtro» |
| La pantalla recibe la lista entera y filtra en memoria, con la lista paginada | La base filtra y corta; la pantalla recibe la página y el total |
| El texto de la persona pegado en el SQL | `FromSql` con el texto como parámetro, y los comodines escapados |
| La lista vacía cuando la API no respondió | «No se pudo leer la lista de tramos: el servidor no respondió. Reintentar» |

**Antipatrones.** Un solo mensaje para los dos vacíos; filtrar la página recibida; resolver «could not be translated» con `ToList()` antes del `Where`; armar el SQL con interpolación en `FromSqlRaw`; ordenar por una columna que se repite sin un desempate.

**Puntos clave.**
- La grilla muestra y filtra; no carga ni corrige.
- Sin datos y sin coincidencias son dos estados, con dos acciones.
- El filtro lo resuelve la base, con el texto como parámetro.
- Si EF Core no traduce una condición, se escribe esa condición en SQL y el resto sigue en LINQ.

#### 7. Anexo

Plantilla comentada de la lista de un ABM:

| Parte | Pregunta que la completa |
| --- | --- |
| La cabecera | ¿Cuál es la acción primaria de la pantalla («Nuevo tramo»)? |
| El rótulo con la cuenta | ¿Cuántos hay con este filtro, y en qué página estoy? |
| La barra | ¿Qué se busca y en qué dato? ¿Qué tamaños de página hay? ¿Buscar cambia la dirección? |
| La tabla | ¿Qué columnas ve la persona, con qué palabras (la del catálogo para la persona, no la de la API)? ¿Qué columnas ordenan? |
| Las acciones de la fila | ¿Qué consulta, qué corrige y qué borra, y dónde está cada una? ([T-N4.4.6](#t-n4-4-6)) |
| Los estados | ¿Qué dice sin respuesta, sin datos, sin coincidencias y con una página que no existe? |
| La consulta | ¿Quién filtra y corta? ¿Con qué parámetros? ¿Hay un desempate en el orden? |

**Lista de verificación.**
- [ ] Sin datos y sin coincidencias muestran textos y acciones distintos (prueba del panel).
- [ ] El filtro viaja a la API y la base lo resuelve: la prueba con base muestra el SQL con el parámetro.
- [ ] Un `%` en el buscador se busca como texto.
- [ ] Si la API no responde, la lista lo dice y ofrece reintentar.

**Fuentes.** Microsoft Learn, *SQL Queries - EF Core* (`EF-SQL`), actualizada el 2026-11-04: https://learn.microsoft.com/en-us/ef/core/querying/sql-queries (consultada el 2026-12-09). Lab-E2E.WebBlazor (público), `src/MovilidadUrbana.Web/Components/Shared/Grid.razor` y `Components/Pages/Localidades.razor.cs`, en `1f02f40`. Repositorio de guías: `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md`, corrida del 2026-12-09.

<a id="t-n4-3-3"></a>
### T-N4.3.3 Dónde vive la regla

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C4, C5 · Ejemplos: EJ-N4.11 (AC, ver [T-N4.3.1](#t-n4-3-1); aquí, el dominio y el caso de uso del bacheo, con la falla provocada 1); EJ-N4.20 (AC, ver la [apertura](#u-n4-3); aquí, la modificación y la baja); EJ-N4.12 (AC, se construye con [U-N4.5](#u-n4-5))

#### 1. Resumen ejecutivo

**Qué se aprende.** A ubicar cada regla del alta del bacheo y de la modificación y la baja del tramo en el centro (el dominio y el caso de uso), de modo que el panel y la API la cumplan sin que ninguno la repita, y a comprobarlo con una prueba que no pasa por la pantalla.

**Qué se necesita.** El caso de uso y su prueba sin base ([U-N1.5](#u-n1-5)<!-- etapa 6 -->), la entidad con sus reglas ([U-N1.4](#u-n1-4)<!-- etapa 6 -->), el controlador ([T-N3.1.2](#t-n3-1-2)<!-- etapa 6 -->) y el formulario de [T-N4.3.1](#t-n4-3-1).

El formulario de [T-N4.3.1](#t-n4-3-1) no rechaza un área de cero; aun así, nadie puede guardar un bacheo con área cero, ni desde el panel ni llamando a la API con otro programa. Eso es lo que enseña esta sección: dónde se escribe una regla para que valga para toda vía de carga. El Plan de Trabajo de la PPS lo pone como estructura del proyecto: «reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla, compartidas por panel y API»<!-- etapa 6: PC:L230 -->. La sección recorre el camino de un rechazo, del dominio a la pantalla, y muestra qué pasa cuando una regla falta en el centro: la API la deja pasar, aunque el formulario no haya cambiado.

#### 2. Definición

**¿Dónde se escribe la regla del catálogo del bacheo para que la cumplan panel y API?**

**Respuesta: en el centro: en la entidad del dominio, si la regla dice cuándo un bacheo puede existir, y en el caso de uso, si dice cuándo se puede hacer el alta; el panel y la API llegan los dos ahí.**

Resuelve que la regla se escriba una vez. En el bacheo, la entidad (`Bacheo.Crear`) decide que la progresiva caiga dentro del tramo, que el área sea mayor que cero, las precisiones del diccionario (progresiva 9,3; área 7,2) y que el estado nazca detectado, el valor del catálogo de estado; el caso de uso (`AltaDeBacheoHandler`) decide que el tramo exista. La superficie del tramo, el otro catálogo del caso, la controla dos veces: el contrato de la API rechaza la palabra que no está en el catálogo (400), y la entidad rechaza el valor que no está en la enumeración, para quien llegue sin pasar por la API. La guía de UX de Lab-Documentos lo dice del flujo de usuario: «Un flujo describe cómo se opera una regla; no la establece» (`DOC-UX`<!-- etapa 6: DOC-UX:L57 -->, en `19fa5b9`); la pantalla, lo mismo. **Qué no es:** la validación del formulario, que sólo anticipa lo que el centro decide. Si se repite en la pantalla, hay dos copias; si sólo está en la pantalla, la API no la tiene.

**¿Qué hace la entidad cuando una corrección rompe una de sus reglas a mitad de camino?**

**Respuesta: nada: revisa todas las reglas antes de cambiar un solo dato, y si una falla, el tramo queda como estaba.**

Resuelve que una modificación rechazada no deje el tramo a medias. `Tramo.Modificar` llama a la misma revisión que `Tramo.Crear` (`Validar`) y recién después asigna; el caso de uso no confirma nada si la entidad lanza su excepción. **Qué no es:** asignar y deshacer. Si la superficie se cambiara antes de revisar las progresivas, un rechazo en el destino dejaría la superficie nueva en un objeto que la unidad de trabajo podría confirmar después.

**¿Qué regla decide si un tramo se puede dar de baja?**

**Respuesta: una del diccionario: «Un tramo con bacheos no se puede borrar» (`Caso-De-Estudio.md` §4.4), que el caso de uso de la baja pregunta al repositorio antes de borrar, y que la base cumple también, como segunda defensa.**

Resuelve que la baja no deje bacheos colgando de un tramo que ya no existe. La baja física es del ejemplo<!-- etapa 6: ART:L896 -->: la matriz del caso no la fija, ni dice quién puede hacerla (`Caso-De-Estudio.md` §6). **Qué no es:** la baja lógica. En EJ-N4.20 la baja borra la fila; la baja lógica, en que el tramo queda en la base y sale de las consultas, es otra decisión del caso, con su fecha y su autor, y se enseña en [T-N2.5.2](#t-n2-5-2)<!-- etapa 6 -->. Tampoco es ocultar el botón: quién puede dar de baja lo decide la API, y la vista por nivel sólo lo refleja (EJ-N4.12, [U-N4.5](#u-n4-5)).

Cómo sabe el panel a qué campo corresponde un rechazo es de [T-N4.2.3](#t-n4-2-3): el rechazo lo dice. Aquí se ve de dónde sale ese dato: la excepción del dominio lo lleva, y el controlador lo publica.

```mermaid
flowchart LR
  P["Panel<br/>FormularioDeBacheo"] -->|"POST /api/bacheos"| C["API<br/>BacheosController"]
  C -->|"400: falta un dato<br/>(contrato)"| P
  C --> H["Application<br/>AltaDeBacheoHandler<br/>¿existe el tramo?"]
  H --> D["Domain<br/>Bacheo.Crear<br/>progresiva, área, precisión"]
  D -->|"DomainException<br/>(mensaje y dato)"| C
  H -->|"DomainException<br/>(dato: tramo)"| C
  C -->|"422 con detail y dato"| P
  X["Otro programa<br/>sin panel"] -->|"POST /api/bacheos"| C
```

El artefacto que deja la sección, las reglas en el centro con su prueba sin pantalla, es el que usa la pregunta siguiente: si la lista la corta la base, ¿dónde queda la página que se está mirando para que sobreviva a recargar? ([T-N4.3.4](#t-n4-3-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las reglas del alta y de la modificación del tramo (HC-2, HC-4) están en `Tramo` y en `AltaDeTramoHandler`; la baja, en `DarDeBajaTramoHandler` | C4: la superficie, en el contrato (400) y en la entidad. Fuera del diccionario: el código, la ruta y las progresivas, 422 |
| E2 | Las reglas del bacheo (HC-5) están en `Bacheo` y en `AltaDeBacheoHandler`; el panel no tiene ninguna | Fuera del diccionario: el tramo que no existe y la progresiva fuera del tramo, 422 con su dato |
| E3 | Fuera del compromiso: QGIS escribe en la base sin pasar por la API; para esa vía, las reglas que la base tiene (claves foráneas, restricciones) son la única defensa ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->) | Bloques 1 y 2 |
| E4 | Las pruebas del centro corren sin base ni pantalla en cualquier computadora | — |
| E5 | Fuera del compromiso: la captura sin señal manda a la misma API, y el centro decide igual (guía 7) | C2: cliente MAUI |
| E6, E7 | No aplica: E6 es revisión en oficina; en E7 la regla todavía es un criterio de la historia | — |

En C1, B y C difieren en el camino, no en el lugar de la regla. Con C, la tabla «dónde se valida cada dato» del anexo entra a la especificación, y el agente no la da por cumplida sin la prueba de la API que rompe cada regla.

#### 4. Ejemplos concretos

**EJ-N4.11 (AC, ver [T-N4.3.1](#t-n4-3-1)): las reglas del bacheo en el centro.** La excepción del dominio lleva, además del mensaje, el dato que rompió la regla. Es el mismo archivo en EJ-N4.11 y en EJ-N4.20 (comparados con `diff`, 2026-12-09); completo, se escribe a mano:

```csharp
// src/EJ-N4.11.Tramos.Domain/DomainException.cs (igual en EJ-N4.20)
namespace Tramos.Domain;

/// <summary>
/// Se lanza cuando una operación violaría una regla del dominio o del caso de uso.
/// Dato nombra el dato que rompió la regla (por ejemplo, «ProgresivaKm»), cuando la regla es de un solo dato:
/// así quien muestra el rechazo puede ponerlo al lado de ese dato. Si la regla no es de un dato, queda en null.
/// </summary>
public class DomainException : Exception
{
    public DomainException(string message, string? dato = null) : base(message) => Dato = dato;

    /// <summary>El nombre del dato que rompió la regla, como se llama en la entidad; null si la regla no es de un dato.</summary>
    public string? Dato { get; }
}
```

La entidad, completa (se escribe a mano). EJ-N4.20 parte del bacheo de la cadena, que no revisa las precisiones; EJ-N4.11 se las suma:

```csharp
// src/EJ-N4.11.Tramos.Domain/Bacheo.cs
namespace Tramos.Domain;

/// <summary>
/// Un bacheo (un daño del pavimento registrado en el inventario) en un punto de un tramo.
/// Es el primero de los elementos que «cuelgan del tramo». Diccionario de datos v1 del caso, fila «Bacheo»:
/// progresiva dentro del tramo y con precisión 9,3; área mayor que cero y con precisión 7,2; y nace detectado.
/// </summary>
public class Bacheo
{
    public Guid Id { get; private set; }

    /// <summary>El tramo al que pertenece: el dato que guarda la base (clave foránea).</summary>
    public Guid TramoId { get; private set; }

    /// <summary>
    /// El mismo tramo, como objeto (navegación). Puede estar en null aunque TramoId tenga valor:
    /// EF Core no lo trae si la consulta no lo pide.
    /// </summary>
    public Tramo? Tramo { get; private set; }

    /// <summary>Dónde está, en kilómetros desde el inicio de la ruta.</summary>
    public decimal ProgresivaKm { get; private set; }

    /// <summary>Superficie del daño, en metros cuadrados.</summary>
    public decimal AreaM2 { get; private set; }

    public EstadoDeBacheo Estado { get; private set; }

    /// <summary>El área más grande que admite el diccionario de datos v1: precisión 7,2, hasta 99.999,99 m².</summary>
    public const decimal AreaMaximaM2 = 99_999.99m;

    /// <summary>Los decimales del área: dos (diccionario de datos v1).</summary>
    public const int DecimalesDelArea = 2;

    // Constructor privado: un bacheo se crea con Crear, que hace cumplir las reglas.
    private Bacheo() { }

    /// <summary>
    /// Crea un bacheo sobre un tramo. Estas reglas valen para toda vía de carga: el panel, la API o una prueba.
    /// Cada rechazo nombra su dato, para que quien lo muestre lo ponga al lado de ese dato.
    /// </summary>
    public static Bacheo Crear(Tramo tramo, decimal progresivaKm, decimal areaM2)
    {
        ArgumentNullException.ThrowIfNull(tramo);

        // La misma precisión que la progresiva del tramo: hasta 999999.999 km, con tres decimales.
        if (progresivaKm > Tramo.ProgresivaMaximaKm)
            throw new DomainException("La progresiva del bacheo no puede pasar de 999999.999 km.", nameof(ProgresivaKm));
        if (decimal.Round(progresivaKm, Tramo.DecimalesDeLaProgresiva) != progresivaKm)
            throw new DomainException("La progresiva del bacheo admite hasta tres decimales: un metro.", nameof(ProgresivaKm));

        if (progresivaKm < tramo.ProgresivaOrigenKm || progresivaKm > tramo.ProgresivaDestinoKm)
            throw new DomainException(
                $"El bacheo tiene que estar dentro del tramo: entre {tramo.ProgresivaOrigenKm} y {tramo.ProgresivaDestinoKm} km.",
                nameof(ProgresivaKm));

        ValidarArea(areaM2);

        return new Bacheo
        {
            Id = Guid.NewGuid(),
            TramoId = tramo.Id,
            Tramo = tramo,
            ProgresivaKm = progresivaKm,
            AreaM2 = areaM2,
            Estado = EstadoDeBacheo.Detectado,
        };
    }

    public void CorregirArea(decimal areaM2)
    {
        ValidarArea(areaM2);
        AreaM2 = areaM2;
    }

    public void MarcarReparado()
    {
        if (Estado == EstadoDeBacheo.Reparado)
            throw new DomainException("El bacheo ya está reparado.", nameof(Estado));
        Estado = EstadoDeBacheo.Reparado;
    }

    /// <summary>
    /// El área: mayor que cero y con la precisión 7,2 del diccionario. Sin las dos últimas reglas, la base
    /// guarda 1.234 como 1.23 sin avisar y rechaza 100000 con un error que la API devolvería como 500.
    /// </summary>
    private static void ValidarArea(decimal areaM2)
    {
        if (areaM2 <= 0)
            throw new DomainException("El área del bacheo tiene que ser mayor que cero.", nameof(AreaM2));
        if (areaM2 > AreaMaximaM2)
            throw new DomainException("El área del bacheo no puede pasar de 99999.99 m².", nameof(AreaM2));
        if (decimal.Round(areaM2, DecimalesDelArea) != areaM2)
            throw new DomainException("El área del bacheo admite hasta dos decimales.", nameof(AreaM2));
    }
}
```

El caso de uso del alta, con su command, completos (se escriben a mano). El código del tramo pasa por las reglas de `CodigoDeTramo` (sin espacios, en mayúsculas, con su formato), y el rechazo de esas reglas se reenvía con el dato del pedido, `Tramo`, que es donde la persona lo escribió:

```csharp
// src/EJ-N4.11.Tramos.Application/AltaDeBacheo/AltaDeBacheoCommand.cs
namespace Tramos.Application.AltaDeBacheo;

/// <summary>
/// Lo que la persona de carga quiere hacer: registrar un bacheo sobre un tramo que ya existe (historia HC-5).
/// El tramo va por su código, como lo lee la persona; el estado no se informa: todo bacheo nace detectado.
/// </summary>
public record AltaDeBacheoCommand(
    string Tramo,
    decimal ProgresivaKm,
    decimal AreaM2);
```

```csharp
// src/EJ-N4.11.Tramos.Application/AltaDeBacheo/AltaDeBacheoHandler.cs
using Tramos.Domain;

namespace Tramos.Application.AltaDeBacheo;

/// <summary>
/// El caso de uso del alta de un bacheo (escenario E2). Las reglas del bacheo (dentro del tramo, área mayor
/// que cero, precisiones) están en Bacheo.Crear; aquí va la del alta: el tramo tiene que existir.
/// El panel y la API llegan los dos aquí: ninguno decide estas reglas por su cuenta.
/// </summary>
public class AltaDeBacheoHandler
{
    /// <summary>El dato que nombran los rechazos del tramo, como se llama en el pedido.</summary>
    public const string DatoTramo = "Tramo";

    private readonly ITramoRepository _tramos;
    private readonly IBacheoRepository _bacheos;
    private readonly IUnidadDeTrabajo _unidadDeTrabajo;

    public AltaDeBacheoHandler(ITramoRepository tramos, IBacheoRepository bacheos, IUnidadDeTrabajo unidadDeTrabajo)
    {
        _tramos = tramos;
        _bacheos = bacheos;
        _unidadDeTrabajo = unidadDeTrabajo;
    }

    public async Task<Guid> Handle(AltaDeBacheoCommand command, CancellationToken ct = default)
    {
        // El código del tramo con las reglas del diccionario (sin espacios, en mayúsculas, con su formato).
        // El rechazo del formato se reenvía con el dato del pedido, «Tramo», que es donde la persona lo escribió.
        CodigoDeTramo codigo;
        try
        {
            codigo = CodigoDeTramo.Crear(command.Tramo);
        }
        catch (DomainException ex)
        {
            throw new DomainException(ex.Message, DatoTramo);
        }

        // Regla del alta: el tramo tiene que existir. Se le pregunta al puerto, no a la base.
        var tramo = await _tramos.GetByCodigoAsync(codigo, ct)
            ?? throw new DomainException($"No existe el tramo {codigo}.", DatoTramo);

        var bacheo = Bacheo.Crear(tramo, command.ProgresivaKm, command.AreaM2);
        await _bacheos.AddAsync(bacheo, ct);

        // Todas las reglas pasaron: el caso de uso confirma el alta, una sola vez.
        await _unidadDeTrabajo.ConfirmarAsync(ct);
        return bacheo.Id;
    }
}
```

El controlador traduce el contrato al command y el rechazo a un 422; no tiene ninguna regla (completo, se escribe a mano):

```csharp
// src/EJ-N4.11.Tramos.WebAPI/Controllers/BacheosController.cs
using System.Text.Json;
using Microsoft.AspNetCore.Mvc;
using Tramos.Application.AltaDeBacheo;
using Tramos.Application.Lectura;
using Tramos.Contracts;
using Tramos.Domain;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// El controlador del bacheo. No tiene reglas: traduce el contrato al Command, llama al caso de uso y traduce el
/// rechazo a un 422. El rechazo lleva, además del mensaje, el dato que rompió la regla («dato»), con el nombre que
/// tiene en el JSON del pedido: así el panel puede ponerlo al lado del campo.
/// </summary>
[ApiController]
[Route("api/bacheos")]
public class BacheosController : ControllerBase
{
    private readonly AltaDeBacheoHandler _alta;
    private readonly IConsultaDeBacheos _consulta;

    public BacheosController(AltaDeBacheoHandler alta, IConsultaDeBacheos consulta)
    {
        _alta = alta;
        _consulta = consulta;
    }

    /// <summary>POST /api/bacheos: el alta. 201 con la ubicación; 422 si el centro lo rechaza; 400 si falta un dato.</summary>
    [HttpPost]
    public async Task<IActionResult> Alta(AltaDeBacheoRequest request, CancellationToken ct)
    {
        Guid id;
        try
        {
            id = await _alta.Handle(
                new AltaDeBacheoCommand(request.Tramo!, request.ProgresivaKm!.Value, request.AreaM2!.Value), ct);
        }
        catch (DomainException ex)
        {
            // El mismo ProblemDetails que en el alta del tramo, con un campo más: el dato que rompió la regla.
            var rechazo = (ObjectResult)Problem(
                title: "El bacheo no cumple una regla del alta.",
                detail: ex.Message,
                statusCode: StatusCodes.Status422UnprocessableEntity);
            if (ex.Dato is not null)
                ((ProblemDetails)rechazo.Value!).Extensions["dato"] = JsonNamingPolicy.CamelCase.ConvertName(ex.Dato);
            return rechazo;
        }

        return CreatedAtAction(nameof(ObtenerPorId), new { id }, null);
    }

    /// <summary>GET /api/bacheos/{id}: un bacheo, o 404.</summary>
    [HttpGet("{id:guid}")]
    public async Task<ActionResult<BacheoResponse>> ObtenerPorId(Guid id, CancellationToken ct)
    {
        var bacheo = await _consulta.PorIdAsync(id, ct);
        return bacheo is null ? NotFound() : Ok(AResponse(bacheo));
    }

    /// <summary>GET /api/bacheos: todos, por tramo y progresiva.</summary>
    [HttpGet]
    public async Task<ActionResult<IReadOnlyList<BacheoResponse>>> Todos(CancellationToken ct)
    {
        var bacheos = await _consulta.TodosAsync(ct);
        return Ok(bacheos.Select(AResponse).ToList());
    }

    private static BacheoResponse AResponse(BacheoDto bacheo) => new(
        bacheo.Id,
        bacheo.Tramo,
        bacheo.ProgresivaKm,
        bacheo.AreaM2,
        bacheo.Estado.ToString());
}
```

Los repositorios, la consulta de bacheos y su registro siguen la forma de los del tramo en la cadena ([T-N2.1.2](#t-n2-1-2)<!-- etapa 6 -->); están en la carpeta del ejemplo.

Resultado esperado, de la corrida con base (`SALIDA.md`, paso 5). Cada regla rota responde 422 con su `dato`, y la lista sigue vacía: no se escribió nada. Dos de los siete casos (sin las líneas `Content-Type` salvo la primera):

```text
 > POST /api/bacheos
 > {"tramo":"RN99990020","progresivaKm":3.25,"areaM2":0}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El bacheo no cumple una regla del alta.","status":422,"detail":"El área del bacheo tiene que ser mayor que cero.","traceId":"00-2922a30fd11c7a1f1f07ef98888b6111-88d92e5d0d23b068-00","dato":"areaM2"}
 > GET /api/bacheos
 < 200 OK
 < []
 …
 > POST /api/bacheos
 > {"tramo":"RN99990099","progresivaKm":3.25,"areaM2":1.80}
 < 422 Unprocessable Entity
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El bacheo no cumple una regla del alta.","status":422,"detail":"No existe el tramo RN99990099.","traceId":"00-d85ea170c444c1bb33fa595535b8859c-4e7d10494ce31633-00","dato":"tramo"}
```

Sin el área, en cambio, la API responde 400 sin llegar al caso de uso: `{"…","status":400,"errors":{"AreaM2":["The AreaM2 field is required."]},…}`. El 400 trae `errors`, un diccionario de campo a mensajes, con la clave en mayúscula (`AreaM2`); el 422 de estos dos ejemplos trae el campo en `dato`, en minúscula (`areaM2`). `Rechazo` ([T-N4.3.1](#t-n4-3-1)) lee las dos formas y compara sin importar mayúsculas. EJ-N4.10, el ejemplo de [U-N4.2](#u-n4-2), publica el campo del 422 en `errors`, con la misma forma que el 400: las dos formas conviven en la guía y la sección dueña es [T-N4.2.3](#t-n4-2-3).
<!-- pendiente de la presidencia (revisión U-N4.2, hallazgo 1): EJ-N4.11 y EJ-N4.20 publican el campo del 422 en Extensions["dato"]; EJ-N4.10, en «errors». Unificar la forma y fijar el dueño. Esta sección describe lo medido en EJ-N4.11 y EJ-N4.20. -->

Las pruebas sin base del dominio y del caso de uso están en `tests/EJ-N4.11.Tramos.Domain.Tests/BacheoTests.cs`, `BacheoPrecisionTests.cs` y `tests/EJ-N4.11.Tramos.Application.Tests/AltaDeBacheoHandlerTests.cs`, con un repositorio falso ([T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->); las de la API con base, en `tests/EJ-N4.11.Tramos.WebAPI.Tests/Api/AltaDeBacheoTests.cs`. Ninguna pasa por la pantalla.

**La falla provocada 1 de EJ-N4.11: el dominio sin las reglas de precisión del área.** Se borran las dos reglas de `ValidarArea`; el formulario no cambia:

```diff
         if (areaM2 <= 0)
             throw new DomainException("El área del bacheo tiene que ser mayor que cero.", nameof(AreaM2));
-        if (areaM2 > AreaMaximaM2)
-            throw new DomainException("El área del bacheo no puede pasar de 99999.99 m².", nameof(AreaM2));
-        if (decimal.Round(areaM2, DecimalesDelArea) != areaM2)
-            throw new DomainException("El área del bacheo admite hasta dos decimales.", nameof(AreaM2));
```

Con el cambio hecho, dentro del SDK (ver «Cómo se corre» en la [apertura](#u-n4-3)):

```bash
dotnet test tests/EJ-N4.11.Tramos.WebAPI.Tests/EJ-N4.11.Tramos.WebAPI.Tests.csproj --filter FullyQualifiedName~AltaDeBacheoTests --logger console\;verbosity=detailed
```

La misma API acepta un área de 1,234 m² (en el JSON, `1.234`) y, con 100.000 m² (`100000`), responde 500 (paso 11, `rc=1`):

```text
  Failed Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir("RN99990020","3.25","1.234","areaM2","El área del bacheo admite hasta dos decimales.") [170 ms]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.UnprocessableEntity))
  Expected: UnprocessableEntity
  But was:  Created
  Failed Una_regla_del_centro_rota_422_con_el_dato_y_sin_escribir("RN99990020","3.25","100000","areaM2","El área del bacheo no puede pasar de 99999.99 m².") [173 ms]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.UnprocessableEntity))
  Expected: UnprocessableEntity
  But was:  InternalServerError
Total tests: 7
Passed: 5
Failed: 2
```

El 201 dice que la base aceptó un área con tres decimales en una columna `numeric(7,2)`; el comentario de `ValidarArea` dice que la base la guarda redondeada sin avisar, y esta salida no muestra el valor guardado (SIN VERIFICAR en esta corrida). El 500 es la base que rechaza un número que no cabe en la columna, y el registro de la API no está en esta salida. Ningún formulario lo habría evitado: la regla tenía que estar en el centro, y la prueba que lo detecta no pasa por la pantalla.

**EJ-N4.20 (AC, ver la [apertura](#u-n4-3)): la modificación y la baja.** La entidad del tramo suma `Modificar`, que revisa las mismas reglas que `Crear` antes de cambiar nada (completa, se escribe a mano):

```csharp
// src/EJ-N4.20.Tramos.Domain/Tramo.cs
namespace Tramos.Domain;

/// <summary>
/// Un segmento de una ruta entre dos progresivas: la unidad central del caso.
/// Es una entidad: la identifica su Id, no sus datos.
/// </summary>
public class Tramo
{
    public Guid Id { get; private set; }

    /// <summary>
    /// Puede faltar. Un tramo cargado desde QGIS sin código existe igual y queda «incompleto»
    /// hasta que alguien lo completa: por eso el código no es un invariante del tramo.
    /// Que el alta desde la aplicación lo exija es una regla del caso de uso (EJ-N1.13).
    /// </summary>
    public CodigoDeTramo? Codigo { get; private set; }

    public Superficie Superficie { get; private set; }

    /// <summary>Progresiva de origen, en kilómetros desde el inicio de la ruta.</summary>
    public decimal ProgresivaOrigenKm { get; private set; }

    /// <summary>Progresiva de destino, en kilómetros desde el inicio de la ruta.</summary>
    public decimal ProgresivaDestinoKm { get; private set; }

    public decimal LongitudKm => ProgresivaDestinoKm - ProgresivaOrigenKm;

    public bool EstaIncompleto => Codigo is null;

    /// <summary>
    /// La progresiva más grande que admite el diccionario de datos v1: precisión 9,3, es decir, hasta
    /// 999.999,999 km. La columna de la base tiene la misma precisión.
    /// </summary>
    public const decimal ProgresivaMaximaKm = 999_999.999m;

    /// <summary>Los decimales de una progresiva: tres, que en kilómetros son un metro (diccionario de datos v1).</summary>
    public const int DecimalesDeLaProgresiva = 3;

    // Constructor privado: la única forma de crear un tramo es Crear, que hace cumplir las reglas.
    private Tramo() { }

    /// <summary>
    /// Crea un tramo. Las reglas de este método son las que, si se rompen, hacen que el tramo
    /// no deba existir en ninguna pantalla ni en ninguna vía de carga.
    /// </summary>
    public static Tramo Crear(
        CodigoDeTramo? codigo,
        Superficie superficie,
        decimal progresivaOrigenKm,
        decimal progresivaDestinoKm)
    {
        Validar(superficie, progresivaOrigenKm, progresivaDestinoKm);

        return new Tramo
        {
            Id = Guid.NewGuid(),
            Codigo = codigo,
            Superficie = superficie,
            ProgresivaOrigenKm = progresivaOrigenKm,
            ProgresivaDestinoKm = progresivaDestinoKm,
        };
    }

    /// <summary>
    /// Corrige la superficie y las progresivas (historia HC-4). Las reglas son las mismas que al crear, y se
    /// revisan todas antes de cambiar nada: si una falla, el tramo queda como estaba. El código y la ruta no
    /// se corrigen aquí (Bloque 2).
    /// </summary>
    public void Modificar(Superficie superficie, decimal progresivaOrigenKm, decimal progresivaDestinoKm)
    {
        Validar(superficie, progresivaOrigenKm, progresivaDestinoKm);

        Superficie = superficie;
        ProgresivaOrigenKm = progresivaOrigenKm;
        ProgresivaDestinoKm = progresivaDestinoKm;
    }

    /// <summary>
    /// Las reglas del tramo. Cada rechazo nombra su dato (el segundo argumento), para que quien lo muestre
    /// lo ponga al lado de ese dato.
    /// </summary>
    private static void Validar(Superficie superficie, decimal progresivaOrigenKm, decimal progresivaDestinoKm)
    {
        if (!Enum.IsDefined(superficie))
            throw new DomainException(
                "La superficie del tramo es obligatoria: pavimentada o no pavimentada.", nameof(Superficie));

        if (progresivaOrigenKm < 0)
            throw new DomainException("La progresiva de origen no puede ser negativa.", nameof(ProgresivaOrigenKm));

        RevisarPrecision(progresivaOrigenKm, "de origen", nameof(ProgresivaOrigenKm));
        RevisarPrecision(progresivaDestinoKm, "de destino", nameof(ProgresivaDestinoKm));

        if (progresivaDestinoKm <= progresivaOrigenKm)
            throw new DomainException(
                "La progresiva de destino tiene que ser mayor que la de origen.", nameof(ProgresivaDestinoKm));
    }

    /// <summary>
    /// La precisión 9,3 del diccionario. Sin esta regla, la base guarda 12.3456 como 12.346 sin avisar,
    /// y rechaza 1000000 con un error que la API devuelve como 500.
    /// </summary>
    private static void RevisarPrecision(decimal progresivaKm, string cual, string dato)
    {
        if (progresivaKm > ProgresivaMaximaKm)
            throw new DomainException($"La progresiva {cual} no puede pasar de 999999.999 km.", dato);
        if (decimal.Round(progresivaKm, DecimalesDeLaProgresiva) != progresivaKm)
            throw new DomainException($"La progresiva {cual} admite hasta tres decimales: un metro.", dato);
    }
}
```

Los dos casos de uso nuevos, completos (se escriben a mano):

```csharp
// src/EJ-N4.20.Tramos.Application/ModificacionDeTramo/ModificarTramo.cs
using Tramos.Domain;

namespace Tramos.Application.ModificacionDeTramo;

/// <summary>Lo que la persona de carga quiere hacer: corregir la superficie o las progresivas de un tramo (HC-4).</summary>
public record ModificarTramoCommand(
    Guid Id,
    Superficie Superficie,
    decimal ProgresivaOrigenKm,
    decimal ProgresivaDestinoKm);

/// <summary>
/// El caso de uso de la modificación. Las reglas son las del tramo (Tramo.Modificar): si una falla, no se
/// confirma nada y el tramo queda como estaba. Devuelve false si el tramo no existe.
/// </summary>
public class ModificarTramoHandler
{
    private readonly ITramoRepository _repository;
    private readonly IUnidadDeTrabajo _unidadDeTrabajo;

    public ModificarTramoHandler(ITramoRepository repository, IUnidadDeTrabajo unidadDeTrabajo)
    {
        _repository = repository;
        _unidadDeTrabajo = unidadDeTrabajo;
    }

    public async Task<bool> Handle(ModificarTramoCommand command, CancellationToken ct = default)
    {
        var tramo = await _repository.GetByIdAsync(command.Id, ct);
        if (tramo is null)
            return false;

        tramo.Modificar(command.Superficie, command.ProgresivaOrigenKm, command.ProgresivaDestinoKm);
        await _unidadDeTrabajo.ConfirmarAsync(ct);
        return true;
    }
}
```

```csharp
// src/EJ-N4.20.Tramos.Application/BajaDeTramo/DarDeBajaTramo.cs
using Tramos.Domain;

namespace Tramos.Application.BajaDeTramo;

/// <summary>Lo que la persona de carga quiere hacer: dar de baja un tramo.</summary>
public record DarDeBajaTramoCommand(Guid Id);

/// <summary>
/// El caso de uso de la baja. Regla del diccionario: un tramo con bacheos no se da de baja (la base lo rechaza
/// también, como segunda defensa). Devuelve false si el tramo no existe.
/// La baja de este ejemplo borra la fila. La baja lógica (el tramo queda en la base, fuera de las consultas) es
/// otra decisión del caso, que llega con la fecha y el autor.
/// </summary>
public class DarDeBajaTramoHandler
{
    private readonly ITramoRepository _repository;
    private readonly IUnidadDeTrabajo _unidadDeTrabajo;

    public DarDeBajaTramoHandler(ITramoRepository repository, IUnidadDeTrabajo unidadDeTrabajo)
    {
        _repository = repository;
        _unidadDeTrabajo = unidadDeTrabajo;
    }

    public async Task<bool> Handle(DarDeBajaTramoCommand command, CancellationToken ct = default)
    {
        var tramo = await _repository.GetByIdAsync(command.Id, ct);
        if (tramo is null)
            return false;

        if (await _repository.TieneBacheosAsync(tramo.Id, ct))
            throw new DomainException($"El tramo {tramo.Codigo} tiene bacheos: no se puede dar de baja.");

        _repository.Remove(tramo);
        await _unidadDeTrabajo.ConfirmarAsync(ct);
        return true;
    }
}
```

El puerto del repositorio suma dos métodos, `TieneBacheosAsync` y `Remove` (se escribe a mano; abajo, sólo lo que cambia); su implementación, en `TramoRepository.cs`, es una línea cada uno: `_context.Bacheos.AnyAsync(b => b.TramoId == id, ct)` y `_context.Tramos.Remove(tramo)`:

```csharp
// src/EJ-N4.20.Tramos.Domain/ITramoRepository.cs: los tres métodos de T-N1.1.3, y los dos que se suman
public interface ITramoRepository
{
    // … GetByIdAsync, ExistsByCodigoAsync y AddAsync, como en EJ-N1.12

    /// <summary>¿Tiene bacheos el tramo? Un tramo con bacheos no se da de baja (diccionario de datos v1).</summary>
    Task<bool> TieneBacheosAsync(Guid id, CancellationToken ct = default);

    /// <summary>Prepara la baja del tramo. No confirma: confirma el caso de uso.</summary>
    void Remove(Tramo tramo);
}
```

El contrato de la modificación, completo (se escribe a mano). Como en el alta, los atributos controlan la forma (400) y el dominio, las reglas (422):

```csharp
// src/EJ-N4.20.Tramos.Contracts/ModificacionDeTramoRequest.cs
using System.ComponentModel.DataAnnotations;

namespace Tramos.Contracts;

/// <summary>
/// Lo que manda quien corrige un tramo (el cuerpo del PUT /api/tramos/{id}), historia HC-4: la superficie y las
/// dos progresivas. El código y la ruta no se corrigen por aquí. Como en el alta, los atributos controlan la forma
/// (400) y las reglas del tramo las decide el dominio (422).
/// </summary>
public record ModificacionDeTramoRequest(
    [Required, AllowedValues("Pavimentada", "NoPavimentada")] string? Superficie,
    [Required] decimal? ProgresivaOrigenKm,
    [Required] decimal? ProgresivaDestinoKm);
```

Y el controlador del tramo, con la página de la lista ([T-N4.3.4](#t-n4-3-4)), la modificación y la baja, completo (se escribe a mano). Ninguna acción decide una regla; las tres que escriben traducen la excepción del centro con el mismo método, `Rechazo`:

```csharp
// src/EJ-N4.20.Tramos.WebAPI/Controllers/TramosController.cs
using System.Text.Json;
using Microsoft.AspNetCore.Mvc;
using Tramos.Application.AltaDeTramo;
using Tramos.Application.BajaDeTramo;
using Tramos.Application.ModificacionDeTramo;
using Tramos.Application.Lectura;
using Tramos.Contracts;
using Tramos.Domain;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// El controlador del tramo con su contrato: entra un AltaDeTramoRequest, sale un TramoResponse, y en el medio
/// nadie ve la entidad. Cada traducción está escrita a mano, en un solo lugar.
/// Para el ABM del panel suma la página de la lista, la modificación y la baja. Ninguna acción decide una regla:
/// el rechazo del centro sale como 422, con el dato que rompió la regla («dato») cuando la regla es de un dato.
/// </summary>
[ApiController]
[Route("api/tramos")]
public class TramosController : ControllerBase
{
    /// <summary>Los tamaños de página que acepta la lista.</summary>
    public static readonly int[] Tamanos = [10, 25, 50];

    private readonly AltaDeTramoHandler _alta;
    private readonly ObtenerTramoPorIdHandler _obtener;
    private readonly IConsultaDeTramos _consulta;
    private readonly ModificarTramoHandler _modificar;
    private readonly DarDeBajaTramoHandler _baja;

    public TramosController(
        AltaDeTramoHandler alta,
        ObtenerTramoPorIdHandler obtener,
        IConsultaDeTramos consulta,
        ModificarTramoHandler modificar,
        DarDeBajaTramoHandler baja)
    {
        _alta = alta;
        _obtener = obtener;
        _consulta = consulta;
        _modificar = modificar;
        _baja = baja;
    }

    /// <summary>POST /api/tramos: el alta, como en EJ-N3.3. El caso de uso valida, guarda y confirma.</summary>
    [HttpPost]
    public async Task<IActionResult> Alta(AltaDeTramoRequest request, CancellationToken ct)
    {
        Guid id;
        try
        {
            id = await _alta.Handle(ACommand(request), ct);
        }
        catch (DomainException ex)
        {
            return Rechazo("El tramo no cumple una regla del alta.", ex);
        }

        return CreatedAtAction(nameof(ObtenerPorId), new { id }, null);
    }

    /// <summary>PUT /api/tramos/{id}: la modificación (HC-4). 204 si se guardó; 404 si no existe; 422 o 400 si no.</summary>
    [HttpPut("{id:guid}")]
    public async Task<IActionResult> Modificar(Guid id, ModificacionDeTramoRequest request, CancellationToken ct)
    {
        try
        {
            var existe = await _modificar.Handle(new ModificarTramoCommand(
                id,
                Enum.Parse<Superficie>(request.Superficie!),
                request.ProgresivaOrigenKm!.Value,
                request.ProgresivaDestinoKm!.Value), ct);
            return existe ? NoContent() : NotFound();
        }
        catch (DomainException ex)
        {
            return Rechazo("El tramo no cumple una regla de la modificación.", ex);
        }
    }

    /// <summary>DELETE /api/tramos/{id}: la baja. 204 si se dio de baja; 404 si no existe; 422 si tiene bacheos.</summary>
    [HttpDelete("{id:guid}")]
    public async Task<IActionResult> DarDeBaja(Guid id, CancellationToken ct)
    {
        try
        {
            return await _baja.Handle(new DarDeBajaTramoCommand(id), ct) ? NoContent() : NotFound();
        }
        catch (DomainException ex)
        {
            return Rechazo("El tramo no se puede dar de baja.", ex);
        }
    }

    /// <summary>
    /// GET /api/tramos/pagina?q=&amp;orden=&amp;page=&amp;size=: una página de la lista de todos los tramos, con los
    /// mismos nombres que la dirección del panel. orden: codigo (por omisión), -codigo, origen o -origen; page desde 1;
    /// size 10, 25 o 50.
    /// Un valor que no está en esas listas es un pedido mal formado: 400.
    /// </summary>
    [HttpGet("pagina")]
    public async Task<ActionResult<PaginaDeTramosResponse>> Pagina(
        [FromQuery] string? q, [FromQuery] string? orden, [FromQuery] int page = 1, [FromQuery] int size = 10,
        CancellationToken ct = default)
    {
        OrdenDeTramos? elegido = (orden ?? "codigo") switch
        {
            "codigo" => OrdenDeTramos.CodigoAscendente,
            "-codigo" => OrdenDeTramos.CodigoDescendente,
            "origen" => OrdenDeTramos.OrigenAscendente,
            "-origen" => OrdenDeTramos.OrigenDescendente,
            _ => null,
        };
        if (elegido is null)
            ModelState.AddModelError(nameof(orden), "El orden es codigo, -codigo, origen o -origen.");
        if (page < 1)
            ModelState.AddModelError(nameof(page), "La página empieza en 1.");
        if (!Tamanos.Contains(size))
            ModelState.AddModelError(nameof(size), "El tamaño de página es 10, 25 o 50.");
        if (!ModelState.IsValid)
            return ValidationProblem(ModelState);

        var resultado = await _consulta.PaginaAsync(new ConsultaDeLaLista(q, elegido!.Value, page, size), ct);
        return Ok(new PaginaDeTramosResponse(resultado.Tramos.Select(AResponse).ToList(), resultado.Total, page, size));
    }

    /// <summary>El 422 de siempre, con el dato que rompió la regla, si la regla es de un dato, con su nombre en el JSON.</summary>
    private ObjectResult Rechazo(string titulo, DomainException ex)
    {
        var rechazo = (ObjectResult)Problem(title: titulo, detail: ex.Message, statusCode: StatusCodes.Status422UnprocessableEntity);
        if (ex.Dato is not null)
            ((ProblemDetails)rechazo.Value!).Extensions["dato"] = JsonNamingPolicy.CamelCase.ConvertName(ex.Dato);
        return rechazo;
    }

    /// <summary>GET /api/tramos/{id}: un tramo. La entidad se convierte en Application (TramoDto.From) y aquí, en Response.</summary>
    [HttpGet("{id:guid}")]
    public async Task<ActionResult<TramoResponse>> ObtenerPorId(Guid id, CancellationToken ct)
    {
        var tramo = await _obtener.Handle(new ObtenerTramoPorIdQuery(id), ct);
        return tramo is null ? NotFound() : Ok(AResponse(tramo));
    }

    /// <summary>GET /api/tramos?ruta=RN9999: los tramos de una ruta, proyectados en la consulta.</summary>
    [HttpGet]
    public async Task<ActionResult<IReadOnlyList<TramoResponse>>> DeLaRuta([FromQuery] string ruta, CancellationToken ct)
    {
        var tramos = await _consulta.DeLaRutaAsync(ruta, ct);
        return Ok(tramos.Select(AResponse).ToList());
    }

    // Entrada: del contrato al Command. Quien llama decide estos cuatro datos; el Id lo pone el sistema.
    // El código puede faltar: el caso de uso lo exige y responde 422.
    private static AltaDeTramoCommand ACommand(AltaDeTramoRequest request) => new(
        request.Codigo ?? "",
        Enum.Parse<Superficie>(request.Superficie!),
        request.ProgresivaOrigenKm!.Value,
        request.ProgresivaDestinoKm!.Value);

    // Salida: del modelo de lectura al contrato. Aquí se decide, campo por campo, qué se publica.
    private static TramoResponse AResponse(TramoDto tramo) => new(
        tramo.Id,
        tramo.Codigo,
        tramo.Superficie.ToString(),
        tramo.ProgresivaOrigenKm,
        tramo.ProgresivaDestinoKm);
}
```

El alta del tramo (`AltaDeTramoHandler`) es la de la cadena, con el dato en cada rechazo: la ruta que no existe y el código repetido nombran `Codigo` («La ruta RN1234 no existe.»), como pide el caso para HC-2: la ruta que no existe es «una regla más del alta, igual que el código repetido» (`Caso-De-Estudio.md` §3.2).

Resultado esperado, de la corrida con base (`SALIDA.md`, paso 5). La modificación que rompe una regla responde 422 con su dato, y el tramo queda como estaba (sin las líneas `Content-Type`):

```text
 > PUT /api/tramos/a7d7d866-219c-4d7b-8f9a-abb1a2ae5403
 > {"superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":12.5}
 < 422 Unprocessable Entity
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla de la modificación.","status":422,"detail":"La progresiva de destino tiene que ser mayor que la de origen.","traceId":"00-3131862d8e7dfbe8c932ceca85e5fc27-8587d82431a6d8c4-00","dato":"progresivaDestinoKm"}
 > GET /api/tramos/a7d7d866-219c-4d7b-8f9a-abb1a2ae5403
 < 200 OK
 < {"id":"a7d7d866-219c-4d7b-8f9a-abb1a2ae5403","codigo":"RN99990030","superficie":"NoPavimentada","progresivaOrigenKm":12.500,"progresivaDestinoKm":20.000}
```

La superficie sigue `NoPavimentada` aunque el pedido traía `Pavimentada`: la entidad revisó todo antes de cambiar. Una superficie fuera del catálogo (`"Ripio"`) responde 400 desde el contrato, y un Id que no existe, 404. La baja de un tramo con bacheos responde 422, sin `dato` porque la regla no es de un campo, y el tramo sigue (mismo recorte):

```text
 > DELETE /api/tramos/87f0740c-e37b-444b-96e2-3f44f93c75bc
 < 422 Unprocessable Entity
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no se puede dar de baja.","status":422,"detail":"El tramo RN99990020 tiene bacheos: no se puede dar de baja.","traceId":"00-0c03bfaa2c2e3ad6c15da09851a385a7-2501250d0c4c2556-00"}
 > GET /api/tramos/87f0740c-e37b-444b-96e2-3f44f93c75bc
 < 200 OK
```

La de un tramo sin bacheos responde 204, y después el mismo Id da 404. Las pruebas están en `tests/EJ-N4.20.Tramos.Domain.Tests/ModificarTramoTests.cs`, `tests/EJ-N4.20.Tramos.Application.Tests/ModificarYDarDeBajaTests.cs` (sin base) y `tests/EJ-N4.20.Tramos.WebAPI.Tests/Api/AbmDelTramoTests.cs` (con base). La prueba heredada que esperaba 405 con `DELETE` usa ahora `PATCH`, porque `DELETE` existe desde este ejemplo (notas de `SALIDA.md`).

**El contraste de Lab-E2E.** En el repositorio de EJ-N4.5, cada aplicación trae su propia copia de la clase que enuncia los requisitos de la localidad para la persona, `LocalidadPolicy`: una en la web, una en la API y una en la app MAUI, que difieren sólo en el espacio de nombres (`git diff --stat` entre las tres en `1f02f40`, 2026-12-09: 2 líneas cambiadas). Ahí la web no pasa por la API: tiene su propio dominio, y la copia es parte de ese diseño. En el caso, el panel pasa por la API, y por eso la regla tiene un solo lugar.

**EJ-N4.12 (AC): la vista de consulta, «sin permiso».** Que una persona de consulta no vea el botón de baja no protege nada: la API decide, y el panel sólo refleja lo que la API ya permite. Se construye con el ingreso y los niveles, en [U-N4.5](#u-n4-5).

#### 5. Preguntas guía

- ¿Qué pasa si alguien llama a la API sin pasar por el formulario, con un área de cero? ¿Qué prueba lo demuestra, y pasa por la pantalla?
  - *Pista:* [T-N4.3.3, parte 4](#t-n4-3-3), el «Resultado esperado» de EJ-N4.11 (paso 5) y el párrafo de sus pruebas que le sigue.
- ¿Qué prueba demuestra la regla sin pantalla y sin base?
  - *Pista:* el párrafo de las pruebas de EJ-N4.11 en la [parte 4](#t-n4-3-3); el criterio es el punto 2 de la definición de terminado, en «Qué deja» de la [apertura](#u-n4-3)<!-- etapa 6: PA:L239 -->.
- Para cada dato del bacheo: ¿qué regla tiene, quién la decide (contrato, entidad, caso de uso, base) y qué responde la API cuando se rompe?
  - *Pista:* la plantilla del [anexo](#t-n4-3-3) (parte 7), «dónde se valida cada dato», y el primer bloque de la parte 2.
- Te pasan un `Modificar` que asigna la superficie y después revisa las progresivas: ¿qué queda en el tramo si el destino es menor que el origen, y quién lo podría confirmar?
  - *Pista:* [T-N4.3.3, parte 2](#t-n4-3-3), el segundo bloque y su «Qué no es»; la corrida, en el «Resultado esperado» de EJ-N4.20 (paso 5) en la parte 4.
- ¿Cuándo no aplica? Cuando la pantalla no tiene un centro detrás: un prototipo de pantalla con datos de mentira, que se descarta, no necesita la regla en el centro. Y en el panel del caso, cuando lo que se quiere es ayudar a cargar (la lista de superficies, la ayuda «dentro del tramo»): eso es de la pantalla y no repite la regla.
  - *Pista:* el último párrafo de la [parte 1](#t-n4-3-3) y, para la ayuda de carga, el formulario de EJ-N4.11 en [T-N4.3.1, parte 4](#t-n4-3-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La regla del área en el formulario y en el dominio, con dos topes distintos | La regla en `Bacheo`; el formulario sólo pide que no falte el área |
| El controlador revisa que la progresiva caiga dentro del tramo | El controlador traduce; la entidad decide; la prueba de la API rompe la regla y espera 422 |
| `Modificar` asigna y después valida | `Validar` primero, todas las reglas; después se asigna |
| La baja confía en que la base rechace el tramo con bacheos y devuelve 500 | El caso de uso pregunta `TieneBacheosAsync` y responde 422 con un mensaje para la persona; la base queda como segunda defensa |

**Antipatrones.** La regla sólo en la pantalla; la regla copiada en la pantalla «para avisar antes»; reglas en el controlador; una modificación que deja la entidad a medias; dejar que una restricción de la base llegue a la persona como 500.

**Puntos clave.**
- La regla vive en el centro: la entidad si dice cuándo algo puede existir; el caso de uso si dice cuándo se puede hacer una operación.
- El contrato controla la forma (400); el centro, las reglas (422).
- La prueba de la regla no pasa por la pantalla.
- Si una regla falta en el centro, la API la deja pasar, por bien hecho que esté el formulario.

#### 7. Anexo

Plantilla comentada: dónde se valida cada dato, para el alta del bacheo y la modificación del tramo. La forma es la de la última columna del diccionario (`Caso-De-Estudio.md` §4); las filas son las de los dos ejemplos:

| Dato | Regla | Dónde se decide | Qué responde la API |
| --- | --- | --- | --- |
| Tramo del bacheo | Obligatorio | Contrato | 400 |
| Tramo del bacheo | Con el formato del código, y que exista | Caso de uso (`AltaDeBacheoHandler`) | 422, `dato: tramo` |
| Progresiva del bacheo | Dentro del tramo; 9,3 | Entidad (`Bacheo.Crear`) | 422, `dato: progresivaKm` |
| Área | Mayor que cero; 7,2 | Entidad (`ValidarArea`) | 422, `dato: areaM2` |
| Estado | Nace detectado (catálogo de estado) | Entidad | no se manda |
| Superficie del tramo | Del catálogo | Contrato y entidad | 400 |
| Progresivas del tramo | Origen no negativo, destino mayor; 9,3 | Entidad (`Tramo.Validar`) | 422, con el dato |
| Baja del tramo | Sin bacheos | Caso de uso (`DarDeBajaTramoHandler`); la base, segunda defensa | 422, sin dato |

Para cada fila nueva: ¿qué pasa si la regla falta en el lugar que dice la tercera columna? ¿Qué prueba, sin pantalla, lo detecta?

**Lista de verificación.**
- [ ] Ninguna regla del diccionario está en el panel.
- [ ] Cada regla rota por la API, sin el panel, responde 422 (o 400 si es de forma) y no escribe nada (prueba con base).
- [ ] Cada regla tiene su prueba sin base en el dominio o en el caso de uso.
- [ ] Una modificación rechazada deja la entidad como estaba.
- [ ] Quitar una regla del centro deja en rojo una prueba que no pasa por la pantalla.

**Fuentes.** Lab-Documentos (público), `DOC-UX`, L57, en `19fa5b9`. Lab-E2E.WebBlazor (público), `src/MovilidadUrbana.Web/Application/Localidades/LocalidadPolicy.cs` y sus copias en `MovilidadUrbana.ApiWeb` y `MovilidadUrbana.MAUI`, en `1f02f40`. Repositorio de guías: `01-Marco-De-Referencia/Caso-De-Estudio.md` §3.2 y §4.4; `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md`, corridas del 2026-12-09.

<a id="t-n4-3-4"></a>
### T-N4.3.4 Orden y paginado con el estado en la URL

Marca PPS: sin fuente en el Plan (el compromiso pide la consulta, no el orden ni el paginado)<!-- etapa 6: ART:L867; PC:L178 --> · Escenarios: E1 · Ejemplos: EJ-N4.20 (AC, ver la [apertura](#u-n4-3); aquí, el estado de la lista, la página que lee la dirección y la acción de la API, con la falla provocada 2)

#### 1. Resumen ejecutivo

**Qué se aprende.** A guardar en la dirección de la pantalla todo lo que define qué parte de la lista se está mirando (la página, su tamaño, el filtro y el orden), a leer cada parámetro como texto y convertirlo con un valor por omisión, a volver a la página 1 cuando cambia el orden, el filtro o el tamaño, y a pasar de página con enlaces.

**Qué se necesita.** La grilla de [T-N4.3.2](#t-n4-3-2) y el ruteo de una página con `@page` ([T-N4.1.2](#t-n4-1-2)).

Con veintitrés tramos y páginas de diez, la persona de carga ordena por código descendente, va a la página 3, corrige un tramo y aprieta F5 para ver si quedó bien. Si el orden y la página vivían sólo en la memoria del componente, F5 la devuelve a la página 1 ordenada por código. Y si un compañero le pide «mandame la lista donde está ese tramo», no hay nada que mandar. Esta sección pone ese estado en la dirección, donde sobrevive a recargar y se puede copiar. El tema no tiene fuente en el Plan de Trabajo: el compromiso pide la consulta, no su orden ni su paginado.

#### 2. Definición

Dos términos de apoyo. La **cadena de consulta** (*query string*) es la parte de la dirección que va después de `?`, con pares `nombre=valor` separados por `&`: en `tramos?page=3&size=10&orden=codigo`, `page`, `size` y `orden`. **Paginar** es mostrar una colección por partes de tamaño fijo, las páginas, con un control para pasar de una a otra, el paginador.

**¿Qué hace que el listado de tramos, ordenado por código y en la página 3, sobreviva a F5 y se pueda pasar por chat?**

**Respuesta: que la página, su tamaño, el filtro y el orden viajen en la cadena de consulta de la dirección, y que la pantalla se dibuje a partir de ella.**

Resuelve que recargar o compartir la dirección muestre lo mismo. Una página de Blazor recibe un parámetro de la cadena de consulta con el atributo `[SupplyParameterFromQuery]`: «Use the `[SupplyParameterFromQuery]` attribute to specify that a component parameter comes from the query string» (`MS-NAV`, «Query strings»). **Qué no es:** estado escondido en el navegador o en el servidor: ni el almacenamiento local del navegador (`localStorage`), ni una cookie, ni un campo del componente que vive en el circuito. Los tres hacen que la lista recuerde, pero la dirección no lo dice, y otra persona que la abre ve otra cosa. El panel sí guarda en `localStorage` una cosa: el tema claro u oscuro (`wwwroot/js/tema.js`, de [T-N4.9.1](#t-n4-9-1)), que es una preferencia de quien mira y no parte de lo que se mira (criterio de esta guía).

**¿Por qué la página lee cada parámetro de la dirección como texto, si la página es un número?**

**Respuesta: porque la dirección la puede escribir cualquiera; leída como texto, la conversión es del código, que decide qué hacer con un valor que no sirve: volver al valor por omisión.**

Resuelve que `tramos?page=abc` muestre la página 1 en vez de fallar. Blazor sabe convertir: «Component parameters supplied from the query string support the following types: `bool`, `DateTime`, `decimal`, `double`, `float`, `Guid`, `int`, `long`, `string`», con «culture-invariant formatting» (`MS-NAV`, «Query strings»). Qué hace con `page=abc` si el parámetro es `int?` no está en la página consultada ni se midió: SIN VERIFICAR. EJ-N4.20 no depende de eso: lee `string?` y convierte en `EstadoDeLaLista.Desde`, donde lo que no sirve vuelve a la página 1, al tamaño 10 y al orden por código (criterio del material). **Qué no es:** validar la regla de la consulta en la pantalla. La API tiene su propio contrato para la misma consulta y responde 400 a `size=7` o a `orden=nombre`; el panel no manda nunca un valor fuera de la lista, porque ya lo convirtió.

**¿Qué página muestra la lista cuando la persona cambia el orden, el filtro o el tamaño?**

**Respuesta: la página 1: la página 3 de un orden no tiene nada que ver con la página 3 de otro.**

Resuelve que la persona no caiga en una página sin relación con lo que estaba viendo, o en una que ya no existe porque el filtro dejó menos tramos. Cambiar de página, en cambio, conserva el orden, el filtro y el tamaño. **Qué no es:** volver a la página 1 por cualquier cambio. Pasar a la página siguiente no toca lo demás; y después de una acción del ABM la lista se vuelve a leer en la misma página ([T-N4.3.5](#t-n4-3-5)).

**¿Cómo pasa la persona a la página siguiente sin que el estado quede escondido en el componente?**

**Respuesta: con enlaces: cada número del paginador, «Anterior» y «Siguiente» son `<a href>` a la dirección de esa página, y lo mismo los encabezados que ordenan y los tamaños de página.**

Resuelve que cada página tenga su dirección, que se pueda abrir en otra pestaña y que el botón «Atrás» del navegador vuelva a la anterior. **Qué no es:** un botón con un evento (`@onclick`) que cambia un campo del componente y vuelve a pedir la lista: muestra la página nueva, pero la dirección sigue diciendo la de antes. En el ABM, lo que cambia datos es botón y lo que cambia de lugar es enlace ([T-N4.4.6](#t-n4-4-6)).

El artefacto que deja la sección, la lista con su estado en la dirección, es el que usa la pregunta siguiente: después de dar de alta un tramo desde esa lista, ¿cuándo puede decir la pantalla que se guardó? ([T-N4.3.5](#t-n4-3-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La lista de tramos de HC-3 y HC-4, con orden y páginas en la dirección: la persona vuelve al mismo lugar después de corregir | C3: el compromiso pide la consulta, no el orden ni el paginado; con pocos tramos, la lista entera alcanza |
| E2 | La lista de bacheos de EJ-N4.11 no pagina; con el inventario de los Bloques 1 y 2 se le suma la misma forma (criterio de esta guía) | C3: Bloques 1 y 2 |
| E3 | No aplica: QGIS tiene su propia tabla de atributos | — |
| E4 | La misma dirección abre la misma página en otra computadora, con los mismos datos | — |
| E5 a E7 | No aplica: E5 captura sin lista, E6 es revisión en oficina y E7 es anterior al código | — |

En C1 no hay diferencia de contenido. Con C, la tabla del anexo (parámetro, valores, omisión, qué hace al cambiar) entra a la especificación como el contrato de la dirección.

#### 4. Ejemplos concretos

**EJ-N4.20 (AC, ver la [apertura](#u-n4-3)): el estado de la lista en la dirección.** La página `/tramos` lee los cuatro parámetros como texto y se los pasa al ABM, que es el componente interactivo (completa, se escribe a mano):

```razor
@* src/EJ-N4.20.Tramos.Panel/Components/Pages/ListaDeTramos.razor *@
@page "/tramos"

<PageTitle>Tramos · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">Tramos</span>
</nav>

@* La página lee la dirección y se la pasa al ABM tal como llegó. Cada parámetro es string?: la conversión, con sus
   valores por omisión, es de EstadoDeLaLista. El ABM es interactivo (abre modales); la página no. *@
<AbmDeTramos @rendermode="InteractiveServer" Page="@Page" Size="@Size" Q="@Q" Orden="@Orden" />

@code {
    [SupplyParameterFromQuery(Name = "page")] public string? Page { get; set; }
    [SupplyParameterFromQuery(Name = "size")] public string? Size { get; set; }
    [SupplyParameterFromQuery(Name = "q")] public string? Q { get; set; }
    [SupplyParameterFromQuery(Name = "orden")] public string? Orden { get; set; }
}
```

El estado de la lista, con la conversión, las reglas del cambio y las dos direcciones que arma (la del panel y la de la API), completo (se escribe a mano):

```csharp
// src/EJ-N4.20.Tramos.Panel/Datos/EstadoDeLaLista.cs
using System.Globalization;

namespace Tramos.Panel.Datos;

/// <summary>
/// El estado de la lista de tramos, entero en la dirección: page, size, q y orden. Así sobrevive a F5 y se puede
/// pasar por chat. Nada vive en localStorage ni en una cookie.
/// Cada parámetro llega como texto (o no llega) y se convierte a mano: un valor que no sirve vuelve al de omisión,
/// en vez de romper la página. Cambiar el orden, el filtro o el tamaño vuelve a la página 1.
/// </summary>
public sealed record EstadoDeLaLista(int Page, int Size, string? Q, string Orden)
{
    public static readonly int[] Tamanos = [10, 25, 50];

    public static readonly string[] Ordenes = ["codigo", "-codigo", "origen", "-origen"];

    public static readonly EstadoDeLaLista PorOmision = new(1, 10, null, "codigo");

    public static EstadoDeLaLista Desde(string? page, string? size, string? q, string? orden)
    {
        var pagina = int.TryParse(page, NumberStyles.None, CultureInfo.InvariantCulture, out var p) && p >= 1 ? p : 1;
        var tamano = int.TryParse(size, NumberStyles.None, CultureInfo.InvariantCulture, out var t) && Tamanos.Contains(t) ? t : 10;
        var texto = string.IsNullOrWhiteSpace(q) ? null : q.Trim();
        var elegido = orden is not null && Ordenes.Contains(orden) ? orden : "codigo";
        return new EstadoDeLaLista(pagina, tamano, texto, elegido);
    }

    public EstadoDeLaLista ConPagina(int pagina) => this with { Page = pagina };

    public EstadoDeLaLista ConTamano(int tamano) => this with { Size = tamano, Page = 1 };

    public EstadoDeLaLista ConOrden(string orden) => this with { Orden = orden, Page = 1 };

    public EstadoDeLaLista SinFiltro() => this with { Q = null, Page = 1 };

    /// <summary>La dirección del panel con este estado, relativa a la base («tramos?page=…»).</summary>
    public string Href => "tramos?" + Parametros();

    /// <summary>El mismo estado, como lo pide la API.</summary>
    public string ConsultaDeLaApi => "api/tramos/pagina?" + Parametros();

    private string Parametros()
    {
        var partes = new List<string>
        {
            $"page={Page.ToString(CultureInfo.InvariantCulture)}",
            $"size={Size.ToString(CultureInfo.InvariantCulture)}",
            $"orden={Uri.EscapeDataString(Orden)}",
        };
        if (Q is not null)
            partes.Add($"q={Uri.EscapeDataString(Q)}");
        return string.Join("&", partes);
    }
}
```

En el componente del ABM ([T-N4.3.2](#t-n4-3-2)), el estado se arma en `OnParametersSetAsync`, que corre cada vez que cambia la dirección, y cada enlace sale de él: `estado.ConPagina(numero).Href` en el paginador, `estado.ConOrden(Siguiente("codigo")).Href` en el encabezado, `estado.ConTamano(tamano).Href` en los tamaños. El buscador es un formulario `GET` que manda `q`, `size` y `orden`, y no manda `page`: buscar vuelve a la página 1.

Del lado de la API, la acción `Pagina` del controlador ([T-N4.3.3](#t-n4-3-3), completo) recibe los mismos nombres y responde 400 a lo que no está en sus listas; la respuesta trae la página y el total, para que el panel arme el paginador sin pedir la lista entera (completo, se escribe a mano):

```csharp
// src/EJ-N4.20.Tramos.Contracts/PaginaDeTramosResponse.cs
namespace Tramos.Contracts;

/// <summary>
/// Una página de la lista de tramos (GET /api/tramos/pagina): los tramos de esa página, cuántos hay en total con
/// ese filtro, y la página y el tamaño que se usaron. Con el total, el panel arma el paginador sin pedir la lista entera.
/// </summary>
public record PaginaDeTramosResponse(
    IReadOnlyList<TramoResponse> Tramos,
    int Total,
    int Pagina,
    int Tamano);
```

Resultado esperado, de la corrida. La conversión de cada parámetro, con valores buenos, ausentes y malos (`SALIDA.md`, paso 4):

```text
 page=3 size=25 q= rn9998  orden=-codigo -> tramos?page=3&size=25&orden=-codigo&q=rn9998
 page=∅ size=∅ q=∅ orden=∅ -> tramos?page=1&size=10&orden=codigo
 page=abc size=7 q=    orden=nombre -> tramos?page=1&size=10&orden=codigo
 page=0 size=-10 q= orden=ORIGEN -> tramos?page=1&size=10&orden=codigo
 page=+2 size=1e1 q=∅ orden=∅ -> tramos?page=1&size=10&orden=codigo
 page=99999999999 size=50 q=∅ orden=-origen -> tramos?page=1&size=50&orden=-origen
```

`+2` y `1e1` no pasan porque la conversión acepta sólo dígitos (`NumberStyles.None`); `99999999999` no cabe en un `int` y vuelve a 1; `ORIGEN` no está en la lista, que distingue mayúsculas. La página 3, ordenada por código descendente, con su paginador hecho de enlaces (paso 4, recortado):

```text
   el panel pidió: GET /api/tramos/pagina?page=3&size=10&orden=-codigo
   filas: RN99980030, RN99980020, RN99980010
   <nav class="pager" aria-label="Páginas"><a class="pager__link" href="tramos?page=2&amp;size=10&amp;orden=-codigo" rel="prev">Anterior</a><a class="pager__link" href="tramos?page=1&amp;size=10&amp;orden=-codigo">1</a><a class="pager__link" href="tramos?page=2&amp;size=10&amp;orden=-codigo">2</a><span class="pager__link is-active" aria-current="page">3</span><span class="pager__link is-disabled" aria-disabled="true …
```

El panel, pedido con `curl` (paso 10), manda la página 3 ya dibujada a partir de la dirección: «23 tramos · página 3 de 3», las filas `RN99990020`, `RN99990030` y `RN99990040`, el encabezado «Código» con `aria-sort="ascending"` y su enlace a `tramos?page=1&size=10&orden=-codigo` (vuelve a la página 1), y el paginador `Anterior → tramos?page=2&size=10&orden=codigo · 1 · 2 · 3 (actual) · Siguiente (inactivo)`. Es el HTML que el servidor manda a quien abre esa dirección, sin ningún estado previo: el de F5 o el de una dirección recibida por chat. Con `/tramos?page=abc&size=7&orden=nombre`, la página 1, de 10, por código. En el navegador no se probó (ver la [apertura](#u-n4-3)).

La base corta la página: con `page=3` y `size=10`, `OFFSET 20` y `LIMIT 10`, y el total sale de un `count(*)` aparte (paso 5):

```text
 SQL> SELECT t."Id", t."Codigo", t."Superficie", t."ProgresivaOrigenKm", t."ProgresivaDestinoKm"
      FROM "Tramos" AS t
      ORDER BY t."Codigo", t."Id"
      LIMIT @p1 OFFSET @p
      @p1 = 10
      @p = 20
 Total 23; en la página: RN99980210, RN99990020, RN99990030
```

Y la API, con un tamaño que no está en su lista: `400 /api/tramos/pagina?size=7` (paso 9). Las pruebas de la conversión están en `tests/EJ-N4.20.Tramos.Panel.Tests/EstadoDeLaListaTests.cs`.

**La falla provocada 2 de EJ-N4.20: cambiar el orden sin volver a la página 1.** En `ConOrden` se quita `Page = 1`:

```diff
     public EstadoDeLaLista ConTamano(int tamano) => this with { Size = tamano, Page = 1 };
-    public EstadoDeLaLista ConOrden(string orden) => this with { Orden = orden, Page = 1 };
+    public EstadoDeLaLista ConOrden(string orden) => this with { Orden = orden };
     public EstadoDeLaLista SinFiltro() => this with { Q = null, Page = 1 };
```

Con el cambio hecho, dentro del SDK (ver «Cómo se corre» en la [apertura](#u-n4-3)):

```bash
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --filter FullyQualifiedName~EstadoDeLaListaTests\|FullyQualifiedName~La_pagina_3 --logger console\;verbosity=detailed
```

El enlace del encabezado lleva ahora a la página 3 con el orden nuevo, y fallan las dos pruebas que lo miran (paso 12, `rc=1`):

```text
  Failed La_pagina_3_ordenada_es_la_que_pide_la_direccion_y_el_paginador_son_enlaces [546 ms]
  Error Message:
     cambiar el orden vuelve a la página 1
  String lengths are both 34. Strings differ at index 12.
  Expected: "tramos?page=1&size=10&orden=codigo"
  But was:  "tramos?page=3&size=10&orden=codigo"
  -----------------------^
  Failed Cambiar_orden_tamano_o_filtro_vuelve_a_la_pagina_1_y_cambiar_de_pagina_no_toca_lo_demas [1 ms]
  …
Total tests: 10
Passed: 7
Failed: 2
```

Nada se rompe a la vista: la página 3 del orden descendente existe y tiene tramos. Por eso la regla necesita su prueba.

Cómo se provoca y cómo se deshace (`SALIDA.md`, paso 18): `cp` guarda el archivo antes del cambio y lo devuelve después; el `diff` sin salida y las pruebas en verde lo confirman.

```bash
cp src/EJ-N4.20.Tramos.Panel/Datos/EstadoDeLaLista.cs /tmp/EstadoDeLaLista.cs.orig
sed -i 's/this with { Orden = orden, Page = 1 }/this with { Orden = orden }/' src/EJ-N4.20.Tramos.Panel/Datos/EstadoDeLaLista.cs
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --filter 'FullyQualifiedName~EstadoDeLaListaTests|FullyQualifiedName~La_pagina_3'   # rc 1: 2 en rojo
cp /tmp/EstadoDeLaLista.cs.orig src/EJ-N4.20.Tramos.Panel/Datos/EstadoDeLaLista.cs
diff -u /tmp/EstadoDeLaLista.cs.orig src/EJ-N4.20.Tramos.Panel/Datos/EstadoDeLaLista.cs   # rc 0
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --filter 'FullyQualifiedName~EstadoDeLaListaTests|FullyQualifiedName~La_pagina_3'   # rc 0: 9 en verde y 1 ignorada (la de la categoría Api, sin API)
```

#### 5. Preguntas guía

- ¿Qué parámetros tiene que llevar la dirección para que otra persona vea exactamente la misma parte de la lista? ¿Y cuál no hace falta, porque tiene un valor por omisión?
  - *Pista:* [T-N4.3.4, parte 2](#t-n4-3-4), primer bloque, y la columna «Por omisión» del anexo (parte 7).
- ¿Qué hace la pantalla con `tramos?page=0&size=7`, y qué hace la API con el mismo pedido? ¿Por qué no es contradictorio?
  - *Pista:* el segundo bloque de la [parte 2](#t-n4-3-4); en la parte 4, la conversión de cada parámetro (paso 4) y la API con un tamaño que no está en su lista (paso 9).
- ¿Qué cambios vuelven a la página 1, y cuál no?
  - *Pista:* el tercer bloque de la [parte 2](#t-n4-3-4), la columna «Al cambiar» del anexo y la falla provocada 2 de EJ-N4.20 en la parte 4.
- Te pasan un paginador hecho con `<button @onclick="() => pagina++">`: ¿qué pierde la persona, y cómo lo comprobás sin navegador?
  - *Pista:* el «Qué no es» del cuarto bloque de la [parte 2](#t-n4-3-4); sin navegador, el panel pedido con `curl` (paso 10) en la parte 4 y la primera casilla de la lista de verificación.
- ¿Cuándo no aplica? Cuando la colección cabe en una pantalla y no tiene orden propio: la lista de bacheos de EJ-N4.11. Y lo que no es estado de la lista, como el tema de colores, no va en la dirección.
  - *Pista:* la fila E2 de la [parte 3](#t-n4-3-4) y el primer bloque de la parte 2: qué es el estado de la lista.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| F5 en la página 3 vuelve a la página 1 | `tramos?page=3&size=10&orden=-codigo` dibuja la página 3, ordenada, también recién abierta |
| `[SupplyParameterFromQuery] public int Page` y una página que no se sabe qué hace con `page=abc` | `string? Page` y una conversión con valor por omisión, con su prueba |
| Cambiar el orden deja la página 3 | Cambiar el orden, el filtro o el tamaño vuelve a la página 1; cambiar de página no toca lo demás |
| El paginador son botones con eventos | El paginador son enlaces, con `aria-current="page"` en la actual |

**Antipatrones.** Guardar la página o el filtro en `localStorage`, en una cookie o en un campo del componente; confiar en la conversión del framework sin saber qué hace con un valor malo; recibir la lista entera y paginar en la pantalla; mandar a la API valores sin convertir.

**Puntos clave.**
- Lo que define qué parte de la lista se mira vive en la dirección.
- Cada parámetro se lee como texto y se convierte con un valor por omisión.
- Cambiar orden, filtro o tamaño vuelve a la página 1.
- Pasar de página es ir a otra dirección: enlaces, no eventos.

#### 7. Anexo

Plantilla comentada del contrato de la dirección de una lista:

| Parámetro | Valores | Por omisión | Al cambiar | Pregunta que lo completa |
| --- | --- | --- | --- | --- |
| `page` | entero desde 1 | 1 | conserva lo demás | ¿Qué muestra una página que no existe? |
| `size` | 10, 25 o 50 | 10 | vuelve a la página 1 | ¿Qué tamaños tienen sentido para esta lista? |
| `q` | texto, sin espacios al borde | ninguno | vuelve a la página 1 | ¿En qué dato se busca, y quién busca? ([T-N4.3.2](#t-n4-3-2)) |
| `orden` | `codigo`, `-codigo`, `origen`, `-origen` | `codigo` | vuelve a la página 1 | ¿Qué columnas ordenan, y cuál desempata? |

**Lista de verificación.**
- [ ] La dirección sola dibuja la página: `curl` a la dirección trae la misma página que ve la persona.
- [ ] Cada parámetro malo o ausente cae en su valor por omisión (prueba con valores malos).
- [ ] Cambiar orden, filtro o tamaño vuelve a la página 1, y una prueba lo mira.
- [ ] El paginador, los encabezados y los tamaños son enlaces.
- [ ] La página la corta la base; la API responde 400 a valores fuera de su lista.

**Fuentes.** Microsoft Learn, *ASP.NET Core Blazor navigation* (`MS-NAV`), versión 10.0, actualizada el 2026-12-02, sección «Query strings»: https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0 (consultada el 2026-12-09). Repositorio de guías: `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md`, corrida del 2026-12-09.

<a id="t-n4-3-5"></a>
### T-N4.3.5 El acuse: el resultado, no la intención

Marca PPS: esencial (el alta del tramo está en el compromiso)<!-- etapa 6: ART:L868; PC:L178 --> · Escenarios: E1, E2 · Ejemplos: EJ-N4.20 (AC, ver la [apertura](#u-n4-3); aquí, el acuse del alta, de la modificación y de la baja, con la falla provocada 1); EJ-N4.11 (AC, ver [T-N4.3.1](#t-n4-3-1); aquí, el acuse que sale de la lista del servidor)

#### 1. Resumen ejecutivo

**Qué se aprende.** A avisarle a la persona que su alta, su corrección o su baja se hizo sólo cuando el servidor respondió que sí, con el dato que guardó el servidor, y a volver a leer la lista después de cada acción; y a dejar el rechazo dentro del modal, sin acuse.

**Qué se necesita.** El ABM de [T-N4.3.2](#t-n4-3-2), el rechazo en su campo de [T-N4.3.1](#t-n4-3-1) y los estados del alta de [T-N4.2.2](#t-n4-2-2).

Un término de apoyo: el **acuse** es el aviso de que una acción se hizo («Tramo RN99990040 guardado.»). La tentación es ponerlo cuando la persona aprieta «Dar de alta»: la pantalla responde al instante y todo parece andar. Pero en ese momento nadie sabe si el servidor va a aceptar el tramo. Si después llega un 422, la persona ve el acuse verde y el error a la vez, y no sabe a cuál creerle; si ya cerró el modal, se va convencida de que el tramo quedó. Esta sección pone el acuse después de la respuesta, lo arma con lo que el servidor guardó y vuelve a leer la lista, para que lo que la persona ve al lado del acuse sea lo que hay en la base.

#### 2. Definición

**¿Cuándo puede decir el panel «Tramo guardado.», y qué lista muestra al lado?**

**Respuesta: sólo cuando el servidor respondió que sí (un 2xx: cualquier código de 200 a 299, como 201 o 204), y al lado muestra la lista vuelta a leer del servidor después de la acción.**

Resuelve que el acuse sea verdad. En EJ-N4.20, `ClienteDeTramos` devuelve uno de tres resultados (hecho, rechazado o sin respuesta), y el acuse se escribe sólo en la rama del hecho; después, la lista se pide otra vez a la API. Es el criterio del material para el ABM, que EJ-N4.20 demuestra con su falla provocada 1: el acuse se emite sobre el resultado, no sobre la intención. **Qué no es:**
- **Un aviso flotante que aparece y se va** (un *toast*). El acuse de los ejemplos es un párrafo en la zona de contenido de la página, con `role="status"`, que queda hasta la próxima acción. Que un aviso flotante sea peor para este panel es criterio del material, SIN VERIFICAR: ningún ejemplo lo compara, ni se probó cómo anuncia cada uno un lector de pantalla.
- **La validación del formulario** ([T-N4.3.1](#t-n4-3-1)), que dice qué falta o qué rompió una regla; el acuse dice qué se hizo.

**¿Por qué el acuse dice el código que guardó el servidor y no el que escribió la persona?**

**Respuesta: porque el servidor normaliza lo que recibe, y el acuse tiene que nombrar lo que quedó en la base.**

Resuelve que la persona lea lo que va a encontrar en la lista. El diccionario pide guardar los códigos sin espacios y en mayúsculas (`Caso-De-Estudio.md` §4): si la persona escribió ` rn99990040 `, el tramo quedó como `RN99990040`. En EJ-N4.20, con el 201, el panel lee la ubicación que devolvió la API, pide ese tramo y arma el acuse con su código. En EJ-N4.11 lo mismo se resuelve de otra forma: el formulario va a la lista con el Id nuevo en la dirección (`bacheos?nuevo=…`), y la lista da el acuse sólo si ese Id está entre los bacheos que devolvió la API. **Qué no es:** repetir lo tipeado. Un acuse armado con lo que escribió la persona puede nombrar un tramo que no existe con ese texto.

**¿Dónde queda el rechazo del servidor cuando la acción se pidió desde un modal?**

**Respuesta: dentro del modal, debajo del campo que nombra, con lo escrito intacto y sin acuse; si el modal es un asistente de pasos, vuelve al paso de ese campo.**

Resuelve que la persona corrija sin volver a cargar todo. En el alta de EJ-N4.20, un 422 que nombra el código lleva el asistente al paso 1; uno que nombra una progresiva, al paso 2. **Qué no es:** cerrar el modal y mostrar el error en la lista, ni el silencio. Si el servidor no respondió, la pantalla lo dice («No se pudo guardar: el servidor no respondió. Lo escrito sigue aquí; pruebe de nuevo.») y no hay acuse. En la baja, que no tiene modal propio, el rechazo va arriba de la lista: «No se dio de baja: …». La guarda que pregunta antes de la baja es de [T-N4.4.2](#t-n4-4-2); el botón deshabilitado mientras la acción corre, de [T-N4.4.6](#t-n4-4-6); el texto de cada aviso, de [T-N4.2.3](#t-n4-2-3).

El artefacto que deja la sección, el ABM con acuses que dicen la verdad, cierra el capítulo: la persona carga, encuentra, corrige y da de baja, y lo que la pantalla afirma es lo que hay en la base. Cómo se comprueba con una persona de carga real que completa el alta sin ayuda es de [U-N4.7](#u-n4-7).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | «Tramo RN99990040 guardado.», «Tramo RN99990030 actualizado.» y «Tramo RN99980210 dado de baja.», cada uno con el sí del servidor (HC-2, HC-4; la baja es del ejemplo, sin historia en el caso) | Fuera del diccionario: con un 422, ningún acuse; el mensaje queda en su campo |
| E2 | «Bacheo guardado en el tramo RN99990020, progresiva 3,25 km.», que da la lista sólo si el bacheo está entre los que devolvió la API (HC-5) | Fuera del diccionario: igual que en E1 |
| E3 | No aplica: QGIS confirma su propia edición | — |
| E4 | En otra computadora, el acuse aparece sólo si la API de esa computadora respondió; con la API caída, el aviso de que no respondió | — |
| E5 | Fuera del compromiso: sin señal no hay respuesta del servidor, y la captura de un toque necesita otra forma de acuse, de la guía 7 ([T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->; en esta guía, como contexto, [U-N4.8](#u-n4-8)) | C2: cliente MAUI |
| E6, E7 | No aplica: E6 es revisión en oficina; E7 es anterior al código | — |

En C1 no hay diferencia de contenido. Con C, «el acuse sólo con el 2xx, y la lista vuelta a leer» entra a la especificación con la prueba que pone el acuse antes de tiempo y queda en rojo.

#### 4. Ejemplos concretos

**EJ-N4.20 (AC, ver la [apertura](#u-n4-3)): los acuses del ABM.** El cliente del panel devuelve qué pasó con cada envío; sólo `Hecho` lleva a un acuse (completo, se escribe a mano):

```csharp
// src/EJ-N4.20.Tramos.Panel/Api/ClienteDeTramos.cs
using System.Net;
using System.Net.Http.Json;
using Tramos.Contracts;
using Tramos.Panel.Datos;

namespace Tramos.Panel.Api;

/// <summary>
/// El panel habla con la API por HTTP, como cualquier otro cliente: no referencia Application ni Domain (sólo
/// Contracts). Las reglas del tramo las decide la API; el panel muestra lo que ella responde.
/// La dirección de la API sale de la configuración («Api:BaseUrl»); en desarrollo, la del mismo equipo (loopback).
/// </summary>
public class ClienteDeTramos
{
    private readonly HttpClient _http;

    public ClienteDeTramos(HttpClient http) => _http = http;

    /// <summary>Una página de la lista, como la pide la dirección del panel; null si la API no respondió bien.</summary>
    public async Task<PaginaDeTramosResponse?> PaginaAsync(EstadoDeLaLista estado, CancellationToken ct = default)
    {
        try
        {
            return await _http.GetFromJsonAsync<PaginaDeTramosResponse>(estado.ConsultaDeLaApi, ct);
        }
        catch (HttpRequestException)
        {
            return null;
        }
    }

    /// <summary>Un tramo por su Id. SinRespuesta si la API no respondió; Tramo en null si no existe.</summary>
    public async Task<(bool SinRespuesta, TramoResponse? Tramo)> ObtenerAsync(Guid id, CancellationToken ct = default)
    {
        try
        {
            using var respuesta = await _http.GetAsync($"api/tramos/{id}", ct);
            if (respuesta.StatusCode == HttpStatusCode.NotFound)
                return (false, null);
            respuesta.EnsureSuccessStatusCode();
            return (false, await respuesta.Content.ReadFromJsonAsync<TramoResponse>(ct));
        }
        catch (HttpRequestException)
        {
            return (true, null);
        }
    }

    public Task<ResultadoDelEnvio> AltaAsync(AltaDeTramoRequest pedido, CancellationToken ct = default) =>
        EnviarAsync(() => _http.PostAsJsonAsync("api/tramos", pedido, ct), ct);

    public Task<ResultadoDelEnvio> ModificarAsync(Guid id, ModificacionDeTramoRequest pedido, CancellationToken ct = default) =>
        EnviarAsync(() => _http.PutAsJsonAsync($"api/tramos/{id}", pedido, ct), ct);

    public Task<ResultadoDelEnvio> DarDeBajaAsync(Guid id, CancellationToken ct = default) =>
        EnviarAsync(() => _http.DeleteAsync($"api/tramos/{id}", ct), ct);

    /// <summary>Un envío que cambia algo: sólo un 2xx es Hecho. Lo demás es Rechazado (con lo que dijo la API) o SinRespuesta.</summary>
    private static async Task<ResultadoDelEnvio> EnviarAsync(Func<Task<HttpResponseMessage>> enviar, CancellationToken ct)
    {
        HttpResponseMessage respuesta;
        try
        {
            respuesta = await enviar();
        }
        catch (HttpRequestException)
        {
            return new ResultadoDelEnvio.SinRespuesta();
        }

        using (respuesta)
        {
            if (respuesta.IsSuccessStatusCode)
                return new ResultadoDelEnvio.Hecho(respuesta.Headers.Location);
            return new ResultadoDelEnvio.Rechazado(await Rechazo.LeerAsync(respuesta, ct));
        }
    }
}

/// <summary>Lo que pasó con un envío. El acuse sólo se da con Hecho: es el resultado, no la intención.</summary>
public abstract record ResultadoDelEnvio
{
    /// <summary>Hecho; en un alta, con la ubicación del recurso nuevo que devolvió el servidor.</summary>
    public sealed record Hecho(Uri? Ubicacion) : ResultadoDelEnvio;

    public sealed record Rechazado(Rechazo Rechazo) : ResultadoDelEnvio;

    public sealed record SinRespuesta : ResultadoDelEnvio;
}
```

Se registra en el `Program.cs` del panel como el de bacheos ([T-N4.3.1](#t-n4-3-1)), con `AddHttpClient<ClienteDeTramos>`. En el componente del ABM (completo en [T-N4.3.2](#t-n4-3-2)), el alta da el acuse sólo en la rama `Hecho`, con el código del tramo que pide a la API, y si no, deja el asistente en el paso del campo rechazado. Es `DarDeAltaAsync`, el fragmento que se leyó en [T-N4.3.2, parte 4](#t-n4-3-2).

La modificación (`GuardarCambiosAsync`) y la baja (`DarDeBajaAsync`) siguen la misma forma: el acuse en la rama `Hecho` («Tramo … actualizado.», «Tramo … dado de baja.»), el rechazo en su lugar y `LeerAsync()` después.

Resultado esperado, de la corrida. Con una API falsa (`SALIDA.md`, paso 4), el alta escrita como `rn99990040` hace cuatro pedidos: la lista, el alta, el tramo guardado y la lista otra vez; el acuse dice el código como lo guardó el servidor:

```text
  Passed Con_201_hay_acuse_con_el_codigo_que_guardo_el_servidor_y_la_lista_se_vuelve_a_leer [347 ms]
  Standard Output Messages:
   el panel pidió: GET /api/tramos/pagina?page=1&size=10&orden=codigo
   el panel pidió: POST /api/tramos {"codigo":"rn99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
   el panel pidió: GET /api/tramos/441d87dc-e90e-4586-b513-3cbc34b80b6c
   el panel pidió: GET /api/tramos/pagina?page=1&size=10&orden=codigo
```

Con un 422 del destino, el mensaje queda en el modal, debajo del destino, con lo escrito (`value="20"`), y sin acuse (paso 4):

```text
   <div class="form__row"><label class="form__label" for="alta-destino">Progresiva de destino (km)</label>
                         <input class="form__input" id="alta-destino" type="number" step="0.001" aria-invalid="true" aria-describedby="alta-destino-error" value="20" blazor:onchange="67">
                         <p class="form__error" id="alta-destino-error">La progresiva de destino tiene que ser mayor que la de origen.</p></div>
```

Contra la API de verdad, por loopback (paso 8, corrida del 2026-12-10, `SALIDA.md` paso 21: 5 de 5 en la tanda):

```text
  Passed El_alta_con_una_ruta_que_no_existe_deja_el_mensaje_de_la_API_en_el_codigo [479 ms]
   …
   Mensaje al lado del código: La ruta RN1234 no existe.
  Passed El_alta_valida_da_acuse_con_el_codigo_guardado_y_el_total_sube [256 ms]
   …
   Acuse: Tramo RN99990040 guardado.; 24 tramos · página 1 de 3
  Passed La_baja_de_un_tramo_con_bacheos_la_rechaza_la_API_y_la_de_uno_sin_bacheos_da_acuse [77 ms]
  Standard Output Messages:
   1 tramo · página 1 de 1: RN99990020
   No se dio de baja: El tramo RN99990020 tiene bacheos: no se puede dar de baja.
   1 tramo · página 1 de 1: RN99980210
   Tramo RN99980210 dado de baja.
```

«24 tramos» al lado del acuse es la lista vuelta a leer: antes del alta eran 23. La pantalla del ABM no se vio en un navegador; lo que se ve aquí es lo que dibujó bUnit (ver la [apertura](#u-n4-3)).

**La falla provocada 1 de EJ-N4.20: el acuse por la intención.** Se pone el acuse antes de llamar a la API:

```diff
         var pedido = new AltaDeTramoRequest(alta.Codigo, Vacio(alta.Superficie), alta.Origen, alta.Destino);
+        acuse = "Tramo guardado.";
         var resultado = await Api.AltaAsync(pedido);
```

Con el cambio hecho, dentro del SDK (ver «Cómo se corre» en la [apertura](#u-n4-3)):

```bash
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --filter FullyQualifiedName~AbmDeTramosTests --logger console\;verbosity=detailed
```

Con el 422 del alta, el acuse verde queda en la pantalla junto al error, y la prueba que lo mira queda en rojo (paso 11, `rc=1`):

```text
  Failed Un_422_del_alta_queda_en_el_modal_al_lado_de_su_campo_y_sin_acuse [46 ms]
  Error Message:
     sin acuse
  Expected: <empty>
  But was:  < <AngleSharp.Html.Dom.HtmlParagraphElement> >
Total tests: 13
Passed: 12
Failed: 1
```

Con un 201 la falla no se ve: el acuse sale igual, sólo que antes. La única prueba que la detecta es la del rechazo.

Cómo se provoca y cómo se deshace (`SALIDA.md`, paso 18): `cp` guarda el archivo antes del cambio y lo devuelve después; el `diff` sin salida y las 13 pruebas en verde lo confirman.

```bash
cp src/EJ-N4.20.Tramos.Panel/Components/Abm/AbmDeTramos.razor /tmp/AbmDeTramos.razor.orig
sed -i '/var resultado = await Api.AltaAsync(pedido);/i\        acuse = "Tramo guardado.";' src/EJ-N4.20.Tramos.Panel/Components/Abm/AbmDeTramos.razor
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --filter FullyQualifiedName~AbmDeTramosTests   # rc 1: 1 de 13 en rojo
cp /tmp/AbmDeTramos.razor.orig src/EJ-N4.20.Tramos.Panel/Components/Abm/AbmDeTramos.razor
diff -u /tmp/AbmDeTramos.razor.orig src/EJ-N4.20.Tramos.Panel/Components/Abm/AbmDeTramos.razor   # rc 0
dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --filter FullyQualifiedName~AbmDeTramosTests   # rc 0: 13 de 13
```

**EJ-N4.11 (AC, ver [T-N4.3.1](#t-n4-3-1)): el acuse desde la lista del servidor.** El formulario no da el acuse: con el 201 va a la lista con el Id nuevo, y la lista lo busca entre los bacheos que devolvió la API (completa, se escribe a mano):

```razor
@* src/EJ-N4.11.Tramos.Panel/Components/Pages/ListaDeBacheos.razor *@
@page "/bacheos"
@inject ClienteDeBacheos Api

<PageTitle>Bacheos · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">Bacheos</span>
</nav>

<div class="head">
    <div>
        <h1>Bacheos <em>en la red</em></h1>
        <p>Los baches detectados en cada tramo, y si ya se repararon.</p>
    </div>
    <div class="head__actions">
        @* Ir a otra pantalla es un enlace, aunque se vea como botón. *@
        <a class="btn btn--primario" href="bacheos/nuevo">Nuevo bacheo</a>
    </div>
</div>

<div class="section-label">
    <h2>Todos los bacheos</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
    @if (bacheos is not null)
    {
        <span class="section-label__count">@bacheos.Count @(bacheos.Count == 1 ? "bacheo" : "bacheos")</span>
    }
</div>

@* La cuarta zona, el contenido: el acuse arriba y la lista debajo. *@
<div class="contenido">
    @* El acuse sale de la lista que devolvió el servidor, no de la pantalla del alta: si el bacheo no está, no hay acuse.
       La región viva está siempre, vacía hasta el acuse. *@
    <div role="status">
        @if (guardado is not null)
        {
            <p class="msg-state msg-state--ok" data-acuse>
                Bacheo guardado en el tramo @guardado.Tramo, progresiva @Formato.Km(guardado.ProgresivaKm).
            </p>
        }
    </div>

    @if (bacheos is null)
    {
        <p class="msg-state msg-state--error" role="alert">No se pudo leer la lista: el servidor no respondió. <a href="bacheos">Reintentar</a></p>
    }
    else if (bacheos.Count == 0)
    {
        <p class="msg-state">Todavía no hay bacheos cargados. Registre el primero con «Nuevo bacheo».</p>
    }
    else
    {
        <div class="table-wrap">
            <table class="dtable">
                <thead>
                    <tr><th scope="col">Tramo</th><th scope="col">Progresiva</th><th scope="col">Área</th><th scope="col">Estado</th></tr>
                </thead>
                <tbody>
                    @foreach (var bacheo in bacheos)
                    {
                        <tr>
                            <td>@bacheo.Tramo</td>
                            <td>@Formato.Km(bacheo.ProgresivaKm)</td>
                            <td>@Formato.M2(bacheo.AreaM2)</td>
                            <td>@bacheo.Estado</td>
                        </tr>
                    }
                </tbody>
            </table>
        </div>
    }
</div>

@code {
    /// <summary>El Id del bacheo recién guardado, si se llegó aquí desde el alta. Se lee como texto y se convierte a mano.</summary>
    [SupplyParameterFromQuery(Name = "nuevo")]
    public string? Nuevo { get; set; }

    private IReadOnlyList<BacheoResponse>? bacheos;
    private BacheoResponse? guardado;

    protected override async Task OnParametersSetAsync()
    {
        bacheos = await Api.TodosAsync();
        guardado = Guid.TryParse(Nuevo, out var id) ? bacheos?.FirstOrDefault(b => b.Id == id) : null;
    }
}
```

Resultado esperado: `curl` a `/bacheos?nuevo=0b1c2d3e-0000-4000-8000-000000000325` trae «Bacheo guardado en el tramo RN99990020, progresiva 3,25 km.» con la lista de dos bacheos (`EJ-N4.11/SALIDA.md`, paso 10); con un Id que no está en la lista, no hay acuse (paso 4, `ListaDeBacheosTests`). El acuse depende de la lista del servidor, no de la pantalla del alta: si alguien escribe a mano `?nuevo=` con un Id inventado, la lista no lo encuentra y no dice nada.

#### 5. Preguntas guía

- ¿En qué rama del código se escribe el acuse, y qué pasa en las otras dos?
  - *Pista:* [T-N4.3.5, parte 2](#t-n4-3-5), primer bloque; en la parte 4, `ClienteDeTramos` y el fragmento del alta del componente.
- ¿Qué lista ve la persona al lado del acuse, y de dónde salió?
  - *Pista:* el primer bloque de la [parte 2](#t-n4-3-5) y la cuenta de tramos del «Resultado esperado» contra la API de verdad (paso 8), en la parte 4.
- Te pasan un ABM cuyas pruebas pasan todas con la API respondiendo 201: ¿qué prueba falta para saber si el acuse es del resultado o de la intención?
  - *Pista:* la falla provocada 1 de EJ-N4.20, en la [parte 4](#t-n4-3-5), y la frase que la cierra.
- La persona escribió ` rn99990040 `: ¿qué código dice el acuse, y por qué?
  - *Pista:* el segundo bloque de la [parte 2](#t-n4-3-5) y el alta con la API falsa (paso 4) en la parte 4.
- ¿Cuándo no aplica? Cuando no hay servidor que confirme: una captura sin señal (E5) necesita un acuse de otra clase, «guardado en el teléfono, pendiente de enviar», que es de la guía 7. Y en una acción que no cambia nada, como filtrar, no hay nada que acusar.
  - *Pista:* la fila E5 de la [parte 3](#t-n4-3-5) y el «Qué no es» del primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Tramo guardado.» apenas se aprieta el botón | «Tramo RN99990040 guardado.» con el 201, con el código que guardó el servidor |
| Después del alta, la lista suma el tramo en memoria | La lista se pide otra vez a la API: «24 tramos» |
| Con un 422, el modal se cierra y el error aparece en la lista | El modal queda, con el mensaje en su campo y lo escrito intacto |
| Sin respuesta, no pasa nada | «No se pudo guardar: el servidor no respondió. Lo escrito sigue aquí; pruebe de nuevo.» |
| El acuse con `role="status"` nace dentro de un `@if`, junto con su texto | El contenedor del acuse está siempre, vacío hasta el sí, para que el lector de pantalla ya lo conozca cuando cambia: Microsoft lo pide para la región que anuncia los errores, «Keep the wrapper rendered even when there are no errors, so the live region exists before its content changes» (`MS-FV`, «Display validation messages»), y vale igual para la que anuncia el acuse (criterio de esta guía). Así lo hacen EJ-N4.20 y EJ-N4.11 (sus `SALIDA.md`, pasos 15 y 14: con el archivo de antes, las pruebas que miran la región vacía fallan); el anuncio por un lector de pantalla, SIN VERIFICAR |

**Antipatrones.** El acuse antes del `await`; el acuse armado con lo tipeado; sumar a la lista en memoria lo que se acaba de mandar; un acuse genérico («Operación exitosa») que no nombra qué se hizo; tratar «sin respuesta» como «hecho».

**Puntos clave.**
- El acuse se escribe en la rama del sí del servidor, y en ninguna otra.
- Nombra lo que guardó el servidor, no lo que se escribió.
- Después de cada acción, la lista se vuelve a leer.
- El rechazo queda donde se pidió la acción; la falta de respuesta también se dice.

#### 7. Anexo

Plantilla comentada de los acuses de un ABM:

| Acción | Respuesta que da el acuse | Texto del acuse | Si es rechazo | Si no hay respuesta | Pregunta que lo completa |
| --- | --- | --- | --- | --- | --- |
| Alta | 201 con la ubicación | «Tramo {código guardado} guardado.» | En el modal, en su campo y en su paso | En el modal, abajo | ¿De dónde sale el código del acuse? |
| Modificación | 204 | «Tramo {código} actualizado.» | En el modal, en su campo | En el modal, abajo | ¿Qué lista se vuelve a leer? |
| Baja | 204 | «Tramo {código} dado de baja.» | Arriba de la lista: «No se dio de baja: {mensaje}» | Arriba de la lista: el tramo sigue | ¿Qué nombra la guarda antes de mandar? ([T-N4.4.2](#t-n4-4-2)) |

**Lista de verificación.**
- [ ] El acuse se escribe sólo en la rama del 2xx (lectura del código).
- [ ] Una prueba con 422 espera que no haya acuse, y queda en rojo si el acuse se pone antes de llamar.
- [ ] El acuse nombra el dato que guardó el servidor.
- [ ] Después de cada acción, la prueba ve un segundo pedido de la lista.
- [ ] Sin respuesta, la pantalla lo dice y no da acuse.

**Fuentes.** `MS-FV` (la cita completa, en las fuentes de [T-N4.3.1](#t-n4-3-1)), «Display validation messages». Repositorio de guías: `01-Marco-De-Referencia/Caso-De-Estudio.md` §4; `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo/SALIDA.md`, corridas del 2026-12-09.
