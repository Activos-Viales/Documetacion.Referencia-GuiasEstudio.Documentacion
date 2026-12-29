# Cohesión · aplicador · 02-Pruebas · 1163 · 2026-12-10

Apliqué sólo las filas A de `COH/Critica.md` (§0 R1-R11, §1, tabla G2 y G3 #25) con scripts de reemplazo exacto: cada uno exige que el texto aparezca las veces previstas. Diff: `Notas/diffs/cohesion.diff` (8 capítulos, 2 plantillas y `COH/Corridas-Pendientes.md`). Sin BLOQUEO. No hice commit.

| Fila | Dónde | Hecho |
|---|---|---|
| R1 | U-N5.1, apertura | línea de las marcas y de la PPS |
| R4 | 5.1-5.5, 5.7, 5.8 | «EJ-Nx.y (AC, guía 1: ver …)»; N3.x y N1.13 eran «E», son AC |
| R5 | 5.4, E1 de T-N5.4.1 y T-N5.4.3 | HC-8 como soporte |
| R6 | 5.6, parte 5 | «quien hizo el pedido» |
| R9 | 13 lugares | sale «que van al glosario común» |
| R10 | 5.1, 5.2, 5.5-5.7 | sin «(B)» ni «(C)» detrás del método |
| R11 | 5.1, 5.5, 5.8 | `19fa5b9` → `82b2fe1`: `git diff 82b2fe1 19fa5b9` sobre `Lab-E2E.WebBlazor-Guides/`, `60-Desarrollo/` y `SRS.md` sólo cambia `GitHub-Action-Guide.md`, que no se cita |
| §1 | 5.1 T-N5.1.4 | órdenes y salidas de EJ-N1.17, a T-N1.9.2 |
| §1 | 5.4, 5.5, 5.7 | Rol → T-N2.2.2; intermitencia → T-N5.5.4; prueba de EJ-N1.11 → T-N1.6.2 |
| DoD | 5.1-5.5, 5.8 | enlace a T-N5.6.3 en la 1.ª mención |
| NE | varios | MAUI, ViewModel, Appium, serie E2E, nivel 4; «falla provocada» definida en T-N5.2.1; U-N6.1→U-N6.2; marco y caso con `#mr-…`/`#cde-…`; SUT, PAN y PPS glosados una vez; «ficha»; dos clases en `TextoConMarcasTests.cs`; 4→5 y 101→102 (`SALIDA.md` y el informe); fecha del informe, 12-10; `RG/Ejemplos/`→`Ejemplos/`; `/tmp/B` |
| Claves | 5.4, 5.5, 5.6 | «van en un `.env` que no se versiona; los valores … ILUSTRATIVOS» |
| PEND | 5.1, 5.4-5.6, 5.8, plantilla | rótulos de T-N5.1.3 → preguntas; «prueba» y no «caso»; pregunta del H-4; `E2EBase.cs` y su lectura a T-N5.5.4; tabla de versiones con EJ-N5.11; campo «Origen» |
| 5.8 | apertura, T-N5.8.2 | SIN VERIFICAR mientras G2-1 siga pendiente |
| VOC | 5.7 | «lista priorizada»; DEF-004, «prueba automática» |
| G3 #25 | plantilla del plan; 5.7, anexo | «historias del compromiso» |
| R7 | 5.3, 5.4, 5.5, 5.6, 5.7 | 11 copias enteras, iguales a `RG/` (comprobado línea por línea), pasan a la ruta y al fragmento que enseña |

**Corridas:** G2-15 (`[Explicit]` de EJ-N5.8) y G2-16 (`defectos.psv`, el guion y el registro de EJ-N5.10, que ya no coinciden con el capítulo).

**Más del 10 %:** U-N5.7, −12,0 % (108.710 → 95.691), por R7: `Archivos.cs`, `Program.cs` y dos `.csproj` de EJ-N5.10 pasan a ruta (T-N5.7.2, 58.351 → 46.305), y la prueba de EJ-N1.11 queda en T-N1.6.2. Los demás capítulos cambian entre −9,6 % y +0,9 %.

**Siguen por encima de 30.000** (no se parten): T-N5.3.1 (44.532), T-N5.4.1 (32.686), T-N5.4.2 (52.599), T-N5.4.3 (36.420), T-N5.5.1 (30.467), T-N5.6.1 (43.160) y T-N5.7.2 (46.305).

**Remisiones:** se buscaron los 105 `](#id)` en los `id=` de `BR/Guias/` y del marco: todos resuelven. Fuera de comentarios y de bloques de código no queda ningún «quien pidió», «del PO», «SDD estándar», `RG/` ni `19fa5b9`.
