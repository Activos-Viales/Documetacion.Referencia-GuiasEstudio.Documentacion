| Campo | Valor |
| --- | --- |
| Documento | Crítica de completitud del artefacto de integración |
| Fecha | 2026-12-06 |
| Autor | crítico de completitud (WF3), carta `evidencia/016` del expediente 0001 |
| Objeto | `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` versión 1.0 (`ART`), 840 líneas |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`) y §3.3 de `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`; además `Rule-Escalas-De-Juicio.md` §3.3 |

# Crítica de completitud del temario de activos viales

## Índice

1. [Anclas y método](#1-anclas-y-método)
2. [Tabla de conteos](#2-tabla-de-conteos)
3. [Revisión por mandato](#3-revisión-por-mandato)
4. [Hallazgos de falta](#4-hallazgos-de-falta)

## 1. Anclas y método

**Siglas.** `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. `ART` = el artefacto. `NUC` = `CT/OUTPUTs/Bitacoras/Nucleos/NN-*.md` 1.1 (sin `.refutacion` ni `.aplicacion`). `COH` = `CT/OUTPUTs/Bitacoras/00-Cohesion-Global.md`. `MAPA` = `…/00-Nucleos-Y-Cohesion.md`. `002` a `006` = folios de `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/`. `PRF` = `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`.

**Qué se preguntó.** Sólo qué falta, no estilo ni exactitud de anclas (eso es del refutador final). Lecturas: `001` entero; `002` §1–§5 y §9; folios 003 a 006; `ART` entero por secciones; `COH` §4–§8; `MAPA` §4; R1 §3 y R5 §4. Todas las cuentas [E1] se hicieron el 2026-12-06 con `grep`, `sed` y `wc`.

```mermaid
flowchart LR
  P[Pedido 001 y contrato 002] --> Q[Q1–Q7 · F1–F20]
  N[NUC 1.1 · MAPA K1–K22 · R1 §3 · R5 §4] --> C[Conteo esperado]
  ART[ART 1.0] --> D[Conteo presente]
  C & D & Q --> H[Hallazgos de falta P0–P3]
```

## 2. Tabla de conteos

| Qué | Esperado | Presente en `ART` | Cómo se contó [E1] |
| --- | --- | --- | --- |
| Núcleos | 10 | 10 (N1–N9 en §5.1–§5.4; N10 en §5.5) | `grep -n '^#'` |
| Unidades | 60 (`NUC` §4) | 60 | `grep -cE '^\| U-N'` = 60; por núcleo, `grep -oE 'U-Nk\.[0-9]+' \| sort -u` iguala |
| Temas | 191 (`NUC`) | 191, mismo conjunto | `diff` de `T-Nk.x.y` núcleo frente a `ART`: vacío en los nueve |
| Temas con pregunta identificadora propia | 191 | 166 | filas `^\| T-N` cuya 3.ª columna contiene «¿» |
| Temas con «qué no es» explícito | 191 (plantilla, `ART` §3.1 fila 2) | 124 | 67 filas sin «no» en la columna de contenido |
| Ejemplos | 126 (`NUC`, con `EJ-N2.I` y `EJ-N9.I`) | 126: 64 existentes y 62 A CONSTRUIR (§6) | `grep -oE 'EJ-Nk\.([0-9]+\|I)\b'` sobre `NUC`; §6, L709-L719, sumado por rangos |
| Capacidades de R1 §3 | 16 | 15 cubiertas y 1 parcial (la 15) | `COH` §4, L194-L215 |
| Contradicciones K | 22 | tratadas en su núcleo: 22; nombradas en `ART`: 8 (K7, K9, K11, K13, K17, K18, K21, K22) | `grep -cE '\bKn\b'` |
| Preguntas abiertas de `005` §4 y `006` §5 | 15 | 15 resueltas o elevadas (`COH` §6–§8); en `ART`, sin tabla | lectura de `COH` §7, P-1 a P-16 |
| Preguntas del caso | 7 | 7 respondidas en §9; Q2 y Q5 con faltas | `ART` L775-L787 |
| Frases F1–F20 | 20 | 14 cumplidas, 5 parciales (F12, F14, F16, F17, F20), F19 no juzgada aquí | §3.2 |
| Piezas del Profile (`PRF:L43-L50`) | 6 | 2 presentes, 1 parcial, 3 ausentes | §3.6 |
| Documentos por tema | 10 | 0 | `ls CT/ARTIFACTs/Temas` → «No existe el fichero o el directorio» |

**Nota.** Los folios difieren de los núcleos en dos cuentas: `005` §3 da 8 unidades a N1 (son 9, con U-N1.0) y `006` §3 da 7 a N6 (son 6). `ART` sigue a los núcleos, y está bien.

## 3. Revisión por mandato

### 3.1 Preguntas Q1–Q7

Las siete tienen respuesta separada en §9. Q1 (§4.1–§4.3), Q3 (§3), Q4 (§6), Q6 (§7) y Q7 (§8) están completas. Q2 deja dos huecos de capacidad y 67 temas sin «qué no es» (H-01, H-04). Q5 afirma «Cada tema de §5 trae su pregunta identificadora» (L783), pero 25 no la traen (H-03).

### 3.2 Frases F1–F20

Cumplidas: F1–F11, F13, F15 y F18. Parciales:
- **F12**: ninguno de los siete temarios de `INPUTs/` se nombra (H-09);
- **F14**: faltan roles en §3.3 (H-07);
- **F16**: no hay documentos por tema (H-02);
- **F17**: hay piezas delegadas fuera del documento (H-08);
- **F20**: faltan piezas del Profile (H-06).

F19 es del refutador final.

