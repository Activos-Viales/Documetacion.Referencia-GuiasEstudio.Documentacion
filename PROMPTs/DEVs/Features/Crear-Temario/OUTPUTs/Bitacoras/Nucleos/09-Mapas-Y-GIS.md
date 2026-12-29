| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N9 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera y §0 con su «Mapa de carga» (L1-L111); para una comisión: la carta (§5.2, aquí la evidencia 010), §2.2, §3.2, §3.3 y §4. `Rule-Escalas-De-Juicio` §3.3 (clases de ancla). Base: IA.Knowledge.Base @ 4947314 (`git log -1`, 2026-11-27) |
| Lo que cargué de ellas | A ciegas respecto de la WF2b (N3–N6); clase de ancla en cada hallazgo, un `C` sólo funda una pregunta (§3.2); «Caso que funciona antes que diseño» (§3.3); P0–P3 de `002` §4 |

# N9 — Mapas y GIS

**Siglas de anclas.** Raíz `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `IN/` = `CT/INPUTs/`; `MAP` = `IN/Temario-Manejo-Mapas.md`; `001`, `002` = evidencia 001 y actuación 002 del expediente 0001; `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/`; `PLAN` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`; `S:` = `ia-db/` de SigmaVial, como en R1; `IDEA` = `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md`; `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `N10`, `N2` y `N4` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`, `…/02-Persistencia-Y-Esquema-Versionado.md` y `…/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`; `MAPA` = `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`. URLs abiertas el 2026-12-06: `NPG-NTS` = https://www.npgsql.org/efcore/mapping/nts.html; `PGIS-GEO` = https://postgis.net/workshops/postgis-intro/geography.html; `LF-GJ` = https://leafletjs.com/examples/geojson/; `LF-REF` = https://leafletjs.com/reference.html, la referencia [19] del Plan (`PLAN:L2435`). Clases de ancla entre corchetes (E1, E2, E4, C).

## Índice

