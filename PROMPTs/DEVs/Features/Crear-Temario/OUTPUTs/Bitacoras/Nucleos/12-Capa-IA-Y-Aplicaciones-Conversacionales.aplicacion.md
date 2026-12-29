| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador N12 (carta `EXP/evidencia/028`) |
| Corrige | — |
| Secciones leídas | carta 028 entera; carta 026 §1–§3 y N12 de §4; folio 011 §3–§5; N12 entero; su refutación entera; N11 L51–L87, L150, L184–L186, L204, L257–L286; `ART` §0 y §4.2; `AIL` L17–L19, L101, L1510–L1541, L2447–L2452, L4480–L4488 y Anexo F (L4747–L4795); `CDF` L2568–L2581; `AIX/Directory.Packages.props` L55–L59; README de `AIX/08` a `11`; `DEV:L196`, L201, L202, L224, L274, L648 |

# Aplicación de la refutación de N12

## 1. Tabla de hallazgos

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N12.1 · P1 · dos dueños de agencia y de cinco ejemplos | N11:L150 (P3) y L186 (U-N11.2) leídas; N11:L265-L269 asigna `AILX/08`, `11`, `12`, `14` y `13` a EJ-N11.3 a 7; N11:L61-L63 da a N11 herramienta, agente y orquestación. README de `AIX/09`: aprobación sin agente (§9.4–§9.5, OA-S2). Sostiene | Aplicar. Un solo dueño para 08 y 11: N11, que ya los asigna; la aprobación de N12 queda con EJ-N12.9, EJ-N12.18 y EJ-N12.22 | §1.2: fila de dueño reescrita y remisión a N11; U-N12.5: objetivo, prerrequisitos (U-N11.1, U-N11.2) y una línea «De N11»; T-N12.5.1 y T-N12.5.4 retirados; ejemplos; §5: 08, 11 a 14 «lectura, dueño N11 (EJ-N11.x)», 09 a T-N12.5.2 y 5.3, 10 a U-N12.5; U-N12.4 ya no lista EJ-N12.8; K-N12.3 remite a U-N11.2; §3, pregunta 6 sin «escalón» | `grep -c 'T-N12.5.1\|T-N12.5.4'` → 1 (la nota de retiro) |
| H-N12.2 · P1 · OpenTelemetry sin versión | `AIX/Directory.Packages.props:L55` → `OpenTelemetry` 1.20.1; `AIL:L4779` → 1.20.1, GA, 2026-10-27; `curl …/opentelemetry/index.json` → última estable 1.21.0. T-N12.4.3 no nombra paquetes de almacén vectorial. Sostiene | Aplicar; la parte del almacén vectorial no corresponde | §4.0: fila `OpenTelemetry` 1.20.1 / 1.21.0; §10: «siete paquetes» | fila presente en §4.0 |
| H-N12.3 · P2 · versión sin decidir | N12 K-N12.4 y §4.0 con dos columnas; folio 011 L48 (Q10) y L68 (restricción 9) leídos. Sostiene. Es decisión técnica, no de quien pidió | Aplicar: versión fija = columna Casa, la que compila los ejemplos citados (2026-10-27); nuget.org = señal de obsolescencia; el salto lo decide la mesa de escritura de capa de IA (`DEV:L274`) tras volver a correr los ejemplos | §4.0: viñeta «Versión de la guía 6»; K-N12.4: resolución | K-N12.4 remite a §4.0 |
| H-N12.4 · P2 · términos sin glosa | `grep -n 'k de M'` → L219 sin glosa; «oro» en L59, L214, L221; «prefijo estable» en L185; «RAG» en el mermaid y en L190 antes de T-N12.4.3. Sostiene | Aplicar | §1.2: «conjunto de oro» definido (`AIL:L2449`); U-N12.4: «prefijo estable» definido (`AIL:L1519`); T-N12.4.1 y mermaid de §3: RAG glosado; T-N12.6.1: «salió bien 27 de 30 veces»; §2: marcas (2), (4), (7) y (8) | `grep 'k de M'` → con glosa |
| H-N12.5 · P2 · «prueba de sitio real» con datos reales | `CDF` L2578: «corrida en el entorno que va a usar la gente (datos reales, volúmenes reales…)»; folio 011 L67, restricción 8. Sostiene | Aplicar | T-N12.6.3: se enseña sin ejecutarla, con datos inventados, ILUSTRATIVO | texto presente en T-N12.6.3 |
| H-N12.6 · P2 · grafo incompleto | U-N12.2 pide U-N7.3; metodología de U-N12.6 usa U-N5.6 y U-N8.4; `ART` §4.2 parte N6 en N6a y N6b; Compose es U-N6.5 (`ART:L740`), en N6b. Sostiene | Aplicar | §6: `N1 & N3 & N4 & N5 & N7 & N11 --> N12` y `N6b & N8 -.-> N12` | flecha N7 presente |
| H-N12.7 · P2 · falta el estándar OWASP | `AIL:L101` (OA-S1, «riesgos OWASP»); `AIL:L4483-L4485` (REF-160 a 162). Páginas abiertas el 2026-12-08: https://genai.owasp.org/llm-top-10/ (lista LLM01 a LLM10:2025), …/llm01-prompt-injection/ y …/llm062025-excessive-agency/, HTTP 200 con esos títulos. Sostiene | Aplicar | U-N12.7: objetivo con «riesgos OWASP» y OA-S1; T-N12.7.1: OWASP Top 10 LLM 2025, LLM01 y LLM06, URL y fecha; §10: fila de la fuente | `grep OWASP` → U-N12.7, T-N12.7.1, §10 |
| H-N12.8 · P3 · anclas corridas | `sed -n 18p AIL` → `sdk_validado`; `grep -n 1f02f40 14_Asistente.md` → L5; `grep -i` en los índices del Plan → 6 líneas, todas con `ia-db` (0 sin `ia-db`); `FPT` → 0. Sostiene | Aplicar | §4.0: `AIL:L18`; §0: «L5»; §1.1: «seis coincidencias, todas del nombre de la carpeta `ia-db`» | `grep 'AIL:L19'` → 0 |
| H-N12.9 · P3 · propuesta 6 adaptada | `DEV:L196` (LangChain, Agents SDK y SK); `DEV:L202` («no son de .NET»). Sostiene | Aplicar | §9, fila 6: «Adaptada», con motivo y ancla; recuento: seis adoptadas, cinco adaptadas | recuento coincide con la tabla |
| H-N12.10 · P3 · sigla `LAB/` | `ART:L51`: `LAB/` = laboratorio de `ARQ`. N12 L37-L38 usa `LAB/` del workspace. Sostiene | Aplicar | §0: excepción declarada para `LE14`, `LE15` y `LE@` | línea presente en §0 |
| H-N12.11 · P3 · orden de las preguntas | §3: preguntas 1 a 3 → U-N12.1, U-N12.2, U-N12.1; U-N12.2 pide U-N12.1. Sostiene | Aplicar las dos direcciones | §3: preguntas 2 y 3 intercambiadas; una línea declara que el mapa es de decisión y la cadena, de lectura | orden 1, 1, 2, 3, 4… |

**Resultado:** 11 aplicados, 0 en parte, 0 rechazados.

## 2. Cierre del documento

- §12 «Control de cambios»: 1.0, la comisión; 1.1, esta aplicación, con los once hallazgos.
- Última línea: `Sigue: integración de la versión 2.0 (WF4b) · presidencia`.
- Tamaño: 37.998 caracteres (`wc -m`), dentro del rango de 24.000 a 38.000 de la carta 026. Para entrar en ese rango se compactó la redacción de los propios cambios.

## 3. Notas para la integración

- Ninguna pregunta abierta: no hubo hallazgos de clase C ni decisiones reservadas a quien pidió.
- H-N12.1 queda del lado de N12. N11 ya asigna los cinco ejemplos y no hay que cambiarlo. Lo que tiene que hacer la integración: que `ART` copie la remisión y no los temas retirados.

Sigue: integración de la versión 2.0 (WF4b) · presidencia
