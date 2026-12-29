Lector G1, tramo 11 (U-N4.4 a U-N4.6) · 2026-12-10 · `RG`: hashes con `git log -1`

| Tipo | Dónde | Cita | Propuesta |
| --- | --- | --- | --- |
| REM | U-N4.6:L81 | «([T-N13.8.4](#t-n13-8-4)…)» | `grep -rn 'id="t-n13-8-4"' BR/Guias/` = 0 (G7 parte 2 sin escribir). Sin enlace, «A CONSTRUIR» |
| PEND hash | U-N4.5:L99, L534 | «en la revisión `aa7a889`» (L26: `dbde341`) | EJ-N4.12 da `dbde341`. También EJ-N4.20 (U-N4.4:L1906, L2037, «`73a6603`»; da `aa7a889`) y EJ-N4.13 (U-N4.4:L23, «todavía pendiente»; da `b2428a1`). Lo fija el armador (V5) |
| V1 | U-N4.5:L484, L1288 · U-N4.4:L1311 | «`RG/Ejemplos/…`», «`RG/01-Marco-De-Referencia/…`» · «consultado por el ejecutor» | «`Ejemplos/…` del repositorio de guías» · «consultado el…» |
| VOC | U-N4.4:L310-L313, L361-L362 | «Progresiva de inicio (km)», `ProgresivaInicio`/`ProgresivaFin` | El marco dice «Progresiva de origen/destino» (`Caso-De-Estudio.md`:L237-L238), y U-N4.5:L809 `ProgresivaOrigenKm`. Alinear (el código, a `Corridas-Pendientes.md`) |
| VOC | U-N4.4:L1908, L1972 · U-N4.5:L981 · U-N4.6:L208 | «API de mentira» · «API falsa» · «doble de prueba» | «API falsa (doble de prueba)» y remitir a T-N5.2.2 |
| VOC | U-N4.4:L1970 frente a L501, L534 y L661 | la «baja» de EJ-N4.20 «borra la fila»; la baja lógica, de U-N2.5 | El peldaño 5 (L501) remite a L1970 |
| NE | U-N4.4:L10 | «(por los dos cuando corresponde, D.3)» | D.3 no se define. Elidir como U-N4.6:L10: «revisada (…)» |
| NE | U-N4.6:L6 y L8 | «entra en el 2.º incremento» · «Bloque 1 (I6, E3)» | Dos numeraciones: unirlas en una línea |
| NE | U-N4.4:L768 · U-N4.5:L1288 | `DOC-UX:L65` se explica recién en L917 · `19fa5b9` y `82b2fe1`, misma fuente | Expandir al primer uso; una revisión; ¿V1 marca `DOC-UX:L`? |
| NE | U-N4.4:L1204 frente a L1223 | «en el mismo paso» (9) · «paso 15» | Un paso. El «6,61:1» de L956 no está en ninguna salida |
| PAR | U-N4.5, T-N4.5.2 (51.352; parte 4: 37.292) y T-N4.5.1 (34.564) | copiados enteros: `AltaDesdeElPanelTests.cs` L983-L1133 (7.417), `VistaPorNivelTests.cs` L817-L941 (5.950), `AltaDeTramo.razor` L678-L813 (5.605) y `Program.cs` L103-L173 (3.538; cambian L26 y L32-L35) | Fragmento que enseña + ruta en `RG` (026 §3 l. 3) |
| PAR | U-N4.4:L243-L244 = L1894-L1895 · L1082 ≈ L1223-L1230 | la misma salida del pie del asistente · la misma medida del tema oscuro | La segunda remite |
| REP | U-N4.5:L219 · U-N4.6:L208 | «bUnit es una biblioteca que dibuja componentes…» | Dueño T-N5.5.2. En U-N4.5 falta la remisión |
| Regla 026 l. 10 | U-N4.4:L394, L701, L878, L1331, L1782, L1992 · U-N4.5:L424, L1240 · U-N4.6:L318 | «¿Cuándo no aplica? <respuesta>» | Lo pide `Plantilla-Capitulo.md`:L212; choca con la decisión de la 1236. A LA PRESIDENCIA (todas las guías) |
| V3 | U-N4.4:L1935-L1940 · U-N4.5:L1167 frente a L1169 | `POSTGRES_PASSWORD=guias` y `PGPASSWORD=guias`, pero `<clave>` | Un criterio; avisar a V3 |

**PEND** (Pendientes-G1, 1146, 1214, 1215 y 1236):
- **Contraste de `--primario` en el tema oscuro:** medido (U-N4.4:L1082 y L1228-L1229: 2,49:1 y 2,23:1). El token de foco sigue vigente, para el crítico.
- **Variante de EJ-N4.6 en el navegador y `-p 5091`:** hecho (U-N4.4:L142-L152).
- **«L1843», baja frente a borrar:** hecho (L1970).
- **Escape de EJ-N4.20:** sigue vigente. Está declarado SIN VERIFICAR (L1957) y va a `Corridas-Pendientes.md`.
- **`NotAuthorized` en el navegador:** ya no aplica, porque el capítulo dice que «no actúa, por construcción» (U-N4.5:L57).
- **H-1, H1:** hecho (U-N4.5:L519).
- **U-N4.6, H9:** hecho (`RN99990020` en `UltimoTramoTests.cs`:L38 de `RG`).
- **U-N4.6, H10:** hecho (`aa7a889` es el último commit de la carpeta).
- **`ultimo-tramo.js`:** hecho, `RG` coincide con U-N4.6:L100-L102.

**V2:** las listas del despacho dan 0 coincidencias en los tres capítulos.

**Los tres más graves:**
1. `RG/` y «ejecutor» en el texto: V1 da rojo.
2. Revisiones viejas de EJ-N4.12 y EJ-N4.20, y la de EJ-N4.13 pendiente: V5 da rojo.
3. El enlace roto a T-N13.8.4: V4 da rojo.
