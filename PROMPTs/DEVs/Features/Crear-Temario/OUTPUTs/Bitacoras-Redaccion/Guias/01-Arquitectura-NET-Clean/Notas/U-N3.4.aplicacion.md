# U-N3.4 · Aplicación (fase 1214, cap. 30)

2026-12-09. Aplicador (019 §2.5). 12 hallazgos y la propuesta de G4: 9 aplicados, 1 en parte, 2 derivados a la presidencia. Sin corridas.

1. **Aplicado.** Cita completa de *Role-based* (abierta hoy: «In Blazor Server apps…(if present)»); el orden se apoya en lo medido (EJ-N1.22, falla 3; EJ-N3.11, paso 8).
2. **Aplicado** en la apertura, T-N3.4.3 (parte 1), la pregunta guía y la lista: «cada celda con su respuesta, y un 403 en cada fila que escribe». `ART:L830` pregunta «por fila», pero la matriz (§6) no la sostiene.
3. **Aplicado** en la apertura (Para quién y Qué deja) y en T-N3.4.3, parte 4: el criterio 2 de HC-7, en la parte del tramo; la del bacheo, cuando se publique su endpoint.
4. **Aplicado en el capítulo.** «Por omisión», en el sentido de «de fábrica», pasa a «de fábrica» (4 lugares). L765 dice ahora que es la misma política, antes con `opciones.FallbackPolicy = …` y aquí con `SetFallbackPolicy`. Bajo el código de `SeguroPorDefectoTests` se aclara que el rótulo «(por omisión)» es la `DefaultPolicy`. **Para la presidencia:** U-N3.2 y U-N3.3 (no se tocan archivos de otro capítulo) y la etiqueta del test en `RG/`, **pendiente de corrida**.
5. **En parte.** T-N3.4.3 ya no cita EJ-N3.10 en su cabecera. En T-N3.4.1 queda como «Ext pendiente», contra el despacho: se volvió a medir y `git status` en `LD/` da `?? Guides/RestAPI/`. **Para la presidencia:** ratificar, o devolverlo a E cuando se versione.
6. **Aplicado.** La marca de T-N3.4.5: «opcional (condicionado: el ADR pone el panel en el mismo proceso que Application)».
7. **Aplicado.** Las cabeceras de T-N3.4.2 y T-N3.4.3 dicen «E1, E2». E4 y E7 siguen como filas de la parte 3.
8. **Aplicado** en T-N3.4.5 (parte 2, criterios y lista). Los dos `Program.cs` registran las políticas con las constantes de `Contracts`, o con una extensión compartida. En el caso de uso, la comprobación va por un puerto que implementa el panel con `IAuthorizationService`. Las dos cosas van como criterio, SIN VERIFICAR.
9. **Aplicado.** Tarea 4 → `PC:L340` («matriz de permisos por cuenta»), en 2 lugares. El ADR de la tarea 3 → `PC:L339` («justificar la plataforma con fuentes oficiales y ADR»).
10. **Aplicado.** Cuatro ids con enlace: `[T-N3.3.1](#t-n3-3-1)` (2), `[T-N3.3.2](#t-n3-3-2)` y `[T-N3.3.3](#t-n3-3-3)`.
11. **Rechazado aquí:** su dirección es el grupo de costuras (carta 027) y la errata 2.1.3. Pistas y `PA:`/`PC:` son de toda la guía. No se recorta (M13).
12. **No es de este rol:** `RG/` lo cierra la presidencia. EJ-N1.22 entra en `Ejemplos.sln` y en `README.md`.

**G4 (propuesta).** Aplicada: la pregunta de los roles suma «con una etiqueta que la cuenta lleva en su identidad».

**Caracteres finales (`wc -m`; antes → ahora):** apertura 5.905 → 6.098; T-N3.4.1 45.802 → 46.369; .2 15.690 → 16.111; .3 30.325 → 30.597; .4 30.610 (sin cambios); .5 6.017 → 7.197; archivo 134.379 → 136.982.
