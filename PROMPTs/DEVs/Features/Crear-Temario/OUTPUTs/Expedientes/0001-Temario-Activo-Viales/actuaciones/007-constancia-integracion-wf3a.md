| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — integración de la WF3a: cohesión global, caso de estudio, artefacto, crítica, refutación, aplicación y veredicto

## Índice

1. [Corrida](#1-corrida)
2. [Informes incorporados por cita](#2-informes-incorporados-por-cita)
3. [Cuenta de hallazgos de la integración](#3-cuenta-de-hallazgos-de-la-integración)
4. [Veredicto del jurado y deuda](#4-veredicto-del-jurado-y-deuda)
5. [Desvíos declarados por los agentes](#5-desvíos-declarados-por-los-agentes)

## 1. Corrida

- **Workflow:** `wf_ca376378-d57`, fase 1029 de INFRA.
- **Horario:** del 2026-12-06 13:43:43 al 14:52:29 (−03:00), según los `timestamp` de sus transcriptos.
- **Agentes:** 7 en cadena, sin errores. El orden fue cohesión → caso → redactor → crítico y refutador en paralelo → aplicador → jurado.
- **Cartas:** las evidencias 013 a 019, sin cambios.

```mermaid
flowchart LR
  C[Cohesión · 013] --> K[Caso · 014] --> R[Redactor · 015]
  R --> CC[Crítico · 016]
  R --> RF[Refutador · 017]
  CC --> A[Aplicador · 018]
  RF --> A
  A --> J[Jurado · 019]
```

## 2. Informes incorporados por cita

Los informes están en el registro del adoptante, sin editar, y este folio los cita (`Expediente` §3.3). Los caracteres son los que dio `wc -m` al cierre de la corrida.

| Rol | Informe | Caracteres |
| --- | --- | --- |
| Integrador de la cohesión | `OUTPUTs/Bitacoras/00-Cohesion-Global.md` | 31.946 |
| Diseñador del caso | `OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md` | 27.825 |
| Redactor (1.0) y aplicador (1.1) del artefacto | `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` | 89.918 en 1.0; 117.337 en 1.1 |
| Crítico de completitud | `OUTPUTs/Bitacoras/Integracion/Critica-De-Completitud.md` | 8.566 |
| Refutador final | `OUTPUTs/Bitacoras/Integracion/Refutacion-Final.md` | 11.080 |
| Aplicador final | `OUTPUTs/Bitacoras/Integracion/Aplicacion-Final.md` | 6.836 |
| Jurado | `OUTPUTs/Bitacoras/Integracion/Veredicto-Del-Jurado.md` | 7.279 |

Lo que la integración fija y la presidencia toma, con su ancla en el informe:

- **Contradicciones entre núcleos.** Son cinco, K-I.1 a K-I.5, todas resueltas con ancla y ninguna elevada (`00-Cohesion-Global.md` §6; artefacto §4.4).
- **Huecos P1.** H-1, guía de usuario por nivel, con dueño N4, y H-2, manual técnico, con dueño N6, quedan como fichas de hueco (artefacto §9, Q2).
- **Caso.** E1 → E2 como columna conducida, con nueve incrementos más `X`, tres integraciones demostrativas y ocho pruebas de concepto. La contradicción K-NI.1 se resolvió comparando E1 (`NI-Caso-De-Estudio.md` §5.1).
- **Cifras del temario.** 60 unidades, 191 temas y 126 ejemplos: 64 existentes y 62 A CONSTRUIR (artefacto §9, Q1 y Q4).

## 3. Cuenta de hallazgos de la integración

| Fuente | Hallazgos | P0 | P1 | P2 | P3 | C |
| --- | --- | --- | --- | --- | --- | --- |
| Crítica de completitud (H-01 a H-11) | 11 | 0 | 1 | 8 | 2 | — |
| Refutación final (H-INT.1 a H-INT.12), por su propio recuento | 12 | 0 | 1 | 8 | 3 | 1 de los 12, por ancla |

El refutador abrió 44 anclas citadas por el artefacto. Sostienen 40; las 4 que no sostienen entraron como hallazgos y se corrigieron.

El aplicador trató los 23 hallazgos. Fusionó dos pares, H-INT.6 con H-03 y H-INT.11 con H-01, en 21 filas:

| Decisión | Cantidad | Cuáles |
| --- | --- | --- |
| Se aplica | 13 filas, 15 hallazgos | H-INT.1, .3, .4, .6 y H-03, .7, .8, .9, .10, .11 y H-01; H-05, H-07, H-08, H-09 |
| Se aplica en parte | 6 | H-INT.2, H-INT.5, H-04, H-06, H-10, H-11 |
| A PRODUCIR | 1 | H-02, los documentos por tema |
| Pasa a pregunta | 1 | H-INT.12, como PP-1 del piloto |

## 4. Veredicto del jurado y deuda

**APROBADO CON DEUDA.** Ninguna restricción dura quedó violada.

| Q | Voto |
| --- | --- |
| Q1, Q3, Q4 | RESPONDIDA |
| Q2 | PARCIAL: 57 temas no dicen «qué no es»; H-1 y H-2 están A CONSTRUIR |
| Q5 | PARCIAL: 23 temas no tienen pregunta propia, entre ellos T-N1.2.2 |
| Q6 | PARCIAL: U-N3.3 está en I1 según el caso y en T6–T7 según el orden de estudio, y el artefacto no elige |
| Q7 | PARCIAL: la elección del tema piloto se le asignó a un jurado que no tenía ese mandato |

| Deuda | Destino | Qué |
| --- | --- | --- |
| D1 | Presidencia, antes del cierre (P1) | Elegir el tema piloto; decidir dónde va U-N3.3 |
| D2 | Segunda instancia, G1 | Los 57 temas sin «qué no es» |
| D3 | Segunda instancia | Las 23 preguntas propias que faltan; la pregunta y el ejemplo en .NET 10 de la prueba de arquitectura |
| D4 | Segunda instancia | Las fichas H-1 y H-2, A CONSTRUIR en I5 |
| D5 | A PRODUCIR | Los 10 documentos por tema; glosario, listas de verificación, README y mapa por contexto y artefacto |
| D6 | Presidencia | P-6, sobre el conocimiento de migraciones (`ESQ`) |
| D7 | Quien pidió | Las preguntas L-1 a L-5 |

D1 y D6 son de esta presidencia. D5 se despacha en la WF3b. D7 se presenta a quien pidió con el cierre.

## 5. Desvíos declarados por los agentes

Las cartas 013 a 019 limitan las herramientas a `ls`, `grep`, `sed`, `git log` y `wc`. Cinco agentes declararon haber usado otras:

| Agente | Qué usó | Alcance |
| --- | --- | --- |
| Diseñador del caso | `sed -i`, tres veces | Sólo su propio archivo |
| Redactor | `sed -i`, dos veces | Sólo el artefacto: corrigió tres filas de N5 y borró una línea en blanco |
| Refutador final | `awk`, `cut`, `find`, `git cat-file` y `git branch` | Sólo lectura |
| Aplicador final | `awk`, `cut`, `head`, `tail` y `cat -A` para leer; `cp` de la versión 1.0 al scratchpad | Lectura y una copia de respaldo |
| Jurado | `awk` y `cut` | Sólo lectura |

Ninguno compiló, ejecutó ejemplos, usó docker ni escribió fuera de su archivo asignado y el scratchpad. La restricción dura 4 del folio 002 no queda violada. El desvío se asienta para que la conducta de los agentes quede en el registro, como en el folio 006 §4.

Sigue: resolver la deuda D1 y D6 (WF3c) y despachar los documentos por tema (WF3b), con los pases de INFRA · presidencia · Despachos abiertos: ninguno hasta los pases · Insumos: este folio y los informes de §2 · Escaladas abiertas: L-1 a L-5, que van a quien pidió
