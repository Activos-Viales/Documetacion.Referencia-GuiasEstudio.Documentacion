| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N9 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera y §0 «Mapa de carga» (L91-L111); §2.2, fila «Diseño de una norma» (L161); §3.2 y §3.3 (L265-L295). `Rule-Escalas-De-Juicio` §3.3 (L105-L126). No cargué `Excepcion-A-Un-Conocimiento` ni `Cadena-De-Consecuencias`: no propongo excepciones ni elijo entre opciones |
| Lo que cargué de ellas | Clase de ancla en cada hallazgo; un `C` sólo funda una pregunta; una ausencia, sólo con E1; «comportamiento no es restricción». P0–P3 según `002` §4 |

# Refutación de N9 — Mapas y GIS

## Índice

1. [Alcance](#1-alcance)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Alcance

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/09-Mapas-Y-GIS.md` (361 líneas, leído entero). Lo contrasté con `001`, `002` §1–§5, `MAPA` §0–§5 (N9, K13, K15), `N10` §3.2, §3.5, §4 y §5, R1 §3 y las fuentes. Prefijos: los del documento (`P:`, `PLAN`, `IDEA`, `MAP`, `S:`). Sin cómputo; tres páginas web abiertas el 2026-12-06.

```mermaid
flowchart LR
  F[Fila 9: tarea 3, compromiso] -->|A: Leaflet vs MapLibre| U4[U-N9.4 complementaria]
  F -->|C: QGIS y Google Earth → KMZ| U3[U-N9.3 complementaria]
  F -->|«factibilidad de KMZ»| U2[U-N9.2 esencial]
```

## 2. Hallazgos

**H-N9.1 · P1 · E2: el compromiso pide Leaflet frente a MapLibre y el flujo QGIS, y N9 los deja complementarios.**
- `PLAN:L593-L595`, tarea 3: «A, el visualizador rápido, con Leaflet frente a MapLibre GL JS [53]; … C, el trabajo con QGIS sobre la base, incluida la vía Google Earth → KMZ → QGIS». La fila 9 la da como compromiso, «Todo salvo la prueba» (`P:indexes/01_PLAN-CUERPO.md:L193`).
- N9 usa esa fila para hacer esencial U-N9.2 (L158), pero no para U-N9.3 ni para U-N9.4, que quedan complementarias (L189, L220). `N10` §5.4 dice «Esencial: lo necesita el compromiso, directamente o como prerrequisito». Además, ningún tema trata la comparación con MapLibre: sólo aparece como reemplazo (T-N9.4.3).
- **Impacto:** A y C llegan a su sección de factibilidad, que es entregable del Encuentro 2 (`PLAN:L862`), sin guía.
- **Dirección:** separar en U-N9.3 y U-N9.4 la parte conceptual que pide la tarea 3 y declararla esencial: criterios para comparar Leaflet y MapLibre, y el flujo Google Earth → KMZ → QGIS. La construcción sigue complementaria.

**H-N9.2 · P1 · E2: faltan las condiciones de uso del fondo y de los datos de terceros.**
- `PLAN:L2181-L2183` dice que el uso de OSM tiene dos condiciones «que la etapa base trata como requisitos»: la atribución visible y la política de teselas. `PLAN:L2188-L2193` agrega la licencia que se hereda si la geometría sale de OSM y por qué no se usa Google Maps: sus condiciones «prohíben usar sus servicios junto a un mapa que no sea de Google, como el de Leaflet». R1 §3 lo pide como capacidad 15.
- N9 sólo tiene una pregunta guía sin contenido («¿Qué condiciones de uso tiene el fondo?», L233), y la política de teselas aparece únicamente para el uso sin conexión (T-N9.5.1). K13 justifica el cambio de Google Maps sólo por el código abierto (L305).
- **Impacto:** EJ-N9.6 puede salir sin atribución, y el novel no sabe por qué no se digitaliza sobre imagen de Google.
- **Dirección:** agregar un tema de condiciones de fondo y datos, anclado al Anexo G, con «atribución visible» como criterio de EJ-N9.6. En K13, anclar el reemplazo también a `PLAN:L2191-L2193`.

**H-N9.3 · P1 · E2: falta la prueba exploratoria del KMZ (capacidad 16).**
- `PLAN:L695-L697`: en el Bloque 2, B debe «leer un archivo KMZ del organismo y cargar su línea como geometría de un tramo de prueba, … con un tope de cuatro horas». La importación de KMZ figura en el Bloque 3 como opcional (`P:indexes/01_PLAN-CUERPO.md:L195`).
- N9 sólo abre el KMZ en QGIS (EJ-N9.3, L272). No tiene un tema ni un ejemplo para leerlo desde código, y no nombra la importación.
- **Impacto:** B no tiene guía para una tarea del Plan.
- **Dirección:** agregar un tema y un ejemplo complementarios para la prueba exploratoria, y la importación como opcional, anclados a A.4 (`PLAN:L1308-L1320`).

**H-N9.4 · P2 · E2: K15 niega datos espaciales en SigmaVial, y el relevamiento sí los tiene.**
- En la tabla, la celda Base de SigmaVial dice «sin datos espaciales relevados» y no tiene ancla (L318), aunque L322 declara «E2 en cada celda».
- `S:indexes/07_MODELO-DE-DATOS.md:L64` registra coordenadas que «se almacenan en grados decimales» (con la marca «inferido, confianza media»), y `L137` dice que se «**derivan de la progresiva**».
- **Impacto:** se pierde el contraste AS-IS justo para T-N9.2.2 (progresiva frente a geometría) y T-N9.2.3 (grados).
- **Dirección:** corregir la celda con su ancla y su marca de confianza, y usarla como contraste en U-N9.2.

**H-N9.5 · P2 · E2: EJ-N9.3 le asigna a la idea un aporte que la idea pospone.**
- La fila de EJ-N9.3 dice «Catálogo de tramos (`IDEA:L73`)» (L272). `IDEA:L73` dice: «Lo carga planeamiento, a mano; importarlo de otra fuente queda para después».
- **Impacto:** el caso hereda una importación que la idea excluye.
- **Dirección:** anclar el aporte a la prueba 6 del Anexo B (`P:indexes/02_PLAN-ANEXOS.md:L222`) y declararlo fuera de la idea.

**H-N9.6 · P2 · E4 + E2: las fichas de tema no tienen las preguntas mínimas.**
- `N10` §5.2 pide en cada tema la identificadora y «al menos dos guías».
- De los 17 temas, sólo T-N9.1.1 y T-N9.2.3 tienen dos guías (L141, L173). Otros doce tienen una (L142-L143, L171-L174, L202-L205, L233-L235). T-N9.4.4 no tiene preguntas. U-N9.5 tiene dos identificadoras para tres temas y ninguna guía (L258).
- **Impacto:** la segunda instancia completa las preguntas sin criterio común.
- **Dirección:** completar las guías, con la de cierre «¿cuándo no aplica?» (`N10` §4, sección 5), y dar identificadora a T-N9.4.4 y a T-N9.5.2.

**H-N9.7 · P2 · E2: GeoJSON se apoya en la documentación de una beta.**
- La página `LF-GJ`, abierta el 2026-12-06, se encabeza «For Leaflet 2.0 beta» y usa `new GeoJSON(geojsonFeature).addTo(map);`.
- N9 basa T-N9.4.2 y EJ-N9.6 en esa página sin decirlo (L225), y además declara que «el Plan no da versión». El Plan sí cita su referencia [19], `https://leafletjs.com/reference.html` (`PLAN:L2435`).
- **Impacto:** los noveles copian la API de una beta, y K3 suma un eje de versión sin declararlo.
- **Dirección:** declarar la versión de la página, citar [19] y dejar la versión a la integración, junto con K3.

**H-N9.8 · P2 · E2: la integración de Leaflet en Blazor Server queda entre N4 y N9 sin dueño.**
- N4 dice: «El componente de mapa Leaflet …: N9. N4 entrega la interoperabilidad con JavaScript que lo aloja» (`04-…md:L71`). También le entrega a N9 «Integración con mapas» (`IN/Temario-Stack-Dot-NET.md:L260`; `04-…md:L203`).
- N9 devuelve el tema: «JavaScript en Blazor: N4» (L56) y «de N4, la integración del componente en Blazor» (L219). No cita `Temario-Stack-Dot-NET:L260`.
- **Impacto:** nadie enseña a pasar la capa de C# a Leaflet.
- **Dirección:** que N9 tome ese paso como tema de U-N9.4, con el interop general como prerrequisito de N4, o elevarlo a la integración.

**H-N9.9 · P2 · E1: «vista» es un agregado y «0,02» es una cifra sin marca.**
- La cadena pone como artefacto de la pregunta 8 «La vista sin bajas» (L114). `grep -n -w -i 'vista\|vistas\|view' PLAN` da 4 líneas propias (L178, L985, L2089, L2196) y ninguna habla de una vista de base. El Plan dice «capas publicadas» (`PLAN:L1677`).
- La identificadora de T-N9.2.3, «¿Por qué el largo de mi tramo dio 0,02?» (L173), trae una cifra sin fuente y sin la marca ILUSTRATIVO (carta, regla 1).
- **Dirección:** cambiar «vista» por «capa publicada», o marcar la elección como propuesta, y marcar la cifra como ILUSTRATIVO.

**H-N9.10 · P3 · E2 + E1: anclas imprecisas y un enlace roto.**
- §1.2 ancla KML/KMZ en `02:L260`, que no los nombra: están en `05:L87`.
- L48 atribuye a `02:L205` que la demostración «levanta PostGIS», y la línea dice «sistema levantado con contenedores desde cero».
- `MAP:L29` y `L53` enlazan `INPUTs/Images/…` desde `IN/`. La prueba `ls INPUTs/INPUTs` da «No existe el fichero o el directorio». N9 los da como «apoyo existente» (L147).
- **Dirección:** corregir las anclas y anotar que el enlace de `MAP` está roto (K18).

**H-N9.11 · P3 · C: ¿hay una solución más chica?**
- EJ-N9.1 es la actividad de U-N9.1, no un ejemplo, y EJ-N9.7 es el mismo componente de EJ-N9.6 detrás de una abstracción.
- **Pregunta:** ¿se fusionan EJ-N9.6 y EJ-N9.7, y EJ-N9.1 pasa a «Metodología»? Así quedarían 8 ejemplos A CONSTRUIR en lugar de 10.

## 3. Anclas verificadas

| Ancla | Resultado |
| --- | --- |
| `001:L36` (F6) | Coincide |
| `P:…/01_PLAN-CUERPO.md:L183-L197` (filas 1, 2, 9; L195, Bloque 3) | Coincide |
| `01:L221`, `L231`, `L234`, `L235`, `L275`, `L277`, `L344` | Coinciden |
| `02:L219-L227` (pruebas 3 a 11), `L239`, `L253`, `L259`, `L261`, `L262` | Coinciden |
| `02:L260` (KML/KMZ) · `02:L205` (PostGIS) | Parcial (H-N9.10) |
| `05:L79`, `L82`, `L83`, `L87`, `L88`, `L90`, `L94`, `L111` | Coinciden |
| `PLAN:L1611-L1618`, `L1669-L1670`, `L1679-L1680`, `L1685-L1688`, `L2389` | Coinciden |
| `IDEA:L76`, `L105-L106`, `L130-L141`, `L168-L170`, `L181-L182`, `L194`, `L197`, `L376-L385` | Coinciden |
| `IDEA:L73` como aporte de EJ-N9.3 | Contradice (H-N9.5) |
| `MAP:L14`, `L36`, `L45`, `L49`, `L64`, `L79`, `L113`, `L117` | Coinciden (el archivo tiene 116 saltos; L117 es la última línea, sin salto final) |
| `S:…/00_MASTER-INDEX.md:L37` | Coincide |
| `LD/…/Zalando-y-otras.md:L125` (GeoJSON) | Coincide |
| `N2` T-N2.2.3, EJ-N2.10, §8 pregunta 3 (`02-…md:L180`, `L311`, `L366`) | Coinciden |
| `PGIS-GEO` · `NPG-NTS` (2026-12-06) | Coinciden con la cita |
| `LF-GJ` (2026-12-06) | La cita coincide; la página es de la 2.0 beta (H-N9.7) |
| `ls IN/Images/mapa-1.jpg mapa-2.jpg` [E1] | Existen; el enlace desde `MAP` está roto |
| `grep -ril 'leaflet\|postgis\|mapsui'` en `LD/Guides` y en `src` de Lab-E2E [E1] | Sin resultados: coincide con §5 |
| K15, «Idea: no nombra QGIS» [E1: `grep -n -i qgis IDEA`] | Sin resultados: coincide |

## 4. Lo que revisé y está bien

1. Las citas del Plan sobre el modelo, las cuentas, la capa publicada y las pruebas del Anexo B son literales y están en la línea que se da.
2. «No hay material de mapas en LD ni en Lab-E2E» se sostiene con E1.
3. El reparto con N2 (SRC y tipo de geometría en N9; paquete en N2) cierra: `02-…md:L311` dice «SRC y tipo, de N9».

Sigue: aplicación · aplicador N9
