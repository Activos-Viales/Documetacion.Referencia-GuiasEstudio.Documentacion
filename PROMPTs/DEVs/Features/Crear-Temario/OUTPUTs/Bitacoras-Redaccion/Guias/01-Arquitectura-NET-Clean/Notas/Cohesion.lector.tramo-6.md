Lector, tramo 6 de 12, guía 1 (fase 1163) · 2026-12-10 · U-N2.6, U-N2.9, U-N3.1 (241.642 car.) · sin editar
REM: `grep -o '](#…)'` en los 3, contra `grep -rl 'id="<id>"' BR/Guias/ BR/01-Marco-De-Referencia/`

| Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- |
| REM | U-N3.1:L83, L208 | «[U-N13.8](#u-n13-8)» | Sin `id`: es de la parte 2 de la guía 7, sin escribir. Va sin enlace hasta la pasada propia (decisión 4) |
| REM | U-N3.1:L1003 | «`Plantilla-ADR.md` de la guía» | `find BR/Guias -iname '*Plantilla-ADR*'`: 0. El armador la lista (§3.5) |
| V1 | U-N2.6:L8, L10, L116, L249, L296, L319, L603 | «(anexos, L390)» | `PA:L…` a la vista. Como en U-N2.9:L12: «el Plan de Trabajo» y la línea en comentario |
| V1 | U-N3.1:L176, L880, L930-L989, L1038-L1060, L1399, L1405 | «`TMIN:L40`», «`ARQ:L2176`», «`SER:L202`» | 16 anclas `SIGLA:L`. Hay que nombrar la guía pública y llevar la línea a Fuentes. La sigla se explica recién en Fuentes (L715, L909, L1442): NE |
| V1 | U-N2.9:L6, L12, L40, L61, L102, L355, L379, L591 | «(`ART` §5.1.3, ficha de U-N2.9)» | «el temario», con `ART` en comentario, como U-N2.6:L10. U-N3.1:L8 define `ART` y lo usa a la vista (L79): hay que elegir una forma |
| V1 | U-N2.9:L573 | «decisión 4 del plan de la construcción de las guías» | Es la bitácora: «criterio de esta guía», y el `PLAN` en comentario |
| PAR | U-N3.1:L443-L652 (19.730) | «EJ-N1.20 (AC, construido; de U-N1.10)» | El `Program.cs` comentado se copia entero y repite T-N1.10.2. T-N3.1.2 mide 48.540 car. (en la 1215 medía 45.477). Proponemos resumirlo en 3 o 4 líneas, dejar la tabla «Lo que se provocó» (L595-L603) y remitir por ruta a `RG/Ejemplos/01-Clean/EJ-N1.20-…/` |
| PAR | U-N2.6:L617-L631 frente a L379-L383 | plantilla del guion | El anexo repite el bloque de la parte 4. Remitir con la tabla de campos (T-N2.6.2: 31.276 car.) |
| PAR | U-N2.6:L436-L581 (12.464) | EJ-N2.I | La integración parcial ocupa el 40 % de T-N2.6.2. Proponemos dejar «Qué demuestra» y el resultado, y remitir las órdenes a su `README.md` |
| VOC | U-N2.6:L116 | «`app_tramos`» frente a `tramos_app` | Un nombre para la cuenta de la aplicación en toda la guía |
| VOC | U-N2.6:L8 y L92 | «perfil A» y «B y C» | A/B/C con dos sentidos en una página (marco, «Atención con A, B y C»): remitir al marco |
| NE | U-N2.6:L441 | «respaldo de los Bloques (incremento I6), como dice la apertura» | La apertura (L8) no nombra I6: hay que sumarlo o quitar «como dice la apertura» |
| NE | U-N2.6:L482 | `createdb … tramos_de_ayer` | Va sin `-T template0`, que la L304 da como pedido de la documentación: decir por qué |
| NE | U-N3.1:L1352 frente a L1375, L1442 | «paso 11» / «paso 12» / «pasos 4 a 11» | Las Fuentes no cubren el paso 12 |

**PEND** (Pendientes-Presidencia-G1)
- Hecho: el digest y `createdb -T template0` de U-N2.6 (L24, L380); la revisión de EJ-N2.17 (U-N2.9:L28, `264647b`; la confirma V5); el ancla `u-n2-5` (resuelve); en U-N3.1, `[Required]` (L827), `rn9999` (L1375), el alta por `curl` (L403-L433), la espera de EJ-N1.20 (L579) y el hash de EJ-N3.2 (L439).
- Vigente: la deuda de los niveles de aislamiento (U-N2.9:L654), que va a `ERR` §3; EJ-N3.1 «Ext pendiente» (U-N3.1:L154, L441), que sale si no se publicó (1147); `ej-n3-3-pg` frente a `tramos-pg` (U-N3.1:L364, L414; G6 no lo tocó); la línea E/E\*/AC sin explicar (U-N3.1:L154).
- Ya no aplica a la cohesión: «las usings», `AltasConDao.cs` L11 (es de `RG/Ejemplos`, carta §1).
- 1397: ningún capítulo del tramo da por verde la aceptación de I5.

**Los tres más graves**
1. Hay anclas de la bitácora a la vista (`SIGLA:L`, `ART` §, «anexos, L…», el plan de la construcción) en los 3 capítulos: V1 las marca en rojo.
2. T-N3.1.2 mide 48.540: EJ-N1.20 copia entero un archivo que ya está en `RG/`, y repite U-N1.10.
3. Hay dos remisiones sin destino: `#u-n13-8` y `Plantilla-ADR.md`.
