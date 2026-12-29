Método: aplicador del capítulo (carta 019 §2.5), fase 1145 · 2026-12-09

# U-N2.7 · aplicación

**Hallazgos (11 aplicados, 0 rechazados, 0 pendientes de corrida):**
1. P0 · aplicado. T-N2.7.4, parte 2: «modelo y esquema sin excepción; con TPT `migrations add` respondió `Done.`; con TPC no se pidió (SIN VERIFICAR); advertencias de EF no medidas, sin registro (SIN VERIFICAR)». Puntos clave corregidos igual. Verificado: `Fallas/` sin `LogTo` y paso 6 sólo con el contexto TPT.
2. P1 · aplicado. Flecha `Modified → Unchanged` marcada «(no impreso)» y el texto dice «medido, salvo esa vuelta (SIN VERIFICAR)».
3. P1 · aplicado. `ComplexProperty` y el tipo complejo definidos en T-N2.7.4 con cita literal de *Complex Types - EF Core* (abierta hoy) y sumada a **Fuentes.** Se quitó la remisión a T-N2.1.1. **A la cohesión:** T-N2.1.1 no enseña `ComplexProperty`, aunque `ART` la nombra dueña.
4. P2 · aplicado. Apertura: la herencia la enseña [T-N1.0.2] (verificado, `U-N1.0.md:L78`); deuda sólo la clase abstracta.
5. P2 · aplicado. `NullReferenceException` de T-N2.7.5 como deducido, SIN VERIFICAR.
6. P2 · aplicado. `Cascade` anclado a *Introduction to relationships* («Find out more», cita del revisor) y SIN VERIFICAR en el caso.
7. P3 · aplicado. Cita de EF Core 11 con su antecedente («complex types and JSON columns») y «currently in development»; reabierta hoy, literal. **Fuentes.**: «consultada».
8. P3 · aplicado. «ADR de T3» → «ADR de persistencia, [U-N1.7]».
9. P3 · aplicado. Cinco filas E5 con «No aplica: fuera del compromiso;» y el motivo, remitiendo a [T-N13.6.1] como U-N2.1.
10. P3 · aplicado. Línea: la progresiva con inicio y fin es ILUSTRATIVA del anexo; el bacheo del caso es puntual, con una progresiva (`CDE` §4.4 y §5.1), la de [T-N2.7.2]; el tramo, origen y destino (§4.3).
11. P3 · aplicado. Pregunta de TPT por el efecto: sin columnas vacías y una sola tabla de lo común a la que apuntan las FK.

**Para la presidencia:** `EJ-N2.15-Anexo-Mapeos/SALIDA.md:L63` repite el exceso del H1 («`migrations add` … todo sin error ni aviso», sin corrida TPC ni registro). No es de este rol: corregirlo o correr TPC con `migrations add` y `LogTo` (pendiente de corrida, opcional).

**Caracteres finales (`wc -m`):** apertura 3.440; T-N2.7.1 16.419; T-N2.7.2 18.024; encabezado del cierre 191; T-N2.7.3 16.042; T-N2.7.4 20.090; T-N2.7.5 12.924. Total 87.130. 35 `####`, siete partes por tema intactas.
