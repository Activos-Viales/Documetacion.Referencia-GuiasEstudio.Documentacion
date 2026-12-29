Método: verificador global del cierre, vuelta 2 (carta 037 §3.7) · 2026-12-10 · RG en `3990f2f` más 65 cambios sin commit (después del armado, vuelta 2)

# Cierre: verificación, vuelta 2

Órdenes: `python3 correr_todo.py` y `python3 probar.py <tmp>` (`armado/verificar/`; el `<tmp>` se borró al terminar).

**V5 más D10.** Se leyeron las secciones «Excepciones de V5» de los 10 `Notas/Cierre.aplicacion-*.md`. Traen citas la guía 1 (2: U-N2.7:L766 y U-N2.4:L696), la guía 6 (3: U-N12.9:L33, U-N12.9:L2821 y U-N12.8:L269) y Entorno (4: U-N6.4:L24, U-N6.5:L27 y U-N6.2:L311 y L484). La guía 2 (1 y 2), la 3, la 4, la 5, la 7 y la 8 dicen «Ninguna». Las 9 ya estaban en `EXC_D10` (`V5_hashes.py`:L38-L58) desde la vuelta 1, con el mismo archivo, la misma revisión y el mismo trozo, así que no se cambia ningún script y no hay diff de scripts. El diff de este informe está en `diffs/cierre-verificador-2.diff`. La falla plantada de D10 sigue en rojo: `V5+D10-renglon-cambiado` da salida 1 y 1 hallazgo, y con el trozo literal exceptúa.

`probar.py` pasa las 16 pruebas: cada falla plantada se encuentra por archivo y renglón, y todas las listas vacías dan rojo.

| Control | Recuento | Falla plantada (base → plantada) · lista vacía | Veredicto |
| --- | --- | --- | --- |
| V1 | 5.079 archivos; 0 (12 por excepción D11 y despacho §3) | rojo, 0 → 4 · rojo; D14-D19, D11-copia y D11-dominio en rojo | VERDE |
| V2 | 0 (3 por excepción D13); 26 repos, 0 sin respaldo público | rojo, 0 → 4 · rojo; D13-otro y D13-copia en rojo | VERDE |
| V3 | 0 hallazgos (456 claves y 12 correos de ejemplo) | rojo, 0 → 6 · rojo | VERDE |
| V4 | 12.332 enlaces; 0 rotos, 0 `<a id>` repetidos | rojo, 38 → 42 · rojo | VERDE |
| V5 | 986 citas: rojo 0; 9 por excepción D10; 0 excepciones sin cita en RG; 33 externas SIN VERIFICAR | rojo, 0 → 2 · rojo; D10 con el renglón cambiado en rojo | VERDE |
| V6 | 442 ids: 0 huecos (6 de la guía 7, parte 2: D7), 0 sobrantes, 0 solapamientos | rojo, 0 → 2 · rojo; V6-id en rojo | VERDE |
| V7 | 102 capítulos; 49 secciones de más de 30.000 (21 de más de 40.000) | rojo, 0 → 1 · rojo | VERDE (alarma, D20) |
| V8 | 6 de 6 rutas; CHANGELOG: 46 enlaces, 0 rotos | rojo, 28 → 31 · rojo | VERDE |
| V9 | 7 preguntas, 0 rojos | rojo, 0 → 2 · rojo; sin archivo: BLOQUEO | VERDE |

## Hallazgos rojos

Ninguno.

Comprobé a mano los hallazgos de la vuelta 1 (rutas relativas a `RG/Guias/`):
- **V1:** `02-Pruebas/Pruebas.md`:L3782 ahora dice «trae la revisión 1234 de Chromium».
- **V5:** `01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-1-Clean-Y-Arranque.md`:L229 cita `EJ-N2.14` con `883da15`.
- **V5, alarma:** en `Complemento-Entorno-Contenedores-Git-CI/Complemento-Entorno-Contenedores-Git-CI.md`:L1979 vuelve «la revisión `95c5fdd`» (D10).

Las 9 citas exceptuadas salen en `V5.json` con su renglón en RG: EF-Core L2733 y L5319, Capa-IA L2680, L5468 y L11844, y Entorno L1031, L1208, L1979 y L2557.

V7 sigue como alarma y no como tope (D20): las 21 secciones de más de 40.000 caracteres van a la 2.2.

No hay corridas pendientes nuevas ni BLOQUEO. No hice commit.
