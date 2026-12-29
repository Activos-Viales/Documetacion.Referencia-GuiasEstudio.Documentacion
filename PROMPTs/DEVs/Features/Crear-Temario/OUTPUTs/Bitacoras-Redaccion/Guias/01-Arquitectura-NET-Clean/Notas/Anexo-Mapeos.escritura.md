Método: mesa de escritura (carta 019 §2.3), fase 1145 · 2026-12-09 · voces V-ACA, V-EDM, V-NOV y la voz técnica de EF Core (`TR` §1 no nombra voces)

# Anexo de mapeos · escritura

**Caracteres (`wc -m`):** apertura 2.244; tabla 4.124; notas 2.798; ejemplo, lista y fuentes 3.140; total 12.306.

**Lo que `PL` no resolvió:**
1. **La forma del anexo.** `PL` 0.4 sólo trae la regla de §7: «el anexo no enseña» (`TR` §10, PL 5). Así que no lleva las siete partes. Lleva ancla propia (`anexo-mapeos`), cabecera, apertura corta, tabla, notas, el ejemplo, la lista «para sumar una fila» y las fuentes. Va con `##`; el nivel lo fija la etapa 6.
2. **Enlaces.** Es un documento aparte (`ART` §6): todos llevan `<!-- etapa 6 -->`.
3. **Frontmatter.** ¿Propio? Abierto. Para `sdk_validado`: SDK 10.0.403; `postgis/postgis:18-3.7` (digest en el texto); EF Core 10.0.12 con Npgsql 10.0.3 y 10.0.16 con 10.0.4; `dotnet-ef` 10.0.12.
4. **Nombre del archivo.** Rige el despacho (`Anexo-Mapeos.md`); `ART` §6 y `TR` §5 dicen `Anexo-Mapeos-EF-Core.md`: a la cohesión.

**V-NOV marcó:**
- 23505 y 23503: se explican una vez, con lo que dijo la corrida.
- Términos técnicos y «(L242)»: lo explica «Cómo se lee»; los términos, en el dueño.
- Filtro y proyección en una tabla de mapeos: nota 5. Fila 13, dueño en la parte 3: se dice.

**Decisiones técnicas (se avisan):**
1. **«Configuración» = código compilado de EJ-N2.15**, no el de `ART`: cambian las filas 1 (`HasForeignKey`), 2, 5, 10 y 11.
2. **«Qué queda en la base» es lo medido,** con su línea de `SALIDA.md` (`8c59f17`). Saqué las tres citas de Microsoft de la tabla de `ART` (enseñaban); las URL quedan en fuentes con la fecha de `ART`, sin reabrir.
3. **Se resuelven los dos SIN VERIFICAR** de `ART` y de `TR` §9: el índice único en el uno a uno (23505) y los nombres `Progresiva_InicioKm` y `Progresiva_FinKm`. Lo segundo, como dato de la fila, no como regla.
4. **T-N2.7.4: errata de `ART` para la cohesión.** Lo medido: con TPT o TPC y `ComplexProperty`, la 10 configura, migra y guarda sin aviso; TPT falla al consultar y TPC pierde la progresiva. Va en la nota 2.
5. **Cita de EF Core 11:** la abrí el 2026-12-09 y es literal. La página dice que EF 11 está «currently in development»; no lo trasladé.
6. **Órdenes:** sólo las que corrieron, con `--no-build` como en `SALIDA.md`. `filas 5 6 7` del `README.md` no se corrió, así que no va.
7. **Lo que no muestra** (fila 1, la cascada; fila 11, el SRID 0) va en la nota 4, sin afirmarlo.
8. **`SER:L200`**, por ruta en Lab-Documentos, público (`VIS`), `82b2fe1`.

**G1 y G2 (propia, no aprueba):** los ids son los de `ART`; EJ-N2.15 tiene `SALIDA.md`; las versiones están fijas, con `Directory.Packages.props:L19-L22`; no hay hosts ni datos reales; el SRID es ILUSTRATIVO (P-11). La parte 3 y las siete filas no aplican, por la forma del punto 1.
