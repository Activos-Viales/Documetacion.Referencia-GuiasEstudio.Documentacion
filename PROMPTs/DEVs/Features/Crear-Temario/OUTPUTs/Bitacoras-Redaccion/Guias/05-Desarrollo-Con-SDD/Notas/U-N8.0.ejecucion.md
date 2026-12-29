Método: ejecutor del capítulo (carta 019 §2.2; despacho 1153)
Fecha-hora: 2026-12-09T15:45-03:00
Quién: ejecutor de U-N8.0, fase 1153

# U-N8.0 · ejecución

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N8.18 · AC | Construido: `RG/02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md` (14.344 car.) | `Mapa-De-La-Estructura-SDD.SALIDA.md` al lado (modelo: EJ-N1.18): 38 de 38 citas, rutas y órdenes encontradas en SK `v1.4.9`, BM `v7.2.1` y la página de Kiro; prueba aislada con dos mutaciones: las dos fallan | Sin turno: sólo `git` y `curl` en el host, sin contenedor (carta 019 §8) |
| EJ-N8.5 · AC, citado | **No está** a las 15:39 (`Ejemplos/05-SDD/` vacía): lo hace el tramo 1 de la cadena. T-N8.0.5 no se cierra hasta su `SALIDA.md` | — | — |

**Qué trae el mapa** (resume y remite a U-N8.0): las dos tablas de `RN8` §1 con fuentes de primera mano; la tabla del ciclo en un nivel (paso, comando, pregunta, lo que deja, persona, agente, tema), con persona y agente copiados de la LG-05E 1.3; «ubicarse», con I3-F1 (`agentic-sdlc.md:284`) y la tabla «lo que hay / lo que falta / paso»; el ejercicio de evaluación (cinco artefactos de E1, con pista por pregunta y respuestas en §7); los ejemplos de la cadena y la orden de instalación de `TR5` §6.

**Decisiones técnicas (se avisan):**
- La tabla del ciclo lleva las columnas persona y agente: así EJ-N8.18 puede cubrir T-N8.0.4 (`TR5` §9.3, cruce 9). Es una propuesta: lo decide la cohesión; si no la toma, se quitan dos columnas.
- Las tablas de `RN8` §1 se reescribieron contra la fuente, no contra `SKI`: **Kiro** queda sin «la persona revisa cada fase» (no está en el texto de la página leído hoy; búsqueda de `review` y `approve`: 0). «Spec Kit no elige el modelo» no entra: es una ausencia sin búsqueda propia.
- R-F03 (la medición autopublicada) no entra en el mapa: es de T-N8.0.3.
- Los pasos van como 0 a 9 con nota «la lámina los numera SK-0 a SK-9»; los nombres en inglés con su glosa (`TR5` §9.4).
- Kiro: la fecha «Page updated: November 15, 2026» sale de la copia leída hoy a las 11:50; el HTML que baja `curl` no la trae a la vista (se arma con JS). La frase citada sí está en línea (2 apariciones).

**Para la escritura de U-N8.0:** el mapa enlaza por id de tema, sin anclas (etapa 6). Si el capítulo cambia una pregunta identificadora, cambia también §3 o §4 del mapa.

**Al terminar:** no levanté contenedores ni volúmenes. `docker ps --filter name=guias-` muestra `guias-1154-ej20b` (otra fase, de las 15:33): no es mío y no lo toqué. Sin repo de trabajo propio; el guion y su corrida quedan en el scratchpad (`ej-n8-18/`).
