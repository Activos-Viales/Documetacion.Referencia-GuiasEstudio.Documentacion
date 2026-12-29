| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — ronda de la WF2a: núcleos N10, N1, N7, N8 y N2

## Índice

1. [Corrida](#1-corrida)
2. [Informes incorporados por cita](#2-informes-incorporados-por-cita)
3. [Cuenta de hallazgos](#3-cuenta-de-hallazgos)
4. [Preguntas abiertas que pasan a la integración](#4-preguntas-abiertas-que-pasan-a-la-integración)
5. [Muestreo de la presidencia](#5-muestreo-de-la-presidencia)

## 1. Corrida

- **Workflow:** `wf_37334b56-6d0`, fase 1028 de INFRA.
- **Horario:** del 2026-12-06 12:31:19 al 13:17:16 (−03:00), medido por el primer y el último `timestamp` de sus transcriptos.
- **Agentes:** 15, sin errores.
- **Cartas:** evidencias 010 (comisión constructora), 011 (refutador) y 012 (aplicador). Van sin cambios para todos los núcleos.
- **Orden:** N10 cerró su ronda antes de que se despacharan los núcleos temáticos, así que su «4. Plantilla del tema» ya estaba aplicada cuando las comisiones la leyeron.

## 2. Informes incorporados por cita

Todos viven en `OUTPUTs/Bitacoras/Nucleos/`. Cada documento de núcleo se escribió en versión 1.0 (comisión) y quedó en versión 1.1 (aplicación); el aplicador agrega su «Control de cambios» al final. La versión 1.0 de N10 quedó respaldada fuera del repositorio, en el scratchpad de la sesión (lo dice la aplicación de N10).

| Núcleo | Documento (1.1) | Refutación | Aplicación |
| --- | --- | --- | --- |
| N10 | `10-Metodo-Preguntas-Forma-Y-Produccion.md` | `….refutacion.md` | `….aplicacion.md` |
| N1 | `01-Arquitectura-Clean-NET-Y-Dependencias.md` | `….refutacion.md` | `….aplicacion.md` |
| N7 | `07-Desarrollo-Tradicional-Scrum.md` | `….refutacion.md` | `….aplicacion.md` |
| N8 | `08-Desarrollo-Asistido-IA-SDD.md` | `….refutacion.md` | `….aplicacion.md` |
| N2 | `02-Persistencia-Y-Esquema-Versionado.md` | `….refutacion.md` | `….aplicacion.md` |

## 3. Cuenta de hallazgos

| Núcleo | Unidades | Ejemplos existentes / A CONSTRUIR | Hallazgos (P0/P1/P2/P3) | Anclas verificadas por el refutador (fallidas) | Aplicados / en parte / rechazados |
| --- | --- | --- | --- | --- | --- |
| N10 | forma (sin unidades) | 4 / 0 | 12 (0/3/7/2) | 16 (2) | 11 / 1 / 0 |
| N1 | 8 | 10 / 6 | 11 (0/3/7/1) | 45 (3) | 9 / 2 / 0 |
| N7 | 7 | 6 / 5 | 11 (0/2/7/2) | 21 (5) | 10 / 1 / 0 |
| N8 | 4 | 4 / 6 | 10 (0/1/7/2) | 16 (2) | 10 / 0 / 0 |
| N2 | 6 | 6 / 8 | 10 (0/5/4/1) | 19 (3) | 9 / 1 / 0 |

Ningún refutador encontró un P0. Las anclas fallidas, 15 de 117, entraron como hallazgos y se corrigieron en la aplicación. No hubo fichas de excepción: la de N2 sobre el Knowledge de migraciones se elevó como pregunta (§4).

## 4. Preguntas abiertas que pasan a la integración

| Origen | Pregunta | Quién la resuelve |
| --- | --- | --- |
| N10 §12 | ¿Los tutores evalúan con la definición de terminado? | NI, contra el Plan |
| N10 §12 | La lectura de «integrativa» (F7) declarada en §3.6 | NI. Si no se sostiene, se pregunta a quien pidió |
| N1 (K-N1.a) | ¿El panel usa Application en el mismo proceso o consume la API? | NI, junto con N3 y N4 |
| N1 | EJ-N1.16: el mismo caso con B y con C sobre un mismo esqueleto | NI (caso de estudio) |
| N7 (PA-N7.1 y K8.4) | Si U-N7.6 cabe en U-N7.5 y U-N7.7; el nivel de Sprint Planning, Sprint Backlog y Retrospective | NI |
| N2 (H-N2.5) | No usar `Migraciones-SQL-Versionadas-Esqueletos` (SQL Server) como realización: ¿pide la ficha de `Excepcion-A-Un-Conocimiento` o cumple la regla del padre (`MSV:L31-L35`, «no se cargan los dos»)? | Presidencia, en la integración |
| N2 | Qué núcleo enseña el diccionario v1 (tarea 3 del Plan) | NI |

## 5. Muestreo de la presidencia

La presidencia no vota. Sólo comprueba que el registro se sostenga, con anclas tomadas al azar:
- `02-…md:L334` cita «SQL Server 2019+, `sqlcmd`» de `Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md:L50`. Coincide: la línea 50 del Knowledge es la fila «Stack» con ese texto.
- Las cinco aplicaciones dejan la última línea de su núcleo en «Sigue: integración (WF3) · presidencia». Comprobado con `tail -1` sobre los cinco documentos.

Sigue: despachar la WF2b (fase 1030: N3, N4, N5, N6 y N9) con las cartas 010 a 012 · presidencia · Despachos abiertos: ninguno · Insumos: los documentos 1.1 de N10, N1, N7, N8 y N2 · Escaladas abiertas: ninguna (las preguntas de §4 se resuelven en la integración)
