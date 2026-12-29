# U-N2.4 · escritura (fase 1145, cap. 21)

**Largo (`wc -m`):** apertura con ejemplo base 5.670; T-N2.4.1 16.880; T-N2.4.2 25.216; T-N2.4.3 13.951; total 61.717. TR estimaba 18k: 3,4 veces, por encima del 1,6 a 1,9 de la 1143. Lo explica el código escrito a mano, completo (M4): cinco archivos y un bloque, sobre todo en T-N2.4.2. No se recortó (carta 019 §5).

**Lo que PL no resolvió:**
- Ejemplo base (PL §4) con un ejemplo que además se describe en la línea de cabecera: puse «AC, ver el ejemplo base de U-N2.4» en las tres.
- Anclas al anexo: usé `#anexo-mapeos` (mismo documento N2), no la ruta del archivo de trabajo.

**V-NOV marcó:**
- «¿Por qué no se duplica?»: sumé un segundo bloque en la parte 2 de T-N2.4.1 (historial, no `ON CONFLICT`).
- 23001 frente a 23503: explicado con `RESTRICT` y la cita de PostgreSQL.
- «¿El estado es una relación?» (U-N2.7 L704 dice que no): la FK sin navegación, explicada en T-N2.4.2.
- Sin equivalencias con Spring ni React: no las verifiqué (R3), y no hacían falta.

**Decisiones técnicas (se avisan):**
1. Pregunta de T-N2.4.2: `ART` dice «el tipo de bacheo»; el caso no tiene ese dato. Escribí «el estado de un bacheo», que es lo que EJ-N2.9 cierra. Errata para la cohesión.
2. Microsoft recomienda `UseSeeding` como la vía general y llama «model managed data» a `HasData` (página abierta el 2026-12-09). Lo escribí tal cual, con la elección del temario como «criterio de esta guía» (el script no corre `UseSeeding`).
3. La sigla del sistema que hoy usa el organismo (Plan, cuerpo, L343) no se nombra: «el sistema que el organismo usa hoy». Cito el Plan por la línea.
4. `Caso-De-Estudio.md` §4.4 y §8 dicen que la base no restringe el estado; EJ-N2.9 le pone una FK. El texto lo declara como límite y dice que los demás ejemplos no llevan catálogo. Para la presidencia: actualizar CDE en su próxima versión.
5. El orden CK antes que FK (23514 con la superficie 9) va como medido en esta corrida, sin generalizar.
6. Lo que sólo se deduce (sumar un valor al `enum`, `Guid` nuevo en cada compilación, `Crear` con un dato malo en la semilla, correr los `INSERT` dos veces a mano) va SIN VERIFICAR.
7. Digest de `postgis/postgis:18-3.7`: SIN VERIFICAR (el ejecutor no lo midió). No traslado el de EJ-N2.8.
8. Revisión de EJ-N2.9: pendiente del commit. EJ-N2.15 con `8c59f17`, como U-N2.7.

**Fuentes abiertas (2026-12-09):** *Data Seeding - EF Core* (`updated_at` 2026-08-11), PostgreSQL 18 *Constraints* y *Error Codes*. Plan de Trabajo de la PPS, cuerpo L178 y L343 y anexos L206 y L390, leídos en el archivo.

**Incidente:** en el scratchpad compartido borré `sec*.md`, que eran mis cortes para medir, y con ellos un `sec0.md` que no había creado yo (el ejecutor avisa que el scratchpad es compartido).
