Método: mesa de escritura (carta 019 §2.3; despacho 1153, tramo 2)
Fecha-hora: 2026-12-09T17:1x-03:00

# U-N8.3 · escritura

**Largo (`wc -m`).** Apertura 3.363; T-N8.3.1 18.115; T-N8.3.2 13.913; T-N8.3.4 17.545; T-N8.3.3 18.044; capítulo 70.980. Las cuatro, dentro de 11.000-26.000 (carta 026 §3.13), con 3, 2, 3 y 2 definiciones. `Plantillas/Plantilla-Plan.md` 13.351; `Plantilla-Tasks.md` 17.692.

**Partí de** `Cadena-2.ejecucion.md` y las `SALIDA.md` de EJ-N8.8 y EJ-N8.9; no corrí nada. Las 21 citas en bloque se cotejaron línea por línea contra `SALIDA.md`, `tasks.md`, `plan.md`, `api.md` y `analyze-1.md`: todas están, salvo la de abajo (d. 2). Las del clon `SK` `v1.4.9` (`37ab63b`), por línea.

**Lo que `PL` no resolvió.**
- Plantillas: `TR5` §5 las pone en `RG/Guias/05-…/`; el despacho, en `BR/…/Plantillas/`. Escribí en `Plantillas/`; el texto cita la ruta de `RG/`, como U-N8.2.
- «Cómo se lee» en la apertura (orden SK-5/SK-7 frente a la lectura, `TR5` §2) y el mermaid no están en `PL` §4.
- E2 en la parte 3 de las cuatro: no hay corrida de E2 en este tramo; la fila dice qué aportaría y que no se corrió.

**V-NOV.** Marcó `[P]`, TDD, «espacio de nombres que tapa» (CS0234) y «sin interfaz interactiva» en las consignas: quedaron explicados en el texto. Dejé sin glosa «interactividad global» y «fijaciones»: están dentro de citas literales.

**Decisiones técnicas (se avisan).**
1. **Plantillas (d. 9):** cada bloque copia la plantilla de `v1.4.9` byte a byte (`diff` vacío), con los marcadores `__SPECKIT_COMMAND_*__` y su explicación (`specify init` los cambia: 7 líneas en plan, 1 en tasks, comparadas con la copia de EJ-N8.8). Cerco `~~~`, porque traen bloques con acentos graves. MIT entera al pie, también con `diff` vacío.
2. **Regla 11:** la orden `grep … | sort -u | wc -l` de T-N8.3.2 (24 criterios en `tasks.md`) la corrí yo sobre EJ-N8.8; no está en su `SALIDA.md`. Propongo sumarla allí.
3. **Identidad (T-N8.3.1):** el contraste `PC:L232` frente a R-11 es mío; la constitución no nombra el sistema de identidad (`grep -i identity`: 0).
4. **Ausencia (carta 019 §6):** «implement sin escribir» se buscó sólo en `implement.md` y `agentic-sdd.md` («dry run», «read-only», «preview», «without writing»); el texto lo acota a esas fuentes.
5. **Analyze 2:** los cuatro hallazgos graves salen de `SALIDA.md` §8; no releí `analyze-2.md` entero.
6. **Fuera del texto (regla 8):** relojes, turnos, el envoltorio de `dotnet` y la 2.ª vuelta de clarify en detalle (una línea y remisión).

**SIN VERIFICAR en el texto:** que la constitución sola alcance para las tareas de prueba (T-N8.3.2).

**No leí** `DET` ni `N`: la fila de `TR5` no nombra secciones.

**Para la cohesión.** Los enlaces a `t-n8-4-1`, `t-n8-4-3` y `t-n8-4-4` esperan U-N8.4; `t-n5-8-2`, a la guía 2.
