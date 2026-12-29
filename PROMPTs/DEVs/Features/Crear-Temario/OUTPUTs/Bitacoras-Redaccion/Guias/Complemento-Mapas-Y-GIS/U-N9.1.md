<a id="u-n9-1"></a>
## U-N9.1 Mapas, APIs de mapas y GIS

Marca PPS: esencial (relevamiento con geometría)

**Qué es.** En el proyecto hay varias piezas que «tienen que ver con mapas»: una biblioteca que dibuja en el navegador, un fondo de calles, una base de datos que guarda líneas, un programa de escritorio. No hacen lo mismo. Unas sólo **muestran** dónde está algo; otras **guardan, corrigen y analizan** lo que tiene ubicación. Esta unidad separa esas dos clases y ubica cada pieza del caso de estudio en su lugar, antes de escribir una línea de código.

**Para quién.** El practicante que trabaja sobre la ubicación del tramo: quien arma el mapa del panel, donde alguien de consulta ve los tramos (E1), y quien conecta QGIS a la base, donde el técnico corrige el dibujo de un tramo con su propia cuenta (E3). Sirve también a quien lee la guía 3, que toma este vocabulario en [T-N7.3.2](#t-n7-3-2)<!-- etapa 6 -->, y a quien planifica el trabajo desde el problema (E7): es parte del incremento I0, el que va del problema a la lista de tareas, sin código (marco de referencia, [§5](#mr-incrementos)). Los escenarios E1 a E7 y los contextos C1 a C5 que usan las secciones son los del marco ([§2](#mr-escenarios) y [§3](#mr-contextos)); C2 es el cliente, web o teléfono sin conexión; C3, el alcance (el compromiso o los Bloques del Plan, que el marco define en [§9](#mr-glosario)); C5, el estado de carga del dato (datos parciales).

**Qué deja.** Clasificar cada pieza del proyecto como API de mapas, GIS o ninguna de las dos, y justificar cada clase con la necesidad que cubre, en una tabla. Se comprueba con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero»: la tabla se defiende ante un compañero y se compara con EJ-N9.1.

**Qué hay que saber antes.** El glosario del caso: tramo, ruta y progresiva (marco de referencia, [§9](#mr-glosario), «Tramo»). Nada técnico. Para correr las búsquedas de EJ-N9.1 hace falta una copia del repositorio de guías y una terminal: clonar se aprende en [U-N6.1](#u-n6-1)<!-- etapa 6 -->, y abrir una terminal se da por sabido (ninguna unidad del temario lo enseña).

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; este complemento la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para este complemento, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**Ejemplo base.** EJ-N9.1 atraviesa las tres secciones. Se presenta aquí una vez, y cada sección usa sus filas.

**EJ-N9.1 (AC, construido, con `SALIDA.md`).** Demuestra la clasificación de las siete piezas del proyecto (Leaflet, el fondo de OpenStreetMap, el componente de mapa del panel, la API .NET, NetTopologySuite, PostgreSQL con PostGIS y QGIS) como API de mapas, GIS o ninguna, con la necesidad que cubre cada una, la capa del esquema donde va y el archivo de la solución donde ya está. Es un ejemplo sin código: una tabla en `Piezas.md`, y lo que la comprueba son ocho búsquedas de texto sobre el repositorio, que confirman la columna «Dónde está en esta solución». Precondiciones: una copia del repositorio de guías, bash y git; nada se compila ni se corre en contenedores. Resultado esperado: las ocho búsquedas dan lo que dice la tabla; la que busca el fondo de calles en EJ-N4.21 termina con código de salida 1, «no encontré nada», y la que busca QGIS en los proyectos de código encuentra un solo archivo, que no es una dependencia. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.1-Piezas/` del repositorio de guías (`README.md`, `Piezas.md`, `SALIDA.md`); las búsquedas se corrieron sobre la revisión `372f648`, la que trae EJ-N9.1, el 2026-12-09.

Cómo se usa (`README.md` del ejemplo): leé la tabla de `Piezas.md` tapando las columnas «Clase» y «Por qué», clasificá cada pieza vos, compará, y defendé tu tabla ante un compañero. Después corré las búsquedas de `SALIDA.md` desde la raíz del repositorio.

**Temas.** [T-N9.1.1 API de mapas](#t-n9-1-1) · [T-N9.1.2 GIS / SIG](#t-n9-1-2) · [T-N9.1.3 Piezas en el esquema de capas](#t-n9-1-3)

<a id="t-n9-1-1"></a>
### T-N9.1.1 API de mapas

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E1, E7 · Ejemplos: EJ-N9.1 (AC, ver [U-N9.1](#u-n9-1), «Ejemplo base»)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer cuándo una pieza del proyecto sólo muestra dónde está algo sobre un fondo de calles, y a separar lo que hace el proveedor del mapa de lo que hace el sistema propio.

**Qué se necesita.** El glosario del caso y, si querés ver la biblioteca, un navegador.

El panel del caso tiene que mostrar los tramos sobre un mapa: quien consulta quiere ver dónde está el tramo `RN99990020` (valor ILUSTRATIVO del caso), no leer sus coordenadas. Dibujar un mapa desde cero (las calles, el zoom, el arrastre) es un trabajo enorme, y no es lo que el caso tiene que construir. Para eso existen las APIs de mapas: bibliotecas y servicios que ponen un mapa interactivo en la aplicación y dibujan encima lo que se les pasa. Esta sección define esa clase de pieza, con su fondo de calles y con el uso que le da el organismo, el visualizador. La sección siguiente define la otra clase, el GIS, que es justo lo que una API de mapas no hace.

#### 2. Definición

**¿Qué uso para dibujar los tramos sobre un fondo de calles en el navegador?**

**Respuesta: una API de mapas, una biblioteca o un servicio que pone un mapa interactivo en la aplicación y dibuja sobre él, sin que el proyecto construya la cartografía.**

API (*Application Programming Interface*) es la parte de un programa que otro programa usa para pedirle algo; acá, las funciones que el panel llama para crear el mapa y agregarle líneas. Resuelve mostrar dónde está algo: un punto, una línea, un área, con zoom y arrastre. En el proyecto la API de mapas es **Leaflet**, una biblioteca de JavaScript (código que corre en el navegador) que el Plan de Trabajo de la PPS elige: «Leaflet con fondo OpenStreetMap». Su página la presenta así: «Leaflet is the leading open-source JavaScript library for building powerful interactive maps» (leafletjs.com). La versión que fija el repositorio de guías es la 1.9.4, la última de la serie 1.x: «Leaflet 1.9.4 is the last 1.x release» (Leaflet, *Install*). **Qué no es:** un GIS. Leaflet no guarda los tramos, no los mide ni los cruza con otras capas: dibuja lo que se le pasa y lo olvida cuando se cierra la página. Tampoco sabe si un tramo está vigente o dado de baja: eso lo decide quien le pasa los datos ([T-N9.1.2](#t-n9-1-2)).

**¿De dónde salen las calles que se ven debajo de los tramos?**

**Respuesta: de un servicio de teselas, el proveedor del fondo, que entrega el mapa de calles ya dibujado en recortes cuadrados.**

Una **tesela** es cada recorte cuadrado de imagen con que se arma el fondo; cómo las pide y las ubica Leaflet se ve en [T-N9.4.1](#t-n9-4-1). Su clase es API de mapas (el servicio del fondo); en la tabla de EJ-N9.1 figura como «Servicio de mapas». Resuelve que quien mira reconozca dónde está el tramo, por las rutas, los pueblos y los ríos que lo rodean. En el proyecto el fondo es el de OpenStreetMap, que el glosario del Plan define como «Cartografía libre usada como mapa de fondo, con atribución y dentro de su política de uso». **Qué no es:** un dato del proyecto. El fondo no está en la base del caso, no se edita y no se elige tramo por tramo; y no se usa sin condiciones: la atribución visible y la política de uso del servidor público se tratan en [T-N9.4.6](#t-n9-4-6), y por qué ese servidor no sirve sin señal, en [T-N9.5.1](#t-n9-5-1).

**¿Qué le pide el organismo al mapa de su panel?**

**Respuesta: un visualizador rápido, un mapa web liviano de consulta, sin análisis ni edición.**

Es el uso que el proyecto le da a la API de mapas: el glosario del Plan llama «Visualizador rápido» al «mapa web liviano de consulta, sobre OpenStreetMap; sin análisis ni edición». Resuelve la consulta de E1: ver los tramos, ocultar o mostrar un tipo, sin poder cambiar nada. En la solución, el visualizador es un **componente** del panel (una pieza de interfaz reutilizable de Blazor, el marco de la guía 1), `MapaTramo`, que aloja a Leaflet y le pasa los tramos; cómo cruza el dato de C# a JavaScript es de [U-N4.10](#u-n4-10)<!-- etapa 6 -->. **Qué no es:** el lugar donde se corrige un tramo. Quien quiera cambiar la línea de un tramo no lo hace en el visualizador, sino en el GIS de escritorio ([T-N9.1.2](#t-n9-1-2)). Tampoco es una API de mapas: es la aplicación que usa una.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta (nivel 1) ve los tramos sobre el fondo de calles en el visualizador del panel, y no puede cambiarlos | C3: el compromiso es el incremento «sin datos espaciales»; el mapa entra con el Bloque 1 (I6). C5: un tramo sin geometría no aparece en el mapa, y eso no prueba que el mapa falle |
| E2 | Un bacheo se ubica sobre su tramo; mostrarlo en el mapa es la misma clase de pieza | C3: igual que E1; el mapa es del Bloque 1, y el control para mostrar u ocultar cada tipo, del Bloque 2 |
| E3 | Ninguna pieza de este tema edita: el técnico corrige en QGIS ([T-N9.1.2](#t-n9-1-2)) | — |
| E4 | No aplica: levantar el sistema desde cero no depende de la clase de las piezas | — |
| E5 | El mapa en el camino usa la misma clase de pieza, Leaflet, pero el fondo tiene que salir de teselas propias ([U-N9.5](#u-n9-5)) | C2: la web Blazor Server no funciona sin conexión; en el teléfono sin señal, el fondo tiene que estar en el aparato |
| E6 | No aplica: agrupar observaciones cercanas es análisis, y el análisis es del GIS ([T-N9.1.2](#t-n9-1-2), [T-N9.5.3](#t-n9-5-3)) | — |
| E7 | Saber que el mapa es una API de mapas evita planificar «construir un mapa»: la tarea es integrar Leaflet y su fondo | — |

#### 4. Ejemplos concretos

**EJ-N9.1, las filas de la API de mapas.** De la tabla de `Piezas.md` (entera en [T-N9.1.3](#t-n9-1-3)), las tres piezas de este tema:

| Pieza | Clase | Por qué: la necesidad que cubre |
| --- | --- | --- |
| Leaflet 1.9.4 (biblioteca de JavaScript) | API de mapas, del lado del navegador | Mostrar dónde está un tramo, sin escribir el dibujo de un mapa |
| Teselas de OpenStreetMap (el fondo de calles) | Servicio de mapas (el proveedor del fondo) | Que quien mira reconozca dónde está el tramo |
| El componente de mapa del panel (`MapaTramo`, en Blazor) | Ninguna: es la aplicación que usa la API de mapas | Es el «visualizador rápido» que pide el organismo: un mapa de consulta, «sin análisis ni edición» |

Lo que comprueba esas filas en la solución son las búsquedas 2 a 4 de `SALIDA.md`. Desde la raíz del repositorio de guías:

```text
$ grep -n "\"leaflet\"" Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/package.json ; echo "rc=$?"
15:    "leaflet": "1.9.4"
rc=0

$ grep -n "L.tileLayer\|tileLayer(" Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/src/*.ts ; echo "rc=$?"
rc=1

$ grep -rln "tile.openstreetmap.org" Ejemplos --include=*.ts --include=*.js --include=*.razor --include=*.cs --include=*.html --exclude-dir=node_modules --exclude-dir=bin --exclude-dir=obj ; echo "rc=$?"
Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/src/contenido/index.html
Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/mapa-capa/anfitrion/index.html
rc=0
```

`rc` es el código de salida de `grep`, que imprime el `echo "rc=$?"` del final de cada orden: 0 quiere decir que encontró algo y 1, que no. La primera búsqueda muestra que Leaflet ya es una dependencia del proyecto del mapa, con la versión fija. La segunda da `rc=1` a propósito: el mapa de EJ-N4.21 todavía dibuja sin fondo. La tercera busca sólo en el código (`--include`) quién nombra el servidor público de OpenStreetMap, y encuentra dos páginas del complemento y ninguna de la guía 1: la de EJ-N9.6 ([U-N9.4](#u-n9-4)), que lo usa de fondo cuando se le pide con `?fondo=osm`, y la de EJ-N9.8 ([U-N9.5](#u-n9-5)), que lo usa sólo en su falla provocada. Sin el `--include`, la búsqueda encuentra también los textos que la citan, como la propia `SALIDA.md`. Ninguna prueba que el fondo esté bien puesto: el fondo, con su atribución visible, lo monta EJ-N9.6. La salida completa está en `SALIDA.md`, §3.

#### 5. Preguntas guía

- ¿Qué hace el proveedor del mapa y qué hace el sistema propio cuando quien consulta abre el tramo `RN99990020` en el panel?
  *Pista:* parte 2, el segundo y la tercera pregunta, y la fila «La API .NET» de la tabla entera, en la parte 4 de [T-N9.1.3](#t-n9-1-3).
- Un compañero escribe en su tabla: «Leaflet guarda los tramos del organismo». ¿Qué le corregís, y qué pieza hace lo que él cree?
  *Pista:* parte 2, el «qué no es» de la primera pregunta, y la primera pregunta de [T-N9.1.2](#t-n9-1-2).
- ¿Qué muestra hoy el mapa de EJ-N4.21 debajo de los tramos, y qué búsqueda te lo dice sin abrir el navegador?
  *Pista:* parte 4, la segunda y la tercera búsqueda, y el párrafo que las lee.
- ¿Cuándo no alcanza una API de mapas?
  *Pista:* parte 3, fila E6, y la primera pregunta de la parte 2 de [T-N9.1.2](#t-n9-1-2).
- ¿Cuándo no aplica? Cuando lo que hay que responder no necesita ver la ubicación. Una lista de los tramos de una ruta ordenados por progresiva se lee en una tabla, sin mapa.
  *Pista:* el glosario del caso, marco de referencia, [§9](#mr-glosario), «Tramo» y «Geometría frente a progresiva».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Leaflet es el mapa del proyecto, donde están los tramos.» | «Leaflet es la API de mapas del panel: dibuja los tramos que le pasa el componente sobre el fondo de OpenStreetMap. Los tramos están en la base.» |
| «Construimos un mapa.» | «Integramos Leaflet 1.9.4 en el componente del panel, con el fondo de OpenStreetMap y su atribución.» |

**Antipatrones.** Llamar «mapa» a todo lo que tiene ubicación, sin decir si muestra o gestiona. Poner en la tabla una biblioteca sin versión. Tratar el fondo de calles como un dato propio que se puede usar sin condiciones. Escribir en el visualizador una función de edición.

**Puntos clave.**
- Una API de mapas muestra; no guarda ni analiza.
- El fondo de calles es de un proveedor externo, con sus condiciones de uso.
- El visualizador del panel es la aplicación que usa la API de mapas: consulta, sin análisis ni edición.

#### 7. Anexo

**Las columnas de la tabla que completa este tema.** La tabla entera, con todas sus columnas, se comenta en [T-N9.1.3](#t-n9-1-3); la columna «Qué no es», en [T-N9.1.2](#t-n9-1-2).

| Columna | Pregunta que la completa | En la fila de Leaflet |
| --- | --- | --- |
| Pieza | ¿Cómo se llama, con qué versión, y qué clase de software es (biblioteca, servicio, programa, base)? | Leaflet 1.9.4 (biblioteca de JavaScript) |
| Qué hace en el proyecto | ¿Qué hace esta pieza en el caso, en una frase con un verbo? | Dibuja cada tramo como una línea sobre el mapa del panel |
| Clase | ¿Muestra (API de mapas), gestiona y analiza (GIS), o ninguna de las dos? | API de mapas, del lado del navegador |
| Por qué | ¿Qué necesidad del proyecto quedaría sin cubrir si la pieza no estuviera? | Mostrar dónde está un tramo, sin escribir el dibujo de un mapa |

**Lista de verificación para una fila de API de mapas.**
- [ ] La pieza muestra algo sobre un fondo cartográfico y no guarda datos propios.
- [ ] Tiene versión fija.
- [ ] Si trae un fondo, la fila nombra su proveedor y remite a sus condiciones de uso.
- [ ] El «por qué» es una necesidad del caso, no una cualidad de la pieza («es liviana», «es popular»).

**Fuentes.** Leaflet, página principal, [leafletjs.com](https://leafletjs.com/), y *Install*, [leafletjs.com/install.html](https://leafletjs.com/install.html), consultadas el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.1-Piezas/` (`Piezas.md` y `SALIDA.md`, búsquedas 2 a 4) y `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/package.json`; búsquedas sobre la revisión `372f648`.

<a id="t-n9-1-2"></a>
### T-N9.1.2 GIS / SIG

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E3, E1 · Ejemplos: EJ-N9.1 (AC, ver [U-N9.1](#u-n9-1), «Ejemplo base»)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer cuándo una pieza guarda, corrige y analiza información con ubicación, y a distinguir en el proyecto sus dos partes: la base de datos espacial y el programa de escritorio.

**Qué se necesita.** Haber leído [T-N9.1.1](#t-n9-1-1), porque el vecino de este tema es el visualizador.

El organismo no sólo quiere ver sus tramos: quiere corregir el dibujo de uno cuando está mal, saber cuánto mide y cruzar su red con otra información que tiene ubicación, como las escuelas de un departamento, una de las capas que nombra el Plan de Trabajo de la PPS. Nada de eso lo hace una API de mapas. Lo hace un GIS, o SIG en español: un sistema de información geográfica. En el proyecto el GIS tiene dos partes: PostgreSQL con PostGIS, la base que guarda y mide, y QGIS, el programa con que el técnico corrige y el organismo analiza. Esta sección define las dos y su diferencia con el visualizador.

#### 2. Definición

**¿Con qué cruzo la red con las escuelas de un departamento?**

**Respuesta: con un GIS (en español, SIG, sistema de información geográfica), un sistema que guarda información con ubicación y permite gestionarla, relacionarla y analizarla.**

Resuelve las preguntas que dependen de dónde está cada cosa respecto de otra: qué tramos pasan a menos de cierta distancia de una escuela, cuántos kilómetros de ruta hay en un departamento. El manual de QGIS lo define así: «A GIS is a system of computer hardware, computer software and geographical data», y agrega: «GIS is more than just software, it refers to all aspects of managing and using digital geographical data» (QGIS, *A Gentle Introduction to GIS*, «Introducing GIS»). En el proyecto, el sistema no construye análisis: los hace el organismo en su GIS. El Plan espera que pueda «hacer análisis más complejos con otros datos» desde QGIS, y su prueba de aceptación sólo comprueba que el cruce sea posible, el «cruce por ubicación con una capa externa»: «Las cláusulas comprueban que el acceso y el cruce son posibles; el análisis lo hace el organismo». Una **capa** es un conjunto de elementos del mismo tipo con su ubicación, como «los tramos» o «las escuelas»; qué tipo de geometría lleva cada capa se trata en [T-N9.2.1](#t-n9-2-1). **Qué no es:** el visualizador. El mapa del panel muestra los tramos «sin análisis ni edición» ([T-N9.1.1](#t-n9-1-1)): puede pintarlos sobre el fondo, pero no responde cuáles quedan cerca de una escuela.

**¿Dónde queda guardada la línea de un tramo de modo que se pueda medir y cruzar?**

**Respuesta: en una base de datos espacial, que en el proyecto es PostgreSQL con su extensión PostGIS.**

Una **extensión** es un agregado que suma tipos y funciones a la base sin cambiarla. PostGIS se presenta como «the open-source spatial extension for PostgreSQL», para «Store, index, query, and analyze geometry, geography, and raster data with SQL» (postgis.net). Resuelve que la línea del tramo quede guardada una sola vez, en una columna de tipo geometría, y que la base la mida y la cruce con otras capas con una consulta SQL (el lenguaje con que se le pide algo a una base de datos relacional). Los ejemplos de las guías usan la imagen `postgis/postgis:18-3.7`, con etiqueta fija. Cómo se declara la columna en el código es de [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->; cómo se levanta la base en un contenedor, de [U-N6.2](#u-n6-2)<!-- etapa 6 -->. **Qué no es:** un mapa; PostGIS no le muestra nada a nadie. Tampoco es **NetTopologySuite**, la biblioteca de geometría de .NET que da a C# el tipo `LineString` (una línea hecha de puntos) y, con su traductor para Npgsql, el conector de .NET con PostgreSQL, lleva esa línea a la columna: la biblioteca no guarda nada por su cuenta, y la clasificación la deja como «ninguna».

**¿Con qué programa corrige un técnico el dibujo de un tramo, sin programar?**

**Respuesta: con un GIS de escritorio, que en el proyecto es QGIS, conectado directamente a la base.**

Resuelve E3: el técnico abre la tabla de tramos como una capa, mueve los puntos de la línea y guarda, sin escribir código. El glosario del Plan define QGIS como el «SIG libre (GPL)» con que «los técnicos crean y corrigen la geometría» y «el organismo consulta y analiza la base»; la tabla de decisiones del Plan lo integra «por los datos, no por código (no depende de su versión)». La versión que fija este complemento es QGIS 3.44.16, la LTR (*Long Term Release*, la versión de soporte extendido): «Currently available binaries: LTR 3.44.16 and Latest 4.4.0» (QGIS, *Roadmap*). **Qué no es:** una pieza del código del proyecto. Ningún proyecto de la solución depende de QGIS: se conecta a la base con la cuenta individual de cada técnico y escribe sin pasar por la API. Por eso las reglas del dato tienen que vivir en la base, y no sólo en la aplicación ([T-N9.3.4](#t-n9-3-4)). Conectarlo y editar con autor y fecha es de [U-N9.3](#u-n9-3).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | La base espacial guarda la línea del tramo que el visualizador muestra; quien consulta no la cambia | C3: el compromiso va «sin datos espaciales»; la geometría del tramo entra con el Bloque 1 (I6). C5: un tramo cargado sin línea es un dato parcial, el «tramo incompleto» de I7 |
| E2 | El bacheo cuelga de un tramo; si lleva ubicación propia, la guarda la misma base | — |
| E3 | Es el escenario del tema: el técnico corrige la línea en QGIS, con su cuenta, sobre PostGIS | C3: las cuentas de técnico y de consulta son de los Bloques del Plan; se conectan en [U-N9.3](#u-n9-3) |
| E4 | PostGIS es la imagen de la base que se levanta desde cero ([U-N6.5](#u-n6-5)<!-- etapa 6 -->); QGIS es un programa de escritorio que se conecta después ([U-N9.3](#u-n9-3)) | — |
| E5 | No aplica: la captura en el camino es de la guía 7; este tema no la toca | — |
| E6 | Agrupar observaciones cercanas es un análisis por proximidad, trabajo de la base espacial ([T-N9.5.3](#t-n9-5-3)) | C3: es de la extensión opcional `X` |
| E7 | Saber que el GIS son dos piezas que ya existen evita planificar «hacer un GIS»: las tareas son declarar la columna, levantar la base y conectar QGIS | — |

#### 4. Ejemplos concretos

**EJ-N9.1, las filas del GIS.** De la tabla de `Piezas.md` (entera en [T-N9.1.3](#t-n9-1-3)):

| Pieza | Clase | Por qué: la necesidad que cubre |
| --- | --- | --- |
| NetTopologySuite 2.6.0 y su traductor para Npgsql 10.0.3 (paquetes NuGet, las bibliotecas de .NET que se bajan por nombre y versión) | Ninguna: son una biblioteca de geometría | Que el código de C# tenga un tipo para la geometría |
| PostgreSQL con PostGIS (imagen `postgis/postgis:18-3.7`) | GIS: la base de datos espacial | Que la geometría quede guardada una sola vez y que la base la mida y la cruce |
| QGIS 3.44.16 LTR (programa de escritorio) | GIS: el de escritorio | Corregir un dibujo sin programar, y cruzar la red con una capa externa |

Lo comprueban las búsquedas 5 a 9 de `SALIDA.md`, desde la raíz del repositorio de guías. Las tres que importan para la clase:

```text
$ grep -n "NetTopologySuite" Directory.Packages.props | grep PackageVersion ; echo "rc=$?"
22:    <PackageVersion Include="Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite" Version="10.0.3" />
46:    <PackageVersion Include="NetTopologySuite" Version="2.6.0" />
rc=0

$ grep -n "tramos_qgis" Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/esquema.sql ; echo "rc=$?"
82:  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'tramos_qgis') THEN
83:    CREATE ROLE tramos_qgis NOLOGIN;
87:GRANT SELECT ON "Zonas", "Rutas" TO tramos_aplicacion, tramos_qgis;
88:GRANT SELECT, INSERT, UPDATE ON "Tramos" TO tramos_aplicacion, tramos_qgis;
rc=0

$ grep -rli "qgis" Ejemplos --include=*.csproj --include=package.json --exclude-dir=node_modules ; echo "rc=$?"
Ejemplos/Complementos/Mapas/EJ-N9.10-Leer-KMZ/tests/EJ-N9.10.LeerKmz.Tests/EJ-N9.10.LeerKmz.Tests.csproj
rc=0
```

La primera muestra que NetTopologySuite es un paquete del código, con versión fija: una biblioteca, no un sistema. La segunda, que la base ya prevé un rol propio para QGIS, `tramos_qgis`, con lectura de zonas y rutas y escritura sobre la tabla de tramos. Ese permiso es por tabla: qué puede cambiar cada cuenta dentro del tramo lo fijan las cuentas por vía de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 --> (la de la aplicación no escribe la geometría) y el permiso por columna de [T-N9.3.2](#t-n9-3-2). El esquema de EJ-N5.8 no tiene columna `Geometria`; la suma EJ-N9.4, y en el mismo archivo, `db/geometria-y-permisos.sql`, cambia el `UPDATE` sobre la tabla entera por permisos de columna: `tramos_aplicacion` puede modificar todas las columnas del tramo menos `Geometria`. Su `SALIDA.md` lo muestra: en la tabla «qué puede cada cuenta» (paso 2), `UPDATE` de `Geometria` da `f` para `tramos_app`, y el `UPDATE` de la línea con esa cuenta sale con `permission denied for table Tramos` y `SQLSTATE: 42501` (paso 6). Es un rol `NOLOGIN`: nadie entra con él; reúne los permisos que reciben las cuentas individuales de los técnicos, que son sus miembros ([U-N9.3](#u-n9-3)). QGIS entra por la base. La tercera encuentra un solo archivo, y no es una dependencia: el proyecto de pruebas de EJ-N9.10 copia el KMZ de la carpeta de EJ-N9.3, que lleva «QGIS» en el nombre (`<None Include="..\..\..\EJ-N9.3-KMZ-En-QGIS\src\red-sintetica.kmz" …`). Ningún `PackageReference` ni dependencia de `package.json` nombra a QGIS: eso es lo que significa «integrado por los datos, no por código». Las búsquedas 6 y 7, en `SALIDA.md` §3, ubican el tipo `LineString` en `Tramo.cs` de EJ-N2.10 y la imagen `postgis/postgis:18-3.7` en once líneas de diez archivos, uno por ejemplo, en esa revisión. Con otro commit, los números de línea pueden cambiar; lo que la búsqueda de QGIS no tiene que encontrar es una dependencia.

#### 5. Preguntas guía

- ¿Qué comprueba la prueba de aceptación del Plan de Trabajo de la PPS sobre el análisis, y quién hace el análisis?
  *Pista:* parte 2, la primera pregunta, y la parte 2 de [T-N9.1.3](#t-n9-1-3), la segunda pregunta.
- Un compañero clasifica PostGIS como «el mapa del proyecto». ¿Qué le contestás, en dos frases, con la necesidad que cubre?
  *Pista:* parte 2, la segunda pregunta y su «qué no es»; la parte 6.
- ¿Por qué el rol `tramos_qgis` está en el esquema de la base y no en un archivo de configuración de la API, y quién entra con él?
  *Pista:* parte 2, la tercera pregunta, y la segunda búsqueda de la parte 4 con el párrafo que la lee.
- ¿Cuándo no hace falta abrir el GIS para responder una consulta?
  *Pista:* parte 2 de [T-N9.1.1](#t-n9-1-1), la tercera pregunta (el visualizador), y la fila E1 de la parte 3.
- ¿Cuándo no aplica? Cuando no hay nada que guardar, corregir ni cruzar por ubicación: ver dónde queda un tramo es trabajo del visualizador, y no justifica abrir QGIS.
  *Pista:* parte 3 de [T-N9.1.1](#t-n9-1-1), fila E1.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «QGIS es un mapa.» | «QGIS es el GIS de escritorio del organismo: con él se corrige y se analiza la geometría guardada en PostGIS. El visualizador del panel sólo la muestra, sin editarla.» |
| «PostGIS es una librería de mapas.» | «PostGIS es la extensión espacial de PostgreSQL: guarda la línea del tramo y la mide y la cruza con SQL. No muestra nada.» |

**Antipatrones.** Clasificar NetTopologySuite como GIS porque «tiene geometrías». Agregar una dependencia de QGIS a un proyecto de código. Dar por hecho que, porque el panel muestra los tramos, también los puede corregir. Hablar de «el GIS» como si fuera un solo programa.

**Puntos clave.**
- Un GIS guarda, gestiona, relaciona y analiza información con ubicación; una API de mapas sólo la muestra.
- En el proyecto, el GIS son dos piezas: PostGIS, la base que guarda y mide, y QGIS, el programa que corrige y analiza.
- QGIS entra por la base, con las cuentas de los técnicos, y no por el código.

#### 7. Anexo

**La columna que completa este tema.** Las columnas «Pieza», «Qué hace», «Clase» y «Por qué» se comentan en [T-N9.1.1](#t-n9-1-1); «Capa del esquema» y «Dónde está», en [T-N9.1.3](#t-n9-1-3).

| Columna | Pregunta que la completa | En la fila de QGIS |
| --- | --- | --- |
| Qué no es | ¿Con qué otra pieza la confundiría un compañero, y qué hace esa otra que esta no hace? | No es «el mapa» del panel: el visualizador muestra y QGIS gestiona |

**Lista de verificación para una fila de GIS.**
- [ ] La pieza guarda, corrige o analiza información con ubicación, y la fila dice cuál de las tres.
- [ ] Si es una biblioteca que sólo representa geometrías en el código, va como «ninguna».
- [ ] La fila dice por dónde entra la pieza al sistema: por la base o por el código.
- [ ] El «qué no es» nombra al visualizador o a otra pieza concreta, no una idea general.

**Fuentes.** QGIS, *A Gentle Introduction to GIS*, «Introducing GIS», [docs.qgis.org/3.44](https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/introducing_gis.html), consultada el 2026-12-09. QGIS, *Roadmap*, [qgis.org/resources/roadmap](https://qgis.org/resources/roadmap/), consultada el 2026-12-09. PostGIS, página principal, [postgis.net](https://postgis.net/), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.1-Piezas/` (`SALIDA.md`, búsquedas 5 a 9), `Directory.Packages.props` y `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/esquema.sql`; búsquedas sobre la revisión `372f648`.

<a id="t-n9-1-3"></a>
### T-N9.1.3 Piezas en el esquema de capas

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E1, E3, E7 · Ejemplos: EJ-N9.1 (AC, ver [U-N9.1](#u-n9-1), «Ejemplo base»)

#### 1. Resumen ejecutivo

**Qué se aprende.** A ubicar cada pieza del proyecto en un esquema de dos caminos, el del mapa y el de los datos propios, y a decir qué parte de un esquema general el proyecto no usa y por qué.

**Qué se necesita.** Las dos secciones anteriores: [T-N9.1.1](#t-n9-1-1) y [T-N9.1.2](#t-n9-1-2).

Con las dos clases definidas, falta ver cómo se conectan las piezas. Una aplicación con mapa suele tener dos caminos: por uno pide el mapa a un proveedor; por el otro pide sus propios datos a su backend (el programa del lado del servidor que atiende los pedidos), que los saca de una base espacial. Esta sección dibuja ese esquema con las piezas del caso, muestra dónde cuelga QGIS, que no pasa por la API, y deja afuera lo que el proyecto no necesita. El resultado es la tabla completa de EJ-N9.1, la que se defiende ante un compañero.

#### 2. Definición

**¿Qué pieza del proyecto cubre cada capa del esquema?**

**Respuesta: el esquema de capas del mapa, con dos caminos: la aplicación pide el mapa a la API de mapas y su fondo, y pide sus datos a la API propia, que los lee de la base espacial; QGIS se conecta a la base por su lado.**

Resuelve saber, ante cada pieza nueva, en qué camino va y con qué otra se habla. Instanciado al caso:

```mermaid
flowchart TD
    A["Panel web (Blazor) con el componente de mapa"]
    A -->|API de mapas| B["Leaflet 1.9.4"]
    B --> C["Teselas de OpenStreetMap: el fondo, con su atribución"]
    A -->|servicios propios| D["API .NET, con NetTopologySuite"]
    D --> E[("PostgreSQL con PostGIS")]
    Q["QGIS, el GIS de escritorio"] -->|por los datos, sin código| E
```

Las piezas salen de la tabla de decisiones del Plan de Trabajo de la PPS: la base, «PostgreSQL con PostGIS; QGIS abre las tablas directamente como capas»; el mapa, «Leaflet con fondo OpenStreetMap», «aislado en un componente»; el SIG de escritorio, «QGIS integrado por los datos, no por código». Los dos caminos son el patrón general de una aplicación con mapa, dibujado aquí con las piezas del caso. **Qué no es:** las capas de la arquitectura limpia. Las capas de Clean (Domain, Application, Infrastructure y la presentación) ordenan el código de la aplicación por regla de dependencia ([U-N1.2](#u-n1-2)<!-- etapa 6 -->); este esquema ordena las piezas por lo que hacen con la ubicación, y la API .NET entera es una sola caja. Tampoco es una capa de GIS, el conjunto de elementos con ubicación de [T-N9.1.2](#t-n9-1-2): la palabra es la misma y el sentido, otro. Y no es el visor del sistema de referencia del dominio, el sistema web que las guías usan como contraste (marco de referencia, [§1](#mr-caso), «El sistema de referencia»): ese visor, hecho con Leaflet y el complemento `esri-leaflet`, pide sus capas a un servidor ArcGIS. Usa la misma clase de API de mapas, pero lee de un GIS comercial, y este proyecto no.

**¿Qué trae un esquema general de mapas que el proyecto no usa?**

**Respuesta: la geocodificación, el cálculo de recorridos y los análisis construidos dentro del sistema, porque el proyecto ubica por ruta, progresiva y geometría, y el análisis lo hace el organismo en QGIS.**

**Geocodificación** es pasar de una dirección postal a coordenadas, y al revés. **Cálculo de recorridos** (*routing*) es buscar el camino para ir de un punto a otro. Resuelve no planificar trabajo que el caso no pide. Un tramo no tiene dirección postal: se ubica por su ruta, su progresiva y su geometría (marco de referencia, [§9](#mr-glosario), «Tramo» y «Geometría frente a progresiva»). El proyecto registra tramos y no guía a nadie por un camino. Y el sistema no construye análisis territoriales (densidades, coberturas, estadística): el Plan sólo comprueba que el cruce por ubicación con una capa externa sea posible, y el análisis, también el más avanzado, lo hace el organismo en QGIS ([T-N9.1.2](#t-n9-1-2)). **Qué no es:** un juicio sobre esas piezas, ni un límite al análisis del organismo. Son útiles en otros sistemas (un sistema de reclamos que recibe direcciones necesita geocodificar); en este caso no hay necesidad que las pida. Si el alcance cambia, la tabla cambia.

**¿Por qué el proyecto no usa la plataforma comercial que usan otros visores, ni el mapa de Google?**

**Respuesta: porque el Plan exige código abierto en todo, también en la librería de mapa, y porque, según el Plan, las condiciones de Google Maps no permiten usarlo junto a un mapa que no sea de Google.**

El Plan lo dice en su tabla de decisiones: código abierto «sin excepciones: lenguaje, marco de trabajo y librería de mapa». Y sobre Google: «No se usa Google Maps»; el motivo, sus condiciones de uso, se trata en [T-N9.4.6](#t-n9-4-6). Resuelve que la clasificación no dependa de un proveedor: cada pieza del proyecto es abierta, y el mapa queda «aislado en un componente para poder cambiar a, por ejemplo, MapLibre GL JS» ([T-N9.4.3](#t-n9-4-3), [T-N9.4.5](#t-n9-4-5)). **Qué no es:** una recomendación de proveedor, ni a favor ni en contra. ArcGIS y Google Maps no son malas piezas: no cumplen una condición que el Plan fija para este proyecto. Por qué se descarta ArcGIS en el mapa del teléfono se desarrolla en [T-N9.5.2](#t-n9-5-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El camino de la consulta: panel → API → base, para los datos; panel → Leaflet → teselas, para el fondo | C3: los dos caminos con geometría son del Bloque 1 (I6); en el compromiso, el panel consulta tramos sin mapa |
| E2 | El bacheo sigue el mismo camino de datos que el tramo | — |
| E3 | El camino de QGIS: directo a la base, sin pasar por la API; por eso la base tiene cuentas y reglas propias | C3: es de los Bloques del Plan |
| E4 | En la demostración desde cero se levantan la base y la API; el fondo de calles no se levanta, porque es del proveedor | — |
| E5 | El mismo esquema en el teléfono, con un cambio en el camino del fondo: teselas propias ([U-N9.5](#u-n9-5)) | C2: sin conexión, el camino al proveedor del fondo no existe |
| E6 | No aplica: el esquema no cambia en la revisión; el agrupamiento es análisis en la base ([T-N9.5.3](#t-n9-5-3)) | — |
| E7 | La tabla es una entrada de la planificación: cada pieza con su camino dice qué tarea integra y qué tarea construye | — |

#### 4. Ejemplos concretos

**EJ-N9.1, la tabla entera.** Es el artefacto del capítulo: el lector la escribe a mano y la defiende ante un compañero. La de `Piezas.md`, §1:

| Pieza | Qué hace en el proyecto | Clase | Por qué: la necesidad que cubre | Capa del esquema | Dónde está en esta solución | Qué no es |
| --- | --- | --- | --- | --- | --- | --- |
| **Leaflet 1.9.4** (biblioteca de JavaScript) | Dibuja cada tramo como una línea sobre el mapa del panel | API de mapas, del lado del navegador | Mostrar dónde está un tramo, sin escribir el dibujo de un mapa | Aplicación → servicios de mapas | `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/package.json` (la dependencia); el mapa completo, en EJ-N9.6 | No guarda ni analiza. Tampoco sabe si un tramo está vigente: lo que dibuja se lo pasa el panel |
| **Teselas de OpenStreetMap** (el fondo de calles) | Pone las calles y los lugares debajo de los tramos | Servicio de mapas (el proveedor del fondo) | Que quien mira reconozca dónde está el tramo | Servicios de mapas | Todavía no: EJ-N4.21 dibuja sin fondo. El fondo entra en EJ-N9.6, con la atribución visible | No es una base del proyecto. Su servidor público tiene una política de uso: la tratan U-N9.4 y U-N9.5 |
| **El componente de mapa del panel** (`MapaTramo`, en Blazor) | Aloja a Leaflet en el panel y le pasa los tramos | Ninguna: es la aplicación que usa la API de mapas | Es el «visualizador rápido» que pide el organismo: un mapa de consulta, «sin análisis ni edición» | Aplicación | `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/src/EJ-N4.21.Tramos.Mapa/MapaTramo.razor` | No edita geometrías: eso se hace en QGIS |
| **La API .NET** (ASP.NET Core, el marco de .NET para servicios web) | Expone los tramos, con su geometría, a quien los pide | Ninguna: es el backend del proyecto | Entregar sólo lo que el mapa debe ver (lo vigente) y aplicar las reglas del caso | Backend / API | La geometría del tramo, en `Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/src/EJ-N2.10.Tramos.Domain/Tramo.cs`; la capa que lee el mapa, en EJ-N9.5 | No dibuja ni analiza: entrega datos |
| **NetTopologySuite 2.6.0 y su traductor para Npgsql 10.0.3** (paquetes NuGet) | Representan la línea del tramo en C# (`LineString`) y la traducen a las columnas de PostGIS | Ninguna: son una biblioteca de geometría | Que el código de C# tenga un tipo para la geometría | Backend / API → base | `Directory.Packages.props` (raíz) y `Tramo.cs` de EJ-N2.10 | No son un GIS: no guardan nada por su cuenta |
| **PostgreSQL con PostGIS** (imagen `postgis/postgis:18-3.7`) | Guarda la geometría de cada tramo, la mide en metros y hace cumplir las reglas del dato | GIS: la base de datos espacial | Que la geometría quede guardada una sola vez y que la base la mida y la cruce | Base de datos espacial | `Ejemplos/Complementos/Entorno/EJ-N6.6/correr.sh` y `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/compose.yaml`; la columna `geometry(LineString, 4326)`, en EJ-N2.10 | No muestra un mapa a nadie |
| **QGIS 3.44.16 LTR** (programa de escritorio) | El técnico crea y corrige la geometría de un tramo; el organismo consulta y analiza la base | GIS: el de escritorio | Corregir un dibujo sin programar, y cruzar la red con una capa externa | Análisis GIS | En ningún paquete: se conecta a la base y no al código. El rol del que son miembros las cuentas de los técnicos ya existe en `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/db/esquema.sql` (`tramos_qgis`). Sus ejemplos son EJ-N9.3 y EJ-N9.4 | No es «el mapa» del panel: el visualizador muestra y QGIS gestiona |

`Piezas.md` trae además el esquema de la parte 2, la tabla de lo que no entra (geocodificación, cálculo de recorridos, análisis territoriales construidos en el sistema y una base espacial de otra marca, cada una con su motivo) y el criterio para defender la tabla. La columna «Dónde está» es la que comprueba `SALIDA.md`: sus ocho búsquedas, con las órdenes completas y su salida, coinciden con la tabla. La 7 ubica la imagen de la base:

```text
$ grep -rn "postgis/postgis:" Ejemplos --include=*.sh --include=*.yaml ; echo "rc=$?"
Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/comun.sh:1:# comun.sh: lo cargan los otros guiones, que corren dentro de un contenedor postgis/postgis:18-3.7.
Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/compose.yaml:15:    image: postgis/postgis:18-3.7          # etiqueta fija, nunca latest; la misma de la base del sistema
Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/compose.yaml:8:    image: postgis/postgis:18-3.7
Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/compose.yaml:32:      IMAGEN_DE_LA_BASE: postgis/postgis:18-3.7
Ejemplos/Complementos/Mapas/EJ-N9.10-Leer-KMZ/correr.sh:10:BASE_IMG=postgis/postgis:18-3.7         # etiquetas fijas, nunca latest
Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/correr.sh:9:BASE_IMG=postgis/postgis:18-3.7        # etiquetas fijas, nunca latest
Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/correr.sh:9:BASE_IMG=postgis/postgis:18-3.7        # etiquetas fijas, nunca latest
Ejemplos/Complementos/Mapas/EJ-N9.9-Agrupar-Por-Radio/correr.sh:8:IMAGEN=postgis/postgis:18-3.7          # etiqueta fija, nunca latest
Ejemplos/Complementos/Mapas/EJ-N9.4-QGIS-Dos-Cuentas/correr.sh:9:BASE_IMG=postgis/postgis:18-3.7        # etiquetas fijas, nunca latest
Ejemplos/Complementos/Mapas/EJ-N9.2-Largo-En-Metros/correr.sh:8:IMAGEN=postgis/postgis:18-3.7          # etiqueta fija, nunca latest
Ejemplos/Complementos/Entorno/EJ-N6.6/correr.sh:11:IMAGEN=postgis/postgis:18-3.7          # etiqueta fija, nunca latest
rc=0
```

En esa revisión, once líneas en diez archivos, todas con la misma etiqueta fija. Los ejemplos que se sumen pueden agregar archivos a esta búsqueda; lo que no puede cambiar es la etiqueta.

#### 5. Preguntas guía

- Un compañero dibuja el esquema con una flecha de QGIS a la API. ¿Qué está mal, y qué consecuencia tiene para las reglas del tramo?
  *Pista:* parte 2, la primera pregunta (la flecha «por los datos, sin código»), y la tercera pregunta de la parte 2 de [T-N9.1.2](#t-n9-1-2).
- ¿Qué parte del esquema general no usa el proyecto, y qué dato del tramo hace innecesaria cada una?
  *Pista:* parte 2, la segunda pregunta.
- ¿Por qué el Plan no usa ArcGIS ni Google Maps?
  *Pista:* parte 2, la tercera pregunta, y su «qué no es».
- La guía 7 suma un mapa en la app del teléfono, también con Leaflet. ¿En qué capa del esquema va, y qué camino del esquema cambia?
  *Pista:* parte 3, filas E5 y C2, y [T-N9.5.2](#t-n9-5-2).
- Tapá las columnas «Clase» y «Por qué» de la tabla de la parte 4 y clasificá las siete piezas. ¿En qué fila dudaste, y qué necesidad te sacó la duda?
  *Pista:* la parte 7 de [T-N9.1.1](#t-n9-1-1) (la pregunta de la columna «Por qué») y el criterio de la parte 6.
- ¿Cuándo no aplica? Cuando la pieza no tiene que ver con la ubicación: el ingreso de usuarios o el registro de fecha y autor no van en este esquema, aunque estén en el mismo sistema.
  *Pista:* parte 2, el «qué no es» de la primera pregunta (las capas de Clean).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un esquema con «Mapa» en una caja y «Base» en otra, unidas por una flecha | El esquema de dos caminos, con Leaflet y su fondo en uno, API y PostGIS en el otro, y QGIS colgado de la base |
| «No usamos geocodificación porque es cara.» | «No usamos geocodificación porque un tramo no tiene dirección postal: se ubica por ruta, progresiva y geometría.» |

**Antipatrones.** Mezclar este esquema con las capas de Clean. Colgar QGIS de la API. Dejar en la tabla piezas que el caso no necesita «por si acaso». Justificar una exclusión con el precio o la moda en lugar de la necesidad o la condición del Plan. Defender la tabla repitiendo la clase sin decir la necesidad.

**Puntos clave.**
- Dos caminos: el del mapa (API de mapas y su fondo) y el de los datos propios (API, base espacial y análisis).
- QGIS se conecta a la base, no a la API: por eso la base lleva cuentas y reglas propias.
- Lo que el proyecto no usa se deja afuera con su motivo, y el motivo es una necesidad del caso o una condición del Plan.

#### 7. Anexo

**La tabla de piezas, comentada.** Es el archivo `Piezas.md` de EJ-N9.1. Las columnas «Pieza», «Qué hace», «Clase» y «Por qué» se comentan en [T-N9.1.1](#t-n9-1-1), y «Qué no es», en [T-N9.1.2](#t-n9-1-2). Las dos que completa este tema:

| Columna | Pregunta que la completa | En la fila de QGIS |
| --- | --- | --- |
| Capa del esquema | ¿En qué camino del esquema va la pieza, y con qué otra pieza se habla? | Análisis GIS, colgado de la base |
| Dónde está en esta solución | ¿En qué archivo del repositorio se ve que la pieza está, y con qué búsqueda se comprueba? Si todavía no está, ¿qué ejemplo la trae? | En ningún paquete; el rol `tramos_qgis`, en el esquema de EJ-N5.8; sus ejemplos son EJ-N9.3 y EJ-N9.4 |

Además de la tabla, `Piezas.md` lleva tres partes: el esquema con las piezas del caso (¿qué pieza habla con cuál?), lo que no entra (¿qué trae el esquema general que el caso no necesita, y por qué?) y cómo se defiende (¿con qué necesidad se justifica cada fila ante un compañero?).

**Lista de verificación de la tabla.**
- [ ] Están las siete piezas, cada una con versión cuando la tiene.
- [ ] Cada fila tiene una sola clase: API de mapas, GIS o ninguna.
- [ ] Cada «por qué» es una necesidad del caso.
- [ ] Cada «dónde está» se comprueba con una búsqueda, o dice qué ejemplo trae la pieza.
- [ ] QGIS cuelga de la base, y ningún proyecto de código depende de él.
- [ ] Lo que no entra tiene su motivo, y ninguna pieza excluida aparece en el esquema.
- [ ] El contraste con otro visor va marcado como contraste y no se presenta como pieza del proyecto.

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.1-Piezas/` (`README.md`, `Piezas.md` y `SALIDA.md`: el commit y las búsquedas 2 a 9, sobre la revisión `372f648`). Las de [T-N9.1.1](#t-n9-1-1) y [T-N9.1.2](#t-n9-1-2): Leaflet ([leafletjs.com](https://leafletjs.com/); [leafletjs.com/install.html](https://leafletjs.com/install.html)), PostGIS ([postgis.net](https://postgis.net/)) y QGIS ([docs.qgis.org/3.44](https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/introducing_gis.html); [qgis.org/resources/roadmap](https://qgis.org/resources/roadmap/)).
