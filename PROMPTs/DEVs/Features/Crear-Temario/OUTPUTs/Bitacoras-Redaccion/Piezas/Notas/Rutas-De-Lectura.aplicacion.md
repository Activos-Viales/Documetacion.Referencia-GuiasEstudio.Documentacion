# Rutas-De-Lectura.md · aplicación (fase 1160, unidad 2)

Fecha: 2026-12-09. Sin cómputo. Los 7 hallazgos, aplicados; ninguno pide corrida.

1. **P1, aplicado.** §8 «Para quién»: sale «como la de la prueba de concepto de relevamiento vial»; queda «una aplicación de captura en campo que funciona sin señal». Ninguna otra mención a la PoC en el archivo (`grep -i 'prueba de concepto\|PoC\|relevamiento'`). Si cuenta como «nombrada» (P0) lo dice la presidencia; el texto ya no la señala.
2. **P2, aplicado.** Debajo de la tabla de §6.3, un párrafo: la fila T5 junta las dos partes (17 a 24 y 33 a 36); en 17-24 se leen U-N6.2 → U-N6.3, porque sólo piden U-N6.1 (su «Qué hay que saber antes», abierto) y su «Para quién» los pone antes de la guía 1; lo demás de la fila, después de T3 y T4. No reparto otros capítulos entre las dos partes: no hay fuente. **Para la presidencia:** la fila de errata de `ART` §4.3.3 (una sola fila T5).
3. **P2, aplicado.** §6.1: «la PPS que el Plan preveía para los primeros lectores» y la cláusula de `ART` L440 (T-24 o lo que siga a la nota *ad honorem*), con «(un trabajo sin remuneración)» para el novato y ancla `<!-- etapa 6: PM:L13-L16 -->`. Verificado en `PM` L13-L16. Responde la pregunta del escritor.
4. **P2, aplicado.** §6.5: «con lo que cada uno pide antes: el “Qué hay que saber antes” de su capítulo lo dice», y U-N8.4 suma T-N5.8.2 como algo que el recorrido esencial no lleva. Verificado en el «Qué hay que saber antes» de U-N8.2 y U-N8.4. Sin horas.
5. **P3, aplicado.** El comentario de §6.2 ya no trae la ruta de `BR/`; deja la búsqueda y suma la repetición del revisor en `PA`, `PC` y `PM`.
6. **P3, aplicado.** Las filas T3 y T6–T7 de §6.3 remiten a dos listas debajo de la tabla: un número por línea paralela (4 y 5) y, dentro, un subítem por paso, en el mismo orden. Hecho con un script sobre la fila (corte por «; » fuera de paréntesis y por « → »); el orden y los ids no cambian. El SIN VERIFICAR de T3 ahora habla de «la lista T3».
7. **P3, aplicado.** §3 paso 6: «si la guía 1 te manda a una sección de Mapas, seguí el enlace como una consulta, como en RL-5 (§7)» (`ART` L436).

**Ids:** 111, con `grep '^## <U> '`/`'^### <T> '` en `BR/Guias/*/U-*.md`: todos menos U-N13.8 (marcado «sin escribir») y H-1/H-2, fichas fuera de `U-*` (`G1/H-1.md`, `U-N6.5.md` L1308). Sin rutas de `BR/`, K-, P- ni AJ- en el archivo.

**Caracteres finales** (`wc -m`): 27.033 el archivo. Encabezado 363 · índice 559 · §1 2.561 · §2 1.217 · §3 1.896 · §4 1.044 · §5 892 · §6 15.963 · §7 627 · §8 1.601 · §9 310. Debajo de 30.000; la regla 13 no se traslada.

**Al cerrar:** `docker ps --filter name=guias-` (20:46): `guias-1328-ej-n12-12` y `guias-ci-db-1`; ninguno es de la 1160, que no levantó nada.