### 3.3 Núcleos, unidades, temas y ejemplos

Están los diez núcleos, las 60 unidades, los 191 temas y los 126 ejemplos (§2). Ninguna unidad queda sin evaluación. Sólo U-N1.8 queda sin ejemplo («—», L324), y es opcional.

### 3.4 Cobertura de R1 §3

Las dieciséis capacidades tienen unidad, salvo parte de la 15: la guía de usuario (H-1) y el manual técnico (H-2) (`COH` L214-L215). En `ART` tienen dueño (§9, L777), pero no tienen unidad ni tema (H-01).

### 3.5 K1–K22 y preguntas abiertas

Las 22 K están tratadas en el núcleo responsable que fija `MAPA` §4 [E1]. K15 sólo en N9 §7. Las 15 preguntas de los folios están resueltas o elevadas en `COH` §6–§8. `ART` no las tabula (H-05).

### 3.6 Profile Study-Guide

| Pieza (`PRF:L45-L50`) | En `ART` |
| --- | --- |
| Marco de referencia | Presente, §2 |
| Mapa conceptual «estoy acá → qué aplico» | Parcial: §2.1 cruza escenario con núcleo, no con unidad, contexto ni artefacto |
| Documentos por tema | Ausente: A PRODUCIR (L357, L396) |
| Métodos y marcos | Presente, §3.2 |
| Anexos (plantillas, listas, glosario) | Ausente: no hay glosario ni anexo; sólo la plantilla en §3.1 |
| README con ruta de lectura | Ausente: se pasa a §8 (L758) |

## 4. Hallazgos de falta

| Id | Nivel | Qué falta | Ancla |
| --- | --- | --- | --- |
| H-01 | P1 | **H-1 (guía de usuario) y H-2 (manual técnico)** tienen dueño (N4, N6), pero ninguna unidad ni tema con ID, pregunta, nivel y evaluación en §5. Sólo aparecen como «huecos» en la fila T9–T10 de §4.3 (L283). Es «un tema que el proyecto necesita y falta» | E4 `002` L106; E2 `COH` L214-L215; `ART` L777 |
| H-02 | P2 | **Documentos por tema**: hay 0 de 10. `ART` los pasa a la segunda instancia (§8, L758), pero `002` §9 los pone como salida de la WF3 (L186) y el objetivo los incluye (L81). `002` L63-L65 dice que no son condición: por eso no es P1 | E1 `ls`; E4 `002` L81, L186 |
| H-03 | P2 | **Q5**: 25 de 191 temas no tienen pregunta identificadora propia. Dos no tienen ninguna: T-N1.0.1, «A CONSTRUIR», y T-N1.0.2, «—» (L328-L329). Las otras remiten a la de otro tema. §9 Q5 afirma lo contrario (L783) | E1 (§2) |
| H-04 | P2 | **Q2**: 67 de 191 temas no dicen «qué no es», que es la condición 2 de la pregunta identificadora (§3.1). Ejemplos: T-N1.2.4 y T-N1.4.4 sólo citan `ARQ` | E1 (§2); E2 `ART` L336, L343 |
| H-05 | P2 | **K1–K22 y P-1 a P-16** no tienen tabla de estado en `ART`, que nombra 8 de las 22 K. No se puede comprobar, desde el artefacto, qué quedó resuelto y qué elevado | E1 (§2); E2 `MAPA` §4; `COH` §7 |
| H-06 | P2 | **Piezas del Profile**: faltan el glosario (Dual-Audience L13; `ART` L116 sólo excluye IRI, PCI y TMDA), los anexos y el README. El mapa conceptual se cruza por núcleo y no por unidad, contexto ni artefacto. Tampoco hay frontmatter YAML en `ART`, que §3.1 exige a los temas | E2 `PRF:L45-L50`; E1 `grep -c '^---'` = 0 |
| H-07 | P2 | **F14 en §3.3**: los revisores técnicos son V-NET, V-AGI, V-SDD, V-QA, V-GIS, V-WEB y V-UX (L183). Falta V-OPS (devops), así que N6 no tiene revisor, y falta V-ACA (contenidos académicos) | E2 `ART` L183; `MAPA` L42-L47; E1 `grep -c 'V-OPS'` = 0 |
| H-08 | P2 | **F17, autocontenido**: §6 usa siglas que `ART` no define (`TPL`, `TCS`, `GHF`, `PV`, `N5X`, `EG`, `CE1`, `JG`, `SGD`, `TEM07`, `TUS`; L48 remite a cada núcleo). La matriz de cobertura queda en `COH` §4 y las unidades por incremento en `NI` §4.2 (L750) | E4 `002` L61; E2 `ART` L48, L750 |
| H-09 | P2 | **F12**: no hay tabla que diga qué temario de `INPUTs/` alimenta qué núcleo. De los siete archivos, ninguno se nombra (`grep -c` = 0); sólo aparecen las siglas `TST` y `MAP`, sin definir | E1 `grep -c`; E2 `001` L56-L62 |
| H-10 | P3 | **Contexto por unidad**: N7 no tiene columna de escenario ni de contexto (L445), y N4, N5, N6 y N9 sólo tienen «Esc.». El Profile dice que un tema sin escenario ni contexto «sobra o está mal delimitado» | E2 `ART` L445, L528; `ART` §2 |
| H-11 | P3 | **Q7**: la elección del tema piloto «queda al jurado» (L765) y no se eleva en §10. Los umbrales de G4 están A CONSTRUIR (L221) y nadie es responsable del piloto | E2 `ART` L765, L221 |

**Sin P0.** Ninguna falta rompe la estructura en tres focos ni deja el objetivo imposible.

Sigue: aplicación final · aplicador final
