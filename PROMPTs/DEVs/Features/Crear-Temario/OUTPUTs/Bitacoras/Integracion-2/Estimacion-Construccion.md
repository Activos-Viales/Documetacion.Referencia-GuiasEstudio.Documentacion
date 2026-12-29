| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 (§4 bis, fase 1130) |
| Autor | presidencia de la mesa |
| Corrige | — |

# Estimación por etapa de la construcción de las guías

## Índice

1. [Para qué es y cómo se lee](#1-para-qué-es-y-cómo-se-lee)
2. [Comparables medidos](#2-comparables-medidos)
3. [Volumen que se supone](#3-volumen-que-se-supone)
4. [Estimación por etapa](#4-estimación-por-etapa)
4 bis. [Lo que suma la revisión de quien pidió](#4-bis-lo-que-suma-la-revisión-de-quien-pidió-2026-12-08-fase-1130)
5. [Cómputo](#5-cómputo)
6. [Orden y dependencias para ubicarla](#6-orden-y-dependencias-para-ubicarla)

## 1. Para qué es y cómo se lee

Es la estimación que pide la devolución para que INFRA ubique la construcción cuando quien pidió dé el OK (`DEV:L490`). Las etapas son las siete de ENM-C, C-6 (0 · trazado a 6 · cohesión final). La revisión de quien pidió suma antes la 2.1, el temario con sus ajustes (§4 bis).

Las cifras están en **ktok**, la unidad de la casa: salida deduplicada por mensaje, medida con `medir-transcripto.py`. Cada etapa lleva un valor central y un rango.

**Es provisional desde la etapa 2.** El piloto (etapa 1) mide el costo real de un capítulo, y con esa medida se recalculan las etapas 2 a 6 antes de pedir su pase (ENM-C, C-6: «La de las etapas 2 a 6 sale del costo del piloto»). Cada etapa se carga a INFRA antes de lanzarla.

## 2. Comparables medidos

Todos son de la tarea 181, en ktok de los agentes (`infra.tarea_fase`, 2026-12-08):

| Trabajo medido | Fase | ktok | Unidad que da |
| --- | --- | --- | --- |
| Mesa por núcleo: constructora, refutador y aplicador, Opus | 1028 y 1030 | 718,0 + 727,2 por 10 núcleos | ~145 por documento de ~46.000 caracteres (~48 por agente) |
| Integración del artefacto, 7 agentes Opus | 1029 | 534,1 | ~535 por un artefacto de ~127.000 caracteres |
| Documentos de traslado: redactor Sonnet y revisor Opus | 1034 | 1.976,9 por 10 documentos (~401.000 caracteres) | ~200 por documento de 40.000 caracteres. Inflado por reescrituras (folio 009 §4.1) |
| Núcleos nuevos y enmiendas, 15 agentes Opus, 3 con web | 1104 | 792,8 | ~159 por ítem |

Fuera de la tarea 181, el indexado de la casa da ~38 por escritor y ~27,5 por verificador de un índice (fase 507). **No hay comparable medido de un ejemplo de código construido, compilado y con su salida capturada:** esa cifra es SIN MEDIR y la fija el piloto.

## 3. Volumen que se supone

| Concepto | Valor | De dónde sale |
| --- | --- | --- |
| Unidades, que serán capítulos | ~77 | 60 de la 1.5, más 6 de N11, 8 de N12, 1 de ENM-A y 2 de ENM-B (informes de la WF4a). La cuenta exacta la da la 2.0 |
| Temas, que serán secciones | ~245 | 191 de la 1.5, más los de N11, N12, ENM-A y ENM-B |
| Largo de un tema escrito con las siete partes | ~6.000 caracteres, con un rango de 4.000 a 8.000 | SIN MEDIR: lo mide el piloto. Los documentos de detalle actuales promedian ~2.100 por tema y son resúmenes |
| Ejemplos A CONSTRUIR | ~84 | 62 de la 1.5, más los de N11, N12, ENM-A y ENM-B |
| Ejemplos existentes sin salida registrada (E\*), que hay que correr y capturar | 19 o más | `ART` §6 |
| Integraciones | ID-1 (I0 a I5), ID-2C (la línea C completa), ID-3 y las PdC | ENM-C, C-9 y C-6, etapa 4 |

## 4. Estimación por etapa

| Etapa (ENM-C, C-6) | Qué cuesta | Central | Rango |
| --- | --- | --- | --- |
| 0 · Trazado y borrador de láminas | 8 trazados (6 guías y 2 complementos), cada uno con trazador, refutador y aplicador (~110); el marco y la plantilla (~150); 9 láminas en borrador con su fuente editable (~45 cada una, SIN MEDIR); la base técnica del repo: `global.json`, `Directory.Packages.props`, `Ejemplos.sln` y `.gitattributes` (~120) | 1.550 | 1.200 – 1.950 |
| 1 · Piloto | T-N1.1.2 por todas las mesas, con EJ-N1.1 corrido y su salida capturada | 320 | 250 – 400 |
| 2 · Escritura, con sus puntuales | ~77 capítulos, con su escritor y V-NOV (~43 cada uno), más ~84 ejemplos A CONSTRUIR (~37 cada uno: código, pruebas, compilación y `SALIDA.md`) y los E\* capturados (~15 cada uno) | 6.700 | 4.600 – 9.000 |
| 3 · Revisión por capítulo | ~77 capítulos con revisor y aplicador (~42 cada uno), más la revisión del código de los ~84 ejemplos (~18 cada uno) | 4.700 | 3.200 – 6.300 |
| 4 · Integración del caso | ID-1 por incrementos (~1.100); ID-2C, la línea C completa con SDD y agentes (~1.300); `Comparacion.md` (~100); ID-3 (~250); las PdC (~480) | 3.230 | 2.200 – 4.500 |
| 5 · Piezas transversales | `02-…`, `03-…` y `Anexos/`: unas 9 piezas, cada una con su revisión | 700 | 500 – 1.000 |
| 6 · Cohesión final | 8 lectores (~70 cada uno), crítico, aplicador, README, CHANGELOG y la verificación global | 860 | 700 – 1.200 |
| Versión preliminar para los pasantes (`DEV:L451`) | Un recorte de las guías 1 a 3 revisadas | 100 | 80 – 150 |
| Hilo de la presidencia | ~8 % de lo anterior: cartas, folios, verificación y medición | 1.450 | 1.000 – 2.100 |
| **Total** | | **≈ 19.600** | **≈ 13.700 – 26.600** |

Para dimensionar: la primera instancia (el temario hasta la 1.5) más esta noche suman ~6.500. La construcción cuesta unas tres veces eso.

## 4 bis. Lo que suma la revisión de quien pidió (2026-12-08, fase 1130)

Quien pidió sumó diez ajustes, AJ-1 a AJ-10 (`CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`). Cuestan tres cosas más. Lo estimado en §4 no cambia.

| Qué | Qué cuesta | Central | Rango |
| --- | --- | --- | --- |
| 2.1 · El temario con la revisión | Cuatro ítems (ENM-D, ENM-E, ENM-F y N13), cada uno con constructora, refutador y aplicador (~160, con la medida de la 1104: 159 por ítem); integración a `ART` 2.1 (~350, con la 1105); consistencia y jurado (~150, con la 1106); y su hilo (~80) | 1.220 | 1.000 – 1.600 |
| Lo que suman AJ-1, AJ-3, AJ-6, AJ-7, AJ-8 y AJ-9 en las etapas 0 a 3 | ~7 capítulos nuevos (~85 cada uno, escritura y revisión, como en §4) y ~12 ejemplos A CONSTRUIR (~55 cada uno) | 1.260 | 900 – 1.700 |
| La guía 7 en las etapas 0 a 3 (SIN MEDIR) | Trazado y lámina (~155), ~7 capítulos (~85 cada uno) y ~6 ejemplos de práctica con la plantilla de UICascaron (~55 cada uno), con su hilo | 1.200 | 800 – 1.700 |
| **Total con la revisión** | §4 más estas tres filas | **≈ 23.300** | **≈ 16.400 – 31.600** |

La guía 7 depende de la fase 537 de UICascaron y del cierre de RelevamientoVial: su estimación se rehace cuando exista su fase de escritura.

## 5. Cómputo

Los ejemplos y las integraciones se compilan y se corren: es cómputo, con turno de INFRA y en contenedor (`dotnet` con el SDK de `global.json`, PostgreSQL con PostGIS para la integración, Python para dos ejemplos de la guía 4 y, quizás, un modelo local).
- **Estimación SIN MEDIR:** ~0,15 CPU-h por ejemplo y ~0,5 CPU-h por incremento de integración, unas 25 a 35 CPU-h en total.
- **El modelo local** de los ejemplos de agentes (N11) es SIN VERIFICAR en cuanto a recursos.
- El piloto mide la primera cifra real.

## 6. Orden y dependencias para ubicarla

- **La etapa 0** puede correr con sus trazados en paralelo: 8 (6 guías y 2 complementos), y 9 con la guía 7. **Termina en una compuerta de quien pidió:** aprobar el trazado y las láminas.
- **La etapa 1 va sola,** y su medida recalcula las etapas 2 a 6.
- **Las etapas 2 y 3 van por guía,** en el orden 1 → 2 → 3 → 4 → 5 → 6 → 7; la 7 va última, porque espera la fase 537 de UICascaron (§4 bis). Cada complemento va antes de la primera guía que lo usa. Dentro de una guía, los capítulos y sus ejemplos pueden ir en paralelo, y la revisión de un capítulo sigue a su escritura sin esperar a los demás.
- **La etapa 4:**
  - ID-1 empieza cuando están revisadas las guías 1 a 3;
  - ID-2C, cuando están revisadas las guías 4 y 5;
  - D8 se resuelve antes de integrar I1 e I2.
- **La etapa 5** empieza cuando está revisada la guía 3.
- **La etapa 6** va al final.

Sigue: Plan de Desarrollo §7 · redactor del Plan
