<a id="u-n9-4"></a>
## U-N9.4 Leaflet con OSM en el panel

Marca PPS: esencial (parte conceptual de [T-N9.4.1](#t-n9-4-1), [T-N9.4.3](#t-n9-4-3) y [T-N9.4.5](#t-n9-4-5)) · complementario (construcción); [T-N9.4.4](#t-n9-4-4), opcional (Etapa 2)

**Qué es.** Quien consulta el panel quiere ver dónde están los tramos y los bacheos, sobre un fondo de calles que le permita ubicarse, y poder ocultar un tipo de elemento para mirar el otro. Esta unidad enseña a armar ese mapa en el navegador con Leaflet (la librería de mapas de JavaScript que usa el caso) sobre el fondo de OpenStreetMap (OSM, un mapa libre hecho por voluntarios): qué capa le entrega la API (en GeoJSON, el formato de texto en que viaja la capa; [T-N9.4.7](#t-n9-4-7)), cómo la dibuja, qué hay que cumplir para usar ese fondo y cómo se deja el mapa encerrado en un componente, para que cambiar de librería no obligue a tocar las páginas. Cierra con la sección del estudio de factibilidad que compara Leaflet con MapLibre GL JS. Cómo cruza un dato entre C# y JavaScript no se enseña aquí: es de la costura de la guía 1, [U-N4.10](#u-n4-10)<!-- etapa 6 -->.

**Para quién.** El practicante que en el Plan de Trabajo de la PPS (la práctica profesional supervisada de los primeros lectores) lleva la red y el mapa: el perfil A del marco de referencia ([§4](#mr-actores)), al que el Plan le asigna la «geometría del tramo y patrón de capa publicada; mapa con control de tipos».<!-- etapa 6: PC:L275 --> Le sirve en dos escenarios del marco ([§2](#mr-escenarios), escenarios E1 a E7): E1, el alta y la consulta de un tramo, y E2, el alta de un bacheo, que el mapa muestra como segundo tipo. Las tablas de cada tema dicen además qué cambia por contexto (marco, [§3](#mr-contextos)): C1, el método, tradicional o SDD; C2, el cliente, web o captura sin conexión; C3, el alcance, el compromiso o los Bloques; C4, la superficie del tramo; y C5, el estado de carga del dato. El sexto, CTX-EXISTENTE (agregar a una aplicación que ya existe), no aplica a este capítulo. El actor es el usuario de consulta (nivel 1), que sólo mira. En la ruta de la PPS, la tarea 3 del Plan pide sólo lo conceptual de [T-N9.4.1](#t-n9-4-1), [T-N9.4.3](#t-n9-4-3) y [T-N9.4.5](#t-n9-4-5); la construcción entra con los Bloques: «Bloque 1, el mapa; Bloque 2, el control de tipos».<!-- etapa 6: FPT:L291-L292 -->

**Qué deja.** El mapa de los tramos con el fondo de OSM y su atribución a la vista, con un control para ocultar y mostrar los bacheos; el mismo mapa detrás de un componente que se cambia sin tocar la página; y la sección A del estudio de factibilidad, con forma de registro de decisión. Se comprueba con dos cláusulas del criterio de cierre de la etapa base del Plan (Anexo B), demostradas ante un compañero:<!-- etapa 6: FPT:L1505, L1513; PA:L219, L223 -->

| Cláusula del Anexo B | Qué muestra este capítulo | Qué no muestra |
| --- | --- | --- |
| 7 · «El tramo y sus elementos se ven en el mapa liviano, y el usuario oculta y vuelve a mostrar un tipo de elemento» | EJ-N9.6: tres tramos y dos bacheos dibujados; sin «Bacheos», cero bacheos y ningún pedido nuevo ([T-N9.4.2](#t-n9-4-2)) | El mapa dentro del panel, con la API y la base: es EJ-N9.I, al final del capítulo |
| 3 · La baja lógica «deja de verse en las consultas y en el mapa pero se conserva en la base» | EJ-N9.6 dibuja la capa publicada de EJ-N9.5, que no trae la baja ([T-N9.4.2](#t-n9-4-2)). Dar de baja y ver desaparecer el tramo en el mapa: es EJ-N9.I, al final del capítulo (tras la baja, la API trae 1 tramo y el mapa dibuja 1) | Que la fila sigue en la base: la baja es un `UPDATE`, y la corrida no volvió a consultar la tabla |

**Qué hay que saber antes.**
- De este complemento: la capa publicada, [T-N9.3.3](#t-n9-3-3), que es lo que el mapa muestra; y el sistema de referencia de coordenadas (SRC), [T-N9.2.3](#t-n9-2-3).
- Para la construcción, de la guía 1: la regla de dependencia y el puerto con su adaptador, [U-N1.3](#u-n1-3)<!-- etapa 6 -->; el endpoint de sólo lectura que entrega la capa, [U-N3.1](#u-n3-1)<!-- etapa 6 -->; la interoperabilidad con JavaScript, [U-N4.6](#u-n4-6)<!-- etapa 6 -->; y la costura del mapa, [U-N4.10](#u-n4-10)<!-- etapa 6 -->, con su ejemplo EJ-N4.21 construido, porque EJ-N9.6 se monta sobre él. Para [T-N9.4.5](#t-n9-4-5), el registro de decisión, [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->.
- Leer TypeScript simple: se aprende con la costura ([U-N4.10](#u-n4-10)<!-- etapa 6 -->). Leer una prueba de NUnit: guía 1.
- El glosario del caso: tramo, bacheo, capa publicada (marco de referencia, [§9](#mr-glosario)).

Cómo queda armado en el panel. Ningún ejemplo de las secciones lo arma entero: es lo que arma EJ-N9.I, al final del capítulo.

```mermaid
flowchart LR
  B[("PostGIS<br/>capa publicada<br/>sin bajas")] --> API["API · endpoint de sólo lectura<br/>GeoJSON en 4326"]
  API --> C["componente Blazor<br/>MapaDeTramos"]
  C -->|"la costura (guía 1)"| L["Leaflet en el navegador<br/>una capa por tipo + control"]
  F["fondo de calles<br/>OSM, desde la configuración"] -.->|"sólo si se configura;<br/>con su atribución"| L
```

**Temas.** [T-N9.4.1 Leaflet y fondo OSM](#t-n9-4-1) · [T-N9.4.6 Condiciones de uso del fondo](#t-n9-4-6) · [T-N9.4.7 De la capa en C# a la librería](#t-n9-4-7) · [T-N9.4.2 Capa GeoJSON y control de tipos](#t-n9-4-2) · [T-N9.4.4 Coloreo por un dato](#t-n9-4-4) · [T-N9.4.3 Mapa como componente aislado](#t-n9-4-3) · [T-N9.4.5 Leaflet frente a MapLibre](#t-n9-4-5) · [El tramo de punta a punta: EJ-N9.I](#u-n9-4-ej-n9-i)

El orden no es el de los ids: el fondo y sus condiciones van juntos; la capa que entrega la API va antes de cómo se filtra y se pinta; el aislamiento va antes de la decisión de cambiar de librería, que lo usa. Quien sigue la ruta de la PPS lee [T-N9.4.1](#t-n9-4-1), [T-N9.4.3](#t-n9-4-3) y [T-N9.4.5](#t-n9-4-5); la última resume en una línea lo que toma de las demás.

<a id="t-n9-4-1"></a>
### T-N9.4.1 Leaflet y fondo OSM

Marca PPS: esencial (parte conceptual) · complementario (práctica) · Escenarios: E1, E2 · Ejemplos: EJ-N9.6 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir lo que pone el fondo de calles de lo que pone el sistema en un mapa web, y a armar ese mapa con Leaflet sobre la capa publicada, de modo que el fondo sea un agregado que se configura y no una condición para ver los tramos.

**Qué se necesita.** Docker y tres imágenes: `mcr.microsoft.com/dotnet/sdk:10.0.403`, `node:22-alpine` por el digest de la costura (la huella `sha256:` que identifica una imagen exacta, más firme que la etiqueta) y `mcr.microsoft.com/playwright:v1.62.1-noble` (la de Playwright, una herramienta que maneja un navegador desde un programa; [T-N9.4.6](#t-n9-4-6)); la costura de la guía 1 (EJ-N4.21) construida; y la capa publicada de [T-N9.3.3](#t-n9-3-3).

Un mapa web no es una sola imagen: son dos cosas superpuestas. Abajo, el fondo, un mosaico de imágenes de calles que sirve un tercero; arriba, la capa del sistema, las líneas de los tramos y los puntos de los bacheos que salen de la base. El Plan de Trabajo elige para el caso «Leaflet, con OpenStreetMap como mapa de fondo», una librería que «trae de serie el control para mostrar u ocultar capas» (§2.4).<!-- etapa 6: FPT:L352-L353 --> Esta sección arma ese mapa sobre la capa publicada y muestra, con una corrida sin red, que los tramos se siguen viendo cuando el fondo no llega. Lo que hay que cumplir para usar el fondo es de [T-N9.4.6](#t-n9-4-6); la capa que viaja, de [T-N9.4.7](#t-n9-4-7).

#### 2. Definición

**¿Qué pone el fondo de calles y qué pone el sistema?**

**Respuesta: el fondo pone el contexto (calles, localidades, ríos), en imágenes que sirve un tercero; el sistema pone sus datos, los tramos y los bacheos de la capa publicada, dibujados encima.**

Resuelve que quien consulta ubique un tramo sin conocer sus coordenadas, y que el proyecto no tenga que dibujar calles: el fondo ya existe y es de otros. El fondo se arma con **teselas**, recortes cuadrados de imagen que el navegador pide según la zona y el acercamiento; en EJ-N9.6, la vista de tres tramos pidió 12 teselas (parte 4, paso 2). La capa del sistema, en cambio, llega una sola vez desde el anfitrión (en EJ-N9.6, el servidor web chico que hace las veces del panel: sirve la página, el código y la capa, `/capa.geojson`) y Leaflet la dibuja como trazos. **Qué no es:** la capa de tramos. Si el fondo falla, el mapa pierde las calles, no los tramos; y nada de lo que hay en el fondo es un dato del organismo: un camino que se ve en el fondo no es un tramo de la red hasta que alguien lo da de alta ([T-N9.4.6](#t-n9-4-6), sobre tomar geometría del fondo).

**¿Con qué se arma, en el navegador, un mapa que se mueve, se acerca y muestra capas, sin programar el dibujo a mano?**

**Respuesta: con una librería de mapas web; en el caso, Leaflet 1.9.4, que dibuja capas de datos y teselas y trae el control de capas de serie.**

Resuelve el arrastre, el acercamiento, el pedido de teselas y el dibujo de líneas y puntos, que serían semanas de trabajo. El glosario del Plan la define como «Librería abierta de mapas web».<!-- etapa 6: PG:L90 --> La versión es la 1.9.4: la página de instalación de Leaflet dice «Leaflet 1.9.4 is the last 1.x release, and npm install leaflet installs it until 2.0.0 is out», y la referencia que se usa en este capítulo es la de esa versión («This reference reflects Leaflet 1.9.4, the latest stable release»). **Qué no es:** un GIS ni un servicio de mapas. El glosario del Plan llama al mapa del caso «Visualizador rápido», «sin análisis ni edición»:<!-- etapa 6: PG:L88 --> no mide, no cruza capas ni edita geometría, que es lo que hace QGIS ([U-N9.1](#u-n9-1)). Tampoco es Google Maps, que es un servicio con sus propias condiciones ([T-N9.4.6](#t-n9-4-6)).

**¿Qué ve quien consulta si las imágenes de calles no llegan?**

**Respuesta: los tramos y los bacheos sobre un fondo gris, con la atribución en su lugar; el mapa sigue sirviendo para lo que el sistema muestra.**

Resuelve que una caída del servidor de teselas, o una red que las bloquea, no deje al usuario sin la información del sistema. El Plan lo pone como requisito: «El mapa muestra tramos y elementos aunque el fondo no cargue» (Anexo G).<!-- etapa 6: FPT:L2187-L2188 --> En EJ-N9.6, con el navegador sin red, los 12 pedidos de teselas se cortaron, el mapa dibujó 3 tramos y 2 bacheos, y la atribución quedó visible abajo a la derecha (parte 4, paso 2, y la captura `2-fondo-cortado.png`). **Qué no es:** un error del mapa que haya que tapar con un mensaje. La consola del navegador muestra un `net::ERR_FAILED` por cada tesela, y está bien que lo muestre: el mapa no depende de ellas.

Términos de apoyo: **tesela** (cada recorte cuadrado de imagen con que se arma el fondo; su dirección lleva el acercamiento y la posición, `{z}/{x}/{y}`); **capa de teselas** (la capa de Leaflet que las pide y las ubica, `tileLayer`); **acercamiento** o *zoom* (el nivel de detalle: 12, en la vista de EJ-N9.6); **atribución** (el texto que dice de quién son los datos del mapa, en un recuadro de Leaflet; se trata en [T-N9.4.6](#t-n9-4-6)); **anfitrión** (el servidor web chico que, en el ejemplo, hace las veces del panel); **digest** (la huella `sha256:` que identifica una imagen exacta); y, de la costura ([U-N4.10](#u-n4-10)<!-- etapa 6 -->), **bundle**, **capa de interop**, **acuse** y **callback**.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta ve el tramo dado de alta sobre las calles, sin poder cambiarlo: el mapa no edita | C4: la superficie no cambia el dibujo de la línea; el color lo trata [T-N9.4.4](#t-n9-4-4). C5: el tramo incompleto también se dibuja (punteado) |
| E2 | El bacheo aparece como un segundo tipo de elemento, un punto sobre su tramo | En la base del caso el bacheo todavía no tiene geometría: los puntos de EJ-N9.6 son ILUSTRATIVOS |
| E3 | El mapa muestra la misma capa publicada que QGIS abre con la cuenta de consulta ([T-N9.3.3](#t-n9-3-3)); la edición sigue en QGIS | C3: Bloques 1 y 2 |
| E4 | El mapa no agrega nada que levantar: el bundle (el único archivo JavaScript en que esbuild junta el código del mapa y Leaflet; [U-N4.10](#u-n4-10)<!-- etapa 6 -->) viaja con el panel y el fondo es una URL de la configuración | Sin red, el mapa se levanta igual, sin fondo |
| E5, E6 | No aplica: el mapa del teléfono sin señal y el agrupamiento por radio son de [U-N9.5](#u-n9-5) | C2: el panel es web y no funciona sin conexión; el fondo sin conexión pide teselas propias |
| E7 | Al planificar, «el mapa» son dos tareas distintas: la capa del sistema (Bloque 1) y el control de tipos (Bloque 2) | C3: el compromiso no tiene mapa |

En C1 la diferencia está en dónde se escribe el criterio: con el método tradicional, la cláusula 7 del Anexo B es el criterio de aceptación de la historia «como usuario de consulta quiero ver los tramos sobre un mapa y ocultar un tipo» (ILUSTRATIVO); con SDD, «el mapa muestra la capa aunque el fondo no cargue» va como criterio verificable de la especificación, y la corrida sin red es su prueba.

#### 4. Ejemplos concretos

**EJ-N9.6 (AC).** Demuestra qué capa cruza hacia el mapa y qué hace Leaflet con ella: la capa publicada viaja como GeoJSON, el mapa la dibuja con dos tipos de elemento (tramos y bacheos), deja ocultar uno sin volver a pedir los datos y, si se le da un fondo de calles, muestra su atribución. Se monta sobre la costura de la guía 1 (EJ-N4.21) sin copiarla. Fallas provocadas: F1, el lado .NET escribe las dos coordenadas al revés ([T-N9.4.7](#t-n9-4-7)); F2, el fondo de OSM sin red (esta sección y [T-N9.4.6](#t-n9-4-6)). Precondiciones: Docker Engine, las tres imágenes de abajo y la costura construida (`npm ci && npm run build` en su carpeta `mapa-tramo/`, como enseña [T-N4.10.3](#t-n4-10-3)<!-- etapa 6 -->). Resultado esperado: 5 de 5 pruebas .NET, 7 de 7 en la batería de TypeScript y, en el navegador, 3 tramos y 2 bacheos; sin fondo, ningún pedido fuera del anfitrión; con el fondo de OSM, sus pedidos cortados y la atribución a la vista. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/` del repositorio de guías (`README.md`, `src/`, `tests/`, `mapa-capa/`, `navegador/`, `capturas/` y `SALIDA.md`; revisión `372f648`), corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403` (digest `sha256:212fe4cb…e61e`; NetTopologySuite 2.6.0, NUnit 4.3.2), `node@sha256:1314fb30…481a` (Node.js 22.23.5, npm 10.9.9; `leaflet` 1.9.4, `@types/leaflet` 1.9.23, `esbuild` 0.28.2 y `typescript` 7.0.2, las de la costura) y `mcr.microsoft.com/playwright:v1.62.1-noble` (digest `sha256:dcc5531e…580e`; Chromium 151.0.7922.34), con Docker Engine 29.10.1. Desde aquí, «las de EJ-N9.6» nombra estas versiones.

Los tramos salen de la capa publicada de EJ-N9.5 ([T-N9.3.3](#t-n9-3-3)): los tres vigentes, el último sin código. Los dos bacheos son ILUSTRATIVOS: puntos inventados sobre dos de esos tramos, porque en la base del caso el bacheo todavía no tiene geometría.

**Sobre la costura, sin copiarla.** EJ-N9.6 usa dos piezas de EJ-N4.21 por su ruta relativa, `../../../01-Clean/EJ-N4.21-Costura-Mapa/`:

| De la costura | Cómo | Para qué |
| --- | --- | --- |
| `mapa-tramo/src/contrato.ts` | `import` por ruta relativa desde `capa.ts` y `mapa.ts` | El acuse (el aviso que el mapa le devuelve a .NET, con el id y el código del tramo tocado) y las opciones de montaje |
| `mapa-tramo/dist/main.js` | El anfitrión lo sirve tal cual, como `/js/main.js` | La capa de interop (el módulo JavaScript que Blazor llama y que llama a .NET; [U-N4.6](#u-n4-6)<!-- etapa 6 -->): importa `./mapa.js`, que aquí es el bundle de este ejemplo, y llama a .NET |

Por eso el `dist/mapa.js` de EJ-N9.6 exporta las mismas cuatro operaciones que el de la costura (`montar`, `render`, `activar` y `destruir`). Lo que cambia es lo que recibe `render`: en lugar de la lista de tramos con puntos, la capa GeoJSON y el fondo. La corrida verificó que no se reconstruyó la costura: su `main.js` es el de su propia corrida (`sha256sum` en `SALIDA.md`, apartado 2).

**Cómo se corre.** Desde la carpeta del ejemplo, en este orden, porque el fixture (el archivo de datos fijos que leen las pruebas y el anfitrión) lo escribe .NET:

```bash
dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/capa.geojson
dotnet test EJ-N9.6-Mapa-Tramos.slnx
cd mapa-capa && npm ci && npm run build && npm test && cd ..
cd mapa-capa && npm run anfitrion          # http://localhost:8080/ y http://localhost:8080/?fondo=osm
NODE_PATH=/tmp/pw/node_modules node navegador/captura.cjs   # con el anfitrión levantado
```

La última orden necesita `playwright-core` en `/tmp/pw` (`npm install --prefix /tmp/pw --no-save playwright-core@1.62.1`) y, además, un Chromium: `playwright-core` no lo instala («This package contains the no-browser flavor of Playwright», su README). La imagen de Playwright lo trae; por eso conviene correr la captura en contenedor.

Con contenedores, como se capturó, desde la raíz del repositorio de guías se abre uno por parte y las órdenes de arriba se escriben adentro. El tercero corre **sin red** (`--network none`): ningún pedido puede salir de la computadora.

```bash
# 1. .NET: el fixture, las pruebas y la falla F1
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# 2. Node: el bundle, la batería, la falla F1 del lado del navegador y playwright-core en /tmp/pw
docker run --rm -it -v "$PWD":/repo -v /tmp/pw:/pw -w /repo/Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/mapa-capa \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  node@sha256:1314fb30ec37592d5845e5a160d522c0e680972aa534549940b8d73bde88481a sh
#    adentro, además: npm install --prefix /pw --no-save playwright-core@1.62.1

# 3. El navegador, SIN RED: el anfitrión HTML y Chromium en el mismo contenedor
docker run --rm -it --network none -v "$PWD":/repo -v /tmp/pw:/pw:ro -w /repo/Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos \
  --user "$(id -u):$(id -g)" -e HOME=/tmp mcr.microsoft.com/playwright:v1.62.1-noble bash
#    adentro: node mapa-capa/anfitrion/servir.mjs &  y  NODE_PATH=/pw/node_modules node navegador/captura.cjs
```

**`mapa-capa/package.json`** (el archivo entero). Las versiones van exactas, sin `^`, y `engines` con `engine-strict=true` en `.npmrc` hace que `npm ci` se niegue a correr con otro Node:

```json
{
  "name": "tramos-mapa-capa",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=22.23.5 <23"
  },
  "scripts": {
    "build": "tsc --noEmit && esbuild src/mapa.ts --bundle --format=esm --outfile=dist/mapa.js && esbuild node_modules/leaflet/dist/leaflet.css --outfile=dist/leaflet.css",
    "test": "tsc --noEmit -p tsconfig.pruebas.json && esbuild src/pruebas/*.test.ts --bundle --platform=node --format=esm --outdir=build/pruebas && node --test build/pruebas/*.test.js",
    "anfitrion": "node anfitrion/servir.mjs"
  },
  "dependencies": {
    "leaflet": "1.9.4"
  },
  "devDependencies": {
    "@types/leaflet": "1.9.23",
    "@types/node": "22.20.7",
    "esbuild": "0.28.2",
    "typescript": "7.0.2"
  }
}
```

**`mapa-capa/src/mapa.ts`**, la entrada del bundle (el archivo entero). Lo que importa para esta sección: `montar` crea el mapa sin ninguna capa de teselas, y el fondo entra en `render` sólo si la vista lo trae. Las capas por tipo y el control se explican en [T-N9.4.2](#t-n9-4-2):

```typescript
// La entrada del bundle (dist/mapa.js): el mapa de la capa publicada, con Leaflet 1.9.4 empaquetado adentro.
// Exporta las mismas cuatro operaciones que el bundle de la costura (EJ-N4.21), con la misma forma, así que la
// capa de interop de la costura (su dist/main.js, sin cambios) lo usa en su lugar: no sabe nada de .NET.
// Lo nuevo: la capa GeoJSON con un filtro por tipo, el estilo, el control de capas y el fondo con su atribución.
import {
  circleMarker,
  control,
  geoJSON,
  map,
  tileLayer,
  type Control,
  type GeoJSON,
  type Map as MapaLeaflet,
  type TileLayer,
} from "leaflet";
import type { OpcionesDeMontaje } from "../../../../../01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/src/contrato.js";
import { acuseDe, comprobarVista, esDelTipo, estiloDe, type Elemento, type VistaConCapa } from "./capa.js";

interface Instancia {
  opciones: OpcionesDeMontaje;
  mapa: MapaLeaflet;
  fondo: TileLayer | null;
  capas: GeoJSON[];
  control: Control.Layers | null;
  vista: VistaConCapa | null;
}

// Indexadas por contenedor, como en la costura: quien usa el mapa nunca sostiene la instancia.
const instancias = new WeakMap<HTMLElement, Instancia>();

export function montar(contenedor: HTMLElement, opciones: OpcionesDeMontaje = {}): void {
  destruir(contenedor);
  // Sin fondo, el mapa no le pide nada a la red: el fondo llega sólo con la vista (render).
  instancias.set(contenedor, { opciones, mapa: map(contenedor), fondo: null, capas: [], control: null, vista: null });
}

export function render(contenedor: HTMLElement, vista: VistaConCapa): void {
  comprobarVista(vista);
  const i = instancias.get(contenedor);
  if (!i) return;

  // La vista llega entera: se borra lo anterior.
  for (const capa of i.capas) capa.remove();
  i.control?.remove();
  i.fondo?.remove();
  i.fondo = null;

  if (vista.fondo) {
    // La URL y la atribución vienen de afuera. Leaflet muestra la atribución en la esquina inferior derecha.
    i.fondo = tileLayer(vista.fondo.url, { attribution: vista.fondo.atribucion, maxZoom: 19 }).addTo(i.mapa);
  }

  // Una capa por tipo, las dos sobre los mismos datos: ocultar una no vuelve a pedir nada a la API.
  const crear = (tipo: "tramo" | "bacheo") =>
    geoJSON(vista.capa, {
      filter: (f) => esDelTipo(tipo)(f as unknown as Elemento),
      style: (f) => estiloDe(f as unknown as Elemento),
      pointToLayer: (f, latlng) => circleMarker(latlng, { ...estiloDe(f as unknown as Elemento), radius: 7 }),
      onEachFeature: (f, capa) => {
        const e = f as unknown as Elemento;
        if (e.properties.tipo === "tramo") {
          const { id } = e.properties;
          capa.on("click", () => activar(contenedor, id));
        }
      },
    });
  const tramos = crear("tramo").addTo(i.mapa);
  const bacheos = crear("bacheo").addTo(i.mapa);
  i.capas = [tramos, bacheos];
  // El control de capas de serie: una casilla por tipo, siempre a la vista.
  i.control = control.layers(undefined, { Tramos: tramos, Bacheos: bacheos }, { collapsed: false }).addTo(i.mapa);
  i.vista = vista;

  const limites = tramos.getBounds().extend(bacheos.getBounds());
  if (limites.isValid()) i.mapa.fitBounds(limites, { padding: [16, 16] });
}

export function activar(contenedor: HTMLElement, id: string): void {
  const i = instancias.get(contenedor);
  if (!i) return;
  const tramo = i.vista?.capa.features.find((f) => f.properties.tipo === "tramo" && f.properties.id === id);
  const codigo = tramo && tramo.properties.tipo === "tramo" ? tramo.properties.codigo : null;
  i.opciones.alActivar?.(acuseDe(id, codigo));
}

export function destruir(contenedor: HTMLElement): void {
  const i = instancias.get(contenedor);
  if (!i) return;
  i.mapa.remove();
  instancias.delete(contenedor);
}
```

**`mapa-capa/anfitrion/index.html`**, el anfitrión HTML (el archivo entero): el mapa sin .NET, que hace de panel. El fondo entra desde afuera, como lo haría la configuración del panel; con `?fondo=osm` usa el de OSM:

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>EJ-N9.6 · Mapa de tramos</title>
  <link rel="stylesheet" href="/css/leaflet.css">
  <style>
    body { font-family: system-ui, sans-serif; margin: 1rem; }
    #mapa { height: 420px; width: 720px; border: 1px solid #999; }
    pre { font-size: 12px; }
  </style>
</head>
<body>
  <h1>Tramos relevados</h1>
  <p id="fondo"></p>
  <div id="mapa" role="region" aria-label="Mapa de tramos"></div>
  <h2>Lo que recibiría .NET</h2>
  <pre id="acuses"></pre>
  <script type="module">
    // main.js es la capa de interop de la costura (EJ-N4.21): importa ./mapa.js, que acá es el bundle de este ejemplo.
    import { montar, render } from "/js/main.js";

    // El fondo entra desde afuera, como lo haría la configuración del panel. ?fondo=osm usa el de OpenStreetMap.
    const FONDOS = {
      osm: {
        url: "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
        atribucion: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
      },
    };
    const fondo = FONDOS[new URLSearchParams(location.search).get("fondo")] ?? null;
    document.getElementById("fondo").textContent = fondo ? `Fondo: ${fondo.url}` : "Sin fondo";

    // Un doble de la referencia .NET: anota la llamada en la página.
    const referencia = {
      invokeMethodAsync: async (metodo, ...args) => {
        document.getElementById("acuses").textContent += `${metodo} ${JSON.stringify(args)}\n`;
      },
    };

    const contenedor = document.getElementById("mapa");
    montar(contenedor, referencia);
    const capa = await (await fetch("/capa.geojson")).json();
    render(contenedor, { version: 1, capa, fondo });
    window.mapaListo = true;
  </script>
</body>
</html>
```

**`mapa-capa/anfitrion/servir.mjs`**, el servidor de apoyo, sólo con Node, está en la carpeta del ejemplo (no se copia aquí): sirve la capa de interop de la costura por su ruta, el bundle de este ejemplo y el fixture.

`tsconfig.json`, `.npmrc` y `.gitignore` son iguales a los de la costura (`diff` sin diferencias); están en la carpeta. `tsconfig.pruebas.json` cambia: las pruebas las arma esbuild, así que `tsc` sólo comprueba los tipos y no escribe nada. El cambio, contra `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/tsconfig.pruebas.json`:

```diff
--- Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/tsconfig.pruebas.json
+++ Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/mapa-capa/tsconfig.pruebas.json
@@ -1,10 +1,7 @@
 {
   "extends": "./tsconfig.json",
   "compilerOptions": {
-    "types": ["node"],
-    "noEmit": false,
-    "rootDir": "src",
-    "outDir": "build"
+    "types": ["node"]
   },
   "include": ["src"],
   "exclude": []
```

El proyecto .NET y sus pruebas van en [T-N9.4.7](#t-n9-4-7); `capa.ts` y la batería, en [T-N9.4.2](#t-n9-4-2); la corrida del navegador, `navegador/captura.cjs`, en [T-N9.4.6](#t-n9-4-6).

**Lo que mostró el navegador** (`SALIDA.md`, apartado 3; Chromium sin red). En los tramos de salida de este capítulo, una línea `...` marca líneas omitidas, y la salida completa está en `SALIDA.md`; `$` marca la orden y `rc:`, su código de salida (0 es que terminó bien). Paso 1, sin fondo, y paso 2, con el de OSM (F2); las doce líneas iguales de `net::ERR_FAILED` del paso 2 se resumen aquí en una, marcada «(doce veces)»:

```text
== 1 · sin fondo: la capa sola
  tramos dibujados: 3; bacheos: 2
  atribución: {"texto":"Leaflet","visible":true,"donde":"x=676, y=528, 61×17"}
  pedidos al anfitrión: 5 (/, /css/leaflet.css, /js/main.js, /js/mapa.js, /capa.geojson)
  pedidos a otro servidor, cortados antes de salir: 0 {}
  pedidos de /capa.geojson: 1

== 2 · con el fondo de OpenStreetMap: las teselas se cortan, la atribución queda
  consola (error): Failed to load resource: net::ERR_FAILED        (doce veces)
  tramos dibujados: 3; bacheos: 2
  teselas que el mapa armó (img.leaflet-tile): 12
  atribución: {"texto":"Leaflet | © OpenStreetMap contributors","visible":true,"donde":"x=503, y=528, 234×17"}
  pedidos al anfitrión: 5 (/, /css/leaflet.css, /js/main.js, /js/mapa.js, /capa.geojson)
  pedidos a otro servidor, cortados antes de salir: 12 {"tile.openstreetmap.org":12}
  pedidos de /capa.geojson: 1
  el primero: https://tile.openstreetmap.org/12/1383/2468.png
```

Se leen así. Sin fondo, el mapa pidió cinco cosas, todas al anfitrión, y ninguna a otro servidor: el bundle no trae ninguna dirección de teselas. Con el fondo, Leaflet pidió las 12 teselas de la vista a `tile.openstreetmap.org`; la página las cortó antes de salir, y el contenedor no tenía red, así que ninguna llegó. Los tramos y los bacheos se dibujaron igual, y la atribución pasó de «Leaflet» a «Leaflet | © OpenStreetMap contributors». La captura `capturas/2-fondo-cortado.png` lo muestra: las líneas sobre gris, el control con «Tramos» y «Bacheos» arriba a la derecha y la atribución abajo a la derecha. La dirección de la primera tesela, `12/1383/2468`, es el acercamiento 12 y la posición de esa tesela en la grilla.

#### 5. Preguntas guía

- En la captura con el fondo cortado, ¿qué parte del mapa es del sistema y qué parte sería del tercero si hubiera red?
  *Pista:* parte 2, primera pregunta, y la lectura del paso 2 en la parte 4.
- Un compañero propone agregar el fondo de OSM dentro de `montar`, «para que el mapa nunca salga vacío». ¿Qué se pierde?
  *Pista:* el comentario de `montar` en `mapa.ts` y el paso 1 de la parte 4; la compuerta de [T-N9.4.6](#t-n9-4-6).
- ¿Qué condiciones de uso tiene el fondo?
  *Pista:* [T-N9.4.6](#t-n9-4-6), parte 2.
- ¿Qué muestra el mapa si el fondo no carga, y dónde lo pide el Plan?
  *Pista:* parte 2, tercera pregunta.
- ¿Por qué el mapa del caso no mide distancias ni cruza capas?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta, y [U-N9.1](#u-n9-1).
- ¿Cuándo no aplica? Cuando lo que se muestra no tiene ubicación, o cuando el usuario sólo necesita una lista: entonces una tabla alcanza y no hace falta fondo. En el caso no pasa: la cláusula 7 del Anexo B pide el mapa.
  *Pista:* la tabla de «Qué deja», en la apertura del capítulo.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El fondo se carga siempre, escrito en el código del mapa | El fondo llega con la configuración; sin ella, el mapa no pide nada afuera |
| Si el fondo falla, el mapa muestra un error y nada más | Si el fondo falla, los tramos se ven sobre gris y la atribución queda |
| El mapa trae su propia copia de la capa de interop | El mapa se monta sobre la costura y exporta sus cuatro operaciones |
| «Leaflet» sin versión, con un ejemplo copiado de la página de la 2.0 beta | Leaflet 1.9.4 fijado en `package.json`, con la referencia de esa versión |

**Antipatrones.** Usar el mapa para editar geometría. Tomar un camino del fondo como si fuera un tramo de la red. Probar el mapa sólo con red, donde un fondo que no debería pedirse pasa inadvertido. Esconder el error de las teselas en lugar de asegurar que la capa se vea sin ellas.

**Puntos clave.**
- El fondo pone el contexto; el sistema pone los tramos y los bacheos.
- Leaflet dibuja y deja ocultar capas; no analiza ni edita.
- El mapa sirve aunque el fondo no cargue.
- El fondo es configuración, no código.

#### 7. Anexo

El artefacto de esta sección es el mapa del anfitrión. Su vista, lo que el panel le pasa a `render`, se comenta así:

| Campo de la vista | Pregunta que lo completa | En EJ-N9.6 |
| --- | --- | --- |
| `version` | ¿Qué forma de vista entiende este bundle? | `1`; otra versión no se dibuja ([T-N9.4.2](#t-n9-4-2)) |
| `capa` | ¿Qué datos del sistema se muestran, y de qué capa salen? | La capa publicada como GeoJSON ([T-N9.4.7](#t-n9-4-7)) |
| `fondo.url` | ¿De qué servidor salen las teselas, y quién lo decidió? | `null` por defecto; la de OSM, sólo con `?fondo=osm` |
| `fondo.atribucion` | ¿Qué texto exigen los dueños de esas teselas? | El de OSM, con enlace a su página de derechos ([T-N9.4.6](#t-n9-4-6)) |

**Lista de verificación.**
- [ ] Sin fondo configurado, el mapa no hace ningún pedido fuera del anfitrión.
- [ ] Con el fondo cortado, los tramos y los bacheos se ven.
- [ ] La versión de Leaflet está fijada y la referencia que se lee es la de esa versión.
- [ ] El mapa no edita ni mide.

**Fuentes.** Leaflet, *Install*, [leafletjs.com/install.html](https://leafletjs.com/install.html), y *Documentation* de la versión 1.9.4, [leafletjs.com/reference-1.9.4.html](https://leafletjs.com/reference-1.9.4.html) (desde aquí, «la referencia de Leaflet»); Microsoft, *playwright-core*, README, [github.com/microsoft/playwright/blob/main/packages/playwright-core/README.md](https://github.com/microsoft/playwright/blob/main/packages/playwright-core/README.md); consultadas el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/` (`mapa-capa/src/mapa.ts`, `mapa-capa/anfitrion/`, `capturas/`, `SALIDA.md`, apartado 3), corrida del 2026-12-09. Plan de Trabajo de la PPS, §2.4, «Tecnología y arquitectura propuestas»; Anexo G, «Licencias y propiedad intelectual».

<a id="t-n9-4-6"></a>
### T-N9.4.6 Condiciones de uso del fondo

Marca PPS: complementario · Escenarios: E1, E2 · Ejemplos: EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué exige OpenStreetMap para usar su fondo (la atribución a la vista y un uso moderado de sus teselas públicas), qué no permite, y cómo se comprueba con una corrida, y no con la memoria, que el proyecto lo cumple.

**Qué se necesita.** El mapa de [T-N9.4.1](#t-n9-4-1) y su ejemplo, EJ-N9.6, con las imágenes de Node y de Playwright de esa sección.

Que el fondo de OSM sea libre no quiere decir que no tenga condiciones. El Plan de Trabajo las trata como requisitos de la etapa base: «mostrar de forma visible la atribución que exige su licencia [45] y respetar la política de uso de sus teselas públicas, pensada para un uso moderado, que no ofrece garantía de servicio y permite retirar el acceso en cualquier momento [44]» (Anexo G).<!-- etapa 6: FPT:L2182-L2185 --> Esta sección lee esas dos fuentes, la página de derechos de OSM y la política de uso de las teselas de la Fundación OpenStreetMap, y muestra cómo EJ-N9.6 las cumple: la atribución medida en pantalla y una compuerta que cuenta, en un navegador sin red, cada pedido que sale de la página. La misma fila del Anexo G explica por qué el caso no usa Google Maps y qué pasaría si la geometría se copiara de OSM.

#### 2. Definición

**¿Qué tengo que mostrar para usar el fondo de OpenStreetMap?**

**Respuesta: la atribución de OpenStreetMap, visible sobre el mapa, típicamente abajo a la derecha, sin taparla ni esconderla.**

Resuelve la primera condición de la licencia de los datos de OSM. Su página de derechos lo pide así: «Provide credit to OpenStreetMap by displaying our attribution notice», con un ejemplo en el que «the credit appears in the corner of the map». La política de las teselas es más precisa: «Show OpenStreetMap licence attribution clearly on the map (typically bottom-right).» y «Do not hide attribution beneath UI, behind toggles, or off-screen.» En Leaflet, la atribución es una opción de la capa de teselas; la referencia de Leaflet la describe como un texto que «describes the layer data and is often a legal obligation towards copyright holders and tile providers», y el control que la muestra «is put on the map by default». En EJ-N9.6, con el fondo de OSM, el recuadro dice «Leaflet | © OpenStreetMap contributors», con `visible: true`, a 234 por 17 píxeles en la esquina inferior derecha (parte 4). **Qué no es:** la licencia del código de la librería. Leaflet se distribuye con la «BSD 2-Clause License», que se cumple al redistribuir su código y no dice nada del fondo; el fondo se cumple en la pantalla, con la atribución de los datos.

**¿Qué permite y qué no la política de las teselas públicas?**

**Respuesta: permite mostrar las teselas que la persona está mirando, con un uso moderado; no permite descargarlas por adelantado ni usarlas sin conexión, y no garantiza el servicio.**

Resuelve que el proyecto no termine bloqueado, y que no le cargue al servidor de voluntarios un uso para el que no está hecho. La política de la Fundación OpenStreetMap dice: «Offline use is not permitted on tile.openstreetmap.org.»; define la descarga masiva como «any pre-emptive fetching of tiles other than those a user is actively viewing» y prohíbe «Bulk download ("scrape") tiles or offer prefetch features.»; y avisa: «Availability is best-effort: there is no SLA or guarantee.» Pide además no saltear los cachés del navegador («Do not bypass caches.») y que el navegador mande la página de origen («Browsers are expected to send a valid Referer header.»). Por eso el mapa del panel pide sólo las teselas de la vista, que es lo que Leaflet hace por defecto (12, en la vista de EJ-N9.6), y nada más. Si el uso crece o el organismo necesita garantía, el Plan prevé el cambio: «el fondo pasa a un proveedor de teselas de OpenStreetMap con servicio garantizado o a un servidor propio, sin cambiar el resto del sistema» (Anexo G).<!-- etapa 6: FPT:L2185-L2187 --> **Qué no es:** un servicio con contrato. Tampoco sirve para el teléfono sin señal: ese mapa pide teselas propias ([U-N9.5](#u-n9-5)).

**¿De quién serían los caminos si se dibujaran copiándolos de un mapa ajeno?**

**Respuesta: siguen siendo, en parte, del dueño de ese mapa, y sus condiciones viajan con ellos: con OSM obligan a publicar la base derivada con la misma licencia; con Google, según el Plan, directamente no se permite.**

Resuelve una confusión frecuente: que poder ver un camino en el fondo autorice a copiarlo a la base. La página de derechos de OSM dice que sus datos se licencian con la Open Database License (ODbL) y que «If you alter or build upon our data, you may distribute the result only under the same license». El Plan saca la consecuencia: si la geometría «se tomara de los datos de OpenStreetMap y se publicara, su licencia de datos obligaría a ofrecer la base derivada con la misma licencia [45]», y por eso el informe de fuentes de datos registra el origen de la geometría. Sobre Google Maps es tajante: «No se usa Google Maps: sus condiciones prohíben usar sus servicios junto a un mapa que no sea de Google, como el de Leaflet, y crear contenido a partir de su contenido, por ejemplo digitalizando caminos sobre su imagen satelital [46]» (Anexo G).<!-- etapa 6: FPT:L2188-L2194 --> Las condiciones de Google no se abrieron para esta sección: lo que dicen se toma del Plan. **Qué no es:** usar el fondo para mirar. Mostrar las teselas de OSM detrás de los tramos no vuelve ODbL a la base; lo que la ata es copiar sus datos. Qué fuentes se admiten para digitalizar lo dice, según el Plan, la guía del flujo QGIS ↔ sistema de la tarea 7; la edición en QGIS es de [U-N9.3](#u-n9-3).

**¿Cómo se comprueba, sin confiar en lo que cada uno recuerda, que ninguna corrida automática le pide teselas al servidor público?**

**Respuesta: con dos medidas: una prueba que busca la dirección del servidor de teselas en el bundle, y una corrida en un navegador sin red que cuenta cada pedido que sale de la página.**

Resuelve que las pruebas, que corren muchas veces al día, no se conviertan en el uso masivo que la política prohíbe. La compuerta la pide el temario para la costura: la dirección del fondo entra sólo por configuración, y la batería verifica que sin ella el bundle no pide nada;<!-- etapa 6: ART §5.1.5, U-N4.10 --> en EJ-N9.6 la dirección viaja en la vista, porque la capa de interop de la costura sólo pasa el callback (la función que el mapa llama cuando se toca un tramo) al montar y no se cambió. La primera medida (`compuerta.test.ts`, parte 4) busca `tile.openstreetmap.org` y la plantilla `{z}` en el texto de `dist/mapa.js`. No alcanza sola: una dirección armada por partes la pasaría. La segunda es la que cierra: Playwright (una herramienta que maneja un navegador desde un programa) abre la página, corta todo pedido que no vaya al anfitrión y lo anota; el contenedor, además, corre sin red. **Qué no es:** buscar la palabra «openstreetmap». El bundle la trae dos veces, en dos comentarios de Leaflet que la dan como ejemplo de atribución y no piden nada a la red: «Adds an attribution text (e.g. `'&copy; OpenStreetMap contributors'`)» y «String to be shown in the attribution control, e.g. "© OpenStreetMap contributors"» (los dos, en `dist/mapa.js`, el bundle que arma `npm run build`).<!-- etapa 6: dist/mapa.js L3817, L4417 de la corrida del 2026-12-09 --> Una prueba que buscara la palabra fallaría sin que haya ningún pedido.

Términos de apoyo: **política de uso de teselas** (las reglas del servidor público de OSM); **ODbL** (la licencia de los datos de OSM, que pide compartir con la misma licencia lo que se construye con ellos); **descarga masiva** o *prefetch* (pedir teselas que nadie está mirando); **compuerta** (una prueba que frena la entrega si una condición no se cumple); **Playwright**.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El usuario de consulta ve la atribución mientras mira el tramo | C3: entra con el Bloque 1, el mapa |
| E2 | Los bacheos se muestran sobre el mismo fondo, con la misma atribución | — |
| E3 | QGIS no usa el fondo en estos ejemplos; si el técnico agrega uno, valen las mismas condiciones ([U-N9.3](#u-n9-3)) | La guía del flujo QGIS ↔ sistema (tarea 7 del Plan) dice qué fuentes se pueden digitalizar |
| E4 | La demostración desde cero no depende del fondo: sin red, el mapa se levanta igual | Las pruebas automáticas corren sin fondo |
| E5 | El mapa del teléfono sin señal no puede usar las teselas públicas: «Offline use is not permitted» | C2: teselas propias ([U-N9.5](#u-n9-5)) |
| E6 | No aplica: el agrupamiento de la revisión no usa el fondo | — |
| E7 | La atribución y la compuerta son criterios de aceptación del mapa, no tareas aparte | Con poco uso, el riesgo es bajo; con más, pasar a otro proveedor es una tarea que se planifica |

En C1 la diferencia está en dónde se escribe el criterio: con el método tradicional, «la atribución se ve» es un criterio de aceptación de la historia del mapa; con SDD, va a la especificación junto con «ninguna corrida automática pide teselas al servidor público», y la corrida sin red es su verificación.

#### 4. Ejemplos concretos

**EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1)).** De este ejemplo, la sección usa la compuerta en sus dos medidas y la atribución medida en pantalla. La descripción, las órdenes para correrlo y las versiones están en [T-N9.4.1](#t-n9-4-1), parte 4.

**`mapa-capa/src/pruebas/compuerta.test.ts`** (el archivo entero), la medida en el texto. Corre con `npm test`, después de `npm run build`:

```typescript
// La compuerta del fondo, en el texto del bundle: dist/mapa.js no trae ninguna URL de teselas.
// No alcanza sola (una URL armada por partes la pasaría): la corrida en el navegador cuenta los pedidos (SALIDA.md).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const bundle = readFileSync(new URL("../../dist/mapa.js", import.meta.url), "utf8");

// Se busca el servidor y no la palabra: Leaflet nombra «OpenStreetMap» dos veces en sus comentarios, como ejemplo
// de atribución, y eso no pide nada a la red.
test("el bundle no nombra el servidor de teselas de OpenStreetMap ni trae una plantilla de teselas", () => {
  assert.equal(bundle.match(/tile\.openstreetmap\.org/gi)?.length ?? 0, 0);
  assert.equal(bundle.match(/\{z\}/g)?.length ?? 0, 0);
});

test("el bundle exporta las cuatro operaciones que usa la capa de interop de la costura", () => {
  const exportado = bundle.match(/export\s*\{([^}]*)\}/)?.[1] ?? "";
  for (const nombre of ["montar", "render", "activar", "destruir"]) {
    assert.match(exportado, new RegExp(`\\b${nombre}\\b`), `falta ${nombre}`);
  }
});
```

**`navegador/captura.cjs`**, la medida en el navegador, está en la carpeta del ejemplo (no se copia aquí). Es un archivo de apoyo: el lector no lo escribe, pero de él salen las cuentas de pedidos de esta sección y de [T-N9.4.1](#t-n9-4-1) y [T-N9.4.2](#t-n9-4-2). Lo que importa es `pagina.route`: todo pedido cuyo servidor no sea `localhost` se corta y se anota antes de salir. Son estas líneas:

```javascript
const propio = (url) => new URL(url).hostname === "localhost";
// …
  // Todo lo que no va al anfitrión se corta antes de salir y se anota.
  await pagina.route((url) => !propio(url.href), (ruta) => {
    pedidos.cortados.push(ruta.request().url());
    return ruta.abort();
  });
```

**Lo que dieron las dos medidas** (`SALIDA.md`, apartados 2 y 3). En el texto, la batería pasó la compuerta:

```text
# Subtest: el bundle no nombra el servidor de teselas de OpenStreetMap ni trae una plantilla de teselas
ok 6 - el bundle no nombra el servidor de teselas de OpenStreetMap ni trae una plantilla de teselas
```

En el navegador, el anfitrión registró sólo sus propios archivos, dos veces (una por cada página abierta), y ningún pedido a otro servidor llegó:

```text
######## lo que registró el anfitrión
anfitrión en http://localhost:8080/
GET / → 200
GET /css/leaflet.css → 200
GET /js/main.js → 200
GET /js/mapa.js → 200
GET /capa.geojson → 200
GET / → 200
GET /css/leaflet.css → 200
GET /js/main.js → 200
GET /js/mapa.js → 200
GET /capa.geojson → 200
```

Las líneas del paso 2 con el conteo («pedidos a otro servidor, cortados antes de salir: 12 {"tile.openstreetmap.org":12}») y la atribución medida están en [T-N9.4.1](#t-n9-4-1), parte 4. Juntas dicen: sin fondo, cero pedidos afuera; con el fondo, sólo las teselas de la vista, cortadas; la atribución, visible en la esquina inferior derecha.

**Lo que no se midió.** El `User-Agent` y el `Referer` que mandaría el navegador del panel al servidor real, y si el caché del navegador guarda las teselas: con la red cortada, ningún pedido llegó al servidor. Quedan SIN VERIFICAR hasta una corrida con red, que no es la de una batería automática.

#### 5. Preguntas guía

- ¿Qué tiene que verse en el mapa para usar el fondo de OSM, y dónde?
  *Pista:* parte 2, primera pregunta: las dos citas de la política.
- Un compañero propone, para que el mapa ande en el camino, bajar de antemano las teselas de la provincia desde el servidor público. ¿Qué dice la política, y qué alternativa tiene?
  *Pista:* parte 2, segunda pregunta, y [U-N9.5](#u-n9-5).
- ¿Por qué no se usa Google Maps ni se digitaliza sobre su imagen?
  *Pista:* parte 2, tercera pregunta, la cita del Anexo G.
- ¿Cuándo hay que pasar a otro proveedor de teselas o a un servidor propio, y qué hay que tocar del sistema?
  *Pista:* parte 2, segunda pregunta, la cita del Plan; el componente aislado de [T-N9.4.3](#t-n9-4-3).
- La prueba de la compuerta busca `tile.openstreetmap.org` en el bundle. ¿Qué la pasaría sin cumplir la condición, y qué medida lo atrapa?
  *Pista:* parte 2, cuarta pregunta, y el comentario de `compuerta.test.ts`.
- ¿Cuándo no aplica? Cuando el fondo es propio o de un proveedor con contrato: entonces rigen sus condiciones y no la política del servidor público, aunque la atribución de los datos de OSM sigue. En la etapa base del caso no pasa.
  *Pista:* parte 2, segunda pregunta, la cita del Anexo G sobre el cambio de proveedor.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La atribución se saca con `attributionControl: false` porque «tapa el mapa» | La atribución queda a la vista, abajo a la derecha |
| Las pruebas automáticas abren el mapa con el fondo público | Las pruebas corren sin fondo, o sin red, y cuentan cero pedidos afuera |
| La compuerta busca la palabra «openstreetmap» | La compuerta busca el servidor en el texto y, sobre todo, cuenta pedidos en el navegador |
| Un botón «descargar el mapa de la zona» contra el servidor público | Las teselas sin conexión son propias ([U-N9.5](#u-n9-5)) |
| «Es libre, así que se puede copiar» | Se distingue mirar el fondo de copiar sus datos |

**Antipatrones.** Esconder la atribución detrás de un botón. Copiar caminos del fondo a la base sin registrar el origen. Probar contra el servidor público en cada corrida. Confiar en que «nadie dejó la URL» sin medirlo.

**Puntos clave.**
- Atribución visible, sin taparla.
- Sólo las teselas que se miran; nada sin conexión ni por adelantado.
- El servidor público no tiene garantía; el cambio de proveedor no toca el resto.
- Mirar el fondo no es copiar sus datos.
- La compuerta se mide en un navegador sin red.

#### 7. Anexo

**Lista de verificación de la atribución y el uso del fondo.** Se aplica a cualquier mapa del proyecto que use el fondo de OSM; cada casilla trae la pregunta que la completa:

- [ ] ¿Se ve la atribución de OSM sobre el mapa, sin taparla, en la esquina o donde la política la ubica? (política: «clearly on the map (typically bottom-right)»)
- [ ] ¿La atribución enlaza a la página de derechos de OSM? (EJ-N9.6: `https://www.openstreetmap.org/copyright`)
- [ ] ¿Un fondo sin atribución se rechaza antes de dibujarse? (EJ-N9.6: `comprobarVista`, [T-N9.4.2](#t-n9-4-2))
- [ ] ¿El mapa pide sólo las teselas de la vista, sin descarga por adelantado ni modo sin conexión contra `tile.openstreetmap.org`?
- [ ] ¿La dirección del fondo viene de la configuración, y el bundle no trae ninguna? (`compuerta.test.ts`)
- [ ] ¿Las corridas automáticas cuentan cero pedidos al servidor público? (`captura.cjs`, en un contenedor sin red)
- [ ] ¿Se registró de dónde sale la geometría de la red, y ninguna se copió del fondo?
- [ ] ¿Está previsto qué fondo se usa si el servidor público retira el acceso?

**Fuentes.** OpenStreetMap Foundation, *Tile Usage Policy*, [operations.osmfoundation.org/policies/tiles/](https://operations.osmfoundation.org/policies/tiles/) (desde aquí, «la política de teselas»); OpenStreetMap, *Copyright and License*, [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright); Leaflet, *LICENSE*, [github.com/Leaflet/Leaflet/blob/main/LICENSE](https://github.com/Leaflet/Leaflet/blob/main/LICENSE); la referencia de Leaflet, *TileLayer* y *Control.Attribution*; consultadas el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/` (`mapa-capa/src/pruebas/compuerta.test.ts`, `navegador/captura.cjs`, `capturas/2-fondo-cortado.png`, `SALIDA.md`, apartados 2 y 3), corrida del 2026-12-09. Plan de Trabajo de la PPS, Anexo G, «Licencias y propiedad intelectual».

<a id="t-n9-4-7"></a>
### T-N9.4.7 De la capa en C# a la librería

Marca PPS: complementario · Escenarios: E1, E2 · Ejemplos: EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué capa le entrega la API al mapa (GeoJSON, con el tipo de cada elemento en sus propiedades y las posiciones en longitud y latitud) y qué hace Leaflet con ella; y a atrapar con pruebas la falla que no hace ruido: las dos coordenadas al revés.

**Qué se necesita.** El SDK de .NET 10.0.403 y NetTopologySuite, la biblioteca de geometrías que entrega EF Core con PostGIS ([T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->); la capa publicada de [T-N9.3.3](#t-n9-3-3); y la costura de [U-N4.10](#u-n4-10)<!-- etapa 6 -->, que es por donde cruza.

El reparto con la guía 1 es estricto. La costura es dueña de **cómo cruza** un dato entre C# y JavaScript: el contrato, la capa de interop, el acuse y la cadena que arma el bundle, con un dato mínimo, un tramo como línea y sin fondo. Este complemento es dueño de **qué capa cruza**: la capa publicada en un formato que la librería del mapa entiende, con el fondo y la atribución ([T-N9.4.6](#t-n9-4-6)). Esta sección muestra los dos extremos de ese viaje: el C# que escribe la capa como GeoJSON y el TypeScript que la lee. En el panel, el que la entrega es el endpoint de sólo lectura de [U-N3.1](#u-n3-1)<!-- etapa 6 -->; en EJ-N9.6, un programa de consola que escribe el mismo texto en un archivo, porque el endpoint con la base es EJ-N9.I, al final del capítulo.

#### 2. Definición

**¿Qué capa entrega la API al mapa, y qué hace la librería con sus tipos y su estilo?**

**Respuesta: una colección de elementos en GeoJSON, cada uno con su geometría y sus propiedades (entre ellas, su tipo); Leaflet la convierte en capas que filtra y pinta según esas propiedades.**

Resuelve que el mapa reciba todo lo que necesita en un solo pedido y que no tenga que conocer la base. **GeoJSON** es un formato de texto, basado en JSON, para datos geográficos, definido por la RFC 7946 (una norma de la IETF, el organismo que publica las normas de internet). Una colección es un objeto con el tipo `"FeatureCollection"` («A GeoJSON object with the type "FeatureCollection" is a FeatureCollection object»), y cada elemento es un `"Feature"` con su geometría (`LineString` para un tramo, `Point` para un bacheo) y sus propiedades («A Feature object has a member with the name "properties"»). En la capa de EJ-N9.6, las propiedades llevan `tipo` (`tramo` o `bacheo`), el `id`, el `codigo` (o `null` si el tramo vino incompleto), la `superficie` y el largo del dibujo (parte 4). Leaflet la recibe con `geoJSON`, que la referencia describe así: «Allows you to parse GeoJSON data and display it on the map»; las opciones de filtro y estilo leen esas propiedades ([T-N9.4.2](#t-n9-4-2), [T-N9.4.4](#t-n9-4-4)). Que GeoJSON es el formato esperable para datos geográficos en una API lo recogen también las guías de la industria: «datos geográficos en GeoJSON» (Lab-Documentos, un repositorio público: su guía de estilo de API REST, sección de GOV.UK).<!-- etapa 6: LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/90-Guias-de-la-Industria/Zalando-y-otras.md:L125 --> **Qué no es:** la interoperabilidad con JavaScript, que es de [U-N4.6](#u-n4-6)<!-- etapa 6 --> y de la costura. Tampoco es la tabla `Tramos`: la capa es la publicada, sin bajas ([T-N9.3.3](#t-n9-3-3)).

**¿En qué orden van los dos números de cada posición?**

**Respuesta: primero la longitud y después la latitud, siempre; NetTopologySuite ya los guarda así (X es la longitud), pero Leaflet, en sus propios objetos, usa el orden inverso.**

Resuelve la falla más silenciosa del mapa. La RFC 7946 lo fija: «The first two elements are longitude and latitude, or easting and northing, precisely in that order and using decimal numbers» (§3.1.1). En NetTopologySuite, una coordenada tiene `X` e `Y`, y en 4326 `X` es la longitud; por eso `CapaGeoJson.cs` escribe `c.X` y después `c.Y` (parte 4). Leaflet, al leer GeoJSON, convierte cada posición a su objeto `LatLng` («Represents a geographical point with a certain latitude and longitude»), que va al revés, y lo hace con una función propia, `coordsToLatLng`. Si C# escribe los números invertidos, el GeoJSON sigue siendo válido, el mapa no da ningún error y el tramo aparece en otro lugar del mundo: en EJ-N9.6, la falla F1 lo provoca y lo atrapan dos cosas que miran el dato, la prueba del orden en C# y el límite de la provincia en la batería (parte 4). **Qué no es:** el orden de la costura. El contrato de [T-N4.10.2](#t-n4-10-2)<!-- etapa 6 --> lleva cada punto con nombre, `latitud` y `longitud`, y ahí el orden no importa; en GeoJSON las posiciones no tienen nombre y el orden es todo.

**Si la base mide en metros, ¿en qué SRC viaja la capa?**

**Respuesta: en WGS 84 (EPSG:4326), longitud y latitud en grados; GeoJSON fija ese sistema y ya no prevé declarar otro: otro sólo vale por acuerdo previo entre las partes, que el caso no usa, así que una geometría en otro sistema no se entrega.**

Resuelve que el mapa nunca reciba metros creyendo que son grados. La RFC 7946 dice: «The coordinate reference system for all GeoJSON coordinates is a geographic coordinate reference system, using the World Geodetic System 1984 (WGS 84) [WGS84] datum, with longitude and latitude units of decimal degrees» (§4). Lo que la RFC quitó fue declarar otro sistema: «the use of alternative coordinate reference systems was specified in [GJ2008], but it has been removed from this version of the specification» (§4), y con eso el miembro `crs` de la versión de 2008: «the "crs" member of [GJ2008] is no longer used» (Apéndice B.1). No lo prohíbe del todo: «where all involved parties have a prior arrangement, alternative coordinate reference systems can be used without risk of data being misinterpreted» (§4). El caso no tiene ese acuerdo, porque el fondo y la librería esperan grados. Por eso `CapaGeoJson.cs` exige SRID 4326 (el número del SRC en la base) y rechaza el resto, con un mensaje que dice qué pasó: «La geometría de RN99990020 viene con SRID 5348; la capa del mapa va en 4326. Se mide en otro SRC, se entrega en 4326.» (parte 4). **Qué no es:** el sistema en que se mide. El largo de un tramo se calcula en un sistema en metros, el 5348 del ejemplo heredado de la guía 1, que es ILUSTRATIVO ([T-N9.2.3](#t-n9-2-3)); se mide en uno y se entrega en otro.

Términos de apoyo: **GeoJSON**; **elemento** (*Feature*) y **colección** (*FeatureCollection*); **propiedades** del elemento; **tipo de medio** (lo que el servidor declara en `content-type`; para GeoJSON, «The media type for GeoJSON text is "application/geo+json"», RFC 7946 §12); **SRID** (el número que identifica el SRC en la base).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | La capa lleva el tramo dado de alta con su código y su superficie; quien consulta no recibe la tabla | C5: el tramo incompleto viaja con `codigo: null` e `incompleto: true`, y se dibuja |
| E2 | El bacheo viaja como un `Point` con `tipo: bacheo` y el código de su tramo | Los puntos de EJ-N9.6 son ILUSTRATIVOS: en la base el bacheo no tiene geometría |
| E3 | La capa que lee el mapa es la misma vista que abre QGIS con la cuenta de consulta | Lo que el técnico corrige en QGIS aparece en la capa siguiente; con cero procesos de copia en el medio |
| E4 | No aplica: la capa no agrega nada que levantar | — |
| E5, E6 | No aplica en el panel; el teléfono recibe su capa por otra vía ([U-N9.5](#u-n9-5)) | C2 |
| E7 | El formato de la capa es un contrato entre la API y el mapa: se escribe y se prueba de los dos lados | — |

En C1 la diferencia está en dónde se escribe el criterio; la capa es la misma. Con el método tradicional, «cada posición en longitud y latitud, dentro de la provincia» es un criterio de aceptación; con SDD, va a la especificación del endpoint, y las dos pruebas de la parte 4 son su verificación.

#### 4. Ejemplos concretos

**EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1)).** De este ejemplo, la sección usa el lado .NET (el proyecto `src/EJ-N9.6.Capa/` y sus pruebas), el fixture que escribe y la falla F1. Las versiones son las de EJ-N9.6.

**`src/EJ-N9.6.Capa/EJ-N9.6.Capa.csproj`** (el archivo entero). La versión de NetTopologySuite, 2.6.0, sale del `Directory.Packages.props` de la raíz del repositorio:

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Capa</RootNamespace>
    <AssemblyName>Tramos.Capa</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>

  <ItemGroup>
    <!-- La geometría, como la entrega EF Core con Npgsql (guía 1, T-N2.2.3): LineString y Point de NetTopologySuite. -->
    <PackageReference Include="NetTopologySuite" />
  </ItemGroup>

</Project>
```

**`src/EJ-N9.6.Capa/CapaGeoJson.cs`** (el archivo entero), lo que la API le entrega al mapa. `Utf8JsonWriter` es el escritor de JSON de .NET: escribe el texto pieza por pieza, en el orden en que se le pide, y así el orden de cada posición queda escrito a la vista:

```csharp
using System.Text;
using System.Text.Json;
using NetTopologySuite.Geometries;

namespace Tramos.Capa;

/// <summary>Una fila de la capa publicada (la vista capa_tramos de EJ-N9.5), con su línea.</summary>
public sealed record TramoPublicado(
    Guid Id, string? Codigo, string? Superficie, bool Incompleto, double LargoDelDibujoM, LineString Linea);

/// <summary>Un bacheo con su ubicación. ILUSTRATIVO: en la base del caso el bacheo todavía no tiene geometría.</summary>
public sealed record BacheoEnMapa(Guid Id, string? Tramo, Point Punto);

/// <summary>
/// Lo que la API le entrega al mapa: la capa como GeoJSON (RFC 7946), con el tipo de cada elemento en sus propiedades.
/// El hermano de este archivo, del lado del navegador, es mapa-capa/src/capa.ts.
/// </summary>
public static class CapaGeoJson
{
    /// <summary>El tipo de medio que la API declara al entregar la capa.</summary>
    public const string TipoDeMedio = "application/geo+json";

    /// <summary>GeoJSON no lleva SRC: sus posiciones son longitud y latitud en WGS 84, el SRID 4326.</summary>
    public const int Srid = 4326;

    public static string Serializar(IEnumerable<TramoPublicado> tramos, IEnumerable<BacheoEnMapa> bacheos)
    {
        using var memoria = new MemoryStream();
        using (var w = new Utf8JsonWriter(memoria, new JsonWriterOptions { Indented = true }))
        {
            w.WriteStartObject();
            w.WriteString("type", "FeatureCollection");
            w.WriteStartArray("features");
            foreach (var t in tramos)
            {
                ExigirSrid(t.Linea, t.Codigo ?? t.Id.ToString());
                w.WriteStartObject();
                w.WriteString("type", "Feature");
                w.WriteStartObject("geometry");
                w.WriteString("type", "LineString");
                w.WriteStartArray("coordinates");
                foreach (var c in t.Linea.Coordinates) Posicion(w, c);
                w.WriteEndArray();
                w.WriteEndObject();
                w.WriteStartObject("properties");
                w.WriteString("tipo", "tramo");
                w.WriteString("id", t.Id);
                w.WriteString("codigo", t.Codigo);
                w.WriteString("superficie", t.Superficie);
                w.WriteBoolean("incompleto", t.Incompleto);
                w.WriteNumber("largoDelDibujoM", t.LargoDelDibujoM);
                w.WriteEndObject();
                w.WriteEndObject();
            }
            foreach (var b in bacheos)
            {
                ExigirSrid(b.Punto, b.Id.ToString());
                w.WriteStartObject();
                w.WriteString("type", "Feature");
                w.WriteStartObject("geometry");
                w.WriteString("type", "Point");
                w.WritePropertyName("coordinates");
                Posicion(w, b.Punto.Coordinate);
                w.WriteEndObject();
                w.WriteStartObject("properties");
                w.WriteString("tipo", "bacheo");
                w.WriteString("id", b.Id);
                w.WriteString("tramo", b.Tramo);
                w.WriteEndObject();
                w.WriteEndObject();
            }
            w.WriteEndArray();
            w.WriteEndObject();
        }
        return Encoding.UTF8.GetString(memoria.ToArray()) + "\n";
    }

    // En NetTopologySuite, X es la longitud e Y la latitud. GeoJSON pide [longitud, latitud], en ese orden.
    private static void Posicion(Utf8JsonWriter w, Coordinate c)
    {
        w.WriteStartArray();
        w.WriteNumberValue(c.X);
        w.WriteNumberValue(c.Y);
        w.WriteEndArray();
    }

    private static void ExigirSrid(Geometry g, string quien)
    {
        if (g.SRID != Srid)
            throw new ArgumentException(
                $"La geometría de {quien} viene con SRID {g.SRID}; la capa del mapa va en {Srid}. Se mide en otro SRC, se entrega en 4326.");
    }
}
```

**`src/EJ-N9.6.Capa/CapaDeEjemplo.cs`** (el archivo entero), los datos. Los tramos son los de la capa publicada que mostró EJ-N9.5 en su paso 4 (tres vigentes; la baja no está), con los largos que midió; los bacheos, inventados:

```csharp
using NetTopologySuite.Geometries;

namespace Tramos.Capa;

/// <summary>
/// La capa publicada de EJ-N9.5, tal como la mostró su paso 4 (tres tramos vigentes; la baja no está), con las
/// líneas que le dibujó el técnico. Los dos bacheos son ILUSTRATIVOS: puntos inventados sobre dos de esos tramos.
/// </summary>
public static class CapaDeEjemplo
{
    private static readonly GeometryFactory Fabrica = new(new PrecisionModel(), CapaGeoJson.Srid);

    private static LineString Linea(params double[] lonLat) =>
        Fabrica.CreateLineString(lonLat.Chunk(2).Select(p => new Coordinate(p[0], p[1])).ToArray());

    public static IReadOnlyList<TramoPublicado> Tramos { get; } =
    [
        new(Guid.Parse("3f1c2a10-0000-4000-8000-000000000020"), "RN99990020", "pavimentada", false, 5094.5,
            Linea(-58.4, -34.6, -58.35, -34.62)),
        new(Guid.Parse("3f1c2a10-0000-4000-8000-000000000030"), "RN99990030", "no pavimentada", false, 5691.2,
            Linea(-58.35, -34.62, -58.32, -34.635, -58.3, -34.65)),
        new(Guid.Parse("3f1c2a10-0000-4000-8000-000000000050"), null, "no pavimentada", true, 3533.4,
            Linea(-58.3, -34.65, -58.27, -34.67)),
    ];

    public static IReadOnlyList<BacheoEnMapa> Bacheos { get; } =
    [
        new(Guid.Parse("b0000000-0000-4000-8000-000000000001"), "RN99990020", Fabrica.CreatePoint(new Coordinate(-58.39, -34.604))),
        new(Guid.Parse("b0000000-0000-4000-8000-000000000002"), "RN99990030", Fabrica.CreatePoint(new Coordinate(-58.32, -34.635))),
    ];
}
```

**`src/EJ-N9.6.Capa/Program.cs`** (el archivo entero), el que escribe el fixture:

```csharp
// Escribe la capa de ejemplo como la entregaría la API: con un argumento, en ese archivo; sin argumento, en pantalla.
// Uso: dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/capa.geojson
using Tramos.Capa;

var capa = CapaGeoJson.Serializar(CapaDeEjemplo.Tramos, CapaDeEjemplo.Bacheos);
if (args.Length > 0)
{
    File.WriteAllText(args[0], capa);
    Console.WriteLine($"{CapaGeoJson.TipoDeMedio}: {CapaDeEjemplo.Tramos.Count} tramos y {CapaDeEjemplo.Bacheos.Count} bacheos en {args[0]}");
}
else
{
    Console.Write(capa);
}
```

**`tests/EJ-N9.6.Capa.Tests/CapaGeoJsonTests.cs`** (el archivo entero). La última prueba ata los dos lados: el fixture que lee el navegador tiene que ser, carácter por carácter, lo que sale de C#. El proyecto de pruebas (`EJ-N9.6.Capa.Tests.csproj`) referencia NUnit, su adaptador y `Microsoft.NET.Test.Sdk`, sin versión: la pone `Directory.Packages.props`.

```csharp
using System.Runtime.CompilerServices;
using System.Text.Json.Nodes;
using NetTopologySuite.Geometries;
using NUnit.Framework;

namespace Tramos.Capa.Tests;

public class CapaGeoJsonTests
{
    private static JsonNode Capa() =>
        JsonNode.Parse(CapaGeoJson.Serializar(CapaDeEjemplo.Tramos, CapaDeEjemplo.Bacheos))!;

    [Test]
    public void Cada_posicion_va_como_longitud_y_latitud()
    {
        var primera = Capa()["features"]![0]!["geometry"]!["coordinates"]![0]!.AsArray();
        Assert.That(primera.Select(n => n!.GetValue<double>()), Is.EqualTo(new[] { -58.4, -34.6 }));
    }

    [Test]
    public void Cada_elemento_lleva_su_tipo_y_su_geometria()
    {
        var elementos = Capa()["features"]!.AsArray();
        var tipos = elementos.Select(f => $"{f!["properties"]!["tipo"]}:{f["geometry"]!["type"]}").ToList();
        TestContext.Out.WriteLine(string.Join(", ", tipos));
        Assert.That(tipos, Is.EqualTo(new[]
            { "tramo:LineString", "tramo:LineString", "tramo:LineString", "bacheo:Point", "bacheo:Point" }));
    }

    [Test]
    public void El_tramo_sin_codigo_viaja_con_codigo_null_y_marcado_incompleto()
    {
        var tercero = Capa()["features"]![2]!["properties"]!;
        Assert.That(tercero["codigo"], Is.Null);
        Assert.That(tercero["incompleto"]!.GetValue<bool>(), Is.True);
    }

    [Test]
    public void La_capa_no_declara_SRC_y_una_linea_en_otro_SRID_no_se_entrega()
    {
        Assert.That(Capa().AsObject().ContainsKey("crs"), Is.False);
        var enMetros = new GeometryFactory(new PrecisionModel(), 5348)
            .CreateLineString([new Coordinate(5_600_000, 6_170_000), new Coordinate(5_605_000, 6_168_000)]);
        var tramo = CapaDeEjemplo.Tramos[0] with { Linea = enMetros };
        var error = Assert.Throws<ArgumentException>(() => CapaGeoJson.Serializar([tramo], []));
        TestContext.Out.WriteLine(error!.Message);
    }

    [Test]
    public void El_fixture_del_navegador_es_lo_que_sale_de_CSharp()
    {
        var fixture = File.ReadAllText(Path.Combine(CarpetaDelEjemplo(), "mapa-capa", "fixture", "capa.geojson"));
        Assert.That(fixture, Is.EqualTo(CapaGeoJson.Serializar(CapaDeEjemplo.Tramos, CapaDeEjemplo.Bacheos)),
            "el fixture quedó viejo: dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/capa.geojson");
    }

    // La carpeta del ejemplo, a partir de la ruta de este archivo fuente: tests/EJ-N9.6.Capa.Tests/ → ../../
    private static string CarpetaDelEjemplo([CallerFilePath] string aqui = "") =>
        Path.GetFullPath(Path.Combine(Path.GetDirectoryName(aqui)!, "..", ".."));
}
```

**Paso 1: el fixture y las pruebas** (`SALIDA.md`, apartado 1). Desde la carpeta del ejemplo, en el contenedor del SDK de [T-N9.4.1](#t-n9-4-1):

```bash
dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/capa.geojson
dotnet test EJ-N9.6-Mapa-Tramos.slnx --logger "console;verbosity=detailed"
```

```text
$ dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/capa.geojson
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
application/geo+json: 3 tramos y 2 bacheos en mapa-capa/fixture/capa.geojson
rc: 0
```

El aviso sobre *workloads* (componentes opcionales del SDK) sale del SDK de la imagen y no afecta el resultado. El comienzo del fixture muestra la primera posición en el orden de la norma, `-58.4` (longitud) antes que `-34.6` (latitud):

```text
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "LineString",
        "coordinates": [
          [
            -58.4,
            -34.6
          ],
```

Las cinco pruebas pasaron; dos escribieron lo que vieron:

```text
tramo:LineString, tramo:LineString, tramo:LineString, bacheo:Point, bacheo:Point

La geometría de RN99990020 viene con SRID 5348; la capa del mapa va en 4326. Se mide en otro SRC, se entrega en 4326.
...
Test Run Successful.
Total tests: 5
     Passed: 5
```

**Paso 2: falla provocada F1, X e Y al revés al escribir la posición.** Se cambia el orden de las dos líneas de `Posicion` en `CapaGeoJson.cs` (el `diff` de la corrida lo muestra) y se vuelve a correr `dotnet test EJ-N9.6-Mapa-Tramos.slnx`:

```text
  Failed Cada_posicion_va_como_longitud_y_latitud [22 ms]
  Error Message:
     Assert.That(primera.Select(n => n!.GetValue<double>()), Is.EqualTo(new[] { -58.4, -34.6 }))
  Expected is <System.Double[2]>, actual is <System.Linq.Enumerable+IListSelectIterator`2[System.Text.Json.Nodes.JsonNode,System.Double]>
  Values differ at index [0]
  Expected: -58.399999999999999d
  But was:  -34.600000000000001d
...
  Failed El_fixture_del_navegador_es_lo_que_sale_de_CSharp [1 ms]
  Error Message:
     el fixture quedó viejo: dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/capa.geojson
...
Failed!  - Failed:     2, Passed:     3, Skipped:     0, Total:     5, Duration: 46 ms - Tramos.Capa.Tests.dll (net10.0)
rc: 1
```

Fallan dos de cinco. La primera dice qué número esperaba en la primera posición (la longitud) y cuál encontró (la latitud); los decimales largos son la forma en que .NET escribe un `double` y no cambian el valor. La segunda avisa que el fixture del navegador ya no es lo que sale de C#. Las otras tres pasan: el tipo, el tramo sin código y el SRID no dependen del orden.

**Paso 3: la misma capa invertida, del lado del navegador.** La capa que escribió .NET con la falla se le da a la batería de TypeScript ([T-N9.4.2](#t-n9-4-2)) en lugar del fixture, y `npm test` (`SALIDA.md`, apartado 2) la atrapa con el límite de la provincia, un rectángulo ILUSTRATIVO, el mismo de la regla de EJ-N9.5. La batería lee siempre `fixture/capa.geojson`, así que la capa invertida va en su lugar y después se restituye el original. Con el cambio del paso 2 todavía puesto:

```bash
# lado .NET, desde la carpeta del ejemplo: la capa invertida, aparte
dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/.capa-invertida.geojson
# lado Node, desde mapa-capa/: se guarda el fixture, se pone la capa invertida en su lugar y se corre la batería
cp fixture/capa.geojson /tmp/capa.geojson.orig
cp fixture/.capa-invertida.geojson fixture/capa.geojson
head -c 300 fixture/capa.geojson
npm test
# se vuelve atrás
cp /tmp/capa.geojson.orig fixture/capa.geojson && rm fixture/.capa-invertida.geojson
cmp /tmp/capa.geojson.orig fixture/capa.geojson
```

La primera orden está en `SALIDA.md`, apartado 4: escribe la capa aparte, y el `head` de ese apartado muestra la latitud primero:

```text
$ dotnet run --project src/EJ-N9.6.Capa -- mapa-capa/fixture/.capa-invertida.geojson
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
application/geo+json: 3 tramos y 2 bacheos en mapa-capa/fixture/.capa-invertida.geojson
rc: 0
```

Del lado Node, `SALIDA.md`, apartado 5, registra las órdenes de arriba tal cual, con las copias, `npm test` y la vuelta atrás, en el contenedor de Node sin red. La batería dice:

```text
not ok 2 - cada posición viene como [longitud, latitud] y cae dentro de la provincia
  ---
  error: 'longitud fuera de la provincia: [-34.6, -58.4]'
...
# pass 6
# fail 1
rc: 1
```

Después de cada falla se volvió al archivo original y `diff` y `cmp` no mostraron diferencias. Lo que enseña el paso 3: el mapa con esa capa no hubiera dado ningún error. El dato malo sólo se atrapa mirando el dato.

**Cómo se ve, del lado del navegador.** La capa que lee la batería tiene los mismos tipos que escribe C#; están en `capa.ts` ([T-N9.4.2](#t-n9-4-2)), con la misma forma que `CapaGeoJson.cs`: `PropiedadesDeTramo` con `tipo`, `id`, `codigo`, `superficie`, `incompleto` y `largoDelDibujoM`, y `PropiedadesDeBacheo` con `tipo`, `id` y `tramo`. Ningún compilador compara los dos archivos: los comparan, al correr, la prueba del fixture y la batería, como enseña la costura para su contrato ([T-N4.10.4](#t-n4-10-4)<!-- etapa 6 -->).

#### 5. Preguntas guía

- ¿Qué parte del paso de la capa es de la costura y cuál es del mapa?
  *Pista:* parte 1, el reparto; parte 2, el «qué no es» de la primera pregunta.
- ¿Qué no debe tocar el componente del panel al entregar la capa?
  *Pista:* el DOM que Blazor administra, en [U-N4.6](#u-n4-6)<!-- etapa 6 -->; aquí, la capa se pasa entera a `render` y la librería hace el resto ([T-N9.4.1](#t-n9-4-1), `mapa.ts`).
- Un tramo aparece en el océano y el mapa no muestra ningún error. ¿Qué es lo primero que revisás, y qué prueba lo hubiera atrapado antes?
  *Pista:* parte 2, segunda pregunta, y los pasos 2 y 3 de la parte 4.
- La base guarda una línea en un sistema en metros. ¿Qué hace `CapaGeoJson.cs` con ella, y por qué no agrega un miembro `crs`?
  *Pista:* parte 2, tercera pregunta, y la cuarta prueba de `CapaGeoJsonTests.cs`.
- ¿Qué propiedades necesita cada elemento para que el mapa pueda ocultar un tipo y pintar otro, sin volver a pedir datos?
  *Pista:* el bloque de `properties` en `CapaGeoJson.cs`; [T-N9.4.2](#t-n9-4-2) y [T-N9.4.4](#t-n9-4-4).
- ¿Cuándo no aplica? Cuando el mapa no muestra datos propios, sólo un fondo: entonces no hay capa que entregar. En el caso no pasa.
  *Pista:* parte 2, primera pregunta de [T-N9.4.1](#t-n9-4-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `[latitud, longitud]` porque «así se dice» | `[longitud, latitud]`, como pide la RFC 7946, con una prueba que lo controla |
| Un `crs` en la capa para «avisar» que está en otro sistema (la RFC 7946 ya no usa ese miembro) | La capa siempre en 4326; lo que viene en otro sistema no se entrega, porque el caso no tiene un acuerdo previo para otro |
| La API entrega la tabla con las bajas, y el mapa las filtra | La API entrega la capa publicada, sin bajas |
| El tipo del elemento se adivina por su geometría | El tipo va en las propiedades: `tipo: tramo` o `tipo: bacheo` |
| El fixture del navegador se escribe a mano | El fixture lo escribe C#, y una prueba avisa si quedó viejo |
| `content-type: application/json` | `application/geo+json` |

**Antipatrones.** Rearmar la costura en el ejemplo del mapa. Probar el mapa sólo mirándolo. Mandar en la capa columnas que el mapa no usa, como las de auditoría. Confiar en que el orden de las coordenadas «se ve» en la pantalla.

**Puntos clave.**
- La costura dice cómo cruza; el mapa, qué capa cruza.
- GeoJSON: una colección de elementos con geometría y propiedades.
- Primero la longitud, después la latitud.
- La capa viaja en 4326 y sin `crs`; otro sistema sólo por acuerdo previo, que el caso no usa. Se mide en otro sistema.
- El dato malo se atrapa con pruebas sobre el dato, de los dos lados.

#### 7. Anexo

La capa que la API le entrega al mapa, comentada campo por campo. Es un archivo de texto con la forma de `mapa-capa/fixture/capa.geojson`:

| Campo | Pregunta que lo completa | En EJ-N9.6 |
| --- | --- | --- |
| `type` | ¿Es una colección o un solo elemento? | `FeatureCollection` |
| `features[].geometry.type` | ¿El elemento es una línea o un punto? | `LineString` (tramo), `Point` (bacheo) |
| `features[].geometry.coordinates` | ¿En qué orden y en qué sistema van las posiciones? | `[longitud, latitud]`, en 4326 |
| `properties.tipo` | ¿Qué tipo de elemento es, para el filtro y el control? | `tramo` o `bacheo` |
| `properties.id` | ¿Con qué identificador vuelve el acuse cuando se lo toca? | El `Id` del tramo |
| `properties.codigo` | ¿Qué código ve quien consulta, y qué pasa si falta? | `RN99990020`, o `null` si está incompleto |
| `properties.superficie`, `incompleto` | ¿Qué dato usa el estilo? | [T-N9.4.4](#t-n9-4-4) |
| `properties.largoDelDibujoM` | ¿Qué medida, y en qué unidad, acompaña al tramo? | En metros, medida en la base ([T-N9.2.3](#t-n9-2-3)) |
| `properties.tramo` (bacheo) | ¿Sobre qué tramo está el bacheo? | El código del tramo |

**Lista de verificación.**
- [ ] La capa es la publicada, sin bajas.
- [ ] Cada posición va como `[longitud, latitud]`, con una prueba que lo controla.
- [ ] La capa no lleva `crs`; lo que no está en 4326 no se entrega.
- [ ] El tipo de cada elemento va en sus propiedades.
- [ ] El tipo de medio es `application/geo+json`.
- [ ] El fixture del navegador lo escribe C#, y una prueba avisa si quedó viejo.

**Fuentes.** IETF, RFC 7946, *The GeoJSON Format*, [rfc-editor.org/rfc/rfc7946](https://www.rfc-editor.org/rfc/rfc7946), §3.1.1, §3.2, §3.3, §4, §12 y Apéndice B.1; la referencia de Leaflet, *GeoJSON* y *LatLng*; consultadas el 2026-12-09. Lab-Documentos (repositorio público), `Guides/Arquitectura/Organizacion-Estilo-Rest-API/90-Guias-de-la-Industria/Zalando-y-otras.md`, sección de GOV.UK, revisión `82b2fe1`. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/` (`src/EJ-N9.6.Capa/`, `tests/EJ-N9.6.Capa.Tests/`, `mapa-capa/fixture/capa.geojson`, `SALIDA.md`, apartados 1 y 2), corrida del 2026-12-09.

<a id="t-n9-4-2"></a>
### T-N9.4.2 Capa GeoJSON y control de tipos

Marca PPS: complementario · Escenarios: E1, E2 · Ejemplos: EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A dibujar la capa GeoJSON con Leaflet en una capa por tipo de elemento, con su filtro y su estilo, y a dejar que quien consulta oculte y vuelva a mostrar un tipo con el control de capas de serie, sin pedir otra vez los datos.

**Qué se necesita.** La capa de [T-N9.4.7](#t-n9-4-7) y el mapa de [T-N9.4.1](#t-n9-4-1), con Leaflet 1.9.4.

El Plan de Trabajo pide un «mapa liviano» en el que «el usuario oculta y vuelve a mostrar un tipo de elemento» (Anexo B, cláusula 7), y elige Leaflet porque «trae de serie el control para mostrar u ocultar capas» (§2.4).<!-- etapa 6: FPT:L1513, L352-L353 --> Esta sección arma ese control sobre la capa que llega de la API: dos capas de Leaflet, una para los tramos y otra para los bacheos, armadas sobre los mismos datos con la opción `filter`, cada una con su casilla. EJ-N9.6 lo mide en un navegador: con la casilla «Bacheos» apagada quedan cero bacheos en el mapa y no sale ningún pedido. La misma sección explica por qué una baja no aparece en el mapa: no la esconde el mapa, no le llega.

#### 2. Definición

**¿Cómo oculto los bacheos sin pedir otra vez los datos?**

**Respuesta: armando, sobre la misma capa ya recibida, una capa de Leaflet por tipo con la opción `filter`, y poniéndolas en el control de capas: ocultar un tipo es sacar su capa del mapa.**

Resuelve la cláusula 7 del Anexo B sin cargar a la API ni a la red. La referencia de Leaflet describe `filter` como «A Function that will be used to decide whether to include a feature or not», y el control de capas como el que «gives users the ability to switch between different base layers and switch overlays on/off». En `mapa.ts` ([T-N9.4.1](#t-n9-4-1)), la función `crear` arma una capa por tipo con `filter: esDelTipo(tipo)` sobre `vista.capa`, y `control.layers` recibe las dos como capas superpuestas, «Tramos» y «Bacheos». En EJ-N9.6, al apagar «Bacheos» quedaron 3 tramos y 0 bacheos, y al prenderla, 3 y 2, con 0 pedidos al anfitrión durante el cambio (parte 4). **Qué no es:** un pedido nuevo a la API con el tipo como filtro (`/capa?tipo=tramo`). Eso funciona, pero vuelve a buscar en la base lo que el navegador ya tiene, y el mapa queda sin datos si la red falla en ese momento.

**¿Por qué dos capas, y no una sola a la que se le cambia el filtro?**

**Respuesta: porque en Leaflet 1.9.4 el filtro se aplica al agregar los datos; cambiarlo después no saca lo que ya está dibujado.**

Resuelve un error que se comete leyendo la documentación a medias. La referencia de Leaflet 1.9.4 lo advierte en la misma opción: «Note: dynamically changing the filter option will have effect only on newly added data. It will not re-evaluate already included features.» Con dos capas, cada una con su filtro fijo, el control de serie alcanza: no hay que escribir el botón ni volver a cargar nada. **Qué no es:** una página escrita para otra versión. La referencia general de Leaflet (`reference.html`) y su tutorial de GeoJSON, abiertos el 2026-12-09, documentan la 2.0, que todavía es beta: el tutorial se encabeza «For Leaflet 2.0 beta» y crea la capa con `new GeoJSON(geojsonFeature)`, no con `geoJSON(...)` como la 1.9.4. El código de este capítulo está escrito contra la 1.9.4, con la referencia de esa versión, y su ancla es la corrida.

**¿Por qué una baja no aparece en el mapa?**

**Respuesta: porque el mapa recibe la capa publicada, que no trae las bajas; el mapa no las filtra ni podría.**

Resuelve la cláusula 3 del Anexo B, la baja lógica que «deja de verse en las consultas y en el mapa pero se conserva en la base».<!-- etapa 6: FPT:L1505 --> La capa publicada es una vista de la base que deja afuera los tramos dados de baja ([T-N9.3.3](#t-n9-3-3)): en EJ-N9.5, la capa trajo 3 tramos y la tabla 4, con la baja. Los datos de EJ-N9.6 son esos tres. Así, el mapa y QGIS muestran lo mismo, como pide el Plan: «El visualizador rápido muestra esas mismas capas, de modo que el mapa y QGIS muestran lo mismo» (Anexo C).<!-- etapa 6: FPT:L1679-L1680 --> **Qué no es:** un filtro del mapa que esconde lo que tiene la marca de baja. Si el mapa recibiera la tabla y filtrara, la baja seguiría viajando al navegador, cualquier otro cliente tendría que repetir el filtro y el mapa y QGIS podrían mostrar cosas distintas.

Términos de apoyo: **capa superpuesta** (*overlay*: una capa que se prende y se apaga sobre el fondo); **control de capas** (el recuadro con las casillas); **marcador circular** (`circleMarker`: un punto dibujado como círculo, sin imagen); **batería** (el conjunto de pruebas que corre con `npm test`, sin navegador).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta oculta los bacheos para mirar sólo los tramos, y el tramo dado de baja no aparece | C5: el tramo incompleto aparece en la capa de tramos, punteado |
| E2 | El bacheo es el segundo tipo, con su casilla | C3: el control de tipos entra con el Bloque 2; el Bloque 1 tiene el mapa |
| E3 | Lo que el técnico edita en QGIS aparece en la capa siguiente que se pide; el control no cambia | — |
| E4 | No aplica: no hay nada que levantar | — |
| E5, E6 | No aplica: [U-N9.5](#u-n9-5) | C2 |
| E7 | La cláusula 7 se traduce en dos tareas: la capa por tipo y el control; la cláusula 3, en usar la capa publicada | — |

En C1 la diferencia está en el criterio. Con el método tradicional: «dado el mapa con tramos y bacheos, cuando apago "Bacheos", entonces no veo bacheos y el mapa no vuelve a pedir datos» (ILUSTRATIVO). Con SDD, la misma condición va a la especificación del componente, y la corrida del navegador es su prueba.

#### 4. Ejemplos concretos

**EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1)).** De este ejemplo, la sección usa la capa del lado de TypeScript (`capa.ts`), las capas por tipo y el control de `mapa.ts` ([T-N9.4.1](#t-n9-4-1)), la batería y el paso 3 del navegador. Las versiones son las de EJ-N9.6.

**`mapa-capa/src/capa.ts`** (el archivo entero): los tipos de la capa, la vista, el filtro por tipo, el estilo y el acuse. Es el hermano de `CapaGeoJson.cs` ([T-N9.4.7](#t-n9-4-7)). `comprobarVista` rechaza la vista que el mapa no sabe dibujar o que no se puede mostrar: otra versión, o un fondo sin atribución ([T-N9.4.6](#t-n9-4-6)):

```typescript
// Qué capa cruza hacia el mapa: la capa GeoJSON, el fondo y su atribución. Es lo que suma este ejemplo.
// Cómo cruza (la capa de interop main.js, el acuse, el callback y la cadena de construcción) es de la costura,
// EJ-N4.21, y no se rehace: el acuse se toma de su contrato, por ruta relativa y sin copiarlo.
// Su hermano del lado .NET es CapaGeoJson.cs (src/EJ-N9.6.Capa): los dos se comparan, al correr, con fixture/capa.geojson.
import {
  VERSION_DEL_CONTRATO,
  type AcuseDeActivacion,
} from "../../../../../01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo/src/contrato.js";

export { VERSION_DEL_CONTRATO, type AcuseDeActivacion };

/** La versión de la vista con capa. Es otra que la del contrato de la costura: la vista cambió de forma. */
export const VERSION_DE_LA_CAPA = 1;

/** Los dos tipos de elemento que el control deja mostrar u ocultar. */
export type Tipo = "tramo" | "bacheo";

export interface PropiedadesDeTramo {
  tipo: "tramo";
  id: string;
  codigo: string | null; // null si el tramo vino incompleto
  superficie: string | null; // «pavimentada» o «no pavimentada», como la da la capa publicada
  incompleto: boolean;
  largoDelDibujoM: number;
}

export interface PropiedadesDeBacheo {
  tipo: "bacheo";
  id: string;
  tramo: string | null; // el código del tramo donde está
}

/** Un elemento de la capa, como lo define GeoJSON: posiciones en [longitud, latitud]. */
export type Elemento =
  | { type: "Feature"; geometry: { type: "LineString"; coordinates: [number, number][] }; properties: PropiedadesDeTramo }
  | { type: "Feature"; geometry: { type: "Point"; coordinates: [number, number] }; properties: PropiedadesDeBacheo };

export interface CapaDeTramos {
  type: "FeatureCollection";
  features: Elemento[];
}

/** El fondo de calles: la URL de las teselas y la atribución que hay que mostrar. No hay ninguna escrita en el bundle. */
export interface Fondo {
  url: string;
  atribucion: string;
}

/** Lo que manda el anfitrión para dibujar: la capa entera y, si hay, el fondo. */
export interface VistaConCapa {
  version: number;
  capa: CapaDeTramos;
  fondo: Fondo | null;
}

/** Rechaza la vista que el mapa no sabe dibujar o que no se puede mostrar. */
export function comprobarVista(vista: VistaConCapa): void {
  if (vista.version !== VERSION_DE_LA_CAPA) {
    throw new Error(
      `Mapa con capa: la vista trae la versión ${vista.version} y este bundle entiende la ${VERSION_DE_LA_CAPA}.`,
    );
  }
  if (vista.fondo && vista.fondo.atribucion.trim() === "") {
    throw new Error("Mapa con capa: un fondo sin atribución no se dibuja (las condiciones de uso piden mostrarla).");
  }
}

/** El filtro de Leaflet: deja pasar sólo los elementos de un tipo. */
export function esDelTipo(tipo: Tipo): (elemento: Elemento) => boolean {
  return (elemento) => elemento.properties.tipo === tipo;
}

export interface Estilo {
  color: string;
  weight: number;
  dashArray?: string;
  className: string;
}

/** El estilo de Leaflet: el tramo se pinta por su superficie, y punteado si está incompleto; el bacheo, en rojo. */
export function estiloDe(elemento: Elemento): Estilo {
  const p = elemento.properties;
  if (p.tipo === "bacheo") return { color: "#c62828", weight: 2, className: "capa-bacheo" };
  const color = p.superficie === "pavimentada" ? "#37474f" : "#8d6e63";
  return p.incompleto
    ? { color, weight: 5, dashArray: "6 6", className: "capa-tramo" }
    : { color, weight: 5, className: "capa-tramo" };
}

/** El acuse que vuelve a .NET al tocar un tramo: el mismo de la costura, con su versión. */
export function acuseDe(id: string, codigo: string | null): AcuseDeActivacion {
  return { tipo: "tramo-activado", version: VERSION_DEL_CONTRATO, id, codigo, momento: new Date().toISOString() };
}
```

Dos decisiones del ejemplo se ven aquí. La vista lleva su propia versión, `VERSION_DE_LA_CAPA`, porque cambió de forma respecto de la vista de la costura (una lista de tramos con puntos); el acuse, en cambio, es el mismo de la costura, con la versión de su contrato. Y el bacheo se dibuja con `circleMarker` en `mapa.ts`: un trazo con la clase `capa-bacheo`, sin imagen de marcador que cargar.

**`mapa-capa/src/pruebas/capa.test.ts`** (el archivo entero), la batería, sin navegador. Lee el fixture que escribió C#:

```typescript
// La batería de la capa, sin navegador: lee el fixture que escribe el lado .NET (CapaGeoJson.cs) y prueba lo que
// el mapa hace con él sin dibujar: el filtro por tipo, el estilo, la vista que rechaza y el acuse.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import {
  VERSION_DE_LA_CAPA,
  acuseDe,
  comprobarVista,
  esDelTipo,
  estiloDe,
  type CapaDeTramos,
  type VistaConCapa,
} from "../capa.js";

const capa = JSON.parse(
  readFileSync(new URL("../../fixture/capa.geojson", import.meta.url), "utf8"),
) as CapaDeTramos;

// El límite ILUSTRATIVO de la provincia, el mismo rectángulo de la regla de EJ-N9.5.
const LONGITUD = [-58.6, -58.2] as const;
const LATITUD = [-34.8, -34.4] as const;

const posiciones = (c: CapaDeTramos) =>
  c.features.flatMap((f) => (f.geometry.type === "Point" ? [f.geometry.coordinates] : f.geometry.coordinates));

test("el filtro por tipo separa los 3 tramos de los 2 bacheos, sobre los mismos datos", () => {
  assert.equal(capa.features.filter(esDelTipo("tramo")).length, 3);
  assert.equal(capa.features.filter(esDelTipo("bacheo")).length, 2);
});

test("cada posición viene como [longitud, latitud] y cae dentro de la provincia", () => {
  for (const [lon, lat] of posiciones(capa)) {
    assert.ok(lon >= LONGITUD[0] && lon <= LONGITUD[1], `longitud fuera de la provincia: [${lon}, ${lat}]`);
    assert.ok(lat >= LATITUD[0] && lat <= LATITUD[1], `latitud fuera de la provincia: [${lon}, ${lat}]`);
  }
});

test("el estilo pinta por superficie, puntea el incompleto y distingue el bacheo", () => {
  const estilos = capa.features.map((f) => ({ id: f.properties.id, ...estiloDe(f) }));
  console.log(JSON.stringify(estilos, null, 1));
  const incompleto = capa.features.find((f) => f.properties.tipo === "tramo" && f.properties.incompleto);
  assert.ok(incompleto);
  assert.equal(estiloDe(incompleto).dashArray, "6 6");
  assert.ok(capa.features.filter(esDelTipo("bacheo")).every((f) => estiloDe(f).className === "capa-bacheo"));
});

test("la vista con otra versión, o con un fondo sin atribución, no se dibuja", () => {
  const vista: VistaConCapa = { version: VERSION_DE_LA_CAPA, capa, fondo: null };
  comprobarVista(vista);
  assert.throws(() => comprobarVista({ ...vista, version: 2 }), /versión 2/);
  assert.throws(
    () => comprobarVista({ ...vista, fondo: { url: "https://teselas.example/{z}/{x}/{y}.png", atribucion: " " } }),
    /sin atribución/,
  );
});

test("el acuse es el de la costura: tramo-activado, con la versión de su contrato", () => {
  const acuse = acuseDe("3f1c2a10-0000-4000-8000-000000000050", null);
  assert.equal(acuse.tipo, "tramo-activado");
  assert.equal(acuse.version, 1);
  assert.equal(acuse.codigo, null);
});
```

**Paso 1: el bundle y la batería** (`SALIDA.md`, apartado 2). En el contenedor de Node de [T-N9.4.1](#t-n9-4-1), desde `mapa-capa/`:

```bash
npm ci --no-audit --no-fund
npm run build
npm test
```

```text
  dist/mapa.js  382.9kb
...
ok 1 - el filtro por tipo separa los 3 tramos de los 2 bacheos, sobre los mismos datos
ok 2 - cada posición viene como [longitud, latitud] y cae dentro de la provincia
ok 3 - el estilo pinta por superficie, puntea el incompleto y distingue el bacheo
ok 4 - la vista con otra versión, o con un fondo sin atribución, no se dibuja
ok 5 - el acuse es el de la costura: tramo-activado, con la versión de su contrato
ok 6 - el bundle no nombra el servidor de teselas de OpenStreetMap ni trae una plantilla de teselas
ok 7 - el bundle exporta las cuatro operaciones que usa la capa de interop de la costura
1..7
# tests 7
# pass 7
# fail 0
rc: 0
```

El bundle pesa 382,9 kB porque lleva Leaflet adentro. La prueba 6 es la compuerta de [T-N9.4.6](#t-n9-4-6); la falla de la prueba 2 con la capa invertida, en [T-N9.4.7](#t-n9-4-7).

**Paso 2: el control en el navegador** (`SALIDA.md`, apartado 3, paso 3 de `captura.cjs`). Sobre la página con el fondo cortado, se apaga la casilla «Bacheos», se cuentan los trazos y se vuelve a prender:

```text
== 3 · el control de capas: se oculta «Bacheos» y se vuelve a mostrar
  sin bacheos → tramos: 3; bacheos: 0
  de nuevo   → tramos: 3; bacheos: 2
  pedidos al anfitrión durante el cambio: 0
```

`capturas/3-sin-bacheos.png` muestra el mapa con la casilla apagada: las tres líneas, sin los círculos rojos. Cero pedidos durante el cambio quiere decir que la capa no se volvió a buscar.

**Paso 3: tocar un tramo** (mismo apartado). El acuse sale por la capa de interop de la costura y el anfitrión lo anota; el tramo sin código vuelve con `codigo: null`:

```text
== 4 · tocar un tramo: el acuse sale por la capa de interop de la costura
  TramoActivado [{"tipo":"tramo-activado","version":1,"id":"3f1c2a10-0000-4000-8000-000000000020","codigo":"RN99990020","momento":"2026-12-09T16:34:20.446Z"}]
  TramoActivado [{"tipo":"tramo-activado","version":1,"id":"3f1c2a10-0000-4000-8000-000000000050","codigo":null,"momento":"2026-12-09T16:34:20.464Z"}]
```

En el panel, ese acuse llega a C# por el método `[JSInvokable]` de la costura ([T-N4.10.2](#t-n4-10-2)<!-- etapa 6 -->); aquí lo recibe un doble del anfitrión. El momento va en UTC, la hora del contenedor.

**Lo que no se corrió.** La baja dentro de este ejemplo: sus datos ya son la capa sin la baja, tomada de EJ-N9.5. Dar de baja un tramo en el panel y verlo desaparecer del mapa es EJ-N9.I.

#### 5. Preguntas guía

- ¿Cómo oculto los bacheos sin pedir otra vez los datos, y qué medida de la corrida lo prueba?
  *Pista:* parte 2, primera pregunta, y el paso 2 de la parte 4: «pedidos al anfitrión durante el cambio».
- Un compañero cambia la opción `filter` de la capa al apretar un botón, y los bacheos no desaparecen. ¿Por qué?
  *Pista:* parte 2, segunda pregunta, la nota de la referencia de Leaflet.
- ¿Por qué una baja no aparece en el mapa?
  *Pista:* parte 2, tercera pregunta, y [T-N9.3.3](#t-n9-3-3).
- ¿Para qué versión de Leaflet está escrita la página que leo, y cómo lo compruebo?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta; la primera línea de la referencia de la 1.9.4, en [T-N9.4.1](#t-n9-4-1), parte 2.
- ¿Qué tiene que traer cada elemento de la capa para que el filtro funcione?
  *Pista:* `esDelTipo` en `capa.ts`, y la propiedad `tipo` en [T-N9.4.7](#t-n9-4-7).
- ¿Cuándo no aplica? Cuando hay un solo tipo de elemento, o tantos datos que no conviene mandarlos todos al navegador: entonces el filtro va en la API. En la etapa base del caso no pasa: dos tipos y pocos tramos por zona.
  *Pista:* parte 2, el «qué no es» de la primera pregunta.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un botón propio que vuelve a pedir `/capa?tipo=…` | El control de capas de serie, con una capa por tipo sobre los mismos datos |
| Una sola capa y cambiar `filter` al vuelo | Dos capas con su filtro fijo |
| El mapa recibe la tabla y esconde las bajas | El mapa recibe la capa publicada |
| Los bacheos con un ícono de imagen que se baja de otro servidor | `circleMarker`: un trazo, sin pedidos |
| El control se prueba a mano | La corrida cuenta trazos y pedidos antes y después del cambio |

**Antipatrones.** Copiar el código de la página de la 2.0 beta en un proyecto con la 1.9.4. Mandar al navegador datos que no tiene que ver. Esconder en el cliente lo que la base ya sabe excluir.

**Puntos clave.**
- Una capa por tipo, sobre los mismos datos.
- Ocultar es sacar la capa: no se pide nada.
- El filtro de Leaflet 1.9.4 se aplica al agregar los datos.
- La baja no llega al mapa porque la capa es la publicada.

#### 7. Anexo

La configuración del control, comentada:

| Opción en `mapa.ts` | Pregunta que la completa | En EJ-N9.6 |
| --- | --- | --- |
| `filter` de cada capa | ¿Qué elementos entran en esta capa? | `esDelTipo("tramo")` o `esDelTipo("bacheo")` |
| `style` | ¿Cómo se pinta cada línea? | `estiloDe` ([T-N9.4.4](#t-n9-4-4)) |
| `pointToLayer` | ¿Cómo se dibuja un punto? | `circleMarker`, radio 7 |
| `onEachFeature` | ¿Qué pasa al tocar un elemento? | El tramo manda su acuse; el bacheo, nada |
| capas superpuestas de `control.layers` | ¿Qué nombre ve el usuario en cada casilla? | «Tramos», «Bacheos» |
| `collapsed` | ¿El control se ve siempre o se abre al pasar el puntero? | `false`: siempre a la vista |

**Lista de verificación.**
- [ ] Cada tipo de elemento tiene su capa, con su casilla en el control.
- [ ] Ocultar y mostrar un tipo no hace ningún pedido.
- [ ] El mapa usa la capa publicada; ninguna baja llega al navegador.
- [ ] El código está escrito contra la versión fijada de Leaflet.

**Fuentes.** La referencia de Leaflet, *GeoJSON* (opciones `filter`, `style`, `pointToLayer` y `onEachFeature`) y *Control.Layers* (opción `collapsed`); Leaflet, *Documentation* sin versión, [leafletjs.com/reference.html](https://leafletjs.com/reference.html), y *Using GeoJSON with Leaflet*, [leafletjs.com/examples/geojson/](https://leafletjs.com/examples/geojson/), sólo para mostrar que documentan la 2.0; consultadas el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/` (`mapa-capa/src/capa.ts`, `mapa-capa/src/pruebas/capa.test.ts`, `capturas/3-sin-bacheos.png`, `SALIDA.md`, apartados 2 y 3), corrida del 2026-12-09; `Ejemplos/Complementos/Mapas/EJ-N9.5-Capa-Publicada/SALIDA.md`, paso 4. Plan de Trabajo de la PPS, Anexo B, cláusulas 3 y 7; Anexo C.

<a id="t-n9-4-4"></a>
### T-N9.4.4 Coloreo por un dato

Marca PPS: opcional (Etapa 2) · Escenarios: E1 · Ejemplos: EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer que pintar los tramos según un dato es una función de estilo sobre una propiedad de la capa, y a separar lo que pide la etapa base (ver los tramos y ocultar un tipo) de lo que el Plan deja para la Etapa 2 (colorear por índice de estado, tránsito y prioridad).

**Qué se necesita.** La capa de [T-N9.4.7](#t-n9-4-7) y la función `estiloDe` de [T-N9.4.2](#t-n9-4-2).

El Plan de Trabajo es explícito con la etapa: Leaflet «admite colorear los tramos según un dato, que la Etapa 2 necesita» (§2.4), y lo que pidió el organismo es «en la Etapa 2, el coloreado por índice de estado, tránsito y prioridad» (Anexo A.4, punto 5).<!-- etapa 6: FPT:L353-L354, L1351-L1353 --> En la etapa base no hay que construirlo, y por eso la sección es opcional. Pero el mecanismo ya está en EJ-N9.6: los tramos se pintan según su superficie, el único dato del tramo que la capa trae hoy, y el incompleto va punteado. Esta sección muestra ese mecanismo y qué cambiaría si mañana el dato fuera otro.

#### 2. Definición

**¿Puedo pintar los tramos según su estado en la etapa base?**

**Respuesta: el mecanismo sí, con la opción de estilo de Leaflet; el coloreo por estado, no, porque es de la Etapa 2 y el dato todavía no existe en la capa.**

Resuelve una tentación de alcance: construir antes de tiempo lo que el Plan ubica en otra etapa. La referencia de Leaflet describe la opción `style` como «A Function defining the Path options for styling GeoJSON lines and polygons, called internally when data is added»: una función que recibe cada elemento y devuelve su color, su grosor y su trazo. En EJ-N9.6, `estiloDe` pinta el tramo pavimentado de gris oscuro (`#37474f`), el no pavimentado de marrón (`#8d6e63`) y el incompleto punteado (`dashArray: "6 6"`); la batería lo comprueba (parte 4). El dato del estado, en cambio, no está: en el diccionario del caso (`Caso-De-Estudio.md`, buscado con «estado» e «índice»), el tramo no trae un índice de estado; el único dato llamado estado es el del bacheo, un catálogo de dos valores, `Detectado` y `Arreglado` (el diccionario y el catálogo de estado del bacheo).<!-- etapa 6: Caso-De-Estudio.md L212, L259 --> La columna «Estado del código» de las historias no es un dato: dice qué ejemplo lo construye. **Qué no es:** el control de tipos ([T-N9.4.2](#t-n9-4-2)). El control decide qué capas se ven; el estilo decide cómo se pinta lo que se ve. Uno es de la etapa base (Bloque 2); el otro, de la Etapa 2.

**¿Qué hay que cambiar para colorear por otro dato?**

**Respuesta: dos cosas, en dos lugares: que la capa traiga el dato como propiedad, y que la función de estilo lo lea; ni las páginas ni el control cambian.**

Resuelve que la Etapa 2 no se vuelva una reescritura del mapa. El dato tiene que viajar en las propiedades de cada elemento, como hoy viaja `superficie` (lo escribe `CapaGeoJson.cs`, [T-N9.4.7](#t-n9-4-7)); y `estiloDe` tiene que traducirlo a un color. Si el color tiene que cambiar sin volver a recibir la capa (por ejemplo, al elegir otro dato en una lista), la referencia de Leaflet 1.9.4 ofrece `setStyle`, que «Changes styles of GeoJSON vector layers with the given style function». En EJ-N9.6 no se usa: la vista llega entera en cada `render` y el estilo se aplica al agregarla. **Qué no es:** un cambio de librería. Colorear por un dato está dentro de lo que Leaflet ya hace; cuándo convendría cambiar de librería es otra pregunta ([T-N9.4.5](#t-n9-4-5)).

Términos de apoyo: **estilo** (las opciones de trazo de una línea o un punto: color, grosor, trazo punteado); **Etapa 2** (la etapa del horizonte del Plan posterior a la base, donde entra el coloreo por índice).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta distingue de un vistazo el tramo pavimentado del que no lo es, y el incompleto | C4: la superficie es el único dato del tramo que hoy cambia el dibujo. C5: el incompleto, punteado |
| E2 | El bacheo tiene su propio estilo (rojo, más fino) | Si el bacheo tuviera estado de catálogo, colorearlo por él sería la misma técnica; no se construyó |
| E3, E4 | No aplica: el estilo no cambia la edición en QGIS ni el levantado desde cero | — |
| E5, E6 | No aplica: [U-N9.5](#u-n9-5) | — |
| E7 | Al planificar, el coloreo por índice no es una tarea de la etapa base; se anota para la Etapa 2 con el dato que lo alimenta | C3: fuera de los Bloques 1 y 2 |

#### 4. Ejemplos concretos

**EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1)).** De este ejemplo, la sección usa `estiloDe` (en `capa.ts`, entero en [T-N9.4.2](#t-n9-4-2)) y la prueba del estilo. No hay archivo nuevo que escribir.

La función, tal como está en `capa.ts`:

```typescript
/** El estilo de Leaflet: el tramo se pinta por su superficie, y punteado si está incompleto; el bacheo, en rojo. */
export function estiloDe(elemento: Elemento): Estilo {
  const p = elemento.properties;
  if (p.tipo === "bacheo") return { color: "#c62828", weight: 2, className: "capa-bacheo" };
  const color = p.superficie === "pavimentada" ? "#37474f" : "#8d6e63";
  return p.incompleto
    ? { color, weight: 5, dashArray: "6 6", className: "capa-tramo" }
    : { color, weight: 5, className: "capa-tramo" };
}
```

**Lo que dio la prueba del estilo** (`SALIDA.md`, apartado 2; `npm test` en `mapa-capa/`). La prueba imprime el estilo que recibe cada elemento:

```text
# [
#  {
#   "id": "3f1c2a10-0000-4000-8000-000000000020",
#   "color": "\#37474f",
#   "weight": 5,
#   "className": "capa-tramo"
#  },
#  {
#   "id": "3f1c2a10-0000-4000-8000-000000000030",
#   "color": "\#8d6e63",
#   "weight": 5,
#   "className": "capa-tramo"
#  },
#  {
#   "id": "3f1c2a10-0000-4000-8000-000000000050",
#   "color": "\#8d6e63",
#   "weight": 5,
#   "dashArray": "6 6",
#   "className": "capa-tramo"
#  },
#  {
#   "id": "b0000000-0000-4000-8000-000000000001",
#   "color": "\#c62828",
#   "weight": 2,
#   "className": "capa-bacheo"
#  },
#  {
#   "id": "b0000000-0000-4000-8000-000000000002",
#   "color": "\#c62828",
#   "weight": 2,
#   "className": "capa-bacheo"
#  }
# ]
ok 3 - el estilo pinta por superficie, puntea el incompleto y distingue el bacheo
```

Se lee así: el primer tramo es pavimentado (gris oscuro), el segundo no (marrón), el tercero no tiene código y va punteado, y los dos bacheos van en rojo, con trazo de 2. La barra antes de `#` la agrega el informe de pruebas de Node al escribir el comentario, y no es parte del color. `capturas/2-fondo-cortado.png` lo muestra: la primera línea oscura, las otras marrones, la última punteada.

**Lo que no se construyó.** El coloreo por índice de estado, tránsito y prioridad: el dato no existe en la capa del caso. Cómo se vería es ILUSTRATIVO: una propiedad `indiceDeEstado` en `CapaGeoJson.cs`, una rama en `estiloDe` que la traduce a una escala de colores, y la misma prueba con el nuevo dato.

#### 5. Preguntas guía

- ¿Qué datos pide el organismo para colorear, y en qué etapa?
  *Pista:* parte 1, las dos citas del Plan.
- ¿Qué ofrece la referencia de Leaflet para colorear según un dato, al agregar la capa y después?
  *Pista:* parte 2, `style` en la primera pregunta y `setStyle` en el segundo.
- Mañana la capa trae el índice de estado. ¿Qué dos archivos cambiás, y cuál no tocás?
  *Pista:* parte 2, segunda pregunta; `CapaGeoJson.cs` en [T-N9.4.7](#t-n9-4-7).
- ¿Por qué el tramo incompleto va punteado y no oculto?
  *Pista:* la fila E1 de la parte 3, y la capa publicada que lo trae, en [T-N9.3.3](#t-n9-3-3).
- ¿Cuándo no aplica? En la etapa base del caso, salvo como mecanismo: el coloreo por índice es de la Etapa 2, y sin el dato no hay qué colorear.
  *Pista:* parte 2, primera pregunta.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El color se elige en la página que usa el mapa | El color lo decide una función de estilo, junto a la capa |
| Un índice de estado inventado para «mostrar el coloreo» como si fuera del caso | El coloreo por índice queda para la Etapa 2, y el ejemplo usa la superficie, que sí existe |
| Colores sin leyenda ni prueba | Una prueba que dice qué estilo recibe cada elemento |
| El incompleto se esconde | El incompleto se ve, punteado |

**Antipatrones.** Adelantar la Etapa 2 dentro de un Bloque. Codificar el color en el dato de la base. Elegir colores que sólo se distinguen con buena vista y sin otra marca (el trazo punteado del incompleto es una segunda marca).

**Puntos clave.**
- El coloreo es una función de estilo sobre una propiedad.
- En la etapa base, el mecanismo; en la Etapa 2, el índice.
- Para otro dato: la capa lo trae, el estilo lo lee.

#### 7. Anexo

La función de estilo, comentada:

| Parte de `estiloDe` | Pregunta que la completa | En EJ-N9.6 |
| --- | --- | --- |
| La rama por tipo | ¿Cómo se distingue un tipo de otro, además de la casilla? | El bacheo, rojo y fino |
| El color del tramo | ¿Qué dato del tramo cambia su color, y de qué etapa es? | La superficie (etapa base); el índice, Etapa 2 |
| `dashArray` | ¿Qué estado del dato se marca con el trazo? | Incompleto, punteado |
| `className` | ¿Con qué nombre lo encuentra una prueba en la página? | `capa-tramo`, `capa-bacheo` |

**Lista de verificación.**
- [ ] El dato que colorea viaja en las propiedades de la capa.
- [ ] Una prueba dice qué estilo recibe cada elemento.
- [ ] Lo que es de la Etapa 2 no se presenta como de la etapa base.

**Fuentes.** La referencia de Leaflet, *GeoJSON* (opción `style`; método `setStyle`), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/` (`mapa-capa/src/capa.ts`, `SALIDA.md`, apartado 2), corrida del 2026-12-09; `01-Marco-De-Referencia/Caso-De-Estudio.md`. Plan de Trabajo de la PPS, §2.4 y Anexo A.4, punto 5.

<a id="t-n9-4-3"></a>
### T-N9.4.3 Mapa como componente aislado

Marca PPS: esencial (parte conceptual) · complementario (práctica) · Escenarios: E1 · Ejemplos: EJ-N9.7 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A dejar el mapa detrás de un solo componente que las páginas usan sin saber qué librería dibuja, de modo que cambiar Leaflet por otra cosa sea escribir un adaptador y cambiar una línea de registro; y a comprobar, con una prueba, que ninguna página se saltó el componente.

**Qué se necesita.** La regla de dependencia, el puerto y el adaptador de [U-N1.3](#u-n1-3)<!-- etapa 6 -->; un componente de Blazor con parámetros; el SDK de .NET 10.0.403.

El Plan de Trabajo pone el mapa «aislado en un único componente, de modo que cambiar el fondo o la librería —por ejemplo, a MapLibre GL JS [53]— no afecta al resto» (§2.4).<!-- etapa 6: FPT:L354-L355 --> Es la regla de dependencia de la guía 1 aplicada a la interfaz: las páginas dependen de lo que necesitan (un mapa que muestre una capa), no de cómo se dibuja. EJ-N9.7 lo construye con dos adaptadores, uno con Leaflet, por la costura de la guía 1, y otro sin JavaScript, una tabla, y muestra que la misma página funciona con los dos. Con Leaflet, la prueba sólo registra las llamadas: bUnit hace de JavaScript y no se dibuja nada; el dibujo es EJ-N9.6, y en el panel integrado, EJ-N9.I. La falla provocada es una página que llama a Leaflet directo: la prueba de arquitectura la encuentra. Esta sección dice **cómo** se cambia; **cuándo** conviene cambiar es de [T-N9.4.5](#t-n9-4-5).

#### 2. Definición

**¿Qué toco si mañana se cambia Leaflet por MapLibre?**

**Respuesta: un adaptador nuevo y la línea que lo registra; ninguna página.**

Resuelve que un cambio de librería, que el Plan prevé como posible, no se convierta en revisar cada pantalla del panel. En EJ-N9.7 la página `/tramos` usa `<MapaDeTramos Capa="capa" />` y nada más; con `AddMapa<MapaLeaflet>()` dibuja con Leaflet, y con `AddMapa<MapaEnTabla>()`, la misma página da una tabla. Entre las dos primeras pruebas la página no cambió: es el mismo tipo, `PaginaDeTramos` (parte 4). Lo mismo vale para el fondo: el Plan pide poder cambiarlo «sin cambiar el resto del sistema» (Anexo G), y en EJ-N9.6 el fondo ya llega desde afuera ([T-N9.4.1](#t-n9-4-1)).<!-- etapa 6: FPT:L2185-L2187 --> **Qué no es:** cambiar en todas las páginas. Sin aislamiento, cada página que llame a la librería es un lugar más que tocar; la falla provocada lo muestra con una sola página. Tampoco es el adaptador de MapLibre: no se construyó, y su código queda SIN VERIFICAR.

**¿Cómo dibuja una página un mapa sin saber quién lo dibuja?**

**Respuesta: pide un componente por su puerto, y el componente que esté registrado se pinta con la capa como parámetro.**

Resuelve el «quién dibuja» sin que la página lo nombre. En [U-N1.3](#u-n1-3)<!-- etapa 6 --> el puerto es una interfaz que la capa interna define y un adaptador de afuera implementa; aquí, un adaptador de mapa tiene que pintar algo, así que el puerto dice **qué componente** dibuja: `IProveedorDeMapa` tiene una sola propiedad, `Componente`, y `AddMapa<T>()` la registra en el contenedor de dependencias. `MapaDeTramos` pide ese puerto y pinta el componente con `DynamicComponent`, el componente de Blazor que pinta otro componente elegido al correr, con un diccionario de parámetros; cada adaptador tiene el mismo parámetro, `Capa`. La capa del panel lleva los puntos con nombre, `Latitud` y `Longitud`: el orden de GeoJSON lo resuelve el adaptador, no la página. **Qué no es:** un servicio que la página llama para dibujar (`mapa.Dibujar(capa)`). Eso obligaría a la página a darle un lugar en la pantalla y a saber cuándo hacerlo, que es justamente lo que depende de la librería.

**¿Cómo se comprueba que ninguna página se saltó el componente?**

**Respuesta: con una prueba de arquitectura que lee el texto de las páginas y falla si alguna nombra la librería, el JavaScript o los adaptadores; es un aviso, no una garantía.**

Resuelve que la regla no dependa sólo de la memoria de quien revisa. En EJ-N9.7, `Ninguna_pagina_nombra_la_libreria_ni_llama_a_JavaScript` busca `IJSRuntime`, `leaflet`, `maplibre`, `_content/` y `Adaptadores` en cada `.razor` de `Paginas/`; con la página de la falla, nombra sus dos líneas (parte 4). **Qué no es:** una garantía. La prueba mira el texto: una página que usara JavaScript a través de otro servicio, con otro nombre, la pasaría. Por eso la regla se enseña también con la revisión de código, y la prueba avisa lo más común.

Términos de apoyo: **componente aislado** (el único lugar del panel que conoce la librería del mapa); **`DynamicComponent`**; **bUnit** (una biblioteca para probar componentes de Blazor sin navegador; hace de JavaScript y registra las llamadas); **modo estricto de bUnit** (toda llamada a JavaScript que la prueba no preparó la hace fallar); **prueba de arquitectura** (una prueba sobre la forma del código, no sobre su resultado).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta ve el mapa en la página de tramos; la página no cambia si cambia la librería | C3: Bloque 1 |
| E2 | El mapa de bacheos, si se agrega, usa el mismo componente | — |
| E3 | No aplica: QGIS no usa el componente del panel | — |
| E4 | No aplica: aislar no cambia lo que se levanta | — |
| E5, E6 | No aplica en el panel. En la app del teléfono, el mapa también va aislado, en el contenido ([U-N9.5](#u-n9-5)) | C2 |
| E7 | Al planificar, «cambiar de librería» se estima como un adaptador y una línea, si el aislamiento existe | — |

En C1, con el método tradicional, «ninguna página usa la librería fuera del componente» es un criterio de revisión; con SDD, va a la especificación como restricción, y la prueba de arquitectura es su verificación automática.

#### 4. Ejemplos concretos

**EJ-N9.7 (AC).** Demuestra la regla de dependencia en la interfaz: una página que usa un solo componente, `MapaDeTramos`, y dos adaptadores, uno con Leaflet, por la costura de la guía 1, y otro sin JavaScript, que dibuja una tabla. Falla provocada: una página que llama a Leaflet sin pasar por el componente. Precondiciones: el SDK de .NET 10.0.403 con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio; no hace falta navegador, Node ni base, porque bUnit hace de JavaScript. No se funde con EJ-N9.6: allí está el mapa con su capa; aquí, el aislamiento. Resultado esperado: 3 de 3 pruebas; con la falla, la prueba de arquitectura nombra las dos líneas de la página. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.7-Mapa-Aislado/` del repositorio de guías (`README.md`, `src/EJ-N9.7.Panel/`, `tests/EJ-N9.7.Panel.Tests/`, `fallas/` y `SALIDA.md`; revisión `372f648`), corrida del 2026-12-09 en el contenedor del SDK de EJ-N9.6, con `bunit` 2.15.2, NUnit 4.3.2, `Microsoft.NET.Test.Sdk` 17.14.0 y `NUnit3TestAdapter` 5.0.0.

**Cómo se corre.** Desde la carpeta del ejemplo, en el contenedor del SDK ([T-N9.4.1](#t-n9-4-1), con `-w /repo/Ejemplos/Complementos/Mapas/EJ-N9.7-Mapa-Aislado`):

```bash
dotnet test EJ-N9.7-Mapa-Aislado.slnx
# la falla provocada
cp fallas/TramosConLeafletDirecto.razor src/EJ-N9.7.Panel/Paginas/
dotnet test EJ-N9.7-Mapa-Aislado.slnx --filter Ninguna_pagina
rm src/EJ-N9.7.Panel/Paginas/TramosConLeafletDirecto.razor
```

**`src/EJ-N9.7.Panel/EJ-N9.7.Panel.csproj`** (el archivo entero): una biblioteca Razor que usa sólo el framework de ASP.NET Core:

```xml
<Project Sdk="Microsoft.NET.Sdk.Razor">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Panel</RootNamespace>
    <AssemblyName>Tramos.Panel</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>

  <ItemGroup>
    <FrameworkReference Include="Microsoft.AspNetCore.App" />
  </ItemGroup>

</Project>
```

**`src/EJ-N9.7.Panel/_Imports.razor`** (el archivo entero):

```razor
@using Microsoft.AspNetCore.Components
@using Microsoft.AspNetCore.Components.Web
@using Tramos.Panel.Mapa
```

**`src/EJ-N9.7.Panel/Mapa/CapaParaElMapa.cs`** (el archivo entero), lo que necesita cualquier mapa:

```csharp
namespace Tramos.Panel.Mapa;

/// <summary>Un punto del dibujo. Va en latitud y longitud, con nombre: no hay orden que confundir.</summary>
public sealed record PuntoDelMapa(double Latitud, double Longitud);

/// <summary>Un tramo, como lo necesita cualquier mapa: no sabe qué librería lo dibuja.</summary>
public sealed record TramoDelMapa(Guid Id, string? Codigo, IReadOnlyList<PuntoDelMapa> Puntos);

/// <summary>Lo que la página le da al mapa: la capa publicada, ya traída de la API.</summary>
public sealed record CapaParaElMapa(IReadOnlyList<TramoDelMapa> Tramos);
```

**`src/EJ-N9.7.Panel/Mapa/IProveedorDeMapa.cs`** (el archivo entero), el puerto y su registro:

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.Extensions.DependencyInjection;

namespace Tramos.Panel.Mapa;

/// <summary>
/// El puerto del mapa: dice qué componente dibuja. Las páginas usan siempre MapaDeTramos, que pide este puerto;
/// cada adaptador es un componente con un parámetro Capa. Cambiar de librería es cambiar el registro, no las páginas.
/// </summary>
public interface IProveedorDeMapa
{
    Type Componente { get; }
}

public sealed class ProveedorDeMapa<TComponente> : IProveedorDeMapa where TComponente : IComponent
{
    public Type Componente => typeof(TComponente);
}

public static class RegistroDelMapa
{
    /// <summary>En Program.cs: builder.Services.AddMapa&lt;MapaLeaflet&gt;(); es la única línea que nombra al adaptador.</summary>
    public static IServiceCollection AddMapa<TComponente>(this IServiceCollection servicios) where TComponente : IComponent =>
        servicios.AddSingleton<IProveedorDeMapa, ProveedorDeMapa<TComponente>>();
}
```

**`src/EJ-N9.7.Panel/Mapa/MapaDeTramos.razor`** (el archivo entero), el único mapa que conocen las páginas:

```razor
@inject IProveedorDeMapa Proveedor

@* El único mapa que conocen las páginas. No dibuja: le pasa la capa al adaptador registrado. *@
<DynamicComponent Type="Proveedor.Componente" Parameters="parametros" />

@code {
    [Parameter, EditorRequired] public CapaParaElMapa Capa { get; set; } = default!;

    private Dictionary<string, object?> parametros = new();

    protected override void OnParametersSet() => parametros = new() { ["Capa"] = Capa };
}
```

**`src/EJ-N9.7.Panel/Adaptadores/MapaLeaflet.razor`** (el archivo entero), el adaptador de Leaflet. Usa la costura de la guía 1 por su ruta pública, `./_content/Tramos.Mapa/js/main.js`, y la forma de su contrato: la vista con versión 1 y los tramos con puntos. El ciclo (`import` en `OnAfterRenderAsync`, `JSDisconnectedException` en `DisposeAsync`) es el de la costura, y se explica allí ([T-N4.10.2](#t-n4-10-2)<!-- etapa 6 -->):

```razor
@namespace Tramos.Panel.Adaptadores
@implements IAsyncDisposable
@using System.Text.Json
@using Microsoft.JSInterop
@inject IJSRuntime JS

@* El adaptador de Leaflet: usa la costura del mapa (EJ-N4.21), el módulo main.js de la biblioteca Tramos.Mapa.
   Es el único archivo del panel que sabe que hay JavaScript y una librería de mapas. *@
<div @ref="contenedor" class="mapa-leaflet" role="region" aria-label="Mapa de tramos"></div>

@code {
    private const string RutaDelModulo = "./_content/Tramos.Mapa/js/main.js";

    // La vista con la forma del contrato de la costura (versión 1): el adaptador traduce la capa a esa forma.
    public sealed record PuntoDto(double Latitud, double Longitud);
    public sealed record TramoEnMapaDto(Guid Id, string? Codigo, IReadOnlyList<PuntoDto> Puntos);
    public sealed record VistaDto(int Version, IReadOnlyList<TramoEnMapaDto> Tramos);

    private ElementReference contenedor;
    private IJSObjectReference? modulo;
    private DotNetObjectReference<MapaLeaflet>? referencia;

    [Parameter, EditorRequired] public CapaParaElMapa Capa { get; set; } = default!;

    protected override async Task OnAfterRenderAsync(bool primeraVez)
    {
        if (!primeraVez) return;
        modulo = await JS.InvokeAsync<IJSObjectReference>("import", RutaDelModulo);
        referencia = DotNetObjectReference.Create(this);
        await modulo.InvokeVoidAsync("montar", contenedor, referencia);
        var vista = new VistaDto(1, Capa.Tramos
            .Select(t => new TramoEnMapaDto(t.Id, t.Codigo, t.Puntos.Select(p => new PuntoDto(p.Latitud, p.Longitud)).ToList()))
            .ToList());
        await modulo.InvokeVoidAsync("render", contenedor, vista);
    }

    [JSInvokable("TramoActivado")]
    public Task RecibirAcuse(JsonElement acuse) => Task.CompletedTask;

    public async ValueTask DisposeAsync()
    {
        try
        {
            if (modulo is not null)
            {
                await modulo.InvokeVoidAsync("destruir", contenedor);
                await modulo.DisposeAsync();
            }
        }
        catch (JSDisconnectedException)
        {
            // El circuito ya se cerró: no hay navegador al que avisarle.
        }
        referencia?.Dispose();
    }
}
```

**`src/EJ-N9.7.Panel/Adaptadores/MapaEnTabla.razor`** (el archivo entero), el otro adaptador, sin JavaScript:

```razor
@namespace Tramos.Panel.Adaptadores

@* Otro adaptador, sin JavaScript: la misma capa como tabla. Ocupa el lugar del mapa sin que la página cambie.
   Un adaptador de MapLibre GL JS ocuparía el mismo lugar; no se construyó. *@
<table class="mapa-en-tabla">
    <thead><tr><th>Tramo</th><th>Puntos</th><th>Desde (lat, lon)</th></tr></thead>
    <tbody>
        @foreach (var t in Capa.Tramos)
        {
            <tr>
                <td>@(t.Codigo ?? "(sin código)")</td>
                <td>@t.Puntos.Count</td>
                <td>@(t.Puntos.Count > 0 ? $"{t.Puntos[0].Latitud}, {t.Puntos[0].Longitud}" : "")</td>
            </tr>
        }
    </tbody>
</table>

@code {
    [Parameter, EditorRequired] public CapaParaElMapa Capa { get; set; } = default!;
}
```

**`src/EJ-N9.7.Panel/Paginas/PaginaDeTramos.razor`** (el archivo entero), la página. La capa es ILUSTRATIVA: en el panel la trae el endpoint de sólo lectura ([U-N3.1](#u-n3-1)<!-- etapa 6 -->):

```razor
@page "/tramos"

@* La página no sabe qué librería dibuja: usa MapaDeTramos y nada más. *@
<h1>Tramos relevados</h1>
<MapaDeTramos Capa="capa" />

@code {
    // ILUSTRATIVO: en el panel, la capa la trae el endpoint de sólo lectura (guía 1, U-N3.1).
    private readonly CapaParaElMapa capa = new(
    [
        new(Guid.Parse("3f1c2a10-0000-4000-8000-000000000020"), "RN99990020",
            [new(-34.6, -58.4), new(-34.62, -58.35)]),
        new(Guid.Parse("3f1c2a10-0000-4000-8000-000000000030"), "RN99990030",
            [new(-34.62, -58.35), new(-34.635, -58.32), new(-34.65, -58.3)]),
        new(Guid.Parse("3f1c2a10-0000-4000-8000-000000000050"), null,
            [new(-34.65, -58.3), new(-34.67, -58.27)]),
    ]);
}
```

En el `Program.cs` del panel, una de estas dos líneas elige el adaptador; el ejemplo no tiene `Program.cs` propio, y las pruebas registran el adaptador del mismo modo:

```csharp
builder.Services.AddMapa<MapaLeaflet>();   // el mapa con Leaflet
builder.Services.AddMapa<MapaEnTabla>();   // la tabla, sin JavaScript
```

**`tests/EJ-N9.7.Panel.Tests/MapaAisladoTests.cs`** (el archivo entero). Las dos primeras pruebas pintan la misma página con cada adaptador; la tercera es la de arquitectura. El proyecto de pruebas referencia `bunit`, NUnit, su adaptador y `Microsoft.NET.Test.Sdk`, sin versión:

```csharp
using System.Runtime.CompilerServices;
using System.Text.RegularExpressions;
using Bunit;
using NUnit.Framework;
using Tramos.Panel.Adaptadores;
using Tramos.Panel.Mapa;
using Tramos.Panel.Paginas;

namespace Tramos.Panel.Tests;

/// <summary>
/// La misma página con dos adaptadores, sin tocarla: sólo cambia el registro. bUnit pinta la página y hace de
/// JavaScript en modo estricto: una llamada que no se preparó hace fallar la prueba.
/// </summary>
public class MapaAisladoTests
{
    private const string ModuloDeLaCostura = "./_content/Tramos.Mapa/js/main.js";

    [Test]
    public void Con_Leaflet_la_pagina_importa_la_costura_y_le_manda_la_capa()
    {
        using var contexto = new BunitContext();
        contexto.Services.AddMapa<MapaLeaflet>();
        contexto.JSInterop.Mode = JSRuntimeMode.Strict;
        var modulo = contexto.JSInterop.SetupModule(ModuloDeLaCostura);
        modulo.SetupVoid("montar", _ => true).SetVoidResult();
        modulo.SetupVoid("render", _ => true).SetVoidResult();
        modulo.SetupVoid("destruir", _ => true).SetVoidResult();

        contexto.Render<PaginaDeTramos>();

        var render = modulo.VerifyInvoke("render");
        var vista = (MapaLeaflet.VistaDto)render.Arguments[1]!;
        foreach (var i in contexto.JSInterop.Invocations) NUnit.Framework.TestContext.Out.WriteLine($"  JS ← {i.Identifier}");
        foreach (var i in modulo.Invocations) NUnit.Framework.TestContext.Out.WriteLine($"  módulo ← {i.Identifier}");
        Assert.That(vista.Version, Is.EqualTo(1));
        Assert.That(vista.Tramos.Select(t => t.Codigo), Is.EqualTo(new[] { "RN99990020", "RN99990030", null }));
    }

    [Test]
    public void Con_la_tabla_la_misma_pagina_no_llama_a_JavaScript()
    {
        using var contexto = new BunitContext();
        contexto.Services.AddMapa<MapaEnTabla>();
        contexto.JSInterop.Mode = JSRuntimeMode.Strict;

        var pagina = contexto.Render<PaginaDeTramos>();

        var filas = pagina.FindAll("table.mapa-en-tabla tbody tr");
        foreach (var f in filas) NUnit.Framework.TestContext.Out.WriteLine($"  fila: {f.TextContent.Trim().Replace("\n", " | ")}");
        Assert.That(filas, Has.Count.EqualTo(3));
        Assert.That(contexto.JSInterop.Invocations, Is.Empty);
    }

    [Test]
    public void Ninguna_pagina_nombra_la_libreria_ni_llama_a_JavaScript()
    {
        var prohibido = new Regex(@"IJSRuntime|leaflet|maplibre|_content/|Adaptadores", RegexOptions.IgnoreCase);
        var paginas = Directory.GetFiles(CarpetaDePaginas(), "*.razor", SearchOption.AllDirectories);
        var faltas = paginas
            .SelectMany(p => File.ReadLines(p).Select((linea, n) => (p, n: n + 1, linea)))
            .Where(x => prohibido.IsMatch(x.linea))
            .Select(x => $"{Path.GetFileName(x.p)}:{x.n}: {x.linea.Trim()}")
            .ToList();
        NUnit.Framework.TestContext.Out.WriteLine($"  páginas revisadas: {string.Join(", ", paginas.Select(Path.GetFileName))}");
        Assert.That(faltas, Is.Empty, "una página usa la librería sin pasar por MapaDeTramos");
    }

    // src/EJ-N9.7.Panel/Paginas/, a partir de la ruta de este archivo fuente.
    private static string CarpetaDePaginas([CallerFilePath] string aqui = "") =>
        Path.GetFullPath(Path.Combine(Path.GetDirectoryName(aqui)!, "..", "..", "src", "EJ-N9.7.Panel", "Paginas"));
}
```

**`fallas/TramosConLeafletDirecto.razor`** (el archivo entero), la página de la falla. No se compila en su carpeta: se copia a `Paginas/` para correrla.

```razor
@page "/tramos-directo"
@using Microsoft.JSInterop
@inject IJSRuntime JS

@* Falla provocada: una página que llama a la librería sin pasar por MapaDeTramos. Se copia a Paginas/ para correrla. *@
<div id="mapa-directo"></div>

@code {
    protected override async Task OnAfterRenderAsync(bool primeraVez)
    {
        if (primeraVez)
            await JS.InvokeVoidAsync("L.map", "mapa-directo"); // Leaflet, desde la página
    }
}
```

**Paso 1: las tres pruebas** (`SALIDA.md`). Lo que escribió cada una:

```text
  fila: RN99990020 |                 2 |                 -34.6, -58.4
  fila: RN99990030 |                 3 |                 -34.62, -58.35
  fila: (sin código) |                 2 |                 -34.65, -58.3

  JS ← import
  JS ← montar
  JS ← render
  módulo ← montar
  módulo ← render

  páginas revisadas: PaginaDeTramos.razor
...
Test Run Successful.
Total tests: 3
     Passed: 3
```

Se lee así. Con la tabla, la página dio tres filas, la del tramo sin código incluida, y en modo estricto no hubo ninguna llamada a JavaScript: «ninguna llamada» es una medida. Con Leaflet, la misma página importó el módulo de la costura, montó y le mandó la vista, con la versión 1 y los tres códigos (`RN99990020`, `RN99990030` y `null`). La prueba de arquitectura revisó la única página y no encontró nada.

**Paso 2: la falla provocada.** Con la página de Leaflet directo en `Paginas/`, la prueba de arquitectura falla y dice dónde:

```text
  Failed Ninguna_pagina_nombra_la_libreria_ni_llama_a_JavaScript [27 ms]
  Error Message:
     una página usa la librería sin pasar por MapaDeTramos
Assert.That(faltas, Is.Empty)
  Expected: <empty>
  But was:  < "TramosConLeafletDirecto.razor:3: @inject IJSRuntime JS", "TramosConLeafletDirecto.razor:12: await JS.InvokeVoidAsync("L.map", "mapa-directo"); // Leaflet, desde la página" >
...
  Standard Output Messages:
   páginas revisadas: TramosConLeafletDirecto.razor, PaginaDeTramos.razor
...
Failed!  - Failed:     1, Passed:     0, Skipped:     0, Total:     1, Duration: 27 ms - Tramos.Panel.Tests.dll (net10.0)
rc: 1
```

Después se borró la página y `ls src/EJ-N9.7.Panel/Paginas` mostró sólo `PaginaDeTramos.razor`.

**Lo que EJ-N9.7 no muestra.** No dibuja nada en un navegador: el mapa con Leaflet en un navegador es EJ-N9.6, y en el panel integrado, EJ-N9.I. El adaptador de Leaflet de EJ-N9.7 manda la vista de la costura (tramos con puntos), no la capa GeoJSON de EJ-N9.6; juntar las dos es del panel integrado, que tiene que servir el bundle de EJ-N9.6 junto a la capa de interop de la costura. Y el segundo adaptador es una tabla, no MapLibre GL JS: así la corrida no depende de una librería que no se probó.

#### 5. Preguntas guía

- ¿Qué tocás si mañana se cambia Leaflet por MapLibre, y cómo sabés que no tocaste ninguna página?
  *Pista:* parte 2, primera pregunta, y las dos primeras pruebas de la parte 4.
- ¿Qué más se puede cambiar sin tocar el resto, además de la librería?
  *Pista:* parte 2, primera pregunta, la cita del Anexo G; el fondo de [T-N9.4.1](#t-n9-4-1).
- ¿Por qué el puerto devuelve un tipo de componente y no un servicio con un método `Dibujar`?
  *Pista:* parte 2, el «qué no es» de la segunda pregunta.
- Una página usa JavaScript a través de un servicio llamado `Graficos`. ¿La prueba de arquitectura la atrapa? ¿Qué más hace falta?
  *Pista:* parte 2, tercera pregunta.
- ¿Por qué la capa del panel lleva `Latitud` y `Longitud` con nombre, y la de EJ-N9.6, una lista sin nombres?
  *Pista:* parte 2, segunda pregunta, y la segunda pregunta de [T-N9.4.7](#t-n9-4-7).
- ¿Cuándo no vale la pena aislar? Cuando el mapa aparece en un solo lugar y nadie prevé cambiar la librería: el componente igual existe, pero el puerto y el registro sobran. En el caso no pasa: el Plan prevé el cambio y pide el componente aislado.
  *Pista:* parte 1, la cita del Plan.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Cada página importa el módulo de Leaflet | Las páginas usan `MapaDeTramos`; sólo el adaptador conoce la librería |
| El adaptador se elige con un `if` en la página | Se elige con una línea de registro en `Program.cs` |
| La capa del panel con tipos de Leaflet (`LatLng`) | La capa del panel con tipos propios, sin librería |
| «Se puede cambiar» sin haberlo hecho nunca | Dos adaptadores reales, y la misma página con los dos |
| La regla vive sólo en una charla | Una prueba de arquitectura que avisa, más la revisión |

**Antipatrones.** Un componente «aislado» que expone en su parámetro un objeto de la librería. Llamar a `L.map` desde una página «sólo esta vez». Presentar como probado un adaptador que no se construyó.

**Puntos clave.**
- Las páginas dependen de un mapa, no de Leaflet.
- Cambiar de librería: un adaptador y una línea.
- La capa del panel no conoce la librería.
- La prueba de arquitectura avisa; no garantiza.

#### 7. Anexo

El componente aislado, comentado pieza por pieza:

| Pieza | Pregunta que la completa | En EJ-N9.7 |
| --- | --- | --- |
| La capa del panel | ¿Qué necesita cualquier mapa, sin nombrar una librería? | `CapaParaElMapa`, `TramoDelMapa`, `PuntoDelMapa` |
| El puerto | ¿Cómo sabe el panel qué componente dibuja? | `IProveedorDeMapa.Componente` |
| El registro | ¿Dónde está la única línea que nombra al adaptador? | `AddMapa<T>()` en `Program.cs` |
| El componente que usan las páginas | ¿Qué escribe una página para tener un mapa? | `<MapaDeTramos Capa="capa" />` |
| Cada adaptador | ¿Qué librería usa, y cómo traduce la capa a su forma? | `MapaLeaflet` (costura, vista versión 1), `MapaEnTabla` |
| La prueba de arquitectura | ¿Qué palabras no pueden aparecer en una página? | `IJSRuntime`, `leaflet`, `maplibre`, `_content/`, `Adaptadores` |

**Lista de verificación.**
- [ ] Ninguna página nombra la librería ni llama a JavaScript.
- [ ] El adaptador se elige con una sola línea de registro.
- [ ] Hay al menos dos adaptadores, y la misma página funciona con los dos (con el de JavaScript, lo que se comprueba son las llamadas; el dibujo, en un navegador).
- [ ] La capa del panel no usa tipos de la librería.
- [ ] La prueba de arquitectura corre con las demás, y se sabe qué no atrapa.

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.7-Mapa-Aislado/` (`src/EJ-N9.7.Panel/`, `tests/EJ-N9.7.Panel.Tests/MapaAisladoTests.cs`, `fallas/TramosConLeafletDirecto.razor`, `SALIDA.md`), corrida del 2026-12-09; `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/` (la costura que usa el adaptador de Leaflet). Plan de Trabajo de la PPS, §2.4 y Anexo G.

<a id="t-n9-4-5"></a>
### T-N9.4.5 Leaflet frente a MapLibre

Marca PPS: esencial (parte conceptual) · Escenarios: E1, E7 · Ejemplos: EJ-N9.6 (AC; ver [T-N9.4.1](#t-n9-4-1)) y EJ-N9.7 (AC; ver [T-N9.4.3](#t-n9-4-3)), como evidencia de la sección A

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la sección A del estudio de factibilidad: cómo cubre Leaflet, con el fondo de OSM, lo que pidió el organismo, y en qué caso convendría reemplazarlo por MapLibre GL JS, con la forma de un registro de decisión y con evidencia de corridas, no de opiniones.

**Qué se necesita.** El registro de decisión de la guía 1, [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->, y su plantilla; de este capítulo, lo que muestran EJ-N9.6 y EJ-N9.7.

El Plan de Trabajo le pide a cada practicante, en la tarea 3, una sección del estudio de factibilidad «con la forma de un registro de decisión de arquitectura y en no más de dos horas»; la del perfil A es «A, el visualizador rápido» (Anexo A.4).<!-- etapa 6: FPT:L1376 --> Su pregunta está escrita en el Plan: «cómo cubre Leaflet, con OpenStreetMap de fondo, lo que pidió el organismo —el control para mostrar u ocultar tipos de elemento y, en la Etapa 2, el coloreado por índice de estado, tránsito y prioridad—, y en qué caso convendría reemplazarlo por MapLibre GL JS, de licencia BSD de tres cláusulas [53]» (Anexo A.4, punto 5).<!-- etapa 6: FPT:L1351-L1353 --> La sección se entrega en el informe preliminar del Encuentro 2, a las 32 horas.<!-- etapa 6: FPT:L862 --> Lo que esta sección toma del resto del capítulo, en una línea cada uno: el control de tipos funciona sin pedir datos ([T-N9.4.2](#t-n9-4-2)); el coloreo por un dato es una función de estilo ([T-N9.4.4](#t-n9-4-4)); y el aislamiento hace que el cambio cueste un adaptador ([T-N9.4.3](#t-n9-4-3)).

#### 2. Definición

**¿En qué caso convendría cambiar Leaflet por MapLibre GL JS?**

**Respuesta: cuando lo que el organismo necesite del mapa deje de caber en lo que Leaflet hace bien (capas de datos en SVG sobre teselas de imagen) y pida lo que MapLibre trae de base (teselas vectoriales dibujadas con WebGL y un documento de estilo); mientras tanto, no.**

Resuelve que la sección A responda con un criterio y no con una preferencia. Lo que se sabe de cada una, por sus fuentes: la referencia de Leaflet 1.9.4 dice que «By default, all Paths are rendered in a SVG renderer», y en EJ-N9.6 los tramos y los bacheos son, en efecto, elementos `path` de SVG que la corrida contó uno por uno ([T-N9.4.1](#t-n9-4-1)); el fondo son teselas de imagen. La documentación de MapLibre GL JS la presenta así: «MapLibre GL JS is a TypeScript library that uses WebGL to render interactive maps from vector tiles in a browser», y «The map's appearance is controlled by a style document». Con eso, el criterio de este complemento: Leaflet alcanza mientras el mapa sea el «visualizador rápido» del Plan (pocas capas, un control de tipos, un coloreo por dato); MapLibre empieza a convenir si el fondo tiene que ser vectorial y con estilo propio, o si la cantidad de elementos vuelve lento el dibujo en SVG. Cuántos elementos son «demasiados» no se midió: SIN VERIFICAR, y es lo primero que la sección tendría que medir antes de recomendar el cambio. Las demás capacidades de MapLibre no se describen aquí: no se probaron. **Qué no es:** el componente aislado ([T-N9.4.3](#t-n9-4-3)). El aislamiento dice **cómo** se cambia, a un costo bajo; esta sección dice **cuándo** conviene. Tampoco es la construcción del cambio, que no está en el Plan.

**¿Qué licencia tiene cada una y qué exige el Plan?**

**Respuesta: las dos son de código abierto con licencias BSD (Leaflet, de dos cláusulas; MapLibre GL JS, de tres), y las dos cumplen lo que exige el Plan: código abierto «sin excepciones» también en la librería de mapa.**

Resuelve que la licencia no se use como argumento cuando no distingue. El Plan, en sus definiciones: «Código abierto | Sin excepciones: lenguaje, marco de trabajo y librería de mapa».<!-- etapa 6: PC:L221 --> El archivo de licencia de Leaflet se titula «BSD 2-Clause License»; el de MapLibre GL JS trae tres condiciones (conservar el aviso en el código, reproducirlo en la distribución binaria y no usar el nombre del proyecto para promocionar productos derivados), que es la forma de la BSD de tres cláusulas que nombra el Plan. **Qué no es:** la licencia de los datos del fondo. La condición de mostrar la atribución y la ODbL son de OSM y valen igual con cualquiera de las dos librerías ([T-N9.4.6](#t-n9-4-6)).

**¿Qué forma tiene la sección A, y qué la distingue de una opinión?**

**Respuesta: la de un registro de decisión: contexto con su ancla en el Plan, la decisión dicha de modo que se pueda comprobar, las alternativas con el motivo de cada descarte y las consecuencias; cada afirmación, con su corrida o su fuente.**

Resuelve que la sección sirva al organismo y a quien venga después. La forma es la del registro de decisión de la guía 1 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), y su plantilla se comenta en la parte 7. Lo que la distingue de una opinión es la evidencia: en este capítulo hay corridas que sostienen la parte de Leaflet (el control sin pedidos, el mapa sin fondo, la atribución medida, el cambio de adaptador sin tocar la página) y una sola fuente abierta para la de MapLibre, su documentación. **Qué no es:** una comparación de características copiada de internet. Lo que no se probó va SIN VERIFICAR, y la sección dice qué faltaría para decidir.

Términos de apoyo: **teselas vectoriales** (el fondo enviado como datos, no como imágenes, que el navegador dibuja con un estilo); **WebGL** (la interfaz del navegador para dibujar con la placa de video); **SVG** (el formato de dibujo vectorial del navegador, con que Leaflet dibuja las líneas); **documento de estilo** (en MapLibre, el archivo que dice cómo se ve cada capa); **registro de decisión** o ADR ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | La decisión fija con qué librería ve los tramos quien consulta | C3: la sección se escribe en la tarea 3, antes de los Bloques |
| E2 | El segundo tipo de elemento entra en el mismo control, con cualquiera de las dos | — |
| E3 | No aplica: QGIS no depende de la librería del panel | — |
| E4 | No aplica: la librería viaja en el bundle | — |
| E5, E6 | No aplica en el panel; la app del teléfono decide su mapa en [U-N9.5](#u-n9-5) | C2 |
| E7 | La sección A es parte del estudio de factibilidad, que alimenta el diseño y el plan de incrementos | Se entrega a las 32 horas, en el informe preliminar |

En C1 la diferencia está en lo que se hace con la decisión: con el método tradicional o con SDD, la sección A es un registro de decisión; con SDD, además, su decisión entra como restricción en la especificación del componente.

#### 4. Ejemplos concretos

Esta sección no tiene ejemplo propio: su artefacto es un documento, la sección A, y su evidencia son EJ-N9.6 ([T-N9.4.1](#t-n9-4-1)) y EJ-N9.7 ([T-N9.4.3](#t-n9-4-3)). Lo que sigue es un **borrador ILUSTRATIVO** de la sección A, escrito para mostrar la forma: no es una decisión del organismo ni de quien hizo el pedido, no tiene `SALIDA.md`, y sus cifras son las de las corridas de este capítulo.

```markdown
---
adr: A
titulo: El visualizador rápido: Leaflet con OpenStreetMap, aislado
estado: aceptada
fecha: 2026-12-09
---
<!-- borrador ILUSTRATIVO: no es una decisión del organismo -->

# Sección A · El visualizador rápido se hace con Leaflet 1.9.4, aislado en un componente

## Contexto
El organismo pidió un mapa web de consulta sobre OpenStreetMap, con un control para mostrar u ocultar
cada tipo de elemento (etapa base) y, en la Etapa 2, el coloreado por índice de estado, tránsito y
prioridad (Plan, Anexo A.4, punto 5). El Plan elige Leaflet y pide el mapa aislado en un componente
(§2.4). Hay que decir cómo lo cubre Leaflet y cuándo convendría MapLibre GL JS.

## Decisión
Leaflet 1.9.4, con el fondo de OpenStreetMap configurable y la atribución visible, detrás del
componente MapaDeTramos. Se revisa si se cumple alguna condición de «Deja de valer si».

| Lo que pidió el organismo | Cómo lo cubre Leaflet | Evidencia |
| --- | --- | --- |
| Ver tramos y elementos sobre OSM | Capa GeoJSON sobre la capa de teselas | EJ-N9.6: 3 tramos y 2 bacheos |
| Ocultar y mostrar un tipo | Control de capas de serie, una capa por tipo | EJ-N9.6: 0 bacheos, 0 pedidos |
| Coloreado por índice (Etapa 2) | Opción de estilo por propiedad | EJ-N9.6: estilo por superficie; el índice no existe todavía |
| Que el mapa sirva sin fondo | La capa no depende de las teselas | EJ-N9.6: 12 teselas cortadas, la capa a la vista |
| Poder cambiar de librería | Componente aislado y adaptador | EJ-N9.7: la misma página con dos adaptadores |

## Alternativas
- MapLibre GL JS: dibuja con WebGL desde teselas vectoriales, con un documento de estilo
  (su documentación). Licencia BSD de tres cláusulas: cumple el código abierto del Plan. No se
  probó en este proyecto: su adaptador no se construyó (SIN VERIFICAR).
- Google Maps: descartado por el Plan (Anexo G): según el Plan, sus condiciones prohíben usarlo junto
  a un mapa que no sea de Google y crear contenido a partir de su contenido.

## Consecuencias
- Se gana: una librería que el proyecto ya empaqueta (el bundle de EJ-N9.6 pesa 382,9 kB con
  Leaflet adentro), con el control que pide la etapa base, ya probada en el proyecto.
- Se paga: el fondo depende del servidor público de OSM, sin garantía; si el uso crece, se cambia
  de proveedor sin tocar el resto (Plan, Anexo G).
- Queda sin cubrir: la medida de rendimiento con la red real del organismo.

## Deja de valer si
- El fondo tiene que ser vectorial, con un estilo propio del organismo.
- La cantidad de elementos vuelve lento el dibujo en SVG: hay que medir con cuántos (SIN VERIFICAR).
El cambio cuesta un adaptador y una línea de registro (EJ-N9.7).

## Pruebas que la sostienen
- EJ-N9.6, SALIDA.md, apartado 3, pasos 1 a 3: la capa, el control de tipos y el fondo cortado.
- EJ-N9.7, SALIDA.md: la misma página con dos adaptadores.
- La fila de MapLibre no tiene corrida, y lo dice.
```

#### 5. Preguntas guía

- ¿En qué caso convendría cambiar Leaflet por MapLibre GL JS, y qué tendrías que medir antes de recomendarlo?
  *Pista:* parte 2, primera pregunta, la oración con SIN VERIFICAR.
- ¿Cómo cubre Leaflet el control de tipos y el coloreado de la Etapa 2?
  *Pista:* la tabla de la decisión en la parte 4; [T-N9.4.2](#t-n9-4-2) y [T-N9.4.4](#t-n9-4-4).
- ¿Qué licencia tiene cada una y qué exige el Plan?
  *Pista:* parte 2, segunda pregunta.
- Un compañero escribe «MapLibre es más moderno, conviene cambiar». ¿Qué le falta para ser una alternativa de un registro de decisión?
  *Pista:* parte 2, tercera pregunta, y el «qué no es».
- ¿Por qué el costo del cambio no decide **cuándo** cambiar?
  *Pista:* el «qué no es» de la primera pregunta, y [T-N9.4.3](#t-n9-4-3).
- ¿Cuándo no aplica? Cuando la librería del mapa la fija el organismo: entonces no es una decisión propia y no va en un registro de decisión. En el caso no pasa: el Plan pide comparar.
  *Pista:* el comentario del contexto en la plantilla de la parte 7.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «MapLibre es mejor» | «MapLibre conviene si el fondo tiene que ser vectorial con estilo propio; Leaflet alcanza para el visualizador rápido» |
| Una lista de características copiada de las páginas de cada librería | Lo que pidió el organismo, fila por fila, con la corrida que lo muestra |
| La licencia como argumento a favor de una | Las dos cumplen el código abierto del Plan: la licencia no decide |
| Afirmar el rendimiento sin medirlo | «Cuántos elementos son demasiados: SIN VERIFICAR; se mide antes de cambiar» |
| Una sección de diez páginas | Un registro de decisión de no más de dos horas de trabajo, como pide el Plan |

**Antipatrones.** Decidir por la librería que uno ya conoce. Confundir aislar con decidir. Describir capacidades de MapLibre que nadie probó como si fueran del proyecto.

**Puntos clave.**
- La sección A dice cómo cubre Leaflet lo pedido y cuándo convendría MapLibre.
- Leaflet alcanza para el visualizador rápido; MapLibre, si el fondo pide teselas vectoriales y estilo propio.
- Las dos son BSD y cumplen el código abierto del Plan.
- Lo que no se midió va SIN VERIFICAR.
- Aislar dice cómo; esta sección, cuándo.

#### 7. Anexo

La forma de la sección A es la de la plantilla de la guía 1, `Plantilla-ADR.md`, que se comenta en [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 --> y aquí no se copia. Lo que cambia para la sección A, campo por campo:

| Campo de la plantilla | Pregunta que lo completa | En la sección A |
| --- | --- | --- |
| `titulo` | ¿Qué se decide, en pocas palabras? | Con qué librería se hace el visualizador rápido |
| `estado` | ¿Está abierta, aceptada o reemplazada? | Aceptada en la tarea 3; se revisa si se cumple «Deja de valer si». Que es un borrador ILUSTRATIVO va en un comentario, no en el campo |
| Contexto | ¿Qué pidió el organismo, con su ancla, y es una decisión propia? | Anexo A.4, punto 5, y §2.4 del Plan |
| Decisión | ¿Qué se decidió, de modo que se pueda comprobar? | La tabla de lo pedido, con su evidencia |
| Alternativas | ¿Qué otras opciones había, y por qué se descartó cada una? | MapLibre GL JS (sin probar) y Google Maps (descartado por el Plan) |
| Deja de valer si | ¿Qué señal obligaría a revisar esta decisión? | Fondo vectorial con estilo propio; dibujo lento, medido |
| Pruebas que la sostienen | ¿Qué prueba o qué salida fallaría si alguien rompe la decisión? | Las `SALIDA.md` de EJ-N9.6 y EJ-N9.7; MapLibre, sin corrida |
| Consecuencias | ¿Qué se gana, qué se paga y qué queda sin cubrir? | Dependencia del servidor público; rendimiento sin medir |

**Lista de verificación.**
- [ ] La sección responde la pregunta del Plan: cómo cubre Leaflet lo pedido y cuándo convendría MapLibre.
- [ ] Cada fila de la decisión tiene su corrida o su fuente.
- [ ] Lo no probado va SIN VERIFICAR, con lo que faltaría para decidir.
- [ ] La licencia se menciona, pero no se usa como argumento si no distingue.
- [ ] Cabe en no más de dos horas de trabajo.

**Fuentes.** MapLibre, *MapLibre GL JS* (documentación), [maplibre.org/maplibre-gl-js/docs/](https://maplibre.org/maplibre-gl-js/docs/), y *LICENSE.txt*, [github.com/maplibre/maplibre-gl-js/blob/main/LICENSE.txt](https://github.com/maplibre/maplibre-gl-js/blob/main/LICENSE.txt); la referencia de Leaflet, *Map* (opción `preferCanvas`) y *SVG*; Leaflet, *LICENSE*; consultadas el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.6-Mapa-Tramos/SALIDA.md` y `Ejemplos/Complementos/Mapas/EJ-N9.7-Mapa-Aislado/SALIDA.md`, corridas del 2026-12-09. Plan de Trabajo de la PPS, §2.4, «Tecnología y arquitectura propuestas»; Anexo A.4, «Estudio de factibilidad», punto 5; Anexo G.

<a id="u-n9-4-ej-n9-i"></a>
**El tramo de punta a punta: EJ-N9.I**

EJ-N9.I (AC, integración) · Estado: corrido el 2026-12-09, con `SALIDA.md`.
<!-- etapa 4 (1159): ID-3 construido en Integracion/ID-3-Tramo-En-El-Mapa/sistema/ (README.md y SALIDA.md, corrida del 2026-12-10), dentro de esta carpeta y sin reescribirla: EJ-N9.I se lee, no se monta. Etapa 6: enlace a ID-3 por id. -->

Junta en una sola aplicación lo que este complemento mostró por partes: la geometría del tramo y su medida ([U-N9.2](#u-n9-2)), la edición en QGIS con la capa publicada ([U-N9.3](#u-n9-3)) y el mapa de este capítulo, ahora con la base y la API de verdad. Nada se copia: cada pieza se usa por su ruta en el repositorio de guías, y todo se levanta con un solo `docker compose`.

| Servicio | Qué hace | De dónde sale |
| --- | --- | --- |
| `base` | PostGIS con el esquema del caso, las cuentas, la regla de la provincia y la capa publicada (una vista sin bajas) | EJ-N5.8 (cuentas, fecha y autor), EJ-N2.12, EJ-N9.4 y EJ-N9.5 ([T-N9.3.3](#t-n9-3-3)) |
| `qgis` | El técnico, sin pantalla: abre la tabla con su cuenta y dibuja (`qgis/dibujar-tramos.py`) | EJ-N9.4 ([U-N9.3](#u-n9-3)) |
| `api` | `GET /api/capa`: lee la vista con la cuenta de consulta y la entrega como GeoJSON | `api/Program.cs`, con el `CapaGeoJson.cs` de EJ-N9.6 compilado por su ruta ([T-N9.4.7](#t-n9-4-7)) |
| `mapa` | Sirve la página, la capa de interop de la costura y el bundle del mapa, y le pasa `/api/capa` a la API | `dist/main.js` de EJ-N4.21; `dist/mapa.js` y `dist/leaflet.css` de EJ-N9.6 |
| `navegador` | Chromium con Playwright, en una red sin salida: cuenta tramos y pedidos, toca un tramo y captura | `pruebas/captura.cjs` |

- **Qué demuestra:** el recorrido entero de un tramo. La aplicación da de alta dos tramos sin dibujo, y la API los deja fuera de la capa y lo avisa. El técnico los dibuja desde QGIS con su propia cuenta, la base firma el cambio y frena la línea que sale de la provincia. La API entrega la capa publicada, el mapa la dibuja sin pedirle nada a otro servidor y, cuando la aplicación da de baja un tramo, el mapa deja de mostrarlo.
- **Precondiciones:**
  - Docker con Compose. Las imágenes, todas con etiqueta fija: `postgis/postgis:18-3.7`, `mcr.microsoft.com/dotnet/sdk:10.0.403`, `node:22-alpine` (por el digest de EJ-N4.21), `qgis/qgis:3.44.16-noble` y `mcr.microsoft.com/playwright:v1.62.1-noble`. Sus digests están en `SALIDA.md`, «Qué se corrió».
  - Los dos bundles construidos, porque el repositorio no guarda los `dist/`. Desde `Integracion/ID-3-Tramo-En-El-Mapa/`, con Node 22:
    ```bash
    cd ../../Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo && npm ci && npm run build
    cd ../../../Complementos/Mapas/EJ-N9.6-Mapa-Tramos/mapa-capa && npm ci && npm run build
    ```
  - Las claves en un archivo **fuera** del repositorio: se copia `.env.example`, por ejemplo a `../../../mapas.env`, y se completan sus cinco claves (`postgres`, la dueña de las tablas, la aplicación, el técnico y la consulta). Ahí van también los puertos (`ID3_PUERTO_API` e `ID3_PUERTO_MAPA`, 8090 y 8091 si no se cambian), el usuario (`ID3_USUARIO`, en Linux `$(id -u):$(id -g)`) y la carpeta donde se baja `playwright-core` (`ID3_MODULOS_NAVEGADOR`). Las claves de la corrida fueron inventadas.
- **Resultado esperado:** antes del técnico, 0 tramos en la capa y en el mapa. Después, 2 tramos firmados por `tramos_tecnico`, y 2 en el mapa sin ningún pedido afuera. Con el fondo, sus teselas cortadas, ninguna llegada y la atribución visible. Tras la baja, 1. `probar.sh` termina con `rc final: 0`.
- **Dónde:** `Integracion/ID-3-Tramo-En-El-Mapa/` del repositorio de guías: `README.md`, `compose.yaml`, `pruebas/probar.sh`, `qgis/dibujar-tramos.py`, `api/Program.cs`, `capturas/` y `SALIDA.md`; revisión `372f648`, corrida del 2026-12-09.

Las órdenes, desde esa carpeta (la corrida pasó los puertos 18080 y 18081 por el archivo de variables):

```bash
docker compose --env-file ../../../mapas.env up -d --build --wait
bash pruebas/probar.sh ../../../mapas.env
docker compose --env-file ../../../mapas.env down -v --rmi local
```

`up` levanta la base, la API y el mapa; QGIS y el navegador están en perfiles y los corre `probar.sh`, uno por paso, con `docker compose run --rm`. `down -v --rmi local` borra los contenedores, las redes, el volumen de la base y la imagen de la API, y la próxima corrida empieza desde cero.

Lo que dio cada paso de `probar.sh` (`SALIDA.md`, «Resultado» y «Salida completa»):

| Paso | Lo que se vio | Captura |
| --- | --- | --- |
| 2 · antes del técnico | La API: `200`, `Content-Type: application/geo+json`, `"features": []` y `X-Tramos-Sin-Dibujo: RN99990020,RN99990030`. El mapa: 0 tramos dibujados, 0 pedidos a otro servidor | `1-antes-del-tecnico.png` |
| 3 · QGIS como técnico | Dibuja las dos líneas: `commitChanges: True`. La falla provocada, abajo | — |
| 4 · la base y la API | Los dos tramos con su línea y `AutorDeLaModificacion` = `tramos_tecnico`; RN99990030 conserva la línea buena. La API: 2 tramos, con las posiciones en `[longitud, latitud]` | — |
| 5 · el mapa | 2 tramos dibujados y 0 pedidos afuera. Con `?fondo=osm`: `pedidos a otro servidor, cortados antes de salir: 12 {"tile.openstreetmap.org":12}`, ninguno llegó, y la atribución «Leaflet \| © OpenStreetMap contributors» visible. Tocar el primer tramo da el acuse de la costura, `TramoActivado` con el `id` y el `codigo` de RN99990020 | `2-despues-del-tecnico.png`, `3-fondo-cortado.png` |
| 6 · la baja | La API trae 1 tramo y el mapa dibuja 1 | `4-con-una-baja.png` |

**La falla provocada.** El técnico lleva la línea de RN99990030 hasta fuera de la provincia. QGIS acepta el cambio en la capa, porque no conoce la regla; la base lo rechaza al guardar:

```text
2 · falla provocada: llevar RN99990030 hasta fuera de la provincia
    QGIS acepta el cambio en la capa: True · commitChanges: False
     ERROR: 1 geometries not changed.
  Provider errors:
         PostGIS error while changing geometry values: ERROR:  el tramo RN99990030 queda fuera de la provincia
    HINT:  La línea tiene que quedar entera dentro del límite de la provincia.
    CONTEXT:  PL/pgSQL function tramos_dentro_de_la_provincia() line 5 at RAISE
```

Se lee así: la regla vive en la base, no en la herramienta, y por eso vale venga el cambio de donde venga ([U-N9.3](#u-n9-3)). Lo que la base no acepta no llega a la API ni al mapa: en el paso 4, RN99990030 tiene todavía la línea del paso 3.

**El largo, de dos formas** (`pruebas/medir.sql`). RN99990020 mide 5.094,5 m con `geography` y 5.095,5 m en la faja 6 (EPSG:5348); RN99990030, 5.691,2 m y 5.692,3 m. El dato se guarda en 4326 y el SRC de medición es ILUSTRATIVO, como en [U-N9.2](#u-n9-2). Las progresivas cargadas dicen 12,5 km y 7,5 km: no coinciden con el dibujo porque las coordenadas del ejemplo son ILUSTRATIVAS, y la corrida no las compara.

Con esto, las dos cláusulas del Anexo B de la apertura quedan así:
- **La 7** (el tramo en el mapa liviano): EJ-N9.I muestra el mapa con la base y la API, sin fondo y con el fondo cortado. El control de tipos se ve en la captura, pero la capa sale sólo con tramos, porque en la base del caso el bacheo todavía no tiene geometría. Ocultar y mostrar un tipo sigue siendo lo de EJ-N9.6 ([T-N9.4.2](#t-n9-4-2)).
- **La 3** (la baja deja de verse en las consultas y en el mapa): tras la baja, la API trae 1 tramo y el mapa dibuja 1. Que la fila sigue en la base lo dice la orden, un `UPDATE` de `DadoDeBaja` y no un `DELETE`; la corrida no volvió a consultar la tabla después de la baja.

**Lo que EJ-N9.I no muestra.**
- **El panel Blazor:** la página la sirve un servidor de Node, con la capa de interop de la costura. El panel y la API del caso son de la integración del sistema, y juntarlos con este mapa es ID-3 (marco de referencia, [§6](#mr-integraciones)): el mismo recorrido sobre el sistema del caso, con el panel con sesión, la baja pedida a la API y el respaldo. Está en `Integracion/ID-3-Tramo-En-El-Mapa/sistema/` del repositorio de guías, con su [`README.md`](../../Integracion/ID-3-Tramo-En-El-Mapa/sistema/README.md) y su `SALIDA.md` (corrida del 2026-12-10): vive dentro de esta carpeta, no la reescribe y no monta ninguno de sus archivos: de EJ-N9.I toma el recorrido.
- **La baja desde la interfaz:** la hace un `UPDATE` con la cuenta de la aplicación (`tramos_app`), el mismo cambio que haría la aplicación, sin pasar por una pantalla.
- **Teselas de verdad:** en ninguna corrida llegó un pedido al servidor de OpenStreetMap. Lo que mandaría el navegador con red sigue SIN VERIFICAR, como en [T-N9.4.6](#t-n9-4-6).
- **Otras piezas del complemento:** el tramo incompleto, el KMZ, el mapa aislado y el mapa sin conexión son de EJ-N9.5, EJ-N9.3 y EJ-N9.10, EJ-N9.7 y EJ-N9.8.
- **La imagen final de un despliegue:** la API corre en la imagen del SDK, para no sumar otra imagen al ejemplo. En la guía de entorno, la imagen final es `aspnet` (EJ-N6.10).
