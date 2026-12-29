| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — documentos por tema (WF3b-1 y restitución de N1)

## Índice

1. [Corridas](#1-corridas)
2. [Productos](#2-productos)
3. [Verificación de la presidencia](#3-verificación-de-la-presidencia)
4. [Incidentes de la corrida](#4-incidentes-de-la-corrida)
5. [Erratas de núcleo que encontraron los revisores](#5-erratas-de-núcleo-que-encontraron-los-revisores)
6. [Lo que queda abierto y su destino](#6-lo-que-queda-abierto-y-su-destino)

## 1. Corridas

| Workflow | Fase de INFRA | Horario (−03:00) | Agentes | Cartas |
| --- | --- | --- | --- | --- |
| `wf_20bdd029-587` | 1034 | 2026-12-06, 15:28 a 15:58 | 20 (10 redactores Sonnet y 10 revisores-aplicadores Opus, en pipeline), sin errores | 020 y 025, con el agregado de las 15:39 |
| `wf_22723388-a48` | 1037 | 2026-12-06, 16:00 a 16:06 | 1 revisor Opus de restitución (N1) | 025, con su agregado |

Hubo además cinco corridas sueltas de revisores, que se explican en §4.2.

## 2. Productos

Los diez documentos están en `ARTIFACTs/Temas/`, en la versión 1.0. Los informes de revisión están en `OUTPUTs/Bitacoras/Temas/<documento>.revision.md`, sin editar, y este folio los cita.

| Núcleo | Documento | Caracteres (`wc -m`) | U / T / EJ presentes contra el artefacto | Anclas abiertas por el revisor / sostienen |
| --- | --- | --- | --- | --- |
| N1 | `01-Arquitectura-Clean-NET-Y-Dependencias.md` | 40.849 | 9/9 · 26/26 · 16/16 | 58/58, más 13/13 en la restitución |
| N2 | `02-Persistencia-Y-Esquema-Versionado.md` | 41.092 | 6/6 · 19/19 · 14/14 | 74/73 |
| N3 | `03-Web-API-Identidad-Y-Autorizacion.md` | 40.743 | 7/7 · 20/20 · 15/15 | 61/59 |
| N4 | `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` | 41.047 | 8/8 · 23/23 · 18/18 | 94/92 |
| N5 | `05-Testing-Variantes-Y-Criterios.md` | 38.033 | 8/8 · 22/22 · 14/14 | 64/59 |
| N6 | `06-Entorno-Contenedores-Git-CICD.md` | 41.134 | 6/6 · 20/20 · 17/17 | 78/76 en la primera pasada; 70/68 en la segunda |
| N7 | `07-Desarrollo-Tradicional-Scrum.md` | 38.234 | 7/7 · 26/26 · 11/11 | 74/74 |
| N8 | `08-Desarrollo-Asistido-IA-SDD.md` | 41.667 | 4/4 · 12/12 · 10/10 | 77/73 |
| N9 | `09-Mapas-Y-GIS.md` | 41.966 | 5/5 · 23/23 · 11/11 | 84/82 |
| N10 | `10-Metodo-Preguntas-Forma-Y-Produccion.md` | 37.245 | sin unidades propias | 97/97, más 115 abiertas aparte en la segunda pasada |

En total, los revisores abrieron 761 anclas en la primera pasada y 743 sostienen. Las 18 que no sostenían se corrigieron en el documento o quedaron declaradas en él. Cada revisor aplicó además, en su documento, las decisiones de `ART` 1.3: K-I.1 a K-I.5, K-NI.1, el lugar de cada unidad en los incrementos de §7, el piloto y la vigencia del Plan.

`ART` pasa a la versión 1.4 sólo en §8. Ahí registra los diez documentos de detalle por núcleo como producidos y los distingue de los documentos temáticos de la segunda instancia: esos van uno por tema T-…, con la plantilla y el frontmatter de §3.1, y siguen A PRODUCIR. El `diff` contra la 1.3 da 15 líneas.

## 3. Verificación de la presidencia

La presidencia la hizo con `grep` y `wc` el 2026-12-06 a las 15:51, sobre los diez documentos:
- ningún documento pierde un ID U, T o EJ de su núcleo que esté en `ART`;
- todos los bloques de código cierran;
- no hay encabezados duplicados;
- N8 tiene tres mermaid, en §1.1, §2.1 y §3.0, sin repetir ninguno.

Después de la restitución de N1, los diez quedan entre 37.245 y 41.966 caracteres.

## 4. Incidentes de la corrida

### 4.1 Tope de largo sin medir el insumo

La carta 020 pedía documentos de 15.000 a 30.000 caracteres, pero ese tope no se midió contra los núcleos y el contenido fiel no entraba. Los redactores escribieron el documento y después lo reescribieron entero varias veces para recortarlo. N2, por ejemplo, hizo 8 Write y 30 Edit, con 372 mil caracteres escritos para un documento de 38 mil. Cada redactor consumió entre 79 y 289, contra los 45 estimados.

Corrección: el agregado a la carta 025, de las 15:39, que sube el largo admitido a 42.000 caracteres, manda restituir por ID lo fiel recortado y prohíbe recortar lo fiel. La lección es la fila 76 del registro de fallas propias.

### 4.2 Mensajes a agentes de un workflow en curso

Para que los cinco revisores que ya habían arrancado (N1, N5, N6, N8 y N10) leyeran el agregado, la presidencia les mandó un mensaje a cada uno. El mensaje no entra en la corrida del workflow: la reanuda como subagente suelto.
- **N6 y N10:** el suelto corrió después de que terminara la instancia del workflow. Aplicó el agregado y reescribió el informe declarando las dos pasadas.
- **N8, N1 y N5:** el suelto corrió como rama paralela en el mismo transcripto. Hubo ediciones simultáneas del mismo documento hasta que la presidencia detuvo las ramas, a las 15:43.

Efectos verificados en §3:
- no se perdió ningún ID;
- el mermaid que la rama de N8 había duplicado no quedó;
- N8 y N5 quedaron restituidos;
- N1 quedó con la redacción comprimida a 30.000 caracteres, y por eso la restitución se hizo en la fase 1037.

La lección es la fila 77 del registro de fallas propias: a un agente de un workflow en curso no se le mandan mensajes.

## 5. Erratas de núcleo que encontraron los revisores

Los núcleos 1.1 son informes incorporados por cita y no se editan. Las erratas quedan corregidas en los documentos por tema y se asientan acá para la segunda instancia:

| Núcleo | Dice | Debe decir | Dónde quedó corregido |
| --- | --- | --- | --- |
| N6, T-N6.1.4 | `A:L417` (.NET) y `A:L418` (PostgreSQL y PostGIS) | `A:L418` y `A:L419` | `06-…` §8.2 |
| N9 | `N4:L71` y `N4:L203` | `N4:L78`, `L242` y `L246` | `09-…` (informe; no entró en §8 por el largo) |
| N4 | `IN:L244` («Paginación») | `IN:L245` | `04-…` |
| N3 | `N4:L58` y `L70` | `N4:L62` y `L77` | `03-…` |
| N8 | Líneas de `07-…` (L163, L182, L209) y de `01-…` (L121) anteriores a la aplicación | Las líneas de los núcleos 1.1 | `08-…` |

## 6. Lo que queda abierto y su destino

| Asunto | Destino |
| --- | --- |
| Terminado de I1 y pantalla de I2 (lo mencionan N1, N2, N4 y N7) | D8: coordinador (V-COO), paso 5 de `ART` §8 |
| Incremento de los ejemplos A CONSTRUIR deducido por unidad (N2 y N7) | La presidencia confirma la derivación: `ART` §7 asigna unidades a incrementos, y un ejemplo va en el incremento de su unidad |
| Margen de largo: N9 queda a 34 caracteres del tope y N1 a 1.151 | Segunda instancia: lo que se agregue (el «qué no es» de D2, por ejemplo) obliga a partir el documento |
| Accesibilidad WCAG (N4): ninguna fuente fija si el organismo la exige | Segunda instancia, voz V-UX. No se eleva a quien pidió: es un requisito del organismo que no consta |
| URL externas no reabiertas (N2, N4 y N9) | Se conservan las citas del núcleo, abiertas el 2026-12-06 |

Sigue: los anexos del Profile (fase 1035), el lunes 2026-12-07, con su pase; después, el cierre con la cuenta de folios · presidencia · Despachos abiertos: ninguno · Insumos: `ART` 1.3, los diez documentos por tema y sus informes · Escaladas abiertas: L-1, L-2 y L-5, a quien pidió
