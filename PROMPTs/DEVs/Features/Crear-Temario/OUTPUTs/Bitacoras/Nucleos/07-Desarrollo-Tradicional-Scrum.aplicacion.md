| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N7 |
| Corrige | — |
| Secciones leídas | Carta 012; `001` entero; `002` §1–§5; folio 003; `00-Nucleos-Y-Cohesion.md` §0, §1, §2 (N7), §3 (fila N7), §4 (K8–K10), §5; N7 y su refutación, enteros; N10 §3.1–§3.2, §5.1–§5.5; R5 §1.2–§1.4, §7; R6 (búsqueda dirigida); tesela `t21` abierta |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 (fila «Quien diseña un parche no lo vota; quien lo aplica lo verifica»; «un `C` sólo funda una pregunta»), §3.3 («La unidad de aplicación es el documento»). De `Rule-Escalas-De-Juicio.md`: §3.3 (E1–E4 fundan corrección; C sólo una pregunta) |

# Aplicación de la refutación de N7

## Índice

1. [Alcance](#1-alcance)
2. [Hallazgos, verificación y decisión](#2-hallazgos-verificación-y-decisión)
3. [Resultado](#3-resultado)

## 1. Alcance

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/07-Desarrollo-Tradicional-Scrum.md` (`N7`), de la versión 1.0 a la 1.1. Prefijos `PC`, `PA`, `PG`, `TDS`, `GJ`, `EG`, `SG` como en `N7` §0 (`P:` es el `ia-db/` del Plan, R1 §0). `SG` se volvió a abrir con WebFetch el 2026-12-06. No se tocaron fuentes, fichas ni otros núcleos.

## 2. Hallazgos, verificación y decisión

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N7.1 · P1 · E2+E3 | `grep -n -i daily` en N7 1.0: 0. `PA:L279` («qué hizo, qué falta, qué necesita») y `PA:L282` («≤ 30 min cada 8 h trabajadas») coinciden. `PC:L387`, «Encuentro 3: compromiso validado». `SG`: «The Daily Scrum is a 15-minute event…» y «inspect progress toward the Sprint Goal…» (WebFetch) | Aplicar | Daily Scrum mapeado a la rutina y Review al Encuentro 3; U-N7.6 renivelada: Goal, Daily y Review esenciales; Planning, Sprint Backlog y Retrospective opcionales (E1: `grep -c retrospec` en el Plan da 0). §2 desacuerdo 1, §3.1, §3.2, U-N7.6, §7 K8 punto 4, §8 | `grep -c 'Daily Scrum'` = 19; T-N7.6.4 a T-N7.6.6 presentes |
| H-N7.2 · P1 · E4 | N10 §5.2 pide «la identificadora de cada concepto». N7 1.0: L194, L211, L229 y L246 como cita la refutación; §3.2 sin pasos del Sprint | Aplicar | Identificadora y «qué no es» por tema en las siete unidades; nota en §4; §3.2 con Sprint, Planning, Goal, Sprint Backlog, Daily y Review | 26 temas (`grep -c '^\| T-N7\.'`); «una por tema» en U-N7.1, 3, 4, 5, 6 y 7, y U-N7.2 remite a tres pasos |
| H-N7.3 · P2 · E2 | Tesela `t21` abierta: «¿Cuál es el trabajo comprometido para cumplir el Sprint Goal?». Paso 8 en R5 §1.2 sin «why» | Aplicar | Preguntas de Planning y Sprint Backlog ajustadas a `SG`; la de Planning se toma del recuadro del mapa (`t20` 787,55-144). §3.2, U-N7.6, §7 K9 | «Qué plan reúne el porqué»: 1 aparición; «pasos 8 a 10»: 0 |
| H-N7.4 · P2 · E2 | `PG:L216`: «An. B L1566 · D.2 L1785 · An. I L2347, L2363». `PA:L304`: «historias de los bloques sólo listadas [25]». R1 L158 dice «sólo» | Aplicar | Desacuerdo 1 cita las cuatro apariciones; T-N7.5.2 suma `PA:L304`. R1 no se toca y el error se declara | «sólo para la definición»: 0; `L216`: 2 |
| H-N7.5 · P2 · E2 | `GJ:L66-L68` son Epic y Story; `GJ:L70` es Task («Trabajo que no tiene valor directo para el usuario final»); `GJ:L72` es Sub-task | Aplicar | T-N7.4.2 separa la tarea de una historia (Sub-task) del trabajo técnico sin historia (Task); mermaid de §3.1 con nodo propio; guía de U-N7.3 y fila «Tarea» de §3.2 | `GJ:L66-L68`: 0; `GJ:L70`: 4 |
| H-N7.6 · P2 · E2 | N7 1.0 L117: «Una historia». `PC:L159`, `L162` y `L164` son fecha y autor, contenedores y estudio. `EG:L70`: «capacidad funcional completa» | Aplicar | Fila «Épica» de §3.2: épicas sólo 1, 3, 4 y 6, y rótulos para 2, 5 y 7; «qué no es» = historia que cabe en un período; T-N7.3.1 | «requisito transversal»: 2; «Los siete objetivos de producto»: 0 |
| H-N7.7 · P2 · E2+E4 | `TDS:L53-L56` (Visión, Product Goal, Priorización) y `TDS:L65-L68` (Hitos, Dependencias, Riesgos) coinciden | Aplicar | Nivel por disciplina en U-N7.1: Negocio, Producto y Proyectos esenciales; Software lo nivelan N1, N5 y N6; Sistemas y Procesos opcionales | Línea «Opcionales: Ingeniería de Sistemas»: 1 |
| H-N7.8 · P2 · E2 | `TDS:L146`: «Esquema conceptual: las etapas pueden solaparse…»; etapas en `TDS:L122-L144`; «dimensiones» en `TDS:L120` | Aplicar | T-N7.1.1 cita `TDS:L120`; nuevo T-N7.1.4 (seis etapas); columna «Etapa» en §3.2, declarada criterio de la aplicación; §9 | «No son etapas en cascada»: 0; `TDS:L146`: 3 |
| H-N7.9 · P2 · E2 | `SG`: «three specific accountabilities…» (WebFetch). `grep -i 'Product Owner\|Scrum Master'` en N7 1.0 y en `P:indexes/`: 0. `PA:L387`: «Tutor de la entidad con el de la facultad» | Aplicar | §1.3: Developers = practicantes; Product Owner ≈ tutores que aprueban la lista (análogo parcial); Scrum Master sin análogo | «Scrum Master»: 2 |
| H-N7.10 · P3 · E2 | `t21`: «Backlog Refinement» después de «Sprint Retrospective». `SG`: «This is an ongoing activity to add details…» | Aplicar | K9 suma el defecto y la corrección; T-N7.5.2 y su identificadora; refinamiento fuera de la cadena en §3.1 | «ongoing activity»: 2 |
| H-N7.11 · P3 · C | Es conjetura declarada | Aplicar en parte: pregunta, no corrección | §11 Preguntas abiertas, PA-N7.1, con 26 temas en vez de 21 | `PA-N7.1`: 1 |

## 3. Resultado

- Diez hallazgos aplicados y uno (C) llevado a pregunta abierta. Ninguno rechazado: toda la evidencia se sostuvo al volver a abrirla.
- `N7` queda en 1.1, autocontenido. Suma §11 «Preguntas abiertas» y §12 «Control de cambios», y su índice lista las dos.
- Criterios propios de esta aplicación, marcados en el texto: las identificadoras sin cita, la columna «Etapa», los rótulos de los objetivos 2, 5 y 7 y la equiparación de Product Owner con los tutores. Los pone a prueba el piloto de N10 §8.2 o la integración.
- Para la integración: K8 punto 4 queda reducida a Planning, Sprint Backlog y Retrospective, y R1 §7 (L158) arrastra el «sólo» de H-N7.4.

Sigue: integración (WF3) · presidencia
