# U-N2.7 · escritura (fase 1145, caps. 15 y 18)

**Largo (`wc -m`):** apertura 3.318; T-N2.7.1 16.408; T-N2.7.2 17.658; encabezado del cierre 196; T-N2.7.3 15.591; T-N2.7.4 18.533; T-N2.7.5 12.759. Total 84.463 (TR estimaba 12k + 18k: 2,8×, más que el 1,6–1,9 de la 1143). Pesan las salidas capturadas; sin recorte (019 §5). 35 `####`.

**Lo que `PL` no resolvió:**
1. **Guía 1 en cuatro documentos.** Los enlaces a N1 y N3 llevan `<!-- etapa 6 -->` (otro documento); los de N2, el ancla sola.
2. **M4 y los archivos de prueba.** `Bacheo.cs`, `EstadoDeBacheo.cs`, `BacheoConfiguration.cs` y `VidaDelContextoTests.cs` van completos. `SeguimientoConBaseTests.cs` (314 líneas), en extractos con su ruta.
3. **El Plan de Trabajo.** Citado en el texto con su línea (cuerpo L178, L187, L233; anexos L239, L260); no en **Fuentes.** (sólo públicas), como la 1143.
4. **Ejemplo compartido.** EJ-N2.14 se describe con sus seis campos en T-N2.7.1, y EJ-N2.15 en T-N2.7.3, donde aparece primero. Estado «AC: construido y corrido, con `SALIDA.md`», como en la 1143.
5. **El anexo de mapeos** se nombra por archivo, sin enlace: su ancla no existe todavía.

**V-NOV:**
- «¿Qué es seguir?»: se define en la primera frase de T-N2.7.2 y va al glosario con los demás términos nuevos.
- Herencia de C#: ninguna unidad la enseña; «se da por sabida», deuda del temario.
- El estado de EF frente al `Estado` del bacheo: va en un «qué no es».
- «3.25» frente a «3.250», y el código 23001 que está dentro de `DbUpdateException`: los dos se explican.

**Decisiones técnicas (se avisan):**
1. **T-N2.7.4: manda lo medido** (despacho). Con EF Core 10, TPT y TPC con objeto de valor no se rechazan al configurarlos: la consulta falla y TPC pierde la progresiva. `ART` da a entender que se rechazan, y esa errata va a la cohesión. La cita de EF Core 11 sale de la `SALIDA.md` de EJ-N2.15; no la abrí.
2. **EJ-N2.3** está en la ficha de `ART`, pero no en TR §3 (filas 15 y 18). Su dueño es el cap. 16.
3. **El conversor de `Codigo`** se enseña como límite en T-N2.7.5 y queda SIN VERIFICAR (deducido).
4. **La pregunta de QGIS** («una capa por tipo» con TPH) queda SIN VERIFICAR. La decisión va al ADR de U-N1.7, con el autor desde QGIS.
5. **La cadena** está explicada en T-N2.7.1: EJ-N2.14 es una copia de la primera parte de EJ-N2.7, y EJ-N3.3 lo une con la segunda.
6. **Fuentes abiertas el 2026-12-09** (R1: 3 páginas): *Change Tracking*, *Inheritance* e *Introduction to relationships*, citadas literal. `DependencyInjection.cs:L13` y `SER:L200` se leyeron en `LD@19fa5b9`.
7. **Las revisiones de los «Dónde»** (`883da15`, `8c59f17`) son de la rama local. Si cambian al publicar, se actualizan.

**G1/G2:** siete partes y siete escenarios por tema; ninguna pregunta contiene su término (reescritas las de TPC e `Include`). Ninguna salida predicha: van SIN VERIFICAR el `UPDATE` de la superficie, el tramo sin bacheos, el estado tras la edición, la lista contra el `Add` olvidado y QGIS. Sin repos privados ni hosts.
