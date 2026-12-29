| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N9 |
| Corrige | — |
| Secciones leídas | Carta 012; `001` entero; `002` §1–§5; `003`; `MAPA` §0, §1, §2 (N9), §3 (fila N9), §4 (K13, K15), §5; `09-Mapas-Y-GIS.md` y su refutación, enteros; R1 §3 (ítems 15 y 16) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 y §3.3 (L265-L295); `Rule-Escalas-De-Juicio` §3.3 (L105-L126) |
| Lo que cargué de ellas | «Quien lo aplica lo verifica»; un `C` sólo funda una pregunta; la unidad de aplicación es el documento; E1–E4 fundan corrección |

# Aplicación de la refutación de N9 — Mapas y GIS

## Índice

1. [Resultado](#1-resultado)
2. [Hallazgos](#2-hallazgos)
3. [Comprobación del documento](#3-comprobación-del-documento)

## 1. Resultado

Once hallazgos: 9 aplicados, 1 aplicado en parte (H-N9.6) y 1 a preguntas abiertas (H-N9.11, clase C). Ninguno rechazado: toda evidencia E1/E2 se sostuvo al reabrirla. Prefijos como en el documento; `PLAN` = `Final-Plan-Trabajo.md`.

## 2. Hallazgos

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N9.1 P1 E2 | `sed -n 590,597p PLAN`: L594-L595 dicen «A, el visualizador rápido, con Leaflet frente a MapLibre GL JS [53]; … C, … la vía Google Earth → KMZ → QGIS». Fila 9 «Todo salvo la prueba» (`P:…01:L197`); Encuentro 2 en L862. Sostenida | Aplicar | §4.3 y §4.4, Nivel: parte conceptual esencial; nuevos T-N9.3.5 (`PLAN:L151-L153`, `L1326`, `L1336-L1339`, `L1376`, `L2194-L2198`) y T-N9.4.5 (`PLAN:L1351-L1353`, `L355`, `L1376`); §8 prioridad 1; §1.2 | `grep -o 'T-N9\.[0-9]\.[0-9]'` lista T-N9.3.5 y T-N9.4.5; los dos tienen fila de preguntas |
| H-N9.2 P1 E2 | `sed -n 2176,2196p PLAN`: «dos condiciones, que la etapa base trata como requisitos» (L2182) y Google Maps (L2191-L2193). R1 §3 ítem 15. Sostenida | Aplicar | §4.4: nuevo T-N9.4.6 anclado al Anexo G (`PLAN:L2120`, `L2181-L2193`); Criterios y EJ-N9.6 con «atribución visible»; §7.1, fila de K13 con `PLAN:L2191-L2193` | La guía «¿Qué condiciones de uso tiene el fondo?» ahora remite a T-N9.4.6 |
| H-N9.3 P1 E2 | `sed -n 692,698p PLAN` (prueba exploratoria, tope de 4 h) y `sed -n 1306,1345p` (A.4, punto 3); `P:…01:L195`, importación opcional. Sostenida | Aplicar | §4.2: nuevo T-N9.2.5 (complementario; importación opcional) y Nivel; §5: EJ-N9.10; §8 prioridad 4 | Fila de EJ-N9.10 en §5; la librería para leer KMZ queda SIN VERIFICAR |
| H-N9.4 P2 E2 | `sed -n 64p` y `137p` de `S:indexes/07_MODELO-DE-DATOS.md`: «grados decimales … (inferido, confianza media)» y «**derivan de la progresiva**». Sostenida | Aplicar | §7.2: celda Base de SigmaVial con anclas y marca; contraste AS-IS en T-N9.2.2 y T-N9.2.3; resolución de K15 | `grep 'sin datos espaciales'`: sin resultados |
| H-N9.5 P2 E2 | `sed -n 73p IDEA`: «importarlo de otra fuente queda para después»; `P:…02:L222`, prueba 6. Sostenida | Aplicar | §5: aporte de EJ-N9.3 declarado fuera de la idea y anclado a la prueba 6 | La fila cita `IDEA:L73` sólo como exclusión |
| H-N9.6 P2 E4+E2 | `N10` §5.2 (L195): «al menos dos guías». Recuento propio: los temas eran 18, no 17; el resto del recuento coincide | Aplicar en parte | §4.1–§4.5: identificadora y al menos dos guías en los 23 temas; T-N9.4.4 y U-N9.5 pasan a tabla con identificadora por tema. La de cierre («¿cuándo no aplica?» o equivalente) va en 16 de 23: no se agregó donde ninguna fuente da el caso en que el tema no aplica (regla 1 de la carta) | `awk` sobre las filas `^| T-N9`: 23 filas, todas con 2 o más guías |
| H-N9.7 P2 E2 | WebFetch de `LF-GJ` (2026-12-06): «For Leaflet 2.0 beta», `new GeoJSON(geojsonFeature).addTo(map);`. `PLAN:L2435`: [19] es `reference.html`, que dice «This reference reflects Leaflet 2.0.0-beta.6» y lista «1.9.4 stable». Sostenida | Aplicar | Siglas (`LF-REF`); §2, fila V-WEB y desacuerdo 3; T-N9.4.2 con la versión de la página y la decisión a la integración con K3; §11 (a); §9 | `grep 'el Plan no da versión'`: sin resultados |
| H-N9.8 P2 E2 | `N4:L71`, `N4:L203` e `IN/Temario-Stack-Dot-NET.md:L260` coinciden con la cita. Sostenida | Aplicar (N9 toma el paso) | §1.4; U-N9.4, prerrequisitos (`Temario-Stack:L255-L257`); nuevo T-N9.4.7; §6, fila N4; §9 | `grep 'JavaScript en Blazor: N4'`: sin resultados |
| H-N9.9 P2 E1 | `grep -n -w -i 'vista\|vistas\|view' PLAN`: ninguna «vista» de base; `PLAN:L1677`, «capas publicadas». La cifra 0,02 no tenía marca. Sostenida | Aplicar | §3.2, pregunta 8: «La capa publicada sin bajas» (`PLAN:L1677-L1679`); T-N9.2.3: cifra ILUSTRATIVO | `grep -w vista`: sin resultados |
| H-N9.10 P3 E2+E1 | `P:…02:L260` no nombra KML/KMZ; `P:…05:L87` sí. `P:…02:L205` dice «sistema levantado con contenedores desde cero». `ls INPUTs/INPUTs` da «No existe el fichero o el directorio»; las imágenes existen en `IN/Images/`. Sostenida | Aplicar | §1.2 (ancla `05:L87`); §1.3, fila E2/E4 (cita literal y `P:…01:L233`); §4.1, Ejemplos: enlace roto de `MAP:L29`, `L53` (K18) | Las anclas nuevas se abrieron con `sed -n` |
| H-N9.11 P3 C | Conjetura de diseño, sin ancla que la sostenga | Pregunta abierta | §11 (d), recontada: 11 ejemplos A CONSTRUIR, 9 si se fusiona | No cambia §5 |

## 3. Comprobación del documento

- **Autocontenido, no delta:** los temas nuevos siguen la forma de la ficha (qué es, anclas, qué no es) y están en la tabla de preguntas, en §5 o §8 y en §9. El único texto que remite a la aplicación es §12.
- **Sin agregados:** cada cambio sale de un hallazgo. MapLibre, la librería de KMZ y las llamadas de interop quedan SIN VERIFICAR: no se abrió su documentación.
- **Cierre:** §11 «Preguntas abiertas» y §12 «Control de cambios» (1.0 de la comisión, 1.1 de esta aplicación) agregados al índice. La última línea es `Sigue: integración (WF3) · presidencia` (`tail -n 1`).

Sigue: integración (WF3) · presidencia
