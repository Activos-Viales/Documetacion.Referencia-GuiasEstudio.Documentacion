| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación |
| Fecha | 2026-12-08 |
| Pieza | G3 · `Trazado.md` 1.0 → 1.1 |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.3 |

**Resultado.** Se aceptan 11 de 11 hallazgos, y uno (H10) en parte. No se rediseñó nada.

**Largo.** `Trazado.md` queda en 33.117 caracteres (`wc -m`), por encima del tope de 30.000 de la carta §3.1; la 1.0 tenía 29.621. Para compensar, se comprimió lo agregado y algunas partes de la 1.0 sin perder contenido: el boceto, el índice sin enlaces y §9.1. Lo que sobra son los cambios de H1 a H11. Lo decide la presidencia.

| H | Verificación | Decisión | Cambio en `Trazado.md` |
| --- | --- | --- | --- |
| H1 P1 | Cierto. T-N7.6.5 es «el Encuentro 3» (`ART:L1012`), y los Encuentros los enseña T-N7.7.2 (`ART:L1015`). Las dos unidades piden sólo U-N7.5 (`ART:L986-L987`) | Aceptado: primera vía | U-N7.7 pasa a ser el capítulo 6, antes de U-N7.6 (§2, §3, RL-4 en §1). El capítulo 0 define «período» y «Encuentro»; la objeción de V-NOV ya no remite a T-N7.7.2 (§0). Se corrige la frase de §2 |
| H2 P2 | Cierto. U-N7.4 pide el «orden de terminado» (`ART:L984`); en RL-4, U-N7.4 va en T3 y U-N5.6 en T4 (`ART:L451-L452`) | Aceptado | Prerrequisito de U-N7.4: T-N5.6.3 en RL-1 y, en RL-4, una línea con remisión hacia adelante (§1). El capítulo 0 da el terminado. Se corrige §2 |
| H3 P2 | Cierto. A la lámina le faltaban el capítulo 8, T-N7.4.3, T-N7.6.1 y T-N7.7.3, y la fila «Probar» de `PLAN` §3.5 | Aceptado, dentro del tope de 20 elementos | 15 pasos. El 13 es «Casos y plan de pruebas»; «Cerrar», en la pastilla del Incremento; la porción vertical, en la del 7; la Planning, a trazos en el 11; dependencias y riesgos, en el riel. Para no pasar de 20 elementos, el refinamiento y el «Bueno» van en sus pastillas, y el «Malo», al capítulo 0 |
| H4 P2 | Cierto. N7 §3.2 tiene «Sprint → Período» (`N7:L141`); LC-00 B1–B8 tiene otras pastillas y termina en B8 [E1: lectura del `.def.json`] | Aceptado | La fuente es la cadena de N7. Se agrega el paso 9, «Período (Sprint)», y se usa un solo término, «período (Sprint)». §9.4.6 lista las diferencias paso por paso |
| H5 P2 | Cierto. U-N1.4, U-N1.5, U-N4.2 y U-N5.6 piden N7 (`ART:L633`, `L634`, `L843`, `L912`). Las historias del caso son dato (`ART:L420`) | Aceptado | La regla de §8.1: EJ-N7.7 copia las historias del marco, y ya no se adelanta nada a la guía 1. §8.6 dice quién pide N7 sin esperarla, y §8.7 que N9 va antes |
| H6 P3 | Cierto. `ART:L365`, `L449-L450` y `PLAN` §6.3 («N9, antes de la 3») | Aceptado | U-N6.1, U-N9.1 y U-N9.2 entran en la ficha y en `prerequisites`, marcadas «pendiente de §9.4.4» |
| H7 P3 | Cierto. Había términos en inglés y jerga sin glosa en el índice | Aceptado | Las glosas van en la línea de qué responde cada capítulo, porque los títulos de `ART` no cambian. 8.4 pasa a «Ver fallar la prueba antes de aceptarla, y cerrar con el terminado» |
| H8 P3 | Cierto. Los campos de los capítulos 4, 5 y 8 se presentaban en U-N7.3 | Aceptado | Se agrega la columna «Se presenta en». En U-N7.3 van sólo sus campos; el resto lleva «se completa en el capítulo n» |
| H9 P3 | Cierto. El capítulo 8 tiene 2.000 caracteres por sección, y `PLAN` §5.5 pide `src/` y `tests/` | Aceptado | Los dos quedan rotulados «criterio de este trazado», con `ART:L1399` («entran como archivos de la solución»). Van a `PL` en §10, y el piloto los mide (§9.5) |
| H10 P3 | El rango es cierto: `ART:L1415` da `L220-L283`, y la idea rotula `L285` en adelante como «ilustrativo». La ruta no: `SGD` = `LD/Guides/Metodologia-Agiles/Scrum-Guide/` (`ART:L63`), así que es la misma ruta escrita con otra sigla | Aceptado; la ruta, sólo por forma | EJ-N7.5 queda en `L220-L283`, y `L285-L305` va aparte como ILUSTRATIVO (§9.4.8, cruce). EJ-N7.11 se escribe con `SGD/`. También se corrige la fuente de U-N7.3 |
| H11 P3 | Medido [E1: `curl -w '%{http_code}'`, 2026-12-08 19:25]. Los repos del Plan y de su `.Documentacion`, y el de `IDEA`, dan 404 sin sesión; el control, `RG/`, da 200. La API anónima dio 403 por límite de consultas | Aceptado | §9.2 deja condicionales los textos que copian el Plan (Encuentros, seis puntos, `PC:L100-L152`, `PA:L279-L282`), y si no se cita, se reemplazan por datos del marco, ILUSTRATIVO. §9.1: la idea se cita por su texto |

**Control.**
- `comm` entre `ART` y la 1.1, sobre los ids de N7: no falta ninguno, y sólo sobran los cinco EJ que `ART` abrevia, igual que en la 1.0.
- La última línea sigue siendo la que fija la carta §3.1.
- La 1.0 está en el scratchpad de la sesión, fuera del repo.
