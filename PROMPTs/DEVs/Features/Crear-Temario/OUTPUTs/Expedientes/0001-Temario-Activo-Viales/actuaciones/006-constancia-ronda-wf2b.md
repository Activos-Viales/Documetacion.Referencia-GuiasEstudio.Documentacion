| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — ronda de la WF2b: núcleos N3, N4, N5, N6 y N9

## Índice

1. [Corrida](#1-corrida)
2. [Informes incorporados por cita](#2-informes-incorporados-por-cita)
3. [Cuenta de hallazgos](#3-cuenta-de-hallazgos)
4. [Desvío declarado por dos aplicadores](#4-desvío-declarado-por-dos-aplicadores)
5. [Preguntas abiertas que pasan a la integración](#5-preguntas-abiertas-que-pasan-a-la-integración)

## 1. Corrida

- **Workflow:** `wf_15c1be42-750`, fase 1030 de INFRA.
- **Horario:** del 2026-12-06 13:19:37 al 13:42:24 (−03:00), por los `timestamp` de sus transcriptos.
- **Agentes:** 15, sin errores.
- **Cartas:** las evidencias 010, 011 y 012, sin cambios.

## 2. Informes incorporados por cita

Todos están en `OUTPUTs/Bitacoras/Nucleos/`. De cada núcleo hay tres archivos: el documento en versión 1.1, su `.refutacion.md` y su `.aplicacion.md`.

- `03-Web-API-Identidad-Y-Autorizacion.md`
- `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`
- `05-Testing-Variantes-Y-Criterios.md`
- `06-Entorno-Contenedores-Git-CICD.md`
- `09-Mapas-Y-GIS.md`

## 3. Cuenta de hallazgos

| Núcleo | Unidades | Ejemplos existentes / A CONSTRUIR | Hallazgos (P0/P1/P2/P3) | Anclas verificadas por el refutador (fallidas) | Aplicados / en parte / rechazados |
| --- | --- | --- | --- | --- | --- |
| N3 | 7 | 8 / 7 | 11 (0/5/4/2) | 22 (2) | 11 / 0 / 0 |
| N4 | 8 | 11 / 6 | 11 (0/2/7/2) | 22 (2) | 11 / 0 / 0 |
| N5 | 8 | 6 / 7 | 9 (0/3/5/1) | 58 (2) | 9 / 0 / 0 |
| N6 | 7 | 10 / 6 | 12 (0/4/6/2) | 72 (2) | 11 / 1 / 0 |
| N9 | 5 | 0 / 10 | 11 (0/3/6/2) | 18 (2) | 9 / 1 / 0 (H-N9.11, de clase C, pasa a pregunta) |

Ningún refutador encontró un P0. Hubo 10 anclas fallidas sobre 192 verificadas; entraron como hallazgos y se corrigieron. N9 no tiene ningún ejemplo existente: lo anticipaba R2 §3 y R3 §2, y todo quedó A CONSTRUIR.

## 4. Desvío declarado por dos aplicadores

Los aplicadores de N3 y de N4 declararon en su informe que hicieron reemplazos de texto con un script corto de `python3`. La regla 4 de las cartas pide no ejecutar código.
- **Qué alcance tuvo:** el script sólo editó su propio documento de núcleo, que es el archivo asignado. No tocó fuentes, no ejecutó ejemplos ni builds y no usó docker.
- **Qué no afecta:** la restricción dura 4 del folio 002 apunta al cómputo, es decir, builds, docker y ejecución de ejemplos, y no queda violada.
- **Por qué se asienta:** ninguna regla obliga a asentar este desvío, pero la conducta de los agentes queda en el registro.

## 5. Preguntas abiertas que pasan a la integración

| Origen | Pregunta |
| --- | --- |
| N4 §11.1 | ¿El panel muestra la fecha y el autor de la última escritura? |
| N4 §11.2 | ¿Siguen vigentes los ID de U-N3 que cita N4 después de la aplicación de N3? |
| N5 | El nivel de la prueba de arquitectura: N5 la toma, N1 la marca opcional |
| N5 frente a N7 | ¿La aceptación se automatiza o se demuestra y se traza? |
| N6 (K-N6.c, d, e) | El motor de contenedores en Windows; la licencia y los avisos de terceros; el nivel de la CI; Compose o Testcontainers para la base de prueba |
| N6 → N8 | ¿El asistente de C corre en el mismo entorno fijado? |
| N9 §11 | ¿Se fusionan EJ-N9.6 y EJ-N9.7? La versión de Leaflet (junto con K3); el SRC del organismo, que el Plan deja «a completar»; las funciones de PostGIS de T-N9.3.4 |
| N3 | La equivalencia con ASP.NET Core Identity va SIN VERIFICAR y se eleva junto con K-N1.a |

Sigue: despachar la integración (fase 1029) con las cartas 013 a 019 · presidencia · Despachos abiertos: ninguno · Insumos: los diez documentos de núcleo en versión 1.1 y los folios 003 a 006 · Escaladas abiertas: ninguna
