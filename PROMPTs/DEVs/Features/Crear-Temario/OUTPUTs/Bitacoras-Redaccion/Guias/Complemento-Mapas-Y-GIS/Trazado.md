| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | C-MAP · Complemento · Mapas y GIS · núcleo N9 (`ART` §5.8.2) |
| Fase | 1138 (etapa 0), carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 |
| Secciones de `ART` 2.1 leídas | §0; §2.1 a §2.3; §3.1; §3.3; §4.1 a §4.3 (con §4.4 a §4.6 por `grep` de N9); §5.8.2 entera; §5.1.5 (U-N4.10, la costura) y §5.7.1 (K-N13.3, U-N13.8) en lo que tocan a N9; §6 (N9, «Dónde viven», EJ-N9.6 sobre EJ-N4.21); §7 (I0, I6, I7, ID-3, PdC-5); §9 («Correcciones de texto», N9 §1.4); §10 y §10.1 por `grep` de N9 |
| Otras fuentes leídas | `PLAN` §4, §5 y §6 enteros; `MR` y `PL` enteros; N9 1.1 §0 a §12; `ENM-E` E4, E6 y E9; `T09` (índice); `REV` AJ-2 y AJ-6; `NI` §3.2 (filas EJ-N9) y §6 (PdC-5); `Fases-Construccion.md` §2 y §3 (ruta en §8) |

# Trazado del complemento «Mapas y GIS»

Siglas y reglas: las de `EXP2/evidencia/002-carta-constructora-version-2-1.md` §1 a §3 y las de `ART` §0. Propias de este trazado:
- `FPT` = el Plan de Trabajo completo (`ART` §0). **N9 lo llama `PLAN:`**: en las fuentes de abajo, `FPT:Lnn` es el mismo número de línea que N9 cita como `PLAN:Lnn`. `PLAN`, aquí, es siempre el Plan de Desarrollo.
- `PG` = `PV/ia-db/indexes/05_GLOSARIO-Y-REFERENCIAS.md` (en N9, `P:indexes/05_…`); `PC`, `PA`, `PM`: `ART` §0.
- `T09` = `CT/ARTIFACTs/Temas/09-Mapas-Y-GIS.md`; `RG-MAP` = `RG/Guias/Complemento-Mapas-Y-GIS/`; `EJ-MAP` = `RG/Ejemplos/Complementos/Mapas/` (propuesta, §3).
- URLs abiertas hoy (2026-12-08): `OSM-TILES` = https://operations.osmfoundation.org/policies/tiles/; `QGIS-RM` = https://qgis.org/resources/roadmap/. Medida [E1]: `NUGET` de `mapsui` (`api.nuget.org/v3-flatcontainer/mapsui/index.json`, 200). Las de N9 (`PGIS-GEO`, `LF-GJ`, `NPG-NTS`, abiertas el 2026-12-06) y `LF-INS`, `LF-REF`, `MS-JS` (`ART` §0).

## Índice

