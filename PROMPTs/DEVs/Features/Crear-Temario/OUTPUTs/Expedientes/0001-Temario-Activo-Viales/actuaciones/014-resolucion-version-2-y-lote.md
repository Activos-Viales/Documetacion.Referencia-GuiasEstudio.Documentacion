| Fila | Valor |
| --- | --- |
| Tipo | resolucion |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Resolución — versión 2.0: consistencia, jurado, deuda de la presidencia y lote para quien pidió

## Índice

1. [Corrida e informes incorporados por cita](#1-corrida-e-informes-incorporados-por-cita)
2. [Lo que aplica la presidencia](#2-lo-que-aplica-la-presidencia)
3. [Dictamen Q1–Q10](#3-dictamen-q1q10)
4. [Deuda y su destino](#4-deuda-y-su-destino)
5. [Lote para quien pidió](#5-lote-para-quien-pidió)
6. [Medición y estado del expediente](#6-medición-y-estado-del-expediente)

## 1. Corrida e informes incorporados por cita

La corrida fue el workflow `wf_3ca3f1da-9de`, de la fase 1106, el 2026-12-08 de 02:25 a 02:45. Corrieron 3 agentes Opus de esfuerzo alto, en serie y sin errores, con las cartas 037 a 039. Las tres llevaron la aclaración del folio 013 §4 y la visibilidad medida en el folio 013 §5.

| Rol | Informe, en `OUTPUTs/Bitacoras/Integracion-2/` | Caracteres | Resultado |
| --- | --- | --- | --- |
| Revisor de consistencia (037) | `Consistencia.md` | 11.927 | 14 hallazgos: 4 P1, 6 P2 y 4 P3. La mayoría en el Plan, que había quedado atrás de la aplicación final de `ART`. Las cifras de la estimación coinciden |
| Aplicador de consistencia (038) | `Aplicacion-Consistencia.md` | 5.236 | 11 aplicados y 3 en parte, ninguno rechazado, en los tres documentos |
| Jurado (039) | `Veredicto-v2.md` | 8.976 | **APROBADO CON DEUDA**, con la condición E-1 a cargo de la presidencia |

## 2. Lo que aplica la presidencia

Lo aplicó a las 02:44 con el texto que propone el jurado. Las copias previas están en `scratchpad/ART-2.0-pre-resolucion.md` y `scratchpad/PLAN-pre-resolucion.md`; el `diff` da 16 y 7 líneas.

| Id | Dónde | Qué |
| --- | --- | --- |
| E-1 (condición) | `ART` §3.1, «Versiones» | Las herramientas que N1 a N9 nombran sin número (QGIS, NetTopologySuite, Npgsql, Docker Engine y Compose, GitHub Actions y Scalar) van con «versión: SIN VERIFICAR», y las fija la etapa 0 con la regla. Así se cumple la restricción 9 |
| E-2 | `ART` §4.3.1 y la fila de U-N5.8; el Plan §4.3 | Inversión de dependencias en la guía 2: U-N5.6 toma las historias como dato y remite a U-N7.3. U-N5.8 se parte: la CI en la guía 2 y la spec en la parte 2 de la guía 5 |
| E-3 | `ART` §7, la fila IC | U-N11.1 a U-N11.3 (guía 4) antes de U-N8.0 a U-N8.4 |
| D-Q8 | El Plan, «La ruta» (§4.4) | `DEV:L86` pasa a decir «[MC] adoptada por ENM-C, C-7» |
| Estado | La cabecera, §9 y §12 de `ART` | «APROBADO CON DEUDA… Para la revisión de quien pidió»; el dictamen 2.0 en §9; la resolución en la fila 2.0 |

**Comprobación:** 12 cercos de código, ningún encabezado duplicado y ninguna marca de trabajo («EN REVISIÓN», «A votar», `INSERTAR` y «[CUENTA 2.0]»), con `grep`.

| Documento | Caracteres al cierre |
| --- | --- |
| `ART` | 235.758 |
| El Plan | 46.510 |
| El prompt | 18.186 |

## 3. Dictamen Q1–Q10

Son los votos del jurado (`Veredicto-v2.md` §1). El jurado indica que Q1 y Q6 pasan a RESPONDIDA con E-2 y E-3 aplicadas (§4).

| Q | Voto |
| --- | --- |
| Q1 | RESPONDIDA, con E-2 |
| Q2 | PARCIAL: D2, 60 temas sin «qué no es» |
| Q3 | RESPONDIDA |
| Q4 | RESPONDIDA |
| Q5 | PARCIAL: D3, 25 de 243 temas sin pregunta propia |
| Q6 | RESPONDIDA, con E-3 |
| Q7 | RESPONDIDA |
| Q8 | RESPONDIDA |
| Q9 | RESPONDIDA |
| Q10 | RESPONDIDA |

Las dos PARCIAL lo son porque falta escribir material, y eso es de la construcción (etapa 2, compuerta G1). No hay contenido decidido sin ancla.

## 4. Deuda y su destino

| Deuda | Destino |
| --- | --- |
| D2 y D3 | La construcción, etapa 2, G1 |
| 80 ejemplos A CONSTRUIR | La construcción, etapas 2 a 4, G2 |
| D8 (el terminado de I1 y la diferencia «sin pantalla» de I2) | El coordinador (V-COO), etapa 4 |
| PP-1 a PP-4 | El piloto, etapa 1 |
| Las versiones SIN VERIFICAR (N1 a N9; Agent OS, Agent Skills y la fecha de BMAD) | La etapa 0 |
| Los documentos de detalle 01 a 10, desactualizados en las secciones que dice `ART` §5 | La construcción, que los usa como insumo con esa advertencia |

## 5. Lote para quien pidió

Va en la nota `OUTPUTs/Nota-Para-El-PO-2026-12-08.md`, sin vencimiento (folio 010), con su recomendación. Son las preguntas de `ART` §10 y del Plan §9:
- el OK por etapas (9.1);
- cómo se lanza el prompt (9.2);
- el «Agents SDK» (9.3, PN-1);
- público o privado (9.4). Los dos repos son públicos, y nada de esta mesa está versionado;
- las seis decisiones avisadas (9.5, con P-ENM-A.2);
- L-3 y L-4 (9.6);
- enlace o copia en `B-Tradicional/` (9.7, PA-1);
- los Knowledge de capa de IA en borrador (9.8, PN-2);
- «mapa-medio.png» (PN-3);
- Semantic Kernel frente a MAF (PN-4).

Se le pasan a Mi-Claudia, un renglón por requerimiento.

**Lo técnico que decide la presidencia,** que no se le pregunta (P-ENM-A.3 y P-ENM-A.4): rige la regla de versiones de §3.1, y las horas de T3 se vuelven a medir en el piloto. P-ENM-A.1 es conjetura y va al piloto.

## 6. Medición y estado del expediente

| Fase | Agentes | Hilo | Total | Estimado |
| --- | --- | --- | --- | --- |
| 1104 | 792,8 | 109,5 | 902,3 | 900 (1,00×) |
| 1105 | 464,8 | 57,4 | 522,2 | 535 (0,98×) |
| 1106 | 133,2 | se completa al cierre, con la nota y los asientos | — | 270 |

**El expediente queda abierto,** a la espera de la revisión de quien pidió. Si da el OK, la construcción abre su propio expediente (ENM-C, C-6; el Plan §6), y este se cierra con la cuenta de folios. Si ajusta, los ajustes van a una ronda de este expediente.

Sigue: revisión de quien pidió, el mar 2026-12-08 a la mañana · quien pidió · Despachos abiertos: ninguno · Insumos: `ART` 2.0, el Plan, el prompt y la nota · Escaladas abiertas: el lote de §5, a quien pidió, sin vencimiento
