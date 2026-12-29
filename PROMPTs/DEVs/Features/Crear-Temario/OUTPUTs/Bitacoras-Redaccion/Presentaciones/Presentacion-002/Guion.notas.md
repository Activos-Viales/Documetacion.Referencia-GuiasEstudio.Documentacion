# Notas del guion de la Presentación 002 (guion, T27)

**Estado del repositorio al empezar (2026-12-24 11:04).** `branch --show-current` = `construccion/2.10`; `rev-parse --short HEAD` = `35fbbdb`; `status --porcelain` vacío. Etiquetas: `id1-i1` … `id1-i5`, `id2c-i1` … `id2c-i3`. No se corrieron contenedores: lo de levantar sale de las fuentes.

**Abreviaturas.** `TR` = traspaso EJ-N7.14; `P9R`/`P9S` = README y SALIDA de PdC-9; `P1` = README de PdC-1; `RL` = `02-Mapa-Conceptual/Rutas-De-Lectura.md` §10; `G3` = `Guias/03-Desarrollo-Tradicional/Desarrollo-Tradicional.md`; `G1` = `Guias/01-…/Arquitectura-NET-Clean-1-Clean-Y-Arranque.md`; `INS` = `git show id1-i5:Integracion/ID-1-Compromiso-Desde-Cero/INSTALACION.md`.

## Cifras y comandos, con su fuente

| Dato en el guion | Fuente |
| --- | --- |
| 99 unidades (8 guías + Entorno + Mapas; CDD aparte, 3) | `grep -rhoE '<a id="u-n[0-9]+-[0-9]+"' Guias` únicos = 102; CDD = 3. La 001 decía 98: la diferencia es U-N7.8 (CHANGELOG 0.7.0) |
| 9 pruebas de concepto; las láminas 03/04 muestran 8 | Marco L183 «Son nueve»; LEEME de la 001, filas 03 y 04 |
| 8 rutas; la lámina 05 muestra seis | README L47 «Hay ocho»; LEEME de la 001, fila 05 |
| RL-8: dos tareas, cinco pasos, horas 1-16, 17-24, 25-32, 33-51, 52-60; «lo que salta» | `RL`, párrafo «Para quién», pasos 1 a 5 y tabla «En la PPS» |
| Guía 1: 37 capítulos | README L67 |
| U-N1.9 lee un alta ya escrita sin cambiarla | `G1` L474 «Qué es» |
| T-N1.7.4: estado, contexto, «Deja de valer si», no editar el viejo | `G1` L8010 y CHANGELOG 0.7.0 |
| U-N7.8, capítulo 9, fuera del eje; tres temas; siete partes | `G3` L128, L134, L4160-4190; `Plantilla-Traspaso.md` encabezados |
| CODEOWNERS ausente; plantilla en la guía 8 | `TR` §3 |
| IA fuera de I0 a I7 | `TR` §2 |
| Etiquetas I1-I5; I0 sin etiqueta; I5 = `e06c32b` | `TR` §1; `git log -1 id1-i5` = 2026-12-10 |
| `git switch --detach id1-i5` | `TR` §4, paso 1 |
| `bash pruebas/desde-cero.sh <dirección-del-repositorio> id1-i5 ../../../../cero ../../../../cero.env`, desde la carpeta de PdC-1 | `P1` L44-47; el guion existe en la etiqueta (`git cat-file -e id1-i5:…/desde-cero.sh`) |
| 96 bien, 0 mal; paso 7 rojo a propósito; salida 0 | `P9S` §2 corrida A; `P1` L16 y L42 |
| unos 3 minutos con imágenes base bajadas | `P9S` §2 A (12:55 a 12:58) y §1 («Las imágenes base ya estaban») |
| Camino largo: `.env.example` fuera del repo, `build --no-cache`, `up -d --wait`, `probar.sh` | `TR` §4 paso 2; `INS` §8 |
| Aceptación sobre otra base nueva; 304 verdes, 5 ignoradas, 0 rojas; sale con 1 por HC-7.3, HC-8.3, HC-9.1, RNF-M.1 | `TR` §1 fila I5 y §4 paso 4; `P9S` §2 B; `INS` §8 |
| D1, D2, D3 | `TR` «Los defectos declarados» |
| I6 = HC-10 a HC-14; la pieza `GET /api/capa`; rojo y verde; 305 verdes | `TR` §3; `P9R` «La pieza»; `P9S` §2 C y §4 |
| ID-3 construyó I6 sobre `id1-i5`, como referencia | `TR` §3, último párrafo |
| Firma: cinco casillas | `TR` «Firma de recibido»; `P9S` §5 |
| Corrida del 22 de diciembre, clon nuevo | `P9S` §1 |
| 13 preguntas; 5 de clase a, corregidas; falta «cómo se sigue construyendo» | `P9S` §3 y §6 |
| Orden de lo pendiente: distinto → parcial → pieza; origen en cada ítem | `G3` T-N7.8.3 §2 |
| Issues abiertos con dueño saliente y entrante | `TR` §5 |
| Épicas E1-E6 = I0-I5; E8 = Bloque 1 | `Plan-Ejecucion-Tradicional.csv` de la 001, filas Epic: los nombres de E1 a E6 coinciden con los de `TR` §1. Correspondencia por nombre, inferida |
| Pasos de Jira (probar, importar, sprint, Complete sprint) | `Instructivo-Jira.md` de la 001, pasos 3 a 7 |
| Partes 1 a 5 (frases repetidas: Ollama, 16 GB, 4 mil millones, etc.) | Guion de la 001 y sus notas; no se volvieron a medir |

## Decisiones de redacción

- Sin «ustedes tres» ni sprint 1; el «cuántos» no se dice. Las horas de la RL-8 se dan «como guía».
- El tablero de la demostración se arma con un sprint «heredado» que se cierra, porque el instructivo sólo describe estados por el tablero (paso 6) y no da una transición masiva; así no se inventa un paso de Jira.
- La salida prevista es `P9S` §2 (corridas A y B), dicha con su fecha.
- Las tres láminas nuevas usan los nombres del encargo; las de 1 a 5, por ruta a la 001.

## Observaciones fuera de mi parte (para quien corresponda)

- `RL` paso 5 nombra el ejemplo lleno del traspaso como «EJ-N7.11»; el ejemplo es EJ-N7.14 (`G3` L180). No se tocó (02-Mapa-Conceptual está fuera).
- README L67, fila de la guía 3: «U-N7.1 a U-N7.7 (7)»; con U-N7.8 son 8. No se tocó.
- `Laminas/LEEME.md` de la 001 describe la 05 con «seis rutas» y las 03/04 con PdC 1 a 8: la lámina queda; el guion de la 002 dice la cuenta de hoy.