0. [Voces y lo que objetaron](#0-voces-y-lo-que-objetaron)
1. [La ficha de la guía](#1-la-ficha-de-la-guía)
2. [El índice de la guía](#2-el-índice-de-la-guía)
3. [La tabla de capítulos](#3-la-tabla-de-capítulos)
4. [Las remisiones](#4-las-remisiones)
5. [Las plantillas y los anexos](#5-las-plantillas-y-los-anexos)
6. [El concepto de la lámina](#6-el-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [El orden de escritura](#8-el-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [El ajuste de `MR` y de `PL`](#10-el-ajuste-de-mr-y-de-pl)
11. [Control de cambios](#11-control-de-cambios)

## 0. Voces y lo que objetaron

| Voz | Qué aportó | Qué objetó y cómo quedó |
| --- | --- | --- |
| V-GIS | El hilo del complemento: la ubicación tiene dos datos (progresiva y geometría) y la geometría sólo mide con un SRC declarado (N9 §2; `PGIS-GEO`) | Que la lámina dibuje «el mapa» sin el SRC: el SRC va como elemento propio (§6, E7) |
| V-EDM | Reordenar secciones de dos capítulos para que ninguna nombre algo posterior (§2) | Ids fuera de orden: se acepta, el id es ancla (`PLAN` §5.1) |
| V-ACA | Las marcas partidas de `ART` (conceptual esencial, práctica complementaria) en la línea de cabecera | La marca de una palabra de `PL` §4 no alcanza: ajuste de `PL` (§10) |
| UX | La lámina: el mismo tramo visto por el técnico en QGIS, quien consulta en el panel y la cuadrilla en el camino | Que repita la costura de la guía 1: queda como rótulo de remisión |
| V-NOV | Dónde se pierde: «SRC», «progresiva», «tesela», «GeoJSON», «capa publicada», «baja», «claves de cruce», «KMZ» | Cada uno se explica en su primer uso y entra al glosario. El índice (§2) conserva los títulos fijos de `ART`, y la línea de cada capítulo glosa en pocas palabras cada sigla o término técnico la primera vez que aparece; la lámina dice «claves de cruce» con lo que son (código de ruta, código de tramo, progresiva) |

## 1. La ficha de la guía

**Para quién.** El practicante que trabaja sobre la ubicación del tramo: en el Plan, el perfil A («geometría del tramo y patrón de capa publicada; mapa con control de tipos») y el C («alta y corrección desde QGIS; … guía del flujo QGIS ↔ sistema») en su ampliación (`PC:L275`, `L277`, citados en N9 §1.3) [E2]. Además, quien lee las guías 3 y 5 en el escenario E3, y quien construye la app de la guía 7, que pide U-N9.5 (`ART` §4.1.1, fila del complemento; §5.7.1, U-N13.8) [E2]. Actores del marco: técnico QGIS, consulta (nivel 1), carga (nivel 2) y, en U-N9.5, la cuadrilla de la extensión `X` (`MR` §4).

**Qué deja.**
- la tabla que clasifica cada pieza del proyecto como API de mapas o GIS (U-N9.1);
- la ficha del tramo sintético: tipo de geometría, SRC y la regla progresiva–geometría escrita para el diccionario (U-N9.2);
- QGIS conectado a PostGIS con dos cuentas, una edición con fecha y autor y la capa publicada sin bajas (U-N9.3);
- el componente de mapa del panel con el fondo OSM, la atribución visible y el control de dos tipos (U-N9.4);
- las secciones A y C del estudio de factibilidad, con forma de registro de decisión (T-N9.4.5, T-N9.3.5; `FPT:L1376`) [E2];
- el informe del mapa sin conexión en el teléfono: Leaflet en el contenido, de dónde salen las teselas y por qué se descarta ArcGIS (U-N9.5).

**Qué hay que saber antes.**

| Para | Qué | Dónde se aprende |
| --- | --- | --- |
| El complemento | El glosario del caso: tramo, ruta, progresiva | `MR` §9 |
| U-N9.1, U-N9.2 | Nada técnico | — |
| U-N9.3 (práctica) | Cuentas por vía; geometría persistida; PostGIS en contenedor | Guía 1: T-N2.2.2, T-N2.2.3 (U-N2.2). Complemento de Entorno: U-N6.2 |
| U-N9.4 (construcción) | Regla de dependencia; el endpoint; interop con JS; la costura por bundle JS | Guía 1: U-N1.3, U-N3.1, U-N4.6, U-N4.10 |
| U-N9.5 | El cliente sin conexión (C2) | `MR` §3; guía 1, U-N4.8, que remite a la guía 7 (K-N13.1) |

**Rutas de lectura que lo usan** (`ART` §4.3.2: «Los complementos se leen en el paso de cada ruta que los usa») [E2]:
- **RL-1**, en el paso de la guía 3, antes de U-N7.3: sólo U-N9.1 y U-N9.2, porque T-N7.3.2 los toma. **RL-2** no lo usa: ninguna unidad de la guía 5 pide N9. Ni la 3 ni la 5 usan E3 (`ART` 2.1.1 §4.1.1 y §4.3.2, erratas E1 y E11; esta línea contradecía la de «guía 3» en §4);
- **RL-4**, la PPS (`ART` §4.3.3): U-N9.1 → U-N9.2 sin T-N9.2.5 en T1–T2; T-N9.3.5 y T-N9.4.5, con su base T-N9.3.1, T-N9.3.2, T-N9.4.1 y T-N9.4.3, en T3, sólo en lo conceptual; la práctica de U-N9.3 y U-N9.4 y T-N9.2.5 hasta las 136 h; U-N9.5, opcional;
- **RL-6**, la extensión móvil: U-N9.5, con su cadena de prerrequisitos (`ART` §5.8.2, L1342 y L1345): U-N9.1 → U-N9.2, y U-N9.4 sólo en lo conceptual (T-N9.4.1, T-N9.4.3 y T-N9.4.5). La construcción de U-N9.4, que pide T-N9.3.3, no hace falta para leer U-N9.5, que es conceptual y opcional (criterio de este trazado);
- **RL-5**, por pregunta. RL-3 no lo usa.

**Escenarios.** E3 es el central (edición desde QGIS con cuenta propia). También E1 y E2 (el tramo y el bacheo en el mapa), E5 (mapa sin señal) y E6 (agrupamiento en la revisión) (`ART` §2.1 y §5.8.2) [E2]. E4 no tiene unidad de N9: la base del «desde cero» es de N6.

## 2. El índice de la guía

Como lo ve el lector. Un capítulo por unidad, una sección por tema. El orden de las unidades es el de sus prerrequisitos (`ART` §5.8.2, columna «Prerreq.»): U-N9.2 pide U-N9.1; U-N9.3, U-N9.2; U-N9.4, T-N9.3.3; U-N9.5, U-N9.2 y U-N9.4. Dentro de U-N9.3 y U-N9.4 el orden de las secciones no es el de los ids (motivo debajo de cada capítulo).

**U-N9.1 Mapas, APIs de mapas y GIS** — ¿Necesito sólo mostrar dónde está algo, o también gestionarlo y analizarlo por su ubicación, y qué pieza del proyecto hace cada cosa? (API de mapas: la que muestra; GIS o SIG, sistema de información geográfica: el que gestiona y analiza)
- T-N9.1.1 API de mapas
- T-N9.1.2 GIS / SIG
- T-N9.1.3 Piezas en el esquema de capas

**U-N9.2 Geometría, progresiva, SRC, KML/KMZ** — ¿Cómo describo dónde está un tramo y qué forma tiene, de modo que la base lo mida en metros y que la red del sistema viejo pueda entrar? (SRC: el sistema de referencia de coordenadas, que dice en qué unidad se mide; KML y KMZ: los archivos que exporta Google Earth)
- T-N9.2.1 Geometría y tipo por capa
- T-N9.2.2 Progresiva frente a geometría
- T-N9.2.3 SRC
- T-N9.2.4 KML y KMZ
- T-N9.2.5 Leer el KMZ desde código

**U-N9.3 PostGIS y QGIS por los datos** — ¿Cómo corrige un técnico el dibujo de un tramo desde QGIS, sin programar, sin saltear las reglas y dejando quién y cuándo? (QGIS: el programa de escritorio del técnico; PostGIS: la extensión de la base que guarda y mide geometrías; «por los datos»: QGIS se conecta a la base, sin código de por medio)
- T-N9.3.1 Integración por datos
- T-N9.3.2 Cuentas y permisos
- T-N9.3.5 Google Earth → KMZ → QGIS
- T-N9.3.3 Capa publicada
- T-N9.3.4 Reglas espaciales en la base

*Orden:* T-N9.3.5 sube después de T-N9.3.2 porque se apoya sólo en T-N9.3.1, T-N9.3.2 y T-N9.2.4, y así las tres secciones esenciales en lo conceptual quedan juntas para la ruta RL-4 (`ART` §4.3.3, T3). No es el criterio de U-N9.4 porque la base que `ART` le da a T-N9.3.5 es T-N9.3.1 y T-N9.3.2 (`ART` L1343 y L1358; N9 §4.3, L193: «T-N9.3.5 y, como su base, T-N9.3.1 y T-N9.3.2»), sin T-N9.3.3 ni T-N9.3.4. El registro de la sección C deja abiertas, en una línea cada una, «qué capa se publica» y «qué frena la base si QGIS escribe directo», con remisión a T-N9.3.3 y T-N9.3.4 y a P-ENM-A.1, sin explicarlas.

**U-N9.4 Leaflet con OSM en el panel** — ¿Cómo ve quien usa el panel los tramos sobre un fondo de calles, con qué condiciones de uso, y cómo se cambia la librería sin tocar el resto? (Leaflet: la librería de mapas del navegador; OSM, OpenStreetMap: el fondo de calles; GeoJSON: el formato de texto en que viaja la capa)
- T-N9.4.1 Leaflet y fondo OSM
- T-N9.4.6 Condiciones de uso del fondo
- T-N9.4.7 De la capa en C# a la librería
- T-N9.4.2 Capa GeoJSON y control de tipos
- T-N9.4.4 Coloreo por un dato
- T-N9.4.3 Mapa como componente aislado
- T-N9.4.5 Leaflet frente a MapLibre

*Orden:* el fondo y sus condiciones van juntos; la capa que entrega la API va antes de cómo se filtra y se pinta; el aislamiento va antes de la decisión de cambiar, que lo usa («El aislamiento de T-N9.4.3 es lo que hace barato el cambio», N9 §4.4), y T-N9.4.5 va última porque su pregunta guía nombra el control de tipos y el coloreo. La ruta RL-4 salta de T-N9.4.1 a T-N9.4.3 y T-N9.4.5; T-N9.4.5 resume en una línea lo de T-N9.4.2 y T-N9.4.4 que usa. Cierra el capítulo EJ-N9.I, el tramo de punta a punta.

**U-N9.5 Mapa en el campo y proximidad** — ¿Qué necesita el mapa para andar en el camino sin señal, y cuándo dos observaciones cercanas son el mismo problema? (tesela: cada recorte cuadrado de imagen con que se arma el fondo; contenido: la parte de la app que corre en Blazor WebAssembly, donde va el mapa con Leaflet por bundle JS; ArcGIS: una plataforma comercial que se descarta)
- T-N9.5.1 Teselas sin conexión
- T-N9.5.2 Leaflet en el contenido y el descarte de ArcGIS
- T-N9.5.3 Proximidad

Cuenta: 5 unidades y 23 temas de `ART` §5.8.2 (L1341-L1371), una vez cada uno [E1: `grep -c` de las filas `| U-N9` (5) y `| T-N9` (23)]. No hay alias en N9.

## 3. La tabla de capítulos

Estados (`ART` §0): todos los ejemplos de N9 son **AC** («No hay ningún ejemplo existente», `ART` §5.8.2). Carpetas: `EJ-MAP/EJ-N9.k-<Nombre>/`, cada una con `README.md`, `src/`, `tests/` y `SALIDA.md` (`ART` §6). Los nombres son PROPUESTA DEL TRAZADO, cortos por MAX_PATH (`PLAN` §5.5). Largo: unos 6.000 caracteres por sección (de 4.000 a 8.000), **SIN MEDIR** hasta el piloto.

| Capítulo | Secciones | Marca PPS (`ART` §5.8.2) | Esc. | Ejemplos: id · estado · carpeta | Fuentes de quien escribe (ruta y sección) | Largo |
| --- | --- | --- | --- | --- | --- | --- |
| U-N9.1 | T-N9.1.1, T-N9.1.2, T-N9.1.3 | esencial, las tres (relevamiento con geometría) | E1, E3 | EJ-N9.1 · AC · `EJ-N9.1-Piezas/`, sin código: tabla `.md` en la solución (`ART` §6) | N9 §4.1 y §7.1 (K13: el patrón de `MAP`, no su dominio); `T09` §3.1; `MAP:L14-L117`; `PC:L221`, `L232-L235`; `PG:L88`, `L94`; `S:indexes/00_MASTER-INDEX.md:L37`, sólo contraste; `MR` §9 | 18.000 (12.000–24.000) |
| U-N9.2 | T-N9.2.1 a T-N9.2.5 | esencial; T-N9.2.5 complementario, su importación opcional | E1, E2, E3 | EJ-N9.2 · AC · `EJ-N9.2-Largo-En-Metros/` (T-N9.2.1–3); EJ-N9.3 · AC · `EJ-N9.3-KMZ-En-QGIS/` (T-N9.2.4); EJ-N9.10 · AC · `EJ-N9.10-Leer-KMZ/` (T-N9.2.5, rama que no se integra) | N9 §4.2 y §6 («Respuesta a N2»); `T09` §3.2; `FPT:L1611-L1617`, `L2389`, `L695-L697`, `L1313-L1314`, `L1669-L1670`; `PG:L87`, `L111`; `PC:L195`, `L235`; `IDEA:L76`; `S:indexes/07_MODELO-DE-DATOS.md:L64`, `L137`, contraste; `PGIS-GEO`; `NPG-NTS`; guía 1, T-N2.2.3 | 30.000 (20.000–40.000) |
| U-N9.3 | T-N9.3.1, T-N9.3.2, T-N9.3.5, T-N9.3.3, T-N9.3.4 | esencial T-N9.3.1, T-N9.3.2 y T-N9.3.5 en lo conceptual (T3); práctica y T-N9.3.3, T-N9.3.4, complementario | E3 (EJ-N9.5, también E2) | EJ-N9.4 · AC · `EJ-N9.4-QGIS-Dos-Cuentas/` (T-N9.3.1–2); EJ-N9.5 · AC · `EJ-N9.5-Capa-Publicada/` (T-N9.3.3–4): deja la capa publicada y la regla en la base, comprobadas con la consulta en `SALIDA.md`; la prueba automatizada de provincia y de la cuenta de consulta remite a EJ-N5.13 (T-N5.4.2) y no se repite | N9 §4.3; `T09` §3.3; guía 1, T-N2.5.1 (fecha y autor: «mecanismo: lo decide el ADR de T3», `ART` L739) y el ADR de U-N1.7 (P-14, `ART` L572); `PA:L218-L227`, `L253-L262`; `PG:L79`, `L82-L83`; `PC:L235`; `FPT:L151-L153`, `L593-L595`, `L862`, `L1326`, `L1336-L1339`, `L1376`, `L1618`, `L1675-L1688`; `ART` §4.6, «Cuentas por vía» (L586); guía 1, T-N2.2.2 y T-N1.4.3; guía 2, T-N5.4.2; la referencia oficial de PostGIS para las funciones, A CONSTRUIR (P-11) | 30.000 (20.000–40.000) |
| U-N9.4 | T-N9.4.1, T-N9.4.6, T-N9.4.7, T-N9.4.2, T-N9.4.4, T-N9.4.3, T-N9.4.5 | esencial T-N9.4.1, T-N9.4.3 y T-N9.4.5 en lo conceptual (T3); construcción complementaria; T-N9.4.4 opcional (Etapa 2) | E1, E2 | EJ-N9.6 · AC · `EJ-N9.6-Mapa-Tramos/`, **sobre EJ-N4.21** (`ENM-E` E6; T-N9.4.1–2, T-N9.4.6–7); EJ-N9.7 · AC · `EJ-N9.7-Mapa-Aislado/` (T-N9.4.3); EJ-N9.I · AC · en `RG/Integracion/ID-3-Tramo-En-El-Mapa/` (U-N9.2–4; propuesta, §9) | N9 §4.4; `ENM-E` E6; `ART` §5.1.5, U-N4.10 (la compuerta del fondo); `T09` §3.4; `PC:L221`, `L234`; `PA:L219`, `L223`; `PG:L88`, `L90`; `FPT:L353-L355`, `L593-L594`, `L1351-L1353`, `L1376`, `L1679-L1680`, `L2181-L2193`; `LF-INS` (1.9.4); `LF-GJ`, sólo el concepto: la página es de la 2.0 beta; `MAP:L113`; `OSM-TILES`; `LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/90-Guias-de-la-Industria/Zalando-y-otras.md:L125`; `MS-JS`; `SALIDA.md` de EJ-N4.21 | 42.000 (28.000–56.000) |
| U-N9.5 | T-N9.5.1, T-N9.5.2, T-N9.5.3 | opcional | E5, E6 | EJ-N9.8 · AC · `EJ-N9.8-Mapa-Sin-Conexion/` (T-N9.5.1–2: Leaflet en el contenido con teselas propias; si llegan por el canal OTA o por el servidor del producto, abierto, `ART` §10); EJ-N9.9 · AC · `EJ-N9.9-Agrupar-Por-Radio/` (T-N9.5.3) | N9 §4.5 y §7.3; `T09` §3.5; `ART` §5.8.2, «El mapa en el teléfono», y §5.7.1, K-N13.3; `IDEA:L105-L106`, `L130-L141`, `L168-L170`, `L181-L182`, `L197`, `L376-L385`; `PM:L95-L97`; `MAP:L49`; `OSM-TILES`; `INS-UIC:L55-L56`, `LF-LIC` y `NPM-LF` (`ART` §0, 2.1.2) | 18.000 (12.000–24.000) |

**Notas de la tabla.**
- **Lo privado** (`PLAN` §5.5 y §5.7). U-N9.4 no usa `KB-BJS`: la costura se ancla en el `SALIDA.md` de EJ-N4.21 y en `MS-JS`, en una línea con remisión a U-N4.10.
- **El dominio de `MAP`** (K13): reclamos municipales y Google Maps no pasan a la guía. Se toma el patrón y se reemplaza con el caso (N9 §7.1).
- **Lo que falta en las fichas** (`ART` §4.6, L583-L586). T-N9.3.2 va «sin pregunta propia»: cita la de T-N2.2.2 y la aplica a QGIS. Las filas de T-N9.2.3, T-N9.3.4, T-N9.4.3, T-N9.4.4, T-N9.4.6 y T-N9.5.1 a T-N9.5.3 no traen el «qué no es» en `ART`: se toma del vecino que da N9 §4 en su tabla de preguntas (por ejemplo, T-N9.2.3: «la unidad de la columna»; T-N9.5.1: «el GPS, que sí anda sin datos»). G1 lo exige.
- **Versiones** (`ART` §3.1). Leaflet **1.9.4** (K-I.5, `LF-INS`). QGIS: la LTR vigente es la **3.44.16**; la página dice «Currently available binaries: LTR 3.44.16 and Latest 4.4.0», con la 3.44.17 prevista para el 2026-12-18 (`QGIS-RM`, 2026-12-08). No hay versión de referencia en los laboratorios: se fija la LTR vigente con su fecha y la corrida del piloto la confirma (regla de `ART` §3.1). Mapsui ya no se usa: desde la 2.1.2, U-N9.5 va con Leaflet en el contenido (`INS-UIC:L55-L56`). Queda como registro del 8/12: Mapsui **5.2.0**, la última estable, y la 5.3.0-beta.1 (`NUGET`, 2026-12-08) [E1]. La imagen de PostGIS es de T-N6.2.2 (SIN VERIFICAR allí). MapLibre GL JS entra sólo como comparación: si se nombra una versión, va SIN VERIFICAR.
- **Fuentes anteriores a la 2.0** (`ART` L1375). `T09` es anterior a la 2.0: tiene desactualizadas §1, §5 y §7, el prerrequisito de U-N9.4, T-N9.4.7 y EJ-N9.6. N9 §4.4 (L225) da el prerrequisito de U-N9.4 sin U-N4.10. Si chocan, rigen `ART` §5.8.2 y `ENM-E` E6.

## 4. Las remisiones

**Lo que el complemento toma** (resumen en una o dos líneas y remisión a la sección dueña; `PLAN` §5.1):

| Toma | De | Lo resume así |
| --- | --- | --- |
| Cuentas de base por vía | Guía 1, T-N2.2.2 | «Cada vía escribe con su cuenta; la de la aplicación no toca geometría». T-N9.3.2 cita su pregunta y la aplica a QGIS |
| Geometría persistida, NetTopologySuite | Guía 1, T-N2.2.3, con EJ-N2.10 (rango EJ-N2.7 a 2.13 de `ART` §6; ficha en N2 §5) | La columna la declara N2; el complemento fija el tipo y el SRC (N9 §6) |
| QGIS escribe directo en las tablas | Guía 1, T-N1.4.3 | Por eso la regla vive en la base (T-N9.3.4) |
| Fecha y autor, baja lógica | Guía 1, U-N2.5 (T-N2.5.1) y el ADR de U-N1.7 | La edición de QGIS deja autor; la baja saca el tramo del mapa. El mecanismo del autor lo decide el ADR (`ART` L739; P-14, L572); aquí se comprueba |
| El registro de decisión | Guía 1, U-N1.7 (T-N1.7.1, T-N1.7.2) y su `Plantilla-ADR.md` | Forma de las secciones A y C (T-N9.4.5, T-N9.3.5) |
| Regla de dependencia | Guía 1, U-N1.3 | El mapa como adaptador detrás de una abstracción (T-N9.4.3) |
| El endpoint de sólo lectura | Guía 1, U-N3.1 | Entrega la capa que el mapa muestra |
| Interop con JS y la costura | Guía 1, U-N4.6 y U-N4.10 (T-N4.10.2), con EJ-N4.21 | **Cómo cruza** es de N4; este complemento es dueño de **qué capa cruza**: GeoJSON, fondo y atribución (`ENM-E` E6; `ART` §4.1.1) |
| PostGIS en contenedor | Complemento de Entorno, U-N6.2 (T-N6.2.2) | La base de EJ-N9.4 y EJ-N9.5 |
| Pruebas contra PostGIS | Guía 2, U-N5.4 (T-N5.4.2, EJ-N5.13) | Las pruebas de consulta, técnico y provincia viven allí; aquí, sus criterios. EJ-N9.5 no repite la prueba automatizada de EJ-N5.13 |
| Historia y spec | Guía 3, U-N7.3; guía 5, N8 | Metodología de cada capítulo: las pruebas del Anexo B como criterio de aceptación (B) o de la spec (C) |
| El cliente sin conexión | Guía 7, U-N13.3 y U-N13.6 (vía U-N4.8, K-N13.1) | U-N9.5 sólo trata el mapa; la captura es de la guía 7 |

**Lo que otras piezas toman del complemento:**
- **guía 1:** T-N2.2.3 remite el SRC a U-N9.2 (T-N9.2.3); T-N4.10.2 remite la capa, el fondo y la atribución a T-N9.4.6 y T-N9.4.7; la construcción de U-N9.4 sigue a U-N4.10 (`ART` §5.1.5);
- **guía 2:** U-N5.4 usa los criterios de T-N9.3.3 y T-N9.3.4 (EJ-N5.13). Como G2 se escribe antes (1149) que este complemento (1150), los toma de `ART` §5.8.2 (L1359-L1360) y de la fila «Entrega N5» de N9 §6 (L311: «fuera de la provincia, capa sin bajas, la aplicación no pisa a QGIS»), no de la sección escrita (cruce para V-COO, §9);
- **guía 3:** T-N7.3.2 toma U-N9.1 y U-N9.2, el vocabulario de la geometría del relevamiento de T1 (G3 §4). Ni la 3 ni la 5 usan el escenario E3 (G3 §9.4, cruce 4; G5 §9.3, cruce 2): la fila de `ART` §4.1.1 (L365) que lo decía se corrigió en la 2.1.1 (E1; Coordinación R6 y §3.4);
- **guía 7:** U-N13.8 pide U-N9.5. K-N13.3 quedó resuelta en la 2.1.2: el mapa del teléfono va en el contenido, con Leaflet por bundle JS (respuesta U-4; `ART` §5.7.1 y §10);
- **la etapa 4:** ID-3 y PdC-5 se arman con EJ-N9.I y su base (`NI` §6; `ART` §7);
- **`00-Temario`:** la capacidad 15 del proyecto, licencias y avisos, cita T-N9.4.6 (`ART` §4.5).

Recíprocas que V-COO busca en los otros trazados: las de guía 1, guía 2, guía 7 y Entorno de esta lista. Las guías 3 y 5 listan a este complemento entre quienes las toman: la historia con criterios (U-N7.3) y la spec (N8), en la metodología de cada capítulo (Coordinación R6).

## 5. Las plantillas y los anexos

`PLAN` §5.3 no le asigna plantillas a los complementos. Se propone una, y el resto se remite:

| Archivo | Campos | Se presenta en |
| --- | --- | --- |
| `RG-MAP/Plantilla-Ficha-De-Capa.md` (PROPUESTA DEL TRAZADO; la aprueba quien pidió con el trazado) | capa; tipo de geometría (uno solo); SRC declarado y quién lo confirma; regla progresiva–geometría (texto para el diccionario); unidad del largo; claves de cruce; cuentas que escriben y que leen; ¿publicada? (sin bajas); reglas que la base frena | Parte 7 de T-N9.2.1 (se llena tipo, SRC y regla) y de T-N9.3.3 (se completan cuentas, claves y publicación). Es el artefacto de la evaluación de U-N9.2, «ficha del tramo sintético» (`ART` §5.8.2) |
| `Plantilla-ADR.md`, de la guía 1 | los suyos | Parte 7 de T-N9.3.5 y T-N9.4.5: se remite y se comenta, sin copiarla |

**Listas de verificación**, dentro de la parte 7 de su sección, sin archivo propio: atribución y uso del fondo (T-N9.4.6: atribución visible, sin descarga masiva ni prefetch, nada sin conexión contra `tile.openstreetmap.org`; `OSM-TILES`); geometría aceptable (T-N9.2.3: SRC declarado y largo con unidad, el criterio de `ART` §5.8.2). No hay anexo de consulta rápida.

## 6. El concepto de la lámina

**La pregunta que abre el recorrido:** «¿Sólo mostrar dónde está, o también gestionarlo por su ubicación?» (la pregunta 1 de la cadena de N9 §3.2).

**Las preguntas en orden, con su artefacto** (N9 §3.2, tal como el mapa-simple encadena pregunta, artefacto y flecha):

| # | Pregunta | Artefacto | Capítulo |
| --- | --- | --- | --- |
| 1 | ¿Sólo mostrar, o también gestionar y analizar? | La pieza que elige cada necesidad | U-N9.1 |
| 2 | ¿Con qué se ubica un bache sin coordenada? | Ruta + km | U-N9.2 |
| 3 | ¿Cómo le describo a la computadora la forma del tramo? | Una línea por tramo, un tipo por capa | U-N9.2 |
| 4 | ¿Cómo sé que el largo sale en metros? | El SRC único declarado | U-N9.2 |
| 5 | ¿En qué archivo llega hoy la red? | El KMZ de entrada | U-N9.2 |
| 6 | ¿Dónde se guarda para que la base la mida y la valide? | La tabla con columna espacial | U-N9.3 |
| 7 | ¿Cómo corrige un técnico sin perder quién lo hizo? | Edición con fecha y autor | U-N9.3 |
| 8 | ¿Qué ve quien sólo consulta? | La capa publicada sin bajas | U-N9.3 |
| 9 | ¿Cómo lo ve el usuario del panel sin instalar nada? | El componente de mapa | U-N9.4 |
| 10 | ¿Y la cuadrilla, en el camino y sin señal? (opcional) | El mapa del tramo en el teléfono | U-N9.5 |

**Qué se ve primero.** Un tramo dibujado como una línea sobre un fondo de calles, con dos etiquetas que apuntan al mismo tramo: «progresiva» y «geometría». Es lo que el novato no distingue y lo que ordena el resto.

**Las hermanas.** `PLAN` §5.2 no le da hermana. Se propone que comparta con la lámina de la guía 1 el dibujo del stack, donde la base (PostGIS) y el componente de mapa ocupan su lugar en las capas. Sólo esta pieza la pide: es un cruce para V-COO (§9). Con la LC-00 comparte la metáfora de la red vial, según su veredicto: «**Se elige A** (lectura rápida, valor artístico); su criterio 4 lo cubren los injertos», entre ellos «las preguntas literales» (`CT/OUTPUTs/Laminas/LC-00-Conjunto/conceptos/Veredicto-y-Especificacion.md` §2, L23 y L26). Por eso los elementos de abajo llevan las preguntas con su texto. No dibuja la costura: la nombra. El ajuste de la tarjeta N9 de LC-00 va en §10.

**Los elementos, con su texto exacto** (15). Del 2 al 11 son los pares «¿pregunta? → artefacto» de la tabla de arriba, en su orden:
1. Título: «Mapas y GIS: dónde está el tramo y quién lo ve»
2. Apertura: «¿Sólo mostrar dónde está, o también gestionarlo por su ubicación? → API de mapas: muestra · GIS: gestiona y analiza»
3. «¿Con qué se ubica un bache sin coordenada? → Progresiva: ruta + km, el dato de negocio»
4. «¿Cómo le describo a la computadora la forma del tramo? → Geometría: una línea por tramo, un tipo por capa»
5. «¿Cómo sé que el largo sale en metros? → Un SRC para todo: metros, no grados»
6. «¿En qué archivo llega hoy la red? → El KMZ que exporta Google Earth»
7. «¿Dónde se guarda para que la base la mida y la valide? → PostGIS: guarda, mide y frena lo que cae fuera de la provincia»
8. «¿Cómo corrige un técnico sin perder quién lo hizo? → QGIS con su cuenta: queda fecha y autor»
9. «¿Qué ve quien sólo consulta? → Capa publicada: sin bajas, con el código de ruta, el de tramo y la progresiva para cruzarla con otros datos»
10. «¿Cómo lo ve el usuario del panel sin instalar nada? → Leaflet + OpenStreetMap: el componente de mapa»
11. «¿Y la cuadrilla, en el camino y sin señal? (opcional) → El mapa del tramo en el teléfono, con teselas propias»
12. Sobre el tramo: «El mismo tramo, dos datos: progresiva y geometría»
13. «© OpenStreetMap a la vista: condición para usar el fondo»
14. «Componente aislado: cambiar de librería sin tocar las páginas»
15. Pie: «Cómo cruza el dato de C# al mapa: guía 1, U-N4.10. Qué capa cruza: este complemento»

**Boceto ASCII** (la pregunta a la izquierda, el artefacto en el eje):

```text
(1) Mapas y GIS: dónde está el tramo y quién lo ve
 PREGUNTA                                  EJE: ARTEFACTO
(2) ¿Sólo mostrar o también gestionar? ──▶ API de mapas: muestra · GIS: gestiona
(3) ¿Con qué se ubica un bache?        ──▶ Progresiva: ruta + km ─┐
(4) ¿Cómo describo la forma?           ──▶ Geometría: una línea  ─┤
                                            ════ TRAMO RN99990020 ════ (12) mismo tramo, dos datos
(5) ¿Cómo sé que mide en metros?       ──▶ Un SRC para todo
(6) ¿En qué archivo llega la red?      ──▶ KMZ de Google Earth
(7) ¿Dónde se guarda y se valida?      ──▶ PostGIS: guarda, mide, frena
(8) ¿Cómo corrige el técnico?          ──▶ QGIS con su cuenta: fecha y autor
(9) ¿Qué ve quien sólo consulta?       ──▶ Capa publicada, sin bajas
(10) ¿Cómo lo ve el panel?             ──▶ Leaflet + OSM  (13) © OpenStreetMap  (14) aislado
                                            ┆ opcional
(11) ¿Y sin señal, en el camino?       ──▶ Mapa en el teléfono, teselas propias
(15) Cómo cruza: guía 1, U-N4.10 · Qué capa: este complemento
```

El código del tramo es ILUSTRATIVO (`ART` §3.1, «Ejemplo trabajado»).

## 7. El documento

**Ruta:** `RG-MAP/Complemento-Mapas-Y-GIS.md`, con la lámina, su `.def.json`, `Plantilla-Ficha-De-Capa.md` e `Images/` (`PLAN` §5.4). Archivos de trabajo de la etapa 2: `BR/Guias/Complemento-Mapas-Y-GIS/00-Frontmatter.md` y `U-N9.1.md` a `U-N9.5.md` (`PL` §2).

**Frontmatter** (campos de `PL` §3):

```yaml
---
doc_id: complemento-mapas-y-gis
doc_type: study-guide
title: "Complemento · Mapas y GIS: la geometría del tramo, QGIS, PostGIS y el mapa del panel"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado en SALIDA.md y en lo citado del Plan de Trabajo; media en lo rotulado como criterio de esta guía"
owner: "<responsable del repo de guías>"
last_review: <AAAA-MM-DD>
audience: [practicante que ubica, corrige o muestra los tramos en un mapa]
prerequisites: ["Glosario del caso (01-Marco-De-Referencia)", "Guía 1: U-N1.3, U-N2.2, U-N3.1, U-N4.6, U-N4.10", "Complemento de Entorno: U-N6.2"]
sdk_validado: "<SDK de global.json>; QGIS 3.44.16 LTR (QGIS-RM, 2026-12-08); imagen de PostGIS de T-N6.2.2 (SIN VERIFICAR); Node 22.23.5 de la costura de EJ-N4.21 (P-NODE.1)"
traces: [U-N9.1, U-N9.2, U-N9.3, U-N9.4, U-N9.5, <los 23 T-N9>, EJ-N9.1, …, EJ-N9.10, EJ-N9.I]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Guias/07-Aplicaciones-Moviles-UICascaron/, Ejemplos/Complementos/Mapas/, Integracion/ID-3-Tramo-En-El-Mapa/]
guia: complemento-mapas
nucleos: [N9]
escenarios: [E1, E2, E3, E5, E6]
---
```

`guia` pide ajustar `PL` (§10). `sdk_validado` ya cabe en `PL:L68` y `PL:L80` («cada entorno usado, con versión fija»).

**¿Se parte?** No: son cinco capítulos sin capas que separar. El piloto puede revisarlo con el largo medido.

**Largo total estimado:** 138.000 caracteres en las 23 secciones (de 92.000 a 184.000), más unos 7.500 de las cinco aperturas de capítulo y 4.000 de presentación y explicación de la lámina: **≈ 150.000, SIN MEDIR**.

## 8. El orden de escritura

**Cuándo.** En la fase 1150, «N6-c y N9», con PostGIS en contenedor (`CT/OUTPUTs/Bitacoras/Integracion-2/Fases-Construccion.md` §2 y §3) [E2]: después de las cuatro capas de la guía 1 (1144 a 1147) y de N6-b (1148), y antes de la guía 3 (1151), que toma U-N9.1 y U-N9.2 para T-N7.3.2 (sin E3, 2.1.1), y de la 7 (1155), que espera «la N6-c con N9». Cumple `PLAN` §6.3: «N9, antes de la 3».

**Qué tiene que estar escrito antes, de otras piezas:**
- guía 1: T-N2.2.2, T-N2.2.3 y EJ-N2.10 (1145); U-N3.1 (1146); U-N4.6, U-N4.10 y **EJ-N4.21 con su `SALIDA.md`** (1147), porque EJ-N9.6 se construye sobre ella;
- complemento de Entorno: U-N6.2 y su PostGIS en contenedor (1143);
- guía 2: T-N5.4.2 (1149), para que U-N9.3 remita a una sección escrita.

**Dentro del complemento** (`PLAN` §6.3: «los capítulos van en paralelo»):

| Tanda | Capítulos | Qué esperan |
| --- | --- | --- |
| 1 | U-N9.1 y U-N9.2 en paralelo | Nada del complemento. EJ-N9.2 y EJ-N9.10 piden PostGIS y EJ-N2.10 |
| 2 | U-N9.3 | Las fichas de capa de U-N9.2 (T-N9.2.1, T-N9.2.3) |
| 3 | U-N9.4 | T-N9.3.3 escrito y EJ-N9.5 capturado: la capa publicada es lo que el mapa muestra |
| 4 | U-N9.5 y EJ-N9.I en paralelo | U-N9.5: U-N9.2 y U-N9.4 escritos, porque son sus prerrequisitos (`ART` L1345) y su evaluación, el informe del mapa sin conexión con Leaflet en el contenido, se apoya en U-N9.4. EJ-N9.I: EJ-N9.2 a EJ-N9.6 capturados; su referencia a ID-3 queda A CONSTRUIR y G2 la verifica en la etapa 4 (`PL` §9) |

Cada revisión sigue a su escritura (`PLAN` §6.3).

## 9. Lo pendiente

**SIN VERIFICAR o A CONSTRUIR:**
1. El SRC del organismo es «(dato a completar)» (`FPT:L1617`): la guía lo usa como parámetro ILUSTRATIVO (P-11).
2. Las funciones de PostGIS de T-N9.3.4 están A CONSTRUIR: la mesa abre la referencia oficial y la cita con fecha (P-11; N9 §11 c).
3. El formato del SAER, SIN VERIFICAR (P-14).
4. **T-N9.5.1, verificado hoy.** `ART` dice «la página no la abrió la comisión». `OSM-TILES` dice, abierta el 2026-12-08: «Offline use is not permitted on tile.openstreetmap.org.»; «Show OpenStreetMap licence attribution clearly on the map (typically bottom-right).»; «Availability is best-effort: there is no SLA or guarantee.». Las citas salen de una extracción automática de la página: la mesa la vuelve a abrir al escribir. No cambia `ART`.
5. La sintaxis de Leaflet: `LF-GJ` y `LF-REF` documentan la 2.0 beta. El código de EJ-N9.6 se escribe para la 1.9.4 y su ancla es la corrida: el `SALIDA.md`. La página de referencia de la 1.9.4 queda SIN VERIFICAR hasta que la mesa la abra.
6. La captura de los ejemplos de QGIS (EJ-N9.3 y EJ-N9.4). G2 pide salida capturada, y QGIS es de escritorio. Propuesta: la evidencia es el proyecto `.qgs` más la consulta SQL que muestra autor, fecha y capa, en `SALIDA.md`. Si QGIS corre o no en un contenedor sin pantalla queda SIN VERIFICAR, y lo responde el piloto o la fase 1150.
7. EJ-N9.I va en `Integracion/ID-3-Tramo-En-El-Mapa/` porque `NI` §3.1 dice que «`ID-3` es EJ-N9.I con su base» (L143). Cerrado: V-COO lo confirmó, porque es integración (`NI` §3.1: ID-3; Coordinación, «Carpetas»).
8. La carpeta `Ejemplos/Complementos/Mapas/` es una propuesta. `PLAN` §5.4 sólo da `Complementos/`, y el complemento de Entorno tiene que usar la misma forma.
9. **QGIS 3.44.17.** `QGIS-RM` la prevé para el 2026-12-18, antes de la fase 1150. Si al capturar rige la 3.44.17, `sdk_validado` y la nota de versiones cambian con su fuente y su fecha (`ART` §3.1).

**Preguntas de `ART` §4.6 (P-11 y P-14, L569 y L572) y §10 que tocan la pieza:**
- **PP-1:** T3 suma «cuatro temas de N9» a las 32 h. La carga se mide en la etapa 2.
- **P-11:** resuelta; EJ-N9.6 y EJ-N9.7 no se funden. Así queda contestada N9 §11 (d).
- **P-14:** resuelta en parte: «el autor desde QGIS es pregunta del ADR (U-N1.7)»; T-24, con L-5 respondida, sólo cambia la ruta de la PPS; el SAER, SIN VERIFICAR (`ART` L572). U-N9.3 comprueba el autor, no elige su mecanismo.
- **P-ENM-A.1 [C]:** QGIS escribe directo en las tablas. ¿Eso vuelve ajeno al esquema del tramo? Toca T-N9.3.1 y T-N9.3.4: la guía no lo afirma.
- **P-NODE.1:** EJ-N9.6 hereda el Node 22.23.5 de la costura (EJ-N4.21).
- **K-N13.3 y la pregunta U-4 de N13, resueltas en la 2.1.2:** UICascaron respondió que el mapa va en el contenido, con Leaflet por bundle JS, y no como capacidad nativa (`ART` §5.7.1). Sigue abierto, con dueño UICascaron, si las teselas sin conexión viajan por el canal OTA o por el servidor del producto (`ART` §10); toca sólo EJ-N9.8.

**Para el expediente:**
- **Errata candidata.** `ENM-E` E9 lleva el orden de I6 a «U-N9.3 → U-N4.6 → U-N4.10 → U-N9.4». Pero `ART` §7 (L1472) y `MR` §5 dicen todavía «U-N9.3 → U-N4.6 → U-N9.4». El prerrequisito de U-N9.4 en `ART` §5.8.2 ya incluye U-N4.10, y este trazado lo sigue. Va a la presidencia como errata.
- **La remisión de U-N9.5 hacia adelante.** U-N9.5 pide U-N4.8, cuyo contenido pasó a la guía 7 (K-N13.1), y la guía 7 se escribe después (1155). Además, U-N13.8 pide U-N9.5. No hay ciclo, porque U-N9.5 sólo necesita el contexto C2 del marco. Lo mira V-COO. **Decidido en la 2.1.1 (E9):** U-N9.5 conserva U-N4.8, que está en la guía 1 y se escribe antes de N9; pasar el prerrequisito a T-N13.1.1 obligaría a escribir U-N9.5 después de la guía 7. La apertura de U-N9.5 lo declara: pide U-N4.8 por el porqué del panel sin señal; la captura móvil es de la guía 7, que se lee después, y U-N9.5 sólo trata el mapa (`ART` §5.8.2).

- **G2 usa N9 antes de que se escriba.** U-N5.4 (EJ-N5.13, fase 1149) usa los criterios de T-N9.3.3 y T-N9.3.4, que se escriben en 1150, y `PLAN` §6.3 pide que «de cada complemento, la parte que una guía usa va antes de esa guía». Este trazado declara que G2 los toma de `ART` §5.8.2 y de N9 §6, «Entrega N5» (§4). Si V-COO no lo acepta, T-N9.3.3 y T-N9.3.4 se adelantan a 1149. Cruce para V-COO.
- **La hermana con la guía 1.** Sólo este trazado la pide (§6). V-COO mira si el trazado de la guía 1 la recoge.

**Lo que el piloto o la etapa 2 tienen que medir:**
- el largo real por sección y por capítulo (§3 y §7);
- la compuerta del fondo OSM, A CONSTRUIR (`ART` §5.1.5): ninguna batería automática pide teselas a `tile.openstreetmap.org`. El fondo entra sólo por la opción de montaje, y la política prohíbe la descarga masiva (`OSM-TILES`);
- si PostGIS en contenedor alcanza para EJ-N9.2, EJ-N9.5 y EJ-N9.10, con su costo de cómputo;
- la LTR de QGIS (3.44.16 o la que corra) y Leaflet 1.9.4 en el contenido de la app (EJ-N9.8), confirmadas por la corrida (regla de `ART` §3.1).

## 10. El ajuste de `MR` y de `PL`

Lo que el complemento necesita; no se editan aquí.

**En `MR`:**
1. **§8, tabla de guías:** el complemento de Mapas dice «Guías 3 y 5 (E3)». `ART` §4.1.1 (L365) suma «y la 7 (U-N9.5)». Desde la 2.1.1 (E1), «la guía 3 sólo en T-N7.3.2, y la 7 (U-N9.5)», sin E3; `MR` lo lleva como nota fechada.
2. **§8, RL-6:** falta el complemento de Entorno. `ART` §4.3.2 (L433) dice «1, 2, los complementos de Entorno (U-N6.1 a U-N6.6…) y de Mapas, y 7». Coincide con lo que verá C-ENT.
3. **§5, I6:** sumar U-N4.10 al orden, si la presidencia acepta la errata de §9.
4. **§9, glosario:** entradas cortas para **SRC**, **geometría** frente a **progresiva**, **capa publicada** y **KML/KMZ**, que hoy sólo aparecen en las siglas de §5. Cada una con «qué no es» y remisión a la sección dueña (T-N9.2.3, T-N9.2.2, T-N9.3.3, T-N9.2.4). Las guías 1 y 2 las nombran antes de que se lea el complemento (T-N2.2.3, T-N5.4.2).
5. **§10:** `ART` es la 2.1, no la 2.0.

**En `PL`:**
1. **§3, `guia`:** admitir los complementos (`complemento-entorno`, `complemento-mapas`); hoy dice «de 1 a 7».
2. **§3, `sdk_validado`:** sin cambio de regla, porque `PL:L68` ya admite entornos que no son SDK («y, en la guía 4, Python»). A lo sumo, sumar al ejemplo «QGIS LTR y Node, en el complemento de Mapas».
3. **§4 y §5.1, marca PPS:** admitir la marca partida que `ART` usa en U-N9.3 y U-N9.4, con la forma «Marca PPS: esencial (parte conceptual) · complementario (práctica)».
4. **§5.2, parte 4:** cómo se presenta un ejemplo sin código (la tabla de EJ-N9.1, el proyecto QGIS): el archivo, más la consulta o la salida que lo comprueba.
5. **§1:** `ART` es la 2.1.
6. **§2:** los archivos de trabajo de un complemento van en `BR/Guias/Complemento-<Nombre>/U-N9.k.md`, porque el patrón `<nn>-<Guia>/` no le da número.

**En LC-00** (`PLAN` §5.2: «el trazado lo ajusta»; no se edita aquí):
1. **Tarjeta N9** (`Veredicto-y-Especificacion.md:L84`): dice «Lo usan las guías 3 y 5 · ID-3». Sumar la 7, por U-N9.5 (`ART` §4.1.1, L365), como el ajuste 1 de `MR`.

## 11. Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | Trazador C-MAP (fase 1138, carta 012 §3.1) | Trazado inicial |
| 1.1 | 2026-12-08 | Aplicador C-MAP (carta 012 §3.3) | Aplica la refutación (`Trazado.refutacion.md`): hallazgos 1 a 8, 10 y 11 aplicados; el 9, en parte (se mantiene el orden y se declara el motivo). Detalle en `Trazado.aplicacion.md` |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Aplica los cruces de `Coordinacion-Trazados.md` §2: R6 (§4: la guía 3 toma U-N9.1 y U-N9.2 para T-N7.3.2; las guías 3 y 5 no usan E3); carpeta de EJ-N9.I cerrada en `Integracion/` (§9). Detalle en `../Aplicacion-Cruces.md` |
| 1.3 · 2.1.1 | 2026-12-08 | Aplicador de la 2.1.1 (carta `EXP2/evidencia/016`, fase 1186) | §1, rutas: RL-1 lee U-N9.1 y U-N9.2 en el paso de la guía 3 y RL-2 no usa el complemento (E1, E11; la L66 ya no contradice la L157). §4 y §8: sin E3. §9: U-N9.5 conserva U-N4.8 (E9). §10, ajuste 1 de `MR`. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-1.md` |
| 1.4 · 2.1.2 | 2026-12-09 | Aplicador de la 2.1.2 (carta `EXP2/evidencia/020`) | U-N9.5 pasa a Leaflet en el contenido (respuesta U-4 de UICascaron; K-N13.3 resuelta): §1 (artefacto), §2 (T-N9.5.2 y glosa), §3 (EJ-N9.8 y fuentes, sin `NUGET` de `mapsui`), §4 (guía 7), §8 (evaluación) y §9 (K-N13.3 resuelta; abierto el origen de las teselas; versión a confirmar: Leaflet 1.9.4 en lugar de Mapsui 5.2.0). Detalle en `CT/OUTPUTs/Bitacoras/Integracion-21/Aplicacion-2-1-2.md` La presidencia pasó a registro la línea de Mapsui de §3, «Versiones» (observación del verificador). |

Sigue: refutación · refutador C-MAP
