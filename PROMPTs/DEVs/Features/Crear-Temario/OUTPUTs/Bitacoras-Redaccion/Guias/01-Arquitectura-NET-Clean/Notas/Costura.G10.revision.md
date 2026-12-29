Método: revisor de costura (carta 027 §2.2), fase 1234, G10 (U-N4.3) · 2026-12-09 10:3x

# Costura G10 · revisión

**Veredicto: OBSERVADA (leve).** Los cuatro pendientes están hechos. Queda una cita rota en U-N4.4 por un cambio de esta fase, que no toco porque el capítulo es de G11 (punto 1). Sin contenedores `guias-g10*`.

**Remisiones.** La lista no pide ninguna para U-N4.3. Todas las anclas del capítulo existen en la guía, salvo seis que apuntan a otras guías (U-N7.3, T-N5.5.2, U-N6.2, T-N13.8.1), con `<!-- etapa 6 -->`. No edité nada.

| Pendiente (1147) | Estado |
| --- | --- |
| EJ-N4.5 | Hecho. L49, L157 y L199 coinciden con `1f02f40` (clon de `LAB/`) y el último cambio es `5d6c943`. Tiene fila en `Ejemplos/README.md`. No entra en el `.sln`, porque es un ejemplo existente sin proyecto |
| Digest de PostGIS | Hecho: L32 y las dos `SALIDA.md` |
| `NotifyValidationStateChanged` | Hecho. La `SALIDA.md` (paso 14, A y B) muestra que la prueba pasa sin la línea, y L242 y L480 lo dicen sin exagerar |
| Región viva fuera del `@if` | Hecho. La falla C da 4 de 11 y la de EJ-N4.20, 1 de 54; coincide con L481 y L2799 |

**Marcas.** No hay «ola», «pendiente de corrida» ni A CONSTRUIR. Hay 20 `<!-- etapa 6 -->`. Queda `<!-- pendiente de la presidencia … -->` en L1634 (el 422 con `dato` frente a `errors`): depende de la decisión abierta de U-N4.2 (1147), así que no lo quito. L30, «revisión pendiente del commit», va con el hash al hacer el commit.

**Código.** Comparé con un script cada bloque que lleva ruta contra su archivo en `RG/`. Hay 24 bloques completos iguales y 2 que son parte del archivo (`Program.cs` y `AbmDeTramos.razor`). El fragmento del modal (L446, con `…`) tiene sus seis líneas en `AbmDeTramos.razor`.

**Bitácora en `RG/`.** El `grep` sobre EJ-N4.5, el diff de EJ-N4.11 y EJ-N4.20 y las `SALIDA.md` encontró «(fase de costuras)» en los pasos 14 y 15, en la tabla y en el título, y «(fase 1234)» en el rótulo que imprime el guion. **Corregido:** «Segunda corrida:» y el rótulo sin la fase. No cambié ninguna salida de un programa. Después no queda nada.

**De forma, corregido.** U-N4.3 L2799: «… guía). así lo hacen» pasa a «Así».

**Para la presidencia**
1. **U-N4.4 L1945** cita `AbmDeTramosTests.cs:L186`. G10 sumó una línea en L129, así que la aserción de «Cancelar» está ahora en **L187**. Las líneas de `AbmDeTramos.razor` que cita U-N4.4 (L97-L112, L101, L106 y L242) no se movieron. Hay que cambiar L186 por L187, en G11 o en el barrido.
2. EJ-N4.5 da dos rangos para el filtro: `SALIDA.md` dice L151-L169, y el `README.md` y el capítulo, L151-L167 (`ApplyFilter` va de L151 a L170). Los dos se defienden, así que lo dejo como está.
3. Siguen abiertos, y no son de esta fase, los temas que nombra el ejecutor: el 422, la fila de baja de la versión 0.3, la errata de HC-6 y el largo (172.727).
