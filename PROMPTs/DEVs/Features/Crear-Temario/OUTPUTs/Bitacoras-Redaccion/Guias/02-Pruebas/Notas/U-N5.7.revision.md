Método: mesa de revisión (carta 019 §2.4; despacho 1149; carta 026 §3)
Fecha-hora: 2026-12-09T13:1x-03:00
Quién: revisión de U-N5.7 (fase 1149). Voces: V-QA (no escribió), V-EDL, V-NOV

# U-N5.7 · Revisión

**Contraste.** Los 9 bloques que el texto da como archivos de EJ-N5.10 coinciden con los del ejemplo (`diff`, 9 de 9). Todas las salidas pegadas de EJ-N5.10, EJ-N5.14 y EJ-N1.11 salen línea por línea de su `SALIDA.md` o del informe. Las citas de `TPL` (L30-L301), `TCS` L36, `SRS` L155, L157 y L519-L524 y `Test-Guide` L53-L54, en `82b2fe1`, son literales. También lo son el ADR 0003 L12 y `ArquitecturaTests.cs` en `1f02f40`, el Plan (FPT L623-L631, L754-L765 y L1801; PG L70) y `NNG-101`, que bajé con `curl` el 2026-12-09: las cuatro citas están en la página. `VIS`: `LD/` y `LE/` son públicos, y el Plan se cita con el criterio de la carta 019 §5. Profile y `PL` §9: G1 y G2 se cumplen, salvo lo que sigue. **Sin P0.**

**Antes (`wc -m`):** apertura 4.632 · T-N5.7.1 19.491 · T-N5.7.2 57.731 · T-N5.7.3 23.897. Los hallazgos suman menos del 2 %.

## Hallazgos

**H1 · P1 · L345-L346, L374-L376, frente a L300 y L307.** El guion dice que hoy la sesión se hace en dos paneles: el bacheo va en `RN99990020` (de 0 a 12,5) sobre la base de EJ-N4.11, y «se anota así en `sesiones.psv`». Pero las filas ILUSTRATIVAS cuentan otra sesión, la del panel único: la ayuda dice «el tramo es el que acabás de cargar», DEF-002 habla del «tramo recién cargado» y DEF-003 da el «km 35 del tramo de 20 a 31,5». Con el guion, DEF-003 no se puede repetir. *Dirección:* sin volver a correr, en los comentarios `#` de los dos `.psv`, que la herramienta saltea (`Archivos.cs`:L8), decir que estas filas imaginan el panel integrado, y anotar en `sesiones.psv` cómo se marca la sesión en dos partes. Si se cambian las filas, la corrida queda **pendiente**.

**H2 · P2 · L324 frente a L248.** El §5 del guion define la «prueba exploratoria del plan» como la de quien «busca fallas sin consigna fija». La parte 2 y la pista de L171 usan la del Plan, citada literal de PG:L70: un programa mínimo, en una rama que no se integra. *Dirección:* alinear el §5 con la parte 2. El guion de `RG/` no lo lee la herramienta, así que no hace falta otra corrida.

**H3 · P2 · L340.** «las tres de Guion-De-Usabilidad.md, §5»: los tres resultados están en el §3 (L309-L311). Lo mismo pasa en `sesiones.psv` de `RG/`. *Dirección:* §3. Es un comentario y no cambia la salida.

**H4 · P2 · L113-L120 frente a L1078, L1114 y L1116.** T-N5.7.3 y la plantilla (§8) piden que una métrica sin umbral vaya a las exclusiones. El plan modelo sólo excluye el rendimiento, y RNF-02 y RNF-04 dicen también «lo fija la tarea 4». *Dirección:* sumar las filas que faltan. La otra salida es darle a RNF-04 el umbral «todas las reglas», porque pasa o no pasa, como RNF-03.

**H5 · P2 · L45, L86 y L1105.** «El plan acompaña a la tarea 4 […] y se ejecuta en la tarea 8» va como hecho. La tarea 4 (FPT L613-L631) no nombra un plan de pruebas entre sus entregables, y `grep -i "plan de prueba"` sobre FPT da 0. *Dirección:* rotularlo «criterio de esta guía». Si se afirma la ausencia, decir qué se buscó (carta 019 §6).

**H6 · P2 · L377.** DEF-004 es la única fila que sale de una corrida, pero su origen dice «revisión cruzada». La falla la vieron las pruebas: TC-502 en rojo con 201 (`SALIDA.md` de EJ-N5.9, L28). *Dirección:* declarar en el comentario de L354-L355 que la fecha, el origen y el responsable son ILUSTRATIVOS. Si se cambia a «prueba automática», la corrida queda **pendiente**, porque cambian `Registro-De-Defectos.md` y los `diff` de los pasos 4 y 5.

**H7 · P3 · L43.** «El Plan de Trabajo de la PPS. Aquél reparte tareas […]; éste decide cómo se prueba»: por la regla, «éste» es lo más cercano, el Plan de Trabajo, y la frase se lee al revés justo donde se avisa de la confusión entre plan y Plan (V-NOV). *Dirección:* nombrar los dos.

**H8 · P3 · L274.** C5 es el «estado de carga del dato», con datos parciales (`MR`, §3), no un dato fuera del rango. *Dirección:* poner «Ninguno», o usar C5 con su sentido.

**H9 · P3 · L1072.** «tres de las ocho características de ISO/IEC 25010»: `SRS` L155 dice ocho, que son las de la edición 2011 (Wikipedia, abierta: «ISO 25010 has eight product quality characteristics»). Si una edición posterior cambió el número queda [SIN VERIFICAR]: iso.org devolvió 403. `SRS` dice «eficiencia de desempeño», no «rendimiento». *Dirección:* «las ocho que enumera `SRS` (ISO/IEC 25010:2011)», con la equivalencia.

**H10 · P3 · L1200, L1238 y L1294.** El contraste «puntos ciegos opuestos» se apoya en el falso positivo de una cadena de texto, que está SIN VERIFICAR. El código lo sostiene (`QueNombran`: `l.Contains(t)`, `ArquitecturaTests.cs` L19-L24). Se dice tres veces. *Dirección:* **pendiente de corrida**: un paso 5 en EJ-N5.14 con una cadena que nombre `MovilidadUrbana.Web.Infrastructure` en `Application`. Mientras tanto, la marca va una sola vez, y las otras dos remiten.

**H11 · P3 · G4, lectura crítica, umbral PROPUESTA: no aprueba ni rechaza · L36-L38.** Con el término oculto, el novato responde a la pregunta de `ART`:L936 con «las exclusiones», el concepto del segundo bloque. *Dirección:* una frase en el «qué no es» del primer bloque: la exclusión es un campo del plan, y el plan es el documento que la lleva con su firma.

**H12 · P3 · L97; `Plantillas/Plantilla-Plan-De-Pruebas.md`:L15.** El plan modelo no lleva la «Fecha» que pide la plantilla, y la lista de L216 la usa. La plantilla dice «<perfil, nunca un nombre de host>», una regla interna que al lector no le dice nada. *Dirección:* sumar «Fecha: <anterior a la primera corrida>» y dejar «<perfil>».

**Bien:** la tasa por tarea entera; el registro revisado como código; las dos pruebas de arquitectura vistas en rojo, sin umbral inventado.

**Para la presidencia:** H1, H6 y H10 pueden pedir corrida. T-N5.7.2 ya fue señalada por el largo (57.731, con seis definiciones). EJ-N5.10 queda sin revisión hasta el commit.
