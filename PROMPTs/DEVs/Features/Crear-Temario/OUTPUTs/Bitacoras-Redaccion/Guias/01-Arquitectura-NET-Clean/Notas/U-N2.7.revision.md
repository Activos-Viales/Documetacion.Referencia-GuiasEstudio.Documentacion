Método: mesa de revisión (carta 019 §2.4), fase 1145 · 2026-12-09 · voces: revisor EF Core que no escribió, V-EDL, V-NOV

# U-N2.7 · revisión

**Cotejo.** Contrasté con los archivos los siguientes bloques: `Bacheo.cs`, `EstadoDeBacheo.cs`, `BacheoConfiguration.cs` y `VidaDelContextoTests.cs` (con `diff`: iguales), y las salidas transcritas (alta, edición, baja, `Add` olvidado, 23001, `Include`, proyección y navegación nula), que coinciden con `EJ-N2.14/SALIDA.md`, paso 4. También coinciden las filas 1, 5, 6 y 7 y la falla con `EJ-N2.15/SALIDA.md`. Las revisiones (`883da15`, `8c59f17`) salen de `git log`. `DependencyInjection.cs:L13` y `SER:L200` están en `19fa5b9`, y Lab-Documentos es público (`VIS:L10`). Las anclas del Plan (`PC` L178, L187 y L233; `PA` L239 y L260) dicen lo citado. Abrí hoy *Inheritance*, *Introduction to relationships* y *What's New in EF Core 11*, y las citas son literales. No hay hosts, fuentes privadas ni datos reales. G1 se cumple: siete partes, siete escenarios y preguntas sin el término.

## Hallazgos

1. **P0 · salida predicha** · L820 y L979. Se dice que con TPT o TPC «`dotnet ef migrations add` genera la migración, todo sin error ni aviso» y que los dos «migran sin aviso». El paso 6 sólo corrió `FallaTptConObjetoDeValorContext` (`EJ-N2.15/SALIDA.md:L1188`). Con TPC la migración nunca se generó. Además, `Fallas/` no tiene `LogTo`, así que las advertencias de EF no están medidas. **Dirección:** decir «con TPT, `migrations add` respondió `Done.`; con TPC no se probó (SIN VERIFICAR); no lanzó excepciones», sin «ni aviso». La otra salida es dejarlo pendiente de corrida (TPC con `migrations add` y con log). L956 ya lo dice bien.
2. **P1 · diagrama presentado como medido** · L259 y L264. El diagrama incluye `Modified --> Unchanged` y se presenta como «el recorrido medido en EJ-N2.14», pero la tabla de L496 dice que ese estado no se imprimió (SIN VERIFICAR). **Dirección:** marcar esa flecha como regla de Microsoft no impresa, o escribir «medido, salvo Modified → Unchanged».
3. **P1 · remisión rota** · L820 y L881. Dice que `ComplexProperty` «se enseña en [T-N2.1.1]», pero T-N2.1.1 enseña sólo el conversor de un objeto de valor de una columna (`U-N2.1.md:L342-L346`, L565), aunque `ART:L767` lo nombra dueño. El novel se encuentra `ComplexProperty` por primera vez en el código de la fila 5. **Dirección:** definirlo aquí en una o dos frases, como término de apoyo, con ancla o SIN VERIFICAR, y mandar el hueco de T-N2.1.1 a la cohesión.
4. **P2 · prerrequisito mal declarado** · L15 y L762. La apertura dice que ninguna unidad de U-N1.1 a U-N1.5 usa herencia y que queda como deuda. Pero T-N1.0.2 la enseña (`DomainException : Exception`, `U-N1.0.md:L156-L158`), y T-N2.1.1 hereda de `DbContext`. **Dirección:** remitir a [T-N1.0.2] y declarar como deuda sólo la clase abstracta.
5. **P2 · resultado sin corrida** · L1147. «Usar `bacheo.Tramo.Codigo` en el primer momento sería un `NullReferenceException`» se presenta como hecho, y no se corrió. **Dirección:** agregar SIN VERIFICAR o «(deducido: `Tramo` es `null`)».
6. **P2 · afirmación sin ancla** · L575. «Con `Cascade`, borra también los bacheos» no está medido: la `SALIDA.md` de EJ-N2.15 dice que la fila 1 no prueba el borrado en cascada (L71). **Dirección:** anclarlo a *Introduction to relationships*, «Find out more», donde *Cascade deletes* es «how related entities can be automatically deleted when SaveChanges or SaveChangesAsync is called» (consultada el 2026-12-09), o marcarlo SIN VERIFICAR.
7. **P3 · cita sin antecedente** · L820. Fuera de contexto, «these features» no dice cuáles son. La página dice «complex types and JSON columns» y que EF Core 11 «is currently in development». La mesa de escritura no la abrió (escritura, decisión 1); la abrí yo hoy y la cita es literal. **Dirección:** nombrar el antecedente y aclarar que EF Core 11 está en desarrollo.
8. **P3 · V-NOV** · L756. El novel no sabe qué es «el ADR de T3»: T3 es un tramo del Plan (`ART:L452`). **Dirección:** escribir «el ADR de persistencia ([U-N1.7])».
9. **P3 · forma de la parte 3** · L64, L274, L597, L836 y L1050. Las filas E5 dicen «Fuera del compromiso» con «—». PL §5.2 pide «No aplica:» y el motivo. **Dirección:** «E5 · No aplica: fuera del compromiso (…)».
10. **P3 · V-NOV, nombres** · L772, L820 y L848. En EJ-N2.15 la progresiva es «inicio y fin», y el bacheo tiene dos progresivas. En el caso, el tramo tiene origen y destino (`CDE` §4.3), y el bacheo, que es puntual, tiene una sola (§4.4 y §5.1). **Dirección:** una línea que diga que esos nombres son ILUSTRATIVOS del anexo y que el bacheo del caso es el de [T-N2.7.2].
11. **P3 · G4** · L796. La pregunta de TPT («lo propio de cada tipo en otra [tabla]») repite el nombre «tabla por tipo»: cumple la letra, pero discrimina poco. **Dirección:** preguntar por el efecto («sin columnas vacías y con una clave que proteja lo común»).

## G4 (lectura crítica, umbral PROPUESTA, PP-2: no aprueba ni rechaza)

Las preguntas de T-N2.7.1, T-N2.7.2, T-N2.7.3 y T-N2.7.5 llevan al concepto oculto, y el «qué no es» corta al vecino que un novel diría: el repositorio, la confirmación, la regla del dominio, `AsNoTracking`. La de T-N2.7.4 admite «seis tablas», y la respuesta lo absorbe («o sin jerarquía»). Para TPT, ver H11. La pregunta de TPC se identifica por el efecto, y está bien.

## Lo que revisé y está bien

- Honestidad de la evidencia: el mensaje de la validación del contenedor sin capturar (L146), el `Unchanged` sin imprimir (L496) y el `LEFT JOIN` con cero bacheos (L1128) están declarados.
- T-N2.7.4 respeta lo medido en la 1202, como manda el despacho, y lleva el contraste con QGIS al ADR de U-N1.7 sin decidirlo.
- El límite del conversor de `Codigo` va como SIN VERIFICAR (L1149), como pide H12.
