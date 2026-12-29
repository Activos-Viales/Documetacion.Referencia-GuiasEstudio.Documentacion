| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | aplicador N6 |
| Corrige | — |
| Secciones leídas | Carta 012 entera; `001` entero; `002` §1–§5; `003` entero; MAPA §0, §1, §2 (N6), §3, §4 (K19), §5; N6 entero; su refutación entera; N10 §5.2, §5.3, §6.2; R1 §3 (capacidad 15) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 (L265-L280); §3.3 (L282-L294). `Rule-Escalas-De-Juicio` §3.3 (L105-L126). Base: IA.Knowledge.Base @ 4947314 |
| Lo que cargué de ellas | Quien aplica verifica (§3.2); un `C` sólo funda una pregunta; la unidad de aplicación es el documento (§3.3) |

# Aplicación — N6 Entorno reproducible, contenedores, Git y CI/CD

Siglas como en N6 (su L13-L19). `N6` = `CT/OUTPUTs/Bitacoras/Nucleos/06-Entorno-Contenedores-Git-CICD.md`.

## Índice

1. [Hallazgos y decisiones](#1-hallazgos-y-decisiones)
2. [Comprobación posterior](#2-comprobación-posterior)

## 1. Hallazgos y decisiones

| Hallazgo | Verificación de la evidencia | Decisión | Cambio hecho (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-N6.1 · P1 · E2 | `sed -n`: `N5X/README.md:L12` (la «fija» `sdk:8.0.425` apunta a otro contenido); `GEN:L1534` y `L1537` dicen lo citado. Se sostiene | Aplicar | §1.1 tesis acotada; §2 desacuerdo 2; §3.1 mapa; §3.2 fila 6 sólo «mismo SDK»; T-N6.3.4 nuevo (digest, opcional); imagen publicada elevada con K-N6.c | `grep -c 'no cambió por debajo'` = 0 |
| H-N6.2 · P1 · E2+E1 | `C:L341`, `A:L421`, `C:L328` coinciden. `grep -l` en `Nucleos/*.md` sólo da las refutaciones de N6 y N9; el mapa, sin filas. Se sostiene. Al abrir `A:L417-L418` vi que .NET y PostgreSQL/PostGIS tienen fila propia con «Conservar los avisos» | Aplicar | §1.2; U-N6.1 objetivo, T-N6.1.4 nuevo y una pregunta guía; U-N6.5 nivel y T-N6.5.4 nuevo; EJ-N6.3 y EJ-N6.11; mapa; K-N6.d en §7 | T-N6.1.4 y T-N6.5.4, definidos una vez cada uno |
| H-N6.3 · P1 · E2 | `GHF:L187-L194`: el 00 trae «pipeline» y el 03, la CI. Además, el 01 tiene como precondición el 00 terminado y `main` protegida (GHF §3) | Aplicar | U-N6.1, metodología: esencial el escenario 01; del 00 sólo el repositorio y la rama protegida; el pipeline y el 03 se condicionan a U-N6.6; 02 y 04–07, opcionales; EJ-N6.1 | `grep -c 'ocho escenarios'` = 0 |
| H-N6.4 · P1 · E2 | `verificar.yml:L18-L45`: secretos, tokens y `.md` vacíos; sin variables de entorno. Se sostiene | Aplicar | EJ-N6.2 rotulado como control de secretos del repositorio documental; fila 3 de §3.2 con `A:L414`, `CONT:L77` y `TUS/compose.yaml:L9-L10`; §9 separado | `grep -c 'CI mínima'` = 0 |
| H-N6.5 · P2 · E2 | `00-Nucleos-Y-Cohesion.md:L72`: C2 es el cliente | Aplicar | U-N6.3: el sistema operativo es una variación dentro de E4 | `grep -c 'C2 (Windows'` = 0 |
| H-N6.6 · P2 · E4 | N10 §5.2 pide la identificadora de cada concepto y dos guías por tema; los siete temas listados no tenían identificadora | Aplicar en parte | §3.3 nueva: identificadora de los 20 temas, con ancla; la fila 6 identifica un solo concepto; U-N6.7 se retira (H-N6.11). **No aplicado:** las preguntas guía y la metodología por tema. Motivo: duplicaría la ficha de unidad en 20 temas sin que ningún hallazgo dé su contenido | 20 filas `T-N6` en §3.3 |
| H-N6.7 · P2 · E1+E2 | `N5X/README.md:L16` (E5-6); `ls salidas` da 9 archivos; `e1`, `e3` y `e4` usan `sdk:8.0@sha256`, y `e6`, `sdk:10.0@sha256` | Aplicar | EJ-N6.17 nuevo (E5-6) en T-N6.3.2; SDK declarado en EJ-N6.4, 5, 7, 8, 9, 13, 14 y 16; nota sobre .NET 10 (`C:L229`) en §5 | 17 filas EJ |
| H-N6.8 · P2 · E2 | Las líneas de N5 se movieron: N5 está en aplicación (13:37). El contenido se sostiene: «N6 fija si el pipeline es esencial» (`05-…:L248`) y Testcontainers (`L78`) | Aplicar | §6, fila N5: diferencia elevada; K-N6.e en §7 | K-N6.e cita líneas con la hora de la medición |
| H-N6.9 · P2 · E1+E4 | `grep -n -i 'actions'` en C, A y G: sin filas; `grep -ci editorconfig`: 0 en los seis índices | Aplicar | T-N6.6.2: Actions como supuesto de la comisión; U-N6.3 nivel y T-N6.3.2: `.editorconfig` opcional | — |
| H-N6.10 · P2 · E2 | `A:L205`: consulta de zona y ruta; alta, modificación y consulta de un tramo | Aplicar | Objetivo de U-N6.5, EJ-N6.11 y el caso conducido (§3.2) con la cláusula completa | — |
| H-N6.11 · P3 · E2 | §1.4 y U-N6.7 repetían el contenido con la misma fuente. Ningún otro documento cita IDs de N6 (`grep -rn 'U-N6\|EJ-N6\|T-N6'` fuera de N6: vacío) | Aplicar | U-N6.7 retirada; §1.4 con la lista de lectura opcional; EJ-N6.16 a T-N6.3.4; K19 y el mapa (nodo DIG) actualizados | `grep -c 'U-N6.7'` = 1 (sólo en el control de cambios) |
| H-N6.12 · P3 · E2 | `GFE:L620`: «el autor»; `L626-L630`: la condición de entrega continua; `L152`: fila de chequeo C-1 | Aplicar | K-N6.a: cita al autor y la condición, y ancla sólo en el Plan (`A:L414`; `G:L214`) | `grep -c 'propia GFE'` = 0 |

## 2. Comprobación posterior

- **Uniformidad.** Cada tema `T-N6.k.j` aparece definido en negrita una sola vez: 20 temas, 20 filas en §3.3. No queda ninguna mención de lo viejo: los `grep -c` de la tabla dan 0.
- **Agregados del documento.**
  - §11, «Preguntas abiertas». La refutación no trajo hallazgos C; la sección reúne la [C] que ya estaba (a N8) y las elevaciones K-N6.c, K-N6.d, K-N6.e y la de la imagen publicada.
  - §12, «Control de cambios» (1.0 y 1.1).
  - La última línea de N6 es `Sigue: integración (WF3) · presidencia` (`tail -n 2`).
- **Tamaño.** N6 pasó de 31.990 a 45.787 caracteres (`wc -m`).
- **Sin cómputo.** Sólo `sed`, `grep`, `ls` y `git show` / `git status` en LE.

Sigue: integración (WF3) · presidencia
