| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | redactor de los bloques de unidades nuevas (carta `EXP/evidencia/031`) |
| Rige | folio 011; decisiones de la presidencia del folio 012 (1 a 4) |
| Molde | copia de `ART` 1.5 (`ART-b0.md`): §0, §5 (N1, N5, N7, N8), §6, §11 |

# Informe del redactor de bloques

## 1. Bloques escritos

En `CT/OUTPUTs/Bitacoras/Integracion-2/` [E1: `wc -m`]:

| Archivo | Caracteres | Marca de inserción |
| --- | --- | --- |
| `Bloque-N11.md` | 13.930 | `<!-- INSERTAR: N11 -->` |
| `Bloque-N12.md` | 14.973 | `<!-- INSERTAR: N12 -->` |
| `Bloque-PUENTE.md` | 9.077 | `<!-- INSERTAR: PUENTE -->` |
| `Bloque-COMPARATIVO.md` | 8.419 | `<!-- INSERTAR: COMPARATIVO -->` |
| `Filas-N5.md` | 2.662 | al final de la tabla de temas de N5 |
| `Bloque-CATALOGO.md` | 3.092 | `<!-- INSERTAR: CATALOGO -->` |
| `Bloque-FUENTES.md` | 7.077 | `<!-- INSERTAR: FUENTES -->` en §0 (parte 1) y §11 (parte 2) |

**Largo, declarado.** N8 mide 4.646 caracteres para 4 unidades y 12 temas. N11 (6 y 17) y N12 (8 y 25) lo triplican: llevan versiones fijas con fuente y fecha, y citas literales en cada tema, que son lo fiel de la fuente. No recorté. Las preguntas guía por tema de N12 quedan en su ancla (N12 §4), como hace `ART` con las demás.

**Forma.** Encabezados `####` sin número. La columna «Nivel» va como «Marca PPS» (ENM-C C-8). N11 y N12 declaran la marca de todos sus temas en el propósito («sin fuente en el Plan»). El puente usa la columna «Ruta PPS si toma C» de N8 (ENM-B §3.9). En `Filas-N5.md` la marca va al final del contenido, porque la tabla de temas de N5 tiene tres columnas.

## 2. IDs por bloque, comparados con la fuente

Ninguno estaba en `ART` 1.5 [E1: `grep -c -F` sobre `ART-b0.md`, 0 para los 18 prefijos]. En el `ART` en disco, que edita la carta 030, U-N8.0, U-N1.9, T-N1.9, T-N5.1.4, U-N11 y T-N11 aparecen sólo como citas: ninguna fila de tabla los define [E1: `grep -n -E '^\| (U-N8\.0|U-N1\.9|…)'` sin salida].

| Bloque | U | T | EJ | Comparación |
| --- | --- | --- | --- | --- |
| N11 | 6 (U-N11.1–6) | 17 | 11 propios + 5 EJ-N12 | Igual a N11 §4 y §5. T-N11.1.3 está sólo en el control de cambios (fundido en 1.1.1): no se trasladó |
| N12 | 8 (U-N12.1–8) | 25 | 25 (EJ-N12.1–24, EJ-N12.I) | Igual a N12 §4 y §5. T-N12.5.1 y T-N12.5.4, retirados en la 1.1: se nombran sólo para decir que no existen |
| PUENTE | 1 (U-N8.0) | 4 (T-N8.0.1–4) | EJ-N8.11, 8.12, 8.15 nuevos; EJ-N8.10 cambia | Igual a ENM-B §3.2 y §3.10. EJ-N8.13 y 8.14, retirados en la 1.1: no se usan |
| COMPARATIVO | 1 (U-N1.9) | 4 (T-N1.9.1–4) | EJ-N1.17, 1.18, 1.19 | Igual a ENM-A A1 |
| Filas-N5 | 0 | 2 (T-N5.1.4, T-N5.5.4) | — | Igual a ENM-A B1 y B2 |
| CATALOGO | — | — | 42: 24 existentes (23 E, 1 Er) y 18 AC | Suma de N11 §5, N12 §5, ENM-A §3.3 y ENM-B §3.10 |

Totales nuevos: 16 unidades, 52 temas y 42 ejemplos. Las cuentas de `ART` quedan para la presidencia ([CUENTA 2.0]).

## 3. Decisiones de la presidencia aplicadas

1. **Un id por carpeta de `AIX/`** (K-N11.5): N11 usa EJ-N12.8, 12.11 a 12.14. El catálogo da a cada uno su tema dueño en N11: T-N11.1.2; T-N11.2.1 y T-N11.3.2; T-N11.2.3; T-N11.3.3; T-N11.4.3. Los alias EJ-N11.3 a EJ-N11.7 no se trasladan.
2. **E8 no se adopta.** U-N12.8 queda en E1 y E2, sin «(E8 si se adopta)».
3. **Versiones (K-N11.2).** Se fija la versión de la casa y la vigente entra con una corrida. La regla está escrita en los dos bloques.
4. **EJ-N12.19 es «Er»**, en `LE@1f02f40`, en la tabla de U-N12.2 y U-N12.6 y en el catálogo.

## 4. Lo que no trasladé y por qué

- **Cambios a filas existentes**, que no son bloques nuevos y quedan para la carta 030 o la presidencia:
  - U-N5.5 pasa a «Marca PPS: opcional» (ENM-A B2);
  - T-N1.2.3 remite al dueño (A2);
  - textos de B3 a B8 sobre N5;
  - la sigla `E2G/` en §0 (B4); la definí en `Bloque-FUENTES.md` por si no la agrega otro;
  - los cambios de N7 (ENM-B §3.3);
  - los temas de N8 que cambian (§3.6);
  - el propósito y la columna K-N8.1 de N8 (§3.9);
  - la suma «1.19» y «8.15» a las filas N1 y N8 de §6, que van en el catálogo como «suma a su fila».
- **La pregunta de E8** para `ART` §10.1 (decisión 2): no hay archivo autorizado para ella. Texto sugerido: «¿Se adopta E8, consulta y registro conversacional del estado de un tramo? La propone N12 (§1.3) y ENM-C no la trató; lo decide el piloto».
- **Piezas internas:** no van voces, desacuerdos, tablas K ni hallazgos. Sí quedan rótulos K como ancla de una resolución (K-N11.1 a 11.4, K-N12.1 a 12.6), como `ART` cita K-I.4 o K-N8.1.
- **Siglas que eran sinónimos:** el ancla `P:indexes/02_PLAN-ANEXOS.md:L239` de N11 se escribe `PA:L239`, porque es el mismo archivo. `SDD-PROMPT` (N11) y `MPS` (ENM-B) son el mismo archivo: los dos rótulos van definidos juntos.
- **ID-2C** (ENM-C C-9) no es un ejemplo `EJ-…`: no va en el catálogo.

Sigue: inserción de bloques · presidencia
