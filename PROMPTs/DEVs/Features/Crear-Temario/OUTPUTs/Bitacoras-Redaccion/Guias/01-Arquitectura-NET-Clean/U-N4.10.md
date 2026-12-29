<a id="u-n4-10"></a>
## U-N4.10 Integrar un proyecto no .NET por bundle JS: la costura con el mapa del tramo

Marca PPS: complementario<!-- etapa 6: PC:L340; PC:L234 -->

**Qué es.** En [U-N4.6](#u-n4-6) el JavaScript lo escribía uno, dentro del panel, en un archivo de `wwwroot`. El mapa del tramo no se puede escribir así: usa Leaflet, una biblioteca de mapas de JavaScript, y conviene escribirlo en TypeScript, con sus propias dependencias y su propia construcción. Esta unidad enseña a traer ese JavaScript desde otro proyecto: cómo lo produce su construcción, qué tiene que coincidir entre los dos lenguajes, cómo se arma todo con la construcción de .NET y cómo se averigua de qué lado se rompió la unión cuando el clic deja de llegar. A esa unión entre el proyecto de JavaScript y el de .NET la llamamos **costura**. El Plan de Trabajo de la PPS pone el mapa en el 2.º incremento, «2.º y 3.º = Bloques 1 y 2»<!-- etapa 6: PC:L340 -->, con Leaflet «aislado en un componente para poder cambiar a, por ejemplo, MapLibre GL JS»<!-- etapa 6: PC:L234 -->. Qué capa geográfica cruza (GeoJSON, fondo y atribución) es del complemento de Mapas, [U-N9.4](#u-n9-4)<!-- etapa 6 -->: acá cruza un dato mínimo, un tramo como una línea, sin fondo.

**Para quién.** El practicante (perfiles A, B y C) que va a sumar al panel web Blazor Interactive Server (C2) una pieza que viene de otro ecosistema; en el caso, el mapa del tramo, que llega con el Bloque 1 (I6, E3) sobre las porciones E1 y E2. Si viene de React, la mitad de TypeScript le va a resultar conocida; lo nuevo es la frontera con C#. Las siglas son ids del marco de referencia: E1 a E7, los [escenarios](#mr-escenarios)<!-- etapa 6 -->; C1 a C5, los [contextos](#mr-contextos)<!-- etapa 6 --> que cambian la respuesta (C1, el método, tradicional o SDD; C5, el estado de carga del dato); I6, el [incremento](#mr-incrementos)<!-- etapa 6 --> del Bloque 1.

**Qué deja.** Un proyecto TypeScript que emite el mapa y su capa de interop, una biblioteca Razor que los construye y los sirve, y la capacidad de ubicar una falla de la costura con tres instrumentos. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->: EJ-N4.21 construye desde limpio, pasan su batería (7 pruebas) y sus pruebas .NET (6), y el lector ubica en la matriz de [T-N4.10.4](#t-n4-10-4) las cuatro fallas provocadas. El temario pide además el viaje capturado en un navegador (clic en el tramo → acuse en C#): en EJ-N4.21 se midió en dos mitades y después entero, en Chromium, con el panel y con el anfitrión HTML, con dos capturas (`SALIDA.md` §11). La matriz para leer una falla de [T-N4.10.4](#t-n4-10-4) sigue siendo criterio de esta guía: ninguna falla provocada pasó por el navegador.

**Qué hay que saber antes.**
- [U-N4.6](#u-n4-6) (guía 1, «Interop con JavaScript»): el módulo aislado, el import después del primer render y la liberación en `DisposeAsync` ([T-N4.6.1](#t-n4-6-1)).
- [T-N4.4.5](#t-n4-4-5) (guía 1, «Biblioteca de clases Razor»), sólo el concepto: un proyecto con el SDK `Microsoft.NET.Sdk.Razor` que las aplicaciones referencian y cuyos archivos de `wwwroot` se sirven bajo `_content/<nombre>/`.
- JavaScript básico (funciones, `import` y `export`, promesas) y la idea de un tipo en TypeScript. Se dan por sabidos: ninguna unidad del temario los enseña.

**Ejemplo base.** Todas las secciones usan **EJ-N4.21, la costura del mapa** (AC, con `SALIDA.md`).
- **Qué demuestra.** Un proyecto TypeScript (`mapa-tramo/`) que emite dos archivos, el mapa con Leaflet adentro (`dist/mapa.js`) y la capa de interop (`dist/main.js`); una biblioteca Razor (`Tramos.Mapa`) que los construye en su `dotnet build`, los sirve en `_content/Tramos.Mapa/` y los usa desde el componente `MapaTramo`; un panel mínimo con la página `/mapa`; y los instrumentos que ubican una falla: una batería sin navegador, un anfitrión HTML sin .NET y pruebas .NET que despachan la llamada que hizo `main.js`. Con cuatro fallas provocadas, F1 a F4, cada una con su salida.
- **Precondiciones.** Node.js 22 (la versión la pide `package.json`) y el SDK 10.0.403, con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; o Docker con dos imágenes, `node:22-alpine` fijada por digest y `mcr.microsoft.com/dotnet/sdk:10.0.403`, porque ninguna trae las dos herramientas juntas. Red para `npm ci` y el restore de NuGet. Ni base ni API: el ejemplo no consulta datos.
- **Resultado esperado.** El de la corrida del 2026-12-09: el bundle construido y comprobado; la batería, 7 de 7; el anfitrión HTML servido; sin Node, el build se corta con un mensaje que dice qué falta; el build desde limpio registra el bundle como estático en la primera pasada; las pruebas .NET, 6 de 6; la página `/mapa` prerenderizada con 200; y las fallas F1 a F4 con su salida. **Prerenderizar** es la primera pasada de la página: el servidor la arma como HTML y la manda antes de que exista ninguna conexión con el navegador, así que en esa pasada no hay JavaScript ([T-N4.1.1](#t-n4-1-1)).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `aa7a889`.
- **Datos.** El tramo `RN99990040` es el de la historia HC-2 de [`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md); su id y sus tres puntos son ILUSTRATIVOS: el caso no da geometría en esta versión (la geometría es del Bloque 1, I6).
- **Lo que no se corrió.** El comando único con Node y el SDK en la misma máquina, y las fallas provocadas en un navegador: SIN VERIFICAR (`SALIDA.md` §10). El clic en un navegador sí corrió (Leaflet dibujando las líneas, el acuse llegando por el circuito a la página; §11). El **circuito** es la conexión que queda abierta entre el navegador y el servidor en el modo Interactive Server: por ella viajan el clic hacia el C# y el cambio de vuelta a la página. La sostiene **SignalR**, la biblioteca de ASP.NET Core para conexiones abiertas en las dos direcciones ([T-N4.1.1](#t-n4-1-1)).

**Cómo se corre.** Desde la raíz del repositorio de guías se abren dos contenedores, porque ninguna imagen trae Node y el SDK juntos; las órdenes de cada sección se escriben adentro. El orden importa: primero el de Node (deja `dist/` y `build/llamada-hacia-dotnet.json`), después el del SDK (`SALIDA.md`, «Qué se corrió»; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# Node: los apartados 1 a 3 y las fallas F1 (primera mitad) y F4
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  node@sha256:1314fb30ec37592d5845e5a160d522c0e680972aa534549940b8d73bde88481a sh

# .NET: los apartados 4 a 7 y las fallas F1 (segunda mitad), F2 y F3
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

**Temas.** [T-N4.10.1 Bundle y capa de interop](#t-n4-10-1) · [T-N4.10.2 El contrato entre los dos lenguajes](#t-n4-10-2) · [T-N4.10.3 La cadena de construcción](#t-n4-10-3) · [T-N4.10.4 Verificar la costura](#t-n4-10-4)

<a id="t-n4-10-1"></a>
### T-N4.10.1 Bundle y capa de interop

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · C2; E3 (puente a N9, I6) · Ejemplos: EJ-N4.21 (AC, ejemplo base: bundle y comprobaciones, corridos el 2026-12-09; el dibujo en un navegador, también)

#### 1. Resumen ejecutivo

**Qué se aprende.** A separar en dos archivos el JavaScript que llega de otro proyecto: el que dibuja, que no sabe nada de Blazor, y el único que habla con .NET. Y a comprobar sobre los archivos construidos que esa separación se cumple.

**Qué se necesita.** [T-N4.6.1](#t-n4-6-1); Node y el SDK, o las dos imágenes de Docker, de la [apertura](#u-n4-10).

Un mapa de Leaflet no es un archivo que se escribe en `wwwroot`: es código TypeScript que depende de una biblioteca de terceros y que hay que traducir y juntar antes de que el navegador lo cargue. Ese trabajo lo hace otro proyecto, `mapa-tramo/`, con sus herramientas. La pregunta del tema es qué sale de ese proyecto y cómo llega a la página Blazor. La respuesta de EJ-N4.21 son dos artefactos de la misma construcción: el bundle `mapa.js`, que dibuja, y `main.js`, la capa de interop. La sección los arma y muestra las cuatro comprobaciones que corren sobre ellos.

#### 2. Definición

Cinco términos de apoyo. **Node.js** es el entorno que corre JavaScript fuera del navegador; acá se usa sólo para construir, no para servir el panel. **npm** es su gestor de paquetes: instala lo que declara `package.json` y corre sus scripts (`npm run build`, `npm test`). **TypeScript** es JavaScript con tipos que se comprueban antes de correr; el navegador no lo entiende, así que se traduce a JavaScript. Un **empaquetador** (acá, esbuild) junta en un solo archivo el código propio y el de sus dependencias. **Leaflet** es una biblioteca de JavaScript para dibujar mapas: «Leaflet 1.9.4 is the last 1.x release, and npm install leaflet installs it until 2.0.0 is out» (`LF-INS`, abierta el 2026-12-08).

**Si el JavaScript no lo escribo yo sino que viene de otro proyecto que se construye aparte, ¿cómo llega a la app Blazor?**

**Respuesta: como un bundle y su capa de interop: dos archivos que emite la construcción del otro proyecto y que la app recibe ya construidos, desde una biblioteca Razor.**

Resuelve la mezcla de dos mundos en un solo archivo. El **bundle** (`dist/mapa.js`) es un único archivo de JavaScript que trae adentro el código propio y Leaflet; dibuja sobre un elemento de la página y no conoce Blazor ni .NET: recibe una vista y avisa por una función que le pasan, `alActivar`. La **capa de interop** (`dist/main.js`) es el segundo archivo de la misma construcción: importa el bundle, recibe la referencia a .NET y es el único que llama a `invokeMethodAsync`. Así el bundle se puede probar sin .NET y cambiar sin tocar C#; el Plan de Trabajo lo pide «aislado en un componente»<!-- etapa 6: PC:L234 -->. La forma es la que Microsoft describe para una biblioteca: «Consumers of a library and components aren't required to import the related JS» (`MS-JS`, «JavaScript isolation in JavaScript modules»): el panel no importa nada, el componente de la biblioteca lo hace. **Qué no es:**
- El módulo escrito a mano de [T-N4.6.1](#t-n4-6-1): aquel vive en `wwwroot` del panel y no se construye; este viene de otro proyecto, con dependencias, tipos y su propia construcción.
- Una copia de `mapa.js` pegada en `wwwroot` del panel: una copia mantenida a mano deja de ser la salida de su fuente y nadie se entera (criterio de esta guía; [T-N4.10.3](#t-n4-10-3) muestra cómo la copia la hace la construcción).
- Un bundle que también llama a .NET: si `mapa.js` conociera `invokeMethodAsync`, no se podría probar ni abrir sin Blazor.

**¿Qué archivo se ocupa de que el mapa no dependa de quién lo aloja, y cuál del lado de quien lo aloja?**

**Respuesta: el mapa (`mapa.ts` y su núcleo) sólo expone cuatro operaciones planas, `montar`, `render`, `activar` y `destruir`; `main.ts` las adapta a .NET.**

En EJ-N4.21 el mapa se parte en tres piezas de fuente: `tramos.ts`, el núcleo, que guarda una instancia por elemento, compara la versión de la vista y arma el acuse, sin dibujar; `dibujo-leaflet.ts`, que dibuja cada tramo como una línea con Leaflet; y `mapa.ts`, que los une y es la entrada del bundle. El núcleo no dibuja porque Leaflet necesita un navegador, y así la batería de [T-N4.10.4](#t-n4-10-4) lo prueba con un dibujo doble. `main.ts` es la entrada de la capa de interop y se traduce **sin empaquetar**: conserva su `import "./mapa.js"`, y el navegador lo resuelve en la misma carpeta. **Qué no es:** una «superficie» con todo lo que el código interno exporta: cada entrada exporta sólo las cuatro operaciones (criterio de esta guía: lo que se exporta es lo que otro va a llamar).

```mermaid
flowchart LR
  subgraph P["mapa-tramo/ (TypeScript, se construye con npm)"]
    N["tramos.ts<br/>núcleo: instancias, versión, acuse"] --> M["mapa.ts"]
    L["dibujo-leaflet.ts<br/>Leaflet: una línea por tramo"] --> M
    M -->|esbuild --bundle| B["dist/mapa.js<br/>(con Leaflet adentro)"]
    I["main.ts"] -->|esbuild sin --bundle| J["dist/main.js<br/>import ./mapa.js"]
  end
  J -->|invokeMethodAsync| R["Biblioteca Razor Tramos.Mapa<br/>MapaTramo.razor"]
  R --> W["Panel: /mapa"]
```

El artefacto de esta sección son los dos archivos de `dist/` y sus comprobaciones. Lo que tiene que coincidir entre lo que manda `main.js` y lo que espera C# es la pregunta de [T-N4.10.2](#t-n4-10-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El tramo dado de alta se puede ver como una línea en el panel; en EJ-N4.21, `RN99990040` con puntos ILUSTRATIVOS | C2: sólo el panel web Interactive Server; C4 no cambia el dibujo |
| E2 | La misma costura sirve para ubicar un bacheo sobre su tramo; el ejemplo no lo dibuja | C5: el contrato admite un tramo sin código (`codigo` en `null`), y en un navegador se dibuja igual y su acuse llega ([T-N4.10.2](#t-n4-10-2)) |
| E3 | Es el paso previo del mapa del Bloque 1: en I6 el orden es U-N9.3 → [U-N4.6](#u-n4-6) → U-N4.10 → [U-N9.4](#u-n9-4)<!-- etapa 6 -->, que suma la capa, el fondo y la atribución | C3: Bloques 1 y 2, fuera del compromiso |
| E4 | La construcción en otra computadora necesita Node además del SDK: lo trata [T-N4.10.3](#t-n4-10-3) | Con las versiones fijas de la apertura |
| E5 | La guía 7 usa la misma forma, con Leaflet dentro del contenido Blazor WebAssembly de la app ([T-N9.5.2](#t-n9-5-2)<!-- etapa 6 -->) | C2: allí no hay circuito; lo que cambia en la liberación no se midió en este ejemplo: SIN VERIFICAR |
| E6, E7 | No aplica: la revisión en oficina y el paso del problema a la lista no deciden cómo llega un JavaScript a la página | — |

En C1 no hay diferencia de contenido: con B o con C los dos archivos son los mismos. Con C, criterio de esta guía: la especificación nombra los dos artefactos y prohíbe que el bundle llame a .NET, y la tarea no se da por cumplida sin las comprobaciones de la parte 4.

#### 4. Ejemplos concretos

**EJ-N4.21** (ver la apertura del capítulo). Esta sección usa el proyecto `mapa-tramo/` y el paso 1 de `SALIDA.md`. Los cuatro archivos se escriben a mano; el contrato (`contrato.ts`) está en [T-N4.10.2](#t-n4-10-2).

El núcleo, que no dibuja:

```typescript
// mapa-tramo/src/tramos.ts
// El núcleo del mapa: guarda una instancia por contenedor, compara la versión de la vista y arma el acuse.
// No dibuja: le pide el dibujo a un Dibujante. En el bundle es Leaflet (dibujo-leaflet.ts); en la batería, un doble.
import {
  VERSION_DEL_CONTRATO,
  type AcuseDeActivacion,
  type OpcionesDeMontaje,
  type TramoEnMapaDto,
  type VistaDto,
} from "./contrato.js";

export interface Lienzo {
  /** Dibuja la vista entera (borra lo anterior) y avisa con `alTocar` cuando tocan un tramo. */
  dibujar(tramos: readonly TramoEnMapaDto[], alTocar: (id: string) => void): void;
  destruir(): void;
}

export interface Dibujante {
  crear(contenedor: HTMLElement): Lienzo;
}

interface Instancia {
  opciones: OpcionesDeMontaje;
  lienzo: Lienzo;
  vista: VistaDto | null;
}

export function crearMapa(dibujante: Dibujante) {
  // Indexadas por contenedor: quien usa el mapa nunca sostiene la instancia.
  const instancias = new WeakMap<HTMLElement, Instancia>();

  function montar(contenedor: HTMLElement, opciones: OpcionesDeMontaje = {}): void {
    destruir(contenedor); // montar dos veces el mismo contenedor deja una sola instancia
    instancias.set(contenedor, { opciones, lienzo: dibujante.crear(contenedor), vista: null });
  }

  function render(contenedor: HTMLElement, vista: VistaDto): void {
    if (vista.version !== VERSION_DEL_CONTRATO) {
      throw new Error(
        `Contrato del mapa: la vista trae la versión ${vista.version} y este bundle entiende la ${VERSION_DEL_CONTRATO}.`,
      );
    }
    const instancia = instancias.get(contenedor);
    if (!instancia) return;
    instancia.vista = vista;
    instancia.lienzo.dibujar(vista.tramos, (id) => activar(contenedor, id));
  }

  function activar(contenedor: HTMLElement, id: string): void {
    const instancia = instancias.get(contenedor);
    if (!instancia) return;
    const tramo = instancia.vista?.tramos.find((t) => t.id === id);
    const acuse: AcuseDeActivacion = {
      tipo: "tramo-activado",
      version: VERSION_DEL_CONTRATO,
      id,
      codigo: tramo?.codigo ?? null,
      momento: new Date().toISOString(),
    };
    instancia.opciones.alActivar?.(acuse);
  }

  function destruir(contenedor: HTMLElement): void {
    const instancia = instancias.get(contenedor);
    if (!instancia) return;
    instancia.lienzo.destruir();
    instancias.delete(contenedor);
  }

  return { montar, render, activar, destruir };
}
```

Un `WeakMap` es un diccionario cuya clave es un objeto, acá el elemento de la página: cuando el elemento desaparece, la entrada se puede recolectar. Por eso C# nunca guarda «el mapa»: guarda el elemento, y cada operación lo recibe.

El dibujo con Leaflet, sin capa de teselas (las imágenes del fondo), para que el mapa no le pida nada a la red:

```typescript
// mapa-tramo/src/dibujo-leaflet.ts
// El dibujo con Leaflet: cada tramo es una línea, y tocarla avisa al núcleo.
// Sin capa de teselas: el mapa no le pide nada a la red. El fondo y la atribución se suman en otro capítulo.
import { latLngBounds, map, polyline, type LatLngTuple, type Polyline } from "leaflet";
import type { Dibujante } from "./tramos.js";

export const dibujanteLeaflet: Dibujante = {
  crear(contenedor) {
    const mapa = map(contenedor);
    let lineas: Polyline[] = [];

    return {
      dibujar(tramos, alTocar) {
        for (const linea of lineas) linea.remove(); // la vista llega entera: se borra lo anterior
        lineas = tramos.map((tramo) => {
          const linea = polyline(
            tramo.puntos.map((p): LatLngTuple => [p.latitud, p.longitud]),
            { weight: 6 },
          );
          linea.on("click", () => alTocar(tramo.id));
          return linea.addTo(mapa);
        });
        const todos = tramos.flatMap((t) => t.puntos.map((p): LatLngTuple => [p.latitud, p.longitud]));
        if (todos.length > 0) mapa.fitBounds(latLngBounds(todos), { padding: [16, 16] });
      },
      destruir() {
        mapa.remove();
      },
    };
  },
};
```

La entrada del bundle:

```typescript
// mapa-tramo/src/mapa.ts
// La entrada del bundle (dist/mapa.js). Dibuja con Leaflet, que va empaquetado adentro,
// y no sabe nada de Blazor ni de .NET: exporta sólo las cuatro operaciones del contrato.
import { dibujanteLeaflet } from "./dibujo-leaflet.js";
import { crearMapa } from "./tramos.js";

export const { montar, render, activar, destruir } = crearMapa(dibujanteLeaflet);
```

La capa de interop:

```typescript
// mapa-tramo/src/main.ts
// La capa de interop (dist/main.js): el único archivo que conoce invokeMethodAsync.
// Se transpila sin empaquetar: conserva el import de ./mapa.js, que el navegador resuelve
// en la misma carpeta que este archivo (_content/Tramos.Mapa/js/).
import { activar, destruir, montar as montarMapa, render } from "./mapa.js";

/** La referencia .NET, tipada por su forma: no importa nada de Blazor, y el anfitrión HTML le pasa un doble. */
export interface ReferenciaDotNet {
  invokeMethodAsync(metodo: string, ...args: unknown[]): Promise<unknown>;
}

// "TramoActivado" es el mismo literal que [JSInvokable] en la biblioteca Razor (Contrato.AlActivar).
// Ningún compilador lo compara: si difieren, el acuse deja de llegar a la página.
export function montar(contenedor: HTMLElement, referencia: ReferenciaDotNet, metodo = "TramoActivado"): void {
  montarMapa(contenedor, {
    alActivar: (acuse) => {
      referencia.invokeMethodAsync(metodo, acuse).catch((error: unknown) => {
        // Si .NET rechaza la llamada (circuito cerrado, método inexistente), queda en la consola.
        console.warn("El acuse no llegó a .NET:", error);
      });
    },
  });
}

export { activar, destruir, render };
```

`ReferenciaDotNet` describe la referencia por su forma (un objeto con `invokeMethodAsync`) y no importa nada de Blazor: por eso el anfitrión HTML y la batería pueden pasarle un doble.

**La construcción y sus comprobaciones** (extracto de `SALIDA.md`, paso 1, en el contenedor de Node). El script `build` de `package.json` ([T-N4.10.3](#t-n4-10-3)) comprueba los tipos, empaqueta `mapa.ts` con Leaflet y traduce `main.ts` sin empaquetar:

```text
$ npm ci --no-fund --no-audit
added 11 packages in 682ms
$ npm run build
> tsc --noEmit && esbuild src/mapa.ts --bundle --format=esm --outfile=dist/mapa.js && esbuild src/main.ts --format=esm --outfile=dist/main.js && esbuild node_modules/leaflet/dist/leaflet.css --outfile=dist/leaflet.css
  dist/mapa.js  382.1kb
  dist/main.js  408b
  dist/leaflet.css  12.7kb
[código de salida 0]
$ grep -c 'from "./mapa.js"' dist/main.js
1
$ grep -c -e 'fetch(' -e XMLHttpRequest -e WebSocket -e localStorage -e sessionStorage src/mapa.ts src/tramos.ts src/dibujo-leaflet.ts
src/mapa.ts:0
src/tramos.ts:0
src/dibujo-leaflet.ts:0
$ grep -o 'tile.openstreetmap[^"]*' dist/mapa.js | head -3; grep -c 'tileLayer\|TileLayer' dist/mapa.js
18
```

Se leen así. `main.js` pesa 408 bytes y `mapa.js` 382 KB: Leaflet está en el segundo y no en el primero. `main.js` importa `./mapa.js` una sola vez: no duplica el bundle. El código propio no usa red ni almacenamiento. El bundle no trae ninguna URL de teselas de OpenStreetMap; las 18 líneas que nombran `TileLayer` son del código de Leaflet, que el mapa no usa. Esta última comprobación no alcanza sola: un `fetch` armado con una URL concatenada no la hace fallar; la compuerta del fondo, que entra sólo por una opción de montaje, es de EJ-N9.6 ([U-N9.4](#u-n9-4)<!-- etapa 6 -->).

**En un navegador** (Chromium, con la imagen de Playwright; `SALIDA.md` §11), Leaflet dibuja las dos líneas del fixture y tocar cada una dispara `alActivar`: el anfitrión HTML anota lo que recibiría .NET.

```text
== El anfitrión HTML: http://localhost:8080/anfitrion-html/
  la página respondió 200
  Leaflet dibujó 2 líneas en #mapa
  clic en la línea 1, en (502, 195): el medio del trazo
  clic en la línea 2, en (515, 343): el medio del trazo
  lo que anotó el doble de la referencia .NET (#recibido):
    TramoActivado [{"tipo":"tramo-activado","version":1,"id":"6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31","codigo":"RN99990040","momento":"2026-12-09T13:37:44.495Z"}]
    TramoActivado [{"tipo":"tramo-activado","version":1,"id":"b3e8d5a1-7c2f-4e90-8b16-5a4d3c2e1f07","codigo":null,"momento":"2026-12-09T13:37:44.531Z"}]
```

El núcleo, además, se prueba sin navegador con un dibujo doble ([T-N4.10.4](#t-n4-10-4)).

#### 5. Preguntas guía

- ¿Qué archivo de tu proyecto conoce `invokeMethodAsync`? Si hay más de uno, ¿cómo probás el mapa sin .NET?
  *Pista:* [T-N4.10.1, parte 2](#t-n4-10-1), la primera pregunta y su «Qué no es»; la batería, en [T-N4.10.4, parte 2](#t-n4-10-4).
- Te pasan un `mapa.js` que llama a `DotNet.invokeMethodAsync` desde el manejador del clic: ¿qué separás, y qué comprobación de la parte 4 te dice que quedó bien separado?
  *Pista:* [T-N4.10.1, parte 2](#t-n4-10-1), la segunda pregunta; en la parte 4, las órdenes del paso 1 y «Se leen así».
- ¿Por qué `main.js` se traduce sin empaquetar, y qué pasaría con el tamaño y con las instancias si trajera Leaflet adentro?
  *Pista:* [T-N4.10.1, parte 2](#t-n4-10-1), el párrafo de `main.ts` en la segunda pregunta; en la parte 4, «Se leen así» y el `WeakMap` de `tramos.ts`.
- ¿Cuándo no aplica? Cuando el JavaScript es corto, propio y sin dependencias, como el de [T-N4.6.1](#t-n4-6-1): un módulo en `wwwroot` alcanza, y montar otro proyecto con su construcción es costo sin ganancia.
  *Pista:* [T-N4.6.1](#t-n4-6-1), y el primer «Qué no es» de [T-N4.10.1, parte 2](#t-n4-10-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `mapa.js` copiado a mano en `wwwroot/js/` del panel | `mapa.js` sale de `npm run build` y la biblioteca lo copia en su construcción ([T-N4.10.3](#t-n4-10-3)) |
| El manejador del clic de Leaflet llama a `invokeMethodAsync` | El bundle llama a `alActivar(acuse)`; sólo `main.js` habla con .NET |
| `export * from "./tramos.js"` | Cada entrada exporta sólo `montar`, `render`, `activar` y `destruir` |
| `document.getElementById("mapa")` adentro del bundle | El bundle recibe el elemento en cada operación |

**Antipatrones.** El mismo bundle construido por dos proyectos distintos (el panel y la biblioteca): dos salidas que nadie garantiza iguales. Una URL de un tercero escrita en el bundle. «Compila, entonces anda»: los tipos de TypeScript no ven el lado C#.

**Puntos clave.**
- Dos artefactos de una misma construcción: el bundle dibuja; la capa de interop es la única que habla con .NET.
- El núcleo separado del dibujo permite probar el mapa sin navegador.
- Las comprobaciones corren sobre `dist/`, lo que de verdad se sirve, no sobre la fuente.

#### 7. Anexo

Ficha de los artefactos de un proyecto de bundle (sin archivo propio en la guía):

| Campo | Pregunta que lo completa | En EJ-N4.21 |
| --- | --- | --- |
| Entrada del bundle | ¿Qué archivo exporta las operaciones del contrato, y nada más? | `src/mapa.ts` → `dist/mapa.js` |
| Entrada de la capa de interop | ¿Qué archivo es el único que recibe la referencia .NET? | `src/main.ts` → `dist/main.js` |
| Dependencias de ejecución | ¿Qué biblioteca viaja dentro del bundle, con qué versión exacta? | `leaflet` 1.9.4 |
| Frontera hacia afuera | ¿Pide algo a la red o al almacenamiento? ¿Con qué comprobación lo sabés? | No; `grep -c` sobre `src/` |
| Superficie | ¿Qué exporta cada artefacto? | `montar`, `render`, `activar`, `destruir` |

**Lista de verificación.**
- [ ] `grep -c 'from "./mapa.js"' dist/main.js` da 1, y `main.js` no nombra la biblioteca de terceros.
- [ ] Ningún archivo del bundle llama a `invokeMethodAsync`.
- [ ] El bundle recibe el elemento en cada operación; montar dos veces deja una sola instancia.
- [ ] El código propio no usa red ni almacenamiento, o lo declara.
- [ ] El dibujo en un navegador está capturado o declarado SIN VERIFICAR.

**Fuentes.**
- Microsoft Learn, *Call JavaScript functions from .NET methods in ASP.NET Core Blazor* (`MS-JS`), https://learn.microsoft.com/en-us/aspnet/core/blazor/javascript-interoperability/call-javascript-from-dotnet?view=aspnetcore-10.0 (consultada el 2026-12-09), «JavaScript isolation in JavaScript modules».
- Leaflet, *Download / Install* (`LF-INS`), https://leafletjs.com/install.html (consultada el 2026-12-08).
- `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/SALIDA.md` del repositorio de guías, paso 1 (corrida del 2026-12-09, `node:22-alpine` con Node 22.23.5).

<a id="t-n4-10-2"></a>
### T-N4.10.2 El contrato entre los dos lenguajes

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · C2, C5 · Ejemplos: EJ-N4.21 (AC, ejemplo base: pruebas .NET, falla F1 y falla F3, corridas el 2026-12-09; el viaje en un navegador, también)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué tiene que coincidir entre TypeScript y C# para que el clic sobre un tramo llegue a la página, cómo se escribe esa coincidencia en dos archivos hermanos y qué componente Razor sostiene los dos lados durante la vida de la página.

**Qué se necesita.** [T-N4.10.1](#t-n4-10-1) y [T-N4.6.1](#t-n4-6-1) (el ciclo de vida del import y de la liberación).

C# y TypeScript no se compilan uno contra el otro. Cada lado puede compilar sin errores y el clic no llegar nunca. Lo que cruza la frontera es JSON: la vista que C# manda para dibujar y el acuse que vuelve cuando la persona toca el tramo. Esta sección escribe ese contrato dos veces, una por lenguaje, le pone un número de versión que los dos lados comparan, y muestra con una falla provocada lo que pasa cuando un solo literal no coincide.

#### 2. Definición

Dos términos de apoyo. **`DotNetObjectReference`** es la envoltura de un objeto .NET que se le pasa a JavaScript para que pueda llamar sus métodos marcados con `[JSInvokable]`; en el JSON viaja como `{"__dotNetObject":1}` (medido en las pruebas de la parte 4). El **acuse** es el mensaje que vuelve de JavaScript cuando la persona toca un tramo: qué tramo, con qué versión del contrato y cuándo.

**¿Qué tiene que coincidir entre C# y TypeScript para que el clic sobre un tramo llegue a la página, si ningún compilador lo comprueba?**

**Respuesta: el contrato: los tipos de la vista y del acuse, declarados una vez en cada lenguaje (`contrato.ts` y `Contrato.cs`), con un número de versión que los dos lados comparan y el nombre literal del método por el que JavaScript llama a C#.**

Resuelve la falla silenciosa. Cinco cosas tienen que coincidir y ninguna la verifica un compilador:
- **Los nombres de los campos.** En C# van en PascalCase (`Latitud`, `Codigo`) y en TypeScript en camelCase (`latitud`, `codigo`). La serialización de la interop los traduce: en las pruebas, la vista sale de C# como `{"tramos":[{"id":…,"codigo":"RN99990040","puntos":[{"latitud":-38.9516,…}]}],"version":1}`, y el acuse en camelCase entra al registro `AcuseDeActivacion` de C#.
- **La ausencia.** Un campo que C# puede mandar nulo (`string? Codigo`) se declara `codigo: string | null` en TypeScript, no `codigo?: string`: el campo siempre está, y la falta del dato se dice con `null`. Lo que se midió es otra cosa: si `activar` recibe un id que la vista no trae, arma igual un acuse, con `codigo` en `null` (la prueba «un tramo que la vista no trae», parte 4 de [T-N4.10.4](#t-n4-10-4)). Un tramo de la vista con `codigo` en `null` (C5, dato parcial) también se midió: el fixture trae uno, C# lo manda con `"codigo":null` (la vista sigue igual al fixture en las pruebas .NET), y en un navegador se dibuja y vuelve con su acuse: «Llegó el acuse: tocaste el tramo (sin código).» (`SALIDA.md` §11).
- **La versión.** `VERSION_DEL_CONTRATO = 1` y `Contrato.Version = 1`. El bundle rechaza una vista con otra versión, y el componente rechaza un acuse con otra versión: medido en las dos pruebas «otra versión del contrato».
- **El nombre del método.** `metodo = "TramoActivado"` en `main.ts` y `[JSInvokable(Contrato.AlActivar)]` en C#, con `AlActivar = "TramoActivado"`. JavaScript llama por ese texto, no por el nombre del método C# (`RecibirAcuse`).
- **La ruta del módulo.** `./_content/Tramos.Mapa/js/main.js`, que sale del nombre del paquete de la biblioteca. La forma la da la fuente oficial: «`./_content/{PACKAGE ID}/{SCRIPT PATH AND FILE NAME (.js)}`» (`MS-JS`).

**Qué no es:** un tipo generado de un lado al otro (un `.d.ts` producido desde C#, o clases C# generadas desde TypeScript): ataría las dos herramientas de construcción, y el ejemplo no lo usa. Tampoco es un tercer archivo «de referencia» al lado de los dos: serían tres declaraciones que divergen sin que nada falle (criterio de esta guía). Lo que se usa es una regla de trabajo: los dos archivos cambian en el mismo commit, y lo que confirma que coinciden es la ejecución ([T-N4.10.4](#t-n4-10-4)).

**¿Qué pieza del lado .NET le presta un lugar al mapa en la página y se ocupa de abrirlo, alimentarlo y cerrarlo?**

**Respuesta: un componente envoltorio de la biblioteca, `MapaTramo.razor`, que importa `main.js` después del primer render, le pasa el elemento y una `DotNetObjectReference`, le manda la vista, recibe el acuse con `[JSInvokable]` y en `DisposeAsync` destruye el mapa, libera el módulo y suelta la referencia.**

Es el ciclo de [T-N4.6.1](#t-n4-6-1) con dos pasos más: la referencia .NET, que JavaScript usa para llamar de vuelta, y la vista, que se manda entera cada vez que cambia. Las dos reglas del ciclo vienen de la fuente oficial: «During prerendering, calling into JavaScript (JS) isn't possible» (`MS-JS`), así que el import va en `OnAfterRenderAsync`; y «JS interop calls can't be issued after Blazor's SignalR circuit is disconnected» (`MS-JS`), así que `DisposeAsync` atrapa `JSDisconnectedException`. El orden de la liberación importa: primero `destruir` y la liberación del módulo, dentro del `try`; después, siempre, `referencia.Dispose()`, fuera del `try`, para que JavaScript no pueda volver a llamar a un componente descartado (medido: después de descartar, la llamada de JavaScript da «There is no tracked object with id '1'»). **Qué no es:** la página del panel: `MapaTramo` no sabe para qué se usa el acuse; lo entrega por un `EventCallback` (`AlActivarTramo`), y la página decide.

```mermaid
sequenceDiagram
  participant P as Página /mapa (C#)
  participant C as MapaTramo (biblioteca)
  participant J as main.js
  participant B as mapa.js (Leaflet)
  C->>J: import("./_content/Tramos.Mapa/js/main.js") tras el primer render
  C->>J: montar(elemento, DotNetObjectReference)
  C->>J: render(elemento, vista)
  J->>B: montar / render
  B-->>J: alActivar(acuse) al tocar la línea
  J->>C: invokeMethodAsync("TramoActivado", acuse)
  C->>C: compara la versión
  C->>P: AlActivarTramo(acuse)
```

El artefacto de esta sección son los dos archivos del contrato y el envoltorio. Cómo se construye y se entrega todo con un comando es la pregunta de [T-N4.10.3](#t-n4-10-3).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Tocar el tramo `RN99990040` devuelve a C# su id y su código | C2: el acuse viaja por el circuito del panel Interactive Server |
| E2 | La forma del contrato (vista entera, acuse plano) sirve igual para un bacheo; el ejemplo no lo implementa | — |
| E3 | La capa GeoJSON de [T-N9.4.6](#t-n9-4-6)<!-- etapa 6 --> y [T-N9.4.7](#t-n9-4-7)<!-- etapa 6 --> se monta sobre este contrato: allí cambia **qué** cruza; acá, **cómo** | C3: Bloques 1 y 2 |
| E4 | El contrato no depende de la computadora: viaja con el repositorio | — |
| E5 | Mismo contrato en el contenido WebAssembly de la guía 7 ([T-N9.5.2](#t-n9-5-2)<!-- etapa 6 -->) | C2: sin circuito; no medido aquí, SIN VERIFICAR |
| E6, E7 | No aplica: no deciden qué cruza entre C# y JavaScript | — |

C5 entra por la ausencia: el contrato deja que un tramo con datos parciales llegue con `codigo` en `null`, y se dibuja igual (`SALIDA.md` §11). En C1, con B la historia que lo pide es, por ejemplo, «como analista quiero tocar un tramo y ver su ficha» (ILUSTRATIVO: el caso no la trae en esta versión); con C, el contrato de esta sección entra a la especificación y no se da por bueno sin el viaje de [T-N4.10.4](#t-n4-10-4) (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N4.21** (ver la apertura del capítulo). Esta sección usa los dos archivos del contrato, el envoltorio, la página del panel y los pasos 6, 7 y 8 (F1 y F3) de `SALIDA.md`. Todo se escribe a mano.

El contrato, lado TypeScript:

```typescript
// mapa-tramo/src/contrato.ts
// El contrato del lado de TypeScript. Su hermano es Contrato.cs, en la biblioteca Razor (Tramos.Mapa).
// Ninguno importa al otro ni se genera del otro: si uno cambia, el otro cambia en el mismo commit.
// Ningún compilador compara los dos lados: los comparan, al correr, la batería (npm test) y la prueba del viaje (dotnet test).

/** La versión del contrato. Viaja en la vista y en el acuse, y cada lado la compara con la suya. */
export const VERSION_DEL_CONTRATO = 1;

export interface PuntoDto {
  latitud: number;
  longitud: number;
}

/** Un tramo, dibujado como una línea y sin fondo. `codigo` llega null si el tramo vino incompleto. */
export interface TramoEnMapaDto {
  id: string;
  codigo: string | null;
  puntos: PuntoDto[];
}

/** Lo que .NET manda para dibujar: la vista entera, cada vez. */
export interface VistaDto {
  version: number;
  tramos: TramoEnMapaDto[];
}

/** Lo que vuelve a .NET cuando la persona toca un tramo. */
export interface AcuseDeActivacion {
  tipo: "tramo-activado";
  version: number;
  id: string;
  codigo: string | null; // null también si la vista no traía ese tramo
  momento: string; // ISO 8601, con la hora del navegador
}

export interface OpcionesDeMontaje {
  alActivar?: (acuse: AcuseDeActivacion) => void;
}
```

El contrato, lado C#, en la biblioteca `src/EJ-N4.21.Tramos.Mapa/`:

```csharp
// src/EJ-N4.21.Tramos.Mapa/Contrato.cs
namespace Tramos.Mapa;

// El contrato del lado de .NET. Su hermano es mapa-tramo/src/contrato.ts.
// Ninguno importa al otro ni se genera del otro: si uno cambia, el otro cambia en el mismo commit.
// Los nombres van en PascalCase acá y en camelCase allá: la serialización de la interop los traduce.

public static class Contrato
{
    /// <summary>La versión del contrato. Viaja en la vista y en el acuse, y cada lado la compara con la suya.</summary>
    public const int Version = 1;

    /// <summary>El nombre con que main.js llama a .NET. Es el mismo literal que el valor por omisión de «metodo» en main.ts.</summary>
    public const string AlActivar = "TramoActivado";

    public const string TipoTramoActivado = "tramo-activado";
}

public sealed record PuntoDto(double Latitud, double Longitud);

/// <summary>Un tramo, dibujado como una línea y sin fondo. Codigo es null si el tramo vino incompleto.</summary>
public sealed record TramoEnMapaDto(Guid Id, string? Codigo, IReadOnlyList<PuntoDto> Puntos);

/// <summary>Lo que .NET manda para dibujar: la vista entera, cada vez.</summary>
public sealed record VistaDto(IReadOnlyList<TramoEnMapaDto> Tramos)
{
    public int Version { get; init; } = Contrato.Version;
}

/// <summary>Lo que vuelve de JavaScript cuando la persona toca un tramo. Momento es la hora del navegador, en ISO 8601.</summary>
public sealed record AcuseDeActivacion(string Tipo, int Version, Guid Id, string? Codigo, string Momento);
```

El envoltorio, con su hoja aislada (Leaflet ocupa el contenedor, pero no le da alto) y sus `@using`:

```razor
@* src/EJ-N4.21.Tramos.Mapa/MapaTramo.razor *@
@implements IAsyncDisposable
@inject IJSRuntime JS

@* El envoltorio no dibuja nada: le presta un elemento al mapa y sostiene el ciclo de vida de los dos lados. *@
<div @ref="contenedor" class="mapa-tramo" role="region" aria-label="Mapa del tramo"></div>

@code {
    // La ruta sale del PackageId de esta biblioteca (Tramos.Mapa): si cambia el PackageId, cambia la ruta.
    private const string RutaDelModulo = "./_content/Tramos.Mapa/js/main.js";

    private ElementReference contenedor;
    private IJSObjectReference? modulo;
    private DotNetObjectReference<MapaTramo>? referencia;
    private VistaDto? vistaDibujada;

    [Parameter, EditorRequired] public VistaDto Vista { get; set; } = default!;

    [Parameter] public EventCallback<AcuseDeActivacion> AlActivarTramo { get; set; }

    protected override async Task OnAfterRenderAsync(bool primeraVez)
    {
        if (primeraVez)
        {
            // Recién acá hay navegador: en el prerender, la página se arma en el servidor y no hay JavaScript.
            modulo = await JS.InvokeAsync<IJSObjectReference>("import", RutaDelModulo);
            referencia = DotNetObjectReference.Create(this);
            await modulo.InvokeVoidAsync("montar", contenedor, referencia);
        }

        if (modulo is not null && !ReferenceEquals(Vista, vistaDibujada))
        {
            await modulo.InvokeVoidAsync("render", contenedor, Vista);
            vistaDibujada = Vista;
        }
    }

    // main.js llama a este método por el nombre del atributo, no por el del método.
    [JSInvokable(Contrato.AlActivar)]
    public async Task RecibirAcuse(AcuseDeActivacion acuse)
    {
        if (acuse.Version != Contrato.Version)
        {
            throw new InvalidOperationException(
                $"Contrato del mapa: el acuse trae la versión {acuse.Version} y esta biblioteca entiende la {Contrato.Version}.");
        }

        await AlActivarTramo.InvokeAsync(acuse);
    }

    public async ValueTask DisposeAsync()
    {
        if (modulo is not null)
        {
            try
            {
                await modulo.InvokeVoidAsync("destruir", contenedor);
                await modulo.DisposeAsync();
            }
            catch (JSDisconnectedException)
            {
                // El circuito ya se cerró: del otro lado no queda navegador al que pedirle nada.
            }
        }

        // Siempre, aunque el circuito esté cerrado: deja de retener este componente para JavaScript.
        referencia?.Dispose();
    }
}
```

```css
/* src/EJ-N4.21.Tramos.Mapa/MapaTramo.razor.css */
/* El mapa necesita alto: Leaflet ocupa el contenedor y no le da tamaño. */
.mapa-tramo {
    height: 20rem;
    border: 1px solid #c8c8c8;
}
```

```razor
@* src/EJ-N4.21.Tramos.Mapa/_Imports.razor *@
@using Microsoft.AspNetCore.Components.Web
@using Microsoft.JSInterop
```

`ReferenceEquals(Vista, vistaDibujada)` hace que la vista se mande sólo cuando la página pasa otra: la vista se reemplaza entera, nunca se modifica en partes.

La página del panel, en `src/EJ-N4.21.Tramos.Panel/` (un panel creado con la plantilla `blazor`, que referencia la biblioteca y suma `@using Tramos.Mapa` a `Components/_Imports.razor`):

```razor
@* src/EJ-N4.21.Tramos.Panel/Components/Pages/Mapa.razor *@
@page "/mapa"
@rendermode InteractiveServer
@using System.Text.Json

<PageTitle>Mapa del tramo</PageTitle>

<h1>Mapa del tramo</h1>
<p>Tocá la línea del tramo: el mapa (JavaScript) avisa a esta página (C#), y la página muestra el acuse.</p>

<MapaTramo Vista="vista" AlActivarTramo="Registrar" />

<p id="acuse">@mensaje</p>

@* El viaje: la vista que salió de C# y el acuse que volvió. Es la forma del fixture del proyecto del bundle. *@
<pre id="viaje">@viaje</pre>

@code {
    // Dos tramos ILUSTRATIVOS, los mismos de mapa-tramo/fixture/viaje.json; el segundo llegó sin código.
    private readonly VistaDto vista = new([
        new TramoEnMapaDto(
            Guid.Parse("6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31"),
            "RN99990040",
            [new(-38.9516, -68.0591), new(-38.9475, -68.042), new(-38.9433, -68.0287)]),
        new TramoEnMapaDto(
            Guid.Parse("b3e8d5a1-7c2f-4e90-8b16-5a4d3c2e1f07"),
            null,
            [new(-38.9601, -68.0552), new(-38.9574, -68.0405), new(-38.9549, -68.0302)])
    ]);

    private string mensaje = "Todavía no tocaste ningún tramo.";
    private string viaje = "";

    // Las mismas convenciones que la interop: nombres en camelCase.
    private static readonly JsonSerializerOptions Web = new(JsonSerializerDefaults.Web) { WriteIndented = true };

    private void Registrar(AcuseDeActivacion acuse)
    {
        mensaje = $"Llegó el acuse: tocaste el tramo {acuse.Codigo ?? "(sin código)"}.";
        viaje = JsonSerializer.Serialize(new { vista, acuse }, Web);
    }
}
```

En `Components/App.razor` del panel se suma una línea al `<head>`, para la hoja de Leaflet que sirve la biblioteca:

```razor
<link rel="stylesheet" href="@Assets["_content/Tramos.Mapa/css/leaflet.css"]" />
```

**Lo que dicen las pruebas .NET** (extracto de `SALIDA.md`, paso 6; cómo se arman, en [T-N4.10.4](#t-n4-10-4)). La orden, en el contenedor del SDK: `dotnet test EJ-N4.21-Costura-Mapa.slnx --no-build --logger "console;verbosity=detailed"`. La vista sale de C# en camelCase y la referencia viaja como `__dotNetObject`: eso lo produce la serialización real de .NET. El elemento como `__internalId` lo pone, en estas pruebas, el convertidor del propio doble, para imitar al panel (el doble, en [T-N4.10.4](#t-n4-10-4)); en el panel se midió aparte, en un navegador, y es la misma forma (abajo). La llamada que hizo `main.js` llega al `EventCallback`; un acuse con otra versión no llega:

```text
  JS ← import(["./_content/Tramos.Mapa/js/main.js"])
  JS ← modulo.montar([{"__internalId":"79fb05cc-…"},{"__dotNetObject":1}])
  JS ← modulo.render([{"__internalId":"79fb05cc-…"},{"tramos":[{"id":"6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31","codigo":"RN99990040","puntos":[{"latitud":-38.9516,"longitud":-68.0591},…]}],"version":1}])
  main.js llamó a «TramoActivado» con [{"tipo":"tramo-activado","version":1,"id":"6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31","codigo":"RN99990040","momento":"2026-12-09T10:40:18.369Z"}]
  .NET respondió: Success=True
  EventCallback recibió: AcuseDeActivacion { Tipo = tramo-activado, Version = 1, Id = 6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31, Codigo = RN99990040, Momento = 2026-12-09T10:40:18.369Z }
  …
  .NET respondió: Success=False Contrato del mapa: el acuse trae la versión 2 y esta biblioteca entiende la 1.
  …
  JavaScript llama después de descartar: There is no tracked object with id '1'. Perhaps the DotNetObjectReference instance was already disposed. (Parameter 'dotNetObjectId')
Total tests: 6
     Passed: 6
```

(Los ids de elemento se acortaron con «…».)

**Falla F1: el nombre del método distinto de un lado** (`SALIDA.md` §8, F1). Se cambia sólo el valor por omisión en `main.ts`:

```text
-export function montar(contenedor: HTMLElement, referencia: ReferenciaDotNet, metodo = "TramoActivado"): void {
+export function montar(contenedor: HTMLElement, referencia: ReferenciaDotNet, metodo = "AlActivarTramo"): void {
```

`tsc` pasa, el bundle se construye y la batería da 7 de 7: no sabe qué nombre espera .NET. La llamada que dejó (`"metodo": "AlActivarTramo"`) se despacha en la prueba del viaje, y ahí falla:

```text
  .NET respondió: Success=False ArgumentException The type 'MapaTramo' does not contain a public invokable method with [JSInvokableAttribute("AlActivarTramo")].
  Failed El_viaje_lo_que_main_js_manda_llega_al_EventCallback [257 ms]
Test Run Failed.
```

Ningún compilador vio la diferencia; la vio una ejecución. En un navegador, ese rechazo volvería a la promesa de `invokeMethodAsync`, que `main.js` atrapa y deja en la consola como «El acuse no llegó a .NET»: lo mide la batería con un doble; en un navegador, SIN VERIFICAR.

**Falla F3: el import en `OnInitializedAsync`** (`SALIDA.md` §8, F3). Es la falla de [T-N4.6.1](#t-n4-6-1), ahora en un componente de biblioteca: compila con un aviso (CS8604, posible nulo) y la página `/mapa` da 500, con «System.InvalidOperationException: JavaScript interop calls cannot be issued at this time. This is because the component is being statically rendered.» en el registro del panel, en `MapaTramo.OnInitializedAsync() … line 22`.

**El viaje completo en un navegador** (`SALIDA.md` §11): de la línea tocada al texto de `#acuse`, por el circuito. Lo que viaja por él tiene la forma que imita el doble: de .NET al navegador, el elemento como `{"__internalId":"…"}` y la referencia como `{"__dotNetObject":2}`; del navegador a .NET, `TramoActivado` con el acuse. Los mensajes del circuito son binarios; el guion cambia por `·` los bytes que no son texto.

```text
== El panel (Blazor, Interactive Server): http://localhost:5261/mapa
  la página respondió 200
  antes del circuito, #acuse dice: «Todavía no tocaste ningún tramo.»
  Leaflet dibujó 2 líneas; el contenedor quedó con class="mapa-tramo leaflet-container leaflet-touch leaflet-fade-anim leaflet-grab leaflet-touch-drag leaflet-touch-zoom"
  clic en la línea 1, en (502, 218): el medio del trazo
  #acuse: «Llegó el acuse: tocaste el tramo RN99990040.»
  clic en la línea 2, en (515, 366): el medio del trazo
  #acuse: «Llegó el acuse: tocaste el tramo (sin código).»
  …
  los mensajes del circuito que llevan la referencia al elemento o la llamada a .NET:
    servidor → navegador [__internalId] …r·····JS.BeginInvokeJS···montar·N[{"__internalId":"b30c8fad-2ada-4697-9590-2177337c7fc6"},{"__dotNetObject":2}]····…
    …
    navegador → servidor [TramoActivado] …·······BeginInvokeDotNetFromJS··2··TramoActivado··[{"tipo":"tramo-activado","version":1,"id":"b3e8d5a1-7c2f-4e90-8b16-5a4d3c2e1f07","codigo":null,"momento":"2026-12-09T13:37:45.873Z"}]…
```

#### 5. Preguntas guía

- Si agregás al acuse el campo `progresiva`, ¿qué archivos cambian en el mismo commit, y qué prueba fallaría si te olvidás de uno?
  *Pista:* [T-N4.10.2, parte 2](#t-n4-10-2), el «Qué no es» del contrato; las pruebas que leen el fixture, en [T-N4.10.4, parte 4](#t-n4-10-4).
- Un compañero renombra `RecibirAcuse` a `AlRecibirAcuse` en C#. ¿Se rompe el clic? ¿Y si cambia el texto de `Contrato.AlActivar`?
  *Pista:* [T-N4.10.2, parte 2](#t-n4-10-2), «El nombre del método»; en la parte 4, la falla F1.
- ¿Por qué `codigo` es `string | null` y no `codigo?: string`? Si `activar` recibe un id que la vista no trae, arma igual un acuse con `codigo` en `null`: ¿qué mostraría la página `/mapa` con ese acuse, y te parece bien que llegue?
  *Pista:* [T-N4.10.2, parte 2](#t-n4-10-2), «La ausencia», y el párrafo de C5 en la parte 3.
- ¿En qué orden libera `MapaTramo` lo que tomó, y qué pasa si JavaScript llama después de descartar?
  *Pista:* [T-N4.10.2, parte 2](#t-n4-10-2), la segunda pregunta; en la parte 4, `DisposeAsync` de `MapaTramo.razor` y la última línea del extracto del paso 6.
- ¿Cuándo no aplica? Cuando no hay vuelta: si el JavaScript sólo recibe datos y nunca llama a C#, no hace falta `DotNetObjectReference` ni el nombre del método; basta la mitad del contrato que va hacia JavaScript, como en [T-N4.6.1](#t-n4-6-1).
  *Pista:* el término `DotNetObjectReference` en [T-N4.10.2, parte 2](#t-n4-10-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `[JSInvokable]` sin nombre, y `main.ts` llama por el nombre del método C# | `[JSInvokable(Contrato.AlActivar)]` y el mismo literal en `main.ts`, con un comentario que nombra al hermano |
| `codigo?: string` en TypeScript para un `string?` de C# | `codigo: string \| null` |
| Un campo `version` que nadie compara | La versión comparada en `render` y en `RecibirAcuse`, con una prueba de cada lado |
| `catch (Exception)` en `DisposeAsync`, o `referencia.Dispose()` dentro del `try` | Se atrapa sólo `JSDisconnectedException`, y la referencia se suelta siempre, fuera del `try` |

**Antipatrones.** Un `[JsonPropertyName]` de un solo lado, que deja un campo vacío sin error (criterio de esta guía, no medido en el ejemplo). El contrato en tres archivos. Dar la costura por buena porque los dos lados compilan.

**Puntos clave.**
- Dos declaraciones, una por lenguaje, que cambian juntas; ninguna se genera de la otra.
- Cinco cosas tienen que coincidir: nombres, ausencia, versión, nombre del método y ruta del módulo.
- El envoltorio importa tras el primer render, suelta la referencia siempre y entrega el acuse por un `EventCallback`.
- La coincidencia la prueba una ejecución: F1 pasa el compilador y la batería, y la atrapa la prueba del viaje.

#### 7. Anexo

Plantilla comentada del contrato (dos archivos hermanos):

| Campo | Pregunta que lo completa | TypeScript | C# |
| --- | --- | --- | --- |
| Versión | ¿Qué número cambia cuando cambia la forma, y quién lo compara? | `VERSION_DEL_CONTRATO` | `Contrato.Version` |
| Vista | ¿Qué manda C# para dibujar, entero, cada vez? | `VistaDto` | `record VistaDto` |
| Acuse | ¿Qué vuelve cuando la persona actúa, y con qué hora? | `AcuseDeActivacion` | `record AcuseDeActivacion` |
| Ausencia | ¿Qué campos pueden llegar nulos? | `T \| null` | `T?` |
| Nombre del método | ¿Con qué texto llama JavaScript a C#? | `metodo = "…"` en `main.ts` | `[JSInvokable(Contrato.AlActivar)]` |
| Ruta del módulo | ¿Qué nombre de paquete tiene la biblioteca? | — | `./_content/<nombre>/js/main.js` |

**Lista de verificación.**
- [ ] `grep -o 'JSInvokable([^)]*)'` en el `.razor` y `grep -o 'metodo = "[^"]*"' src/main.ts` dan el mismo nombre (directo o por la constante).
- [ ] La versión es igual en los dos archivos y cada lado la compara.
- [ ] Todo campo nulo de C# es `| null` en TypeScript.
- [ ] El segmento de `_content/<nombre>/` del envoltorio es el nombre del paquete de la biblioteca.
- [ ] `DisposeAsync` destruye, libera el módulo y suelta la referencia, en ese orden.
- [ ] El viaje en un navegador está capturado o declarado SIN VERIFICAR.

**Fuentes.**
- `MS-JS` (ver [T-N4.10.1](#t-n4-10-1)): «Prerendering», «JavaScript isolation in JavaScript modules» y la ruta `_content/{PACKAGE ID}`.
- `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/SALIDA.md` del repositorio de guías, pasos 6 y 8 (F1, F3), corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`.

<a id="t-n4-10-3"></a>
### T-N4.10.3 La cadena de construcción

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · C2; E4 · Ejemplos: EJ-N4.21 (AC, ejemplo base: build sin Node, build desde limpio, fallas F2 y F4, corridos el 2026-12-09; el comando único con Node y el SDK juntos, SIN VERIFICAR)

#### 1. Resumen ejecutivo

**Qué se aprende.** A hacer que la construcción de .NET construya también el bundle, que lo deje entre los archivos que el panel sirve desde la primera pasada, y que falle con un mensaje claro cuando falta Node o cuando Node no es el pedido.

**Qué se necesita.** [T-N4.10.1](#t-n4-10-1); la idea de un proyecto `.csproj` ([U-N1.1](#u-n1-1)<!-- etapa 6 -->).

Quien clona el repositorio corre `dotnet build`. Si el bundle se construye con un paso aparte que hay que recordar, el día que alguien lo olvide el panel se construye igual, verde, sin el mapa. Esta sección pone la construcción del bundle dentro de la biblioteca Razor, con tres pasos con nombre, y muestra con dos fallas provocadas lo que se rompe cuando un paso está mal: un 404 que aparece sólo al publicar desde limpio, y un `npm ci` que se niega a arrancar con otro Node.

#### 2. Definición

Cuatro términos de apoyo. Un **target de MSBuild** es un paso con nombre de la construcción de .NET, con tareas adentro (copiar, ejecutar un programa), que se ordena con `BeforeTargets`, `AfterTargets` y `DependsOnTargets`. El **archivo de bloqueo** (`package-lock.json`) fija la versión exacta de cada paquete de npm, incluidas las dependencias de las dependencias. El **manifiesto de estáticos** es la lista de archivos que el panel sabe servir bajo `_content/…`; en la biblioteca es `obj/<configuración>/net10.0/staticwebassets.build.json`. Y el **único generador** es el proyecto que construye un artefacto; los demás sólo lo usan.

**¿Qué hace que un clon limpio construya el panel con el mapa adentro sin un paso a mano?**

**Respuesta: una cadena de construcción en la que la biblioteca Razor es el único generador del bundle: su `dotnet build` corre `npm ci` y `npm run build` cuando cambió alguna fuente, copia la salida a su `wwwroot` y la declara como estático dentro de un target.**

Resuelve el paso olvidado y el bundle viejo. Tres targets, cada uno con una tarea:

```mermaid
flowchart LR
  F["Fuentes de mapa-tramo/<br/>src/*.ts · package.json · package-lock.json · tsconfig.json"] --> C{"ConstruirBundle<br/>¿cambió alguna fuente?"}
  C -->|sí: hace falta Node| N["npm ci + npm run build"] --> D["mapa-tramo/dist/"]
  C -->|no: se salta| D
  D --> E["EntregarBundle<br/>copia a wwwroot/js y wwwroot/css"]
  E --> R["DeclararArtefactos<br/>los suma como estáticos"]
  R --> M["manifiesto de estáticos<br/>_content/Tramos.Mapa/…"]
  M --> P["Panel (referencia la biblioteca)"]
```

- **`ConstruirBundle`** lleva `Inputs` (todas las fuentes del bundle, el archivo de bloqueo y la configuración) y `Outputs` (los tres archivos de `dist/`): MSBuild lo salta si las salidas son más nuevas que las entradas. Medido: con `dist/` al día y sin Node, el build da «Skipping target "ConstruirBundle" because all output files are up-to-date with respect to the input files» (`SALIDA.md`, paso 5). Si tiene que correr y no hay Node, se corta con un mensaje propio (paso 4).
- **`EntregarBundle`** copia `dist/` a `wwwroot/js/` y `wwwroot/css/` de la biblioteca. Esa copia no se versiona (`.gitignore`): la hace la construcción.
- **`DeclararArtefactos`** suma los archivos copiados a los ítems `Content` **dentro de un target**. El motivo está en cómo trabaja MSBuild: primero evalúa el proyecto y después ejecuta; en la evaluación «no actual build actions occur», y en esa fase se procesan los ítems de afuera de los targets: «Items defined inside a target are handled differently from items outside any target. In this phase, items outside any target, and their associated metadata, are processed» (Microsoft Learn, *How MSBuild builds projects*). El comodín `wwwroot/**` del SDK se evalúa antes de que `EntregarBundle` copie nada; en un build desde limpio, no ve los archivos recién copiados. Los ítems de adentro de un target se evalúan al ejecutarse: «properties and items that are defined within targets are evaluated together in a single phase in the order in which they appear» (misma página).

La versión de Node se escribe **en un solo lugar**, `engines` de `package.json`, y `.npmrc` con `engine-strict=true` hace que `npm ci` se niegue a instalar con otra versión (medido en F4). `npm ci` instala desde el archivo de bloqueo: «If dependencies in the package lock do not match those in package.json, npm ci will exit with an error», y «It will never write to package.json or any of the package-locks: installs are essentially frozen» (npm Docs, *npm-ci*). **Qué no es:**
- Un paso previo documentado en el README («antes de `dotnet build`, corré `npm run build`»): es el paso que se olvida (criterio de esta guía).
- Versionar `dist/` o `wwwroot/js/`: la salida se reconstruye desde su fuente; versionada, queda desincronizada sin que nada falle.
- `npm install` en la construcción: puede reescribir el archivo de bloqueo; `npm ci` no.
- Declarar los archivos con un `<Content Include="wwwroot/js/*.js" />` fuera de un target: es la falla F2 de la parte 4.

**¿Qué hace la construcción en una máquina, o en un contenedor, que no tiene Node?**

**Respuesta: si `dist/` está al día, construye igual, porque `ConstruirBundle` se salta; si no, se corta con un mensaje que dice qué falta y cómo construir el bundle aparte.**

Resuelve el error críptico (un «node: not found» con código 127) y abre una forma de construir en dos etapas: una con Node, que deja `dist/`, y otra con el SDK, que la recibe. Así se corrió EJ-N4.21, con dos imágenes. **Qué no es:** una construcción que entrega el panel sin mapa en silencio: sin `dist/` y sin Node, el build falla, no sigue. La versión en un solo contenedor con Node y el SDK juntos, donde `dotnet build` corre también `npm ci`, no se corrió: SIN VERIFICAR (`SALIDA.md` §10).

El artefacto de esta sección es el `.csproj` de la biblioteca con sus tres targets, y el `package.json` con su bloqueo. Cómo se sabe, cuando el clic no llega, de qué lado está la falla, es la pregunta de [T-N4.10.4](#t-n4-10-4).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El panel con el mapa del tramo se construye con `dotnet build` | C2: panel web |
| E2 | Igual que E1; el bacheo no suma pasos | — |
| E3 | El mapa del Bloque 1 ([U-N9.4](#u-n9-4)<!-- etapa 6 -->) usa esta misma cadena: un solo generador del bundle | C3: Bloques 1 y 2 |
| E4 | Levantar en otra computadora «sólo con contenedores y sin pasos a mano» pide Node en la etapa que construye el bundle; la imagen del SDK no lo trae (medido: `command -v node` no encuentra Node en ella, parte 4). Lo trata el complemento de Entorno ([U-N6.5](#u-n6-5)<!-- etapa 6 -->) | Con las versiones fijas de la parte 4; la imagen en dos etapas no se construyó: SIN VERIFICAR |
| E5 | La guía 7 construye su contenido con la misma idea ([T-N9.5.2](#t-n9-5-2)<!-- etapa 6 -->) | C2: captura MAUI |
| E6, E7 | No aplica: no deciden cómo se construye el panel | — |

En C1 no hay diferencia: con B o con C, la cadena es la misma. Con C, criterio de esta guía: la especificación dice «un comando construye todo desde limpio» y la tarea no se da por cumplida sin el paso 5 de `SALIDA.md` (el manifiesto con `main.js` en el primer build).

#### 4. Ejemplos concretos

**EJ-N4.21** (ver la apertura del capítulo). Esta sección usa los pasos 4 y 5 y las fallas F2 y F4 de `SALIDA.md`. Todo se escribe a mano, salvo `package-lock.json`, que lo genera una vez `npm install` y después sólo lee `npm ci`.

`mapa-tramo/package.json`:

```json
{
  "name": "tramos-mapa",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=22.23.5 <23"
  },
  "scripts": {
    "build": "tsc --noEmit && esbuild src/mapa.ts --bundle --format=esm --outfile=dist/mapa.js && esbuild src/main.ts --format=esm --outfile=dist/main.js && esbuild node_modules/leaflet/dist/leaflet.css --outfile=dist/leaflet.css",
    "test": "tsc -p tsconfig.pruebas.json && node --test build/pruebas/*.test.js",
    "anfitrion": "node anfitrion-html/servir.mjs"
  },
  "dependencies": {
    "leaflet": "1.9.4"
  },
  "devDependencies": {
    "@types/leaflet": "1.9.23",
    "@types/node": "22.20.7",
    "bootstrap": "5.3.9",
    "esbuild": "0.28.2",
    "typescript": "7.0.2"
  }
}
```

`mapa-tramo/.npmrc`, una línea:

```ini
engine-strict=true
```

`mapa-tramo/tsconfig.json`:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "lib": ["ES2022", "DOM"],
    "types": [],
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noEmit": true
  },
  "include": ["src"],
  "exclude": ["src/pruebas"]
}
```

`tsconfig.json` sólo comprueba tipos (`noEmit`): la traducción la hace esbuild. Las pruebas tienen su propio `tsconfig.pruebas.json`, que hereda de este y emite a `build/` ([T-N4.10.4](#t-n4-10-4)). Los dos `.gitignore`:

```text
# mapa-tramo/.gitignore
node_modules/
dist/
build/

# src/EJ-N4.21.Tramos.Mapa/.gitignore
wwwroot/js/
wwwroot/css/
```

La biblioteca, con los tres targets:

```xml
<!-- src/EJ-N4.21.Tramos.Mapa/EJ-N4.21.Tramos.Mapa.csproj -->
<Project Sdk="Microsoft.NET.Sdk.Razor">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Mapa</RootNamespace>
    <!-- El PackageId sale del AssemblyName: los estáticos se sirven en _content/Tramos.Mapa/. -->
    <AssemblyName>Tramos.Mapa</AssemblyName>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <!-- El proyecto del bundle: TypeScript, con su propia construcción. Esta biblioteca es su único generador. -->
    <CarpetaDelBundle>$(MSBuildThisFileDirectory)..\..\mapa-tramo\</CarpetaDelBundle>
  </PropertyGroup>

  <ItemGroup>
    <FrameworkReference Include="Microsoft.AspNetCore.App" />
  </ItemGroup>

  <ItemGroup>
    <!-- Todo lo que cambia el bundle: las fuentes, el bloqueo y la configuración. Las pruebas no cuentan. -->
    <FuenteDelBundle Include="$(CarpetaDelBundle)src\*.ts;$(CarpetaDelBundle)package.json;$(CarpetaDelBundle)package-lock.json;$(CarpetaDelBundle)tsconfig.json" />
    <SalidaDelBundle Include="$(CarpetaDelBundle)dist\mapa.js;$(CarpetaDelBundle)dist\main.js;$(CarpetaDelBundle)dist\leaflet.css" />
  </ItemGroup>

  <!-- 1. Construir el bundle: npm ci y npm run build, sólo si cambió alguna fuente (Inputs y Outputs).
       Hace falta Node; la versión está en un solo lugar, «engines» de package.json, y npm la compara (.npmrc). -->
  <Target Name="ConstruirBundle" Inputs="@(FuenteDelBundle)" Outputs="@(SalidaDelBundle)">
    <Exec Command="node --version" ContinueOnError="true" StandardOutputImportance="low">
      <Output TaskParameter="ExitCode" PropertyName="SalidaDeNode" />
    </Exec>
    <Error Condition="'$(SalidaDeNode)' != '0'"
           Text="Para construir el mapa hace falta Node, en la versión que pide mapa-tramo/package.json («engines»). Instalalo, o construí el bundle aparte con «npm ci» y «npm run build» en mapa-tramo/." />
    <Exec Command="npm ci --no-fund --no-audit" WorkingDirectory="$(CarpetaDelBundle)" />
    <Exec Command="npm run build" WorkingDirectory="$(CarpetaDelBundle)" />
  </Target>

  <!-- 2. Entregar: copiar la salida a los estáticos de la biblioteca. wwwroot/js y wwwroot/css no se versionan. -->
  <Target Name="EntregarBundle" DependsOnTargets="ConstruirBundle" BeforeTargets="BeforeBuild">
    <Copy SourceFiles="$(CarpetaDelBundle)dist\mapa.js;$(CarpetaDelBundle)dist\main.js" DestinationFolder="wwwroot\js\" SkipUnchangedFiles="true" />
    <Copy SourceFiles="$(CarpetaDelBundle)dist\leaflet.css" DestinationFolder="wwwroot\css\" SkipUnchangedFiles="true" />
  </Target>

  <!-- 3. Declarar lo copiado como estático DENTRO de un target. Los ítems se evalúan antes de que corra
       cualquier target: en un build desde limpio, el glob de wwwroot/** no ve lo que se copió recién.
       Exclude="@(Content)": si ya estaba al evaluar (segundo build), el glob lo trajo y no se agrega dos veces. -->
  <Target Name="DeclararArtefactos" AfterTargets="EntregarBundle" BeforeTargets="ResolveStaticWebAssetsInputs">
    <ItemGroup>
      <Content Include="wwwroot\js\mapa.js;wwwroot\js\main.js;wwwroot\css\leaflet.css" Exclude="@(Content)" />
    </ItemGroup>
  </Target>

</Project>
```

`FuenteDelBundle` toma `src/*.ts` y no las pruebas de `src/pruebas/`: cambiar una prueba no reconstruye el bundle. Lo que este `.csproj` no hace es controlar la caché del navegador: el panel sirve los archivos con huella (`main.q7syx0x12s.js`, paso 7 de `SALIDA.md`), como en [T-N4.6.1](#t-n4-6-1); la **huella** es el pedazo que el panel agrega al nombre del archivo, acá `q7syx0x12s` ([T-N4.1.1](#t-n4-1-1)), pero el `import` del envoltorio usa el nombre sin huella; si un cambio «no se ve» en el navegador, no se midió: SIN VERIFICAR.

**Sin Node y sin el bundle construido** (`SALIDA.md`, paso 4, en la imagen del SDK, con `dist/` apartado con `mv mapa-tramo/dist mapa-tramo/dist.aparte`, que se devuelve después):

```text
$ command -v node || echo 'no hay node en esta imagen'
no hay node en esta imagen
$ dotnet build src/EJ-N4.21.Tramos.Mapa -nologo -v q
…/EJ-N4.21.Tramos.Mapa.csproj(27,5): warning MSB3073: The command "node --version" exited with code 127.
…/EJ-N4.21.Tramos.Mapa.csproj(30,5): error : Para construir el mapa hace falta Node, en la versión que pide mapa-tramo/package.json («engines»). Instalalo, o construí el bundle aparte con «npm ci» y «npm run build» en mapa-tramo/.
Build FAILED.
[código de salida 1]
```

**Desde limpio, con el bundle ya construido** (paso 5): sin `bin/`, `obj/` ni `wwwroot/`, el primer build copia la salida y ya la registra:

```text
$ dotnet build EJ-N4.21-Costura-Mapa.slnx -nologo
Build succeeded.
    0 Warning(s)
    0 Error(s)
$ ls src/EJ-N4.21.Tramos.Mapa/wwwroot/js
main.js
mapa.js
$ grep -c 'main.js' src/EJ-N4.21.Tramos.Mapa/obj/Debug/net10.0/staticwebassets.build.json
1
$ dotnet build src/EJ-N4.21.Tramos.Mapa -nologo -v:d | grep -E 'target "(ConstruirBundle|EntregarBundle|DeclararArtefactos)"' | head -6
   1:7>Skipping target "ConstruirBundle" because all output files are up-to-date with respect to the input files.
   1:7>Done building target "ConstruirBundle" in project "EJ-N4.21.Tramos.Mapa.csproj".
   1:7>Done building target "EntregarBundle" in project "EJ-N4.21.Tramos.Mapa.csproj".
   1:7>Done building target "DeclararArtefactos" in project "EJ-N4.21.Tramos.Mapa.csproj".
```

Con el panel levantado (`dotnet run --project src/EJ-N4.21.Tramos.Panel --no-build --launch-profile http &`), los tres archivos se sirven desde la biblioteca: `curl -s -o /dev/null -w "%{http_code} %{content_type} %{size_download}\n" http://localhost:5261/_content/Tramos.Mapa/js/main.js` da `200 text/javascript 408` (paso 7).

**Falla F2: el artefacto sin declarar dentro de un target** (`SALIDA.md` §8, F2). Se apaga `DeclararArtefactos` con `Condition="false"`, y queda sólo el comodín del SDK:

```text
-- F2a. build desde limpio y dotnet run (Development)
$ grep -c 'main.js' src/EJ-N4.21.Tramos.Mapa/obj/Debug/net10.0/staticwebassets.build.json
0
$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5261/_content/Tramos.Mapa/js/main.js
200
-- F2b. publish desde limpio y la app publicada (Production)
$ ls /tmp/publicado1/wwwroot/_content/Tramos.Mapa/js
ls: cannot access '/tmp/publicado1/wwwroot/_content/Tramos.Mapa/js': No such file or directory
$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5262/_content/Tramos.Mapa/js/main.js
404
-- F2c. segundo publish, sin borrar nada
$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5262/_content/Tramos.Mapa/js/main.js
200
-- F2d. con el target, publish desde limpio
$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5262/_content/Tramos.Mapa/js/main.js
200
```

La falla tiene tres caras, y por eso es traicionera. En desarrollo no se ve: el manifiesto no tiene `main.js` (0), pero `dotnet run` responde 200. La fuente oficial explica el marco: «When running the consuming app from build output (`dotnet run`), static web assets are enabled by default in the `Development` environment», y mientras corre, «The assets in the RCL stay in their original folders» (`MS-RCL`, «Consume content from a referenced RCL» y «Multi-project development flow»). Que el panel sirva `main.js` desde la carpeta `wwwroot` de la biblioteca aunque el manifiesto no lo traiga es la lectura de esta guía para el 200 medido; la página no lo dice: SIN VERIFICAR. La app publicada desde limpio sale sin la carpeta `js/` y da 404, con el build y el publish verdes. Y un segundo publish la «arregla» solo, porque en la segunda evaluación el comodín ya encuentra los archivos. Con el target, el primer publish desde limpio ya los trae.

**Falla F4: otro Node que el pedido** (`SALIDA.md` §8, F4). Se pide `>=24` en `engines` y se corre con Node 22.23.5:

```text
$ npm ci --no-fund --no-audit
npm error code EBADENGINE
npm error engine Unsupported engine
npm error notsup Required: {"node":">=24"}
npm error notsup Actual:   {"npm":"10.9.9","node":"v22.23.5"}
[código de salida 1]
```

El mensaje nombra la versión pedida y la que hay. El corte lo da `engine-strict`: «If set to true, then npm will stubbornly refuse to install (or even consider installing) any package that claims to not be compatible with the current Node.js version» (npm Docs, *config*, `engine-strict`, valor por omisión `false`). Qué hace `npm ci` sin `engine-strict` no se midió: SIN VERIFICAR.

**Las versiones de la corrida** (2026-12-09):

| Pieza | Versión | Fuente y fecha |
| --- | --- | --- |
| SDK de .NET | 10.0.403 | `global.json` del repositorio; imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (`SALIDA.md`) |
| Node.js | 22.23.5, con npm 10.9.9 | imagen `node:22-alpine` fijada por digest `sha256:1314fb30ec37…` (`SALIDA.md`). nodejs.org lista la línea 22 «Jod» como LTS el 2026-12-09, y su enlace apunta a v22.24.0, más nueva que la fijada. El fin de soporte de la línea 22 lo da el calendario oficial de Node.js: `"end": "2027-04-30"` (`nodejs/Release`, `schedule.json`) |
| Leaflet | 1.9.4 | `LF-INS`, 2026-12-08 |
| TypeScript, esbuild | 7.0.2 (2026-07-08), 0.28.2 (2026-08-08) | registro de npm, `npm view <paquete> time`, consultado el 2026-12-09 (`SALIDA.md`) |
| `@types/node`, `@types/leaflet` | 22.20.7 (2026-11-25), 1.9.23 (2026-11-25) | ídem; `@types/leaflet` porque Leaflet 1.9.4 no trae sus tipos |
| Bootstrap | 5.3.9 (2026-11-11) | ídem; lo usa sólo el anfitrión HTML ([T-N4.10.4](#t-n4-10-4)) |

Sobre Node, la página oficial dice: «LTS release status is "long-term support", which typically guarantees that critical bugs will be fixed for a total of 30 months. Production applications should only use Active LTS or Maintenance LTS releases» (nodejs.org, *Previous releases*). Pasar a otra línea de Node pide volver a correr el ejemplo entero (criterio de esta guía).

#### 5. Preguntas guía

- Borrás `bin/`, `obj/` y `wwwroot/` de la biblioteca y corrés `dotnet build`: ¿qué comando muestra si `main.js` entró al manifiesto, y qué número esperás?
  *Pista:* [T-N4.10.3, parte 2](#t-n4-10-3), `DeclararArtefactos`; en la parte 4, «Desde limpio, con el bundle ya construido».
- Cambiás una línea de `tramos.ts`: ¿qué target corre y cuál se salta? ¿Y si cambiás una prueba de `src/pruebas/`?
  *Pista:* [T-N4.10.3, parte 2](#t-n4-10-3), `ConstruirBundle` con sus `Inputs` y `Outputs`; en la parte 4, el párrafo que sigue al `.csproj`.
- ¿Por qué el 404 de F2 no aparece con `dotnet run` y sí en la app publicada?
  *Pista:* [T-N4.10.3, parte 2](#t-n4-10-3), `DeclararArtefactos` y la cita de MSBuild; en la parte 4, el párrafo que sigue a la salida de F2.
- ¿Qué se versiona en el repositorio y qué no, de `mapa-tramo/` y de la biblioteca?
  *Pista:* [T-N4.10.3, parte 2](#t-n4-10-3), `EntregarBundle` y el primer «Qué no es»; en la parte 4, los dos `.gitignore`.
- ¿Cuándo no aplica? Cuando no hay construcción de JavaScript: un módulo escrito a mano en `wwwroot` ([T-N4.6.1](#t-n4-6-1)) entra al manifiesto por el comodín del SDK sin ningún target.
  *Pista:* la falla F2 en [T-N4.10.3, parte 4](#t-n4-10-3), y [T-N4.6.1](#t-n4-6-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| README: «antes de compilar, corré `npm run build`» | `ConstruirBundle` en el `.csproj`, con `Inputs` y `Outputs` |
| `<Content Include="wwwroot/js/*.js" />` fuera de un target | Los archivos declarados en `DeclararArtefactos`, antes de `ResolveStaticWebAssetsInputs` |
| `npm install` en la construcción y versiones con `^` | `npm ci` contra `package-lock.json`, versiones exactas |
| La versión de Node escrita en el README, en la CI y en el Dockerfile | `engines` en `package.json` y `engine-strict=true`; los demás la leen |
| `dist/` versionado «para que ande sin Node» | `dist/` ignorado; sin Node, el build se corta con un mensaje que dice qué hacer |

**Antipatrones.** Dos generadores del mismo bundle (la biblioteca y el panel). `Inputs` incompletos, que dejan un bundle viejo con el build verde (criterio de esta guía, no medido). Probar sólo con `dotnet run`: F2 pasa en desarrollo.

**Puntos clave.**
- La biblioteca es el único generador: construye, entrega y declara, con tres targets.
- Lo que se copia durante la construcción se declara dentro de un target; si no, el primer publish desde limpio sale sin el archivo.
- Node en un solo lugar, comparado; `npm ci` contra el bloqueo.
- Sin Node y con `dist/` al día, el SDK construye igual; sin `dist/`, falla con un mensaje claro.

#### 7. Anexo

Plantilla comentada de los tres targets (las preguntas van como comentarios):

```xml
<!-- ¿Qué archivos cambian el bundle? Todos: fuentes, bloqueo y configuración. -->
<Target Name="ConstruirBundle" Inputs="@(FuenteDelBundle)" Outputs="@(SalidaDelBundle)">
  <!-- ¿Qué ve quien no tiene Node? Un mensaje que dice qué falta. -->
  <!-- npm ci y npm run build en la carpeta del bundle -->
</Target>
<!-- ¿Adónde va la salida? A wwwroot de la biblioteca, sin versionar. -->
<Target Name="EntregarBundle" DependsOnTargets="ConstruirBundle" BeforeTargets="BeforeBuild" />
<!-- ¿Entra al manifiesto en el primer build desde limpio? Sólo si se declara acá. -->
<Target Name="DeclararArtefactos" AfterTargets="EntregarBundle" BeforeTargets="ResolveStaticWebAssetsInputs" />
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Inputs` | ¿Qué archivo, si cambia, cambia el bundle? |
| `Outputs` | ¿Qué archivos de `dist/` se comparan por fecha? |
| Mensaje sin Node | ¿Qué tiene que hacer la persona para seguir? |
| Destino de la copia | ¿Bajo qué `_content/<nombre>/` se va a servir? |
| Declaración | ¿Está dentro de un target que corre antes de `ResolveStaticWebAssetsInputs`? |
| `engines` | ¿Qué rango de Node acepta el proyecto, y quién lo compara? |

**Lista de verificación.**
- [ ] Desde limpio, `grep -c 'main.js' obj/*/*/staticwebassets.build.json` da más de 0 en el primer build.
- [ ] `dotnet publish` desde limpio deja `wwwroot/_content/<nombre>/js/` en la app publicada.
- [ ] `git ls-files` no lista nada de `dist/` ni de `wwwroot/js/`.
- [ ] La versión de Node aparece en un solo archivo, y `npm ci` falla con otra.
- [ ] Sin Node y sin `dist/`, el build falla con un mensaje propio.
- [ ] El comando único con Node y el SDK juntos está capturado o declarado SIN VERIFICAR.

**Fuentes.**
- Microsoft Learn, *How MSBuild builds projects*, https://learn.microsoft.com/en-us/visualstudio/msbuild/build-process-overview (actualizada el 2026-10-20; consultada el 2026-12-09): «Evaluation phase», «Evaluate items» y «Execution phase».
- npm Docs, *npm-ci*, https://docs.npmjs.com/cli/v10/commands/npm-ci (consultada el 2026-12-09).
- npm Docs, *config*, https://docs.npmjs.com/cli/v10/using-npm/config (consultada el 2026-12-09): `engine-strict`.
- Microsoft Learn, *Reusable Razor UI in class libraries with ASP.NET Core* (`MS-RCL`), https://learn.microsoft.com/en-us/aspnet/core/razor-pages/ui-class?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Consume content from a referenced RCL» y «Multi-project development flow».
- Node.js, *Previous releases*, https://nodejs.org/en/about/previous-releases (consultada el 2026-12-09).
- Node.js, calendario de versiones, https://github.com/nodejs/Release/blob/main/schedule.json (consultado el 2026-12-09): la entrada `v22`.
- `LF-INS` (ver [T-N4.10.1](#t-n4-10-1)).
- `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/SALIDA.md` del repositorio de guías, pasos 4, 5 y 7 y fallas F2 y F4 (corrida del 2026-12-09).

<a id="t-n4-10-4"></a>
### T-N4.10.4 Verificar la costura

Marca PPS: complementario (heredada de la unidad) · Escenarios: E1, E2 · C2 · Ejemplos: EJ-N4.21 (AC, ejemplo base: batería, anfitrión HTML servido, pruebas .NET y matriz, corridos el 2026-12-09; el anfitrión HTML abierto en un navegador y el viaje completo, también)

#### 1. Resumen ejecutivo

**Qué se aprende.** A probar cada lado de la costura sin el otro, a unir las dos mitades con un mismo archivo de datos y a leer una tabla que dice, según qué instrumento falla, en qué lado buscar.

**Qué se necesita.** [T-N4.10.1](#t-n4-10-1) a [T-N4.10.3](#t-n4-10-3); qué es un doble de prueba ([T-N4.6.1](#t-n4-6-1)); bUnit, que se enseña en la guía 2 ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->).

Cuando el clic deja de llegar, no hay un error en ningún lado: la línea se dibuja, la página no cambia. La tentación es abrir el navegador y probar cosas. Esta sección arma tres instrumentos que miran una parte cada uno: la batería de JavaScript, sin navegador ni .NET; el anfitrión HTML, el mapa sin .NET; y las pruebas .NET, sin JavaScript. Los tres leen el mismo archivo de datos, el fixture. Con su resultado, la matriz de la parte 4 dice dónde está la falla.

#### 2. Definición

Un término de apoyo. Un **fixture** (de *fixture*, accesorio fijo) es un archivo de datos que varias pruebas leen igual; acá, `fixture/viaje.json`, con la vista que manda .NET y el acuse que vuelve.

**Si el clic deja de llegar sin error, ¿qué instrumento dice si la falla está en el bundle, en `main.js` o en la costura .NET?**

**Respuesta: ninguno solo: una batería sin anfitrión para el bundle y `main.js`, un anfitrión HTML con un doble de la referencia .NET, y pruebas .NET que despachan al componente la llamada que hizo `main.js`; los tres leen el mismo fixture, y una matriz cruza sus resultados.**

Resuelve el «probar a ver qué pasa». Cada instrumento:
- **La batería** (`npm test`, con el corredor de pruebas de Node): prueba el núcleo con un dibujo doble y prueba el **artefacto** `dist/main.js` (no su fuente) con un doble de la referencia .NET. Deja en `build/llamada-hacia-dotnet.json` lo que `main.js` le mandaría a .NET.
- **El anfitrión HTML** (`npm run anfitrion`): una página sin .NET que carga `../dist/main.js`, la salida del proyecto y no una copia, y le pasa un doble que escribe en la página lo que recibiría C#.
- **Las pruebas .NET** (`dotnet test`): bUnit pinta `MapaTramo` y un `NavegadorDePrueba` hace de JavaScript detrás del `JSRuntime` real de .NET: las llamadas pasan por la serialización de .NET (la referencia y los nombres en camelCase son los reales; la forma del elemento la imita el doble) y la vuelta entra por el mismo despachador. Comparan la vista que sale de C# con la del fixture y despachan la llamada que dejó la batería: **el viaje**, en dos mitades.

**Qué no es:** «compila, entonces anda»: F1 compila en los dos lenguajes y pasa la batería ([T-N4.10.2](#t-n4-10-2)). Tampoco es una prueba del envoltorio que invoca el `EventCallback` directamente: pasaría con el nombre del método roto, porque no pasa por el despachador (criterio de esta guía). Y no reemplaza el navegador: Leaflet dibujando y el circuito real quedan afuera de los tres instrumentos; el viaje en un navegador se capturó aparte (`SALIDA.md`, §11).

**¿Qué ventaja tiene que las dos mitades lean el mismo archivo de datos y no cada una su propio ejemplo?**

**Respuesta: que lo que una mitad produce es exactamente lo que la otra consume: si la vista que sale de C# no es la del fixture, o la llamada de `main.js` no es la que acepta C#, una prueba falla.**

En EJ-N4.21 el fixture se escribió una vez a mano y lo vigilan las dos mitades: la batería lo dibuja y compara el acuse; la prueba .NET compara campo por campo la vista que serializa C# con la del fixture. **Qué no es:** una captura del viaje en un navegador. Lo completo sería regenerar el fixture desde la página `/mapa`, cuyo `<pre id="viaje">` muestra el viaje con la misma forma, cada vez que cambia el contrato (criterio de esta guía); en el ejemplo, la corrida en un navegador muestra en `#viaje` la misma vista que el fixture (`SALIDA.md` §11), pero el fixture no se regenera desde ahí. Mientras tanto, la regla es de trabajo: quien cambia el contrato cambia el fixture en el mismo commit (criterio de esta guía).

```mermaid
flowchart TB
  F["fixture/viaje.json<br/>vista + acuse"]
  F --> BT["Batería (npm test)<br/>núcleo + dist/main.js con dobles"]
  F --> AH["Anfitrión HTML<br/>dist/main.js con doble de .NET"]
  F --> NT["Pruebas .NET (dotnet test)<br/>MapaTramo con NavegadorDePrueba"]
  BT -->|build/llamada-hacia-dotnet.json| NT
```

El artefacto de esta sección son los tres instrumentos y la matriz. Con ellos termina la costura; lo que cruza por ella (la capa GeoJSON, el fondo, la atribución) sigue en [U-N9.4](#u-n9-4)<!-- etapa 6 -->.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Muestra, sin navegador, que tocar `RN99990040` llega al `EventCallback` con su código | C2: el circuito real, en un navegador (`SALIDA.md` §11) |
| E2 | Igual que E1 | — |
| E3 | El mapa de [U-N9.4](#u-n9-4)<!-- etapa 6 --> suma su capa sobre estos instrumentos; el fixture crece con ella | C3: Bloques 1 y 2 |
| E4 | La batería y las pruebas .NET corren en contenedores sin navegador, en otra computadora | Con Node y el SDK de la apertura |
| E5, E6, E7 | No aplica: la captura sin señal, la revisión en oficina y el paso a la lista no verifican esta costura | — |

En C1, con B el criterio de aceptación de la historia ILUSTRATIVA («al tocar un tramo veo su código») se demuestra con la prueba del viaje y con el viaje capturado en el navegador; con C, el agente no da la tarea por cumplida con un solo instrumento verde (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N4.21** (ver la apertura del capítulo). Esta sección usa la batería, el anfitrión HTML, las pruebas .NET y los pasos 2, 3, 6 y 9 de `SALIDA.md`.

El fixture:

```json
{
  "vista": {
    "tramos": [
      {
        "id": "6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31",
        "codigo": "RN99990040",
        "puntos": [
          { "latitud": -38.9516, "longitud": -68.0591 },
          { "latitud": -38.9475, "longitud": -68.042 },
          { "latitud": -38.9433, "longitud": -68.0287 }
        ]
      },
      {
        "id": "b3e8d5a1-7c2f-4e90-8b16-5a4d3c2e1f07",
        "codigo": null,
        "puntos": [
          { "latitud": -38.9601, "longitud": -68.0552 },
          { "latitud": -38.9574, "longitud": -68.0405 },
          { "latitud": -38.9549, "longitud": -68.0302 }
        ]
      }
    ],
    "version": 1
  },
  "acuse": {
    "tipo": "tramo-activado",
    "version": 1,
    "id": "6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31",
    "codigo": "RN99990040",
    "momento": "2026-12-09T12:00:00.000Z"
  }
}
```

(`mapa-tramo/fixture/viaje.json`.) El dibujo doble, que reemplaza a Leaflet y deja «tocar» un tramo:

```typescript
// mapa-tramo/src/pruebas/dibujo-doble.ts
// Un doble del dibujo: anota lo que le piden dibujar y deja "tocar" un tramo, como haría un clic sobre la línea.
// Reemplaza a Leaflet, que necesita un navegador.
import type { TramoEnMapaDto } from "../contrato.js";
import type { Dibujante, Lienzo } from "../tramos.js";

export interface LienzoDoble extends Lienzo {
  tramos: readonly TramoEnMapaDto[];
  tocar(id: string): void;
}

export function crearDibujanteDoble() {
  const vivos = new Set<LienzoDoble>();
  const dibujante: Dibujante & { vivos: Set<LienzoDoble> } = {
    vivos,
    crear() {
      let alTocar: ((id: string) => void) | null = null;
      const lienzo: LienzoDoble = {
        tramos: [],
        dibujar(tramos, avisar) {
          lienzo.tramos = tramos;
          alTocar = avisar;
        },
        tocar(id) {
          alTocar?.(id);
        },
        destruir() {
          alTocar = null;
          vivos.delete(lienzo);
        },
      };
      vivos.add(lienzo);
      return lienzo;
    },
  };
  return dibujante;
}

/** Un contenedor cualquiera: el núcleo sólo lo usa como clave. */
export function contenedor(): HTMLElement {
  return {} as HTMLElement;
}
```

La batería del núcleo:

```typescript
// mapa-tramo/src/pruebas/tramos.test.ts
// La batería del bundle: corre con node --test, sin navegador y sin .NET, sobre el fixture.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import type { AcuseDeActivacion, VistaDto } from "../contrato.js";
import { crearMapa } from "../tramos.js";
import { contenedor, crearDibujanteDoble } from "./dibujo-doble.js";

const fixture = JSON.parse(readFileSync("fixture/viaje.json", "utf8")) as { vista: VistaDto; acuse: AcuseDeActivacion };
const sinMomento = (a: AcuseDeActivacion) => ({ ...a, momento: "" });

test("la vista del fixture, al tocar su tramo, da el acuse del fixture", () => {
  const dibujante = crearDibujanteDoble();
  const mapa = crearMapa(dibujante);
  const c = contenedor();
  let recibido: AcuseDeActivacion | null = null;

  mapa.montar(c, { alActivar: (a) => (recibido = a) });
  mapa.render(c, fixture.vista);
  const [lienzo] = [...dibujante.vivos];
  assert.equal(lienzo?.tramos.length, 2);
  lienzo?.tocar(fixture.acuse.id);

  assert.ok(recibido, "no llegó ningún acuse");
  assert.deepEqual(sinMomento(recibido), sinMomento(fixture.acuse));
  assert.match((recibido as AcuseDeActivacion).momento, /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$/);
});

test("un tramo que la vista no trae da un acuse con codigo null", () => {
  const mapa = crearMapa(crearDibujanteDoble());
  const c = contenedor();
  let recibido: AcuseDeActivacion | null = null;
  mapa.montar(c, { alActivar: (a) => (recibido = a) });
  mapa.render(c, fixture.vista);

  mapa.activar(c, "00000000-0000-0000-0000-000000000000");

  assert.equal((recibido as AcuseDeActivacion | null)?.codigo, null);
});

test("una vista con otra versión del contrato no se dibuja", () => {
  const mapa = crearMapa(crearDibujanteDoble());
  const c = contenedor();
  mapa.montar(c);
  assert.throws(() => mapa.render(c, { ...fixture.vista, version: 2 }), /versión 2 .* entiende la 1/);
});

test("montar y destruir 100 veces no deja lienzos vivos; montar dos veces deja uno", () => {
  const dibujante = crearDibujanteDoble();
  const mapa = crearMapa(dibujante);
  for (let i = 0; i < 100; i++) {
    const c = contenedor();
    mapa.montar(c);
    mapa.render(c, fixture.vista);
    mapa.destruir(c);
  }
  assert.equal(dibujante.vivos.size, 0);

  const c = contenedor();
  mapa.montar(c);
  mapa.montar(c);
  assert.equal(dibujante.vivos.size, 1);
});
```

La batería de la capa de interop corre sobre el **artefacto**. `main.js` importa `./mapa.js`; la prueba lo copia a una carpeta temporal junto a un `mapa.js` que reexporta `src/pruebas/mapa-doble.ts` (el núcleo real con el dibujo doble: `export const dibujante = crearDibujanteDoble(); export const { montar, render, activar, destruir } = crearMapa(dibujante);`):

```typescript
// mapa-tramo/src/pruebas/main.test.ts
// La capa de interop, probada sobre su artefacto (dist/main.js) y no sobre la fuente.
// main.js importa "./mapa.js": la batería lo copia a una carpeta temporal junto a un mapa.js que
// reexporta el núcleo real con el dibujo doble. La referencia .NET es un doble que anota cada llamada.
import assert from "node:assert/strict";
import { copyFileSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { test } from "node:test";
import { pathToFileURL } from "node:url";
import type { AcuseDeActivacion, VistaDto } from "../contrato.js";

const fixture = JSON.parse(readFileSync("fixture/viaje.json", "utf8")) as { vista: VistaDto; acuse: AcuseDeActivacion };

const carpeta = mkdtempSync(join(tmpdir(), "costura-"));
copyFileSync("dist/main.js", join(carpeta, "main.js"));
const urlDelDoble = pathToFileURL(resolve("build/pruebas/mapa-doble.js")).href;
writeFileSync(join(carpeta, "mapa.js"), `export * from ${JSON.stringify(urlDelDoble)};\n`);

const main = await import(pathToFileURL(join(carpeta, "main.js")).href);
const { dibujante } = await import(urlDelDoble);

test("dist/main.js no lleva el bundle adentro: importa ./mapa.js una vez y no nombra a Leaflet", () => {
  const codigo = readFileSync("dist/main.js", "utf8");
  assert.equal(codigo.split('from "./mapa.js"').length - 1, 1);
  assert.equal(/leaflet/i.test(codigo), false);
});

test("al tocar el tramo, main.js llama a .NET con un método y el acuse", async () => {
  const llamadas: { metodo: string; args: unknown[] }[] = [];
  const referencia = {
    invokeMethodAsync: async (metodo: string, ...args: unknown[]) => {
      llamadas.push({ metodo, args });
    },
  };
  const c = {} as HTMLElement;

  main.montar(c, referencia);
  main.render(c, fixture.vista);
  const lienzo = [...dibujante.vivos].at(-1);
  lienzo.tocar(fixture.acuse.id);
  await new Promise((r) => setImmediate(r));

  assert.equal(llamadas.length, 1);
  const [llamada] = llamadas;
  assert.deepEqual({ ...(llamada!.args[0] as AcuseDeActivacion), momento: "" }, { ...fixture.acuse, momento: "" });

  // Lo que .NET va a recibir: el nombre del método y los argumentos en JSON, como los manda Blazor.
  // La prueba del viaje (dotnet test) lo despacha a la biblioteca Razor. La batería no sabe qué nombre espera .NET.
  const salida = { metodo: llamada!.metodo, argsJson: JSON.stringify(llamada!.args) };
  writeFileSync("build/llamada-hacia-dotnet.json", JSON.stringify(salida, null, 2) + "\n");
  console.log("llamada hacia .NET:", JSON.stringify(salida));
  main.destruir(c);
});

test("si .NET rechaza la llamada, main.js la atrapa: no queda una promesa rechazada suelta", async () => {
  let suelta = false;
  const alSoltar = () => (suelta = true);
  process.on("unhandledRejection", alSoltar);
  const referencia = { invokeMethodAsync: () => Promise.reject(new Error("circuito cerrado")) };
  const c = {} as HTMLElement;

  main.montar(c, referencia);
  main.render(c, fixture.vista);
  main.activar(c, fixture.acuse.id);
  await new Promise((r) => setTimeout(r, 20));

  process.off("unhandledRejection", alSoltar);
  assert.equal(suelta, false);
  main.destruir(c);
});
```

Las pruebas se traducen con su propio `tsconfig.pruebas.json`, que hereda de `tsconfig.json` y sí emite, a `build/`:

`mapa-tramo/tsconfig.pruebas.json`:

```json
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "types": ["node"],
    "noEmit": false,
    "rootDir": "src",
    "outDir": "build"
  },
  "include": ["src"],
  "exclude": []
}
```

y `npm test` corre `node --test build/pruebas/*.test.js`. Resultado (`SALIDA.md`, paso 2):

```text
$ npm test
# llamada hacia .NET: {"metodo":"TramoActivado","argsJson":"[{\"tipo\":\"tramo-activado\",\"version\":1,\"id\":\"6f1c2a7e-3b9d-4c55-9a40-2d8e1f0b7c31\",\"codigo\":\"RN99990040\",\"momento\":\"2026-12-09T10:40:13.934Z\"}]"}
# El acuse no llegó a .NET: Error: circuito cerrado
…
ok 7 - montar y destruir 100 veces no deja lienzos vivos; montar dos veces deja uno
1..7
# tests 7
# pass 7
# fail 0
[código de salida 0]
```

La línea «El acuse no llegó a .NET» es la tercera prueba: el doble rechaza la llamada y `main.js` la deja en la consola sin una promesa suelta.

**El anfitrión HTML** (`mapa-tramo/anfitrion-html/`). La página y su guion; el servidor de archivos mínimo, `servir.mjs`, sin dependencias, está en la misma carpeta:

```html
<!doctype html>
<!-- mapa-tramo/anfitrion-html/index.html
     El anfitrión HTML: el mapa sin .NET. Carga la SALIDA del proyecto (../dist/), nunca una copia,
     y le pasa a main.js un doble de la referencia .NET que muestra lo que recibiría la página.
     Se sirve desde mapa-tramo/ (npm run anfitrion) y se abre en http://localhost:8080/anfitrion-html/ -->
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Anfitrión HTML · mapa del tramo</title>
  <link rel="stylesheet" href="../node_modules/bootstrap/dist/css/bootstrap.min.css">
  <link rel="stylesheet" href="../dist/leaflet.css">
  <style>#mapa { height: 20rem; }</style>
</head>
<body class="container py-3">
  <h1 class="h4">Anfitrión HTML · mapa del tramo</h1>
  <p>Tocá la línea: el doble de la referencia .NET anota abajo lo que la página recibiría.</p>
  <div id="mapa" class="border"></div>
  <pre id="recibido" class="mt-3" aria-live="polite"></pre>
  <script type="module" src="./anfitrion.js"></script>
</body>
</html>
```

```javascript
// mapa-tramo/anfitrion-html/anfitrion.js
// El guion del anfitrión HTML: invoca a main.js igual que el componente Razor, y nada más.
import { montar, render } from "../dist/main.js";

const recibido = document.getElementById("recibido");

// Doble de la referencia .NET: en lugar de llamar a C#, escribe en la página el método y el acuse.
const referenciaDoble = {
  async invokeMethodAsync(metodo, ...args) {
    recibido.textContent += `${metodo} ${JSON.stringify(args)}\n`;
  },
};

const { vista } = await (await fetch("../fixture/viaje.json")).json();
const contenedor = document.getElementById("mapa");
montar(contenedor, referenciaDoble);
render(contenedor, vista);
```

Bootstrap 5.3.9 sólo da forma a esta página, servido desde `node_modules/`; el panel no lo usa. Servido con `npm run anfitrion &`, en el contenedor de Node, todo lo que pide la página existe (`SALIDA.md`, paso 3): `wget -q -S -O /dev/null http://localhost:8080/anfitrion-html/`, y la misma orden con la ruta de cada archivo, da `200 OK` para la página, `anfitrion.js`, `dist/main.js`, `dist/mapa.js`, `dist/leaflet.css`, el fixture y la hoja de Bootstrap, y `404 Not Found` para un archivo que no existe. Abierta en un navegador, Leaflet dibuja las dos líneas y tocarlas deja en `#recibido` las dos llamadas que recibiría .NET (`SALIDA.md` §11; el tramo, en [T-N4.10.1](#t-n4-10-1)).

**Las pruebas .NET** (`tests/EJ-N4.21.Tramos.Mapa.Tests/`, con bUnit 2.15.2 y NUnit 4.3.2, las de `Directory.Packages.props` de la raíz; NUnit 4.3.2 se publicó el 2024-12-28 y la estable vigente es la 5.0.0, del 2026-09-27, un salto de versión mayor que no se corrió: nuget.org). `NavegadorDePrueba.cs` hereda de `JSRuntime`: anota cada llamada de C# a JavaScript y contesta como el navegador, y su método `LlamarDesdeJavaScript` hace lo que hace Blazor cuando `main.js` llama a `invokeMethodAsync`, con `DotNetDispatcher.BeginInvokeDotNet`. Es lo que enseña la sección, y va entero:

```csharp
// tests/EJ-N4.21.Tramos.Mapa.Tests/NavegadorDePrueba.cs
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.Json.Serialization;
using Microsoft.AspNetCore.Components;
using Microsoft.JSInterop;
using Microsoft.JSInterop.Infrastructure;

namespace Tramos.Mapa.Tests;

/// <summary>
/// Un navegador de mentira detrás del JSRuntime real de .NET. Las llamadas de C# a JavaScript pasan por la
/// misma serialización que en el panel (nombres en camelCase; la referencia .NET viaja como {"__dotNetObject":n})
/// y las de JavaScript a C# entran por el mismo despachador (DotNetDispatcher). Lo único que falta es el JavaScript:
/// en su lugar, este doble anota cada llamada y contesta.
/// </summary>
public sealed class NavegadorDePrueba : JSRuntime
{
    private TaskCompletionSource<DotNetInvocationResult> resultado = new();

    public NavegadorDePrueba()
    {
        // En el panel, el elemento viaja como {"__internalId":"…"}: lo agrega el runtime del circuito, no el JSRuntime base.
        JsonSerializerOptions.Converters.Add(new ElementoComoEnBlazor());
    }

    private readonly TaskCompletionSource dibujado = new(TaskCreationOptions.RunContinuationsAsynchronously);

    public List<string> Anotaciones { get; } = [];

    /// <summary>Se completa cuando el navegador contestó el primer «render» del módulo.</summary>
    public Task Dibujado => dibujado.Task;

    /// <summary>El JSON de los argumentos de la última llamada a cada función del módulo.</summary>
    public Dictionary<string, string?> Argumentos { get; } = [];

    /// <summary>Simula el circuito cerrado: toda llamada al módulo lanza JSDisconnectedException.</summary>
    public bool CircuitoCerrado { get; set; }

    protected override void BeginInvokeJS(long taskId, string identifier, string? argsJson, JSCallResultType resultType, long targetInstanceId)
    {
        var quien = targetInstanceId == 0 ? identifier : $"modulo.{identifier}";
        if (CircuitoCerrado && targetInstanceId != 0)
        {
            Anotaciones.Add($"{quien} → JSDisconnectedException");
            throw new JSDisconnectedException("El circuito se cerró (simulado).");
        }

        Anotaciones.Add($"{quien}({argsJson})");
        Argumentos[identifier] = argsJson;

        // import devuelve una referencia al módulo; el resto, nada. La respuesta llega después, como del navegador.
        var respuesta = identifier == "import" ? """{"__jsObjectId":1}""" : "null";
        ThreadPool.QueueUserWorkItem(_ =>
        {
            DotNetDispatcher.EndInvokeJS(this, $"[{taskId},true,{respuesta}]");
            if (identifier == "render") dibujado.TrySetResult();
        });
    }

    protected override void EndInvokeDotNet(DotNetInvocationInfo invocationInfo, in DotNetInvocationResult invocationResult)
        => resultado.TrySetResult(invocationResult);

    /// <summary>El id con que la referencia .NET viajó en «montar»: es el que usa JavaScript para llamar de vuelta.</summary>
    public long IdDeLaReferencia()
    {
        var argumentos = JsonNode.Parse(Argumentos["montar"]!)!.AsArray();
        return argumentos[1]!["__dotNetObject"]!.GetValue<long>();
    }

    /// <summary>Lo que hace Blazor cuando main.js llama a invokeMethodAsync(metodo, ...args).</summary>
    public Task<DotNetInvocationResult> LlamarDesdeJavaScript(string metodo, long idDeLaReferencia, string argsJson)
    {
        resultado = new(TaskCreationOptions.RunContinuationsAsynchronously);
        DotNetDispatcher.BeginInvokeDotNet(this, new DotNetInvocationInfo(null, metodo, idDeLaReferencia, "1"), argsJson);
        return resultado.Task;
    }
}

/// <summary>Escribe el ElementReference como lo escribe Blazor: {"__internalId":"…"}.</summary>
internal sealed class ElementoComoEnBlazor : JsonConverter<ElementReference>
{
    public override ElementReference Read(ref Utf8JsonReader reader, Type typeToConvert, JsonSerializerOptions options)
        => throw new NotSupportedException();

    public override void Write(Utf8JsonWriter writer, ElementReference value, JsonSerializerOptions options)
    {
        writer.WriteStartObject();
        writer.WriteString("__internalId", value.Id);
        writer.WriteEndObject();
    }
}
```

El convertidor `ElementoComoEnBlazor` es del doble: la forma `{"__internalId":"…"}` del elemento la pone él, para imitar al panel, y por eso no cuenta como medida ([T-N4.10.2](#t-n4-10-2)).

`ProyectoDelBundle.cs` lee el fixture y `build/llamada-hacia-dotnet.json` de `mapa-tramo/`. De `CosturaTests.cs`, la prueba del viaje:

```csharp
// tests/EJ-N4.21.Tramos.Mapa.Tests/CosturaTests.cs (una de sus seis pruebas)
[Test]
public async Task El_viaje_lo_que_main_js_manda_llega_al_EventCallback()
{
    AcuseDeActivacion? recibido = null;
    Pintar(a => recibido = a);
    var llamada = ProyectoDelBundle.LlamadaHaciaDotNet();
    NUnit.Framework.TestContext.Out.WriteLine($"  main.js llamó a «{llamada.Metodo}» con {llamada.ArgsJson}");

    var resultado = await navegador.LlamarDesdeJavaScript(llamada.Metodo, navegador.IdDeLaReferencia(), llamada.ArgsJson);

    NUnit.Framework.TestContext.Out.WriteLine($"  .NET respondió: Success={resultado.Success} {resultado.Exception?.GetType().Name} {resultado.Exception?.Message}");
    Assert.That(resultado.Success, Is.True, resultado.Exception?.Message);
    var esperado = ProyectoDelBundle.Fixture()["acuse"]!;
    Assert.That(recibido, Is.Not.Null);
    Assert.That(recibido!.Tipo, Is.EqualTo(esperado["tipo"]!.GetValue<string>()));
    Assert.That(recibido.Version, Is.EqualTo(Contrato.Version));
    Assert.That(recibido.Id, Is.EqualTo(Guid.Parse(esperado["id"]!.GetValue<string>())));
    Assert.That(recibido.Codigo, Is.EqualTo(esperado["codigo"]!.GetValue<string>()));
    Assert.That(DateTimeOffset.TryParse(recibido.Momento, out _), Is.True);
    NUnit.Framework.TestContext.Out.WriteLine($"  EventCallback recibió: {recibido}");
}
```

Las otras cinco: el import va después del primer render y una sola vez; la vista que sale de C# es la del fixture (`JsonNode.DeepEquals`); un acuse con otra versión no llega; al descartar se destruye el mapa, se libera el módulo y JavaScript ya no puede llamar; con el circuito cerrado, descartar no rompe. Su salida está en [T-N4.10.2](#t-n4-10-2): 6 de 6. El orden importa: `npm test` va antes que `dotnet test`, porque la prueba del viaje despacha lo que dejó la batería; si falta ese archivo, la prueba falla con «Falta …/build/llamada-hacia-dotnet.json: corré «npm test» en mapa-tramo/».

No se transcriben, y están completos en `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/` del repositorio de guías: las otras cinco pruebas de `CosturaTests.cs`, `tests/EJ-N4.21.Tramos.Mapa.Tests/ProyectoDelBundle.cs` (lee dos archivos de `mapa-tramo/`), el proyecto de pruebas `tests/EJ-N4.21.Tramos.Mapa.Tests/EJ-N4.21.Tramos.Mapa.Tests.csproj` (referencia la biblioteca y los cuatro paquetes de prueba, sin versión), `mapa-tramo/anfitrion-html/servir.mjs` y `navegador/viaje.cjs` (el guion del viaje en Chromium, con Playwright). Criterio de esta guía: sostienen las pruebas, pero no son lo que la sección enseña; se copian de la carpeta tal como están.

**La matriz medida** (`SALIDA.md`, paso 9: dónde quedó cada falla según los instrumentos que se corrieron):

| Falla | Batería (`npm test`) | Anfitrión HTML | Pruebas .NET / panel | Dónde está |
| --- | --- | --- | --- | --- |
| F1, nombre del método distinto | pasa | no corrido (navegador) | la del viaje falla: «does not contain a public invokable method with [JSInvokableAttribute("AlActivarTramo")]» | la costura: el literal de un lado |
| F2, artefacto sin target | pasa | — | pruebas verdes; publicado desde limpio: 404 en `_content/Tramos.Mapa/js/main.js` | el registro de estáticos de la biblioteca |
| F3, import en `OnInitializedAsync` | pasa | — | panel: 500 en el prerender, `InvalidOperationException` | el ciclo de vida del componente |
| F4, Node distinto | `npm ci` no arranca: `EBADENGINE` | — | — | la cadena de construcción |
| Sin Node | — | — | `dotnet build` se corta con el mensaje del target | la cadena de construcción |

**La matriz para leer una falla nueva** (criterio de esta guía; la columna del anfitrión HTML se ejercitó en un navegador sólo con el ejemplo sano, `SALIDA.md` §11: ninguna falla provocada pasó por ella):

| Batería | Anfitrión HTML | Pruebas .NET y panel | Dónde buscar |
| --- | --- | --- | --- |
| Falla | — | — | El bundle o `main.js` |
| Pasa | Falla | — | La forma de carga de la página, o el fixture desactualizado |
| Pasa | Pasa | Falla | La costura .NET: nombre del método, ruta `_content/`, registro de estáticos, ciclo de vida, nombres o nulos |
| Pasa | Pasa | Pasa | El anfitrión real: modo de render interactivo, hoja de estilos de Leaflet en el `<head>`, la biblioteca sin referenciar |

#### 5. Preguntas guía

- El clic no llega y no hay error. ¿Qué corrés primero, y qué te dice cada resultado posible de la matriz?
  *Pista:* [T-N4.10.4, parte 2](#t-n4-10-4), la primera pregunta; en la parte 4, «La matriz para leer una falla nueva».
- ¿Por qué la batería prueba `dist/main.js` y no `src/main.ts`? ¿Qué falla se le escaparía si probara la fuente?
  *Pista:* [T-N4.10.4, parte 2](#t-n4-10-4), «La batería»; en la parte 4, el párrafo que abre la batería de la capa de interop.
- Una prueba .NET que llama `AlActivarTramo.InvokeAsync(acuse)` directamente, ¿detecta F1? ¿Por qué la del viaje sí?
  *Pista:* [T-N4.10.4, parte 2](#t-n4-10-4), el «Qué no es» de la primera pregunta; en la parte 4, la prueba del viaje de `CosturaTests.cs`.
- Cambiaste el contrato: ¿qué archivo de datos cambia con él, y qué pruebas lo leen?
  *Pista:* [T-N4.10.4, parte 2](#t-n4-10-4), la segunda pregunta; en la parte 4, `ProyectoDelBundle.cs`.
- ¿Cuándo no aplica? Con un módulo propio sin construcción ni vuelta a C# ([T-N4.6.1](#t-n4-6-1)), las pruebas de bUnit del lado C# y el navegador alcanzan; los tres instrumentos son para una costura con dos construcciones.
  *Pista:* [T-N4.10.4, parte 2](#t-n4-10-4), la primera pregunta, y [T-N4.10.3](#t-n4-10-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Lo abrí en el navegador y anduvo» | Batería, pruebas .NET y, cuando se pueda, el navegador, cada uno con su salida |
| La batería importa `src/main.ts` | La batería carga `dist/main.js`, el archivo que se sirve |
| El anfitrión HTML trae su propia copia de `main.js` | Carga `../dist/main.js` del proyecto |
| La prueba .NET invoca el `EventCallback` y se presenta como prueba de la costura | La prueba .NET despacha la llamada de `main.js` por `DotNetDispatcher` |
| Cada lado con su propio ejemplo de datos | Un fixture que leen los tres instrumentos |

**Antipatrones.** Tocar código antes de leer la matriz. Una batería que lee archivos del proyecto .NET (se rompe al mover el bundle). Un fixture viejo con un contrato nuevo: los instrumentos siguen verdes contra lo que ya no corre.

**Puntos clave.**
- Tres instrumentos, cada uno sin el otro lado: batería, anfitrión HTML y pruebas .NET.
- Un fixture común une las dos mitades; la llamada que deja la batería la despacha la prueba .NET.
- La matriz ubica la falla por el patrón de resultados, antes de tocar código.
- El navegador sigue siendo una verificación aparte; en EJ-N4.21 corrió con Playwright (`navegador/viaje.cjs`).

#### 7. Anexo

Plantilla comentada de la verificación de una costura:

| Campo | Pregunta que lo completa | En EJ-N4.21 |
| --- | --- | --- |
| Fixture | ¿Qué vista manda .NET y qué acuse vuelve? ¿Quién lo actualiza cuando cambia el contrato? | `fixture/viaje.json` |
| Batería | ¿Prueba el artefacto o la fuente? ¿Corre sin navegador ni .NET? | `npm test`, sobre `dist/main.js` |
| Anfitrión HTML | ¿Carga la salida del proyecto? ¿Qué escribe el doble? | `anfitrion-html/`, `#recibido` |
| Pruebas .NET | ¿La vuelta pasa por el despachador de Blazor? ¿Compara la vista con el fixture? | `CosturaTests.cs`, 6 pruebas |
| Orden | ¿Qué corre antes, y qué archivo pasa de un lado al otro? | `npm test` → `build/llamada-hacia-dotnet.json` → `dotnet test` |
| Navegador | ¿Se capturó el viaje completo? | Sí, en Chromium: `navegador/viaje.cjs` y `capturas/` |

**Lista de verificación.**
- [ ] `npm test` da código de salida 0 sin navegador ni .NET.
- [ ] La batería carga `dist/main.js`, y el anfitrión HTML también.
- [ ] La prueba .NET del viaje despacha la llamada que dejó la batería.
- [ ] La vista que serializa C# es, campo por campo, la del fixture.
- [ ] Cada falla provocada tiene su fila en la matriz, con su salida.
- [ ] El viaje en un navegador está capturado o declarado SIN VERIFICAR.

**Fuentes.**
- `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/SALIDA.md` del repositorio de guías, pasos 2, 3, 6, 9 y 10 (corrida del 2026-12-09).
- bUnit 2.15.2, https://www.nuget.org/packages/bunit (consultada el 2026-12-08).
- NUnit 4.3.2, https://www.nuget.org/packages/NUnit/4.3.2 (consultada el 2026-12-09): fecha de la versión y estable vigente, en el historial de versiones.
