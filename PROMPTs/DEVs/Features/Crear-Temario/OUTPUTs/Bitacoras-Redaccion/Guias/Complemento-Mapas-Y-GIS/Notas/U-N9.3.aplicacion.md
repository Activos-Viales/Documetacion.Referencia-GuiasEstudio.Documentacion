Método: aplicador del capítulo (carta 019 §2.5; despacho 1150; carta 026 §3), fase 1150, tanda 2
Fecha: 2026-12-09 · Quién: aplicador de U-N9.3

# U-N9.3 · aplicación

**Caracteres (`wc -m`), antes → después:** apertura 5.420 → 5.733; T-N9.3.1 22.796 → 30.586; T-N9.3.2 32.975 → 33.521; T-N9.3.5 14.101 → 14.101; T-N9.3.3 25.997 → 35.198; T-N9.3.4 26.601 → 28.499; total 127.890 → 147.638 (+15,4 %). Nada quitado.

**Por qué más del 10 % (026, l. 12):** 14.950 son los dos lanzadores enteros (hallazgo 1; l. 1 y l. 3). El resto: hallazgo 2 (~1.700) y límites declarados.

**Alarma (026, l. 13), para la presidencia:** pasan de 30.000 T-N9.3.1, T-N9.3.2 y T-N9.3.3. En T-N9.3.1 y T-N9.3.3 el exceso es el lanzador de la parte 7: publicado `RG/`, la l. 3 deja cambiarlo por un puntero (−6.500 y −8.400). Definiciones: ≤4.

## Hallazgos

1. **Aplicado.** `correr.sh` y `paso-qgis.sh` enteros en la parte 7 de T-N9.3.1 (EJ-N9.4) y de T-N9.3.3 (EJ-N9.5); la parte 4 remite ahí.
2. **Aplicado: se decide, con «criterio de esta guía».** El formato del código y la ruta igual a su prefijo van a la base como dos `CHECK` (T-N9.3.4, parte 2, bloque 3, y ficha). Aceptan el vacío del incompleto (PostgreSQL 18, *Constraints*, abierta hoy). SIN VERIFICAR en el texto. **Pendiente de corrida (presidencia):** aplicar los dos `CHECK` sobre la base de EJ-N9.5. Probar: `RN99990050` con `RH0001` da `23514`; el tramo sin código entra; datos y alta de la aplicación pasan. En `capa-y-reglas.sql`, EJ-N5.13 (1221) los hereda. Progresivas: pendientes.
3. **Aplicado.** «da exactamente eso» → «en las modificaciones»; el alta del técnico sobre la tabla entera se declara con EJ-N9.5, paso 2 (`00000`, verificado en `SALIDA.md`); fila «Dar de alta»; cláusula 11.
4. **Aplicado en el capítulo.** La orden usa `"$HOME/pruebas-mapas.env"`, y el `*.env` del `.gitignore` se nombra como segunda barrera. **Presidencia:** el comentario de `.env.example` (`RG/`) todavía dice `../../../../`.
5. **Aplicado.** Pregunta reformulada sin «vista», como propuso la revisión; respuesta ajustada.
6. **Aplicado.** La pista remite a T-N9.3.3, parte 4, «Lo que no hace EJ-N9.5», y a [T-N5.4.2], y dice que hoy nada lo comprueba.
7. **Aplicado.** Abiertas hoy, citas literales verificadas: `/docs/18/sql-createview.html` y `/docs/18/functions-info.html` («PostgreSQL 18.7 Documentation»), y `postgis.net/docs/manual-3.7/ST_CoveredBy.html` (su índice: «PostGIS 3.7.1dev Manual»). Sale el SIN VERIFICAR de la versión.
8. **Aplicado.** «Para quién» suma el perfil A para T-N9.3.3.
9. **Aplicado.** La pista apunta a los guiones PyQGIS, al `.qgs` y a la etiqueta de la imagen en `correr.sh`.
10. **Aplicado.** El diagrama dice «no mueve la línea».
11. **Aplicado.** «una línea fuera del límite»; «no editable tal como está».
12. **Diferido, no rechazado.** `RG/…/Mapas/` sigue sin commit (`git status`: `??`). Revisión pendiente de commit: la presidencia la agrega en el «Dónde» de EJ-N9.4 y EJ-N9.5.

G4: sin cambios. Nada corrido.
