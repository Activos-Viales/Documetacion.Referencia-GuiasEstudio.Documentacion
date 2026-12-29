Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:2x-03:00 (lanzada a las 11:3x)
Quién: presidencia de la mesa

# Carta — lo que le falta a la guía 1 según la mesa del largo (fase 1236)

**Qué es.** La mesa del largo (1235) concluyó que el largo de la guía 1 es lo necesario. Con el criterio de quien pidió («mantener la calidad del material teorico y practico»), lo que la guía necesita es sumar, no podar. La carta 026 §2 lo fija. Esta fase lo hace en los 39 archivos, después de las costuras de corrección (1234).

- `G1` = `BR/Guias/01-Arquitectura-NET-Clean/`.
- Las notas de la mesa están en `G1/Notas/Largo.*.md`. Leé `Largo.mesa.md` y `Largo.refutacion.md` §1: lo que la refutación sostuvo **no se quita**.
- Los grupos son los mismos doce de la 1234 (`EXP2/evidencia/019-despachos/despacho-1234.md`).

## 1. Lo que se hace, por capítulo

1. **El ajuste mecánico** (carta 026 §2.1), con un script propio y el `diff` de cada capítulo guardado en `G1/Notas/diffs/<capítulo>.1236.diff`:
   - **las fuentes:** la cita completa va la primera vez del capítulo; después, la sigla. La fecha de consulta va una sola vez, en «Fuentes». Una URL que es el destino de un enlace `[texto](url)` no se toca: el lector no la ve (`Largo.refutacion.md` §1);
   - **la versión y el entorno:** completos la primera vez del capítulo; después, la forma corta («Las de EJ-N4.1; puerto 5082»). Lo que está en «Precondiciones», «Dónde» o «Fuentes», donde `PL` lo pide, se queda;
   - **la fórmula «En C1 no hay diferencia»:** sale cuando el párrafo no dice otra cosa. Si dice qué cambia, queda.

   **Los bloques de código y las salidas no se tocan:** son iguales a `RG/` (G2).
2. **Las pistas** (carta 026 §2.2): cada pregunta guía de la parte 5 lleva debajo una pista de una o dos líneas con el ancla de dónde está la respuesta: la parte, el concepto o el ejemplo (`[T-N1.4.2, parte 2](#…)`). **No se da la respuesta.** Si la respuesta no está en la guía, la pista lo dice («se responde con la corrida de EJ-…») y se anota para la presidencia.
3. **Las órdenes que faltan** (§2.3): donde el texto manda reproducir un paso, el paso trae su orden, copiada de la `SALIDA.md` del ejemplo, como la correría el lector. El primer caso es U-N2.5, pasos 3, 7 y 8. Si no hay orden en la `SALIDA.md`, se anota para la presidencia y no se inventa.
4. **Las siglas internas** (§2.5): E1 a E7, C1 a C5, `PC:` y `ART` se explican la primera vez del capítulo, o se remiten por id al marco (`MR`). Ninguna ancla de la bitácora (`PC:L…`, `ART` L…) queda fuera de un comentario `<!-- etapa 6 -->`.

Cada capítulo se mide antes y después (`wc -m`).

## 2. Los roles, por grupo

1. **Ajustador** (sin cómputo). Hace §1 en los capítulos de su grupo. Escribe `G1/Notas/Falta.<grupo>.ajustador.md`, de 3.500 caracteres como máximo, con:
   - por capítulo, las preguntas con pista y las que no la tienen;
   - las órdenes sumadas y las que faltan;
   - los caracteres antes y después.
2. **Revisor ligero** (sin cómputo). Comprueba:
   - que los diffs no rompieron un enlace, una cita literal ni un bloque de código;
   - que cada pregunta guía tenga su pista y que la pista no dé la respuesta;
   - que cada paso que se manda reproducir tenga su orden;
   - que no queden siglas internas sin explicar.

   Corrige lo que sea de forma. Escribe `G1/Notas/Falta.<grupo>.revision.md`, de 2.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

Cada rol termina con un texto de 3 líneas como máximo. Nadie toca `RG/`.
