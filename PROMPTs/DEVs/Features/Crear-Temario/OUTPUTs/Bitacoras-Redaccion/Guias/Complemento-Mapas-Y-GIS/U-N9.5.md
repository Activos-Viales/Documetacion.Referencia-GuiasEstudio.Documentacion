<a id="u-n9-5"></a>
## U-N9.5 Mapa en el campo y proximidad

Marca PPS: opcional

**Qué es.** En el camino, la cuadrilla necesita ver el tramo sobre un fondo que la ubique, aunque no haya señal; en la oficina, planeamiento necesita saber cuándo dos observaciones cercanas describen el mismo problema, para no abrir dos reparaciones donde hay una. Esta unidad trata las dos cosas: por qué el mapa que anda en la oficina se queda sin fondo en el camino, de dónde saca el teléfono ese fondo (imágenes propias que viajan con la app), por qué el mapa de la app se arma con la misma librería que el panel y no con una plataforma comercial, y cómo se decide, con un radio en metros, qué observaciones se agrupan y cuándo avisa la app que el agente se acerca a una zona marcada. La captura en el teléfono, la base local y el envío no se enseñan aquí: son de la guía 7, [U-N13.3](#u-n13-3)<!-- etapa 6 --> y [U-N13.6](#u-n13-6)<!-- etapa 6 -->. Esta unidad sólo trata el mapa.

**Para quién.** Quien construye la app de captura de la guía 7, que pide esta unidad para [U-N13.8](#u-n13-8)<!-- etapa 6 -->, y el practicante de la extensión móvil de la PPS (la práctica profesional supervisada de los primeros lectores; ruta RL-6 del marco de referencia, [§8](#mr-lectura)). Sirve a dos escenarios del marco ([§2](#mr-escenarios)): E5, el relevamiento sin señal, en el que una persona de la cuadrilla registra un hallazgo en el camino, y E6, la revisión en la oficina, en la que planeamiento convierte lo relevado en tareas correctivas. El contexto que cambia todo es C2, el cliente (marco, [§3](#mr-contextos)): el panel web no funciona sin conexión; la app de captura, sí. Los actores son la cuadrilla de inspección, que en el caso sólo aparece en la extensión opcional `X` (marco, [§4](#mr-actores)), y planeamiento, que en el caso entra como usuario de carga y aquí actúa en E6, un escenario de `X` (marco, [§2](#mr-escenarios)). Es opcional porque en el Plan de Trabajo de la PPS la carga desde el celular es la última etapa del horizonte, «por decisión del organismo» (Anexo A.5, Etapa 5).<!-- etapa 6: FPT:L1440-L1442; PM:L95-L97 --> Si un plan del caso incluye la captura sin conexión, la unidad deja de ser opcional para ese caso, no para el temario.<!-- etapa 6: N9 §7.3 -->

**Qué deja.** El informe del mapa sin conexión: dónde vive el mapa en la app (Leaflet en el contenido), de dónde salen las teselas del fondo y por qué se descarta ArcGIS, con la plantilla de la parte 7 de [T-N9.5.2](#t-n9-5-2); y la consulta que agrupa observaciones por radio y avisa por cercanía, con el radio como parámetro. Se comprueba con dos cosas. La primera es la revisión del informe por un compañero contra la lista de verificación de [T-N9.5.2](#t-n9-5-2), con fecha. La segunda son las dos corridas de los ejemplos, con todas sus comprobaciones en verde: EJ-N9.8 en un navegador sin red y EJ-N9.9 en PostGIS.<!-- etapa 6: ART §5.8.2, U-N9.5, «Evaluación» -->

**Qué hay que saber antes.**
- De este complemento: el sistema de referencia de coordenadas (SRC), [T-N9.2.3](#t-n9-2-3), porque el radio se mide en metros y no en grados; el fondo de teselas y la capa del sistema, [T-N9.4.1](#t-n9-4-1); el mapa como componente aislado, [T-N9.4.3](#t-n9-4-3); y la comparación de Leaflet con MapLibre GL JS, [T-N9.4.5](#t-n9-4-5). De [U-N9.4](#u-n9-4) alcanza la parte conceptual: la construcción del panel no hace falta para leer esta unidad.
- De la guía 1: [U-N4.8](#u-n4-8)<!-- etapa 6 -->, por qué el panel no sirve sin señal; la app de captura es de la guía 7, que se lee después. Para el código del mapa, la costura por bundle JS, [U-N4.10](#u-n4-10)<!-- etapa 6 -->.
- Para correr EJ-N9.9: PostGIS en contenedor, complemento de Entorno, [U-N6.2](#u-n6-2)<!-- etapa 6 -->.
- El glosario del caso: tramo, progresiva, hallazgo, y contenedor nativo, contenido y OTA (marco de referencia, [§9](#mr-glosario)).
- Las siglas del marco de referencia: los escenarios E1 a E7, en su §2; los contextos C1 a C5, en su §3; y las líneas B (el método tradicional, con Scrum) y C (con SDD, el desarrollo guiado por especificaciones), en su §7.

```mermaid
flowchart LR
  R["ráster propio<br/>(ILUSTRATIVO)"] -->|"gdal2tiles,<br/>una sola vez"| T["teselas propias<br/>teselas/z/x/y.png"]
  T -->|"viajan con el contenido<br/>(el canal sigue abierto)"| C["contenido de la app<br/>Leaflet 1.9.4"]
  G["tramo en GeoJSON"] --> C
  O["servidor público<br/>de OpenStreetMap"] -.->|"sin señal no llega;<br/>sin conexión, no permitido"| C
  B[("PostGIS<br/>observaciones")] -->|"radio en metros,<br/>misma clasificación"| GR["grupos para<br/>la revisión"]
```

**Temas.** [T-N9.5.1 Teselas sin conexión](#t-n9-5-1) · [T-N9.5.2 Leaflet en el contenido y el descarte de ArcGIS](#t-n9-5-2) · [T-N9.5.3 Proximidad](#t-n9-5-3)

<a id="t-n9-5-1"></a>
### T-N9.5.1 Teselas sin conexión

Marca PPS: opcional · Escenarios: E5 · Ejemplos: EJ-N9.8 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A explicar por qué un mapa web se queda sin fondo cuando no hay señal, a generar un fondo propio que viaja con la app y a reconocer sus bordes: hasta dónde se puede acercar y hasta dónde se puede mover quien lo mira.

**Qué se necesita.** Docker y tres imágenes: `qgis/qgis:3.44.16-noble`, de la que sólo se usa GDAL (la biblioteca libre para leer y convertir datos geográficos) con su herramienta `gdal2tiles.py`; `node:22-alpine` por el digest de la costura de la guía 1 (la huella `sha256:` que identifica una imagen exacta); y `mcr.microsoft.com/playwright:v1.62.1-noble`, el navegador. Haber leído [T-N9.4.1](#t-n9-4-1).

El mapa del panel tiene dos partes: el fondo de calles, que se pide en pedazos a un servidor mientras se mira, y la capa del sistema, que llega con la página. En la oficina hay red y no se nota la diferencia. En el camino, sin señal, el fondo no llega. Esta sección lo muestra con una corrida en un navegador sin red. Después arma un fondo propio, que se genera una vez, viaja con el contenido y se pide al mismo origen que la página. Lo que se lleva tiene bordes, y la sección los mide.

#### 2. Definición

**¿Por qué el mapa que anda en la oficina no anda en el camino sin señal?**

**Respuesta: porque su fondo no viene con la página: se pide tesela por tesela a un servidor mientras se mira, y sin red esos pedidos no llegan.**

Una **tesela** es cada recorte cuadrado de imagen con que se arma el fondo ([T-N9.4.1](#t-n9-4-1)). El mapa pide las que tocan la vista, según la zona y el acercamiento. En EJ-N9.8, con el fondo de OpenStreetMap (OSM) y el navegador sin red, el mapa intentó 12 pedidos a `tile.openstreetmap.org`: ninguno salió y ninguna tesela cargó. El fondo quedó gris, pero el tramo se vio igual, porque llega en el GeoJSON con la página, y la atribución de OSM siguió a la vista (falla F1, parte 4). Tampoco sirve bajar ese fondo antes de salir, cuando hay señal. La política de teselas de la Fundación OpenStreetMap lo prohíbe: «Offline use is not permitted on `tile.openstreetmap.org`.», y prohíbe también la descarga por adelantado. Las demás condiciones de ese fondo son de [T-N9.4.6](#t-n9-4-6). El Plan de Trabajo lo dice del panel: Blazor en el servidor «es adecuado para el uso en oficina y no funciona sin conexión», y por eso la carga desde el celular «necesitará otro cliente» (§2.4).<!-- etapa 6: FPT:L343-L345 --> **Qué no es:** el GPS. El receptor del teléfono da la posición sin datos móviles, así que el punto del agente aparece. Lo que falta es lo que lo rodea: el teléfono sabe dónde está, pero no tiene qué dibujar debajo.

**¿De dónde saca el fondo un mapa que tiene que andar sin red?**

**Respuesta: de teselas propias, generadas antes desde una imagen con licencia que lo permita, que viajan con la app y se piden por una ruta relativa al mismo origen que la página.**

Resuelve que el fondo esté donde está el mapa. La política de teselas da la salida: «If you require offline maps, use self-hosted tiles or a provider that explicitly allows offline/prefetching.» En EJ-N9.8 el fondo sale de un **ráster** (una imagen georreferenciada: cada píxel tiene coordenadas) ILUSTRATIVO de 1.350 × 900 píxeles, dibujado con GDAL: una cuadrícula, una laguna y dos caminos, uno debajo del tramo. `gdal2tiles.py --xyz -z 12-15` lo corta en 96 teselas: 4, 9, 20 y 63 por nivel, del 12 al 15, con 150.666 bytes en total (parte 4, paso 1). El mapa las pide como `teselas/{z}/{x}/{y}.png`. Sin red, las 12 de la vista se cargaron, con 0 errores y ningún pedido a otro servidor (captura 1).

![Captura 1: el fondo propio sin red, con el camino del fondo debajo del tramo](../../Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/capturas/1-teselas-propias.png)

En un proyecto real, el ráster sería una ortofoto o un mapa cuya licencia permita el uso sin conexión. Cuál, y cuánto pesa para la zona de una cuadrilla, queda SIN VERIFICAR: el fondo del ejemplo es casi liso, y cada nivel de acercamiento de más multiplica por cuatro las teselas del área, así que estos números no sirven para estimar el tamaño de un fondo real. **Qué no es:** guardar las teselas de OSM mientras hay señal para usarlas después. Eso es el uso sin conexión y la descarga anticipada que la política prohíbe, aunque técnicamente funcione. Tampoco es la capa del sistema: el tramo ya viajaba con la página.

**¿Qué ve quien está en el camino si se acerca más, o se mueve más lejos, de lo que se llevó?**

**Respuesta: lo que se lleva tiene dos bordes, el nivel de acercamiento y el área. Más cerca que el último nivel, el mapa estira las teselas de ese nivel; fuera del área, si se le dieron los límites, no pide nada.**

Resuelve que el mapa se comporte de un modo previsto donde el paquete se acaba. Las dos opciones son de la capa de teselas de Leaflet, y así las documenta el código de la versión 1.9.4. `maxNativeZoom`: «Maximum zoom number the tile source has available. If it is specified, the tiles on all zoom levels higher than `maxNativeZoom` will be loaded from `maxNativeZoom` level and auto-scaled.» `bounds`: «If set, tiles will only be loaded inside the set `LatLngBounds`.» En EJ-N9.8, con acercamiento 17 se pidió una sola tesela, del nivel 15, y se vio pixelada (captura 3).

![Captura 3: más cerca que lo empaquetado, la tesela del nivel 15 estirada](../../Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/capturas/3-mas-cerca-que-lo-empaquetado.png)

Fuera del área y con los límites puestos se pidieron 0 teselas, sin errores. **Qué no es:** un error que haya que tapar. El error es olvidar los límites: en la falla F2, sin `bounds`, el contenido pidió 12 teselas que no había empaquetado y recibió 12 respuestas 404 («no encontrado»; captura `4-fuera-sin-limites.png`).

Términos de apoyo: **ráster** (una imagen georreferenciada); **GDAL** y **`gdal2tiles.py`** (la biblioteca libre de datos geográficos y su herramienta que corta un ráster en teselas); **XYZ** y **TMS** (dos formas de numerar las filas de teselas: XYZ cuenta desde arriba, y es la que Leaflet usa por defecto; TMS, desde abajo); **404** (la respuesta HTTP «no encontrado»).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E5 | La cuadrilla ve el tramo, su posición y un fondo propio sin señal; sabe que fuera del área del paquete el fondo queda vacío | C2: es el caso de la app de captura, que trabaja sin red. Con el panel web (C2, Blazor Server), sin red no hay mapa: no hay página |
| E1, E2 | No aplica: el alta del tramo y del bacheo se hacen en la oficina, con red y el fondo de [T-N9.4.1](#t-n9-4-1) | — |
| E3 | No aplica: el técnico edita en QGIS, en la oficina | — |
| E4 | No aplica al levantar el sistema; el paquete de teselas es un archivo más que viaja con el contenido | — |
| E6 | No aplica: la revisión es en la oficina; el agrupamiento es de [T-N9.5.3](#t-n9-5-3) | — |
| E7 | Al planificar la app, el fondo sin conexión es una tarea propia: elegir el origen del ráster, el área y los niveles, y generarlo | C3: fuera del compromiso; es de la extensión `X` |

En C1, con el método tradicional, «sin señal, el mapa muestra el tramo y su fondo» es un criterio de aceptación de la historia de la cuadrilla (ILUSTRATIVO). Con SDD va como criterio verificable de la especificación, con su prueba: una corrida sin red que cuente cero pedidos afuera.

#### 4. Ejemplos concretos

**EJ-N9.8 (AC).** Demuestra por qué el fondo de OSM no anda sin señal y cómo anda uno propio: genera teselas desde un ráster ILUSTRATIVO, arma el mapa con Leaflet 1.9.4 y lo abre en un navegador sin red, con el fondo propio y con el de OSM. Fallas provocadas: F1, el fondo de OSM sin señal; F2, fuera del área sin límites. Precondiciones: Docker Engine y las tres imágenes de abajo; red sólo para `npm ci`. Resultado esperado: con el fondo propio, 12 teselas de 12 cargadas y 0 pedidos afuera; con el de OSM, 0 cargadas y 12 pedidos cortados; 9 de 9 comprobaciones en verde. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/` del repositorio de guías (`README.md`, `src/`, `tests/`, `capturas/` y `SALIDA.md`; revisión `372f648`), corrida del 2026-12-09. Las imágenes fueron `qgis/qgis:3.44.16-noble` (digest `sha256:6d433106…284c`; GDAL 3.8.4), `node@sha256:1314fb30…481a` (Node.js 22.23.5, npm 10.9.9; `leaflet` 1.9.4 y `esbuild` 0.28.2, con versión exacta) y `mcr.microsoft.com/playwright:v1.62.1-noble` (digest `sha256:dcc5531e…580e`; Chromium 151.0.7922.34), con Docker Engine 29.10.1. Desde aquí, «las de EJ-N9.8» nombra estas versiones. El código del mapa va en [T-N9.5.2](#t-n9-5-2).

El ejemplo no tiene .NET. En la app, el código del mapa lo carga el contenido Blazor WebAssembly por la costura de [U-N4.10](#u-n4-10)<!-- etapa 6 -->; aquí lo carga una página HTML mínima, para mirar sólo el mapa. No se probó dentro de un WebAssembly.

**Cómo se corre.** Desde la raíz del repositorio de guías, la corrida entera:

```bash
bash Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/correr.sh
```

`correr.sh` abre un contenedor por parte. Para hacerlo a mano, desde la carpeta del ejemplo, son estas tres órdenes. La primera y la tercera corren **sin red** (`--network none`):

```bash
# 1. Las teselas propias (GDAL, de la imagen de QGIS)
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/tmp -e GDAL_PAM_ENABLED=NO \
  -v "$PWD":/ej -w /ej qgis/qgis:3.44.16-noble bash -c '
    python3 src/teselas/generar.py /tmp/fondo.tif &&
    gdal2tiles.py --xyz -z 12-15 -w none -r bilinear --processes=2 /tmp/fondo.tif dist/teselas'

# 2. El bundle: Leaflet y esbuild con versión exacta (con red, sólo para npm);
#    playwright-core, fuera del repo
mkdir -p /tmp/pw-ej-n9-8
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/ej -v /tmp/pw-ej-n9-8:/pw -w /ej \
  node@sha256:1314fb30ec37592d5845e5a160d522c0e680972aa534549940b8d73bde88481a sh -c '
    npm ci && npm run build &&
    npm install --prefix /pw --no-save playwright-core@1.62.1'

# 3. El navegador, sin red: el anfitrión y Chromium en el mismo contenedor
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$PWD":/ej -v /tmp/pw-ej-n9-8:/pw:ro -w /ej mcr.microsoft.com/playwright:v1.62.1-noble bash -c '
    node src/anfitrion/servir.mjs > /tmp/anfitrion.log 2>&1 &
    for _ in $(seq 1 20); do grep -q "anfitrión en" /tmp/anfitrion.log && break; sleep 0.5; done
    NODE_PATH=/pw/node_modules node tests/captura.cjs'
```

`GDAL_PAM_ENABLED=NO` evita que `gdal2tiles` deje un archivo `.png.aux.xml` junto a cada tesela del nivel 15. `-w none` pide que no escriba visores web junto a las teselas: la documentación de `gdal2tiles` describe la opción como «Web viewer to generate (all, google, openlayers, leaflet, mapml, none) - default 'all'.», y en la corrida «otros archivos que dejó gdal2tiles» quedó vacío.

**`src/teselas/generar.py`**, el ráster ILUSTRATIVO del fondo, está en la carpeta del ejemplo (no se copia aquí). Es la parte que en un proyecto real reemplaza una ortofoto o un mapa con licencia que permita el uso sin conexión.

**Paso 1: las teselas** (`SALIDA.md`, apartado 5; se omiten las barras de avance):

```text
$ gdalinfo --version
GDAL 3.8.4, released 2024/02/08
$ python3 src/teselas/generar.py /tmp/fondo.tif
ráster: /tmp/fondo.tif · 1350×900 px · GTiff · EPSG:4326
esquinas: [-58.42, -34.58] a [-58.33, -34.64]
$ gdal2tiles.py --xyz -z 12-15 -w none -r bilinear --processes=2 /tmp/fondo.tif dist/teselas
teselas por nivel de acercamiento:
  12: 4
  13: 9
  14: 20
  15: 63
total: 96 teselas, 150666 bytes
otros archivos que dejó gdal2tiles: 
rc: 0
```

Las teselas se cortaron con `--xyz` porque Leaflet numera las filas desde arriba por defecto. Su código lo dice de la opción `tms`: «If `true`, inverses Y axis numbering for tiles». La captura 1 muestra el camino gris del fondo justo debajo de la línea roja del tramo, en el mismo lugar. Con el orden TMS no se ve el fondo. La falla F3 (`orden-tms.sh`, `SALIDA.md` §7) corta el mismo ráster sin `--xyz` y deja el mapa como está: las 12 teselas pedidas reciben 404 y el fondo queda gris, con el tramo encima (captura 5). Las teselas están, en otra fila: en el nivel 14, la fila TMS es 2^14 − 1 menos la XYZ (6509 a 6512 frente a 9871 a 9874). La opción `tms: true` no se corrió.

**`tests/captura.cjs`**, la medida en el navegador, está en la carpeta del ejemplo (no se copia aquí). Es un archivo de apoyo: el lector no lo escribe, pero de él salen todas las cuentas de pedidos de esta sección. Abre la página en Chromium, corta todo pedido que no vaya al anfitrión (`localhost`) y lo anota, cuenta las teselas que cargan y las que fallan y lee el recuadro de la atribución: El corte de pedidos con `pagina.route` es el mismo de EJ-N9.6, que se muestra en [T-N9.4.6](#t-n9-4-6).

**Paso 3: el navegador sin red** (`SALIDA.md`, apartado 5, las cinco escenas; se omiten las líneas «otros pedidos al anfitrión», iguales en las cinco: la página, `leaflet.css`, `mapa.js` y `tramo.geojson`, todos con 200; y en las escenas 3 a 5, la atribución y los pedidos a otro servidor, iguales a los de la escena 1):

```text
Chromium 151.0.7922.34

== 1 · sin señal, con las teselas propias (acercamiento 14, sobre el tramo)
  teselas cargadas: 12; con error: 0; <img> en el mapa: 12
  pedidos de teselas al anfitrión: 12 {"200":12}; niveles de acercamiento pedidos: ["14"]
  la primera: /teselas/14/5534/9872.png → 200
  pedidos a otro servidor, cortados antes de salir: 0 {}
  atribución: «Leaflet | Fondo de ejemplo propio (ILUSTRATIVO)», visible: true
  ok   el fondo se arma entero con teselas propias
  ok   ningún pedido a otro servidor
  ok   la atribución del fondo propio está a la vista

== 2 · falla provocada: el fondo «de la oficina» (OpenStreetMap), sin señal
  teselas cargadas: 0; con error: 12; <img> en el mapa: 12
  pedidos de teselas al anfitrión: 0 {}; niveles de acercamiento pedidos: []
  pedidos a otro servidor, cortados antes de salir: 12 {"tile.openstreetmap.org":12}
  el primero: https://tile.openstreetmap.org/14/5534/9872.png
  atribución: «Leaflet | © OpenStreetMap contributors», visible: true
  ok   no carga ninguna tesela: el fondo queda gris y el tramo se ve igual
  ok   lo único que intentó salir fueron teselas de OpenStreetMap

== 3 · más cerca que lo empaquetado (acercamiento 17): Leaflet estira las teselas del 15
  teselas cargadas: 1; con error: 0; <img> en el mapa: 1
  pedidos de teselas al anfitrión: 1 {"200":1}; niveles de acercamiento pedidos: ["15"]
  la primera: /teselas/15/11070/19745.png → 200
  ok   el fondo se ve
  ok   sólo se pidieron teselas del nivel 15

== 4 · fuera del área empaquetada, con los límites puestos
  teselas cargadas: 0; con error: 0; <img> en el mapa: 0
  pedidos de teselas al anfitrión: 0 {}; niveles de acercamiento pedidos: []
  ok   no se pide ninguna tesela: el fondo queda vacío, sin errores

== 5 · falla provocada: fuera del área empaquetada, SIN los límites
  teselas cargadas: 0; con error: 12; <img> en el mapa: 12
  pedidos de teselas al anfitrión: 12 {"404":12}; niveles de acercamiento pedidos: ["14"]
  la primera: /teselas/14/5488/9817.png → 404
  ok   el contenido pide teselas que no empaquetó y recibe 404

== compuerta del fondo: pedidos a tile.openstreetmap.org que salieron del navegador: 0 (intentados y cortados: 12, todos en la falla 2)
== todas las comprobaciones en verde
```

**Cómo se lee.** La escena 2 es la oficina llevada al camino: los mismos 12 pedidos de la vista, ahora hacia un servidor que no se alcanza. La escena 1 es la misma vista con el paquete propio: 12 pedidos, todos al anfitrión. Una sola medida no alcanza: «cargadas > 0» la pasaría también un fondo liso de un solo color. Por eso la captura 1 se mira a ojo: el camino del fondo tiene que caer debajo del tramo. La compuerta del fondo de [T-N9.4.6](#t-n9-4-6) vale también aquí: en `src/` y en el bundle, sólo `src/contenido/index.html` nombra `tile.openstreetmap.org`, y lo usa nada más que para la falla F1; el bundle no lo nombra (`SALIDA.md`, apartado 5, paso 4, que busca en `src/` y `dist/`). Fuera de esas carpetas lo nombran `tests/captura.cjs`, para contar los pedidos cortados, `correr.sh`, que hace la búsqueda, y `SALIDA.md`.

Para mirar el mapa en un navegador propio, después de la corrida, con Node 22: `npm run anfitrion` y `http://localhost:8080/`, `…/?fondo=oficina`, `…/?zoom=17`, `…/?lugar=fuera` y `…/?lugar=fuera&limites=no`.

#### 5. Preguntas guía

- En la escena 2, ¿qué parte del mapa se ve y por qué, si el navegador no tiene red?
  *Pista:* parte 2, primera pregunta, y la línea de F1 en la parte 4.
- Un compañero propone que la app «guarde las teselas de OSM la primera vez que hay señal». ¿Funcionaría? ¿Se puede?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta, y la política de teselas citada en el primero.
- ¿Qué hay que decidir antes de generar un paquete de teselas para una cuadrilla?
  *Pista:* la ficha de la parte 7 y la segunda pregunta de la parte 2, sobre el peso.
- La cuadrilla se acerca a nivel 18 y el fondo se ve borroso. ¿Es un error? ¿Qué opción lo explica?
  *Pista:* parte 2, tercera pregunta; escena 3 de la parte 4.
- La consola del navegador muestra decenas de 404 de teselas cuando el agente sale del área. ¿Qué falta?
  *Pista:* falla F2 en la parte 4 y la opción `bounds` de la tercera pregunta.
- ¿Cuándo no aplica? Cuando quien usa el mapa trabaja con señal, como en el panel de la oficina, o cuando nadie mira el mapa mientras trabaja. Criterio de este complemento: quien registra en movimiento no mira el mapa, y la captura de un toque no lo necesita ([T-N13.8.1](#t-n13-8-1)<!-- etapa 6 -->).
  *Pista:* la tabla de la parte 3, filas E1 a E4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La app usa el servidor público de OSM «porque en la oficina anda» | La app lleva teselas propias, con su origen y su licencia anotados |
| Se bajan teselas de OSM con señal para usarlas después | El fondo sin conexión sale de un ráster propio o de un proveedor que lo permita explícitamente |
| La capa de teselas no tiene límites ni último nivel | `bounds` y `maxNativeZoom` iguales a lo que se empaquetó |
| «Anda sin señal», probado con el teléfono en la mano y el wifi prendido | Una corrida en un navegador sin red que cuenta cero pedidos afuera |

**Antipatrones.** Confundir la posición del GPS con el fondo. Empaquetar «todo el país, todos los niveles» sin medir el peso. Generar las teselas en orden TMS y dejar que Leaflet las lea como XYZ. Tapar los 404 con una imagen de error en lugar de poner los límites. Dar por bueno un fondo porque «cargó algo», sin mirar que coincida con el tramo.

**Puntos clave.**
- El fondo de OSM se pide a un servidor mientras se mira: sin señal, no llega.
- El servidor público de OSM no permite el uso sin conexión ni la descarga anticipada.
- El fondo sin conexión son teselas propias, que viajan con la app y se piden por ruta relativa.
- El paquete tiene bordes, nivel y área, y el mapa tiene que conocerlos.

#### 7. Anexo

El artefacto de esta sección es el paquete de teselas. Su ficha va en el informe del mapa sin conexión ([T-N9.5.2](#t-n9-5-2), parte 7, sección «El fondo»):

| Campo | Pregunta que lo completa | En EJ-N9.8 |
| --- | --- | --- |
| Origen del ráster | ¿De qué imagen sale el fondo, y su licencia permite llevarla sin conexión? | Un ráster dibujado para el ejemplo, ILUSTRATIVO |
| Área | ¿Qué rectángulo cubre, en grados, y alcanza para la zona de la cuadrilla? | De (-58,42; -34,58) a (-58,33; -34,64), unos 8 × 7 km |
| Niveles | ¿Desde qué acercamiento y hasta cuál? | Del 12 al 15 |
| Numeración | ¿XYZ o TMS, y coincide con la capa de teselas? | XYZ (`--xyz`), la de Leaflet por defecto |
| Peso | ¿Cuántas teselas y cuántos bytes? | 96 teselas, 150.666 bytes |
| Ruta | ¿De dónde las pide el mapa? | `teselas/{z}/{x}/{y}.png`, relativa a la página |
| Límites en el mapa | ¿Coinciden `bounds`, `minNativeZoom` y `maxNativeZoom` con el área y los niveles? | Sí: los de `FONDO_PROPIO` en `mapa.js` ([T-N9.5.2](#t-n9-5-2)) |
| Atribución | ¿Qué texto exige el dueño del ráster? | «Fondo de ejemplo propio (ILUSTRATIVO)» |

**Lista de verificación.**
- [ ] El origen del ráster y su licencia están anotados, y la licencia permite el uso sin conexión.
- [ ] Ninguna tesela sale de `tile.openstreetmap.org`.
- [ ] Los límites y los niveles de la capa coinciden con lo empaquetado.
- [ ] La numeración de las teselas es la que espera la capa.
- [ ] Hay una corrida sin red que cuenta cero pedidos afuera, y una captura que muestra que el fondo coincide con el tramo.

**Fuentes.** OpenStreetMap Foundation, *Tile Usage Policy*, [operations.osmfoundation.org/policies/tiles/](https://operations.osmfoundation.org/policies/tiles/) consultada el 2026-12-09. Leaflet 1.9.4, documentación de las opciones en su código, etiqueta `v1.9.4` del repositorio público: `bounds` y `maxNativeZoom` en [src/layer/tile/GridLayer.js](https://github.com/Leaflet/Leaflet/blob/v1.9.4/src/layer/tile/GridLayer.js) y `tms` en [src/layer/tile/TileLayer.js](https://github.com/Leaflet/Leaflet/blob/v1.9.4/src/layer/tile/TileLayer.js), consultados el 2026-12-09; el mismo texto trae el `leaflet-src.js` que instala `npm ci`. GDAL, *gdal2tiles*, [gdal.org/en/stable/programs/gdal2tiles.html](https://gdal.org/en/stable/programs/gdal2tiles.html), opciones `--xyz` y `-w`, consultada el 2026-12-09 (es la página de la versión vigente; la corrida usó GDAL 3.8.4). Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/` (`src/teselas/generar.py`, `tests/captura.cjs`, `capturas/`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, §2.4, «Tecnología y arquitectura propuestas».

<a id="t-n9-5-2"></a>
### T-N9.5.2 Leaflet en el contenido y el descarte de ArcGIS

Marca PPS: opcional · Escenarios: E5 · Ejemplos: EJ-N9.8 (AC; ver [T-N9.5.1](#t-n9-5-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Dónde vive el mapa dentro de la app del teléfono, por qué es el mismo Leaflet del panel y qué condición deja afuera a ArcGIS; y a escribir eso en el informe del mapa sin conexión.

**Qué se necesita.** Las de EJ-N9.8 ([T-N9.5.1](#t-n9-5-1)); haber leído la costura por bundle JS, [U-N4.10](#u-n4-10)<!-- etapa 6 -->, y el mapa como componente aislado, [T-N9.4.3](#t-n9-4-3).

La app de captura de la guía 7 tiene dos partes: el **contenedor nativo**, la aplicación MAUI que se instala en el teléfono, y el **contenido**, la parte Blazor WebAssembly que corre dentro de él en un `HybridWebView` (un control que muestra páginas web dentro de la app) y se actualiza por OTA (marco de referencia, [§9](#mr-glosario)). El mapa va en el contenido, con Leaflet en JavaScript, como en el panel. Esta sección explica por qué, muestra el código del mapa de EJ-N9.8, que es el mismo para los dos fondos, y deja la plantilla del informe que evalúa la unidad.

#### 2. Definición

**¿Dónde vive, dentro de la app del teléfono, el código que dibuja el tramo sobre su fondo, y con qué se escribe?**

**Respuesta: en el contenido, como JavaScript con Leaflet 1.9.4 empaquetado en un bundle JS, el mismo camino que usa el panel.**

Resuelve dos cosas. El mapa se escribe una vez, con la misma librería, el mismo GeoJSON y las mismas opciones que el panel ([U-N9.4](#u-n9-4)). Y cambiarlo no obliga a publicar otra app en la tienda, porque el contenido se actualiza por OTA. Así lo fija UICascaron, el framework de la guía 7 ([T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->): el mapa «va en el contenido, con Leaflet en JavaScript dentro del Blazor WebAssembly, por bundle JS».<!-- etapa 6: INS-UIC:L55; ART §5.7.1, K-N13.3 --> En EJ-N9.8, `mapa.js` recibe el fondo desde afuera. El fondo propio y el de la oficina son dos objetos con la misma forma, y el código del mapa no cambia entre uno y otro (parte 4). Cómo llega un bundle JS a una página Blazor es de la costura, [U-N4.10](#u-n4-10)<!-- etapa 6 -->; cómo llega el contenido al `HybridWebView`, de [T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->. **Qué no es:** una capacidad nativa del contenedor. El contenedor no dibuja el mapa ni sabe de teselas: si se pidiera el mapa como capacidad nativa, cada cambio del mapa sería un cambio del contenedor y saldría por tienda. Tampoco es el panel en el teléfono: el panel es Blazor en el servidor y, sin red, no hay página ([T-N9.5.1](#t-n9-5-1)).

**¿Qué condición tiene que cumplir la librería del mapa para que el proyecto la acepte, y qué deja afuera?**

**Respuesta: ser de código abierto, sin excepciones. Leaflet lo es, con licencia BSD 2-Clause; ArcGIS Maps SDK, de Esri, no cumple la condición: exige aplicar una licencia de producción antes de publicar la app, y por eso se descarta.**

Resuelve que la elección no dependa de quién la defiende mejor: la condición está escrita antes. El Plan de Trabajo la pone entre las decisiones del organismo: «Código abierto | Sin excepciones: lenguaje, marco de trabajo y librería de mapa» (§2.4).<!-- etapa 6: FPT:L330 --> La licencia de Leaflet 1.9.4, en el paquete que instala `npm ci`, empieza «BSD 2-Clause License», y su `package.json` declara `"license": "BSD-2-Clause"`. Su versión, la 1.9.4, es la `latest` del registro de npm.<!-- etapa 6: ART §0, NPM-LF, 2026-12-09 --> La página de licencias de ArcGIS Maps SDK for .NET dice: «Before you can use your app in production, you are required to apply a production license.» La licencia se aplica con una cuenta de ArcGIS, la vía preferida («The preferred way to license your app is by using an ArcGIS account»), o con una cadena de licencia («One way to apply a production license is to use a license string»); hasta la gratuita, la Lite, «is available for free as a license string». Una librería que necesita una licencia del proveedor para publicar la app no cumple la condición del código abierto, y el temario la descarta por esa razón. Que el SDK sea propietario es una deducción de esa exigencia: la página no lo dice.<!-- etapa 6: ART §5.8.2, T-N9.5.2 --> **Qué no es:** un juicio técnico sobre ArcGIS. Su calidad para trabajar sin conexión no se evaluó aquí: la condición del código abierto lo deja afuera antes. Tampoco es una regla contra los proveedores de teselas. La política de OSM admite «a provider that explicitly allows offline/prefetching» para el fondo ([T-N9.5.1](#t-n9-5-1)); lo que se pide abierto es la librería.

**Lo que sigue abierto.** Si las teselas llegan al teléfono por el canal OTA, con el contenido, o desde el servidor del producto, no está decidido: lo decide UICascaron, y EJ-N9.8 no elige.<!-- etapa 6: ART §10 -->

Términos de apoyo: **bundle JS** (el único archivo JavaScript en que esbuild junta el código del mapa y Leaflet; [U-N4.10](#u-n4-10)<!-- etapa 6 -->); **`HybridWebView`**; **BSD 2-Clause** (una licencia de código abierto que permite usar y redistribuir el código conservando el aviso de derechos); **licencia de producción** (el permiso que exige un proveedor para usar su SDK en una app publicada).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E5 | La cuadrilla ve en el teléfono el mismo mapa que el panel, con el fondo propio | C2: el mapa va en el contenido de la app de captura; en el panel web, en Blazor en el servidor, con el fondo de [T-N9.4.1](#t-n9-4-1) |
| E1, E2, E3, E6 | No aplica: son de la oficina, con el panel o con QGIS | — |
| E4 | No aplica al levantar el sistema; el contenido viaja aparte, por OTA ([U-N13.3](#u-n13-3)<!-- etapa 6 -->) | — |
| E7 | Al planificar la app, el informe del mapa sin conexión fija la librería, el origen del fondo y lo que queda abierto antes de escribir código | C3: fuera del compromiso; es de la extensión `X` |

En C1, con el método tradicional, el informe acompaña a la historia de la cuadrilla como decisión registrada. Con SDD, lo que el informe fija (librería, versión, licencia, fondo) entra en la especificación como restricción verificable.

#### 4. Ejemplos concretos

**EJ-N9.8** (ver [T-N9.5.1](#t-n9-5-1)). De él, esta sección usa el código del mapa: `mapa.js` monta Leaflet con el fondo que se le pasa, y la página que hace de contenido elige el fondo. Las versiones, las de EJ-N9.8.

**`package.json`** (el archivo entero), que fija las versiones exactas y obliga a usar Node 22 (con `engine-strict=true` en `.npmrc`):

```json
{
  "name": "tramo-mapa-sin-conexion",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=22.23.5 <23"
  },
  "scripts": {
    "build": "esbuild src/contenido/mapa.js --bundle --format=esm --outfile=dist/mapa.js && cp node_modules/leaflet/dist/leaflet.css dist/leaflet.css",
    "anfitrion": "node src/anfitrion/servir.mjs"
  },
  "dependencies": {
    "leaflet": "1.9.4"
  },
  "devDependencies": {
    "esbuild": "0.28.2"
  }
}
```

**`src/contenido/mapa.js`** (el archivo entero), el mapa. Es lo que el lector escribe:

```javascript
// EJ-N9.8 · El mapa del contenido: Leaflet 1.9.4 con un fondo que se le pasa desde afuera.
// En la app, este archivo lo empaqueta el bundle JS que carga el Blazor WebAssembly del contenido (la costura de
// U-N4.10); acá lo carga una página HTML mínima, para mirarlo solo.
import L from "leaflet";

// El fondo propio: teselas generadas para el ejemplo, que viajan con el contenido y se piden por una ruta relativa.
// Sólo existen las que se empaquetaron: de la 12 a la 15 de acercamiento y dentro de estos límites.
export const FONDO_PROPIO = {
  url: "teselas/{z}/{x}/{y}.png",
  atribucion: "Fondo de ejemplo propio (ILUSTRATIVO)",
  minNativeZoom: 12,
  maxNativeZoom: 15,
  limites: [[-34.64, -58.42], [-34.58, -58.33]],
};

// Monta el mapa y cuenta las teselas que cargan y las que fallan (window.teselas), para poder mirarlo de afuera.
export function montar(contenedor, { fondo, centro, zoom, conLimites = true }) {
  const mapa = L.map(contenedor, { minZoom: 10, maxZoom: 18 }).setView(centro, zoom);
  const opciones = { attribution: fondo.atribucion, maxZoom: 18 };
  if (fondo.maxNativeZoom !== undefined) {
    // Más cerca que 15, Leaflet estira las teselas de 15; más lejos que 12, achica las de 12.
    opciones.minNativeZoom = fondo.minNativeZoom;
    opciones.maxNativeZoom = fondo.maxNativeZoom;
  }
  if (conLimites && fondo.limites) {
    // Fuera de los límites, Leaflet no pide ninguna tesela: el fondo queda vacío, sin errores.
    opciones.bounds = L.latLngBounds(fondo.limites);
  }
  const teselas = { cargadas: 0, conError: 0 };
  window.teselas = teselas;
  L.tileLayer(fondo.url, opciones)
    .on("tileload", () => teselas.cargadas++)
    .on("tileerror", () => teselas.conError++)
    .addTo(mapa);
  return mapa;
}

// El tramo encima del fondo, como capa GeoJSON (la de U-N9.4).
export function dibujarTramo(mapa, geojson) {
  return L.geoJSON(geojson, { style: { color: "#c62828", weight: 4 } }).addTo(mapa);
}
```

Leaflet pide las coordenadas como `[latitud, longitud]`. GeoJSON las escribe al revés, `[longitud, latitud]`, y `L.geoJSON` las da vuelta solo ([T-N9.4.7](#t-n9-4-7)). Por eso `limites` y `tramo.geojson` muestran los mismos números en distinto orden.

**`src/contenido/index.html`** (el archivo entero), la página que hace de contenido. Con `?fondo=oficina` usa el fondo de OSM, sólo para la falla F1:

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>EJ-N9.8 · El mapa del tramo sin conexión</title>
  <link rel="stylesheet" href="leaflet.css">
  <style>
    body { font-family: system-ui, sans-serif; margin: 1rem; }
    #mapa { height: 480px; width: 720px; border: 1px solid #999; }
  </style>
</head>
<body>
  <p id="fondo"></p>
  <div id="mapa" role="region" aria-label="Mapa del tramo"></div>
  <script type="module">
    import { FONDO_PROPIO, montar, dibujarTramo } from "./mapa.js";

    // El fondo «de la oficina»: el servidor de teselas de OpenStreetMap, que pide red y no permite el uso sin
    // conexión. Está acá sólo para la falla provocada (?fondo=oficina): el mapa del contenido usa el propio.
    const FONDO_OFICINA = {
      url: "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
      atribucion: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    };

    const p = new URLSearchParams(location.search);
    const fondo = p.get("fondo") === "oficina" ? FONDO_OFICINA : FONDO_PROPIO;
    // ?lugar=fuera centra el mapa lejos del área empaquetada (un punto cualquiera, 1 grado al oeste y al norte).
    const centro = p.get("lugar") === "fuera" ? [-33.6, -59.4] : [-34.61, -58.375];
    const zoom = Number(p.get("zoom") ?? 14);
    const conLimites = p.get("limites") !== "no";
    document.getElementById("fondo").textContent = `Fondo: ${fondo.url} · zoom ${zoom}`;

    const mapa = montar(document.getElementById("mapa"), { fondo, centro, zoom, conLimites });
    dibujarTramo(mapa, await (await fetch("tramo.geojson")).json());
    window.mapaListo = true;
  </script>
</body>
</html>
```

**`src/contenido/tramo.geojson`** (el archivo entero), el tramo sintético del caso, ILUSTRATIVO:

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": { "codigo": "RN99990020" },
      "geometry": { "type": "LineString", "coordinates": [[-58.4, -34.6], [-58.35, -34.62]] }
    }
  ]
}
```

**`src/anfitrion/servir.mjs`**, el servidor de apoyo, sólo con Node, está en la carpeta del ejemplo (no se copia aquí). Hace las veces del contenedor que entrega el contenido: sirve la página, el bundle, el tramo y las teselas desde el disco, y anota cada pedido. No pide nada a otro servidor.

**Paso 2: el bundle** (la segunda orden de [T-N9.5.1](#t-n9-5-1), parte 4; `SALIDA.md`, apartado 5, sin los avisos de npm sobre una versión nueva de npm):

```text
$ node --version
v22.23.5
$ npm ci

added 3 packages in 1s
$ npm ls --depth=0
tramo-mapa-sin-conexion@0.1.0 /ej
+-- esbuild@0.28.2
`-- leaflet@1.9.4

$ npm run build

> tramo-mapa-sin-conexion@0.1.0 build
> esbuild src/contenido/mapa.js --bundle --format=esm --outfile=dist/mapa.js && cp node_modules/leaflet/dist/leaflet.css dist/leaflet.css


  dist/mapa.js  380.7kb

⚡ Done in 16ms
```

El bundle, `dist/mapa.js`, pesa 389.788 bytes y trae Leaflet adentro, así que el contenido no pide la librería a ningún servidor. Con el fondo propio y el de la oficina, el código del mapa fue el mismo. Sólo cambió el objeto que la página le pasa a `montar` (escenas 1 y 2 de [T-N9.5.1](#t-n9-5-1)), y en la escena 2 la atribución cambió con él: «Leaflet | © OpenStreetMap contributors».

#### 5. Preguntas guía

- Si mañana el fondo propio se cambia por el de un proveedor que permite el uso sin conexión, ¿qué archivos de EJ-N9.8 cambian?
  *Pista:* el objeto `FONDO_PROPIO` en `mapa.js` y la primera pregunta de la parte 2; el componente aislado de [T-N9.4.3](#t-n9-4-3).
- Un compañero propone pedir el mapa a UICascaron como capacidad nativa «para que ande más rápido». ¿Qué cambia en cómo se publica cada arreglo del mapa?
  *Pista:* el «qué no es» de la primera pregunta de la parte 2.
- ¿Qué fuente pondrías en el informe para justificar el descarte de ArcGIS, y qué no podés afirmar sobre él?
  *Pista:* segunda pregunta de la parte 2, la respuesta y el «qué no es».
- ¿Qué tenés que escribir en el informe sobre cómo llegan las teselas al teléfono?
  *Pista:* «Lo que sigue abierto», en la parte 2, y la sección «Lo abierto» de la plantilla de la parte 7.
- ¿Por qué `limites` y el GeoJSON del tramo muestran las coordenadas en distinto orden?
  *Pista:* el párrafo después de `mapa.js` en la parte 4.
- ¿Cuándo no aplica? Cuando la app no tiene mapa, o cuando el mapa sólo se usa con señal y el panel alcanza. También cuando el organismo resolviera el cliente móvil de otro modo: el Plan deja abierta «la decisión tecnológica del cliente móvil» (Anexo A.5, Etapa 5).<!-- etapa 6: FPT:L1445 -->
  *Pista:* la apertura del capítulo, «Para quién».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un mapa para el panel y otro, con otra librería, para el teléfono | El mismo Leaflet 1.9.4 y el mismo GeoJSON; cambia sólo el fondo que se pasa |
| «Descartamos ArcGIS porque es peor» | «Descartado por la condición del código abierto del Plan (§2.4); exige aplicar una licencia de producción antes de publicar», con la fuente y la fecha |
| El informe elige si las teselas viajan por OTA o por el servidor | El informe dice que el canal está abierto y quién lo decide |
| `"leaflet": "^1.9.4"` | `"leaflet": "1.9.4"`, con `package-lock.json` y `npm ci` |

**Antipatrones.** Pedir al contenedor nativo una capacidad que el contenido puede resolver. Elegir la librería por una demostración y escribir el motivo después. Afirmar cosas de una plataforma descartada que no se probaron. Copiar el mapa del panel en lugar de reusar su código con otro fondo.

**Puntos clave.**
- El mapa del teléfono va en el contenido, con Leaflet por bundle JS, como en el panel.
- El fondo es un dato que se le pasa al mapa; el código no cambia.
- La librería tiene que ser de código abierto: ArcGIS queda afuera por esa condición.
- El canal de las teselas sigue abierto, y el informe lo dice.

#### 7. Anexo

El artefacto de esta sección, y la evaluación de la unidad, es **el informe del mapa sin conexión**. No tiene archivo propio: su forma se comenta aquí. Es breve, una o dos páginas, y cada afirmación lleva su fuente o su corrida.

| Sección del informe | Pregunta que la completa | Cómo se llena con EJ-N9.8 |
| --- | --- | --- |
| Dónde vive el mapa | ¿En qué parte de la app corre el mapa, y por qué ahí? | En el contenido, con Leaflet por bundle JS (lo fija UICascaron); el contenedor no dibuja |
| La librería | ¿Cuál, en qué versión exacta y con qué licencia? | Leaflet 1.9.4, BSD 2-Clause, fijada en `package.json` |
| El fondo | ¿De dónde salen las teselas, con qué licencia, qué área, qué niveles y cuánto pesan? | La ficha de [T-N9.5.1](#t-n9-5-1), parte 7 |
| Lo que se descarta | ¿Qué alternativa quedó afuera y por qué condición? | ArcGIS Maps SDK: código abierto sin excepciones (Plan, §2.4); exige aplicar una licencia de producción antes de publicar |
| Lo abierto | ¿Qué falta decidir, y quién lo decide? | El canal de las teselas, OTA o servidor del producto: UICascaron |
| La evidencia | ¿Qué corrida lo muestra, con qué versiones y en qué fecha? | `SALIDA.md` de EJ-N9.8, 2026-12-09: sin red, 12 de 12 teselas propias y 0 pedidos afuera |

**Lista de verificación.**
- [ ] El informe nombra la librería con versión exacta y licencia, cada una con su fuente.
- [ ] El origen y la licencia del fondo están anotados, y ninguna tesela sale de `tile.openstreetmap.org`.
- [ ] El descarte de ArcGIS cita la condición y la fuente, sin afirmar lo que no se probó.
- [ ] Lo abierto está escrito como abierto, con quién lo decide.
- [ ] La evidencia es una corrida sin red, con fecha y versiones.
- [ ] Un compañero lo revisó contra esta lista, con fecha.

**Fuentes.** Esri, *License levels and capabilities* (ArcGIS Maps SDK for .NET), [developers.arcgis.com/net/license-and-deployment/license-levels-and-capabilities/](https://developers.arcgis.com/net/license-and-deployment/license-levels-and-capabilities/), consultada el 2026-12-09. Leaflet 1.9.4, [LICENSE](https://github.com/Leaflet/Leaflet/blob/v1.9.4/LICENSE) en la etiqueta `v1.9.4` del repositorio público, consultado el 2026-12-09, y el `package.json` del paquete que instala `npm ci`; registro de npm, [registry.npmjs.org/leaflet](https://registry.npmjs.org/leaflet), `dist-tags`. La política de teselas. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.8-Mapa-Sin-Conexion/` (`package.json`, `src/contenido/`, `src/anfitrion/servir.mjs`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, §2.4 y Anexo A.5.

<a id="t-n9-5-3"></a>
### T-N9.5.3 Proximidad

Marca PPS: opcional · Escenarios: E5, E6 · Ejemplos: EJ-N9.9 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir, con una consulta en la base, qué observaciones cercanas describen el mismo problema y cuándo un agente está lo bastante cerca de una zona marcada para avisarle; a tratar las distancias como parámetros y no como normas.

**Qué se necesita.** Docker y la imagen `postgis/postgis:18-3.7` ([U-N6.2](#u-n6-2)<!-- etapa 6 -->); haber leído el SRC, [T-N9.2.3](#t-n9-2-3); leer SQL simple.

El análisis de proximidad es una de las preguntas típicas de un GIS: qué está cerca de qué. En el caso aparece dos veces. En la revisión de la oficina (E6), las observaciones cercanas y de la misma clasificación se ven agrupadas, para no convertir en dos tareas lo que es un solo bache. En el camino (E5), la app avisa cuando el agente se acerca a una zona de interés que marcó planeamiento. Las dos son la misma pregunta, «¿está a menos de tanto?», con otro número. Los valores por defecto del caso, 50 m para agrupar y 300 m para avisar, son supuestos a calibrar en la primera prueba, no normas (ILUSTRATIVOS). En este complemento los calibra planeamiento, en la revisión de esa prueba y con sus datos (ILUSTRATIVO).<!-- etapa 6: ART §5.8.2, T-N9.5.3 -->

#### 2. Definición

**¿Qué dos observaciones son el mismo bache?**

**Respuesta: dos observaciones de la misma clasificación que están a menos de un radio en metros; las ubicadas sin GPS, por el mojón, si coinciden en ruta, progresiva y clasificación.**

Resuelve que la revisión no abra dos reparaciones donde hay un solo problema. Son dos condiciones, y faltar una cambia el resultado. Cerca: el radio se aplica en un sistema métrico. En EJ-N9.9 se mide en EPSG:5348 (el sistema de la faja 6 de Argentina, en metros, ILUSTRATIVO como en [T-N9.2.3](#t-n9-2-3)). Con 50 m, las observaciones 1 y 2, a 30 m, quedan juntas. Con el radio sobre los grados de EPSG:4326 (falla F1), «50» son 50 grados, porque la función mide en la unidad del sistema («Distances are Cartesian distances in the units of the SRID.»), y los seis baches con GPS, incluida la 7, a 1,5 km de la 6, caen en un solo grupo: el mismo error de unidad que el largo en grados de [T-N9.2.3](#t-n9-2-3). De la misma clasificación: la fisura 3 está a 10 m del bache 1 y queda sola. Sin separar por clasificación (falla F2), cae en el grupo de los baches. Las observaciones sin GPS no tienen geometría: se agrupan por igualdad de ruta, progresiva y clasificación, en una rama aparte. Si todo va por la misma consulta (falla F3), quedan sin grupo. El **mojón** es el poste que marca la progresiva sobre la ruta. **Qué no es:** dos baches cercanos de distinta clasificación. Una fisura a 10 m de un bache es otro problema, aunque estén en el mismo lugar. Tampoco es «mismo tramo»: dos observaciones del mismo tramo pueden estar a un kilómetro y medio, como la 6 y la 7.

**¿Quedan juntas dos observaciones que están a más del radio?**

**Respuesta: sí, si otra observación las une: el agrupamiento por radio encadena.**

Resuelve una sorpresa de la primera prueba. `ST_ClusterWithinWin`, la función de PostGIS que usa el ejemplo, devuelve «a cluster number for each input geometry», con esta condición: «each geometry is within the specified distance of at least one other geometry in the same cluster». Basta estar cerca de una del grupo, no de todas. En EJ-N9.9, la 4 y la 6 están a 80 m y quedan juntas con 50 m, por la 5, que está a 40 m de cada una. Con 20 m, cada observación con GPS queda sola: el radio se cambia en la llamada, `grupos(20)`, sin tocar la consulta. Con 100 m, los grupos son los mismos que con 50, pero eso depende de estos datos y no es una regla. **Qué no es:** la regla «todas a menos del radio entre sí». Si el caso la pidiera, esta función no la cumple, y habría que escribir otra. El ejemplo no decide cuál de las dos es la regla del caso: eso lo dice la revisión con datos de la primera prueba (SIN VERIFICAR). `ST_ClusterDBSCAN` con `minpoints => 1` dio los mismos grupos sobre estos datos (`tests/comprobar.sql`); que encadene igual con cualquier dato no se comprobó aquí (SIN VERIFICAR).

**¿Cuándo le avisa la app al agente que se acerca a una zona que marcó planeamiento?**

**Respuesta: cuando la distancia entre su posición y la zona, medida en metros, es menor que la distancia de aviso de esa zona, 300 m por defecto.**

Resuelve que el agente no pase de largo una zona que había que verificar. Es la misma pregunta del agrupamiento con otro número, y el número vive en la zona (`aviso_m`), no en el código. En EJ-N9.9, `ST_DWithin` (la función que responde «¿están a menos de tanto?») avisó a 299 m y a 150 m, y no avisó a 301 m ni a 450 m. A 60 km/h, 300 m son 18 s de anticipación: la cuenta está en la corrida. **Qué no es:** el agrupamiento, aunque use la misma medida. El aviso compara una posición con una zona; el agrupamiento compara observaciones entre sí. Tampoco es una geocerca del teléfono: aquí se calcula en la base para mostrar la regla. Dónde se calcula en la app, en el contenido o en el contenedor, es de la guía 7, y allí queda A CONSTRUIR: el contenedor nativo de la `v0.5.3` no da ubicación ([T-N13.4.4](#t-n13-4-4)<!-- etapa 6 -->).

Términos de apoyo: **análisis de proximidad** (preguntar qué está cerca de qué); **función de ventana** (una función de SQL que calcula sobre un grupo de filas sin juntarlas; `OVER (PARTITION BY …)` dice el grupo); **`ST_Transform`** (pasa una geometría de un SRC a otro); **`ST_DWithin`**; **DBSCAN** (un método de agrupamiento por densidad; con `minpoints` 1, todo punto forma o integra un grupo).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E5 | El aviso por cercanía a una zona de interés, con la distancia en la zona | C2: en la app de captura, sin señal, el aviso tiene que resolverse en el teléfono; dónde, es de la guía 7 |
| E6 | Los grupos de la revisión: cercanas y de la misma clasificación, con el radio como parámetro | C5: las observaciones sin GPS se agrupan por mojón; un dato que falta no las borra |
| E1, E2 | No aplica: el alta de un tramo o de un bacheo no agrupa ni avisa | — |
| E3 | No aplica: el técnico corrige geometría en QGIS; no agrupa observaciones | — |
| E4 | No aplica: la consulta no agrega nada que levantar; corre en el PostGIS del caso | — |
| E7 | Al planificar, el radio y la distancia de aviso se registran como supuestos, con quién los calibra y cuándo | C3: fuera del compromiso; es de la extensión `X` |

En C1, con el método tradicional, «dos baches a menos de 50 m se ven en un grupo; una fisura cercana, no» es un criterio de aceptación de la historia de revisión (ILUSTRATIVO). Con SDD, el criterio va en la especificación con el radio como parámetro, y `tests/comprobar.sql` es su prueba.

#### 4. Ejemplos concretos

**EJ-N9.9 (AC).** Demuestra qué observaciones se agrupan con un radio en metros y la misma clasificación, que el radio es un parámetro, que el agrupamiento encadena, y cuándo avisa la app por cercanía. Fallas provocadas: F1, el radio en grados; F2, sin separar por clasificación; F3, las observaciones por mojón en la misma consulta. Precondiciones: Docker Engine y la imagen de abajo. Resultado esperado: con 50 m, los grupos `{1,2}`, `{3}`, `{4,5,6}` y `{7}`, y por mojón `{8,9}`, `{10}` y `{11}`; el aviso a 299 m sí y a 301 m no; «todas en verde». Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.9-Agrupar-Por-Radio/` del repositorio de guías (`README.md`, `src/`, `tests/`, `paso.sh`, `correr.sh` y `SALIDA.md`; revisión `372f648`), corrida del 2026-12-09 con `postgis/postgis:18-3.7` (digest `sha256:d15ce495…1269`; PostgreSQL 18.7 y PostGIS 3.7.0) y Docker Engine 29.10.1, en un contenedor sin red.

Todos los datos son ILUSTRATIVOS: el tramo es el sintético `RN99990020`, y cada observación se ubica a una distancia elegida en metros desde un punto del tramo, para que cada grupo se pueda comprobar a mano. «Observación» y «clasificación» son nombres de este ejemplo: el diccionario de datos v1 del caso no los trae. La observación es lo que el marco llama hallazgo ([§9](#mr-glosario)).

**Cómo se corre.** Desde la raíz del repositorio de guías:

```bash
bash Ejemplos/Complementos/Mapas/EJ-N9.9-Agrupar-Por-Radio/correr.sh
```

`correr.sh` abre un solo contenedor, sin red, con la carpeta montada en sólo lectura, y le pasa una contraseña generada para esa corrida. Desde la carpeta del ejemplo, a mano:

```bash
export POSTGRES_PASSWORD=$(head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n')
docker run --rm --name guias-ej-n9-9 --network none -v "$PWD":/ej:ro \
  -e POSTGRES_PASSWORD -e POSTGRES_DB=viales postgis/postgis:18-3.7 bash /ej/paso.sh
```

La imagen arranca como `root` y baja sola al usuario `postgres`: por eso aquí no va `--user`. Para probar otro radio: la carpeta se monta en sólo lectura y la base se apaga al terminar, así que el cambio se hace antes, en el archivo. Se cambia el número de una llamada de `src/agrupar.sql`, por ejemplo `SELECT * FROM grupos(100);` por `SELECT * FROM grupos(35);`, y se vuelve a correr `correr.sh`. Ese radio no se corrió.

**`paso.sh`** (el archivo entero), lo que corre dentro del contenedor: arranca PostgreSQL con el arranque de la propia imagen, corre los cuatro archivos SQL y lo apaga:

```bash
#!/bin/bash
# EJ-N9.9 · Lo que corre DENTRO del contenedor de PostGIS: arranca PostgreSQL con el arranque de la
# propia imagen, corre los cuatro archivos SQL y lo apaga. El contenedor termina solo.
set -u
echo "== contenedor $(hostname) · $(date -u +%FT%TZ)"
docker-entrypoint.sh postgres > /tmp/postgres.log 2>&1 &
PID=$!
for _ in $(seq 1 90); do pg_isready -q -h 127.0.0.1 -U postgres && break; sleep 1; done
pg_isready -h 127.0.0.1 -U postgres
psql -U postgres -d viales -Atc "select 'PostgreSQL ' || current_setting('server_version') || ' · PostGIS ' || postgis_lib_version()"

RC=0
correr() {  # correr <archivo> [opciones de psql]
  local f=$1; shift
  echo; echo "######## $f"
  psql -U postgres -d viales "$@" -f "/ej/$f"; local r=$?
  echo "rc de psql ($f): $r"
  return $r
}
correr src/capas.sql   -v ON_ERROR_STOP=1 || RC=1
correr src/agrupar.sql -v ON_ERROR_STOP=1 || RC=1
correr src/fallas.sql                       # sin ON_ERROR_STOP: las fallas son a propósito
correr tests/comprobar.sql -v ON_ERROR_STOP=1 || RC=1
[ $RC -ne 0 ] && { echo "-- últimas líneas del registro de postgres:"; tail -n 5 /tmp/postgres.log; }

kill -INT $PID; wait $PID
echo "== fin (postgres apagado) · rc $RC"
exit $RC
```

**`src/capas.sql`** (el archivo entero), las capas y los datos. Se guarda en 4326 y se mide en 5348, como en EJ-N9.2:

```sql
-- EJ-N9.9 · Las capas y las observaciones del ejemplo. Todo ILUSTRATIVO: el tramo usa la línea del de EJ-N6.6 (allí, RN99990040), y las
-- observaciones se ubican a una distancia conocida, en metros, para que cada agrupamiento se pueda comprobar a mano.
-- Se guarda en EPSG:4326 (grados) y se mide en EPSG:5348 (POSGAR 2007, faja 6, metros), como en EJ-N9.2.
\echo == capas.sql: la extensión, el tramo, las observaciones y una zona de interés
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE tramo (
    codigo    text PRIMARY KEY,
    geometria geometry(LineString, 4326)
);
INSERT INTO tramo VALUES ('RN99990020', ST_GeomFromText('LINESTRING(-58.4 -34.6, -58.35 -34.62)', 4326));

-- Un punto sobre el tramo: a la fracción «f» del dibujo, corrido «este_m» y «norte_m» metros.
-- Se calcula en 5348, donde la unidad es el metro, y se guarda en 4326.
CREATE FUNCTION sobre_el_tramo(f float8, este_m float8 DEFAULT 0, norte_m float8 DEFAULT 0)
RETURNS geometry(Point, 4326) LANGUAGE sql STABLE AS $$
    SELECT ST_Transform(
             ST_Translate(ST_LineInterpolatePoint(ST_Transform(geometria, 5348), f), este_m, norte_m),
             4326)::geometry(Point, 4326)
    FROM tramo WHERE codigo = 'RN99990020'
$$;

-- Una observación se ubica con el GPS (geometria) o, sin GPS, por el mojón: ruta y progresiva.
CREATE TABLE observacion (
    id            int PRIMARY KEY,
    clasificacion text NOT NULL,
    geometria     geometry(Point, 4326),
    ruta          text,
    progresiva    numeric(9,3),
    CHECK (geometria IS NOT NULL OR (ruta IS NOT NULL AND progresiva IS NOT NULL))
);

INSERT INTO observacion (id, clasificacion, geometria) VALUES
    (1, 'bache',  sobre_el_tramo(0.20)),
    (2, 'bache',  sobre_el_tramo(0.20, 30, 0)),   -- a 30 m de la 1
    (3, 'fisura', sobre_el_tramo(0.20, 0, 10)),   -- a 10 m de la 1, pero de otra clasificación
    (4, 'bache',  sobre_el_tramo(0.50)),
    (5, 'bache',  sobre_el_tramo(0.50, 0, 40)),   -- a 40 m de la 4
    (6, 'bache',  sobre_el_tramo(0.50, 0, 80)),   -- a 40 m de la 5 y a 80 m de la 4
    (7, 'bache',  sobre_el_tramo(0.80));          -- sola
INSERT INTO observacion (id, clasificacion, ruta, progresiva) VALUES
    (8,  'bache',  'RN9999', 3.250),
    (9,  'bache',  'RN9999', 3.250),
    (10, 'fisura', 'RN9999', 3.250),
    (11, 'bache',  'RN9999', 3.300);

-- La zona de interés que marca planeamiento, con su distancia de aviso (300 m por defecto: un supuesto a calibrar).
CREATE TABLE zona_interes (
    id        int PRIMARY KEY,
    nota      text NOT NULL,
    geometria geometry(Point, 4326) NOT NULL,
    aviso_m   int NOT NULL DEFAULT 300 CHECK (aviso_m > 0)
);
INSERT INTO zona_interes (id, nota, geometria) VALUES (1, 'verificar el bache del relevamiento anterior', sobre_el_tramo(0.30));

-- Dónde está el agente: cuatro posiciones sobre el mismo eje este-oeste que la zona, a 450, 301, 299 y 150 m.
CREATE TABLE posicion_agente (
    id        int PRIMARY KEY,
    geometria geometry(Point, 4326) NOT NULL
);
INSERT INTO posicion_agente VALUES
    (1, sobre_el_tramo(0.30, -450, 0)),
    (2, sobre_el_tramo(0.30, -301, 0)),
    (3, sobre_el_tramo(0.30, -299, 0)),
    (4, sobre_el_tramo(0.30, -150, 0));

SELECT f_table_name AS capa, type AS tipo, srid FROM geometry_columns ORDER BY 1;
```

**`src/agrupar.sql`** (el archivo entero), la regla. Es lo que el lector escribe:

```sql
-- EJ-N9.9 · Agrupar por radio y avisar por cercanía.
\echo == agrupar.sql
\pset footer off

-- La regla del caso: se agrupan las observaciones cercanas Y de la misma clasificación; las ubicadas por mojón,
-- si coinciden en ruta, progresiva y clasificación. El radio es un parámetro: se cambia sin tocar la consulta.
CREATE FUNCTION grupos(radio_m float8)
RETURNS TABLE (grupo text, clasificacion text, ids int[], como text) LANGUAGE sql STABLE AS $$
    WITH por_gps AS (
        SELECT id, clasificacion,
               -- ST_ClusterWithinWin: dos puntos quedan en el mismo grupo si están a menos de radio_m,
               -- directamente o a través de otros (encadenado). Se mide en 5348: metros.
               ST_ClusterWithinWin(ST_Transform(geometria, 5348), radio_m)
                   OVER (PARTITION BY clasificacion) AS n
        FROM observacion WHERE geometria IS NOT NULL
    )
    SELECT 'gps ' || clasificacion || ' ' || n, clasificacion, array_agg(id ORDER BY id), 'radio ' || radio_m || ' m'
    FROM por_gps GROUP BY clasificacion, n
    UNION ALL
    SELECT 'mojón ' || ruta || ' km ' || progresiva || ' ' || clasificacion, clasificacion, array_agg(id ORDER BY id),
           'misma ruta, progresiva y clasificación'
    FROM observacion WHERE geometria IS NULL GROUP BY ruta, progresiva, clasificacion
    ORDER BY 3
$$;

\echo
\echo -- 1 · las distancias que importan, en metros (5348 y elipsoide)
SELECT a.id AS de, b.id AS a, a.clasificacion || ' / ' || b.clasificacion AS clasificaciones,
       round(ST_Distance(ST_Transform(a.geometria, 5348), ST_Transform(b.geometria, 5348))::numeric, 2) AS m_5348,
       round(ST_Distance(a.geometria::geography, b.geometria::geography)::numeric, 2) AS m_geography
FROM observacion a JOIN observacion b ON (a.id, b.id) IN ((1,2), (1,3), (4,5), (5,6), (4,6), (6,7))
ORDER BY 1, 2;

\echo
\echo -- 2 · radio 50 m, el valor por defecto (un supuesto a calibrar)
SELECT * FROM grupos(50);

\echo
\echo -- 3 · el mismo pedido con radio 20 m: se cambia el número, no la consulta
SELECT * FROM grupos(20);

\echo
\echo -- 4 · radio 100 m
SELECT * FROM grupos(100);

\echo
\echo -- 5 · el aviso por cercanía: ¿el agente está a menos de la distancia de aviso de la zona?
SELECT p.id AS posicion, z.aviso_m,
       round(ST_Distance(ST_Transform(p.geometria, 5348), ST_Transform(z.geometria, 5348))::numeric, 2) AS m_5348,
       ST_DWithin(ST_Transform(p.geometria, 5348), ST_Transform(z.geometria, 5348), z.aviso_m) AS avisa
FROM posicion_agente p CROSS JOIN zona_interes z ORDER BY 1;

\echo
\echo -- 6 · cuánto anticipa el aviso: 300 m a 60 km/h, en segundos
SELECT 300 / (60 / 3.6) AS segundos_a_60_kmh;
```

**La salida de `agrupar.sql`** (`SALIDA.md`, apartado 5; se omiten la salida de 20 m, en la que cada observación con GPS queda sola, y la de 100 m, igual a la de 50):

```text
-- 1 · las distancias que importan, en metros (5348 y elipsoide)
 de | a | clasificaciones | m_5348  | m_geography 
----+---+-----------------+---------+-------------
  1 | 2 | bache / bache   |   30.00 |       29.99
  1 | 3 | bache / fisura  |   10.00 |       10.00
  4 | 5 | bache / bache   |   40.00 |       39.99
  4 | 6 | bache / bache   |   80.00 |       79.98
  5 | 6 | bache / bache   |   40.00 |       39.99
  6 | 7 | bache / bache   | 1564.17 |     1563.87

-- 2 · radio 50 m, el valor por defecto (un supuesto a calibrar)
            grupo             | clasificacion |   ids   |                  como                  
------------------------------+---------------+---------+----------------------------------------
 gps bache 1                  | bache         | {1,2}   | radio 50 m
 gps fisura 0                 | fisura        | {3}     | radio 50 m
 gps bache 0                  | bache         | {4,5,6} | radio 50 m
 gps bache 2                  | bache         | {7}     | radio 50 m
 mojón RN9999 km 3.250 bache  | bache         | {8,9}   | misma ruta, progresiva y clasificación
 mojón RN9999 km 3.250 fisura | fisura        | {10}    | misma ruta, progresiva y clasificación
 mojón RN9999 km 3.300 bache  | bache         | {11}    | misma ruta, progresiva y clasificación

-- 5 · el aviso por cercanía: ¿el agente está a menos de la distancia de aviso de la zona?
 posicion | aviso_m | m_5348 | avisa 
----------+---------+--------+-------
        1 |     300 | 450.00 | f
        2 |     300 | 301.00 | f
        3 |     300 | 299.00 | t
        4 |     300 | 150.00 | t

-- 6 · cuánto anticipa el aviso: 300 m a 60 km/h, en segundos
  segundos_a_60_kmh  
---------------------
 18.0000000000000000
```

La columna `m_geography` mide sobre el elipsoide, sin proyectar: a lo sumo 0,3 m menos que 5348 (en el par 6–7). Para un radio de 50 m, la diferencia no cambia ningún grupo de estos datos. El número del grupo (`bache 1`, `bache 0`) es un rótulo de la función: no se guarda ni se compara entre corridas.

**`src/fallas.sql`** (el archivo entero). Cada falla cambia una sola cosa de la consulta de `agrupar.sql`:

```sql
-- EJ-N9.9 · Fallas provocadas: cada una cambia UNA cosa de la consulta buena (src/agrupar.sql).
\echo == fallas.sql
\pset footer off

\echo
\echo -- F1 · el radio en el sistema guardado (4326): «50» son 50 grados, no 50 metros
SELECT clasificacion, n AS grupo, array_agg(id ORDER BY id) AS ids
FROM (SELECT id, clasificacion, ST_ClusterWithinWin(geometria, 50) OVER (PARTITION BY clasificacion) AS n
      FROM observacion WHERE geometria IS NOT NULL) g
GROUP BY clasificacion, n ORDER BY 3;

\echo
\echo -- F2 · sin separar por clasificación: la fisura 3 cae en el grupo de los baches 1 y 2
SELECT n AS grupo, array_agg(id ORDER BY id) AS ids, array_agg(DISTINCT clasificacion) AS clasificaciones
FROM (SELECT id, clasificacion, ST_ClusterWithinWin(ST_Transform(geometria, 5348), 50) OVER () AS n
      FROM observacion WHERE geometria IS NOT NULL) g
GROUP BY n ORDER BY 2;

\echo
\echo -- F3 · todas las observaciones a la misma ventana: las ubicadas por mojón no tienen geometría y quedan sin grupo
SELECT id, clasificacion, ruta, progresiva,
       ST_ClusterWithinWin(ST_Transform(geometria, 5348), 50) OVER (PARTITION BY clasificacion) AS grupo
FROM observacion ORDER BY id;
```

**La salida de las fallas** (`SALIDA.md`, apartado 5):

```text
-- F1 · el radio en el sistema guardado (4326): «50» son 50 grados, no 50 metros
 clasificacion | grupo |      ids      
---------------+-------+---------------
 bache         |     0 | {1,2,4,5,6,7}
 fisura        |     0 | {3}

-- F2 · sin separar por clasificación: la fisura 3 cae en el grupo de los baches 1 y 2
 grupo |   ids   | clasificaciones 
-------+---------+-----------------
     0 | {1,2,3} | {bache,fisura}
     1 | {4,5,6} | {bache}
     2 | {7}     | {bache}

-- F3 · todas las observaciones a la misma ventana: las ubicadas por mojón no tienen geometría y quedan sin grupo
 id | clasificacion |  ruta  | progresiva | grupo 
----+---------------+--------+------------+-------
  1 | bache         |        |            |     1
  2 | bache         |        |            |     1
  3 | fisura        |        |            |     0
  4 | bache         |        |            |     3
  5 | bache         |        |            |     3
  6 | bache         |        |            |     3
  7 | bache         |        |            |     4
  8 | bache         | RN9999 |      3.250 |      
  9 | bache         | RN9999 |      3.250 |      
 10 | fisura        | RN9999 |      3.250 |      
 11 | bache         | RN9999 |      3.300 |      
```

**`tests/comprobar.sql`** (el archivo entero), las comprobaciones. Si una no se cumple, `psql` termina con error:

```sql
-- EJ-N9.9 · Comprobaciones: si alguna no se cumple, psql termina con error (ON_ERROR_STOP).
\echo == comprobar.sql
CREATE FUNCTION grupos_como_texto(radio_m float8) RETURNS text LANGUAGE sql STABLE AS $$
    SELECT string_agg(array_to_string(ids, ','), ' | ' ORDER BY ids) FROM grupos(radio_m)
$$;

DO $$
DECLARE
    t text; d float8; n int;
BEGIN
    -- Las distancias del armado son las pedidas (en 5348, con 1 cm de tolerancia).
    SELECT ST_Distance(ST_Transform(a.geometria, 5348), ST_Transform(b.geometria, 5348)) INTO d
    FROM observacion a, observacion b WHERE a.id = 4 AND b.id = 6;
    IF abs(d - 80) > 0.01 THEN RAISE EXCEPTION 'distancia 4-6: se esperaban 80 m, da %', d; END IF;

    -- Radio 50: 1 y 2 juntas (30 m); 3 sola (otra clasificación, a 10 m); 4, 5 y 6 juntas por encadenamiento
    -- (4 y 6 están a 80 m); 7 sola; por mojón, 8 y 9 juntas, 10 sola (fisura) y 11 sola (otra progresiva).
    t := grupos_como_texto(50);
    IF t <> '1,2 | 3 | 4,5,6 | 7 | 8,9 | 10 | 11' THEN RAISE EXCEPTION 'radio 50: %', t; END IF;

    -- Radio 20: ninguna observación con GPS queda con otra.
    t := grupos_como_texto(20);
    IF t <> '1 | 2 | 3 | 4 | 5 | 6 | 7 | 8,9 | 10 | 11' THEN RAISE EXCEPTION 'radio 20: %', t; END IF;

    -- ST_ClusterDBSCAN con minpoints 1 da los mismos grupos que ST_ClusterWithinWin sobre estos datos.
    -- Cada par de observaciones está junto con un método si y sólo si lo está con el otro.
    SELECT count(*) INTO n FROM (
        SELECT id, clasificacion,
               ST_ClusterWithinWin(ST_Transform(geometria, 5348), 50) OVER w AS a,
               ST_ClusterDBSCAN(ST_Transform(geometria, 5348), eps => 50, minpoints => 1) OVER w AS b
        FROM observacion WHERE geometria IS NOT NULL
        WINDOW w AS (PARTITION BY clasificacion)) p
    JOIN (
        SELECT id, clasificacion,
               ST_ClusterWithinWin(ST_Transform(geometria, 5348), 50) OVER w AS a,
               ST_ClusterDBSCAN(ST_Transform(geometria, 5348), eps => 50, minpoints => 1) OVER w AS b
        FROM observacion WHERE geometria IS NOT NULL
        WINDOW w AS (PARTITION BY clasificacion)) q
      ON p.clasificacion = q.clasificacion AND p.id < q.id
    WHERE (p.a = q.a) <> (p.b = q.b);
    IF n <> 0 THEN RAISE EXCEPTION 'DBSCAN (minpoints 1) y ClusterWithinWin difieren en % pares', n; END IF;

    -- El aviso: a 299 m avisa, a 301 m no.
    SELECT count(*) INTO n FROM posicion_agente p, zona_interes z
    WHERE ST_DWithin(ST_Transform(p.geometria, 5348), ST_Transform(z.geometria, 5348), z.aviso_m);
    IF n <> 2 THEN RAISE EXCEPTION 'avisos: se esperaban 2 (299 y 150 m), hay %', n; END IF;
    PERFORM 1 FROM posicion_agente p, zona_interes z
    WHERE p.id = 2 AND ST_DWithin(ST_Transform(p.geometria, 5348), ST_Transform(z.geometria, 5348), z.aviso_m);
    IF FOUND THEN RAISE EXCEPTION 'la posición a 301 m no tendría que avisar'; END IF;

    RAISE NOTICE 'comprobar.sql: todas en verde';
END $$;
```

En la corrida, la comprobación terminó con «NOTICE: comprobar.sql: todas en verde» y el contenedor, con salida 0. Lo que el ejemplo no muestra: el índice espacial, el rendimiento con muchas observaciones y la pantalla de revisión.

#### 5. Preguntas guía

- ¿Por qué la 4 y la 6, a 80 m, quedan en el mismo grupo con un radio de 50 m? ¿Qué tendría que pedir la regla para separarlas?
  *Pista:* parte 2, segunda pregunta, y la tabla de distancias de la parte 4.
- Un compañero escribe `ST_ClusterWithinWin(geometria, 50)` sobre la columna guardada y obtiene un solo grupo. ¿Qué pasó?
  *Pista:* falla F1 en la parte 4; el SRC de [T-N9.2.3](#t-n9-2-3).
- Una fisura y un bache a 10 m, ¿van a la misma tarea correctiva?
  *Pista:* parte 2, primera pregunta, y la falla F2.
- ¿Qué pasa con las observaciones cargadas por mojón si la consulta sólo mira la geometría?
  *Pista:* falla F3 y la segunda rama de `grupos` en `agrupar.sql`.
- ¿De dónde salen los 50 m y los 300 m, y quién los cambia?
  *Pista:* parte 1, último párrafo; la columna `aviso_m` de `capas.sql` y la llamada `grupos(20)`.
- ¿Cuándo no se agrupan dos observaciones cercanas?
  *Pista:* parte 2, primera pregunta: las dos condiciones y la rama por mojón; y los grupos por mojón de la salida de 50 m.
- ¿Cuándo no aplica? Cuando cada observación ya llega con el problema identificado, por ejemplo con un código de activo único, y no hace falta inferir por la distancia; o cuando lo cargado es tan poco que la revisión lo ve sin ayuda (criterio de este complemento).
  *Pista:* la fila E6 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `ST_ClusterWithinWin(geometria, 50)` sobre 4326 | El radio sobre una geometría en un SRC métrico, con la unidad dicha |
| Un solo agrupamiento para todas las clasificaciones | `PARTITION BY clasificacion` |
| «50 m» escrito dentro de la consulta como si fuera una norma | El radio como parámetro, registrado como supuesto con quién lo calibra |
| Las observaciones sin GPS desaparecen del resultado | Una rama por mojón: ruta, progresiva y clasificación |
| Se prueba con datos al azar y se mira si «parece bien» | Datos ubicados a distancias conocidas y una comprobación que falla si un grupo cambia |

**Antipatrones.** Presentar 50 m o 300 m como norma. Dar por sentado que «a menos de 50 m» quiere decir «todas a menos de 50 m entre sí». Medir en grados. Confiar en el número de grupo entre corridas. Agrupar sin mirar la clasificación porque «están en el mismo lugar».

**Puntos clave.**
- El mismo bache: cerca, en metros, y de la misma clasificación.
- El agrupamiento por radio encadena: basta estar cerca de una del grupo.
- El radio y la distancia de aviso son parámetros, supuestos a calibrar.
- Sin GPS no hay radio: se agrupa por ruta, progresiva y clasificación.

#### 7. Anexo

El artefacto de esta sección es la regla de agrupamiento y aviso, tal como se registra para la revisión. Su ficha:

| Campo | Pregunta que lo completa | En EJ-N9.9 |
| --- | --- | --- |
| Radio | ¿Cuántos metros, y quién lo calibra y cuándo? | 50 m por defecto; parámetro de `grupos(radio_m)`; supuesto a calibrar por planeamiento en la revisión de la primera prueba (ILUSTRATIVO) |
| SRC de la medida | ¿En qué sistema se mide, y está en metros? | EPSG:5348 (ILUSTRATIVO); se guarda en 4326 |
| Condición de clase | ¿Qué tiene que coincidir, además de la distancia? | La clasificación |
| Sin GPS | ¿Cómo se agrupan las observaciones sin geometría? | Igual ruta, progresiva y clasificación |
| Encadenado | ¿Basta estar cerca de una del grupo, o de todas? | De una: `ST_ClusterWithinWin` encadena |
| Distancia de aviso | ¿Dónde vive el valor y cuánto anticipa? | En la zona, `aviso_m`, 300 m por defecto: 18 s a 60 km/h; se calibra como el radio |
| Prueba | ¿Qué comprobación falla si la regla cambia? | `tests/comprobar.sql` |

**Lista de verificación.**
- [ ] El radio y la distancia de aviso están en metros, con su SRC.
- [ ] La regla separa por clasificación y trata las observaciones sin GPS.
- [ ] Está dicho si el agrupamiento encadena.
- [ ] Los valores figuran como supuestos, con quién los calibra y cuándo.
- [ ] Una comprobación con datos a distancias conocidas falla si un grupo cambia.

**Fuentes.** PostGIS, *ST_ClusterWithinWin*, [postgis.net/docs/ST_ClusterWithinWin.html](https://postgis.net/docs/ST_ClusterWithinWin.html) («Availability: 3.4.0»), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.9-Agrupar-Por-Radio/` (`src/`, `tests/comprobar.sql`, `paso.sh`, `SALIDA.md`), corrida del 2026-12-09.
