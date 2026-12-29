| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-08 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — inserción de los bloques y cuentas de la versión 2.0

## Índice

1. [Qué se insertó](#1-qué-se-insertó)
2. [Cuentas](#2-cuentas)
3. [Verificaciones](#3-verificaciones)

## 1. Qué se insertó

Lo hizo la presidencia con `scratchpad/b1_insertar_bloques.py` el 2026-12-08, entre las 02:00 y las 02:04, sobre `ART` tal como lo dejó el integrador de estructura (carta 030). Antes corrió sobre una copia: el resultado sobre `ART` es idéntico al de la prueba (`cmp`).

| Bloque (carta 031) | Dónde quedó | Líneas |
| --- | --- | --- |
| `Bloque-COMPARATIVO.md` | §5.1.1, «U-N1.9 — Del esquema vista, servicio y DAL a Clean», al abrir la guía 1 | 31 |
| `Bloque-N11.md` | §5.4.1 | 40 |
| `Bloque-PUENTE.md` | §5.5.1, «U-N8.0 — Del mapa-simple al SDD», al abrir la guía 5 | 39 |
| `Bloque-N12.md` | §5.6.1 | 52 |
| `Filas-N5.md` | Al final de la tabla de temas de N5 (§5.2.1): T-N5.1.4 y T-N5.5.4 | 2 filas |
| `Bloque-CATALOGO.md` | §6: filas N11 y N12 debajo de la fila N9; la lista A CONSTRUIR suma EJ-N11.9 a 11.16 y EJ-N12.20 a 12.24 y 12.I | 2 filas y 1 línea |
| `Bloque-FUENTES.md`, parte 1 | Al final de la tabla de siglas de §0 | 16 filas |
| `Bloque-FUENTES.md`, parte 2 | Al final de la tabla de fuentes de §11 | 10 filas |

Lo que no se insertó, y por qué:
- **Las filas de N1 y N8 «suma a su fila» del catálogo.** El integrador ya había sumado 1.19 y 8.15 a esas filas.
- **Cinco siglas de la parte 1** (`DEV`, `ENM-A/B/C`, `RG/`, `MS` y `CURSO`), porque el integrador ya las había definido en §0.
- **Dos filas de la parte 2** (`DEV` y `N11`/`N12`), porque el integrador ya puso las suyas en §11.
- **Dos definiciones dobles que quedaban:**
  - `E2G/`, en la fila `PAN`;
  - `MEM`, en la fila `CC-EXT`.

  Se corrigieron a mano para que cada sigla tenga una sola definición: las dos filas remiten a la definición de más arriba.

## 2. Cuentas

Se calcularon con `grep` y `python3` sobre las filas de §5 y §6 de `ART`, ya insertado. Reemplazan las 26 marcas «[CUENTA 2.0]», repartidas en 19 líneas (`grep -c` cuenta líneas; `grep -o | wc -l` da 26).

| Concepto | Valor | Cómo |
| --- | --- | --- |
| Unidades | 76 | Filas `| U-N…` de §5. Por núcleo: N1 10, N2 6, N3 7, N4 8, N5 8, N6 6, N7 7, N8 5, N9 5, N11 6, N12 8 |
| Unidades por guía | 1: 31 · 2: 8 · 3: 7 · 4: 6 · 5: 5 · 6: 8 · complementos: 6 y 5 | Suma por núcleo dueño (§4.1.1) |
| Temas | 243 | Filas `| T-N…` de §5. Son 191 de la 1.5 más 52 nuevos (N11 17, N12 25, U-N1.9 4, U-N8.0 4 y N5 2) |
| Faltas de los temas nuevos | 2 «sin pregunta propia»; 3 sin negación en su contenido (T-N11.6.1, T-N11.6.3 y T-N12.6.2) | `grep` sobre las 52 filas nuevas |
| Ejemplos | 168: 64 E, 19 E\*, 4 Er, 1 Ext y 80 A CONSTRUIR | 126 de la 1.5 más los 42 de `Bloque-CATALOGO.md` (23 E, 1 Er y 18 A CONSTRUIR). EJ-N5.15 salió en la aplicación de ENM-A (H-ENM-A.11) |
| Existentes con ruta local | 83 (E y E\*); 5 sin ruta local (4 Er y 1 Ext) | Suma de la fila anterior |

## 3. Verificaciones

- **Sobre el resultado** (`grep` y `sort | uniq -d`):
  - no queda ninguna marca `INSERTAR` ni «[CUENTA 2.0]»;
  - los bloques de código cierran (12 cercos);
  - no hay encabezados duplicados;
  - no hay ids de fila U o T duplicados en §5.
- **El guion de inserción** comprobó que:
  - ninguna línea de un bloque falta en `ART`;
  - ningún id U, T o EJ de antes de la inserción desaparece.
- **Copia del estado** que reciben el crítico y el refutador de la 2.0: `scratchpad/ART-2.0-pre-critica.md`, con 225.883 caracteres.

**Lo que no verifica esta constancia:** la clase de los ejemplos de `AIX/` (N12 los da como E; N11 1.0 los daba como «sin salida registrada»), la fidelidad de los bloques a su fuente y la coherencia del texto. Eso es del crítico y del refutador.

Sigue: crítica y refutación de la 2.0 (WF4b-2) · crítico y refutador
