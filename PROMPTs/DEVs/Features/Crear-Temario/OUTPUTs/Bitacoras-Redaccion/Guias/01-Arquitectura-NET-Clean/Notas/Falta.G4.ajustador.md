# Falta: grupo G4, ajustador (fase 1236)

Capítulos: U-N2.1, U-N2.7, U-N2.2 y U-N2.3. Script: `diffs/ajuste-G4.1236.py`, que parte del estado de la 1234 y exige el número exacto de apariciones de cada reemplazo. Diffs: `diffs/<capítulo>.1236.diff`. No toqué ningún bloque de código ni de salida (los bloques viejos siguen iguales y en orden), ningún destino de enlace ni ninguna cita «…». No toqué `RG/`.

## Por capítulo

| Capítulo | Preguntas con pista | Sin pista | Caracteres (`wc -m`) |
| --- | --- | --- | --- |
| U-N2.1 | 25 | 0 | 79.982 → 83.736 (+4,7 %) |
| U-N2.7 | 24 | 0 | 87.477 → 90.789 (+3,8 %) |
| U-N2.2 | 17 | 0 | 63.837 → 67.203 (+5,3 %) |
| U-N2.3 | 19 | 0 | 63.447 → 67.608 (+6,6 %) |

Las 17 «¿Cuándo no aplica?» ya traen la respuesta: su pista dice dónde se amplía.

**Órdenes sumadas** (copiadas de la `SALIDA.md`, con las comillas con que se escriben):
- U-N2.1: el paso 17 de EJ-N2.7 en T-N2.1.3 y en T-N2.1.5, que decían «se reproduce después» sin la orden.
- U-N2.2: en la apertura, los pasos 3, 4, 6 y 9 de EJ-N2.10, los que manda reproducir «Qué deja», más el 1 y el 8 que necesitan. Cubre «probalo con la sonda» (T-N2.2.2).
- U-N2.3: en T-N2.3.1, los pasos 9, 12, 14 y 15 de EJ-N2.8. El bloque de antes dejaba el 9 en un comentario y cortaba en el 11, y «Qué deja» pide del 4 al 15. En T-N2.3.2, cómo se prepara `tramos_script` (paso 17).
- U-N2.7: ninguna. Los pasos 3 y 4 de EJ-N2.14 ya tienen su orden en T-N2.7.1, y EJ-N2.15 tiene su corrida.

**Órdenes que faltan:** ninguna. El paso 13 de EJ-N2.8 es una edición a mano y su `diff` está en el texto. Las órdenes no las corrí: son las de la corrida registrada.

## Ajuste mecánico

- Fechas de consulta: salieron del texto 31 (10, 10, 8 y 3; también «medido en nuget.org» y las «, 2026-12-09» sueltas) y quedan una vez en «Fuentes». En las «Fuentes» que repiten una fuente del mismo capítulo, la fecha sale de la segunda vez en adelante. `ARQ` va completa en su definición (T-N2.1.1) y en las primeras «Fuentes». Después va como [`ARQ`](…), con el mismo destino y la revisión. *Indexes* y *Transactions* pasan a título corto desde la segunda vez.
- Versión y entorno: un cambio (U-N2.1, T-N2.1.4, parte 2). Lo demás está en «Precondiciones», «Dónde» o «Fuentes», o es contenido: la trampa de versiones de T-N2.2.1 y el historial de migraciones.
- «En C1 no hay diferencia»: hay 7 párrafos (U-N2.1 ×3, U-N2.2 ×2, U-N2.3 ×2) y todos siguen con lo que cambia. Se quedan.

## Siglas

- En cada «Para quién», una frase remite E1 a E7 y C1 a C5 al marco (`#mr-escenarios`, `#mr-contextos`). `ART` se explica en su primera mención (U-N2.1 y U-N2.2).
- U-N2.1: `PA:L239`, `PA:L206` ×2, `PA:L260` y `PC:L178` pasan a `<!-- etapa 6: … -->`, y el texto nombra el Plan de Trabajo de la PPS.

## Para la presidencia

1. U-N2.7, U-N2.2 y U-N2.3 citan el Plan en forma legible (21 veces, por ejemplo «anexos, L239»). No es sigla y `MR` §10 lo permite («lleva su ancla … si le sirve al lector»), así que no lo toqué. Decidí si esas líneas van también al comentario.
2. U-N2.7, T-N2.7.5: «¿Qué devuelve tu proyección para un tramo sin bacheos?» no tiene corrida en la guía (SIN VERIFICAR en la parte 4). La pista lo dice y manda a la corrida de EJ-N2.14.
3. Seis preguntas ya traen la respuesta entre paréntesis: T-N2.3.1 (la 4.ª), T-N2.3.2 (1.ª, 2.ª y 4.ª), T-N2.3.3 (1.ª) y T-N2.3.4 (2.ª). No las toqué: es texto revisado.
