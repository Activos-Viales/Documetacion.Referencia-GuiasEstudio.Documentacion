# U-N9.1 · escritura (fase 1150, tanda 1)

Mesa de escritura (carta 019 §2.3, despacho 1150, carta 026 §3). 2026-12-09. Voces de `TR-C-MAP` §0: V-GIS, V-EDM, V-ACA, UX, V-NOV.

## Caracteres (`wc -m`, por bloque)

| Bloque | Caracteres | Rango 11.000–26.000 |
| --- | --- | --- |
| Apertura con el ejemplo base | 3.610 | — |
| T-N9.1.1 | 10.994 | 6 por debajo: tema conceptual, sin código; no se estira |
| T-N9.1.2 | 11.801 | dentro |
| T-N9.1.3 | 15.533 | dentro (lleva la tabla entera, M4) |
| Total | 41.938 | trazado: 18.000 (2,3×) |

Ninguna sección pasa de 30.000; ninguna tiene cinco definiciones.

## Lo que `PL` no resolvió

- **Ejemplo base** (`PL` §4): EJ-N9.1 atraviesa el capítulo; va una vez en la apertura con sus seis campos, y las secciones remiten.
- **Tabla en tres temas:** las columnas se comentan donde se completan (T-N9.1.1: pieza, qué hace, clase, por qué; T-N9.1.2: qué no es; T-N9.1.3: capa y dónde), con remisión (`PL` §5.2, parte 7). La tabla entera va una sola vez, en T-N9.1.3 (carta 026, línea 1); T-N9.1.1 y T-N9.1.2 muestran sólo tres columnas de sus filas.
- **«Capa» con dos sentidos** (esquema y GIS), más las capas de Clean: va como «qué no es» de T-N9.1.3.

## V-NOV

Marcó: API, tesela, GIS/SIG, extensión, capa, LTR, `rc`, geocodificación, *routing*, backend, componente, NetTopologySuite. Cada uno se define en su primer uso. C2, C3 y C5 se glosan en la apertura. Para el glosario común (etapa 5): tesela, API de mapas, GIS/SIG, extensión, LTR, geocodificación.

## Decisiones técnicas (avisos)

1. **El visor del sistema de referencia** (`ART` §5.8.2, objetivo de U-N9.1) va como contraste **ILUSTRATIVO**, sin atribuirlo: «un visor hecho con Leaflet y `esri-leaflet` que pide sus capas a un servidor ArcGIS». Su única fuente (`S:` L37) es privada. Medí hoy con `ls-remote`: `Activos-Viales/Documentacion-Relevamiento.SigmaVial.Documentacion` **no responde, es privado**; `Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion` (`MAP`) **responde, es público**. No cito ninguno de los dos, así que no los sumé a `VIS`. Lo dejo para la presidencia (el ejecutor avisó lo mismo).
2. **`MAP` no se cita** (K13, el patrón): el esquema de dos caminos va como «criterio de esta guía», con las piezas ancladas en el Plan.
3. **El Plan se cita textual, sin ancla** (carta 019 §5), como U-N6.1: la definición de terminado (punto 1), la tabla de decisiones (`PC` L221, L232-L235), el glosario (`PG` L88, L94; Leaflet y OpenStreetMap), la prueba 9 (`PA` L225) y Google Maps (`FPT` L2191-L2193).
4. **Fuentes abiertas hoy y citadas por su texto:** leafletjs.com; postgis.net; QGIS, *Gentle Introduction*, «Introducing GIS» (3.44); QGIS *Roadmap*: «Currently available binaries: LTR 3.44.16 and Latest 4.4.0» (la 3.44.17, prevista para el 2026-12-18). Son 3 páginas más la hoja de ruta, para la versión.
5. **Los anclas** a T-N9.2 a T-N9.5 son de esta guía, sin marca; las de las guías 1 y 3 y de Entorno llevan `<!-- etapa 6 -->`.
