Método: aplicador del capítulo (carta 019 §2.5), fase 1145 · 2026-12-09

# U-N2.9 · aplicación

**Hallazgos (12 aplicados, 0 rechazados, 0 pendientes de corrida).** Citas nuevas abiertas hoy y literales.
1. P1 · aplicado. T-N2.9.3: la fila 3 cubre sólo a quien escribe por `CALL`; a QGIS lo alcanzan las restricciones (índice único, mismo 23505); restricciones o disparadores, al capítulo de QGIS (`CDE` §8). Corregidos E3, la pregunta, el criterio y la plantilla.
2. P2 · aplicado. E3 de T-N2.9.2: otra fila no espera, la misma sí, con cita de *Transaction Isolation* §13.2.1; «el ejemplo no lo corre». Sumada a **Fuentes.**
3. P2 · aplicado. Dependencia doble (`Npgsql` y `Infrastructure.Dao`), el puerto omitido a propósito; L84 remite a T-N2.9.2.
4. P2 · aplicado. «Siempre que no confirme por dentro, como éste», con cita de *Transaction Management*; también en la parte 4.
5. P2 · aplicado. ILUSTRATIVA → «forma propia del ejemplo» (tabla, fila 3, parte 4); queda el SIN VERIFICAR.
6. P2 · aplicado. Vecinos: la unidad de trabajo (T-N2.9.2, 1.ª); B-2 (2.ª); el ADR de U-N1.7 (fila 3); la transacción explícita de T-N2.1.3 (C-1).
7. P2 · aplicado, opción doble: guía de lectura de PL/pgSQL (5 viñetas, 5 páginas oficiales con cita) y el procedimiento pasa a código que se lee, no que se escribe.
8. P3 · aplicado. B-1 muestra las tres líneas (con `ObtenerAsync`); B-2, la que cambia y la igual.
9. P3 · aplicado. *Autocommit* anclado en `psql`, variable `AUTOCOMMIT`; C-1 con la cita *WhenNeeded* de `MS-TX`.
10. P3 · aplicado. Omisión del `SELECT` inicial declarada para C y C-1; nivel de aislamiento explicado con cita (§13.2.1). **Deuda del temario:** ninguna unidad enseña los niveles de aislamiento.
11. P3 · aplicado. Filas E1→E7 en las tres partes 3; el bloque de EF compartido pasa a la parte 7 («Para seguir»); «asienta» → «confirma».
12. P3 · aplicado en la guía: «correlo», «directivas using».

**Para la presidencia:**
- `RG/…/EJ-N2.17…/Application/AltasConDao.cs:L11` dice «las usings»; la guía ya dice «las directivas using». Corregirlo en `RG/` (comentario, sin corrida) para que coincidan.
- Revisión de EJ-N2.17 SIN FIJAR en las tres secciones.
- `VIS` no tiene el repo de `ART`/`PLAN`, medido público por la revisión; no es de este rol.
- Ancla `u-n2-5`: confirmarla en la cohesión.

**Caracteres finales (`wc -m`):** apertura 7.199; T-N2.9.1 16.554; T-N2.9.2 16.372; T-N2.9.3 22.237. Total 62.362. 21 `####`, siete partes por tema intactas.