1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas (K13, K15)](#7-contradicciones-asignadas-k13-k15)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Preguntas abiertas](#11-preguntas-abiertas)
12. [Control de cambios](#12-control-de-cambios)

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N9 es un **derivado** de F6: «Herrameintas de mapas como sistemas gis» se desgaja de los tres focos (`001:L36`) [E2]. Su eje es la geometría del tramo: se guarda en PostGIS, se edita en QGIS, se muestra en Leaflet y se intercambia en KML o KMZ (`MAPA` §2).

- **A (Clean .NET):** el mapa web va «aislado en un componente para poder cambiar a, por ejemplo, MapLibre GL JS» (`P:indexes/01_PLAN-CUERPO.md:L234`) [E2]: es un adaptador detrás de una abstracción, tema de N1. La geometría se persiste en Infrastructure (N2).
- **B y C:** el mismo componente se construye desde una historia «dado, cuando, entonces» (N7) o desde una spec (N8); N9 aporta el contenido.

### 1.2 Capacidades del proyecto que cubre

De R1 §3: la 6 (geometría y SRC único, `P:indexes/02_PLAN-ANEXOS.md:L260`; KML/KMZ, `P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L87`), la 7 (QGIS sobre PostGIS con capas publicadas, `P:indexes/01_PLAN-CUERPO.md:L235`) y la 8 (Leaflet con OSM, aislado, `L234`) [E2]. Comparte la 5 con N2 y la 13 (fecha y autor también desde QGIS, `P:indexes/02_PLAN-ANEXOS.md:L261`). De la 15 toma las condiciones de uso del fondo y de los datos de terceros (T-N9.4.6), y de la 16, las secciones A y C del estudio de factibilidad y la prueba exploratoria del KMZ (T-N9.4.5, T-N9.3.5, T-N9.2.5; `PLAN:L593-L595`, `L695-L697`) [E2].

### 1.3 Escenarios, contextos y actores

| Marco | Cómo lo toca N9 | Ancla |
| --- | --- | --- |
| E1 | El tramo con superficie se da de alta **sin geometría** en el compromiso; la geometría llega en el Bloque 1 | `P:indexes/01_PLAN-CUERPO.md:L186` [E2] |
| E3 | Edición de geometría, ruta y código desde QGIS con cuenta propia: escenario central del núcleo | `P:indexes/02_PLAN-ANEXOS.md:L220-L222` [E2] |
| E5 | Mapa sin señal y avisos por cercanía en la captura | `IDEA:L130-L153` [E2] |
| E6 | Agrupamiento de observaciones a 50 m en la revisión | `IDEA:L168-L170` [E2] |
| E2, E4 | El bacheo tiene geometría propia; la demostración se hace con el «sistema levantado con contenedores desde cero», cuya base es PostgreSQL con PostGIS | `PLAN:L1611-L1613`; `P:indexes/02_PLAN-ANEXOS.md:L205`; `P:indexes/01_PLAN-CUERPO.md:L233` [E2] |
| C2 | Visualizador web o mapa del teléfono sin conexión | `MAPA` §1.2 |
| C3 | Decide el nivel de cada unidad (§4) | `P:indexes/01_PLAN-CUERPO.md:L183-L197` [E2] |

**Actores.** Técnico QGIS con cuenta individual (`P:indexes/02_PLAN-ANEXOS.md:L253`); usuario de consulta, que «lee todo» (L262); practicante A («geometría del tramo y patrón de capa publicada; mapa con control de tipos») y C («alta y corrección desde QGIS; … guía del flujo QGIS ↔ sistema») en su ampliación (`P:indexes/01_PLAN-CUERPO.md:L275`, `L277`) [E2]; en la idea, cuadrilla y revisión (`IDEA:L61-L67`).

### 1.4 Qué queda fuera

- **Persistir la columna:** N2 (T-N2.2.3); N9 fija tipo de geometría y referencia. **API y autorización:** N3. **Interoperabilidad general de JavaScript en Blazor:** N4, como prerrequisito; el paso de la capa de C# a la librería de mapa es de N9 (T-N9.4.7), porque N4 se lo entrega: «El componente de mapa Leaflet …: N9. N4 entrega la interoperabilidad con JavaScript que lo aloja» (`N4:L71`), con «Integración con mapas» (`IN/Temario-Stack-Dot-NET.md:L260`; `N4:L203`) [E2]. **Pruebas** contra PostGIS real: N5, con los criterios de §4. **PostGIS en contenedor:** N6.
- **Análisis GIS avanzado** (densidades, coberturas, estadística territorial): `MAP:L80` lo nombra, pero el Plan sólo pide un «cruce por ubicación con una capa externa» en QGIS (`P:indexes/02_PLAN-ANEXOS.md:L225`) [E2]. Lo demás no tiene fuente en el proyecto.
- **Geocodificación y cálculo de rutas** (`MAP:L21-L24`): el proyecto ubica por progresiva y geometría (`PLAN:L1614-L1616`) [E2].

## 2. Voces de la comisión

Voces convocadas por `MAPA` §2 (N9) más V-GIS ad hoc (`003` §3). Descartadas: V-AGI y V-OPS.

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-GIS | Geometría frente a progresiva, SRC, la trampa de medir en grados, QGIS por datos | Enseñar «mapa» sin SRC: el largo en grados no tiene sentido (`PGIS-GEO`) |
| V-NET | Mapa como adaptador aislado (N1); reparto de la columna con N2 | Repetir el paquete de Npgsql que trae N2 |
| V-WEB | Visualizador con capa GeoJSON, control de tipos y fondo OSM | Falta fijar la versión de Leaflet: `LF-GJ` es «For Leaflet 2.0 beta» y muestra `new GeoJSON()`; el Plan cita la referencia [19] (`LF-REF`, `PLAN:L2435`) sin fijar versión |
| V-UX | Captura sin mapa; mapa para quien está detenido (`IDEA:L130-L131`) | Mapa sin conexión opcional, siendo el corazón de la idea |
| V-ACA | La secuencia general → particular y el nivel por compromiso y bloques | Análisis GIS y geocodificación que el Plan no pide |
| V-QA | Criterios verificables: geometría fuera de la provincia, capa sin bajas, la aplicación no pisa a QGIS | Unidades sin comprobación |

**Desacuerdos y resolución.**

1. **V-UX contra V-ACA, mapa sin conexión.** El Plan deja la carga desde el celular para la última etapa (`P:indexes/00_MASTER-INDEX.md:L95-L97`) y declara que Blazor Interactive Server «no funciona sin conexión» (`P:indexes/01_PLAN-CUERPO.md:L231`) [E2]. Resolución: **opcional**; si el caso lo necesita, decide NI con K14 (§7.3).
2. **V-NET contra V-GIS, dónde va NetTopologySuite.** N2 ya lo tiene (T-N2.2.3) y le deja a N9 «el SRC y el tipo» (`N2` EJ-N2.10) [E2]; N9 lo cita como prerrequisito.
3. **V-WEB, versión de Leaflet.** `LF-REF` dice, el 2026-12-06: «This reference reflects Leaflet 2.0.0-beta.6, a prerelease of Leaflet 2.0», y lista «1.9.4 stable» [E2]. El Plan no elige entre ellas: pregunta para la integración (§11), como K3.

## 3. Mapa conceptual y cadena de preguntas

### 3.1 Mapa conceptual

```mermaid
flowchart TD
  U[Ubicación de lo que se gestiona] --> PK[Progresiva: dato de negocio]
  U --> GEO[Geometría: dato cartográfico]
  GEO --> SRC[SRC único]
  GEO --> FMT[KML / KMZ: intercambio]
  GEO --> PG[(PostGIS: guarda y mide)]
  PG --> QG[QGIS: dibuja, corrige, analiza]
  PG --> CP[Capas publicadas]
  CP --> QG
  CP --> VZ[Visualizador: Leaflet + OSM]
  FMT --> QG
  VZ -. componente aislado .-> N1[(N1 Clean)]
  VZ -. opcional .-> OFF[Mapa sin conexión de la captura]
  MAPI[API de mapas: mostrar] --- VZ
  SIG[GIS: gestionar y analizar] --- QG
```

### 3.2 Cadena de preguntas

Recorre el núcleo como el mapa-simple: cada respuesta deja el artefacto que necesita la pregunta siguiente (`N10` §3.2, condición 3).

| # | Pregunta identificadora | Concepto | Artefacto que deja |
| --- | --- | --- | --- |
| 1 | ¿Necesito sólo **mostrar** dónde está algo, o también **gestionarlo y analizarlo** por su ubicación? | API de mapas frente a GIS | La pieza que elige cada necesidad |
| 2 | ¿Con qué se ubica un bache sin coordenada? | Progresiva | Ruta + km |
| 3 | ¿Cómo le describo a la computadora la forma de un tramo, no sólo su inicio y su fin? | Geometría (punto, línea) | Una línea por tramo, un tipo por capa |
| 4 | ¿Cómo sé que el largo sale en metros? | SRC | El SRC único declarado |
| 5 | ¿En qué archivo llega hoy la red desde el sistema que se reemplaza? | KML / KMZ | El archivo de entrada |
| 6 | ¿Dónde se guarda la geometría para que la base la mida y la valide? | PostGIS | La tabla con columna espacial |
| 7 | ¿Cómo corrige un técnico sin perder quién lo hizo? | QGIS por datos | Edición con fecha y autor |
| 8 | ¿Qué ve quien sólo consulta, para que QGIS y el mapa muestren lo mismo? | Capa publicada | La capa publicada sin bajas, con claves de cruce (`PLAN:L1677-L1679`) |
| 9 | ¿Cómo lo ve un usuario del panel sin instalar nada? | Visualizador | El componente de mapa |
| 10 | ¿Y la cuadrilla, en el camino y sin señal? | Mapa sin conexión (opcional) | El mapa del tramo en el teléfono |

## 4. Plan de unidades

Fichas según `N10` §5.1–§5.2. **Nivel** según `N10` §5.4, anclado a la tabla de reparto de la etapa base (`P:indexes/01_PLAN-CUERPO.md:L183-L197`) [E2]: lo que el compromiso trae («Relevamiento (incluida la geometría)», fila 1; el estudio de factibilidad «salvo la prueba», fila 9) es esencial; Bloques 1 y 2, complementario; Bloque 3 o fuera del Plan, opcional.

### 4.1 U-N9.1 — Mapas, APIs de mapas y GIS

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E3 |
| Objetivo | **Clasifica** cada pieza del proyecto (Leaflet, OSM, QGIS, PostGIS, el visor ArcGIS de SigmaVial) como servicio de mapas o como GIS, y **justifica** la clasificación con la necesidad que cubre |
| Prerrequisitos | Ninguno técnico; el glosario del dominio (tramo, ruta, progresiva) de R1 §4 |
| Nivel | Esencial: sin él no se hace el «relevamiento (incluida la geometría)» del compromiso (fila 1) |
| Evaluación | Tabla de clasificación entregada y defendida ante un compañero (punto 1 de la definición de terminado, `P:indexes/02_PLAN-ANEXOS.md:L239`) |

**Temas y contenidos.**
- **T-N9.1.1 API de mapas.** Qué es: servicios que permiten «incorporar funcionalidades geográficas a una aplicación sin tener que desarrollar toda la infraestructura cartográfica» (`MAP:L14`) [E2]. Resuelve mostrar un mapa con marcadores, líneas y áreas (`MAP:L18-L25`). No es GIS: «Google Maps es un proveedor de servicios cartográficos» (`MAP:L117`) [E2].
- **T-N9.1.2 GIS / SIG.** Qué es: «No se limita a mostrar un mapa: permite administrar, analizar, relacionar y procesar información espacial» (`MAP:L36`) [E2]. En el proyecto, QGIS sobre PostGIS: el organismo «consulta y analiza la base» (`P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L94`) [E2]. No es el visualizador, que va «sin análisis ni edición» (L88) [E2].
- **T-N9.1.3 Las piezas del proyecto en el esquema de capas.** El esquema de `MAP:L71-L81` (aplicación, servicios de mapas, backend, base espacial, análisis) instanciado al Plan: Leaflet con fondo OSM, API .NET, PostGIS, QGIS (`P:indexes/01_PLAN-CUERPO.md:L232-L235`) [E2]. Contraste AS-IS: SigmaVial usa una «página única Leaflet + esri-leaflet» contra ArcGIS REST (`S:indexes/00_MASTER-INDEX.md:L37`) [E2]. No es una recomendación de proveedor: el Plan exige código abierto «sin excepciones: lenguaje, marco de trabajo y librería de mapa» (`P:indexes/01_PLAN-CUERPO.md:L221`) [E2].

**Preguntas guía.**

| Tema | Identificadora (vecino que no la responde) | Guías |
| --- | --- | --- |
| T-N9.1.1 | «¿Qué uso para dibujar los tramos sobre un fondo de calles en el navegador?» (vecino: GIS) | «¿Qué hace el proveedor y qué hace mi backend?» «¿Cuándo no alcanza una API de mapas?» |
| T-N9.1.2 | «¿Con qué cruzo la red con las escuelas de un departamento?» (vecino: el visualizador) | «¿Qué análisis pide el Plan y cuál no?» «¿Cuándo no hace falta abrir el GIS para responder una consulta?» |
| T-N9.1.3 | «¿Qué pieza del proyecto cubre cada capa del esquema?» (vecino: la pieza de SigmaVial) | «¿Por qué el Plan no usa ArcGIS?» «¿Qué parte del esquema de `MAP` no usa el proyecto, y por qué?» (§1.4) |

**Metodología.** Lectura guiada de `MAP` con el dominio reemplazado (§7.1) y clasificación en tabla; B y C no cambian: es conceptual.

**Ejemplos.** EJ-N9.1 (A CONSTRUIR). Apoyo existente: `IN/Images/mapa-1.jpg` y `mapa-2.jpg` existen [E1: `ls`], pero el enlace de `MAP` está roto: `MAP:L29` y `L53` apuntan a `INPUTs/Images/…` desde `IN/`, y `ls INPUTs/INPUTs` da «No existe el fichero o el directorio» [E1] (K18). Son capturas de terceros, no ejemplos del dominio.

**Criterios.** ILUSTRATIVO. Malo: «QGIS es un mapa». Bueno: «QGIS es el GIS del organismo; el visualizador muestra sin editar» (`P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L88`, `L94`).

### 4.2 U-N9.2 — Geometría, progresiva, SRC y KML/KMZ

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2, E3 |
| Objetivo | **Describe** la geometría de un tramo y de un elemento, **declara** su SRC y **explica** por qué el largo se calcula en una referencia métrica y no en grados |
| Prerrequisitos | U-N9.1 |
| Nivel | Esencial: relevamiento con geometría (fila 1) e informe preliminar de factibilidad de KMZ (fila 9, «Todo salvo la prueba»). T-N9.2.5 es complementario (la prueba exploratoria es del Bloque 2, fila 9) y, en su parte de importación, opcional (Bloque 3, `P:indexes/01_PLAN-CUERPO.md:L195`) |
| Evaluación | Ficha del tramo sintético con tipo de geometría, SRC y regla progresiva–geometría escrita para el diccionario |

**Temas y contenidos.**
- **T-N9.2.1 Geometría y tipo por capa.** «Cada tipo de elemento es una capa propia en QGIS, con un solo tipo de geometría (punto o línea), de modo que sumar un tipo es sumar una capa, sin rediseñar» (`PLAN:L1611-L1613`) [E2]. No es la progresiva.
- **T-N9.2.2 Progresiva frente a geometría.** «La progresiva es el dato de negocio y la geometría, el dato cartográfico; la regla que las relaciona se escribe en el diccionario de datos. El tramo registra sus progresivas de inicio y fin, y su largo se calcula a partir de la geometría» (`PLAN:L1614-L1616`) [E2]. La idea confirma el doble camino: la ubicación «es una coordenada o una ruta con su progresiva kilométrica» (`IDEA:L76`) [E2]. Contraste AS-IS: en el inventario de SigmaVial, las coordenadas de los activos puntuales «se **derivan de la progresiva**» (`S:indexes/07_MODELO-DE-DATOS.md:L137`) [E2].
- **T-N9.2.3 Sistema de referencia de coordenadas.** Qué es: «Método que asocia coordenadas numéricas con una posición sobre la Tierra; todas las geometrías del sistema usan uno solo» (`PLAN:L2389`) [E2]. El del proyecto es «(dato a completar)», acordado con el que el organismo usa en QGIS (`PLAN:L1617`) [E2]. Qué problema resuelve: medir. En SRID 4326 «The units … are degrees», y tratar esas coordenadas como cartesianas da medidas de largo «nonsensical» (`PGIS-GEO`) [E2]. Contraste AS-IS: SigmaVial guarda las coordenadas «en grados decimales y se presentan en sexagesimal», dato inferido con «confianza media» (`S:indexes/07_MODELO-DE-DATOS.md:L64`) [E2]. Qué no es: un formato de archivo.
- **T-N9.2.4 KML y KMZ.** «Formato estandarizado por el OGC, sobre WGS84; KMZ es la versión comprimida que exporta Google Earth» (`P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L87`) [E2]. El SAER «exporta la red en KMZ» (L111) y QGIS los «abre sin programar» (`P:indexes/01_PLAN-CUERPO.md:L235`) [E2]. Altura y SRC al pegar entre capas «se comprueba en la tarea 7 con un archivo real» (`PLAN:L1669-L1670`) [E2]: el temario no lo anticipa.
- **T-N9.2.5 Leer el KMZ desde código: prueba exploratoria e importación (complementario; importación opcional).** La prueba exploratoria del estudio de factibilidad, a cargo de B en el Bloque 2: «leer un archivo KMZ del organismo y cargar su línea como geometría de un tramo de prueba, en una rama que no se integra, sobre una base de prueba y con un tope de cuatro horas; termina con un informe breve» (`PLAN:L695-L697`) [E2]. Mide la importación de KMZ al sistema, que el organismo dejó «fuera de lo comprometido, como opcional si alcanza el tiempo o como mejora futura» (`PLAN:L1313-L1314`) [E2] y que el Bloque 3 trae como opcional (`P:indexes/01_PLAN-CUERPO.md:L195`). Qué exige: «lectura del archivo, conversión de coordenadas, validación, asociación al tramo y autor»; completa la geometría de un tramo que no la tiene, «sin reemplazar nunca una existente», y la aplicación «pasaría a escribir la geometría» (`PLAN:L1340-L1345`) [E2]. Qué no es: abrir el KMZ en QGIS (T-N9.2.4). La librería .NET para leer KMZ no se nombra: no se abrió su documentación (SIN VERIFICAR).

**Preguntas guía.**

| Tema | Identificadora (vecino) | Guías |
| --- | --- | --- |
| T-N9.2.1 | «¿Qué cambia en la base si mañana se suma un tipo de elemento?» (vecino: la tabla única con geometrías mezcladas) | «¿Un bacheo es punto o línea, y quién lo decide?» «¿Qué se puede hacer con un tramo que todavía no tiene geometría?» (`P:indexes/01_PLAN-CUERPO.md:L186`) |
| T-N9.2.2 | «¿Cuál de los dos datos manda si la progresiva y el dibujo no coinciden?» (vecino: la geometría) | «¿Dónde se escribe la regla que las relaciona?» «¿Cuándo alcanza la progresiva sola para ubicar un elemento?» (`PLAN:L1348`) |
| T-N9.2.3 | «¿Por qué el largo de mi tramo dio 0,02?» (cifra ILUSTRATIVO; vecino: la unidad de la columna) | «¿Qué SRC usa el organismo y quién lo confirma?» «¿Cuándo no hace falta reproyectar?» |
| T-N9.2.4 | «¿En qué archivo llega la red del sistema viejo?» (vecino: GeoJSON, formato de la API) | «¿Qué trae el KMZ que la base no guarda?» «¿Cuándo no hace falta convertir el KMZ para trabajar con él?» |
| T-N9.2.5 | «¿Cuánto costaría que el sistema lea el KMZ, en lugar de pegar la línea en QGIS?» (vecino: abrir el KMZ en QGIS) | «¿Qué pasos exige la lectura, desde el archivo hasta el autor?» «¿Cuándo no se importa: un tramo que ya tiene geometría?» |

**Metodología.** B: «dado un KMZ, cuando el técnico lo abre en QGIS, entonces ve las líneas de la ruta» (ILUSTRATIVO). C: la misma necesidad como requisito de una spec (N8). Actividad: abrir un KMZ sintético y anotar su SRC.

**Ejemplos.** EJ-N9.2, EJ-N9.3 y EJ-N9.10 (A CONSTRUIR; EJ-N9.10, complementario).

**Criterios.** Una geometría sin SRC declarado no pasa la revisión. Un largo sin unidad tampoco.

### 4.3 U-N9.3 — PostGIS y QGIS integrados por los datos

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado con A (Infrastructure); E3 |
| Objetivo | **Conecta** QGIS a PostGIS con las cuentas de técnico y de consulta, **edita** un tramo y **comprueba** fecha, autor y capa sin bajas |
| Prerrequisitos | U-N9.2; de N2, T-N2.2.2 (cuentas por vía) y T-N2.2.3 (geometría persistida); de N6, la base en contenedor |
| Nivel | Esencial la parte conceptual que pide la tarea 3: T-N9.3.5 y, como su base, T-N9.3.1 y T-N9.3.2. Es la sección C del estudio de factibilidad, «el trabajo con QGIS sobre la base, incluida la vía Google Earth → KMZ → QGIS» (`PLAN:L593-L595`), del compromiso (fila 9, «Todo salvo la prueba») y entregada en el informe preliminar del Encuentro 2 (`PLAN:L862`) [E2]. Complementaria la construcción: geometría, corrección y capas publicadas en el Bloque 1; alta con ruta y código en el Bloque 2 (filas 2, 5, 7) |
| Evaluación | Las pruebas 4, 5, 6, 9 y 11 del Anexo B (`P:indexes/02_PLAN-ANEXOS.md:L220-L227`), demostradas |

**Temas y contenidos.**
- **T-N9.3.1 Integración por datos.** «Por datos: conexión directa a PostGIS [13]; las reglas del dato viven en la base» (`P:indexes/02_PLAN-ANEXOS.md:L259`) [E2]; «no depende de su versión» (`P:indexes/01_PLAN-CUERPO.md:L235`). No es un plugin ni una API.
- **T-N9.3.2 Cuentas y lo que puede cada una.** Técnico: «alta de tramos, geometría, ruta y código; nada más»; la cuenta de la aplicación «no toca geometría» (`P:indexes/02_PLAN-ANEXOS.md:L262`) [E2]. Es la razón técnica de que la regla viva en la base (`CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md`, T-N1.4.3).
- **T-N9.3.3 Capa publicada.** «Capa lista para QGIS: sin bajas, con catálogos legibles y claves de cruce (código de ruta, código de tramo, progresiva); la muestra el visualizador» (`P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L79`) [E2]; «el mapa y QGIS muestran lo mismo» (`PLAN:L1679-L1680`). La comprueba una «prueba automatizada de acceso de consulta» (`PLAN:L1685-L1688`) [E2].
- **T-N9.3.4 Reglas espaciales en la base.** «La base rechaza una geometría fuera de la provincia» (`PLAN:L1618`) [E2]; tramo incompleto sin ruta o sin código (`P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L83`); edición simultánea: en QGIS «prevalece el último que guarda» (L82) [E2]. Las funciones de PostGIS que implementan cada regla no se nombran aquí: no se abrió su referencia (SIN VERIFICAR; lo fija la segunda instancia con la documentación oficial, `PLAN:L2423`).
- **T-N9.3.5 La vía Google Earth → KMZ → QGIS y la sección C del estudio (esencial, conceptual).** El flujo actual: las líneas «se dibujan en QGIS, por la cantidad de herramientas disponibles, o en Google Earth, y después se exportan a QGIS» (`PLAN:L151-L153`) [E2]. El estudio releva «cómo se lleva hoy la línea de Google Earth a QGIS, con los archivos KMZ que entregó el organismo» (`PLAN:L1326`) y documenta el trabajo con QGIS sobre PostGIS: cuentas, qué modifica cada una, trazabilidad y sus límites (`PLAN:L1336-L1339`) [E2]. Cada practicante redacta su sección «con la forma de un registro de decisión de arquitectura y en no más de dos horas» (`PLAN:L1376`) [E2]. Condiciones de la imagen: Google Earth «tiene condiciones de uso adicionales [56]»; el organismo declaró que «la imagen se puede usar para dibujar su red», y el Plan «no emite una opinión propia» (`PLAN:L2194-L2198`) [E2]. Qué no es: la importación del KMZ al sistema (T-N9.2.5).

**Preguntas guía.**

| Tema | Identificadora (vecino) | Guías |
| --- | --- | --- |
| T-N9.3.1 | «¿Cómo hace QGIS para ver los tramos sin que nadie programe nada?» (vecino: un plugin) | «¿Qué pasa si se actualiza QGIS?» «¿Qué no controla QGIS por el sistema?» (`PLAN:L1337-L1338`) |
| T-N9.3.2 | «¿Por qué el técnico puede mover un tramo y la aplicación no?» (vecino: el nivel 2 del panel) | «¿Qué prueba demuestra que el técnico no borra?» «¿Qué no puede leer la cuenta de consulta?» (`P:indexes/02_PLAN-ANEXOS.md:L262`) |
| T-N9.3.3 | «¿Qué abre quien sólo consulta, para ver lo mismo que el mapa?» (vecino: la tabla con bajas) | «¿Qué claves permiten cruzar con otra capa?» «¿Cuándo hay que leer las tablas, con las bajas marcadas, y no la capa publicada?» (`PLAN:L1675-L1676`) |
| T-N9.3.4 | «¿Quién frena una geometría dibujada fuera de la provincia si QGIS escribe directo?» (vecino: la validación del panel) | «¿Qué riesgo aceptó el organismo con la edición simultánea?» «¿Qué regla no alcanza con validar en el panel?» |
| T-N9.3.5 | «¿Cómo llega hoy a QGIS una línea que el organismo dibujó en Google Earth?» (vecino: la importación del KMZ al sistema) | «¿Qué condiciones tiene la imagen de Google Earth y quién las resolvió?» «¿Cuándo no hace falta pasar por Google Earth?» (`PLAN:L151-L153`) |

**Metodología.** B: las pruebas del Anexo B como criterios de aceptación; C: como criterios verificables de la spec. Actividad con N2 y N6: conectar QGIS con dos cuentas y registrar qué puede cada una.

**Ejemplos.** EJ-N9.4 y EJ-N9.5 (A CONSTRUIR).

**Criterios.** La prueba de acceso «no depende de una lista escrita a mano» (`PLAN:L1688`).

### 4.4 U-N9.4 — El visualizador: Leaflet con OpenStreetMap en el panel

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado con A (adaptador aislado); E1, E2 |
| Objetivo | **Muestra** la capa publicada sobre OSM, **oculta y muestra** un tipo y **explica** por qué el mapa va en un componente reemplazable |
| Prerrequisitos | U-N9.3 (T-N9.3.3); de N3, el endpoint que entrega las geometrías; de N4, la interoperabilidad general con JavaScript («Invocación de funciones JS», «Administración del ciclo de vida de las referencias», `IN/Temario-Stack-Dot-NET.md:L255-L257`) |
| Nivel | Esencial la parte conceptual que pide la tarea 3: T-N9.4.5, con T-N9.4.1 y T-N9.4.3 como su base. Es la sección A del estudio de factibilidad, «el visualizador rápido, con Leaflet frente a MapLibre GL JS» (`PLAN:L593-L594`), del compromiso (fila 9) y entregada en el informe preliminar del Encuentro 2 (`PLAN:L862`) [E2]. Complementaria la construcción: mapa en el Bloque 1 y control de tipos en el Bloque 2 (fila 6). La ficha del tramo en el visualizador es opcional: Bloque 3 (`P:indexes/01_PLAN-CUERPO.md:L195`) |
| Evaluación | Prueba 7 del Anexo B, «Mapa liviano: ocultar y mostrar un tipo» (`P:indexes/02_PLAN-ANEXOS.md:L223`), y prueba 3, la baja «desaparece de consultas y mapa» (L219) |

**Temas y contenidos.**
- **T-N9.4.1 Leaflet y el fondo OSM.** Leaflet, «Librería abierta de mapas web» (`P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L90`), con «control de capas de serie» y fondo OSM «con condiciones de uso» (`P:indexes/01_PLAN-CUERPO.md:L234`) [E2]. Qué no es: un GIS; el visualizador va sin análisis ni edición (L88).
- **T-N9.4.2 Capa GeoJSON y control de tipos.** «GeoJSON objects are added to the map through a GeoJSON layer»; la opción `filter` «can be used to control the visibility of GeoJSON features» y `style` da el estilo (`LF-GJ`) [E2]. GeoJSON es además el formato que una guía de industria de LD recomienda para datos geográficos en una API (`LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/90-Guias-de-la-Industria/Zalando-y-otras.md:L125`) [E2]. **Versión de la página:** `LF-GJ` se encabeza «For Leaflet 2.0 beta» y agrega la capa con `new GeoJSON(geojsonFeature).addTo(map);` (consultada el 2026-12-06) [E1]. La referencia que cita el Plan, [19] (`PLAN:L2435`), dice «This reference reflects Leaflet 2.0.0-beta.6, a prerelease of Leaflet 2.0» y lista también «1.9.4 stable» (`LF-REF`, 2026-12-06) [E1]. El Plan no fija versión: la elige la integración junto con K3 (§2, desacuerdo 3; §11), y el código de la guía se escribe contra la versión elegida, no contra la página de la beta.
- **T-N9.4.3 El mapa como componente aislado.** «aislado en un componente para poder cambiar a, por ejemplo, MapLibre GL JS» (`P:indexes/01_PLAN-CUERPO.md:L234`) [E2]. `MAP:L113` propone lo mismo con otro dominio: abstraer «el proveedor cartográfico» [E2]. Es la regla de dependencia de N1 aplicada a la interfaz.
- **T-N9.4.4 Coloreo por un dato.** «(Etapa 2)» (`L234`): fuera de la etapa base; opcional.
- **T-N9.4.5 Leaflet frente a MapLibre GL JS: la sección A del estudio (esencial, conceptual).** El criterio lo da el Plan: «cómo cubre Leaflet, con OpenStreetMap de fondo, lo que pidió el organismo —el control para mostrar u ocultar tipos de elemento y, en la Etapa 2, el coloreado por índice de estado, tránsito y prioridad—, y en qué caso convendría reemplazarlo por MapLibre GL JS, de licencia BSD de tres cláusulas [53]» (`PLAN:L1351-L1353`) [E2]. La sección va «con la forma de un registro de decisión de arquitectura y en no más de dos horas» (`PLAN:L1376`) [E2]. El aislamiento de T-N9.4.3 es lo que hace barato el cambio: «cambiar el fondo o la librería … no afecta al resto» (`PLAN:L355`) [E2]. Qué no es: la construcción del cambio, que no está en el Plan. Las capacidades técnicas de MapLibre no se describen aquí: no se abrió su documentación (SIN VERIFICAR).
- **T-N9.4.6 Condiciones de uso del fondo y de los datos de terceros.** El uso de OSM tiene «dos condiciones, que la etapa base trata como requisitos: mostrar de forma visible la atribución que exige su licencia [45] y respetar la política de uso de sus teselas públicas», que «no ofrece garantía de servicio» (`PLAN:L2181-L2184`) [E2]; si el uso crece, el fondo pasa a otro proveedor o a un servidor propio «sin cambiar el resto del sistema» (`PLAN:L2185-L2187`). Si la geometría se tomara de los datos de OSM y se publicara, «su licencia de datos obligaría a ofrecer la base derivada con la misma licencia» (`PLAN:L2188-L2190`) [E2]. Por qué no Google Maps: «sus condiciones prohíben usar sus servicios junto a un mapa que no sea de Google, como el de Leaflet, y crear contenido a partir de su contenido, por ejemplo digitalizando caminos sobre su imagen satelital [46]» (`PLAN:L2191-L2193`) [E2]. Fuente: Anexo G (`PLAN:L2120`). Qué no es: la licencia del código de la librería.
- **T-N9.4.7 De la capa en C# a la librería de mapa.** El paso que N4 entrega a N9: la «Integración con mapas» (`IN/Temario-Stack-Dot-NET.md:L260`; `N4:L71`, `L203`) [E2]. Contenido: el componente Blazor recibe la capa publicada del endpoint de N3 y se la pasa a la librería del navegador por la interoperabilidad de N4, sin «manipular el DOM que Blazor administra» (`N4:L203`) [E2]. Qué no es: la interoperabilidad general, que es de N4. Las llamadas concretas dependen de la versión de Leaflet (T-N9.4.2): SIN VERIFICAR.

**Preguntas guía.**

| Tema | Identificadora (vecino) | Guías |
| --- | --- | --- |
| T-N9.4.1 | «¿Qué pone el fondo de calles y qué pone el sistema?» (vecino: la capa de tramos) | «¿Qué condiciones de uso tiene el fondo?» (T-N9.4.6) «¿Qué muestra el mapa si el fondo no carga?» (`PLAN:L2187-L2188`) |
| T-N9.4.2 | «¿Cómo oculto los bacheos sin pedir otra vez los datos?» (vecino: un nuevo pedido a la API) | «¿Por qué una baja no aparece en el mapa?» «¿Para qué versión de Leaflet está escrita la página que leo?» |
| T-N9.4.3 | «¿Qué tengo que tocar si mañana se cambia Leaflet por MapLibre?» (vecino: todas las páginas) | «¿Qué más se puede cambiar sin tocar el resto, además de la librería?» (`PLAN:L355`) «¿Cuándo no vale la pena aislar?» |
| T-N9.4.4 | «¿Puedo pintar los tramos según su estado en la etapa base?» (vecino: el control de tipos) | «¿Qué datos pide el organismo para colorear, y en qué etapa?» (`PLAN:L1352`) «¿Qué ofrece la referencia de Leaflet para colorear según un dato?» (`PLAN:L353-L354`) |
| T-N9.4.5 | «¿En qué caso convendría cambiar Leaflet por MapLibre GL JS?» (vecino: el componente aislado, que dice cómo cambiar y no cuándo) | «¿Cómo cubre Leaflet el control de tipos y el coloreado de la Etapa 2?» «¿Qué licencia tiene cada una y qué exige el Plan?» (`P:indexes/01_PLAN-CUERPO.md:L221`) |
| T-N9.4.6 | «¿Qué tengo que mostrar en el mapa para usar el fondo de OpenStreetMap?» (vecino: la licencia del código de la librería) | «¿Por qué no se usa Google Maps ni se digitaliza sobre su imagen?» «¿Cuándo hay que pasar a otro proveedor de teselas o a un servidor propio?» |
| T-N9.4.7 | «¿Cómo llega la capa que entrega la API, desde el componente C#, a la librería del navegador?» (vecino: la interoperabilidad general de N4) | «¿Qué parte del paso es de N4 y cuál es del mapa?» «¿Qué no debe tocar el componente?» (`N4:L203`) |

**Metodología.** B: historia desde la prueba 7; C: spec, plan y tareas del componente (N8).

**Ejemplos.** EJ-N9.6 y EJ-N9.7 (A CONSTRUIR).

**Criterios.** Mapa y QGIS muestran lo mismo (`PLAN:L1679-L1680`); ninguna página usa la librería fuera del componente; la atribución del fondo se ve (`PLAN:L2182-L2183`).

### 4.5 U-N9.5 — Mapa en el campo y análisis de proximidad (idea vial)

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E5, E6 |
| Objetivo | **Explica** por qué el mapa sin señal necesita teselas propias y **describe** el aviso por cercanía y el agrupamiento por radio |
| Prerrequisitos | U-N9.2, U-N9.4; de N4, el cliente sin conexión (C2) |
| Nivel | Opcional: la carga desde el celular es la última etapa del Plan (`P:indexes/00_MASTER-INDEX.md:L95-L97`), fuera de la etapa base |
| Evaluación | Informe breve que compare Leaflet y Mapsui para el teléfono con sus fuentes |

**Temas y contenidos.**
- **T-N9.5.1 Teselas y uso sin conexión.** La idea cita la política de OSM: «Offline use is not permitted on tile.openstreetmap.org» (`IDEA:L382-L385`) [E2; la página citada no la abrió esta comisión]. Por eso el mapa del teléfono usa «teselas propias o de un proveedor que lo permita» (`IDEA:L197`).
- **T-N9.5.2 Mapsui y el descarte de ArcGIS.** Mapsui, «biblioteca de mapas .NET con licencia MIT», con BruTile.MbTiles sin conexión (`IDEA:L376-L378`) [E2]; ArcGIS SDK descartado porque «ata el sistema al ecosistema de Esri» (`IDEA:L197`).
- **T-N9.5.3 Proximidad.** Aviso a 300 m por defecto (`IDEA:L105-L106`) y agrupamiento a 50 m (`IDEA:L168-L169`) [E2], ambos «supuestos a calibrar» (`IDEA:L181-L182`). Es el «Análisis de proximidad» de `MAP:L49`.

**Preguntas guía.**

| Tema | Identificadora (vecino) | Guías |
| --- | --- | --- |
| T-N9.5.1 | «¿Por qué el mapa que anda en la oficina no anda en el camino sin señal?» (vecino: el GPS, que sí anda sin datos) | «¿Qué dice la política de teselas de OSM sobre el uso sin conexión?» «¿Cuándo no hace falta el mapa: quién registra en movimiento?» (`IDEA:L130-L131`) |
| T-N9.5.2 | «¿Con qué biblioteca .NET muestro el mapa del tramo en el teléfono sin atarme a un proveedor?» (vecino: el SDK de ArcGIS) | «¿Qué la deja andar sin conexión?» «¿Por qué se descartó el SDK de ArcGIS?» |
| T-N9.5.3 | «¿Qué dos observaciones son el mismo bache?» (vecino: dos baches cercanos de distinta clasificación, `IDEA:L169`) | «¿De dónde salen los 50 m y los 300 m, y quién los calibra?» «¿Cuándo no se agrupan dos observaciones cercanas?» (`IDEA:L168-L169`) |

**Ejemplos.** EJ-N9.8 y EJ-N9.9 (A CONSTRUIR, opcionales).

**Criterios.** Ningún valor (50 m, 300 m) se presenta como norma: son supuestos.

## 5. Tabla consolidada de ejemplos

Ninguno existe (R2 §3; R3 §2) [E1: `grep -ril 'leaflet\|postgis\|mapsui'` en `LD/Guides` y en `src` de Lab-E2E, sin resultados]. Todo va A CONSTRUIR, con datos sintéticos (K22).

| Id | Tema | Tipo | Estado | Descripción | Escenario | Aporte al caso (Relevamiento-Tramos-Viales-V1) |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N9.1 | T-N9.1.1–3 | puntual | A CONSTRUIR | Tabla de `MAP:L58-L66` reescrita con piezas y ejemplos viales | E1, E3 | Vocabulario común del caso |
| EJ-N9.2 | T-N9.2.1–3 | puntual | A CONSTRUIR | Tramo sintético como línea; largo en grados frente a metros; SRC como parámetro ILUSTRATIVO | E1 | Tramo en el mapa (`IDEA:L133`) |
| EJ-N9.3 | T-N9.2.4 | puntual | A CONSTRUIR | KMZ sintético abierto en QGIS; se anota SRC y altura | E3 | Fuera de la idea, que pospone importar el catálogo (`IDEA:L73`); se ancla a la prueba 6 del Anexo B, «Alta en QGIS pegando una línea de KMZ» (`P:indexes/02_PLAN-ANEXOS.md:L222`) |
| EJ-N9.4 | T-N9.3.1–2 | integración (N2, N6) | A CONSTRUIR | QGIS sobre PostGIS en contenedor con cuenta de técnico y de consulta | E3 | Quién corrigió cada tramo |
| EJ-N9.5 | T-N9.3.3–4 | integración (N5) | A CONSTRUIR | Capa sin bajas; rechazo fuera de la provincia; prueba de acceso de consulta | E3, E2 | Sólo lo vigente en el mapa |
| EJ-N9.6 | T-N9.4.1–2, T-N9.4.6–7 | puntual | A CONSTRUIR | Componente de mapa Leaflet + OSM con capa GeoJSON y control de dos tipos; criterio: atribución del fondo visible (`PLAN:L2182-L2183`) | E1, E2 | Mapa de lo relevado (`IDEA:L157-L158`) |
| EJ-N9.7 | T-N9.4.3 | puntual | A CONSTRUIR | El componente detrás de una abstracción; se cambia el proveedor sin tocar páginas | E1 | Panel estable ante el cambio |
| EJ-N9.8 | T-N9.5.1–2 | puntual, opcional | A CONSTRUIR | Mapa del tramo sin conexión con teselas propias | E5 | Mapa en el campo (`IDEA:L130-L141`) |
| EJ-N9.9 | T-N9.5.3 | puntual, opcional | A CONSTRUIR | Agrupamiento por radio de observaciones sintéticas | E6 | Revisión (`IDEA:L168-L170`) |
| EJ-N9.10 | T-N9.2.5 | puntual, complementario | A CONSTRUIR | Prueba exploratoria: leer un KMZ sintético desde código y cargar su línea como geometría de un tramo de prueba sin geometría, en una rama que no se integra y sobre una base de prueba (`PLAN:L695-L697`) | E3 | Fuera de la idea (`IDEA:L73`); mide la importación opcional del Bloque 3 (`PLAN:L1340-L1345`) |
| EJ-N9.I | U-N9.2–4 | integración | A CONSTRUIR | El tramo de E1 recibe geometría en QGIS, aparece en la capa publicada y en el visualizador; la baja lo saca de ambos | E1 → E3 | Tramo → mapa del caso |

## 6. Dependencias

| Dirección | Núcleo | Qué | Coherencia con `MAPA` §3 |
| --- | --- | --- | --- |
| Toma | N2 | Geometría persistida (T-N2.2.3), cuentas por vía (T-N2.2.2), estructura versionada | Coincide («geometría PostGIS») |
| Toma | N4 | El panel donde vive el componente y la interoperabilidad general de JavaScript; N4 le entrega a N9 la «Integración con mapas» (T-N9.4.7; `N4:L71`, `L203`) | Coincide («panel, captura») |
| Toma | N3 | El endpoint de sólo lectura que entrega la capa | **Diferencia declarada:** `MAPA` §3 no traza N3 → N9; el Plan expone cada caso de uso por la API antes de su pantalla (`P:indexes/01_PLAN-CUERPO.md:L232`) |
| Toma | N1 | Puerto y adaptador para aislar el mapa | **Diferencia declarada:** el Plan pide el aislamiento (`L234`) |
| Toma | N6 | PostGIS en contenedor | **Diferencia declarada:** la necesita EJ-N9.4 |
| Entrega | N2 | Tipo de geometría por capa y SRC (`N2` §8, pregunta 3) | Coincide con lo que N2 pide |
| Entrega | N5 | Criterios: fuera de la provincia, capa sin bajas, la aplicación no pisa a QGIS (`P:indexes/01_PLAN-CUERPO.md:L344`) | Coincide («objeto a probar») |
| Entrega | NI | EJ-N9.I y las unidades opcionales del campo | Coincide |

**Respuesta a N2.** El SRC no lo puede fijar el temario: es «(dato a completar)» del organismo (`PLAN:L1617`) [E2]. N9 entrega el criterio (una referencia, largo en unidad métrica, `PGIS-GEO`) y el ejemplo la declara como parámetro ILUSTRATIVO. Npgsql «isn't aware of your required coordinate system» (`NPG-NTS`) [E2]: la restricción la declara la migración de N2.

## 7. Contradicciones asignadas (K13, K15)

### 7.1 K13 — El modelo usa otro dominio

`MAP` ejemplifica con reclamos municipales y Google Maps (`MAP:L45`, `L64`, `L96-L102`, `L113-L115`) y nombra SQL Server Spatial junto a PostGIS (`L79`) [E2]. **Resolución** (la de `N10` §3.5, aplicada): se copia el patrón y no el contenido.

| Se toma de `MAP` | Se reemplaza | Ancla del reemplazo |
| --- | --- | --- |
| La distinción API de mapas / GIS (L56-L66, L117) | «Analizar reclamos por barrio» → cruzar la red con una capa externa | `P:indexes/02_PLAN-ANEXOS.md:L225` [E2] |
| El esquema de capas (L71-L81) | Google Maps → Leaflet + OSM, por el código abierto y porque las condiciones de Google Maps prohíben usarlo junto a un mapa que no sea de Google (T-N9.4.6); SQL Server Spatial → PostGIS | `P:indexes/01_PLAN-CUERPO.md:L221`, `L233-L234`; `PLAN:L2191-L2193` [E2] |
| Abstraer el proveedor (L113) | «módulo … Servicios Geoespaciales» para GDA y reclamos → componente de mapa del panel | `L234` [E2] |

Geocodificación y routing no se trasladan (§1.4).

### 7.2 K15 — Tres fuentes de mapas, sin material

Tabla diferencial (`Mesa` §3.3, «Caso que funciona antes que diseño»):

| Eje | Plan | Idea | SigmaVial |
| --- | --- | --- | --- |
| Mapa web | Leaflet + OSM (`P:…/01_PLAN-CUERPO.md:L234`) | Leaflet + OSM (`IDEA:L197`) | Leaflet + esri-leaflet contra ArcGIS (`S:…/00_MASTER-INDEX.md:L37`) |
| GIS de escritorio | QGIS (`L235`) | no lo nombra | no lo nombra |
| Base | PostgreSQL con PostGIS (`L233`) | PostgreSQL (`IDEA:L194`) | coordenadas en grados decimales, presentadas en sexagesimal, «inferido, confianza media» (`S:indexes/07_MODELO-DE-DATOS.md:L64`); en el inventario se «**derivan de la progresiva**» (`L137`) |
| Sin conexión | etapa final (`P:…/00_MASTER-INDEX.md:L95-L97`) | central, con Mapsui como alternativa (`IDEA:L197`) | — |
| Rol | proyecto (F3) | fuente de ejemplos (F8) | «material de estudio» (`P:indexes/01_PLAN-CUERPO.md:L117`) |

**Resolución** [E2 en cada celda]. Plan e idea coinciden en Leaflet + OSM. El Plan fija lo esencial y complementario (U-N9.1 a U-N9.4); lo propio de la idea entra como opcional (U-N9.5); SigmaVial, sólo como contraste (T-N9.1.3, T-N9.2.2, T-N9.2.3); ArcGIS queda descartado por el Plan (código abierto) y por la idea (atadura a Esri). La falta de material se cubre con A CONSTRUIR (§5).

### 7.3 Elevada a la integración

Si el caso de estudio usa la captura sin conexión, U-N9.5 deja de ser opcional **para el caso**, no para el temario. Es K14 (NI, N4): se eleva con ese motivo.

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Tipo | Depende de |
| --- | --- | --- | --- |
| 1 | Guía U-N9.1 + U-N9.2 (sin T-N9.2.5), EJ-N9.1 a EJ-N9.3, y las partes conceptuales esenciales de U-N9.3 y U-N9.4 (T-N9.3.5, T-N9.4.5) para las secciones A y C del informe preliminar del Encuentro 2 (`PLAN:L862`) | guía y ejemplos | N10 |
| 2 | Guía U-N9.3 con EJ-N9.4 y EJ-N9.5 | guía y prueba de integración | N2, N5, N6 |
| 3 | Guía U-N9.4 con EJ-N9.6 y EJ-N9.7 | guía y ejemplos | N1, N3, N4 |
| 4 | T-N9.2.5 con EJ-N9.10, la prueba exploratoria del Bloque 2 | guía y ejemplo complementarios | N2 |
| 5 | EJ-N9.I, el tramo de punta a punta | prueba de concepto de integración | 1 a 3 |
| 6 | Guía U-N9.5 con EJ-N9.8 y EJ-N9.9 | opcional | NI (K14) |

Las preguntas abiertas para la segunda instancia y la integración están en §11.

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `IN/Temario-Manejo-Mapas.md:L8-L117` | API de mapas frente a GIS, esquema de capas, abstracción del proveedor (K13) |
| `P:indexes/01_PLAN-CUERPO.md:L183-L197`, `L221`, `L231-L235`, `L275-L277`, `L344` | Niveles, stack de mapas, código abierto, reparto, pruebas |
| `P:indexes/02_PLAN-ANEXOS.md:L205`, `L218-L227`, `L239`, `L253-L262` | Pruebas del Anexo B, terminado, cuentas, integración por datos |
| `P:indexes/05_GLOSARIO-Y-REFERENCIAS.md:L79-L94`, `L111` | Capa publicada, SRC, KML/KMZ, Leaflet, PostGIS, QGIS, SAER |
| `PLAN:L1607-L1619`, `L1655-L1688`, `L2389`, `L2421-L2490` | Modelo, QGIS, capas publicadas, referencias oficiales |
| `PLAN:L151-L153`, `L355`, `L593-L595`, `L695-L697`, `L862`, `L1308-L1353`, `L1376` | Flujo actual con Google Earth, tarea 3 (secciones A y C), prueba exploratoria del KMZ, estudio de factibilidad A.4, Encuentro 2 |
| `PLAN:L2120`, `L2181-L2198` | Anexo G: condiciones de OSM, de Google Maps y de Google Earth |
| `S:indexes/00_MASTER-INDEX.md:L33-L41`; `S:indexes/07_MODELO-DE-DATOS.md:L64`, `L137` | Visor SIG y coordenadas de SigmaVial (contraste) |
| `IN/Temario-Stack-Dot-NET.md:L255-L260`; `N4:L71`, `L203` | Interoperabilidad con JavaScript e «Integración con mapas» |
| `IDEA:L73-L197`, `L376-L385` | Mapa de campo, proximidad, teselas, Mapsui |
| `LD/…/Zalando-y-otras.md:L125`; `N2` T-N2.2.3; `N10` §3.5–§5 | GeoJSON en una API; reparto de la geometría; forma común |
| `NPG-NTS`, `PGIS-GEO`, `LF-GJ`, `LF-REF` (consultadas 2026-12-06) | SRC no restringido por el proveedor; 4326 en grados; capa GeoJSON con `filter` y `style` (página de la 2.0 beta); versiones de la referencia [19] |
| R1 §2–§5; R2 §3; R3 §2, §4; R4 §1.7 | Relevamiento |

## 10. Lo que revisé y está bien

1. `MAPA` §2 dice que N9 no tiene ejemplos en LD ni en Lab-E2E: se sostiene [E1, §5].
2. Las fuentes de N9 que cita `MAPA` §2 dicen lo que el mapa les atribuye [E2, leídas].
3. El reparto con `N2` (SRC y tipo en N9; paquete en N2) cierra sin solapamiento.

## 11. Preguntas abiertas

- **(a) Versión de Leaflet.** `LF-REF` refleja la 2.0.0-beta.6 y lista la 1.9.4 como estable; el Plan no elige. Decide la integración, junto con K3 (T-N9.4.2).
- **(b) El SRC del organismo** (`PLAN:L1617`).
- **(c) Funciones de PostGIS para T-N9.3.4,** con la referencia oficial.
- **(d) ¿Hay una solución más chica?** [C, del refutador] EJ-N9.1 es la actividad de U-N9.1 más que un ejemplo, y EJ-N9.7 es el componente de EJ-N9.6 detrás de una abstracción. ¿Se fusionan EJ-N9.6 y EJ-N9.7, y EJ-N9.1 pasa a «Metodología»? Con los 11 ejemplos A CONSTRUIR de §5 quedarían 9. Es conjetura: no funda corrección y lo decide la integración.

## 12. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N9 | Comisión: documento inicial |
| 1.1 | 2026-12-06 | aplicador N9 | Aplicación de la refutación (`09-Mapas-Y-GIS.refutacion.md`): H-N9.1 (partes conceptuales esenciales de U-N9.3 y U-N9.4; T-N9.3.5 y T-N9.4.5); H-N9.2 (T-N9.4.6, atribución como criterio de EJ-N9.6, ancla de K13); H-N9.3 (T-N9.2.5 y EJ-N9.10); H-N9.4 (celda de SigmaVial en K15 y contraste en T-N9.2.2 y T-N9.2.3); H-N9.5 (aporte de EJ-N9.3); H-N9.6 (guías completas, identificadoras de T-N9.4.4 y U-N9.5); H-N9.7 (versión de `LF-GJ` y referencia [19]); H-N9.8 (T-N9.4.7 y reparto con N4); H-N9.9 (capa publicada; cifra ILUSTRATIVO); H-N9.10 (anclas de §1.2 y §1.3; enlace roto de `MAP`). H-N9.11 (C) pasa a §11 (d). Detalle en `09-Mapas-Y-GIS.aplicacion.md` |

Sigue: integración (WF3) · presidencia
