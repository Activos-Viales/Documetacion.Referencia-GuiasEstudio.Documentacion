# U-N7.4 · escritura (fase 1151)

Fecha: 2026-12-09. Rol: mesa de escritura (carta 019 §2.3; despacho 1151). Voces: V-AGI, V-EDM, V-ACA, UX, V-NOV (`TR` §0).

## Largo (`wc -m`)

| Bloque | Caracteres |
| --- | --- |
| Apertura | 4.123 |
| T-N7.4.1 | 15.317 |
| T-N7.4.2 | 17.177 |
| T-N7.4.3 | 11.620 |
| Total | 48.237 |

Las tres, dentro de 11.000 a 26.000 (carta 026, l. 13). Unos 10.600 son `TAREAS-HC-2.md` pegado (l. 1).

## Lo que `PL` no resolvió

1. **Documento entero en un ejemplo sin código.** Va repartido: §1-§2 en T-N7.4.1, §3 en T-N7.4.2, §4 en T-N7.4.3 y §5 (V1-V8) en el anexo de T-N7.4.2, en `~~~markdown`; `diff` contra el original: 0. Índice y fuentes, en la carpeta.
2. **Pregunta de T-N7.4.1:** la de `ART` («¿Qué análisis corre…?») tiene «análisis», el género, no «técnico». Quedó literal; la G1 la decide la revisión.
3. **Plan de Trabajo:** se nombra y se cita textual; las anclas `FPT`/`PA`/`PC`, en `<!-- etapa 6 -->`. No va en «Fuentes» (sólo públicas, carta 019 §5).

## V-NOV

Marcó puerto, doble, PostGIS, 400/422, rama, capa, Jira y Developers: los definí en una línea. «Clave foránea», «migración», «mapeo», «contrato» y *spikes* quedan en citas textuales, con remisión por id a la guía 1. Al glosario: capa, tarea técnica, trabajo técnico sin historia, porción vertical, puerto, doble.

## Decisiones técnicas (se avisan)

1. **EJ-N7.9 como ejemplo base** en la apertura (`PL` §4): atraviesa las tres.
2. **Cita corregida:** el mapa-simple dice «una historia no **necesariamente** genera una única tarea técnica»; R5 §1.4 y N7/T07 (T-N7.4.2) omiten la palabra. Abrí la tesela `t00` (EXP1/evidencia/local, recorte x 530-900, y 580-1023). Errata para N7, T07 y R5. Leí también «Porque el análisis funcional y técnico ocurren en paralelo», el recuadro del arquitecto y «Los dos generan trabajo…» (E1).
3. **Tamaño:** `SG` («of one day or less», abierta y con `grep`) y la rama de ≤ 8 h del Plan (`PA:L280`). «Una tarea que no cabe en una rama de 8 h se parte» va rotulada como criterio de esta guía.
4. **«Vertical Slice Architecture»** como «qué no es» de T-N7.4.3: Bogard, 2018-04-19, página abierta y cita con `grep`.
5. **La consulta CON-2** entra por la apertura y sigue a T-N1.9.3 y T-N1.9.4 (`ART:L1546`).
6. **«Con C»:** es contraste y remite a U-N8.1 (tabla B ↔ C), sin bajada a spec (decisión 5).

## SIN VERIFICAR y pendientes

- El render de los dos `mermaid` de T-N7.4.3 (el propio y el del documento): no hay intérprete, se capturan en la 1165.
- EJ-N7.9 no tiene commit: «Dónde» va sin revisión, y la presidencia la suma al cerrar.
- PP-1: T3 le suma U-N7.4 a un novel (`ART` §10). Sigue abierto.

## G1 y G2 (propia; no aprueba)

Siete partes ×3, siete filas por escenario, «En C1» con diferencia, una pista por pregunta y órdenes de `SALIDA.md` (l. 10 y 11). Sin anclas de bitácora fuera de comentario: `grep`, 0.
