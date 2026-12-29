| Fila | Valor |
| --- | --- |
| Tipo | resolucion |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Resolución — deuda D1, D6 y D8, vigencia del Plan, dictamen Q1–Q7 y lote para quien pidió

## Índice

1. [Corrida e informes incorporados por cita](#1-corrida-e-informes-incorporados-por-cita)
2. [Lo que se resuelve](#2-lo-que-se-resuelve)
3. [Dictamen Q1–Q7](#3-dictamen-q1q7)
4. [Deuda que sigue abierta y su destino](#4-deuda-que-sigue-abierta-y-su-destino)
5. [Lote para quien pidió](#5-lote-para-quien-pidió)
6. [Adaptaciones propias de la presidencia](#6-adaptaciones-propias-de-la-presidencia)

## 1. Corrida e informes incorporados por cita

La corrida fue el workflow `wf_d3a0787f-23d`, fase 1033 de INFRA, el 2026-12-06 de 14:57 a 15:26 (−03:00). Corrieron 4 agentes sin errores, con las cartas 021 a 024. La 023 y la 024 llevan el agregado H-PRES.1, asentado a las 15:02, antes de despachar sus agentes.

| Rol | Informe, en `OUTPUTs/Bitacoras/Integracion/` | Caracteres |
| --- | --- | --- |
| Decisor de la deuda D1 | `Resolucion-Deuda-D1.analisis.md` | 15.922 |
| Refutador | `Resolucion-Deuda-D1.refutacion.md` | 10.050 |
| Aplicador de D1, D6 y H-PRES.1 | `Resolucion-Deuda-D1-D6.aplicacion.md` | 19.532 |
| Jurado complementario | `Veredicto-Complementario.md` | 6.998 |

- El refutador abrió 36 anclas: 33 sostienen y 3 sólo en parte. Hizo 13 hallazgos: 0 P0, 1 P1, 8 P2 y 4 P3.
- El aplicador aceptó los 13 y llevó `ART` a la versión 1.2. Las 60 unidades, los 191 temas y los 126 ejemplos no cambiaron.
- El jurado votó **APROBADO CON DEUDA** sobre la 1.2. Q6 y Q7 quedaron RESPONDIDAS y no hubo P0 ni P1 nuevos.

## 2. Lo que se resuelve

| Asunto | Resolución | Dónde rige |
| --- | --- | --- |
| D1-a · Lugar de U-N3.3 | Va en I1 y U-N3.1 se suma antes, sobre la entidad de ejemplo; el 403 se completa en I4. Las anclas son `PC:L277` (el esqueleto lleva el «ingreso») y `NI` §4.2, I1 (el panel consume la API). U-N1.0, U-N1.7, U-N5.3, U-N6.4 y U-N6.5 se corrigieron con el mismo criterio. Ninguna unidad de §7 queda con un prerrequisito hacia adelante | `ART` §4.3 y §7 |
| D1-b · Tema piloto | **T-N1.1.2** (Solución, proyecto, referencia), con EJ-N1.1, que tiene salida registrada. Si no hay cómputo para repetir esa salida con el SDK fijado, el piloto pasa a **T-N7.3.3** (Historia de usuario). Lo conduce el coordinador (V-COO). El mandato es de `N10` §8.2, «Lo elige la integración», y la presidencia lo adopta | `ART` §8, paso 2; §9, Q7 |
| D6 · P-6 | No usar `ESQ` como realización **no pide ficha de excepción**. `MSV` y `ESQ` no cumplen su condición de carga, porque son para SQL Server (`MSV:L7`) y el Plan fija PostgreSQL (`PC:L233`). Un documento que no rige no se exceptúa (`EXC:L92-L93`). Que los ejemplos tomen `EFL` aplica la regla del padre (`MSV:L31-L35`). El ADR de persistencia sigue siendo del proyecto | `ART` §4.6, §5.1.2 y §9 |
| H-PRES.1 · Vigencia del Plan | Lo que el índice del Plan dice que no es el último estado ya no se presenta como vigente: hubo un plan T-24 y la nota *ad honorem* (`P-README:L42-L44`; `PV-04:L134-L139`). El temario toma el corte T-22 como **referencia de orden y de nivel** (las horas valen sólo en ese corte, con su marca). Qué plan rige lo decide quien pidió (L-5) | `ART` §1.1, §1.2 y §10 |
| D8 · Dos puntos abiertos de §7 | **Dueño: el coordinador (V-COO), en el paso 5 de §8.** El terminado de I1 pide los puntos 4 y 5 de `PA:L239` y no hay unidad que los cubra en I1. I2 lleva pantalla aunque el hito de 39 h dice «sin pantalla» (`PC:L386`). Los resuelve antes de integrar I1 e I2. Las precisiones de forma del veredicto complementario (§2) van a la compuerta G1, en el paso 1 de §8. H-VC.1 a H-VC.3 son coherentes y no se revierten | `ART` §7 (versión 1.3) |

`ART` pasa a la versión 1.3 sólo para asentar el estado y el dueño de D8. El cambio está en §7 y §12: `diff` contra la copia de la 1.2 del scratchpad da 11 líneas.

## 3. Dictamen Q1–Q7

El dictamen es `ART` §9 en la versión 1.3. Los votos son los del jurado: Q1 a Q5 en `Veredicto-Del-Jurado.md` §2, y Q6 y Q7 en `Veredicto-Complementario.md` §2.

| Q | Voto | Lo que falta, y quién lo hace |
| --- | --- | --- |
| Q1 · Unidades, orden y dependencias | RESPONDIDA | — |
| Q2 · Contenidos al nivel novel | PARCIAL | D2 y D4, en la segunda instancia, con la compuerta G1 |
| Q3 · Metodologías | RESPONDIDA | — |
| Q4 · Ejemplos | RESPONDIDA | Los 62 A CONSTRUIR y los 19 sin salida registrada se hacen en la segunda instancia, con la compuerta G2 |
| Q5 · Preguntas | PARCIAL | D3, en la segunda instancia |
| Q6 · Caso | RESPONDIDA | D8, que tiene dueño |
| Q7 · Segunda instancia | RESPONDIDA | — |

Las PARCIAL quedan así porque falta producir material, y la restricción dura 4 del folio 002 excluye producirlo en esta corrida. No hay contenido decidido sin ancla.

## 4. Deuda que sigue abierta y su destino

| Deuda | Destino |
| --- | --- |
| D2 · 57 temas sin «qué no es» | Segunda instancia, G1 |
| D3 · 23 preguntas propias; la pregunta y el ejemplo .NET 10 de T-N5.7.3 | Segunda instancia |
| D4 · Fichas H-1 y H-2 | Segunda instancia, I5 |
| D5 · 10 documentos por tema | WF3b-1, fase 1034, en curso: cartas 020 y 025 |
| D5 · Glosario, listas, README y mapa «estoy acá → qué aplico» | WF3b-2, fase 1035, el lunes 2026-12-07, con su pase |
| D7 · L-1 a L-5 | Quien pidió (§5) |
| D8 | Coordinador, segunda instancia, paso 5 |

## 5. Lote para quien pidió

Antes de preguntar se aplicó el control previo: si el dato ya está dado, si para qué se lo dio dice cómo usarlo, o si se puede deducir. Quedan tres preguntas. Las otras dos son decisiones técnicas que se toman y se avisan.

| Id | Clase | Qué se le pregunta o se le avisa | Recomendación | Vence | Al vencer |
| --- | --- | --- | --- | --- | --- |
| L-1 | Alcance (contenido) | Nivel del foco C: (a) núcleo mínimo esencial (spec de E1 y verificación contra la spec) y el resto opcional; (b) todo opcional; (c) todo esencial | (a) | mié 2026-12-09 12:00 | No se aplica sola: se vuelve a preguntar. N8 queda con «nivel: sin fuente» |
| L-2 | Autoridad | Si el marco del trabajo (PPS o nota *ad honorem*) permite asistentes de IA, y con qué datos | Sí, sin datos reales de SigmaVial ni del organismo | mié 2026-12-09 12:00 | No se aplica sola: se vuelve a preguntar. C usa sólo datos ILUSTRATIVOS |
| L-5 | Decisión de quien pidió (`PV-04:L156`) | Con qué plan se ordena el temario: T-22, T-24 o lo que siga a la nota | T-22 como referencia de orden y de nivel, con su marca, que es como está escrito | mié 2026-12-09 12:00 | Sigue T-22 con la marca, porque así está escrito y se reancla fácil. La pregunta se vuelve a hacer |
| L-3 | Técnica | Aviso: los ejemplos son neutrales al motor de contenedores (Compose y línea de comandos) y el organismo fija el motor. El Plan excluye Docker Desktop en el organismo (N6 §7) | La que se aplica | mar 2026-12-08 12:00 | Rige; se vuelve atrás cambiando los ejemplos de N6 |
| L-4 | Técnica (didáctica) | Aviso: la evaluación de cada unidad se ancla a la definición de terminado del Plan (`PA:L239`), el único criterio explícito; si quien evalúa usa otro, se reancla | La que se aplica | mar 2026-12-08 12:00 | Rige; se vuelve atrás reanclando la columna de evaluación de §5 |

Las tres preguntas y los dos avisos se presentan a quien pidió en la consola de esta sesión y se le pasan a su agenda (Mi-Claudia), un renglón por requerimiento.

## 6. Adaptaciones propias de la presidencia

- **Revisor-aplicador en un solo agente, para los documentos por tema** (carta 025). Esos documentos trasladan lo que ya decidieron el núcleo y `ART` y no deciden contenido. Por eso la revisión de fidelidad y su aplicación las hace un solo agente Opus, distinto del redactor Sonnet. La independencia la da que sean agentes distintos y que trabajen con modelos distintos.
- **Agregado a una carta antes de despacharla** (023 §3 bis y 024, punto 6). Queda con su hora. La alternativa era despachar al aplicador sin el hallazgo y abrir otra ronda.

Sigue: constancia de la WF3b-1 (fase 1034) y, el lunes, los anexos (fase 1035); después, el cierre con la cuenta de folios · presidencia · Despachos abiertos: WF3b-1, con las cartas 020 y 025 · Insumos: `ART` 1.3 y los diez núcleos 1.1 · Escaladas abiertas: L-1, L-2 y L-5, a quien pidió
