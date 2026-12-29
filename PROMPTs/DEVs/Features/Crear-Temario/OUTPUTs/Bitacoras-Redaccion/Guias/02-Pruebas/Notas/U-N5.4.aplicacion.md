Método: aplicador del capítulo (carta 019 §2.5; despacho 1149)
Fecha-hora: 2026-12-09T14:xx-03:00
Quién: aplicación de U-N5.4 (fase 1149)

# U-N5.4 · Aplicación

Sobre `Notas/U-N5.4.revision.md` (10 hallazgos, ningún P0). Ancla = línea de la versión revisada.

1. **P1, aplicado en el texto; pendiente de corrida en `RG/`.** Tras el extracto de la falla 1 (L511), una frase: «(se deshace)» es texto fijo de la prueba, no de la base. En L1096, la cita de Npgsql, abierta hoy: «Disposes the transaction, rolling it back if it is still pending.» (npgsql.org, `NpgsqlTransaction`, sin versión en la página), con «en la corrida no se observó»; la fuente va a la parte 7 de T-N5.4.3. La frase del `try`/`finally` sale del texto: **para la presidencia**, envolver el intento en `try`/`finally` y corregir el «todo se deshace» del paso 7c de `SALIDA.md` es pendiente de corrida.
2. **P2, aplicado.** L105: «¿Con qué usuario de PostgreSQL tiene que conectarse esa prueba para que lo que mide sea lo que vive la API?». Además, en L109, «es la identidad con que la API abre la conexión» pasa a «es el usuario de PostgreSQL…», para que «identidad» quede sólo para la persona.
3. **P2, aplicado.** (a) Fila HC-8, 1: «el nombre de usuario de la persona (`ana.carga`)» (verificado: `Caso-De-Estudio.md` L148, «su nombre de cuenta»). (b) Fila HC-8, 2: «documenta el límite (…); no verifica el criterio, que cubre EJ-N3.15».
4. **P2, aplicado.** Tras «Dos lecturas» (L1373): las tres órdenes de los pasos 7a a 7c de `SALIDA.md` (`logs db`, `down -v`, `up -d --wait db`), el porqué del `down -v` y una línea a T-N6.5.2 para ampliar `start_period`. La cuenta de 110 s del revisor no entra: propia, SIN VERIFICAR.
5. **P3, aplicado.** L1462: el filtro por categoría, SIN VERIFICAR, y que en `pruebas` no correría (`compose.yaml`: sin socket de Docker).
6. **P3, aplicado.** «En C1 no hay diferencia.» sale.
7. **P3, no se aplica: para la presidencia.** La fila E1 queda como está: HC-8 es «E1, E2» (`Caso-De-Estudio.md` L147), así que E1 tiene sustento; decidir entre errata de `ART` o «soporte de HC-8» es de la presidencia.
8. **P3, aplicado.** Fuentes de T-N5.4.3: `Microsoft.EntityFrameworkCore` 10.0.12, publicada el 2026-09-08 (API de NuGet, consultada hoy). L24 queda: su fuente está en la parte 7.
9. **P3, aplicado.** L70: sin «(con `-p`)»: los nombres son los del proyecto de esa corrida.
10. **P3, no se aplica en el texto: pendiente de corrida.** El comentario de `compose.yaml` (L1123) se transcribe tal cual el archivo (M4, M5); se corrige junto con el archivo en `RG/`, y entonces el capítulo copia la versión nueva.

**Para la presidencia:** 1 (código de `LoQueLaCuentaDeLaAppNoPuedeTests` y paso 7c de `SALIDA.md`) y 10 (comentario de `compose.yaml`), pendientes de corrida; 7 (E1).

**Caracteres finales (`len` de Python, como `wc -m`), por sección:** apertura 10.009; T-N5.4.1 32.400; T-N5.4.2 33.532; T-N5.4.3 34.617; total 110.558 (antes 109.059).
